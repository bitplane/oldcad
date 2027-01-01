# Finer test drawings, GFA Draft 2.0 (French, Atari ST, 1986; Kress & Nagengast / GFA Systemtechnik, distributed by Micro Application)

82 drawings and symbols, made in the program itself on a monochrome ST (Hatari v2.6.1, EmuTOS 1.4) with the mouse and keyboard. The program has one format of its own (drawings without extension, symbols `.SYM`) and writes no export such as DXF. Its printer and plotter output is not repeated here (see `../HATCH_NECP6.prn`): the serial HP-GL route left an empty file.

Each file was opened again through the program's own file selector after a restart and pictured (`pictures/NAME.png`, 640 x 400; 4 pixels a mm, y mm = (376 - pixel)/4, x mm = (pixel - 1)/4; the two full-screen lines are the cross-hair). A `.SYM` picture shows the symbol as Charger symbole presents it, before it is placed. Wide lines look thin: Montrer épaisseur ligne is off.

Coordinates below are millimetres from the bottom left, as typed (clicked); radii are read from the files, since circles are sized by dragging. Line width 0.3 and solid unless said. Bytes beyond the used words (header, offset 2) are left over from earlier drawings. Read them with `../../notes/tools/read_gfa20.py`; the format is in `../../notes/format.md`.

The first, plainer set is in `..` (line types 2-4, rectangle, polygon, ellipse, segments, corner, cross hatching, mirror, rotation, stretch, distortion, trimming).

## Start and single lines

| File | What is in it | Pair, and what differs | Picture | Opened again |
|---|---|---|---|---|
| EMPTY | nothing: the one record `0001 0000 0000` that Effacer image leaves |  | png | yes |
| LONEMOVE | one left click at (100,45), then right button: a single move record | EMPTY: where the move points | png | yes |
| NLINE | one line (10,20)-(60,40), solid, width 0.3 | base of the next ones | png | yes |
| NREV | the same line drawn from (60,40) to (10,20) | NLINE: order of the two ends | png | yes |
| WID06 | width 0.6 | NLINE: width | png | yes |
| WID45 | width 4.5, the largest | NLINE: width | png | yes |
| W15T4 | width 1.5 and line type dash-dot | NLINE: width and type | png | yes |
| LPROPE | Sélectionner ligne: *électr.* | NLINE: top digit of the code (1) | png | yes |
| LPROPA | Sélectionner ligne: *autres* | NLINE: top digit (2) | png | yes |
| PLANCOL | layer 1's colour (Image > Couleurs des plans) set to 2 before drawing | NLINE: nothing in the records | png | yes |
| TWOSEG | (10,20)-(60,40) and (10,50)-(60,50), drawn separately | NLINE: a second move and draw | png | yes |
| CORNERS | (0,0)-(150,85), nearly the whole start view |  | png | yes |
| SNAPOFF | (10,20)-(60,40), then a new line from (61,41) to (90,20) | SNAPON | png | yes |
| SNAPON | the same clicks with Ajuster extrémités on: the second line starts at (60,40) | SNAPOFF: the snapped point | png | yes |
| XLINES | (20,40)-(80,40) and (50,20)-(50,60), crossing |  | png | yes |

## Shapes

| File | What is in it | Pair, and what differs | Picture | Opened again |
|---|---|---|---|---|
| CIRC4 | circle, centre (40,50), radius 4.00, 36 draws | CIRC8: radius | png | yes |
| CIRC8 | circle, centre (40,50), radius 8.75 | base of CIRCT2, RING | png | yes |
| CIRCT2 | circle, centre (40,50), radius 8.75, line type 2 | CIRC8: type | png | yes |
| RING | two circles, centre (40,50), radius 9.5 and 5 | CIRC8: a second circle inside | png | yes |
| ELLTALL | ellipse, centre (60,45), half axes 10 across, 30 up |  | png | yes |
| ARCFWD | three-point arc clicked (20,40), (40,60), (60,40): half circle, radius 20 | ARCREV: click order, files identical | png | yes |
| ARCREV | the same three points clicked from the right end | ARCFWD: identical (the program puts the arc in one direction) | png | yes |
| SEG330 | circle segment, centre (50,45), radius 11.5, clockwise from 96 to 135 degrees (321 degrees, across 0) |  | png | yes |
| SEG35 | circle segment, centre (50,45), radius 11.25, clockwise from 115 to 82 degrees (33 degrees) | SEG330: angles | png | yes |
| RECTB | rectangle 30,30 to 70,55 as a closed line of 4 sides | base of hatching, dimensions, IZOOM2 | png | yes |
| NESTED | rectangle 30,30 to 70,55 with (42,37)-(58,48) inside | RECTB: a second rectangle | png | yes |
| LSHAPE | closed outline (20,20) (80,20) (80,40) (50,40) (50,70) (20,70) | base of HATL | png | yes |
| CBASE | lines (10,30)-(40,30)-(40,60) | CR10 | png | yes |
| CR10 | CBASE with Arrondir angle, radius 10 | CBASE: the corner | png | yes |

