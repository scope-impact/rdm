#!/usr/bin/env bash
# Runs the verification suites of Löyly's loyly-clj + pi-durable harness
# unchanged, in an isolated copy of the checkout, and converts each scenario
# and auxiliary suite result into Allure JSON under dhf/allure-results/.
#
# Löyly remains unaware of RDM and Allure.
#
#   ./run-acceptance.sh [loyly-checkout]     # default: ../../loyly-clj
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOYLY="$(cd "${1:-$HERE/../../loyly-clj}" && pwd)"
RESULTS="$HERE/dhf/allure-results"
BRIDGE="$HERE/bridge/spec_to_allure.py"

rm -rf "$RESULTS" && mkdir -p "$RESULTS"

# Capture the exact commit under test and whether its checkout was dirty.
ALLURE_COMMIT="$(git -C "$LOYLY" rev-parse HEAD 2>/dev/null || true)"
ALLURE_WORKTREE="$([ -n "$(git -C "$LOYLY" status --porcelain 2>/dev/null)" ] && echo dirty || echo clean)"
export ALLURE_COMMIT ALLURE_WORKTREE

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

# Copy the checkout cleanly (keeping git metadata so bin/loyly-clj checks commit pins).
tar -C "$LOYLY" -cf - . | tar -C "$WORK" -xf -

# Ensure Node dependencies exist in the isolated copy when running in fresh CI.
for pkg in harness/loyly-clj harness/pi-durable; do
  if [ ! -d "$WORK/$pkg/node_modules" ] && [ -f "$WORK/$pkg/package-lock.json" ]; then
    echo "== npm ci ($pkg)"
    npm --prefix "$WORK/$pkg" ci --ignore-scripts --no-audit --no-fund
  fi
done

status=0

echo "== bin/loyly-clj spec (53 Gherkin scenarios)"
SPEC_LOG="$WORK/spec.log"
T0="$(python3 -c 'import time; print(int(time.time()*1000))')"
if (cd "$WORK" && bin/loyly-clj spec) >"$SPEC_LOG" 2>&1; then
  spec_rc=0
else
  spec_rc=$?
  status=1
fi
T1="$(python3 -c 'import time; print(int(time.time()*1000))')"
cat "$SPEC_LOG"
python3 "$BRIDGE" --out "$RESULTS" --spec-log "$SPEC_LOG" --start-ms "$T0" --stop-ms "$T1" || status=1
if [ "$spec_rc" -ne 0 ]; then
  echo "== bin/loyly-clj spec failed (exit $spec_rc)" >&2
  status=1
fi

run_aux() {
  local name="$1"; shift
  local log="$WORK/aux-${name}.log"
  local t0 t1 rc msg
  echo "== $name"
  t0="$(python3 -c 'import time; print(int(time.time()*1000))')"
  if (cd "$WORK" && "$@") >"$log" 2>&1; then
    rc=0
  else
    rc=$?
    status=1
    echo "== $name failed (exit $rc)" >&2
    tail -n 30 "$log" >&2
  fi
  t1="$(python3 -c 'import time; print(int(time.time()*1000))')"
  msg="$(tail -n 5 "$log" | tr '\n' ' ' | cut -c1-240)"
  python3 "$BRIDGE" --out "$RESULTS" --suite "$name" --exit-code "$rc" \
    --message "$msg" --start-ms "$t0" --stop-ms "$t1" || status=1
}

run_aux "loyly-clj-formal" bin/loyly-clj formal
run_aux "loyly-clj-analyze" bin/loyly-clj analyze
run_aux "pi-durable-tsc" npm --prefix harness/pi-durable run check
run_aux "loyly-clj-node-smoke" bin/loyly-clj node smoke
run_aux "legacy-harness-oracle" bash harness/check.sh

echo "$(ls "$RESULTS" | grep -c -- '-result.json$') Allure results in $RESULTS (commit=${ALLURE_COMMIT:0:7}, worktree=$ALLURE_WORKTREE)"
exit $status
