# Gate review <G-name>, <YYYY-MM>

<!-- Copy to docs/gate-<name>-YYYY-MM.md (concept, preliminary, critical, test-ready, acceptance).
     Work through all items; unchecked items become conditions with owner and due gate.
     After the commit: git tag -a gate-<name>-YYYY-MM -m "<gate>, <date>, documents: ..." -->

- **Gate:** <G1 concept | G2 preliminary | G3 critical / manufacturing readiness | G4 test readiness | G5 acceptance>
- **Date:** <YYYY-MM-DD>
- **Participants:** <roles>
- **Baseline:** commit <hash>, tag `gate-<name>-YYYY-MM`
- **Result:** <passed | passed with conditions | not passed>

## Frozen documents

| Document | Path | Status |
|---|---|---|
| Requirements | `requirements.md` | |
| Verification plan | `verification-plan.md` | |
| Function structure and architecture | `docs/function-structure.md` | |
| Interfaces | `interfaces/IF-*.md` | version per IF |
| Decisions | `decisions/` | ADR-001 … ADR-NNN |
| Checker | `python3 tools/hardspec_check.py .` | <PASS/FAIL, errors, warnings, known gaps> |

## Checklist (all gates)

- [ ] Every requirement names a verification, or has status open with an entry in `open-points.md`
- [ ] Hierarchy without orphans; S rows without parent; tree view current
- [ ] Every verification lists all requirements that point to it; status for this gate entered
- [ ] Every requirement allocated to a leaf function or listed as a gap
- [ ] Every edge of the architecture has an interface document; versions and index current; change history with REQ ID or ADR
- [ ] All decisions since the last gate recorded as ADR
- [ ] Open points current, with owners
- [ ] Known gaps of the checker read out one by one: open counter-tests, parts without a checked connection, open assumptions, parts not released
- [ ] Every part to be manufactured checked against `design-rules.md`; exceptions with a reason, violations as open points
- [ ] Every part to be manufactured released by the responsible person (three questions, G3 and before any earlier print or machining)
- [ ] Latest key figures of the model or design recorded
- [ ] Working tree clean, annotated tag set

## Gate specific

<!-- Keep the block of the current gate, delete the others. -->

**G1 concept:** task clarified; existing parts and constraints recorded with confidence levels; concept with rejected alternatives; main dimensions estimated; verification programme outlined; first ADRs; specification and check scripts written and frozen (where automated checks are planned).

**G2 preliminary:** model without collisions over the full range of motion; envelope and main dimensions meet the S requirements; mass and load balance; preliminary analyses (FEA, thermal, circuit simulation); all interfaces drafted; schematic checks passed and reviewed (electronics).

**G3 critical / manufacturing readiness:** seals and fits from manufacturer tables; analyses confirmed; drawings and manufacturing data complete; bill of materials with suppliers and prices; all interfaces valid (≥ 1.0); layout checks passed and reviewed (electronics); release for ordering by the responsible person (quote it).

**G4 test readiness:** test items built and identified; test equipment available and checked; report templates prepared; firmware version named.

**G5 acceptance:** all verifications passed or justified open; user manual; assembly instruction with images; spare parts list; acceptance record signed.

## Conditions and open points

| No | Item | Owner | Due |
|---|---|---|---|
| C1 | | | |
