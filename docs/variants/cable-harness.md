# Variant: cable harness

Cable harnesses connect mechanics and electronics and are documented in many places at once: the interface document, the wiring notes, the schematic, the CAD routing, the bill of materials. HardSpec keeps the harness in one machine-readable source and generates everything else.

## Single source

| File | Content |
|---|---|
| `electronics/harness/<strand>.yaml` | one [WireViz](https://github.com/wireviz/WireViz) file per strand: connectors, pins, wires, colours, gauges, lengths, connections |
| `electronics/harness/nets.yaml` | the project's net names with voltage, continuous and peak current, colour code and source; used by the harness files and the schematic |
| `electronics/harness/lengths.py` (optional) | reads cable routes from the CAD model and writes cut lengths (route length × factor + end allowances) |
| `electronics/harness/generate.py` | runs WireViz for each strand and the consistency checks; writes images, BOM and a check report |
| `electronics/harness/export/` | generated images, BOMs, pinout tables and `check.txt`; not edited by hand |

## Checks in the generator

- every wire has two ends; no pin used twice unless declared as a splice
- every net name exists in `nets.yaml`; wire colour matches the colour code of the net
- wire gauge sufficient for the net's current (with derating), contact rating of the connector not exceeded
- cut lengths in the YAML equal the lengths derived from the model (if `lengths.py` is used)
- the generated pinout matches the net names in the schematic (if the schematic is generated or checked from the same names)

The report lists all findings; the run fails if there is any error.

## Change procedure

1. Change only the YAML (and `nets.yaml` for new nets).
2. Run the generator; the check report must be free of errors.
3. Run the schematic consistency check if applicable.
4. Look at the generated images.
5. Raise the version of the affected interface documents (major if the other side is affected) and name the REQ ID or ADR.

Interface documents and wiring notes refer to the YAML and the generated pinout tables. They do not repeat contact numbers.

Example: [../../examples/minimal-project/harness/sensor-cable.yaml](../../examples/minimal-project/harness/sensor-cable.yaml).
