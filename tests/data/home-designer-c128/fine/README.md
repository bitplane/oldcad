# Home Designer 2.4 (Commodore 128) test drawings: one of each

Program by James R. Kendall, 1987, supplied by BRIWALL. SEQ files as the program wrote them on a 1541 disk, copied off with c1541. Drawings were saved with `FIL`; the `text-*` files are library files written by the program's `TMERG`, which has the same format. The program writes no other format (no DXF, export or older version). No names or paths inside. Format: `../../notes/format.md`; reader and check: `../../notes/tools/hd_read.py`, `hd_check.py`.

Made in VICE 3.9 x128 with the first-issue C128 ROMs (`../../notes/how-to.md`). One start of the editor, `NEW`, one `LOA`, and from then on `NEW`, draw, `FIL` as often as wanted. Points were placed with the joystick crosshair; coordinates are feet from the lower left and land within .001 ft of the figures below unless said. Sheet: 22 x 16 ft.

Pictures in `pictures/`: `NAME.drawn.png` is the screen after `REP`, **before** saving. `NAME.png` is the file opened again (fresh start, `NEW`, `LOA NAME`, `REP`). Only 6 files were opened again: a start and load took 2-3 minutes each on the loaded computer.

| File | What is in it | Pair / differs | Opened again | Picture |
|---|---|---|---|---|
| `lay1.seq` | one line on layer 1, (4,12)-(12,12) | base of the layer chain | no | `lay1.drawn.png` |
| `lay12.seq` | + line on layer 2 at y = 10 | lay1: one line more, on layer 2 | no | `lay12.drawn.png` |
| `lay123.seq` | + line on layer 3 at y = 8 | lay12 | no | `lay123.drawn.png` |
| `lay1234.seq` | + line on layer 4 at y = 6 | lay123 | no | `lay1234.drawn.png` |
| `lay12345.seq` | + line on layer 5 at y = 4: one line on each layer | lay1234 | no | `lay12345.drawn.png` |
| `lay-exc3.seq` | lay12345 with layer 3 hidden by `EXC 3` before saving. Byte for byte the same file: hidden layers are not stored (so reopened it shows all five) | lay12345: identical | no | `lay-exc3.drawn.png` |
| `lay-new2.seq` | lay12345 after `NEW LAY 2`: the line on layer 2 is gone from the file | lay12345: one line fewer | yes | `lay-new2.png` |
| `lay3-only.seq` | one line on layer 3, (4,12)-(12,12) | lay1: layer | no | `lay3-only.drawn.png` |
| `box-base.seq` | box (4,4)-(12,10) on layer 1 | base of the boxes | no | `box-base.drawn.png` |
| `box-reversed.seq` | the same box picked from its top right corner first. Identical file | box-base: identical | no | `box-reversed.drawn.png` |
| `box-layer2.seq` | the same box on layer 2 | box-base: layer | no | `box-layer2.drawn.png` |
| `box-moved.seq` | box-base moved by (+4,+2) with `TRA` | box-base: position | no | `box-moved.drawn.png` |
| `box-copy.seq` | box-base and a copy 8 ft to the right (`TRA COPY`) | box-base: one box more | no | `box-copy.drawn.png` |
| `box-rot45.seq` | box-base turned 45 degrees about its centre (`ROT 45`) | box-base: rotation field 785 | no | `box-rot45.drawn.png` |
| `box-rot90.seq` | turned 90 degrees about its centre | box-base: rotation field 1570 | no | `box-rot90.drawn.png` |
| `box-rot30c.seq` | turned 30 degrees about its lower left corner (4,4) | box-base: rotation and centre | yes | `box-rot30c.png` |
| `box-mirrored.seq` | box-base mirrored about the vertical line x = 12 (`MIR`). The program draws this record as its bottom edge only, before saving and after reopening | box-base: centre and start/stop angles | yes | `box-mirrored.png` |
| `box-tall.seq` | box (4,2)-(8,14), taller than wide: stored with the radii swapped and rotation 90 | box-base: shape | no | `box-tall.drawn.png` |
| `box-square.seq` | box (4,4)-(8,8) | box-base: width | no | `box-square.drawn.png` |
| `box-tiny.seq` | box one screen pixel each way, at (4,4)-(4.09,4.11) | box-base: size | no | `box-tiny.drawn.png` |
| `arc-base.seq` | arc, centre (8,8), radius 4, 0 to 180 degrees (picked right, top, left) | base of the arcs | no | `arc-base.drawn.png` |
| `arc-reversed.seq` | picked left, top, right: 180 to 360 degrees, the lower half | arc-base: pick order | no | `arc-reversed.drawn.png` |
| `arc-across0.seq` | 270 to 90 degrees, across 0 (stop is stored as 450) | arc-base: angles | no | `arc-across0.drawn.png` |
| `arc-quarter.seq` | 0 to 90 degrees | arc-base: angles. Picked a pixel off the circle: centre 7.94, radius 4.06 | no | `arc-quarter.drawn.png` |
| `arc-3quarters.seq` | 90 to 360 degrees | arc-base: angles | no | `arc-3quarters.drawn.png` |
| `arc-moved.seq` | arc-base moved by (+1.16,+3.22) with `TRA` | arc-base: centre | no | `arc-moved.drawn.png` |
| `arc-copy.seq` | arc-base and a copy 6.11 ft below (`TRA COPY`) | arc-base: one arc more | yes | `arc-copy.png` |
| `arc-rot90.seq` | arc-base turned 90 degrees about its centre: start and stop change, the rotation field stays 0 | arc-base: angles | no | `arc-rot90.drawn.png` |
| `arc-mirrored-h.seq` | arc-base mirrored about the horizontal line y = 8 | arc-base: angles | no | `arc-mirrored-h.drawn.png` |
| `arc-mirrored-v.seq` | quarter arc (0 to 90) mirrored about a vertical line through its 45 degree point: 90 to 180 | arc-quarter: angles | no | `arc-mirrored-v.drawn.png` |
| `arc-layer2.seq` | arc-base on layer 2 | arc-base: layer | no | `arc-layer2.drawn.png` |
| `arc-sides8.seq` | arc-base drawn after `SEL CIR 8`. Identical file: the side count of arcs is not stored (the picture is coarser before reopening only) | arc-base: identical | no | `arc-sides8.drawn.png` |
| `arc-flat.seq` | flat arc through three points near the bottom edge: centre (10.67,-27.95), radius 31.51. Negative and large numbers | arc-base | yes | `arc-flat.png` |
| `len-half.seq` | `INS LIN HOR LEN .5` from (8,8) | len-001: length | no | `len-half.drawn.png` |
| `len-3p25.seq` | `INS LIN VER LEN 3.25` from (8.09,4) |  | no | `len-3p25.drawn.png` |
| `len-001.seq` | `INS LIN HOR LEN .001` from (8,8): the ends differ by 1 in the file | len-half: length | no | `len-001.drawn.png` |
| `len100-right.seq` | `INS LIN HOR LEN 100` from (4,8): cut off at x = 22, the edge of the drawing | len100-up: direction | no | `len100-right.drawn.png` |
| `len100-up.seq` | `INS LIN VER LEN 100` from (8,4): cut off at y = 16 |  | no | `len100-up.drawn.png` |
| `len3-left.seq` | `LEN 3` drawn leftwards from (12,8): stored from x = 9 to 12, not in the order drawn |  | no | `len3-left.drawn.png` |
| `len3-down.seq` | `LEN 3` drawn downwards from (8,10): stored from y = 7 to 10 |  | no | `len3-down.drawn.png` |
| `moved-off-left.seq` | line (4,8)-(8,8) moved about 6 ft left with `TRA`, partly off the drawing: cut off at x = 0 |  | no | `moved-off-left.drawn.png` |
| `point.seq` | a line from a point to itself: no line is stored, though the flag says lines | empty: flag 1 and five counts | no | `point.drawn.png` |
| `three-pairs.seq` | one `INS LIN` with three pairs: (4,12)-(8,10); (16,6)-(12,4), picked right to left, stored left first; (8,2)-(8,14) |  | no | `three-pairs.drawn.png` |
| `mixed.seq` | line (4,12)-(16,12) layer 1; box (4,2)-(8,6) layer 2; arc centre (14,6) radius 2, upper half, layer 3; line (17.78,2)-(17.78,14) layer 4 |  | yes | `mixed.png` |
| `empty.seq` | `NEW` then `FIL`: the file holds only a 0 |  | no | `empty.drawn.png` |
| `line-topfirst.seq` | vertical line picked from the top (8,12) down to (8,4): stored lower end first | three-pairs | no | `line-topfirst.drawn.png` |
| `text-chars.seq` | text library file written by `TMERG`: line 1 punctuation `!"#$%&'()*+,-./0123456789:;<=>?@[]`, line 2 the alphabet; letters .1", spacing 150 | text-blank | no | none |
| `text-long.seq` | one string of 95 characters | text-chars | no | none |
| `text-blank.seq` | `ABOVE THE GAP`, a blank line, `BELOW THE GAP`: the second is at y = -300 | text-chars: line gap | no | none |
| `text-graph.seq` | PETSCII graphic and symbol characters (C1 C2 C3 D3 DA, A1 B1, 5C 5E 5F), then `  TWO LEADING SPACES` | text-chars | no | none |
| `text-many.seq` | twenty lines, `LINE 01 OF TWENTY` to `LINE 20 OF TWENTY` | text-chars: count | no | none |

## Not here, and why

- `DEL`, `OFF`, `TRI`, `DIV`, `CHA LAY`, `DIS`, circle by radius: do nothing in this copy (seen in earlier sessions; not retried).
- Text placed or resized: `INS LIB` added nothing, `CHA TEXT HEI`/`WID` left the file unchanged, and `TRA` did not find text loaded at the origin. The screen shows only a mark for .1" text.
- Text has no picture: the library files were not drawn or opened. (An earlier `TMERG` file did load with `LOA`, `STA` counted its two strings, and `FIL` wrote it back unchanged.)

- Zoomed drawing: `ZOO WIN` did not change the coordinates of a line drawn afterwards, so the file was left out.
- A drawing with some dozens of objects: not made; the program blanks the screen while it redraws and the run timed out.
- Moves that would take a line wholly off the drawing left it where it was (tried downwards and rightwards); left out.
- Points, polylines, ellipses, splines, dimensions, hatches, fills, colours, line styles, widths per drawing: the program has none (print line width is set in the printer program, not in the file).
