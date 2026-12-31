# QCad 1.4.7: one of each

Program: QCad 1.4.7 (Andrew Mustun, RibbonSoft, 2001), Debian woody package 1.4.7-2, run on Linux from a woody root
folder (../../notes/how-to.md). All drawings are ours. Unit millimetre, A4 portrait unless said. Points were typed
with the X/Y snap, so they are exact. Picked with the mouse: elements for edit tools, the angle dimension.
Scripts: ../../notes/tools/start.sh, d.sh (clicks and typing), make.sh (helpers). Reader: ../../notes/tools/qcaddxf.py.

**Opened again:** every .dxf and the .cxf was opened in a freshly started QCad, the title bar checked, and pictured
after Autozoom (pictures/NAME.png; the drawing fills the window, so the page outline may be out of view).
The .cxf shows our two characters only when a font of that name is installed (~/.qcad/fonts): QCad opens a font by
file name, not by the path chosen, and shows Courier otherwise. .eps and .ps are exports; QCad cannot open them.


## Lines and attributes (base: line = one LINE (10,10)-(60,10), black, width 0, solid, layer default)

| file | what is in it | pair of, difference | picture | opened |
|---|---|---|---|---|
| line.dxf | the base |  | pictures/line.png | yes |
| line-dash.dxf | style DASH | line: group 6 | pictures/line-dash.png | yes |
| line-dot.dxf | style DOT | line: group 6 | pictures/line-dot.png | yes |
| line-red.dxf | colour red (62=12) | line: group 62 | pictures/line-red.png | yes |
| line-white.dxf | drawn with white; saved as 62=0, byte-identical to line | line: nothing (finding) | pictures/line-white.png | yes |
| line-width1.dxf | width 1 (39=1); the picture looks like line at this zoom | line: group 39 | pictures/line-width1.png | yes |
| line-width8.dxf | width 8 | line: group 39 | pictures/line-width8.png | yes |
| layer-other.dxf | on a new layer SECOND (black) | line: group 8 and LAYER table | pictures/layer-other.png | yes |
| layer-renamed.dxf | layer added as SECOND, then renamed to RENAMED with the layer attributes button | layer-other: the name | pictures/layer-renamed.png | yes |
| layer-styled.dxf | layer "walls" made with colour red, width 2, DASH; the line has the same three | line: LAYER 62/6, and 62/6/39 on the line | pictures/layer-styled.png | yes |
| layer-names.dxf | 4 LINEs x 10..60 at y=10,20,30,40 on layers "Layer Two", "lower_case", "Höhe ø", "1"; an empty layer EMPTY |  | pictures/layer-names.png | yes |

## Numbers, units, page (all one line as the base unless said)

| file | what is in it | pair of, difference | picture | opened |
|---|---|---|---|---|
| line-negative.dxf | (-50,-20)-(-10,-5) | line | pictures/line-negative.png | yes |
| line-large.dxf | (0,0)-(1000000,2000000) | line | pictures/line-large.png | yes |
| line-decimals.dxf | typed (10.123456789,10.000001)-(60.5,10.25); first x written 10.123457 | line | pictures/line-decimals.png | yes |
| unit-cm.dxf | unit centimetre: $INSUNITS 5, page written 21 x 29.7 | line: header only | pictures/unit-cm.png | yes |
| unit-m.dxf | unit metre: $INSUNITS 6, page 0.21 x 0.297 | line: header only | pictures/unit-m.png | yes |
| scale-2.dxf | drawing scale "2 mm = 1": $PSVPSCALE 2; picture as line | line: header only | pictures/scale-2.png | yes |
| page-landscape.dxf | A4 landscape: $PLIMMAX 297,210; picture as line | line: header only | pictures/page-landscape.png | yes |
| page-a3-landscape.dxf | page format changed to A3 landscape: $PLIMMAX 420,297; picture as line | line: header only | pictures/page-a3-landscape.png | yes |
| page-origin.dxf | page origin 50,40: $PLIMMIN 50,40, $PLIMMAX 260,337 | line: header only | pictures/page-origin.png | yes |
| zero-moved.dxf | "Move zero point" to (10,10): line saved as (0,0)-(50,0), $PLIMMIN -10,-10 | line | pictures/zero-moved.png | yes |

## Shapes

| file | what is in it | pair of, difference | picture | opened |
|---|---|---|---|---|
| empty.dxf | new drawing saved untouched: no layer, no entity |  | pictures/empty.png | yes |
| empty-deleted.dxf | the base line drawn, then Edit > delete all: only the layer "default" is left | empty | pictures/empty-deleted.png | yes |
| circle.dxf | centre+point: centre (50,50), r 20 |  | pictures/circle.png | yes |
| arc-ccw.dxf | centre (50,50), r 20, counter-clockwise from (70,50) to (50,70): ARC 0 to 90 |  | pictures/arc-ccw.png | yes |
| arc-cw.dxf | same points, clockwise: ARC 90 to 0 (270 degrees) | arc-ccw: 50 and 51 swapped | pictures/arc-cw.png | yes |
| rect.dxf | Rectangle tool (10,10)-(60,40): 4 LINEs |  | pictures/rect.png | yes |
| many-300.dxf | 300 LINEs (10,y)-(60,y), y = 10..309 (Move/copy with 299 copies) | line | pictures/many-300.png | yes |

