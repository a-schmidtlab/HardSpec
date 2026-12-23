# Design rules: <project>

<!-- Copy to design-rules.md. Delete rules that do not apply, add your own with the next free ID.
     Reasons, sources and starting values: docs/design-rules.md of the HardSpec repository.
     Project value: replace the starting value; confidence as for every number.
     Check: script name (with a counter-test) or question of the visual inspection.
     Exceptions: part and reason. State: open | checked: <model state, date> | violated: <parts, open point>. -->

| ID | Rule | Project value | Confidence | Check | Exceptions (part: reason) | State |
|---|---|---|---|---|---|---|
| DR-01 | Every edge a hand can touch is broken by a chamfer or radius; edges of parts that are carried are rounded more. | <≥ 0.5 mm; carried parts radius ≥ 3 mm> | assumption | <script: name> | | open |
| DR-02 | Every opening an O-ring slides into has a lead-in chamfer whose wide end is larger than the free O-ring. The ring passes no sharp edge, thread or cross hole. | <10° to 20°> | assumption | <script: name> | | open |
| DR-03 | Of two parts that plug into each other, at least one has a chamfer. | <0.5 to 1 mm × 45°> | assumption | <script, inspection: name> | | open |
| DR-04 | Where an outside edge enters an inside corner, the chamfer is larger than the corner radius. | <chamfer > radius> | assumption | <script: name> | | open |
| DR-05 | Edges on the print bed have a 45° chamfer; no radii facing down. | <0.4 to 0.5 mm> | assumption | <script: name> | | open |
| DR-06 | Overhangs stay within the printable angle, otherwise the print note names the supports. No supports on sealing faces and fits. | <≤ 45°> | assumption | <script: name> | | open |
| DR-07 | Horizontal holes are teardrop-shaped or have a drilling allowance; fit holes are always finished by machining. | – | – | <inspection: name> | | open |
| DR-08 | Holes for threaded inserts are deeper than the insert; the screw never reaches the bottom. | <insert length + 2 thread pitches> | assumption | <script: name> | | open |
| DR-09 | The wall around an insert is thick enough, thinner only with a calculation. | <boss diameter 2 to 3 × insert diameter> | assumption | <script: name> | | open |
| DR-10 | The main load runs within the layers; tension across layers only with a calculation. | – | – | <inspection: name> | | open |
| DR-11 | Vertical inside corners have a radius that a normal tool can cut. | <≥ 1/3 of the pocket depth> | assumption | <script: name> | | open |
| DR-12 | As few setups as possible; closely toleranced features in one setup. | – | – | <inspection: name> | | open |
| DR-13 | The drawing states how edges are to be deburred and names the exceptions. | – | – | <inspection: name> | | open |
| DR-14 | A part is either fully symmetric or so clearly asymmetric that it fits only the right way round. | – | – | <script, inspection: name> | | open |
| DR-15 | If a wrong orientation is possible and harmful, the part carries an orientation mark. | – | – | <inspection: name> | | open |
| DR-16 | As few screw types as possible; similar lengths only where a mix-up does no harm. | – | – | <script (list of screws): name> | | open |
| DR-17 | Every screw can be reached with a normal tool in the planned assembly order. | – | – | <script: name> | | open |
| DR-18 | Parts that stick have a way to release them (jacking thread, grip edge or pry slot away from the seal); sealed volumes can be vented first. | – | – | <inspection: name> | | open |
| DR-19 | No outside pockets or gaps in which water stays; otherwise a drain. | – | – | <inspection: name> | | open |
| DR-20 | Sealing faces do not touch the table when the part is put down; a rim stands proud. | – | – | <script, inspection: name> | | open |
| DR-21 | Every made part carries a short part number and its version; very small parts carry dots for the version. | – | – | <script: name> | | open |
| DR-22 | Lettering is engraved, not on sealing faces, fits, bearing seats or highly stressed areas. | <printed: ≥ 0.5 mm deep, strokes ≥ 0.5 mm wide, height ≥ 5 mm> | assumption | <script: name> | | open |
| DR-23 | Number and version come from the model parameters, not from typing. The version on a part rises only when that part changes. | – | – | <script: name> | | open |
