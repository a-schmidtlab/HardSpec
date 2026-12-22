"""Tests for tools/hardspec_check.py against the example and the fixtures."""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import hardspec_check as hc  # noqa: E402

EXAMPLE = ROOT / "examples" / "minimal-project"
BROKEN = ROOT / "tests" / "fixtures" / "broken-project"
GERMAN = ROOT / "tests" / "fixtures" / "german-project"
DE_CONFIG = ROOT / "examples" / "hardspec-de.toml"
SCRIPT = ROOT / "tools" / "hardspec_check.py"


def _codes(report: hc.Report) -> list[tuple[str, str, str]]:
    return sorted((f.severity, f.code, f.where) for f in report.findings)


def test_example_passes_and_names_its_gaps():
    report, stats = hc.run(EXAMPLE)
    assert report.errors == [] and report.warnings == []
    assert {f.code for f in report.gaps} == {"connection-open", "assumption-open", "release-open"}
    assert stats["parts"] == 8
    assert stats["requirements"] == 10
    assert stats["verifications"] == 5
    assert stats["decisions"] == 3
    assert stats["interfaces"] == 2


def test_example_exit_code_zero():
    proc = subprocess.run([sys.executable, str(SCRIPT), str(EXAMPLE)], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stdout
    assert "result: PASS" in proc.stdout


def test_broken_project_expected_findings():
    report, _ = hc.run(BROKEN)
    expected = []
    for line in (BROKEN / "expected-findings.txt").read_text(encoding="utf-8").splitlines():
        severity, code, where = line.split()
        expected.append((severity, code, where))
    assert _codes(report) == sorted(expected)


def test_broken_project_exit_code_one():
    proc = subprocess.run([sys.executable, str(SCRIPT), str(BROKEN)], capture_output=True, text=True)
    assert proc.returncode == 1
    assert "result: FAIL" in proc.stdout


def test_german_configuration():
    report, stats = hc.run(GERMAN, DE_CONFIG)
    assert [f.code for f in report.findings] == ["connections-not-configured"]
    assert stats["levels"] == {"S": 2, "T": 1}


def test_strict_turns_warnings_into_failure(tmp_path):
    project = tmp_path / "p"
    shutil.copytree(EXAMPLE, project)
    fs = project / "docs" / "function-structure.md"
    fs.write_text(fs.read_text(encoding="utf-8").replace("REQ-05", "mass"), encoding="utf-8")
    assert hc.main([str(project)]) == 0
    assert hc.main([str(project), "--strict"]) == 1


def test_superseded_adr_needs_existing_successor(tmp_path):
    project = tmp_path / "p"
    shutil.copytree(EXAMPLE, project)
    (project / "decisions" / "ADR-003-enclosure-milled-polycarbonate.md").unlink()
    report, _ = hc.run(project)
    codes = {f.code for f in report.errors}
    assert "adr-superseded" in codes


def test_interface_index_mismatch_is_a_warning(tmp_path):
    project = tmp_path / "p"
    shutil.copytree(EXAMPLE, project)
    idx = project / "interfaces" / "README.md"
    idx.write_text(idx.read_text(encoding="utf-8").replace("| 2.0 |", "| 1.0 |"), encoding="utf-8")
    report, _ = hc.run(project)
    assert [f.code for f in report.warnings] == ["if-index"]
    assert report.errors == []


@pytest.mark.parametrize(
    ("cell", "ok"),
    [
        ("datasheet", True),
        ("model; position: assumption", True),
        ("decided (ADR-003)", True),
        ("guess", False),
        ("datasheet / estimate", False),
    ],
)
def test_confidence_parts(cell, ok):
    allowed = {x.lower() for x in hc.DEFAULTS["values"]["confidence"]}
    parts = hc._confidence_parts(cell)
    assert all(hc._part_ok(p, allowed) for p in parts) is ok


def test_tables_inside_code_blocks_are_ignored(tmp_path):
    md = tmp_path / "t.md"
    md.write_text("```\n| ID | X |\n|---|---|\n| REQ-01 | a |\n```\n\n| ID | Y |\n|---|---|\n| REQ-02 | b |\n", encoding="utf-8")
    tables = hc.read_tables(md)
    assert len(tables) == 1
    assert tables[0][1][0].cells["ID"] == "REQ-02"


def test_missing_project_files(tmp_path):
    report, _ = hc.run(tmp_path)
    assert {f.code for f in report.errors} == {"missing-file"}


# One built-in fault per rule: the unchanged example passes, the changed one must be reported.
@pytest.mark.parametrize(
    ("file", "old", "new", "code"),
    [
        ("cad/connections.json", '"PCB_screws"\n', '"PCB_screws",\n    "Sensor_bracket"\n', "part-not-connected"),
        ("cad/connections.json", '"parts": [', '"parts": [\n    "Left", ', "part-not-connected"),
        ("cad/connections.json", '"ok": true', '"ok": false', "connection-failed"),
        ("cad/connections.json", '"check": "2 x M2.5 in inserts, engagement 4 mm",', '"check": "ribbon cable", "holds": false,', "part-not-connected"),
        ("open-connections.md", "| Cable |", "| Wire |", "part-not-connected"),
        ("verification-plan.md", "wall set to 2.5 mm and groove depth to 2.4 mm: both reported (commit 3f2a9c1)", "–", "no-countertest"),
        ("requirements.md", "| VER-01 | met in model |", "| VER-01 | verified |", "status-evidence"),
        ("requirements.md", "| VER-03 | in progress |", "| VER-03 | met in model |", "status-evidence"),
        ("requirements.md", "| VER-05 | verified |", "| VER-05 | fine |", "invalid-status"),
        ("assumptions.md", "designer, thermocouple on the converter", "–", "assumption-incomplete"),
        ("assumptions.md", "| with VER-04 (G4) | open |", "| with VER-04 (G4) | refuted |", "assumption-refuted"),
        ("releases.md", "from above, after the PCB", "?", "release-incomplete"),
        ("releases.md", "| owner | 2026-03-02 | released |", "| – | 2026-03-02 | released |", "release-incomplete"),
    ],
)
def test_built_in_fault_is_found(tmp_path, file, old, new, code):
    project = tmp_path / "p"
    shutil.copytree(EXAMPLE, project)
    path = project / file
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new), encoding="utf-8")
    report, _ = hc.run(project)
    assert code in {f.code for f in report.errors}


