# CAD-M test drawings (C64)

Our own drawings, made in CAD-M by Mike Milroy (Loadstar #64, (C) 1989) in VICE x64sc on 29 Dec 2026.
`NAME.seq` is the SEQ display file as CAD-M saved it (the only format it writes), extracted with c1541.
`NAME.png` is that file loaded again after a restart (front view; a loaded drawing has no world box).
`cadm-tests.d64` holds all of them for loading in CAD-M. Coordinates are X right, Y up, Z to the viewer.
Solid lines: the polygon faces the viewer; dotted: it faces away. Layout: `../notes/format.md`.
Coordinates were typed with COORDS. A loaded drawing shows without the world box.

`tri`: triangle A(-4000,-2000,0), B(4000,-2000,0), C(0,4000,0), entered A,B,C; colour 1; flag 63. The base of the pairs.

| file | differs from `tri` in |
|---|---|
| abface | face turned away with `ABFACE` (flag 43, dotted); saved under this name from a loaded copy |
| col3 | drawn with `COL 3` as the active colour (flag e3, light red). Only the flag byte and name differ from `tri` |
| tnotes | as abface, plus NOTES `TEST TRIANGLE 123` |
| tset | as tnotes, plus range 67584 and decimal point XXX.XX (points unchanged) |
| tcol | as tnotes, plus colour 1 changed from white to brown (colour table, not the polygon) |
| tri-z | point C moved (MOVE 1) to (0,4000,3000) |
| tri-dup | two polygons: the triangle and a DUPLCT of it dragged to Z=4000 |
| tri-add | ADDPNT after C: fourth point (-4000,4000,0); came out facing away (flag 44) |
| tri-grow | GROW around C: A(-4586,-2879,0), B(4586,-2879,0), C unchanged |
| tri-tip | TIP +30 degrees about C: A(-6462,804,0), B(465,-3195,0) (turns in the screen plane) |
| tri-cw | another triangle, clockwise: (0,0,0), (4000,-2000,0), (-4000,-2000,0); normal +Z, flag 43, solid |
| tri-f0 | nothing but the name: saved after F0COOR at (1000,2000,3000), PERS 0 and view LEFT |
| colch | colour changed to 2 with COLCHG (flag a3, yellow). Only the flag byte and name differ from `tri` |
| face2b | `ABFACE`, then `2 FACE`: two-faced (flag 53), solid from front and back |
| strtch | STRTCH about C, wider and taller: A(-4948,-2575,0), B(4948,-2575,0), C unchanged |

| file | contents |
|---|---|
| line2 | one 2-point polygon (-4000,0,0) to (4000,0,0) |
| square | BOX: (2000,-2000,0), (2000,2000,0), (-2000,2000,0), (-2000,-2000,0) |
| circle | CIRCLE at 0,0,0, size 2880: 16 points, radius 1440 |
| merged | `circle` with `line2` MERGEd: 2 polygons |
| box3d | CUBE of that square, the new end moved by (4000,4000,4000): a slanted box, 6 polygons |

| delp | BOX from (-2000,-2000) to (2000,2000), then DELPNT on the last point: 3 points (-2000,-2000,0), (2000,-2000,0), (2000,2000,0) |
| cube4 | BOX 4000 x 2000 from (-2000,-2000,0), then CUBE with the new end at Z=4000: a right-angled box of 6 polygons (flags 44, the far end 64) |

Each file carries its own name (upper case). No other text is in them.

`tank`: the drawing made in the film (`../film`), saved there with `DISC`, `SAVE`: a farmhouse and a water tank on legs, 51
polygons. Range 16896 and XX.XXX were set in MENU #3 before drawing; 1.000 was read as one foot, which is 500 units in the
file. Feet, as X / Y / Z: house X -15.5 to -3.5, Y -14 to eaves +1 and ridge +6, Z +8 to -8 (7 polygons, colour 1, white);
upstairs window on its front, X -11.5 to -7.5, Y -5 to -1; stand (6, colour 2, yellow) 10 x 10 at Y -14 (X 2 to 12, Z -5 to
5), tapering to 7 x 7 at Y 6; tank (18, colour 3, light red) a 16-sided drum 8.2 across round X 7, Y 6 to 12; lid (18,
yellow) 9.2 across at Y 12, closing to 0.7 across at Y 15; pipe (1, two-faced, light red) from the tank bottom 7,6,0 down to
Y -14, along to X -5 and up to the tap at -5,-3,0, and back over the same points.
