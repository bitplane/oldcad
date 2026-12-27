# JIL2D Shareware 1b test drawings

The files were made in JIL2D on an emulated Atari ST. Each stem has a
native drawing (`.DWG`) and the same geometry saved as a figure
(`.FIG`). The PNG for each stem shows its geometry in JIL2D after
opening a test copy. The FIG files were opened as standalone geometry
through JIL2D’s binary reader. The drawing files are the original saves.

Coordinates here are the numbers used in the program. Unless noted,
the line style is 1, the layer is 0 and the drawing scale is 1.
Several drawings share the same saved bytes despite different input.
These pairs test the program's choice of save origin and settings.

| Stem | Exact contents |
| --- | --- |
| EMPTY | Empty drawing |
| POINT | One point entered at (−1.25, 2.5), stored at (0, 0) |
| BASE | Open polyline (1, 2) → (4, 2) → (4, 5) |
| ENDX | BASE with the middle X changed to 5.25 |
| OFFSET | BASE moved by (+2, +3) before saving |
| ENDED | BASE with the line ended before saving |
| TWO | BASE followed by a new line (−1.25, −0.5) → (0.75, 1) |
| LAYER | BASE on layer 19 |
| DASH | BASE in line style 3 |
| STYLES | Seven horizontal lines from X = 1 to X = 4 at Y = 0.4, 0.8, 1.2, 1.6, 2, 2.4 and 2.8. Their styles are 1 to 7 in ascending order. |
| CONSTR | BASE marked as construction geometry |
| OUTLINE | Closed outline (1, 2) → (5, 2) → (5, 3.5) → (2.5, 4.5) → (1, 4) → (1, 2) |
| RHATCH | The OUTLINE boundary with steel crosshatching at 45° and spacing 0.45. It stores 18 clipped strokes. |
| RTEXT | Open line chain (1, 2) → (5, 2) → (5, 3.5). The standalone label `Tab` is attached at (2, 3), height 0.5 and angle 0°. |
| CIRCLE | Centre (2.75, 3.25), radius 1.25 |
| ARC | Circular arc made by entering (4, 2), (3, 3), (2, 2) and running `arc3` |
| ARC2 | ARC followed by `reverse`. The saved control points reopen with no arc visible. |
| MEASURE | Horizontal dimension from (1, 2) to (5, 2), located through (3, 3.25), displays 4.00 |
| VDIM | Vertical dimension from (1, 2) to (1, 5), located through (2.75, 4), displays 3.00 |
| SKDIM | Sloping dimension from (1, 2) to (5, 4), located through (2, 5), displays 4.47 |
| UNITS | BASE with the interface unit buffer set to mm before numeric entry |
| SCALE | BASE with drawing scale set to 2 |

The active-point cases use that point as the origin on save. `ENDED`
shows the preserved positions when the line was ended first. For
example, the stored coordinates for `BASE` are (−3, −3), (0, −3) and
(0, 0). The related FIG and DWG files differ only in their final word.

`RTEXT` uses the original 198-byte files. The fixed 32-byte area
at offsets `0x5c–0x7b` is zero in this pair. In a previous save of
the same drawing it held scraps of the numeric commands. The word
at `0xae` also changed between those two saves and is treated as a
raw value. The label and line chain reopened from both formats.
The named DWG and FIG views show the two formats separately.

JIL2D reopened the single-point file. Fitting a view around it produced
the message “small side on corner rectangle.”

## Additional 1b drawing cases

The files below are the first saves from JIL2D. A fresh copy of each DWG
and FIG was opened with `.read-binary` in a fresh emulator session with the
standard fonts and figure library. Each has its own screenshot in
`pictures/`, named `STEM.DWG.png` or `STEM.FIG.png`. The program can
display loaded geometry in dashed selection strokes. Those strokes are a view
state. The cases use layer 0 and style 1 for ordinary geometry.

