# Test drawings made with Stereo CAD-3D 2.02 (by Tom Hudson, Antic Publishing), mono Atari ST

Each `.3D2` was saved with File > Save all. Each `.png` is the whole screen after the file was loaded again, after a restart
of the program and emulator (camera view, wireframe). Coordinates in units, from the reader. "shade 12" = fourth row from the
top of the shade list. Object names are as typed.

| File | Contents |
|---|---|
| CUBE.3D2 | one ready-made Cube `OBJ`, -6..6 on each axis, shade 12 |
| SHADE.3D2 | as CUBE but shade 4 (pair; the wireframe picture looks the same) |
| MOVED.3D2 | as CUBE but dragged in the Top view: x 15.17..27.17 |
| SCALED.3D2 | as CUBE, then Object Group Size 67 percent: -4.02..4.02 |
| ROTATED.3D2 | as CUBE, then Object Group Rotation, slider at 084 degrees, in the Top view |
| SPHERE1.3D2 | ready-made Sphere 1: 26 points, 48 faces |
| TORUS.3D2 | ready-made Torus: 512 points, 1024 faces (picture also shows the Top view) |
| WEDGE.3D2 | ready-made Wedge: 6 points, 8 faces |
| TWO.3D2 | two objects: cube `OBJ` and wedge `OBJ2`, both at the middle |
| EXTRUDE.3D2 | `LSHAPE`: an L drawn with 6 points in Extrude, 1 segment, Grid on |
| JOIN.3D2 | `SUB`: cube minus Sphere 1 (Join > Subtract), 76 points, 120 faces |
| JOIN.TXT | the program's object list of JOIN.3D2 |
| CUBE.PI3 | File > Save pic after a Super view of one cube (DEGAS, 640 x 400 mono). No picture of it reopened |
| ANIM | animation file: one cube, one frame recorded (Sequential Image). Not played back: the player isn't in the zip |

Made on a colour monitor (medium resolution):

| File | Contents |
|---|---|
| COLOR.3D2 | two objects at the middle: `red` (ready-made Sphere 1, lightest red) and `blue` (ready-made Wedge, a blue shade); 7 shades, red and blue. COLOR.png is it opened again after a restart |
| BASE14.3D2 | the same two objects with Colors > Customized (one ramp of 14 red shades) |
| LIGHT.3D2 | as BASE14, then light B switched on, light A dimmed from 7 to 4 and moved in the TOP box (pair) |
| VASE.3D2 | `vase`: a 6-point outline spun with 32 segments, 130 points, 256 faces (mono). VASE.png is it opened again after a restart |
| COLOR.PI1 | File > Save pic after a Super view of COLOR, DEGAS low resolution, 16 colours |

BASE14.png, LIGHT.png: the file opened again after a restart, Camera window solid (colour). The two pictures are identical: the changed lights made no difference in the Camera window. The files differ in six bytes, all in the first 32.
COLOR.PI1, CUBE.PI3, ANIM have no picture of them opened again.

- STOOL.3D2 (STOOL.png: the four views): the milking stool drawn in the film. Four objects, SEAT and LEG, LEG2, LEG3, spun with 32 segments; seat scaled as 12 in across; legs tilted 20 degrees, 120 degrees apart; two yellow shades. STOOL-reopened.png: the Super View after File > Load of the file in a fresh session (camera H 30, V 20, Z 150).
