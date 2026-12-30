# BobCAD-CAM V16.0 demo (BobCAD-CAM; dealer Code Generation; 1997): test data

The demo cannot save drawings or NC code, so there is no .CAD file of ours. Drawing units are inches.

## Written by the program

- `POCKET.PS`: File > Print to a file, through the Windows 3.1 PostScript driver (Apple LaserWriter II NT), "Drawing scale".
  Drawn in the program: rectangle (0,0)-(3,2) with corner radius 0.5 (4 lines, 4 arcs), then Pocket > Auto, spiral, tool 0.25,
  step 0.15, stock 0.05, no islands: 51 entities in all, with the green "Start Here" label the program adds. The page has the
  screen's black background. `pocket-ps-render.png` is Ghostscript's rendering of it (not a picture from the program).

## Imports we made (written by ../notes/tools/mkdxf.py, DXF R12), and how the demo shows them

- `BASIC.DXF`: LINE (0,0)-(4,0) layer 1 colour 1; CIRCLE centre (2,2) r 1 layer 2 colour 3; ARC centre (5,1) r 1, 0-90 degrees,
  layer 3 colour 5; TEXT "PLATE A" at (0,3.5) height 0.25 layer 4 colour 2.
  Result: 3 entities; text missing, all blue, circle on layer 2. `basic-dxf-in-bobcad.png`, `basic-dxf-verify-circle.png`.
- `PLINE.DXF`: one closed POLYLINE with vertices (1,1), (3,1), (3,2).
  Result: 2 entities; the second runs from (76.2, 25.4) to (3,2) instead of (3,1) to (3,2). `pline-dxf-in-bobcad.png`.
- `MORE.DXF`: POINT (0,0); the same POLYLINE; SOLID (4,1),(5,1),(4,2),(5,2); INSERT at (2,4) of block CROSS (two lines of
  length 1 crossing); ELLIPSE centre (6,4), major axis (1,0), ratio 0.5 (ELLIPSE is not an R12 entity).
  Result: 3 entities (the point and the polyline's two lines). `more-dxf-in-bobcad.png`.

## The fish serving board (made for the film, 30 December 2026)

Drawn in the demo, in inches. The demo cannot save, so there is no `.CAD` file and it could not be reopened after a
restart; what there is, is the print-to-file page and a picture of the screen.

- `FISH.PS`: File > Print, "Fit all", through the Windows 3.1 PostScript driver (Apple LaserWriter II NT) to a file.
  `fish-ps-render.png` is Ghostscript's rendering of it.
- `fish-in-bobcad.png`: the finished drawing on the program's screen.

In the drawing (nose at 0,0): back = arc, centre (6,-4.5), radius 7.5, 53.1301 to 143.1301 degrees; tail = lines
(10.5,1.5)-(14,3.5)-(13,0); both mirrored in the X axis (6 entities). Eye = circle at (2.5,0.75), radius 0.25, with a
point at its centre; gill = arc, centre (2,0), radius 2.2, -50 to 50 degrees; sauce well = circle at (7.5,0), radius
1.375, turned into a spiral by Other > Clean Circle (distance 0.2); tool path of the outline = Other > Offset > Chain,
0.125 outside. 43 entities in all, by the status bar.
