# Agent brief: <task>

<!-- Brief for a design sub-agent that starts without context. Fill in every section; delete hints.
     Before writing: look at the model to follow (photo, drawing, earlier design) yourself and describe it.
     After the run: check the report against the acceptance criteria and inspect the images yourself. -->

## 1. Goal

<What to build, change or calculate, in two or three sentences.>

References: <REQ IDs>, <ADRs>, <IF IDs with version>. Project rules: `<path>/CLAUDE.md`. Method: HardSpec (`.claude/skills/hardspec/SKILL.md`).

## 2. Model to follow

<Existing part, photo, drawing, earlier design: path and a description in words of the features that matter
(shape, proportions, how it attaches, what it must not look like).>

## 3. Position and axes

<Coordinate system and origin; orientation of the part; mating parts and their positions; range of motion.>

## 4. Dimensions and constraints

| Quantity | Value | Confidence | Source |
|---|---|---|---|
| <dimension> | <value ± tol unit> | <datasheet> | <REQ-NN / datasheet / parameter name> |

Manufacturing: <process, build volume, minimum wall, no supports on sealing faces, machining limits>.
Standard parts: <bearings, fasteners, connectors to use>.
Clearances: <minimum gaps>.
Design rules: <DR IDs from `design-rules.md` that apply, with values>.

## 5. Files

- Change: <files>
- Parameters only in: <params file>; no numbers in part files
- Do not touch: <files and folders, generated exports>

## 6. Acceptance criteria

- <collision volume 0 at all positions>
- <envelope ≤ ... mm>
- <wall ≥ ... mm>
- <ERC/DRC 0 errors>
- <comparison with the model to follow: features listed in section 2 present>

## 7. Mandatory validation

- Run <key-figure script> before and after; report the comparison.
- Collision check over the full range of motion.
- Connections: every new part has a checked connection; none added to `open-connections.md` without naming it in the report.
- Counter-test: build in at least one fault per new check and show that it is found.
- <Further checks.>

## 8. Mandatory simulation (where applicable)

- Kinematics: <positions to sweep>
- Load case: <loads, supports, safety factor>
- Manufacturability: <printability, machinability>
- Circuit: <testbench, criteria>

## 9. Report

Changed files; key figures before and after; images produced (paths); open points; every deviation from this brief with reason. State what was not checked, and how many parts or cases exist against how many were checked.

## 10. Commit rule

<Commit only the named files with the message "<area>: <what> (<IDs>)"> or <Do not commit; leave the changes in the working tree.>
