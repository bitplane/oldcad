# OCAD 6 test maps

We drew all of these for this purpose, in OCAD 6.10. There are no names in them. The symbols are ours too, made in maps that began with OCAD's empty symbol set. None of the maker's symbols are inside.

`fine/` has a second set with smaller drawings, many of them in pairs that differ in one thing; see its README.

| File | What it is |
|---|---|
| `NAME.ocd` | the map, as OCAD saved it |
| `NAME.eps` | the same, printed by OCAD to an EPS file. **The exact shapes that it draws** |
| `NAME-mm.dxf` | DXF that OCAD exported, in mm on paper. Only for some maps |
| `NAME-gis.dxf` | DXF in real-world coordinates, for the two maps with a scale and an offset |
| `screen/NAME.png` | what the program showed after opening the map again, at 4X |

We opened every map again in OCAD to check it, and took the pictures and the EPS files then.

In the EPS files, a unit is 0.01 mm and the page is the paper from -50,-50 to 50,50 mm. They begin with OCAD's own small PostScript procedures. Texts are outlines of Arial, and no font is inside. `scale`, `scale-turned`, `states`, `grid-lines` and `by-symbol` were printed at 1:5000 and the others at 1:10000, so all are at their true size.

In the pictures, 12.5 pixels are 1 mm. The dotted grid is OCAD's and stands 10 mm apart. `scale-changed` has 5 mm. It isn't in the map.

The DXFs leave out a lot: holes, frames, boxed text, the words along a line, and all but the first line of a text.

## Colours

The order in the table is the order of drawing, from the last row to the first. The first is on top. Parts of cyan, magenta, yellow and black in percent.

| Row | Name | CMYK |
|---|---|---|
| 0 | Black | 0 0 0 100 |
| 1 | Road fill | 0 0 60 0 |
| 2 | Road edge | 0 0 0 100 |
| 3 | Red | 0 100 100 0 |
| 4 | Brown | 0 55 100 20 |
| 5 | Blue | 100 30 0 0 |
| 6 | Green | 60 0 80 0 |
| 7 | Light green | 25 0 35 0 |
| 8 | Grey | 0 0 0 30 |
| 9 | Light blue | 30 0 0 0 |

In `crossing-moved` rows 1 and 2 have changed places. In `order-moved`, and in `camp-site`, rows 7 and 8 have. The numbers stay with the colours.

## Symbols

All maps but the two of the farm have the same set, `symbols.ocd`. Sizes in mm.

| Symbol | What it is |
|---|---|
| 101 Dot and ring | red dot 1 across, black ring 2 across and 0.1 wide |
| 102 Tree | green triangle -1,-0.5 1,-0.5 0,1.5 and brown trunk 0.2 wide from 0,-1.5 to 0,-0.5 |
| 103 Arrow | blue, from -1.5,0 to 1.5,0, 0.2 wide |
| 201 Plain line | black 0.3 |
| 202 Round ends | blue 0.8 |
| 203 Dashed | black 0.25, dashes 2, gaps 0.7 |
| 204 Dotted | black dots 0.5 across, every 1.5 |
| 205 Road | fill 1.5, black edges 0.2 |
| 206 Road with left side dashed | the same, left edge with dashes 2 and gaps 0.8 |
| 207 Road with both sides dashed | no fill, 1 apart, left red 0.1, right blue 0.3, dashes 1.5, gaps 0.5 |
| 208 Fence | black 0.15 with a stroke of 1 to the left every 2 |
| 209 All five symbols | blue 0.2 with main, second, corner, start and end symbol |
| 210 Gaps C D E | brown 0.4, dashes 5, gaps 1.5, a second gap of 0.5 in the middle of each dash, and one of 0.3 in the middle of the first and last dash |
| 211, 212 Dots that shrink | red dots 1 across every 2.5, down to 40 percent, one way and both ways |
| 213 Pointed ends | red 1, points of 3 at both ends |
| 214 Road with middle line | fill 2, edges 0.25, and a black line 0.15 in the middle, dashes 2 and gaps 1, 1 away from the ends |
| 215 Two symbols in each gap | black 0.25, dashes 4, gaps 2 with two dots 0.8 apart |
| 301 Light green, 302 Grey | plain |
| 303 Hatched | blue lines 0.15 with 0.85 between them, 45 degrees |
| 304 Crossed on light blue | brown lines 0.1 with 1.4 between them, at 30 and 120 degrees |
| 305 Dots in rows | green dots 0.6, 2 by 2 |
| 306 Tufts in shifted rows | on light green, 3 by 2, turned 20 degrees |
| 401 Plain text | Arial 12 |
| 402 Bold italic in the middle | red, 16, centred, wider spacing |
| 403 Paragraphs | 8, justified, indents 3 and 1 |
| 404 Tabs and a line below | 10, tabs at 10 and 25, red line |
| 405 With a second font | 14, with bold yellow behind |
| 406 Text on a line, 407 Text over all of a line | blue, 10, 407 bold and spread |
| 501 Frame | black 0.3, corner radius 2 |
| 502 Grid with numbers | red 0.2, cells 10 by 8, 2 cells without numbers get an R |

