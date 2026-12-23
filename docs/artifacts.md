# Artifacts

Every HardSpec artifact is a plain-text file in the project repository. This page lists each artifact with its purpose, mandatory fields, ID rule and an example. Templates: [../templates/](../templates/). The ID prefixes shown are the defaults; projects may configure others ([ids-and-traceability.md](ids-and-traceability.md)).

| Artifact | File | ID | Template |
|---|---|---|---|
| Requirements | `requirements.md` | REQ-NN, REQ-NN.m, REQ-NN.m.k | [requirements.md](../templates/requirements.md) |
| Verification plan | `verification-plan.md` | VER-NN | [verification-plan.md](../templates/verification-plan.md) |
| Assumptions | `assumptions.md` | ASM-NN | [assumptions.md](../templates/assumptions.md) |
| Releases | `releases.md` | part name | [releases.md](../templates/releases.md) |
| Design rules | `design-rules.md` | DR-NN | [design-rules.md](../templates/design-rules.md) |
| Connections | generated JSON; gaps in `open-connections.md` | part name | [open-connections.md](../templates/open-connections.md) |
| Test report | `tests/VER-NN-YYYY-MM-DD.md` | VER-NN + date | [test-report.md](../templates/test-report.md) |
| Decision record | `decisions/ADR-NNN-short-title.md` | ADR-NNN | [adr.md](../templates/adr.md) |
| Interface document | `interfaces/IF-NN-short-title.md` | IF-NN, version x.y | [interface.md](../templates/interface.md) |
| Interface index | `interfaces/README.md` | – | [interfaces-index.md](../templates/interfaces-index.md) |
| Function structure | `docs/function-structure.md` | F-n, F-n.m, F-n.m.k | [function-structure.md](../templates/function-structure.md) |
| FMEA | `docs/fmea.md` | FM-NN | [fmea.md](../templates/fmea.md) |
| Open points | `open-points.md` | OP-NN | [open-points.md](../templates/open-points.md) |
| Gate review | `docs/gate-<name>-YYYY-MM.md` | gate name + month | [gate-review.md](../templates/gate-review.md) |
| Design change | commit message and key-figure table | references REQ/ADR/IF | [design-change.md](../templates/design-change.md) |
| Agent brief | in the conversation or `docs/briefs/` | – | [agent-brief.md](../templates/agent-brief.md) |
| Review brief | in the conversation; report in `tests/` | – | [review-brief.md](../templates/review-brief.md) |
| Assembly step | `assembly/<module>.md` | step number | [assembly-step.md](../templates/assembly-step.md) |
| Project rules | `CLAUDE.md` (or the rule file of your agent) | – | [CLAUDE.md](../templates/CLAUDE.md) |
| Checker configuration | `hardspec.toml` | – | [../examples/minimal-project/hardspec.toml](../examples/minimal-project/hardspec.toml) |

## Requirements (`requirements.md`)

**Purpose.** What the product must do or be, stated so that it can be checked.

**Mandatory columns.** ID, Level (S / SS / C), Parent, Requirement (one testable sentence), Value (number with unit and tolerance), Source, Confidence, Method, Verification (VER IDs), Status (open / in progress / met in model / verified / rejected).

**Rules.** One value per row. A tree view at the top of the file shows the hierarchy. Constraints such as budget or available workshop equipment are system requirements with method "review". Status `met in model` needs a passed model check; `verified` needs all named verifications passed, at least one of them not a pure model check.

**Example.**

| ID | Level | Parent | Requirement | Value | Source | Confidence | Method | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| REQ-01.1 | SS (EN) | REQ-01 | The lid seal is an axial O-ring with compression inside the manufacturer range. | 20 … 30 % | O-ring design table; ADR-003 | datasheet | model check; vacuum test | VER-01, VER-02 | in progress |

## Verification plan (`verification-plan.md`)

**Purpose.** How each requirement is shown to be met.

**Mandatory columns.** ID, Name, Requirements (all REQ IDs that point to this verification), Method (model / simulation / inspection / test / review), Equipment, Criterion (number with tolerance), When (gate or trigger), Counter-test (the built-in fault that the check has found), Result, Date, Passed (yes / model yes / no / open).

**Example.**

| ID | Name | Requirements | Method | Equipment | Criterion | When | Counter-test | Result | Date | Passed |
|---|---|---|---|---|---|---|---|---|---|---|
| VER-02 | Vacuum test | REQ-01.1, REQ-01.2 | test | hand pump with gauge, 10 mbar resolution | −0.5 bar for 15 min, drop ≤ 20 mbar | after every assembly | porous print: found, drop 180 mbar | drop 10 mbar | 2026-03-12 | yes |

