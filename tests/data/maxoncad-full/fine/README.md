# MaxonCAD 2.5: one-change test drawings

MaxonCAD 2.5 (30 April 1994) by Frank Müller, published by MAXON Computer GmbH, full release,
run in FS-UAE as an A1200. Made by script (`../../notes/tools/make-fine/`), with positions typed into
the X and Y fields unless a row says otherwise. Millimetres, Y up, angles counter-clockwise.

Each drawing `NAME` comes as `NAME.mcdraw` (MaxonCAD 2.0), `NAME.v1` (MaxonCAD 1.x), `NAME.dxf`, and as
page output `NAME.eps`, `.ps`, `.hpgl`, `.iff`, `.tif` (A4, drawing scale, centred). `pictures/NAME.EXT.png`
is the drawing file opened again after a restart. The page outputs were not opened: MaxonCAD cannot read them.

The layer is called `pair` (`mix` in `mix`), so that drawings differ only in the step named. Default pen:
thinnest solid line, colour 1. Default text: `standard.mcfont`, 3.5 mm, width 1.0, left-aligned.

| Drawing | Contents | Pair of, and what differs |
|---|---|---|
| `base-line` | line (20, −30)–(90, −30) | base |
| `line-colour` | the same line, colour 3 | `base-line`: colour |
| `line-dash` | the same line, pattern 4 (`m4`) | `base-line`: pattern |
| `line-width` | the same line, width 4 (`d4`) | `base-line`: width |
| `line-moved` | drawn as `base-line`, then moved by (0, −20) | `base-line`: position |
| `line-turned` | turned 30° about (20, −30); end at (80.62, 5) | `base-line`: rotation |
| `line-mirrored` | mirrored about the line y = −60; now at y = −90 | `base-line`: mirror |
| `line-scaled` | line (20, −30)–(90, −50), scaled 2 × 0.5 about its start: end (160, −40) | `two-lines` has other ends; no base file without the scaling |
| `numbers-negative` | line (−40, 25)–(−5.5, −12.25) | signs |
| `numbers-large` | line (−100000, 30000)–(250000.5, −75000.25) | float precision |
| `numbers-fine` | typed (20.001, −30.002)–(20.0254, −30.5005), stored rounded to 0.01 mm; and (33.3333, −40)–(66.6667, −40) | rounding |
| `scale-1-50` | new drawing at 1:50, line (1000, −1500)–(4500, −1500) | drawing scale |
| `origin-moved` | origin moved to (50, −50), then (20, −30)–(90, −30) typed; stored at (70, −80)–(140, −80) | `base-line`: origin |
| `two-lines` | (20, −30)–(90, −30) and (20, −60)–(90, −80) | base |
| `two-lines-one-deleted` | the second line deleted | `two-lines`: deletion |
| `two-lines-grouped` | both selected and grouped | `two-lines`: group |
| `layer-two` | first line on layer `pair`, second on a new layer `other` (active) | `two-lines`: layer |
| `layer-hidden` | as above with `pair` active and `other` hidden (S off, which also clears B) | `layer-two` |
| `layer-locked` | `pair` active, `other` visible but not editable (B off) | `layer-two` |
| `layer-renamed` | `other` renamed `renamed` (and it is the active layer) | `layer-two`: name |
| `arc-base` | arc, centre (60, −60), radius 20, start (80, −60), end (60, −40): 0°–90° | base |
| `arc-swapped` | the same points typed in the other order: **the same 0°–90° arc is stored** | `arc-base` |
| `arc-across-zero` | centre (60, −60), 315°–45°, radius 19.996 | crosses 0° |
| `arc-long` | centre and start as `arc-base`; the pointer led the long way round and clicked at the bottom: 0° to about 271° (by mouse) | `arc-base`: sweep |
| `circle-base` | circle, centre (60, −60), radius 25 | base |
| `ellipse-base` | ellipse, centre (80, −60), radii 30 × 20 | base |
| `ellipse-turned` | the same turned 45° | `ellipse-base`: rotation |
| `polygon-closed` | closed 5-sided polygon (20,−30) (90,−30) (90,−80) (55,−100) (20,−80) | |
| `polygon-smoothed` | open chain (20,−60) (40,−30) (60,−60) (80,−30) (100,−60). **Polygon glätten was tried and changed nothing**, so this is an ordinary open polygon | |
| `text-base` | `Abc 123` at (60, −60) | base |
| `text-height` | height 7 mm | `text-base` |
| `text-width` | width factor 2 | `text-base` |
| `text-centre`, `text-right` | centred, right-aligned on the same point | `text-base` |
| `text-font-complex`, `text-font-stdprop` | `complex.mcfont`, `stdprop.mcfont` | `text-base`: font |
| `text-italic` | italic switched on | `text-base`: style bytes |
| `text-underline` | underline switched on | `text-base`: style bytes |
| `text-rotated` | turned 45° about its anchor | `text-base`: angle |
| `text-lines` | `First line`, `Second line`, `Third line` from (20, −40), 4.9 mm apart | several lines |
| `text-long` | one line of 75 characters from (5, −60) | long string |
| `text-special` | `A: ÄÖÜäöü ß ø¢¤` at (40, −60) | 8-bit characters |
| `hatch-base` | square (20, −30)–(70, −80) given by points, default 45° lines, 3 mm: 22 strokes, no outline | base |
| `hatch-angle` | angle 0°: 17 strokes | `hatch-base` |
| `hatch-spacing` | size 6 mm: 10 strokes | `hatch-base` |
| `hatch-pattern` | pattern `Beton` (concrete) | `hatch-base` |
| `hatch-hole` | rectangles (20,−30)–(90,−90) and (40,−50)–(70,−70), hatched between them from their edges, pattern `Beton`: 857 strokes | hole |
| `dim-base` | line (20, −60)–(90, −60) with its horizontal dimension `70` at y = −35 | base |
| `dim-slash` | slashes instead of arrows | `dim-base` |
| `dim-decimals` | precision .01: `70.00` | `dim-base` |
| `dim-vertical` | line (40, −30)–(40, −90), vertical dimension `60` at x = 70 | |
| `dim-diameter` | circle (60, −60) radius 25 with a diameter dimension `50` placed towards (100, −25) | |
| `symbol-base` | symbol `pad` from `parts.mclib` at (40, −40) | base |
| `symbol-turned` | turned 30° about (40, −40) | `symbol-base` |
| `symbol-scaled` | scaled 1.5 × 0.5 about (40, −40) | `symbol-base` |
| `symbol-mirrored` | mirrored about x = 30; position (20, −40) | `symbol-base` |
| `symbol-exploded` | Symbol zerlegen: four lines in a group, no library reference | `symbol-base` |
| `many-lines` | 301 lines 8 mm long from x = 10, y = −10 down to −160 in steps of 0.5 | size |
| `mix` | line, circle, arc, ellipse, rectangle, hatch, dimension, text in two fonts, a `pad`, and a second layer `second` (colour 3, active) with one line | everything together |

`parts.mclib` is the library the symbol drawings refer to, by name only. It is also in the folder above.

## Not here

Splines and fills: the program has none that we found. Bring-to-front and send-to-back: no such command.
Polygon smoothing did not take. Nested symbols, attributes, standard parts (the `NOR` drawer is empty),
sheet sizes other than A4 and units other than millimetres were not made. Empty text cannot be entered.
The older set in the folder above has the empty drawing, points, freehand, elliptical arc, rectangle,
regular polygon, radius and angle dimensions, leaders, fillet, chamfer, trim, copies and merge.

## What the older formats lose (seen in the pictures, MaxonCAD 2.5 reopening its own files)

- **1.x** does not keep the font: the `complex` and `stdprop` texts come back in the standard font.
- **DXF** also loses the font, italic and underline, line width, the hidden state of a layer (both lines of
  `layer-hidden` show) and slash ends of dimensions (arrows come back). Ellipses come back as polylines.

DXF has no moved origin either: `origin-moved.dxf` shows its line at the absolute place.

Two things the pictures do not mean: they are zoomed to each drawing, so line lengths can't be compared between
them, and the title bar names the file and the active layer.
