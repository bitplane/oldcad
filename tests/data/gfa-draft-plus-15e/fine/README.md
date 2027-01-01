# GFA-DRAFT plus 1.5E: one of each

77 drawings and 2 symbol files, made in GFA-DRAFT plus 1.5E (Kress & Nagengast, 1987) on an Atari ST in Hatari 2.6.1 with EmuTOS 1.3, mono, 1 January 2027. The plainer first set is in `../`.

Each drawing has `NAME.000` (the drawing), `NAME.INF` (settings, as saved), `NAME.plt` (the program's own HP-GL plot to disc, made after reopening; 40 units per mm) and `pictures/NAME.png`. **All were opened again** after a restart; the pictures are of that. Line widths are switched on only for the pictures of W09, W45 and MIX.

Millimetres at input scale 1:1, origin bottom left. Commands were typed, so their numbers are exact; points set with the mouse are given as the file holds them. The reader is `../../notes/tools/read_gfa15.py`: it leaves no record unknown, and all 1494 drawn segments that lie on the sheet are also in the plots.

## Lines and styles

| File | Contents | Pair of / differs in |
| --- | --- | --- |
| LBASE | line (20,20)-(80,40), 0.3 mm solid, linecode 1 | base of the next rows |
| W09 | width 0.9 (`TH 0.90`) | LBASE: width |
| W45 | width 4.5 (`TH 4.50`), the maximum | LBASE: width |
| STY3 | third line style, long dashes | LBASE: style |
| STY4 | fourth line style, dash-dot | LBASE: style |
| CODE5 | Linecode 5 (looks the same on screen; bits 12-14 of the words) | LBASE: linecode |
| POLY | open polyline (20,20)-(80,20)-(80,50)-(50,60) |  |
| NEG | `MA 60,40;DR -40,-20`: one line from (60,40) to (20,20). `MA -20,-10` is refused ("Object would leave drawing area") |  |
| FAR | `MA 0,0;DA 1000,700`: the end is past 658 mm and wraps to (-365.33,-665.33) in the file; the program still plots toward (1000,700) |  |
| FRAC | (20.01,20.02)-(80.55,40.99): stored to 1/48 mm as (20,20.021)-(80.542,41) | LBASE |
| TINY | (20,20)-(20.02,20): one unit long |  |
| SCALE10 | input scale 1:10, `MA 0.2,0.2;DA 0.8,0.4` (metres): stored as LBASE, scale only in `.INF` | LBASE: scale |
| INCH | inch mode, `MA 10,10;DA 30,20` (tenths of an inch): stored and plotted as (20,20)-(60,40) mm | LBASE: units |

## Circles, arcs, corners

| File | Contents | Pair of / differs in |
| --- | --- | --- |
| HEX | `CI 50,40,20` with 6 corner points: circle group | ../CIRCLE (36 sides): sides |
| TRI | the same with 3 corner points | HEX: sides |
| CIRNEG | `CI 0,0,20`: a quarter circle showed while typing, but the file holds it about 685 mm away, so nothing shows when reopened. One try |  |
| ARCREV | 3-point arc clicked (80,20), (50,60), (20,20); ends are stored 1 mm right of and below the round numbers | ../ARC3: direction |
| ARC0 | 3-point arc clicked (70,25), (80,40), (70,55): crosses 0 degrees; stored from (71,54) to (71,24) |  |
| SEG0 | circle segment, centre (50,40), radius 20, from -45 clockwise to +45 degrees (gap across 0); chords only | ../SEGMENT |
| ROUND | (20,60)-(20,20)-(80,20) with the corner rounded, radius 10 |  |

## Lines menu

| File | Contents | Pair of / differs in |
| --- | --- | --- |
| CROSS | (20,30)-(80,30) and (50,10)-(50,50) | base |
| BREAK | Break lines: both split at (50,30) | CROSS |
| TRIM | Trim lines: the right and upper parts cut off | CROSS |
| COLL | (20,30)-(40,30) and (60,30)-(80,30) | base |
| JOIN | Join lines on COLL: leaves one pair with nonsense coordinates; nothing shows | COLL |
| LENGTH | Lengthen on LBASE: end moved to (96,45.33) | LBASE |
| PARAL | Parallel: a copy of LBASE from (20,40) to (80,60) | LBASE |
| TANG | `CI 50,30,15` and a tangent from (96,59) to (61.19,20.02) |  |
| GUIDEX | LBASE and a guide line x at y=59 (`8001`/`8003` records) | LBASE |
| GUIDEY | LBASE and a guide line y at x=101 | LBASE |

## Window menu (the window takes the whole flag)

| File | Contents | Pair of / differs in |
| --- | --- | --- |
| FLAG | flag: lines (20,20)-(20,50)-(45,50)-(45,40)-(20,40) | base; FLAG.sym stored from it |
| WDEL | Delete contents: nothing shows; one move record stays | FLAG |
| WMOVE | dragged with Move: now from (75,35) | FLAG |
| WCOPY | dragged with Copy: original and a copy from (75,35) | FLAG |
| WROT90 | Rotate 90 degrees: lands at the pointer, from (83.5,79), partly above the view | FLAG |
| WROT30 | Rotation in degrees 30, from (68.5,75), mostly above the view | FLAG |
| WREFY | Reflect in y-axis: from (41,14) | FLAG |
| WREFX | Reflect in x-axis: from (16,44) | FLAG |
| WZOOM | Zoom contents 2.00: from (16,14), twice the size | FLAG |
| WSTRET | Stretch: wider, (16,19)-(68.85,44.17) | FLAG |
| WSKEW | Skew: top slid right | FLAG |

## Image menu

| File | Contents | Pair of / differs in |
| --- | --- | --- |
| IMOVE | Move image 10,10 | FLAG |
| IZOOM | Zoom image 2.00 (about the zero point) | FLAG |
| IROT | Rotate 90 degrees: turned to x=-141..-111, off the sheet, so the picture is blank | FLAG |
| IDELETE | flag drawn, then Delete image: header only (count 1) | ../BLANK |

## Text (`MA 20,20;CP cad 15E` unless said)

| File | Contents | Pair of / differs in |
| --- | --- | --- |
| TBASE | set 1, size 1.75, upright | base |
| TSET2 | character set 2 | TBASE: set |
| TSET3 | character set 3 (the disk's USRCHR). Same first words as TR270; only the positions differ | TBASE: set |
| TR90 | rotated 90 | TBASE: rotation |
| TR180 | rotated 180 | TBASE: rotation |
| TR270 | rotated 270 | TBASE: rotation |
| TREFL | reflected | TBASE: mirror |
| TSIZES | `A1`..`A8` in the eight sizes 1.25 to 14, at x=10, 27, .. 129, y=30 |  |
| TLONG | `CP ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789` |  |
| TPUNCT | punctuation typed in EDIT mode at (20,40); stored: ``!"#$%&'()*+,/./:;<=>?@[\]^?`` (the emulator's keyboard turned - into / and _ into ?) |  |
| TACC | Ctrl-A to Ctrl-N in EDIT mode: codes 224-229 and 232-237 (no record for Ctrl-G or Ctrl-H) |  |
| TLINES | `first`, Return, `second` in EDIT mode: one line, Return is character 236; no end record |  |
| ENTRY2 | Options > Entries, two lines `AB` / `cd`, constant, placed near (30,40) | ../ENTRY |

## Dimensions and hatching

| File | Contents | Pair of / differs in |
| --- | --- | --- |
| DBASE | rectangle (20,20)-(80,50), dimension between the left and right sides: line at y=37, arrows, figure " 60" from (52,13) (text records in a "length" group) | base |
| D2DEC | 2 decimal places: " 60.00" | DBASE: decimals |
| DCROSS | ends: cross | DBASE: ends |
| DNONE | ends: none | DBASE: ends |
| DMAN | Manual entry On: dimension line and arrows, no figure (none appeared) | DBASE |
| DVERT | rectangle (20,20)-(80,50) dimensioned bottom to top, figure " 30" turned, at x=93 |  |
| HSGL | rectangle (20,20)-(80,50), Single hatch 45 degrees, spacing 3 | ../HATCHED (double): single |
| HANG | Double, 30 and -60 degrees, spacing 3 | ../HATCHED: angles |
| HSPC | Double, 45 spacing 1 and -45 spacing 5 | ../HATCHED: spacing |
| HHOLE | rectangle (20,20)-(80,50) with an inner rectangle (40,28)-(60,42), double 45/-45: the hatch ignores the inner one |  |
| HCIRC | `CI 50,40,20` hatched, double 45/-45 |  |

## Symbols (FLAG.sym: the flag, points measured from the stored window corner)

| File | Contents | Pair of / differs in |
| --- | --- | --- |
| SYM1 | FLAG.sym placed once; flag from (45,35) | base |
| SYM2 | placed twice, from (25,25) and (85,45) | SYM1 |
| SYMROT | placed, then window Rotate 90: same place as WROT90, group kept | SYM1 |
| SYMMIR | placed, then Reflect in y-axis | SYM1 |
| SYMZOOM | placed, then Zoom contents 1.5 (no uneven scaling: Stretch on a placed symbol said "Object would leave drawing area") | SYM1 |
| SYMNEST | NEST.sym placed: a symbol holding FLAG.sym and a line |  |

## Several things

| File | Contents | Pair of / differs in |
| --- | --- | --- |
| MIX | frame, circle, thick line, dashed line, 3-point arc, `CP GFA 1.5E MIX`, FLAG.sym |  |
| MANY | 24 `CI` circles of radius 5 (961 records, 2 blocks) |  |

## Identical pictures

IDELETE and JOIN both show an empty sheet; SYMROT and WROT90 show the same flag (one is a symbol group, one plain lines).

## Not here

- DXF or other exchange formats: the program has none. A printer dump (`.PRN`) and levels are in `../`.
- Ellipse, ellipse segment, rectangle tool, perpendicular, angle, construction lines: in `../`.
- Command macros (`.MAC`), function-key symbols, level colours and plotting settings other than the defaults.
- Splines, fills, colours, 3D: the program has none.
