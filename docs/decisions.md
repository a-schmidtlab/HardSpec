# Decisions (ADR)

HardSpec records decisions as Architecture Decision Records (ADR), a format described by Michael Nygard for software architecture in 2011. In hardware the same short file answers the questions that are asked months later: what did we know, what were the options, who decided, what followed.

## Rules

1. **One file per decision:** `decisions/ADR-NNN-short-title.md`, three-digit number, consecutive, file name in lower case with hyphens.
2. **Same day.** A decision by the responsible person is recorded on the day it is taken. The date in the ADR is the date of the decision, not of the entry.
3. **Never edited, only superseded.** After acceptance the text stays as it is. A correction or change of mind is a new ADR whose header says `Supersedes: ADR-MMM`; the old ADR gets the status `superseded by ADR-NNN`. The status line is the only line of an accepted ADR that may change.
4. **Status values:** `proposed`, `accepted`, `superseded by ADR-NNN`, `rejected`, `deprecated`. The checker verifies that a superseding ADR exists.
5. **Who decided.** "Decided by" names the role (owner, client, reviewer) or "model" if the decision is the direct result of a calculation that leaves no choice. Agents prepare options; they do not decide.
6. **Consequences are actionable.** Each consequence names what changes where: model parameters, requirement rows, verifications, interfaces, bill of materials, open points. The affected rows are updated in the same commit.
7. **Options as a table.** At least two options with advantage and disadvantage, including the status quo where one exists.

## What deserves an ADR

- choice of principle, material, process, supplier or purchased part that constrains other parts
- every change to a requirement value
- every change to an interface that affects the other side
- acceptance of a risk or a deviation from a requirement
- tool decisions that change how artifacts are produced (for example "pinout only in WireViz YAML")
- changes to frozen specifications or check scripts after a gate

Routine dimensioning inside an existing decision does not need an ADR; the requirement ID in the commit is enough.

## Index

`decisions/README.md` lists all ADRs with date, title and status. It is a convenience; the files are the record.

Template: [../templates/adr.md](../templates/adr.md).
