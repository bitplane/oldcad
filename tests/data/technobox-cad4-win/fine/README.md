# Fine test drawings: Technobox CAD4 bhv Edition 4.1 (5 Feb 1996), by Technobox Software GmbH

Made in the program under Windows 3.1 (31 December 2026; some on 29 December). One thing per file. All coordinates
were typed as absolute values (mm, origin at the lower left corner of the sheet), except the clicks that pick an
element. A4 landscape, 1:1, mm, pen 4 (0.50 mm, black), line type A (solid) unless said. Pictures show the file
opened again after the program was restarted. The first set, with one of each kind of object (arc, ellipse,
spline, rectangle, polygon, fillet, chamfer, clockwise arcs, more dimensions), is in `..`; it is not repeated here.

`readtcd.py` (in `../../notes/tools/`) reads every file here; the numbers above and below were compared with it by
script. Format: `../../notes/format.md`.

### Pens and line types (base: one line (20,20)-(120,80), pen 4, line type A; patterns A solid, B 600,160, C 80,160 (dots, looks solid here), D 600,160,80,160, E 300,160, F 800,160,80,160,80,160)

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| L0.TCD | the base line | - | pictures/L0.png | yes |
| PEN1.TCD | pen 1 (red, 0.18 mm) | L0: pen | pictures/PEN1.png | yes |
| PEN2.TCD | pen 2 (blue, 0.25) | L0: pen | pictures/PEN2.png | yes |
| PEN3.TCD | pen 3 (green, 0.35) | L0: pen | pictures/PEN3.png | yes |
| PEN5.TCD | pen 5 (yellow, 0.70) | L0: pen | pictures/PEN5.png | yes |
| PEN6.TCD | pen 6 (magenta, 1.00) | L0: pen | pictures/PEN6.png | yes |
| PEN7.TCD | pen 7 (cyan, 1.40) | L0: pen | pictures/PEN7.png | yes |
| PEN8.TCD | pen 8 (grey, 2.00) | L0: pen | pictures/PEN8.png | yes |
| LT2.TCD | line type B (number 2) | L0: line type | pictures/LT2.png | yes |
| LT3.TCD | line type C (number 3) | L0: line type | pictures/LT3.png | yes |
| LT4.TCD | line type D (number 4) | L0: line type | pictures/LT4.png | yes |
| LT5.TCD | line type E (number 5) | L0: line type | pictures/LT5.png | yes |
| LT6.TCD | line type F (number 6) | L0: line type | pictures/LT6.png | yes |

### Text (base: "ABC" at (30,100), Arial, height 5, angle 0, left)

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| TX0.TCD | the base text | - | pictures/TX0.png | yes |
| TXH10.TCD | height 10 | TX0: height | pictures/TXH10.png | yes |
| TXW30.TCD | angle 30 degrees | TX0: angle | pictures/TXW30.png | yes |
| TXSP3.TCD | line spacing 3 mm (one line only, so nothing to see) | TX0: spacing | pictures/TXSP3.png | yes |
| TXMID.TCD | centred on the point | TX0: alignment | pictures/TXMID.png | yes |
| TXRE.TCD | right aligned | TX0: alignment | pictures/TXRE.png | yes |
| TXKUR.TCD | italic (Kursiv) | TX0: italic | pictures/TXKUR.png | yes |
| TXFETT.TCD | bold (Fett) | TX0: bold | pictures/TXFETT.png | yes |
| TXUNT.TCD | underlined | TX0: underline | pictures/TXUNT.png | yes |
| TXFONT.TCD | another font (AvantGarde) | TX0: font | pictures/TXFONT.png | yes |
| TXLANG.TCD | "Abcdefghij 0123456789" | TX0: the string | pictures/TXLANG.png | yes |
| TX2Z.TCD | two lines, "ABC" / "DEF" (Strg+Return) | TX0: two lines | pictures/TX2Z.png | yes |
| TXUML.TCD | accents and signs "ÄÖÜäöüßé°±", typed as Alt codes | TX0: the string | pictures/TXUML.png | yes |