def test_open_countertest_is_a_known_gap(tmp_path):
    project = tmp_path / "p"
    shutil.copytree(EXAMPLE, project)
    plan = project / "verification-plan.md"
    plan.write_text(plan.read_text(encoding="utf-8").replace("PETG print with porous groove floor: found, drop 180 mbar", "open"), encoding="utf-8")
    report, _ = hc.run(project)
    assert report.errors == []
    assert "countertest-open" in {f.code for f in report.gaps}
    assert hc.main([str(project), "--strict"]) == 0


def test_changed_model_makes_the_export_stale(tmp_path):
    project = tmp_path / "p"
    shutil.copytree(EXAMPLE, project)
    source = project / "cad" / "params.py"
    source.write_text("WALL = 3.5\n", encoding="utf-8")
    export = project / "cad" / "connections.json"
    data = json.loads(export.read_text(encoding="utf-8"))
    data["sources"] = {"cad/params.py": hashlib.sha256(source.read_bytes()).hexdigest()}
    export.write_text(json.dumps(data), encoding="utf-8")
    assert hc.run(project)[0].warnings == []
    source.write_text("WALL = 3.0\n", encoding="utf-8")
    assert [f.code for f in hc.run(project)[0].warnings] == ["connections-stale"]


def test_damaged_export_is_an_error(tmp_path):
    project = tmp_path / "p"
    shutil.copytree(EXAMPLE, project)
    (project / "cad" / "connections.json").write_text("{}", encoding="utf-8")
    assert "connections-format" in {f.code for f in hc.run(project)[0].errors}


@pytest.mark.parametrize(
    ("cell", "state"),
    [("yes", "yes"), ("yes (commit 1a2b)", "yes"), ("model yes, test open", "model"), ("no", "no"), ("–", "open"), ("not yet", None), ("looks good", None)],
)
def test_passed_cell(cell, state):
    assert hc._passed(cell, hc.DEFAULTS) == state
