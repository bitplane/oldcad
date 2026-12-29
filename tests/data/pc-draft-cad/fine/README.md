# PC-Draft-CAD test drawings, second set

Drawn for these tests in PC-Draft-CAD 3.06g (Natural Software; DOS shareware, 1993), in DOSBox-X. They go with the drawings in `../../testdata`. The program saved every `.dwg`; only the file names were changed to small letters. None of the program's own drawings or libraries are in them.

- `NAME.dwg`: the drawing. Not AutoCAD's format.
- `NAME.lib`: the current layer's objects as a library. `NAME.cav`: CAVE, the program's text form. It loses the points of joined lines.
- `screen/NAME.png`: the program's screen (640x480) after a restart and loading `NAME.dwg`, menu and panel away, black/yellow on grey. View 1, one pixel is 4 units, top left is 14720,13024. `far.png` is zoomed out. The cross is the cursor.
- `printed/NAME.plt` (HPGL, paper `HPSF-A.CFG`) and `.wpg` (scale 4): the program's prints.
- `zig70.mac`: recorded keys written by our script, not by the program. Playing it draws `zig70`.

One unit is 1/16 inch unless said. X right, **Y down**. Positions below are absolute; in the file they are relative to the object's origin. Line style 1, width 1 unless said. The first object has no name unless said. All files open in the program; saved again they came out the same apart from memory addresses (`far` also keeps the new view; `fillmove` wasn't saved again).

## Arcs: centre 16000,13400, one arc each
First click 16160,13400, then the second click. What is stored as the start may be the second click.

| File | Key | Second click | Stored: start, angle clockwise |
|---|---|---|---|
| `arcadn` | A | 16000,13560 | 16160,13400, 90 |
| `arcaup` | A | 16000,13240 | 16000,13240, 90 |
| `arcbup` | Alt-A | 16000,13240 | 16160,13400, 270 |
| `arcbdn` | Alt-A | 16000,13560 | 16000,13560, 270 |
| `arc45dn` | A | 16100,13500 | 16160,13400, 45 |
| `arc45up` | A | 16100,13300 | 16100,13300, 45 (radius 141) |
| `arca180` | A | 15840,13400 | 15840,13400, 180 |

## Pairs
| Files | What's in them | The difference |
|---|---|---|
| `ordfwd`, `ordrev` | line 14800,13100-15000,13200; box 15100,13100-15300,13200; ellipse 15400,13100-15700,13200 | `ordrev`: each drawn from the second point to the first |
| `dldown`, `dlup` | upright double line x 15000, y 13100 to 13500, gap 64, ends 0,1 | drawn downward / upward. The files hold the same element |
| `gap64`, `gap65`, `gap67` | level double line 14800-15200 at y 13200, ends 0,0 | gap typed 4", 4.0625", 4.1875": half gaps 32, 32, 33 |
| `sc0625`, `sc1`, `sc12` | line 14800,13200-15200,13200 | drawing scale 0.0625, 1, 12 inches a unit |
| `colour1`, `colour2` | the same line | the screen colour of the drawing was changed before the second. The files are identical |
| `style1`, `style3` | double line 14800-15200 at y 13200; ellipse 15400,13200-15700,13300; bent curve 15800,13300-16100,13300 pulled to 15900,13200; level dimension 14800-15200 at y 13500, line at 13600; text `Style` size 1 at 15600,13600 | line style 1 and width 1; style 3 and width 8. The dimension is the same in both |
| `strbase`, `strtall` | object `st` at 15600,13320: box to 15700,13480; circle centre 15900,13400 radius 80; arc centre 16200,13400 from 16280,13400 to 16200,13480; ellipse 16400,13320-16600,13480 | stretched (F3 T) to twice the height |
| `zig20`, `zig70` | joined line from 14800,13600, every 32 to the right, up to y 13536 and down in turn (`zig70`: the last points stop at x 16956) | 20 points; 70 typed, which become two elements of 64 and 6 with a gap between |

## Mirrored: `mirbase`, `mirlr`, `mirtb`
Object `part` at 16000,13400. `mirlr` is `mirbase` after F3 X; `mirtb` is it after F3 Y only. In `mirbase`: arc centre 15900,13400 from 15980,13400 to 15900,13480; double lines 16100-16300 at y 13200 and 13200-13500 at x 16400, ends 0,1; bent curve 16100,13500-16300,13500 pulled to 16140,13420; box 15600,13200-15700,13260; ellipse 15600,13300-15760,13360; joined line 15600,13500; 15660,13600; 15720,13500; 15800,13560; text `Rb` at 16100,13700 turned 30; level dimension 15600-15800 at y 13700, line at 13780.

The program's mirror is uneven (see `../notes/format.md`): the joined line doesn't move, the arc keeps its clockwise angle, the dimension line stays put. The files say what the screen shows.

## Single drawings
- `layone`: object `disc` (circle centre 15000,13200, radius 100) on one layer.
- `laytwo`: the same, placed again at 15800,13200 (also layer 1), and a second layer `two` with object `mark` (line 15400,13200-15600,13200).
- `laysame`: like `layone`, then layer `two` whose object was also named `disc`: two objects of one name, the second a line 15400,13200-15600,13200.
- `textbig`: `A` size 70 at 15000,14000 (**stored 4.464**: the number wraps); `B` at 15600,13400, turn typed 400 (stored 0); `C` at 16000,13400 turned -90.
- `far`: one box, 100,100 to 32000,32000.
- `dimlen`: level dimensions of size 1 from x 15000: 16 long at y 13200 (line 13150), 160 at y 13400 (line 13450), 1600 at y 13700 (line 13750). Shown as `1.0000`, `10.0000`, `100.0000` inches (the unit and decimals aren't in the file).
- `fillorig`: object `tile` at 14800,14000 (line 0,0 to 40,40; box -40,-40 to -20,-20, from its origin); object `areas` with two areas filled with it: 15000,13200-15400,13520, and 15500,13200-15900,13520 dragged from 15900,13520 to 15500,13200.
- `fillmove`: the same with `tile` at 14820,14028. The fills look the same.