## Maps

Places are x,y in mm on paper, with y going up.

| Map | What is in it |
|---|---|
| symbols | No objects, only the set |
| points | Dot and ring at -30,20 -20,20 0,0 30,-24. Tree at -30,10 -20,10 and at 10,-20 turned by -36.9 degrees. Arrow at -30,0 and 10,0, and turned: -20,0 by -90, 20,0 by 45, 20,-10 by 90 |
| lines | One line of each line symbol. 201, 203, 205 ... 215 from x -30 to -4, and 202, 204 ... 214 from x 2 to 28. Two on each level: y 22, 16, 10, 4, -2, -8, -14. 215 is alone at y -20 |
| corners | One zigzag of each, with corner points: 12 wide and 4 high for every two pieces, at x -32, -10 and 12. First point, then +6,+4, +12,0, +18,+4 from it. Levels y 18, 10, 2, -6, -14. In order: 203 to 215, 201, 202 |
| crossing | Three roads: -20,0 to 20,0. 0,-16 to 0,16. -20,-16 by the corner -4,-8 to -4,20. At the crossings the roads join |
| crossing-moved | The same with the edge colour above the fill colour. Now the edges run across |
| roads | Four crossings of different roads. 205 -28,10 to -4,10 with 214 -16,20 to -16,0. 214 4,10 to 28,10 with 205 16,20 to 16,0. 214 -28,-10 to -4,-10 with 214 -16,-2 to -16,-20. 207 4,-10 to 28,-10 with 205 16,-2 to 16,-20 |
| areas | Six squares of 14: 301, 302 and 303 with the lower left corner at -30,6 -10,6 10,6. Below, 304, 305 and 306 at -30,-14 -10,-14 10,-14 |
| order | Squares of 12, in this order: 301 at -20,0. 302 at -14,-6. 302 at 6,-6. 301 at 12,0. Light green is on top on both sides, whatever the order in the file. Then 202 from -24,16 to 24,16, 213 from 0,20 to 0,-20, and 101 at 0,16 |
| order-moved | The same with grey above light green in the table. Grey is on top on both sides |
| holes | 301, -30,4 to -14,20 with the hole -26,8 to -18,16. 303, -8,4 to 8,20 with a round hole, centre -2,12, radius 2, and a second hole in the corner. 306, 14,4 to 30,20 with a hole with a curved top. 302, -30,-20 to -14,-4 with a second 302 on it, -26,-16 to -18,-8: no hole. 304, a circle, centre 0,-12, radius 6, with a round hole |
| curves | Curves with 201 and 205, an ellipse, centre -24,6, radii 6 and 2.96, two circles of radius 4 round -8,6 and 6,6, one from its middle and one from its edge. A turned rectangle. A dashed curve with a corner. An area with a curved border. Three freehand zigzags, 22 to 30, with smoothing 0, 1 and 2 |
| to-curve | The same. The first zigzag was made into a curve, and the second smoothed |
| cutting | Lines after the scissors. 205 at y 16: the left one without its left edge from -20 to -12, the right one without its right edge from 12 to 20. At y 8, a piece cut out of a 205 and a 201. At y 0, a 203 cut in two at -16. A 205 over a corner at 16,4 without its left edge from 10.13 to 21.87 |
| edits | One object for each way of changing. A line and its duplicate. Two lines joined. A fence, and one turned round. An area with a border made from it. A line that was given the symbol 205. An area with its hatching turned by 45 degrees, beside the plain one. A line that was turned. A corner made into a normal point, and a point moved. An area that was moved. A line cut in two at -8.96,-12. Some deleted objects are still in the file |
| texts | "Plain text" 401 at -30,18. "Middle" 402 at 0,14. "Second font" 405 at 14,18. Boxes: "One paragraph in a box." and "The second one." 403, -30,-4.94 to -4,8. "Two lines / in a box" 401, 2,-2.31 to 28,8. On a point: "Two lines / and no box" 401 at -30,-14. "One, ten, end / Two, 20" 404 with tabs, at -2,-14 |
| linetexts | "On a line" 406 and "All of it" 407 on straight lines, y 14. "Round a bend" 406 and "Bend" 407 on curves. "Corner" 406 on a line with a corner |
| frames | 501: -30,4 to -10,18. -30,-20 to -10,-6. One 30 by 10 from -6,-20, turned by 3.9 degrees. 502: -6,-6 to 24,18, numbered from the top |
| frames-bottom | The same with the cells numbered from the bottom |
| scale | Scale 1:5000, no offset. 101 at 0,0 20,0 and 0,20. 103 at -20,-10 by -90 degrees. 205 from -30,-16 to 10,-16. 301 from -30,4 to -14,20. "North" at 6,6 |
| scale-turned | The same with the real-world offset 1000, 2000 and the angle 30 degrees. OCAD shows 1087, 1950 for 20,0 and 1050, 2087 for 0,20 |
| scale-changed | `scale` after changing the scale from 5000 to 10000 in OCAD. All coordinates and the symbols are half the size |
| states | `scale` with symbol 205 protected and 301 hidden, and a text about the map. The hidden area isn't in the EPS |
| inks | `scale` with two printing inks, "Black in" and "Red ink". OCAD cut the first name itself. `inks-black.eps` is what it prints for the first ink |
| partial | The part of `crossing` from -10,-10 to 10,10, saved with OCAD's partial export. The lines are cut at the edge |
| by-symbol | Only the objects of symbol 205 from `scale` |
| grid-lines | `scale` with grid lines every 10 mm. OCAD made them as ten normal lines of symbol 201 |
| imported-map | `partial` read into the empty set |
| imported-dxf | `own.dxf` read into the empty set. The objects have no symbol, and their number is -1. The name of the layer is in each object |
| template | The lines of `cutting`, with a picture of `crossing` lying underneath as the template. The map has only the path of the picture, `c:\work\crossing.bmp`. The picture isn't here |
| camp-site | The practice piece: two roads, a pond, a field with a fence and three pitches, trees, two taps, a hut, a path drawn by hand, texts and a frame. 22 objects |
| farm-water | The map from our film: the water pipes of a farm. See below |
| farm-water-hidden | The same objects, with the water's colour at the bottom of the table |
| own.dxf | A DXF that we wrote by hand, with a LINE, ARC, CIRCLE, three POLYLINEs, TEXT, POINT, INSERT, SOLID, LWPOLYLINE and ELLIPSE. OCAD took the lines, polylines, text, point and insert, and left out the rest without a message |

