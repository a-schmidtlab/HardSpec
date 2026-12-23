# Design rules for parts

Requirements say what a part must do. They rarely say that it has no sharp edges, that it can only be mounted the right way round, or that an old and a new version can be told apart. Such gaps pass every requirement check and show up at the bench. This page is a short catalogue of rules that close them.

## How to use the catalogue

1. Copy [../templates/design-rules.md](../templates/design-rules.md) to `design-rules.md` in the project. Delete rules that do not apply; add your own with the next free ID.
2. **Set the values per project.** They depend on printer, material, workshop and part size. Every value carries a confidence level like any other number (see [confidence-levels.md](confidence-levels.md)). The values below are starting points.
3. **Give every rule a check:** a script on the model where possible, otherwise a question for the visual inspection. A rule nobody checks is deleted. Script checks need a counter-test like every other check (see [verification.md](verification.md)).
4. **Exceptions are allowed, with a reason,** listed per part in the project file. A requirement or an ADR takes precedence over a design rule.
5. Apply the rules to parts that are not made yet. A part already made is changed only if the violation matters for its function.

Rules that protect a function (for example DR-02) belong in the requirements as well, with a verification.

## Catalogue

Source column: numbers refer to the list below. "Practice" means common workshop practice without a source that was checked; treat its values as assumptions.

### Edges and joining

| ID | Rule | Why | Check | Starting value | Source |
|---|---|---|---|---|---|
| DR-01 | Every edge a hand can touch is broken by a chamfer or radius; edges of parts that are carried are rounded more. | injuries, chipped edges | script | ≥ 0.5 mm; carried parts radius ≥ 3 mm | value: practice; NASA requires 3.5 mm at edges and 7 mm at corners for loose equipment of 3 to 15 kg [1] |
| DR-02 | Every opening an O-ring slides into has a lead-in chamfer whose wide end is larger than the free O-ring. The ring passes no sharp edge, thread or cross hole. | the ring is pinched or cut during assembly | script | 10° to 20° | [2] |
| DR-03 | Of two parts that plug into each other, at least one has a chamfer. | parts find each other, no tilting | script, inspection | 0.5 to 1 mm × 45° | rule [3]; value: practice |
| DR-04 | Where an outside edge enters an inside corner, the chamfer is larger than the corner radius. | the part otherwise rests on the radius, not on its face | script | chamfer > radius | practice |

### Printed parts (FDM)

| ID | Rule | Why | Check | Starting value | Source |
|---|---|---|---|---|---|
| DR-05 | Edges on the print bed have a 45° chamfer; no radii facing down. | compensates the squeezed first layer; downward radii overhang | script | 0.4 to 0.5 mm | rule [3], [4]; value: practice |
| DR-06 | Overhangs stay within the printable angle, otherwise the print note names the supports. No supports on sealing faces and fits. | surface quality, rework | script | ≤ 45° | [5] |
| DR-07 | Horizontal holes are teardrop-shaped or have a drilling allowance; fit holes are always finished by machining. | the top of the hole sags | inspection | – | practice |
| DR-08 | Holes for threaded inserts are deeper than the insert; the screw never reaches the bottom. | a bottoming screw pushes the insert out | script | insert length + 2 thread pitches | [6] |
| DR-09 | The wall around an insert is thick enough, thinner only with a calculation. | bulging during installation, pull-out | script | boss diameter 2 to 3 × insert diameter | practice; confirm with the insert supplier |
| DR-10 | The main load runs within the layers; tension across layers only with a calculation. | printed parts are weakest across layers | inspection | – | [4] |

### Machined parts

| ID | Rule | Why | Check | Starting value | Source |
|---|---|---|---|---|---|
| DR-11 | Vertical inside corners have a radius that a normal tool can cut. | otherwise not machinable, or only with a thin tool | script | ≥ 1/3 of the pocket depth | [7] |
| DR-12 | As few setups as possible; closely toleranced features in one setup. | offset after re-clamping | inspection | – | setups [7]; tolerances: practice |
| DR-13 | The drawing states how edges are to be deburred and names the exceptions. | burrs injure hands and seals | inspection | – | burr-free surfaces [1]; ISO 13715 defines the drawing symbols |

### Assembly and service

| ID | Rule | Why | Check | Starting value | Source |
|---|---|---|---|---|---|
| DR-14 | A part is either fully symmetric or so clearly asymmetric that it fits only the right way round. | parts mounted the wrong way | script, inspection | – | practice (design for assembly) |
| DR-15 | If a wrong orientation is possible and harmful, the part carries an orientation mark. | as DR-14 | inspection | – | practice |
| DR-16 | As few screw types as possible; similar lengths only where a mix-up does no harm. | mix-ups, tool changes, stock | script (list of screws) | – | [8] |
| DR-17 | Every screw can be reached with a normal tool in the planned assembly order. | assembly, service | script | – | practice (design for assembly) |
| DR-18 | Parts that stick have a way to release them (jacking thread, grip edge or pry slot away from the seal); sealed volumes can be vented first. | seals and vacuum hold covers; prying ruins the sealing face | inspection | – | practice |

### Wet or outdoor use

| ID | Rule | Why | Check | Starting value | Source |
|---|---|---|---|---|---|
| DR-19 | No outside pockets or gaps in which water stays; otherwise a drain. | crevice corrosion, also of stainless steel in chlorinated water | inspection | – | practice |
| DR-20 | Sealing faces do not touch the table when the part is put down; a rim stands proud. | scratches | script, inspection | – | practice |

### Marking

| ID | Rule | Why | Check | Starting value | Source |
|---|---|---|---|---|---|
| DR-21 | Every made part carries a short part number and its version; very small parts carry dots for the version. | old and new versions look the same | script | – | [9] |
| DR-22 | Lettering is engraved, not on sealing faces, fits, bearing seats or highly stressed areas. | readable, no notch in the wrong place | script | printed: ≥ 0.5 mm deep, strokes ≥ 0.5 mm wide, height ≥ 5 mm | depth and width [5]; rest: practice |
| DR-23 | Number and version come from the model parameters, not from typing. The version on a part rises only when that part changes. | the marking is otherwise wrong sooner or later | script | – | practice |

## Sources

1. NASA-STD-3001, *NASA Space Flight Human-System Standard, Volume 2: Human Factors, Habitability, and Environmental Health*, Revision C, 2022: requirements V2 9009 to V2 9012.
2. Parker Hannifin. *Parker O-Ring Handbook*, ORD 5700: figure "Proper Designs for Installation of O-rings".
3. Prusa Research. *Modeling with 3D printing in mind*. https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135
4. Hubs. *How to design parts for FDM 3D printing*. https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/
5. HLH Rapid. *Design guide: FDM 3D printing*. https://hlhrapid.com/knowledge/design-guide-fdm-3d-printing/
6. SPIROL. *How to design the proper hole for heat/ultrasonic inserts*. https://www.spirol.com/resources/white-papers/how-to-design-the-proper-hole-for-heat-ultrasonic-inserts/
7. Hubs. *How to design parts for CNC machining*. https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/
8. PALNI. *Design for Manufacture and Assembly Best Practices*. https://pressbooks.palni.org/designmanufactureassembly/chapter/chapter-5/
9. Prusa Research. *3D printed parts* (part number and version marking). https://help.prusa3d.com/article/3d-printed-parts_5194

The printing rules come from service providers and printer manufacturers, not from tests with your material. Confirm critical values with a test piece.
