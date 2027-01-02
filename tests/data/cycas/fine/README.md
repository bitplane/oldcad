# CYCAS: more test drawings (210 to 250)

Made in CYCAS 2.08, the public version for Linux (August 2000, Verlag Frese). They fill gaps in the larger set in `testdata/`, whose conventions they follow. All were drawn in the program with typed numbers, saved, loaded again after a restart, and saved once more: every second save is the same file, byte for byte. There are no names in them and none of the program's samples or symbols.

- `NAME`: the drawing. CYCAS gives its files no ending.
- `NAME.eps`: the program's plan as strokes, 1:100, 28.35 points to the metre (all but `245-tube-most`). Its title is `/w/home/export2/NAME.eps`, a path in the empty sandbox.
- `NAME.pov`: the 3D model for POV-Ray, for the solids `238` to `244` and the walls `247`, `248`.
- `pictures/NAME.png`: the program's screen after loading the file again, 1:100. 0,0 is at pixel 531,435, and a metre is 37.5 pixels.

Units are metres, x right, y up, z height. Angles are degrees, counter-clockwise. Unless it says otherwise, pen 0 and line type 0 (counted from 0, as in the file).

## Lines, circles, order and groups

| Drawing | What's in it | Pair, and what differs | Opened again |
|---|---|---|---|
| `210-frame` | Line, Frame from -4,-2 to 3,1: four `LINE` | | yes |
| `211-circle` | circle, centre -4,2, radius 2 | | yes |
| `212-circle-pen-line` | the same with pen 3, line type 2. The screen shows it without gaps | `211`: pen and line | yes |
| `213-arc-across-zero` | arc, centre -4,2, radius 2, from 300 to 60 (across 0) | | yes |
| `214-arc-long-way` | the same two points the other way: from 60 to 300 | `213`: start and sweep | yes |
| `215-arc-stretched` | arc at 0,0, radius 3, 0 to 90, then Stretch x 2, y 1: radii 6 and 3 | | yes |
| `216-line-fraction` | line -7.125,-3.0625 to 4.5,2.03125 | | yes |
| `217-line-large` | line -100000,-50000 to 100000,50000 (only the middle is on the screen) | | yes |
| `218-line-tiny` | line 1,1 to 1.001,1. Too short to see in the picture | | yes |
| `219-two-lines` | lines -4,0 to 2,0 and -4,-2 to 2,-2 | | yes |
| `220-line-deleted` | the same, the first line deleted. It's gone from the file | `219`: one line less | yes |
| `221-three-loose` | the two lines and a circle, centre -1,3, radius 1.5 | | yes |
| `222-group` | the same, made one group | `221`: group number 1. The picture is the same | yes |
| `223-two-groups` | and lines 4,0 to 7,0 and 4,-2 to 7,-2 as a second group | groups 1 and 2 | yes |
| `224-lines-400` | 400 lines 0.5 long, in 20 columns 1.1 apart and 20 rows 0.9 apart, from -12,-9. Made with Series. The EPS lacks the right column (cut off) | | yes |

## Text

Start point typed, then "-0 degree". Unless changed: font `RundProp`, 2.5 mm, width 1, space 0.1, line spacing 1.4. Small letters are hard to read at this scale.

| Drawing | What's in it | Pair, and what differs | Opened again |
|---|---|---|---|
| `225-text` | "Oak door" at -8,4 | | yes |
| `226-text-accents` | "Tür öl é à ß § °" at -8,4. The screen font shows only some of the accented letters | `225`: the text, Latin-1 | yes |
| `227-text-long` | 200 letters ("abcdefghij" 20 times) from -12,4 | | yes |
| `228-text-lines` | "one", "two", "three", "four" from -8,4: four `TEX2`, at y 4, 3.65, 3.3, 2.95 | | yes |
| `229-text-pen` | `225`, then Edit, Pen 3 | `225`: pen | yes |
| `230-text-spaced` | space between letters 0.5 | `225`: space | yes |
| `231-text-line-spacing` | as `228`, with 2.5 typed for the line spacing. The program took 2: y 4, 3.5, 3, 2.5 | `228`: line spacing | yes |
| `232-text-font` | font `Simpel` | `225`: font name | yes |

## Colour and points

| Drawing | What's in it | Pair, and what differs | Opened again |
|---|---|---|---|
| `233-fill-red` | colour 1 0 0 in the square -6,-6 to -2,-2 | | yes |
| `234-fill-blue` | colour 0 0 1 | `233`: colour | yes |
| `235-two-fills` | red as `233`, then blue in -4,-4 to 0,0, on top | | yes |
| `236-fill-order-changed` | the same, then Edit, Pen 3 on the red one. Red was drawn on top on the screen at once, but keeps its place in the file: after loading, blue is on top again | `235`: the red one's pen. Same picture | yes |
| `237-points` | points 0.5 apart in the square -6,-6 to -2,-2. The EPS has 8 by 8: none on the right and top edges | | yes |

## Solids

Material `Default`. Each is one `OBJ3`.

| Drawing | What's in it | Pair, and what differs | Opened again |
|---|---|---|---|
| `238-cuboid` | cuboid -4,-1,0 to -1,1,2 | | yes |
| `239-cuboid-moved` | moved 5 right and 3 up | `238`: x and y | yes |
| `240-cuboid-turned` | turned by 30 round 0,0 | `238` | yes |
| `241-cuboid-mirrored` | mirrored at x 0. The first point is 4,-1,0 | `238` | yes |
| `242-cuboid-stretched` | stretched from 0,0, x by 2, y by 1.5 | `238`. z stays | yes |
| `243-prism-l` | L-shaped prism: -6,0 -2,0 -2,1.5 -4,1.5 -4,4 -6,4, base 0.5, height 1.5. 12 points, 8 faces | | yes |
| `244-tube-3` | tube with 3 sides, centre -4,0, radius 3, base 0, height 1 | | yes |
| `245-tube-most` | the same with 1000 typed for the number of divisions. The program took 120: 240 points, 122 faces | `244`: sides | yes |

## Walls and input

Walls by their middle line (Axis) from 0,0 to 5,0, 0.30 thick, base 0, 2.50 high.

| Drawing | What's in it | Pair, and what differs | Opened again |
|---|---|---|---|
| `247-wall` | material `Wall_white`, pen 2 | | yes |
| `248-wall-material` | material `Wood_dark` | `247`: material. Same plan | yes |
| `249-wall-pen` | pen 6, chosen in the wall's box | `247`: pen | yes |
| `250-line-typed-mm` | Settings, Input, "Figure input" on "Metric mm", then a line typed 0,0 to 2500,1250. It's stored as 2500,1250 metres: typed places stayed in metres | `PMSC` has figure unit 2 | yes |

## Not here

- The program has no point object and no freehand drawing, and an empty text isn't kept.
- The public version has one layer, and DXF export and plot are locked.
- A chunk longer than 65,535 bytes: one tube can't get there (120 sides at most). Not found out.
