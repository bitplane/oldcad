# PD CADD 2.1A demo: fine test drawings

Made in PD CADD 2.1A (the 1992 DOS demo by Sundtec Software Systems) under DOSBox-X. The plain first set is one folder up; this set does not repeat it. Every `.DWG` was saved by the program, then opened again with `DL` after a fresh start, fitted with `ZA` and pictured; the script checked the name in the status box first. Every `.BLK` was loaded from disk with `BL` and placed at (80, 60) on `BASEM`.

Coordinates are in model units with **Y up**, as typed. The files store Y downward (format notes, reader `../../notes/tools/pd-cadd.py`, which reads all files here to the last byte). Unit label `mm`, 3 decimal places, layer 1, colour 7, solid line and text size 10 unless said otherwise. Scripts: notes/tools/fine.

Shared bases:

- **A**: one line (0, 0)–(100, 0).
- **M**: a colour-8 frame (0, 0)–(200, 150) and two colour-7 marks (80, 60)–(80, 50) and (140, 60)–(140, 50). This is `BASEM`.
- **part**: a colour-8 frame 200 × 150, the outline (20, 20), (140, 20), (140, 60), (80, 60), (80, 110), (20, 110), and a circle at (50, 50) radius 12. This is `PART`.

Typed positions are exact. Positions picked by a right-click snap are exact end points. The picks for the dimension line and arc radius, and the corners of selection windows, were free clicks.

## Colour, line type, coordinates

| File | Contents | Pair, and what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `COL-SOL.DWG` | 15 solid lines (0, y)–(100, y), colour c at y = (15 − c) × 6, for c = 1 to 15, drawn in that order | COL-DASH: line type | PNG | yes |
| `COL-DASH.DWG` | The same 15 lines dashed (marks c + 0.204) | COL-SOL | PNG | yes |
| `ZEROLEN.DWG` | Lines (0, 0)–(100, 0), a zero-length line at (50, 20), (0, 40)–(100, 40) |  | PNG | yes |
| `CRD-NEG.DWG` | Triangle (−120.5, −80.25), (−20, −80.25), (−20, −15.125) and a circle (−45, −62) r 9.5 |  | PNG | yes |
| `CRD-BIG.DWG` | Triangle (1000000.3, 2000000.7), (1000100.9, 2000000.7), (1000000.3, 2000050.1), circle (1000025.55, 2000015.45) r 8.333. Stored rounded to binary32 |  | PNG | yes |
| `CRD-TINY.DWG` | Triangle (0, 0), (0.001, 0), (0, 0.00075), circle (0.0003, 0.00025) r 0.0001 |  | PNG | yes |
| `CRD-FRAC.DWG` | Triangle (0.1, 0.2), (100.3, 0.7), (33.333333, 66.666667) | DP-0 | PNG | yes |
| `DP-0.DWG` | The same with `DP 0` | CRD-FRAC: decimal places | PNG | yes |
| `ORG-ZERO.DWG` | `OR;0,0`, triangle (10, 10), (90, 10), (10, 50) | ORG-OFF, ORG-X: origin | PNG | yes |
| `ORG-OFF.DWG` | The same after `OR;500,300`: saved with model Y 300 lower, X unchanged | ORG-ZERO | PNG | yes |
| `ORG-X.DWG` | The same after `OR;500,0`, plus a circle (30, 20) r 5: saved where typed, x origin has no effect | ORG-ZERO | PNG | yes |
| `ORD-A.DWG` | (0, 0)–(100, 0) in colour 4, then the same line in colour 2, and (0, 0)–(0, 20) in 7 | ORD-B: drawing order | PNG | yes |
| `ORD-B.DWG` | Colour 2 first, then colour 4 | ORD-A | PNG | yes |

## Circles, polygons, rectangles, arcs

