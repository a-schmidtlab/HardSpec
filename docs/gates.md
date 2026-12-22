# Gates

A gate is a hold point at which a consistent state of all documents is frozen and checked against a list of questions. HardSpec uses five gates, following the usual sequence of design reviews in systems engineering (concept, preliminary, critical, test readiness, acceptance). Small projects may merge gates; they should not skip the freeze.

| Gate | Name | Question | Typical inputs | Result | Freeze |
|---|---|---|---|---|---|
| **G1** | Concept | Is the solution right in principle, are key parts available? | clarified task, requirements S level, function structure, concept with rejected alternatives, first ADRs, verification programme outline | concept accepted; open points with owners | requirements (S), concept, ADRs; specification and check scripts (where automated checks are planned) |
| **G2** | Preliminary design | Do the main dimensions work, does everything fit? | model without collisions, mass and load balance, preliminary calculations or FEA, interfaces drafted, schematic (electronics) | main dimensions and architecture fixed | requirements (S, SS), architecture, interfaces ≥ 0.x with all edges, model state |
| **G3** | Critical design / manufacturing readiness | Is the design ready to be manufactured and ordered? | confirmed analyses, drawings and manufacturing data, complete bill of materials with suppliers and prices, all interfaces valid (≥ 1.0), layout passed rule checks and independent review | release for ordering (by the responsible person) | all design data, manufacturing data, bill of materials |
| **G4** | Test readiness | Are test items and test equipment ready? | built prototype, test equipment, test report templates, firmware version for tests | tests may start | test items (serial numbers), test procedures |
| **G5** | Acceptance | Does the product meet all requirements? | all verifications passed or justified as open, user manual, assembly instruction, spare parts list | accepted / accepted with conditions / rejected | complete documentation of the released version |

## Procedure

1. Copy the checklist [../templates/gate-review.md](../templates/gate-review.md) to `docs/gate-<name>-YYYY-MM.md` (names: concept, preliminary, critical, test-ready, acceptance; or project-specific).
2. Work through the general checklist and the gate-specific items.
3. Run `tools/hardspec_check.py`; record the result in the gate file.
4. Commit all documents, then set an **annotated** tag: `git tag -a gate-<name>-YYYY-MM -m "G2 preliminary review, YYYY-MM-DD, documents: ..."`.
5. Write the result at the top of the gate file: passed / passed with conditions / not passed. Conditions become open points with owner and due gate.

## General checklist (every gate)

- [ ] Every requirement names a verification, or has status `open` with an open point
- [ ] Hierarchy without orphans: every SS and C row has an existing parent; S rows have none; tree view current
- [ ] Every verification lists all requirements that point to it; status per verification for this gate entered
- [ ] Every requirement allocated to at least one leaf function, or listed as a gap
- [ ] Every edge of the architecture has an interface document; versions and index current; change history names REQ IDs or ADRs
- [ ] All decisions since the last gate recorded as ADR
- [ ] Open points current, with owners
- [ ] Known gaps of the checker read out one by one: open counter-tests, parts without a checked connection, open assumptions, parts not released
- [ ] Every part to be manufactured released by the responsible person (three questions, G3 and before any earlier print or machining)
- [ ] Latest key figures of the model or design recorded
- [ ] `tools/hardspec_check.py` passes
- [ ] Working tree clean, annotated tag set

## Open points at a gate

Open points are not a failure; unrecorded open points are. Each open point at a gate has an owner and the gate by which it must be closed. A gate may pass with conditions when the open points do not invalidate the question of the gate.

## Releases that cost money

Gates that trigger spending (ordering PCBs, machining, materials) are released only by the responsible person, with the release recorded in the gate file. Agents prepare manufacturing data, bills of material and cost estimates; they do not place orders.
