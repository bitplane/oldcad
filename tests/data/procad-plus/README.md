# ProCAD+ 1.08 evaluation: import test files

The evaluation copy writes no files, so there are no drawings in its own format (C33). These are **our own input files** (made by `../notes/tools/mkimport.py`) and pictures of them loaded. Millimetres, scale factor 1, default A4 landscape.

| File | Contents | In ProCAD+ (picture) |
|---|---|---|
| `ourR12,dea` | DXF AC1009: LINE (30,30)-(130,30); CIRCLE r30 at (80,100); ARC r40 at (180,100), 0-90 deg; TEXT "TEXT ABC 123" height 10 at (40,160). Layers BASE, CURVES, NOTES named in the entities, no TABLES section | All four appear (`ourR12-in-procad.png`). Everything is on "0 Layer 0"; the text class shows "0 TEXT" |
| `ourNew,dea` | DXF AC1015: LINE; LWPOLYLINE, closed, 4 corners (30,60)-(60,80); ELLIPSE centre (120,120), semi-axes 40 and 20; SPLINE, 4 control points; MTEXT "MTEXT ABC". No TABLES or handles | LINE, ELLIPSE, MTEXT appear. **The LWPOLYLINE is left open** (3 sides). **The SPLINE is missing.** No message (`ourNew-in-procad.png`) |
| `ourDraw,aff` | Acorn Draw file: line, circle of 4 Beziers, red quarter arc, green-filled triangle, system-font text "TEXT ABC 123" | All five appear, with the red and the green; the text is in ProCAD+'s own plain font (`ourDraw-in-procad.png`) |

The pictures were taken in the run that loaded each file (nothing can be saved, so there is no reopening after a restart).

## The drawing from the film

`diamond-in-procad.png`: a youth ball diamond drawn in the program for the film. There is no file of it and no reopening: the evaluation copy refuses to save. 1 mm on the A4 sheet is 1 ft. Two foul lines of 180 from (148.5,16) at 45 and 135 degrees; a fence arc of radius 180; a 60 x 60 square on its corner; an infield dirt arc of radius 60 about (148.5,62); solid fills in pen 18 (dirt, with the square as a hole) and pen 16 (grass); circles of radius 9 (mound) and 13 (home); four 5 x 5 bases; two 4 x 8 batter's boxes; nine posts of radius 2; dimensions 60, 85, 46 and 180; the texts "NORTH LOT BALL FIELD" (6 wide, 8 high) and "SIZES IN FEET" (5 x 6).
