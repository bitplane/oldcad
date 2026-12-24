# Test drawings from DesignWorkshop Lite 1.8

We drew these from scratch for testing readers. Units are feet. Positions are given as **east, south, up**, the way the program gives them: y grows to the south. `10 x 6 x 8` means east, south and up too.

`12-metres` has only a `.dw` and a 3D DXF. `08-materials` has no 3DMF, because that would hold the maker's texture pictures. The others have a `.dw`, a 3D DXF (`-3d.dxf`), a drawing of the perspective view as PICT (`.pict`) and a model as 3DMF (`.3dmf`). A few have a 2D DXF (`-2d.dxf`) as well. The sky, ground, grid and the lists of phases and materials are the program's own, and are the same in all of them. The colour is a pale 255,250,218 unless another is given. It's nearly the program's own.

| File | What's in it |
|---|---|
| `01-empty` | Nothing. 22 phases and 158 materials |
| `02-lines` | Flat shapes, in this order: a line from -2,0,0 to 8,0,0. An open line of four points: -20,-20,0; -10,-20,0; -10,-12,0; -15,-12,6. A closed L: 5,-20; 15,-20; 15,-14; 10,-14; 10,-10; 5,-10. A rectangle from -20,5 to -12,9. A circle, which is 16 sides that touch the box from -5,5 to 1,11. An arc, which is a quarter of an ellipse round 5,10, from 13,10 to 5,14, closed through its centre |
| `03-blocks` | A block 10 x 6 x 8 at 0,0,0. A gable from a block 10 x 8 x 6 at -20,-20,0, with its ridge at x -15. A block 6 x 6 x 2 at 10,-20,5, in the air. A block 6 x 6 x 4 at -20,6,0 with one top corner moved from -14,12,4 to -11,14,4. A wall 10 x 1 x 3 at 4,12,0 |
| `04-extrusions` | Flat shapes pulled up: a rectangle 8 x 6 at -20,-20 to 4. A circle in the box -5,-20 to 3,-12 to 6. An L from 8,-18 to 18,-8 to 5. A quarter circle round -20,5 with radius 8 to 3. An open line 0,2; 10,2; 10,10; 5,14 to 6, which the program closed |
| `05-openings` | A wall 20 x 1 x 10 at -10,0,0 with a window from x -6 to -3 and from 3 to 6 up, and a pointed opening 2,2; 6,2; 6,6; 4,8; 2,6 (x and up). A slab 8 x 8 x 1 at 5,10,0 with a hole from 8,13 to 11,16 |
| `06-cuts` | A block 10 x 6 x 8 at 0,0,0 cut in two by a sloping plane, from 2 up at x 0 to 7 up at x 10. A block 8 x 4 x 4 at -20,-10,0, turned by 30 degrees round that corner. A block 8 x 6 x 4 at 5,-20,0 made into four walls 0.5 thick. A run of three walls, 5 high and 1 thick, with mitred corners: its outside goes -18,9; -12,9; 0,16; 10,12 |
| `07-phases` | Six blocks 4 x 4 x 4. At -20,-10,0 in Massing (hidden), red 200,40,30. At -10,-10,0 in Roofs, green 40,160,60. At 0,-10,0 in People, blue 40,70,200. At 10,-10,0 in Vegetation (locked). At -10,5,0 in Sketch 1. At 0,5,0 in Sketch 2, which is the current phase |
| `08-materials` | Four blocks 4 x 4 x 4 at y -10: Glass-Clear at x -20, Paint-Flat-Red at -10, Metal-Brass at 0, Brick-Norman-Brown at 10. A door 4 x 1 x 8 at -20,5,0 with Door-Wood-Glazed. Two lamps 1 x 1 x 1: Light-Point at -10,5,8 and Light-Spot_W_Soft at 0,5,8 |
| `09-groups` | Blocks 4 x 4 x 4 at -10,0,0 and -4,0,0 in a group named Pair. That group and a block 4 x 4 x 8 at 4,0,0 are in a group named Outer. A block 2 x 2 x 2 at 10,10,0 is named Loose |
| `10-copies` | Four blocks 2 x 2 x 2 from -20,-20,0, each 5 east and 1 up from the last. Six blocks 4 x 1 x 2 round 8,-14.5, 60 degrees apart, the first at 10,-15,0. A ring of eight blocks with mitred ends round -6,5.5, 45 degrees apart, made from a block 3 x 3 x 2 at -14,4,0 |
| `11-views` | A roof shape 20 x 10 x 10 at -10,-5,0 with its ridge at y 0, and eight saved views: Front, Plan, North, South, East, West, Axo and Shaded. Axo is a second view from the west, because the axonometric view didn't come on. Shaded is the same as Front |
| `12-metres` | One block, drawn as 10 x 10 x 10 feet at 0,0,0. Then the units were changed to metres, so it is 3.048 in the file |
| `13-shelter` | A bus shelter, our practice piece. Floor 16 x 8 x 0.5 at -8,-4,0. Back wall 16 x 0.5 x 7.5 on it, with a window from x -4 to 4 and from 3 to 6 up. Four posts 0.5 x 0.5 x 7.5 from -7.5,3,0.5, each 4.5 east of the last. A roof 18 x 10 x 0.5 at -9,-5,8, with its south edge 1.5 higher. A bench 10 x 1.5 x 0.25 at -6,-3,2 on three legs 0.5 x 0.5 x 1.5 from -5.5,-2.5,0.5, each 4.25 east of the last |
