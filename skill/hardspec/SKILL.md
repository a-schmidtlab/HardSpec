---
name: hardspec
description: Create or update HardSpec artifacts in a hardware project (mechanics, electronics, mechatronics) - requirement with level S/SS/C and parent ID, function, interface (IF) with version, decision record (ADR), design change with checks and key figures, verification and test report, gate review, FMEA row, assembly step, critical assumption, part connections, design rules for parts, release of a part for printing or machining, sub-agent brief, consistency status, or a new project skeleton. Use whenever a requirement, decision, interface value, design change or test result is to be entered in a project that follows HardSpec, or when the user asks for /hardspec.
---

# /hardspec <command> [arguments]

Spec-driven development for hardware. Method: `docs/` of the HardSpec repository (principles, artifacts, IDs, confidence levels, interfaces, decisions, verification, gates, AI agents). Templates: `templates/` next to this file (copied there on installation).

## Configuration of the target project

Read before every command:

1. `CLAUDE.md` of the project: layout (paths), ID prefixes, units, coordinate system, confidence levels, rules, style, language.
2. `hardspec.toml` (if present): prefixes and paths used by the checker.

Defaults if the project does not say otherwise:

| Item | Default |
|---|---|
| Requirements | `requirements.md`, REQ-NN / REQ-NN.m / REQ-NN.m.k, levels S / SS / C |
| Verification plan | `verification-plan.md`, VER-NN; reports `tests/VER-NN-YYYY-MM-DD.md` |
| Decisions | `decisions/ADR-NNN-short-title.md`, index `decisions/README.md` |
| Interfaces | `interfaces/IF-NN-short-title.md`, index `interfaces/README.md` |
| Functions and architecture | `docs/function-structure.md`, F-n.m |
| FMEA | `docs/fmea.md`, FM-NN |
| Open points | `open-points.md`, OP-NN |
| Assumptions | `assumptions.md`, ASM-NN |
| Releases | `releases.md` |
| Design rules | `design-rules.md`, DR-NN |
| Connections | generated JSON (`paths.connections`), gaps in `open-connections.md` |
| Gate reviews | `docs/gate-<name>-YYYY-MM.md` |
| Checker | `python3 tools/hardspec_check.py .` (or the path where the project keeps it) |

Below, paths and prefixes are the defaults; substitute the project's own. Write in the project's language. Never edit generated files (exports, reports from scripts) by hand.

Commands: `init`, `requirement`, `function`, `interface`, `decision`, `change`, `verification`, `gate`, `assumption`, `release`, `design-rules`, `fmea`, `assembly`, `status`, `brief`.

## init  "/hardspec init [project name]"

1. Ask for (or take from the conversation): product in one sentence, domains (mechanical, PCB, harness, firmware), language, ID prefixes, units, coordinate system, owner role.
2. Create the layout from the project's `CLAUDE.md` or the defaults: `requirements.md`, `verification-plan.md`, `open-points.md`, `assumptions.md`, `releases.md`, `design-rules.md` (if there are mechanical parts), `open-connections.md` (if there is a parts model), `decisions/README.md`, `interfaces/README.md`, `docs/function-structure.md`, `docs/fmea.md`, `tests/`, `bom/`, `assembly/`, plus domain folders.
3. Fill each file from the matching template with the project name and today's date; leave tables with one placeholder row.
4. Write `CLAUDE.md` from `templates/CLAUDE.md` (if none exists) and `hardspec.toml` with the chosen prefixes and paths.
5. Copy `hardspec_check.py` into `tools/` if the user wants it in the project; run it.
6. Commit: `HardSpec: project skeleton`.

## requirement  "/hardspec requirement <text> [value] [source] [parent ID]"

1. Level: **S** system (what the whole product does for its users), **SS** subsystem (code from the function structure), **C** component (dimension, material, process parameter, purchased-part value).
2. ID: S = next free two-digit number; SS/C = dot ID below the parent (REQ-05 → REQ-05.1 → REQ-05.1.1, next free digit). Derive only where a number enters the model, the manufacturing data or a test. Never renumber or reuse.
3. Row per `templates/requirements.md`: ID, level, parent, one testable sentence, value with unit and tolerance, source, confidence, method, verification IDs, status. Insert in ID order; update the tree view.
4. Verification: name an existing VER ID and add the REQ ID to that row in the verification plan, or create a verification (`verification`). Without a method: status `open` and a row in `open-points.md`.
5. Allocate to at least one leaf function (`function`); update affected interfaces (`interface`) with the REQ ID as source.
6. Name affected ADRs and model parameters (comment with the REQ ID at the parameter).
7. Run the checker. Commit: `Requirement REQ-NN: <short text>`.

