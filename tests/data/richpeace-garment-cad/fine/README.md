# Finer test drawings: Richpeace Garment CAD V8.0 Free Edition (Richpeace Group Co., Ltd.), build VID:20170704

Second set, beside the one in `..` (01-49, markers, tool roll). Made in RP-DGS.exe under Wine by scripted mouse and keys
(1280x960; at the default view 10 px = 1 cm). Lengths below are cm, angles in degrees, y downward, as stored in the file.
Every `.dgs` was opened again after a restart and photographed with its name in the title bar: `pictures/NAME.png`
(57 of 57). The pieces start from `../02-piece.dgs` (one piece "PANEL", 20 x 30, corners (16.6,6.7)-(36.6,36.7)), and
04, 07 and 33 mean the files of the first set.

The `.dxf` + `.rul` beside a file are its ASTM export (File > Export ASTM file, all options on); `.plt` is its HP-GL plot
(Plot > Setup > Export to File, A0 roll, actual size, sizes separate). The exports were not opened again.

| file (.dgs) | contents | pair of | differs in | also | opened again |
|---|---|---|---|---|---|
| 50-empty | nothing drawn |  |  |  | yes |
| 51-rect-typed | rectangle 20 wide x 10 high, corners (10,10) and (30,20), widths typed |  |  |  | yes |
| 52-rect-frac | 12.34 x 5.67, from (10,10) | 51 | size |  | yes |
| 53-rect-large | 5000 x 3000, from (10,10) (picture: View fitted) | 51 | size |  | yes |
| 54-rect-tiny | 0.05 x 0.02, from (10,10) (picture: zoomed, still only a few pixels) | 51 | size |  | yes |
| 55-rect-negative | 30 x 20 drawn leftwards and upwards: x -20..10, y -10..10 (picture: View fitted) | 51 | negative coordinates |  | yes |
| 56-line-angle30 | line 10 long at 30 deg from (30,30) to (38.66,25), length and angle typed |  |  |  | yes |
| 57-line-angle150 | the same at 150 deg, to (21.34,25) | 56 | angle |  | yes |
| 58-polyline-open | straight segments (10,20) (20,10) (30,20) (40,10) (Shift held) |  |  |  | yes |
| 59-polyline-closed | straight segments round a 20 x 20 square (10,10)-(30,30), ending on the first point | 58 | closed |  | yes |
| 60-curve-6pt | curve through (10,30) (20,20) (30,28) (40,22) (50,34) (60,24) |  |  |  | yes |
| 61-curve-4pt | curve through the four points of 58 | 58 | curve instead of straight |  | yes |
| 62-arc-ccw | three-point arc, centre (40,40), R 10, clicked (47.1,47.1) (50,40) (47.1,32.9): across 0 deg |  |  |  | yes |
| 63-arc-cw | the same three points clicked in reverse order; looks the same | 62 | point order |  | yes |
| 64-arc-centre-90 | centre arc (CR), centre (40,40), R 10, from 0 deg, angle typed 90 (length 15.71); the centre point shows |  |  |  | yes |
| 65-fillet-3 | rectangle 20 x 10 at (10,10), top left corner filleted, Line1 = Line2 = 3 | 51 | fillet |  | yes |
| 66-text-h2 | text `ABC abc 123` at (20,20), height 2, angle 0, SimSun |  |  |  | yes |
| 67-text-h2-45deg | the same at 45 deg | 66 | angle |  | yes |
| 68-text-h4 | the same, height 4 | 66 | height |  | yes |
| 70-text-chinese | `服装样板 前片 é ü`, height 2; typed with the system on Chinese code page 936, stored as GBK | 66 | text |  | yes |
| 71-text-long | 395 characters (ONE ... TWENTY three times), height 1: the long string form | 66 | length |  | yes |
| 72-text-two-lines | `LINE ONE` / `LINE TWO`, height 2 | 66 | two lines |  | yes |
| 73-text-italic-underline | `ABC abc 123`, italic, underlined, face `@Noto Sans CJK HK` (the first font in the list here), charset 0 | 66 | font |  | yes |
| 74-piece-info | 02-piece with Name FRONT, Comment TEST COMMENT, Code C-17, Cut waste 3, Max slant 5, grainline 1way, material SHELL, 2 copies | 02 | piece data | dxf, rul | yes |
| 75-style-info | 74 with style Name TOP-01, Comment STYLE NOTE, Customer ACME, Order ORDER 7 | 74 | style data |  | yes |
| 76-drill-row-3 | 02 with 3 drills, 3 apart in x from (26.6,16.7), radius 0.25 | 78 | quantity | dxf, rul | yes |
| 77-buttonhole-90 | 02 with a button hole at (26.6,16.7), 2.5 x 0.8 (third value 0.5), angle 90 | 02 | button hole | dxf, rul | yes |
| 78-drill | 02 with one drill at (26.6,16.7), radius 0.25, "As drill" | 02 | drill |  | yes |
| 79-drill-radius1 | radius 1 | 78 | radius | dxf, rul | yes |
| 80-drill-only-draw | operation "Only draw" | 78 | operation |  | yes |
| 81-drill-m43 | operation "Drill M43" | 78 | operation |  | yes |
| 82-notch-deep1 | 02 with a notch on the top edge 10 from the previous point, depth 1, width 0.7 (default 0.5, 0.35) | 04 | notch size | dxf, rul | yes |
| 83-notch-type2 | as 82 with the second notch type | 82 | notch type | dxf, rul | yes |
| 84-notch-angle30 | as 83 with notch angle 30 | 83 | angle |  | yes |
| 85-piece-rotated-90 | 02 turned 90 deg with Pattern rotate; the draft lines stay | 02 | rotation | dxf, rul | yes |
| 86-piece-flipped | 33 mirrored top to bottom with Pattern flip: the notch is now on the bottom edge | 33 | flip | dxf, rul | yes |
| 87-piece-moved | 02 with the piece dragged (space bar) about 25 right and 15 down; draft lines stay | 02 | piece position |  | yes |
| 88-piece-pasted | 02 plus a copy made with Ctrl+C, Ctrl+V: two pieces | 02 | second piece | dxf, rul | yes |
| 89-piece-deleted | 02 after Ctrl+D: no piece, the draft lines remain | 02, 01 | deletion |  | yes |
| 90-line-erased | 51 with the top and left lines erased | 51 | deletion |  | yes |
| 91-piece-hung-up | 02 after F12 (all patterns hang up): the piece is in the list but not in the work area | 02 | hidden piece |  | yes |
| 93-sizes5-measures | 07 with sizes XS and XL added (graded by itself: -2, -1, 0, 1, 2 in x on the right corners) and a measurement WAIST 64, 68, 72, 76, 80 | 07 | sizes, measurement | dxf, rul | yes |
| 94-base-size-xs | 93 with XS as base size | 93 | base size |  | yes |
| 95-size-xs-hidden | 93 with XS unticked in the size table | 93 | size shown |  | yes |
| 96-parallel-200 | a 50 line from (10,10) and 199 parallels 0.25 apart: 200 lines (they merge into a block on screen) |  |  |  | yes |
| 97-make-circle-r10 | Pattern > Make pattern, circle radius 10 |  |  | dxf, rul | yes |
| 98-make-rect-30x15 | Make pattern rectangle, height 30 (first box), width 15: the piece is 15 wide, 30 high |  |  | dxf, rul | yes |
| 100-line-solid | horizontal line (10,10)-(30,10), black, solid |  |  |  | yes |
| 101-line-dotted | line type 2, dotted | 100 | line type |  | yes |
| 102-line-dashdot | line type 3, dash-dot | 100 | line type |  | yes |
| 103-line-thick | thick line (width 2) | 100 | width |  | yes |
| 104-line-green | green | 100 | colour |  | yes |
| 105-unit-inch-rect-10x5 | unit set to inch, rectangle 10 x 5 from (10 cm,10 cm): 25.4 x 12.7 cm | 51 | unit |  | yes |
| 106-unit-mm-rect-100x50 | unit mm, 100 x 50: 10 x 5 cm | 51 | unit |  | yes |
| 107-unit-cun-rect-10x5 | unit China cun, 10 x 5: 33.333 x 16.667 cm | 51 | unit |  | yes |
| 108-everything | 93 plus a second drill, a text `FRONT cut 2` height 1.5 at (51.6,31.7), a three-point curve and a three-point arc | 93 |  | dxf, rul, plt | yes |
| 109-line-dashed | line type 1, dashed | 100 | line type |  | yes |

Checked with `../../notes/tools/check-fine.py`: the reader's values agree with the typed numbers (41 checks).

## Not here, and why
- The program has no layers, dimensions, hatching, blocks or 3D. A "Save As" offers only `.dgs` (no older versions).
- Accented letters typed on an English code page are stored as `?`, so there is no file of them apart from 70.
- Not made: Unite File, Pic Lib items, AutoCAD DXF and TIIP imports, digitiser input, measurement (.rul/size table)
  files saved on their own, printing on a Windows printer. Markers are in the first set.
- The notch angle, piece outlines and most object headers are not decoded (see `../../notes/format.md`).
