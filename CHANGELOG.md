# Changelog

All notable changes to this repository are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-12-14

First public form of the method, derived from its use in a multi-domain hardware project (housing, drive, cable harness, PCB).

### Added

- README with background (VDI 2221, VDI/VDE 2206, VDI 2222, VDI 2223, VDI 2225, ISO/IEC/IEEE 15288, INCOSE, IEC 60812, ADR, DIN SPEC 3105, OSHWA, OpenSpec), principles, artifacts, traceability, workflow, gates, agent rules, quick start.
- `docs/`: principles, artifacts, IDs and traceability, confidence levels, interfaces, decisions, verification, gates, FMEA, working with AI agents; variants for mechanical design, PCB, cable harness and firmware interface.
- `templates/`: requirements, verification plan, test report, ADR, interface, interface index, function structure, FMEA, gate review, design change, open points, agent brief, review brief, assembly step, project rules.
- `skill/hardspec/SKILL.md`: agent skill with the commands init, requirement, function, interface, decision, change, verification, gate, fmea, assembly, status, brief.
- `tools/hardspec_check.py`: consistency checker (standard library only) with configuration in `hardspec.toml`.
- `tests/`: pytest tests with a valid, a broken and a German fixture.
- `examples/minimal-project/`: complete fictional example; `examples/hardspec-de.toml` for German projects.