## Assumptions (`assumptions.md`)

**Purpose.** The few assumptions that would change the design if they were wrong.

**Mandatory columns.** ID, Assumption, Affects (REQ IDs), If wrong, Checked by, Checked when (event or gate), Status (open / confirmed / refuted). A refuted assumption takes the status `met in model` or `verified` away from the requirements it affects.

## Releases (`releases.md`)

**Purpose.** The responsible person's release for printing, machining or ordering a part.

**Mandatory columns.** Part, Model state, What holds it?, How does it get in?, What gives way?, Released by, Date, Status (open / released / withdrawn). The answers are the person's own; a changed part needs a new release.

## Design rules (`design-rules.md`)

**Purpose.** Workmanship rules for parts that no requirement states: edges, lead-ins, printability, assembly, marking. Catalogue with reasons and sources: [design-rules.md](design-rules.md).

**Mandatory columns.** ID, Rule, Project value, Confidence, Check (script or inspection question), Exceptions (part and reason), State (open / checked / violated). A rule without a check is deleted. A violated rule gets an open point.

## Connections (generated, `open-connections.md`)

**Purpose.** Shows that every part of the model is held by something that was checked. See [verification.md](verification.md#completeness-the-part-list-comes-from-the-model).

## Test report (`tests/VER-NN-YYYY-MM-DD.md`)

**Purpose.** The evidence behind a result in the verification plan.

**Mandatory fields.** Item under test (commit, tag or serial number), requirements, tester, setup, check of the test rig itself, measurement table (quantity, criterion, actual, unit), deviations, result (passed yes / no / with conditions), follow-up actions. Raw data and photos go into `tests/VER-NN-YYYY-MM-DD/`.

Automated checks (model checks, electrical rule checks) do not need a separate report; the commit hash and the key-figure table are the record.

## Decision record (`decisions/ADR-NNN-short-title.md`)

**Purpose.** Why the design is the way it is. See [decisions.md](decisions.md).

**Mandatory fields.** Date (of the decision), Status, Decided by, affected requirements, verifications and interfaces, Supersedes; sections Context, Options (table), Decision (one sentence), Rationale, Consequences.

**ID rule.** Three digits, consecutive, never reused. File name in lower case with hyphens.

## Interface document (`interfaces/IF-NN-short-title.md`)

**Purpose.** What two subsystems agree on. See [interfaces.md](interfaces.md).

**Mandatory fields.** Header table (ID, title, version x.y, date, status, side A, side B, type, references), specification table (item, side A, side B, value/tolerance, confidence, source), verification, open points, change history.

## Function structure (`docs/function-structure.md`)

**Purpose.** What the product does, broken down into functions that can be allocated to parts and requirements; and the system architecture (subsystems, diagram, N² matrix).

**Mandatory content.** Main function (one sentence); function tree with at most three levels, each function phrased verb + noun; allocation table for leaf functions (F-ID, function, parts, subsystem, REQ IDs, IF IDs); subsystem table; architecture diagram with interfaces as edges; N² matrix; list of gaps (functions without requirement, requirements without function).

## FMEA (`docs/fmea.md`)

**Purpose.** What can fail, how it is noticed, and which requirement, decision or verification addresses it. See [fmea.md](fmea.md).

## Open points (`open-points.md`)

**Purpose.** Everything that is unknown or undecided, with an owner and the gate by which it must be closed. Closed points stay in the list with their resolution.

**Mandatory columns.** ID, Topic, Related IDs, Owner, Needed for (gate), Status, Resolution.

## Gate review (`docs/gate-<name>-YYYY-MM.md`)

**Purpose.** Record of a gate: frozen documents, checklist, result, conditions. See [gates.md](gates.md).

## Design change

**Purpose.** A traceable change to the design source. Not a separate file: the commit message names the IDs and the key figures before and after; significant changes add a dated section to the project's key-figure log.

## Agent brief and review brief

**Purpose.** Precise work orders for sub-agents and independent reviewers. See [ai-agents.md](ai-agents.md).

## Assembly instruction

**Purpose.** Step-by-step build instruction in Markdown with GitBuilding syntax, one image per step, so that instruction and bill of materials stay consistent with the model.

## Project rules (`CLAUDE.md`)

**Purpose.** The project-specific rules that an AI agent reads at the start of every session: layout, ID scheme, rules, units, coordinate system, confidence levels, style.
