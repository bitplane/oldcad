# DynaCADD 2.04.06 (Atari ST, Ditek International) test drawings

All drawn in the program by typed commands. A part is `NAME.PRT` plus a folder `NAME/` with `SHEET.DPT` (2D objects) and `SHEET.DWG` (sheet settings, not AutoCAD). Keep them together. No names or paths of ours are in the files.
Coordinates below are as typed, in the drawing units of that sheet. Native files store inches.

| Folder | Units, sheet | Contents |
| --- | --- | --- |
| `empty` | in, 34 x 22 | No objects. `.DPT` and `.PRT` are 37 bytes each. |
| `marks` | in, 34 x 22 (same part as `empty`, plus objects) | Lines (4,5)-(12,5)-(12,10). Circle centre (18,10), radius 3. DEF, DXF 2D. |
| `prims` | cm, 29.7 x 21 | Points (2,2), (3,2). Box (2,4)-(8,8) as 4 lines. Circle centre (12,6) r 2. Arc centre (18,6), from (20,6) to (18,8), r 2, 0-90 degrees. Ellipse centre (24,6), radii 3 and 2. Hexagon centre (4,13) through (6,13), 6 lines in group 1. Filled triangle (9,11), (12,11), (10,14). Bezier (13,10) (14,13) (16,13) (17,10). B-spline (18,10) (19,13) (21,13) (22,10). Text `HELLO 123`, font LEROY_R, at (2,17), default size (stored 0.1 x 0.125 in). The same text at (9,17) after typing height 1 and width 0.7 (stored 0.1 and 0.07 **cm**). DEF, DXF 2D. |
| `section-outline` | cm | Box (12,12)-(24,18), circle centre (18,15) r 1. |
| `section-hatched` | cm | The same plus a default line section of both (13 lines, group 1). Differs from `section-outline` only by the hatch. |
| `dimensions` | cm | The same plus three dimensions (part is `SECTION`, export names `DIMS`): horizontal (12,12)-(24,12) placed at y 9 (`12.000`); vertical (24,12)-(24,18) at x 27 (`6.000`); aligned (12,18)-(18,15) placed at (13,19.5) (`6.708`). Groups 2, 3, 4, each 2 extension lines, 2 filled arrowheads, 2 dimension lines, 1 text. DEF, DXF 2D. |
| `attr-base` | in, 34 x 22 | One line (5,5)-(20,5), layer 0, colour 1. |
| `attr-layer` | in | The same line moved to layer 5 (`TRANSFORM MODIFY CHALAYER`). DEF. |
| `attr-colour` | in | `attr-layer` with the colour changed to 3 (`TRANSFORM MODIFY CHAPEN`). |
| `threed` | in, 34 x 22 | 3D (part file `.PRT`; the sheet has one view with its origin at 3,3 and no 2D objects): lines (2,2,0)-(6,2,0)-(6,5,3); face (8,2,0) (12,2,0) (10,6,0). DEF 3.0, DXF 3D, 3D2 (CAD-3D 2.0). |
| `edits-before` | cm, 29.7 x 21 | 29 objects laid out for editing: 18 single lines, two 2 x 2 boxes (8 lines), 3 circles (r 0.5 at (12,11), r 1 at (15,4) and (20,4)). |
| `edits` | cm | `edits-before` after: move (2,18)-(5,18) down 1; copy (7,18)-(10,18) down 1; the line (12,18)-(15,18) moved down 1; line (25,8)-(29,8) moved down 1; rotate (18,16)-(21,16) by 90 degrees about (18,16); mirror (24,16)-(26,18) about x=27; trim (18,11)-(21,11) to x=22 (left as (21,11)-(22,11)); corner trim giving (26,11)-(27,11) and (27,12)-(27,11); one fillet arc r 2.54 at (4.54,5.54) (lines not trimmed); circle at (20,4) radius 2; line (23,4)-(26,4) deleted; one new line (12,14)-(16,14) on layer 5. Layer 5 is the active layer. |
| `figure` | cm | `SQ.FIG`: the four sides of the box (2,11)-(4,13), reference point (2,11). |
| `dxf-import` | cm | Part `IMP`: `prims/PRIMS.DXF` imported with DXF In 2D (background Dark) and saved. 2 points, 124 lines, 1 circle, 1 arc, 1 solid, 2 texts. |
| `postscript` | | `IMP.PS`: the `dxf-import` drawing as PostScript from the parallel port (Best Fit, Rotate). No `%!` first line. |
| `edits2` | cm, 29.7 x 21 | Part `X3`, third session. Made by the commands named: circle r 1 at (12,16), Multiple copied to (12,12) and (12,8); the (12,12) copy Scaled x2 to r 2; `ARRAY NX 3 INCX 3` of the top circle: circles at x 12, 15, 18; line (2,18)-(6,18) Stretched from (6,18) to (8,18): now (0,18)-(8,18); line (12,8)-(18,8) divided in 3; line (12,6)-(18,6) with an Offset of 1 at y=5; line (12,3)-(18,3) lengthened 1 with TRIMINC: to x=19; two fillet r 1 tries that kept the wrong sides (arcs at (2.98,2) and (21.02,11), lines cut to stubs); `SQ.FIG` inserted with its reference at (24,6), stored as group 1; circle (12,16) copied to layer 7 (two circles on top of each other). Layer 5 is active and named `5`. |
| `extrusion` | cm | Part `X4` (3D): line chain (1,1,0)-(5,1,0)-(5,4,0) (entered in drawing units), then `PROJECT PROJDEPTH 2 PROJFACES`; two views, Top and Iso. 4 3D lines and 2 faces. The sheet's 2D database is empty: the model is in `X4.PRT`. `X4.DEF` and `X4.3D2` are its exports, both read back into a new part. |
| `revolve` | cm | Part `REVSW` (3D): the `extrusion` model, then one upright line (5,1,0)-(5,4,0) revolved 360 degrees about the Y axis, `REVNCOPY` 8, `REVNMESH` 1: adds 8 lines, 8 faces and 2 3D arcs (record type 0x68), radius 5 about (0,1,0) and (0,4,0). Also two stray lines left from a later try: (5,1,0)-(6,1,4) and about (2.47,0.72,4)-(5.66,0.72,4). Totals: 14 3D lines, 10 faces, 2 arcs. Holds a user work plane `TILT` (made with GCPVIEW from the Iso view). |
| `plot-gem` | | `PLT.GEM`: `OUTPUT PLOTTER`, plotter "GEM Metafile", Disk, Dbase, Best Fit, A, of a new part after reading in `X4.DEF` and `X4.3D2`. |