## Things done to a line (pairs of line)

| file | what is in it | pair of, difference | picture | opened |
|---|---|---|---|---|
| edit-move.dxf | moved by (0,20): (10,30)-(60,30) | line | pictures/edit-move.png | yes |
| edit-copy.dxf | copied by (0,20): 2 LINEs y=10 and y=30 | line | pictures/edit-copy.png | yes |
| edit-mirror.dxf | mirrored about y=20 keeping the original: same bytes as edit-copy | edit-copy: nothing (finding) | pictures/edit-mirror.png | yes |
| edit-rotate90.dxf | rotated 90 degrees about (10,10): (10,10)-(10,60) | line | pictures/edit-rotate90.png | yes |
| edit-scale2.dxf | scaled 2 about (10,10): (10,10)-(110,10) | line | pictures/edit-scale2.png | yes |
| edit-delete.dxf | two lines y=10 and y=30, the upper one deleted: same bytes as line | line: nothing (finding) | pictures/edit-delete.png | yes |
| edit-divide.dxf | divided at (30,10): 2 LINEs | line | pictures/edit-divide.png | yes |
| edit-trim.dxf | LINE (10,30)-(60,30) and (40,10)-(40,60); the first trimmed to (10,30)-(40,30), now written last |  | pictures/edit-trim.png | yes |
| edit-round.dxf | LINEs (10,10)-(60,10), (10,10)-(10,60), Round radius 10: ARC centre (20,20) 180..270 and LINEs from 20 | edit-bevel | pictures/edit-round.png | yes |
| edit-bevel.dxf | same two lines, Bevel 10/10: LINE (20,10)-(10,20) added | edit-round | pictures/edit-bevel.png | yes |

## Text (base: text-left = "ABC abc" at (100,100), height 10, angle 0, left, Normal font, letter spacing 2, word 6)

