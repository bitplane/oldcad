# Symbol files made in X-CAD Professional 1.0

Made with DEFINE SYMBOL in the 2D program (title line: Release 1.0, 1989, CAD Vision International), without the
dongle. Sheet 22 x 17 inches, units inches. Every symbol has its origin at 4,6. Coordinates below are sheet
coordinates as typed. Layer 0 and depth 3 unless said. Each `.png` shows the file read back with
`draw symbol name symbols:NAME :x 4 6 ` after the program was restarted (the small mark at 4,6 is the symbol's
origin). For that picture layer 2 was coloured red.

| File | Bytes | Command that drew the contents |
|---|---|---|
| line.sym | 184 | `draw line:x 4 6 x 7 8` |
| linedash.sym | 196 | `draw line hardfont style 4 :x 4 6 x 7 8` (pair with line: line style only) |
| circle.sym | 202 | `draw circle radius 1 :x 5 7` |
| circletwo.sym | 202 | `draw circle radius 2 :x 5 7` (pair with circle: radius only) |
| arc.sym | 202 | `draw arc:x 4 6 x 5 8 x 7 7` (three points) |
| text.sym | 228 | `draw text text "ABC" parameters height 1 :x 4 6` |
| polyline.sym | 216 | `draw string:x 4 6 x 5 8 x 6 6 x 7 8` |
| polygon.sym | 216 | `draw polygon:x 4 6 x 7 6 x 5 9` (solid fill) |
| layers.sym | 240 | `draw line:x 4 6 x 7 6` on layer 0, `draw line:x 4 7 x 7 7` on layer 2 |

Each was defined with `define symbol name symbols:NAME :window x 0 0 x 22 17 :x 4 6`, with only that content on
the sheet and `select environment filereq off`.
