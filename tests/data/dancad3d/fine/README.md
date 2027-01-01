# DANCAD3D: finer test drawings

DANCAD3D 2.5G for MS-DOS ("for release February 1991"), by Daniel H. Hudgins, shareware. We made these for this purpose in DOSBox-X,
with the program's own macro language and typed numbers (`../../notes/data/gen.py` writes the macros); `gridhol` was made with the keys.
The first, broader set is in the folder above (its README explains the formats and axes); this one has one thing per drawing and pairs that differ in one thing.

Each drawing has, under its own name:

| File | What it is |
|---|---|
| `NAME.3d` | 3D-Quick |
| `NAME-real.3d` | Real-3D (older versions) |
| `NAME.asc` | text |
| `NAME.2d` | 2D-Real, seen from the front, in 1/240 inch |
| `NAME.dxf`, `NAME.hpg` | plotted by the program, from the front at 240. None for the dotted and dashed lines (they plot as thousands of strokes). Thick lines are many strokes; what is off the sheet is cut |
| `xxxxxNNN.3de`, `xxxxxset.3de` | element set (drawings with more than one element, or where the centre matters): the set name is in the table |
| `pictures/NAME.png` | the `.3d` loaded again by a fresh start of the program and shown with its Preview, in colour, with the name written by the program |
| `reopened/NAME.asc`, `NAME-set.asc` | what the program saved again as text after loading the `.3d`, and the element set |

Positions are x,y,z; **x right, y down, z towards you**. Unless said otherwise: inches, colour 15, width 1, end shape 0, style 0.
All opened again with the same numbers (`python3 -B -I ../../notes/data/check.py .` compares every file with what was typed).
Pictures that are the same: lbase and lw8wide; lwid8, lw8tall and lw8rnd; elem1, elem2, joined and centre; grid and gridwin. The difference is only in the files.

