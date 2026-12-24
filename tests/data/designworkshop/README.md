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

## The bird blind

`blind` is a whole drawing instead of a list of features: a hut on posts for watching birds, from our film about the program. It has 34 solids and 2 openings, in feet and inches.

- `blind.dw`: as the program saved it in the film. The four pieces of the bench are a group. The roof has the material Shingles-Asphalt-Gray and the rest Wood-Light-Rough. The names and settings of the program's own materials are in it, as in all the `.dw` files here, but no pictures.
- `blind-3d.dxf` and `blind-2d.dxf`: always in **inches**, with a layer for each phase. **North is up**, so y is minus the y of the `.dw`. The drawing goes from -12 to 146 in x and from -77.771 to 5.771 in y. The two openings are in it as holes.
- `blind.pict`: the view with hidden lines, as filled shapes and lines.
- `screen/blind.png`: the same view on the screen, cut down to the model.

We opened `blind.dw` in the program again and saved it once more. All corners stayed the same. Importing the 3D DXF gave the five layers as phases and no objects, and importing the PICT gave nothing.

`blind.3dmf` is from a copy of the model with its materials taken off, because the program would put its own pictures of wood and shingles in the file. The names of its materials are listed in it, as in the other 3DMF files here, but nothing uses them.

### Cut list

Sizes are the full sizes in the model. A 2x6 from the yard is really 1 1/2" by 5 1/2". The lengths stay the same. Nobody has checked that the hut is strong enough to build.

| Lumber | Length | Pieces | For |
|---|---|---|---|
| 6x6 | 11'2" | 2 | front posts |
| 6x6 | 10'6" | 2 | back posts |
| 4x6 | 8'0" | 2 | beams |
| 4x4 | 6'4" | 1 | rail post by the door |
| 4x4 | 4'10" | 1 | handrail |
| 4x4 | 3'10" | 1 | rail post at the foot of the steps |
| 2x6 | 8'4" | 2 | braces, front and back |
| 2x6 | 6'2" | 2 | braces, sides |
| 2x6 | 5'0" | 4 | joists |
| 2x10 | 4'6" | 2 | boards that carry the steps |
| 2x10 | 2'6" | 5 | steps |
| 2x12 | 6'0" | 1 | seat |
| 2x12 | 1'4" | 3 | legs of the seat |

That's 28 pieces. The other 6 are flat parts, 2" thick in the model:

| Part | Size | Pieces |
|---|---|---|
| floor | 8'0" x 5'0" | 1 |
| back wall | 8'0" x 6'6" | 1 |
| front wall | 8'0" x 7'2", with an opening 6'0" x 1'0" that starts 1'0" from the side and 3'6" above the floor | 1 |
| side walls | 4'8" wide, 6'6" high at the back and 7'2" at the front. The east one has a doorway 2'6" x 6'0" | 2 |
| roof | 10'0" x 7'0" | 1 |

### All 34 solids

They're in the order of the file. The place is the north-west bottom corner, as **east, south, up**, and y grows to the south. The size is east, south, up too. A turned piece is given as it was before it was turned.

| Solids | Part | Phase | Place | Size | Copies |
|---|---|---|---|---|---|
| 1, 2 | back posts | Structure | 0, 0, 0 | 6" x 6" x 10'6" | 7'6" east |
| 3, 4 | front posts | Structure | 0, 5'6", 0 | 6" x 6" x 11'2" | 7'6" east |
| 5, 6 | beams | Structure | 0, 6", 2'10" | 8'0" x 4" x 6" | 4'8" south |
| 7 to 10 | joists | Structure | 11", 6", 3'4" | 2" x 5'0" x 6" | 2'0" east each |
| 11, 12 | front and back braces | Structure | -2", 6'0", 1'8" | 8'4" x 2" x 6", then the east end turned up by 22.5 degrees | 6'2" north |
| 13, 14 | side braces | Structure | -2", -1", 1'8" | 2" x 6'2" x 6", then the south end turned up by 22.5 degrees | 8'2" east |
| 15 | floor | Structure | 0, 6", 3'10" | 8'0" x 5'0" x 2" | |
| 16 | seat | Grnd Flr Detail | 1'0", 3'4", 5'4" | 6'0" x 1'0" x 2" | |
| 17 to 19 | legs of the seat | Grnd Flr Detail | 6'10", 3'4", 4'0" | 2" x 1'0" x 1'4" | 2'11" west each |
| 20 | back wall | Grnd Flr Walls | 0, 6", 4'0" | 8'0" x 2" x 6'6" | |
| 21, 22 | side walls | Grnd Flr Walls | 7'10", 8", 4'0" | 2" x 4'8" x 6'6", then the south end of the top pulled up by 8" | 7'10" west |
| 23 | front wall | Grnd Flr Walls | 0, 5'4", 4'0" | 8'0" x 2" x 7'2" | |
| 24 to 28 | steps | Vertical Circulation | 11'4", 10", 6" | 10" x 2'6" x 2" | 10" west and 8" up each |
| 29, 30 | step boards | Vertical Circulation | 7'10", 8", 1'5" | 4'6" x 2" x 10", then the west end turned up by 37.5 degrees | 2'8" south |
| 31 | low rail post | Vertical Circulation | 11'4", 3'6", 0 | 4" x 4" x 3'10" | |
| 32 | high rail post | Vertical Circulation | 8'2", 3'6", 0 | 4" x 4" x 6'4" | |
| 33 | handrail | Vertical Circulation | 7'8", 3'6", 4'10" | 4'10" x 4" x 4", then the west end turned up by 37.5 degrees | |
| 34 | roof | Roofs | -1'0", -6", 10'10" | 10'0" x 7'0" x 2", then the south end turned up by 7.5 degrees | |

The doorway is in solid 21, from 10" to 3'4" in y and from 4'0" to 10'0" up. The front opening is in solid 23, from 1'0" to 7'0" in x and from 7'6" to 8'6" up.

Pieces turn round their own middle. These are the lower north-west corners after turning, in feet, and the other end of that edge:

| Solid | Corner 1 | Along the length |
|---|---|---|
| 11 | 0.246, 6, 0.091 | to 7.945, 6, 3.280 |
| 12 | 0.246, -0.167, 0.091 | to 7.945, -0.167, 3.280 |
| 13 | -0.167, 0.247, 0.506 | to -0.167, 5.944, 2.866 |
| 14 | 8, 0.247, 0.506 | to 8, 5.944, 2.866 |
| 29 | 8.045, 0.667, 2.872 | to 11.615, 0.667, 0.133 |
| 30 | 8.045, 3.333, 2.872 | to 11.615, 3.333, 0.133 |
| 33 | 8.065, 3.5, 6.339 | to 11.899, 3.5, 3.397 |
| 34 | -1, -0.459, 10.377 | to -1, 6.481, 11.291 |

A turned piece has the turned corners in the file, and a `UVW` line with three directions along its edges. So its true length is the distance between two corners. The program itself gives only the outer size after the file is opened again, 7'11" by 3'8" for the 8'4" brace, though the `UVW` line is still there when it's saved.
