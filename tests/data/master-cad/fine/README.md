# Finer test drawings for Master CAD 1.00 (Atari ST, 1987)

Master CAD 1.00 was made by Jaime Jerez, Hernan Pisani and Luis F. Alvarez (INDI C.A.) and published by Michtron.
We drew these in the program itself (Hatari 2.6.1, EmuTOS 1.3, ST mono): one kind of thing per file, and pairs that
differ in one thing. The bigger first set is in the folder above (`../`).

- `NAME.OBJ` is the drawing (File > Save as). `NAME.PRF` is the program's own 2-D print file of the same drawing
  (File > Save Screen > MasterCAD print file, page frame placed at the screen centre), a second opinion on the numbers.
  `NAME.PI3` is File > Save Screen > DEGAS FORMAT.
- Units are metres (the default), coordinates are (x,y) in Plan view and z is height. Stored precision is 1/2000 m.
  Unless said otherwise: zoom 1:100, limit planes z 0 and z 3, CUT on, so a line in Plan is a wall.
- Points were typed (Control-click) or clicked on the 1 m grid with snap on.
- Pictures: `pictures/NAME.png` is the file opened again with File > Open in Plan view, after a restart of the program
  (one restart for a run of many files, the drawing cleared in between). `-front` is the same seen with View > Front
  (or Back, Left, Right for the drawings made there). To check that the right file was open, it was saved again from
  the opened state and compared element by element with the original ("Opened again"). `-shaded` is 3-D > Open,
  VIEWMODE > Filled Planes: it shows the textures. In it TEXM, TEX2 and RECT (no texture) look the same.
- RECT, RECTZ50, LINECM, ORIGIN, EXPORT/LINEDEL1 and the like give the same picture or bytes as their pair on
  purpose: that is the finding. The same goes for RECT, RECTHI and RECTLO, whose lid or floor lies under the walls'
  lines, and for the TEX plan pictures.
- Reader: `../../notes/tools/readobj.py`; format: `../../notes/format.md`.


## Lines (grid 1, snap on; a line is a wall from z 0 to z 3)

| File | Contents | Pair / what differs | Picture | Opened again |
|---|---|---|---|---|
| EMPTY.OBJ | nothing: File > New, Save as. The 8-byte file (0 points, 0 elements) | base of everything | EMPTY | yes |
| LINE.OBJ, .PRF | one line (0,0)-(4,0) | base line | LINE | yes |
| LINEMOVE.OBJ | LINE moved by Select All, Process > Move from (0,0) to (0,2): y 2 | LINE: moved | LINEMOVE | yes |
| LINEROT.OBJ | LINE turned by Process > Rotate, 45 degrees clockwise about (0,0): ends (0,0) and (2.8285,-2.8285) | LINE: rotated | LINEROT | yes |
| LINENEG.OBJ, .PRF | line (-4,-3)-(-1,-2), typed with Control-click | LINE: negative coordinates | LINENEG | yes |
| LINEFRAC.OBJ, .PRF | line (1.2345,-0.0005) then DX 2.5005 DY 3.3333, typed: stored as (3.735,3.333) at the far end, to 1/2000 | LINE: fractions | LINEFRAC | yes |
| LINEBIG.OBJ | line (0,0)-(1500,-1000), typed; the far end is off the screen, and the screen draws it wrongly, as two strokes (the file has one) | LINE: large coordinates | LINEBIG | yes |
| LINE2.OBJ | two lines, (0,0)-(4,0) and (0,2)-(4,2): objects 0 and 1 | base of the two deletions | LINE2 | yes |
| LINEDEL1.OBJ | LINE2 with the FIRST line deleted: one element, still numbered object 1 | LINE2: first line deleted | LINEDEL1 | yes |
| EXPORT.OBJ | LINE2 with the second line selected, Process > Export > EXPORT TO DISK: only the selection, object number kept | LINE2: exported selection (same bytes as LINEDEL1) | EXPORT | yes |
| ORIGIN.OBJ | Control > Origin set at (2,2), then the same line as LINE: stored coordinates do not change | LINE: same bytes, origin is not stored | ORIGIN | yes |
| LINEIN.OBJ | Units INCHES, a line from the same two screen points: stored as 0..3.988 (metres), shown as 13'1" | LINE: units | LINEIN | yes |
| LINECM.OBJ | Units cm., the same two screen points: same bytes as LINE | LINE: units are not stored | LINECM | yes |

## Shapes (all walls z 0..3, kind 0)

