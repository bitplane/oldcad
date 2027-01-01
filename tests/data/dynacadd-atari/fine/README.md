# DynaCADD 2.04.06 (Atari ST, Ditek International, 1988-1992): one of each

Drawn in the program by typed commands and typed positions. Running under Hatari, mono ST, EmuTOS. Coordinates are as typed, in **cm** on an A4 sheet (29.7 x 21), scale 1:1, unless a row says otherwise. Native files store **inches**.

## Files
For each NAME:
- `NAME.PRT`: the part, 3D objects (37 bytes when there are none).
- `NAME/SHEET.DPT`: the 2D objects. `NAME/SHEET.DWG`: sheet settings, layers (not AutoCAD).
- `NAME.DEF` (DEF 3.0, text), `NAME.DXF` (2D DXF; 3D DXF for the four 3D drawings), `NAME.3D2` (3D drawings only): the program's own exports of the same drawing.
- `TAG.FIG`: the figure (library) file that FIGONE and FIGTWO insert.
- `pictures/NAME.png`: the program's screen after it was quit, started again and the part loaded from disk (drawing area only, black and white). Where a picture shows the whole sheet, small text (a dimension figure) is drawn as a little box.

Reader: read_dynacadd_atari.py; layout: format.md.

| Name | What's in it | Pair of: what differs | Picture | Reopened |
| --- | --- | --- | --- | --- |
| `EMPTY` | No objects. | - | png | yes |
| `POINT` | One point (5,7). | EMPTY | png | yes |
| `LINE` | One line (2,3)-(12,3), colour 1, style 0, weight 0, layer 0. The base of the attribute and edit pairs. | EMPTY | png | yes |
| `NEG` | One line (-5,-3)-(-1,-1). | LINE: negative numbers | png | yes |
| `BIG` | One line (0,0)-(100000,50000). | LINE: very large numbers | png | yes |
| `SMALL` | One line (2,2)-(2.0001,2.00005). | LINE: very small length | png | yes |
| `DECIMAL` | One line (2.5,3.125)-(12.3456,7.891). | LINE: not whole | png | yes |
| `CHAIN` | Open chain of 3 lines (2,2) (8,2) (8,6) (12,6). The program has no polyline object: a chain is separate lines. | LINE | png | yes |
| `TRI` | Closed chain of 3 lines (2,2) (8,2) (5,6). | CHAIN: closed | png | yes |
| `BOX` | Rectangle (2,4)-(8,8) by INSERT BOX: 4 lines, no group. | TRI | png | yes |
| `POLY6` | Hexagon, centre (10,10), through (13,10): 6 lines in group 1. | BOX: grouped | png | yes |
| `POLY5` | Pentagon, same centre and point: 5 lines in group 1. | POLY6: number of sides | png | yes |
| `CIRCLE` | Circle, centre (10,10), radius 3. | EMPTY | png | yes |
| `ARC90` | Arc, centre (10,10), from (13,10) to (10,13): 0 to 90 degrees. | CIRCLE | png | yes |
| `ARC270` | Arc from (10,13) to (13,10): 90 to 360 degrees. | ARC90: other way round | png | yes |
| `ARC0` | Arc from (12.1213,7.8787) to (12.1213,12.1213): -45 to 45 degrees, across 0. | ARC90 | png | yes |
| `ELLIPSE` | Ellipse, centre (10,10), radii 5 and 2. | CIRCLE | png | yes |
| `ELLROT` | Ellipse turned 45 degrees: major point (13,13), minor point (9,11). | ELLIPSE: rotation | png | yes |
| `ELLARC` | Elliptical arc, radii 5 and 2, 0 to 90 degrees. | ELLIPSE | png | yes |
| `BEZIER` | Bezier, control points (2,10) (5,15) (9,15) (12,10). | - | png | yes |
| `BSPLINE` | B-spline, control points (2,10) (5,15) (9,15) (12,10) (15,6) (18,10). | BEZIER | png | yes |
| `SOLID3` | Filled triangle (2,2) (8,2) (5,6). | TRI: filled | png | yes |
| `SOLID4` | Filled 4-corner solid (2,2) (8,2) (2,6) (8,6). | SOLID3 | png | yes |
| `LINEC3` | LINE in colour 3 (TRANSFORM MODIFY CHAPEN). | LINE: colour | png | yes |
| `LINES2` | LINE with another line style (second style of the pen box, stored 1). | LINE: style | png | yes |
| `LINEW3` | LINE with weight 3 (stored 2). | LINE: weight | png | yes |
| `LINEL5` | LINE moved to layer 5 (TRANSFORM MODIFY CHALAYER). | LINE: layer | png | yes |
| `LAYNAME` | LINE, with layer 0 named WALLS. | LINE: layer name (in SHEET.DWG) | png | yes |
| `LAYLOCK` | LINE, with layer 0 locked. | LINE: lock (in SHEET.DWG) | png | yes |
| `LAYOFF` | LINE on layer 0 and a line (2,6)-(12,6) on layer 5; layer 5 switched off, so the picture shows one line. | LINEL5: layer off | png | yes |
| `LINEMV` | LINE moved by 0,4 (TRANMOVE): (2,7)-(12,7). | LINE: moved | png | yes |
| `LINECP` | LINE and its copy 4 higher (TRANCOPY). | LINEMV: original kept | png | yes |
| `LINEDEL` | LINE, then deleted. The file is empty: nothing of the line stays. | LINE: deleted | png | yes |
| `LINEROT` | LINE turned 90 degrees about (2,3): (2,3)-(2,13). | LINE: rotated | png | yes |
| `LINEMIRR` | Line (2,3)-(12,6) mirrored about x=14: (26,3)-(16,6), original removed. | LINE: mirrored | png | yes |
| `CIRCSCAL` | CIRCLE scaled by 2 about its centre: radius 6. | CIRCLE: scaled | png | yes |
| `GROUP2` | Lines (2,3)-(12,3) and (2,6)-(12,6) made a group (CREATE GROUP). | LINE: group number | png | yes |
| `FILLET` | Lines (2,3)-(12,3) and (2,3)-(2,12), fillet radius 2. The program trimmed the upright line to start at (2,5), left the other, and said "Trim not performed". | - | png | yes |
| `TEXT` | Text ABC at (4,10), font LEROY_R, default size (0.254 cm wide, 0.3175 cm high). | - | png | yes |
| `TEXTBIG` | The same after typing height 10 and width 7: stored 1 cm high, 0.7 cm wide. | TEXT: size | png | yes |
| `TEXTROT` | TEXT at 30 degrees. | TEXT: angle | png | yes |
| `TEXTSLA` | TEXT with slant 20 degrees. | TEXT: slant | png | yes |
| `TEXTCEN` | TEXT centred on (4,10). | TEXT: justification | png | yes |
| `TEXTRT` | TEXT right justified on (4,10). | TEXT: justification | png | yes |
| `TEXTFONT` | TEXTBIG in the font OLD_ENGL. | TEXTBIG: font | png | yes |
| `TEXTML` | Three lines typed in one go: ONE, TWO, three 3. Stored as three text objects. | TEXT | png | yes |
| `TEXTLONG` | One long line: the quick brown fox ... THE QUICK BROWN FOX JUMPS. | TEXT | png | yes |
| `TEXTSYM` | Text typed as %%c10 %%d %%p %%065 100%. | TEXT: symbol codes | png | yes |
| `TEXTEMPT` | Text command with nothing typed. No object is stored: the file is as EMPTY. | TEXT: empty | png | yes |
| `DIMH` | Horizontal dimension (4,5)-(20,5), line at y 3: 16.000. | - | png | yes |
| `DIMV` | Vertical dimension (4,5)-(4,15), line at x 2: 10.000. | DIMH | png | yes |
| `DIMALIGN` | Aligned dimension (4,5)-(12,11) placed at (6,10): 10.000. | DIMH | png | yes |
| `DIMCIRC` | DIMH with circle terminators. | DIMH: terminator | png | yes |
| `DIMSLASH` | DIMH with slash terminators. | DIMH: terminator | png | yes |
| `DIMCHAIN` | Chain dimension (4,5) (10,5) (20,5), line at y 3. | DIMH | png | yes |
| `DIMBASE` | Baseline dimension (4,8) (10,8) (20,8), first line at y 6. | DIMCHAIN | png | yes |
| `DIMRAD` | Circle (10,10) r 3 with a radius dimension, placed at (17,13). | CIRCLE | png | yes |
| `DIMDIA` | The same with a diameter dimension. | DIMRAD | png | yes |
| `DIMCLINE` | CIRCLE with centre lines (DIMCLINE). | CIRCLE | png | yes |
| `DIMANG` | Lines (4,4)-(14,4) and (4,4)-(12,10) with an angle dimension at (12,6). | - | png | yes |
| `DIMLEAD` | Leader: arrow (6,6), bend (10,10), end (14,10), with its text. | - | png | yes |
| `SECTBOX` | Box (4,4)-(12,10) with section lines, default angle and spacing. | BOX | png | yes |
| `SECTHOLE` | The same with a circle (8,7) r 2 in it: the section leaves the hole. | SECTBOX: hole | png | yes |
| `SECTANG` | SECTBOX with SECTANGLE 45 and SECTDIST 1. | SECTBOX: angle and spacing | png | yes |
| `HATCH1` | Box (4,4)-(12,10) with INSERT HATCH, the first pattern (a round emblem). | SECTBOX | png | yes |
| `HATCH2` | The same with the next pattern in Set-Up > Hatch Pattern (slanting lines). | HATCH1: pattern | png | yes |
| `FIGONE` | Figure TAG.FIG (triangle (0,0) (2,0) (0,3) from its reference point) inserted at (10,10): 3 lines in group 1. No figure record, no name. | - | png | yes |
| `FIGTWO` | TAG.FIG inserted at (10,10) and (18,10): groups 1 and 2. | FIGONE: twice | png | yes |
| `UNITSIN` | Drawing units inches: line (2,3)-(10,3) inches. | LINE: units | png | yes |
| `UNITSMM` | Drawing units mm: line (20,30)-(120,30) mm. | LINE: units | png | yes |
| `ARRAY280` | 280 circles r 0.4 from (2,2), 20 across and 14 up, 1.4 apart (TRANSFORM ARRAY). | CIRCLE: many | png | yes |
| `LINE3D` | 3D lines (0,0,0) (5,0,0) (5,5,0) (5,5,5), with an isometric view on the sheet. | - | png | yes |
| `FACE3D` | 3D face (0,0,0) (6,0,0) (0,6,4). | LINE3D | png | yes |
| `CIRCLE3D` | 3D circle, centre (0,0,2), radius 4. | CIRCLE: in 3D | png | yes |
| `EXTRUDE` | 3D lines (0,0,0) (5,0,0) (5,4,0) projected 3 up into faces (PROJFACES). | LINE3D | png | yes |

