# Finer test drawings, Key CAD Complete 6.0 (DOS, 1993; Softkey Software Products Inc.)

Our own drawings, made in the program in DOSBox-X by typing the positions. Units feet, sheet 8.5 x 11 in (10 x 7.5 ft), 1 ft = 1 in, origin bottom left.
Every NAME.KCF has NAME.DXF (exported by the program after it loaded the file again) and pictures/NAME.png, the program's screen with the file loaded by a restarted program; the file name is in the box at bottom right.
All 88 drawings opened again. Reader: `../../notes/tools/kcf.py`; its values agree with the typed numbers for every drawing but EVERY, which was checked by eye. The DXF exports agree on every line, path, arc, round circle and text they keep; what DXF loses is in `../../notes/format.md`.


## Lines: style, thickness, colour

| file | contents | pair of: what differs |
|---|---|---|
| LINEBASE | line (1,1)-(4,2), SOLID SLIM, layer 1 |  |
| LINEFAT | thickness FAT | LINEBASE: thickness |
| LINENONE | thickness NONE: the picture is empty, nothing is drawn | LINEBASE: thickness (word FFFF) |
| LINEHIDN | style HIDDEN | LINEBASE: style |
| LINEPHAN | style PHANTOM | LINEBASE: style |
| LINEDOT | style DOT | LINEBASE: style |
| LINEDSDT | style DASHDOT | LINEBASE: style |
| LINECRSS | style CROSS | LINEBASE: style |
| LINEFENC | style FENCE | LINEBASE: style |
| DASHSTD | line (1,1)-(9,2) DASHED, space 0.125 |  |
| DASHWIDE | the same, space 0.5 | DASHSTD: dash space |
| LINERED | colour of layer 1 set to dark red (4) | LINEBASE: layer colour |

## Numbers, units, sheet

| file | contents | pair of: what differs |
|---|---|---|
| EMPTY | nothing but the sheet |  |
| LINENEG | line (-3,-2)-(4,2) |  |
| LINEBIG | line (1,1)-(1000000,500000); runs off the sheet |  |
| LINETINY | line (1,1)-(1.0001,1.00005); a dot on screen |  |
| LINEFRAC | line (1.234567,2.345678)-(7.654321,3.456789) |  |
| SHEETB | LINEBASE on an 11 x 17 in sheet | LINEBASE: sheet |
| SCALE4 | scale 4 ft = 1 in; line (4,4)-(16,8); dash space stored as 0.5 ft | LINEBASE: scale |
| UNITIN | units INCH; parallel dimension typed (72,24)-(36,36) inches = (6,2)-(3,3) ft | DIMNOTCH: units |
| UNITMM | units MM; dimension typed (1800,600)-(900,900) mm | DIMNOTCH: units |

## Arcs, circles, curves, polygons (all centred on (5,4) unless said)

| file | contents | pair of: what differs |
|---|---|---|
| ARC30 | arc radius 2 from 30 to 90 deg counter-clockwise (end points typed to 3 decimals: radius 1.99996) |  |
| ARCQ2 | arc radius 2 from 90 to 180 deg counter-clockwise |  |
| CIRCASP | circle method Radius with ASPECT 0.5, radius 2 across: an ellipse 4 wide, 8 high |  |
| ELLIPSE | Ellipse method, (5,4) then (8,5): radii 3 across, 1 up (aspect 3) | CIRCASP: method and aspect |
| BEZIER2 | Bezier from (1,1) to (5,3), control point (2,5) |  |
| SPLINE3 | spline through (1,1) (3,4) (5,2) |  |
| SPLCLOSE | spline through (1,1) (3,4) (5,1) (1,1) |  |
| SPLINE6 | spline through (1,1) (2,3) (3,1) (4,3) (5,1) (6,3) |  |
| TAPEW1 | tape width 1 along (1,1) (5,1) (5,4) |  |
| TAPE3 | tape width 0.125 along (1,1) (4,1) (4,3) (7,3) |  |
| TRIANG | polygon radius 2, 3 sides, first vertex (7,4) |  |
| SQUARE | polygon radius 2, 4 sides, first vertex (7,4) |  |
| HEXAGON | polygon radius 2, 6 sides, first vertex (7,4) |  |
| PENT90 | polygon radius 2, 5 sides, first vertex (5,6) (stored angle 90 deg) |  |

