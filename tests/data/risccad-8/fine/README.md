# RiscCAD 8.01 (Acorn RISC OS, 2001): one kind of thing per drawing

Program by David K Buck, published by APDL and ProAction. Made with RiscCAD 8.01 under RISC OS 4.02 in RPCEmu, by clicking and typing in the program.
Files are of RISC OS type &020, written after a comma in the name. `riscad.py` lists what is in one; `format.md` in the notes explains the format.

Unless the table says otherwise the paper is A3, units millimetres, scale 1:1, and everything is on layer 9, Light_outlines (0.3 mm, solid, colour 5). Lengths and places are in millimetres from the bottom left corner.
"Pair of" names the file it should be compared with, and what differs.

Opened again: after all drawings were saved the emulator was started afresh, each file opened from disc, and the picture taken from the program's window. Pictures are at 100%, 5 pixels to the millimetre, except those marked "fit", which show the whole sheet.


## Points and lines

| file | contents | pair of | opened again |
|---|---|---|---|
| empty,020 | nothing drawn, saved straight after starting |  | yes: blank, as it should be |
| point,020 | point at 100,220 | empty: one point added | yes |
| point-mid,020 | 60,200 and 120,240 given to the mid-point tool | point: made half way between two places | yes |
| point-corner,020 | 60,200 and 120,240 given to the X-Y tool | point-mid: same two places | yes |
| point-crossing,020 | two crossing lines, 60,200 to 120,240 and 60,240 to 120,200, and the point where they cross |  | yes |
| line,020 | 60,220 to 120,220 |  | yes |
| line-reversed,020 | 120,220 to 60,220 | line: drawn from the other end | yes |
| line-vertical,020 | 60,220 to 60,250 | line: upright | yes |
| line-sloped,020 | 60,200 to 120,240 | the base for the layer, style, setup, grid and display files | yes |
| line-fractions,020 | 33.333,200.125 to 77.777,240.001, typed | line-sloped: places off the grid | yes |
| line-tiny-0p01mm,020 | 100,200 to 100.01,200, typed |  | yes: blank: too small to see |
| line-zero-length,020 | a line from 100,200 to itself, typed; the program keeps it |  | yes: blank: nothing to see |
| line-from-origin,020 | 0,0 to 420,297, corner to corner of A3 |  | yes, fit |
| line-off-paper-negative,020 | -50,-20 to 450,310: both ends off the paper |  | yes, fit |
| line-10-metres,020 | 0,0 to 10000,5000 |  | yes, fit: blank: RiscCAD does not draw a line this long, though it is in the file |
| two-objects-same-place,020 | 60,200 to 120,240 drawn twice | line-sloped: the same line again on top | yes |
| line-chain,020 | 60,200, 120,200, 120,240 and back: three lines drawn without stopping |  | yes |
| line-fixed-30deg,020 | from 60,200, 50 long at 30 degrees |  | yes |
| line-parallel,020 | 60,200 to 120,240 and a parallel 10 away on the upper side | line-sloped: the parallel added | yes |
| line-divide,020 | 60,200 to 120,200 divided in 4: three points |  | yes |
| line-tangent,020 | circle at 150,200 radius 20 and a tangent from 60,200 |  | yes |
| line-two-tangents,020 | circles at 60,200 radius 10 and 140,200 radius 20, and a line touching both |  | yes |
| line-normal,020 | circle at 100,200 radius 20 and a 15 mm line square to it |  | yes |
| line-bisect,020 | two lines from 60,200 and a 50 mm line halving the angle |  | yes |

## Rectangles and polygons

