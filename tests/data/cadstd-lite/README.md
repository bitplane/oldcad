# CadStd Lite test drawings

We drew all of these for these tests, by mouse and keyboard, in CadStd Lite 3.6.4 (2005) and 3.7.9 (2023), two versions of a small 2D drawing program for Windows. We ran them in Wine. There are no names of people, serial numbers or paths in them.

3.6.4 writes file version 5 and 3.7.9 writes version 6. Version 6 is what everything here is, except `bicycle`, `wheel` and `15-version-5`.

- `*.cad`: the drawings, as the program saved them.
- `*.dxf`: the same drawings from the program's own export, DXF release 12 (AC1009), with its Simplify choice off, so words are TEXT.
- `bicycle-6-simple.dxf`: the same export with Simplify on. Words and dashes are short lines.
- `bicycle-6.dae`: the DAE (Collada) export. See below.
- `screen/NAME.png`: what the program shows for each `.cad`, opened again, with the whole sheet in view and the grid dots off. Only the drawing area. Pixels are square. The dashed line is the edge of the sheet, and the two arrows are at 0,0. 3.6.4 made the pictures of the version 5 files, and 3.7.9 the rest.
- `printed/`: two HPGL files from the program's export, `bicycle-6.hpg` and `12-one-of-each.hpg`, as references for shapes. The program always simplifies HPGL.

We opened every `.cad` file again in the version that saved it and saved it once more. Each new copy was the same, byte for byte. We also opened every `.dxf` again in the version that wrote it.

`bicycle-6-simple.dxf`, `bicycle-6.dae` and the two HPGL files hold the strokes of the program's own letters, but only of the few words in those drawings. The other files don't.

## The bicycle

**`bicycle.cad`**: an old bicycle from the side, 79 objects, drawn at hand speed in one go in 3.6.4. Sheet A (11 x 8.5 inches) sideways, scale 1:8, so 88 x 68 real inches, with the corner at -44,-34 and 0,0 in the middle. Inches, grid 1 inch, no decimals in dimensions. The coordinates are real inches, X to the right and Y up. "Width" is line type 11, user defined width, in real inches.

- Rear wheel, layer 4 (grey): circle, centre -21,-8, radius 12.5, width 1. Layer 0 (white), type 1: circles with the same centre and radius 12 and 1. Layer 0, type 2: 24 spokes from radius 1 to radius 12, every 15 degrees, the first at 95 degrees
- Front wheel: the same round 21,-8, with the first spoke at 90 degrees
- Frame, layer 7 (red), width 1: the seat post from the bottom bracket at -3,-10, up to -12,17 (it first ended lower, and was stretched along with the saddle). The top tube from -10,11 to 11,11, the head tube from 10,14 to 13,5, and the down tube from 13,6 back to -3,-10
- Layer 7, width 0.7: lines from the rear hub -21,-8 to -10,11 and to -3,-10. The fork is a B-spline with control points 13,5 15,0 17,-6 21,-8
- Mudguards, layer 2 (cyan), width 0.5: arcs round each hub with radius 14.5602, the rear one from 15.945 to 164.055 degrees and the front one from 74.055 to 195.945
- Saddle, layer 6 (magenta), width 0.5: closed B-spline -18,17 -18,20 -12,18 -6,19 -6,17 -12,16 -18,17. It and the seat post's end were moved 1 left and 3 up together, by their corners
- Handlebars, layer 6, width 0.8: B-spline 10,14 14,16 12,19 4,17
- Chain, layer 1 (yellow), width 0.4: circles round -3,-10 with radius 4 and round -21,-8 with radius 2, and the two lines that touch both, from the program's own tangent snap
- Cranks and pedals, layer 0, width 0.7: -3,-10 to 3,-12 and 1,-12 to 5,-12, and a copy of both turned 180 degrees round -3,-10
- Ground, layer 0, type 1: -36,-21 to 36,-21
- Layer 3 (green): horizontal dimension from hub to hub, figure at 0,-24, reads 42. Vertical dimension of the front wheel from 21,-21 to 21,5, figure at 39,-8, reads 26. Text BICYCLE, size 5, at -9,27. Arrow -28,0 -33,9 -34,9. Text 24 SPOKES, size 3, at -43,10

**`wheel.cad`**: the wheel by itself, 27 objects, round 0,0 with the first spoke at 90 degrees. The bicycle's wheels are this file, brought in twice with Include File, the first time turned 5 degrees.

**`bicycle-6.cad`**: `bicycle.cad` opened in 3.7.9 and saved again. Only one byte changed: byte 7, the file version, from 5 to 6.

`bicycle.dxf` and `wheel.dxf` are from 3.6.4 and the `bicycle-6` ones from 3.7.9. They aren't alike:

- 3.6.4 writes the 11 line types but no layer table and none of the settings. 3.7.9 adds a table with its 16 layers, and notes (code 999) with units, sheet, scale and the width of each object.
- In 3.6.4, circles and arcs came back from the DXF without their width, and the words as short dashes. In 3.7.9, `bicycle-6.dxf` came back looking the same as the drawing. `bicycle-6-simple.dxf` lost the width of circles and arcs.

`bicycle-6.dae` is flat, with every Z at 0. It has 109 pieces, 105 of loose lines and 4 of polygons, and no layers, widths or words, and one material for everything. A library gets nothing from it that isn't in the DXF, except the unit, which is written as inches.

