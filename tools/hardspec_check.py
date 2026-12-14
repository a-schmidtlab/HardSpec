#!/usr/bin/env python3
"""hardspec_check: consistency checker for HardSpec projects.

Reads the plain-text artifacts of a HardSpec project (Markdown tables and files)
and reports traceability and format errors:

- every requirement names at least one verification ID (unless its status is "open")
- every verification names existing requirements
- parent IDs exist, levels and confidence levels come from the allowed lists
- no duplicate IDs
- ADR file names are numbered without gaps and every ADR has a status
- interface documents carry a version x.y and a change history

Configuration: ``hardspec.toml`` in the project folder (optional; defaults below).
Exit code: 0 = no errors, 1 = errors found, 2 = usage or configuration problem.

Standard library only. Python >= 3.11 (tomllib); on Python 3.10 the package
``tomli`` is used if installed, otherwise only the built-in defaults are available.
"""

from __future__ import annotations

import argparse
import copy
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

__version__ = "0.1.0"

try:  # Python >= 3.11
    import tomllib as _toml
except ModuleNotFoundError:  # pragma: no cover - Python 3.10
    try:
        import tomli as _toml  # type: ignore[no-redef]
    except ModuleNotFoundError:
        _toml = None

# --------------------------------------------------------------------------- defaults

DEFAULTS: dict = {
    "prefixes": {
        "requirement": "REQ",
        "verification": "VER",
        "decision": "ADR",
        "interface": "IF",
    },
    "paths": {
        "requirements": "requirements.md",
        "verification": "verification-plan.md",
        "decisions": "decisions",
        "interfaces": "interfaces",
        "interfaces_index": "interfaces/README.md",
        "functions": "docs/function-structure.md",
    },
    "columns": {
        # each entry: list of accepted header names (case-insensitive)
        "req_id": ["ID"],
        "req_level": ["Level"],
        "req_parent": ["Parent"],
        "req_confidence": ["Confidence"],
        "req_verification": ["Verification"],
        "req_status": ["Status"],
        "ver_id": ["ID"],
        "ver_requirements": ["Requirements"],
        "index_id": ["ID"],
        "index_version": ["Version"],
    },
    "values": {
        "levels": ["S", "SS", "C"],
        "top_level": "S",
        "confidence": ["measured", "model", "datasheet", "assumption", "decided", "open"],
        "open_status": ["open"],
        "no_parent": ["", "-", "\u2013", "\u2014", "none", "n/a"],
        "external_prefixes": [],
        "adr_status": ["proposed", "accepted", "superseded", "rejected", "deprecated"],
        "adr_superseded": ["superseded"],
    },
    "interfaces": {
        "version_field": ["Version"],
        "history_heading": ["Change history"],
    },
    "checks": {
        "backlinks": True,  # requirement <-> verification lists agree (warning)
        "functions": True,  # every requirement appears in the function structure (warning)
        "interfaces_index": True,  # index version equals document version (warning)
    },
}


def _merge(base: dict, extra: dict) -> dict:
    out = copy.deepcopy(base)
    for key, value in extra.items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = _merge(out[key], value)
        else:
            out[key] = value
    return out


def _as_list(value) -> list[str]:
    if isinstance(value, str):
        return [value]
    return list(value)


def load_config(project: Path, config_path: Path | None) -> tuple[dict, str]:
    path = config_path if config_path else project / "hardspec.toml"
    if not path.exists():
        if config_path:
            raise SystemExit(f"hardspec_check: configuration file not found: {path}")
        return copy.deepcopy(DEFAULTS), "built-in defaults"
    if _toml is None:
        raise SystemExit("hardspec_check: reading hardspec.toml needs Python >= 3.11 or the package 'tomli'")
    with path.open("rb") as fh:
        user = _toml.load(fh)
    cfg = _merge(DEFAULTS, user)
    for key in DEFAULTS["columns"]:
        cfg["columns"][key] = _as_list(cfg["columns"][key])
    for key in ("version_field", "history_heading"):
        cfg["interfaces"][key] = _as_list(cfg["interfaces"][key])
    return cfg, str(path)


# --------------------------------------------------------------------------- findings


@dataclass
class Finding:
    severity: str  # "ERROR" or "WARN"
    code: str
    where: str
    message: str

    def __str__(self) -> str:
        return f"{self.severity:5} {self.where}  [{self.code}] {self.message}"


