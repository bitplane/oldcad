# GFA-DRAFT plus 3.13: one of each

Drawings made in GFA-DRAFT plus 3.13 (Kress & Nagengast, 1988), on an Atari ST in Hatari with EmuTOS 1.3 (1024k image), 4 MB, monochrome, 1 January 2027. The older, smaller set one folder up was made the same way earlier and still stands; this one adds to it.

Each drawing has `NAME.000` (the drawing), `NAME.INF` (settings, written by the program with it) and `pictures/NAME.png` (the whole screen after a restart, with the file read again). Coordinates are in mm, origin bottom left; the file holds them to 1/48 mm. Typed numbers (`MA`, `DA`, `CI`) are exact. Points set with the mouse are given as stored, which is usually 0.5 mm right of and above the grid point aimed at.

How they were saved: so that a script could do it, each file was first put on the disk as the six-byte empty level `0060 0001 0001`, then read by the program, drawn into and written back with File > Save image. Everything in the finished file is the program's own writing.

## Lines and attributes

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| EMPTY.000 | nothing: the six-byte header alone |  | png | yes |
| LBASE.000 | line (20,20)-(80,40), solid, 0.3 mm, line code 1 (typed `MA 20,20;DA 80,40`) | base of the next rows | png | yes |
| W09.000 | width 0.9 mm (`TH 0.90`) | LBASE: width; same picture | png | yes |
| W45.000 | width 4.5 mm (`TH 4.50`) | LBASE: width | png | yes |
| LONG.000 | long dashes (second line-style icon) | LBASE: style | png | yes |
| SHORT.000 | short dashes (third icon) | LBASE: style | png | yes |
| CHAIN.000 | dash-dot (fourth icon) | LBASE: style | png | yes |
| CODE2.000 | line code 2 (Preset > Lines) | LBASE: code; same picture | png | yes |
| CODE8.000 | line code 8 | LBASE: code; same picture | png | yes |
| NEG.000 | `MA 60,40;DR -40,-20`: a line from (60,40) to (20,20) | LBASE: direction and end | png | yes |
| FRAC.000 | typed (20.01,20.02)-(80.55,40.99); stored to 1/48 mm | LBASE: fractions | png | yes |
| TINY.000 | (20,20)-(20.02,20), one unit long; the picture shows a dot |  | png | yes |
| FAR.000 | `MA 0,0;DA 1000,700`: the end is stored as 1000,700 mm (48000, 33600) | large numbers | png | yes |
| NEGXY.000 | `MA -20,-10;DA 40,30` was typed; nothing was drawn | negative input is not taken | png | yes |
| POLY.000 | open polyline (20,20) (80,20) (80,50) (50,60) |  | png | yes |
| TWOSEG.000 | (20,20)-(80,40) and (20,60)-(80,60) | LBASE: a second separate line | png | yes |

## Circles, arcs, curves (all stored as chords)

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| CIRCLE.000 | `MA 60,50;CI 20`: centre mark and 36 chords in a circle group | base of the next | png | yes |
| CIRCSMAL.000 | radius 2 | CIRCLE: radius | png | yes |
| RING.000 | radii 20 and 8, same centre: two groups | CIRCLE: a second circle | png | yes |
| CITHREE.000 | `CI 50,40,20` typed: only the first number is used, giving radius 50 at the pointer, (114.5,99) | what CI does with three numbers | png | yes |
| HEXAGON.000 | circle of radius 20 with Sides to circle = 6 | CIRCLE: sides | png | yes |
| TRIANGLE.000 | the same with 3 sides | CIRCLE: sides | png | yes |
| CIRCNEG.000 | `MA 0,0;CI 20`: only the quarter inside the sheet is stored | clipping | png | yes |
| CIRCDRAG.000 | Options > Draw circle, dragged: centre (50.5,40.5), radius 20 | CIRCLE: made with the mouse | png | yes |
| ELLIPSE.000 | Draw ellipse, dragged: centre (50.5,40.5), half-axes 30 across, 15 up |  | png | yes |
| ELLTALL.000 | centre (50.5,40.5), half-axes 10 across, 30 up | ELLIPSE: axes | png | yes |
| SEGMENT.000 | Draw circle segment: centre (50.5,40.5), radius 20, quarter circle on the right from (64.65,26.35) to (64.65,54.65) | CIRCLE: a part | png | yes |
| ARC3PT.000 | Arc 3 points clicked (20,20) (50,60) (80,20): stored from (80.5,20.5) to (20.5,20.5), centre mark (50.5,29.25) |  | png | yes |
| ARCREV.000 | the same points clicked from the other end | ARC3PT: click order | png | yes |
| ARC0DEG.000 | 3-point arc (70,25) (80,40) (70,55): crosses 0 degrees; ends (70.5,25.5) and (70.5,55.5) | ARC3PT: across 0 | png | yes |
| RECTDRAG.000 | Draw rectangle, dragged: (20.5,20.5)-(80.5,50.5), its own group type | POLY: a rectangle object | png | yes |
| ROUNDED.000 | (20,60) (20,20) (80,20) with Round corners, radius 10 | the corner becomes chords round (30,30) | png | yes |
| SPLINEC.000 | spline through (20,20) (40,60) (60,20) (80,60) (100,30), Spline closed on | base of SPLINEO | png | yes |
| SPLINEO.000 | the same points, Spline closed off | SPLINEC: open | png | yes |

