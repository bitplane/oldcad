# Fast Plans 6.1 demo test drawings (made by us in the program; Black Mountain Software, 1999-2000)

`.DB0` is the program's only format in the demo (BMP export is refused). Plain text. All metric, ground floor only unless
said. All 35 were reopened after a restart; pictures in `reopened/NAME.png`. Sizes in mm.

Base `base-8x5`: external walls 8000 x 5000, solid brick 230 (2 lines), no contents. Every other file is `base-8x5` plus
the one thing named, except the `window-*` and `base-6x4` ones.

| file | contents |
|---|---|
| base-6x4-custom270 | 6000 x 4000, custom wall as offered: 4 lines, width 270, gaps 110 and 50 |
| window-1, window-6 | base-6x4-custom270 plus 1 or 6 windows 1728 w x 1152 h, sizes and cill shown |
| opening | wall opening 870 in the top wall |
| door-entryframe, door-sliding, door-slide-in-wall, door-garage | that door type at the same place in the top wall, program's default hand and sizes |
| door-wardrobe | 2 passing sliders, top wall |
| door-hinged | one hinged door, first swing icon, RIGHT-hand wall |
| door-hinged-double | two hinged doors, top wall |
| intwall | internal wall 110 thick, 2000 long, down from the top wall |
| tool-line, tool-circle, tool-ellipse, tool-arc | one of each |
| tool-rect | rectangle 2000 x 2000 |
| tool-text | "SAMPLE TEXT", Arial 700, 12 pt |
| linetext | line with "SAMPLE" above it (compare tool-line: different position and length) |
| multiline | 3 parallel lines, 2000 long |
| dimension | one manual dimension, shows 2505 |
| designroom-1 | one design room 3000 x 3000 (not finished), bottom left |
| designroom-4 | four design rooms (the demo's limit); three are off the screen |
| designroom-finished | one design room moved and finished (walls 100, both sizes) |
| two-floors | base plus a first floor of the same size with the custom 270 wall |
| two-floors-stairs | two-floors plus stairs (default sizes, halfway landing) |

`door-slide-in-wall` and others may differ in header counters as well as in the object; see `notes/format.md`.

## Added later (also reopened after a restart)

| file | contents |
|---|---|
| wall-split-7 | base-8x5 with Split External Wall used three times: 7 external wall records (top 2710 + 3255 + 2035, left 2950 + 2050) |
| wall-changed | base-8x5, top wall split once, then the 2710 part changed to 100 mm walling |
| edit-copy-rotate | base-8x5: a circle, a pasted copy of it, a line rotated 90 degrees, top dimension changed to the word "front" |
| layout-two-rooms | made with "layout design rooms": two rooms 3000 x 3000, walls 100, external walls solid brick 230 marked round them |
| library-dining-table | base-8x5 plus the supplied "dining table" furniture symbol |
| door-folding-4 | base-8x5 plus folding doors, 4 doors, in the top wall |
| feet-20x12 | feet and inches: 20' x 12' base, "solid brick, 9 inches thick" |
| mixed-expanded | 8000 x 5000 solid brick base expanded to 9000 wide: window, internal wall with a hinged door, rounded rectangle 1500 x 1000 (radius 200), circle of radius 500. The window shows a stray line left by the expand |

`door-folding.DB0` is not in this list: an earlier attempt produced only a plain opening.

## The film drawing

`bunkhouse.DB0` (picture `reopened/bunkhouse.png`, opened again after a restart): feet and inches, 28' x 16' base in 6 inch walling, two design rooms "bunks" 9' x 15' and one "wash" 8' 4" x 6' finished with 4 inch walls, four hinged doors 36", windows 48 x 36 (two) and 24 x 24, four single beds, shower tray, wc, vanity basin and dining table from the libraries. The program writes no other format in the demo.
