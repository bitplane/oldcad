# Thinking2D 3.0 test drawings

These were drawn and saved in Thinking2D 3.0. Each file reopened after
the program was closed and started again. Use **Last Step** to see
the finished drawing. The coordinates below are signed native values
in file order. RGB values are decimal.

The paired files change one property at a time. Black-solid and
red-solid differ in colour. Red-solid and red-dash differ in pen
style. Red-box and hatch differ in fill style.

## arcs.2d

- Arc. `CArc` at (3000, -2750), (5250, -4250), (6250, -3500), (4000, -2000). RGB (0, 0, 0).
- Chord. `CChord` at (8000, -2750), (10500, -4250), (11250, -3500), (8750, -2000). RGB (0, 0, 0).
- Filled Chord command. `CPieFill` at (13000, -2750), (15000, -4250), (15750, -3500), (14000, -2000). RGB (0, 0, 0).
- Pie. `CPie` at (3000, -6750), (5250, -8500), (6000, -7500), (4000, -6000). RGB (0, 0, 0).
- Filled Pie command. `CPieFill` at (8000, -6500), (11000, -8500), (11750, -7500), (9000, -5750). RGB (0, 0, 0).
- Sine-like curve. `CTrigon` at (12750, -7000), (17000, -8000). RGB (0, 0, 0).
- Sine-like curve. `CTrigon` at (14000, -7250), (15000, -5750). RGB (0, 0, 0).

## bezier-trial.2d

- Bézier with two displaced controls. `CBezier` at (4750, -4250), (5750, -2500), (8500, -6500), (9750, -5250). RGB (255, 0, 0).

## black-solid.2d

- Solid line. `CLine` at (3000, -3500), (7250, -2500). RGB (0, 0, 0).

## empty.2d

Empty drawing, two zero bytes.

## hatch.2d

- Diagonal Cross fill. `CRectFill` at (3500, -3500), (6500, -5750). RGB (255, 0, 0).

## labels.2d

- Standalone text. `CText` at (5250, -4000), (5250, -4000). RGB (0, 0, 0). Label `TAB 7`.
- Measured line. `CMeasure` at (5250, -5250), (10500, -5250). RGB (255, 0, 0). Label `5250`. The stored label has one trailing space.

## line-box.2d

- Solid line. `CLine` at (3750, -3750), (6000, -2250). RGB (0, 0, 0).
- Outlined rectangle. `CRectangle` at (7750, -3000), (12000, -6000). RGB (0, 0, 0).

## plate.2d

- Rounded plate outline. `CRectRound` at (4750, -3000), (13500, -7750). RGB (0, 0, 0).
- Small radial hole. `CCircle` at (6250, -5000), (6750, -4500). RGB (0, 0, 0).
- Larger radial hole. `CCircle` at (11500, -6250), (12500, -5250). RGB (0, 0, 0).
- Measured width. `CMeasure` at (4750, -8500), (13500, -8500). RGB (0, 0, 0). Label `8750`. The stored label has one trailing space.

## red-box.2d

- Solid fill. `CRectFill` at (3500, -3500), (6500, -5750). RGB (255, 0, 0).

## red-dash.2d

- Dashed line. `CLine` at (3000, -3500), (7250, -2500). RGB (255, 0, 0).

## red-solid.2d

- Solid line. `CLine` at (3000, -3500), (7250, -2500). RGB (255, 0, 0).

## shapes.2d

- Filled rectangle. `CRectFill` at (1500, -250), (3250, -1250). RGB (0, 0, 0).
- Rounded rectangle. `CRectRound` at (4750, -250), (7500, -1500). RGB (0, 0, 0).
- Filled rounded rectangle. `CRectRoundFill` at (9250, -500), (12000, -2000). RGB (0, 0, 0).
- Ellipse. `CCircle` at (1000, -3000), (3750, -4250). RGB (0, 0, 0).
- Filled ellipse. `CCircleFill` at (5000, -2750), (7000, -4500). RGB (0, 0, 0).
- Radial circle. `CCircle` at (8750, -5000), (11250, -2500). RGB (0, 0, 0).
- Filled radial circle. `CCircleFill` at (13293, -5457), (16207, -2543). RGB (0, 0, 0).

The pictures directory contains a capture for every drawing after opening and selecting Last Step. On a fresh Wine launch, the standalone lettering in `labels.2d` renders oversized and extends outside the viewport. The measured label stays visible.

## Additional command coverage

The following files were made in Thinking2D 3.0. Each was opened in a fresh launch and advanced to Last Step. The drawing records use schema 3. All geometry is black with a one-unit solid pen unless a row specifies another colour or width. The PNG links are captures of the reopened sheets.