### Layers (line (20,20)-(120,80) on "Grundebene", line (20,80)-(120,20) on the second layer)

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| LAY2.TCD | second layer "ZWEI", active | - | pictures/LAY2.png | yes |
| LAYHID.TCD | "ZWEI" hidden, "Grundebene" active | LAY2: hidden | pictures/LAYHID.png | yes |
| LAYLOCK.TCD | "ZWEI" locked (still shown, greyed), "Grundebene" active | LAY2: locked | pictures/LAYLOCK.png | yes |
| LAYNAME.TCD | second layer renamed "MASSE" | LAY2: name | pictures/LAYNAME.png | yes |

### Hatching (base: rectangle (20,20)-(80,60); settings are simple hatch, 45 degrees, spacing 5, pen 2 unless said)

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| RC0.TCD | the rectangle alone (four lines) | - | pictures/RC0.png | yes |
| H45.TCD | hatched, 14 lines | RC0: hatched | pictures/H45.png | yes |
| HA0.TCD | angle 0, 8 lines | H45: angle | pictures/HA0.png | yes |
| HD10.TCD | spacing 10, 7 lines | H45: spacing | pictures/HD10.png | yes |
| HKREUZ.TCD | cross hatch, 45 and 135 degrees, 28 lines | H45: pattern | pictures/HKREUZ.png | yes |
| HPEN.TCD | hatch lines in pen 3 | H45: hatch pen | pictures/HPEN.png | yes |
| HOLE0.TCD | rectangle with a circle, centre (50,40), radius 10 | RC0: the circle | pictures/HOLE0.png | yes |
| HHOLE.TCD | hatched with the circle left out as an island | HOLE0: hatched | pictures/HHOLE.png | yes |

### Dimensions (line (20,20)-(120,80) dimensioned between its ends, text placed at (50,80))

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| DIM0.TCD | aligned dimension "116.62" | - | pictures/DIM0.png | yes |
| DIMTOL.TCD | with upper tolerance 0.1 and lower 0.2 | DIM0: tolerances | pictures/DIMTOL.png | yes |
| DIMHOR.TCD | horizontal: "100" | DIM0: direction | pictures/DIMHOR.png | yes |
| DIMPRE.TCD | prefix ø | DIM0: prefix | pictures/DIMPRE.png | yes |
| DIMNOEXT.TCD | without extension lines | DIM0: extension lines | pictures/DIMNOEXT.png | yes |

### Numbers, sheet, scale, unit

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| EMPTY.TCD | new drawing, nothing in it (A4 landscape, 1:1, mm) | - | pictures/EMPTY.png | yes |
| NEG.TCD | line (-50,-30)-(20.125,33.333) | - | pictures/NEG.png | yes |
| BIG.TCD | line (0,0)-(100000,50000) | - | pictures/BIG.png | yes |
| DEC.TCD | circle (100.123,99.875) r 12.345 and circle (20,20) r 0.001 | - | pictures/DEC.png | yes |
| SHA3.TCD | the base line on an A3 portrait sheet (297 x 420) | L0: sheet | pictures/SHA3.png | yes |
| SC12.TCD | the base line, drawing scale 1:2 (scale 0.5, sheet 594 x 420 in drawing mm) | L0: scale | pictures/SC12.png | yes |
| INCH.TCD | working unit Inch chosen in the new-sheet box, line typed 1,1 to 5,3 (stored as 1,1-5,3: typed lengths stayed millimetres) | - | pictures/INCH.png | yes |

