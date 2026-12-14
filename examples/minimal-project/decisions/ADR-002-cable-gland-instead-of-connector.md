# ADR-002: Cable gland instead of a panel connector

- **Date:** 2026-02-20
- **Status:** accepted
- **Decided by:** owner
- **Requirements:** REQ-01.2, REQ-03
- **Verifications:** VER-02, VER-03
- **Interfaces:** IF-02 (1.0 → 2.0)
- **Supersedes:** –

## Context

IF-02 1.0 used an M8 panel connector with a 4-pin pigtail to the PCB. The rated IP class of the available panel connectors applies only when mated; the pod is installed and removed in the field, where an unmated connector may get wet.

## Options

| Option | Advantage | Disadvantage |
|---|---|---|
| 1. M8 panel connector (status quo) | cable replaceable | sealing only when mated; extra pigtail and solder joints |
| 2. M12 × 1.5 cable gland, cable terminated on a PCB terminal block | no unmated state; fewer joints | cable not replaceable without opening the lid |

## Decision

The cable enters through an M12 × 1.5 cable gland and is terminated on a 4-pole terminal block on the PCB.

## Rationale

Sealing must not depend on handling in the field; the cable is expected to last as long as the pod.

## Consequences

- Interfaces: IF-02 changes on the PCB side (terminal block instead of pigtail header) → major version 2.0. Pinout moves to `harness/sensor-cable.yaml`.
- Model: M12 thread in the end wall of the body.
- Requirements: REQ-01.2 rewritten for the gland.
- Open points: gland torque (OP-01), clamping range against cable tolerance (OP-03).