| file | contents | pair of | opened again |
|---|---|---|---|
| rect,020 | corners 60,200 and 120,240: four loose lines |  | yes |
| rect-grouped,020 | the same | rect: "Group" ticked, so the four lines are in a group | yes |
| rect-centre-corner,020 | centre 90,220, corner 120,240 | rect: the same place, given by its centre, so the lines come in another order | yes |
| rect-3-point,020 | corners 60,200, 120,220, 110,250 |  | yes |
| rect-fixed-20deg,020 | 60 by 40 at 90,220, turned 20 degrees |  | yes |
| polygon-triangle,020 | three sides, centre 100,220, corner circle through 130,220 turned 180 degrees |  | yes, fit |
| polygon-side,020 | five sides, first side 80,200 to 110,200 |  | yes |
| polygon-corners,020 | six sides, centre 100,220, a corner at 130,220 |  | yes |
| polygon-flats,020 | six sides, centre 100,220, the middle of a side 30 away | polygon-corners: measured to the flat | yes |

## Circles

| file | contents | pair of | opened again |
|---|---|---|---|
| circle,020 | centre 100,220 radius 30, drawn through 130,220 |  | yes |
| circle-same-other-point,020 | the same, drawn through 100,250 | circle: other point clicked, and the object is the same | yes |
| circle-2-point,020 | 70,220 and 130,220 as a diameter | circle: other tool, the object is the same | yes |
| circle-3-point,020 | through 60,200, 120,200 and 100,240 |  | yes |
| circle-radius-12p5,020 | centre 100,220, radius typed as 12.5 |  | yes |
| circle-diameter-33,020 | centre 100,220, diameter typed as 33 | circle-radius-12p5: diameter typed | yes |
| circle-divide,020 | circle, and 12 points round it | circle: the points added | yes |
| circle-parallel,020 | circle, and another 5 mm outside | circle: the second added | yes |
| circle-centre-mark,020 | circle, and centre lines | circle: the two lines added | yes |
| circle-tiny-0p05mm,020 | centre 100,220 radius 0.05, typed |  | yes: blank: too small to see |
| circle-zero-radius,020 | centre 100,220 radius 0, typed |  | yes: blank: nothing to see |
| circle-2-metres,020 | centre 100,220 radius 2000, typed |  | yes, fit: blank: RiscCAD shows nothing of a circle this big |

## Arcs

| file | contents | pair of | opened again |
|---|---|---|---|
| arc,020 | centre 100,220, from 130,220 anticlockwise to 100,250 |  | yes |
| arc-clockwise,020 | the same three clicks with clockwise arcs on | arc: three quarters of a turn, stored anticlockwise with the ends changed over | yes |
| arc-half,020 | from 130,220 to 70,220 | arc: 180 degrees | yes |
| arc-270deg,020 | from 130,220 to 100,190 | arc: 270 degrees | yes |
| arc-across-0,020 | from 130,190 to 130,250, through 0 degrees |  | yes |
| arc-3-point,020 | 70,200, 100,230, 130,200 |  | yes |
| arc-end-then-middle,020 | the same half circle, both ends first | arc-3-point: other tool; the centre comes out 0.001 mm away | yes |
| arc-fixed-30deg,020 | centre 100,220, 30 degrees |  | yes |
| arc-radius-25,020 | radius typed as 25 |  | yes |
| arc-radius-25-60deg,020 | radius 25, 60 degrees typed | arc-radius-25 | yes |
| arc-parallel,020 | arc, and another 5 mm outside | arc: the second added | yes |

## Text