| Stem | Exact contents |
| --- | --- |
| ANGULAR | Elbow (1, 2) → (4, 2) → (4, 5) and an angular dimension using the same three points plus label-placement point (2.5, 3.5). Displays 90.0°. |
| BALLOON | Baseline (1, 1) → (6, 1) and leader from (2, 2) to a balloon centred at (4, 3), with the default diameter 9/16 and the letter `A` at height 0.156. It includes the standard `arrow` instance at (2, 2). |
| DIAMIN | Circle centred at (3, 4), radius 1.25, and the inside diameter layout with points (4.25, 4), (3, 4), (5.5, 5.75), created with `.dimension 6 #.##DIA`. It displays `2.50DIA`. |
| ELLIPSE | Ellipse centred at (4, 3), major axis 5, minor axis 2, start and end angles 0° and 360°, and rotation 30°. The installed ellipse macro writes a single 73-point polyline. |
| FILLET | Elbow (1, 2) → (4, 2) → (4, 5) with a radius 0.5 fillet at (4, 2). The tangent points are (3.5, 2) and (4, 2.5), with arc centre (3.5, 2.5). The native record combines straight segments with the arc. |
| LABEL | Baseline (1, 1) → (6, 1) and leader from (2, 2) to (4, 3), with an arrow instance at (2, 2). The Label tool adds a short horizontal landing and text `Edge` at height 0.156. |
| POLYGON | A regular pentagon created with Polygon, centre (4, 3) and circumradius 2. The built-in close operation joins the last stored point back to the first. |
| RADIN | Same circle and dimension points as `DIAMIN`, using `raddim 2` to place an inside radius dimension. It displays `1.25R`. |
| RADPAIR | Two circles, at (3, 4) and (8, 4), each with radius 1.25. The outside radius dimension uses (4.25, 4), (3, 4), (5.5, 5.75). The outside diameter dimension uses (9.25, 4), (8, 4), (10, 6). Labels show `1.25R` and `2.50DIA`. |
| ROTATED | Open line (1, 2) → (5, 2) → (5, 4), with the standalone label `Tab A` anchored at (2, 3), height 0.5, rotation 30°, justification (−1, −1). |
| SYMBOLS | Baseline (1, 1) → (5, 1), an `arrow` instance at (2, 2), 90°, scale 0.75, and a `finish` instance at (4, 2), 0°, scale 1. Both definitions come from the startup `STANDARD.LIB`. |
| TOLDIM | `MEASURE`'s three horizontal dimension points with a symmetric tolerance of 0.03. It displays `4.00±0.03`. |
| VISGAP | The BASE elbow's input points, followed by Shift+X and Visibility, then an ended line. It stores all three positions. Only the vertical segment between (4, 2) and (4, 5) is visible after reopening. |

`PART.MON` and `PART.PI3` are the monochrome screen-file exports of the
same pentagon, with selection cleared and the grid hidden. Both were viewed
with `read-mon` after clearing the sheet. The PNG for each in `pictures/`
shows its reopened display, including the waiting pointer. The screen files
carry the full 640 × 400 display and are separate from the editable polygon.

`STEP.FNT` is a one-character font made from an original three-point
chevron (65, 0.8) → (65.4, 0) → (65.8, 0.8). X = 65 selects the `A`
cell. The screenshot shows it reloaded into font slot 0 and used to render
`AAA` above a baseline the program drew on a blank sheet. Each `A` appears
as the original chevron. The font file contains only that glyph.

## Feed-grinder wrench

The tutorial drawing is a flat, open-ended wrench for a square cleanout
plug that measures 1.50 inches across its flats. The opening is 1.56
inches wide and 1.50 inches deep. The wrench is 9 inches long. Its
straight handle is 1 inch wide, and the 3/8-inch hanging hole is centered
3/4 inch from the right end. The sheet marks the 1.56-inch opening,
9.00-inch overall length and 3/8-inch drill diameter.

The outline runs through these points in inches, in drawing order.

```text
(1, 4.25)  (1, 3.78)     (2.5, 3.78)  (2.5, 2.22)
(1, 2.22)  (1, 1.75)     (2, 1.5)     (3.25, 1.5)
(4.5, 2.5) (9.5, 2.5)   (10, 2.75)  (10, 3.25)
(9.5, 3.5) (4.5, 3.5)   (3.25, 4.5)  (2, 4.5)
(1, 4.25)
```

The hole is centered at (9.25, 3). The drawing uses layer 0, style 1
and drawing scale 1.

| File | Contents and reopen check |
| --- | --- |
| WRENCH.DWG | The first native save from the film. Reopened with File1 > edit. |
| WRENCH.FIG | The same editable drawing as a standalone figure. Reopened with the binary reader. |
| WRENCH.MON | The complete 640 × 400 monochrome sheet as a MONOVIEW screen file. Reopened in JIL2D. |
| WRENCH.PI3 | The same view in Atari high-resolution monochrome screen format. Reopened in JIL2D. |

The DWG and FIG retain the fractional diameter record. The workshop's
subset reader stops at that record, so the reopen checks use JIL2D.
