# T-Square test drawings, one thing each

Made on 1 January 2027 in the shareware version of T-Square, 2.3 SS of December 1990, by HIT Systems
(England), running in DOSBox-X. We drew all of them for this purpose. Positions were typed, so the
numbers here are exact. They add to the 28 drawings in the folder above.

Each drawing has:

- `NAME.drw`, T-Square's own file, saved by FILE > Save Drawing
- `NAME.dxf` and `NAME.plt` (HPGL), exported by the program from the same drawing (sizes in mm on paper)
- `pictures/NAME.png`, the program's screen after it was restarted and the file opened again. Before
  each picture the title that Save Drawing offers was read back, to be sure of the right file

T-Square calls drawings by number. To open them, call `NAME.drw` by its number below (`2.DRW` and so
on) and keep `direct.dat`, its list, with them. `gate.seg` and `one.seg` are the symbols used.

Unless the table says otherwise: A3 sheet, scale 1:1, origin in the corner, level 1, pen 1, line type
1 (solid), positions x,y in mm with y up. "The line" is 50,50 to 150,100. "The square" is 50,50 to
110,110, four single lines. Text is `Test` at 50,50, 8 high, 4 wide, font 1, level 5.

`../../notes/format.md` describes the file, `../../notes/tsqread.py` reads it, and
`../../notes/check.py` compares all of these with the typed numbers: all 61 agree.

## The drawings

