# MagnifiCAD 1.2 test drawings

These are original drawings entered in MagnifiCAD. Both `.cd2` and `.symbol` are the program’s native outputs. The PNGs show the files reopened in MagnifiCAD, except for the PostScript rasterization and the two text diagnostics listed below.

Copy the `.cd2` files into the application’s **Drawings** drawer and open with **Project → Open…**. For the placement drawing, put `triangle.symbol` in the application’s **Symbols/Standard** drawer before opening.

| File | Contents | Picture |
| --- | --- | --- |
| `line.cd2` | One solid horizontal Line in layer 0 **Unnamed**, from (98.860104, 108.186528) to (309.637306, 108.186528) mm. | Reopened |
| `line-dot.cd2` | An exact native pair with `line.cd2`. The only addition is one construction Point at (343.269231, 74.003497) mm in the same layer. | Reopened |
| `shapes.cd2` | Layer 0 **Unnamed** has the same line and point, a diagonally hatched axis-aligned rectangle, a circle, an ellipse, a two-vertex open Polyline, a three-point Polycurve, and a six-sided Polyform. Layer 7 **Profile** has a quarter Counter-Arc and a triangular closed Polyline. It has one named view, **Sheet**, and both layers are shown. | Reopened |
| `grouped.cd2` | Same geometry, view and layers as `shapes.cd2`. The circle and ellipse belong to one group on layer 0. The picture shows the pair picked as a single item just after reopening. | Reopened and picked |
| `Symbols/Standard/triangle.symbol` | One closed triangular Polyline with local points (0,0), (28.531469,32.097902) and (56.171329,0). Created with **Create Symbol**. | Loaded through the symbol library |
| `triangle-placement.cd2` | One linked instance of `triangle.symbol` in layer 0 at (180,140) mm, scale 1 and angle 0. Its geometry comes from the library file. | Reopened |
| `line.ps` | One-page portrait PostScript plot of `line.cd2`. Program output with Extents, print scale 1:200, offsets −3050 and −3965, 100 percent axis scales, zero rotation and no border, grid or axes. | Full page rendered in Ghostscript |
| `screen.mcadprefs` | Saved global preferences with a MagnifiCAD public screen, PAL 640 × 512 interlaced, 16 colours, Y ratio 1, `newtopaz.font` 8, grid display off and icon generation off. | Mode requester after loading |
| `text.cd2` | One text object, **LABEL**, at (178.321678,169.405594) mm in layer 0, using `newtopaz.font` size 8. Saved with the 68000 executable. Both executables stalled on the loading message when asked to reopen it in the tested Workbench. | Before closing, reopen attempt |

The public build’s DXF output and ARexx macro saving were unavailable. The R12 DXF used to check the importer was prepared outside MagnifiCAD and is outside this collection.

The washhouse thermometer board from the film includes the native project, its reopened view and the PostScript plot.