| file | contents | pair of | opened again |
|---|---|---|---|
| text,020 | "Sample text" at 100,220, 2 mm | the base for the text files | yes |
| text-size-5mm,020 | 5 mm | text: size | yes |
| text-angle-30,020 | 30 degrees | text: angle | yes |
| text-angle-90,020 | 90 degrees | text: angle | yes |
| text-angle-340,020 | 340 degrees | text: angle | yes |
| text-centred,020 | centred on 100,220 | text: alignment | yes |
| text-right,020 | ends at 100,220 | text: alignment | yes |
| text-italic,020 | italic | text: style | yes |
| text-underline,020 | underlined | text: style | yes |
| text-boxed,020 | boxed | text: style | yes |
| text-boxed-bar,020 | "Left~Right" typed with a bar in a box | text-boxed: other text | yes |
| text-scaled,020 | size taken from the length 70 to 130, about 7.2 mm |  | yes |
| text-rotated,020 | angle taken from 70,200 to 110,230: 36 degrees stored, a whole number |  | yes |
| text-one-letter,020 | "A" | text: other text | yes |
| text-one-space,020 | a single space | text-one-letter: nothing to see | yes: blank, as it should be |
| text-long,020 | 83 letters, as many as the box takes |  | yes |
| text-punctuation,020 | the signs on the keys |  | yes |
| text-descenders,020 | "gypsy jug", boxed |  | yes |
| text-superscript,020 | digits, a space and the signs made with the program's own keys |  | yes |
| text-umlauts,020 | a space and umlauts and sharp s | text-superscript: other signs | yes |
| text-numbered,020 | four texts whose number goes up by itself |  | yes |

## Dimensions

| file | contents | pair of | opened again |
|---|---|---|---|
| dim-linear-internal,020 | 60,200 to 120,240, figure near 80,230 | the four linear kinds have the same points | yes |
| dim-linear-external,020 | the same points | dim-linear-internal: arrows outside | yes |
| dim-linear-external-left,020 | the same points | dim-linear-external: figure at the left | yes |
| dim-linear-external-right,020 | the same points | dim-linear-external: figure at the right | yes |
| dim-horizontal-internal,020 | 60,200 to 120,240, figure at 90,260 |  | yes |
| dim-horizontal-external,020 | the same points | dim-horizontal-internal: arrows outside | yes |
| dim-vertical-internal,020 | 60,200 to 120,240, figure at 140,220 |  | yes |
| dim-vertical-external,020 | the same points | dim-vertical-internal: arrows outside | yes |
| dim-diameter-internal,020 | centre 100,220 radius 30 |  | yes |
| dim-diameter-external-1,020 | the same circle, figure at 150,240 | first of four kinds with the same points | yes |
| dim-diameter-external-2,020 | the same points | dim-diameter-external-1: kind | yes |
| dim-diameter-external-3,020 | the same points | dim-diameter-external-1: kind | yes |
| dim-diameter-external-4,020 | the same points | dim-diameter-external-1: kind | yes |
| dim-radius-internal,020 | centre 100,220 radius 30 |  | yes |
| dim-radius-external-1,020 | the same circle, figure at 150,240 | first of four kinds with the same points | yes |
| dim-radius-external-2,020 | the same points | dim-radius-external-1: kind | yes |
| dim-radius-external-3,020 | the same points | dim-radius-external-1: kind | yes |
| dim-radius-external-4,020 | the same points | dim-radius-external-1: kind | yes |
| dim-pointer-1,020 | 60,200 and 120,240, one arrow |  | yes |
| dim-pointer-2,020 | the same, two arrows | dim-pointer-1: both ends | yes |
| dim-pointer-3-bubble,020 | the same, bubble B1 | dim-pointer-1: bubble | yes |
| dim-pointer-4-bubble,020 | tip 60,200, bend 100,240, bubble B2 at 120,240 | dim-pointer-3-bubble: bent | yes |
| dim-style-base,020 | horizontal external, 60,200 to 120,200, figure at 90,180 | the base for the dim-style files and the two below | yes |
| dim-style-decimals-1,020 | 60.0 | dim-style-base: decimals | yes |
| dim-style-decimals-2,020 | 60.00 | dim-style-base: decimals | yes |
| dim-style-decimals-3,020 | 60.000 | dim-style-base: decimals | yes |
| dim-style-leading,020 | L=60 | dim-style-base: text before | yes |
| dim-style-trailing,020 | 60TYP | dim-style-base: text after | yes |
| dim-style-text-size-5,020 | 5 mm figure | dim-style-base: text size | yes |
| dim-style-arrow-size-5,020 | 5 mm arrows | dim-style-base: arrow size | yes |
| dim-style-arrow-slash,020 | arrow size -2: slashes | dim-style-base: arrow size | yes |
| dim-style-left,020 | figure at the left | dim-style-base: alignment | yes |
| dim-style-right,020 | figure at the right | dim-style-base: alignment | yes |
| dim-style-boxed,020 | figure boxed | dim-style-base: box | yes |
| dim-style-manual-75,020 | 75 typed in place of 60 | dim-style-base: typed value | yes |
| dim-units-inch,020 | the figure reads 2, for 2.36 inches | dim-style-base: drawing in inches | yes |
| dim-scale-1-50,020 | the figure reads 3000 | dim-style-base: drawing at 1:50 | yes |
| dim-of-group-member,020 | a line 60,200 to 120,200 and its dimension, grouped |  | yes |

