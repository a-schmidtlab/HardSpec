# IF-01 Enclosure ↔ sensor PCB

| Field | Value |
|---|---|
| ID | IF-01 |
| Title | PCB mounting in the enclosure |
| Version | 1.1 |
| Date | 2026-02-24 |
| Status | valid |
| Side A | EN enclosure (body); designer |
| Side B | PB sensor PCB; designer |
| Type | mechanical |
| References | REQ-04, REQ-04.1, ADR-003 |

## 1. Specifications

| Item | Side A | Side B | Value / tolerance | Confidence | Source |
|---|---|---|---|---|---|
| PCB outline | pocket 72 × 52 mm | board 70 × 50 mm | clearance 1.0 mm per side | model | CAD `cad/params.py` PCB_POCKET; PCB layout |
| Mounting | four bosses with M2.5 brass inserts | four holes Ø 2.7 mm at 4.0 mm from the edges | position ± 0.1 mm | model | CAD; PCB layout |
| Height above floor | boss height 5.0 mm | bottom-side components ≤ 3.0 mm | 2.0 mm clearance | model | REQ-04 |
| Component height top side | lid inner height 35 mm above PCB | tallest part 18 mm (terminal block) | ≥ 10 mm clearance | model | REQ-04 |
| Screw torque | – | – | 0.4 Nm | assumption | insert manufacturer range 0.3 … 0.5 Nm |

## 2. Verification

VER-01 checks pocket, boss positions and clearances in the model after every change.

## 3. Open points

None.

## 4. Change history

| Version | Date | Change | Reference |
|---|---|---|---|
| 0.1 | 2026-02-02 | first draft | REQ-04 |
| 1.0 | 2026-02-05 | both sides confirmed, status valid | REQ-04, ADR-001 |
| 1.1 | 2026-02-24 | material of the body changed to PC; no dimension changed, PCB side unaffected | ADR-003 |