## function  "/hardspec function <F-ID | new> [verb noun]"

1. New function: next free number below its parent (at most three levels), phrased verb + noun.
2. Leaf function into the allocation table: F-ID, function, parts, subsystem, REQ IDs, IF IDs, remark.
3. Function without requirement, or requirement without product function: add to the gap list with a new requirement or an open point.
4. New subsystem or part group: update subsystem table, Mermaid diagram and N² matrix; every new edge gets an interface document.
5. Commit: `Function F-n.m: <short text> (REQ-NN)`.

## interface  "/hardspec interface <IF-NN | new> [side A] [side B]"

1. New: next IF number, file from `templates/interface.md`, version 0.1, status draft; add edge to the diagram, cell to the N² matrix, row to the index.
2. Specification table for both sides with confidence and source (REQ ID, ADR, datasheet, parameter name). Copy values with their source; never invent them. Conflicting sources: write both values and add an open point.
3. Change: raise the version (minor without effect on the other side, major with), add a change-history row with REQ ID or ADR and date, update the index. **Check the other side** in the same step: update its model, schematic or document, or create an open point.
4. Pinouts: change only the single source (harness YAML), run the generator and its check (report without errors), run the schematic consistency check if any, look at the generated images, then raise the interface version.
5. Status valid (≥ 1.0) only when both sides carry the specifications and no main value or pinout is open; superseded with a reference to the successor.
6. Commit: `IF-NN vX.Y: <what> (REQ-NN, ADR-NNN)`.

## decision  "/hardspec decision <short title>"

1. Next ADR number; file `decisions/ADR-NNN-short-title.md` from `templates/adr.md`; row in `decisions/README.md`.
2. Date = date of the decision. Status `accepted` only for decisions by the responsible person; quote the decision in the status line or the decision section. Agent proposals have status `proposed`.
3. Never edit an accepted ADR; a correction is a new ADR with `Supersedes: ADR-MMM`; the old ADR's status becomes `superseded by ADR-NNN`.
4. Apply the consequences in the same commit: requirement rows, verifications, interfaces, open points.
5. Commit: `ADR-NNN: <short title>`.

## change  "/hardspec change <REQ ID | ADR-NNN> <what>"

Procedure for every change to design sources (CAD, schematic, layout, harness, simulation); see `templates/design-change.md`.

1. Name the reference. Without one: `requirement` or `decision` first.
2. Check the interfaces touched (allocation table, N² matrix); plan version changes.
3. Save the current key figures.
4. Change only the sources (parameters with source and REQ ID in the comment; part files; schematic; YAML).
5. Run the project's checks (model key figures and collisions; connection export: every new part has a checked connection; ERC, netlist rules, simulation, DRC; harness check). Pass or fail by exit code. At most 10 attempts per failing check, then report.
5a. Check new and changed parts against `design-rules.md` (`design-rules`).
6. Compare key figures; name deviations above the project threshold; justify deteriorations.
7. Render and inspect images where geometry changed (hide covers, extreme positions); answer a prepared question list.
8. Update interfaces and the other side; record key figures in the project's log.
9. Never change frozen specifications or check scripts in the same commit.
10. Run the checker. Commit only the changed files: `<area>: <what> (REQ-NN, ADR-NNN, IF-NN vX.Y)`.

## verification  "/hardspec verification <VER-ID | new> [result]"

1. New: next VER ID, row per `templates/verification-plan.md`: name, all REQ IDs, method (model / simulation / inspection / test / review), equipment, criterion, when, status. Add the VER ID to each requirement row.
1a. Counter-test: build in at least one fault on purpose (part missing, wall too thin, wrong rating), show that the check finds it, enter fault and response in the counter-test column. Not done yet: `open`. Plain measurement: `not applicable: <reason>`. Never enter a counter-test that was not run.
2. Result: report `tests/VER-NN-YYYY-MM-DD.md` from `templates/test-report.md` (item under test with commit or serial, setup, test-rig check, measurements, deviations, passed, tester). Enter result, date and passed (`yes`, `model yes`, `no`, `open`) in the plan. Then set the requirement status: `met in model` after a passed model check, `verified` only when all named verifications have passed and at least one is not a pure model check. Failed: review FMEA, add open point or ADR.
3. Automated checks: the commit hash and key figures are the record.
4. Physical measurements are taken by people; prepare the report with criteria and evaluate the values reported.
5. Commit: `VER-NN: <name> <passed | failed>`.