## One thing at a time

These are on A4 sideways (297 x 210 mm), millimetres, scale 1:1, grid 10 mm, 0,0 at the bottom left. Coordinates are in mm, X to the right and Y up. "Thin" is line type 2 and "thick" is line type 1. All have a DXF, except where it says so.

| File | What is in it |
|---|---|
| 01-empty | Nothing. No DXF |
| 02-line-types | 12 lines from x 10 to 100. Types 1 to 10 at y 10, 20 ... 100, then type 11 (own width) at y 110 with width 3 mm and y 120 with width 5 mm. Layer 0 |
| 03-layers | 16 thin lines from x 10 to 100, layers 0 to 15 at y 10, 20 ... 160 |
| 04-circles-arcs | Thin, layer 0. Circle at 50,50 radius 30. Arc centre 130,50 from 160,50 to 130,80. Arc from 180,50 over 210,80 to 240,50. Arc from 180,100 over 210,110 to 240,100. Ellipse at 50,130 with half axes 40 and 20 |
| 05-polylines-splines-arrow | Thin, layer 0. Rectangle 20,20 to 60,50. Open polyline 80,20 100,50 120,20 140,50. Closed triangle 160,20 200,20 180,50. Open spline with control points 20,80 50,120 80,60 110,100. Closed spline 130,80 160,120 190,80 160,60. Arrows with the head at the first point: 20,140 60,160 90,160 and 100,140 140,170 |
| 06-dimensions | Horizontal 20,20 to 80,20 with the figure at 50,40 (reads 60). Vertical 120,20 to 120,80, figure at 140,50 (60). Diagonal 180,20 to 240,60, figure at 200,60 (72.111) |
| 07-dimensions-aligned | Horizontal 20,60 to 80,60, figure 50,80 (60). Vertical 120,60 to 120,100, figure 140,80 (40). Diagonal 180,60 to 240,100, figure 200,100 (72.111). Arrow 255,60 to 270,100. Dimension style 1, accuracy 1, arrow 1, leader 1, counted from 0 |
| 08-dimensions-above | The same objects with settings 2, 2, 2, 2 |
| 09-dimensions-ticks | The same objects with settings 2, 0, 3, 0 |
| 10-text | Text sizes 1 to 5 at x 20 and y 20, 35, 50, 70, 90. Text at 45, 90 and 180 degrees at 150,20 200,20 260,60. A line with all letters at y 120, one with signs at y 135, one with degree, plus-minus and diameter signs at y 150 |
| 11-text-slant | The same with slanted text and slashed zeros on, and one more line at y 165 |
| 12-one-of-each | Eleven kinds of object on their own layers. Rectangle 20,20 to 80,60, thick, layer 1. Circle 50,40 radius 12, thin, layer 2. Centre line 10,40 to 90,40, type 4, layer 7. Arc centre 130,40 radius 30 from 0 to 90 degrees, type 3, layer 3. Turned ellipse at 220,50, type 8, layer 6. Spline 20,100 50,140 80,80 110,120, thick, layer 5. Polyline 130,100 150,130 170,100 190,130, own width 2.5 mm, layer 9. Arrow 62,40 100,80 120,80 and the text HOLE, size 3, at 122,78, layer 0. Horizontal dimension 60 and vertical dimension 40, layer 0. Text ONE OF EACH, size 5, at 20,170, layer 14 |
| 13-back-from-dxf | `12-one-of-each.dxf` opened in the program and saved again. It looks the same, but the dimensions, arrow, spline and ellipse are lines now. No DXF |
| 14-simplified | Drawing 12 with everything put through Simplify, 145 objects. Dashes, dimensions, arrow, spline and ellipse are now lines and arcs |
| 14-simplified-selected | The same drawing, saved while all of it was selected. The program selects it again when it opens the file. The two files differ only in byte 2 of the 413 point records, which is 1 here and 0 there. No DXF |
| 15-version-5 | Drawn in 3.6.4, which writes file version 5. Layer 0, line type 11 with width 0.61 mm. Line 20,20 to 100,20. Circle 50,100 radius 30. Rectangle 120,20 to 180,60. Spline 120,100 150,140 180,80 210,120. Horizontal dimension of 60 under the rectangle, figure at 150,8. Text VERSION 5, size 5, at 20,170 |
| 16 to 22 | One line from 20,20 to 60,50 each, with other settings. No DXF |
| 16-grid | Grid 5 by 7 mm |
| 17-hidden-layers | Layers 3 and 5 hidden, grid 5 by 7 mm |
| 18-upright-paper | A4 upright. The line is on layer 4, and layers 3 and 5 are hidden, here and in the next four |
| 19-a3-half-scale | A3 sideways, scale 1:2, sheet corner at 10,20 |
| 20-custom-paper | Paper 100 x 80 mm, scale 1:2, sheet corner at 10,20 |
| 21-inches | Units inches |
| 22-feet-and-inches | Units feet and inches |
| practice-1-flange | A flange with six holes in two views, drawn at hand speed. Layers 0, 1, 2, 3 and 7, dimensions 100 and 40, an arrow and two texts |
| practice-2-belt | Two wheels with a belt that touches both, eight spokes, a centre line and a diagonal dimension of 130. Layers 0, 2, 3, 7 and 9 |
