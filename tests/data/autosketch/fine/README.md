# AutoSketch 5.01 fine test drawings

One kind of thing per file, made in AutoSketch 5.01 (Autodesk, 6 February 1998, from the March 2000 PC Plus disc) under Wine. Points were typed into the program's absolute coordinate box; units are inches on an 8.5 x 11 page. All are drawn from `base.skf`'s settings. Angles, scales and colours were set in the program's own dialogs.

Every SKF here was opened again after a restart, with the title bar checked, and `pictures/` has what the program showed. `python3 -I ../../read_skf.py FILE.skf` reads them; the layout is in format.md.

## Native drawings

| File | What is in it | Pair of: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| base.skf | one line (1,1)-(5,1), black, solid, thinnest, layer 1. The other line files start from this |  | png | yes |
| line-deleted.skf | base with the line deleted: no entity left | base: line deleted | png | yes |
| line-fraction.skf | line (1.2345678, 2.3456789)-(6.5, 3.000001) | base: coordinates | png | yes |
| line-negative.skf | line (-3,-2)-(5,1). Picture zoomed to extents | base: negative start | png | yes |
| line-large.skf | line (0,0)-(1000000, 0.000123). Picture zoomed to extents | base: large and small numbers | png | yes |
| line-translated.skf | base moved by Transform, Translate from (1,1) to (2,3): now (2,3)-(6,3) | base: moved | png | yes |
| line-mirrored.skf | base mirrored in the axis (3,2)-(5,2): now (1,3)-(5,3) | base: mirrored | png | yes |
| line-angle45.skf | base with Edit Bar angle 45: from (1,1), length 4 | base: angle | png | yes |
| red.skf | base in red | base: colour | png | yes |
| thick.skf | base with width index 2 | base: width | png | yes |
| dash.skf | base in Short Dash | base: line style | png | yes |
| bylayer.skf | base with colour By Layer | base: colour | png | yes |
| layer2.skf | base, plus a second layer L2 which is current. The line stays on 1 | base: layer added | png | yes |
| onl2.skf | the line moved to layer L2 | layer2: entity's layer | png | yes |
| masked.skf | line on L2, L2 masked (hidden) | onl2: layer state | png | yes |
| layer-background.skf | L2 set to Background (drawn grey) | onl2: layer state | png | yes |
| layer-editable.skf | L2 set to Editable | onl2: layer state | png | yes |
| layer-renamed.skf | L2 renamed WALLS | onl2: layer name | png | yes |
| grid05.skf | snap interval 0.5 instead of 0.25 | base: grid | png | yes |
| scale2.skf | scale 1 inch on paper = 2 inches | base: scale | png | yes |
| meters.skf | display units metres (geometry stays in inches) | base: units | png | yes |
| title.skf | drawing title TITLE1 | base: title | png | yes |
| view-saved.skf | a saved view named DETAIL | base: view | png | yes |
| field-defined.skf | a string field PART defined, not assigned | base: field | png | yes |
| field-value.skf | PART = BOLT-7 on the line | field-defined: value | png | yes |
| circle.skf | circle centre (3,3) radius 1 |  | png | yes |
| arc3.skf | 3-point arc (2,3) (3,4) (4,3): centre (3,3), radius 1, 0 to 180 degrees |  | png | yes |
| arc-across0.skf | 3-point arc (3,2) (4,3) (3,4): centre (3,3), radius 1, across 0 degrees |  | png | yes |
| arc-across0-reverse.skf | the same arc picked from (3,4) to (3,2) | arc-across0: pick order (stored the same) | png | yes |
| ellipse.skf | Ellipse Rectangle (1,1)-(5,3), 36 segments |  | png | yes |
| ellipse-axes.skf | Ellipse Axes, points (2,3) (6,3) (4,4): centre (4,3), semi-axes 2 and 1 |  | png | yes |
| marker.skf | point marker at (3,3) |  | png | yes |
| line-double.skf | Line, Double from (1,1) to (5,1): two lines at y 0.875 and 1.125 |  | png | yes |
| line-multiple.skf | Line, Multiple (1,1) (3,3) (5,1): two lines |  | png | yes |
| polyline-open.skf | polyline (1,1) (3,3) (5,1) (7,3) |  | png | yes |
| polygon-irregular.skf | closed polygon (1,1) (5,1) (4,4) (2,3) |  | png | yes |
| rect.skf | rectangle (1,1)-(5,3) |  | png | yes |
| rect-negative.skf | rectangle (-2,-1)-(2,1). Picture zoomed to extents |  | png | yes |
| rect-rotated.skf | rotated rectangle from (1,1) (4,2) (3,4) |  | png | yes |
| hexagon.skf | regular hexagon, centre (3,3), one corner at (4,3) |  | png | yes |
| curve-fitted.skf | fitted curve through (1,1) (3,4) (5,2) (7,5) |  | png | yes |
| curve-spline.skf | spline with the same four points | curve-fitted: curve type | png | yes |
| solid.skf | rect with solid red fill | rect: fill | png | yes |
| hatch.skf | rect with Iron hatch, spacing 0.25 | rect: fill | png | yes |
| hatch-spacing05.skf | hatch spacing 0.5 | hatch: spacing | png | yes |
| hatch-rot45.skf | hatch entity rotation 45 degrees | hatch: angle | png | yes |
| hatch-plastic.skf | Plastic pattern | hatch: pattern | png | yes |
| rect-hole-hatched.skf | rectangles (1,1)-(6,5) and (2,2)-(4,4), both selected, then Draw, Hatch |  | png | yes |
| solids-red-under-blue.skf | red filled square (1,1)-(4,4), then blue (3,3)-(6,6) |  | png | yes |
| solids-blue-under-red.skf | the blue one moved to the back | solids-red-under-blue: order | png | yes |
| text.skf | TEST at (1,1), height 0.25, Liberation Sans (the box's font list) |  | png | yes |
| text-height05.skf | height 0.5 | text: height | png | yes |
| text-90deg.skf | height 0.5, angle 90 | text-height05: angle | png | yes |
| text-45deg.skf | angle 45 | text: angle | png | yes |
| text-font-serif.skf | Liberation Serif | text: font | png | yes |
| text-center.skf | CENTRE at (4,3), justified centre centre | text: justification | png | yes |
| text-right.skf | RIGHT at (4,3), justified right bottom | text: justification | png | yes |
| text-accents.skf | été à côté ünï ß ±° ø € (typed with capitals É and Ü; they arrived as small letters) |  | png | yes |
| text-lines.skf | three lines, FIRST LINE, SECOND LINE, THIRD, placed at (1,3) with the Text Editor |  | png | yes |
| text-long.skf | 303 characters, 001-abcdefghij to 020-abcdefghij then END, at (1,3). The screen wraps it; the file has no line break |  | png | yes |
| dimh.skf | horizontal dimension of (1,1)-(5,1), placed at (3,2) |  | png | yes |
| dim-vertical.skf | vertical dimension of (1,1)-(1,4), placed at (2,2). Picture zoomed to extents |  | png | yes |
| dim-aligned.skf | aligned dimension of (1,1)-(4,4), placed at (2,3) |  | png | yes |
| dim-rotated.skf | dimension turned 30 degrees, of (1,1)-(4,4), placed at (2,3) | dim-aligned: kind | png | yes |
| dim-angular.skf | lines (1,1)-(5,1) and (1,1)-(4,4), 45 degree angular dimension placed at (4,2) |  | png | yes |
| dim-radius.skf | circle (3,3) r 1 with a radius dimension, label at (5,4) |  | png | yes |
| dim-diameter.skf | the same circle with a diameter dimension | dim-radius: kind | png | yes |
| dim-center.skf | the same circle with a centre mark | dim-radius: kind | png | yes |
| dim-ordinate.skf | ordinate dimension of point (3,2), label at (4,2) |  | png | yes |
| dim-leader.skf | leader (1,1) (2,3) with the text NOTE |  | png | yes |
| symbol-once.skf | symbol ELL (lines 1 long along X and 0.5 up Y from the base point) inserted at (4,4) |  | png | yes |
| symbol-twice.skf | inserted at (4,4) and (6,6) | symbol-once: second insert | png | yes |
| symbol-rot90.skf | insert turned 90 degrees | symbol-once: rotation | png | yes |
| symbol-scale2.skf | scale 2 | symbol-once: scale | png | yes |
| symbol-scale-uneven.skf | scale 2 in X, 1 in Y | symbol-once: scale | png | yes |
| symbol-mirrored-scale.skf | X scale -1 | symbol-once: X scale sign | png | yes |
| symbol-mirrored.skf | insert mirrored by Transform, Mirror in the line x=5: at (6,4), X scale -1 | symbol-once: mirrored | png | yes |
| symbol-exploded.skf | the insert exploded into two lines | symbol-once: exploded | png | yes |
| many-200-lines.skf | base arrayed 4 more times across at 4.5 and 39 more times up at 0.2: 200 lines. Picture zoomed to extents |  | png | yes |
| everything.skf | line, circle, arc, polyline, rectangle, ellipse, spline, marker, text ALL, a vertical dimension between (1,1) and (4,1) (so it reads 0.00), hatched square (5,1)-(6,2), red square (6.5,1)-(7.5,2) |  | png | yes |

## Exports

Made with File, Save As from six of the drawings above, so each is a second statement of the same numbers: `base`, `text`, `dimh`, `solids-red-under-blue`, `symbol-once`, `everything`.

| Format | Files | Opened again in AutoSketch |
| --- | --- | --- |
| Drafix CAD (`.cad`, binary) | 6 | yes: `pictures/NAME-cad.png` |
| Drafix CAD PORt (`.por`, text) | 6 | yes, choosing PORt in the Unknown File Type box: `pictures/NAME-por.png`. The view zooms to the drawing. Filled squares show black. The second line of each file is the path `C:\t\x\NAME.POR` |
| WHIP DWF (`.dwf`) | 6 | no: AutoSketch only writes it |
| Windows metafile (`.wmf`) | 6 | no: under Wine AutoSketch says it cannot read a metafile |

## Not here

- DXF and DWG: this installation's Save As list stops at SKF, DWF, CAD, PORt and WMF, though the converter's files are installed. `../` has DXF R12, DXF R14 and DWG copies from an earlier installation.
- SKT templates and SLB symbol libraries: `../` has one of each.
- Freehand (Polyline, Sketch), elliptical arcs, pictures, OLE objects, hyperlinks, trim results, circular arrays, Parallel and Offset copies, 3D extrusion views, more than one field or a numeric field, custom colours, locked entities.
- Transform, Rotate: tried with typed points, the line did not turn, so no file of it is here. `line-angle45` turns a line on the Edit Bar.
- An empty text. A leader with empty text must not be tried: pressing Return in its empty text box ends the program with "A fatal internal error".

## What the reader cannot read

Radius, diameter, centre and ordinate dimensions; the text, arrows and settings of any dimension; drawing variables (units, scale, grid, title); field definitions; views after the first.
