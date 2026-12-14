# FMEA

Failure Mode and Effects Analysis (FMEA) asks for each part or function: how can it fail, why, with what effect, how would we notice, and what do we do about it. HardSpec uses a lean FMEA in the sense of IEC 60812:2018, *Failure modes and effects analysis (FMEA and FMECA)*, in one Markdown table that links every action to a requirement, decision or verification.

## Table

| ID | Item / function | Failure mode | Cause | Effect | Detection | Action (REQ / ADR / VER) | O | S | D | RPN | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|

- **Item / function:** part or function ID from the function structure.
- **Detection:** how and when the failure becomes visible: before use (test, inspection), during use, or never.
- **Action:** a design measure references a REQ ID or ADR; a check references a VER ID; an operating measure references the user manual.
- **O** occurrence, **S** severity, **D** detection, each 1 to 10 (D: 10 = hard to detect).
- **Status:** date of the last rating, or `open` if an action is required and missing.

Template: [../templates/fmea.md](../templates/fmea.md).

## Prioritisation

Two schemes are in use; choose one per project and state it at the top of the file.

- **Risk priority number** RPN = O × S × D. Simple and widely known. Its weakness: very different combinations give the same product, and a high severity can hide behind low O and D. HardSpec therefore adds a severity rule: **action required for RPN ≥ 100 or S ≥ 8** (thresholds configurable per project).
- **Action priority** (AP: high, medium, low) as in the AIAG & VDA FMEA Handbook (2019): a lookup table that weights severity first, then occurrence, then detection. Use it when the project already works with that handbook.

Severity anchors help to rate consistently. Write them at the top of the file for your product, for example: 10 = total loss or safety hazard; 8 = mission aborted, manual intervention needed; 5 = degraded performance; 2 = inconvenience.

## Rules

1. Every action that is a check gets a VER ID in the verification plan; every design action references a REQ ID or ADR.
2. After every design change to seals, drives, fasteners, supply or other critical functions, re-rate the affected rows and update the date.
3. A failed test triggers a review of the related FMEA rows.
4. The ratings are assumptions until supported by test data; say so at the top of the file.
5. Keep the list ranked (by RPN or AP) in a short paragraph below the table, so that the verification programme can be derived from it.
