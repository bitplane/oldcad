# OCAD 6 test maps, one thing each

Made in OCAD 6.10 (Hans Steinegger Software, later OCAD AG), the free English version, under Wine. They add to the
older set in the folder above, which has more in each map. All are our own drawings. The symbols are our own,
as in `symbols.ocd` there, made from the empty symbol set.

For each NAME:

| File | What |
|---|---|
| `NAME.ocd` | the map as OCAD saved it |
| `NAME.eps` | printed by OCAD to EPS at 1:10000: the exact shapes. Unit 0.01 mm |
| `NAME-mm.dxf` | DXF exported by OCAD, in mm on paper. Not for `empty`, `line-deleted` and `line-optimized`, which have nothing to export |
| `NAME.bmp` | OCAD's own BMP export at 300 dpi, cut to the objects. Only `area-hole`, `area-hatched`, `rect-grid`, `text-accents` |
| `pictures/NAME.png` | the screen after starting OCAD again and opening the map |


Places are x,y in mm on paper, y up, 0,0 in the middle. They were clicked, not typed (OCAD has no typed positions),
on whole screen dots, so the numbers in the files are exact. `notes/check.py FOLDER` reads every map and compares it with them.
Colours and symbols: see `../README.md`. The scripts that drew them are `notes/mk.py` and `notes/exp.py`; they run from a folder `s/` in `~/work/ocad`, beside the Wine prefix.

Pictures are at 4X (12.5 pixels to 1 mm) with the grid at 10 mm, except `far-line` (0.25X) and `tiny-line` (32X).
Some look alike because the change doesn't show: `base-line`, `line-cut`, `sym-round-ends` (at this size),
`sym-renamed`, `sym-protected`, `colour-renamed`, `info-text`, `offset-large`; `line-deleted`, `line-optimized`, `sym-hidden`, `text-empty` and `empty` show nothing;
`two-lines` / `lines-merged`, `bend` / `bend-normal`, `polyline-closed` / `rectangle` look alike.

## Maps

