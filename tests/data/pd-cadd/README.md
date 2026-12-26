# PD CADD 2.1A demo fixtures

These drawings were made and saved in PD CADD, then reopened from a fresh start. Coordinates below use the usual model direction, with Y up, except where a stored coordinate or a screen coordinate is explicitly named. Most drawings use the program's `FIF` display, with bare distances in inches. `MM` and `ONE` use the label `mm`.

The baseline is one solid line on layer 1, colour 7, from (17.25, 23.5) to (93.75, 51.25). The plate is the closed outline (22, 22), (154, 22), (154, 64), (115, 64), (115, 103), (22, 103), with holes (45, 76), (90, 76) and (132, 42), of radii 8, 8 and 5. The manual additions to the plate were positioned with the mouse. Their coordinates below are rounded from the program's files. The reader retains the binary32 coordinates.

| File | Contents | Reopened picture |
| --- | --- | --- |
| `BASE.DWG` | Baseline | PNG |
| `ENDX.DWG` | Baseline with the end X changed to 111.5 | PNG |
| `COLOR.DWG` | Baseline in colour 4 | PNG |
| `DASH.DWG` | Dashed baseline | PNG |
| `LAYER.DWG` | Baseline on layer 17 | PNG |
| `MM.DWG` | Baseline with unit label `mm` | PNG |
| `PREC6.DWG` | Baseline with six decimal places selected | PNG |
| `SPACING.DWG` | Baseline with text line-spacing factor 1.75 | PNG |
| `HEIGHT.DWG` | Same as `SPACING`, with text size 17 | PNG |
| `WIDTH.DWG` | Same as `HEIGHT`, with text width factor 1.75 | PNG |
| `ONE.DWG` | One grey line, stored endpoints (0, 100) and (47.25, 80.5), label `mm` | PNG |
| `TWO.DWG` | Baseline plus a line from (93.75, 51.25) to (74, 112) | PNG |
| `BOX.DWG` | Baseline plus a rectangle from (105, 49) to (147, 76) | PNG |
| `POLY.DWG` | Baseline plus a five-sided polygon centred at (147, 83), radius 27 | PNG |
| `ROUND.DWG` | Baseline plus a circle at (144, 83), radius 26.5 | PNG |
| `ROUND2.DWG` | Same as `ROUND` with radius 31.25 | PNG |
| `TWOROUND.DWG` | Same as `ROUND` plus a circle at (222, 129), radius 13 | PNG |
| `CIRCLAY.DWG` | Same as `ROUND`, both objects on layer 17 | PNG |
| `HIDE17.DWG` | Same as `CIRCLAY`, with layer 17 hidden. `LH 500` reveals both objects | PNG |
| `WORDS.DWG` | Baseline with size-9 `TAB LEFT` starting at (110, 70) | PNG |
| `WORD2.DWG` | Same as `WORDS` with `TAB LIFT` | PNG |
| `TURN.DWG` | Same as `WORDS` turned 30 degrees about the text anchor | PNG |
| `WORDLAY.DWG` | Same as `WORDS`, line and strokes on layer 17 | PNG |
| `MULTI.DWG` | Baseline plus two lines of size-9 lettering, `TAB` then `LEFT`, starting at (110, 90) | PNG |
| `TAB.DWG` | Stepped plate | PNG |
| `ARC.DWG` | Plate plus a magenta counter-clockwise arc of 24 segments. Ends near (115.086, 52.066) and (98.194, 57.991) | PNG |
| `CURVE3.DWG` | Plate plus a magenta three-point curve of 41 segments, from about (70.188, 51.012) to (99.488, 53.963) | PNG |
| `CURVE4.DWG` | Plate plus a magenta four-point curve of 41 segments, from about (70.188, 51.012) to (100.331, 55.439) | PNG |
| `DIM.DWG` | Plate plus a horizontal dimension from X 22 to X 115. Its line is at Y 59.233 and its label is 7 feet 9 inches | PNG |
| `DOUBLE.DWG` | Plate plus a magenta right-angle double-line chain, with offsets 2 and 3. Typed leg moves were (24, 0) and (0, 10) | PNG |
| `PREBLOCK.DWG` | Plate plus a magenta 18 × 11 rectangle with lower-left corner near (67.027, 55.439) | PNG |
| `PLACED.DWG` | Same as `PREBLOCK` plus a 30-degree placed copy of `STOP.BLK`, with reference point near (115.719, 46.375) | PNG |
| `STOP.BLK` | Four magenta lines forming the 18 × 11 rectangle at its local lower-left origin. The screenshot shows the block placed independently on the plate after restart | PNG |