## Text ("ABC" at (4,4), height 0.25, width 0.2, angle 0, left, primary font NFONT, unless said; pictures zoomed)

| file | contents | pair of: what differs |
|---|---|---|
| TEXTL | left |  |
| TEXTC | centred on (4,4): stored x 3.722 | TEXTL: justification |
| TEXTR | right of (4,4): stored x 3.445 | TEXTL: justification |
| TEXT45 | angle 45 | TEXTL: angle |
| TEXT90 | angle 90 | TEXTL: angle |
| TEXTTALL | height 0.5 | TEXTL: height |
| TEXTWIDE | width 0.4 | TEXTL: width |
| TEXTF2 | secondary font ROMAN.FNT (must be imported as secondary again before the text shows) | TEXTL: font |
| TEXTACC | "Café ÄÖÜ ß°" at (1,4). The accented letters are in the file (CP437) but NFONT draws nothing for them: the picture shows "Caf" |  |
| TEXTLONG | "ABC...Z abc...z 0123456789 LONG TEXT END" (79 characters) at (1,4) |  |
| TEXTPUNC | "!"#$%&()*+-/:;<=>?@[]_" at (1,4) |  |
| TEXTTWO | two texts, "FIRST LINE" (1,5) and "SECOND LINE" (1,4) |  |

## Dimensions: (6,2)-(3,3), feet, Notch, parallel unless said (pictures of the arrows zoomed)

| file | contents | pair of: what differs |
|---|---|---|
| DIMNOTCH | arrow Notch |  |
| DIMDELTA | arrow Delta | DIMNOTCH: arrow bits |
| DIMWIRE | arrow Wire | DIMNOTCH: arrow bits |
| DIMHALF | arrow Half | DIMNOTCH: arrow bits |
| DIMSLASH | arrow Slash chosen, but the program saves it as Notch: the file matches DIMNOTCH (but for unused bytes) and so does the arrow | DIMNOTCH: none |
| DIMHOR | HORIZON | DIMNOTCH: orientation bits |
| DIMORD | ORDINATE (one label, one tick line) | DIMNOTCH: orientation bits |

## Fills and hatches (rectangle (1,1)-(4,3) unless said)

| file | contents | pair of: what differs |
|---|---|---|
| BOXSOLID | fill Solid |  |
| BOXPAT3 | fill: third pattern | BOXSOLID: pattern |
| BOXSEE | third pattern, SeeThru | BOXPAT3: see-through bit |
| HATCHBRK | hatch Brick (picture zoomed) |  |
| HATCHCRS | hatch Cross (zoomed) | HATCHBRK: hatch |
| HATCHGRD | hatch Grid (zoomed) | HATCHBRK: hatch |
| HATCHTRI | triangle radius 2 at (5,4), hatch Brick | TRIANG: hatch |
| CIRCFILL | circle (5,4) radius 2, third pattern |  |
| HOLE | rectangle (1,1)-(7,6) hatch Brick, on it (3,2.5)-(5,4.5) filled Blank (there are no true holes) |  |
| ORDERBA | (1,1)-(4,3) Blank drawn first, then (3,2)-(6,4) Solid on top |  |
| ORDERAB | the same two, Solid drawn first | ORDERBA: order of records |

## Layers

