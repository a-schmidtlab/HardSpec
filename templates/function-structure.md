# Function structure and system architecture: <project>

<!-- Copy to docs/function-structure.md.
     Function IDs: F-n, F-n.m, F-n.m.k (at most three levels, no leading zero); phrase every function as verb + noun.
     Every requirement ID appears at least once (allocation table or gap list); the checker warns otherwise.
     Every edge of the architecture gets an interface document. -->

Status <YYYY-MM-DD>. Requirements: `requirements.md`. Interfaces: `interfaces/`.

## 1. Main function

**<One sentence: what the product does, for whom, under which conditions.>** Source: <brief, date>; <REQ IDs>.

## 2. Function tree

Leaf functions (bold) are allocated in section 3.

- F-1 <verb noun>
  - **F-1.1 <verb noun>**
  - **F-1.2 <verb noun>**
- F-2 <verb noun>
  - **F-2.1 <verb noun>**

## 3. Allocation of leaf functions

| F-ID | Function | Parts | Subsystem | Requirements | Interfaces | Remark |
|---|---|---|---|---|---|---|
| F-1.1 | <verb noun> | <part names as in the CAD tree or schematic> | <code> | <REQ-01, REQ-01.1> | <IF-01> | <principle, ADR, open point> |

## 4. System architecture

### 4.1 Subsystems

| Code | Subsystem | Parts | Inside scope |
|---|---|---|---|
| <AA> | <name> | <parts> | yes |
| <XX> | <external system> | – | no (external) |

### 4.2 Architecture diagram

<!-- Nodes = subsystems, edges = interfaces. Quote labels that contain special characters. -->

```mermaid
flowchart LR
  subgraph SCOPE["<project> (scope)"]
    AA["AA <subsystem>"]
    BB["BB <subsystem>"]
  end
  XX["XX <external> (external)"]
  AA -- "IF-01 <title>" --- BB
  BB -- "IF-02 <title>" --- XX
```

### 4.3 N² matrix

<!-- Cell = IF IDs between row and column subsystem (symmetric). Empty = no direct interface. -->

| | AA | BB | XX |
|---|---|---|---|
| **AA** | – | IF-01 | |
| **BB** | IF-01 | – | IF-02 |
| **XX** | | IF-02 | – |

## 5. Traceability

F → REQ → VER: section 3 → `requirements.md` (Verification) → `verification-plan.md` (Requirements) → `tests/`.

## 6. Gaps

| Item | Gap | Handling |
|---|---|---|
| <REQ-NN> | <constraint without product function> | <kept as S requirement / OP-NN> |
| <F-n.m> | <function without requirement> | <new requirement / OP-NN> |
