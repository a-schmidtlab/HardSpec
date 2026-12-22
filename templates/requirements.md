# Requirements: <project>

<!-- Copy to requirements.md in the project root. Replace <...>. Delete these comments when done.
     Rules: one testable sentence and one value per row; IDs never reused or renumbered;
     every row names a verification ID or has status "open" with an entry in open-points.md;
     status "met in model" needs a passed model check; "verified" needs all named verifications passed,
     at least one of them not a pure model check. -->

Status <YYYY-MM-DD>. Levels: S system, SS subsystem (codes from `docs/function-structure.md`), C component. Verifications: `verification-plan.md`.

## Tree

<!-- One line per requirement, indented under its parent. Keep in sync with the table. -->

- REQ-01 <short title> [S]
  - REQ-01.1 <short title> [SS (<code>)]
    - REQ-01.1.1 <short title> [C (<code>)]

## Requirements

<!-- ID: REQ-NN (S), REQ-NN.m (SS), REQ-NN.m.k (C); next free number.
     Level: S | SS (<subsystem code>) | C (<subsystem code>).
     Parent: "–" for S; existing requirement ID otherwise.
     Requirement: "The enclosure keeps ...", not "should if possible ...".
     Value: number with unit and tolerance, or yes/no.
     Source: person or document with date; ADR; parameter name in the model.
     Confidence: measured | model | datasheet | assumption | decided | open (qualifiers allowed: "datasheet; position: assumption").
     Method: model | simulation | inspection | test | review, one sentence.
     Verification: VER IDs, comma separated; "–" only with status open.
     Status: open | in progress | met in model | verified | rejected. -->

| ID | Level | Parent | Requirement | Value | Source | Confidence | Method | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| REQ-01 | S | – | <The product ...> | <value ± tol unit> | <source, date> | <decided> | <test: ...> | <VER-01> | open |
| REQ-01.1 | SS (<code>) | REQ-01 | <The subsystem ...> | <value> | <source> | <datasheet> | <model check> | <VER-02> | open |
