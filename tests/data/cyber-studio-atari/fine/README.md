# Finer test drawings, Stereo CAD-3D 2.02 (by Tom Hudson, Antic Publishing), mono Atari ST

58 drawings, made in the program (Hatari, mono ST, 4 MB, EmuTOS 1.4). One thing per file; `pair` is the file it differs from.
The first set is in `..`; nothing there is repeated on purpose.

- `NAME.3d2`: File > Save all (group-b-saved: Save group).
- `NAME.txt`: File > Object list > Disk of the same scene, the program's own numbers, three decimals. It has the current group only.
- `pictures/NAME.png`: the whole screen after a restart, the .3d2 loaded again (Camera, Top, Right, Front; wireframe,
  edges only). Each was taken after the list that the program wrote from the loaded file matched the file's points and faces.
- `*.xtr`, `*.spn`: outline templates (Extrude or Spin, File > Save Template). The outlines were typed in: a template with exact
  points was written by script, loaded with Load Template and saved again by the program.
- `anim-3frames`: film button > Sequential Image, three frames of the cube: as made, turned 30 degrees about z, turned back.
  Not played back (the player isn't in the program's archive).
- `config.cnf`: File > Save config (20 bytes).

Units are the program's own (a ready-made Cube is 12). Outline points are as in the templates: tenths of a unit from the
screen's centre, y downwards, so a point (x,y) gives x/10 and z = -y/10. Extrusions are 12 thick (y -6..6). Shade 8 is the
name box's middle row unless said otherwise.

Lights are saved in every drawing. A new scene has only A on, strength 7, 4, 3, height 50 -50 0, depth 0 50 -50, left-right
50 -50 0. File > New does not reset them, so these files carry others: the light drawings (as said); group-a-and-b,
group-b-saved (A moved, as light-a-moved-top); library-ngons, library-15-objects, merge-cube-letter, merge-name-conflict
(left-right 50 0 -50); font-letter-a-from-1.0, merge-letters-abc (the lights that came with the 1.0 file). The wireframe
pictures cannot show lights, shades or names, and scenes with the same edges look alike: the identical pictures
(the plain cube with its name, shade, light and scale pairs, ex-square and cube-wedge-deleted; cube-wedge, reshade-cube and
group-a-and-b; join-stamp and reshade-stamp; the two merge-cube-letter scenes) are so for that reason.

