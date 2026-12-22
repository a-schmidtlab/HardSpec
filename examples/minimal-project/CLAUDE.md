# Project rules: SP-1 sensor pod

Waterproof enclosure for a sensor PCB with one cable through a cable gland (fictional example). Method: HardSpec (`.claude/skills/hardspec/SKILL.md`, if installed).

## Layout

| Path | Content |
|---|---|
| `requirements.md` | requirements REQ-NN with level (S system, SS subsystem, C component), parent ID, value, source, confidence, verification ID, status |
| `verification-plan.md` | verifications VER-NN with requirement IDs, method, criterion, result |
| `open-points.md` | open points OP-NN |
| `assumptions.md` | critical assumptions ASM-NN: who checks, when, what fails if wrong |
| `releases.md` | manufacturing releases by the owner, three questions per part |
| `cad/connections.json`, `open-connections.md` | generated part list with checked connections; list of parts still without one |
| `decisions/ADR-NNN-short-title.md` | one file per decision; never edited, only superseded |
| `interfaces/IF-NN-short-title.md` | one file per interface, version x.y; index in `interfaces/README.md` |
| `harness/*.yaml` | cable and connector pinout (WireViz), single source |
| `docs/function-structure.md` | function tree F-n, allocation, subsystems, N² matrix |
| `docs/fmea.md` | FMEA rows FM-NN |
| `docs/gate-*.md` | gate reviews |
| `tests/VER-NN-YYYY-MM-DD.md` | test reports |

## Rules

1. Every design change references a requirement ID or an ADR; the commit message names the IDs.
2. After every model change, run the model checks (VER-01) and compare with the last result.
3. Decisions by the project owner get an ADR file on the same day.
4. Every requirement names at least one verification; every verification names its requirements. A requirement without a verification method has status `open` and an entry in `open-points.md`.
5. Before every gate: freeze documents, annotated tag `gate-<name>-YYYY-MM`, work through the checklist.
6. Test results go into `tests/` as a report and into `verification-plan.md` as a short result.
7. No number without a source and a confidence level.
8. Briefs to sub-agents follow the agent-brief template and require validation.
9. Every interface change raises its version and names a REQ-ID or ADR; the other side is checked.
10. Pinout changes only in `harness/*.yaml`; interface documents refer to it.
11. `python3 tools/hardspec_check.py .` passes before every commit that touches the artifacts; known gaps are read out at every gate.
12. `met in model` and `verified` are separate; every passed verification names the built-in fault it has found.
13. Only the owner answers the release questions.

## Units and coordinates

- Length mm, angle degree, mass g, pressure bar, temperature °C, voltage V, current mA.
- X along the cable axis, pointing out of the cable gland; Z up with the lid on top. Origin at the centre of the inner floor.

## Confidence levels

| Level | Meaning |
|---|---|
| measured | measured on the device or observed in operation |
| model | read from CAD, simulation or a calculation script |
| datasheet | manufacturer information |
| assumption | inference or general knowledge, not verified |
| decided | set by the project owner, ADR exists |
| open | unknown, listed in `open-points.md` |

## Style

English, factual, SI units, decimal point. Documents name people by role (owner, reviewer) and tools.