## Hatching

| File | What is in it | Pair, and what differs | Picture | Opened again |
|---|---|---|---|---|
| HAT45 | RECTB hatched at 45 degrees, 3.0 mm apart, one direction (second box cancelled) | RECTB | png | yes |
| HAT0F | RECTB hatched at 0 degrees, 1.5 mm apart | HAT45: angle and spacing | png | yes |
| HATL | LSHAPE hatched at 45 degrees, 3.0 mm | LSHAPE | png | yes |

## Dimensions (on RECTB, dimension line at y 42, figure at 50,52 unless said)

| File | What is in it | Pair, and what differs | Picture | Opened again |
|---|---|---|---|---|
| DIMARR | arrows, 0 decimals: figure 40 | base of the next | png | yes |
| DIMTIR | stroke ends (*Tiret*) | DIMARR: the end marks | png | yes |
| DIMNONE | no end marks (*Aucune*) | DIMARR: the end marks | png | yes |
| DIMVERT | vertical dimension of the 25 mm side, 1 decimal, figure at (66,45): 25.0, written turned | DIMARR: direction, decimals | png | yes |
| DIMSC10 | scale 1:10, 0 decimals: figure 0 (the status line counts in m, and 0.4 m rounds to 0) | DIMARR: figure only | png | yes |
| DIMSC103 | scale 1:10, 3 decimals: figure 0.400 | DIMSC10: decimals | png | yes |
| DIMINCH | unit Inch/10, 3 decimals: figure 20.000 for the same 40 mm | DIMARR: figure only | png | yes |
| LDCOTE | RECTB with one Ligne de cote helper line at y 40, from x 20 to 30 | RECTB | png | yes |
| SCALE10 | RECTB drawn with Echelle 1:10 | RECTB: nothing in the records | png | yes |
| INCHRECT | RECTB drawn with the unit set to Inch/10 | RECTB: nothing in the records | png | yes |

## Text (typed at the point given, which is the lower left of the first character)

| File | What is in it | Pair, and what differs | Picture | Opened again |
|---|---|---|---|---|
| TXT | "AB" at (20,40) | base of the next | png | yes |
| TXT14 | size 1/4 | TXT: size | png | yes |
| TXT13 | size 1/3 | TXT: size | png | yes |
| TXT12 | size 1/2 | TXT: size | png | yes |
| TXT2 | size 2 | TXT: size | png | yes |
| TXT3 | size 3 | TXT: size | png | yes |
| TXT4 | size 4 | TXT: size | png | yes |
| TXTR90 | "AB" at (60,40), turned 90 | TXT: turn and place | png | yes |
| TXTR180 | at (60,40), turned 180 | TXTR90: turn | png | yes |
| TXTR270 | at (60,40), turned 270 | TXTR90: turn | png | yes |
| TXTMIR | mirrored character set, at (20,40): B lies left of A | TXT: bit 12 | png | yes |
| TXT2ND | second character set | TXT: bit 9 | png | yes |
| TXTALPHA | a-z at (10,60), A-Z at (10,50), 0-9 at (10,40) |  | png | yes |
| TXTSIGNS | `.,;:!?+-*/=()<>` at (10,60); `"#$%&@[]{}`, backslash, vertical bar, `^_~` and a backquote at (10,50) |  | png | yes |
| TXTCTRL | Control-A to Control-N at (10,40): codes 224-229 and 232-237 (Control-G and Control-H gave nothing) |  | png | yes |
| TXTSPC | "A B  C   D" at (10,40): four records, no spaces |  | png | yes |
| TXTLONG | a 57-letter sentence (spaces not counted) at (10,40), longer than the view: the last characters all at x 151 |  | png | yes |

## Window operations (base: lines (30,30)-(50,30)-(50,45) and "F" at (34,36), window 25,25 to 55,50)