| File | Contents | Pair / what differs | Picture | Opened again |
|---|---|---|---|---|
| PLINE.OBJ, .PRF | polyline (0,0) (4,0) (4,3), open: 2 walls | PGON: open | PLINE | yes |
| PGON.OBJ, .PRF | Polygon (0,0) (4,0) (4,3), closed by the right button: 3 walls | PLINE: closed | PGON | yes |
| PGONVFL.OBJ | PGON flipped by Process > V-Flip about y=0 | PGON: mirrored | PGONVFL | yes |
| PGONPROP.OBJ | PGON after Process > Proportion about (0,0), from (2,2) to (4,2): twice as wide, same height | PGON: scaled unevenly | PGONPROP | yes |
| RECT.OBJ, .PRF, .PI3 | Rectangle (0,0)-(4,3): 4 walls | base rectangle | RECT shaded | yes |
| RECTZ50.OBJ, .PRF | RECT's size drawn with the screen at Zm: 50; same bytes as RECT. The print file is at 1:50, with a page half as big | RECT: zoom is not stored | RECTZ50 | yes |
| CIRCLE.OBJ, .PRF, .PI3 | Regular Polygon, centre (0,0) radius 3, step 18: 18 walls | base circle | CIRCLE | yes |
| CIRCTRI.OBJ | the same with Spin Step dialog TRIANGLE: 3 walls | CIRCLE: step | CIRCTRI | yes |
| CIRCHEX.OBJ | the same with HEXAGON: 6 walls | CIRCLE: step | CIRCHEX | yes |
| OVAL.OBJ, .PRF | Regular Polygon, centre (0,0), DX 4 DY 2: 18 walls, x radius 4, y radius 2 | CIRCLE: unequal radii | OVAL | yes |
| ARCCW.OBJ, .PRF | Clockwise Arc: first point (0,3), centre (0,0), 90 degrees: 5 walls | ARCCCW: direction | ARCCW | yes |
| ARCCCW.OBJ, .PRF | Counterclockwise Arc: the same points, 90 degrees | ARCCW: direction | ARCCCW | yes |
| MANY.OBJ | a 1 x 1 square at (-15,7), Copy n 14 to the right by 2, then all Copy n 7 down by 2: 120 squares, 480 walls | many elements and object numbers | MANY | yes |

## Limit planes (RECT with other modes and heights)

| File | Contents | Pair / what differs | Picture | Opened again |
|---|---|---|---|---|
| RECTHI.OBJ | CUT and HI-CONTAIN on: 4 walls and a 5-point lid (kind 1) at z 3 | RECT: HI-CONTAIN; RECTLO. The pictures cannot show the lid | RECTHI front | yes |
| RECTLO.OBJ | CUT and LOW-CONTAIN: 4 walls and a 5-point floor (kind 1) at z 0 | RECTHI: plane of the lid | RECTLO front | yes |
| CIRCHI.OBJ | CIRCLE with HI-CONTAIN: 18 walls and a 19-point lid | CIRCLE: HI-CONTAIN | CIRCHI | yes |
| Z5TO9.OBJ | RECT between planes at z 5 and z 9 (Planes > Normal) | RECT: height | Z5TO9 front | yes |
| ZNEG.OBJ | RECT between planes at z -1 and z 2 | RECT: below zero | ZNEG front | yes |

## Drawn in the other views (planes FR 0 BK 0, so no depth: 2-point elements)

| File | Contents | Pair / what differs | Picture | Opened again |
|---|---|---|---|---|
| VFRONT.OBJ, .PRF | View > Front, a rectangle 4 x 2: x 0..4, z 9..11, y 0 | VBACK, VLEFT, VRIGHT: the view | VFRONT front | yes |
| VBACK.OBJ | the same in View > Back: x -4..0 | VFRONT | VBACK front | yes |
| VLEFT.OBJ | the same in View > Left: y -4..0, x 0 | VFRONT | VLEFT front | yes |
| VRIGHT.OBJ | the same in View > Right: y 0..4 | VFRONT | VRIGHT front | yes |

## Spun solids (kind 1; Mode > Spin, centre (0,0), step 18, profile drawn in Front view)

| File | Contents | Pair / what differs | Picture | Opened again |
|---|---|---|---|---|
| SPINCONE.OBJ | 360 spin of a line from (x 3, z 7) to (x 0, z 11): cone, 18 faces whose apex points are doubled | first solid | SPINCONE front | yes |
| SPHERE.OBJ | 360 spin of a half circle, radius 3, centre z 7: 180 faces | SPINCONE | SPHERE front | yes |
| SPINCW.OBJ | Clockwise SPIN, 90 degrees from the +X direction, rectangle x 4..6 z 9..11: 20 faces | ../SPINCCW.OBJ: direction | SPINCW front | yes |

## Text (strokes, each extruded like a line; top of the capitals is the clicked height + 0.318 at zoom 100)

