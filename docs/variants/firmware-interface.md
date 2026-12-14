# Variant: firmware interface

Firmware is often developed in a separate repository or by another team. HardSpec treats the boundary between the hardware and the firmware as an interface like any other, with its own document, version and change history.

## Interface document

The firmware interface document (for example `interfaces/IF-09-controller-firmware.md`) contains:

- **Pin and peripheral allocation:** signal name (same as the net name in the schematic and harness source), MCU pin, direction, level, pull-up or pull-down, boot behaviour. If the allocation lives in a schematic or a machine-readable file, refer to it.
- **Electrical limits the firmware must respect:** maximum PWM duty, current limits, timing of enable sequences, sensor addresses.
- **Protocol:** physical layer, rate, framing, command set (reference to the firmware repository's specification with version or tag), error handling, timeouts and watchdog or dead-man behaviour.
- **Safe states:** what the hardware does at reset, during boot, and when the firmware stops responding.
- **Verification:** bench tests that exercise the interface (for example limit switches, stall detection, communication loss).

## Rules

1. The hardware project owns the electrical side; the firmware project owns the protocol. Both refer to the same interface version.
2. A change of pin allocation is a major version change and is checked against the firmware.
3. The firmware version used for each test is recorded in the test report.
4. At gate G4 the firmware version for testing is named in the gate file.
