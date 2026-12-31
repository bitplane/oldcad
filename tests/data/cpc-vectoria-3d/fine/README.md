# Test drawings made in Vectoria 3D 1.2 (by Marc Merzoug, 1987)

64 drawings, each two files: NAME.DT1 (objects, edges, scene) and NAME.DT2 (points). Six also as NAME.PRN, the bytes that `impri` sends to
an Epson-type printer. These two are all the program writes (no export, no other version). Format: `../../notes/format.md`.

Amstrad CPC 6128, CP/M Plus, in Caprice32 with the step-list patch (`new/film/tools/caprice32-film.patch`); scripts in
`notes/tools/make_set/` (`set.py` is every drawing as a list of commands). Each drawing: fresh start, fresh copy of the program disc, draw,
save. **All were loaded again after a fresh start**, and the pictures in `pictures/` are of that: NAME.png is the screen after loading
(it shows object 1), NAME-objN.png with object N chosen, NAME-scene.png the scene view (the current object, here object 2, is drawn at the
centre; the others at their saved places). NAME-print.png is the printout drawn by `notes/tools/escp.py`.

Coordinates are in the program's units. View angles are 45,45 unless said. `notes/tools/check_set.py .` compares every file with the
numbers below: no differences.

| file | what is in it | pair of | picture | opened |
|---|---|---|---|---|
| POINT | One point (20,-30,10). Stored as 1 point and 1 edge (0,0), from the point to itself |  | point.png | yes |
| LINE | polyg, 2 points: (-40,0,0) to (50,0,0) |  | line.png | yes |
| PLINE | polyg, open: X,Z (-40,-20) (-10,30) (20,-10) (50,20), Y=0; 3 edges |  | pline.png | yes |
| PCLOSE | polyg ending where it began: (-30,-20) (40,-20) (0,40) (-30,-20) in X,Z, Y=0. 4 points (the first twice), 3 edges |  | pclose.png | yes |
| RECT | Rectangle in the front view, corners X +-30, Z +-30, Y=0; 4 points, 4 edges |  | rect-print.png, rect.png | yes |
| RECTD | The same rectangle at Y=30 | RECT: the third coordinate | rectd.png | yes |
| RECTXY | Rectangle in the top view, X -30..40, Y -20..20, Z=0 | RECT: another plane | rectxy.png | yes |
| RECTYZ | Rectangle in the side view, Y +-30, Z +-30, X=0 | RECT: another plane | rectyz.png | yes |
| OFFGRID | polyg with pointer step 1: X,Z (-43,-27) (-11,38) (29,-5) (57,23), Y=7 | PLINE: not on the 10 grid | offgrid.png | yes |
| CIRCLE | ellip, front view, centre 0,0, both radii 40; 25 points 0.25 radian apart, 25 edges |  | circle-print.png, circle.png | yes |
| ELLIPSE | ellip, radii 60 (X) and 20 (Z) | CIRCLE: the radii | ellipse.png | yes |
| ELLXY | ellip in the top view, clicked at X=30 Y=-30, radii 20 and 10. **Stored with centre Y=+30** (program fault, see below) |  | ellxy.png | yes |
| ELLYZ | ellip in the side view, centre Y=20 Z=10, radii 30 (Y) and 15 (Z), X=0 |  | ellyz.png | yes |
| PRISM | Closed triangle (-20,-20) (40,-20) (-20,30) in X,Z at Y=-10, drawn out (eleva) to Y=30; 8 points, 10 edges |  | prism.png | yes |
| SURF | The PLINE line at Y=-20 drawn out to Y=20; 8 points, 10 edges | PLINE: eleva | surf.png | yes |
| CYLINDER | Circle radius 40, centre (0,30) (clicked at Y=-30), top view, drawn out to Z=30; 50 points, 75 edges |  | cylinder.png | yes |
| TWO | Two rectangles in one object: X -60..-20, Z -10..30 and X 20..60, Z 0..40 |  | two.png | yes |
| JOINT | The same two, the second made with joint: 4 more edges join the corners (12 edges) | TWO: joined | joint-print.png, joint.png | yes |
| ANNUL | TWO, then annul on the second rectangle: its 4 points stay, its edges are gone (8 points, 4 edges) | TWO: annul | annul.png | yes |
| ANNOPT | ANNUL, then optim. **Same bytes as ANNUL**: optim keeps unused points | ANNUL | annopt.png | yes |
| REV1 | revol of the 2-point profile X,Z (20,30) (40,-30): 4 steps over 90 degrees, turning towards -Y; 10 points, 13 edges |  | rev1.png | yes |
| REV2 | The same over 180 degrees | REV1: the angle | rev2.png | yes |
| REV3 | The same in 8 steps over 90 degrees; 18 points, 25 edges | REV1: the steps | rev3.png | yes |
| REVZ | The same in 4 steps over 0 degrees: the 5 profiles lie on each other; still 10 points, 13 edges | REV1: the angle | revz.png | yes |
| REVZOPT | REVZ, then optim: 2 points, 3 edges, two of them from a point to itself | REVZ: optim | revzopt.png | yes |
| CONE | revol of (0,40) (30,-20), 8 steps over 360: the apex is stored 9 times; 18 points, 25 edges |  | cone-print.png, cone.png | yes |
| MANY | revol of (10,70) (40,60) (50,40) (30,20) (20,0) (30,-20) (60,-50) (40,-70), 24 steps over 360: 200 points, 367 edges |  | many.png | yes |
| BASE | BASE (a triangular prism: triangle (10,10,10) (50,10,10) (10,10,40), closed, drawn out to Y=30; 8 points, 10 edges), view angles 45,45 |  | base-print.png, base.png | yes |
| TRX | BASE moved +30 along X (trans, 2 presses) | BASE | trx.png | yes |
| TRY | moved -45 along Y (3 presses of <-) | BASE | try.png | yes |
| TRZ | moved +15 along Z | BASE | trz.png | yes |
| FAR | moved +900 along X (60 presses); off the front and top views | BASE | far.png | yes |
| ROTX | turned +10 degrees about the X axis | BASE | rotx.png | yes |
| ROTY | turned -30 about Y: x=10 cos30-10 sin30 at the first point (3.66, 10, 13.66) | BASE | roty.png | yes |
| ROTZ | turned +90 about Z: (x,y) becomes (-y,x) | BASE | rotz.png | yes |
| ELASTX | stretched along X by 1.44 (elast, 2 presses of 1.2) | BASE | elastx.png | yes |
| ELASTY | Y divided by 1.2 | BASE | elasty.png | yes |
| ELASTZ | Z times 1.728 | BASE | elastz.png | yes |
| BIG | X times 1.2^30 = 237.4: X 2373.76 to 11868.8 | BASE | big.png | yes |
| TINY | X divided by 1.2^40 = 1469.8: X 0.0068 to 0.034 | BASE | tiny.png | yes |
| ZOOM | zoom, 2 presses: **all coordinates times 1.44** | BASE | zoom.png | yes |
| ZOOMBIG | zoom, 20 presses: times 1.2^20 = 38.34; off all the views | BASE | zoombig.png | yes |
| FLIPX | flipX: x negated | BASE | flipx.png | yes |
| FLIPY | flipY: y negated | BASE | flipy.png | yes |
| FLIPZ | flipZ: z negated | BASE | flipz.png | yes |
| FLIPXY | fl.XY: X and Y exchanged | BASE | flipxy.png | yes |
| FLIPXZ | fl.XZ: X and Z exchanged | BASE | flipxz.png | yes |
| FLIPYZ | fl.YZ: Y and Z exchanged | BASE | flipyz.png | yes |
| OBSH | obser horiz set to 90 | BASE: view angle | obsh.png | yes |
| OBSV | obser verti set to 70 | BASE: view angle | obsv.png | yes |
| OBSN | obser horiz set to -45 | BASE: view angle | obsn.png | yes |
| PERSP | obser persp. **Same bytes as BASE**: perspective is not saved | BASE | persp.png | yes |
| DESTR | BASE, then destr, then the RECT rectangle. **Same bytes as RECT**: nothing is left over | RECT | destr.png | yes |
| OBJ2 | Only object 2 used: a circle radius 20. Object 1 is empty, so the views are empty after loading |  | obj2-obj2.png, obj2.png | yes |
| OBJEFF | RECT as object 1, the circle as object 2, then objet effac on object 1. **Same bytes as OBJ2** | OBJ2 | objeff-obj2.png, objeff.png | yes |
| TWOOBJ | Object 1 the RECT rectangle, object 2 a circle radius 20 (saved while object 2 was current) |  | twoobj-obj2.png, twoobj.png | yes |
| OBJ5 | The circle as object 5 | TWOOBJ: the object number | obj5-obj5.png, obj5.png | yes |
| OBJFORTY | The circle as object 40, the last | TWOOBJ: the object number | objforty-obj40.png, objforty.png | yes |
| COPY2 | RECT copied to object 2 (objet copie) |  | copy2-obj2.png, copy2.png | yes |
| COPYFLIP | BASE copied to object 2, then flipX on object 2 only | BASE | copyflip-obj2.png, copyflip.png | yes |
| COPYMOVE | RECT copied to object 2; object 2 flipped in X and moved +60 | COPY2 | copymove-obj2.png, copymove.png | yes |
| SCENE1 | RECT, placed in the scene 60 right and 20 up of its centre start: saved position (206,325) | RECT: scene position | scene1-scene.png, scene1.png | yes |
| SCENE2 | Placed 50 left and 30 down: (96,275) | SCENE1: the position | scene2-scene.png, scene2.png | yes |
| SCENE3 | Object 1 RECT at (126,305), object 2 a circle radius 30 at (346,205) |  | scene3-obj2.png, scene3-print.png, scene3-scene.png, scene3.png | yes |

Printouts: RECT, CIRCLE, CONE, JOINT, BASE (the four views) and SCENE3 (the scene view).

## Things seen while making them
- **Top-view ellipses:** while drawing, the top view shows the ellipse where you clicked; the saved centre has Y with the opposite sign,
  which shows after loading (ELLXY, CYLINDER).
- **The digit 0 cannot be typed in a file name** (it jumps to `fin`): `a0b1c2d3` was saved as `AB1C2D3`.
- An empty object is not saved: no file is written (tried with a fresh start, and after `annul` of the only shape).
- Pictures alike although the files differ: REVZ/REVZOPT (points lie on each other), ANNUL/ANNOPT; BIG/FAR (off the front and top views);
  the files that show only the rectangle as object 1.

## Not here, and why
- An edge made or erased with `outil` > `arete`: the program never accepted a start point (tried with Return, OK and the arrows).
- `scene` > `effac` and `objet`: they went into a confirmation prompt and an impossible object number; not worked out.
- Real colours, line styles, text, dimensions, layers: the program has none.
- The supplied SCEPTRE, SIGLE and VASE are not copied; the reader reads all three.
