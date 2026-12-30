# AllyCAD 3.60 (Freeware) test drawings

Made 29 December 2026 in AllyCAD 3.60 (Build 3, 4 Jan 2008), by Knowledge Base Software, under Wine 11. Drawings are ours; names like "ABC 123" are neutral. No user names or paths found in them (they carry the creation date).

Drawing settings, all files: paper A0 841x1189 mm landscape, units metres, scale 1:1000, **Surveyor coordinates, southern hemisphere** (the program's default): first coordinate grows to the LEFT, second grows DOWN. Coordinates below are the program's [y,x] as typed.

T01-T19 were drawn by `make_tests.mac` (written by `new/notes/tools/mkmac.py`), T20 by a second macro, T21-T22 by mouse. `NAME.MAC` is the program's own Export Macro listing of each drawing (the ground truth). `NAME.png` is the DRG reopened in a new session (T01-T22: Zoom All; T23-T32: a zoom window round the middle; T33-T39 and T18_GEOM_loaded: paper view after Load Geom).

| File | Contents | Seen on reopening |
|---|---|---|
| T01_LINE | one line [10,20]-[60,45], layer "0", pen 1, line type 1, width 0 | line |
| T02_LINE_PEN3 | T01 with pen 3 | yellow line |
| T03_LINE_TYPE3 | T01 with line type 3 | dashed/dotted, faint in the picture |
| T04_LINE_WIDTH | T01 with WIDTH 7 (tenths of mm) | thick line |
| T05_LINE_LAYER | T01 on layer "WALLS" | line |
| T06_CIRCLE | circle centre [20,10], rim point [35,10] (r 15) | circle |
| T07_ARC | 3-point arc [10,0] [0,10] [-10,0] | half circle |
| T08_RECT | rectangle [-30,-10]-[20,25], stored as a group of 4 lines | rectangle |
| T09_POINT | point [12,34], stored as a zero-length line | nothing visible at Zoom All |
| T10_ELLIPSE | centre [0,0], major 40, aspect 0.5, angle 30 | ellipse |
| T11_PLINE | polyline [0,0] [30,0] [30,20] [50,20] | polyline |
| T12_SPLINE | SPLINE through [0,0] [10,20] [30,-10] [50,10]; listed as two arcs | two large arcs, partly off screen |
| T13_TEXT | text "ABC 123" at [10,20], Times New Roman, default 10 pt | text |
| T14_TEXT_TWO | T13 with "ABC 124" | text |
| T15_SOLID | **outline only**: macro STARTSOLID route gave no fill (rectangle [0,0]-[30,20] stored twice) | outline |
| T16_HATCH | **outline only**: macro STARTHATCHEX route gave no hatch | outline |
| T17_SYMBOL | symbol/object "BOX": square 10x10 plus diagonal, hook [0,0] | as said |
| T18_GEOM (`.DRG` + `.GEO`) | one geometry (construction) line through [0,0] and [40,30] and one geometry circle, centre [0,0], point [20,0]. **Geometry is kept in the `.GEO` file, not in the DRG**: opening the DRG shows only the paper (`T18_GEOM.png`); File > Load > Load Geom on `T18_GEOM.GEO` brings both back (`T18_GEOM_loaded.png`: the GEO loaded into an empty drawing with the typed LOADGEOM command) | DRG alone: empty; with GEO: line and circle |
| T19_HDIM | line [0,0]-[50,0] with horizontal dimension, text at [25,15], reads "50 m" | line and dimension |
| T20_ALL | line, circle, arc, rect, point, ellipse, polyline, dashed pen-3 line on layer "WALLS", text, dimension | all |
| T21_hatch_ansi31 (T21_HATCH_ANSI31.*) | rectangle filled with hatch ansi31, red, drawn with the mouse | hatched |
| T22_solid_fill (T22_SOLID_FILL.*) | the same rectangle with solid black fill, drawn with the mouse | solid |
| T23_VDIM | line [0,0]-[0,50] with vertical dimension at [25,25], "50 m" (listed as SDIM 180°) | yes |
| T24_SDIM | line [0,0]-[40,30] with slope dimension, "50 m" (SDIM 53°) | yes |
| T25_ADIM | lines from [0,0] to [40,0] and to [0,40] with angular dimension "90°" | yes |
| T26_RDIM | circle centre [0,0] r 20 with radial dimension (listed as `rdimfull`, text "Ø 40 m") | yes, small |
| T27_ODIM | two ordinate dimensions from base [0,0] to [10,0] and [30,0], "10 m", "30 m"; no other objects | texts and leaders |
| T28_SURVEYDM | survey dimension [0,0]-[40,30]; stored as two plain texts, "53.13°" and "50 m", Arial; no line | texts |
| T29_CHAIN | chained horizontal dimension [0,0]-[20,0]-[50,0], "20 m", "30 m" | yes |
| T30_ARROW | arrow from [0,0] to [30,20], default size (ARRSIZE 30 15 5) | yes |
| T31_BALLOON | balloon "A1" at [20,20] (text and a circle; default has no arrow) | yes |
| T32_BUBBLE | text "ABC 123" at [0,0] with a bubble round it (a flag on the text) | yes |
| T33_GCROSS (`.DRG` + `.GEO`) | geometry crosses at [0,0] and [20,10] | with Load Geom |
| T34_GSLOPE (+`.GEO`) | geometry line through [0,0] at 30° | with Load Geom |
| T35_GLINEPP (+`.GEO`) | geometry line through [0,0] and [40,30] | with Load Geom |
| T36_GPARALLEL (+`.GEO`) | geometry line through [0,0]-[40,0] and a parallel one 10 away, on the [20,0] side | with Load Geom |
| T37_GCIRCLE (+`.GEO`) | geometry circle centre [0,0] r 20 | with Load Geom |
| T38_GCIRDIA (+`.GEO`) | two concentric geometry circles, diameters 20 and 40 | with Load Geom |
| T39_MAKEGEOM (+`.GEO`) | a solid line [0,0]-[40,30] and the geometry line made from it | with Load Geom |
| T41_SYMBOL_CHAIR | the program's own symbol "CHAIR" (wheelchair) from `Symbols/GENERAL1.DRG`, placed twice by mouse, once at ScaleXY 10,1 and once at 1,1; stored as two groups "CHAIR" under parent "GENERAL1" | yes (Zoom All) |

`.MAC` listings exist for T23-T32 and T41. The listing does not include geometry.

## Exports of T20_ALL
| File | How | Reopened |
|---|---|---|
| T20_ALL.DWG | Save As, AutoCAD DWG, version 12 (AC1009) | yes, `T20_ALL_DWG.png` |
| T20_2000.DWG | version 2000-2002 (AC1015) | yes, `T20_2000_DWG.png` |
| T20_ALL.DXF | AutoCAD DXF, version 12 | yes, `T20_ALL_DXF.png` |
| T20_ALL.CEX | Caddie CEX (text) | yes, `T20_ALL_CEX.png`; **the ellipse became a circle** (record `039 40 -30 10`) |

DWG/DXF were written with "Survey Coordinates: Do nothing" and reopened through the import wizard with its defaults (Cartesian, mm), so the picture is turned 180 degrees from the DRG one, and the dashed WALLS line looks continuous.

## DXF in, DXF and DWG out (T42, T43)

| File | What is in it | Reopened |
|---|---|---|
| T42_IMPORT.DXF | our hand-written R12 DXF, not saved by AllyCAD: header, tables, layers `0`, `SHAPES` (ACI 1), `NOTES` (ACI 3); LINE (0,0)-(150,0), CIRCLE (40,50) r 25, ARC (110,50) r 30 0-135 degrees, TEXT "OLDCAD DXF IN" at (10,85) height 10 | yes, `T42_IMPORT.png` |
| T42_IMPORT.DRG | T42_IMPORT.DXF opened with File > Open (wizard defaults: A0, scale 1, mm, centred, Cartesian, fonts and pens unchanged) and saved | as the DXF picture |
| T43_EXPORT.DXF | that drawing, Save As, AutoCAD DXF, version 12. Coordinates are the T42 ones less (75,50), the effect of Centre Drawing on Paper; not rotated; layers kept | yes, `T43_EXPORT_DXF.png` |
| T43_EXPORT.DWG | the same, AutoCAD DWG, version 2000-2002 | yes, `T43_EXPORT_DWG.png` |

For a Cartesian drawing the "Survey Coordinates" choices in the export wizard are greyed out.

## BUSLOOP (the drawing made in the film, 30 December 2026)

Unlike the files above: paper A3 landscape, scale 1:200, **Cartesian** coordinates, metres, 0.5 m grid. A school bus loop: road 7 m, loop radii 16 and 10 m about (0,-6), corner fillets 8 and 3 m, school rectangle (-14,13)-(14,22), island with grass hatch, bus 11 x 2.5 m as solid fill, repeated at -50 and -100 degrees round (0,-6), two construction circles, a horizontal (6 m) and a vertical (7 m) dimension, text SCHOOL.

| File | Contents |
|---|---|
| BUSLOOP.DRG + BUSLOOP.GEO | as saved in the film (the construction circles are in the GEO) |
| BUSLOOP.DWG (2000-2002), BUSLOOP.DXF, BUSLOOP.CEX | written from the reopened drawing with WRITEANYFILE; these three were not opened again |
| BUSLOOP.png | the DRG reopened in a fresh session, after a redraw (S): hatch and solid fill are not drawn on opening |

No Export Macro (.MAC) listing was made of this one.
