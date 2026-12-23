# Design change: commit message and key-figure comparison

<!-- Use for every change to design sources (CAD, schematic, layout, harness YAML, simulation).
     Without a REQ ID or ADR: create the requirement or ADR first. Check affected interfaces (N² matrix) first. -->

## Procedure

1. Name the reference (REQ ID or ADR).
2. Check the interfaces touched (`docs/function-structure.md`, N² matrix); plan the version change.
3. Save the current key figures (or take them from the key-figure log).
4. Change only the sources (parameters, part files, schematic, YAML); never generated exports.
5. Run the checks (model key figures, collisions, connections of all parts, ERC/DRC, harness check, simulation). Pass/fail by exit code.
   Check new and changed parts against `design-rules.md`; exceptions with a reason.
6. Compare key figures; name deviations above the threshold; justify deteriorations.
7. Update interface documents (version, change history) and the other side.
8. Run `tools/hardspec_check.py`.
9. Commit only the changed files, with the message below.

## Commit message

```
<area>: <what changed> (REQ-NN, ADR-NNN, IF-NN vX.Y)

Reason: <one sentence, reference to requirement or decision>
Changed: <parameter names; part files; sheets; nets>
Source: <datasheet page, calculation, measurement>
Checks: collisions 0 -> 0; <key figure> <before> -> <after>; ERC 0; checker PASS
Open: <new open points or "none">
```

## Key-figure comparison

| Key figure | Before | After | Criterion | Remark |
|---|---|---|---|---|
| Collision volume | 0 | 0 | 0 | |
| <envelope / height> | | | <REQ-NN> | |
| <mass> | | | | |
| <margin: stability, torque, safety factor> | | | | |
| <manufacturability: supports on sealing faces, bodies per part> | | | | |
| <ERC errors / DRC errors / netlist rules passed> | | | | |