| File | Contents (exact numbers) | Pair of | Opened again |
|---|---|---|---|
| cube.3d2 | ready-made Cube `c`, 8 points, 12 faces, -6..6 on x, y, z, shade 8. The base for the cube pairs |  | yes |
| cube-shade1.3d2 | as cube, shade row 15 = shade 1 | cube | yes |
| cube-name-8chars.3d2 | as cube, name `ABCDEFGH` | cube | yes |
| cube-name-symbols.3d2 | as cube, name `A-1 b_2` | cube | yes |
| cube-size200.3d2 | Object Group Size 200 percent: -12..12 | cube | yes |
| cube-size50.3d2 | Size 50 percent: -3..3 | cube | yes |
| cube-size50x5.3d2 | Size 50 percent five times: -0.18..0.18 | cube | yes |
| cube-size600.3d2 | Size 200, 200, then 150 percent: -36..36 (a third 200 is refused, `outside the 3D "universe"`) | cube | yes |
| cube-rot-top30.3d2 | Object Group Rotation 30 degrees in the Top view (about z): x, y -8.19..8.19 | cube | yes |
| cube-rot-top-minus45.3d2 | Rotation -45 degrees in Top: x, y -8.48..8.48 | cube | yes |
| cube-rot-right30.3d2 | Rotation 30 degrees in the Right view (about x): y, z -8.19..8.19 | cube | yes |
| cube-rot-front30.3d2 | Rotation 30 degrees in the Front view (about y): x, z -8.19..8.19 | cube | yes |
| cube-moved-front.3d2 | dragged in the Front view: x and z changed | cube | yes |
| cube-moved-right.3d2 | dragged in the Right view: y 10.41..22.41, z 7.23..19.23 | cube | yes |
| cube-copy.3d2 | Shift+drag in the Front view, copy named `c2`: two cubes, c2 at x -21.88..-9.88, z -17.11..-5.11 | cube | yes |
| sphere2.3d2 | ready-made Sphere 2 `s2`: 114 points, 224 faces, -9..9 |  | yes |
| sphere3.3d2 | ready-made Sphere 3 `s3`: 482 points, 960 faces, -9..9 |  | yes |
| cube-wedge.3d2 | cube `c` shade 8 and ready-made Wedge `w` shade 13, both at the middle | cube | yes |
| cube-wedge-deleted.3d2 | cube-wedge, then Objects > Delete `w` | cube-wedge | yes |
| reshade-cube.3d2 | cube-wedge, then Colors > Recolor: `c` to the lightest row (shade 15) | cube-wedge | yes |
| cube-sphere.3d2 | cube `c` shade 8 and Sphere 1 `b` (26 points, 48 faces, -9..9) shade 13, not joined | cube | yes |
| join-add.3d2 | cube-sphere joined with Add into `u`: 102 points, 200 faces, shades 8 and 13 | cube-sphere | yes |
| join-and.3d2 | the same with And: 68 points, 132 faces | join-add | yes |
| join-stamp.3d2 | the same with Stamp: 76 points, 148 faces, two shades on one cube | join-add | yes |
| reshade-stamp.3d2 | join-stamp reshaded to the lightest row (after the warning about more than one shade): all faces shade 15 | join-stamp | yes |
| cube-bar.3d2 | cube `c` and a spun bar `bar` shade 13 (radius 3, z -10..10, 8 segments) | cube | yes |
| join-hole.3d2 | cube-bar with Subtract (`c` minus `bar`) into `h`: a square-section hole through, 44 points, 88 faces, hole walls shade 13 | cube-bar | yes |
| ex-square.3d2 | Extrude, outline (-60,-60) (60,-60) (60,60) (-60,60), 1 segment: `sq`, -6..6 |  | yes |
| ex-square-4seg.3d2 | as ex-square with 4 segments: 20 points, 36 faces | ex-square | yes |
| ex-square-offset.3d2 | outline x 40..160, y -120..0: x 4..16, z 0..12 | ex-square | yes |
| ex-square-negative.3d2 | outline x -150..-30, y 30..150: x -15..-3, z -15..-3 | ex-square | yes |
| ex-triangle.3d2 | outline (0,-100) (100,70) (-100,70): `tri`, 6 points, 8 faces |  | yes |
| ex-star.3d2 | five-point star, 10 outline points, concave: `star`, shade 13, 20 points, 36 faces |  | yes |
| ex-gear.3d2 | gear with 48 outline points, radii 150 and 110, 2 segments: `gear`, shade 4, 144 points, 284 faces |  | yes |
| spin-cone.3d2 | Spin, outline (0,-80) (64,48) (0,48), 32 segments: `cone`, radius 6.4, z -4.8..8, 34 points, 64 faces |  | yes |
| spin-cone-12seg.3d2 | as spin-cone, 12 segments: 14 points, 24 faces | spin-cone | yes |
| spin-cone-3seg.3d2 | as spin-cone, 3 segments: 5 points, 6 faces | spin-cone | yes |
| spin-ring.3d2 | Spin of a square (40,-20) (80,-20) (80,20) (40,20) that stays off the axis, 12 segments: `ring`, 48 points, 96 faces |  | yes |
| spin-cylinder.3d2 | Spin, outline (0,-60) (50,-60) (50,60) (0,60), 16 segments: `cyl`, radius 5, z -6..6, 34 points, 64 faces |  | yes |
| spin-cylinder-0to180.3d2 | the cylinder as Partial spin, 0 to 180 degrees: `half`, 36 points, 68 faces | spin-cylinder | yes |
| spin-cylinder-25pct.3d2 | Partial spin, 0 to 25 Percent: `part` | spin-cylinder-0to180 | yes |
| spin-cylinder-90to270.3d2 | Partial spin, 90 to 270 degrees: `part` | spin-cylinder-0to180 | yes |
| font-letter-a-from-1.0.3d2 | FONT_1/F1_A.3D (a version 1 file that comes with the program) loaded and saved as .3D2: letter `A`, 26 points |  | yes |
| merge-letters-abc.3d2 | the same, then File > Merge of the letters B and C: 3 objects | font-letter-a-from-1.0 | yes |
| merge-cube-letter.3d2 | cube, then Merge of the letter A | cube | yes |
| merge-name-conflict.3d2 | merge-cube-letter, Merge of A again; at `Object Name Conflict!` the new one was named `A2` | merge-cube-letter | yes |
| library-ngons.3d2 | PRIMITIV/N_GONS.3D (comes with the program) loaded and saved as .3D2: 4 objects |  | yes |
| library-15-objects.3d2 | library-ngons with CONEOIDS, CYLINDRS and TOROIDS merged: 15 objects | library-ngons | yes |
| mixed-scene.3d2 | cube-moved-right, with spin-ring, ex-star and join-hole merged: 4 objects |  | yes |
| light-b-on.3d2 | cube, light B switched on | cube | yes |
| light-c-on.3d2 | cube, light C on (B off again) | cube | yes |
| light-a-strength1.3d2 | cube, strength of A 1 instead of 7 | cube | yes |
| light-ambient5.3d2 | cube, AMBIENT 5 | cube | yes |
| light-a-moved-front.3d2 | cube, bulb A dragged in the FRONT box: height -10, left-right 11 (were 50, 50) | cube | yes |
| light-a-moved-top.3d2 | then bulb A dragged in the TOP box: depth -37, left-right -19 | light-a-moved-front | yes |
| cube-scale-2ft.3d2 | light-a-moved-front's scene, then Establish scale: `c`, HEIGHT 2 Ft. The file is byte for byte the same: the scale isn't saved | light-a-moved-front | yes |
| group-a-and-b.3d2 | cube `c` made in group A, wedge `w` made in group B, Save all. The .txt lists only `w`: Object list writes the current group (B) | cube-wedge | yes |
| group-b-saved.3d2 | the same scene, File > Save group with B current: only `w` | group-a-and-b | yes |

Picture of each: `pictures/` with the same name.

## Not here

- An empty drawing: Save all, Save group, Merge and Object list are grey while there are no objects.
- Colour drawings beyond `../COLOR`, `../BASE14`, `../LIGHT` (14 shades, Set colors, White/Black background, palette editor).
- A move by dragging in the Top view: the script could not get the program to pick the cube up there. Front and Right cover x, y, z.
- Stereo and Super view settings, CyberMate recording (needs CYBSMASH.ACC), printing. Pictures (PI3, PI1) are in `..`.
