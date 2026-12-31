# AllyCAD 3.60 (Windows) test drawings: one of each

169 small drawings, each in every format that the program writes, made 31 December 2026 in AllyCAD 3.6 Freeware, "Version 3.60 (Build 3) 04/01/2008", by Knowledge Base Software, under Wine 11. All are our own. The drawings in the folder above (T01 to T43, BUSLOOP) are older and mostly in surveyor coordinates.

**How they were made.** Each is one macro, `macros/NAME.mac`, run in the program: it clears the drawing, sets everything that matters, draws with typed coordinates, saves the DRG and writes the exports. So the macro has the exact numbers. Then the program was started afresh, each DRG opened, Zoom All (and Draw All Hatch where there is one), and the picture taken.

**Settings, unless the table says otherwise:** Cartesian coordinates, millimetres, A3 landscape, 1:1, pen 1 (red), line type 1 (continuous), width 0, layer 0, Arial. Widths and text sizes in the macros are in tenths of a millimetre on paper.

| Folder | What |
|---|---|
| here | NAME.drg, the program's own file; geometry-*.geo, the construction lines beside it |
| `dump/` | the program's own listing (Tools > Dump Data) of every object with its coordinates: **compare a reader with this** |
| `listing/` | Export Macro, which draws the same again. The program leaves the inserts of blocks out of it |
| `dxf/`, `dwg/` | AutoCAD release 12 (AC1009), Save As |
| `cex/` | Caddie exchange, text. Widths, pen 200, bulges, blocks and pictures are lost in it, ellipses become circles and hatches plain black fills |
| `dos/` | the drawing for AllyCAD for DOS (also .drg, another format) and its .ini. It leaves out polylines, blocks and texts of several lines, so those files are empty |
| `versions/` | `everything` as DWG and DXF of AutoCAD 13, 14, 2000, 2004 and 2007 |
| `pictures/` | the DRG opened again |
| `picture-in/` | tiles.bmp, the picture that `bitmap` points to as C:\in\tiles.bmp |

The reader `new/notes/tools/allycad_drg.py` reads all of them, and `allycad_drg.py --check . dump` finds every coordinate, pen, type, width, size and text the same as in the program's listing.

Good to know:

- **Opened again:** every DRG here, after a restart. Of the exports, these ten in each of dxf, dwg, cex and dos: everything, block-uneven, ellipse-30deg, polyline-bulged, text-lines-centred, hatch-hole, symbol-attribute, dim-horizontal, circle, line-chain. They came back as they should, less what the table above says is lost; dashed lines in DXF and DWG come back continuous.
- `bitmap` opens, but its picture is blank: the program under Wine draws no pictures, only the placeholder (`bitmap-placeholder`).
- Zoom All goes by the drawing's points, so an arrow's head, a text or an ordinate can run over the edge of a picture.
- A small x in some pictures is the program's cursor, and the dashed magenta frame is the paper.
- An ellipse is typed with one axis and a ratio; the axis goes along the angle, and across it the ellipse is axis / ratio wide.
- `INSERT ... 30` turned the block clockwise, `ROTATE` and `ADDSYM` turn anticlockwise.
- The hatch pen given to STARTHATCHEX is not kept. The hatch has the outline's pen.
- The machine had no Windows fonts, so the letters in the pictures are stand-ins; the font names in the files are the real ones.
- An object called AFTER or P160 with nothing in it is what the program leaves after a hatch or a symbol.
- The preview inside each DRG (record 1000) holds a few leftover bytes of memory and differs from save to save.