## Built-in symbols

| file | contents | pair of | opened again |
|---|---|---|---|
| symbol-dot,020 | number 0, 4 mm, at 100,220 |  | yes |
| symbol-resistor,020 | number 1, 4 mm | symbol-dot: number | yes |
| symbol-resistor-30deg,020 | 30 degrees | symbol-resistor: angle | yes |
| symbol-resistor-90deg,020 | 90 degrees | symbol-resistor: angle | yes |
| symbol-resistor-size-10,020 | 10 mm | symbol-resistor: size | yes |
| symbols-electrical-27,020 | all 27 electrical ones in order, in rows |  | yes, fit |
| symbols-mechanical-8,020 | all 8 mechanical ones in order |  | yes, fit |

## Symbols of our own

| file | contents | pair of | opened again |
|---|---|---|---|
| symbol-flag-drawing,020 | a flag of three lines and a circle, grouped, foot at 60,200 |  | yes |
| flag,020 | the same flag saved as a symbol, foot at 0,0 (short form, `QCAD`) | symbol-flag-drawing: measured from its foot | by placing it: symbol-flag-placed-once |
| symbol-flag-placed-once,020 | flag from the library at 60,200 | symbol-flag-drawing: the same objects | yes |
| symbol-flag-placed-twice,020 | at 60,200 and 120,200 | symbol-flag-placed-once: a second | yes |
| symbol-flag-turned-90,020 | turned 90 degrees while placing | symbol-flag-placed-once: angle | yes |
| symbol-flag-scaled-2,020 | twice the size | symbol-flag-placed-once: size | yes |
| symbol-flag-mirrored,020 | mirrored left to right | symbol-flag-placed-once: mirrored | yes |

## Layers, line style, thickness

| file | contents | pair of | opened again |
|---|---|---|---|
| line-layer-0,020 | line-sloped on layer 0, Drawing_border_light, made active first | line-sloped: layer | yes |
| line-layer-hatching,020 | on layer 7 | line-sloped: layer | yes |
| line-layer-dimensions,020 | on layer 8 | line-sloped: layer | yes |
| line-layer-heavy-outlines,020 | on layer 10 | line-sloped: layer | yes |
| line-layer-31,020 | on layer 31, made active and visible first | line-sloped: layer | yes |
| layer-colour-changed,020 | layer 9 colour 5 to 6 | line-sloped: colour | yes |
| layer-renamed,020 | layer 9 called Walls | line-sloped: name | yes |
| line-thickness-0,020 | 0 mm | line-sloped: 0.3 mm there | yes |
| line-thickness-0p5,020 | 0.5 mm | line-sloped: thickness | yes |
| line-thickness-1p3,020 | 1.3 mm | line-sloped: thickness | yes |
| line-style-2,020 | second style in the box, stored as 1 | line-sloped: style 0 there | yes |
| line-style-3,020 | stored as 2 | line-sloped: style | yes |
| line-style-4,020 | stored as 3 | line-sloped: style | yes |
| line-style-5,020 | stored as 4 | line-sloped: style | yes |
| line-style-6,020 | stored as 5 | line-sloped: style | yes |
| two-layers,020 | line-sloped on layer 9, and 60,190 to 120,230 on layer 10 |  | yes |
| two-layers-one-locked,020 | the same | two-layers: layer 10 not active | yes |
| two-layers-one-hidden,020 | the same | two-layers: layer 10 not visible; the program makes it not active too | yes |

