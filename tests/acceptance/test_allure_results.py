"""Acceptance test for item-03-001 (.pi/spec/test_evidence/spec.feature):
reading Allure results, so that a result RDM cannot read is never counted as
a pass.

Over the real Allure reader, release gate and verify command. Skips cleanly
if allure-pytest is not installed.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from rdm.evidence import allure as allure_ingest
from rdm.release.gate import REQUIREMENT_FAILED, UNREADABLE_RESULT, run_release_gate
from rdm.release.verify import verify_command
from tests.util import write_allure_result as _allure_result

allure = pytest.importorskip("allure")

from tests.acceptance.evidence import attach, verification_step  # noqa: E402
from tests.acceptance.test_user_needs import _approved_dhf  # noqa: E402


@allure.tag("item-03-001")
@allure.label("output", "rdm/evidence/allure.py")
def test_a_result_that_cannot_be_read_is_never_a_pass(tmp_path: Path) -> None:
    """item-03-001: what cannot be read blocks release and is named by verify;
    a byte-order mark is read; a failed step fails its run; a run tagged with
    an id no requirement has is warned about."""
    dhf = _approved_dhf(tmp_path, ["Release"])
    results = tmp_path / "allure"
    with verification_step("a readable passing result verifies its requirement: the baseline each case spoils"):
        _allure_result(results, "a", "passed", "item-01-001")
        assert run_release_gate(dhf, results).passed
    with verification_step("a result file that cannot be read blocks: it could hold a failed run"):
        for bad in ('{"status": "failed", "labels": [{"name": "tag", "value": "item-01-001"', "[]"):
            (results / "b-result.json").write_text(bad)
            gate = run_release_gate(dhf, results)
            attach("release gate blocking", gate.blocking)
            assert not gate.passed and any(e.name == UNREADABLE_RESULT for e in gate.events)
        (results / "b-result.json").write_bytes(b'{"name": "\xff"}')
        assert not run_release_gate(dhf, results).passed
    with verification_step("a result with a byte-order mark is read, and its failed run counts"):
        failed = '{"status": "failed", "labels": [{"name": "tag", "value": "item-01-001"}]}'
        (results / "b-result.json").write_text("\ufeff" + failed)
        gate = run_release_gate(dhf, results)
        assert not gate.passed and [e.name for e in gate.events if e.blocking] == [REQUIREMENT_FAILED]
    with verification_step("a result that could hold a failed run is unreadable: a status Allure does not write, "
                           "labels that are not name and value text, a symbolic link, JSON nested too deep"):
        story = [{"name": "tag", "value": "item-01-001"}]
        cases = {"capital-status": {"status": "Failed", "labels": story}, "no-status": {"labels": story},
                 "null-status": {"status": None, "labels": story},
                 "labels-text": {"status": "failed", "labels": "tag=item-01-001"},
                 "tag-list": {"status": "failed", "labels": [{"name": "tag", "value": ["item-01-001"]}]}}
        for name, data in cases.items():
            case = tmp_path / f"unreadable-{name}"
            _allure_result(case, "a", "passed", "item-01-001")
            (case / "b-result.json").write_text(json.dumps(data))
            gate = run_release_gate(dhf, case)
            attach(f"{name} blocking", gate.blocking)
            assert [e.name for e in gate.events if e.blocking] == [UNREADABLE_RESULT], (name, gate.blocking)
        case = tmp_path / "unreadable-link"
        _allure_result(case, "a", "passed", "item-01-001")
        (tmp_path / "elsewhere.json").write_text(json.dumps({"status": "passed", "labels": story}))
        (case / "b-result.json").symlink_to(tmp_path / "elsewhere.json")
        assert [e.name for e in run_release_gate(dhf, case).events if e.blocking] == [UNREADABLE_RESULT]
        case = tmp_path / "unreadable-deep"
        _allure_result(case, "a", "passed", "item-01-001")
        (case / "b-result.json").write_text("[" * 100000 + "]" * 100000)
        assert [e.name for e in run_release_gate(dhf, case).events if e.blocking] == [UNREADABLE_RESULT]
    with verification_step("a run tagged with a mistyped id is an orphan warning, never silence"):
        case = tmp_path / "mistyped"
        _allure_result(case, "a", "passed", "item-01-001")
        mistyped = ("Item-01-001", "item_01_001", "item\u201301-001", "item-01-777")
        for i, tag in enumerate(mistyped):
            _allure_result(case, f"m{i}", "failed", tag)
        gate = run_release_gate(dhf, case)
        attach("warnings", gate.warnings)
        assert gate.passed, gate.blocking
        assert {f"Allure result tag {tag} matches no requirement" for tag in mistyped} <= set(gate.warnings), \
            gate.warnings


    with verification_step("a run whose step failed or broke has failed, though the run says passed"):
        stepped = tmp_path / "allure-steps"
        stepped.mkdir()
        for name, status in (("s", "failed"), ("t", "broken")):
            (stepped / f"{name}-result.json").write_text(json.dumps(
                {"name": name, "status": "passed",
                 "labels": [{"name": "tag", "value": f"item-09-00{1 if name == 's' else 2}"}],
                 "steps": [{"name": "outer", "status": "passed", "steps": [{"name": "inner", "status": status}]}]}))
        report = allure_ingest.reconcile({"item-09-001", "item-09-002"}, stepped)
        assert report.failed == ["item-09-001", "item-09-002"], report.by_id

    with verification_step("verify names a result file it cannot read, and exits non-zero, as the gate blocks"):
        (results / "x-result.json").write_text('{"status": "failed", "labels": [')
        out_file = tmp_path / "verification.yml"
        assert verify_command(dhf, results, out_file) == 1
        data = yaml.safe_load(out_file.read_text())
        assert data["unreadable"] == ["x-result.json"]


@allure.tag("item-03-004")
@allure.label("output", "examples/loyly-clj-harness/bridge/spec_to_allure.py")
def test_loyly_clj_spec_bridge_emits_allure_results(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """item-03-004: the loyly-clj spec bridge maps passed/failed scenario lines
    and untagged auxiliary suites into readable Allure results carrying commit
    and worktree labels."""
    import subprocess
    import sys

    repo_root = Path(__file__).resolve().parents[2]
    bridge = repo_root / "examples" / "loyly-clj-harness" / "bridge" / "spec_to_allure.py"
    log_file = tmp_path / "spec.log"
    log_file.write_text(
        "  ok    @cycle-001  Live check accepts pinned contract\n"
        "  FAIL  @cycle-002 (harness/specs/cycle.spec.feature:18): dirty commit\n",
        encoding="utf-8",
    )
    out_dir = tmp_path / "allure-out"
    env = {"ALLURE_COMMIT": "2491c71", "ALLURE_WORKTREE": "dirty"}
    for k, v in env.items():
        monkeypatch.setenv(k, v)

    with verification_step("convert passed and failed loyly-clj spec lines into Allure results"):
        proc = subprocess.run(
            [sys.executable, str(bridge), "--spec-log", str(log_file), "--out", str(out_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode == 1, (proc.returncode, proc.stdout, proc.stderr)
        report = allure_ingest.reconcile({"cycle-001", "cycle-002"}, out_dir)
        assert report.unreadable == []
        assert report.verified == ["cycle-001"], report.by_id
        assert report.failed == ["cycle-002"], report.by_id
        payloads = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(out_dir.glob("*-result.json"))]
        by_tag = {
            next(lb["value"] for lb in doc["labels"] if lb["name"] == "tag"): doc
            for doc in payloads
        }
        for req_id, expected_status in (("cycle-001", "passed"), ("cycle-002", "failed")):
            doc = by_tag[req_id]
            labels = {(lb["name"], lb["value"]) for lb in doc["labels"]}
            assert doc["status"] == expected_status
            assert ("commit", "2491c71") in labels
            assert ("worktree", "dirty") in labels
        assert "harness/specs/cycle.spec.feature:18: dirty commit" in by_tag["cycle-002"]["statusDetails"]["message"]
        passing_log = tmp_path / "passing.log"
        passing_log.write_text("  ok    @cycle-001  Live check accepts pinned contract\n", encoding="utf-8")
        passing_out = tmp_path / "allure-pass"
        pass_proc = subprocess.run(
            [sys.executable, str(bridge), "--spec-log", str(passing_log), "--out", str(passing_out)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert pass_proc.returncode == 0, (pass_proc.returncode, pass_proc.stderr)

    with verification_step("record untagged auxiliary suites without introducing orphan requirement tags"):
        aux_dir = tmp_path / "allure-aux"
        for suite_name, code in (("loyly-formal", "0"), ("loyly-analyze", "1")):
            proc = subprocess.run(
                [sys.executable, str(bridge), "--suite", suite_name, "--exit-code", code, "--out", str(aux_dir)],
                capture_output=True,
                text=True,
                check=False,
            )
            assert proc.returncode == 0, proc.stderr
        aux_docs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(aux_dir.glob("*-result.json"))]
        assert len(aux_docs) == 2
        statuses = {d["name"]: d["status"] for d in aux_docs}
        assert statuses == {"loyly-formal": "passed", "loyly-analyze": "failed"}
        for doc in aux_docs:
            assert not any(lb["name"] == "tag" for lb in doc["labels"])
        aux_report = allure_ingest.reconcile({"cycle-001"}, aux_dir)
        assert aux_report.unreadable == []
        assert aux_report.orphan_ids == []