## Lines menu

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| CROSS.000 | (20,30)-(80,30) and (50,10)-(50,50) | base of BREAK, TRIM | png | yes |
| BREAK.000 | Break lines: both split at (50,30) | CROSS | png | yes |
| TRIM.000 | Trim lines: the right and upper parts removed | CROSS | png | yes |
| COLL.000 | (20,30)-(40,30) and (60,30)-(80,30) | base of JOIN | png | yes |
| JOIN.000 | Join lines: one line (20,30)-(80,30) | COLL | png | yes |
| LENGTH.000 | Lengthen: end moved out to (95.5,45.17) | LBASE | png | yes |
| PARALLEL.000 | Parallel: a second line (20,45)-(80,65) | LBASE | png | yes |
| TANGENT.000 | `MA 50,30;CI 15` and a tangent from (65,30) on the circle side, dragged to (95.5,60.5) | a circle plus the tangent chord | png | yes |
| GUIDEX.000 | LBASE and a "Guide lines X" line: horizontal, y 60.5, x 0 to 1310 | LBASE; guide bit set | png | yes |
| GUIDEY.000 | LBASE and a "Guide lines Y" line: vertical, x 100.5, y 0 to 1310 | LBASE; guide bit set | png | yes |

## Window operations (selection window around a flag)

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| FLAG.000 | flag: (100,60) (100,90) (125,90) (125,80) (100,80) | base of this table and the next two | png | yes |
| WDELETE.000 | Delete contents: nothing left | FLAG | png | yes |
| WMOVE.000 | Window > Move, dragged: the flag is now from (155,45) | FLAG: position | png | yes |
| WCOPY.000 | Window > Copy: original and a copy from (135,60) | FLAG: a second set of records | png | yes |
| WROT90.000 | Rotate 90 degrees (moved, original gone), from (151,10) | FLAG | png | yes |
| WROT30.000 | Rotation in degrees 30, from (107.02,34.81) | FLAG | png | yes |
| WREFY.000 | Reflect in Y-axis, from (201,60) | FLAG: mirrored left to right | png | yes |
| WREFX.000 | Reflect in X-axis, from (100,61) | FLAG: mirrored top to bottom | png | yes |
| WZOOM.000 | Zoom contents 2.00: original and a doubled copy from (159.5,49.5) | FLAG | png | yes |
| WSTRETCH.000 | Stretch/compress: original and a stretched copy | FLAG | png | yes |
| WSKEW.000 | Skew: original and a skewed copy from (102.27,60) | FLAG | png | yes |

## Image menu (on a flag (20,20) (20,50) (45,50) (45,40) (20,40))

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| IMOVE.000 | Move image 10,10: flag from (30,30) |  | png | yes |
| IZOOM.000 | Zoom image 2.00: flag from (40,40), twice the size | IMOVE | png | yes |
| IROT90.000 | Rotate 90 degrees: x words wrap (1290 mm = -75.33 signed), so off the sheet; the picture is blank | negative numbers | png | yes |
| IDELETE.000 | Delete image: header only |  | png | yes |

