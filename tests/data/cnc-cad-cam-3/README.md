# CNC-Trailblazer 3 test drawings

These files were drawn and saved by CNC-Trailblazer 3. Each PNG shows the corresponding file reopened. The source files were opened in Trailblazer from a fresh DOSBox-X process in a directory containing the native sources and `CODE.DAT`. The CNC programs and numbered code blocks were all opened in the CNC-Transedit editor in a separate fresh session. The text editor displays the output words without showing the padding bytes.

Blue is construction geometry. Green is the plotted path. All coordinates below are in the drawing's own XY space. Output was generated using the default program start `G20` and X/Y/I/J identifiers.

## Box construction and path

All three drawings in this group share five infinite construction lines, X = 0 and 2 and Y = 0, 2 and 3. The entered window has X from −1 to 5 and Y from −1 to 4.

| File | Contents | Reopened |
|---|---|---|
| BOXGEO.SRC | Five construction lines and an empty plot section. | Trailblazer |
| BOXGEO.CNC | The empty plot exports only `M00` and `%`. | Transedit |
| LINEBOX.SRC | The plot starts at (0,3), draws the one-unit vertical line to (0,2), then traces the 2 × 2 box through (2,2), (2,0), (0,0) and back to (0,2). | Trailblazer |
| LINEBOX.CNC | Numbered block `N01` with the start coordinate and five straight moves, followed by the terminator. | Transedit |
| LINEBOX.@01 | Intermediate code for Tool 1. It contains the start line and five moves. The last four code fields are NUL-padded. | Transedit |
| FEEDBOX.SRC | The same construction and ordered path as LINEBOX, loaded and saved as the first tool of FEEDBOX. Blank Add Code slots are space-padded in this save. | Trailblazer |
| FEEDBOX.S02 | Tool 2 repeats Tool 1's path and adds the word `F123` at the third plotted point, (2,2). This source differs from FEEDBOX.SRC only in the four bytes of that word. The screenshot shows point 3 selected in Add Code. | Trailblazer |
| FEEDBOX.CNC | Combined `N01` and `N02` blocks. The third point in `N02` carries `F123`. | Transedit |
| FEEDBOX.@01 | Intermediate code for the first tool, beginning with `G20`. | Transedit |
| FEEDBOX.@02 | Intermediate code for the second tool, beginning with `G01` and including `F123` on point 3. | Transedit |

## Two directions around one circle

Both drawings have the horizontal and vertical axes through the origin, a circle of radius 2 centred at (0,0), and an angled construction line through (−2,1) at 30°. Each drawing starts its plot at (0,0), goes straight to (2,0), then follows the circle to (0,2). The entered window is −3 to 3 on both axes. The two editable sources differ only in the arc opcode and one flag digit.

| File | Contents | Reopened |
|---|---|---|
| ARC90.SRC | Counterclockwise quarter-circle from (2,0) to (0,2). | Trailblazer |
| ARC90.CNC | `N01` program with the `G03` arc. | Transedit |
| ARC90.@01 | Intermediate Tool 1 code with the same `G03` arc. | Transedit |
| ARC270.SRC | Clockwise three-quarter circle from (2,0) to (0,2). | Trailblazer |
| ARC270.CNC | `N01` program with the `G02` arc. | Transedit |
| ARC270.@01 | Intermediate Tool 1 code with the same `G02` arc. | Transedit |

## Canoe paddle blade pattern

This first-tool drawing was made from a blank screen in the film. It is 24 inches long and 6 inches wide. The shaft stub is 6 inches long and 1½ inches wide. The guides are uprights at X 0 and 6, horizontals at Y −3, −0.75, 0.75 and 3, and a radius-3 circle at (21, 0). The plotted path starts at (0, −0.75), follows the lower side, takes the counterclockwise right semicircle from (21, −3) to (21, 3), and returns along the upper side to close at the start.

| File | Contents | Reopened |
|---|---|---|
| PADDLE.SRC | Seven construction objects, nine plotted points, a window of X −2 to 26 and Y −7 to 7, and empty Add Code fields. | Trailblazer |
| PADDLE.CNC | Combined program with `N01`, a `G20` start row, seven straight moves, one `G03 X21.0 Y3.0 I0.0 J3.0` arc, and the `M00` and `%` terminators. | Transedit |
| PADDLE.@01 | First-tool block with the same start row and moves. It retains the program’s original padding bytes. | Transedit |