## gate  "/hardspec gate <concept | preliminary | critical | test-ready | acceptance>"

1. Copy `templates/gate-review.md` to `docs/gate-<name>-YYYY-MM.md`; work through the general and the gate-specific checklist.
2. Run the checker and record its result. Mandatory: no requirement without verification (except open with open point); hierarchy without orphans; verification rows list all requirements pointing to them; every requirement allocated to a function or gap; every edge has an interface, versions current; ADRs complete; open points current; latest key figures recorded; known gaps read out one by one; every part to be manufactured released.
3. Gates that release spending need the explicit release of the responsible person, quoted in the gate file.
4. Commit, then annotated tag `gate-<name>-YYYY-MM` with gate, date and document list.
5. Result at the top of the file: passed / passed with conditions / not passed; conditions become open points.

## assumption  "/hardspec assumption <text> [value] [REQ IDs]"

1. Register only assumptions that would change the design if they were wrong. Row in `assumptions.md` per `templates/assumptions.md`: next ASM ID, assumption with value, REQ IDs, what fails if it is wrong, who checks it and how, event or gate, status `open`.
2. Result: `confirmed: <value, date>` or `refuted: <value, date>`. Refuted: set the affected requirements back to `in progress`, propose an ADR or a design change.
3. Commit: `ASM-NN: <short text> (REQ-NN)`.

## release  "/hardspec release <part>"

1. Show the responsible person the part in its place: image, model state, checked connections, assembly step, forces, open assumptions that affect it.
2. Ask three questions: What holds it? How does it get in? What gives way? Enter the answers in the person's own words with name and date, status `released`. Never answer them yourself and never suggest the answer.
3. An answer that contradicts the model, or a missing answer, is a finding: no release, open point instead.
4. A part changed after its release goes back to `open`.
5. Commit: `Release <part> <model state>`.

## design-rules  "/hardspec design-rules [part | all]"

1. No `design-rules.md` yet: create it from `templates/design-rules.md`; propose project values with confidence, leave decisions on them to the responsible person.
2. Check the part, or all parts not yet made, against each rule: run the script, or answer the inspection question from an image. Name rules that were not checked; never count them as passed.
3. Violation: change the part (`change`), or enter an exception with a reason, or create an open point. A violation that affects a function also needs a requirement with a verification.
4. Parts already made are changed only if the violation matters for their function.
5. Commit: `Design rules <part>: <result> (DR-NN)`.

## fmea  "/hardspec fmea <failure mode>"

1. Row in `docs/fmea.md` per `templates/fmea.md`: ID, item/function, failure mode, cause, effect, detection, action (REQ/ADR/VER), O, S, D, RPN (or AP), status date.
2. RPN ≥ 100 or S ≥ 8 (project thresholds): action required; create the verification.
3. After design changes to critical functions, re-rate affected rows.

## assembly  "/hardspec assembly <module> [step]"

1. File `assembly/<module>.md` per `templates/assembly-step.md` (GitBuilding syntax), one image per step, one to three sentences, torques and checks in bold.
2. Parts list at the top consistent with `bom/`.
3. Every sealing step ends with a reference to the leak test VER ID.
4. The instruction names the model state (tag or commit).

## status  "/hardspec status"

Report without changing files: requirements per status and level; interfaces with version and status; verifications per status and gate; ADRs of the last 14 days; open points with owner; known gaps of the checker (open counter-tests, connections, assumptions, releases); latest key figures (commit); checker result; next gate with missing items.

## brief  "/hardspec brief <task>"

Write a sub-agent brief from `templates/agent-brief.md` (design work) or `templates/review-brief.md` (independent review).

1. Look at the model to follow yourself (photo, drawing, earlier design) and describe the relevant geometry in words.
2. Fill in: goal and IDs, model to follow, position and axes, dimensions with source and confidence, manufacturing constraints, files to change and not to touch, measurable acceptance criteria, mandatory validation and simulation, report format, commit rule.
3. Review briefs: fresh context, read-only, no designer rationale, preferably a different model; findings table with evidence.
4. After the run: check the report against the criteria, inspect images, run the checks yourself. Responsibility for the result stays with you.