## The farm

`farm-water` is 88 by 46 mm at 1:1000, so a millimetre on paper is a metre on the ground. OCAD saved it at the end of the film, from the drawing made there. For `farm-water-hidden` we moved "Water" down six places in the table and saved again. **The two have the same objects, and only the order of the colours differs.** In the first, every pipe lies on top of the roads, the yard and the grass. In the second they cover it. That makes the pair a good test of a reader's drawing order, and the two EPS files show the right answer.

The EPS files are printed at 1:1000, so they're at their true size too. Colours in an EPS are the CMYK values, so they look duller than on OCAD's screen.

There's one DXF. In real-world coordinates OCAD writes the same file, byte for byte, because the scale is 1:1000 and there's no offset. `scale-turned-gis.dxf` is the one that differs. The DXF leaves out the frame, and the words "Water main". Their line is there.

The colours, from the top row to the bottom one. In `farm-water-hidden`, Water is the last.

| Number | Name | CMYK |
|---|---|---|
| 0 | Black | 0 0 0 100 |
| 1 | Red | 0 100 100 0 |
| 2 | Green | 60 0 80 10 |
| 3 | Brown | 20 60 90 30 |
| 10 | Water | 100 40 0 0 |
| 4 | Road | 0 8 38 0 |
| 5 | Road edge | 0 20 40 65 |
| 6 | Yard | 5 5 10 16 |
| 7 | Pond | 32 0 5 0 |
| 8 | Tufts | 60 0 80 15 |
| 9 | Grass | 18 0 38 0 |

