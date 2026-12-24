# ArCon+ test drawings

We drew all of these for this purpose, in ArCon+ 5.04. There are no names in them.

| File | What it is |
|---|---|
| `NAME.acp` | the project, as it was saved |
| `NAME.dxf` | DXF. A flat plan of all storeys on top of each other, each on its own layer, with walls, openings, dimensions and texts. **Stairs and roofs aren't in it**, so 06 and 07 have none |
| `NAME.wrl` | VRML 2, the finished 3D model of all storeys, without textures and library objects |
| `NAME.hpg` | HPGL plot of the plan |
| `NAME.mba` | MB Exchange format 2.0, a text file. The plan at 1:100 on paper, in millimetres, with the roof, its timbers and the stairs. Only for the bakery |
| `NAME.pcf` | a text file for each storey, with walls (`Wand`), openings (`Ausp`) and texts, in centimetres with heights. Only for the bakery |
| `screen/NAME.png` | what the program shows. Only for the bakery |
| `measured/NAME.txt` | for drawings with library shapes, only the size of each solid in the program's VRML |

The `.acp` files hold only the names of library objects and textures. The doors, windows and furniture themselves belong to the program, so we left out every VRML that has them.

## Units and places

Numbers below are the plan's centimetres, x to the right and y up, unless it says otherwise. "Typed" means typed in a window of the program. "Clicked" means clicked on the plan, where points snap to a grid of 50.

- In the `.acp`, metres: x = plan x / 100 - 11.5, y = plan y / 100 - 7
- In the `.wrl`, metres: x the same, height is y, and z = 7 - plan y / 100

The storey is 280 high with floor space 8 and ceiling 16, unless it says otherwise. These are the program's defaults.

In `measured`, a line is one solid of the VRML: its range in x, in height (h) and in z.

## What is in each

**01-empty.** Nothing.

**02-wall-types.** Eight walls, clicked, from x 100 to 600. Thickness by y: 36.5 at 100, 30 at 200, 24 at 300, 17.5 at 400, 11.5 at 500, 10 at 600, 8 at 700. The one at 800 is a virtual wall, which has no body, so the VRML has seven.

**03-round-walls.** Clicked, 36 thick. A circle round 400,400 with radius 200. An arc from 900,300 to 1300,300 through 1100,500. An arc from 900,700 to 1300,700 with a third click at 1100,900. Two walls, 200,900 to 600,900 and on to 600,1300, joined by a round corner of radius 150, which the program saved as one straight piece. They were drawn round, and the file has straight pieces.

**04-doors-windows.** Two walls, 100,300 to 1700,300 and 100,700 to 1700,700. Doors in the first, clicked at x 200 (elbow, 90 x 200), 500 (entry framework) and 900 (elevator). Windows in the second, clicked at x 200 (from the window designer, sill 90), 500, 900 and 1300 (sill 0). Default sizes.

**05-storeys.** A house, middle lines 200,200 1000,200 1000,800 200,800, walls 36.5. Typed:

| Storey | Height | Floor space | Ceiling | Suspended ceiling | Level above ground |
|---|---|---|---|---|---|
| Ground floor | 275 | 6 | 18 | 5 | 15 |
| First floor | 250 | 4 | 20 | 0 | 290, shown by the program |
| Cellar | 220 | 5 | 25 | 0 | -205, shown by the program |

The walls were copied to the other storeys with "Floor plan only".

**06-stairs.** No walls. Clicked: start, end, side. Typed or shown: the rest.

| Stair | Clicks | Numbers |
|---|---|---|
| straight, wood | 100,100 550,100 550,200 | width 100, 15 steps, start height 10, height 270, tread 34.29, rise 18 |
| straight, concrete | 100,300 550,300 550,400 | width 90, 16 steps, tread 29.87, rise 17.5 |
| L with landing | 100,600 400,600 400,900 | width 90, 8 steps to the landing and 7 after it, tread 28 |
| U with landing | 700,100 1100,100 1100,400 | width 100, 9 and 10 steps, tread 36.25, landing 300, rise 14.74 |
| curved | 700,600 1000,600 1000,900 | width 100, 15 steps, tread 27.38, radius 300, angle 90, rise 18.67 |
| spiral | 1400,700 1600,700 1500,800 | width 90, 14 steps, tread 20.94, radius 100, start angle 30, stair angle 300, rise 20, newel 8 |
| ramp | 1300,100 1800,100 1800,200 | length 500, width 100, depth 12, covering 4, height 280 |
| L with winding steps | 100,1100 500,1100 500,1500 | width 100, lengths 400 and 400, 20 steps, tread 34.88, rise 14 |

**07-roofs.** No walls. Side 1 is at low y, end 1 at low x. Overhang / pitch / height at the wall:

