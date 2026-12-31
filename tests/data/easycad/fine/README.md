# Small EasyCAD drawings, one thing at a time

These were made by typing commands in EasyCAD for Windows 4.50 under Windows 3.1. `scripts/` has what was typed for each, with every number, and running one with **File → Script** makes the drawing again. `screen/` has what the program then showed at 640 × 480, cut down to the 594 × 412 dots of the drawing.

The first view in each file, "Startup", is what the picture shows. It says how wide and high that is and where its middle goes, and the drawing is as big as fits both. The angle and length of everything else is in the scripts.

| Files | Contents |
|---|---|
| `LSTY` | Line patterns 0 to 17, upwards from y = 0. Each is 1 unit long and the lines are 3 long. |
| `LSTV`, `LSV2` | The same with their patterns scaled to the view. In `LSV2` two have lengths of 2 and .5, which makes no difference, and the top one isn't scaled to the view. |
| `LSTW` | Pens from 1 to 7 dots wide, with pattern 3 or 10. |
| `FSTY` | Fill patterns 0 to 63 in rows of eight from the bottom, each with a line round it. The last 26 are empty. |
| `OPAQ` | On blue, a solid green box behind three others: a pattern, the same one see-through, and an empty one that isn't. Above are a box whose style has neither a line nor a fill, and a circle and an arc with dashes. |
| `MISC` | On blue, lines, a path, wide paths with three styles, a wide box and part of an ellipse. |
| `WDSH` | Wide paths whose styles have dashes: with nothing in them, solid without a line round them, and with a pattern. |
| `ARR0` | The five arrowheads, at one end of a line and at both. |
| `CURVS`, `EARC` | Splines, open and closed, a ring, a hexagon, and parts of circles and ellipses, one of them wide. |
| `TEXT1`, `TJUST` | The styles of a text, one that's twice as wide and one at 30°. Then the nine places that a text can have around its point. |
| `DLIN`, `DLN4`, `DLN5`, `ZDIM`, `DROT` | Dimensions with their text inside and outside. |
| `DOVR`, `DSTY`, `DALO` | Dimensions with the text over the line, under it or turned with it, and one with a prefix, a suffix and four decimals. |
| `DAN1`, `DAN2`, `DRAD`, `DRIN` | Angles, radii and diameters. In `DRIN` the arrows start inside the circle. |
| `LAYR` | Lines on the layers Shown, Hidden, Frozen and Standard. The second is hidden and the third is frozen. |
| `GRUP`, `GRP1`, `GRP2`, `GR70` | Groups. In `GRP2` each is in the next one, and `GR70` has 70 of them, side by side. |
| `SYM2` | A symbol with two copies of another. Then one copy was placed at 30° in a dialog, so its script doesn't have that. |
| `UNIT` | A line of 100 and a point, in millimetres. |

The arrow of a white mouse pointer is in the pictures too.
