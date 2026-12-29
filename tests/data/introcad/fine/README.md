# IntroCAD 2.0 (Amiga, 1988): small drawings and pairs

IntroCAD is by Tim Mooney, published by Progressive Peripherals & Software. We made these with it
to go with the larger drawings in `programs/introcad/testdata`. Positions are x,y in inches, y up.
Unless said, a record is colour 4, line type 0, thin and not grouped. What the files show is in
`../notes/format.md`.

`.cad` is the drawing, `.adraw` IntroCAD's export for Aegis Draw, `.hpgl` its plot with the `hpgl`
driver (many pens, 1:1), `.7470` and `.dmpl` its plots with the `hp7470a` and `dmpl` drivers (same
settings), `.txt` the maker's `icad_2_txt` run on the `.cad`. `screen/NAME.png` is `NAME.cad` opened
again in IntroCAD after a restart (640x400; the program's lines are doubled, so shapes look flat).
IntroCAD fits the view to the drawing as it opens it. The rulers are off, except in `bksp`, `letter`,
`long` and `t300`, where they cover the left and lower edge. In `tmarks.png` the dashed line at y 2
is in the grid's colour and can't be seen.

| Name | Contents | Also as |
|---|---|---|
| line | one line 1,1 to 3,2. The base of the next four | adraw hpgl 7470 dmpl txt |
| linecol | the same line in colour 6 | adraw hpgl 7470 dmpl txt |
| linedash | the same line in line type 2 | adraw hpgl txt |
| linethk | the same line, thick | adraw hpgl txt |
| linerev | the same line, clicked from 3,2 to 1,1 | adraw hpgl txt |
| two0 | boxes 1,1 2,2 and 3,1 4,2, not grouped | txt |
| two1 | the same two boxes, grouped | adraw hpgl txt |
| box1 | one box 1,1 3,2 | adraw hpgl txt |
| boxpt | box1 with its first corner moved to 0.5,0.5 by Edit > Point: the box is open | txt |
| dot | a Line of one point at 2,2. **Opening it crashes IntroCAD** (tried twice); `screen/dot.png` shows the message | txt |
| dot2 | the same point, then a line 1,1 to 3,2. It opens; the point can't be made out in the picture | |
| arc90 | arc, centre 3,3, from 5,3 anticlockwise to 3,5 | adraw hpgl txt |
| arcfull | arc, centre 3,3, from 5,3 all the way round to 5,3 | txt |
| letter | the text `A` at 1,2 in the program's own size | txt |
| bksp | typed at 1,2: `A`, `B`, Backspace, `C`. Three records, C on top of B | txt |
| punct | the characters `= ; : ! ? "`, each typed by itself at x 1, 1.5 ... 3.5, y 2 | adraw hpgl txt |
| lower | `abc` at 1,3 and `012` at 1,2 | txt |
| saveas | one line 1,1 to 3,2, written by Save As | txt |
| saved | saveas with a box 4,4 6,5 added, written over it by Project > Save | txt |
| long | one Line clicked through 262 points, half an inch apart, to and fro from 1,0.5 upwards. The program ended it at 253; the 254th click is lost; a second record of 8 starts at the 255th | txt |
| t300 | **written by the maker's `txt_2_icad`**, not drawn: one object of 300 points (`t300.in`). It became 255 + 45 points, joined, with nothing between point 255 and 256 | in txt |
| tmarks | **written by `txt_2_icad`** from `tmarks.in`: four lines, using `*D`, `*L`, `*C` and `*>` | in txt |
| palette0.rgb | `IntroCAD.rgb` as Colors > Save Colors wrote it, nothing changed | |
| palette1.rgb | the same after one step down on the red slider of colour 6 | |

`linecol.cad`, `linethk.cad`, `linedash.cad`, `linerev.cad`, `two0.cad`, `two1.cad`, `box1.cad`,
`long.cad` and `t300.cad` were also saved again after reopening, and came out byte for byte the same.

No prints (`.prn`) here: `programs/introcad/testdata` has them.
