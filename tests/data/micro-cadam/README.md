# Test data: Micro CADAM Cornerstone 1.3C free demonstration (Altium / Micro CADAM Inc.)

Group `CAD`, user `DEMO`. One drawing, `SAVETEST,1`, file `MC010022.XXX`, in inches, default colour and line type:
- line (-2,-1) to (2,-1)
- box of four lines: (-1,0) (1,0) (1,1) (-1,1)
- circle centre (3,1), radius 0.5
Each line end and the circle centre is also a point in the file.

`DEMO00.XXX`, `DEMO11.XXX`: the user's drawing directory, needed to call it. They also list the demonstration's own sample drawings by name.
`savetest-reopened.png`: the drawing called again after a restart (the two arrows are the program's axis block).

## Drawings of 31 Dec 2026
Each was filed, the machine restarted, and called again; the PNG is that screen. Inches, window 1.0, view PV. The dot at (0,0) is on screen in every drawing.

| name | file | picture | contents |
|---|---|---|---|
| PLATE,2 | MC010024.XXX | PLATE-2.png | plate x -3..2, y -1.5..1.5; top right corner radius 0.75; circle (-1.5,0) r 0.5; two centre lines (style CL, weight L) -2.25..-0.75 and y -0.75..0.75; horizontal dimension 5.000; radius dimension .750 R; note "PLATE, 0.125 THICK" (default size 0.16406) |
| TPOINT,1 | MC010021.XXX | TPOINT-1.png | one point at (1,1) |
| TLINE,1 | MC010025.XXX | TLINE-1.png | line (-2,-1) to (2,1), default style and colour |
| TLINE,4 | MC010036.XXX | TLINE-4.png | same line, style DASH (pair with TLINE,1) |
| TLINE,3 | MC010027.XXX | TLINE-3.png | same line, colour 3 red (pair with TLINE,1) |
| TCIRC,1 | MC010028.XXX | TCIRC-1.png | circle centre (0,0) radius 1 |
| TARC,2 | MC010035.XXX | TARC-2.png | arc by three indicated points at about (-1,0), (0,1), (1,0): radius about 1, three quarters of the circle |
| TELL,1 | MC010031.XXX | TELL-1.png | ellipse centre (0,0), major diameter 3, minor 1.5, turned 20 degrees |
| TSPL,1 | MC010032.XXX | TSPL-1.png | spline through four indicated points near (-3,-1), (-2,1), (-1,-0.5), (0,1) |
| TNOTE,1 | MC010033.XXX | TNOTE-1.png | note "ABC 123", size 0.2, angle 0, at about (-2,0) |
| TNOTE,2 | MC010034.XXX | TNOTE-2.png | same note, size 0.4 (pair with TNOTE,1) |

The directory files also list the demo's own samples and some scratch drawings that are not here.
## Added by the second exploring round (31 Dec 2026)
- `MC010039.XXX` TGRP,1 (`TGRP-1.png`, shown after a restart): a triangle drawn in chain mode, (0.5,0.5)-(2,0.5)-(0.5,1.5)-back. No group operation is in it.
- `MC010037.XXX` DXFIN,1 (`DXFIN-1.png`, after a restart): made by the program's DXF import from `dxf/OURS.DXF`.
- `MC010038.XXX` PLATERT,1 (`PLATERT-1.png`, after the same restart): `dxf/PLATE.DXF` imported again. The export's title text (layer 999, 1 inch high) comes back as big lettering across the drawing.
- `MC010024.XXX` PLATE,2 was filed again with plot data (PLOT DATA: scale 1, load point 3.39356,-2.29724, 6.88666 wide, 4.48197 high). Opened since by PLOT and the DXF export, not looked at on screen again.
- `dxf/OURS.DXF`: written by us (R12 style, ENTITIES only): line (-2,-1)-(2,-1), circle 0,0 r 0.5, arc 1,0.5 r 0.75 0..90, text `DXF IN TEST` at -2,1 height 0.2.
- `dxf/{TGRP,PLATE,TLINE,TCIRC,TARC,TELL,TSPL,TNOTE1,TNOTE2,TPOINT}.DXF`: the program's DXF export of those drawings (TNOTE1/2 = TNOTE,1/2). PLATE.DXF was exported before the plot data was added and re-exported after (same geometry). Points are not exported (TPOINT.DXF holds only the title text). TELL comes out as INSERT of a unit-circle block ELLIPSE, TSPL as a POLYLINE.
- `plot/PLATE-2.prn`: what PLOT sent to the printer port with the Epson FX-100 driver (ESC/P graphics); `plot/PLATE-2-plot.png` is our rendering of it (`notes/tools/epson.py`). The note above the plate is outside the rectangle we marked and is not plotted.

## Third round (31 Dec 2026)
Filed, the machine restarted, called again; the PNG is that screen. `DEMO00.XXX`/`DEMO11.XXX` are now the newer directory, which lists these.

| name | file | picture | contents |
|---|---|---|---|
| MIRRE,2 | MC010040.XXX | MIRRE-2.png | PLATE,2 after GP work (hole moved to the origin; whole plate turned 30 degrees about the origin, dimensions with it, note not turned), then REFLECTed about its right edge: original and mirror image, partly outside the window; the note is in the file twice |
| TDIM,1 | MC010041.XXX | TDIM-1.png | outline (-2.5,-1) (1.5,-1) (1.5,0.2) (0.5,1.2) (-2.5,1.2), circle (-1.2,0.1) r 0.6; vertical 2.20 (2 places), aligned 1.414, angle 315°0'0", horizontal base-line-mode 4.000, chain 1.300 + 2.700, diameter 1.200 DIA |
| TMISC,1 | MC010042.XXX | TMISC-1.png | note "0.3,0" (that text; size 0.4) at about (-3,2), note "SECOND" (size 0.16406) at (-3,1.5); detail 1 = circle (0,0) r 0.5 and line (-0.5,0)-(0.5,0), placed as dittos at (1,-1.5) and (1.5,0) |

## Fourth round (31 Dec 2026), folder `round4/`
Made on a fresh disk, so this folder has its own `DEMO00.XXX`/`DEMO11.XXX` and its file numbers are
separate from those above. Filed, machine restarted, called; each PNG is that screen (inches unless said).

| name | file | picture | contents |
|---|---|---|---|
| BASE,1 | MC010021.XXX | BASE-1.png, BASE-1-shown.png | three upright lines at x -2, 0, 1 (y 0..1); base line dimensions 2.000 and 3.000, spacing 0.4, filed **hidden** (BASE-1.png as called; -shown.png after DM /SHO/ YN) |
| PLATE,1 | MC010022.XXX | PLATE-1.png | the guide's first drawing: as PLATE,2 above, without plot data |
| UNIT,1 | MC010023.XXX | UNIT-1.png | units MM; circle (0,0) r 25.4; three diameter dimensions of it: plain 50.800; with secondary inch 2.0; toleranced +0.05/-0.02, label REF, secondary inch 2.00 |
| HATCH,1 | MC010024.XXX | HATCH-1.png | detail: square side 1; dittos at (-1.5,0) hatched 135 and (1.5,0) hatched 45 |
| AUX,1 | MC010025.XXX | AUX-1.png | PV: triangle (-3,0) (-2,0) (-2,1.5); a second view SI (orthographic, line of sight the upright side, placed at (1,0)) holding one projection line through (-2,1.5) |
| ORG,1 | MC010026.XXX | ORG-1.png | a second origin at about (-1,-1) turned 30 degrees; circle r 0.25 at (1,0) from it |

## From the film

| file | content |
|---|---|
| `film-gingerbread/MC010022.XXX` | GINGER,1: a gingerbread man, 4.00 x 4.50 inches, for a cookie cutter. Half keyed point by point, corners of radius 0.22, mirrored about a centre line; one detail (two circles, one red) placed five times; piping on the arms in colour 2; three dimensions |
| `film-gingerbread/GINGER-1.png` | the program's screen after a restart and a call |
| `film-gingerbread/DEMO00.XXX`, `DEMO11.XXX` | the directory files that go with it |
