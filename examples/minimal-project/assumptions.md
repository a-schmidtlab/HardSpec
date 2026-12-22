# Assumptions: SP-1 sensor pod

Status 2026-03-14. Only assumptions that would change the design if they were wrong.

| ID | Assumption | Affects | If wrong | Checked by | Checked when | Status |
|---|---|---|---|---|---|---|
| ASM-01 | Self-heating of the PCB stays below 25 K inside the closed enclosure | REQ-02.1 | components exceed their rating at +45 °C; heat path to the lid needed | designer, thermocouple on the converter | with VER-04 (G4) | open |
| ASM-02 | Reverse polarity never exceeds 6 V | REQ-03.1 | input protection too weak | owner, check of the host supply | before ordering the PCB (G3) | confirmed: host supply limited to 5.5 V (2026-03-02) |
