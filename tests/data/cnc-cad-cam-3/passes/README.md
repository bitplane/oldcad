# CNC-Trailblazer 3: plot fields, output settings, tool numbers

CNC-CAD-CAM Package 3 (August 1995) by Brian Pfaffl, Northland Multisoft, in DOSBox-X. 12 saves. Window X and Y -5…5. Default output setup: X, Y, I, J, diameter flag 0, start word G20, 5 places. Settings were changed in **XY > Setup code** (fields Directory, `X Horizontal`, `Y Vertical`, `I Hor Radius`, `J Ver Radius`, `0 X-Y X-DIA`, `Program start`, `3-6 Decmials`); every field not named in a row was at its default.

The arc base: V lines X=1.5 and X=2, circle centre (0,0) radius 2.5, clockwise selected; start picked on the circle at (1.5,2), one move picked on the circle to (2,1.5).
The crossing base: circles (-1,0) r2 and (1,0) r2; only a start point, at their upper crossing (0, 1.73205).

Each has `.SRC` (`.S99`, `.S10`), `.CNC` and the tool block `.@nn`. All 12 were loaded again after a restart (`pictures/NAME.png`, the screen after LOAD; the code differences do not show in the drawing) and each `.CNC` opened in CNC-Transedit (`pictures/NAME-cnc.png`).

| Name | Made from | The one change | Output / effect |
|---|---|---|---|
| PBASE | new | the arc base | `G20 X1.5 Y2.0`, `G02 X2.0 Y1.5 I-1.5 J-2.0` |
| PLINE | new | the end point picked on the line X=2 instead of the circle | same `.CNC`; one byte of `.SRC` differs: flags `+00` → `+01` |
| SBASE | PBASE | loaded and saved again | same `.CNC`; empty code slots change from NUL to spaces |
| UNAME | PBASE | `X Horizontal` = `U` | `U1.5`, `U2.0` |
| KNAME | PBASE | `J Ver Radius` = `K` | `K-2.0` |
| SDIA | PBASE | `0 X-Y X-DIA` = `1` | `X4.0 Y1.5`, `X3.0 Y2.0 I-2.0 J-1.5`: I and J are exchanged, not doubled; G02 stays |
| START | PBASE | `Program start` = `G90` | `G90` on the first line, no `G20` |
| TWOCA | new | crossing base, start picked on the circle centred (-1,0) | `X0.0 Y1.73205`, correct |
| TWOCB | new | start picked on the circle centred (1,0) instead | `X2.0 Y1.73205`, which is **wrong**: the program saved a point that is not the crossing. Its two circle groups hold angles 60° and 30°, which fit neither |
| PL6 | TWOCA | `3-6 Decmials` = `6` | `Y1.732051` |
| T99 | PBASE | Tool box = `99` | `.S99`, `.@99`, block `N99`, no `G20` (only tool 1 gets the start word) |
| T100 | PBASE | Tool box = `100` typed | the box keeps two characters: saved as tool 10 (`.S10`, `.@10`, `N10`) |

Also tried, no file kept: places `7` gives 6 places and `2` gives 3.

The settings are not stored in the source: PBASE and UNAME, KNAME, SDIA, START differ in the source only in code-slot padding (as SBASE). T99, T100 and SBASE sources are byte-identical apart from the file name.
