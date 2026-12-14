# FMEA: <project>

<!-- Copy to docs/fmea.md. Ratings 1 ... 10: O occurrence, S severity, D detection (10 = hard to detect).
     RPN = O x S x D. Action required for RPN >= 100 or S >= 8 (adjust thresholds for your project), or use
     Action Priority (AIAG & VDA) and state it here. Re-rate affected rows after every design change to critical functions. -->

Status <YYYY-MM-DD>. Ratings are assumptions until supported by test data. Severity anchors: 10 = <total loss / hazard>; 8 = <mission aborted>; 5 = <degraded performance>; 2 = <inconvenience>.

| ID | Item / function | Failure mode | Cause | Effect | Detection | Action (REQ / ADR / VER) | O | S | D | RPN | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-01 | <part or F-ID> | <how it fails> | <why> | <consequence> | <how and when noticed: before use / in use / never> | <design: REQ/ADR; check: VER; operation: manual> | | | | | <YYYY-MM-DD> |

## Ranking

<FM IDs ordered by RPN or AP, with the verifications that cover the top rows.>
