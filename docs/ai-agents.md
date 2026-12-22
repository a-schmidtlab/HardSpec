# Working with AI agents

HardSpec was developed with an AI coding assistant (Claude Code) doing most of the modelling, calculation, scripting and documentation, under the direction of one engineer. The rules below are what made that work reliable. They apply to any agent that can read and write files in the repository.

## Roles

| Role | Does | Does not |
|---|---|---|
| Responsible person (engineer, owner) | decides, sets requirements, accepts risks, releases parts (three questions) and orders, closes gates | delegate decisions to the agent |
| Main agent | plans, writes artifacts, briefs sub-agents, checks their results, keeps HardSpec consistent | declare a design correct without evidence; decide open points; answer the release questions |
| Sub-agent (design) | executes a precise brief: model, script, calculation, document | change anything outside the brief; commit other files |
| Sub-agent (review) | independent review with fresh context, read-only | see the designer's rationale; edit the design |

The main agent remains responsible for every result it accepts from a sub-agent, and for applying HardSpec continuously, not only at gates.

## Project rules file

The agent reads the project rules at the start of every session. For Claude Code this is `CLAUDE.md` in the project root; other agents have similar files. It contains the layout, ID scheme, rules, units, coordinate system, confidence levels and style. Template: [../templates/CLAUDE.md](../templates/CLAUDE.md). The skill in [../skill/hardspec/](../skill/hardspec/SKILL.md) contains the procedures for creating and updating artifacts.

## Briefing a design sub-agent

A sub-agent starts with no context. The brief must contain everything needed to do the work and to check it. Template: [../templates/agent-brief.md](../templates/agent-brief.md).

1. **Goal and references:** what to build or change; REQ IDs, ADRs, IF IDs with versions.
2. **Model to follow:** the existing part, photo, drawing or earlier design to imitate. The main agent looks at it first and describes the relevant geometry in words; the sub-agent should not have to guess from a file name.
3. **Position and axes:** coordinate system, origin, orientation, mating parts.
4. **Dimensions and constraints:** numbers with source and confidence level; manufacturing process and its limits; standard parts to use; clearances.
5. **Files:** which files may be changed; where parameters live (no numbers in part files); which files must not be touched.
6. **Acceptance criteria:** measurable, for example "collision volume 0", "wall ≥ 3.0 mm", "ERC 0 errors".
7. **Mandatory validation:** key-figure run, collision check, comparison with the previous run, comparison with the model to follow.
8. **Mandatory simulation where applicable:** kinematics over the full range of motion, load case, printability or manufacturability check, circuit simulation.
9. **Report:** changed files, key figures before and after, images produced, open points, deviations from the brief.
10. **Commit rule:** commit only the named files, with the IDs in the message; or do not commit and leave it to the main agent.

## Verdict from checks, not from the agent

An agent's statement that something "works" is not evidence. The verdict comes from the exit code of check scripts, from key figures compared with the previous run, and from recorded tests. See [verification.md](verification.md#automated-checks).

A green check is only as good as its scope. An agent that writes a check also builds in a fault, shows that the check finds it, and states how many parts or cases exist and how many were checked. When a result is accepted, ask what the check did not look at.

## Visual inspection before acceptance

Numbers do not catch everything: a mirrored part, a component on the wrong side, a cable routed through a wall. Before accepting a result, the main agent (or the person) looks at it:

1. Produce views with a script: hide the enclosure, show the part in context, show the extreme positions of moving parts, label key features.
2. Write a list of questions before looking ("Is the bracket on the −Y side?", "Does the cable loop clear the frame at +30°?").
3. Look at every image and answer every question in writing.
4. Only then accept the result.

## Independent review

For schematics, layouts and critical parts, start a separate review agent with a fresh context, read-only access and, preferably, a different model from the one that produced the design. Do not pass on the designer's rationale; the reviewer judges from datasheets, requirements and the design files. Template: [../templates/review-brief.md](../templates/review-brief.md). Each finding is resolved or rejected with a reason.

## Decisions stay with people

Agents prepare options with numbers and sources, and ask. They do not decide open points, change requirement values, accept deviations, or place orders. When the responsible person decides, the agent writes the ADR on the same day, quoting the decision.

## Parallel agents

When several agents work in the same repository:

- each agent commits only the files it was asked to change (`git add <file>`, never `git add -A`);
- an agent does not commit in a repository where another agent has uncommitted changes in the same files; it reports instead;
- shared files (requirements, verification plan, interface index) are edited by one agent at a time, preferably the main agent.

## Cost awareness

Large models are expensive per token. Use them where judgement is needed (planning, review, inspection of results) and delegate execution with precise briefs. A precise brief is cheaper than two rounds of corrections. Read only the parts of large files that are needed; generated files (exports, logs) are summarised by scripts, not read in full.
