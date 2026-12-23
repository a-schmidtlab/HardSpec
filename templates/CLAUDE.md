# Project rules: <project>

<!-- Copy to the project root as CLAUDE.md (Claude Code reads it at the start of every session; other agents use
     their own rule file). Replace <...>, delete what does not apply, keep it short: every line costs context. -->

<One or two sentences: what the product is, which existing parts it must work with.> Method: HardSpec; procedures in the skill `/hardspec` (`.claude/skills/hardspec/SKILL.md`).

## Layout

| Path | Content |
|---|---|
| `requirements.md` | requirements <REQ>-NN with level (S / SS / C) and parent ID; value, source, confidence, verification ID, status |
| `verification-plan.md` | verifications <VER>-NN with requirement IDs, method, criterion, result |
| `open-points.md` | open points <OP>-NN |
| `assumptions.md` | critical assumptions ASM-NN: who checks, when, what fails if wrong |
| `releases.md` | manufacturing releases, three questions per part |
| `design-rules.md` | design rules DR-NN with project values, checks and exceptions |
| `<cad>/connections.json`, `open-connections.md` | generated part list with checked connections; parts still without one |
| `decisions/ADR-NNN-short-title.md` | one file per decision; never edited, only superseded |
| `interfaces/IF-NN-short-title.md` | one file per interface, version x.y; index and version rule in `interfaces/README.md` |
| `docs/function-structure.md` | main function, function tree F-n, allocation, subsystems, architecture diagram, N² matrix |
| `docs/fmea.md` | FMEA rows FM-NN |
| `<cad>/` | <CAD sources: params file, parts, assembly script>; `<cad>/export/` generated, not in Git |
| `<electronics>/` | <schematic, harness YAML (single source of pinouts), nets file> |
| `bom/` | bills of material with supplier, part number, price |
| `assembly/` | assembly instructions (GitBuilding syntax), images |
| `tests/` | test reports `VER-NN-YYYY-MM-DD.md`, raw data |

## Rules

1. **Every design change references a requirement ID or an ADR.** The commit message names the IDs. Without a reference: create the requirement or ADR first.
2. **After every model change run the checks:** `<command>`; collision sums 0; compare key figures with the last run; record deviations in `<key-figure log>`.
3. **Decisions by <owner> get an ADR file on the same day,** dated with the day of the decision. Old ADRs stay; a new ADR names the one it supersedes.
4. **One verification per requirement:** every requirement names at least one verification ID; every verification names its requirement IDs. Without a verification method: status `open` and an entry in `open-points.md`.
5. **Gates:** before every gate freeze the documents, set the annotated tag `gate-<name>-YYYY-MM`, work through the checklist, record open points.
6. **Test results** go into `tests/` as a report and into `verification-plan.md` as a short result.
7. **No number without a source:** values in parameters and documents carry their confidence level.
8. **Briefs to sub-agents** are detailed and precise (model to follow, position, axes, dimensions, constraints, IDs, acceptance criteria) and always require validation and simulation. Responsibility for the result stays with the main agent. Inspect images before accepting a result.
9. **Every interface change raises its version and names a REQ ID or ADR; the other side is checked.**
10. **Pinouts only in the single source** (`<harness YAML>`); then run `<generator>`, check report without errors, raise the interface version. Interface documents refer to it and do not repeat contact numbers.
11. **The verdict comes from check scripts (exit code),** never from an assessment. Specifications and check scripts are frozen after G1; changes only with an ADR and in a separate commit.
12. **Run `python3 tools/hardspec_check.py .`** before committing changes to the artifacts.
13. **Agents do not decide open points and do not place orders.**
14. **Completeness comes from the model:** every part hangs on a checked connection or is listed in `open-connections.md`; the list only shrinks.
15. **Counter-test:** every check has found a fault built in on purpose, named in the verification plan. A script reports missing parts as an error.
16. **`met in model` and `verified` are separate.** `verified` only with passed verifications beyond the model.
17. **Critical assumptions** are in `assumptions.md` with who checks them, when, and what fails if they are wrong.
18. **Release before manufacturing:** <owner> answers per part: What holds it? How does it get in? What gives way? Agents leave the answers empty.
19. **Design rules** in `design-rules.md` apply to every part not yet made; exceptions are listed there with a reason.

## Units and coordinates

- Length <mm>, angle <degree>, mass <kg (small parts g)>, force N, torque N·m, pressure <bar>, temperature °C, voltage V, current A.
- Coordinate system: <X = ..., +Z up, origin at ...>. <Rotation sign convention.>

## Confidence levels

| Level | Meaning |
|---|---|
| measured | measured on the device or observed in operation |
| model | read from CAD, calculation script or simulation |
| datasheet | manufacturer information (<main suppliers>) |
| assumption | inference or general knowledge, not verified |
| decided | set by <owner>, ADR exists |
| open | unknown, listed in `open-points.md` |

If sources disagree, both values are given.

## Style

<Language>, factual, units as above, <decimal point / decimal comma in prose>. Documents name people by role and the tools used; they do not describe how they were written.