| Drawing | Contents in drawing order |
| --- | --- |
| `connected-lines.2d` | Four Centric Line strokes. Three radiate from (3750, −3500) and one uses the reset origin (3750, −7250). Two End Connected Line chains follow. The first has three visible segments and the second has two. Each chain starts with a zero-length line at its starting point. Reopened sheet |
| `parallel-lines.2d` | One Parallel Line drag. The base line goes from (4750, −4750) to (10500, −3250). The second has an offset of (+63, −241) at both endpoints, from the 250-unit parallel-distance setting. Reopened sheet |
| `fill-styles.2d` | Fourteen black filled rectangles in menu order. Top row across is Solid Fill, Diagonal Down, Cross Fill, Diagonal Cross, Diagonal Up. Middle row is Horizontal Fill, Vertical Fill, Bit Arrow, Bit Big Cross, Bit Circle. Bottom row is Bit Horizontal Sine, Bit Vertical Sine, Bit Small Cross, Bit Diamond. The stored style values in the same order are 1, 2, 3, 4, 5, 6, 7, 8, 10, 9, 12, 14, 13, 11. Reopened sheet |
| `pen-styles.2d` | Seven horizontal strokes from x = 4000 to x = 10500. Top to bottom are the five pen styles in menu order at width 1, then two solid lines at widths 1 and 4. Reopened sheet |
| `radial-mode.2d` | One radial square, one radial rounded square, an ordinary elliptical outline drawn with the Ellipse tool while Radial Tool was on, and a circular quarter arc. The four outlines store centre flag 4 and pen width 1. Reopened sheet |
| `concentric-pairs.2d` | Circle, rectangle and ellipse, each with its concentric outer outline. The outer bounding boxes extend 250 units beyond the inner ones on each side. The six records all have centre flag 1. Reopened sheet |
| `threads.2d` | Two horizontal waves and one vertical wave. The `CTrigon` parameter pairs are (10, 0), (10, 0) and (13, 1). The final mark was made after raising Thread Distance and checking Flip to Vertical Axis. Reopened sheet |
| `freehand.2d` | One zigzag freehand stroke stored as six connected solid `CLine` records of width 4. The shared vertices are (4750, −2500), (5500, −3000), (6500, −3500), (7500, −3000), (8500, −2000), (9250, −3500), (10500, −4000). Reopened sheet |
| `flood-solid.2d` | An outlined rectangle from (4000, −2500) to (9250, −5750), followed by a Solid Fill Brush click at (5250, −3500). The native file contains the brush operation even though the filled interior did not render under Wine. Reopened sheet |
| `rubber-stroke.2d` | A rectangle and circle, followed by a 12-unit white stroke from (4000, −3250) to (5250, −3250) crossing the rectangle's left edge. The circle is untouched. Reopened sheet |
| `capture-drag.2d` | A small reference rectangle, a diagonal line, a larger rectangle, a duplicate of the diagonal in place, and a copy of the larger rectangle offset by +7135 in X. Made with Start Capture, End Capture and a drag from a handle in Drag and Paste mode. Reopened sheet |
| `knuckle-joint.2d` | A generated joint from dialog inputs Load F = 10, Ft = 50, Fs = 30, Fc = 80. There are 32 line records (28 black, 2 red, 2 blue), 21 black arcs, a black rectangle, and two circles (black and blue). Reopened sheet |
| `flood-red-pair.2d` | Same rectangle, brush seed and fill style as `flood-solid.2d`. The brush colour changes from black to pure red, at byte offset 90. The rest of the file is byte-for-byte identical. Reopened sheet |
| `invert-x.2d` | A copy of `line-box.2d` after InvertX. Every X is replaced by 27195 minus its original X. Y, colour and pen fields are unchanged. Reopened sheet |
| `invert-y.2d` | A copy of `line-box.2d` after InvertY. Every native Y is replaced by −20396 minus its original Y. X, colour and pen fields are unchanged. Reopened sheet |
| `zoom-in.2d` | A copy of `line-box.2d` after one Zoom In. The two endpoint pairs are (4687, −4687), (7500, −2812), and the rectangle bounds are (9687, −3750), (15000, −7500). The original coordinates were multiplied by 1.25 and truncated toward zero. Reopened sheet |

## piesafe.2d

Pierced tin panel drawn and saved in Thinking2D 3.0 for the
film. Open the file and choose **Last Step**
to see the full drawing. Reopened sheet.

The 270 × 300 mm blank is drawn at half scale. In High Metric units
(hundredths of a millimeter), the black three-pixel outline spans
13,500 × 15,000. Six open black circles mark nail centers 20 mm in
from the sides of the tin. The top and bottom pairs sit 20 mm from
their respective edges. The middle pair sits halfway down.

One gray dashed diamond and one gray dashed circle guide the 33 solid
teal punch centers. The center mark is surrounded by 12 marks laid out
along the circular guide and 20 along the diamond. Each symbol has a
radius of one medium grid interval. Four light-gray witness lines lead
to the black measurements `270 MM` and `300 MM`, entered as full-size
shop dimensions. The file stores 52 steps, including the zero-length
first pick of the diamond's connected line.