### Done to an object

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| DEL1.TCD | two crossed lines drawn, (20,80)-(120,20) then deleted: it is not in the file | LAY2 (same two lines) | pictures/DEL1.png | yes |
| MOVE.TCD | the base line moved by (30,40) (Bewege): (50,60)-(150,120) | L0: moved | pictures/MOVE.png | yes |
| ROT90.TCD | the base line turned 90 degrees about (20,20) (Drehe): (20,20)-(-40,120) | L0: turned | pictures/ROT90.png | yes |
| MIRR.TCD | the base line mirrored in x=150 (Spiegle): original and (280,20)-(180,80) | L0: mirrored | pictures/MIRR.png | yes |
| POLAR.TCD | circle (140,100) r 5, Rotiere about (100,100): six circles, 60 degrees apart | - | pictures/POLAR.png | yes |
| POLYCL.TCD | closed polyline (20,20) (80,20) (80,60) (20,20), stored as three lines | - | pictures/POLYCL.png | yes |
| TRIM.TCD | lines (20,50)-(60,50) and (80,20)-(80,40) joined to a corner at (80,50) (Trimmen) | - | pictures/TRIM.png | yes |
| PARA.TCD | the base line and a parallel drawn with points (20,60) and (120,120) | L0: parallel added | pictures/PARA.png | yes |
| BREAK.TCD | crossed lines (20,50)-(120,50) and (70,20)-(70,80), the first broken at the crossing (Knacken) | - | pictures/BREAK.png | yes |

### Symbols (DREIECK: triangle (20,20) (80,20) (50,60), reference points (20,20) and (80,20))

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| SYMDEF.TCD | the triangle, just made into a symbol | - | pictures/SYMDEF.png | yes |
| SYM1.TCD | placed once from T2.TCB at full size | - | pictures/SYM1.png | yes |
| SYM2.TCD | placed twice: the second with reference points (150,60) (150,180), so turned 90 degrees and twice the size | SYM1: second placing | pictures/SYM2.png | yes |
| SYMMIR.TCD | SYM1 mirrored in x=150: a second symbol with reference points (280,20) (220,20) | SYM1: mirrored | pictures/SYMMIR.png | yes |
| SYMEXPL.TCD | SYM1 ungrouped (Lösche Gruppen-Status): three plain lines | SYM1: ungrouped | pictures/SYMEXPL.png | yes |

### Larger

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| MANY.TCD | 300 circles, radius 3: one at (180,100), Rotiere about (100,100), 299 copies 1.2 degrees apart | - | pictures/MANY.png | yes |
| ALL.TCD | rectangle (20,20)-(80,60) with a dimension "60"; circle (120,40) r 20, hatched; arc (170,40) r 20, 0-90; ellipse (230,40) 30 x 15; text "ALLES 123" at (20,90); DREIECK placed (200,100)-(260,100) | - | pictures/ALL.png | yes |

### Settings tables

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| PENTAB.TCD | the base line after Parameter > Linienart: pen 4 width 0.80 mm, line type A pattern 500,200,100,200 (1/100 mm), so the line is dash-dot | L0: pen table and pattern | pictures/PENTAB.png | yes |


### Libraries and exports

| File | Contents | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| T2ONE.TCB | symbol library with DREIECK (copy taken before the second symbol was added; the path stored inside says T2.TCB) | - | - | not on its own |
| T2.TCB | the same library with a second symbol KREIS: circle (40,40) r 15, reference points (25,40) and (55,40) | T2ONE: one symbol more | pictures/T2.png (loaded in the Navigator) | yes |
| ALL.WMF | Datei > Metafile speichern of ALL.TCD | - | - | the program cannot read WMF |
| MANY.WMF | the same of MANY.TCD | - | - | the program cannot read WMF |
| ALL.DXF | DXF export of ALL.TCD: **the ENTITIES section is empty**, as this edition always writes it | - | - | would open as an empty sheet |

DREIECK's reference points are stored in the drawing with each placing.

## What isn't here, and why

- DXF with contents: the export is empty in this edition (see ALL.DXF, and `../LINE.DXF`).
- Plot or PostScript output: needs a printer driver connected to a file; none was set up.
- Older formats (TC3, TC2, DXF, HPGL, Drafter, CAD/1): the program reads them and does not write them.
- Colour fill and bitmap fill: the hatch box of this edition offers only simple and cross hatch.
- Nested symbols (the program does not allow them), 3D (none), front/back order (no command).
- Unlisted here but drawn in `..`: spline, chained arcs, fillet, chamfer, tangents, elliptical arcs, angle, radius and
  diameter dimensions, leader note.

## In the files that isn't ours

Every file starts from the program's base drawing `CAD4BHV.TCD` and carries its variables, including the maker's own
paths and dates, and the path it was saved under (`C:\CAD4BHV\NAME.TCD`). No names or paths of ours.