## Drawing setup, grid, display

| file | contents | pair of | opened again |
|---|---|---|---|
| setup-paper-a0,020 | A0 | line-sloped: A3 there | yes, fit |
| setup-paper-a4,020 | A4; the line runs off it | line-sloped: paper | yes |
| setup-paper-a4-portrait,020 | A4 upright | setup-paper-a4: a flag at 0x40, the stored size is the same | yes |
| setup-paper-a5,020 | A5; the line is off it | line-sloped: paper | yes: blank: the line is off the paper |
| setup-paper-user-500x100,020 | 500 by 100 mm | line-sloped: paper | yes, fit: blank: the line is off the paper |
| setup-paper-colour,020 | paper grey, colour 1 | line-sloped: paper colour | yes |
| setup-units-cm,020 | centimetres | line-sloped: unit | yes |
| setup-units-m,020 | metres | line-sloped: unit | yes |
| setup-units-inch,020 | inches | line-sloped: unit | yes |
| setup-units-feet,020 | feet | line-sloped: unit | yes |
| setup-units-yard,020 | yards | line-sloped: unit | yes |
| setup-units-user-2540,020 | a unit of our own, 2540 micrometres | line-sloped: unit | yes |
| setup-scale-1-50,020 | scale 1:50 | line-sloped: scale | yes |
| setup-scale-2-1,020 | scale 2:1 | line-sloped: scale | yes |
| setup-origin-100-50,020 | origin at 100,50 | line-sloped: origin; the line's numbers do not change | yes |
| grid-shown,020 | grid on, 10 mm in 10 | line-sloped: grid | yes |
| grid-dotted-25mm-5,020 | dotted grid, 25 mm in 5 | grid-shown | yes |
| display-points-off,020 | points not shown | line-sloped: display | yes |
| display-lines-off,020 | lines not shown, so the picture is empty | line-sloped: display | yes: blank, as it should be |
| display-text-off,020 | text not shown | line-sloped: display | yes |
| display-line-styles-off,020 | line styles off | line-sloped: display | yes |
| display-line-weights-off,020 | line weights off | line-sloped: display | yes |
| display-redraw-by-layer-off,020 | redraw by layer off | line-sloped: display | yes |
| display-fast-text-on,020 | fast text on | line-sloped: display | yes |
| display-text-origin-on,020 | text origin on | line-sloped: display | yes |
| display-page-rulers-on,020 | page rulers on | line-sloped: display | yes, fit |
| display-print-border-on,020 | print border on | line-sloped: display | yes, fit |
| display-crossed-zero-off,020 | crossed zero off | line-sloped: display | yes |

## Fills

