# Verification

Verification shows that the design meets its requirements. In V-model terms, verification checks the product against its specification (built right), validation checks it against the intended use (right product). HardSpec plans both in one verification plan and keeps the evidence in `tests/`.

## Verification plan

One row per verification (VER-NN): name, all requirement IDs it covers, method, equipment, criterion with tolerance, when (gate or trigger), counter-test, last result, date, passed. Template: [../templates/verification-plan.md](../templates/verification-plan.md).

## Methods

Ordered by cost. Use the cheapest method that gives a reliable answer; use simulation to decide where the physical test has to measure.

| Method | Typical use | Evidence |
|---|---|---|
| **model / analysis** | dimensions, collisions, clearances, mass and buoyancy, centre of gravity, hand calculations, printability | output of a check script with commit hash |
| **simulation** | finite element analysis (stress, deflection, modes, heat), circuit simulation, kinematics | input deck, mesh or netlist, result files, convergence check |
| **inspection** | visual or dimensional check of a part, bill-of-material review against datasheets | checklist, photos, measured values |
| **test** | vacuum or pressure test, functional test, endurance test, current measurement, field test | test report with measurements |
| **review** | independent design review, gate review, constraint compliance (budget, tools) | review report with findings and resolution |

## Test reports

A report `tests/VER-NN-YYYY-MM-DD.md` records: item under test (commit, tag or serial number), requirements, tester, setup, check of the test rig itself, measurements (quantity, criterion, actual, unit), deviations, result, follow-up. Raw data next to it in `tests/VER-NN-YYYY-MM-DD/`. The short result goes into the verification plan. A failed test leads to an FMEA review and an open point or ADR. Template: [../templates/test-report.md](../templates/test-report.md).

**Check the test rig first.** Before a leak test, check pump, hose and plug on their own; before a current measurement, check the meter range. Otherwise a failure cannot be attributed.

## Counter-tests

A check that has never failed may be unable to fail. Before a passed result counts, the check has to find a fault that was built in on purpose: remove a screw from the model, thin a wall, open the vacuum plug, put a wrong rating into the parts list. The counter-test column names the fault and what the check reported.

- `open`: not done yet. The checker reports a known gap.
- `not applicable: <reason>`: allowed for plain measurements, with the reason.
- Empty with a passed result: error.

Repeat the counter-test when the check script changes. A useful counter-test includes the case that something is *missing*: many scripts skip parts they cannot find and then report success.

## What a result proves

| Status of the requirement | Needs | Means |
|---|---|---|
| `met in model` | at least one named verification passed (`yes` or `model yes`), none failed | the design should work as drawn |
| `verified` | all named verifications passed, at least one of them not a pure model check | shown on the real part, or by review of its documents |

The Passed column accepts `yes`, `model yes` (the model part of a combined verification passed, the physical part is open), `no` and `open`. Remarks belong in the Result column.

## Completeness: the part list comes from the model

A list of connections kept by hand contains the connections somebody thought of. A missing connection is missing from the list too, so the check passes. HardSpec therefore starts from the parts:

1. The model script exports every part of the assembly and every connection it has checked to a JSON file (`paths.connections`).
2. The checker follows the connections from the root part. Every part it does not reach is an error.
3. Parts that are held but not checked yet go into `open-connections.md` with one sentence on what is known. The checker counts them as known gaps. The list may only shrink; new parts are errors until someone deals with them.

Touching is not holding: two faces in contact are not a connection. Neither is a cable, braid or hose; export it with `"holds": false`, otherwise a moving part seems fixed because a wire leads to it. A connection names its fastener, joint or fit and has a criterion (engagement length, contact area, clamping). Format of the export: [../examples/minimal-project/cad/connections.json](../examples/minimal-project/cad/connections.json); the optional `sources` entry holds SHA-256 hashes of the model files, so that an outdated export is noticed.

## Automated checks

Wherever a criterion can be computed, write it as a script: CAD key figures, electrical rule check, design rule check, netlist rules, simulation limits, bill-of-material availability, harness consistency.

1. **Deterministic.** Same input, same result.
2. **Verdict from the exit code.** The script decides pass or fail. Neither the person nor the agent running it overrides the verdict with an assessment.
3. **Missing input fails.** A check whose input file is missing fails with a message; it is never silently skipped.
4. **Key figures are compared.** Each run writes its key figures; the previous run is kept for comparison. Deviations above a threshold are named in the commit message.
5. **No workarounds.** Not allowed: hiding rule-check errors with markers, changing pin types to silence warnings, adding rule exceptions, lowering severities, tuning simulation parameters until a check passes.
6. **Scope is stated.** The output says how many parts or cases exist and how many were checked.
7. **Iteration budget.** An agent fixing a failing check stops after a fixed number of attempts (for example ten) and reports the remaining failures.

## Frozen specification and check scripts

From gate G1 onwards, the machine-readable specification (limits, rules) and the check scripts are frozen.

- A failing check is fixed by changing the design.
- If a check is demonstrably wrong (datasheet page, calculation), it is changed only with an ADR stating the reason and source.
- **Separate commits:** the change to a test or specification is never in the same commit as the design change that is supposed to pass it. A reviewer must be able to see that the test was not weakened to fit the design.

## Independent review

Reviews of schematics, layouts and critical mechanical parts are done by a reviewer who did not create the design, with a fresh context and without the designer's rationale. For AI-assisted work this is a separate agent run, preferably with a different model than the one that produced the design. The reviewer reads datasheets and requirements, recalculates where numbers arise and reports findings with evidence. Each finding is resolved (commit) or rejected with a reason and a source. Template: [../templates/review-brief.md](../templates/review-brief.md).
