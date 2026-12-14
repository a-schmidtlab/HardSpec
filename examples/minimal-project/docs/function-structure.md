# Function structure and system architecture: SP-1 sensor pod

Status 2026-03-14. Function IDs F-n, F-n.m (at most three levels); requirement IDs from `requirements.md`, interface IDs from `interfaces/`.

## 1. Main function

**Keep a sensor PCB dry and connected at 2 m water depth for 72 h.** Source: product brief 2026-01-12; REQ-01, REQ-03.

## 2. Function tree

Verb + noun. Leaf functions (bold) are allocated in section 3.

- F-1 Protect electronics
  - **F-1.1 Seal lid joint**
  - **F-1.2 Seal cable entry**
  - **F-1.3 Tolerate ambient temperature**
- F-2 Hold PCB
  - **F-2.1 Locate and fix PCB**
- F-3 Connect PCB
  - **F-3.1 Conduct supply and data**

## 3. Allocation of leaf functions

| F-ID | Function | Parts | Subsystem | Requirements | Interfaces | Remark |
|---|---|---|---|---|---|---|
| F-1.1 | Seal lid joint | body, lid, O-ring | EN | REQ-01, REQ-01.1 | – | ADR-003 |
| F-1.2 | Seal cable entry | cable gland, cable | CA, EN | REQ-01, REQ-01.2 | IF-02 | ADR-002; OP-03 |
| F-1.3 | Tolerate ambient temperature | all PCB parts | PB | REQ-02, REQ-02.1 | – | |
| F-2.1 | Locate and fix PCB | bosses, inserts, PCB holes | EN, PB | REQ-04, REQ-04.1 | IF-01 | |
| F-3.1 | Conduct supply and data | cable, terminal block J1, input protection | CA, PB | REQ-03, REQ-03.1 | IF-02 | |

## 4. System architecture

### 4.1 Subsystems

| Code | Subsystem | Parts | Inside scope |
|---|---|---|---|
| EN | Enclosure | body, lid, O-ring, inserts, screws | yes |
| CA | Cable assembly | cable, cable gland, ferrules | yes |
| PB | Sensor PCB | PCB with sensor, transceiver, terminal block | yes |
| HO | Host logger | terminal on the host side | no (external) |

### 4.2 Architecture diagram

```mermaid
flowchart LR
  subgraph POD["SP-1 sensor pod (scope)"]
    EN["EN Enclosure"]
    PB["PB Sensor PCB"]
    CA["CA Cable assembly"]
  end
  HO["HO Host logger (external)"]
  EN -- "IF-01 mounting" --- PB
  CA -- "IF-02 termination, pinout" --- PB
  CA -. "OP-03 gland clamping" .- EN
  CA -. "host end, outside scope" .- HO
```

### 4.3 N² matrix

Cell = interface IDs between the two subsystems (symmetric).

| | EN | CA | PB | HO |
|---|---|---|---|---|
| **EN** | – | OP-03 | IF-01 | |
| **CA** | OP-03 | – | IF-02 | outside scope |
| **PB** | IF-01 | IF-02 | – | |
| **HO** | | outside scope | | – |

## 5. Traceability

F → REQ → VER: section 3 → `requirements.md` (column Verification) → `verification-plan.md` (column Requirements) → `tests/`.

## 6. Gaps

| Item | Gap | Handling |
|---|---|---|
| REQ-05 | mass limit is a constraint without a product function | kept as S requirement; OP-02 |
| EN ↔ CA | edge without interface document | OP-03, IF-03 to be written before G3 |
