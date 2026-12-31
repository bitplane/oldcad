# MagnifiCAD 1.2 test drawings, one of each (Amiga, by Anders Granli, 1995-96)

Drawn and saved by MagnifiCAD 1.2 (public, unregistered build, 68020 executable) on an emulated A1200 with
Kickstart 3.1, 29 and 31 December 2026. `.cd2` is its only drawing format in this build (DXF export needs the
registered one); `plot/*.ps` are its PostScript prints of eight of them, as written. `Symbols/Standard/flag.symbol`
is the library file it made, which the symbol drawings refer to.

Unless said: work area X 0..572, Y 0..350 (one screen pixel is one mm), units mm, one layer 0 `Unnamed`, shown,
colour 13, fill 0, line type solid, weight 1. Coordinates in mm, X right, Y up. "base" is the line
(100,100)-(300,100). Pictures are `pictures/NAME.png`. "Opens" means opened again in MagnifiCAD after a restart and
pictured then; for the others the picture, if any, was taken right after saving.

## Objects

| File (`.cd2`) | Contents | Pair of: what differs | Opens |
| --- | --- | --- | --- |
| `empty` | Nothing (base with its line deleted). | base | yes |
| `base` | One Line (100,100)-(300,100). |  | yes |
| `point` | One Point (100,100). |  | yes |
| `rect` | Rectangle tool, corners (100,100) and (200,150). |  | yes |
| `rect3` | 3-point Rectangle (100,100), (180,160), (150,200); fourth corner (70,140). | rect: parameter 1 | yes |
| `circle` | Circle, centre (150,150), radius 50. |  | yes |
| `ellipse` | Ellipse, centre (150,150), radius point +60,+30. |  | yes |
| `ellipse2` | Radius point -60,-30. | ellipse: signs | yes |
| `arc` | Arc tool (clockwise), centre (150,150), clicks (200,150), (150,200): 270 degrees. |  | yes |
| `arc90` | Arc tool, second click (150,100): 90 degrees, drawn from (150,100) to (200,150). | arc: sweep | yes |
| `carc` | Counter-Arc, centre (150,150), (200,150) to (150,200): 90 degrees. |  | yes |
| `carc180` | Counter-Arc, (200,150) to (100,150): 180 degrees. | carc: sweep | yes |
| `pline` | Open Polyline (100,100), (200,100), (200,150). |  | yes |
| `plinec` | The same, closed (Shift on the last double-click). | pline: closed | yes |
| `pcurve` | Polycurve through input points (100,100), (150,150), (200,100), (250,150). |  | yes |
| `pform6` | Polyform, 6 sides, centre (150,150), first vertex (200,150). |  | yes |

## Attributes

| File (`.cd2`) | Contents | Pair of: what differs | Opens |
| --- | --- | --- | --- |
| `ltype1` | base with the second line type of the Lines menu (long dash). | base: line type | yes |
| `ltypes` | Eight lines x 100..300, line types in menu order from the top, y = 250, 220, 190, 160, 130, 100, 70, 40. |  | yes |
| `lweight1` | base with weight 2. | base: weight | yes |
| `lweights` | Four lines x 100..300, weights 1 to 4 at y = 200, 150, 100, 50. |  | yes |
| `color-line` | base in palette colour 9 (blue). | base: colour | yes |
| `colors` | Eight lines x 100..300 at y = 260 down to 50 by 30, palette colours 8 to 15 in order. |  | yes |
| `fill-solid` | rect with fill 1 (solid). | rect: fill | yes |
| `fill-hatch2` | rect with fill 2 (diagonal). | rect: fill | yes |
| `hatches` | Sixteen 50 x 60 rectangles, fills 0 to 15: x = 20 + 68 i, y = 220 (0..7) and 80 (8..15). |  | yes |

## Layers

| File (`.cd2`) | Contents | Pair of: what differs | Opens |
| --- | --- | --- | --- |
| `layers-two` | base on layer 0 and a line (100,200)-(300,200) on layer 5 `Walls`. |  | yes |
| `layer-hidden` | The same with layer 5 hidden (state 0). | layers-two: layer state | yes |
| `layer-other` | Layer 0 empty, base on layer 5 `Walls`. | base: layer | yes |
| `layer-renamed` | base with layer 0 renamed `Renamed`. | base: layer name | yes |

## Editing

| File (`.cd2`) | Contents | Pair of: what differs | Opens |
| --- | --- | --- | --- |
| `moved` | base moved by (20,80). | base | yes |
| `copied` | base and a copy moved by (20,80). | base | yes |
| `rotated` | base turned about (100,100) to end at (220,-60) (-53.13 degrees). | base | yes |
| `rect-rotated` | rect turned -90 degrees about (100,100). | rect | yes |
| `ellipse-rotated` | ellipse turned -90 degrees about (100,100): centre (150,50), radii stay 60 and 30. | ellipse | yes |
| `scaled` | base scaled by 2 about (100,100): ends at (500,100). | base | yes |
| `scale-nan` | base after Scale with the three points typed: the program wrote `NaN0.000000` for all four numbers. Draws nothing. | base | yes |
| `deleted` | lweights with the weight 2 line deleted; no trace of it is left. | lweights | yes |
| `rect-exploded` | rect after Explode: a closed Polyline. | rect | yes |
| `circle-exploded` | circle after Explode: a closed Polyline of 52 points. | circle | yes |

