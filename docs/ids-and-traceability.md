# IDs and traceability

## ID schemes

IDs are short, stable and unique within the project. Prefixes are configurable per project in `hardspec.toml`; the defaults are English.

| Artifact | Default ID | Example | German projects | Rule |
|---|---|---|---|---|
| Requirement, system level | REQ-NN | REQ-05 | A-NN (Anforderung) | next free two-digit number |
| Requirement, derived | REQ-NN.m, REQ-NN.m.k | REQ-05.1.1 | A-05.1.1 | dot ID below the parent |
| Verification | VER-NN | VER-12 | P-NN (Prüfung) | next free number |
| Assumption | ASM-NN | ASM-03 | AN-NN (Annahme) | next free number |
| Decision | ADR-NNN | ADR-031 | ADR-NNN | three digits, consecutive |
| Interface | IF-NN, version x.y | IF-06 v1.2 | IF-NN | two digits |
| Function | F-n, F-n.m, F-n.m.k | F-3.2 | F-3.2 | no leading zero, at most three levels |
| FMEA row | FM-NN | FM-07 | often F-NN | two digits with leading zero |
| Open point | OP-NN | OP-21 | O-NN (offener Punkt) | next free number |
| Reference into another project | `<PROJECT>:<ID>` | `HW:REQ-12.2` | `HW:A-12.2` | for sub-projects (for example a PCB project inside a device project) |

Projects that use the same scheme in a sub-project can add a letter to every prefix (for example PREQ, PVER, PADR for a PCB project) and refer to the parent project with a `HW:` prefix. The checker accepts such references as parents when `external_prefixes = ["HW:"]` is configured.

German mapping, as used by the configuration [../examples/hardspec-de.toml](../examples/hardspec-de.toml):

| English | German | Column names |
|---|---|---|
| requirement REQ | Anforderung A | ID, Ebene, übergeordnet, Sicherheitsgrad, Prüf-ID, Status |
| verification VER | Prüfung P | Prüf-ID, Geprüfte A-IDs |
| open point OP | offener Punkt O | – |
| levels S / SS / C | S System / T Teilsystem / B Bauteil | Ebene |
| measured, model, datasheet, assumption, decided, open | gemessen, Modell, Datenblatt, Annahme, entschieden, offen | Sicherheitsgrad |

## Rules for IDs

1. **Never reuse an ID.** A rejected requirement keeps its row with status `rejected`; a superseded ADR keeps its file.
2. **Never renumber.** IDs appear in commits, parameters, interface documents and reports. A renumbering breaks every one of those references without any error message.
3. **Derived IDs follow the parent.** REQ-05 → REQ-05.1 → REQ-05.1.1. A requirement that is assigned to a parent later keeps its original ID; its parent may then be a dot ID (REQ-20 under REQ-05.2).
4. **Function IDs and FMEA IDs differ.** F-1.2 is a function, FM-07 an FMEA row.
5. **One ID per file for ADRs and interfaces.** The file name starts with the ID.

## Requirement hierarchy

| Level | Content | Verification at the same level (V-model) | Example |
|---|---|---|---|
| **S** system | what the whole product does for its users and operators | system test: acceptance, field or tank test | REQ-01 Dry at 2 m for 72 h |
| **SS** subsystem | what one subsystem of the architecture must do | integration test: test rig, prototype, vacuum test | REQ-01.1 Lid seal compression 20 … 30 % |
| **C** component | dimension, material, process parameter, purchased-part value | component check: model key figures, calculation, measurement on the part | REQ-01.1.1 Groove depth 1.85 ± 0.05 mm |

Columns `Level` and `Parent` are mandatory. A system requirement has no parent (`–`); every other level names an existing parent. Derive a lower-level requirement only where a number enters the model, the manufacturing data or a test. The subsystem code in brackets (`SS (EN)`) names the subsystem from the function structure.

## Traceability chains

```mermaid
flowchart LR
  F["Function F-n.m"] --> R["Requirement REQ-NN"]
  R --> V["Verification VER-NN"]
  V --> T["Test report tests/VER-NN-date"]
  R --> I["Interface IF-NN"]
  A["Decision ADR-NNN"] --> R
  A --> I
  R --> P["Parent requirement"]
  FM["FMEA FM-NN"] --> V
  FM --> A
```

- **Function → requirement → verification → report.** Each leaf function lists its requirement IDs; each requirement lists its verification IDs; each verification lists all requirement IDs that point to it; each executed verification has a report or a commit hash.
- **Requirement → interface.** Every specification in an interface document names its source (REQ ID or ADR). Every leaf function lists the interfaces it touches.
- **Decision → requirement.** Every ADR lists the requirements, verifications and interfaces it affects; requirement rows name the ADR in the Source column when the value was decided.
- **Component → system.** A change to a component requirement is followed through the parent IDs up to the system requirement, and through the interface document to the other side.

## Automated check

`tools/hardspec_check.py` checks the mechanical part of these rules: duplicate IDs, missing verifications, unknown parents and verifications, allowed levels and confidence levels, ADR numbering and status, interface version and change history, status against results, counter-tests, part connections, assumptions and releases. Known gaps are listed as INFO and do not fail the check. It reports two-way mismatches between requirements and verifications, requirements missing from the function structure and interface index mismatches as warnings. Run it before every commit that touches the artifacts and at every gate.
