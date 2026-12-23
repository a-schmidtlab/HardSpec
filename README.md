# HardSpec

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Spec-driven development for hardware.** Requirements, decisions, interfaces and verification are kept as plain text next to the CAD and schematic sources, traced by stable IDs and checked by scripts, from the first concept to acceptance.

HardSpec is a lean working method for mechanical, electronic and mechatronic development by small teams and AI coding assistants. It is not a new theory. It selects established practice from design methodology and systems engineering and reduces it to a few Markdown files, a handful of rules, a set of templates, an agent skill and a small consistency checker.

---

## Contents

1. [What HardSpec is](#what-hardspec-is)
2. [Background: systems engineering and design methodology](#background-systems-engineering-and-design-methodology)
3. [Core principles](#core-principles)
4. [Artifacts](#artifacts)
5. [Traceability](#traceability)
6. [Confidence levels of numbers](#confidence-levels-of-numbers)
7. [Workflow](#workflow)
8. [Gates](#gates)
9. [Working with AI agents](#working-with-ai-agents)
10. [Quick start](#quick-start)
11. [The checker](#the-checker)
12. [Repository layout](#repository-layout)
13. [Project layout](#project-layout)
14. [Domain variants](#domain-variants)
15. [Tooling](#tooling)
16. [Comparison with OpenSpec](#comparison-with-openspec)
17. [FAQ](#faq)
18. [Contributing](#contributing)
19. [License](#license)
20. [References](#references)

---

## What HardSpec is

Hardware development produces two kinds of information. The design itself (CAD models, schematics, layouts, harness drawings) is usually well kept in files. The *reasons* for the design are not: why a wall is 3.5 mm thick, which test showed that a seal works, which value of a connector pinout is the current one, who decided to change the material and on what evidence. Those reasons live in e-mails, meeting notes, spreadsheets and people's memory. They are lost first, and their loss causes the expensive errors: a dimension changed without knowing its purpose, an interface changed on one side only, a test passed against an outdated requirement.

AI coding assistants make this worse and better at the same time. They change designs quickly and confidently, and they can report success without evidence. But they also follow written rules consistently, read and write plain text without special tools, and can run check scripts after every change.

HardSpec addresses both sides:

- **Plain text in Git, next to the design.** Requirements, decisions, interfaces, verification plans and test reports are Markdown files in the same repository as the design sources. Diffs show what changed, tags freeze consistent states, and agents can work with the files directly.
- **Every change is traceable.** A design change references a requirement or a decision record. A requirement references the verification that proves it. An interface change raises a version and is checked on the other side.
- **Evidence, not opinion.** A requirement is verified when its verifications have passed and the results are recorded; `met in model` is a separate, weaker status. For automated checks the verdict is the exit code of a script, not anybody's assessment.
- **Every number has a source.** Values carry a confidence level (measured, model, datasheet, assumption, decided, open), so that assumptions are visible before they turn into margins.

HardSpec was developed while building an underwater camera housing with a roll axis and its electronics board: a multi-domain product (3D-printed and machined parts, seals, a drive, a cable harness, a custom PCB, firmware interfaces), designed largely with CAD-as-code and an AI coding assistant. This repository is the project-neutral form of that method.

---

## Background: systems engineering and design methodology

HardSpec takes concepts from engineering design methodology (the German VDI guidelines in particular), from systems engineering standards, and from software practice. The table maps each concept to its source and to the HardSpec artifact that implements it. The sections below state in a few sentences what HardSpec takes from each source; full titles are in the [references](#references).

| Concept | Source | HardSpec artifact |
|---|---|---|
| Clarify the task, requirements list | VDI 2221 Blatt 1 | `requirements.md` with value, source and confidence |
| Function structure, verb + noun | VDI 2221 Blatt 1, VDI 2222 Blatt 1 | `docs/function-structure.md` (function tree, allocation) |
| Division into modules, system architecture | VDI 2221 Blatt 1, ISO/IEC/IEEE 15288 (architecture definition) | subsystem table, architecture diagram, N² matrix |
| Tailoring the process to the context | VDI 2221 Blatt 2 | `CLAUDE.md` project rules, `hardspec.toml`, domain variants |
| V-model: specification left, integration and property assurance right | VDI/VDE 2206 | requirement levels S / SS / C, each verified at its own level |
| Embodiment design rules | VDI 2223 | design-change procedure, key-figure run, DFM/DFA checks |
| Technical-economic evaluation of options | VDI 2225 Blatt 3 | option table in every ADR |
| Requirements definition, verification, validation | ISO/IEC/IEEE 15288, INCOSE SE Handbook | requirements ↔ verification plan, test reports |
| Decision management | ISO/IEC/IEEE 15288, ADR (Nygard) | `decisions/ADR-NNN-*.md`, never edited, only superseded |
| Configuration management, baselines | ISO/IEC/IEEE 15288 | Git, annotated gate tags, frozen specifications |
| Interface management | INCOSE SE Handbook | `interfaces/IF-NN-*.md` with two sides, version x.y, N² matrix |
| Design reviews at defined points | stage-gate practice, systems engineering reviews | gates G1 to G5 with checklists |
| Failure modes and effects analysis | IEC 60812 | `docs/fmea.md`, actions linked to REQ / ADR / VER |
| Complete, versioned open hardware documentation | DIN SPEC 3105-1, OSHWA certification | recommended project layout |
| Docs-as-code | software documentation practice | Markdown in Git, generated exports, check scripts |
| Spec before code, agent works against the spec | OpenSpec | requirements and ADRs before design changes; agent skill |

### VDI 2221 Blatt 1 and Blatt 2 (2019)

VDI 2221 Blatt 1, *Entwicklung technischer Produkte und Systeme – Modell der Produktentwicklung* (Design of technical products and systems – Model of product design), describes product development as a set of activities with defined results: clarifying the task, determining functions and their structure, searching for solution principles, dividing the product into modules, designing the modules and integrating the whole product. The 2019 edition stresses that these activities are run iteratively and in a context-dependent order, not as a fixed sequence of phases. HardSpec takes the requirements list with sources, the function structure phrased as verb + noun, and the division into modules (subsystems), and lets work move back and forth between them, held together by IDs rather than by phase boundaries.

VDI 2221 Blatt 2, *Gestaltung individueller Produktentwicklungsprozesse* (Configuration of individual product design processes), describes how the general model is adapted to a specific company or project context. HardSpec is such an adaptation for one-person or small-team hardware projects; the project rules file and the domain variants are where each project tailors it further.

### VDI/VDE 2206 (2021)

VDI/VDE 2206, *Entwicklung mechatronischer und cyber-physischer Systeme* (Development of mechatronic and cyber-physical systems), describes the development of systems that combine mechanics, electronics and software with a V-model: system design on the left (requirements, architecture, domain-specific design), integration and property assurance on the right. HardSpec takes the V shape for its requirement levels (system, subsystem, component), each verified at its own level, and treats the domains (mechanics, electronics, firmware) as subsystems that meet at versioned interfaces.

### VDI 2222 Blatt 1, VDI 2223, VDI 2225 Blatt 3

These guidelines complement VDI 2221 for individual activities. VDI 2222 Blatt 1 (1997), *Methodisches Entwickeln von Lösungsprinzipien* (Methodic development of solution principles), covers the conceptual step from function structure to working principles; HardSpec records the principles considered and rejected in ADRs. VDI 2223 (2004), *Methodisches Entwerfen technischer Produkte* (Systematic embodiment design of technical products), covers embodiment design; HardSpec turns its checks (fit, strength, manufacturability, assembly) into the key-figure run after every model change. VDI 2225 Blatt 3 (1998), *Technisch-wirtschaftliche Bewertung* (Technical-economic evaluation), covers the evaluation of alternatives; HardSpec keeps a compact option table with advantages and disadvantages in every ADR instead of a full weighted evaluation.

### ISO/IEC/IEEE 15288 and the INCOSE Systems Engineering Handbook

ISO/IEC/IEEE 15288:2023, *Systems and software engineering – System life cycle processes*, defines the life cycle processes of systems engineering, among them requirements definition, architecture definition, verification, validation, decision management and configuration management. The INCOSE Systems Engineering Handbook explains how these processes are applied in practice, including interface management and technical reviews. HardSpec implements a small subset: requirements with a two-way link to verification, an architecture with interfaces as first-class documents, decision records, and Git tags as baselines. It does not attempt to cover the full standard.

### IEC 60812 (FMEA)

IEC 60812:2018, *Failure modes and effects analysis (FMEA and FMECA)*, describes how FMEA is planned, performed, documented and maintained. HardSpec keeps one FMEA table per project, rates occurrence, severity and detection, and requires that every action points to a requirement, a decision or a verification, so that the FMEA drives the verification plan instead of standing beside it. See [docs/fmea.md](docs/fmea.md).

### Design reviews and gates

Stage-gate processes (described by Robert G. Cooper for new product development) and the technical reviews of systems engineering (for example preliminary and critical design review in the NASA Systems Engineering Handbook) both stop development at defined points to check a frozen state against fixed questions. HardSpec uses five gates (concept, preliminary, critical/manufacturing readiness, test readiness, acceptance), each with a checklist and an annotated Git tag. See [docs/gates.md](docs/gates.md).

### Architecture Decision Records

Michael Nygard proposed in 2011 to record each significant architecture decision of a software project in a short text file with context, decision, status and consequences, and to supersede rather than edit old records. HardSpec uses the same format for hardware decisions, adds an option table and the list of affected requirements, verifications and interfaces, and requires that decisions of the responsible person are recorded on the same day. See [docs/decisions.md](docs/decisions.md).

### DIN SPEC 3105 and OSHWA

DIN SPEC 3105-1:2020, *Open Source Hardware – Part 1: Requirements for technical documentation*, and the certification requirements of the Open Source Hardware Association (OSHWA) describe what complete hardware documentation contains: editable source files, bill of materials, manufacturing and assembly instructions, a functional description, and an unambiguous assignment of documentation to a hardware version. HardSpec uses them as a completeness checklist for the [recommended project layout](#project-layout), whether or not the project is published.

### Docs-as-code

Documentation is written in plain text, versioned with the source, reviewed in diffs, and built or checked by scripts. HardSpec applies this to engineering artifacts: tables are Markdown, generated outputs (images, bills of material, reports) are reproducible and never edited by hand, and a checker validates the cross-references.

### OpenSpec

[OpenSpec](https://github.com/Fission-AI/OpenSpec) is a spec-driven development framework for AI coding assistants in software: specifications are agreed before code is written, each change is proposed with its reasons, and the assistant implements against the agreed specification. HardSpec takes these three ideas. What differs in hardware: verification is often physical and slow, numbers have very different reliability and must carry a confidence level, design states are frozen at gates rather than continuously, and the most important specifications are interfaces between domains (mechanics, electronics, firmware) with their own versions. See [Comparison with OpenSpec](#comparison-with-openspec).

---

## Core principles

Detailed rationale and counter-examples: [docs/principles.md](docs/principles.md).

1. **Specification before design.** A design change references a requirement ID or an ADR; if neither exists, write it first. A number without a recorded reason will be changed by someone who does not know the reason.
2. **Evidence, not opinion.** A requirement is verified when its verifications have passed and the results are recorded. For automated checks the exit code decides.
3. **Two-way traceability.** Every requirement names its verification; every verification names all its requirements. Gaps become visible in both directions.
4. **No number without a source.** Values carry a source and a confidence level; conflicting sources are both written down.
5. **Decisions are recorded on the day, never rewritten.** One ADR per decision; corrections supersede, they do not edit.
6. **Interfaces have two sides, a version and one source of truth.** A change raises the version and is checked on the other side; pinouts and similar tables live in exactly one machine-readable file.
7. **Plain text in Git, next to the design.** Generated outputs are reproducible and not edited by hand.
8. **Gates freeze a consistent state.** Annotated tags; frozen specifications and check scripts change only with an ADR and in a separate commit.
9. **Validation and simulation are part of design.** Key figures after every model change; simulation where it is cheaper than a test and tells the test where to measure.
10. **Humans decide, agents prepare.** Agents draft, model, calculate and check; people decide, accept risks, release orders and close gates.
11. **Completeness comes from the design.** The part list is exported from the model; a part without a checked connection is an error or a listed gap.
12. **Every check has found a fault.** The verification plan names the fault built in on purpose.
13. **"Met in model" is not "verified".** Two statuses, tied to the results.
14. **Critical assumptions have an owner.** Who checks it, when, and what fails if it is wrong.
15. **A person releases every part.** What holds it? How does it get in? What gives way?
16. **Small and sufficient.** Use an artifact only where it carries a number, an allocation or a check.

---

## Artifacts

Each artifact is a Markdown file (or YAML for machine-readable sources) in the project repository. Details, mandatory fields and examples: [docs/artifacts.md](docs/artifacts.md). Templates: [templates/](templates/).

| File | Purpose | ID scheme |
|---|---|---|
| `requirements.md` | what the product must do or be; value, source, confidence, verification, status; tree view | REQ-NN (system), REQ-NN.m (subsystem), REQ-NN.m.k (component) |
| `verification-plan.md` | how each requirement is shown to be met; method, criterion, result | VER-NN |
| `assumptions.md` | critical assumptions: who checks, when, what fails if wrong | ASM-NN |
| `releases.md` | manufacturing releases by the responsible person, three questions per part | part name |
| `design-rules.md` | workmanship rules for parts with project values, checks and exceptions | DR-NN |
| `open-connections.md` | parts of the model without a checked connection (the connections themselves are exported by the model script) | part name |
| `tests/VER-NN-YYYY-MM-DD.md` | test report: item, setup, measurements, result | VER ID + date |
| `decisions/ADR-NNN-short-title.md` | one decision: context, options, decision, rationale, consequences | ADR-NNN |
| `interfaces/IF-NN-short-title.md` | agreement between two subsystems, both sides, version, history | IF-NN, version x.y |
| `interfaces/README.md` | interface index and version rule | – |
| `docs/function-structure.md` | main function, function tree, allocation, subsystems, architecture diagram, N² matrix, gaps | F-n, F-n.m, F-n.m.k |
| `docs/fmea.md` | failure modes, effects, detection, actions, ratings | FM-NN |
| `open-points.md` | unknowns and undecided items with owner and due gate | OP-NN |
| `docs/gate-<name>-YYYY-MM.md` | gate review: frozen documents, checklist, result, conditions | gate name |
| `CLAUDE.md` | project rules for the AI agent: layout, IDs, rules, units, coordinates, confidence levels, style | – |
| `hardspec.toml` | prefixes and paths for the checker | – |

ID prefixes are configurable. German projects, for example, use A (Anforderung), P (Prüfung) and O (offener Punkt); see [docs/ids-and-traceability.md](docs/ids-and-traceability.md).

---

## Traceability

Every artifact links to others by ID. The checker verifies the mechanical part of these links.

```mermaid
flowchart LR
  F["Function F-n.m"] -->|"allocated to"| R["Requirement REQ-NN"]
  R -->|"verified by"| V["Verification VER-NN"]
  V -->|"evidence"| T["Test report"]
  R -->|"parent"| RP["Parent requirement"]
  R -->|"specifies"| I["Interface IF-NN vX.Y"]
  A["Decision ADR-NNN"] -->|"sets or changes"| R
  A -->|"changes"| I
  FM["FMEA FM-NN"] -->|"action"| V
  FM -->|"action"| A
  C["Commit"] -->|"references"| R
  C -->|"references"| A
```

- **Function → requirement → verification → report.** Leaf functions list their requirements; requirements list their verifications; verifications list all their requirements; executed verifications have a report or a commit hash.
- **Requirement → interface.** Every value in an interface document names its source (requirement or ADR); every leaf function lists the interfaces it touches.
- **Decision → requirement.** Every ADR lists the requirements, verifications and interfaces it affects.
- **Component → system.** A component requirement leads through its parents to the system requirement it serves, and through the interface document to the other side.

Details: [docs/ids-and-traceability.md](docs/ids-and-traceability.md).

---

## Confidence levels of numbers

| Level | Meaning |
|---|---|
| **measured** | measured on the device or observed in operation |
| **model** | read from CAD, a calculation script or a simulation |
| **datasheet** | manufacturer information |
| **assumption** | inference or general knowledge, not verified |
| **decided** | set by the responsible person; an ADR exists |
| **open** | unknown; listed in the open points |

A margin computed from assumptions is itself an assumption. Marking every input shows where a test is needed before release and tells a reviewer which numbers to challenge first. If sources disagree, both values are written down. Details: [docs/confidence-levels.md](docs/confidence-levels.md).

---

## Workflow

### From task to acceptance

```mermaid
flowchart TD
  A["Clarify the task: brief, existing parts, constraints"] --> B["Requirements (S) with source and confidence"]
  B --> C["Function structure and architecture: subsystems, interfaces, N2 matrix"]
  C --> D["Concept: principles and options, ADRs"]
  D --> G1{"G1 Concept"}
  G1 --> E["Preliminary design: model, key figures, analyses; requirements SS and C; interfaces drafted"]
  E --> G2{"G2 Preliminary"}
  G2 --> F["Detailed design: confirmed analyses, drawings, BOM, interfaces valid, independent review"]
  F --> G3{"G3 Critical / manufacturing readiness"}
  G3 --> H["Build prototype: manufacture, purchase, assemble"]
  H --> G4{"G4 Test readiness"}
  G4 --> I["Tests: reports per verification"]
  I --> G5{"G5 Acceptance"}
  G5 --> J["Released version: tag, documentation package"]
  E -.->|"iterate"| D
  F -.->|"iterate"| E
  I -.->|"failed test: FMEA, ADR, design change"| F
```

The sequence follows the V-model: requirements and architecture on the way down, verification at the same level on the way up. Iteration between neighbouring steps is normal; the gates are where a consistent state is frozen.

### The daily change cycle

```mermaid
flowchart TD
  A["Reference: REQ ID or ADR"] --> B["Check interfaces touched (N2 matrix)"]
  B --> C["Save key figures"]
  C --> D["Change sources only: parameters, parts, schematic, YAML"]
  D --> E["Run checks: key figures, collisions, ERC/DRC, harness"]
  E --> F{"Exit code 0 and key figures acceptable?"}
  F -->|"no"| D
  F -->|"yes"| G["Inspect images"]
  G --> H["Update interfaces and other side; record key figures"]
  H --> I["hardspec_check.py"]
  I --> J["Commit with IDs"]
```

Template for the commit message and key-figure table: [templates/design-change.md](templates/design-change.md).

---

## Gates

| Gate | Question | Inputs | Result | Freeze |
|---|---|---|---|---|
| **G1 Concept** | Is the solution right in principle? Are key parts available? | requirements (S), function structure, concept with rejected alternatives, first ADRs, verification outline | concept accepted, open points with owners | requirements (S), concept, ADRs; specification and check scripts where automated |
| **G2 Preliminary** | Do the main dimensions work, does everything fit? | model without collisions, mass and load balance, preliminary analyses, interfaces drafted, schematic checked | main dimensions and architecture fixed | requirements (S, SS), architecture, interfaces, model state |
| **G3 Critical / manufacturing readiness** | Is the design ready to be manufactured and ordered? | confirmed analyses, drawings, complete BOM with prices, all interfaces valid, layout checked, independent review | release for ordering by the responsible person | design and manufacturing data, BOM |
| **G4 Test readiness** | Are test items and equipment ready? | prototype, test equipment, report templates, firmware version | tests may start | test items, procedures |
| **G5 Acceptance** | Does the product meet all requirements? | all verifications passed or justified open, manuals, spare parts list | accepted / with conditions / rejected | released documentation |

Each gate: checklist from [templates/gate-review.md](templates/gate-review.md), checker run, commit, annotated tag `gate-<name>-YYYY-MM`. Details: [docs/gates.md](docs/gates.md).

---

## Working with AI agents

HardSpec was shaped by working with an AI coding assistant (Claude Code) and its sub-agents on a real product. The rules that made this reliable:

- **Precise briefs.** A sub-agent starts without context. Its brief contains the goal with IDs, the model to follow (described in words after the main agent has looked at it), position and axes, dimensions with source and confidence, manufacturing constraints, files to change and not to touch, measurable acceptance criteria, and the report format. Template: [templates/agent-brief.md](templates/agent-brief.md).
- **Validation and simulation are mandatory.** Every brief requires the key-figure run, collision check, comparison with the previous run and with the model to follow, and the applicable simulation (kinematics over the full range, load case, manufacturability, circuit).
- **Verdict from check scripts.** Pass or fail comes from exit codes and recorded results, never from the agent's assessment. No workarounds: no hidden rule-check errors, no relaxed rules in the same commit.
- **Responsibility stays with the delegating agent and the person.** The main agent checks every result it accepts, and applies HardSpec continuously, not only at gates.
- **Visual inspection before acceptance.** Render views by script (covers hidden, extreme positions), write a question list, look at every image, answer every question, then accept.
- **Independent review.** Schematics, layouts and critical parts are reviewed by a separate agent run with fresh context, read-only access, no designer rationale and preferably a different model. Template: [templates/review-brief.md](templates/review-brief.md).
- **Scope and counter-test.** An agent that writes a check shows a built-in fault being found and states how many parts exist and how many were checked.
- **Release by a person.** Before a part is made, the person answers three questions about it; the agent leaves the answers empty.
- **Decisions only by people, recorded the same day.** Agents prepare options with numbers and sources and ask; the person decides; the agent writes the ADR with the date of the decision.
- **Parallel agents commit only their own files.**

Details: [docs/ai-agents.md](docs/ai-agents.md). Skill: [skill/hardspec/SKILL.md](skill/hardspec/SKILL.md).

---

## Quick start

HardSpec needs no installation beyond Git and, for the checker, Python 3.11 or newer.

**1. Get HardSpec.**

```sh
git clone https://github.com/a-schmidtlab/HardSpec.git
```

**2. Create the project layout** (or let the skill do it with `/hardspec init`):

```sh
cd my-project
mkdir -p decisions interfaces docs tests bom assembly
cp ../HardSpec/templates/requirements.md       requirements.md
cp ../HardSpec/templates/verification-plan.md  verification-plan.md
cp ../HardSpec/templates/open-points.md        open-points.md
cp ../HardSpec/templates/assumptions.md        assumptions.md
cp ../HardSpec/templates/releases.md           releases.md
cp ../HardSpec/templates/design-rules.md       design-rules.md       # mechanical parts
cp ../HardSpec/templates/open-connections.md   open-connections.md   # only with a parts model
cp ../HardSpec/templates/interfaces-index.md   interfaces/README.md
cp ../HardSpec/templates/function-structure.md docs/function-structure.md
cp ../HardSpec/templates/fmea.md               docs/fmea.md
cp ../HardSpec/examples/minimal-project/hardspec.toml hardspec.toml
```

**3. Install the skill** for Claude Code (project scope), with the templates next to it:

```sh
mkdir -p .claude/skills
cp -r ../HardSpec/skill/hardspec .claude/skills/
cp -r ../HardSpec/templates      .claude/skills/hardspec/
```

For use in all projects, copy to `~/.claude/skills/` instead. Other agents can use `docs/` and `templates/` directly.

**4. Write the project rules.** Copy [templates/CLAUDE.md](templates/CLAUDE.md) to `CLAUDE.md` and fill in layout, prefixes, units, coordinate system, owner and style. Adjust `hardspec.toml` if you changed prefixes or paths.

**5. Add the checker** (optional but recommended):

```sh
mkdir -p tools && cp ../HardSpec/tools/hardspec_check.py tools/
python3 tools/hardspec_check.py .
```

**6. First requirement and first decision.**

```text
/hardspec requirement The enclosure keeps the PCB dry at 2 m depth for 72 h; 0.2 bar; product brief
/hardspec decision Enclosure material
```

Then follow the [daily change cycle](#the-daily-change-cycle). A complete small project to look at: [examples/minimal-project/](examples/minimal-project/README.md).

---

## The checker

`tools/hardspec_check.py` checks a HardSpec project for the rules that can be checked mechanically. It uses only the Python standard library (Python 3.11+ for `tomllib`; on 3.10 it falls back to the `tomli` package or to built-in defaults).

```sh
python3 tools/hardspec_check.py <project>                 # uses <project>/hardspec.toml if present
python3 tools/hardspec_check.py <project> -c my.toml      # explicit configuration
python3 tools/hardspec_check.py <project> --strict        # warnings count as errors
```

| Check | Severity |
|---|---|
| duplicate requirement, verification, ADR or interface IDs | error |
| requirement without verification ID (unless status open) | error |
| requirement names a verification that does not exist | error |
| parent ID missing or unknown; level not in the allowed list | error |
| confidence level not in the allowed list | error |
| verification names no requirement or an unknown requirement | error |
| ADR file name not `ADR-NNN-short-title.md`; numbering with gaps; status missing or not allowed; superseded without existing successor | error |
| interface document without version x.y or without change history | error |
| status not in the allowed list; `verified` or `met in model` not backed by the results | error |
| Passed cell is not yes / model yes / no / open | error |
| passed verification without a counter-test | error |
| part of the model without a checked connection to the root part and not listed as a gap; connection that failed its check | error |
| assumption without affected requirement, consequence, person or time; refuted assumption behind a requirement that counts as met | error |
| part released without the three answers, name, date or model state | error |
| connection export older than the model files; list entry no longer needed | warning |
| counter-test open, parts listed without a checked connection, assumptions open, parts not released | known gap (INFO) |
| requirement and verification lists disagree (two-way link) | warning |
| requirement not mentioned in the function structure | warning |
| interface index version differs from the document | warning |

Known gaps do not fail the check; they are read out at every gate. Each of the new checks can be switched off in `[checks]`. Without `paths.connections` the checker reports that nobody checks what holds the parts together.

Exit code 0 = no errors, 1 = errors, 2 = usage or configuration problem. Configuration example for an English project: [examples/minimal-project/hardspec.toml](examples/minimal-project/hardspec.toml); for a German project: [examples/hardspec-de.toml](examples/hardspec-de.toml).

Tests: `python3 -m pytest tests` (needs pytest).

---

## Repository layout

```text
HardSpec/
├── README.md                 this file
├── docs/                     method in detail
│   ├── principles.md
│   ├── artifacts.md
│   ├── ids-and-traceability.md
│   ├── confidence-levels.md
│   ├── interfaces.md
│   ├── decisions.md
│   ├── verification.md
│   ├── design-rules.md
│   ├── gates.md
│   ├── fmea.md
│   ├── ai-agents.md
│   └── variants/             mechanical, pcb, cable-harness, firmware-interface
├── templates/                fillable templates (copied into projects and next to the skill)
├── skill/hardspec/SKILL.md   agent skill (Claude Code format)
├── tools/hardspec_check.py   consistency checker, standard library only
├── tests/                    pytest tests and fixtures (valid, broken, German)
├── examples/
│   ├── minimal-project/      complete fictional example
│   └── hardspec-de.toml      checker configuration for German projects
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE
```

---

## Project layout

Recommended layout of a HardSpec project. It follows the documentation scope of DIN SPEC 3105-1 and the OSHWA requirements (editable sources, bill of materials, manufacturing and assembly instructions, functional description, version assignment), extended by the HardSpec artifacts. Rename folders as you like and record the names in `CLAUDE.md` and `hardspec.toml`.

```text
my-project/
├── CLAUDE.md                   project rules for the agent
├── hardspec.toml               checker configuration
├── README.md                   what the product is, status, how to build
├── LICENSE
├── requirements.md
├── verification-plan.md
├── open-points.md
├── assumptions.md
├── releases.md
├── design-rules.md             workmanship rules with project values
├── open-connections.md         parts without a checked connection
├── decisions/                  ADR-NNN-short-title.md, README.md (index)
├── interfaces/                 IF-NN-short-title.md, README.md (index, version rule)
├── docs/
│   ├── function-structure.md   functions, architecture, N2 matrix
│   ├── fmea.md
│   ├── concept.md              concept, alternatives, key-figure log
│   └── gate-<name>-YYYY-MM.md
├── cad/                        CAD sources (params, parts, assembly script)
│   ├── reference/              purchased-part models, datasheets, scans
│   └── export/                 generated STEP/STL/images (not in Git)
├── electronics/
│   ├── harness/                WireViz YAML (single source of pinouts), nets.yaml, generator
│   └── pcb/                    schematic, layout, spec/, checks/, sim/
├── firmware/                   firmware or a reference to its repository and interface
├── bom/                        bills of material with supplier, part number, price
├── assembly/                   assembly instructions (GitBuilding syntax), images/
├── tests/                      VER-NN-YYYY-MM-DD.md reports, raw data
├── tools/hardspec_check.py
└── .claude/skills/hardspec/    skill and templates
```

---

## Domain variants

| Variant | Adds | Document |
|---|---|---|
| Mechanical, CAD as code | parameters with source and REQ ID; key-figure run after every change (collisions over the range of motion, envelope, mass and buoyancy, stability, manufacturability); FEA and thermal analysis by gate; visual inspection | [docs/variants/mechanical.md](docs/variants/mechanical.md) |
| PCB | machine-readable specification; automated check steps (ERC, netlist rules, simulation, BOM and stock, DRC, manufacturing data) with exit-code verdict; frozen checks; independent schematic and layout review; PCB-specific gates | [docs/variants/pcb.md](docs/variants/pcb.md) |
| Cable harness | WireViz YAML as single source; generated images, BOM and check report; lengths from the CAD model; consistency with the schematic | [docs/variants/cable-harness.md](docs/variants/cable-harness.md) |
| Firmware interface | pin and peripheral allocation, electrical limits, protocol, safe states, firmware version per test | [docs/variants/firmware-interface.md](docs/variants/firmware-interface.md) |

---

## Tooling

HardSpec prescribes no tool beyond Git, Markdown and Python for the checker. Tools that fit the method well, because they are text-based or scriptable:

| Purpose | Tools |
|---|---|
| CAD as code | [build123d](https://github.com/gumyr/build123d), [CadQuery](https://github.com/CadQuery/cadquery) |
| CAD, FEA, rendering | [FreeCAD](https://www.freecad.org/) (FEM workbench with CalculiX, Gmsh, Netgen) |
| Schematic and PCB | [KiCad](https://www.kicad.org/) with `kicad-cli` for ERC, DRC and exports |
| Circuit simulation | [ngspice](https://ngspice.sourceforge.io/) |
| Cable harness | [WireViz](https://github.com/wireviz/WireViz) |
| Assembly instructions | [GitBuilding](https://gitbuilding.io/) |
| Check scripts | Python, [pytest](https://pytest.org/) |
| Diagrams | [Mermaid](https://mermaid.js.org/) (rendered by GitHub) |
| Larger requirement sets | [Doorstop](https://github.com/doorstop-dev/doorstop), [StrictDoc](https://github.com/strictdoc-project/strictdoc) |

For a few hundred requirements, Markdown tables and the checker are sufficient. If a project needs ReqIF export or generated traceability matrices for a customer, a dedicated tool such as StrictDoc is the next step; HardSpec IDs can be carried over unchanged.

---

## Comparison with OpenSpec

| Aspect | OpenSpec (software) | HardSpec (hardware) |
|---|---|---|
| Subject | features of a software system | a physical product across mechanics, electronics and firmware |
| Source of truth | specification files with requirements and scenarios | `requirements.md`, `interfaces/`, `decisions/`, single-source YAML files |
| Unit of change | a change proposal with reasons, tasks and specification updates, archived when done | a commit referencing a requirement or ADR; ADR for decisions; version bump for interface changes |
| Proposal before work | yes | yes: an ADR with status `proposed`, or a new requirement, before the design change |
| Verification | tests in code | verification plan with model, simulation, inspection, test and review; physical test reports |
| Quality of numbers | not addressed | confidence level on every number |
| Freezing | archiving merges the change into the specification | gates with annotated tags; frozen specifications and check scripts |
| Interfaces | mostly APIs inside the code | two-sided, versioned interface documents between domains, N² matrix |
| Decisions by | the developer reviewing the proposal | the responsible person; recorded as ADR the same day |
| Tooling | CLI and slash commands for several assistants | plain Markdown, one agent skill, a standard-library checker |

HardSpec is independent of OpenSpec. A project with both hardware and software can use OpenSpec for its software and HardSpec for its hardware; the firmware interface document is where the two meet.

---

## FAQ

**Do I need Claude Code?**
No. The artifacts are plain Markdown, the method is described in `docs/`, and the checker is a Python script. The skill is written for Claude Code; other agents can follow `docs/` and `templates/` directly.

**Is this suitable for safety-critical or certified products?**
HardSpec is a lean method for small teams. It does not replace the processes required by functional-safety or sector standards (for example IEC 61508, ISO 26262, ISO 13485). Its traceability and decision records can be a starting point, but compliance needs the standard's own process.

**Why Markdown tables and not a requirements tool?**
For tens to a few hundred requirements, tables in Git are easier to read, diff and edit by people and agents. The IDs and links are the important part; they survive a later migration to a dedicated tool.

**Can I use another language or other ID prefixes?**
Yes. Write the artifacts in your language and configure prefixes, column names, levels and confidence terms in `hardspec.toml`. [examples/hardspec-de.toml](examples/hardspec-de.toml) shows a German configuration.

**Does it work with conventional (GUI) CAD?**
Yes. The key-figure run then uses whatever the CAD system can export or report by script or macro (mass properties, interference check, bounding box). CAD as code makes the run cheaper and repeatable.

**How small can a project be?**
A single requirements table, a verification plan and a decisions folder are already useful. Add interfaces when there is more than one subsystem or more than one person, FMEA when failure has real cost, gates when something is ordered or delivered.

**What about a project that already exists?**
Start with the requirements you can name and the decisions that were taken (dated as they were taken, marked as reconstructed), and run the checker. Keep existing IDs if the project already has them; configure the checker accordingly.

**Why can ADRs not be edited?**
An edited ADR no longer shows what was known when the decision was taken. A superseding ADR keeps both states and the reason for the change. Only the status line of the old ADR changes.

---

## Contributing

Issues and pull requests are welcome, in particular experience reports from other domains (fluidics, optics, structures), additional domain variants, and improvements to the checker. See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## License

[MIT](LICENSE) for the text, templates, skill and checker. Copyright 2026 Axel Schmidt.

---

## References

Standards and guidelines (titles as published; English titles of VDI guidelines are the official translations):

- VDI 2221 Blatt 1:2019-11. *Entwicklung technischer Produkte und Systeme – Modell der Produktentwicklung* (Design of technical products and systems – Model of product design). Verein Deutscher Ingenieure.
- VDI 2221 Blatt 2:2019-11. *Entwicklung technischer Produkte und Systeme – Gestaltung individueller Produktentwicklungsprozesse* (Design of technical products and systems – Configuration of individual product design processes). Verein Deutscher Ingenieure.
- VDI/VDE 2206:2021-11. *Entwicklung mechatronischer und cyber-physischer Systeme* (Development of mechatronic and cyber-physical systems). VDI/VDE.
- VDI 2222 Blatt 1:1997-06. *Konstruktionsmethodik – Methodisches Entwickeln von Lösungsprinzipien* (Methodic development of solution principles). Verein Deutscher Ingenieure.
- VDI 2223:2004-01. *Methodisches Entwerfen technischer Produkte* (Systematic embodiment design of technical products). Verein Deutscher Ingenieure.
- VDI 2225 Blatt 3:1998-11. *Konstruktionsmethodik – Technisch-wirtschaftliches Konstruieren – Technisch-wirtschaftliche Bewertung*. Verein Deutscher Ingenieure.
- ISO/IEC/IEEE 15288:2023. *Systems and software engineering – System life cycle processes*. Second edition, 2023-05.
- IEC 60812:2018. *Failure modes and effects analysis (FMEA and FMECA)*. Third edition.
- DIN SPEC 3105-1:2020. *Open Source Hardware – Part 1: Requirements for technical documentation*. DIN SPEC 3105-2:2020. *Open Source Hardware – Part 2: Community-based assessment*.
- Open Source Hardware Association. *OSHWA Certification Requirements*. https://certification.oshwa.org/requirements.html

Literature and practice:

- INCOSE. *Systems Engineering Handbook: A Guide for System Life Cycle Processes and Activities*. 5th edition, Wiley, 2023.
- NASA. *NASA Systems Engineering Handbook*. NASA/SP-2016-6105 Rev2.
- R. G. Cooper. Stage-gate systems: a new tool for managing new products. *Business Horizons* 33(3), 1990.
- AIAG and VDA. *FMEA Handbook*. 1st edition, 2019.
- M. Nygard. *Documenting Architecture Decisions*. 2011. https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
- OpenSpec. Fission AI. https://github.com/Fission-AI/OpenSpec

Acknowledgements: the practices collected here owe much to open hardware projects that document in the open, among them OpenFlexure (GitBuilding), Blue Robotics (assembly and vacuum-test guides) and the Open Source Imaging Initiative (documentation along DIN SPEC 3105).
