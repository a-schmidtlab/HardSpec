# Confidence levels

Every number in a HardSpec project carries a source and a confidence level. The level says how much the number can be trusted; the source says where it came from.

| Level | Meaning | Typical source |
|---|---|---|
| **measured** | measured on the device or observed in operation | test report, measurement log |
| **model** | read from CAD, a calculation script or a simulation | model check output with commit hash |
| **datasheet** | manufacturer information | datasheet with revision and page |
| **assumption** | inference or general knowledge, not verified | engineering judgement, rule of thumb |
| **decided** | set by the responsible person; an ADR exists | ADR-NNN |
| **open** | unknown; listed in the open points | OP-NN |

Projects may extend the list (for example **simulation** for circuit simulation results in a PCB project) in `hardspec.toml`. Keep the list short; every level must be distinguishable in practice.

## Rules

1. **No number without a source.** A value in a requirement, a parameter file, an interface document or a calculation names where it comes from. In code, the source goes into the comment next to the parameter, together with the requirement ID.
2. **Mark the level where the number is used.** In tables use the Confidence column; in prose use square brackets: "friction coefficient 0.3 [assumption]".
3. **Conflicting sources: write both.** If the datasheet says 6.0 mm and the measurement 6.2 mm, both values appear, and the conflict is an open point until resolved. Do not average or silently pick one.
4. **Upgrade, do not overwrite.** When an assumption is later measured, the row changes to `measured` with the new source; the old value goes into the change history or the commit message.
5. **Qualifiers are allowed.** A cell may hold more than one level when parts of the value have different origins: "datasheet; position: assumption". Each part must name one of the allowed levels; the checker rejects parts that do not.
6. **Critical assumptions are registered.** An assumption that would change the design goes into `assumptions.md` with who checks it, when, and what fails if it is wrong.
7. **Decided means recorded.** `decided` without an ADR is not allowed. If the decision is not yet recorded, write the ADR first.

## Why this matters in hardware

Hardware designs combine numbers of very different reliability: measured dimensions of existing parts, catalogue values, estimates of friction, heat transfer or creep. A margin calculated from assumed values is itself an assumption. Marking every input makes it visible where a test is needed before the design can be released, and it tells a reviewer which numbers to challenge first.
