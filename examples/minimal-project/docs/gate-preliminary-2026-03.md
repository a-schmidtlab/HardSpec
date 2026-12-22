# Gate review G2 preliminary, 2026-03

- **Gate:** G2 preliminary design review
- **Date:** 2026-03-14
- **Participants:** owner, designer
- **Baseline:** commit 7c41e0d, tag `gate-preliminary-2026-03`
- **Result:** passed with conditions

## Frozen documents

| Document | Path | Status |
|---|---|---|
| Requirements | `requirements.md` | 2026-03-14 |
| Verification plan | `verification-plan.md` | 2026-03-14 |
| Function structure and architecture | `docs/function-structure.md` | 2026-03-14 |
| Interfaces | `interfaces/IF-01` 1.1, `interfaces/IF-02` 2.0 | valid |
| Decisions | `decisions/ADR-001` … `ADR-003` | |
| Checker | `python3 tools/hardspec_check.py .` | PASS, 0 errors, 0 warnings, 3 known gaps |

## Checklist (all gates)

- [x] Every requirement names a verification, or has status open with an entry in `open-points.md` (REQ-05 → OP-02)
- [x] Hierarchy without orphans; tree view current
- [x] Every verification lists all requirements that refer to it
- [x] Every requirement allocated to a leaf function or listed as a gap
- [ ] Every edge of the architecture has an interface document → condition C1
- [x] All decisions since the last gate recorded as ADR
- [x] Known gaps of the checker read out: ASM-01 (due G4), cable clamping (C1), PCB not released
- [x] Open points current with owner
- [x] Latest model check result recorded (VER-01, commit 3f2a9c1)
- [x] Working tree clean, tag set

## G2 specific

- [x] Main dimensions fit (VER-01: 112 × 74 × 52 mm ≤ 120 × 80 × 60 mm)
- [x] Seal concept verified on hardware (VER-02 passed on PC body)
- [x] Component ratings reviewed (VER-05)
- [ ] Supply current measured → planned for G4 (VER-04)

## Conditions and open points

| No | Item | Owner | Due |
|---|---|---|---|
| C1 | Write IF-03 enclosure ↔ cable assembly (gland clamping range), OP-03 | designer | G3 |
| C2 | Gland torque for PC thread, OP-01 | designer | G3 |
| C3 | Confirm or drop the mass limit REQ-05, OP-02 | owner | G3 |
