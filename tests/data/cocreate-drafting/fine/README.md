# Finer test drawings, CoCreate OneSpace Drafting (ME10) 11.00

104 drawings of our own, made 31 December 2026 and 1 January 2027 in the program by CoCreate Software GmbH & Co. KG (ME10 began at Hewlett-Packard), evaluation mode. Millimetres, scale 1:1, one part (`Top`), white solid elements on layer 1 unless said. All positions were typed. They add to the drawings one folder up and go one step at a time: most are a pair of one base drawing.

## Files of each drawing

| file | how it was stored |
|---|---|
| `NAME.mi` | `STORE MI ALL`: plain text MI 2.80 |
| `NAMEZ.mi` | `STORE ALL`: the same, gzip-compressed (the reader gives the same elements for all; the preview picture can differ) |
| `NAME.dxf`, `NAME.dwg` | `STORE DXF ALL`, `STORE DWG ALL` (R14) |
| `NAME.igs` | `STORE IGES ALL` |
| `NAME.plt` | `PLOT ALL NORM_VIDEO` to a file (HPGL/2) |

`quad.bmp` is our own 40 x 20 bitmap that `pixmap` places. `line`, `circle`, `text`, `hatch`, `everything` also have `NAME-mi250.mi`, `-mi260.mi`, `-mi270.mi` (`STORE_250/260/270`). `line` and `everything` have `.dwf` and `.wrl` (the program cannot load those), `everything` a `.bmp` of the screen.

## Opening again

Every `.mi`, `.dxf`, `.dwg` and `.igs` was loaded into an emptied drawing after ME10 had been restarted (one restart, then one file after another). On 1 January every `.mi`, every `Z.mi` and every older-version file was opened again, with the title bar checked for the right name: all open, and the first 96 drawings gave the same picture as before. `pictures/NAME.png` is the `.mi` reloaded, fitted to the window, so drawings that differ only in size or place can look the same. `pictures/NAME_dxf.png`, `_dwg.png`, `_igs.png` are there only where that reload looks different (`_dwg` only when there is no `_dxf`). For the exports, what arrived was also stored as MI and compared with the original by element kind, colour, line type, text and point extents; the last column lists what differs. An empty cell means that comparison and the pictures showed nothing.