## Groups and order

| File (`.cd2`) | Contents | Pair of: what differs | Opens |
| --- | --- | --- | --- |
| `two` | base and a Circle, centre (200,200), radius 50, in that order. |  | yes |
| `grouped` | The two in a group. | two | yes |
| `grouped-nested` | That group and a line (350,50)-(450,150), grouped again. | grouped | yes |
| `ungrouped` | grouped after Ungroup. | two: nothing | yes |
| `order-back` | two after Move to back on the circle: circle first. | two: order | yes |

## Symbols (all refer to `Standard/flag.symbol`)

| File (`.cd2`) | Contents | Pair of: what differs | Opens |
| --- | --- | --- | --- |
| `symbol-parts` | The two rectangles the symbol was made from: (100,100)-(160,120) and (100,120)-(120,140). |  | yes |
| `symbol-once` | One instance at (0,0), where Place Symbol always puts it. |  | yes |
| `symbol-moved` | The instance moved to (200,150). | symbol-once: position | yes |
| `symbol-twice` | Instances at (200,150) and (300,200). | symbol-moved | yes |
| `symbol-grouped` | Those two in a group. | symbol-twice | yes |
| `symbol-exploded` | symbol-moved after Explode: two Rectangles with negated positions, (-200,-150)-(-140,-130) and (-200,-130)-(-180,-110). Off the work area, so the picture is blank. | symbol-moved | yes |

## Settings kept in the drawing, and numbers

| File (`.cd2`) | Contents | Pair of: what differs | Opens |
| --- | --- | --- | --- |
| `units-cm` | base, units cm. | base: unit | yes |
| `units-m` | base, units m. | base: unit | yes |
| `grid-25-line` | base, line grid, spacing 25; it also holds the view `Near`. | view-saved: grid | yes |
| `view-saved` | base with a saved view `Near`, offset (-5,-61), zoom 1. | base: view | yes |
| `negative` | Work area -1000..1000 x -700..700; one line (-503.496503,-300.699301)-(-104.895105,199.300699) (typed -500,-300 and -100,200, rounded to the pixel). |  | yes |

## Text (string at (100,100); `newtopaz.font` 8, plain, unless said)

| File (`.cd2`) | Contents | Pair of: what differs | Opens |
| --- | --- | --- | --- |
| `text` | `Hello`. |  | no, no picture |
| `text-empty` | An empty string. | text | no, no picture |
| `text-height` | `Hello`, height 24, bold italic. | text-bold-italic: height | no |
| `text-bold-italic` | `Hello`, bold italic (style 6). | text: style | no |
| `text-height-nofont` | `Hello`, height 24; the program wrote an empty font name and zeros (after Return in the Height field). | text-height: font | yes |
| `text-helvetica` | `Hello`, `helvetica.font`. | text: font | no |
| `text-topaz` | `Hello`, `topaz.font` (ROM font). | text: font | no |
| `text-long` | 63 characters of letters, digits and punctuation. | text | no |
| `text-accents` | `Cafe naive dèja` (Latin-1 byte E8). |  | no, no picture |
| `text-two` | `Second` at (100,100) and `Third` at (100,200). |  | no |

## Larger

| File (`.cd2`) | Contents | Pair of: what differs | Opens |
| --- | --- | --- | --- |
| `mixed` | layers-two plus a circle (420,250) r 29, ellipse (420,150) 49 x 20, hexagon (350,300) r 29, point (500,300), solid rectangle (350,30)-(450,80), open polyline (51,250), (100,300), (150,250), (200,300), polycurve (200,30), (230,80), (260,30), (290,80), Counter-Arc centre (80,50) r 50 sweep 88.854237, the flag symbol at (0,0). The line on layer 0 also carries fill 1. |  | yes |
| `many` | 100 lines: (10,10)-(30,20) repeated every 30 in x (16 columns) and 20 in y (7 rows, the last with 4). 100 is the limit of the unregistered program. |  | yes |

## Text does not open again

Every drawing with a text in a named font stops at "Loading MagnifiCAD file" and needs a restart, with `newtopaz`,
`topaz` and `helvetica` alike. `text-height-nofont`, with no font name, opens and draws no text.

## Not here, and why

- DXF export, ARexx: registered build only.
- Dimensions, splines beyond Polycurve, freehand: the program has no such tools. Enclosure (double lines) and Mirror:
  the tool cannot be selected, or is listed as unsupported.
- A turned or scaled symbol: Rotate and Scale left the instance as it was (scale 1, angle 0).
- A turned text: Rotate left its position as it was.
- Exact decimals by Element Information: pressing OK after changing a Line's position crashed the machine
  (Software Failure 8100 0005).
- Work area other than the two above; the program's own preferences files are in `../screen.mcadprefs`.

## Looking at the pictures

A stippled work area (`hatches`, `mixed`) is the program's own redraw fault after hatched objects, not part of the
drawing. The unit beside X and Y in a picture can still be that of the file opened before.

## Reading

`python3 ../../notes/read_mcad.py FILE.cd2` reads all of them; `scale-nan` gives `null` for the four broken numbers.
The layout is in `../../notes/format.md`.
