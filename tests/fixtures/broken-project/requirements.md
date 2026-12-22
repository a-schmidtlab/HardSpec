# Requirements (broken fixture)

| ID | Level | Parent | Requirement | Value | Source | Confidence | Method | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| REQ-01 | S | – | Dry at 2 m for 72 h. | 0.2 bar | brief | decided | test | VER-01 | in progress |
| REQ-01.1 | SS (EN) | REQ-01 | Lid seal compression in range. | 20 … 30 % | datasheet | datasheet | model | VER-01 | met in model |
| REQ-01.1 | SS (EN) | REQ-01 | Duplicate ID. | – | – | model | model | VER-01 | met in model |
| REQ-02 | S | – | Operating temperature. | −10 … +45 °C | brief | guess | review | VER-02 | verified |
| REQ-02.1 | SS (PB) | REQ-09 | Parent does not exist. | – | – | assumption | review | VER-02 | verified |
| REQ-03 | S | – | No verification and not open. | 5 V | brief | decided | – | – | in progress |
| REQ-04 | S | – | Names a verification that does not exist. | – | brief | decided | test | VER-09 | open |
| REQ-05 | X | – | Invalid level. | – | brief | decided | test | VER-02 | open |
| REQ-06 | S | – | Status outside the list. | – | brief | decided | test | VER-02 | met |
| REQ-07 | S | – | Verified by model checks only. | – | brief | decided | model | VER-04 | verified |
| REQ-08 | S | – | Met in model, but the check failed. | – | brief | decided | model | VER-05 | met in model |