| Roof | Outline | Numbers |
|---|---|---|
| gable | 100,150 to 500,450 | sides 60/40/80 and 70/35/60, ends overhang 20 and 30 |
| pent | 700,150 to 1100,450 | 50/45/43.5, the high side at 343.5, overhang 50 all round |
| hipped | 1300,150 to 1700,450 | 50/45/43.5 all round |
| part-hipped | 100,800 to 500,1100 | sides 50/45/40, ends 30/60/120 |
| mansard gable | 700,800 to 1100,1100 | overhang 50, pitch 70 from height 20, pitch 30 from height 180 |
| mansard hipped | 1300,800 to 1700,1100 | the same on all four sides |
| barrel | 1900,650 to 2300,950 | overhang 50, heights 80 and 200 |
| free outline | 100,1300 500,1300 500,1450 300,1450 300,1600 100,1600 | first side overhang 60 and pitch 30, the others 50 and 45 |

**08-dormers.** A gable roof on 300,300 to 2000,1100, sides 50/40/100, ends overhang 30. Each dormer is 200 wide, the bat dormer 250. Front lines at y 350 on the low side and y 1050 on the high side. All have side walls of 20, and one window each except the terrace.

| Dormer | x | Numbers |
|---|---|---|
| flat | 450 to 650 | pitch 15, height 300, overhang 20, window 90 x 80, base 195 |
| pitched | 850 to 1050 | overhang 20, sides overhang 25, eaves 300, pitch 35, window 90 x 80, base 195 |
| triangular | 1250 to 1450 | pitch 50, overhang 20, window base 185 |
| trapezium | 1650 to 1850 | pitch 25, height 226, sides 60, window 110 x 41, base 185 |
| hipped | 450 to 650 | front pitch 45, eaves 226, sides pitch 30, window 110 x 39, base 185 |
| barrel | 850 to 1050 | eaves 226, arch 100, window 110 x 90, base 185 |
| bat | 1250 to 1500 | pitch 25, height 226, wings 200, window 110 x 41, base 185 |
| terrace | 1750 to 1950 | from the front line back to y 900 |

**09-rooms.** Outer walls 36.5 on 300,300 1300,300 1300,1100 300,1100. Inner walls 11.5 on 800,300 to 800,1100 and 800,700 to 1300,700. Typed names: Kitchen at the left, with the note "Note for the kitchen", Study at the lower right, Store at the upper right. Two apartments: "Flat one" with Kitchen and Study, "Flat two" with Store. The program gives the Kitchen 36.37 m2 and the Store 18.42 m2.

**10-wall-sizes.** Storey height 310, floor space 10, ceiling 20. Typed thickness: 44 on 100,200 to 700,200, 25 on 100,500 to 700,500, 12.3 on 100,800 to 500,1100. Walls have no height of their own in this program.

**11-openings.** Two walls of 36.5, 100,300 to 1700,300 and 100,700 to 1700,700. The x is where we clicked, which is the left end. "Height" is what we typed for the height above the floor, and "saved" is what the file has.

| Opening | x | Width | Height of it | Height | Saved |
|---|---|---|---|---|---|
| door | 300 | 90 | 200 | 1 | 0 |
| door | 700 | 120 | 210 | 16 | 15 |
| window | 300 | 100 | 120 | 91 | 90 |
| window | 700 | 60 | 60 | 151 | 150 |
| window | 1100 | 200 | 150 | 21 | 20 |

**12-buildings.** "House", walls 36.5 on 200,200 800,200 800,600 200,600. "Garage", 1200,200 1600,200 1600,600 1200,600, storey 230 high, floor space 6, ceiling 20, 20 above the ground. Plot 50,50 to 1900,900, a second area 850,50 to 1150,850, and a high point at 1850,850 with height 40. The ground isn't in the VRML.

**13-parts.** Clicked at the low corner, unless it says otherwise.

- Supports: round 30 x 30 at 200,200. Rectangular 30 x 50, turned by 30 degrees, 200 high, at 400,200
- Chimneys: single 36 x 36 at 600,200. Double with a vent, 76 x 36, at 800,200
- Beams, 24 wide and 30 high: upper beam 200,500 to 800,500, lower beam 200,700 to 800,700
- Blocks: 200 x 200 round 1000,300, 50 high, 30 above the floor. 1000,600 to 1400,850, 40 high
- A room, 1000,1000 to 1800,1500, walls 30, with a ceiling cutout 1200,1100 to 1500,1300 and a wall cutout of 100 x 100, 100 above the floor, at 1400,1000
- Gable roof on 100,950 to 800,1550, 50/45/50, with a skylight of 68 x 100 at 250,1050

**14-notes.** A room, walls 36.5, on 300,300 to 1100,900. A dimension from 300 to 1100 at y 150, which snapped to the outer faces and shows 8.18 5 (metres, with a small last figure). The text "Test note" near 1400,800. Two upright guidelines at x 100 and 600. A level section "A--A" from 700,1000 to 1300,1000.

