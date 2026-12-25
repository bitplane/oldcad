# 3D Editor test scenes

We drew all of these for this purpose, in 3D Editor 2.16 for Acorn RISC OS (1994). There are no names in them. The program opened every scene again after a restart, and saved it again with the same bytes, but for the zoom at 28.

On an Acorn a scene has the file type 050 and no ending. Here they are called `.050`, so that the type isn't lost. The first 8 bytes of every scene are `3DEditor`, and that's enough to know them by.

| Ending | What it is |
|---|---|
| `.050` | the scene, as saved. Acorn file type 050 |
| `.qrt` | exported by the program for the QRT ray tracer. Text, lines end in a carriage return |
| `.bau` | exported for the BAU renderer. Text of the same sort |
| `-VIEW.draw` | exported as an Acorn Draw file (type aff), seen in that view |
| `screen/NAME-VIEW.png` | the main window of the program, without its frame. 2 units are one dot, and 0,0,0 is at 215,128 |
| `screen/NAME-preview.png` | what View, Preview shows, with filled faces. It's 640 by 512, and 2 units are one dot |

Views: `xy` from the front, `yz` from the side, `xz` from above, `iso` isometric, `persp` perspective.

Positions are x,y,z in whole units that have no name. **x goes right, y goes up and z goes away from you.** Turns are in the order of the file, about x, y, z in degrees. The program's own box has the first two the other way round.

Every scene but the three of the lampshade has the four colours Chalk (90,85,80), Rust (70,35,15), Moss (30,55,20) and Slate (35,45,60), in percent, diffuse only and faceted. Nothing is painted unless it says so.

"The plane" is -120,-40,30 -90,85,30 65,110,30 140,-25,30.

| File | What is in it |
|---|---|
| empty | nothing, only the four colours |
| plane | the plane |
| planez | the plane with its last two corners at z 230 |
| bent | the plane with only the last corner moved, to z 130, so it isn't flat |
| tri | the plane with its last corner on the third, so a triangle |
| painted | the plane in Rust |
| moved | the plane, moved by 40,-25,60 |
| turnx | the plane with 35 typed for X, which is 0,35,0 in the file, so about y |
| turny | the plane with 35 typed for Y, 35,0,0 in the file, so about x |
| turnz | the plane, 0,0,35 |
| turnall | the plane, turned 40,25,65, scaled 1.5,0.75,2, moved by 40,-25,60 |
| applied | the same, after Apply: the corners are in place, and the turn, scale and place are gone |
| mirrored | the plane, mirrored with Mirror, X-axis: a scale of -1,1,1 |
| coloured | the plane in Glazed, and four more colours. Glazed 60,61,62 with mirror 20,30,40. Polished 50,51,52 with specular 71,72,73, coefficient 12.5. Tinted 40,41,42 with transmission 81,82,83, index 1.45. Rounded 33,34,35, smooth |
| erased | the plane in Rust, and a square of 60 at 0,0,0 in Moss. Then Rust was deleted. The table has a fifth colour that was left over from `coloured` |
| shiny1 | nothing, but Rust has specular 71,72,73, coefficient 12.5 |
| shiny2 | the same after opening Rust and pressing OK. The program set its transmission to 71,72,73 too. This is a fault of the program |
| grid | a matrix of 3 by 2 faces, each 100 by 100, from 0,0,0 to 300,200,0 |
| grids | the same with point 0,0 moved to 0,100,0 |
| tapered | `grid` after Taper, by 20 and 10 every 100 units along x |
| twisted | `grid` after Twist, 30 degrees every 100 units along x |
| extr | an extrusion 120 high. Outline in x,z: -150,-50 -100,100 50,150 150,0, open |
| extrlids | `extr` with Top and Bottom. The lids meet in 0,50, the middle of the outline |
| extrang | the outline of `extr` with an angle of 20 |
| togrid | `extr` after Convert to matrix |
| sweepall | a sweep through 360 degrees with 8 faces. Outline in x,y: -50,150 -150,50 -100,-100 |
| sweeppart | through 90 degrees with 4 faces. Outline -150,50 -100,-100 |
| sweepshift | `sweepall` with a y shift of 60 |
| sweeptwo | two different sides. Left -150,50 -100,-100, right 100,50 100,-100 |
| meshed | two planes joined: -150,-50,0 -150,50,0 0,50,0 0,-50,0 and 0,-50,0 0,50,0 120,80,100 120,-80,100. Joining lowered the numbers above 0 by 1 |
| split | `meshed`, with point 2 split and one half moved to 20,70,0 |
| third | `meshed` with a new plane of 100 by 100 at 0,0,0 |
| placed | an object Flag with the plane in it, moved by 100,0,0, and Flag placed in Root at 0,0,0 |
| placedturn | the same with Flag turned 0,0,90. The plane turns about 100,0,0 and stays there |
| placedscale | the same with Flag scaled 2,1,1. The plane gets wider and stays at 100 |
| placedpaint | the same with Flag in Rust. The plane has no colour of its own, so it's drawn in Rust |
| nested | Flag at 0,100,0, turned 0,0,30, in an object Arm. Arm in Root at 50,0,-20, turned 0,0,60, in Rust. Flag again in Root at -150,-100,30, in Moss |
| stools1 | the practice piece. Object Leg: a hexagon, 130 high and 4 across the middle. Object Stool: four Legs at 20,20 from the middle and a seat in Rust, 6 thick, at 130. Four Stools in Root, a bench top at 150 and its front rail down to 126, in Moss. The seats reach 136, so they hit the rail |
| stools2 | the same after shortening the one Leg to 110.5 and lowering the one seat to 111. All four stools clear the rail by 9. The viewer is at 20 sideways, 25 up, 6000 units away |
| lampparallel, lamppoint, lampspot | a lamp at -150,120,-200, aimed at 20,30,40, colour 90,80,70, distance 800, radius 600, beam 12.5 degrees. Only the kind is different |
| lampdoors | the same spotlight that only lights the box 10,20,30 to 110,120,130 |
| viewed | the plane, seen by a viewer turned 20 sideways and 30 up, 5000 units away |
| zoomed | the plane, zoomed to 400 % |

