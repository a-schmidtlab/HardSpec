# Interfaces

One document per edge of the architecture (`docs/function-structure.md`, section 4). Subsystems: EN enclosure, CA cable assembly, PB sensor PCB.

## Index

| ID | Title | Version | Status | Side A | Side B | Type |
|---|---|---|---|---|---|---|
| [IF-01](IF-01-enclosure-pcb.md) | PCB mounting in the enclosure | 1.1 | valid | EN | PB | mechanical |
| [IF-02](IF-02-cable-pcb.md) | Cable termination and pinout on the PCB | 2.0 | valid | CA | PB | electrical, mechanical |

## Version rule

- Version x.y. **y** rises for a correction that does not affect the other side (typo, source added, confidence improved). **x** rises for a change that affects the other side (dimension, position, pinout, load, protocol).
- Every change names a requirement ID or ADR in the change history; the other side is checked in the same step.
- Status: draft (0.y), valid (≥ 1.0), superseded (with reference to the successor).