The two failed zero-line saves are documented with their files. Native DWG and BLK are the working geometry outputs. The demo disables Plot, Save TXT and DXF Out. The guide exercises below also include a native coordinate export.

Run the reader on the fixture files. It reports counts and can draw an SVG for each.

## Guide exercises

These were made in the 2.1A demo during the command-by-command guide pass and reopened after a fresh launch. Coordinates use model Y up and are rounded when they came from the mouse. The source sheet `BOARDED` uses `mm` and layer 1. It has a grey 100 × 100 frame from (0, 0), green segments (25, 25)–(65, 25) and (75, 36)–(75, 68), a cyan diagonal (15, 80)–(58, 54), and a grey circle centred at (35, 50) with radius 9. Unless a row names another source, it describes a change to that sheet.

| File | Contents | Reopened picture |
| --- | --- | --- |
| `BOARDED.DWG` | Source sheet described above | PNG |
| `MIDPOINT.DWG` | `SM` adds a yellow line from the green horizontal midpoint (45, 25) to (45, 37) | PNG |
| `CENTER.DWG` | `SC` adds a yellow line from the circle centre (35, 50) to (35, 63) | PNG |
| `PARA.DWG` | `S=` adds a horizontal yellow line from about (29.358, 19.232) to (60.775, 19.232), parallel to the green source | PNG |
| `PERP.DWG` | `S+` adds a vertical yellow line at X 37.148, from Y 15.337 to 41.042, perpendicular to the green horizontal | PNG |
| `XPAND.DWG` | `XT` lengthens the green horizontal to X 75. The vertical target still starts at Y 36 | PNG |
| `JOINED.DWG` | `FL` joins the two green lines at (75, 25) | PNG |
| `R5JOIN.DWG` | `FR 5` and `FL` shorten the green lines to (70, 25) and (75, 30) and join them with a yellow ten-segment quarter arc | PNG |
| `C5JOIN.DWG` | `CH 5` and `FL` use the same green endpoints as `R5JOIN` with one yellow bevel segment | PNG |
| `SPLIT3.DWG` | `SL` divides the green horizontal into three equal segments with joints at about X 38.333 and 51.667 | PNG |
| `OBJCPY.DWG` | `OC` adds two copies of the green horizontal at Y 15 and Y 5. The same `WC` operation produced identical bytes | PNG |
| `OBJMOVE.DWG` | `OM` moves the green horizontal to Y 15 | PNG |
| `DASHEDIT.DWG` | `OG` changes the green horizontal to dashed. `WG` with the same selection produced the same line mark | PNG |
| `WINMOVE.DWG` | `WM` moves the green horizontal to Y 15. The cyan diagonal also changed to green in the resulting file | PNG |
| `WINMIR.DWG` | `WR` adds a left/right reflection of the cyan diagonal, from about (60.174, 54) to (103.174, 80) | PNG |
| `HALFWIN.DWG` | `WZ` halves the length of the green horizontal about its left endpoint, giving (25, 25)–(45, 25) | PNG |
| `WINROT.DWG` | `WO` rotates the green horizontal 30° about (25, 25), with new endpoint near (59.641, 45) | PNG |
| `WINSTR.DWG` | `WS` moves only its right endpoint from (65, 25) to (75, 15). The cyan diagonal also changed to green | PNG |
| `WINEXT.DWG` | `WX` copies the green horizontal to Y 15 and adds end links at X 25 and 65 | PNG |
| `RADIAL.DWG` | `RC` adds three rotated copies of the green horizontal across a full sweep about roughly (50.390, 49.610) | PNG |
| `DOUBLEUP.DWG` | `DZ` maps the green horizontal from length 40 to 80, doubling every coordinate and the circle radius about drawing origin (0, 0) | PNG |
| `DIMSIDE.DWG` | `DY` dimensions the green vertical as 32 mm, with the dimension line near X 85.961 and rotated text | PNG |
| `DIMALIGN.DWG` | `DA` dimensions the cyan diagonal with the dimension line parallel above it, offset by about 10.04 units | PNG |
| `DIMANGLE.DWG` | `AD` measures the upper-left frame corner with an arc of radius about 20.706 and the demo's label `90.001` | PNG |
| `CUMTEST.DWG` | `CU` plus `DX` places 40 mm and 50 mm cumulative dimensions measured from X 25, on the same horizontal line near Y 15.337 | PNG |
| `LEADER.DWG` | `AP` adds a yellow three-segment pointer with the tip near (42.860, 48.312) and tail near (59.217, 42.081) | PNG |
| `TXIMPORT.DWG` | `RT` imports two size-5 lines, `TOP FACE` and `DRILL FIRST`, from an original ASCII note | PNG |
| `CLOCKTXT.DWG` | `TD` and `TT` add separate size-5 clock labels, `DATE: 12-26-2026` and `TIME: 15:52` | PNG |
| `ERASEONE.DWG` | `OE` removes just the green horizontal | PNG |
| `ERASTEXT.DWG` | `TE` clears the two text rows of `TXIMPORT`. Its lines and circle remain | PNG |
| `ERASWIN.DWG` | `WE` removes both green lines and the circle from `TXIMPORT`. The frame, cyan diagonal and two rows of lettering remain | PNG |
| `ERASEALL.DWG` | `EW` removes both green lines, the circle and both rows of lettering from `TXIMPORT`. The frame and cyan diagonal remain | PNG |
| `CROSS0.DWG` | A 100 × 100 grey frame enclosing two green lines through (50, 50), horizontal from X 25 to 75 and vertical from Y 25 to 75 | PNG |
| `SNAPINT.DWG` | `CROSS0` plus a magenta line from (50, 50) to (58, 62), started with `SI`. The file also reverses the stored endpoint order of the green vertical | PNG |
| `TRIMONE.DWG` | `CROSS0` with the left half of the horizontal trimmed at (50, 50) with `TR` | PNG |
| `PLTB.DWG` | `LP` import of the original HP-GL outline below. Six yellow lines. Stored bounds X 0–200 and Y 230–350 in the drawing labelled inches | PNG |
| `DASHPART.BLK` | One colour-10 dashed line, length 40, from local (0, 0) to (40, 0). Saved from `DASHEDIT`. The picture shows it loaded from disk and placed across the circle on `BOARDED` | PNG |
| `OFFSETS.DO` | `DO` export of `BOARDED`. Picked origin (25, 25), then points (65, 25) and (75, 36). The file has `OR 25 /-25`, then offset pairs `40 0` and `50 11`. The screenshot shows the file read back with DOS `TYPE` in the program's shell | PNG |

