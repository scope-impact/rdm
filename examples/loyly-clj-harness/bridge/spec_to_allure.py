#!/usr/bin/env python3
"""External bridge: Löyly `bin/loyly-clj spec` output -> Allure JSON results.

Keeps Löyly unaware of RDM and Allure. Reads `bin/loyly-clj spec` stdout/stderr
from stdin (or a file), parses each scenario result line:

    ok    @cycle-001  The live check accepts a pinned live-run contract
    FAIL  @cycle-001 (harness/specs/cycle.spec.feature:42): <error>

and writes one standard Allure `<uuid>-result.json` per scenario tagged with its
requirement id (without `@`), commit SHA (`ALLURE_COMMIT`), and clean/dirty
worktree marker (`ALLURE_WORKTREE=dirty`).

Also supports `--suite <name> --exit-code <code>` to record untagged auxiliary
suite checks (formal, analyze, node smoke, tsc, harness/check.sh) as supporting
evidence without introducing orphan requirement tags.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import uuid
from pathlib import Path

OK_RE = re.compile(r"^\s*ok\s+@([A-Za-z][A-Za-z0-9-]*-\d+)\s+(.+?)\s*$")
FAIL_RE = re.compile(r"^\s*FAIL\s+@([A-Za-z][A-Za-z0-9-]*-\d+)\s+\(([^)]+)\):\s*(.+?)\s*$")


def _base_labels(framework: str, suite: str, req_id: str | None) -> list[dict[str, str]]:
    commit = os.environ.get("ALLURE_COMMIT", "").strip()
    worktree = os.environ.get("ALLURE_WORKTREE", "").strip()
    labels = [
        {"name": "framework", "value": framework},
        {"name": "suite", "value": suite},
    ]
    if req_id:
        labels.append({"name": "tag", "value": req_id})
    if commit:
        labels.append({"name": "commit", "value": commit})
    if worktree == "dirty":
        labels.append({"name": "worktree", "value": "dirty"})
    return labels


def _write_result(
    out_dir: Path,
    *,
    name: str,
    full_name: str,
    status: str,
    framework: str,
    suite: str,
    req_id: str | None = None,
    message: str | None = None,
    start_ms: int | None = None,
    stop_ms: int | None = None,
) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    now_ms = int(time.time() * 1000)
    run_id = str(uuid.uuid4())
    payload: dict[str, object] = {
        "uuid": run_id,
        "historyId": full_name,
        "name": name,
        "fullName": full_name,
        "status": status,
        "stage": "finished",
        "start": start_ms if start_ms is not None else now_ms,
        "stop": stop_ms if stop_ms is not None else now_ms,
        "labels": _base_labels(framework, suite, req_id),
    }
    if message:
        payload["statusDetails"] = {"message": message}
    target = out_dir / f"{run_id}-result.json"
    target.write_text(json.dumps(payload, ensure_ascii=False) + "\n", encoding="utf-8")
    return target


def emit_spec_results(log_text: str, out_dir: Path, start_ms: int, stop_ms: int) -> tuple[int, int]:
    passed = 0
    failed = 0
    for line in log_text.splitlines():
        if m := OK_RE.match(line):
            req_id, title = m.group(1), m.group(2)
            _write_result(
                out_dir,
                name=f"{req_id}: {title}",
                full_name=f"loyly.spec-check/{req_id}",
                status="passed",
                framework="loyly.spec-check",
                suite="loyly.spec-check",
                req_id=req_id,
                start_ms=start_ms,
                stop_ms=stop_ms,
            )
            passed += 1
        elif m := FAIL_RE.match(line):
            req_id, where, err = m.group(1), m.group(2), m.group(3)
            _write_result(
                out_dir,
                name=f"{req_id} ({where})",
                full_name=f"loyly.spec-check/{req_id}",
                status="failed",
                framework="loyly.spec-check",
                suite="loyly.spec-check",
                req_id=req_id,
                message=f"{where}: {err}",
                start_ms=start_ms,
                stop_ms=stop_ms,
            )
            failed += 1
    return passed, failed


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert loyly-clj spec/suite output into Allure results.")
    parser.add_argument("--out", required=True, type=Path, help="Target allure-results directory")
    parser.add_argument("--spec-log", type=Path, help="Captured stdout+stderr of `bin/loyly-clj spec`")
    parser.add_argument("--suite", help="Record an untagged auxiliary suite result")
    parser.add_argument("--exit-code", type=int, default=0, help="Exit code for --suite")
    parser.add_argument("--message", default="", help="Optional status message for --suite")
    parser.add_argument("--start-ms", type=int, default=None)
    parser.add_argument("--stop-ms", type=int, default=None)
    args = parser.parse_args()

    now_ms = int(time.time() * 1000)
    start_ms = args.start_ms if args.start_ms is not None else now_ms
    stop_ms = args.stop_ms if args.stop_ms is not None else now_ms

    if args.spec_log is not None:
        text = args.spec_log.read_text(encoding="utf-8")
        passed, failed = emit_spec_results(text, args.out, start_ms, stop_ms)
        print(f"spec_to_allure: wrote {passed} passed, {failed} failed scenario results")
        if passed + failed == 0:
            print("spec_to_allure: error: no scenario lines parsed from spec log", file=sys.stderr)
            return 1
        return 1 if failed > 0 else 0

    if args.suite:
        status = "passed" if args.exit_code == 0 else "failed"
        _write_result(
            args.out,
            name=args.suite,
            full_name=f"loyly.auxiliary/{args.suite}",
            status=status,
            framework="loyly-clj",
            suite="loyly.auxiliary",
            req_id=None,
            message=args.message or None,
            start_ms=start_ms,
            stop_ms=stop_ms,
        )
        return 0

    parser.error("provide either --spec-log or --suite")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
