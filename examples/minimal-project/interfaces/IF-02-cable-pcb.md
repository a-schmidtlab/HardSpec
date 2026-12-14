# IF-02 Cable assembly ↔ sensor PCB

| Field | Value |
|---|---|
| ID | IF-02 |
| Title | Cable termination and pinout on the PCB |
| Version | 2.0 |
| Date | 2026-02-20 |
| Status | valid |
| Side A | CA cable assembly (cable, gland, ferrules); designer |
| Side B | PB sensor PCB (terminal block J1); designer |
| Type | electrical, mechanical |
| References | REQ-01.2, REQ-03, REQ-03.1, ADR-002 |

## 1. Specifications

| Item | Side A | Side B | Value / tolerance | Confidence | Source |
|---|---|---|---|---|---|
| Termination | 4 wires, 0.25 mm², ferrules 8 mm | terminal block J1, 4 poles, pitch 3.5 mm | wire 0.14 … 0.5 mm² | datasheet | terminal block datasheet |
| Supply | 5 V from host | input protection, ≤ 100 mA average | 5 V ± 5 % | decided | REQ-03 |
| Reverse polarity | – | survives −6 V | −6 V continuous | assumption | REQ-03.1 |
| Data | RS-485 A/B, twisted pair | transceiver with fail-safe bias | 19.2 kbit/s | decided | product brief |
| Pinout | see harness file | see harness file | – | decided | `harness/sensor-cable.yaml` (single source) |
| Strain relief | cable gland M12 × 1.5 | – | – | datasheet | ADR-002 |

The pinout is maintained only in [`harness/sensor-cable.yaml`](../harness/sensor-cable.yaml). This document does not repeat contact numbers.

## 2. Verification

VER-04 measures supply current and checks reverse polarity at J1. VER-02 and VER-03 cover the gland seal.

## 3. Open points

OP-03: clamping range of the gland against the cable tolerance.

## 4. Change history

| Version | Date | Change | Reference |
|---|---|---|---|
| 0.1 | 2026-02-02 | first draft with M8 panel connector and pigtail | REQ-03 |
| 1.0 | 2026-02-05 | pinout fixed, status valid | REQ-03 |
| 2.0 | 2026-02-20 | cable gland and terminal block J1 instead of panel connector; PCB side changed, pinout moved to the harness file | ADR-002 |
