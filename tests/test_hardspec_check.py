"""Tests for tools/hardspec_check.py against the example and the fixtures."""

from __future__ import annotations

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


def test_example_passes_without_findings():
    report, stats = hc.run(EXAMPLE)
    assert report.findings == []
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
    assert report.findings == []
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