| file | contents | pair of | opened again |
|---|---|---|---|
| hatch-none,020 | the outline, 60,200 to 120,240, a group of four lines | the base for the fills | yes |
| hatch-single-line,020 | single lines, 45 degrees, 5 mm, 0.2 mm in from the edge | hatch-none: filled | yes |
| hatch-single-line-0deg,020 | 0 degrees | hatch-single-line: angle | yes |
| hatch-single-line-scale-10,020 | 10 mm | hatch-single-line: spacing | yes |
| hatch-single-line-indent-2mm,020 | 2 mm in from the edge | hatch-single-line: indent | yes |
| hatch-double-rule,020 | double lines | hatch-single-line: hatch | yes |
| hatch-3-of-5,020 | "3 of 5" lines | hatch-single-line: hatch | yes |
| hatch-4-of-5,020 | "4 of 5" lines | hatch-single-line: hatch | yes |
| hatch-solid-0p2mm,020 | solid, lines 0.2 mm apart | hatch-single-line: hatch | yes |
| hatch-solid-0p5mm,020 | solid, lines 0.5 mm apart | hatch-solid-0p2mm: spacing | yes |
| hatch-with-round-hole,020 | a circle, 90,220 radius 10, in the outline's group | hatch-single-line: hole | yes |
| hatch-ring,020 | mesh between circles of radius 10 and 20 at 90,220 |  | yes |
| hatch-pattern-brick,020 | "Brick with gap", scale 1; most of the uprights are missing | hatch-none: filled | yes |
| hatch-pattern-brick-90deg,020 | 90 degrees | hatch-pattern-brick: angle | yes |
| hatch-pattern-brick-scale-2,020 | scale 2 | hatch-pattern-brick: scale | yes |
| hatch-pattern-conifer,020 | "Conifer", from Maps; a few lines go astray | hatch-pattern-brick: pattern | yes |
| hatch-pattern-letters,020 | the first pattern in Text | hatch-pattern-brick: pattern | yes |
| hatch-pattern-heath,020 | "Heath", from Maps | hatch-pattern-brick: pattern | yes |

## Changed after drawing

| file | contents | pair of | opened again |
|---|---|---|---|
| triangle,020 | 100,200, 130,200, 130,220: three lines | the base for the triangle files | yes |
| triangle-selected,020 | saved while selected | triangle: selected flag | yes |
| triangle-moved-20-minus10,020 | moved 20,-10 | triangle | yes |
| triangle-rotated-30,020 | turned 30 degrees about 100,200 | triangle | yes |
| triangle-x-scaled-2,020 | twice as wide | triangle | yes |
| triangle-y-scaled-2,020 | twice as high | triangle | yes |
| triangle-magnified-half,020 | half the size | triangle | yes |
| triangle-array-2-rows-3-columns,020 | 2 rows 25 apart, 3 columns 35 apart | triangle | yes, fit |
| triangle-polar-array-6,020 | 6 round 100,200 | triangle | yes, fit |
| triangle-step-repeat-4,020 | 4, each 15,5 further on | triangle | yes |
| triangle-to-layer-heavy,020 | moved to layer 10 | triangle: layer | yes |
| triangle-grouped,020 | grouped | triangle: group | yes |
| triangle-grouped-ungrouped,020 | grouped and ungrouped | triangle: the same objects again | yes |
| objects,020 | a line, a circle, an arc, a text, a resistor and a dimension | the base for the objects files | yes |
| objects-group,020 | grouped | objects: group | yes |
| objects-rotated-30,020 | turned 30 degrees about 60,200 | objects | yes |
| objects-magnified-1p5,020 | 1.5 times the size | objects | yes, fit |
| objects-x-scaled-1p5,020 | 1.5 times as wide: the circle stays round, the arc's end leaves its circle | objects | yes, fit |
| objects-y-scaled-1p5,020 | 1.5 times as high | objects-x-scaled-1p5: other direction | yes |
| objects-mirrored-x,020 | mirrored each about its own middle, top to bottom | objects | yes |
| objects-mirrored-y,020 | the same, left to right | objects | yes |
| objects-group-mirrored-y,020 | the group mirrored left to right as a whole | objects-group | yes |
| objects-group-rotated-30,020 | the group turned 30 degrees | objects-group | yes |
| group-in-group,020 | two circles grouped, then grouped again with a rectangle round them |  | yes |
| line-and-circle,020 | 60,200 to 120,240 and a circle at 140,200 radius 10 |  | yes |
| line-and-circle-one-deleted,020 | the circle deleted | line-and-circle: also the same objects as line-sloped | yes |
| line-copied-pasted,020 | 60,200 to 80,220 and a pasted copy at 100,200 |  | yes |
| line-broken,020 | 60,200 to 120,200 broken at 90 and 80 |  | yes |
| line-trimmed-by-10,020 | 60,200 to 120,200 changed in length by 10 at one end |  | yes |
| lines-joined,020 | two lines brought to a corner |  | yes |
| chamfer-5mm,020 | a corner at 60,200 and a cut across it; the lines are not trimmed |  | yes |
| stretched,020 | rectangle 60,200 to 120,240, right side pulled out by 20,10 | hatch-none | yes |

