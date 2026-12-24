# Home Plan Pro test drawings

We drew all of these for this purpose, in Home Plan Pro 5.2.19.13. There are no names in them.

Every drawing is there in these formats, except where it says so:

| File | What it is |
|---|---|
| `NAME.pln` | the drawing, as it was saved |
| `NAME-2000.dxf` | DXF for AutoCAD 2000 |
| `NAME-r14.dxf` | DXF for AutoCAD 14 |
| `NAME.emf` | Windows metafile |
| `NAME.pdf` | PDF, with the page cut to the size of the drawing. Some lose a bit at the right or the bottom |
| `NAME.gif` | picture, 800 wide |
| `NAME.clp` | clip file of everything in the drawing |
| `flat.jpg` | JPG, for one drawing only |

The DXFs for AutoCAD 14 have the same objects as the others, without the line widths.

The program saves BMP too. We left those out, as each is more than 1 MB and shows the same as the GIF.

We made the exports after opening the `.pln` again. The program then moves the view to the top left of the drawing and picks a zoom. **A DXF counts in screen dots at that zoom**, so its size isn't the size of the plan. `screen/` has what the program showed after opening each drawing.

Coordinates below are in inches on the rulers of the program, with y going down. The numbers in the file are (inches + 24) x 32, except in `fine` and `metric`. The layer is "Base Layer" and the colour black, except where it says so. "Thin" is width 1.