| No. | File | What is in it | Pair of, and what differs | Opened again |
|---|---|---|---|---|
| 2 | base-line | The line |  | yes |
| 3 | line-pen2 | The line in pen 2 | base-line: pen | yes |
| 4 | line-type3 | The line in line type 3 | base-line: line type | yes |
| 5 | line-level7 | The line on level 7 | base-line: level | yes |
| 6 | line-reversed | The line drawn from 150,100 to 50,50 | base-line: direction | yes |
| 7 | line-shifted | The line, then moved by 10,10 with Shift a Line: 60,60 to 160,110 | base-line: moved | yes |
| 8 | line-erased | The line, then erased. No object is left, so the picture is blank | base-line: erased | yes |
| 9 | two-lines | The line and then 50,100 to 150,50 | base-line: a second line | yes |
| 10 | two-lines-swapped | The same two, drawn in the other order | two-lines: order | yes |
| 11 | two-lines-one-erased | Both, then the first erased. The old bytes stay after the end | two-lines: one erased | yes |
| 12 | node-cross | Both, and a node where they cross, at 100,75 (level 15) | two-lines: a node | yes |
| 13 | line-decimals | 50.125,50.375 to 150.625,100.875 | base-line: fractions | yes |
| 14 | line-negative | 50,50 to -50,-30, typed as -100,-80 from the first point. T-Square draws nothing of it: the picture is blank | base-line: an end off the sheet | yes |
| 15 | line-far | Sheet A0. 50,50 to 1100,800 | sheet-a0: large numbers | yes |
| 16 | line-scale-1000 | Scale 1:1000. Typed 50000,50000 to 150000,100000. Stored as the line | base-line: scale | yes |
| 17 | line-scale-0.1 | Scale 0.1 (10:1). Typed 5,5 to 15,10. Stored as the line | base-line: scale | yes |
| 61 | line-origin-moved | Datum origin at 20,10. Typed 30,40 to 130,90. Stored as the line | base-line: origin | yes |
| 18 | sheet-a0 | The line on an A0 sheet | base-line: sheet | yes |
| 19 | sheet-a4 | The line on an A4 sheet | base-line: sheet | yes |
| 20 | levels-both-on | The line, and 50,120 to 150,120 on level 2 | base-line: a line on level 2 | yes |
| 21 | levels-one-off | The same, saved with level 2 switched off. The file is the same byte for byte and opens with both on or off as set at the time: which levels are off isn't saved | levels-both-on: level 2 off | yes |
| 22 | parallel | The line, then Parallel with a gap of 5: one more line on each side | base-line: parallels | yes |
| 23 | square | The square |  | yes |
| 24 | circle | Centre 100,100, radius 40 |  | yes |
| 25 | circle-radius45 | Centre 100,100, radius 45 | circle: radius | yes |
| 26 | part-circle-over-0 | CIRCLES > Part Circ: centre 100,100, radius 40, anticlockwise from 300 to 60 degrees |  | yes |
| 27 | arc-upper | ARCS > Arcs: ends typed as 140,100 and 60,100, then 100,140 |  | yes |
| 28 | arc-lower | The same ends, then 100,60. Stored with the ends swapped, anticlockwise | arc-upper: the other half | yes |
| 29 | text-base | Test |  | yes |
| 30 | text-height16 | 16 high | text-base: height | yes |
| 31 | text-width8 | 8 wide | text-base: width | yes |
| 32 | text-angle90 | Turned 90 degrees | text-base: angle | yes |
| 33 | text-slant15 | Slant 15 | text-base: slant | yes |
| 34 | text-font2 | Font 2 | text-base: font | yes |
| 35 | text-font3 | Font 3 | text-base: font | yes |
| 36 | text-accents | From a file with TEXT > Import at 50,150: `é è ê ë à ç ü ö ä ñ Ä Ö Ü É £ ° ± µ ½ ¼ ²`. The letters are in the file, but the screen shows only a small block |  | yes |
| 37 | text-three-lines | Imported at 50,150: First line, Second line, Third line. Three texts, 12 apart |  | yes |
| 38 | text-three-lines-feed20 | The same with a line feed of 20 | text-three-lines: line feed | yes |
| 39 | text-long | 0123456789 twelve times at 20,50, 5 high, 3 wide. All 120 characters are kept |  | yes |
| 40 | text-empty | TEXT > Input with nothing typed. No object is stored: the picture is blank |  | yes |
| 41 | label | TEXT > Label: arrow at 50,50, words at 90,90, `Label`. Two lines, an arrowhead and a text |  | yes |
| 42 | balloon | TEXT > Balloon: arrow at 50,50, balloon at 90,90, `7`. Two lines, a circle of radius 6, an arrowhead, a text |  | yes |
| 43 | dim-level | DIMS > Line Dims, 50,50 to 150,50, figure through 150,80: 100.00, pen 3 (text pen 1), level 6, arrow 1, 5 high, 3 wide. Two extension lines and the dimension |  | yes |
| 44 | dim-upright | 50,50 to 50,130, through 80,130: 80.00, upright |  | yes |
| 45 | dim-slant | 50,50 to 130,110, through 112,134: 100.00, slanting |  | yes |
| 46 | dim-reversed | 150,50 to 50,50, through 50,80 | dim-level: points swapped | yes |
| 47 | dim-arrow3 | Arrow 3 | dim-level: arrow | yes |
| 48 | dim-decimals0 | No decimals: 100 | dim-level: decimals | yes |
| 49 | dim-text10 | Figure 10 high | dim-level: text height | yes |
| 50 | hatch | The square, hatched: pen 2, 3 apart, 45 degrees, level 4 | square: hatching | yes |
| 51 | hatch-spacing6 | 6 apart | hatch: spacing | yes |
| 52 | hatch-angle135 | 135 degrees | hatch: angle | yes |
| 53 | hatch-pen5 | Hatching in pen 5 | hatch: pen | yes |
| 54 | hatch-type3 | Hatching in line type 3 | hatch: line type | yes |
| 55 | hatch-erased | The square hatched, then Erase Hatch | hatch: erased. Against square: byte 2 of the lines is 52 | yes |
| 56 | symbol | GATE at 100,100, level 2 (a triangle 30 by 25 with a circle, from `gate.seg`) |  | yes |
| 57 | symbol-turned90 | Turned 90 degrees | symbol: angle | yes |
| 58 | symbol-scale2x1 | Scale 2 across, 1 up | symbol: scale | yes |
| 59 | symbol-mirrored | Scale -1 across | symbol: mirrored | yes |
| 60 | symbol-own-line | Our symbol ONE (one line 20,20 to 60,40, origin 20,20, saved as `one.seg`) at 100,100 |  | yes |
| 62 | many | 320 objects: circles of radius 5 at 20+20i, 20+32j and lines from 15+20i to 25+20i at 32+32j, i 0 to 19, j 0 to 7. Made with BOX_EDIT repeats |  | yes |

## Pictures that are the same

- `base-line`, `line-level7`, `line-reversed`, `line-origin-moved`, `line-scale-0.1`, `line-scale-1000`:
  the same line at the same place on the sheet. Only the file differs
- `two-lines`, `two-lines-swapped`, `node-cross` (nodes aren't drawn unless highlighted)
- `dim-level`, `dim-reversed`
- `line-erased`, `text-empty`: nothing in them
- `levels-both-on`, `levels-one-off`: the same file, opened with all levels on
- `square`, `hatch-erased`

The line drawings in the pictures are thin; `line-type3` is dotted and faint.

## Not here

- Already in the folder above: fillets, tangents, curves, datum and chain dimensions, all nine
  arrows, hatching with holes, nested and exploded symbols, copies, a symbol with text and hatching,
  pens 1 to 8, line types 1 to 8, the settings, DXF import, and whole drawings.
- Full version only: thick lines, trimming, dragging, fonts of your own, symbols in memory, area sums.
- The program has no ellipses, polylines, solid fills, 3D, pictures, groups, text justification or
  dimensions of radii and angles. There is no front and back order beyond the order in the file.
- Locked or renamed levels: levels have numbers only.
