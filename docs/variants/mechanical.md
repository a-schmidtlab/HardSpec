# Variant: mechanical design with CAD as code

This variant applies when the mechanical model is written as code (for example build123d or CadQuery in Python) or is at least scriptable (FreeCAD macros). It also works with conventional CAD if key figures can be exported by a script.

## Layout

| Path | Content |
|---|---|
| `cad/params.py` | all dimensions and material data as named parameters; each with source, confidence level and REQ ID in the comment |
| `cad/parts/` | one file per part; geometry only, no numbers that are not taken from `params.py` |
| `cad/assembly.py` | assembles the parts and runs the model checks; prints key figures; optionally exports STEP/STL |
| `cad/export/` | generated STEP, STL, images and key-figure reports; not edited by hand, not in Git except images used in documents |
| `cad/reference/` | models and datasheets of purchased parts, scans and photos of existing parts |

## Key-figure run after every model change

The assembly script computes, at minimum:

- **Collisions:** intersection volume between all parts that must not touch, at all relevant positions of moving parts (for example every 15° of a rotation, end stops included). Criterion: 0.
- **Connections:** every part of the assembly hangs on the root part through a checked joint (thread engagement, contact area, glue area, fit); exported as JSON for the checker (see [../verification.md](../verification.md#completeness-the-part-list-comes-from-the-model)).
- **Clearances and envelope:** bounding box, height in every position, ground clearance, minimum gaps at critical places.
- **Mass properties:** mass per part from volume and density, centre of gravity, buoyancy and net weight in water if relevant, moments about pivots.
- **Stability and loads:** tipping margin, sliding margin, torque reserve of drives.
- **Manufacturability:** largest dimension per printed part against the build volume, print orientation, overhangs and supports (no supports on sealing faces), one solid body per printed part; machined parts reduced to plates, rings and turned parts with holes if the workshop requires it.

Rules:

1. Save the previous key figures before the change, run after the change, compare. Name deviations above a threshold (for example 1 mm or 50 g) in the commit message; justify any deterioration.
2. All collision sums are zero before a commit.
3. Record the key figures with date and commit in the project's key-figure log (for example a section of the concept document).
4. Changes go into `params.py` (dimensions) or part files (geometry), never into exports.
5. Check which interfaces the change touches (N² matrix) before making it.

## Design rules

Edges, lead-in chamfers, printability, machinability, assembly and part marking are covered by the catalogue in [../design-rules.md](../design-rules.md). Put the project values into `params.py` with the rule ID in the comment, so that the assembly script can check them.

## Simulation

| Question | Tool examples | When |
|---|---|---|
| Stress and deflection under pressure or load | FEA with CalculiX (via FreeCAD FEM), Gmsh or Netgen for meshing | rough before G2, confirmed before G3 |
| Natural frequencies | modal analysis (CalculiX) | before G3 if vibration matters |
| Heat | steady-state thermal FEA, or a 1-D thermal resistance network first | before G3 |
| Motion | kinematic sweep in the assembly script; assembly workbench only if needed | with every change to moving parts |

Check mesh convergence once (two mesh sizes). Anisotropic printed material is analysed with a reduced modulus across layers and marked as an estimate. Seals are designed from the manufacturer's tables rather than simulated.

## Visual inspection

Render views with the enclosure hidden, moving parts at their limits, and key features labelled; look at them before accepting a change (see [../ai-agents.md](../ai-agents.md#visual-inspection-before-acceptance)).