| file | contents | pair of: what differs |
|---|---|---|
| LAYERS | a line (1,n)-(4,n) on each of layers n = 1..7 |  |
| LAYBOTH | line (1,2)-(4,3) on layer 2 and (1,1)-(4,2) on layer 1 |  |
| LAYOFF | the same, layer 2 switched off: one line shows | LAYBOTH: layer shown flag |
| LAYPROT | LINEBASE with layer 1 protected | LINEBASE: protect flag |
| LAYNEW | new 17th layer "PIPES", the line on it | LINEBASE: layer |

## Things done to an object

| file | contents | pair of: what differs |
|---|---|---|
| MOVED | LINEBASE moved by (2,3) | LINEBASE |
| COPIED | LINEBASE and a copy 2 up | LINEBASE |
| TURNED | LINEBASE rotated 90 about (1,1): to (0,4) | LINEBASE |
| SCALEDX2 | LINEBASE scaled 2 about (1,1): to (7,3) | LINEBASE |
| FLIPPED | LINEBASE mirrored about x=5 with FLIP | LINEBASE |
| MIRRORED | the same with MIRROR (both lines) | FLIPPED |
| DELETED | a second line (1,3)-(4,4) drawn and erased: it is not in the file | LINEBASE |
| MANYROW | circle (0.5,0.5) radius 0.1, linear array TOTAL 20 step 0.45: 21 circles |  |
| MANY | that row arrayed upward TOTAL 15 step 0.45: 336 circles | MANYROW |

## Symbols (SYM = rectangle (0,0)-(2,1) and circle (1,2) r 0.5 relative to its reference point)

| file | contents | pair of: what differs |
|---|---|---|
| SYMBASE | SYM placed at (6,5) |  |
| SYMTWICE | placed at (6,5) and (7,2) | SYMBASE |
| SYMTURN | rotation 90 | SYMBASE: angle |
| SYMSC2 | scale 2, at (6,3) | SYMBASE: scale |
| SYMUNEVN | placed, then Edit > Scale x 2, y 0.5 | SYMBASE: scale x, y |
| SYMFLIP | placed at (6,5), then Mirror > FLIP about x=5: stored at (4,5), not mirrored | SYMBASE: position only |
| SYMEXPL | placed at scale 2, then Library > Explode: rectangle (6,5)-(10,7), circle (8,9) r 1 (above the sheet) |  |
| SYMNEST | symbol OUTER made from a placed SYM and a line, then placed at (2,2): OUTER holds plain copies, not a reference |  |

## A bit of everything

| file | contents | pair of: what differs |
|---|---|---|
| EVERY | rectangle (1,1)-(3,2); hatched one (3.5,1)-(5,2); filled circle (6,1.5) r 0.6; arc (8,1.5) r 0.8 0-90; polyline (1,3) (2,4) (3,3); spline (3.5,3) (4,4) (4.5,3) (5,4); Bezier (6,3) (8,3) control (7,4); triangle (9,3.5) r 0.7; text "EVERY 123" (4,6.8); dimension (1,6)-(3,6); radius dimension (5,5.3) r 0.6; angle 45 deg at (7,5); coordinate label (1,5); leader (8.5,5)-(9,5.8); tape (1,6.5)-(3,6.5); line (3,4.8)-(4,5.8) on layer 2 |  |

## Other files

| file | contents |
|---|---|
| SYMTWO.LIB | symbol library exported from SYMNEST's two symbols, SYM and OUTER. pictures/SYMTWO.LIB.png: imported, Library > Use |
| EVERY.PIC, EVERY.WPG | EVERY exported; pictures/EVERY.PIC.png and EVERY.WPG.png: each imported into an empty drawing |

PLT, PCX and BIN (.SCR) exports are in `../` (ALL.*, DIAL.*).

## Not here

Freehand, generated curves, joined lines, fillet, chamfer, trim, extend, offset, leader, coordinate, radius, diameter and angle dimension on their own are in `../`. Not made: named views, styles DBL-SLASH, SLASH, FENCE2, the other hatches and 37 other fill patterns, Edit > Warp, Rubber, Tween and Break, circular and sweep arrays, animation slides. The program has no groups, holes, attributes or 3D.
