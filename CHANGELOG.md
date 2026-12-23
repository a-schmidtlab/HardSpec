# Changelog

All notable changes to this repository are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Design rules for parts: catalogue `docs/design-rules.md` (DR-01 to DR-23: edges and lead-ins, printed and machined parts, assembly, wet use, marking) with reasons, checks and sources; template `design-rules.md` for project values and exceptions; skill command `design-rules`; steps in the design-change, gate-review and agent-brief templates.

The checker is unchanged; it does not read `design-rules.md` yet.

## [0.2.0] - 2026-12-22

Five rules added after a design review found a main joint missing although all checks were green.

### Added

- Completeness from the model: the checker reads an exported part list with checked connections; a part that does not hang on the root part is an error unless listed in `open-connections.md`.
- Counter-tests: every passed verification names a fault built in on purpose that it has found.
- Assumption register `assumptions.md` (ASM-NN) with person, time and consequence.
- Release list `releases.md`: the responsible person answers three questions per part before it is made.
- Severity INFO for known gaps; the summary counts them, the exit code ignores them.
- Skill commands `assumption` and `release`; principles 11 to 15; templates for the new files.

### Changed

- Status `met` is replaced by `met in model` and `verified`, both tied to the results in the verification plan. The Passed column accepts only `yes`, `model yes`, `no`, `open`.
- Example project and fixtures extended; the example now shows three known gaps.

### Upgrading from 0.1.0

Rename `met`, add the Counter-test column, copy the new templates. To migrate step by step, switch single checks off in `hardspec.toml` under `[checks]`: `status_evidence`, `countertests`, `connections`, `assumptions`, `releases`.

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