| File | Contents | Pair, and what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `CIRC-ONE.DWG` | A, circle (50, 40) r 25 |  | PNG | yes |
| `CIRC-NEG.DWG` | A, circles (−30, −20) r 12.5, (60, 40) r 0.25, (30, 20) r 0 |  | PNG | yes |
| `CIRC-BIG.DWG` | A, circle (0, 0) r 100000 |  | PNG | yes |
| `CIRC-300.DWG` | Frame (0, 0)–(205, 155) and 300 circles r 4 at (5 + 10i, 5 + 10j), i 0–19, j 0–14 | CIRC-301 | PNG | yes |
| `CIRC-301.DWG` | Frame 215 × 155 and 301 circles r 4: rows of 21, the last row short | CIRC-300: over the manual's limit | PNG | yes |
| `LINE-600.DWG` | 600 lines (10i, 10j)–(10i + 8, 10j + 2 × (i mod 5)), i 0–29, j 0–19, colour 1 + (j mod 15) |  | PNG | yes |
| `POLYS.DWG` | `PO` polygons of radius 20 with 3, 6 and 64 sides at (25, 25), (75, 25), (125, 25) |  | PNG | yes |
| `RECT-POS.DWG` | `RE;20,20,80,40`: corner (20, 20), offset (80, 40) | RECT-NEG | PNG | yes |
| `RECT-NEG.DWG` | `RE;100,60,-80,-40`: the same rectangle from the other corner. Side order and direction differ | RECT-POS | PNG | yes |
| `ELLBASE.DWG` | M, 64-sided polygon centre (60, 80) r 30 | ELLIPSE | PNG | yes |
| `ELLIPSE.DWG` | The same after `WZ` about (80, 60) with X 1.5, Y 0.5 | ELLBASE: unequal scale | PNG | yes |
| `ARC-90.DWG` | Three construction lines from (100, 75) to (140, 75), (100, 115), (120, 40), then a colour-5 `AR` about (100, 75), radius 40, from 0° to 90° | ARC-270: direction | PNG | yes |
| `ARC-270.DWG` | The same arc from 90° round to 0° (270°) | ARC-90 | PNG | yes |
| `ARC-ZERO.DWG` | The arc from the (120, 40) direction (about 299.7°) across 0° to 90° |  | PNG | yes |
| `MIXED.DWG` | Frame 200 × 150, colour-12 hexagon (40, 110) r 25, colour-10 dashed line at y 75, colour-11 rectangle (90, 90) + (90, 40), circles (160, 40) r 25 and 12, colour-14 line (10, 10)–(120, 60), size-12 text `PD CADD 2.1A` / `SUNDTEC 1992` at (15, 40), colour-9 polygon (100, 30) r 18, 48 sides |  | PNG | yes |

## Text

| File | Contents | Pair, and what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `TXT-BASE.DWG` | A, `CADD 21` at (10, 20), placed by Data In (`TP`) |  | PNG | yes |
| `TXT-A90.DWG` | Angle 90 | TXT-BASE: angle | PNG | yes |
| `TXT-AN30.DWG` | Angle −30 | TXT-BASE: angle | PNG | yes |
| `TXT-A180.DWG` | Angle 180, anchor (90, 20) | TXT-BASE: angle and anchor | PNG | yes |
| `TXT-SZ25.DWG` | Size 2.5 | TXT-BASE: size | PNG | yes |
| `TXT-SZ40.DWG` | Size 40 | TXT-BASE: size | PNG | yes |
| `TXT-W05.DWG` | Width factor 0.5 | TXT-BASE: width | PNG | yes |
| `TXT-W2.DWG` | Width factor 2 | TXT-BASE: width | PNG | yes |
| `TXT-3LN.DWG` | A, `UPPER` / `MIDDLE` / `LOWER` from (10, 60), Data In |  | PNG | yes |
| `TXT-GAP.DWG` | The same with an empty middle row | TXT-3LN | PNG | yes |
| `TXT-TP1.DWG` | A, the three words typed with `TP` at a free click, spacing 1 | TXT-TP2: line spacing | PNG | yes |
| `TXT-TP2.DWG` | The same with `TL 2` | TXT-TP1 | PNG | yes |
| `TXT-LONG.DWG` | A, one 94-character pangram sentence, size 4, at (0, 20) |  | PNG | yes |
| `TXT-ASC.DWG` | A, ASCII 33–126 in rows of 24, size 8, from (0, 60). `{`, `|`, `}`, `~` add no strokes |  | PNG | yes |
| `TXT-ACC.DWG` | A, four rows of CP437 accented letters and symbols, size 8: **no strokes at all** | TXT-NIL: only the stored size differs | PNG | yes |
| `TXT-NIL.DWG` | A and a `TP` with an empty row: no strokes (a row of spaces gave the same bytes) | TXT-ACC | PNG | yes |

## Unit labels (text and line as TXT-BASE, label changed with `DU`)

