# IF-NN <side A> ↔ <side B>

<!-- Save as interfaces/IF-NN-short-title.md and add a row to interfaces/README.md.
     Version: 0.y draft; 1.0 valid when both sides carry the specifications and no main value is open.
     Version rule: y+1 for a correction without effect on the other side; x+1 for a change that affects it.
     Every change names a REQ ID or ADR; the other side is checked in the same step.
     Pinouts: refer to the single source (for example harness YAML); do not repeat contact numbers. -->

| Field | Value |
|---|---|
| ID | IF-NN |
| Title | <what is exchanged> |
| Version | 0.1 |
| Date | <YYYY-MM-DD> |
| Status | draft |
| Side A | <subsystem code and parts>; <responsible person or supplier> |
| Side B | <subsystem code and parts>; <responsible person or supplier> |
| Type | <mechanical / electrical / data / thermal / fluid> |
| References | <REQ IDs, ADRs> |

## 1. Specifications

| Item | Side A | Side B | Value / tolerance | Confidence | Source |
|---|---|---|---|---|---|
| <geometry, fastening, fit> | <what A provides> | <what B provides> | <value ± tol> | <model> | <REQ ID, ADR, datasheet, parameter name> |
| <loads> | | | | | |
| <electrical values> | | | | | |
| <protocol> | | | | | |
| <thermal values> | | | | | |
| <pinout> | see single source | see single source | – | | <path to harness YAML> |

## 2. Verification

<VER IDs and what they check at this interface.>

## 3. Open points

<Conflicting values with both numbers; missing values; OP IDs.>

## 4. Change history

| Version | Date | Change | Reference |
|---|---|---|---|
| 0.1 | <YYYY-MM-DD> | first draft | <REQ-NN> |
