# ProtoCAD 3D: one thing per drawing

Drawn for these tests in ProtoCAD 3D 2.0 (Trius, 1994, the unregistered shareware copy) in DOSBox-X. The program saved every `.pcf`, and wrote the `.dxf`, `.pov`, `.plt`, `.pcx` and `.tga` files itself. Only the file names were changed to small letters. They add to the drawings in `testdata/` of this program.

`screen/NAME.png` is the drawing area after a restart and File, Load, in the view saved in the file. `NAME-iso.png` is the same from an angle with all of it in view (for drawings that are flat in another plane, or deep). `lbig`, `i3dv`, `ihpgl`, `iwave`, `idxf` and `patch3` were shown with Image, All.

Some front pictures are rightly empty: `nil`, `boxerase` (no objects), `arctyped` (four equal points), `lhide` (hidden layer) and `lneg` (off the screen, see `lneg-iso`). The text of `txttop`, `txtrgt` and `txtback` doesn't show in the front picture either: see their `-iso` pictures.

Numbers are in the units the program shows (millimetres with one decimal unless said otherwise). X goes right, Y up, Z away from the viewer in the front view. The `.pcf` holds them times 1000.

Two things to know when comparing pairs:

- The last position used (offset 134) and, after a change of view, the origin and zoom also differ.
- The current layer (offset 1204) is written but File, Load doesn't read it back.

## Settings: each differs from `base` in the one thing named

`nil` is an empty drawing. `base` is one line on layer 1 from 100,100,0 to 200,100,0.

| File | Changed |
|---|---|
| `ongrid`, `onsnap`, `onatt`, `onortho` | grid, snap, attach, ortho switched on |
| `gridx` | grid X 20 (from 10) |
| `snapx` | snap X 2 (from 5) |
| `amb50` | ambient light 50 (from 20) |
| `linv` | Lighting, Invert: the light goes from 1000,1000,-1000 to -1000,-1000,1000 |
| `lightx` | light X 500 |
| `fsolid`, `fblack`, `fhalf`, `fwire`, `funi` | Facets: Solid, Black, Half Tone, Wire Only, Uni-Side (from Dithered) |
| `edgec`, `edgew`, `edgeb` | Edge: Color, White, Black (from None) |
| `shaded`, `shadeda` | shaded once, in mode E (16 colours) and mode A (256 colours). The two come out the same |
| `unm`, `uin`, `uft` | unit metre, inch, feet |
| `fix0`, `fix3` | 0 and 3 decimals |
| `lname` | layer 1 named WALLS |
| `lhide`, `lprot` | layer 1 hidden, protected |
| `lcolor` | blue of layer 1's colour set to 194: 255,0,194 |
| `cur2`, `cur32` | current layer 2, 32 |
| `txth`, `txtw`, `txta` | text height 30, width 10, angle 45 (no text in the drawing) |
| `zhalf`, `zdouble`, `zpan` | Image: Half, Double, Pan from 100,100 to 150,130 |
| `camr`, `camy`, `camt`, `camv`, `camd` | view panel R 20, Y 60, T 5, V 30, D 3 |

`r3base` is one line from 100,100,0 to 200,150,80. `r3right`, `r3top`, `r3back`, `r3left`, `r3und`, `r3iso` and `r3persp` are the same drawing saved in that view.

## One object

All on layer 1 unless said. Typed positions.

