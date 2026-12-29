# Test drawings made with the CADTERNS package

The recital skirt documents the custom draft made in the CADTERNS 5.0 film.

Drawn by us in the **AutoSketch for Windows Release 2.0 Limited Demo** (by Autodesk) that comes
with **CADTERNS 4.0G Limited Version** (CADTERNS Custom Clothing Inc., White Rock, BC), under
Windows 3.1. CADTERNS is a pattern-drafting program that does its drawing work in a CAD program;
this demo is that program. None of these is a copy of a shipped sample. Each was started from the
CADTERNS inch template `cdtrnsin`, with all points typed, not dragged.

**What these files are, and are not.** CADTERNS itself does not save in the Limited Version, and the
AutoSketch demo refuses Save, Save As, Export and Part Clip ("This feature is not available in the
AutoSketch Limited Demo version."). So there is no `.ctn`, `.skd` or `.dxf` of ours. What the demo
does write from a drawing is:

| Extension | What | How it was made |
|---|---|---|
| `.MCR` | AutoSketch 2 macro: a text record of the drawing commands and points | Custom > Record Macro, draw, Custom > End Macro |
| `.PS` | PostScript (Windows 3.1 Apple LaserWriter II NT driver, to FILE:) | File > Print, Letter sheet at 1:1 |
| `.PLT` | HPGL (Windows 3.1 "HP 7475A" plotter driver, to FILE:) | the same, with that printer chosen |

Every printout carries the demo's stamp, "Drawn with the limited demo version of AutoSketch for
Windows. Please contact Autodesk at 1-800-228-3601 to order." It is in the `.PS` and `.PLT` as
drawn strokes, on top of our drawing. It is not in the `.MCR`.

`screen/NAME.png`: the program was closed, Windows restarted, and `NAME.MCR` run with Custom > Play
Macro in a new drawing. All eight came back as drawn. `printed/NAME-ps.png` is the PostScript
rendered with Ghostscript, `printed/NAME-plt.png` the HPGL drawn by `../notes/tools/cadterns.py`.
(The program cannot read back `.PS` or `.PLT`.)

Units are inches, origin bottom left, y up. Unless said otherwise objects are white (printed black),
solid, on layer `cutting`.

| Name | What is in it | Differs from SQUARE by |
|---|---|---|
| `SQUARE` | one box, corners (1,1) and (3,3) | (base) |
| `GREEN` | the same box in colour 3 (green) | colour. `.MCR` has `SET COLOR 3`, `.PLT` uses pen 3 (`SP3`), `.PS` is byte for byte that of SQUARE (black-and-white printer) |
| `DASHED` | the same box, line type Dashed (scale 0.5) | line type. Dashes are separate strokes in `.PLT` |
| `LAYER` | the same box on layer `stitching` | layer. `.MCR` has `CURRENTLAYER stitching`; `.PS` and `.PLT` are the same bytes as SQUARE's: printouts carry no layers |
| `DIMENS` | the same box and a horizontal dimension above it from (1,3) to (3,3), line at y 3.75, reads `2` | a dimension |

| Name | What is in it |
|---|---|
| `SHAPES` | line (1,10)-(7,10); box (1,7)-(3,9); circle centre (5,8) radius 1; arc (1,5), (2,6), (3,5); polyline (4,5) (5,6) (6,5) (7,6); ellipse centre (2,3), half-axes 1 and 0.5; six-sided polygon centre (5,3), a corner at (6,3); point (7,3); curve through the control points (1,1) (2,2) (3,1) (4,2); quick text `SHAPES 123` from (1, 0.4) |
| `SKIRT` | our own quarter skirt front with a waist dart: centre front (1,1)-(1,10), waist to (2.75,10), dart to (3.25,7) and back to (3.75,10), waist to (5.25,10), hip (6,7.5), side to (6,1), hem back to (1,1) in two lines meeting at (3.25,1); a grain line (2,2)-(2,6); text `FRONT` at (1.2,6.25). Separate lines, not a polyline |
| `SKIRTHEM` | `SKIRT` with the dart moved to the hem: everything inside the window (3.2,0.5)-(6.5,10.5) rotated 18.92 degrees about the dart point (3.25,7), which closes the waist dart, then the two new dart legs from (3.25,7) to (3.25,1) and to (5.196,1.324) |

`SKIRTHEM.PLT` was plotted with the plotter set to B-size paper: the drawing reaches 10.49 in high and
7.8 in wide, which the driver clips on A-size paper.
