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