| Map | What is in it | Pair of | What differs | Opened again |
|---|---|---|---|---|
| `empty` | New map from OCAD's "Empty Symbol Set". No symbols, no objects, one colour (Black) |  |  | yes |
| `base-line` | Symbol 201 (black, 0.3 mm), straight tool, -20,0 to 20,0 |  |  | yes |
| `line-symbol` | The same line, Change symbol to 202 (blue, 0.8, round ends) | `base-line` | symbol number and extent of the object | yes |
| `line-moved` | The line dragged by its left end to -20,10 to 20,10 | `base-line` | y of both points | yes |
| `line-deleted` | The line deleted with Delete. Its index entry stays, with symbol 0 | `base-line` | index entry | yes |
| `line-optimized` | line-deleted after Extras > Optimize/repair. No index block at all | `line-deleted` | the entry is gone | yes |
| `line-duplicated` | Duplicate object button. The copy is -17.6,-2.4 to 22.4,-2.4 | `base-line` | second object | yes |
| `line-rotated` | Rotate object: centre 0,0, dragged from 16,0 to 0,16. Now 0,-20 to 0,20 | `base-line` | points | yes |
| `line-cut` | Scissors at 0,0. Two objects | `base-line` | two objects | yes |
| `two-lines` | -20,0 to 0,0 and 0,0 to 20,10 |  |  | yes |
| `lines-merged` | Both picked, Edit > Merge. One line of three points, two deleted entries stay | `two-lines` | one object | yes |
| `bend` | Straight tool: -20,-10, 0,10, 20,-10. The middle point has the corner mark |  |  | yes |
| `bend-normal` | The middle point made a normal point | `bend` | corner mark gone | yes |
| `bend-point-removed` | The middle point removed. -20,-10 to 20,-10 | `bend` | one point less | yes |
| `polyline-closed` | Straight tool round -20,-10 20,-10 20,10 -20,10 and back to the start, 5 points |  |  | yes |
| `rectangle` | Rectangular tool, the same corners. It writes the same 5 points | `polyline-closed` | nothing that the numbers show | yes |
| `fence` | Symbol 208, strokes to the left, -20,0 to 20,0 |  |  | yes |
| `fence-reversed` | Reverse line object. The points are in the other order and the strokes on the other side | `fence` | order of points | yes |
| `curve` | Curve tool: drag -20,0 to -20,12, then 20,0 to 20,-12. One Bezier: -20,0, handles -20,16 and 19.99,16, end 20,0 |  |  | yes |
| `circle` | Circle tool, dragged from -10,0 to 10,0, symbol 201. Radius 10, four Bezier pieces |  |  | yes |
| `ellipse` | Ellipse tool: axis -20,0 to 20,0, then to 0,10. Radii 20 and 10 | `circle` | the radii | yes |
| `point` | Symbol 101 at 0,0 |  |  | yes |
| `point-arrow` | Symbol 103 at 0,0, not turned. Arrow from -1.5,0 to 1.5,0 |  |  | yes |
| `point-arrow-90` | 103 at 0,0, dragged to the left. Angle 90 degrees: points up | `point-arrow` | angle | yes |
| `area-square` | Symbol 302 (grey), -10,-10 to 10,10, 4 points |  |  | yes |
| `area-hatched` | Symbol 303 (lines at 45 degrees), the same square | `area-square` | symbol | yes |
| `area-hatch-turned` | Direction of area patterns, dragged upwards: angle 45 in the object, so the lines are upright | `area-hatched` | angle | yes |
| `area-hole` | Cut hole: -4,-4 to 4,4. The old copy without the hole stays as a deleted entry | `area-square` | hole points | yes |
| `area-bordered` | Symbol 205 picked, Fill or make border. A line with the area's 4 points, so no edge on the left side | `area-square` | second object | yes |
| `rect-symbol` | Symbol 501 (rectangle, corner radius 2), -20,-10 to 20,10 |  |  | yes |
| `rect-grid` | Symbol 502 (red, cells 10 x 8, 2 cells without a number get "R"), -20,-12 to 20,12 |  |  | yes |
| `rect-grid-off` | Grid "On" unticked in the symbol. Grid flags 0 instead of 3 | `rect-grid` | flags at symbol offset 354 | yes |
| `rect-grid-all-numbered` | Unnumbered cells set to 0 | `rect-grid` | number at offset 364 | yes |
| `text` | Symbol 401 (Arial 12), "OCAD" at 0,0 |  |  | yes |
| `text-accents` | At -20,0: "äöü ß é è ñ ç ø µ ° € ½" |  |  | yes |
| `text-long` | At -30,0: "abcdefghij0123456789" ten times, 200 letters. Typing it left a deleted entry |  |  | yes |
| `text-lines` | At 0,0: "one", "two", "three" on three lines (CR LF) | `text` | text | yes |
| `text-empty` | Text placed at 0,0 and nothing typed. OCAD keeps the object |  |  | yes |
| `text-rotated` | "OCAD" turned by 45 degrees with Rotate object | `text` | angle | yes |
| `text-box` | A box dragged from -20,10 to 20,-10 with "OCAD" in it (kind 5) | `text` | kind and points | yes |
| `line-text` | Symbol 406 on the line -20,0 to 20,0: "OCAD line text" |  |  | yes |
| `text-size` | Symbol 401 changed to 24 pt | `text` | size in the symbol | yes |
| `text-font` | Symbol 401 changed to Times New Roman | `text` | font name | yes |
| `text-centred` | Symbol 401 changed to centred | `text` | alignment | yes |
| `sym-width` | Symbol 201 made 1.00 mm wide | `base-line` | offset 350 | yes |
| `sym-colour` | Symbol 201 in Red (colour 3) | `base-line` | offset 348 | yes |
| `sym-round-ends` | "Round line ends" ticked | `base-line` | offset 352 | yes |
| `sym-renamed` | Symbol 201 named "Renamed line" | `base-line` | name | yes |
| `sym-renumbered` | Symbol 201 renumbered 999.1. **The object still says 201**, which no symbol has now, and is drawn as a thin grey line | `base-line` | number of the symbol only | yes |
| `sym-dashed` | Main length 4, main gap 2 | `base-line` | offsets 358 and 362 | yes |
| `sym-hidden` | Symbol > Hide on 201. Nothing is shown or printed | `base-line` | symbol status 2 | yes |
| `sym-protected` | Symbol > Protect on 201 | `base-line` | symbol status 1 | yes |
| `colour-cmyk` | Colour "Black" set to 50 percent black | `base-line` | colour table | yes |
| `colour-renamed` | Colour "Black" named "Ink black" | `base-line` | colour table | yes |
| `info-text` | File > Information: "First line of the information" / "Second line: Grße, 20 °C" (CR LF between; the ü that we typed didn't arrive) | `base-line` | info block, header offset 24 | yes |
| `offset-large` | Options > Scales: 1:10000, offset 500000 and 6000000 m | `base-line` | settings only; paper points are the same | yes |
| `many-300` | Symbol 101 at -30,20, duplicated 299 times, each 2.4 right and 2.4 down. The last is at 687.6,-697.6. **Two index blocks** (256 entries each) |  |  | yes |
| `tiny-line` | 0,0 to 0.1,0, drawn at 32X | `base-line` | points | yes |
| `far-line` | -384,-256 to 384,256, drawn at 0.25X | `base-line` | points | yes |

## Not here

- Versions 7 and 8, and older ones: OCAD 6 saves only its own version.
- Freehand, curves with smoothing, frames with a turned box, cut road edges, crossing roads, colour order, partial map,
  import, grid lines, template, printing inks, scale and angle: they are in the folder above.
- Character set of a text symbol: every "Arial" line in the font list wrote 0.
- GPS points and the CRT table of the DXF import: not tried.
- Arcs, dimensions, layers, 3D: OCAD 6 has none. Symbols take the place of layers.
