# JIL2D 1b test drawings, one thing each

JIL2D 2D drafting, Shareware 1b dated 2 February 1988, from JIL Corporation
(the startup script credits Harvest Software Inc; the readme names L. T. Hall
as contact). Atari ST. Run in Hatari 2.6.1 with EmuTOS 1.3, STE, monochrome.

**How they were made.** Every drawing is a short JIL command file run with
`.read-macro`: numbers are typed, nothing was placed with the mouse. Each was
saved twice by the program, `NAME.DWG` (`.write-binary all NAME.DWG DWGSCALE`)
and `NAME.FIG` (`.write-binary all NAME.FIG`); the two differ only in the last
word. Then the emulator was started afresh, copies of both were opened with
`.read-binary`, and the program wrote its own screen picture (`write-mon`),
converted here to `pictures/NAME.png`. The message area in each picture names
the file that was opened. All 78 drawings reopened from both formats, and each
FIG showed the same drawing area as its DWG. The picture is of the DWG.
Dotted background: the grid. Text at top left: the program's view readout.

**Reader.** `../../notes/tools/jil2d.py` reads all of them with nothing left over;
coordinates, layers, styles, arcs, text, dimension and instance values were
compared by script with the numbers below. Layout: `../../notes/format.md`.

Layer 0, style 1 and inches unless said. "Same bytes" means the setting is not
saved. The first series of drawings is in the folder above.

## Lines, layers, numbers

| File | Contents | Pair / note |
| --- | --- | --- |
| LINE | line (1,1)-(5,3) | base |
| LINELAY1 | LINE on layer 1 | LINE: layer. Picture looks the same |
| LINEL255 | LINE on layer 255 | LINE: layer. Same look |
| LINE31K | LINE on layer 31999 | LINE: layer. Same look |
| LINESTY4 | LINE in style 4 | LINE: style |
| LAYTWO | (1,1)-(5,1) on layer 0, (1,3)-(5,3) on layer 5 | |
| LAYHIDE | LAYTWO saved with layer 5 hidden: only the layer 0 line is in the file | LAYTWO |
| NEG | (-5,-3)-(-1,-1) | |
| BIG | (100000,200000)-(100004,200002) | |
| TINY | (0.001,0.001)-(0.005,0.003) | |
| HUGE | (-1000000000,0)-(1000000000,500000000) | picture is zoomed at the first point, where the screen draws the line as if vertical |
| FRAC | (1/3,2/7)-(3.14159265, square root of 2) | |
| TRIOPEN | (1,1) (4,1) (4,3) | base |
| TRICLOSE | TRIOPEN with `close`; stored from (4,1), flag closes the path | TRIOPEN |
| POINTS3 | three one-point lines at (1,1), (3,1), (2,3) | single points do not show on screen |
| MANY300 | 300 lines (x,y)-(x,0), x = 0.02 i, y = 1 + 0.005 i, i = 1..300 | many records |
| LONG300 | one line of 300 points: (0,0), then x = 0.02 i, y = sin(3x), i = 1..299 | large point count |

## Operations

Base OPBASE is (1,1) (3,1) (3,2).

| File | Done to OPBASE | Note |
| --- | --- | --- |
| OPBASE | nothing | |
| OPMOVE | `.move current (2 1)` | |
| OPROT90 | `.rotate current (1 1) 90` | counter-clockwise |
| OPMIRROR | `.mirror current (4 0) (4 5)` | |
| OPSCALE2 | `.scale current (1 1) 2` | |
| OPCOPY | `.copy current (3 2)` | the copy is listed first and saved as selected (attribute `1000`) |
| OPREV | `reverse` | point order and flags change, picture does not |
| OPDELPT | `delete-pt` | (3,2) is gone |
| OPDELLN | other base: lines at y=1 (layer 0) and y=3 (layer 5), then `.delete (layer 5)` | the deleted line is not in the file |

## Curves

| File | Contents | Pair / note |
| --- | --- | --- |
| ARCQ90P | `arc+`: start (3,2), centre (2,2), end (2,3): clockwise, 270 degrees | |
| ARCQ90M | same points with `arc-`: counter-clockwise, 90 degrees | ARCQ90P: direction |
| ARC0P | `arc+` from (2+sqrt 3,1) to (2+sqrt 3,3) about (2,2): clockwise, 300 degrees | |
| ARC0M | same with `arc-`: 60 degrees across 0 | ARC0P: direction |
| ARC3UP | `arc3` through (1,2) (2,3) (3,2): upper half circle | |
| CIRC2PT | centre (2,2), rim (3,2), `circ2` | |
| CIRC3PT | `circ3` through (3,2) (2,3) (1,2): same circle | same point records as CIRC2PT |
| CIRCNEG | centre (-2.5,-1.5), radius 0.75 | |
| ELLIPSE0 | ellipse centre (2,2), axes 3.5 and 2, 0-360, rotation 0; 73 points | `testdata/ELLIPSE` is rotated 30 degrees |
| ELLPART | the same, 0-90 degrees; 19 points | ELLIPSE0 |
| SLOT | one path: (1,1)-(3,1), half circle about (3,1.5) to (3,2), (3,2)-(1,2), half circle about (1,1.5) to (1,1) | lines and arcs mixed |

## Hatching