## Text (one record per character, none for a space)

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| TXT.000 | `cad 313` typed in EDIT mode at (20,40), set 1, size 5 | base of the next | png | yes |
| TXT15.000 | size 1.5 | TXT: size | png | yes |
| TXT35.000 | size 3.5 | TXT: size | png | yes |
| TXT10.000 | size 10 | TXT: size | png | yes |
| TXTSIZES.000 | `A1`..`A8` in the eight sizes 1.5, 2.5, 3.5, 5, 7, 10, 14, 20; set 2 | size bits | png | yes |
| TXTSET2.000 | character set 2 | TXT: set | png | yes |
| TXTSET3.000 | character set 3 (the disk's CHARSET.ASC): every letter is stored as a symbol group `C_.SYM`, `A_.SYM`, ... | TXT: becomes line work | png | yes |
| TXTR90.000 | turned 90, at (60,40) | TXT: rotation | png | yes |
| TXTMIR.000 | reflected, at (60,40) | TXT: mirror bit | png | yes |
| TXTSIGNS.000 | typed ``!"#$%&'()*+,.-/:;<=>?@[\]^_`` at (20,60); the `_` arrived as `?` (the emulated keyboard) | signs | png | yes |
| TXTTYPED.000 | `AaBbZz 0123456789` typed at (20,60) | upper and lower case | png | yes |
| TXTLINES.000 | `first`, Return, `second`: two lines | several lines | png | yes |
| TXTCTRL.000 | Ctrl-A to Ctrl-N: codes 224-229, 232-235, 237 | codes above 127 | png | yes |
| TXTLONG.000 | `ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789` from (5,40) | long text | png | yes |
| ENTRY.000 | Options > Entries, `R100AB` and `470Kcd` (the dialog's offered R100 and 470K with ab, cd typed after), constant, set 2, size 14, from (40.5,60.5); group type 5 | an entry | png | yes |

## Dimensions

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| DIMH.000 | rectangle (20,20)-(80,50) dimensioned side to side, arrows, 1 decimal: ` 60.0`; size 14 | base of the next | png | yes |
| DIMD0.000 | 0 decimals: `  60` | DIMH: decimals | png | yes |
| DIMD3.000 | 3 decimals: ` 60.000`; figure in size 5 | DIMH: decimals and size | png | yes |
| DIMCROSS.000 | line ends: cross | DIMH: ends | png | yes |
| DIMNONE.000 | line ends: none | DIMH: ends | png | yes |
| DIMVERT.000 | dimensioned bottom to top: ` 30.0`, turned 90 | DIMH: direction | png | yes |
| DIMMAN.000 | Manual entry on: dimension line and arrows, no figure appeared | DIMH: figure | png | yes |

## Hatching (lines of width 0 in a group of type 1)

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| HATCH.000 | rectangle (20,20)-(80,50), one direction, 45 degrees, spacing 5 | base of the next | png | yes |
| HATCHANG.000 | 30 degrees | HATCH: angle | png | yes |
| HATCHSPC.000 | spacing 2 | HATCH: spacing | png | yes |
| HATCHX.000 | both directions (1+2), 45 and -45 | HATCH: double | png | yes |
| HATCHHOL.000 | rectangle (20,20)-(80,50) with an inner rectangle (40,28)-(60,42): the hatch runs across the inner one too | HATCH: a hole | png | yes |
| HATCHCIR.000 | `MA 50,40;CI 20` hatched | HATCH: curved outline | png | yes |

## Units and scale (the file is in millimetres on paper)

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| SCALE10.000 | Input scale 1:10, typed `MA 200,200;DA 800,400`: byte for byte LBASE | LBASE: nothing; the scale is only in the .INF | png | yes |
| UNITINCH.000 | unit INCH, typed `MA 1,1;DA 3,2`: stored as (25.40,25.40)-(76.21,50.79) mm | units | png | yes |

## Symbols

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| FLAG.SYM | Symbols > Store symbol round FLAG; points from the window corner, (4.5,4.5) up | the library file itself; opened by loading it in the rows below | SYM1 | yes, loaded |
| SYM1.000 | FLAG.SYM loaded into an empty drawing: one group `FLAG.SYM`, from (65,65) |  | png | yes |
| SYM2.000 | loaded twice, from (45,65) and (125,65) | SYM1: a second group | png | yes |
| SYMMOVE.000 | placed, then a window round it, Rotate 90 degrees and a drag: moved to (165,55) but NOT turned | SYM1: only the points | png | yes |

## Mixed and large

| File | Contents | Pair of / differs in | Picture | Opened again |
| --- | --- | --- | --- | --- |
| MIX.000 | frame (10,10)-(130,80), circle r 12 at (35,55), 0.9 line, dashed line, `mix 313` at (60,65), 3-point arc, FLAG.SYM |  | png | yes |
| MANY.000 | 24 circles of radius 5 in 8 rows of 3 (961 records, 5766 bytes) | size | png | yes |

## Pictures that come out the same

LBASE, W09, CODE2, CODE8 and SCALE10 (a 0.9 line and the line codes are not shown on screen); CROSS and BREAK (a split line looks whole); TXT and TXTSET2 (the second set looks like the first at this size); ARC3PT and ARCREV (the same arc); EMPTY, IDELETE, WDELETE, NEGXY (nothing in them) and IROT90 (off the sheet). The files of each group differ, except the four empty ones and LBASE with SCALE10.

## Check

`../../read_gfa_draft.py` reads all of them; no record is left unrecognised. The 25 drawings with typed lines give the typed numbers to 1/48 mm. All were read back by the program after a restart, and the name in the Read image box was checked for each.

## Not here, and why

- Layers: a level is a file of its own; STACK.000/.001 one folder up is the two-level case.
- Printer, plotter, HPGL, GEM metafile and macro files: RECT.PRN, RECT.PLT, RECT.GEM and CMDLINE.MAC one folder up and nest-box-front; none were made again for these drawings.
- DXF: the disk's exporter is a separate program that did not start (see the guide).
- Rotated, mirrored or scaled symbols: a window operation on a lone symbol moved it without turning it.
- `CP text` in command mode raised a GEM "Write error" box here, so text was typed in EDIT mode.
- Perpendicular, Angle to a line, Construction lines, Draw ellipse segment, Skew/Stretch of text: not drawn.
