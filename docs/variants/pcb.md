# Variant: printed circuit boards

This variant applies to PCB projects, either stand-alone or as a sub-project of a device. It replaces the mechanical key-figure run with a chain of automated check steps and adds an independent review.

## Layout

| Path | Content |
|---|---|
| `spec/requirements.yaml` | machine-readable limits (rail voltages, tolerances, ripple, currents, temperature ranges); each value with its REQ ID and source |
| `spec/fab.yaml` | manufacturer rules (clearances, drill sizes, stack-up, impedance table) |
| `hw/` | schematic and layout sources (for example KiCad, hierarchical sheets per function block) |
| `sim/` | circuit simulation testbenches (for example ngspice); only unencrypted models |
| `checks/` | test scripts (for example pytest) for each check step |
| `ref/` | datasheets, reference designs, stock extracts with source and retrieval date |
| `out/` | generated: rule-check reports, netlist, manufacturing data; never edited by hand |

When the PCB is a sub-project of a device, prefix its IDs (for example PREQ, PVER, PADR, PIF) and reference the parent project's IDs as `HW:<ID>`. Net names and connector pinouts come from the parent project's single source (for example the harness YAML) and are not duplicated.

## Automated check steps

Each step is deterministic; pass or fail is decided by the exit code.

| Step | Check | Example tool call |
|---|---|---|
| ERC | electrical rule check: 0 errors; warnings only with documented reason | `kicad-cli sch erc --format json --exit-code-violations` |
| Netlist rules | decoupling per supply pin as in the datasheet; strapping pins defined; one source per rail; no floating inputs on enable, reset, boot and driver inputs; clock with exactly one source; connector net names equal to the harness source | export netlist, then pytest rules |
| Simulation | output voltage within tolerance over the input range; phase and gain margin; load step; ripple; soft start and inrush; Monte Carlo over tolerances including capacitor DC-bias derating | ngspice batch run, then pytest on results |
| BOM and stock | every part available at the assembler with margin, or marked as consigned; package matches footprint; temperature range and datasheet per part | pytest on BOM and stock extract |
| DRC | manufacturer rules, impedance-controlled pairs, length matching, minimum widths for power nets, isolation distances; 0 errors, 0 unrouted, schematic parity | `kicad-cli pcb drc --format json --exit-code-violations --schematic-parity` |
| Manufacturing data | Gerber layers, drill file, BOM and placement files consistent; rotation corrections checked in the assembler's preview | export, then pytest on files |

A runner script executes a self-test of the checking code first, then the exports, then the tests per step, and writes key figures (errors, warnings, rules passed, margins, part counts, cost) for comparison with the previous run.

## Rules specific to PCBs

1. **Specification and checks frozen after G1.** A failing check is fixed by changing the design. A wrong check is changed only with an ADR and in its own commit.
2. **No workarounds:** no "no connect" markers or pin-type changes to hide ERC errors, no DRC exclusions, no lowered severities, no tuned simulation parameters.
3. **No invented values.** Component values, pinouts and limits only from datasheet, reference design, `spec/` or the parent project. Symbols and footprints from generators are checked against the datasheet (pin list, package dimensions, pin 1) and marked as checked.
4. **Models are tested before use.** A new SPICE model is loaded in a minimal testbench first; if it fails, the part is marked "not simulated" rather than worked around.
5. **Iteration budget** per check step and task (for example 10 runs), then a report of the remaining failures.
6. **Independent reviews** of schematic (before G2) and layout (before G3) by a separate agent with fresh context and a different model; see [../ai-agents.md](../ai-agents.md#independent-review).
7. **Orders** are released by the responsible person at G3.

## Gates for PCBs

| Gate | Question | Mandatory |
|---|---|---|
| G1 Concept | Is the scope clear, are the parts available? | requirements and `spec/` complete, parts list with stock status, check scripts written and frozen |
| G2 Schematic | Is the schematic right? | ERC, netlist rules, simulation, BOM passed; schematic review without open findings |
| G3 Order release | Is the board ready to manufacture? | DRC and manufacturing data passed; layout review without open findings; cost estimate; release by the responsible person |
| G4 Test readiness | Are boards and equipment ready? | boards delivered, visual inspection, test firmware, current-limited supply |
| G5 Acceptance | Does the board meet its requirements in the device? | bring-up and system tests passed or justified open |

Bring-up replaces the assembly instruction: power rails one by one with current limit, then interfaces, each step with expected values prepared in advance.