| Drawing | What is in it |
|---|---|
| empty | Nothing. The program made only the `.pln`, the EMF and the GIF. There is no DXF, PDF or clip file |
| lines | Seven lines, x 100 to 300, y 50, 80 ... 230, in the seven styles: thin, medium, thick, dashes, dots, dash-dot, dash-dot-dot. Then four dashed: 100,350 to 300,450. 350,50 to 350,250. 400,250 to 400,50. 600,400 to 400,300 |
| colours | 16 thin lines, x 50 to 200, y 20, 40 ... 320: black, maroon, green, olive, navy, purple, teal, grey, silver, red, lime, yellow, blue, fuchsia, aqua, white |
| shapes | Rectangles 50,20 to 150,80 and 200,40 to 300,100, thin. 350,20 to 450,120 medium. 500,20 to 600,120 thick. 400,150 to 500,250 dotted. Polygons: triangle 450,300 550,300 550,380. L shape 50,150 150,150 150,200 100,200 100,250 50,250. Four corners 200,150 300,170 250,260 210,250. A star of 32 points round 400,420, radii 40 and 60 |
| circles | Ellipse, centre 100,80, radii 50 and 30. Circle, centre 300,80, radius 50. Thick ellipse, centre 500,80, radii 40 and 50. Arcs, start, end, a place between: 50,250 150,250 100,200. 250,250 350,250 300,300. 400,250 400,350 500,310. 50,350 150,400 60,400 |
| curves | Bezier curves, start, end, handles: 50,100 250,100 with 100,20 and 230,180. 350,50 550,50 with 450,0 and 450,100. Two pairs of parallel lines, 50,300 to 200,300 and 200,400 to 300,450, 6 inches apart. Double rectangle 400,300 to 550,400, 6 inches apart |
| walls | 14 walls. 6 inches with framing: 50,50 to 250,50. 50,100 to 50,250. 100,100 to 200,175. x 300 to 500, y 60, 90 ... 240: solid, right hatching, left hatching, crossed, cavity, insulation, length as a dimension. 12.5 inches, blue outline, red, solid: 50,300 to 250,300 and 50,350 to 250,390. On the other side of the line, framing 4 inches thick every 24: 50,430 to 250,430 and 300,300 to 450,400 |
| openings | Doors, hinge to latch: 50,100 to 86,100 opening up. 150,100 to 186,100 down. 286,100 to 250,100 up. 350,50 to 350,80 to the right. 450,50 to 475,75. 550,100 to 586,100, open 45 degrees. Windows of 4 inches: 50,200 to 110,200. 150,200 to 150,260. 200,200 to 250,230. Then 300,200 to 360,200, 8 inches, thick outline, and 400,200 to 460,200, 2 inches |
| dims | Dimensions with arrows: 50,50 to 250,50. 50,100 to 50,250. 150,100 to 250,200. 300,50 to 310,50. With slanted ends: 350,150 to 550,150. 350,200 to 550,300. 350,350 to 550,350 medium. 350,400 to 550,400 dashed |
| text | "Plain 8", "Bold", "Under", "Italic" in MS Sans Serif 8 at y 50, x 100, 300, 500, 700. "Bold big", 40, bold and slanted, at 100,100. In Arial 24: "Right", "Upside", "Down" and "Up", all from 400,250, in the four directions. "Line one" and "Line two" at 100,400, typed as one text. "Red" in red at 500,400. The word PrintScale at 500,450 |
| fasttext | "Fast" and "Two" in Arial 24, clicked at 50,50 and 50,150 with the fast text tool |
| fills | Filled polygons, all four-cornered. Six 80 x 60 at y 30, x 50, 150 ... 550: hatching rows 1 to 6 in maroon, green, olive, navy, purple, teal. 39 of 50 x 40, x 20, 85 ... 800, y 130, 190 and 250: the small patterns in order. Seven 80 x 60 at y 330, x 50, 150 ... 650: red. The pattern box "Background Color", white, without outline. Black, without outline. Maroon crossed. Red. Blue bricks, without outline. Blue, without outline |
| patterns | Scaled patterns. Rectangles 110 x 100 at y 30, x 20, 150 ... 670, black on cream: framing 16/2, siding 6, blocks 16/8, bricks 8/3, tile 6/6, shingles 12/6. 20,180 to 130,280 upright framing 24/2. 150,180 to 260,280 upright siding 10, on aqua. Polygon 300,180 420,180 420,280 360,240 300,280, bricks 8/3 in maroon on white |
| figures | Figures of the program, placed by their middle. Sofa 100,100. Love seat 250,100. Sofa turned 45 degrees 400,100, and 90 degrees 550,100. Sink 100,250. Sofa at 121 percent 250,250. Stack, a plumbing symbol, 400,250. Window, 2 feet, 500,250. Washer and dryer 600,250. Sofa in blue 100,380 |
| hide | Lines 50,100 to 350,100 and 50,150 to 350,150. Hidden areas 100,80 to 200,170 and 250,80 to 350,170, the second made with Clone. A line drawn afterwards, 50,120 to 350,130, which shows on top. Rectangle 50,250 to 150,300 and two clones of it, at 200,250 and 300,320 |
| layers | Line 50,20 to 250,20 on Base Layer. Line 50,50 to 250,50 on "Second". Rectangle 50,100 to 150,200 on "TenLetters". Each layer is a layer in the DXF |
| metric | A metric plan, exported with the program in metric mode. A dot in the DXF is 25 mm. In mm in the file: line 3100,1850 to 8100,1850. Dimension 3100,3100 to 8100,3100. Standard wall 3100,5600 to 8100,5600. Rectangle 3100,8100 to 5600,10600 |
| fine | At a zoom of 1/32 inch for each dot. In 1/32 inch in the file: line 112,94 to 115,94. Line 112,144 to 213,151. Standard wall 112,194 to 412,194 |
| autodraw | From the Auto Draw menu. Line from 100,50, 10 feet 6 at 30 degrees up. Walled area from 100,150, 14 feet 6 by 8 feet. Stairs with 5 steps of 10 inches, 3 feet wide, corner 400,300. Arrow at 600,250. French doors 500,100 to 560,100 and on. Plot from 100,420: north 45 degrees east for 10 feet, then east for 15 feet, with texts |
| picture | The picture `test.bmp`, 64 x 48, at 68,76 to 132,124. The drawing holds only its path, `C:\plans\test.bmp` |
| test.bmp | Four coloured fields with a black border. We made it ourselves |
| edits | Ellipse, centre 100,100, radii 50 and 30, turned 30 degrees clockwise. Rectangle 300,50 to 400,100 turned 30 degrees, which made it a polygon. Rectangle 300,200 to 400,250 that got an olive crossed hatching afterwards, which made it a filled polygon |
| flat | The practice piece, a studio flat of 30 by 20 feet from 60,80. Walls, tiled bathroom, two doors, two windows, five figures, two dimensions, the title "Studio" |
| cabin | The cabin from our film, 66 objects, saved at the point where the film saves it. The plan is 28 by 18 feet from 60,24, with six walls, three doors, six windows, a tiled washroom, bricks under a wood stove, 13 figures, and a porch of upright boards with posts and steps. The front view stands beside it from x 468 to 828, with siding, shingles, 4 figures and a thick line for the ground at y 300. Nine blue dimensions and six words are on the layer "Sizes". The posts are solid fills, each made once and then copied with Clone. The front door was drawn at 84,240 and moved to 150,240. Neither left anything new in the file: a copy differs from the first one only in its place, and the moved door has the fields of a door drawn there, and its old place in the order. It has more colours outside the 16 basic ones than the other drawings, in fills and patterns. The PDF loses the steps and the word "Front" at the bottom |
