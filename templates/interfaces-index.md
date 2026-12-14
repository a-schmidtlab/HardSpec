# Interfaces: <project>

<!-- Copy to interfaces/README.md. One row per interface document; keep version and status equal to the document
     (the checker warns on mismatches). Link each ID to its file once it exists. Subsystem codes from docs/function-structure.md. -->

One document per edge of the architecture (`docs/function-structure.md`, section 4). Subsystems: <CODE name, CODE name, ...>; external: <CODE name, ...>.

## Index

| ID | Title | Version | Status | Side A | Side B | Type |
|---|---|---|---|---|---|---|
| IF-01 | <title> | 0.1 | draft | <code> | <code> | <type> |

## Version rule

- Version x.y. **y** rises for a correction that does not affect the other side (typo, source added, confidence improved). **x** rises for a change that affects the other side (dimension, position, pinout, load, protocol).
- Every change names a REQ ID or ADR in the change history; the other side is checked in the same step.
- Status: draft (0.y), valid (≥ 1.0), superseded (reference to the successor).
- At every gate the state is frozen with the tag `gate-<name>-YYYY-MM`.