## The lampshade

`lampshade` is a kitchen table with four stools and a lamp over it. `lampshort` and `lampdeep` are two steps on the way to it. Ten units are an inch.

The question was how deep the shade has to be so that nobody at the table looks into the bulb. In `lampshort` the lower line of sight goes under the edge of the shade to the bulb. In `lampdeep` it runs into the shade. The only faces that differ between the two are the 32 of the shade.

Every part is a sweep through 360 degrees. The outlines are x,y before scaling. The stool is an object of its own, and so is the kitchen, which is the table, the stools and the lines or the floor.

| Part | Faces | Outline | Scale | Colour |
|---|---|---|---|---|
| shade in `lampshort` | 16 | -400,-150 -150,300 0,300 | 0.2 | Shade 20,80,40 |
| shade in the other two | 16 | -400,-300 -150,300 0,300 | 0.2 | the same |
| bulb | 12 | 0,250 -200,150 -250,0 -200,-150 0,-250 | 0.04 | Bulb 100,80,0 |
| cord | 8 | -100,0 -100,50 -50,50 -50,250 -500,250 -500,300 0,300 | 0.05,1.2,0.05 | Cord 60,60,60 |
| Stool | 12 | -150,0 -50,50 -50,350 -200,400 -200,450 0,450 | 0.4 | Stools 40,60,100 |
| table, in Kitchen at 0,-420,0 | 16 | -350,-450 -350,-400 -50,-350 -50,200 -500,250 -500,300 0,300 | 0.4 | Wood 100,60,20 |

The program rounds many of the points towards 0 by 1 or 2 units, so -400 is -399 in the file.

- **Kitchen** also has a Stool at -270,-600,0 270,-600,0 0,-600,-270 and 0,-600,270.
- **Lines of sight**, in Sight 100,0,0, are planes with two corners at each end: -240,-150,0 to 0,-10,0 and -240,-80,0 to 240,-80,0. They're in Kitchen in `lampshort` and `lampdeep`.
- **Floor**, in Floor 80,80,80, is a plane in Kitchen in `lampshade`: -700,-600,-500 -700,-600,1500 700,-600,1500 700,-600,-500.
- **Root**: in `lampshort` and `lampdeep` everything is at 0,0,0, which is the middle of the bulb. In `lampshade` everything was moved up by 130.
- **Lamp**: none in `lampshort`. At -350,700,-450 in `lampdeep`, and at -350,830,-450 in `lampshade`.
- **Viewer**: 0,0,-7000 in `lampshort`, 90,-32,-283 in `lampdeep`, 20,18,-4500 in `lampshade`. In `lampdeep` that's the eye of somebody on a stool, so most of the kitchen is behind the viewer or beside it. The file has 328 for -32.
- **Preview** of `lampdeep` is one flat colour for that reason. With the kitchen deleted it shows the inside of the shade.
- **Perspective** of `lampdeep`: the program doesn't cut off what's behind the viewer. Those points come out mirrored, and `lampdeep-persp.draw` has numbers of several hundred thousand. In `screen/lampdeep-persp.png` the long lines aren't where those numbers put them, so use only the shade, the bulb and the cord to compare.
- **Saved again** after opening, each of the three differs only in the zoom, which is -1 in place of 100.
- **Pictures**: made after opening the saved file in a fresh start of the program.
- **Left over**: after each colour's name there are a few letters of a longer name that we typed to clear the program's own bytes.