@dataclass
class Report:
    findings: list[Finding] = field(default_factory=list)

    def error(self, code: str, where: str, message: str) -> None:
        self.findings.append(Finding("ERROR", code, where, message))

    def warn(self, code: str, where: str, message: str) -> None:
        self.findings.append(Finding("WARN", code, where, message))

    @property
    def errors(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "ERROR"]

    @property
    def warnings(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "WARN"]


# --------------------------------------------------------------------------- markdown helpers


@dataclass
class Row:
    line: int
    cells: dict[str, str]


def _split_row(line: str) -> list[str]:
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    parts = re.split(r"(?<!\\)\|", body)
    return [p.strip().replace("\\|", "|") for p in parts]


def _is_separator(cells: list[str]) -> bool:
    return bool(cells) and all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c) and any(cells)


def read_tables(path: Path) -> list[tuple[list[str], list[Row]]]:
    """Return all Markdown tables of a file as (header, rows)."""
    tables: list[tuple[list[str], list[Row]]] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    i = 0
    in_code = False
    while i < len(lines):
        stripped = lines[i].strip()
        if stripped.startswith("```"):
            in_code = not in_code
            i += 1
            continue
        if not in_code and stripped.startswith("|") and i + 1 < len(lines):
            header = _split_row(lines[i])
            sep = _split_row(lines[i + 1])
            if _is_separator(sep):
                rows: list[Row] = []
                j = i + 2
                while j < len(lines) and lines[j].strip().startswith("|"):
                    cells = _split_row(lines[j])
                    rows.append(Row(j + 1, {h: (cells[k] if k < len(cells) else "") for k, h in enumerate(header)}))
                    j += 1
                tables.append((header, rows))
                i = j
                continue
        i += 1
    return tables


def _clean(text: str) -> str:
    return text.replace("**", "").replace("`", "").strip()


def _col(header: list[str], names: list[str]) -> str | None:
    wanted = {n.lower() for n in names}
    for h in header:
        if _clean(h).lower() in wanted:
            return h
    return None


def id_pattern(prefix: str) -> re.Pattern:
    return re.compile(rf"(?<![\w:/-]){re.escape(prefix)}-\d+(?:\.\d+)*")


# --------------------------------------------------------------------------- checks


@dataclass
class Requirement:
    rid: str
    level: str
    parent: str
    confidence: str
    verification: list[str]
    status: str
    where: str


def parse_requirements(project: Path, cfg: dict, rep: Report) -> dict[str, Requirement]:
    path = project / cfg["paths"]["requirements"]
    rel = cfg["paths"]["requirements"]
    if not path.exists():
        rep.error("missing-file", rel, "requirements file not found")
        return {}
    c = cfg["columns"]
    req_re = id_pattern(cfg["prefixes"]["requirement"])
    ver_re = id_pattern(cfg["prefixes"]["verification"])
    out: dict[str, Requirement] = {}
    found_table = False
    for header, rows in read_tables(path):
        col_id = _col(header, c["req_id"])
        col_ver = _col(header, c["req_verification"])
        if not col_id or not col_ver:
            continue
        found_table = True
        col_level = _col(header, c["req_level"])
        col_parent = _col(header, c["req_parent"])
        col_conf = _col(header, c["req_confidence"])
        col_status = _col(header, c["req_status"])
        for row in rows:
            m = req_re.match(_clean(row.cells[col_id]))
            if not m:
                continue
            rid = m.group(0)
            where = f"{rel}:{row.line}"
            if rid in out:
                rep.error("duplicate-id", where, f"{rid} already defined at {out[rid].where}")
                continue
            get = lambda col: _clean(row.cells[col]) if col else ""  # noqa: E731
            out[rid] = Requirement(
                rid=rid,
                level=get(col_level),
                parent=get(col_parent),
                confidence=get(col_conf),
                verification=ver_re.findall(get(col_ver)),
                status=get(col_status),
                where=where,
            )
    if not found_table:
        rep.error("missing-table", rel, "no requirements table with ID and verification columns found")
    return out