| File | What is in it | Pair, and what differs | Picture | Opened again |
|---|---|---|---|---|
| WBASE | the base |  | png | yes |
| WMOVE | Déplacer: moved by +54.75, +22.5 | WBASE: old moves stay, new records follow | png | yes |
| WCOPY | Copier: a copy +54.75, +22.5 | WBASE: records appended | png | yes |
| WMIRV | Symétrie/verticale, in place | WBASE: text gets the mirror bit | png | yes |
| WMIRH | Symétrie/horizontale, in place | WBASE: mirror bit and turn 180 | png | yes |
| WROT90 | Rotation 90 degrés, then dragged down into view | WBASE: turn 90 | png | yes |
| WROT30 | Rotation (en degrés) 30; left at the top of the view, partly above it | WBASE: lines turned, text not | png | yes |
| WZOOM2 | Zoom contenu 2.00: now (35,35)-(75,35)-(75,65), F at (43,47) | WBASE: coordinates and text size | png | yes |
| WERASE | (20,40)-(80,40) and a second line, the second then removed with Effacer contenu | N=9, M=15: erased line still behind N | png | yes |

## Whole picture (menu Image)

| File | What is in it | Pair, and what differs | Picture | Opened again |
|---|---|---|---|---|
| IZOOM2 | RECTB, then Zoom image complète 2.00: 60,60 to 140,110, partly out of view | RECTB: coordinates doubled | png | yes |
| IMOVE | WBASE, then Déplacer X 40, Y 20 | WBASE: coordinates | png | yes |
| INEG | WBASE, then Déplacer X -40, Y -40: negative coordinates, mostly out of view | IMOVE: signed words | png | yes |
| IROT90 | WBASE, then Rotation 90 degrés: x' = 660 - y, y' = x. Out of view, so the picture is blank | WBASE | png | yes |

## Symbols (SFIG = the window lines (30,30)-(50,30)-(50,45) and "F" saved with Sauvegarder symbole)

| File | What is in it | Pair, and what differs | Picture | Opened again |
|---|---|---|---|---|
| SFIG.SYM | the symbol file itself: points from (5,5), the window's corner being 0,0 |  | png | yes |
| SYMONE | SFIG.SYM loaded into an empty drawing and dropped at (55,40): lines from (60,45) |  | png | yes |
| SYMTWO | two of them, the second from (100,65) | SYMONE: a second group | png | yes |
| SYMROT | one, then turned 90 degrees with a window | SYMONE: turn | png | yes |
| SYMMIR | one, then Symétrie/verticale | SYMONE: mirrored | png | yes |
| SNEST.SYM | a symbol that holds SFIG (a group inside a group) and a circle of radius 6 |  | png | yes |
| SYMNEST | SNEST.SYM loaded into an empty drawing |  | png | yes |
| SYMCHAIR | the disk's library symbol CHAISE.SYM (a chair) placed once: codes `1113`/`1111` | SYMONE: a library symbol | png | yes |

## More than one thing

| File | What is in it | Pair, and what differs | Picture | Opened again |
|---|---|---|---|---|
| MANY | 12 circles on a grid (x 20, 45, 70, 95; y 20, 45, 70), radius about 8: 445 records, 3072 bytes |  | png | yes |
| MIX | frame, circle, dashed line, line 0.9 wide, text "MIX 123", arc, the symbol SFIG |  | png | yes |

## Pictures that are the same

EMPTY, LONEMOVE and IROT90 are blank (nothing drawn; out of view). ARCFWD and ARCREV are identical files. RECTB, SCALE10 and INCHRECT have the same records (scale and unit are not stored). NLINE, NREV, WID06, WID45, LPROPE, LPROPA and PLANCOL look alike: direction, width (with Montrer épaisseur off), line property and pen colour do not show on screen.

## What is not here

- Two decimals in a dimension: the button *2* does not close its box, and Return then gives 0 decimals.
- A deleted line from Lignes > Couper ligne: the line left the screen, but the saved file still held it (two tries).
- Direction préférent. (the program moves the pointer itself, which the automated driving could not follow), Perpendiculaire/droite, Angle/droites.
- A hatched shape with a hole: *cont* led to *Polygone incréable*.
- Layers: each is its own drawing file, and no file with anything layer-specific came out.
- A `.SYM` of the disk's libraries (only the drawing that uses one, SYMCHAIR).
- Programs' other kinds of object do not exist here: no fill, no spline, no point, no attribute, no 3D.
