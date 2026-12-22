# Verification plan: SP-1 sensor pod

Status 2026-03-14. Methods: analysis/model, simulation, inspection, test, review. Reports: `tests/VER-NN-YYYY-MM-DD.md`. Model checks (VER-01) are documented by the commit hash of the script run.

| ID | Name | Requirements | Method | Equipment | Criterion | When | Counter-test | Result | Date | Passed |
|---|---|---|---|---|---|---|---|---|---|---|
| VER-01 | Model checks | REQ-01.1, REQ-04, REQ-04.1 | model | CAD script `cad/checks.py`: bounding box, minimum wall thickness, groove dimensions against the O-ring table | outer ≤ 120 × 80 × 60 mm; wall ≥ 3.0 mm; compression 20 … 30 % | after every model change, G2 | wall set to 2.5 mm and groove depth to 2.4 mm: both reported (commit 3f2a9c1) | 112 × 74 × 52 mm; wall 3.5 mm; compression 24 % (commit 3f2a9c1) | 2026-03-10 | yes |
| VER-02 | Vacuum test | REQ-01.1, REQ-01.2 | test | hand vacuum pump with gauge (resolution 10 mbar), vacuum plug in a blind thread | hold −0.5 bar for 15 min, drop ≤ 20 mbar; test rig checked leak-free before | after every assembly, G4 | PETG print with porous groove floor: found, drop 180 mbar | PETG print: drop 180 mbar (failed, 2026-02-10); PC body: drop 10 mbar | 2026-03-12 | yes |
| VER-03 | Immersion test | REQ-01, REQ-01.2 | test | pressure pot at 0.2 bar, humidity indicator card inside | no water, indicator unchanged after 72 h | G4 | – | – | – | open |
| VER-04 | Supply current and reverse polarity | REQ-03, REQ-03.1 | test | lab supply with current limit, multimeter | average ≤ 100 mA at 5.0 V; after −6 V for 60 s full function | G4 | – | – | – | open |
| VER-05 | Component temperature ratings | REQ-02, REQ-02.1 | review | bill of materials with datasheet links | every part rated ≥ −20 … +70 °C | G2 | one part rated 0 … +70 °C added to the list: found | 14 of 14 parts rated −40 … +85 °C | 2026-03-09 | yes |