ME10 draws the elements of a part that is not the one being edited in magenta: the `part-` pictures are white elements. The three `face-` pictures were taken with `HL_REDRAW_MODE ON` (the program's hidden-line view); in the usual view only the outlines show, and the exports and plots carry only the outlines.

Some pictures are the same on purpose, because the difference does not show on screen: `line`, `line-deleted`, `line-info`, `line-url`, `line-layer2`, `line-layer-named`; `line-big` and `line-tiny`; `drawing-scale2` and `origin-moved`; `rectangle` and `polyline-closed`; `polygon-open` and `polyline-open`; `part`, `part-renamed`, `part-scaled`, `part-symbol`; `part-twice` and `part-shared-twice`; `text-adjust5` and `text-adjust9`.

## Reading them

`python3 -I ../../notes/tools/mi_elements.py FILE.mi` lists the elements, faces and bitmaps. `python3 -B -I ../../notes/tools/check_fine.py` compares what it reads in every `.mi` with the numbers that were typed (1 January 2027: 104 drawings, 223 files, no differences). Not decoded, only listed as raw fields: most of a dimension record (value, shown number and text place are read), the dimension settings (`DT*`, `DAF`, `DDA`, `DLA`), frames (`BAL`), and the preview's and bitmap's nine numbers between size and colour table.

## What is not here

3D, buildings, sewing and surveying objects: ME10 is a 2D mechanical drafting program. Freehand lines and groups: no such objects. An empty text: `TEXT ""` is not accepted, the command goes on asking for a text. Symbol libraries (surface, weld, tolerance) need a licence. OLE objects, part URLs and parametric constraints were not tried. Sheet frames, construction lines, ellipses, parabola, hyperbola, fillets, chamfers, most dimension kinds, nested parts, info texts on parts and a plate with everything are one folder up. A layer can't be locked or renamed as such: it is an info text.

## The drawings

| name | contents | pair of | notes on reloading |
|---|---|---|---|
| line | line (0,0)-(60,40), white, solid, layer 1 |  |  |
| line-neg | line (-60,-40)-(-10,-5) | line |  |
| line-big | line (0,0)-(1000000,500000) | line |  |
| line-tiny | line (0,0)-(0.001,0.0005) | line |  |
| line-fraction | line (1.234567890123,2.5)-(33.333333333333,7.000000001) | line |  |
| line-red | the line in red | line |  |
| line-dashed | the line dashed | line |  |
| line-rgb | three lines y=10,20,30 (x 0..60) in RGB_COLOR (1,0.5,0), (0.2,0.4,0.6), (0,0.5,0) | line | DXF/DWG come back with near colours (0,128,0 as 0,127,0; 0,0,64 as 0,0,76); IGES within 1 |
| line-rgb2 | four lines y=10..40 in RGB_COLOR (0.25,0,0), (0,0.25,0), (0,0,0.25), (1,0,0.5) | line-rgb | DXF/DWG come back with near colours (0,128,0 as 0,127,0; 0,0,64 as 0,0,76); IGES within 1 |
| line-width | the line with LINESIZE 0.7 | line | IGES loses the line width |
| line-pensize | the line with PENSIZE 0.5 | line | DXF/DWG turn the pen size into a line width of 0.5 |
| line-layer2 | the line on layer 2 | line |  |
| line-layer-named | the line on layer "walls" (info LAYER: walls) | line |  |
| line-layer-hidden | layer 1 line (0,0)-(60,40) and layer 2 line (0,40)-(60,0); layer 2 switched off with SHOW INFOS before storing | line | the hidden layer shows again: the state is not saved |
| line-info | the line carrying the info text "material steel" | line |  |
| line-url | the line carrying the element URL http://example.org/line (ADD_ELEM_URL) | line | DXF, DWG and IGES lose the URL |
| line-moved | the line, then MODIFY MOVE by (20,10) | line |  |
| line-rotated | the line turned 90 degrees about (0,0) | line |  |
| line-mirrored | the line mirrored in x=60 | line |  |
| line-copied | the line and two copies 10 and 20 to the right (MODIFY COPY 2) | line |  |
| line-deleted | the line, a second line (0,40)-(60,0) drawn and then deleted | line |  |
| order-red-green | red line (0,0)-(60,40) drawn first, then green (0,40)-(60,0) |  |  |
| order-green-red | the same two lines, green drawn first | order-red-green |  |
| empty | nothing drawn |  | the IGES file will not load ("Some problems in translation") |
| point | one point at (30,20) |  | the point comes back with line type dotted (DXF/DWG) or dashed (IGES) |
| rectangle | LINE RECTANGLE 0,0 60,40: four lines |  |  |
| polygon-open | LINE POLYGON (0,0) (20,30) (40,0) (60,30): three separate lines |  |  |
| polyline-open | the same joined into one polyline with POLYELEM | polygon-open | DXF/DWG come back with extra lines beside the originals |
| polyline-closed | rectangle (0,0)-(60,40) joined into one closed polyline | rectangle | DXF/DWG come back with extra lines beside the originals |
| polyline-arc | line (0,0)-(40,0), fillet radius 10 and line to (40,40), joined into one polyline | polyline-open | the fillet comes back as an arc; DXF/DWG add lines |
| circle | circle centre (30,20) radius 15 |  |  |
| circle-concentric | circles radius 15 and 8 about (30,20) | circle |  |
| circle-affine | the circle scaled 2 in x only (MODIFY AFFINE): an ellipse about (60,20), radii 30 and 15, stored as a control spline | circle | DXF/DWG come back with slightly other control points (extents differ by up to 0.08 mm) |
| arc-across-zero | arc centre (30,20) radius 15 from 270 to 90 degrees (through 0) |  |  |
| arc-across-180 | arc centre (30,20) radius 15 from 90 to 270 degrees: the other half | arc-across-zero |  |
| arc-three-points | ARC THREE_PTS ends (15,20) and (45,20) through (30,35) |  |  |
| spline-closed | BSPLINE CLOSED through (0,0) (20,30) (40,0) |  | DXF/DWG come back with other control points: the shape changes |
| spline-control | control spline, control points (0,0) (20,30) (40,0) (60,30) |  | DXF/DWG come back drawn as a straight line (control points moved onto it), though the DXF holds the right ones |
| spline-order3 | BSPLINE ORDER 3 through (0,0) (20,30) (40,0) (60,30) |  | DXF/DWG come back with other control points: the shape changes |
| text | text "Plain text 123" at (10,10), height 3.5, font hp_i3098_v, adjust 1 |  |  |
| text-size7 | height 7 | text |  |
| text-angle30 | angle 30 degrees | text |  |
| text-slant15 | slant 15 degrees | text | DXF/DWG lose the slant |
| text-ratio05 | width/height ratio 0.5 | text |  |
| text-adjust5 | origin at adjust point 5 (centre) | text | exports come back with another anchor point, same place |
| text-adjust9 | origin at adjust point 9 (upper right) | text | exports come back with another anchor point, same place |
| text-font-block | font hp_block_v | text |  |
| text-filled | font hp_block_v with TEXT_FILL ON | text-font-block | IGES loses the fill |
| text-frame-box | TEXT_FRAME BOX | text | the frame comes back as lines and arcs |
| text-frame-balloon | TEXT_FRAME BALLOON | text | the frame comes back as lines and arcs |
| text-frame-flag | TEXT_FRAME FLAG | text | the frame comes back as lines and arcs |
| text-red | the text in red | text |  |
| text-two-lines | two lines "First line" / "Second line", one text at (10,20) | text | DXF/DWG lose the line spacing; IGES gives two texts |
| text-linespace4 | the two lines with TEXT_LINESPACE 4 | text-two-lines | DXF/DWG lose the line spacing; IGES gives two texts |
| text-accents | text with A O U umlaut, a o u umlaut, sharp s, e acute, n tilde, o slash, micro, degree, typed in HP Roman-8 (the character set of ME10) | text | DXF holds the letters as Latin-1 (µ written as ø) but ME10 loads them back as other letters; IGES loses them |
| text-high-bytes | the same characters written as Latin-1 bytes: ME10 reads them as HP Roman-8, so they show as other letters | text | DXF/DWG and IGES come back as other letters |
| text-symbols | text "d" + degree, diameter, plus-minus signs from the hp_symbols font (SO..SI, characters 0 1 2) | text | exports come back with other bytes for the symbols; IGES loses them |
| text-long | one line of 240 characters | text |  |
| text-punct | text with quote, apostrophe, braces, backslash and # | text | DXF/DWG lose the braces |
| leader | circle radius 8 at (0,0), leader (8,0)-(25,15)-(45,15), arrow at (45,15) |  | DXF/DWG come back as lines and a filled hatch, not a leader |
| leader-dot | leader with LEADER_ARROW DOT_TYPE | leader | DXF/DWG come back as lines and a filled hatch, not a leader |
| leader-arrow7 | leader with arrow size 7 | leader | DXF/DWG come back as lines and a filled hatch, not a leader |
| dim-linear | rectangle 60x40; horizontal dimension 60, text at (30,-12) |  | DXF/DWG come back with two extra points; still dimensions |
| dim-tolerance-two | upper +0.2 and lower -0.1 tolerance | dim-linear | DXF/DWG come back with two extra points; still dimensions |
| dim-postfix | postfix " mm" | dim-linear | DXF/DWG come back with two extra points; still dimensions |
| dim-superfix | superfix "OVERALL" | dim-linear | DXF/DWG come back with two extra points; still dimensions |
| dim-arrow-dot | dot terminators | dim-linear | DXF/DWG come back with two extra points; still dimensions |
| dim-text7 | number 7 mm high | dim-linear | DXF/DWG come back with two extra points; still dimensions |
| dim-colour-red | the same dimension drawn with DIM_LINE RED | dim-linear | DXF/DWG come back with two extra points; still dimensions |
| dim-aligned | line (0,0)-(40,30) with a parallel dimension reading 50 |  | DXF/DWG come back with two extra points; still dimensions |
| dim-inch | rectangle 60x40 dimensioned with CURRENT_DIM_UNITS MAIN_DIM INCHES (reads 2.36) | dim-linear | DXF/DWG come back with two extra points; still dimensions |
| hatch | rectangle 60x40, hatch 45 degrees spacing 5 |  |  |
| hatch-angle30 | hatch angle 30 | hatch |  |
| hatch-dist2 | hatch spacing 2 | hatch |  |
| hatch-ref | hatch lines through (3,1) (HATCH_REF_PT) | hatch |  |
| hatch-red | hatch in red | hatch |  |
| hatch-dashed | hatch with dashed lines | hatch |  |
| hatch-hole | rectangle with a circle radius 10 at (30,20); hatch leaves the hole | hatch |  |
| hatch-two-holes | rectangle with circles radius 8 at (15,20) and (45,20) | hatch-hole | DXF/DWG load with "Some problems in translation", everything there |
| hatch-pattern | user pattern: white solid at 0 degrees to the hatch, plus red dashed at 90 with offset 0.5 | hatch | DXF/DWG lose the colour and line type of the second line family; IGES adds loose lines |
| hatch-manual | manual hatch of the triangle (0,0) (60,0) (30,40), no outline geometry |  | IGES adds three lines |
| face-plain | rectangle 60x40 with a covering face (HL_GENERATE_FACE), no colour chosen (drawn in 47,47,100) | rectangle | DXF, DWG, IGES and plot lose the face |
| face-red | the face coloured red (HL_SET_FACE_COLOR) | face-plain | DXF, DWG, IGES and plot lose the face |
| face-blue-hole | rectangle with a circle radius 10 at (30,20), face of the part outside the circle coloured blue | face-red | DXF, DWG, IGES and plot lose the face |
| pixmap | the line, and quad.bmp (40 x 20 pixels: red, green above blue, white) placed with its lower left at (10,10); 6.77 x 3.39 mm (150 dpi). The bitmap is stored inside the MI file | line | DXF, DWG, IGES and plot lose the bitmap |
| part | part "p": triangle (0,0) (20,0) (20,10) and circle r2 at (14,4) |  |  |
| part-moved | the part moved by (30,20) with MODIFY PARTS | part | DXF/DWG put the part origin elsewhere |
| part-moved-twice | the part moved by (30,20), then by (5,7): the part record holds (35,27) | part-moved | DXF/DWG put the part origin elsewhere |
| part-turned | the part turned 30 degrees about (0,0) | part |  |
| part-mirrored | the part mirrored in x=30 | part | DXF/DWG put the part origin elsewhere |
| part-scaled | the part scaled 2 about (0,0) with MODIFY PARTS | part |  |
| part-affine | the part scaled 2 in x only (MODIFY PARTS AFFINE): triangle (0,0) (40,0) (40,10), the circle now an ellipse about (28,4), radii 4 and 2 | part-scaled |  |
| part-twice | the part and a copy (MODIFY PARTS COPY) 40 to the right, unshared | part |  |
| part-shared-twice | the same after SHARE_PART: two placements of one part | part-twice |  |
| part-shared-turned | two shared placements, both turned 30 degrees about (0,0), the second then 40 to the right | part-shared-twice |  |
| part-renamed | the part renamed to "bracket" | part |  |
| part-hidden | the part hidden with HIDE_PART before storing; line (0,30)-(20,30) in Top | part | the hidden part shows again: the state is not saved |
| part-symbol | the part made a symbol part, drawing scale 2 | part |  |
| part-deleted | the part deleted with DELETE, a line (0,30)-(20,30) left | part |  |
| units-inch | after UNITS INCHES: line (0,0)-(2,1) inch | line | exports come back in millimetres (50.8 x 25.4) |
| origin-moved | CS_REF_PT 100,50 then line (0,0)-(60,40) typed: stored at (100,50)-(160,90) | line |  |
| drawing-scale2 | the line with DRAWING_SCALE 2 | line |  |
| everything | rectangle, circle, arc, hatch, point, red spline, green dashed line, text, two dimensions, part "pin" |  | DXF/DWG: the red spline comes back straight, the radius dimension magenta |
| many | 200 circles r3 at (20i+5,10j+4) and 200 lines (20i+10,10j)-(20i+18,10j+8), i 0..9, j 0..19 |  |  |
