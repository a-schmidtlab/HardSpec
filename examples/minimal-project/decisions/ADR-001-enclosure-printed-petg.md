# ADR-001: Enclosure body 3D printed in PETG

- **Date:** 2026-02-03
- **Status:** superseded by ADR-003
- **Decided by:** owner
- **Requirements:** REQ-01, REQ-01.1, REQ-04.1
- **Verifications:** VER-01, VER-02
- **Interfaces:** IF-01
- **Supersedes:** –

## Context

The enclosure needs a body and a lid with an O-ring groove, at most 120 × 80 × 60 mm (REQ-04). Five prototypes are planned. A desktop FDM printer is available; milling would be ordered from a supplier.

## Options

| Option | Advantage | Disadvantage |
|---|---|---|
| 1. FDM print, PETG, 100 % infill | in-house, hours per part, cheap | layer porosity under pressure unknown |
| 2. Milled polycarbonate | dense material, good sealing surface | supplier lead time two weeks, higher cost |

## Decision

The body and lid are printed in PETG with 100 % infill.

## Rationale

Fast iteration during concept; the vacuum test VER-02 will show whether the print is tight enough.

## Consequences

- Model: wall 3.5 mm, groove printed and not post-machined.
- Verification: VER-02 on the first print decides whether this holds.
- Open points: none.