| File | Contents | Pair, and what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `UNIT-FIF.DWG` | `FIF`: feet, inches, fractions | TXT-BASE: label | PNG | yes |
| `UNIT-FIS.DWG` | `FIS`: feet, inches, sixteenths | TXT-BASE: label | PNG | yes |
| `UNIT-FID.DWG` | `FID`: feet and decimal inches | TXT-BASE: label | PNG | yes |
| `UNIT-IF.DWG` | `IF`: inches and fractions | TXT-BASE: label | PNG | yes |
| `UNIT-QT.DWG` | The one-character label `"` | TXT-BASE: label | PNG | yes |
| `UNIT-LNG.DWG` | The custom label `FURLONGS` | TXT-BASE: label | PNG | yes |

## Layers

| File | Contents | Pair, and what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `LAYER-2.DWG` | A drawn on layer 2 (`LS 2`) | LAYER499: layer | PNG | yes |
| `LAYER499.DWG` | A on layer 499 | LAYER-2 | PNG | yes |
| `LAY-3ON.DWG` | Line and circle on each of layers 1, 2, 3: (0, 0)–(100, 0) with (30, 20) r 10; (0, 20)–(100, 50) with (70, 15) r 8; (0, 60)–(100, 60) with (20, 45) r 6 | LAY-HID2 | PNG | yes |
| `LAY-HID2.DWG` | The same with layer 2 hidden (`LH 2`): its fields are −2 | LAY-3ON: hidden | PNG | yes |
| `LAY-TXT5.DWG` | A on layer 1; on layer 5 another A and `HIDDEN WORDS` at (10, 20) | LAY-TXTH | PNG | yes |
| `LAY-TXTH.DWG` | The same with layer 5 hidden: line and **text strokes** are −5. The stored extents still include them | LAY-TXT5: hidden | PNG | yes |

## Dimensions (all on `PART`)

| File | Contents | Pair, and what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `PART.DWG` | The part with no dimension | base of this group | PNG | yes |
| `DIM-X.DWG` | `DX` from (20, 20) to (140, 20), line near y 6, label `120mm`, arrows | PART | PNG | yes |
| `DIM-AT0.DWG` | Arrow type 0, none. Header `08` is 0 | DIM-X: arrow | PNG | yes |
| `DIM-AT2.DWG` | Arrow type 2, slash. Header `08` is 2 | DIM-X: arrow | PNG | yes |
| `DIM-AT3.DWG` | Arrow type 3, circle. Header `08` is 3 | DIM-X: arrow | PNG | yes |
| `DIM-PTL.DWG` | Label left (`PT L`) | DIM-X: label place | PNG | yes |
| `DIM-PTR.DWG` | Label right (`PT R`) | DIM-X: label place | PNG | yes |
| `DIM-MAN.DWG` | `DT` off, label typed: `BY HAND` | DIM-X: label | PNG | yes |
| `DIM-DE.DWG` | `DE` with Away 4, Toward 10 (default 12 and 3) | DIM-X: witness lines | PNG | yes |
| `DIM-FT.DWG` | Unit label `FIF`, label `10'-0"` | DIM-X: units | PNG | yes |
| `DIM-Y.DWG` | `DY` from (20, 20) to (20, 110), rotated label `90mm` | DIM-YN | PNG | yes |
| `DIM-YN.DWG` | `YR N`: the label horizontal | DIM-Y: label rotation | PNG | yes |
| `DIM-AL.DWG` | `DA` from (20, 20) to (140, 60), label `126.491mm` | DIM-AL0 | PNG | yes |
| `DIM-AL0.DWG` | The same with `DP 0`, label `126mm` | DIM-AL: decimals | PNG | yes |
| `DIM-ANG.DWG` | `AD` at vertex (20, 20) to (140, 20) and (140, 60), label `18.435`; arc radius and label place clicked |  | PNG | yes |

## Blocks. Sources are M plus the items below, block reference point (20, 100)

