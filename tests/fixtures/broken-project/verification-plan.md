# Verification plan (broken fixture)

| ID | Name | Requirements | Method | Criterion | Counter-test | Result | Passed |
|---|---|---|---|---|---|---|---|
| VER-01 | Vacuum test | REQ-01, REQ-01.1 | test | drop ≤ 20 mbar | – | – | open |
| VER-02 | Review | REQ-02, REQ-02.1, REQ-06, REQ-09 | review | ratings | – | – | open |
| VER-03 | Orphan test | – | test | – | – | – | open |
| VER-04 | Never seen a fault | REQ-07 | model / simulation | 0 | – | 0 | yes |
| VER-05 | Failed model check | REQ-08 | model | 0 | – | 3 | no |
| VER-06 | Reason missing | REQ-01 | test | 0 | not applicable | 0 | yes |
| VER-07 | Free text as verdict | REQ-01 | test | 0 | – | 0 | looks good |
