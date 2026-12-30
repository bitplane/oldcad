# Test drawings: Technobox Drafter light 2.0 (Atari ST, Technobox Software GmbH, Bochum, 1990)

Made by us in the program, 29 December 2026. Each `NAME.TDR` has `NAME.png`: the drawing area (448x316 pixels) after the emulator was started again and the file loaded. Coordinates in mm from the bottom left. A3 landscape, scale 1/1, pen 3, solid line unless said. `python3 -I ../notes/tools/tdr.py *.TDR` lists the contents.

| file | contents |
|--|--|
| EMPTY | new drawing, nothing drawn |
| LINE | line (20,20)-(120,20) |
| LINE2 | as LINE but to (120,70) |
| LINEDASH | as LINE, long dash |
| LINEPEN5 | as LINE, pen 5 |
| PEN1 | as LINE, pen 1 |
| SHEETA5 | as LINE, on an A5 landscape sheet |
| STYLES | six lines x 20-120, y 20,30..70: solid, long dash, short dash, dash-dot, dash-two-dot, dotted |
| PENS | seven lines, y 30..90: pens 2-8 (pen 1 is in PEN1) |
| RECT | rectangle (20,20)-(100,70) |
| TRI | triangle (20,20), (100,20), (60,70) |
| POLY | polygon (20,20), (70,20), (70,60), (40,80): three lines, open |
| CIRCLE | circle centre (100,100), radius 10 |
| CIRC2 | two radius-10 circles, centres about (144.7,119.4) and (182.3,119.4), placed with the mouse |
| ARCL | arc centre (100,100), radius 40, anticlockwise from 0 by 135 degrees |
| ARCR | same entries with the clockwise tool: from 0 clockwise by 225 degrees |
| ARC3 | half circle through (50,50), (90,90), (130,50) |
| ELLIPSE | ellipse centre (150,100), half axes 60 and 30 (stored as 20 arcs) |
| TEXT | `test123` at (20,20), height 2.5 (shown as a mark at this zoom) |
| TEXTH | as TEXT, height 10 |
| HATCH | rectangle (20,20)-(80,60), outline copied and hatched with the preset angle and spacing |
| DIM | LINE with a linear dimension `100.0` above it |

`LINE.TPL`, `STYLES.TPL`, `HATCH.TPL`: `Datei > Plotfile` of the drawing of the same name. `Metafile`, the other export, is refused by this version.

## Second run: editing, symbols, dimensions, text, hatching

Same settings (A3 landscape, pen 3, solid, mm). `E0` to `E7` are one chain: each differs from the one before by one operation.

| file | contents | picture after restart |
|--|--|--|
| E0 | base: lines (50,50)-(150,50), (100,20)-(100,120), (200,100)-(280,100)-(280,180), (320,100)-(380,100)-(380,180); rectangle (50,180)-(100,220); circle centre (180,220) radius 30 | yes |
| E1 | E0 with line (380,100)-(380,180) deleted | yes |
| E2 | E1 with the circle moved by (50,-20) | yes |
| E3 | E2 with a copy of the circle at (130,190) | yes |
| E4 | E3 with the rectangle moved down 50 (Bereich bewegen) | yes |
| E5 | E4 plus a copy of the rectangle turned 90 degrees and 1.6 times as big (Bereich kopieren) | yes |
| E6 | E5 plus a mirrored copy (280,20)-(280,100) (Spiegeln) | yes |
| E7 | E6 plus three copies of the moved rectangle at 90, 180, 270 degrees about (100,130) (Rotieren) | yes |
| TRIM | E0 with the two crossing lines trimmed to (100,50)-(150,50) and (100,50)-(100,120) | yes |
| FILLET | TRIM with a radius-20 fillet at (280,100) | yes |
| CHAMFER | FILLET with a 10 mm chamfer at (380,100) | yes |
| LAYER2 | LINE plus line (20,60)-(120,60) on layer 2; saved with both layers shown, layer 2 active | yes |
| SYMBOL | E0 after making symbol `box1` from the rectangle and placing it once, turned 90 degrees, 0.8 size | yes |
| DIMS | E0 with four dimensions: linear `100.0` (tool 10-2), diameter `60.0`, angle `90.0`, radius `R30.0` | yes |
| DIMS2 | E0 with a leader arrow with the text `abc`, a diameter dimension with arrows outside and number outside, and one with arrows inside, number outside, given the upper tolerance `123` afterwards | yes |
| CIRC0 | LINE plus a full circle of radius 0 at about (100.6,151.3) | yes |
| TEXTOPT | LINE plus `abc`, height 10, at 30 degrees, underlined | yes |
| TEXTITAL | LINE plus `abc`, height 10, italic. Differs from TEXTUL only in the style | yes |
| TEXTUL | LINE plus `abc`, height 10, underlined, at the same place | yes |
| TEXTMORE | LINE plus underlined `neu` (edited from `abc`), a two-line text `one`/`two` with line gap 20, right-aligned `right`, and `und` placed with "Text unter Text" | yes |
| HATCHX | rectangle (20,20)-(100,70), cross-hatched at 135 degrees, lines about 5 mm apart | yes |
| MYLIB.TSY | symbol library with one symbol `box1` (the rectangle of E0, two reference points); a library, so no picture | |

## The drawing from SCHEIBE

`SCHEIBE.TDR` and its plot file `SCHEIBE.TPL` (the two formats this version writes), saved during the film. A5 landscape, 1:1. Coarse plate for a meat chopper: front view (rim arc 70 across with a 5 x 3 notch, 10 centre hole, 18 holes of 8 on rings of 32 and 54, dash-dot centre lines and rings in pen 1), section 6 thick with hatching, dimensions `6.0`, `30.0`, `18x 8.0`, `5.0`, leaders `10.0`, `32 RING`, `54 RING`, and the text `CHOPPER PLATE - 6 THICK` at height 2.5 (a stroke at whole-sheet zoom). The file also holds the hatch contour copy (layer 0). `SCHEIBE.png` is the drawing area right after saving; it was **not** reopened after a restart.
