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
- a status claims no more than the results show ("met in model" and "verified" are separate)
- every passed verification has a counter-test: it has found a fault built in on purpose
- every part of the model hangs on a checked connection, or is listed as a gap
- every critical assumption says who checks it, when, and what fails if it is wrong
- a part is released only with the three release questions answered by a named person

Known gaps (counter-test open, connection not checked yet, assumption open, release pending)
are reported as INFO. They do not fail the check and are never hidden.

Configuration: ``hardspec.toml`` in the project folder (optional; defaults below).
Exit code: 0 = no errors, 1 = errors found, 2 = usage or configuration problem.

Standard library only. Python >= 3.11 (tomllib); on Python 3.10 the package
``tomli`` is used if installed, otherwise only the built-in defaults are available.
"""

from __future__ import annotations

import argparse
import copy
import fnmatch
import hashlib
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

__version__ = "0.2.0"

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
        "assumption": "ASM",
    },
    "paths": {
        "requirements": "requirements.md",
        "verification": "verification-plan.md",
        "decisions": "decisions",
        "interfaces": "interfaces",
        "interfaces_index": "interfaces/README.md",
        "functions": "docs/function-structure.md",
        "assumptions": "assumptions.md",
        "releases": "releases.md",
        # generated from the CAD model; "" = project without a parts model
        "connections": "",
        "connections_open": "open-connections.md",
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
        "ver_method": ["Method"],
        "ver_passed": ["Passed"],
        "ver_countertest": ["Counter-test"],
        "asm_id": ["ID"],
        "asm_related": ["Affects"],
        "asm_consequence": ["If wrong"],
        "asm_owner": ["Checked by"],
        "asm_when": ["Checked when"],
        "asm_status": ["Status"],
        "con_part": ["Part"],
        "con_reason": ["What is known"],
        "rel_part": ["Part"],
        "rel_state": ["Model state"],
        "rel_holds": ["What holds it?"],
        "rel_enters": ["How does it get in?"],
        "rel_yields": ["What gives way?"],
        "rel_by": ["Released by"],
        "rel_date": ["Date"],
        "rel_status": ["Status"],
        "index_id": ["ID"],
        "index_version": ["Version"],
    },
    "values": {
        "levels": ["S", "SS", "C"],
        "top_level": "S",
        "confidence": ["measured", "model", "datasheet", "assumption", "decided", "open"],
        "open_status": ["open"],
        "req_status": ["open", "in progress", "met in model", "verified", "rejected"],
        "model_status": ["met in model"],
        "verified_status": ["verified"],
        # the Passed cell starts with one of these
        "passed_yes": ["yes"],
        "passed_model": ["model yes"],  # model part passed, physical part still open
        "passed_no": ["no"],
        "passed_open": ["open"],
        # a passed verification with only these methods cannot make a requirement "verified"
        "model_methods": ["model", "analysis", "simulation"],
        "not_applicable": ["not applicable"],  # counter-test cell; a reason must follow
        "empty": ["", "-", "\u2013", "\u2014", "?", "tbd"],
        "asm_status": ["open", "confirmed", "refuted"],
        "asm_refuted": ["refuted"],
        "assumption_level": ["assumption"],
        "release_status": ["open", "released", "withdrawn"],
        "released": ["released"],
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
        "status_evidence": True,  # requirement status backed by verification results
        "countertests": True,  # passed verifications name the fault they have found
        "connections": True,  # every part of the model has a checked connection
        "assumptions": True,  # assumption register complete
        "releases": True,  # release list: three questions answered by a person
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
    severity: str  # "ERROR", "WARN" or "INFO" (known gap)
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

    def info(self, code: str, where: str, message: str) -> None:
        self.findings.append(Finding("INFO", code, where, message))

    @property
    def errors(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "ERROR"]

    @property
    def warnings(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "WARN"]

    @property
    def gaps(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "INFO"]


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


@dataclass
class Verification:
    requirements: list[str]
    where: str
    method: str = ""
    passed: str | None = None  # "yes", "model", "no", "open"; None = cell not understood
    countertest: str = ""


def _starts(text: str, options: list[str]) -> bool:
    """True if the cell starts with one of the options as a whole word."""
    low = text.lower()
    return any(re.match(rf"{re.escape(o.lower())}(?!\w)", low) for o in options)


def _empty(text: str, cfg: dict) -> bool:
    return text.strip().lower() in {e.lower() for e in cfg["values"]["empty"]}


def _passed(text: str, cfg: dict) -> str | None:
    v = cfg["values"]
    if _empty(text, cfg):
        return "open"
    for key, value in (("passed_model", "model"), ("passed_yes", "yes"), ("passed_no", "no"), ("passed_open", "open")):
        if _starts(text, v[key]):
            return value
    return None


def parse_verifications(project: Path, cfg: dict, rep: Report) -> dict[str, Verification]:
    path = project / cfg["paths"]["verification"]
    rel = cfg["paths"]["verification"]
    if not path.exists():
        rep.error("missing-file", rel, "verification plan not found")
        return {}
    c = cfg["columns"]
    req_re = id_pattern(cfg["prefixes"]["requirement"])
    ver_re = id_pattern(cfg["prefixes"]["verification"])
    out: dict[str, Verification] = {}
    found_table = False
    for header, rows in read_tables(path):
        col_id = _col(header, c["ver_id"])
        col_req = _col(header, c["ver_requirements"])
        if not col_id or not col_req:
            continue
        found_table = True
        others = [_col(header, c[k]) for k in ("ver_method", "ver_passed", "ver_countertest")]
        for row in rows:
            m = ver_re.match(_clean(row.cells[col_id]))
            if not m:
                continue
            vid = m.group(0)
            where = f"{rel}:{row.line}"
            if vid in out:
                rep.error("duplicate-id", where, f"{vid} already defined at {out[vid].where}")
                continue
            method, passed, counter = (_clean(row.cells[col]) if col else "" for col in others)
            state = _passed(passed, cfg)
            if state is None:
                rep.error("invalid-passed", where, f"{vid}: result '{passed[:40]}' is none of the allowed values")
            out[vid] = Verification(req_re.findall(_clean(row.cells[col_req])), where, method, state, counter)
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
            elif cfg["checks"]["backlinks"] and r.rid not in vers[vid].requirements:
                rep.warn("backlink", r.where, f"{r.rid} names {vid}, but {vid} does not list {r.rid}")


def check_verifications(vers: dict, reqs: dict[str, Requirement], cfg: dict, rep: Report) -> None:
    for vid, ver in vers.items():
        rids, where = ver.requirements, ver.where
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


# --------------------------------------------------------------------------- evidence


def _model_only(ver: Verification, cfg: dict) -> bool:
    """True if every method named in the cell is a model method ('model / simulation')."""
    model = [m.lower() for m in cfg["values"]["model_methods"]]
    parts = [p.strip().lower() for p in re.split(r"[/,;+]|\band\b|\bund\b", re.sub(r"\([^)]*\)", " ", ver.method)) if p.strip()]
    return bool(parts) and all(any(p.startswith(m) for m in model) for p in parts)


def check_status_evidence(reqs: dict[str, Requirement], vers: dict[str, Verification], cfg: dict, rep: Report) -> None:
    """A status claims no more than the results of the named verifications show."""
    if not cfg["checks"]["status_evidence"]:
        return
    v = cfg["values"]
    for r in reqs.values():
        if not _starts(r.status, v["req_status"]):
            rep.error("invalid-status", r.where, f"{r.rid}: status '{r.status[:40]}' not in {v['req_status']}")
            continue
        named = {vid: vers[vid] for vid in r.verification if vid in vers}
        if _starts(r.status, v["verified_status"]):
            missing = [vid for vid, ver in named.items() if ver.passed != "yes"]
            if missing or not named:
                rep.error("status-evidence", r.where, f"{r.rid}: '{r.status[:40]}', but not passed: {', '.join(missing) or 'no verification'}")
            elif all(_model_only(ver, cfg) for ver in named.values()):
                rep.error("status-evidence", r.where, f"{r.rid}: '{r.status[:40]}', but only model checks have passed")
        elif _starts(r.status, v["model_status"]):
            if any(ver.passed == "no" for ver in named.values()):
                failed = [vid for vid, ver in named.items() if ver.passed == "no"]
                rep.error("status-evidence", r.where, f"{r.rid}: '{r.status[:40]}', but failed: {', '.join(failed)}")
            elif not any(ver.passed in ("yes", "model") for ver in named.values()):
                rep.error("status-evidence", r.where, f"{r.rid}: '{r.status[:40]}', but no named verification has passed")


def check_countertests(vers: dict[str, Verification], cfg: dict, rep: Report) -> None:
    """A check that has never found a fault proves nothing: every passed verification names one it has found."""
    if not cfg["checks"]["countertests"]:
        return
    v = cfg["values"]
    for vid, ver in vers.items():
        if ver.passed not in ("yes", "model"):
            continue
        text = ver.countertest
        if _empty(text, cfg):
            rep.error("no-countertest", ver.where, f"{vid}: passed, but no counter-test (built-in fault that it found)")
        elif _starts(text, v["passed_open"]):
            rep.info("countertest-open", ver.where, f"{vid}: passed, counter-test still open")
        elif _starts(text, v["not_applicable"]) and not re.search(r"\w", re.sub("|".join(map(re.escape, v["not_applicable"])), "", text, flags=re.I)):
            rep.error("no-countertest", ver.where, f"{vid}: counter-test not applicable without a reason")


def check_connections(project: Path, cfg: dict, rep: Report) -> set[str]:
    """Every part of the model hangs on the root part through checked connections, or is listed as a gap.

    The part list comes from the generated file, never from a list kept by hand. Format:
    {"root": "Housing", "parts": ["Housing", ...], "connections": [{"a": "Lid", "b": "Housing", "check": "4 x M3", "ok": true}],
     "sources": {"cad/params.py": "<sha256>"}}
    A connection with "holds": false (cable, braid, hose) must pass its check, but does not attach anything.
    """
    rel, rel_open = cfg["paths"]["connections"], cfg["paths"]["connections_open"]
    if not cfg["checks"]["connections"]:
        return set()
    if not rel:
        rep.info("connections-not-configured", "hardspec.toml", "paths.connections is not set: nobody checks what holds the parts together")
        return set()
    path = project / rel
    if not path.exists():
        rep.error("missing-file", rel, "connection export not found (generate it from the model)")
        return set()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        parts, root = set(data["parts"]), data["root"]
        links = [(c["a"], c["b"], c["check"], c["ok"], c.get("holds", True)) for c in data["connections"]]
        sources = dict(data.get("sources", {}))
    except (ValueError, KeyError, TypeError) as exc:
        rep.error("connections-format", rel, f"not a valid connection export: {exc!r}")
        return set()
    if not parts or root not in parts:
        rep.error("connections-format", rel, f"root part '{root}' is not in the part list")
        return parts
    changed = [n for n, digest in sources.items() if not (project / n).exists() or hashlib.sha256((project / n).read_bytes()).hexdigest() != digest]
    if changed:
        rep.warn("connections-stale", rel, f"model sources changed since the export: {', '.join(changed)}")
    near: dict[str, set[str]] = {p: set() for p in parts}
    for a, b, name, ok, holds in links:
        unknown = [p for p in (a, b) if p not in parts]
        if unknown:
            rep.error("connection-unknown-part", rel, f"{name}: {', '.join(unknown)} is not in the model")
        elif ok is not True:
            rep.error("connection-failed", rel, f"{name}: {a} - {b} did not pass its check")
        elif holds is True:
            near[a].add(b)
            near[b].add(a)

    def group(start: str) -> set[str]:
        seen, todo = set(), [start]
        while todo:
            n = todo.pop()
            if n not in seen:
                seen.add(n)
                todo += near[n]
        return seen

    listed: dict[str, str] = {}
    open_path = project / rel_open
    c = cfg["columns"]
    for header, rows in read_tables(open_path) if open_path.exists() else []:
        col_part, col_reason = _col(header, c["con_part"]), _col(header, c["con_reason"])
        if not col_part or not col_reason:
            continue
        for row in rows:
            name, where = _clean(row.cells[col_part]), f"{rel_open}:{row.line}"
            if _empty(name, cfg):
                continue
            if _empty(_clean(row.cells[col_reason]), cfg):
                rep.error("connection-no-reason", where, f"{name}: listed as a gap without saying what is known")
            if not re.search(r"\w", name.split("*")[0]):
                rep.error("connection-pattern", where, f"'{name}' would hide every part")
                continue
            listed[name] = where
    attached = group(root)
    known: set[str] = set()
    for name, where in listed.items():
        hits = {p for p in parts if fnmatch.fnmatchcase(p, name)}
        if not hits:
            rep.warn("connection-list-stale", where, f"{name}: no such part in the model")
        elif hits <= attached:
            rep.warn("connection-list-stale", where, f"{name}: now has a checked connection, remove the row")
        known |= hits - attached
    done: set[str] = set()
    for part in sorted(parts - attached):
        if part in done:
            continue
        members = group(part)
        done |= members
        if members & known:
            continue
        if len(members) == 1:
            rep.error("part-not-connected", rel, f"{part}: no checked connection and not listed in {rel_open}")
        else:
            rep.error("part-not-connected", rel, f"group {', '.join(sorted(members))}: not connected to {root} and not listed in {rel_open}")
    if known:
        rep.info("connection-open", rel_open, f"{len(parts - attached)} of {len(parts)} parts without a checked connection to {root}")
    return parts


def check_assumptions(project: Path, reqs: dict[str, Requirement], cfg: dict, rep: Report) -> None:
    """Every assumption in the register says who checks it, when, and what fails if it is wrong."""
    if not cfg["checks"]["assumptions"]:
        return
    rel, v, c = cfg["paths"]["assumptions"], cfg["values"], cfg["columns"]
    path = project / rel
    if not path.exists():
        rep.error("missing-file", rel, "assumption register not found")
        return
    asm_re, req_re = id_pattern(cfg["prefixes"]["assumption"]), id_pattern(cfg["prefixes"]["requirement"])
    keys = ("asm_related", "asm_consequence", "asm_owner", "asm_when", "asm_status")
    seen: dict[str, str] = {}
    covered: set[str] = set()
    n_open = 0
    found_table = False
    for header, rows in read_tables(path):
        col_id, cols = _col(header, c["asm_id"]), {k: _col(header, c[k]) for k in keys}
        if not col_id or not all(cols.values()):
            continue
        found_table = True
        for row in rows:
            m = asm_re.match(_clean(row.cells[col_id]))
            if not m:
                continue
            aid, where = m.group(0), f"{rel}:{row.line}"
            if aid in seen:
                rep.error("duplicate-id", where, f"{aid} already defined at {seen[aid]}")
                continue
            seen[aid] = where
            cell = {k: _clean(row.cells[col]) for k, col in cols.items()}
            for k in keys[:-1]:
                if _empty(cell[k], cfg):
                    rep.error("assumption-incomplete", where, f"{aid}: '{cols[k]}' is empty")
            related = req_re.findall(cell["asm_related"])
            covered |= set(related)
            for rid in related:
                if rid not in reqs:
                    rep.error("unknown-requirement", where, f"{aid}: requirement {rid} does not exist")
            if not _starts(cell["asm_status"], v["asm_status"]):
                rep.error("assumption-status", where, f"{aid}: status '{cell['asm_status'][:40]}' not in {v['asm_status']}")
            elif _starts(cell["asm_status"], v["asm_refuted"]):
                claimed = [rid for rid in related if rid in reqs and _starts(reqs[rid].status, v["model_status"] + v["verified_status"])]
                if claimed:
                    rep.error("assumption-refuted", where, f"{aid} is refuted, but {', '.join(claimed)} still counts as met")
            elif _starts(cell["asm_status"], v["open_status"]):
                n_open += 1
    if not found_table:
        rep.error("missing-table", rel, "no assumption table with all mandatory columns found")
    if n_open:
        rep.info("assumption-open", rel, f"{n_open} of {len(seen)} assumptions not checked yet")
    level = {x.lower() for x in v["assumption_level"]}
    loose = [
        r.rid
        for r in reqs.values()
        if _starts(r.status, v["model_status"] + v["verified_status"])
        and any(_part_ok(part, level) for part in _confidence_parts(r.confidence))
        and r.rid not in covered
    ]
    if loose:
        rep.info("assumption-unregistered", rel, f"count as met but rest on an assumption that is not in the register: {', '.join(loose)}")


def check_releases(project: Path, parts: set[str], cfg: dict, rep: Report) -> None:
    """A part is released for printing or machining only by a person who has answered the three questions."""
    if not cfg["checks"]["releases"]:
        return
    rel, v, c = cfg["paths"]["releases"], cfg["values"], cfg["columns"]
    path = project / rel
    if not path.exists():
        rep.error("missing-file", rel, "release list not found")
        return
    needed = ("rel_state", "rel_holds", "rel_enters", "rel_yields", "rel_by", "rel_date")
    pending: list[str] = []
    found_table = False
    for header, rows in read_tables(path):
        col_part, col_status, cols = _col(header, c["rel_part"]), _col(header, c["rel_status"]), {k: _col(header, c[k]) for k in needed}
        if not col_part or not col_status or not all(cols.values()):
            continue
        found_table = True
        for row in rows:
            part, status, where = _clean(row.cells[col_part]), _clean(row.cells[col_status]), f"{rel}:{row.line}"
            if _empty(part, cfg):
                continue
            if parts and part not in parts:
                rep.warn("release-unknown-part", where, f"{part}: not in the model")
            if not _starts(status, v["release_status"]):
                rep.error("release-status", where, f"{part}: status '{status[:40]}' not in {v['release_status']}")
            elif _starts(status, v["released"]):
                for col in cols.values():
                    if _empty(_clean(row.cells[col]), cfg):
                        rep.error("release-incomplete", where, f"{part}: released, but '{col}' is empty")
            elif _starts(status, v["open_status"]):
                pending.append(part)
    if not found_table:
        rep.error("missing-table", rel, "no release table with all mandatory columns found")
    if pending:
        rep.info("release-open", rel, f"not released for manufacturing: {', '.join(pending)}")


# --------------------------------------------------------------------------- main


def run(project: Path, config: Path | None = None) -> tuple[Report, dict]:
    cfg, cfg_source = load_config(project, config)
    rep = Report()
    reqs = parse_requirements(project, cfg, rep)
    vers = parse_verifications(project, cfg, rep)
    check_requirements(reqs, vers, cfg, rep)
    check_verifications(vers, reqs, cfg, rep)
    check_status_evidence(reqs, vers, cfg, rep)
    check_countertests(vers, cfg, rep)
    parts = check_connections(project, cfg, rep)
    check_assumptions(project, reqs, cfg, rep)
    check_releases(project, parts, cfg, rep)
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
        "parts": len(parts),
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
        f"decisions {stats['decisions']}, interfaces {stats['interfaces']}, parts {stats['parts']}"
    )
    if not args.quiet:
        for f in rep.findings:
            print(f)
    n_err, n_warn, n_gap = len(rep.errors), len(rep.warnings), len(rep.gaps)
    failed = n_err > 0 or (args.strict and n_warn > 0)
    print(f"result: {'FAIL' if failed else 'PASS'} ({n_err} errors, {n_warn} warnings, {n_gap} known gaps)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
