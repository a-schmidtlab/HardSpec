# ADR-003: Enclosure body milled from polycarbonate

- **Date:** 2026-02-24
- **Status:** accepted
- **Decided by:** owner
- **Requirements:** REQ-01, REQ-01.1, REQ-04.1
- **Verifications:** VER-01, VER-02
- **Interfaces:** IF-01 (1.0 → 1.1, source updated, no change for the PCB side)
- **Supersedes:** ADR-001

## Context

VER-02 on the PETG print (2026-02-10) showed a pressure drop of 180 mbar in 15 min against a limit of 20 mbar. A soap test located the leak along the layer lines of the groove floor.

## Options

| Option | Advantage | Disadvantage |
|---|---|---|
| 1. Keep PETG, seal the groove with epoxy | in-house | extra manual step, long-term behaviour unknown |
| 2. Mill body and lid from polycarbonate | dense material, machined groove | supplier lead time two weeks |
| 3. Mill from aluminium | stiff, dense | mass, corrosion protection needed |

## Decision

Body and lid are milled from polycarbonate; wall thickness stays 3.5 mm.

## Rationale

Option 2 removes the leak path instead of covering it; polycarbonate keeps the mass below the estimate for REQ-05.

## Consequences

- Model: groove dimensions unchanged; material density updated.
- Verification: VER-02 repeated on the PC body.
- Bill of materials: two milled parts instead of two printed parts.
- ADR-001: status set to superseded by ADR-003.