def parse_verifications(project: Path, cfg: dict, rep: Report) -> dict[str, tuple[list[str], str]]:
    path = project / cfg["paths"]["verification"]
    rel = cfg["paths"]["verification"]
    if not path.exists():
        rep.error("missing-file", rel, "verification plan not found")
        return {}
    c = cfg["columns"]
    req_re = id_pattern(cfg["prefixes"]["requirement"])
    ver_re = id_pattern(cfg["prefixes"]["verification"])
    out: dict[str, tuple[list[str], str]] = {}
    found_table = False
    for header, rows in read_tables(path):
        col_id = _col(header, c["ver_id"])
        col_req = _col(header, c["ver_requirements"])
        if not col_id or not col_req:
            continue
        found_table = True
        for row in rows:
            m = ver_re.match(_clean(row.cells[col_id]))
            if not m:
                continue
            vid = m.group(0)
            where = f"{rel}:{row.line}"
            if vid in out:
                rep.error("duplicate-id", where, f"{vid} already defined at {out[vid][1]}")
                continue
            out[vid] = (req_re.findall(_clean(row.cells[col_req])), where)
    if not found_table:
        rep.error("missing-table", rel, "no verification table with ID and requirements columns found")
    return out


def _confidence_parts(text: str) -> list[str]:
    """Split a confidence cell into parts; qualifiers in brackets are dropped.

    'datasheet; position: assumption' -> ['datasheet', 'position: assumption']
    """
    text = re.sub(r"\([^)]*\)|\[[^\]]*\]", " ", text)
    parts = re.split(r"[,;+]|\s/\s|\band\b|\bund\b", text)
    return [p.strip().strip("*").strip() for p in parts if p.strip().strip("*").strip()]


def _part_ok(part: str, allowed: set[str]) -> bool:
    words = {w.lower() for w in re.findall(r"[\w-]+", part)}
    return bool(words & allowed)


def check_requirements(reqs: dict[str, Requirement], vers: dict, cfg: dict, rep: Report) -> None:
    v = cfg["values"]
    levels = {lvl.lower() for lvl in v["levels"]}
    top = v["top_level"].lower()
    conf_allowed = {x.lower() for x in v["confidence"]}
    open_status = [s.lower() for s in v["open_status"]]
    no_parent = {s.lower() for s in v["no_parent"]}
    external = v["external_prefixes"]
    for r in reqs.values():
        level = r.level.split()[0].lower() if r.level else ""
        if level not in levels:
            rep.error("invalid-level", r.where, f"{r.rid}: level '{r.level}' not in {v['levels']}")
        parent = r.parent.strip()
        if parent.lower() in no_parent:
            if level in levels and level != top:
                rep.error("missing-parent", r.where, f"{r.rid}: level {r.level} needs a parent ID")
        elif any(parent.startswith(p) for p in external):
            pass
        else:
            pid = id_pattern(cfg["prefixes"]["requirement"]).search(parent)
            if not pid:
                rep.error("unknown-parent", r.where, f"{r.rid}: parent '{parent}' is not a requirement ID")
            elif pid.group(0) not in reqs:
                rep.error("unknown-parent", r.where, f"{r.rid}: parent {pid.group(0)} does not exist")
            elif pid.group(0) == r.rid:
                rep.error("unknown-parent", r.where, f"{r.rid}: is its own parent")
            elif level == top:
                rep.warn("top-level-parent", r.where, f"{r.rid}: level {r.level} has parent {pid.group(0)}")
        parts = _confidence_parts(r.confidence)
        if not parts:
            rep.error("missing-confidence", r.where, f"{r.rid}: no confidence level")
        for part in parts:
            if not _part_ok(part, conf_allowed):
                rep.error("invalid-confidence", r.where, f"{r.rid}: '{part}' names none of {v['confidence']}")
        is_open = any(r.status.lower().startswith(s) for s in open_status)
        if not r.verification and not is_open:
            rep.error("missing-verification", r.where, f"{r.rid}: no verification ID and status is not open")
        for vid in r.verification:
            if vid not in vers:
                rep.error("unknown-verification", r.where, f"{r.rid}: verification {vid} does not exist")
            elif cfg["checks"]["backlinks"] and r.rid not in vers[vid][0]:
                rep.warn("backlink", r.where, f"{r.rid} names {vid}, but {vid} does not list {r.rid}")


def check_verifications(vers: dict, reqs: dict[str, Requirement], cfg: dict, rep: Report) -> None:
    for vid, (rids, where) in vers.items():
        if not rids:
            rep.error("no-requirements", where, f"{vid}: names no requirement")
        for rid in rids:
            if rid not in reqs:
                rep.error("unknown-requirement", where, f"{vid}: requirement {rid} does not exist")
            elif cfg["checks"]["backlinks"] and vid not in reqs[rid].verification:
                rep.warn("backlink", where, f"{vid} lists {rid}, but {rid} does not name {vid}")


