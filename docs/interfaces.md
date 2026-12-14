# Interfaces

An interface is everything two subsystems must agree on: geometry, fits and fasteners; loads; connectors and pinouts; voltages and currents; protocols; heat flow; fluid paths. HardSpec keeps one document per interface, with both sides, a version and a change history.

## Finding the interfaces

Interfaces come from the system architecture in the function structure ([artifacts.md](artifacts.md#function-structure-docsfunction-structuremd)):

1. List the subsystems inside the project scope and the external systems they touch (purchased devices, firmware projects, the operating environment).
2. Draw the architecture diagram with subsystems as nodes and interfaces as edges.
3. Fill the **N² matrix**: subsystems as rows and columns, each cell holds the IF IDs between the two. An empty cell means "no direct interface"; power or signals then pass through a third subsystem.

Every edge gets an interface document. An edge without one is an open point and blocks gate G2 or G3 (see [gates.md](gates.md)).

```mermaid
flowchart LR
  EN["EN Enclosure"] -- "IF-01 mounting" --- PB["PB PCB"]
  CA["CA Cable assembly"] -- "IF-02 termination, pinout" --- PB
  CA -. "IF-03 planned" .- EN
```

| | EN | CA | PB |
|---|---|---|---|
| **EN** | – | IF-03 (planned) | IF-01 |
| **CA** | IF-03 (planned) | – | IF-02 |
| **PB** | IF-01 | IF-02 | – |

## The interface document

Template: [../templates/interface.md](../templates/interface.md).

- **Header:** ID, title, version x.y, date, status, side A and side B (subsystem, parts, responsible person or supplier), type (mechanical, electrical, data, thermal, fluid), references (REQ IDs, ADRs).
- **Specification table:** item | side A provides | side B provides | value / tolerance | confidence | source. Values are copied with their source from requirements, ADRs, parameter files or datasheets, not invented in the interface document.
- **Type-specific sections:** connector with pinout reference, electrical values, protocol (physical layer, rate, command set reference), thermal values, loads.
- **Verification:** the VER IDs that check this interface.
- **Open points:** conflicting values (both written down), missing values.
- **Change history:** version, date, change, REQ ID or ADR.

## Version rule

| Change | Version | Example |
|---|---|---|
| Correction without effect on the other side | minor: 1.2 → 1.3 | typo, source added, confidence improved from assumption to datasheet |
| Change that affects the other side | major: 1.3 → 2.0 | dimension, position, pinout, load, voltage, protocol |
| First draft | 0.1 | values still open |
| Both sides agree, no main value open | 1.0, status `valid` | |
| Replaced by another document | status `superseded by IF-NN` | |

Every change names a REQ ID or ADR in the change history. **The other side is checked in the same step:** its model, schematic or document is updated, or an open point is created. At every gate the interface versions are frozen with the Git tag.

## Single source of truth for tables

Pinouts, wire lists and similar tables are the most frequently duplicated information in hardware projects, and duplicates diverge. HardSpec keeps them in exactly one machine-readable source, for example a [WireViz](https://github.com/wireviz/WireViz) YAML file per cable harness, from which images, bills of material and a check report are generated. Interface documents, wiring notes and schematics refer to that file and do not repeat contact numbers. A change follows a fixed sequence:

1. Edit the YAML.
2. Run the generator and its check script; the check report must be free of errors.
3. If a schematic is generated or checked from the same net names, run its consistency check.
4. Look at the generated images.
5. Raise the version of the affected interface documents.

Details: [variants/cable-harness.md](variants/cable-harness.md).

## Checklist for an interface change

- [ ] Reference (REQ ID or ADR) named
- [ ] Version raised according to the rule; change history row added
- [ ] Index in `interfaces/README.md` updated
- [ ] Other side checked and updated, or open point created
- [ ] Model or schematic checks run on both sides
- [ ] `tools/hardspec_check.py` passes
