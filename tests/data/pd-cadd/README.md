# PD CADD 2.1A demo fixtures

These drawings were made and saved in PD CADD, then reopened from a fresh start. Coordinates below use the usual model direction, with Y up, except where a stored coordinate or a screen coordinate is explicitly named. Most drawings use the program's `FIF` display, with bare distances in inches. `MM` and `ONE` use the label `mm`.

The baseline is one solid line on layer 1, colour 7, from (17.25, 23.5) to (93.75, 51.25). The plate is the closed outline (22, 22), (154, 22), (154, 64), (115, 64), (115, 103), (22, 103), with holes (45, 76), (90, 76) and (132, 42), of radii 8, 8 and 5. The manual additions to the plate were positioned with the mouse. Their coordinates below are rounded from the program's files. The reader retains the binary32 coordinates.

| File | Contents | Reopened picture |
| --- | --- | --- |
| `BASE.DWG` | Baseline | [PNG](pictures/BASE.png) |
| `ENDX.DWG` | Baseline with the end X changed to 111.5 | [PNG](pictures/ENDX.png) |
| `COLOR.DWG` | Baseline in colour 4 | [PNG](pictures/COLOR.png) |
| `DASH.DWG` | Dashed baseline | [PNG](pictures/DASH.png) |
| `LAYER.DWG` | Baseline on layer 17 | [PNG](pictures/LAYER.png) |
| `MM.DWG` | Baseline with unit label `mm` | [PNG](pictures/MM.png) |
| `PREC6.DWG` | Baseline with six decimal places selected | [PNG](pictures/PREC6.png) |
| `SPACING.DWG` | Baseline with text line-spacing factor 1.75 | [PNG](pictures/SPACING.png) |
| `HEIGHT.DWG` | Same as `SPACING`, with text size 17 | [PNG](pictures/HEIGHT.png) |
| `WIDTH.DWG` | Same as `HEIGHT`, with text width factor 1.75 | [PNG](pictures/WIDTH.png) |
| `ONE.DWG` | One grey line, stored endpoints (0, 100) and (47.25, 80.5), label `mm` | [PNG](pictures/ONE.png) |
| `TWO.DWG` | Baseline plus a line from (93.75, 51.25) to (74, 112) | [PNG](pictures/TWO.png) |
| `BOX.DWG` | Baseline plus a rectangle from (105, 49) to (147, 76) | [PNG](pictures/BOX.png) |
| `POLY.DWG` | Baseline plus a five-sided polygon centred at (147, 83), radius 27 | [PNG](pictures/POLY.png) |
| `ROUND.DWG` | Baseline plus a circle at (144, 83), radius 26.5 | [PNG](pictures/ROUND.png) |
| `ROUND2.DWG` | Same as `ROUND` with radius 31.25 | [PNG](pictures/ROUND2.png) |
| `TWOROUND.DWG` | Same as `ROUND` plus a circle at (222, 129), radius 13 | [PNG](pictures/TWOROUND.png) |
| `CIRCLAY.DWG` | Same as `ROUND`, both objects on layer 17 | [PNG](pictures/CIRCLAY.png) |
| `HIDE17.DWG` | Same as `CIRCLAY`, with layer 17 hidden. `LH 500` reveals both objects | [PNG](pictures/HIDE17.png) |
| `WORDS.DWG` | Baseline with size-9 `TAB LEFT` starting at (110, 70) | [PNG](pictures/WORDS.png) |
| `WORD2.DWG` | Same as `WORDS` with `TAB LIFT` | [PNG](pictures/WORD2.png) |
| `TURN.DWG` | Same as `WORDS` turned 30 degrees about the text anchor | [PNG](pictures/TURN.png) |
| `WORDLAY.DWG` | Same as `WORDS`, line and strokes on layer 17 | [PNG](pictures/WORDLAY.png) |
| `MULTI.DWG` | Baseline plus two lines of size-9 lettering, `TAB` then `LEFT`, starting at (110, 90) | [PNG](pictures/MULTI.png) |
| `TAB.DWG` | Stepped plate | [PNG](pictures/TAB.png) |
| `ARC.DWG` | Plate plus a magenta counter-clockwise arc of 24 segments. Ends near (115.086, 52.066) and (98.194, 57.991) | [PNG](pictures/ARC.png) |
| `CURVE3.DWG` | Plate plus a magenta three-point curve of 41 segments, from about (70.188, 51.012) to (99.488, 53.963) | [PNG](pictures/CURVE3.png) |
| `CURVE4.DWG` | Plate plus a magenta four-point curve of 41 segments, from about (70.188, 51.012) to (100.331, 55.439) | [PNG](pictures/CURVE4.png) |
| `DIM.DWG` | Plate plus a horizontal dimension from X 22 to X 115. Its line is at Y 59.233 and its label is 7 feet 9 inches | [PNG](pictures/DIM.png) |
| `DOUBLE.DWG` | Plate plus a magenta right-angle double-line chain, with offsets 2 and 3. Typed leg moves were (24, 0) and (0, 10) | [PNG](pictures/DOUBLE.png) |
| `PREBLOCK.DWG` | Plate plus a magenta 18 × 11 rectangle with lower-left corner near (67.027, 55.439) | [PNG](pictures/PREBLOCK.png) |
| `PLACED.DWG` | Same as `PREBLOCK` plus a 30-degree placed copy of `STOP.BLK`, with reference point near (115.719, 46.375) | [PNG](pictures/PLACED.png) |
| `STOP.BLK` | Four magenta lines forming the 18 × 11 rectangle at its local lower-left origin. The screenshot shows the block placed independently on the plate after restart | [PNG](pictures/STOP.png) |

The two failed zero-line saves are documented [with their files](../notes/failed-saves/README.md). Native DWG and BLK were the working geometry outputs. The demo disabled Plot, Save TXT and DXF Out. Data Out produced no test file.

Run the [reader](../notes/tools/pd-cadd.py) on the fixture files. It reports counts and can draw an SVG for each.