For `PLTB`, save this original HP-GL input as `HPGLB.PLT` with DOS line endings. Use `LP` and type `HPGLB`, then `ZA` and `DS`. The outline is 4,000 by 2,400 plot units before import.

```text
IN;
SP1;
PU;PA0,0;
PD;PA4000,0;
PA4000,2400;
PA1000,2400;
PA1000,800;
PA0,800;
PA0,0;
PU;
SP0;
```


## Nursery-pot carrier from the film

The board was drawn and saved in PD CADD 2.1A during the film take. The DWG and BLK were opened in a fresh instance, and the coordinate list was read back in the DOS shell.

| File | Contents | Picture |
| --- | --- | --- |
| POTBOARD.DWG | 260 × 260 mm board with four 8 mm corner clips. Four diameter-76 circles are centred at (68, 62), (192, 62), (68, 198), and (192, 198), measured from the lower left of the uncut stock. The 96 × 28 mm handhold spans (82, 116) to (178, 144) with radius-8 corners. | Reopened cutting view, rims restored, 24 mm close-up from the take |
| HANDHOLD.BLK | Reusable handhold outline of 44 white line segments, including ten per fillet. Its insertion point is the left tangent of the lower straight edge, at (90, 116) on the board. | Block placed after restart |
| BOARDPTS.DO | Data Out coordinate list for the ends of the two vertical stock edges. The first snap is at (0, 8). The exported offsets are (260, 0), (260, 244), and (0, 244). The origin row retains PD CADD's floating-point roundoff and internal Y direction. | Coordinate list after restart |

Layer 1 holds the cutting geometry. Layer 2 holds the centre marks and stock, hole, pitch and grip sizes. Layer 3 holds four cyan dashed 48-sided rim guides measuring 100 mm across the flats and the 24 mm dimension between the bottom rims. It is hidden in the saved drawing. Use `LH`, then `3` to show it. The rim guides have 36 mm between the rows, with 4 mm of clearance on either side of the grip opening.
