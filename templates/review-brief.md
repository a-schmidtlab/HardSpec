# Review brief: <schematic | layout | part>

<!-- For an independent reviewer: separate agent run, fresh context, read-only, preferably a different model
     than the one that produced the design. Do NOT include the designer's rationale.
     Store the report unchanged in tests/VER-NN-YYYY-MM-DD.md and add a "Resolution" column afterwards. -->

```
You review, as an independent reviewer, the <schematic | layout | part> of <short neutral description>
in the folder <absolute path>. Do not change any file except your report <absolute path to report>.

Subject: design state at commit <hash>.
Documents:
- Requirements: requirements.md, <spec files>
- Design files: <netlist, PDF, layer images, model export, drawings>
- Datasheets and reference designs: <list with file name and one sentence on what each is for>
- Interfaces: interfaces/IF-*.md; single sources: <harness YAML, net list>

Procedure: check every checklist item against the datasheet (give the page) or the requirement (give the ID).
Recalculate wherever a number arises (dividers, current limits, trace widths, losses, safety factors).
Look for what is missing, not only for what is wrong: take the part list or net list from the design, ask of every part
what holds it, how it gets in and what gives way, and compare the scope of each check script with that list.
Report only what you can support with evidence; mark assumptions as "Question".
Read the datasheets yourself; do not rely on part names.

Checklist:
- <domain-specific items, for example: supply and protection, regulator compensation, strapping pins,
  decoupling, clocks, interface levels and directions, driver inputs, ESD, connector pinout against the
  single source, current per contact; for layout: hot loops, return paths, impedance, length matching,
  isolation, antenna keep-out, manufacturer rules, test points; for mechanics: load path, fits, wall
  thickness, sealing faces, assembly sequence, tool access>

Report (Markdown):
| No | Class (error / risk / note / question) | Location | Finding | Evidence (datasheet page, REQ ID, calculation) | Proposal |
Then: list of checked items without findings; limits of the review (what you could not check).
```

After the review: do not shorten the report; add the column "Resolution" (fixed in commit ... / rejected because ..., with source). Findings of class "error" are resolved before the gate.