| File | Contents | Pair / what differs | Picture | Opened again |
|---|---|---|---|---|
| TEXTA.OBJ, .PRF | text `A` at (0,0): 6 walls | base text | TEXTA | yes |
| TEXTAA.OBJ | text `AAA` (the text box still held `A` when `AA` was typed): 18 walls | TEXTA: longer | TEXTAA | yes |
| TEXTZ50.OBJ | text `A` placed with the screen at Zm: 50: half the size of TEXTA | TEXTA: size follows zoom | TEXTZ50 | yes |
| TEXTROT.OBJ | text `AB`, then Select All, Rotate 90 clockwise about (0,0) | turned text | TEXTROT | yes |
| TEXTLOW.OBJ, .PRF | text `abc xyz` (lower case, a descender goes below the line) | lower case | TEXTLOW | yes |
| TEXTDIG.OBJ | text `0123456789` | digits | TEXTDIG | yes |
| TEXTLONG.OBJ | text `ABCDEFGHIJKLMNOPQRSTUVWXYZ012345678`, 35 characters (the box holds no more), from (-8,0) | all capitals, full box | TEXTLONG | yes |
| TEXTPUNC.OBJ | text `.,;:!?+*=()` | punctuation | TEXTPUNC | yes |

## Dimensions (kind 1: flat lines and arrow heads, not extruded, object 0 lines and object 1 figures)

| File | Contents | Pair / what differs | Picture | Opened again |
|---|---|---|---|---|
| DIM1.OBJ, .PRF | Dim type 1 from (0,0) to (4,0), default place above | DIM2, DIM3: type | DIM1 | yes |
| DIM2.OBJ, .PRF, .PI3 | type 2 (default), 0,0 to 4,0 | base dimension | DIM2 | yes |
| DIM3.OBJ, .PRF | type 3 | DIM2: type | DIM3 | yes |
| DIMVERT.OBJ, .PRF | type 2, (0,0) to (0,4): vertical | DIM2: direction | DIMVERT | yes |
| DIMSLANT.OBJ, .PRF | type 2, (0,0) to (4,3): aligned, reads 5.00 | DIM2: angle | DIMSLANT | yes |
| DIMCHAIN.OBJ, .PRF | type 2 through (0,0), (3,0), (7,0): two dimensions `3.00` and `4.00` | chain | DIMCHAIN | yes |
| DIMIN.OBJ | type 2, 0..4 with Units INCHES: the figure reads 13'1" | DIM2: units change the lettering | DIMIN | yes |
| DIMMM.OBJ | type 2, 0..4 with Units mm.: reads 4000.00 | DIM2: units | DIMMM | yes |

## Texture (Process > Texture on a selected rectangle (0,0)-(4,3); only the 4th number of each element differs from RECT)

| File | Contents | Pair / what differs | Picture | Opened again |
|---|---|---|---|---|
| TEX1.OBJ | first shade button (white): value -9 | RECT | TEX1 shaded | yes |
| TEX2.OBJ | second shade button: value -2 | TEX1 | TEX2 shaded | yes |
| TEX3.OBJ | third shade button: value -3 | TEX1 | TEX3 shaded | yes |
| TEX4.OBJ | fourth shade button: value -4 | TEX1 | TEX4 shaded | yes |
| TEX5.OBJ | fifth shade button: value -5 | TEX1 | TEX5 shaded | yes |
| TEX6.OBJ | sixth shade button: value -6 | TEX1 | TEX6 shaded | yes |
| TEX7.OBJ | seventh shade button: value -7 | TEX1 | TEX7 shaded | yes |
| TEX8.OBJ | eighth (black) shade button: value -1 | TEX1 | TEX8 shaded | yes |
| TEXM.OBJ | the MASTER SHADE button: value +1 | TEX1 | TEXM shaded | yes |

## Not here, and why

- Layers, colours, line styles, line widths, fonts, text size, text slant and justification, hatching, fill, splines,
  freehand, points, symbols and blocks: the program has none of these (Color is greyed in monochrome).
  The text size follows the zoom (TEXTZ50).
- Colour (medium resolution) was not tried.
- Lights, named views, materials: none in the program. Viewpoint, lens and projection are not saved in `.OBJ`.
- A line drawn with CUT, HI-CONTAIN and LOW-CONTAIN all off makes nothing: the file would be EMPTY.OBJ.
- Append, Import, Group, Copy, Copy Rotate, C Rotate n, H-Flip, Select Points/Elements with Move, the angled planes,
  CounterCW SPIN, the HI-CONTAIN polygon without walls, HPGL plot and FX80 print: see the first set, `../`.
- Side Angled and Plan Angled planes, DW with Copy n, Spin Step typed by hand, POLIGON STEP, Screen Center: not made.
- Accented letters and the hyphen could not be typed through the emulated keyboard (the minus key gave `/`;
  the keypad minus works in number fields).
