# Example: validating Löyly's `loyly-clj` + `pi-durable` harness (computer software validation)

[Löyly](https://github.com/scope-impact/loyly) is an agentic software factory:
its spec is the source of truth and implementations are regenerated from it.
Its `loyly-clj` + `pi-durable` harness (on the `master` / `loyly-clj` lineage)
publishes 53 stamped Gherkin requirements across two feature files
(`harness/specs/cycle.spec.feature` and
`harness/project/loyly/cycle.spec.feature`), verified by an executable spec
runner (`bin/loyly-clj spec`), a Malli formal examiner (`bin/loyly-clj formal`),
static analysis (`bin/loyly-clj analyze`), Node ClojureScript smoke tests
(`bin/loyly-clj node smoke`), TypeScript checks, and the legacy shell oracle
(`harness/check.sh`).

This example keeps the harness's design history file (`CSV-CLJ-001`) with RDM
**without changing Löyly**: Löyly remains RDM-unaware, and an external bridge
(`bridge/spec_to_allure.py`) translates each verified Gherkin scenario and
auxiliary suite into standard Allure results tagged with the exact Löyly commit.

| Path | Role |
|---|---|
| `../../loyly-clj/` | Local or CI checkout of Löyly (`master` / `loyly-clj` branch, gitignored in RDM) |
| `dhf/config.yml` | Custom `spec:` mapping reading Löyly's 53 stamped `@cycle-*`, `@formal-*`, `@loyly-cycle-*`, `@loyly-formal-*` scenarios |
| `dhf/documents/tool_validation.md` | **The final document** (`CSV-CLJ-001`, proposed): intended use, architecture, 12-risk register (`RISK-CLJ-001`..`RISK-CLJ-012`), whole spec with live verification table, AI analysis, assurance, record, Part 11 (`DC-001`), and change control |
| `dhf/documents/traceability_matrix.md` | Traceability matrix template rendered from `dhf/data/verification.yml` |
| `bridge/spec_to_allure.py` | External bridge converting `bin/loyly-clj spec` scenario results and auxiliary suites into Allure `*-result.json` files |
| `run-acceptance.sh` | Runs the full `loyly-clj` verification suite unchanged in an isolated copy and writes `dhf/allure-results/` |

## Run it

Needs Babashka (`bb`), Node.js 22+, Python 3.12+ (`uv`), and a clean Löyly
checkout at `../../loyly-clj` (or pass its path as the first argument):

```bash
cd examples/loyly-clj-harness
./run-acceptance.sh ../../loyly-clj
uv run rdm story verify --dhf dhf --allure-results dhf/allure-results -o dhf/data/verification.yml
uv run rdm story release-gate --dhf dhf --allure-results dhf/allure-results
uv run rdm gap csv_tool_validation dhf/documents/tool_validation.md
uv run rdm gap part11_document_control ../../dhf/documents/document_control.md
uv run rdm graph validate --dhf dhf --allure-results dhf/allure-results --checklist csv_tool_validation
uv run rdm story evidence-bundle --dhf dhf --allure-results dhf/allure-results -o release-evidence
uv run rdm render dhf/documents/tool_validation.md dhf/config.yml dhf/data/verification.yml > release-evidence/loyly-clj-tool-validation.md
```

## How the evidence gets out without touching Löyly

`run-acceptance.sh` copies the Löyly checkout to a temporary directory, captures
the exact commit SHA (`ALLURE_COMMIT`) and clean/dirty status (`ALLURE_WORKTREE`),
and invokes `bin/loyly-clj spec` unchanged. `bridge/spec_to_allure.py` parses
each `ok`/`FAIL` scenario line (`@cycle-NNN`, `@formal-NNN`, `@loyly-cycle-NNN`,
`@loyly-formal-NNN`) and writes one Allure result per scenario tagged with its
requirement ID and commit SHA, plus untagged suite-level Allure records for
`bin/loyly-clj formal`, `bin/loyly-clj analyze`, `npm run check`,
`bin/loyly-clj node smoke`, and `harness/check.sh`.

If Löyly adds an unstamped scenario, renames a tag, or fails a scenario, the
bridge records it faithfully and RDM's release gate blocks — it never passes
quietly.