def _field_value(text: str, names: list[str]) -> str | None:
    for name in names:
        n = re.escape(name)
        for pat in (
            rf"(?im)^\s*\|\s*\**{n}\**\s*\|\s*(?P<v>[^|]*)\|",  # | Version | 1.2 |
            rf"(?im)^\s*(?:[-*]\s+)?\**{n}\s*:\s*\**\s*(?P<v>.+)$",  # - **Version:** 1.2
            rf"(?im)^\s*(?:[-*]\s+)?\**{n}\**\s*:\s*(?P<v>.+)$",  # **Version**: 1.2
        ):
            m = re.search(pat, text)
            if m:
                return _clean(m.group("v"))
    return None


def check_decisions(project: Path, cfg: dict, rep: Report) -> int:
    rel = cfg["paths"]["decisions"]
    folder = project / rel
    if not folder.is_dir():
        rep.error("missing-file", rel, "decisions folder not found")
        return 0
    prefix = cfg["prefixes"]["decision"]
    name_re = re.compile(rf"^{re.escape(prefix)}-(\d{{3}})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
    statuses = [s.lower() for s in cfg["values"]["adr_status"]]
    superseded = [s.lower() for s in cfg["values"]["adr_superseded"]]
    adr_re = id_pattern(prefix)
    numbers: dict[int, str] = {}
    texts: dict[str, tuple[str, str]] = {}
    for path in sorted(folder.glob(f"{prefix}-*")):
        where = f"{rel}/{path.name}"
        m = name_re.match(path.name)
        if not m:
            rep.error("adr-filename", where, f"file name does not match {prefix}-NNN-short-title.md")
            continue
        num = int(m.group(1))
        if num in numbers:
            rep.error("duplicate-id", where, f"{prefix}-{num:03d} also used by {numbers[num]}")
            continue
        numbers[num] = path.name
        texts[f"{prefix}-{num:03d}"] = (path.read_text(encoding="utf-8"), where)
    if numbers:
        expected = set(range(1, max(numbers) + 1))
        missing = sorted(expected - set(numbers))
        if missing:
            rep.error("adr-sequence", rel, "numbering has gaps: " + ", ".join(f"{prefix}-{n:03d}" for n in missing))
    for adr_id, (text, where) in texts.items():
        status = _field_value(text, ["Status"])
        if not status:
            rep.error("adr-status", where, f"{adr_id}: no status field")
            continue
        low = status.lower()
        if not any(low.startswith(s) for s in statuses):
            rep.error("adr-status", where, f"{adr_id}: status '{status[:40]}' not in {cfg['values']['adr_status']}")
        if any(low.startswith(s) for s in superseded):
            targets = [t for t in adr_re.findall(status) if t != adr_id]
            if not targets:
                rep.error("adr-superseded", where, f"{adr_id}: superseded, but no successor named in the status")
            for t in targets:
                if t not in texts:
                    rep.error("adr-superseded", where, f"{adr_id}: successor {t} does not exist")
    return len(texts)


def check_interfaces(project: Path, cfg: dict, rep: Report) -> int:
    rel = cfg["paths"]["interfaces"]
    folder = project / rel
    if not folder.is_dir():
        rep.error("missing-file", rel, "interfaces folder not found")
        return 0
    prefix = cfg["prefixes"]["interface"]
    name_re = re.compile(rf"^({re.escape(prefix)}-\d{{2,3}})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
    versions: dict[str, tuple[str, str]] = {}
    heads = [h.lower() for h in cfg["interfaces"]["history_heading"]]
    for path in sorted(folder.glob(f"{prefix}-*")):
        where = f"{rel}/{path.name}"
        m = name_re.match(path.name)
        if not m:
            rep.error("if-filename", where, f"file name does not match {prefix}-NN-short-title.md")
            continue
        if_id = m.group(1)
        if if_id in versions:
            rep.error("duplicate-id", where, f"{if_id} also used by {versions[if_id][1]}")
            continue
        text = path.read_text(encoding="utf-8")
        value = _field_value(text, cfg["interfaces"]["version_field"])
        vm = re.match(r"v?(\d+\.\d+)\b", value or "")
        if not vm:
            rep.error("if-version", where, f"{if_id}: no version x.y found")
        versions[if_id] = (vm.group(1) if vm else "", where)
        has_history = any(
            line.lstrip().startswith("#") and any(h in line.lower() for h in heads) for line in text.splitlines()
        )
        if not has_history:
            rep.error("if-history", where, f"{if_id}: no change history section ({', '.join(cfg['interfaces']['history_heading'])})")
    index = project / cfg["paths"]["interfaces_index"]
    if cfg["checks"]["interfaces_index"] and index.exists():
        if_re = id_pattern(prefix)
        c = cfg["columns"]
        listed: set[str] = set()
        for header, rows in read_tables(index):
            col_id, col_ver = _col(header, c["index_id"]), _col(header, c["index_version"])
            if not col_id or not col_ver:
                continue
            for row in rows:
                m = if_re.search(_clean(row.cells[col_id]))
                if not m:
                    continue
                listed.add(m.group(0))
                doc = versions.get(m.group(0))
                ver = _clean(row.cells[col_ver])
                where = f"{cfg['paths']['interfaces_index']}:{row.line}"
                if doc is None:
                    rep.warn("if-index", where, f"{m.group(0)} listed in the index, but no document exists")
                elif doc[0] and ver != doc[0]:
                    rep.warn("if-index", where, f"{m.group(0)}: index says {ver}, document says {doc[0]}")
        for if_id in sorted(set(versions) - listed):
            rep.warn("if-index", cfg["paths"]["interfaces_index"], f"{if_id} missing from the index")
    return len(versions)


def check_functions(project: Path, reqs: dict[str, Requirement], cfg: dict, rep: Report) -> None:
    rel = cfg["paths"].get("functions")
    if not cfg["checks"]["functions"] or not rel:
        return
    path = project / rel
    if not path.exists():
        rep.warn("missing-file", rel, "function structure not found; requirement-to-function check skipped")
        return
    mentioned = set(id_pattern(cfg["prefixes"]["requirement"]).findall(path.read_text(encoding="utf-8")))
    for r in reqs.values():
        if r.rid not in mentioned:
            rep.warn("no-function", r.where, f"{r.rid} is not mentioned in {rel} (function or gap list)")


# --------------------------------------------------------------------------- main


def run(project: Path, config: Path | None = None) -> tuple[Report, dict]:
    cfg, cfg_source = load_config(project, config)
    rep = Report()
    reqs = parse_requirements(project, cfg, rep)
    vers = parse_verifications(project, cfg, rep)
    check_requirements(reqs, vers, cfg, rep)
    check_verifications(vers, reqs, cfg, rep)
    n_adr = check_decisions(project, cfg, rep)
    n_if = check_interfaces(project, cfg, rep)
    check_functions(project, reqs, cfg, rep)
    levels: dict[str, int] = {}
    for r in reqs.values():
        key = r.level.split()[0] if r.level else "?"
        levels[key] = levels.get(key, 0) + 1
    stats = {
        "config": cfg_source,
        "requirements": len(reqs),
        "levels": levels,
        "verifications": len(vers),
        "decisions": n_adr,
        "interfaces": n_if,
    }
    return rep, stats


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Check a HardSpec project for traceability and format errors.")
    ap.add_argument("project", nargs="?", default=".", help="project folder (default: current folder)")
    ap.add_argument("-c", "--config", type=Path, help="configuration file (default: <project>/hardspec.toml)")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    ap.add_argument("-q", "--quiet", action="store_true", help="print the summary only")
    ap.add_argument("--version", action="version", version=f"hardspec_check {__version__}")
    args = ap.parse_args(argv)
    project = Path(args.project)
    if not project.is_dir():
        print(f"hardspec_check: not a folder: {project}", file=sys.stderr)
        return 2
    try:
        rep, stats = run(project, args.config)
    except SystemExit as exc:
        print(exc, file=sys.stderr)
        return 2
    lv = ", ".join(f"{k} {v}" for k, v in sorted(stats["levels"].items()))
    print(f"hardspec_check {__version__}: {project}")
    print(f"config: {stats['config']}")
    print(
        f"requirements {stats['requirements']} ({lv}), verifications {stats['verifications']}, "
        f"decisions {stats['decisions']}, interfaces {stats['interfaces']}"
    )
    if not args.quiet:
        for f in rep.findings:
            print(f)
    n_err, n_warn = len(rep.errors), len(rep.warnings)
    failed = n_err > 0 or (args.strict and n_warn > 0)
    print(f"result: {'FAIL' if failed else 'PASS'} ({n_err} errors, {n_warn} warnings)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