| file | what is in it | pair of, difference | picture | opened |
|---|---|---|---|---|
| text-left.dxf | the base |  | pictures/text-left.png | yes |
| text-nonproportional.dxf | "Proportional" unticked, same spacings: same bytes as text-left | text-left: nothing (finding) | pictures/text-nonproportional.png | yes |
| text-centre.dxf | centred (72=1) | text-left | pictures/text-centre.png | yes |
| text-right.dxf | right aligned (72=2) | text-left | pictures/text-right.png | yes |
| text-height20.dxf | height 20; word spacing follows it (12) | text-left | pictures/text-height20.png | yes |
| text-angle90.dxf | angle 90 | text-left | pictures/text-angle90.png | yes |
| text-letterspacing4.dxf | letter spacing 4 | text-left | pictures/text-letterspacing4.png | yes |
| text-wordspacing12.dxf | word spacing 12 | text-left | pictures/text-wordspacing12.png | yes |
| text-font-romans.dxf | Romans font | text-left | pictures/text-font-romans.png | yes |
| text-font-cursive.dxf | Cursive font | text-left | pictures/text-font-cursive.png | yes |
| text-font-cyrillic.dxf | Cyrillic font | text-left | pictures/text-font-cyrillic.png | yes |
| text-font-courier.dxf | Courier font | text-left | pictures/text-font-courier.png | yes |
| text-fixed-romans.dxf | Romans, fixed width (Romans_fix) | text-font-romans | pictures/text-fixed-romans.png | yes |
| text-arc-up.dxf | arched upward, radius 40 (Normal_ri#40) | text-left | pictures/text-arc-up.png | yes |
| text-arc-down.dxf | arched downward, radius 40 (Normal_ro#40) | text-arc-up | pictures/text-arc-down.png | yes |
| text-arc-down-fixed.dxf | downward, radius 40, fixed width (Normal_ro_fix#40) | text-arc-down | pictures/text-arc-down-fixed.png | yes |
| text-two-lines.dxf | "AB" / "AB", line distance 14: 2 TEXTs, y=100 and 86 |  | pictures/text-two-lines.png | yes |
| text-two-lines-dist28.dxf | line distance 28: y=100 and 72 | text-two-lines | pictures/text-two-lines-dist28.png | yes |
| text-special.dxf | typed "Äöü ß é % # \ %%d {x}": stored "äöü ß é % # \ ° {x}" (the capital came out small through the typing tool; %%d became the degree sign). The Normal font draws no é or % |  | pictures/text-special.png | yes |
| text-long.dxf | one line of 256 characters at (10,100) |  | pictures/text-long.png | yes |

## Dimensions (base: dim-hor = LINE (20,20)-(80,20) with a horizontal dimension, line position (50,40), label "60")

| file | what is in it | pair of, difference | picture | opened |
|---|---|---|---|---|
| dim-hor.dxf | the base (70=0, 50=0) |  | pictures/dim-hor.png | yes |
| dim-vert.dxf | vertical: LINE (20,20)-(20,80), position (40,50) (50=90) | dim-hor | pictures/dim-vert.png | yes |
| dim-aligned.dxf | aligned on LINE (20,20)-(80,80), position (40,60); shows 84.85 (70=1) |  | pictures/dim-aligned.png | yes |
| dim-angle.dxf | angle 90 between lines (20,20)-(80,20) and (20,20)-(20,80) (70=2); points placed with the mouse |  | pictures/dim-angle.png | yes |
| dim-diametersign.dxf | diameter-sign box ticked: text "ø;;" | dim-hor | pictures/dim-diametersign.png | yes |
| dim-label.dxf | label L1 typed | dim-hor | pictures/dim-label.png | yes |
| dim-tolerance.dxf | tolerances +0.1 and -0.2 | dim-hor | pictures/dim-tolerance.png | yes |
| dim-textheight10.dxf | drawing setting text height 10 ($DIMTXT) | dim-hor | pictures/dim-textheight10.png | yes |
| dim-arrow6.dxf | drawing setting arrow size 6 ($DIMASZ) | dim-hor | pictures/dim-arrow6.png | yes |
| arrow.dxf | the Arrow tool from (20,20) to (60,50): DIMENSION type 7 |  | pictures/arrow.png | yes |

## Hatches (base: hatch-base = square (20,20)-(60,60) as 4 LINEs, pattern "0", factor 1)

| file | what is in it | pair of, difference | picture | opened |
|---|---|---|---|---|
| hatch-base.dxf | the base |  | pictures/hatch-base.png | yes |
| hatch-45.dxf | pattern 45 | hatch-base: group 2 | pictures/hatch-45.png | yes |
| hatch-factor2.dxf | factor 2.0 | hatch-base: group 41 | pictures/hatch-factor2.png | yes |
| hatch-honeycomb.dxf | pattern honeycomb | hatch-base: group 2 | pictures/hatch-honeycomb.png | yes |
| hatch-hole.dxf | squares 20..80 and 35..65: hole left open; 8 edges in one list |  | pictures/hatch-hole.png | yes |
| hatch-two-loops.dxf | separate squares (20,20)-(40,40) and (50,20)-(70,40); 8 edges in one list | hatch-hole | pictures/hatch-two-loops.png | yes |
| hatch-circle.dxf | CIRCLE (50,50) r 20: one edge of type 2 |  | pictures/hatch-circle.png | yes |
| hatch-ring.dxf | circles r 30 and r 10 about (50,50): two type-2 edges | hatch-circle | pictures/hatch-ring.png | yes |
| hatch-halfdisc.dxf | ARC (50,50) r 20 0..180 and LINE (30,50)-(70,50): one arc edge, one line edge |  | pictures/hatch-halfdisc.png | yes |

## Library parts (the program's own screws/M4 "M4_hex", pasted as 15 LINEs on layers SOLID, DASHED, CENTER)

| file | what is in it | pair of, difference | picture | opened |
|---|---|---|---|---|
| part-base.dxf | at (50,50), Length 10, Factor 1.0, Angle 0 |  | pictures/part-base.png | yes |
| part-rot90.dxf | Angle 90: every point turned about (50,50) | part-base | pictures/part-rot90.png | yes |
| part-factor2.dxf | Factor 2: head and thickness doubled about (50,50), length still 10 | part-base | pictures/part-factor2.png | yes |
| part-length20.dxf | Length 20: the shaft end is 10 further right | part-base | pictures/part-length20.png | yes |
| part-twice.dxf | two, at (50,50) and (50,80) | part-base | pictures/part-twice.png | yes |

## Font

| file | what is in it | pair of, difference | picture | opened |
|---|---|---|---|---|
| font-two.cxf | our own two characters: A = lines (0,0)-(3,9)-(6,0) and (1,3)-(5,3); O = full circle centre (3,4.5) r 3. Picture zoomed to codes 64-80 |  | pictures/font-two.png | yes |

## Exports

EPS (File > Save As, type EPS), each of the .dxf of the same name: line, circle, arc-ccw, edit-round, layer-styled,
layer-names, text-left, dim-label, dim-textheight10, hatch-base, hatch-halfdisc, hatch-ring, part-base. Black solid
lines only (layer-styled loses red and dashes). In dim-label.eps the frame cuts off the top of "L1".
layer-styled.ps: File > Print to a file, A4, colour and dashes kept.

## Not here

- Covered in ../ already: points, 3-point and centre+radius circles, 3-point arcs, radius dimension (dim-radius),
  the 16 colours, inch unit, text to objects, a hidden layer, a mixed drawing (tongs).
- QCad 1.4.7 has no polyline, polygon, ellipse, spline, freehand, block or insert, solid fill, groups, draw order or 3D.
- Not made: HPGL, DGN (QCad only reads them), the other hatch patterns (same entity, other name), EPS of every file.
