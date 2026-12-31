# Finer test drawings: MiniDraft 1.10 (Atari ST, 1992, by Jim (J.H.) Taylor)

Made in the program itself (the freely passed-on "PD version"), in the Hatari emulator (ST, monochrome, EmuTOS 1.4), by script with typed sizes and clicked positions. Each drawing was opened again in the program afterwards and its picture taken; the files were made under 8.3 names and renamed here (the name is not stored in the file).

Formats: `.dbd` drawings, `.blk` blocks, `.prn` printouts. The program's only other export, CADja ASCII, is disabled in this version.

Coordinates below are those stored in the file (Y upwards). With the default view a screen pixel (sx, sy) is the point (sx+1000, 1399-sy). Where nothing else is said, the attributes are: width 1, solid, square ends, brick fill with outline, black, mode Rep. Most pictures are at 1:1 from the starting position; "full view" means the view that the program shows on loading.

`../../notes/tools/dbdread.py` reads all of the `.dbd` and `.blk` files here, and its values agree with the table (symbols: record counts and the door's sizes; regular shapes: within 2 units, 5 for the 64-gon).

Not here, because the program does not have it: points, splines, freehand, dimensions, groups, symbol references (a symbol becomes plain records), layers other than the guide flag, colours other than black and white, several sheets, 3D, uneven scaling. Text has no justification. Accented letters were not tried. Import of ASCII text and CADja is disabled.

Left out because they came out byte for byte like another file: vector text with Guide on or with the outline off (same as vtext-base: text takes neither), and a box with Bk off (same as box-base: Bk changes the colour of lines, not of fills). System text with Guide on was also saved without the guide flag.

Pictures that look the same, and why: guides, white objects, mode Rev and the empty drawing give a blank screen; header settings do not change what is on the screen at 1:1; line-base, -snapped, -two-then-undo, -mode-transparent, -mode-xor, -round-ends-width1 and -width2 are one thin line on the screen (the program draws width 2 as 1); system text with a mirror button on looks like plain text; arc-0-359.9 and arc-0-360 are both circles.


## Lines (base: 200 units across, 100 up, width 1, solid, black, Rep)

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| line-base.dbd | line (1200,1150) to (1400,1250) |  | pictures/line-base.png | yes |
| line-reversed.dbd | the same line clicked from the other end | line-base: order of the ends | pictures/line-reversed.png | yes |
| line-style2-longdash.dbd | line style 2 (long dash) | line-base: style | pictures/line-style2-longdash.png | yes |
| line-style3-dot.dbd | line style 3 (dotted) | line-base: style | pictures/line-style3-dot.png | yes |
| line-style4-dashdot.dbd | line style 4 (dash-dot) | line-base: style | pictures/line-style4-dashdot.png | yes |
| line-style5-dash.dbd | line style 5 (dashed) | line-base: style | pictures/line-style5-dash.png | yes |
| line-style6-dashdotdot.dbd | line style 6 (dash-dot-dot) | line-base: style | pictures/line-style6-dashdotdot.png | yes |
| line-width2.dbd | width 2 (drawn as 1 on screen) | line-base: width | pictures/line-width2.png | yes |
| line-width3.dbd | width 3 | line-base: width | pictures/line-width3.png | yes |
| line-width10.dbd | width 10 | line-base: width | pictures/line-width10.png | yes |
| line-arrow-start.dbd | arrow at the first end | line-base: start end | pictures/line-arrow-start.png | yes |
| line-arrow-end.dbd | arrow at the second end | line-base: end end | pictures/line-arrow-end.png | yes |
| line-round-ends-width1.dbd | both ends round, width 1 (looks like line-base) | line-base: both ends | pictures/line-round-ends-width1.png | yes |
| line-round-ends-width10.dbd | both ends round, width 10 | line-width10: both ends | pictures/line-round-ends-width10.png | yes |
| line-white.dbd | colour 0, white (picture is blank: white on white) | line-base: colour | pictures/line-white.png | yes |
| line-guide.dbd | guide line (picture is blank: guides are not redrawn) | line-base: guide byte | pictures/line-guide.png | yes |
| line-mode-transparent.dbd | write mode 2, Tr | line-base: mode | pictures/line-mode-transparent.png | yes |
| line-mode-xor.dbd | write mode 3, Xor | line-base: mode | pictures/line-mode-xor.png | yes |
| line-mode-reverse.dbd | write mode 4, Rev (picture is blank) | line-base: mode | pictures/line-mode-reverse.png | yes |
| line-snapped.dbd | Snap on, grid 10, clicked at (1203,1152) and (1397,1248): stored on the grid points, byte for byte line-base | line-base: snap | pictures/line-snapped.png | yes |
| line-two.dbd | two crossing lines: line-base, then (1200,1250) to (1400,1150) | line-base: one more object | pictures/line-two.png | yes |
| line-two-then-undo.dbd | line-two followed by Undo: the second line is gone, byte for byte line-base | line-two: Undo | pictures/line-two-then-undo.png | yes |
| line-two-xor-width11.dbd | the two crossing lines in Xor, width typed 11: the crossing is white | line-two: width and mode | pictures/line-two-xor-width11.png | yes |
| line-rotated90.dbd | line-base cut, Rotate (90 anticlockwise), pasted | line-base: rotated | pictures/line-rotated90.png | yes |
| line-vflip.dbd | line-base cut, Vflip (left to right), pasted | line-base: mirrored | pictures/line-vflip.png | yes |
| empty-after-undo.dbd | one line drawn, then Undo, then saved: the 64 byte header and no records | line-base: no record | pictures/empty-after-undo.png | yes |

## Boxes (base: lower left (1200,1200), 120 wide, 80 high, brick fill, outline, Rep)

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| box-base.dbd | box |  | pictures/box-base.png | yes |
| box-fill-empty.dbd | empty fill (top left of Fills) | box-base: fill | pictures/box-fill-empty.png | yes |
| box-fill-pattern1.dbd | second square of the top row (pattern 1) | box-base: fill | pictures/box-fill-pattern1.png | yes |
| box-fill-pattern2.dbd | third square of the top row (pattern 2) | box-base: fill | pictures/box-fill-pattern2.png | yes |
| box-fill-solid.dbd | solid black (pattern 8) | box-base: fill | pictures/box-fill-solid.png | yes |
| box-fill-row2.dbd | first square of the second row (pattern 12) | box-base: fill | pictures/box-fill-row2.png | yes |
| box-fill-row3-hatch1.dbd | first square of the third row (hatch 1) | box-base: fill | pictures/box-fill-row3-hatch1.png | yes |
| box-fill-white.dbd | the WH square: white (picture is blank) | box-base: fill | pictures/box-fill-white.png | yes |
| box-no-outline.dbd | outline off | box-base: fill | pictures/box-no-outline.png | yes |
| box-mode-xor.dbd | write mode 3 | box-base: mode | pictures/box-mode-xor.png | yes |
| box-guide.dbd | guide box (picture is blank) | box-base: guide byte | pictures/box-guide.png | yes |
| box-line-settings-changed.dbd | Lines set to style 3 width 5 first: a box records none of it, byte for byte box-base | box-base: line settings | pictures/box-line-settings-changed.png | yes |
| box-rotated90.dbd | box at (1250,1200) cut, rotated 90, pasted: now 80 wide, 120 high | box-base: rotated | pictures/box-rotated90.png | yes |
| order-solid-then-brick.dbd | solid box at (1200,1200), then brick box at (1260,1160) over it | order-brick-then-solid: record order | pictures/order-solid-then-brick.png | yes |
| order-brick-then-solid.dbd | the same two boxes drawn in the other order | order-solid-then-brick: record order | pictures/order-brick-then-solid.png | yes |

## Circles, arcs, ellipses (centre (1300,1200) unless said)

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| circle-r100.dbd | circle radius 100 |  | pictures/circle-r100.png | yes |
| circle-no-outline.dbd | outline off | circle-r100: outline | pictures/circle-no-outline.png | yes |
| circle-guide.dbd | guide circle (picture is blank) | circle-r100: guide byte | pictures/circle-guide.png | yes |
| circle-r5.dbd | circle radius 5 | circle-r100: radius | pictures/circle-r5.png | yes |
| circle-r400.dbd | circle radius 400, picture is the full view | circle-r100: radius | pictures/circle-r400.png | yes |
| circle-r1000.dbd | circle radius 1000, picture is the full view | circle-r100: radius | pictures/circle-r1000.png | yes |
| circle-r2000.dbd | circle radius 2000, picture is the full view | circle-r100: radius | pictures/circle-r2000.png | yes |
| arc-0-90.dbd | arc radius 100, 0 to 90 degrees |  | pictures/arc-0-90.png | yes |
| arc-90-180.dbd | 90 to 180 | arc-0-90: angles | pictures/arc-90-180.png | yes |
| arc-270-90.dbd | 270 to 90, across 0 | arc-0-90: angles | pictures/arc-270-90.png | yes |
| arc-0-359.9.dbd | typed 0 and 359.9 | arc-0-90: angles | pictures/arc-0-359.9.png | yes |
| arc-0-360.dbd | typed 0 and 360: kept as 3600, not folded to 0 | arc-0-359.9: end angle | pictures/arc-0-360.png | yes |
| arc-rotated90.dbd | arc-0-90 cut, Rotate, pasted (picture is the full view) | arc-0-90: rotated | pictures/arc-rotated90.png | yes |
| arc-vflip.dbd | arc-0-90 cut, Vflip, pasted | arc-0-90: mirrored | pictures/arc-vflip.png | yes |
| arc-hflip.dbd | arc-0-90 cut, Hflip, pasted | arc-0-90: mirrored | pictures/arc-hflip.png | yes |
| arc-guide.dbd | guide arc (picture is blank) | arc-0-90: guide byte | pictures/arc-guide.png | yes |
| ellipse-120x60.dbd | ellipse, H-rad 120, V-rad 60 |  | pictures/ellipse-120x60.png | yes |
| ellipse-60x120.dbd | H-rad 60, V-rad 120 | ellipse-120x60: radii | pictures/ellipse-60x120.png | yes |
| ellipse-guide.dbd | guide ellipse (picture is blank) | ellipse-120x60: guide byte | pictures/ellipse-guide.png | yes |
| ellarc-0-90.dbd | elliptical arc 120 x 60, 0 to 90 |  | pictures/ellarc-0-90.png | yes |
| ellarc-90-180.dbd | 90 to 180 | ellarc-0-90: angles | pictures/ellarc-90-180.png | yes |
| ellarc-rotated90.dbd | ellarc-0-90 rotated: the radii change places (full view) | ellarc-0-90: rotated | pictures/ellarc-rotated90.png | yes |
| ellarc-vflip.dbd | mirrored left to right (full view) | ellarc-0-90: mirrored | pictures/ellarc-vflip.png | yes |
| ellarc-hflip.dbd | mirrored top to bottom | ellarc-0-90: mirrored | pictures/ellarc-hflip.png | yes |
| ellarc-guide.dbd | guide elliptical arc (picture is blank) | ellarc-0-90: guide byte | pictures/ellarc-guide.png | yes |

## Polygons and polylines

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| polygon-triangle.dbd | polygon (1200,1150) (1400,1150) (1300,1280), brick |  | pictures/polygon-triangle.png | yes |
| polygon-solid.dbd | solid fill | polygon-triangle: fill | pictures/polygon-solid.png | yes |
| polygon-guide.dbd | guide polygon (picture is blank) | polygon-triangle: guide byte | pictures/polygon-guide.png | yes |
| polygon-with-hole.dbd | one polygon of 10 points: outer rectangle (1200,1100)-(1450,1300), then inner (1250,1150)-(1400,1250). The seam shows |  | pictures/polygon-with-hole.png | yes |
| polyline-2-points.dbd | polyline with one segment, the points of line-base | line-base: polyline record, not line | pictures/polyline-2-points.png | yes |
| polyline-zigzag.dbd | polyline (1200,1150) (1250,1250) (1300,1150) (1350,1250) |  | pictures/polyline-zigzag.png | yes |
| polyline-style5-dash.dbd | line style 5 | polyline-zigzag: style | pictures/polyline-style5-dash.png | yes |
| polyline-width5.dbd | width 5 | polyline-zigzag: width | pictures/polyline-width5.png | yes |
| polyline-arrow-end.dbd | arrow at the last point | polyline-zigzag: end end | pictures/polyline-arrow-end.png | yes |
| polyline-guide.dbd | guide polyline (picture is blank) | polyline-zigzag: guide byte | pictures/polyline-guide.png | yes |
| regular-polygon-6.dbd | Regular Polygon: radius 100, 6 sides, angle 0, centre (1300,1200). A polygon record |  | pictures/regular-polygon-6.png | yes |
| regular-polygon-64.dbd | 64 sides | regular-polygon-6: sides | pictures/regular-polygon-64.png | yes |
| regular-polyline-5.dbd | Regular Polyline: radius 100, 5 sides, angle 0. A polyline of 6 points, the last repeating the first |  | pictures/regular-polyline-5.png | yes |
| regular-polyline-5-angle90.dbd | angle 90. The program puts the last corner at (1395,1259) instead of (1395,1231): the shape is skewed, as drawn | regular-polyline-5: angle | pictures/regular-polyline-5-angle90.png | yes |
| regular-polygon-5-angle90.dbd | Regular Polygon, 5 sides, angle 90: the same corners and the same wrong one, as a filled polygon record | regular-polyline-5-angle90: polygon record | pictures/regular-polygon-5-angle90.png | yes |

## System text (base: "ABC 123", height 4, at (1200,1200), black, no style)

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| text-height4.dbd | height 4 |  | pictures/text-height4.png | yes |
| text-height6.dbd | height 6 | text-height4: height | pictures/text-height6.png | yes |
| text-height13.dbd | height 13 | text-height4: height | pictures/text-height13.png | yes |
| text-height26.dbd | height 26 | text-height4: height | pictures/text-height26.png | yes |
| text-even-length.dbd | "ABCD": four characters, to show the padding | text-height13: the text | pictures/text-even-length.png | yes |
| text-bold.dbd | bold | text-height13: style byte | pictures/text-bold.png | yes |
| text-light.dbd | light | text-height13: style byte | pictures/text-light.png | yes |
| text-slanted.dbd | slanted | text-height13: style byte | pictures/text-slanted.png | yes |
| text-underlined.dbd | underlined | text-height13: style byte | pictures/text-underlined.png | yes |
| text-outlined.dbd | outlined | text-height13: style byte | pictures/text-outlined.png | yes |
| text-mirror-lr-button.dbd | first unnamed button (mirror left-right) on; system text is not drawn mirrored | text-height13: style byte | pictures/text-mirror-lr-button.png | yes |
| text-mirror-tb-button.dbd | second unnamed button (mirror top-bottom) on; not drawn mirrored | text-height13: style byte | pictures/text-mirror-tb-button.png | yes |
| text-up.dbd | arrow button: 90 degrees | text-height13: angle | pictures/text-up.png | yes |
| text-left.dbd | arrow button: 180 | text-height13: angle | pictures/text-left.png | yes |
| text-down.dbd | arrow button: 270 | text-height13: angle | pictures/text-down.png | yes |
| text-white.dbd | white (Bk off; picture is blank) | text-height13: colour | pictures/text-white.png | yes |
| text-long.dbd | 60 characters typed at (1100,1200): the box holds 59, the last one typed replaces the 59th |  | pictures/text-long.png | yes |
| text-punctuation.dbd | punctuation, at (1150,1200) |  | pictures/text-punctuation.png | yes |
| text-rotated90.dbd | text at (1250,1200) height 4 cut, Rotate, pasted | text-height4: angle and place | pictures/text-rotated90.png | yes |
| text-vflip.dbd | Vflip: still reads left to right, moved to the mirrored box | text-height4: place | pictures/text-vflip.png | yes |
| text-hflip.dbd | Hflip: still upright, moved | text-height4: place | pictures/text-hflip.png | yes |
| text-scaled2.dbd | Scale 2:1: the height becomes 8 | text-height4: height and place | pictures/text-scaled2.png | yes |

## Vector text (base: "ABC 123", angle 0, 100 %, filled font, at (1200,1200) or (1250,1200))

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| vtext-base.dbd | vector text at (1250,1200), filled font, brick fill selected |  | pictures/vtext-base.png | yes |
| vtext-size200.dbd | size 200 % (at (1200,1200)) | vtext-base: size (and x) | pictures/vtext-size200.png | yes |
| vtext-size50.dbd | size 50 % (at (1200,1200)) | vtext-base: size (and x) | pictures/vtext-size50.png | yes |
| vtext-90deg.dbd | angle 90 (at (1200,1200)) | vtext-base: angle (and x) | pictures/vtext-90deg.png | yes |
| vtext-45deg.dbd | angle 45 (at (1200,1200)) | vtext-base: angle (and x) | pictures/vtext-45deg.png | yes |
| vtext-line-font.dbd | Line font (at (1200,1200)) | vtext-base: font byte (and x) | pictures/vtext-line-font.png | yes |
| vtext-bold.dbd | bold (at (1200,1200)) | vtext-base: style byte (and x) | pictures/vtext-bold.png | yes |
| vtext-mirrored-lr.dbd | first unnamed button: mirrored left to right (at (1200,1200)) | vtext-base: style byte (and x) | pictures/vtext-mirrored-lr.png | yes |
| vtext-mirrored-tb.dbd | second unnamed button: mirrored top to bottom (at (1200,1200)) | vtext-base: style byte (and x) | pictures/vtext-mirrored-tb.png | yes |
| vtext-even-length.dbd | "ABCD" | vtext-base: the text (and x) | pictures/vtext-even-length.png | yes |
| vtext-fill-solid.dbd | solid fill selected | vtext-base: pattern byte | pictures/vtext-fill-solid.png | yes |
| vtext-fill-hatch.dbd | hatch 1 selected | vtext-base: fill type and pattern | pictures/vtext-fill-hatch.png | yes |
| vtext-fill-white.dbd | WH fill selected: white (picture is blank) | vtext-base: colour and pattern | pictures/vtext-fill-white.png | yes |
| vtext-mode-xor.dbd | write mode 3 | vtext-base: mode | pictures/vtext-mode-xor.png | yes |
| vtext-rotated90.dbd | vtext at (1250,1200) cut, Rotate, pasted | vtext-base: angle and place | pictures/vtext-rotated90.png | yes |
| vtext-vflip.dbd | Vflip: the mirror-left-right bit is set | vtext-base: style byte and place | pictures/vtext-vflip.png | yes |
| vtext-hflip.dbd | Hflip: the mirror-top-bottom bit is set | vtext-base: style byte and place | pictures/vtext-hflip.png | yes |
| vtext-scaled2.dbd | Scale 2:1: size 200 % | vtext-base: size and place | pictures/vtext-scaled2.png | yes |

## Library symbols (saved as ordinary records; placed with the reference point at (1300,1150) unless said)

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| symbol-door.dbd | Architectural: 30x72 door, 6 records: boxes and a circle |  | pictures/symbol-door.png | yes |
| symbol-door-twice.dbd | the door pasted at (1250,1150) and (1400,1150): the records twice | symbol-door: placed twice | pictures/symbol-door-twice.png | yes |
| symbol-door-rotated90.dbd | rotated before pasting | symbol-door: rotated | pictures/symbol-door-rotated90.png | yes |
| symbol-door-vflip.dbd | mirrored left to right | symbol-door: mirrored | pictures/symbol-door-vflip.png | yes |
| symbol-door-scaled2.dbd | Scale 2:1 | symbol-door: scaled | pictures/symbol-door-scaled2.png | yes |
| symbol-door-swing.dbd | Architectural: door swing in plan (box and 22-point polyline) |  | pictures/symbol-door-swing.png | yes |
| symbol-window.dbd | Architectural: window (4 boxes) |  | pictures/symbol-window.png | yes |
| symbol-bath.dbd | Architectural: bath |  | pictures/symbol-bath.png | yes |
| symbol-mech-diameter.dbd | Mechanical: diameter sign (arc and line) |  | pictures/symbol-mech-diameter.png | yes |
| symbol-resistor.dbd | Electrical: resistor (2 polylines) |  | pictures/symbol-resistor.png | yes |
| symbol-and-gate.dbd | Electrical: AND gate (arc and polyline, width 3) |  | pictures/symbol-and-gate.png | yes |

## Header: line-base saved after one setting was changed (default header: origin (1100,1100), screen (1000,1000), 24 pin, 1:2, landscape, 80 column sheet, grid 10)

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| header-grid20.dbd | Units: Pixels/grid 20 | line-base: grid | pictures/header-grid20.png | yes |
| header-origin.dbd | Set Origin clicked at (1300,1200) | line-base: origin | pictures/header-origin.png | yes |
| header-view-paged.dbd | Right arrow once, then line-base drawn at the same screen places: line 444 further right (full view) | line-base: screen offset and x | pictures/header-view-paged.png | yes |
| header-units-magnify2.dbd | Units: Magnify 2, the line drawn at the same screen places | line-base: screen offset and coordinates | pictures/header-units-magnify2.png | yes |
| header-far-offsets.dbd | Edit > Keyboard offsets 30000, 30000: coordinates above 30000 (full view) | line-base: screen offset and coordinates | pictures/header-far-offsets.png | yes |
| header-print-1to3.dbd | printed with 1:3 | line-base: pins per pixel 1, columns, dots | pictures/header-print-1to3.png | yes |
| header-print-portrait.dbd | printed in Portrait | line-base: landscape word 0, columns | pictures/header-print-portrait.png | yes |
| header-print-a3.dbd | printed with drawing size A3 (the program says tiling is disabled and prints one page) | line-base: size code, sheet, columns | pictures/header-print-a3.png | yes |
| header-print-9pin-a4-portrait.dbd | printed as 9 pin, 1:1, portrait, paper A4, drawing A4 | line-base: printer, sheet, orientation | pictures/header-print-9pin-a4-portrait.png | yes |

## Larger drawings

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| mixed-house.dbd | a house front with every kind of object: polygon roof, box wall, a door and two windows from the library, circle, arc, ellipse, elliptical arc, polyline, line, system text "WORKSHOP", vector text "PLAN 1" (24 records) |  | pictures/mixed-house.png | yes |
| many-60-windows.dbd | 60 library windows pasted in a 10 by 6 grid, 48 apart, the first at (1060,1299): 240 boxes |  | pictures/many-60-windows.png | yes |
| block-pasted.dbd | linebox.blk loaded into an empty drawing and pasted at (1300,1200) |  | pictures/block-pasted.png | yes |

## Blocks

| File | What is in it | Picture | Opened again |
|---|---|---|---|
| symbol-door.blk | the library's 30x72 door saved with Block Save: the records of symbol-door measured from the symbol's reference point, the lower left corner | pictures/symbol-door-blk.png | yes, loaded and pasted |
| linebox.blk | a line (1200,1150)-(1400,1250) and a box at (1200,1150) 120x80, marked from screen corner (1150,1319) and copied: coordinates relative to that corner, so y is negative | pictures/linebox-blk.png | yes, loaded and pasted |

## Printouts

The bytes the program sent to the printer (Epson ESC/P graphics). The picture beside each is rendered from those bytes, one pixel per printer dot, not taken from the program.

| File | Of | Settings | Picture |
|---|---|---|---|
| line-base.prn | line-base.dbd | 24 pin, 1:2, landscape (the default) | pictures/line-base-prn.png |
| mixed-house.prn | mixed-house.dbd | the default | pictures/mixed-house-prn.png |
| header-print-1to3.prn | header-print-1to3.dbd | 1:3 | pictures/header-print-1to3-prn.png |
| header-print-portrait.prn | header-print-portrait.dbd | portrait | pictures/header-print-portrait-prn.png |
| header-print-a3.prn | header-print-a3.dbd | A3 drawing size, page 1 only | pictures/header-print-a3-prn.png |
| header-print-9pin-a4-portrait.prn | header-print-9pin-a4-portrait.dbd | 9 pin | pictures/header-print-9pin-a4-portrait-prn.png |