| File | Contents | Pair / note |
| --- | --- | --- |
| SQUARE | closed outline (1,1) (4,1) (4,3) (1,3) (1,1) | base |
| HATIRON | SQUARE + `.xhatch all 0 0.25 45` (iron, spacing, angle) | |
| HATSTEEL | type 1 (steel) instead | HATIRON: type. Parts of some strokes are missing, in file and on screen |
| HATANG0 | angle 0 | HATIRON: angle |
| HATSP05 | spacing 0.5 | HATIRON: spacing |
| HATHOLE | iron 0.25/45 with a circle, centre (2.5,2) radius 0.5, as a hole | holds two zero-length strokes |
| HATHOLE2 | iron with a square hole (2,1.5)-(3,2.5) | |

## Text

Base TXT: `Text 123` at (1,1), height 0.25, angle 0, justification (-1,-1).

| File | Difference from TXT | Note |
| --- | --- | --- |
| TXT | none | base |
| TXTH05 | height 0.5 | |
| TXTA90 | angle 90 | |
| TXTAM45 | angle -45 | |
| TXTJ00 | justification (0,0) | |
| TXTJ11 | justification (1,1) | |
| TXTACC | string bytes `caf\x82 \x81ber \x9e \xf8 \xf1` (Atari codes) | the stock font draws only some |
| TXTSYM | `ABCXYZ abcxyz 0123456789 +-*/=.,:` | |
| TXTLONG | `abcdefghij ` nine times | |
| TXTEMPTY | empty string, after a line (1,1)-(3,1) | the unused 32 bytes hold scraps of the previous text |

## Dimensions

Base DIMBASE: horizontal, points (1,2) (5,2), label through (3,3.25), format `#.##`.

| File | Difference | Shows when reopened |
| --- | --- | --- |
| DIMBASE | none | 4.00 |
| DIMPRZ1 | format `#.#` | 4.0 |
| DIMPRZ3 | format `#.###` | 4.000 |
| DIMFRAC | `#:frac:` | 4 |
| DIMFTIN | `#:ft-in:` | 0 FT - 4 IN |
| DIMINCH | `#:'":` | 0' 4" |
| DIMMM | `#:in2mm:` | 101.60mm |
| DIMDUAL | `#:in2dual:` | 4.000 [101.6mm] |
| DIMSCL2 | drawing scale 2 while made | 4.00; same bytes |
| DIMOVR | overshoot 0.4 while made | 4.00; same bytes |
| DIMFREE | association switched off while made | 4.00 |
| DIMBELOW | label through (3,0.75), below the points | 4.00 |

## Figures

`arrow`, `finish` and `typea` are the program's own, from `STANDARD.LIB`.
`flag` is ours: lines (0,0) (1,0) (1,0.5).

| File | Contents | Pair / note |
| --- | --- | --- |
| FIGONE | `arrow` at (2,2), angle 0, scale 1 | base |
| FIGANG45 | angle 45 | FIGONE: angle |
| FIGSC3 | scale 3 | FIGONE: scale |
| FIGTWO | `arrow` at (1,1) and at (3,3) | newest is stored first |
| FIGSCALE | placed at (1,1), then scaled by 2 about (0,0): (2,2), scale 2 | |
| FIGEXPL | scale 3, then `.explode arrow`: plain lines, no instance | FIGSC3 |
| FIGMIRR | `finish` at (1,2) scale 3, mirrored about x=2: stored at (3,2), angle -63.43 | no mirror field |
| FIGTITLE | title figure `typea` at (0,0) | |
| MYFIG | `flag` at (2,2) | needs `MY.LIB` |
| MYFIGTWO | `flag` at (1,1), and at (3,2) turned 90 and scaled 2 | needs `MY.LIB` |
| MYNEST | `nest` at (1,1) scale 2 (a line), plus the loose `flag` at (0,0) and `arrow` at (0,1) that importing it left in the drawing | see below |
| MIXED | hatched rectangle (1,1)-(3,2.5), circle (5,2) r 0.75, arc through (4,4) (5,3.5) (6,4), text `Mixed` at (1,3.5), dimension of (1,-0.5)-(3,-0.5), line (4,0)-(6,0.5) on layer 3 style 2, `arrow` at (4,1) turned 30 | |

The MY* pictures were taken with `MY.LIB` read first (`.readfiglib MY.LIB`).

## Libraries and figure sources

| File | Contents |
| --- | --- |
| MY.LIB | written by `.writefiglib`: figures `nest` (one line (0,0.75)-(1,0.75)), `flag`, `arrow` |
| FLAG.FIG | the drawing `flag` was made from |
| NEST.FIG | instances of `flag` at (0,0) and `arrow` at (0,1), and the line |

`.addfig` refuses files of version `000f`, which is what this program writes
("bad version number"). To make `MY.LIB`, copies of `FLAG.FIG` and `NEST.FIG`
had their version word changed to `0001` by hand and were then imported. The
library itself was written by the program. The changed copies are not kept.
It was read back with `.readfiglib`.

## Not here

- DXF, IGES, ASCII, PLT and GEM export need the commercial JILCOMP.
- `.MON`/`.PI3` screens and a font: one of each is in the folder above.
- Freehand sketch (mouse only), polygons and fillets (in the folder above), the text-in-a-dimension
  command (`textdim`, made nothing from a command file), radius, diameter and
  angular dimensions (folder above), the vertical font, saved views and layer names
  (kept for the session, not in the drawing).
- The 400-line limit was not pushed past 300.
