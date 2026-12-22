# Requirements: SP-1 sensor pod

Status 2026-03-14. Levels: S system, SS subsystem (EN enclosure, CA cable assembly, PB sensor PCB; see `docs/function-structure.md`), C component. Verifications: `verification-plan.md`. `met in model`: a model check has passed, nothing has been shown on hardware yet. `verified`: all named verifications have passed, at least one of them on the real part or its documents.

## Tree

- REQ-01 Dry when submerged [S]
  - REQ-01.1 Lid seal [SS (EN)]
  - REQ-01.2 Cable entry seal [SS (CA)]
- REQ-02 Operating temperature [S]
  - REQ-02.1 PCB temperature rating [SS (PB)]
- REQ-03 Supply over the cable [S]
  - REQ-03.1 Reverse polarity protection [SS (PB)]
- REQ-04 Outer dimensions [S]
  - REQ-04.1 Wall thickness [SS (EN)]
- REQ-05 Mass [S]

## Requirements

| ID | Level | Parent | Requirement | Value | Source | Confidence | Method | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| REQ-01 | S | – | The enclosure keeps the PCB dry when submerged at 2 m water depth for 72 h. | 0.2 bar, 72 h, no water ingress | product brief 2026-01-12 | decided | test: immersion with humidity indicator | VER-03 | in progress |
| REQ-01.1 | SS (EN) | REQ-01 | The lid seal is an axial O-ring with compression inside the manufacturer range. | compression 20 … 30 % | O-ring manufacturer design table; ADR-003 | datasheet | model check of groove dimensions; vacuum test | VER-01, VER-02 | in progress |
| REQ-01.2 | SS (CA) | REQ-01 | The cable entry is sealed by an M12 × 1.5 cable gland rated IP68 for the cable diameter used. | cable Ø 4.5 … 6.0 mm in clamping range | ADR-002; gland datasheet | datasheet | vacuum test; immersion | VER-02, VER-03 | in progress |
| REQ-02 | S | – | The pod operates at ambient temperatures from −10 to +45 °C. | −10 … +45 °C | product brief 2026-01-12 | decided | review of component ratings | VER-05 | verified |
| REQ-02.1 | SS (PB) | REQ-02 | Every PCB component is rated for at least −20 to +70 °C. | ≥ −20 … +70 °C | derived from REQ-02 with 25 K margin for self-heating | assumption | datasheet review | VER-05 | verified |
| REQ-03 | S | – | The pod runs from 5 V supplied over the cable and draws at most 0.5 W on average. | 5 V ± 5 %, ≤ 0.5 W | product brief 2026-01-12 | decided | test: current measurement | VER-04 | open |
| REQ-03.1 | SS (PB) | REQ-03 | The PCB survives reverse polarity of the supply. | −6 V continuous, no damage | wiring error observed on a predecessor (owner, 2026-01-20) | assumption | test: apply −6 V for 60 s, then function check | VER-04 | open |
| REQ-04 | S | – | The outer dimensions without cable gland do not exceed the mounting slot of the host frame. | ≤ 120 × 80 × 60 mm | host frame drawing rev. B | datasheet | model check | VER-01 | met in model |
| REQ-04.1 | SS (EN) | REQ-04 | Enclosure walls are at least 3 mm thick. | ≥ 3.0 mm | ADR-003; pressure calculation 0.2 bar with safety factor 4 | model | model check | VER-01 | met in model |
| REQ-05 | S | – | The pod with 1 m of cable weighs at most 400 g. | ≤ 400 g | product brief 2026-01-12 (handling limit); value under review, OP-02 | open | – | – | open |