| File | Contents | Pair, and what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `BSRC.DWG` | Colour 4 (20, 100)–(40, 100), colour 2 up to (40, 110), dashed 14 to (20, 110), colour 9 down to (20, 100), colour 9 diagonal to (40, 110). `BLKA` was made from it |  | PNG | yes |
| `BSRCC.DWG` | Line (20, 100)–(40, 100) and circle (30, 115) r 6. `BLKC` was made from it |  | PNG | yes |
| `BSRCT.DWG` | Line (20, 100)–(40, 100) and text `TB` at (24, 105). `BLKT` was made from it |  | PNG | yes |
| `BASEM.DWG` | M alone | base of the placed blocks | PNG | yes |
| `PLC-1.DWG` | M, `BLKA` placed at (80, 60) | BASEM | PNG | yes |
| `PLC-2.DWG` | Also at (140, 60) | PLC-1: second copy | PNG | yes |
| `PLC-90.DWG` | Placed with `BA 90` | PLC-1: angle | PNG | yes |
| `PLC-330.DWG` | Placed with `BA 330` | PLC-1: angle | PNG | yes |
| `PLC-LAY3.DWG` | Placed with layer 3 current: its lines are on 3 | PLC-1: layer | PNG | yes |
| `PLC-MIR.DWG` | Then mirrored with `WR`, axis x = 110 | PLC-1: mirrored copy | PNG | yes |
| `PLC-SC.DWG` | Then `WZ` about (80, 60), X 3, Y 2 | PLC-1: unequal scale | PNG | yes |
| `NESTSRC.DWG` | M, `BLKA` at (80, 60), a colour-13 line (80, 60)–(90, 75); `NEST` was made from both | PLC-1: one line more | PNG | yes |
| `PLC-NEST.DWG` | M, `NEST` placed at (140, 60): a block made from a block, now plain lines |  | PNG | yes |
| `PLC-CIRC.DWG` | M, `BLKC` placed: the line only, no circle | BSRCC | PNG | yes |
| `PLC-TEXT.DWG` | M, `BLKT` placed: the lettering is now line records, no strokes | BSRCT | PNG | yes |

## Window commands on a circle: M plus line (20, 100)–(60, 100) and circle (40, 120) r 10

| File | Contents | Pair, and what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `CIRCBASE.DWG` | As drawn |  | PNG | yes |
| `CIRC-WM.DWG` | `WM` from (80, 60) to (140, 60) | CIRCBASE: moved | PNG | yes |
| `CIRC-WC.DWG` | `WC`, one copy by the same offset | CIRCBASE: copied | PNG | yes |
| `CIRC-WR.DWG` | `WR`, axis x = 110 | CIRCBASE: mirrored copy | PNG | yes |
| `CIRC-WO.DWG` | `WO` 90° about (80, 60) | CIRCBASE: turned | PNG | yes |
| `CIRC-WZ.DWG` | `WZ` about (20, 100), X 2, Y 1.5: radius becomes 20, centre (60, 130) | CIRCBASE: scaled | PNG | yes |
| `CIRC-WE.DWG` | `WE`: both gone, same content as `BASEM` | CIRCBASE: erased | PNG | yes |

## Erase

| File | Contents | Pair, and what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `ERA3.DWG` | (0, 0)–(100, 0) in colour 7, y 20 in colour 4, y 40 in colour 2 |  | PNG | yes |
| `ERA-LAST.DWG` | After `ER`: two lines | ERA3: erased | PNG | yes |
| `ERA-UE.DWG` | After `ER` then `UE`: the line did **not** come back; same bytes as ERA-LAST | ERA-LAST | PNG | yes |

## Block libraries and the coordinate list

| File | Contents | Picture | Opened again |
| --- | --- | --- | --- |
| `BLKA.BLK` | The five lines of `BSRC`, relative to (20, 100), last drawn first, one dashed | placed | yes |
| `BLKC.BLK` | One line. The circle in the window was left out | placed | yes |
| `BLKT.BLK` | 14 lines: the marker and 13 text strokes of `TB`, all mark 7 | placed | yes |
| `NEST.BLK` | Six lines: `BLKA` and the colour-13 line, relative to (80, 60) | placed | yes |
| `PARTPTS.DO` | `DO` from `PART`: origin (20, 20), offsets (120, 0), (120, 40), (60, 40), (60, 90), (0, 90) | none: a text file | not loadable |

## Not here

- Plot, DXF Out, Read DXF and Save TXT answer "Removed for demo", so there is no export beside the drawings except `DO`.
- A drawing with no lines (empty, only circles, only text) fails to save with error 83. The two failed files are in notes/failed-saves.
- The program has no ellipse, point, spline object, hatch, fill, group, line width, layer name, lock or 3D. Curves, double lines, fillets, chamfers, radial copy, leaders, cumulative dimensions, trim, extend and the snaps are in the first set.
- HP-GL import is in the first set (`PLTB`). `RS` scripts did not run in this demo (see the guide).