| File | What is in it | Pair of, and what differs | Picture | Opened again |
|---|---|---|---|---|
| empty | nothing drawn |  | picture | yes |
| line | line (10,20)-(60,45), pen 1, line type 1, width 0, layer 0 | `empty`: one line | picture | yes |
| line-pen3 | line (10,20)-(60,45) | `line`: pen 3 (yellow) | picture | yes |
| line-pen8 | line (10,20)-(60,45) | `line`: pen 8 (blue) | picture | yes |
| line-pen200 | line (10,20)-(60,45) | `line`: pen 200 | picture | yes |
| line-pen-bylayer | line (10,20)-(60,45) | `line`: pen 256 = by layer | picture | yes |
| line-type2 | line (10,20)-(60,45) | `line`: line type 2 | picture | yes |
| line-type3 | line (10,20)-(60,45) | `line`: line type 3 | picture | yes |
| line-type-bylayer | line (10,20)-(60,45) | `line`: line type 256 = by layer | picture | yes |
| line-width7 | line (10,20)-(60,45) | `line`: width 7 (0.7 mm) | picture | yes |
| line-width20 | line (10,20)-(60,45) | `line`: width 20 (2 mm) | picture | yes |
| line-reversed | line (60,45)-(10,20) | `line`: ends the other way round | picture | yes |
| line-two | lines (10,20)-(60,45) and (10,30)-(60,55) | `line`: a second line | picture | yes |
| line-two-swapped | the same two lines | `line-two`: drawn in the other order | picture | yes |
| line-chain | one LINE command through 4 points: 3 lines in one object |  | picture | yes |
| line-separate | PTLINE: two separate lines | `line-chain`: PTLINE instead of LINE | picture | yes |
| layer-walls | line on layer WALLS | `line`: layer | picture | yes |
| layer-renamed | line on layer WALLS, renamed DOORS | `layer-walls`: layer name | picture | yes |
| layer-locked | line on layer WALLS | `layer-walls`: layer locked | picture | yes |
| layer-pen-type | line on layer WALLS | `layer-walls`: layer pen 8, line type 2 (SETLAYERDEF) | picture | yes |
| layer-magnified | line on layer WALLS | `layer-walls`: layer magnification 0.5 | picture | yes |
| layer-three | one line each on layers 0, WALLS, NOTES |  | picture | yes |
| layer-current-0 | line on layer WALLS | `layer-walls`: the current layer is 0 again | picture | yes |
| layer-hidden | line on layer WALLS, current layer 0 | `layer-current-0`: layer WALLS hidden: nothing is shown | picture | yes |
| point | point (12,34) |  | picture | yes |
| point-style-cross | point (12,34) | `point`: point style 34 (cross in a circle), size 5 | picture | yes |
| rectangle | rectangle (10,10)-(50,40) |  | picture | yes |
| circle | circle, centre (20,10), radius 15 |  | picture | yes |
| circle-r25 | circle, centre (20,10), radius 25 | `circle`: radius | picture | yes |
| circle-rim-90 | circle, centre (20,10), radius 15 | `circle`: rim point given at 90 degrees | picture | yes |
| circle-pen8-type2-width5 | circle, centre (20,10), radius 15 | `circle`: pen 8, line type 2, width 5 | picture | yes |
| circles-concentric | circles of diameter 20, 40 and 60 about (0,0) |  | picture | yes |
| circle-two-points | circle on the diameter (0,0)-(40,0) |  | picture | yes |
| arc-ccw | arc from (30,0) through (0,30) to (-30,0) |  | picture | yes |
| arc-cw | arc from (-30,0) through (0,30) to (30,0) | `arc-ccw`: drawn clockwise | picture | yes |
| arc-across-0 | arc from (0,-30) through (30,0) to (0,30), so across 0 degrees | `arc-ccw`: quarter positions | picture | yes |
| arc-by-radius | arc from (0,0) to (40,0), radius 25 |  | picture | yes |
| ellipse | ELL with 80, ratio 0.5, angle 0: ellipse about (0,0), 80 wide and 160 high |  | picture | yes |
| ellipse-30deg | the same ellipse | `ellipse`: angle 30 | picture | yes |
| ellipse-ratio-025 | the same ellipse | `ellipse`: ratio 0.25: 320 high | picture | yes |
| ellipse-part | the quarter of the ellipse from (40,0) to (0,80) | `ellipse`: only a part | picture | yes |
| spline-circular | circular spline through (0,0) (10,20) (30,-10) (50,10) |  | picture | yes |
| spline-cubic | cubic spline through the same points, 5 lines to a segment | `spline-circular`: CURVE instead of SPLINE | picture | yes |
| polyline | polyline (0,0) (30,0) (30,20) (50,20) |  | picture | yes |
| polyline-closed | the same polyline | `polyline`: closed | picture | yes |
| polyline-width10 | the same polyline | `polyline`: width 10 (1 mm) | picture | yes |
| polyline-bezier3 | the same polyline | `polyline`: spline type 1 (3 point Bezier) | picture | yes |
| polyline-bezier4 | the same polyline | `polyline`: spline type 2 (4 point Bezier) | picture | yes |
| polyline-solid | the same polyline | `polyline-closed`: solid fill 255 0 0 | picture | yes |
| polyline-hatched | the same polyline | `polyline-closed`: hatch 20, pen 8, scale 1 | picture | yes |
| polyline-bulged | polyline (0,0) (60,0) (60,40) with its corner rounded, radius 10 |  | picture | yes |
| line-arc-line | the same outline | `polyline-bulged`: as separate line, arc and line | picture | yes |
| parallel-lines | line (0,0)-(40,0) and parallel ones 5 apart |  | picture | yes |
| text | text "ABC 123" at (10,20), Arial, 10 mm high, label origin 1, pen 1 |  | picture | yes |
| text-abd | text "ABD 123" | `text`: one letter | picture | yes |
| text-height20 | text "ABC 123" at (10,20) | `text`: 20 mm high | picture | yes |
| text-45deg | text "ABC 123" at (10,20) | `text`: angle 45 | picture | yes |
| text-minus30deg | text "ABC 123" at (10,20) | `text`: angle 330 | picture | yes |
| text-pen8 | text "ABC 123" at (10,20) | `text`: pen 8 | picture | yes |
| text-bold | text "ABC 123" at (10,20) | `text`: bold | picture | yes |
| text-italic | text "ABC 123" at (10,20) | `text`: italic | picture | yes |
| text-underline | text "ABC 123" at (10,20) | `text`: underlined | picture | yes |
| text-strikeout | text "ABC 123" at (10,20) | `text`: struck out | picture | yes |
| text-width30 | text "ABC 123" at (10,20) | `text`: character width 3 mm | picture | yes |
| text-origin5 | text "ABC 123" at (10,20) | `text`: label origin 5 | picture | yes |
| text-origin9 | text "ABC 123" at (10,20) | `text`: label origin 9 | picture | yes |
| text-origin19 | text "ABC 123" at (10,20) | `text`: label origin 19 | picture | yes |
| text-times | text "ABC 123" at (10,20) | `text`: Times New Roman | picture | yes |
| text-courier | text "ABC 123" at (10,20) | `text`: Courier New | picture | yes |
| text-bubble | text "ABC 123" at (10,20) | `text`: bubble round it | picture | yes |
| text-accents | text "Été à Noël ñ ü ß °" |  | picture | yes |
| text-blank | a text of one space: the program keeps an empty object and no text |  | picture | yes |
| text-long | one text of 209 letters, word01 to word30, 3 mm high |  | picture | yes |
| text-lines-left | three lines of text, "first line", "second", "third" |  | picture | yes |
| text-lines-centred | three lines of text, "first line", "second", "third" | `text-lines-left`: justified centred | picture | yes |
| text-lines-right | three lines of text, "first line", "second", "third" | `text-lines-left`: justified right | picture | yes |
| text-lines-spacing2 | three lines of text | `text-lines-left`: line spacing 2 | picture | yes |
| dim-horizontal | line (0,0)-(50,0) and a horizontal dimension of it, text at (25,15) |  | picture | yes |
| dim-vertical | line (0,0)-(0,50) and a vertical dimension, text at (25,25) |  | picture | yes |
| dim-slope | line (0,0)-(40,30) and a slope dimension, text at (10,30) |  | picture | yes |
| dim-slope-fixed-20deg | the same, measured along 20 degrees | `dim-slope`: fixed angle | picture | yes |
| dim-running | running dimensions (0,0) (2,0) (5,0), in metres at 1:100 |  | picture | yes |
| dim-chained | chained dimensions (0,0) (2,0) (5,0), in metres at 1:100 | `dim-running`: chained | picture | yes |
| dim-angle | the angle of 45 degrees between two lines |  | picture | yes |
| dim-arc-length | the length of the arc of arc-ccw |  | picture | yes |
| dim-radius | circle of radius 30 and a radial dimension, text on the arrow |  | picture | yes |
| dim-radius-text-out | the same | `dim-radius`: text at (50,20) | picture | yes |
| dim-radius-arc | radial dimension of an arc |  | picture | yes |
| dim-ordinate | ordinate dimensions of (10,0) and (30,0) from (0,0) |  | picture | yes |
| dim-survey | survey dimension (0,0)-(40,30) |  | picture | yes |
| dim-own-text | as dim-horizontal | `dim-horizontal`: text "WIDTH" typed instead of the measure | picture | yes |
| dim-text-height50 | as dim-horizontal | `dim-horizontal`: dimension text 5 mm high | picture | yes |
| dim-decimals3 | as dim-horizontal | `dim-horizontal`: 3 decimals | picture | yes |
| dim-decimal-comma | as dim-horizontal | `dim-decimals3`: decimal comma | picture | yes |
| dim-architectural | as dim-horizontal | `dim-decimals3`: architectural style | picture | yes |
| dim-witness-pen8 | as dim-horizontal | `dim-decimals3`: witness line pen 8 | picture | yes |
| arrow | arrow from (0,0) to (30,20), default head |  | picture | yes |
| arrow-size | the same arrow | `arrow`: head 6 by 2 mm instead of 3 by 1.5 | picture | yes |
| arrow-blob | the same arrow | `arrow-size`: blob | picture | yes |
| arrow-slash | the same arrow | `arrow-size`: slash | picture | yes |
| arrow-bent | arrow (0,0) (30,20) (60,20) |  | picture | yes |
| balloon | balloon "A1" at (20,20), balloon size 1 |  | picture | yes |
| balloon-size2 | balloon "A1" at (20,20) | `balloon`: balloon size 2 instead of 1 (FITBALLN) | picture | yes |
| data-item | data item "colour=green" at (10,20), visible |  | picture | yes |
| data-item-hidden | the same data item | `data-item`: not visible | picture | yes |
| hatch-2 | rectangle (0,0)-(60,40) filled with hatch 2, pen 1, scale 1 |  | picture | yes |
| hatch-5 | the same | `hatch-2`: hatch 5 | picture | yes |
| hatch-pen8 | the same | `hatch-2`: pen 8 for outline and hatch | picture | yes |
| hatch-own-pen | the same | `hatch-2`: pen from the pattern file | picture | yes |
| hatch-scale2 | the same | `hatch-2`: scale 2 | picture | yes |
| hatch-hole | the same | `hatch-2`: a circular hole, centre (30,20), radius 10 | picture | yes |
| solid-red | rectangle (0,0)-(60,40), solid fill 255 0 0 |  | picture | yes |
| solid-blue | the same | `solid-red`: colour 0 0 255 | picture | yes |
| solid-hole | the same | `solid-red`: a circular hole, centre (30,20), radius 10 | picture | yes |
| object-two-lines | the two lines of line-two in an object PAIR | `line-two`: object name | picture | yes |
| object-grouped | the same | `object-two-lines`: grouped | picture | yes |
| object-parent | the same | `object-two-lines`: parent HOUSE | picture | yes |
| symbol | symbol BOX: square 10 by 10 and its diagonal, hook (0,0) |  | picture | yes |
| symbol-attribute | the same symbol | `symbol`: an attribute material = wood at (5,12) | picture | yes |
| symbol-placed | BOX from symbol.drg placed at (20,20) |  | picture | yes |
| symbol-placed-twice | BOX at (20,20) and (60,20) | `symbol-placed`: second one | picture | yes |
| symbol-placed-90deg | BOX at (20,20) | `symbol-placed`: turned 90 | picture | yes |
| symbol-placed-scale2 | BOX at (20,20) | `symbol-placed`: scale 2 | picture | yes |
| block | block FLAG (triangle (0,0) (20,0) (20,10)), not inserted |  | picture | yes |
| block-inserted | FLAG inserted at (40,20) | `block`: one insert | picture | yes |
| block-twice | FLAG inserted at (40,20) and (80,20) | `block-inserted`: second insert | picture | yes |
| block-30deg | FLAG at (40,20) | `block-inserted`: INSERT with 30: turned 30 clockwise | picture | yes |
| block-uneven | FLAG at (40,20) | `block-inserted`: scale 2 by 1 | picture | yes |
| block-mirrored | FLAG at (40,20) | `block-inserted`: scale -1 by 1 | picture | yes |
| block-nested | block OUTER holds an insert of FLAG and a circle; OUTER inserted at (100,50) |  | picture | yes |
| line-of-symbols | line (0,0)-(100,0) drawn with block FLAG every 10 mm |  | picture | yes |
| line-moved | line drawn as in line, then moved by (10,5): (20,25)-(70,50) | `line`: moved | picture | yes |
| line-turned | line turned 90 about (0,0) | `line`: turned | picture | yes |
| rectangle-turned | rectangle turned 30 about (0,0) | `rectangle`: turned | picture | yes |
| rectangle-scaled | rectangle scaled 2 by 3 about (0,0) | `rectangle`: scaled | picture | yes |
| line-deleted | line-two with the second line deleted | `line`: drawn and deleted a second line | picture | yes |
| front-back | red rectangle (0,0)-(60,40), then blue (30,20)-(90,60) over it |  | picture | yes |
| front-back-swapped | the same | `front-back`: red one moved to the front | picture | yes |
| line-negative | line (-10,-20)-(-60,-45) | `line`: signs | picture | yes |
| line-decimals | line (0.1,0.333333333)-(60.123456789,45.987654321) | `line`: numbers | picture | yes |
| line-large | line (1000000,2000000)-(1500000,2500000) | `line`: numbers | picture | yes |
| line-small | line (0.001,0.002)-(0.006,0.0045) | `line`: numbers | picture | yes |
| units-metres | line (10,20)-(60,45) in metres | `line`: metres, 1:1000 | picture | yes |
| units-metres-1-100 | line (10,20)-(60,45) in metres | `units-metres`: 1:100 | picture | yes |
| units-inches | line (1,2)-(6,4.5) in inches | `line`: inches, a line in inches | picture | yes |
| units-feet-inches | line (10,20)-(60,45) | `line`: feet and inches, 1:100 | picture | yes |
| units-decimal-feet | line (10,20)-(60,45) | `units-feet-inches`: decimal feet, 1:100 | picture | yes |
| units-own | line (10,20)-(60,45) | `units-feet-inches`: own unit " bar" of 300 mm, 1:100 | picture | yes |
| scale-1-10 | line (10,20)-(60,45) | `line`: scale 1:10 | picture | yes |
| scale-2-1 | line (10,20)-(60,45) | `line`: scale 2:1 | picture | yes |
| paper-a4 | line (10,20)-(60,45) | `line`: A4 | picture | yes |
| paper-a3-portrait | line (10,20)-(60,45) | `line`: portrait | picture | yes |
| paper-own-300x200 | line (10,20)-(60,45) | `line`: paper 300 by 200 mm | picture | yes |
| coordinates-surveyor | line [10,20]-[60,45]: first number to the left, second down | `units-metres`: surveyor (southern) coordinates | picture | yes |
| coordinates-surveyor-north | line [10,20]-[60,45] | `coordinates-surveyor`: northern hemisphere | picture | yes |
| coordinates-northing-first | line [10,20]-[60,45] | `coordinates-surveyor`: northing first | picture | yes |
| angle-format-dms | line (10,20)-(60,45) | `line`: angles in degrees, minutes, seconds, clockwise from 12 o'clock | picture | yes |
| grid | line (10,20)-(60,45) | `line`: grid 10 by 5, pen 8, shown | picture | yes |
| isometric | line (10,20)-(60,45) | `line`: isometric drawing mode | picture | yes |
| description | line (10,20)-(60,45) | `line`: description "Garden gate" "Draughtsperson" "Workshop" | picture | yes |
| geometry-cross | construction cross at (20,10) |  | picture | yes |
| geometry-line-30deg | construction line through (20,10) at 30 degrees | `geometry-cross`: kind | picture | yes |
| geometry-line-two-points | construction line through (0,0) and (40,30) |  | picture | yes |
| geometry-circle | construction circle, centre (20,10), radius 15 |  | picture | yes |
| geometry-circle-r25 | construction circle, radius 25 | `geometry-circle`: radius | picture | yes |
| bitmap | our picture tiles.bmp (32 by 24 dots, 1 mm a dot), top left corner (10,60) |  | picture | yes |
| bitmap-placeholder | the same | `bitmap`: shown as a frame only | picture | yes |
| everything | line, rectangle, circle, arc, ellipse, dashed polyline, point, text, dimension, arrow, solid and hatched rectangle on layers 0, SHAPES and NOTES |  | picture | yes |
| lines-300 | 300 lines in 20 columns of 15: (x,y)-(x+10,y+5), x from -120 by 12, y from -60 by 8 |  | picture | yes |

## Not here

- Line spacing of running dimensions (DIMPARM ignores the number in a macro), balloon with an arrow, freehand sketch and grouping by mouse: the macro commands made nothing or the plain thing.
- Plots and prints: the program needs a Windows printer for them.
- Import of HPGL, text and ArcView shapes; ArcView export (needs polygons with data).
- Turning-path runs and the ToolKit's walls, stairs, bolts and so on. They draw ordinary lines, arcs and texts.
- The program has no 3D and no materials or lights.