The symbols, with sizes in mm:

| Symbol | What it is |
|---|---|
| 101 Valve | two red triangles that meet at 0,0. The other corners are at -0.8,1.3 0.8,1.3 and at -0.8,-1.3 0.8,-1.3 |
| 102 Faucet | black ring 0.25 wide and 1.8 across, black dot 0.7 |
| 103 Tree | green dot 3.2, brown dot 0.6 |
| 104 North arrow | black. A filled half 0,2.4 -1.2,-2.2 0,-1.2 and a line 0.15 wide 0,2.4 1.2,-2.2 0,-1.2 |
| 201 Lane | width 3.5, fill Road, edges Road edge 0.25 |
| 202 Track | width 2.4, the same colours, edges 0.2 |
| 203 Pipe | Water 0.6, dashes 2, gaps 0.6 |
| 204 Fence | brown 0.2, with a stroke of 0.8 to the left |
| 205 Path | brown 0.3, dashes 1, gaps 0.6 |
| 206 Outline | brown 0.35 |
| 207 Scale bar | black 0.3, with a stroke of 1.2 across each end |
| 301 Building | brown lines 0.15 at 45 degrees with 0.75 between them, no fill |
| 302 Yard, 304 Pond | plain |
| 303 Pasture | Grass, with tufts of two lines of 0.12 in shifted rows, 3.4 by 2.6 |
| 401 Words | black Arial 7 |
| 402 Title | black Arial 8 bold |
| 403 Valve number | red Arial 8 bold |
| 406 Words on a line | Water, Arial 7 |
| 501 Frame | black 0.4, corner radius 1.5 |

Where things are, in the order of the file. Rectangles are given by two corners.

| Symbol | Places |
|---|---|
| 202 | A curve through -36.84,-0.04, -23.96,-1.48 and -16.76,-1 |
| 302 | -17,-9 to 10.04,7 |
| 301, each followed by its 206 | House -13.96,9 to -1.96,15.96. Barn 11,-8.04 to 20.04,7.96. Sheds -13.96,-16.04 to -5.96,-11 and 1.08,-16.04 to 9.08,-11 |
| 304 | The pond, a closed curve through 3,15.96, 10.04,21.48, 17.08,16.52 and 9.08,11.48 |
| 303 | -33.72,-23 23,-23 23,-17.48 -35.24,-17.48. It reaches under the lane |
| 204 | -33.24,-17.48 23,-17.48 23,-23 |
| 304, 206 | The trough, -4.68,-21.64 to -0.84,-20.36. It lies on the pasture |
| 201 | A curve through -33.72,-23, -37,1 and -34.92,22.36. The scissors took away its right edge for 4 mm, from -33.98,-21.98 to -34.94,-18, for the gateway |
| 205 | A freehand line from 0.04,7 round the house to the lane |
| 103 | Twelve: -25,19.96 -19.96,13 -26.44,9 -19.96,7.96 20.52,20.52 20.52,13 23.56,5 23.8,-5.96 -21,-13 -27.96,-9 13.56,-13 18.04,-13.48 |
| 203 | The main, the same curve as the lane. The track's curve, and on to 11,-1. -9,-1 to -9,9.32. -2.44,-1 to -2.44,-20.6. -2.44,-13.48 to -6.12,-13.48 |
| 101 | -30.92,-1.08 turned by -95.7 degrees, 4.04,-1 turned by -90, and upright at -9,3 -2.44,-5 -2.44,-16.04 |
| 102 | 11.24,-1 -9,9.4 -6.36,-13.48 -2.44,-20.84 |
| 403 | "1" to "5" beside the valves |
| 406 | "Water main" on a curve from -40.36,2.04 to -38.68,21.48 |
| 401, 402 | The names, and the title "Water pipes" at 26.52,19 |
| 203, 101, 102 | The samples in the key: 27,6.04 to 32.04,6.04, 29.56,2.52 and 29.56,-1 |
| 403, 401 | The key: numbers at x 26.92 and words at 29.32, y -6.2 to -20.6, 3.6 apart |
| 104 | 40.04,12.52 |
| 207 | 26.84,11.96 to 36.84,11.96 |
| 501 | -43.96,-23.24 to 44.44,23.16 |

One deleted object, the lane before the scissors, is still in the file.
