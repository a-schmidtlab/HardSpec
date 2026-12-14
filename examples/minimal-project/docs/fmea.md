# FMEA: SP-1 sensor pod

Status 2026-03-14. Rating 1 … 10: **O** occurrence, **S** severity, **D** detection (10 = hard to detect). RPN = O × S × D. Action required for RPN ≥ 100 or S ≥ 8. Ratings are assumptions and are reviewed after every design change to seals, cable or mounting.

| ID | Item / function | Failure mode | Cause | Effect | Detection | Action (REQ / ADR / VER) | O | S | D | RPN | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-01 | Lid seal (F-1.1) | leak at the lid | groove out of tolerance, dirt on the sealing face, porous material | water on PCB, pod lost | vacuum test before use | ADR-003 milled PC; VER-01 groove check; VER-02 after every assembly | 3 | 9 | 3 | 81 | 2026-03-12 |
| FM-02 | Cable gland (F-1.2) | leak at the cable entry | torque too low, cable outside clamping range | water on PCB | vacuum test; immersion | VER-02, VER-03; OP-01 torque; OP-03 clamping range | 4 | 9 | 3 | 108 | 2026-03-12 |
| FM-03 | Supply input (F-3.1) | PCB damaged | reverse polarity at the host terminal | no data | function check after installation | REQ-03.1; VER-04 | 3 | 6 | 2 | 36 | 2026-03-12 |
| FM-04 | PCB mounting (F-2.1) | PCB loose | inserts pulled out, vibration in transport | intermittent contact | inspection | IF-01 torque 0.4 Nm; VER-01 | 2 | 5 | 4 | 40 | 2026-03-12 |
