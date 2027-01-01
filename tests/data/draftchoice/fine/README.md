# DraftChoice 2.15 test drawings: one of each, and pairs

Made in DraftChoice 2.15a (DOS shareware by Trius, Inc., 1994, unregistered evaluation copy) in DOSBox-X, driven by script with typed positions; each `.dch` was saved by the program and opened again after a restart, and `pictures/NAME.png` is the program's screen then. These add to the older set in `programs/draftchoice/testdata/`.

Unless a row says otherwise: A4 sheet lying on its side, unit mm, 1 unit to 1 mm, FIX 2, layer 1 (colour 10), SOLID, Slim, no fill. The sheet frame, a box 270 by 190 on layer 1, is the first object of every file. "The same" means the row above or the file named in the pair column. The picture is cut to the drawing area (607 by 405).

Exports, from the opened file: `.pic` (File, Xtract, PIC), `.wpg` (WordPerfect graphic), `.prn` (VALUE: lines and corners only, in metres), `.plt` (HPGL, HP7470 plotter), `.ps` (PostScript, a few), `.sym` (symbol library).

| File | What is in it (mm from the sheet's lower left corner) | Pair of: what differs | Opened again | Also as |
|---|---|---|---|---|
| `line-base.dch` | Line 40,100 to 160,130, layer 1 (colour 10), SOLID, Slim |  | yes | pic, wpg, prn, plt |
| `line-dashed.dch` | Line 40,100 to 160,130, DASHED, spacing 3 | line-base: style | yes | pic, wpg, prn, plt |
| `line-dashed-space8.dch` | Line 40,100 to 160,130, DASHED, spacing 8 | line-dashed: spacing | yes | pic, wpg, prn, plt |
| `line-thick.dch` | Line 40,100 to 160,130, Thick | line-base: width | yes | pic, wpg, prn, plt |
| `line-fat.dch` | Line 40,100 to 160,130, Fat | line-base: width | yes | pic, wpg, prn, plt |
| `line-width-none.dch` | Line 40,100 to 160,130, thickness None. The screen shows only its reference mark | line-base: width | yes | pic, wpg, prn, plt |
| `line-layer2.dch` | Line 40,100 to 160,130, on layer 2 (colour 11) | line-base: layer | yes | pic, wpg, prn, plt |
| `line-layer1-colour12.dch` | Line 40,100 to 160,130; layer 1 has colour 12 (the sheet frame turns red too) | line-base: layer colour | yes | pic, wpg, prn, plt |
| `line-layer1-renamed.dch` | Line 40,100 to 160,130; layer 1 is named WALLS | line-base: layer name | yes | pic, wpg, prn, plt |
| `two-layers.dch` | Line 40,60 to 200,60 on layer 1; line 40,140 to 200,140 on layer 2 (colour 11) |  | yes | pic, wpg, prn, plt |
| `two-layers-2-hidden.dch` | Line 40,60 to 200,60 on layer 1; line 40,140 to 200,140 on layer 2 (colour 11); layer 2 not visible | two-layers: visibility | yes | pic, wpg, prn, plt |
| `two-layers-2-protected.dch` | Line 40,60 to 200,60 on layer 1; line 40,140 to 200,140 on layer 2 (colour 11); layer 2 protected | two-layers: protection | yes | pic, wpg, prn, plt |
| `line-moved.dch` | Line 40,100 to 160,130, then Edit, Move from 40,100 to 60,110: it is 60,110 to 180,140 | line-base: moved | yes | pic, wpg, prn, plt |
| `lines-first-erased.dch` | Line 40,100 to 160,130 and line 40,40 to 160,40; then the first erased (window 30,90 to 170,140) | line-base | yes | pic, wpg, prn, plt |
| `line-negative.dch` | Line -50,-20 to 40,30 (partly off the sheet), then Image, All | line-base | yes | pic, wpg, prn, plt |
| `line-fraction.dch` | Line 40.123456,100.987654 to 160.5,130.25 | line-base | yes | pic, wpg, prn, plt |
| `line-very-large.dch` | Line 0,0 to 1000000,500000 (1 km long) | line-base | yes | pic, wpg, prn, plt |
| `line-very-short.dch` | Line 40,100 to 40.001,100.002, and line 40,60 to 40.5,60 | line-base | yes | pic, wpg, prn, plt |
| `box-base.dch` | Box 40,40 to 120,100, no fill |  | yes | pic, wpg, prn, plt |
| `box-fill-solid.dch` | Box 40,40 to 120,100, fill SOLID | box-base: fill | yes | pic, wpg, prn, plt |
| `box-bw50-opaque-over-line.dch` | Line 20,70 to 160,70, then box 40,40 to 120,100, fill BW50%, opaque | box-bw50-seethru-over-line | yes | pic, wpg, prn, plt |
| `box-bw50-seethru-over-line.dch` | The same with See-Thru | box-bw50-opaque-over-line: see-through | yes | pic, wpg, prn, plt, ps |
| `box-hatch-slash-and-plain.dch` | Box 40,40 to 120,100, hatch Slash; box 140,40 to 180,100 drawn after the fill was set to NONE | box-base: hatch | yes | pic, wpg, prn, plt |
| `box-hatch-vert-set-after-fill.dch` | Box 40,40 to 120,100; fill SOLID chosen, then hatch Vert, then the box drawn: it has only the hatch | box-fill-solid | yes | pic, wpg, prn, plt |
| `box-rotated-30.dch` | Box 40,40 to 120,100, then Edit, Rotate 30 about 40,40 | box-base: rotated | yes | pic, wpg, prn, plt |
| `box-scaled-1.5x0.5.dch` | Box 40,40 to 120,100, then Edit, Scale X 1.5, Y 0.5 about 40,40 | box-base: scaled | yes | pic, wpg, prn, plt |
| `box-mirror-flipped.dch` | Box 40,40 to 120,100, then Edit, Mirror (flip) in the line 130,20 to 130,150 | box-base: mirrored | yes | pic, wpg, prn, plt |
| `box-mirror-copy.dch` | The same with "Mirror Create Objects": both boxes | box-base | yes | pic, wpg, prn, plt |
| `box-copied.dch` | Box 40,40 to 120,100, copied from 40,40 to 140,110 | box-base | yes | pic, wpg, prn, plt |
| `box-moved.dch` | Box 40,40 to 120,100, moved from 40,40 to 50,55 | box-base: moved | yes | pic, wpg, prn, plt |
| `box-exploded.dch` | Box 40,40 to 120,100, then Alter, Explode: four lines | box-base: a box against four lines | yes | pic, wpg, prn, plt |
| `circle-base.dch` | Circle, centre 80,80, radius 30 |  | yes | pic, wpg, prn, plt |
| `circle-fill-solid.dch` | Circle, centre 80,80, radius 30, fill SOLID | circle-base: fill | yes | pic, wpg, prn, plt |
| `circle-hatch-cross.dch` | Circle, centre 80,80, radius 30, hatch Cross | circle-base: hatch | yes | pic, wpg, prn, plt |
| `circle-dashed.dch` | Circle, centre 80,80, radius 30, DASHED, spacing 3. The screen shows it unbroken | circle-base: style | yes | pic, wpg, prn, plt |
| `circle-moved.dch` | Circle, centre 80,80, radius 30, moved from 80,80 to 100,95 | circle-base: moved | yes | pic, wpg, prn, plt |
| `circle-scaled-2x1.dch` | Circle, centre 80,80, radius 30, then Edit, Scale X 2, Y 1 about its centre: half axes 60 and 30 | circle-base: scaled | yes | pic, wpg, prn, plt |
| `array-linear-3.dch` | Box 20,20 to 30,28, then Edit, Array, Linear, Total Copies 3, from 20,20 to 40,35: four boxes in all |  | yes | pic, wpg, prn, plt |
| `text-base.dch` | "DraftChoice" at 80,100, height 8, width 6, angle 0, left |  | yes | pic, wpg, prn, plt, ps |
| `text-16x12.dch` | "DraftChoice" at 80,100, height 8, width 6, angle 0, left; height 16, width 12 | text-base: size | yes | pic, wpg, prn, plt |
| `text-width-12.dch` | "DraftChoice" at 80,100, height 8, width 6, angle 0, left; width 12 | text-base: width | yes | pic, wpg, prn, plt |
| `text-angle-45.dch` | "DraftChoice" at 80,100, height 8, width 6, angle 0, left; angle 45 | text-base: angle | yes | pic, wpg, prn, plt |
| `text-centre.dch` | "DraftChoice" at 80,100, height 8, width 6, angle 0, left; Center | text-base: justification | yes | pic, wpg, prn, plt |
| `text-right.dch` | "DraftChoice" at 80,100, height 8, width 6, angle 0, left; Right | text-base: justification | yes | pic, wpg, prn, plt |
| `text-fitted.dch` | "DraftChoice" fitted between 40,100 and 160,100 | text-base | yes | pic, wpg, prn, plt |
| `text-three-lines.dch` | "One", "Two", "Three" from 40,140, height 8, width 6, line space 1 |  | yes | pic, wpg, prn, plt |
| `text-three-lines-space-2.dch` | The same with line space 2 | text-three-lines: spacing | yes | pic, wpg, prn, plt |
| `text-long.dch` | "The quick brown fox jumps over the lazy dog. " typed three times at 5,100, height 4, width 3; the file holds what the program took |  | yes | pic, wpg, prn, plt |
| `text-accents.dch` | "A é ü ñ ç ° ± £ Z" (code page 437) at 80,100. The font on screen has only A and Z of these | text-base | yes | pic, wpg, prn, plt |
| `text-empty.dch` | Draw, Text with nothing but Enter: no text object is made |  | yes | pic, wpg, prn, plt |
| `text-rotated-by-edit-30.dch` | "DraftChoice" at 80,100, height 8, width 6, angle 0, left, then Edit, Rotate 30 about 80,100 | text-base: rotated | yes | pic, wpg, prn, plt |
| `text-mirror-flipped.dch` | "DraftChoice" at 80,100, height 8, width 6, angle 0, left, then Edit, Mirror (flip) in the line 130,20 to 130,150 | text-base: mirrored | yes | pic, wpg, prn, plt |
| `dim-base.dch` | Dimension, Notch, Parallel, 40,100 to 160,100, text height 5, width 4: reads 120.00 MM |  | yes | pic, wpg, prn, plt, ps |
| `dim-altered-to-inch.dch` | The same, then Alter, Units, INCH | dim-base: unit | yes | pic, wpg, prn, plt |
| `dim-fix-3.dch` | The same with FIX 3 set before: 120.000 MM | dim-base: decimals | yes | pic, wpg, prn, plt |
| `dim-altered-to-feet.dch` | The same, then Alter, Units, FEET | dim-base: unit | yes | pic, wpg, prn, plt |
| `dim-altered-to-no-unit.dch` | The same, then Alter, Units, NONE | dim-base: unit | yes | pic, wpg, prn, plt |
| `dim-text-10x8.dch` | The same with text height 10, width 8 | dim-base: text size | yes | pic, wpg, prn, plt |
| `sheet-scale-1to100.dch` | A4 sheet, 100 units to 1 mm of paper: box 4000,4000 to 12000,10000 mm | box-base: scale | yes | pic, wpg, prn, plt |
| `sheet-unit-metre.dch` | Unit METER, 1 unit to 10 mm of paper: box 4,4 to 12,10 m | sheet-scale-1to100: unit | yes | pic, wpg, prn, plt |
| `sheet-unit-inch.dch` | Unit INCH, 1 unit to 25.4 mm of paper: box 1,1 to 5,3 inches | box-base: unit | yes | pic, wpg, prn, plt |
| `sheet-size-b.dch` | Sheet B (297x420 mm paper): box 40,40 to 120,100 | box-base: sheet size | yes | pic, wpg, prn, plt |
| `sheet-size-d.dch` | Sheet D (594x841 mm paper): the same box | box-base: sheet size | yes | pic, wpg, prn, plt |
| `sheet-size-none.dch` | Sheet NONE (no frame): the same box, then Image, All | box-base: sheet size | yes | pic, wpg, prn, plt |
| `view-detail-set.dch` | The same box; then Image, Set, View-2, named DETAIL, window 30,30 to 130,110 | box-base: a named view | yes | pic, wpg, prn, plt |
| `saved-zoomed-in.dch` | The same box; then Image, Window 30,30 to 130,110 and saved like that | box-base: window saved | yes | pic, wpg, prn, plt |
| `ref-mark-plus.dch` | Reference mark 3 (Plus), then line 40,100 to 160,130 | line-base: reference mark | yes | pic, wpg, prn, plt |
| `grid-and-snap-on.dch` | The box; grid 10 by 10 and snap 5 by 5, both on | box-base: grid | yes | pic, wpg, prn, plt |
| `corner-two-lines.dch` | Lines 40,40 to 140,40 and 40,40 to 40,120 |  | yes | pic, wpg, prn, plt |
| `corner-fillet-r20.dch` | The same, then Alter, Corner, Fillet radius 20 | corner-two-lines | yes | pic, wpg, prn, plt |
| `corner-chamfer-20x10.dch` | The same, then Corner, Chamfer A 20, B 10: 20 off the upright line, 10 off the level one | corner-two-lines | yes | pic, wpg, prn, plt |
| `cross-two-lines.dch` | Lines 40,80 to 160,80 and 100,30 to 100,140 |  | yes | pic, wpg, prn, plt |
| `cross-trimmed.dch` | The same, then Edit, Trim: cutting line the upright one, the level line touched at 140,80 | cross-two-lines | yes | pic, wpg, prn, plt |
| `cross-broken.dch` | The same, then Edit, Break on the level line from 60,80 to 80,80 | cross-two-lines | yes | pic, wpg, prn, plt |
| `line-single-40-160.dch` | Line 40,80 to 160,80 |  | yes | pic, wpg, prn, plt |
| `line-offset-10.dch` | The same, then Edit, Offset 10 towards 100,120 | line-single-40-160 | yes | pic, wpg, prn, plt |
| `circle-offset-10.dch` | Circle, centre 80,80, radius 30, then Offset 10 towards the outside (20,80) | circle-base | yes | pic, wpg, prn, plt |
| `circle-broken.dch` | Circle, centre 80,80, radius 30, then Edit, Break from 110,80 to 80,110 (the part clockwise from the first point goes) | circle-base | yes | pic, wpg, prn, plt |
| `extend-before.dch` | Lines 40,80 to 100,80 and 160,40 to 160,140 |  | yes | pic, wpg, prn, plt |
| `extend-after.dch` | The same, then Edit, Xtend the level line to the upright one | extend-before | yes | pic, wpg, prn, plt |
| `four-lines.dch` | Lines 40,40 - 120,40 - 120,100 - 40,100 - 40,40, drawn one at a time |  | yes | pic, wpg, prn, plt |
| `four-lines-joined.dch` | The same, then Alter, Complex, Join | four-lines | yes | pic, wpg, prn, plt, ps |
| `polyline-doubled.dch` | Complex line 40,40 100,120 160,60, then Alter, Complex, Double, width 5 |  | yes | pic, wpg, prn, plt |
| `tween-two-lines.dch` | Lines 40,40 to 140,40 and 60,140 to 200,160, then Alter, Tween, total 4, points 10, Line |  | yes | pic, wpg, prn, plt |
| `symbol-parts-loose.dch` | Box 20,20 to 40,32, line 20,20 to 40,32, circle at 25,28 radius 3: no symbol |  | yes | pic, wpg, prn, plt |
| `symbol-placed.dch` | Symbol SQ (box 0,0 to 20,12, line 0,0 to 20,12, circle at 5,8 radius 3), made from loose parts at 20,20, which stay; SQ used at 100,100 | symbol-parts-loose | yes | pic, wpg, prn, plt, sym |
| `symbol-placed-45deg.dch` | Symbol SQ (box 0,0 to 20,12, line 0,0 to 20,12, circle at 5,8 radius 3), made from loose parts at 20,20, which stay; used at 100,100, angle 45 | symbol-placed: angle | yes | pic, wpg, prn, plt |
| `symbol-placed-scale-2.5.dch` | Symbol SQ (box 0,0 to 20,12, line 0,0 to 20,12, circle at 5,8 radius 3), made from loose parts at 20,20, which stay; used at 100,100, scale 2.5 | symbol-placed: scale | yes | pic, wpg, prn, plt |
| `symbol-use-scaled-3x1.5.dch` | symbol-placed, then Edit, Scale X 3, Y 1.5 on the use, about 100,100 | symbol-placed: uneven scale | yes | pic, wpg, prn, plt |
| `symbol-use-mirrored.dch` | symbol-placed, then Edit, Mirror (flip) on the use in the line 150,20 to 150,160 | symbol-placed: mirror | yes | pic, wpg, prn, plt |
| `symbol-nested.dch` | symbol-placed, plus line 100,120 to 130,120; both made into symbol OUTER (reference 100,100), used at 180,60 | symbol-placed | yes | pic, wpg, prn, plt, sym |
| `symbol-exploded.dch` | symbol-placed, then Alter, Explode on the use: lines, the circle too | symbol-placed | yes | pic, wpg, prn, plt |
| `symbol-on-layer-3.dch` | Symbol SQ (box 0,0 to 20,12, line 0,0 to 20,12, circle at 5,8 radius 3), made from loose parts at 20,20, which stay; used at 100,100 with layer 3 current | symbol-placed: layer | yes | pic, wpg, prn, plt |
| `symbol-use-erased.dch` | symbol-placed, then the use erased: the definition stays | symbol-placed | yes | pic, wpg, prn, plt |
| `many-320-lines.dch` | Line 10,10 to 18,16; Array, Linear, 19 copies 12 mm apart; the row arrayed 15 times 10 mm apart: 320 lines |  | yes | pic, wpg, prn, plt |
| `fills-1.dch` | 12 boxes of 40x40, corners at x 20,80,140,200 and y 130,75,20 (row by row from the top): HORIZ VERTICAL CROSS RIGHT SLASH STICH WAFFLE BW3% BW6% BW13% BW38% BW50% |  | yes | pic, wpg, prn, plt |
| `fills-2.dch` | The same places: BW63% BW75% BW88% BW93% DASH PLUS BOX GRID1 GRID2 WAVE1 WAVE2 WEAVE |  | yes | pic, wpg, prn, plt |
| `fills-3.dch` | The same places: CROSS2 FDOLMITE HORIZ1 HORIZ2 HYNCMB2 WEBWORK DOLO2 DSLASH2 CHECK1 SQUARE XWEAVE BDOTS |  | yes | pic, wpg, prn, plt |

## What the drawings showed
- A dash spacing that is typed is rounded by the program: 3 is held as 2.991 mm and 8 as 7.986 mm; where none was typed it is 3.171 mm.
- Centred and right-aligned text is stored as left-aligned text at the place where it starts: justification is not kept.
- A line of text takes at most 99 characters (`text-long`).
- An object has a fill or a hatch, not both: the last one chosen wins (`box-hatch-vert-set-after-fill`).
- Edit, Mirror did not move a symbol in use: `symbol-use-mirrored` holds the same numbers as `symbol-placed`, and the two pictures look alike.
- Symbol, Make keeps the loose parts in the drawing. A symbol made from a symbol in use holds its parts, not a reference to it.
- Alter, Explode on a symbol turns its circle into many short lines.
- Alter, Complex, Join of four lines leaves two segments of almost no length in the joined line.
- Edit, Xtend ended the line at 159.85, not at the boundary at 160.
- `line-width-none` shows nothing but the reference mark; `text-empty` holds no text object; `text-accents` shows only A and Z, but all the characters are in the file.

## Not here
- DXF: the program has none. Xtract, PCX saves the wrong part of the screen and BSAVE is a raw screen dump; Xtract, FONT writes a font, not a drawing.
- PIC, HPGL and PostScript hang on some Thick and Fat outlines (see the older set's README); none of these drawings has such a case.
- Pictures (Import), tapes, splines, Bezier, ellipses, polygons, arcs, leaders, arrows, coordinate labels, angles, radius and diameter, fonts and the other styles, hatches and fills are in the older set and not repeated.
- The reference mark kind is in the file (`ref-mark-plus` holds 3), but after opening again the screen showed the usual X, so its picture equals `line-base`.
- Some pictures are alike for a good reason: `two-layers` and `two-layers-2-protected`; `box-base`, `four-lines-joined`, `view-detail-set`, `sheet-scale-1to100` and `sheet-unit-metre` (the same box on the paper); `box-exploded` and `four-lines`; `symbol-parts-loose` and `symbol-use-erased`; `line-base` and `line-layer1-renamed`.