**15-furniture.** A room, walls 36.5, on 200,200 to 1000,800, and two beds from the program's library. The first was set to 180 x 140 x 70 from 200 x 200 x 60. The second has its own size, 200 x 200 x 80, turned by 90 degrees. They were dragged in, so their places weren't typed. The VRML measures them at x 449 to 629, y 453 to 593, and x 704 to 904, y 285 to 485. `15-furniture.wrl` has only the walls.

**16-cottage.** A small house, as a practice piece.

- Outer walls 36.5 on 500,400 1400,400 1400,1000 500,1000, inner wall 11.5 at x 1000
- Front door 110 x 210 at 650,400. An inner door at about 1000,550
- Windows 120 x 130, typed height 91: at 1100 in the front wall, 600 and 1150 in the back wall, 650 in both side walls
- Straight stairs 550,850 to 950,850, width 100, 15 steps
- "Attic", 450 high, with the walls copied. Two windows 100 x 120 at y 650 in the gables, typed 91, saved 83
- Gable roof 60/45/80 on both sides, ends overhang 30
- Pitched dormers at x 650 to 850 and 1050 to 1250, eaves 280, pitch 45, window 100 x 90 with base 165
- A chimney of 50 x 50, one piece on each storey: 1200,650 on the ground floor and 1200,700 in the attic, 450 high
- Plot 200,150 to 1900,1300

**bakery.** A bakery with a flat above it. Middle lines of the outside walls 400,300 1500,300 1500,1100 400,1100. Outside walls 36.5, inside walls 17.5. The rooms are in m2, as the program shows them.

| Storey | Height | Level | Rooms |
|---|---|---|---|
| Ground floor | 280 | 0 | Shop 26.97, Bakehouse 26.97, Hall 24.68 |
| Flat | 500 | 280 | Bedroom 26.97, Kitchen 26.97, Hall 18.31, Bath 5.78 |

Both have floor space 8 and ceiling 16. Inside walls on both: 1150,300 to 1150,1100 and 400,700 to 1150,700. The flat has one more at y 893.9, from 1150 to 1500.

The openings are measured in the PCF. "From" and "to" are along the wall, and sill and top are above the storey's floor. The sills were typed as 61 and 101, which gave 60 and 100 below and 93 upstairs.

| Storey | Opening | Wall | From | To | Sill | Top |
|---|---|---|---|---|---|---|
| Ground floor | shop window | y 300 | 480.5 | 830.5 | 60 | 240 |
| | shop door | y 300 | 950 | 1050 | 0 | 210 |
| | house door | y 300 | 1200 | 1300 | 0 | 210 |
| | windows | y 1100 | 469.8, 750, 1270.2 | 589.8, 870, 1390.2 | 100 | 220 |
| | back door | y 1100 | 980.3 | 1080.3 | 0 | 210 |
| | windows | x 400 | 450, 850 | 570, 970 | 100 | 220 |
| | shop to bakehouse | y 700 | 859.5 | 950 | 0 | 200 |
| | shop to hall | x 1150 | 480.1 | 570.6 | 0 | 200 |
| Flat | dormer windows | y 300 | 519.5, 859.2 | 639.5, 979.2 | 93 | 213 |
| | windows | x 400 | 500, 780.2 | 620, 900.2 | 93 | 213 |
| | window | x 1500 | 600 | 720 | 93 | 213 |
| | bedroom door | x 1150 | 529.9 | 620.4 | 0 | 200 |
| | kitchen door | x 1150 | 769.6 | 860.1 | 0 | 200 |
| | bath door | y 893.9 | 1209.9 | 1300.4 | 0 | 200 |

- Stair: straight, wood, clicked at 1481,430 1481,850 1381,850. Width 100, 16 steps, rise 17.5, tread 27.97
- Gable roof: overhang, pitch and height at the wall 50/45/50 on both sides, ends overhang 30. The ridge runs along y 700. In the VRML the top of the tiles is at 800
- Two pitched dormers, front lines at y 296, x 480 to 680 and 840 to 1040. Width 200, eaves 240, pitch 40, no windows of their own. The PCF has their side walls as walls of the flat
- Chimney 50 x 50 with its middle at 650,750, one piece to the next ceiling and one of 560 above it
- Oven, a block 170 high, 500 to 700 by 709 to 850. Counter, a block 100 high, 500 to 800 by 550 to 600
- Dimensions 11.00 at y 150 and 8.00 at x 1650
- A bed and a wardrobe from the program's library, dragged in, 45 x 210 x 212 for the wardrobe

`bakery.acp` has only the names of the furniture, doors, windows and textures. `bakery.mba` was exported with the bed and the wardrobe deleted, as it would hold their outlines. The program's VRML holds the doors and windows, so there's only `measured/bakery.txt`. In the DXF and the PCF, x = plan x - 1150 and y = plan y - 700. The program names the PCF files `0000.pcf` and `0001.pcf`.

The pictures show one storey at a time, and the house with hidden lines.