## Pictures (`pictures/`)
- One picture per folder, each taken after the emulator had been restarted and the part opened again (`dimensions.png` shows the hatched, dimensioned sheet; `attr-colour.png`: a mono screen, colour does not show). `edits.png` does not show the fillet arc.
- Third session: `edits-before`, `edits` and `dxf-import` were opened again after a restart and looked as their pictures (the `edits` fillet arc again did not show). `figure.png`: `SQ.FIG` inserted on a new sheet after a restart, at (2,11). `postscript.png`: `IMP.PS` with `%!PS` added, rendered by Ghostscript on A4 at 60 dpi; same objects as `dxf-import`, turned 90 degrees (Rotate was on).
- `edits2.png` was taken in the same run, before saving (before the layer copy, whose circle lies exactly on the first one). `extrusion.png` is `X4.DEF` read into a new part; `extrusion-native.png` is the native `X4.PRT` and sheet opened after a restart. `revolve.png`: `REVSW` opened after a restart (`TILT` was in the GCP menu). `plot-gem` has no picture.
- DXF 2D, DEF and 3D2 were each read back once (DEF restored both views; 3D2 showed the model from the top).

## ferry-bell (the film's drawing)
Part `BELL`, sheet `SHEET`, inches, 34 x 22, full size. 3D: a half outline through (X,Z) 6,0 / 5.8,0.6 / 4.7,1.8 / 4,3.6 / 3.6,5.6 / 3.2,7.2 / 2.3,8.2 / 1,8.6 / 1,10 / .05,10 (Y = 0), 9 lines, revolved 360 degrees about the Z axis with `REVNCOPY` 16 and faces. Two views: Front (origin at 9,5.5 on the sheet, window 1.5,3 to 17,18) and Iso (origin 25.5,7, window 17.5,2 to 33.5,20). 2D: horizontal dimension (`12.000`), vertical dimension (`10.000`), text `FERRY BELL` at 13,0.8; dimension and title lettering 0.75 x 0.75 in.

| File | Written by | Read back after a restart |
| --- | --- | --- |
| `BELL.PRT`, `BELL/SHEET.DPT`, `BELL/SHEET.DWG` | File > Save Part | yes: `pictures/ferry-bell.png` (wire frame; the hidden-line picture is not saved) |
| `BELL.DEF` | DEF Out 3.0 | yes, into a new part: both views, dimensions, title (`ferry-bell-def.png`, taken while the second view was still being drawn) |
| `BELL2D.DXF` | DXF Out 2D | yes: only the sheet's 2D objects (dimensions and title), no bell (`ferry-bell-dxf2d.png`) |
| `BELL3D.DXF` | DXF Out 3D | yes: the model, no sizes (`ferry-bell-dxf3d.png`) |
| `BELL.3D2` | 3D2 Out | yes: the model seen from the top (`ferry-bell-3d2.png`) |
| `BELL.PS` | OUTPUT POSTSCRPT, Drawing, Best Fit, Rotate, parallel port | rendered by Ghostscript after adding `%!PS` (`ferry-bell-ps.png`). Only the first (Front) view came out, with the dimensions and title |
| `BELL.GEM` | OUTPUT PLOTTER, GEM Metafile, Disk, Dbase, Best Fit, A | not read back (the program has no GEM import) |