| Name | What is in it | Pair of | Opened again |
|---|---|---|---|
| lbase | One line, -1,0,0 to 1,0,0, colour 15, width 1, end shape 0, style 0 | - | yes |
| lcol12 | Colour 12 | lbase | yes |
| lwid8 | Width 8 | lbase | yes |
| lw8tall | Width 8, end shape 1 (tall) | lwid8 | yes |
| lw8wide | Width 8, end shape 2 (wide). The pen is wide along the line, so the picture is the same as lbase | lwid8 | yes |
| lw8rnd | Width 8, end shape 16 (equal, round pen) | lwid8 | yes |
| ldot | Style byte 33: dotted, spacing 4 | lbase | yes |
| ldash | Style byte 34: dashed, spacing 4 | lbase | yes |
| ldashdt | Style byte 35: dots and dashes, spacing 4 | lbase | yes |
| ldash10 | Style byte 82: dashed, spacing 10 | ldash | yes |
| liney | 0,-1,0 to 0,1,0 | lbase | yes |
| linez | 0,0,-1 to 0,0,1. Picture turned -25 about x, -35 about y | lbase | yes |
| point | A line of no length at 0.5,-0.25,0.75 (the program has no point). One dot in the picture | - | yes |
| neg | -1.5,-0.75,-0.5 to -0.25,-0.125,-0.0625. Picture turned | - | yes |
| frac | 0.123456789,-0.333333333,0.1 to 1.41421356,0.666666667,-0.2. Picture turned | - | yes |
| large | -123456,0,0 to 654321,250000,-1000000 | - | yes |
| tiny | 0.000012,0,0 to 0.000034,0.000005,-0.000007 | - | yes |
| open3 | Two joined lines: -1,0.5,0 0,-0.5,0 1,0.5,0 | - | yes |
| closed3 | The same, closed back to -1,0.5,0 | open3 | yes |
| elem1 | Two lines, -1,-0.5,0 to 1,-0.5,0 and -1,0.5,0 to 1,0.5,0, in one element (set one0...) | - | yes |
| elem2 | The same lines in two elements (set two0...). Same picture | elem1 | yes |
| joined | elem2, then JOIN_ELEMENTS 1 2: one element, and the second one's line comes first in the file (set joint...) | elem2 | yes |
| centre | elem1 with the centre set to 0.5,0.25,-0.125. Only the set file differs (set cent0...). Same picture | elem1 | yes |
| circ24 | Polygon of 24 sides, radius 1, centre 0,0,0. Starts at 1,0,0 and goes towards +y | - | yes |
| hexagon | Polygon of 6 sides, radius 1 | circ24 | yes |
| arcq | 6 of 24 sides, radius 1: 0 to 90 degrees, from 1,0,0 to 0,1,0 | circ24 | yes |
| arc0 | arcq turned 45 about z, so it goes from -45 to 45 degrees, across 0 | arcq | yes |
| ellipse | circ24 scaled by 1.5 in x and 0.5 in y | circ24 | yes |
| rough | Three lines: -1.5,0.5 -0.5,-0.5 0.5,0.5 1.5,-0.25, z 0 | - | yes |
| fit1 | rough after Fit curve, 1 round, tolerance 0.2. The picture shows the new element over the rough one | rough | yes |
| ell | An L of 6 lines: 0,0,0 1,0,0 1,0.25,0 0.25,0.25,0 0.25,0.75,0 0,0.75,0 and back | - | yes |
| ellmove | ell moved by 0.5,0.25,0.125. Picture turned | ell | yes |
| ellrz90 | ell turned 90 degrees about z (through 0,0,0) | ell | yes |
| ellrx90 | ell turned 90 degrees about x. Picture turned | ell | yes |
| ellflip | ell flipped left to right (x becomes -x) | ell | yes |
| ellbig | ell scaled by 2 in x and 0.5 in y | ell | yes |
| linedel | ell with line 3 deleted: 5 lines, no trace of the sixth | ell | yes |
| ellgone | ell, then a second element -1,-0.5,0 to -0.25,-0.5,0 in colour 10, then the L erased (the command took the first element). One element is left (set gone0...) | ell | yes |
| twice | ell.3d loaded twice, the second moved by -1.25,0,0: two elements (set twice...) | ell | yes |
| xformed | The second copy scaled 1.5 by 0.75, flipped, turned 30 about z, moved by -0.5,0,0 (set xform...) | twice | yes |
| mm | World scale 9.449 (millimetres), a line -25,0,0 to 25,0,0. The files hold -25 and 25 and nothing says the unit | lbase | yes |
| txt | "ABC" at -0.75,0,0, letters 0.25 high and 0.25 long, colour 15, F P (from the left, proportional) | - | yes |
| txtwide | Letters 0.5 high (the first size doubled), as long as before | txt | yes |
| txtrz30 | Turned 30 degrees about z | txt | yes |
| txtslnt | Slant 0.25 | txt | yes |
| txtcp | C P instead of F P: the middle of the text is at the point | txt | yes |
| txtfm | "ill WM", F M (monospaced). The letters run into one another in ours | txtfp | yes |
| txtfp | "ill WM", F P | txt | yes |
| txtacc | "AÅ eé nñ uü" (code page 437). Only A, e, n and u are drawn: the accented letters make no lines | txt | yes |
| txtlong | "The quick brown fox jumps over the lazy dog, 0123456789, and back again." from -2,0,0, letters 0.0625 high and 0.125 long | - | yes |
| grid | Lines from x -1 to 1 at y -0.8 -0.4 0 0.4 0.8, and from y -1 to 1 at x -0.8 -0.4 0 0.4 0.8 | - | yes |
| gridwin | grid, then Window from -0.6,-0.6,-1 to 0.6,0.6,1: the part inside is added as a second element, the old one stays. Same picture (set gwin0...) | grid | yes |
| gridcut | The same, then the first element erased: 6 lines inside the box (set gcut0...) | gridwin | yes |
| gridhol | grid with a Hole -0.6,-0.6,-1 to 0.6,0.6,1, made with the keys (2, H), old element erased, no border: 20 lines, cut at x and y -0.6 and 0.6 all the way across (set ghol0...) | grid | yes |
| l360 | Polygon of 360 sides, radius 1.5: 360 lines | circ24 | yes |
| many | 30 elements of one line each, x -1.875 in steps of 0.125, y -1 to 1 (set many0...) | - | yes |

## Not here

- Dimension, rectangle, box, thicken, lathe, slope, element copies, views and perspective: in the folder above. A dimension is only lines and letters.
- Layers, fills, hatches, arcs or circles as objects, points, blocks with references: the program has none.
- Alias symbols (the `ALIAS` folder of this copy is empty), block text, other fonts (only `DANCAD3D.FON` is here).
- Hidden elements: hiding is a state of the drawing editor, and wasn't tried.
- Dotted, dashed or dash-dot lines with a spacing of 0 (style bytes 1 to 3): the program never finishes drawing a dotted one. Only 1 was watched.
- Pixel, PostScript, BASIC, Pascal, DANPLOT and LaserJet output: samples are in the folder above.