## Bigger

| file | contents | pair of | opened again |
|---|---|---|---|
| rectangles-10-by-10,020 | 100 rectangles, 10 by 5, 12 and 8 apart: 400 lines |  | yes, fit |
| one-of-everything,020 | point, rectangle, line, circle, arc, text, symbol, dimension and pointer on layer 9, border on layer 10; the point and the rectangle are in one group |  | yes |
| everything-but-lines,020 | circle, arc, text and symbol |  | yes |

## Exports, in `exports/`

Each is named after the drawing it came from.

| ending | what | from |
|---|---|---|
| -riscdxf,dea | DXF by !RiscDXF 1.60: layer names, line types, built-in symbols as blocks | arc-clockwise, arc, circle, dim-pointer-4-bubble, dim-style-base, group-in-group, hatch-single-line, layer-renamed, line, line-style-2, line-style-6, line-thickness-1p3, objects, objects-x-scaled-1p5, one-of-everything, point, setup-origin-100-50, setup-scale-1-50, setup-units-inch, symbol-flag-placed-twice, symbol-resistor-30deg, symbol-resistor, symbols-electrical-27, symbols-mechanical-8, text-boxed, text-italic, text-punctuation, text, text-superscript, two-layers-one-hidden, two-layers |
| -dxf,dea | DXF by the plot box's DXF driver: layer numbers | arc, circle, dim-linear-internal, line-chain, line, objects, point, symbol-flag-placed-once, text-boxed, text, two-layers |
| -dxf-exploded,dea | DXF by its "Exploded DXF" driver: text as lines | dim-linear-internal, objects, symbol-flag-placed-once, text-boxed, text |
| -csv,dfe | "Point to CSV": points only, so objects-csv has just the heading | objects, point |
| -lister | "Object Lister": sentences, lines ended by CR | arc, circle, dim-linear-internal, line, objects, point, text-boxed, text |
| -hpgl-dxy1300,021 | HPGL, Roland DXY-1300 | arc, circle, line, objects, text, two-layers |
| -hpgl-dxy1300t,021 | HPGL, DXY-1300 with the plotter's own lettering | objects |
| -hpgl-draftpro,021 | HPGL, HP DraftPro | arc, circle, line, objects, text, two-layers |
| -hpgl-draftprot,021 | HPGL, DraftPro with the plotter's own lettering | objects |
| -graphtec,021 | Graphtec MP3x00 | arc, circle, line, objects, text, two-layers |

Every drawing here except flag was also turned into DXF by !RiscDXF and compared with what `riscad.py` reads (`cmpdxf.py`): the same points, lines, circles, arcs and texts in 222 of 227. The five others:
circle-tiny-0p05mm (rounding), text-punctuation and text-superscript (DXF writes % and the degree sign its own way), and objects-x-scaled-1p5 and objects-y-scaled-1p5: the arc's two ends are no longer equally far from its centre, RiscCAD draws it through the start and !RiscDXF through the other end.

## Not here
- **Fillets.** The tool put its arc far off with every pair of lines tried, square or sloping. This is probably the emulator, not the program.
- **Filling a lone circle** left no fill; hatch-ring shows a fill between circles.
- **Pattern fills** are as RiscCAD saved them here, but some of their lines are missing or run across the drawing, though the preview in the box was right. Probably the emulator too. Use them to test reading, not as pictures of the patterns.
- **Printing**: no printer driver was set up.
- **The older 310 form**: 8.01 opens it but does not write it. The program's own map symbols are examples.
- Already in the folder above: default plotter HPGL (allhpgl), drawings brought in from DXF and Draw (fromdxf, fromdraw), a template (hextemp), a symbol saved with its settings (hexsym).
