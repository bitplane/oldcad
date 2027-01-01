# ST-CAD: small test drawings, one change at a time

ST-CAD 1.63 by Matthias Krutz, Atari ST/TT/Falcon, Germany, 2000. Shareware, used unregistered: the edition for the 68030 in Hatari 2.6.1 (TT, EmuTOS 1.4, fVDI with the Liberation fonts in place of NVDI). All drawings are our own, made in the program on 1 January 2027 (the files carry that date). They add pairs to the larger drawings in `programs/st-cad/testdata`.

Files are `.DVG` version 0110. The program writes no other drawing format when unregistered (no DXF export, no printer driver here). It does write symbol libraries (`.SYM`) and a clipboard file, both included.

Every drawing starts from an empty template: A4 sideways (297 x 210 mm), mm, 1:1, origin at the bottom left, one layer "0", line group off, new objects "by layer" (black, solid). Coordinates are in mm, angles anticlockwise. "The line" is 20,20 to 120,80. Where a setting was changed after drawing, the stored objects are the same as in the base.

Each drawing was opened again after the program had been closed and restarted; the title bar named the file, and the picture shows that window. Settings pairs (units, layers, grid and so on) look like line-base in the picture: the difference is in the file.

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| line-base.DVG | One line 20,20 to 120,80, colour and line type by layer, layer "0". The base for most pairs |  | pictures/line-base.png | yes |
| line-red.DVG | The line in red | line-base: colour | pictures/line-red.png | yes |
| line-short-dashes.DVG | The line with line type "Strich kurz" (short dashes) | line-base: line type | pictures/line-short-dashes.png | yes |
| line-pen-width-1mm.DVG | The line; width of pen 1 (black) set to 1.0 mm in Stiftzuordnung | line-base: one pen width | pictures/line-pen-width-1mm.png | yes |
| line-moved.DVG | The line moved by 30,20: now 50,40 to 150,100 | line-base: moved | pictures/line-moved.png | yes |
| line-turned-90.DVG | The line turned 90 degrees round 20,20: 20,20 to -40,120 | line-base: turned | pictures/line-turned-90.png | yes |
| line-deleted-other.DVG | A second line 20,40 to 120,100 was drawn and deleted before saving. It is not in the file | line-base: same objects | pictures/line-deleted-other.png | yes |
| line-selected.DVG | The line, saved while it was selected | line-base: selection | pictures/line-selected.png | yes |
| line-negative.DVG | Line -50,-30 to -10,-5 (left of and below the sheet; picture zoomed out) | line-base: numbers | pictures/line-negative.png | yes |
| line-very-large.DVG | Line 0,0 to 100000,50000 | line-base: numbers | pictures/line-very-large.png | yes |
| line-very-small.DVG | Line 10,10 to 10.001,10.002. Too small to see in the picture | line-base: numbers | pictures/line-very-small.png | yes |
| line-fractions.DVG | Line 12.345,23.456 to 98.765,87.654 | line-base: numbers | pictures/line-fractions.png | yes |
| circle.DVG | Circle, centre 100,100, radius 40 |  | pictures/circle.png | yes |
| arc-across-0.DVG | Arc, centre 100,100, radius 40, anticlockwise from 300 to 60 degrees | circle | pictures/arc-across-0.png | yes |
| polyline-open.DVG | Open polyline 20,20 80,20 80,60 140,90: three lines in a group |  | pictures/polyline-open.png | yes |
| polyline-closed.DVG | Closed polyline 20,20 80,20 80,60 20,20 | polyline-open: last point | pictures/polyline-closed.png | yes |
| rectangle.DVG | Rectangle 20,20 to 80,60: four lines in a group |  | pictures/rectangle.png | yes |
| rectangle-ungrouped.DVG | The rectangle after "Gruppe aufloesen" | rectangle: group numbers 1 -> 0 | pictures/rectangle-ungrouped.png | yes |
| ellipse.DVG | Ellipse, centre 100,100, half axes 60 and 30, level |  | pictures/ellipse.png | yes |
| ellipse-turned-30.DVG | The same turned 30 degrees | ellipse: angle | pictures/ellipse-turned-30.png | yes |
| sheet-a3.DVG | The line on A3 sideways (420 x 297) | line-base: sheet | pictures/sheet-a3.png | yes |
| sheet-a0.DVG | On A0 sideways (1189 x 841) | line-base: sheet | pictures/sheet-a0.png | yes |
| sheet-a5.DVG | On A5 sideways (210 x 148) | line-base: sheet | pictures/sheet-a5.png | yes |
| sheet-a4-upright.DVG | On A4 upright | line-base: sheet turned | pictures/sheet-a4-upright.png | yes |
| sheet-free-500x300.DVG | On a free sheet 500 x 300 mm | line-base: sheet | pictures/sheet-free-500x300.png | yes |
| scale-1-10.DVG | Scale 1:10, set after drawing | line-base: scale | pictures/scale-1-10.png | yes |
| scale-2-1.DVG | Scale 2:1 | line-base: scale | pictures/scale-2-1.png | yes |
| line-group-035.DVG | Line group 0.35, set after drawing | line-base: line group | pictures/line-group-035.png | yes |
| line-group-07.DVG | Line group 0.7 | line-base: line group | pictures/line-group-07.png | yes |
| unit-cm.DVG | Unit set to cm after drawing; the stored numbers stay in mm | line-base: unit | pictures/unit-cm.png | yes |
| unit-inch.DVG | Unit inch | line-base: unit | pictures/unit-inch.png | yes |
| unit-m.DVG | Unit m | line-base: unit | pictures/unit-m.png | yes |
| angles-degrees-minutes.DVG | Angles written as degrees/minutes/seconds | line-base: angle format | pictures/angles-degrees-minutes.png | yes |
| angles-radians.DVG | Angles written in radians | line-base: angle format | pictures/angles-radians.png | yes |
| lengths-scientific.DVG | Lengths written "wissenschaftlich" | line-base: length format | pictures/lengths-scientific.png | yes |
| origin-50-40.DVG | Origin ("Nullpunkt") set to 50,40 after drawing; the line keeps its stored numbers | line-base: origin | pictures/origin-50-40.png | yes |
| grid-ortho-snap.DVG | Snap on, 2 x 3 mm, snap angle 15; grid on, 20 x 25 mm; right angles only on | line-base: drawing aids | pictures/grid-ortho-snap.png | yes |
| grid-on.DVG | Only the grid switched on | line-base: grid byte | pictures/grid-on.png | yes |
| ortho-on.DVG | Only "Ortho" switched on | line-base: ortho byte | pictures/ortho-on.png | yes |
| layer-second.DVG | A second layer "Layer 1", made current; the line is on it | line-base: layer | pictures/layer-second.png | yes |
| layer-renamed.DVG | The same with the layer renamed to "Walls" (the old name's last character stays after the ending zero) | layer-second: name | pictures/layer-renamed.png | yes |
| layer-red.DVG | Layer 1 is red; the line takes it by layer | layer-second: layer colour | pictures/layer-red.png | yes |
| layer-short-dashes.DVG | Layer 1 has short dashes | layer-second: layer line type | pictures/layer-short-dashes.png | yes |
| layers-two-lines.DVG | Line 20,20 to 120,80 on layer "0" and line 20,40 to 120,100 on "Layer 1" |  | pictures/layers-two-lines.png | yes |
| layers-two-lines-one-off.DVG | The same with "Layer 1" switched off; only one line shows | layers-two-lines: layer on/off | pictures/layers-two-lines-one-off.png | yes |
| text-base.DVG | Text "Test ABC 123" at 50,100, 7 mm, Liberation Sans (5693), level |  | pictures/text-base.png | yes |
| text-height-10.DVG | 10 mm high | text-base: height | pictures/text-height-10.png | yes |
| text-angle-30.DVG | Angle 30 degrees | text-base: angle | pictures/text-angle-30.png | yes |
| text-slant-15.DVG | Slant ("Neigung") 15 degrees | text-base: slant | pictures/text-slant-15.png | yes |
| text-wide.DVG | Width "breit" | text-base: width | pictures/text-wide.png | yes |
| text-width-150.DVG | Width 150 % | text-base: width | pictures/text-width-150.png | yes |
| text-mirrored.DVG | Mirrored, at 150,100 | text-base: mirrored (and place) | pictures/text-mirrored.png | yes |
| text-centred.DVG | Centred on 100,100 | text-base: alignment (and place) | pictures/text-centred.png | yes |
| text-right.DVG | Set right, at 150,100 | text-base: alignment (and place) | pictures/text-right.png | yes |
| text-serif.DVG | Font Liberation Serif (23645) | text-base: font | pictures/text-serif.png | yes |
| text-red.DVG | Red text | text-base: colour | pictures/text-red.png | yes |
| text-accents.DVG | Text with the characters AOUaouss-e-n with accents, picked from the ASCII table | text-base: characters | pictures/text-accents.png | yes |
| text-degree-diameter.DVG | "45", then the degree and diameter buttons | text-base: characters | pictures/text-degree-diameter.png | yes |
| text-long.DVG | A long line at 20,100, 5 mm high. 66 characters were typed, the field holds 65: the last one replaced the three before it | text-base: length | pictures/text-long.png | yes |
| text-three-lines.DVG | Three lines typed into one text window: "first line", "second line", "third line", at y 100, 90, 80, one group |  | pictures/text-three-lines.png | yes |
| dim-horizontal.DVG | Horizontal dimension of 20,20 to 120,20, dimension line at y 50, no decimals, arrows inside. Base for the dim- pairs |  | pictures/dim-horizontal.png | yes |
| dim-two-decimals.DVG | Two decimals | dim-horizontal: decimals | pictures/dim-two-decimals.png | yes |
| dim-with-unit.DVG | With the unit (100 mm) | dim-horizontal: unit | pictures/dim-with-unit.png | yes |
| dim-brackets.DVG | In brackets | dim-horizontal: brackets | pictures/dim-brackets.png | yes |
| dim-diameter-sign.DVG | With the diameter sign | dim-horizontal: sign | pictures/dim-diameter-sign.png | yes |
| dim-red.DVG | Red | dim-horizontal: colour | pictures/dim-red.png | yes |
| dim-arrows-outside.DVG | Arrows outside at both ends | dim-horizontal: ends | pictures/dim-arrows-outside.png | yes |
| dim-dots.DVG | Dots at both ends | dim-horizontal: ends | pictures/dim-dots.png | yes |
| dim-no-ends.DVG | No ends | dim-horizontal: ends | pictures/dim-no-ends.png | yes |
| dim-figure-left.DVG | Figure at the left | dim-horizontal: place of figure | pictures/dim-figure-left.png | yes |
| dim-figure-right.DVG | Figure at the right | dim-horizontal: place of figure | pictures/dim-figure-right.png | yes |
| dim-height-7.DVG | Dimension height 7 mm instead of 3.5 (a drawing setting) | dim-horizontal: height | pictures/dim-height-7.png | yes |
| dim-style-2.DVG | Second dimension style (figure in the line) | dim-horizontal: style | pictures/dim-style-2.png | yes |
| dim-vertical.DVG | Vertical dimension of 50,20 to 50,120, line at x 80 | dim-horizontal: direction | pictures/dim-vertical.png | yes |
| dim-aligned.DVG | Aligned dimension of 20,20 to 100,80 (length 100) | dim-horizontal: direction | pictures/dim-aligned.png | yes |
| dim-free-words.DVG | "assoziativ" off and the words ABOUT 100 typed: the dimension (no number) and a dimension text in one group | dim-horizontal: figure | pictures/dim-free-words.png | yes |
| dim-radius.DVG | Circle at 100,100 radius 40 and a radius dimension (R40) to the right | circle: dimension added | pictures/dim-radius.png | yes |
| fill.DVG | Filled rectangle 20,20 to 80,60, black by layer, brightness 128, with outline |  | pictures/fill.png | yes |
| fill-no-outline.DVG | Without outline | fill: outline | pictures/fill-no-outline.png | yes |
| fill-light.DVG | Brightness 32 | fill: brightness | pictures/fill-light.png | yes |
| fill-green.DVG | Green | fill: colour | pictures/fill-green.png | yes |
| fill-four-corners.DVG | Filled area 20,20 80,20 100,60 40,80 | fill: corners | pictures/fill-four-corners.png | yes |
| hatch-45deg-5mm.DVG | Rectangle 20,20 to 80,60 hatched at 45 degrees, 5 mm apart: 4 outline lines and 14 hatch lines |  | pictures/hatch-45deg-5mm.png | yes |
| hatch-0deg.DVG | Hatched at 0 degrees | hatch-45deg-5mm: angle | pictures/hatch-0deg.png | yes |
| hatch-10mm.DVG | 10 mm apart | hatch-45deg-5mm: spacing | pictures/hatch-10mm.png | yes |
| hatch-with-hole.DVG | The same rectangle with a circle (50,40 radius 12) as a hole | hatch-45deg-5mm: hole | pictures/hatch-with-hole.png | yes |
| hatch-crossed.DVG | Crossed hatching | hatch-45deg-5mm: crossed | pictures/hatch-crossed.png | yes |
| symbol-once.DVG | Symbol "Plate" from PARTS.SYM at 50,50 |  | pictures/symbol-once.png | yes |
| symbol-twice.DVG | Plate at 50,50 and at 150,100 | symbol-once: twice | pictures/symbol-twice.png | yes |
| symbol-turned-90.DVG | Plate at 100,50 turned 90 degrees | symbol-once: angle (and place) | pictures/symbol-turned-90.png | yes |
| symbol-scale-2.DVG | Plate at 50,50, scale 2 | symbol-once: scale | pictures/symbol-scale-2.png | yes |
| symbol-mirrored.DVG | Plate at 50,50, the axis line x 150 from y 20 to 150, and a mirrored copy of the plate (original kept) | symbol-once: mirrored copy | pictures/symbol-mirrored.png | yes |
| symbol-nest-source.DVG | Symbol "Arrow" (a group) at 100,100 and a loose line 60,60 to 140,60; from these the symbol "Nest" was made |  | pictures/symbol-nest-source.png | yes |
| symbol-nested.DVG | "Nest" (base 100,100) put in at 150,80: all four lines are now one group, the inner group is gone | symbol-nest-source: groups | pictures/symbol-nested.png | yes |
| many-200-lines.DVG | 200 lines from x 10 to 40, the first at y 10, one every 0.9 mm up to y 189.1 ("Mehrfach kopieren", 199 copies). 200 is the unregistered limit |  | pictures/many-200-lines.png | yes |
| clipboard-line.DVG | The clipboard file after "Kopieren" (Control C) of a rectangle 20,20 to 80,60, base point 20,20. Not a drawing: it starts `ST-CAD_SYM0110` | rectangle | none | pasted back with Control V |
| symbol-nest-library.SYM | A symbol library with one symbol "Nest", base 100,100: the group "Arrow" and a loose line | symbol-nest-source | none | put into a drawing again after a restart |

## Notes

- Text is drawn level, unslanted, at normal width by fVDI whatever the file says, so the pictures of text-angle-30, text-slant-15, text-wide, text-width-150 and text-mirrored don't show the change. The numbers are right in the file. Two pairs that move the text too (mirrored, centred and right) say so in the table.
- line-very-small is too short to see.
- A deleted object is not written to the file, so there is no "compressed" partner for line-deleted-other.

## What the program has that isn't here

- An empty text: OK with an empty window places nothing.
- A snap base: we could not get the program to keep one.
- DXF export and printing (registered version and GDOS drivers only). DXF import in the "Technobox/CAD" way and GEM import were not tried.
- Points, construction lines, freehand lines, polygons, other circle, arc and dimension kinds, symbols' library information, templates and DXF import are in `programs/st-cad/testdata`.
- Splines, 3D, attributes, locked layers: the program has none that we found.
