# Principles

HardSpec rests on a small set of rules. Each rule below states what it requires, why it exists, and what goes wrong without it. The rules apply to people and AI agents alike.

## 1. Specification before design

**Rule.** A design change is made only against a requirement ID or a decision record (ADR). If neither exists, write it first.

**Why.** In hardware, a dimension or a component value that has no recorded reason will be changed later by someone who does not know the reason. The requirement or ADR is that reason, in writing.

**Counter-example.** A wall is thickened from 3 mm to 4 mm "to be safe". Three weeks later the enclosure no longer fits its mounting slot, and nobody can tell whether the 4 mm were a pressure requirement or a guess.

## 2. Evidence, not opinion

**Rule.** A requirement is met when its verification has passed and the result is recorded. Statements such as "should be fine" or "looks correct" are not evidence. For automated checks the verdict is the exit code of the check script, not the judgement of the person or agent who ran it.

**Why.** Assessments drift with the author's confidence. A recorded measurement, model result or review finding can be re-run and challenged.

**Counter-example.** An agent reports "the schematic is correct" after reading it once. The electrical rule check, run later, finds an unconnected enable pin.

## 3. Every requirement has a verification, every verification names its requirements

**Rule.** Each requirement names at least one verification ID; each verification lists all requirement IDs it covers. A requirement without a verification method has status `open` and an entry in the open-points list.

**Why.** This is the horizontal link of the V-model: what is specified on the left is checked on the right at the same level. The two-way link makes gaps visible in both directions.

**Counter-example.** A test exists for the seal, but the requirement for the cable entry names no test; the cable entry is never tested because everybody assumes the seal test covers it.

## 4. No number without a source

**Rule.** Every value in requirements, parameters, interfaces and calculations carries its source and a confidence level (measured, model, datasheet, assumption, decided, open; see [confidence-levels.md](confidence-levels.md)). If sources disagree, both values are written down.

**Why.** Hardware decisions are taken on numbers of very different quality. An assumed friction coefficient and a measured one look the same in a table unless they are marked.

**Counter-example.** A load case uses 0.6 as friction coefficient. It was an assumption; the real value on wet tiles is 0.3, and the stability margin halves.

## 5. Decisions are recorded on the day they are taken, and never rewritten

**Rule.** Every decision by the responsible person becomes an ADR on the same day, with context, options, decision, rationale and consequences. An accepted ADR is not edited; a change of mind is a new ADR that supersedes the old one. Only the status line of the old ADR changes.

**Why.** The reasoning behind a decision is lost within weeks. A record that is edited after the fact no longer shows what was known at the time.

**Counter-example.** A material choice is changed in the ADR text itself. Later, nobody can tell why the first test parts were made from a different material.

## 6. Interfaces have two sides, a version and one owner per value

**Rule.** Each interface between two subsystems has its own document with both sides, a version x.y and a change history. A change raises the version (major if the other side is affected) and the other side is checked in the same step. Pinouts and similar tables have one source of truth (for example a harness YAML file); all other documents refer to it.

**Why.** Most integration failures happen at boundaries between domains: mechanics and electronics, electronics and firmware. A versioned, two-sided document forces both sides to agree on the same numbers.

**Counter-example.** A connector pinout is listed in the interface document, in the wiring notes and in the schematic. One of the three is updated; the board is built from another.

## 7. Plain text in Git, next to the design

**Rule.** Requirements, decisions, interfaces, verification plans and reports are Markdown (or YAML) files in the same repository as the CAD and schematic sources. Generated files (exports, images, reports from scripts) are reproducible and not edited by hand.

**Why.** Text diffs show what changed; tags freeze a consistent state; AI agents can read and write the files without special tools.

**Counter-example.** Requirements live in a spreadsheet on a shared drive. The CAD repository is tagged for a review, the spreadsheet is not, and the review checks the design against requirements from a later date.

## 8. Gates freeze a consistent state

**Rule.** At each gate (G1 concept to G5 acceptance) the documents are frozen with an annotated Git tag and a checklist is worked through. Specifications and automated check scripts frozen at a gate change only with an ADR and in a separate commit from the design change they would affect.

**Why.** Without a freeze, a review checks a moving target. Without the separation, a failing test can be "fixed" by weakening the test.

**Counter-example.** A design-rule check fails; in the same commit the trace width rule is relaxed and the layout changed. The review cannot tell which of the two made the check pass.

## 9. Validation and simulation are part of the design, not an afterthought

**Rule.** After every model change the model checks run (collisions, dimensions, mass, printability, electrical rules) and the key figures are compared with the previous run. Simulation (kinematics, load cases, circuits) is used where it is cheaper than a physical test, and tells the physical test where to measure; it does not replace it.

**Why.** Errors are cheapest when the model is still the only copy of the design.

**Counter-example.** A moving part is changed and checked only in the neutral position; at the end of its travel it collides with the housing.

## 10. Humans decide, agents prepare

**Rule.** AI agents draft, model, calculate, check and report. Decisions that change requirements, accept risks, release orders or close gates are taken by the responsible person and recorded as ADR. The agent that delegates work remains responsible for its result and inspects it (including images) before accepting it.

**Why.** Agents are fast and consistent with rules, but they cannot carry responsibility, and they may report success without evidence.

**Counter-example.** A sub-agent reports that a bracket is "finished and checked". Nobody looks at the rendering; the bracket is mirrored.

## 11. Completeness comes from the design, not from a list

**Rule.** Checks that ask "is everything ...?" take their list from the model or schematic. A part without a checked connection is an error, unless it is listed as a known gap.

**Why.** A list kept by hand shares the blind spots of its author.

**Counter-example.** A script checks 40 screw joints and reports 40 of 40 passed. Three main parts only touch each other; they have no screws, so they are not on the list.

## 12. Every check has found a fault

**Rule.** A passed verification counts only when the check has found a fault built in on purpose. The verification plan names it.

**Why.** A script that skips what it cannot find reports success for an empty model.

**Counter-example.** A collision check loads the wrong file name, compares nothing and prints 0 collisions.

## 13. "Met in model" is not "verified"

**Rule.** The two statuses are separate. `verified` needs all named verifications passed and at least one that is not a pure model check.

**Why.** One word for both hides how much has been shown on real parts.

**Counter-example.** A status table shows most requirements as met. No part has been built.

## 14. Critical assumptions have an owner

**Rule.** Every assumption that would change the design names who checks it, when (event or gate), and what fails if it is wrong.

**Why.** Calculations hide the assumptions they start from. A safety factor says nothing about a load that was guessed.

**Counter-example.** A lens position is assumed from a photo. The housing is printed; the lens does not fit.

## 15. A person releases every part

**Rule.** Before a part is printed, machined or ordered, the responsible person answers three questions in their own words: What holds it? How does it get in? What gives way? Agents prepare images and numbers, but do not fill in the answers.

**Why.** Answering takes a few minutes and forces a look at the part in its place. A question that cannot be answered is a finding.

**Counter-example.** Every check is green. Asked what holds the frame to the plate, nobody can name a screw.

## 16. Small and sufficient

**Rule.** HardSpec is a selection of established methods, scaled to small teams. Use an artifact only where it carries a number, an allocation or a check. Structure without content is left out.

**Why.** Process overhead that produces nothing checkable is abandoned first under time pressure, and takes the useful parts with it.
