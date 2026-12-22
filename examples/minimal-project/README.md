# Example: SP-1 sensor pod

A fictional, deliberately small HardSpec project: a waterproof enclosure for a sensor PCB, connected by a single cable through a cable gland. All names, values and dates are invented for illustration; they are internally consistent and pass `tools/hardspec_check.py`, which reports three known gaps: one open assumption, one part without a checked connection, one part not released.

```
python3 ../../tools/hardspec_check.py .
```

| File | Content |
|---|---|
| [CLAUDE.md](CLAUDE.md) | project rules for the AI agent (filled-in copy of the template) |
| [hardspec.toml](hardspec.toml) | prefixes and paths for the checker |
| [requirements.md](requirements.md) | 10 requirements on two levels (S, SS) |
| [verification-plan.md](verification-plan.md) | 5 verifications |
| [assumptions.md](assumptions.md) | two assumptions, one still open |
| [releases.md](releases.md) | body and lid released, PCB not yet |
| [cad/connections.json](cad/connections.json) | parts and checked connections, as a model script would write them |
| [open-connections.md](open-connections.md) | the cable, whose clamping is not checked yet |
| [open-points.md](open-points.md) | open points OP-01 to OP-03 |
| [decisions/](decisions/) | ADR-001 (superseded), ADR-002, ADR-003 |
| [interfaces/](interfaces/README.md) | IF-01 (mechanical, v1.1), IF-02 (electrical, v2.0) |
| [harness/sensor-cable.yaml](harness/sensor-cable.yaml) | single source of the cable pinout (WireViz format) |
| [docs/function-structure.md](docs/function-structure.md) | function tree, allocation, architecture, N² matrix |
| [docs/fmea.md](docs/fmea.md) | four FMEA rows |
| [docs/gate-preliminary-2026-03.md](docs/gate-preliminary-2026-03.md) | G2 review, passed with conditions |
| [tests/VER-02-2026-03-12.md](tests/VER-02-2026-03-12.md) | test report of the vacuum test |

The story behind the files: the first enclosure was to be 3D printed in PETG (ADR-001). The vacuum test VER-02 failed on the printed part, so the body is now milled from polycarbonate (ADR-003, supersedes ADR-001). Replacing the panel connector by a cable gland (ADR-002) changed the PCB side of the cable interface, so IF-02 went from 1.0 to 2.0.