| File | What |
|---|---|
| `lay2`, `lay32` | the line of `base`, on layer 2 and layer 32 |
| `lbig` | line 0,100,0 to 100000,100,0 |
| `lneg` | line -100,-100,-100 to -200,-100,-100 |
| `box` | box 100,100 to 200,200 |
| `boxtop` | box drawn in the top view, 100,0,100 to 200,0,200 |
| `circle` | centre 200,200, radius 50 |
| `circtop`, `circrgt` | the same circle drawn in the top view (centre 200,0,200) and right view (centre 0,200,200) |
| `arc` | by mouse: centre 200,200, start 250,200, end near 200,250, clockwise |
| `arctyped` | centre 200,200, start 250,200 and end 200,250 all typed: the program stores four equal points, 250,200 |
| `poly3` | triangle, centre 200,200, corner 250,200 |
| `bezier` | ends 100,100 and 300,100, pulled by 200,250 |
| `spline` | 100,100 150,200 200,100 250,200 |
| `splclose` | spline 100,100 200,100 200,200 100,200 100,100 |
| `openpl`, `closepl` | joined line 100,100 200,100 200,200, open and closed |
| `hello` | the text `Hello` at 100,100, height 20, width 15 |
| `txttop`, `txtrgt`, `txtback` | `Hello` typed in the top view (at 100,0,100), right view (0,100,100) and back view (100,100,0). The angles of `txtback` are rubbish, see the notes |
| `txtrotx`, `txtroty`, `txtrotz` | `hello` turned 30 degrees about X, Y, Z round 100,100,0 |
| `mesh` | corners 100,100,0 300,100,20 300,200,0 100,200,30, divisions 2 by 3 |
| `sphere`, `hemi` | centre 200,200, radius 50 |
| `cone`, `prism` | centre 200,200, radius 50, length 100 in Z |
| `block` | 100,100,0 to 200,200,100 |
| `tetra` | centre 200,200, point 250,200 |

## Pairs made with Edit and Surf

| File | From | What was done |
|---|---|---|
| `boxexpl` | `box` | Explode |
| `boxnorm` | `box` | Normal |
| `boxcopy` | `box` | Copy by 150 in X |
| `boxmove` | `box` | Move by 50 in X |
| `boxrot` | `box` | Rotate 30 about Z round 150,150 |
| `boxscale` | `box` | Scale X 2 from 100,100 |
| `boxflip`, `boxmirr` | `box` | Flip and Mirror at the upright line X 250 |
| `boxerase` | `box` | Erase (no objects left) |
| `boxlmove` | `box` | Layer Move to layer 5 |
| `array` | `box` | Array, linear, Total 2, from 100,100 to 220,100 |
| `xtr` | `box` | Xtrude from 100,100,0 to 100,100,50, one step, no twist |
| `boxes` | `box` | a second box 130,130 to 170,170 |
| `group`, `bind` | `boxes` | Group, Bind |
| `frag` | `group` | Fragment |
| `twoline`, `join` | | lines 100,100 to 200,100 to 200,200, before and after Join |
| `profile` | | joined line 100,100 150,100 150,200 |
| `rev360`, `rev90` | `profile` | Revolve round the upright axis at X 50, Divide 3, Total 360 and 90 |
| `edge3`, `patch3` | | three joined lines, before and after Patch: (100,100,0 200,80,0 300,100,0), (300,100,0 270,200,40 200,300,0), (200,300,0 130,200,0 100,100,0) |

## Imports

The input files are ours, written by hand.

| File | Input | What came in |
|---|---|---|
| `ivalue` | `i1.prn`: 100,100,0 200,100,0 200,200,50 | one open outline (type 2) with those points |
| `i3dv` | `i2.3dv`: points 100,100,0 200,100,0 200,200,50 | two lines, 0,0,0 to 20,10,0 to 20,20,5. Not the typed numbers: we haven't worked out why |
| `ihpgl` | `i3.plt`: a square of 4000 plotter units | type 2, 400 each way |
| `idxf` | `i4.dxf`: LINE 10,10,0 to 20,10,0; 3DFACE 10,12,0 20,12,0 20,18,0 10,18,0; CIRCLE at 30,15 radius 5 | numbers times 10, the file's Y as Z. The line came in at 100,0,0 to 200,0,0, the face (type 29, 4 corners) at Z 120 and 180 |
| `iwave` | `i5.obj`: triangle 10,10,0 20,10,0 15,18,0 | type 29, times 10 |

## Other files

- `*.dxf`, `*.pov`: File, Xtract of `box`, `circtop`, `xtr`, `bind`, `lay32`, `r3base`, `txttop`, `idxf`, `patch3`.
- `*.plt`: HPGL plots of `box`, `circle`, `hello`, `bezier`, `spline`, `txtrotz`.
- `xtr.pcx`, `xtr.tga`: File, Xtract, PCX and TGA of `xtr` seen at an angle.
