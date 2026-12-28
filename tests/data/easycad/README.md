# EasyCAD practice drawings

These are original drawings made in EasyCAD for Windows. EasyCAD 4.50 wrote the ECW files under Windows 3.1 running in DOSBox-X. Each native file was loaded again from disk and photographed in EasyCAD. All units in this list are drawing units. The earlier 4.07 exercises were made in the demo.

| File | Contents | Reopened |
| --- | --- | --- |
| BRKT450.ECW | Green box from (1,1) to (9,5), two radius-.3 holes at (2,2) and (8,2), and a horizontal dimension between the bottom corners at Y=.5. It reads 8.000. | EasyCAD |
| GRID450.ECW | Six green radius-.28 holes in three columns at X=2, 4.5, 7 and two rows at Y=1, 3. A magenta box from (1,0) to (8,4) frames the array. The red 5.000 dimension runs between the outer hole centers of the lower row at Y=-.55. | EasyCAD |
| CURV450.ECW | Green cubic Bézier with ends (1,5), (5,5) and controls (2,7), (4,4). Red cubic B-spline through the control sequence (1,3), (2,5), (4,2), (5,4). Magenta parabolic spline with controls (1,1), (2,2.5), (4,0), (5,2). | EasyCAD |
| HOLE450.ECW | Green box from (1,1) to (9,5) and two separate radius-.5 circles at (3,3) and (7,3). | EasyCAD |
| FILL450.ECW | Same boundaries as HOLE450, combined with MultiPoly and the Solid Fill style. The two circular regions are holes in the green fill. | EasyCAD |
| SYMB450.ECW | One `TAB` definition contains a clipped-corner five-point polygon and a radius-.25 circle at (.6,.75). Its three unit-scale references are at (1,1), (4,1) and (8,1), with the third turned +90°. | EasyCAD |
| DETL450.ECW | Two width-.25 green outlines. The open centerline runs (1,7), (3,7), (4,8). The closed one runs (5,7), (8,7), (8,8), (5,8). The green ellipse has center (3,4) and semiaxes 1.5 and .7. A red radius-1 arc runs from 0° to 90° about (7,4). On Notes, the red label `Gauge` is at (4,2), height .3, angle 30°, and a red point is at (8,.8). | EasyCAD |
| PART450.ECW | Write Part from HOLE450 with part origin (1,1). The rectangle now starts at (0,0) and the holes are at (2,2) and (6,2). | EasyCAD |
| PRTI450.ECW | Two copies of PART450 made with Part Array, at (0,0) and (9,0) with unit scale and zero rotation. Each copy is an individual group. | EasyCAD |
| CORN450.ECW | Two separate L-shaped pairs of lines. Green points (1,1), (5,1), (5,4), and red points (7,1), (11,1), (11,4). | EasyCAD |
| FLET450.ECW | CORN450 with a radius-.6 fillet at the green corner, trimming both legs. The added arc is red. | EasyCAD |
| CHMF450.ECW | FLET450 with the red corner chamfered .5 units from the intersection, trimming both red legs. | EasyCAD |
| CLIP450.ECW | BRKT450 copied via Clip to a fresh sheet and pasted with unit scale, zero rotation and a (3,2) displacement from the clipboard origin (0,0). The hole centers are (5,4) and (11,4). | EasyCAD |

The 4.07 demo also displayed BRKT450, SYMB450, and DETL450 in Windows 3.1.

## Exports of BRKT450

| File | Contents | Opened again |
| --- | --- | --- |
| BRKT450.DXF | ASCII export from DXF Save with the bundled 4.50 module. The outline is a closed POLYLINE, the holes are CIRCLE entities and the dimension is drawing graphics. The file has BLOCKS and ENTITIES sections. | DXF Open in EasyCAD 4.50 |
| BRKT450.WMF | Placeable Windows Metafile from Save As, with largest dimension set to five inches. | WMF rendering |
| BRKT450.PS | One monochrome portrait PostScript page from Print, with Entire drawing and Fit to page. Windows' Apple LaserWriter driver was connected to FILE:. | Ghostscript rendering |

## Rebuild the geometry

Open a fresh drawing for each script using **File → Script**. The files use ASCII and CRLF. The scripts create actual EasyCAD entities and can be used without saving.

- BRACKET.SCR, ARRAY.SCR, CURVES.SCR, and HOLES.SCR also ran in 4.07. They rebuild BRKT450, GRID450, CURV450, and HOLE450 respectively.
- FILL.SCR draws the same contours and combines them with the Solid Fill style and MultiPoly.
- SYMBOL.SCR creates the TAB definition. Use **Insert → Draw Symbol**, unit scale and zero rotation, then place it at (1,1) and (4,1). Finish, run Draw Symbol again, give 90° rotation and place it at (8,1). Use `ZEXT`.
- BRACKET.MAC was written by EasyCAD 4.07 with Save Macros. Load it with **Macros → Load Macros**, then enter `BracketBlank` at the command prompt. Macro result
- For DETL450, use **Wide Path**, **Wide Poly**, **Center and Axis Points**, and **Center, Start, End** with the inputs above. The arc points are (7,4), (8,4), and (7,5). Add a Notes layer, set it current, and set text height .3 and angle 30° before placing the label. Place the red point last. The layer holds only the text and point.