## Things a reader should know
- There is no polyline, block or hatch object: boxes, polygons, sections, hatches, dimensions, leaders and inserted figures are plain lines, arcs, solids and text, tied by a group number.
- A deleted object and an empty text leave nothing in the file.
- SOLID4: its corners were typed in "Z" order, so the four-cornered solid is drawn crossed (a bow tie). The file keeps the typed order.
- LINEC3 looks like LINE on this monochrome screen; so do LINEL5, LAYNAME, LAYLOCK, LAYOFF (the second line is switched off) and UNITSMM. The difference is in the file.
- EMPTY, LINEDEL and TEXTEMPT are blank on purpose.
- LAYLOCK: whether the lock is kept in the saved files was not established.
- Text sizes typed into the number box came out in mm on a cm sheet (10 gave 1 cm).
- The 2D DXF export is not always the same as the drawing: exported in a session in which things had been deleted or replaced, LINEDEL, LINECP and LINEMV came out with the old lines too (up to 4 LINEs, some with line type HIDDEN). Exports made after a fresh start agree with the native files, and those are the ones here. ARRAY280.DXF takes about three minutes to write; the file is empty until then.
- Pictures of the text drawings, DIMH, DIMRAD, DIMANG and DIMLEAD are zoomed in (DZWINDOW) so that the subject can be seen; the others show the whole sheet. TEXTLONG shows the start of the line. NEG is blank: the line is left of and below the sheet, where this screen does not show it.

## Not here, and why
- Dimension options other than the terminator (text above, precision, tolerance, architectural, arrows outside): not made.
- Linked figures with rotation, scale or mirroring: the inserted figure is copied geometry, so these are the same as rotated or mirrored objects.
- 3D surfaces beyond a face and a projection (revolve and sweep): `../revolve` has a revolve; sweep never worked here.
- Text with accents (the keyboard driving used here could not type them), text styles vertical/oriented.
- Imports (DXF, DEF, 3D2 in), plot (GEM) and PostScript output: see `../dxf-import`, `../plot-gem`, `../postscript`.
- Whether the Amiga version opens these files was not tried.
