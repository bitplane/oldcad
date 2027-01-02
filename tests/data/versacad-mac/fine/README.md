# VersaCAD 2.1 for the Macintosh: fine test drawings

One kind of thing per file, and pairs that differ in one thing. VersaCAD 2.1 D (German), Versacad Corp., 1988-1989,
with its converter VersaLINK. All drawn from nothing on 31 December 2026 in the program itself (Basilisk II, Quadra 650, System
7.5.3) with typed coordinates, then saved by it. Millimetres unless the table says otherwise.

| kind of file | what |
|---|---|
| `.vcad` | the program's 2D drawing (type `2D  `, creator `VCAD`), data fork: this is what a reader wants |
| `.vcadlib` | its 2D symbol library (type `2DL `) |
| `.macbin` | the same file in MacBinary, with type, creator and resource fork |
| `.dxf`, `.igs`, `.versalink.txt` | DXF, IGES and ASCII from VersaLINK. Lines end in CR. DXF and IGES are in inches (mm x 0.03937) |
| `.pict` | "PICT Format" of Sichern unter, data fork (starts with the 512 empty bytes) |
| `.hpgl` | plot file, plotter "Bruning Zeta 824CS" |

"Opened again": the emulator was started afresh, the file opened from the list and the picture taken then. The program always
has one object current, drawn pink with handles; the other colours are the drawing's own.
In the pairs only the named thing differs in the object records. The header also keeps the save time (0x10) and the last
settings used, which may differ; see `notes/format.md`. The reader `notes/tools/read_vcad.py` reads all of them, and
`notes/tools/fine/check.py` holds it against the DXF and ASCII exports: all 132 usable DXF files (lines, circles, arcs and texts) and all 135 ASCII files (every object's place) agree with it.

| file | what is in it | pair of | what differs | exports | picture | opened again |
|---|---|---|---|---|---|---|
| `empty.vcad` | nothing |  |  | dxf igs txt pict | picture | yes |
| `line-base.vcad` | line (40,100) to (140,160), level 1, pen 1, colour 255 (black), density 1, width 1, line type 1 |  |  | dxf igs txt pict | picture | yes |
| `line-reversed.vcad` | line (140,160) to (40,100) | `line-base` | drawn from the other end | dxf igs txt pict | picture | yes |
| `line-level2.vcad` | line (40,100) to (140,160) | `line-base` | level 2 | dxf igs txt pict | picture | yes |
| `line-pen3.vcad` | line (40,100) to (140,160) | `line-base` | pen 3 | dxf igs txt pict | picture | yes |
| `line-colour35.vcad` | line (40,100) to (140,160) | `line-base` | colour 35 (red) | dxf igs txt pict | picture | yes |
| `line-density3.vcad` | line (40,100) to (140,160) | `line-base` | density 3 | dxf igs txt pict | picture | yes |
| `line-width3.vcad` | line (40,100) to (140,160) | `line-base` | width 3 | dxf igs txt pict | picture | yes |
| `line-type2.vcad` | line (40,100) to (140,160) | `line-base` | line type 2 | dxf igs txt pict | picture | yes |
| `line-type5.vcad` | line (40,100) to (140,160) | `line-base` | line type 5 | dxf igs txt pict | picture | yes |
| `line-ztop20.vcad` | line (40,100) to (140,160) | `line-base` | Z top 20 | dxf igs txt pict | picture | yes |
| `line-zbottom5.vcad` | line (40,100) to (140,160), Z top 20 | `line-ztop20` | Z bottom 5 | dxf igs txt pict | picture | yes |
| `line-name-wand.vcad` | line (40,100) to (140,160) | `line-base` | group name "wand" (default "neu") | dxf igs txt pict | picture | yes |
| `line-arrow.vcad` | line (40,100) to (140,160) | `line-base` | arrow on | dxf igs txt pict | picture | yes |
| `line-marker.vcad` | line (40,100) to (140,160) | `line-base` | is a marker (Markierung) | dxf igs txt pict | picture | yes |
| `line-template.vcad` | line (40,100) to (140,160) | `line-base` | is a template (Vorlage); the program also gives it line type 8 | dxf igs txt pict | picture | yes |
| `line-fraction.vcad` | line (40.125,100.3333) to (139.875,159.6667) |  |  | dxf igs txt pict | picture | yes |
| `line-negative.vcad` | line (-40,-100) to (-140,-160) |  |  | dxf igs txt pict | picture | yes |
| `line-large.vcad` | line (12000,9000) to (98000,54000) |  |  | dxf igs txt pict | picture | yes |
| `line-tiny.vcad` | line (40,100) to (40.001,100.0005) |  |  | dxf igs txt pict | picture | yes |
| `rectangle.vcad` | rectangle (40,100) to (140,160) |  |  | dxf igs txt pict | picture | yes |
| `rectangle-reversed.vcad` | rectangle (140,160) to (40,100) | `rectangle` | drawn from the other corner | dxf igs txt pict | picture | yes |
| `circle.vcad` | circle, centre (90,130), radius 30 |  |  | dxf igs txt pict | picture | yes |
| `circle-diameter.vcad` | circle through two ends of a diameter | `circle` | drawn by diameter | dxf igs txt pict | picture | yes |
| `polyline-open.vcad` | (40,100) (80,160) (120,100) (150,140); saved as three separate lines |  |  | dxf igs txt pict | picture | yes |
| `polyline-closed.vcad` | the same points and back to the first | `polyline-open` | one line more | dxf igs txt pict | picture | yes |
| `polygon3.vcad` | polygon with 3 sides, centre (90,130), corner at (90,160) | `polygon6` | 3 sides | dxf igs txt pict | picture | yes |
| `polygon6.vcad` | polygon with 6 sides, centre (90,130), corner at (90,160) |  |  | dxf igs txt pict hpgl | picture | yes |
| `polygon6-inscribed.vcad` | polygon with 6 sides | `polygon6` | drawn by the middle of a side; radius 34.641, turned 30 degrees more | dxf igs txt pict | picture | yes |
| `ellipse.vcad` | ellipse, centre (90,130), radii 40 and 10 |  |  | dxf igs txt pict hpgl | picture | yes |
| `ellipse-30deg.vcad` | ellipse, radii 40 and 10 | `ellipse` | turned 30 degrees | dxf igs txt pict | picture | yes |
| `ellipse-centre.vcad` | ellipse drawn from its centre |  |  | dxf igs txt pict | picture | yes |
| `arc-3pt.vcad` | arc by three points: centre (90,130), radius 30, clockwise from 0 to 90 degrees (three quarters) |  |  | dxf igs txt pict | picture | yes |
| `arc-ccw.vcad` | arc, centre (90,130), radius 30, 0 to 90 degrees, anticlockwise |  |  | dxf igs txt pict | picture | yes |
| `arc-cw.vcad` | the same centre, radius and angles | `arc-ccw` | clockwise, so the other three quarters | dxf igs txt pict hpgl | picture | yes |
| `arc-across0.vcad` | arc, radius 30, 270 to 90 degrees, anticlockwise through 0 | `arc-ccw` | starts at 270 | dxf igs txt pict | picture | yes |
| `bezier-1control.vcad` | bezier (40,100) to (140,100), one control point (90,160), saved as two equal ones |  |  | dxf igs txt pict | picture | yes |
| `bezier-2control.vcad` | bezier (40,100) to (140,100), control points (60,160) and (120,60) | `bezier-1control` | two control points | dxf igs txt pict | picture | yes |
| `spline.vcad` | spline through (40,100) (70,150) (100,110) (140,160); saved as three beziers |  |  | dxf igs txt pict | picture | yes |
| `points3.vcad` | points (40,100), (90,130), (140,160) |  |  | dxf igs txt pict | picture | yes |
| `point-marker.vcad` | point (90,130), a marker |  |  | dxf igs txt pict | picture | yes |
| `point-arrow.vcad` | point (90,130) | `point-marker` | arrow, not marker | dxf igs txt pict | picture | yes |
| `multiline2-025mm.vcad` | double line, 0.25 apart; saved as two lines |  |  | dxf igs txt pict | picture | yes |
| `multiline2-10mm.vcad` | double line, 10 apart | `multiline2-025mm` | distance | dxf igs txt pict | picture | yes |
| `multiline4-5mm.vcad` | four parallel lines, 5 wide altogether | `multiline2-10mm` | number and width | dxf igs txt pict | picture | yes |
| `dim-linear.vcad` | linear dimension of (40,100) to (140,100); number 100.0000 |  |  | dxf igs txt pict hpgl | picture | yes |
| `dim-linear-vertical.vcad` | dimension of (40,100) to (40,160), number 60.0000 | `dim-linear` | direction | dxf igs txt pict | picture | yes |
| `dim-linear-slant.vcad` | dimension of (40,100) to (140,160), number 116.6190 | `dim-linear` | direction | dxf igs txt pict hpgl | picture | yes |
| `dim-linear-precision1.vcad` | the same, number 100 | `dim-linear` | fewer decimals | dxf igs txt pict | picture | yes |
| `dim-linear-mark3.vcad` | the same | `dim-linear` | third kind of end mark | igs txt pict | picture | yes |
| `dim-linear-line1.vcad` | the same | `dim-linear` | first dimension line style | dxf igs txt pict | picture | yes |
| `dim-linear-broken.vcad` | the same | `dim-linear` | line broken for the number | dxf igs txt pict | picture | yes |
| `dim-linear-outside.vcad` | the same | `dim-linear` | arrows from outside | dxf igs txt pict | picture | yes |
| `dim-linear-tolerance.vcad` | the same | `dim-linear` | with tolerances, saved as more texts | dxf igs txt pict | picture | yes |
| `dim-units-inch.vcad` | dimension of (40,100) to (140,100) through (90,120), text 8 x 8; the number is still 100.0000 |  | unit inch | dxf igs txt pict | picture | yes |
| `dim-units-cm.vcad` | the same | `dim-units-inch` | unit centimetre; the number is the same | dxf igs txt pict | picture | yes |
| `dim-angular.vcad` | angular dimension, corner (60,100), 90 degrees |  |  | dxf igs txt pict | picture | yes |
| `dim-angular-cw.vcad` | the same points | `dim-angular` | clockwise, 270 degrees | dxf igs txt pict | picture | yes |
| `dim-angular-from-40.vcad`, and `-120`, `-200`, `-260` and `-300` | angles that start there, of 70, 40, 90, 20 and 90 degrees: corner (150,120), points 30 away, line 70 away |  | where each starts |  |  |  |
| `dim-radius.vcad` | circle of radius 30 and its radius dimension (saved as lines and a text) |  |  | dxf igs txt pict | picture | yes |
| `dim-diameter.vcad` | circle of radius 30 and its diameter dimension | `dim-radius` | diameter | dxf igs txt pict | picture | yes |
| `dim-datum.vcad` | dimensions from a base point (saved as lines and texts) |  |  | dxf igs txt pict | picture | yes |
| `text-base.vcad` | text "Lochplatte" at (40,130), 5 wide, 5 high, font 1 |  |  | dxf igs txt pict hpgl | picture | yes |
| `text-height10.vcad` | the same | `text-base` | 10 high | dxf igs txt pict | picture | yes |
| `text-width10.vcad` | the same | `text-base` | 10 wide | dxf igs txt pict | picture | yes |
| `text-font2.vcad` | the same | `text-base` | font 2 | dxf igs txt pict | picture | yes |
| `text-font5.vcad` | the same | `text-base` | font 5 | dxf igs txt pict | picture | yes |
| `text-rotated45.vcad` | "Lochplatte" 5 x 5 | `text-base` | turned 45 degrees, and another place | dxf igs txt pict | picture | yes |
| `text-accents.vcad` | text äöüÄÖÜßµ°Ø; the font has no such letters and draws ? |  |  | dxf igs txt pict | picture | yes |
| `text-unreadable.vcad` | the same | `text-base` | "Text lesbar" off: drawn as a box | dxf igs txt pict | picture | yes |
| `text-paragraph.vcad` | text "Zeile eins", from trying a paragraph; only the first line was kept | `text-base` | the words | dxf igs txt pict | picture | yes |
| `text-24chars.vcad` | 24 characters, inside the record |  |  | dxf igs txt pict | picture | yes |
| `text-40chars.vcad` | 40 characters, in a second record | `text-24chars` | length | dxf igs txt pict | picture | yes |
| `text-signs.vcad` | text "a+b=c; 1/2 50% #7 x-y" |  |  | dxf igs txt pict | picture | yes |
| `rect-small.vcad` | rectangle (40,100) to (100,130) |  |  | dxf igs txt pict | picture | yes |
| `rect-moved.vcad` | the same rectangle at (80,150) | `rect-small` | moved by (40,50) | dxf igs txt pict | picture | yes |
| `rect-rot45left.vcad` | the same | `rect-small` | turned 45 degrees left about its lower right corner (100,100), corner now (57.5736,57.5736) | dxf igs txt pict | picture | yes |
| `rect-rot45right.vcad` | the same | `rect-small` | turned 45 degrees right about (100,100), corner now (57.5736,142.4264) | dxf igs txt pict | picture | yes |
| `rect-rotated.vcad` | the same | `rect-small` | turned 236.31 degrees, corner now (133.282,149.923) | dxf igs txt pict | picture | yes |
| `rect-copied.vcad` | two rectangles, (40,100) and (80,150), 60 x 30 | `rect-small` | one copy | dxf igs txt pict | picture | yes |
| `rect-array.vcad` | 3 x 2 copies, 10 apart across and 50 up | `rect-small` | array | dxf igs txt pict hpgl | picture | yes |
| `rect-circular.vcad` | four rectangles, 90 degrees apart around (110,150) | `rect-small` | circular array | dxf igs txt pict | picture | yes |
| `rect-scaled2.vcad` | rectangle (-20,100), 120 x 60 | `rect-small` | scaled by 2 about the point picked | dxf igs txt pict | picture | yes |
| `rect-duplicated.vcad` | two rectangles, the second at (44.2254,95.7746) | `rect-small` | duplicated | dxf igs txt pict | picture | yes |
| `rect-exploded.vcad` | four lines | `rect-small` | taken apart (Zerlegen) | dxf igs txt pict | picture | yes |
| `circle-exploded.vcad` | 180 lines | `circle` | taken apart | dxf igs txt pict | picture | yes |
| `line-after-delete.vcad` | line (40,100) to (140,160); a rectangle was drawn and deleted before saving | `line-base` | nothing is left of the deleted object | dxf igs txt pict | picture | yes |
| `line-mirrored.vcad` | line (40,242) to (140,182) | `line-base` | mirrored about the level line y = 171 (moved, not copied) | dxf igs txt pict | picture | yes |
| `trim.vcad` | lines (40,130) to (90,130) and (90,160) to (90,130) |  |  | dxf igs txt pict | picture | yes |
| `fillet10.vcad` | lines (40,160) to (110,160) and (120,90) to (120,150), fillet of radius 10 (a clockwise arc) |  |  | dxf igs txt pict | picture | yes |
| `chamfer10.vcad` | the same corner | `fillet10` | chamfer of 10 | dxf igs txt pict | picture | yes |
| `line-broken.vcad` | lines (40,100) to (80,124) and (100,136) to (140,160) | `line-base` | a piece taken out | dxf igs txt pict | picture | yes |
| `perpendicular.vcad` | base line, and a line at right angles to it from (70,150) to (92.0588,113.2353) |  |  | dxf igs txt pict | picture | yes |
| `parallel.vcad` | base line, and a parallel from (60,150) to (121.7647,187.0588) |  |  | dxf igs txt pict | picture | yes |
| `tangent.vcad` | circle (90,130) radius 30, and a tangent from (85.877,159.7153) to (160,170) |  |  | dxf igs txt pict | picture | yes |
| `hatch-lines.vcad` | rectangle (40,100) to (100,130), hatch lines 3 apart at 45 degrees; the hatch is saved as lines |  |  | dxf igs txt pict | picture | yes |
| `hatch-lines-30deg.vcad` | the same | `hatch-lines` | 30 degrees | dxf igs txt pict | picture | yes |
| `hatch-lines-5mm.vcad` | the same | `hatch-lines` | 5 apart | dxf igs txt pict hpgl | picture | yes |
| `hatch-lines-offset1.vcad` | the same | `hatch-lines` | offset 1 | dxf igs txt pict | picture | yes |
| `hatch-lines-number2.vcad` | the same | `hatch-lines` | hatch number 2 | dxf igs txt pict | picture | yes |
| `hatch-hole.vcad` | rectangle (40,100) to (100,130) with a circle (70,115) radius 10 left open | `hatch-lines` | hole | dxf igs txt pict | picture | yes |
| `hatch-pattern-sand.vcad` | the same rectangle, pattern Sand, scale 5; very short lines | `hatch-lines` | pattern | dxf igs txt pict | picture | yes |
| `hatch-pattern-concrete.vcad` | pattern Beton | `hatch-pattern-sand` | pattern | dxf igs txt pict | picture | yes |
| `hatch-pattern-brick.vcad` | pattern Ziegel | `hatch-pattern-sand` | pattern | dxf igs txt pict | picture | yes |
| `hatch-pattern-brick-30deg.vcad` | pattern Ziegel | `hatch-pattern-brick` | 30 degrees | dxf igs txt pict | picture | yes |
| `library.vcadlib` | 2D library with two symbols: cell 1 the rectangle of rect-small, cell 2 the three lines of chamfer10 |  |  |  |  | used by the symbol drawings |
| `symbol.vcad` | symbol of cell 1 at (80,150) |  |  | dxf igs txt pict | picture | yes |
| `symbol-twice.vcad` | cell 1 at (80,150) and (120,100) | `symbol` | placed twice, one definition | dxf igs txt pict | picture | yes |
| `symbol-two-kinds.vcad` | cell 1 at (80,150), cell 2 with its top left corner at (150,150) | `symbol` | second symbol | dxf igs txt pict | picture | yes |
| `symbol-mirrored.vcad` | the same | `symbol` | mirrored (Y scale -1) | dxf igs txt pict hpgl | picture | yes |
| `symbol-scaled-2x1.vcad` | the same | `symbol` | scale 2 in X, 1 in Y | dxf igs txt pict | picture | yes |
| `symbol-rotated45.vcad` | the same | `symbol` | turned 45 degrees | dxf igs txt pict | picture | yes |
| `symbol-cut-out.vcad` | base line, then the symbol with the option that cuts what is under it | `symbol` | the line is cut at the symbol | dxf igs txt pict | picture | yes |
| `symbol-attributes.vcad` | the same | `symbol` | takes the current attributes: colour 35, level 2 | dxf igs txt pict | picture | yes |
| `symbol-exploded.vcad` | a plain rectangle | `symbol` | taken apart | dxf igs txt pict | picture | yes |
| `units-metre.vcad` | line (40,100) to (140,160) | `line-base` | unit metre | dxf igs txt pict | picture | yes |
| `units-cm.vcad` | line (40,100) to (140,160) | `line-base` | unit centimetre | dxf igs txt pict | picture | yes |
| `units-inch.vcad` | line (40,100) to (140,160) | `line-base` | unit inch | dxf igs txt pict | picture | yes |
| `units-foot.vcad` | line (40,100) to (140,160) | `line-base` | unit foot | dxf igs txt pict hpgl | picture | yes |
| `units-foot-inch.vcad` | line (40,100) to (140,160) | `line-base` | unit foot shown as inch | dxf igs txt pict | picture | yes |
| `angle-dms.vcad` | line (40,100) to (140,160) | `line-base` | angles in degrees, minutes, seconds | dxf igs txt pict | picture | yes |
| `angle-bearing.vcad` | line (40,100) to (140,160) | `line-base` | angles as bearings | dxf igs txt pict | picture | yes |
| `linetype-scale1.vcad` | line (40,100) to (140,160), line type 2 |  |  | dxf igs txt pict | picture | yes |
| `linetype-scale2.vcad` | line (40,100) to (140,160), line type 2 | `linetype-scale1` | line type scale 2 | dxf igs txt pict | picture | yes |
| `levels-both.vcad` | line on level 2 and line (40,130) to (140,190) on level 1 |  |  | dxf igs txt pict hpgl | picture | yes |
| `levels-2hidden.vcad` | the same | `levels-both` | level 2 hidden | dxf igs txt pict | picture | yes |
| `view-zoomed.vcad` | line (40,100) to (140,160) | `line-base` | view 0 to 600 | dxf igs txt pict | picture | yes |
| `markers-hidden.vcad` | line (40,100) to (140,160), a marker | `line-marker` | markers not shown | dxf igs txt pict | picture | yes |
| `order-line-rect.vcad` | base line, then rectangle (60,90) to (120,150) |  |  | dxf igs txt pict hpgl | picture | yes |
| `order-rect-line.vcad` | the same | `order-line-rect` | drawn in the other order | dxf igs txt pict | picture | yes |
| `colours.vcad` | eight lines, colours 1 35 95 101 140 210 216 255, y 100 to 170 |  |  | dxf igs txt pict hpgl | picture | yes |
| `linetypes.vcad` | eight lines, line types 1 to 8, y 100 to 170 |  |  | dxf igs txt pict hpgl | picture | yes |
| `widths.vcad` | seven lines, widths 1 to 7, y 100 to 160 |  |  | dxf igs txt pict | picture | yes |
| `group-all.vcad` | line and rectangle (60,170) to (120,190) |  |  | dxf igs txt pict | picture | yes |
| `group-only.vcad` | the same, with the rectangle as current group | `group-all` | nothing: the group is not kept | dxf igs txt pict | picture | yes |
| `group-member.vcad` | the rectangle only | `group-only` | saved with "Nur aktuelle Gruppe" | dxf igs txt pict | picture | yes |
| `everything.vcad` | line, rectangle, circle, ellipse, polygon, arc, bezier, point, text and linear dimension together |  |  | dxf igs txt pict hpgl | picture | yes |

## Good to know
- The DXF and IGES of drawings in centimetres are no use: VersaLINK writes 0 for every coordinate. The ASCII file is right.
- `dim-units-inch` and `dim-units-cm`: the unit does not change numbers, only how they are shown and exported.
- `text-accents`: the letters are in the file as MacRoman although the program draws ? for them.
- `polyline-*`, `multiline*`, `spline`, `hatch-*`, `dim-radius`, `dim-diameter`, `dim-datum`: the program keeps no such
  objects, only lines, beziers and texts.
- For many objects use `hatch-pattern-concrete` (2128 records) or `circle-exploded` (180).
- `.hpgl` exists for 15 drawings only.
- `dim-linear-mark3` has no DXF: VersaLINK stops with "error type 10" on it every time (four tries). Its IGES and ASCII are whole.

## Not here
- 3D models (`3D  `) and EPSF from the 3D module: see `../3d/`.
- Groups kept in the file, polylines, hatches and splines as objects: the format has none.
- Symbols inside symbols, a whole drawing loaded into another (Zuladen), print and page settings, user-defined units,
  dimensions in chain: not tried.
- Fonts other than 1, 2 and 5; dimension styles other than those in the table.
- IGES and DXF imports: two older ones are in `..`.
