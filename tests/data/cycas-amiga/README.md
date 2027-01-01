# CYCAS 1.78 Amiga original drawings

Made in the English 1.78 FFP build from a new drawing, in the full Amiga release. XY and Z below are metres unless otherwise specified. Coordinate listings are rounded to six decimal places. All native drawing pictures were taken after opening a copy in a fresh FS-UAE session. Pixel scaling from that session makes circles look tall on screen. The saved circle has equal radii and prints round.

## Native drawings

| File | Contents | Reopened |
|---|---|---|
| 00-empty.cyc | Empty project at the default drawing scale 1:100. No layer records or geometry. | Picture |
| 01-line.cyc | One black solid line on layer 0, from (−65.333333, −19.000000) to (−46.500000, −18.833333). | Picture |
| 02-circle.cyc | The same line plus a black solid circle at (−36.166667, −17.000000), radius 8. | Picture |
| 03-wall.cyc | Separate project with one solid red Wall-material wall. Opposite bounds (−65.833333, −20.500000, 0) and (−23.000000, −19.333333, 2.5). | Picture |
| 04-window.cyc | Same wall with one default window. The opening spans X −50.166667 to −49.156667, the full wall thickness and Z 1.00 to 2.26. | Picture |
| 05-layered.cyc | The same wall with window on layer 0. The computed hidden-line isometric view is 15 black line elements on active layer 1, named `LayerIsometry1`. | Picture |
| 06-text.cyc | The wall and window from 04 plus one left-aligned horizontal `WINDOW` text at (−52.446908, −17.343440), 5 mm on paper. | Picture |
| 07-dimension.cyc | 06 plus one horizontal four-witness dimension chain below the wall, through both ends and both window jambs. Witness Y = −20.5, chain Y = −22.223697, segment values about 15.666667, 1.01 and 26.156666. | Picture |
| 08-room.cyc | 07 plus rectangular room `01`, above the wall at XY bounds (−41.976538, −18.053296) and (−27.690694, −14.681481). Label gives room number, area and volume. Height 2.5, area factor 1.0. | Picture |
| 09-hatch.cyc | 08 plus one black filled rectangle using the default shadow pattern, at (−61.053908, −27.991274) to (−47.744115, −24.530728). | Picture |
| 10-cuboid.cyc | 09 plus a Default-material 3D cuboid at opposite bounds (−41.444146, −27.636347, 1.0) and (−31.062508, −24.175800, 4.5), 8 vertices and 6 faces. | Plan, isometry |

## Parts, symbols, settings and exchanges

| File | Contents | Reopened or rendered |
|---|---|---|
| 00-default.prefs | Project Preferences → Save, using the defaults. It matches the installed default preference data byte for byte. | Preferences reloaded |
| 02-circle.sym | Line and circle from 02, saved as a symbol with insertion origin at the circle centre. | Placed as a symbol |
| 05-isometry.part | Only the 15 projection lines on layer 1 from 05, saved using Save-Part. | Placed as a part |
| 02-circle.dxf | 2D DXF of 02. One LINE and one ARC from 0° to 360°, in centimetres. | Imported into CYCAS |
| 02-circle.eps | EPS of 02, one line and one circle, at drawing scale 1:100. | Ghostscript render |
| 02-circle.hpgl | Plot of 02 at 1:100 to disk, with default 0.0025 cm plotter resolution and a centre origin. Black pen, one line and one circle. | HP-GL geometry |
| 04-window-3d.dxf | 3D DXF of 04, 34 3DFACEs on material layer Wall, in centimetres, with origin at a wall corner. | CYCAS import, DXF geometry |
| 04-window-3d-flip.dxf | The same export using DXF-3D Flip-Y (Reflections). The 34 faces retain X and Z bounds and have reflected, translated Y. | CYCAS import, DXF geometry |
| 04-window.lwob | LightWave object from 04. Wall and square-edged opening, 18 points and 10 faces, using the Wall surface. | LWOB geometry |
| 04-window.rpl | Real3D macro from 04, with 10 polygons and Wall material. | RPL geometry |

The EPS, HP-GL, 3D DXF, LWOB and RPL pictures come from reading the exported bytes. The geometry previews for RPL and LWOB were rendered from the stored vertex lists without running the destination application. The DXF Flip-Y and part filenames were cleaned up on the host after saving, with the file contents preserved. Amiga emulator metadata sidecars were omitted.

The pump shed is the drawing from the CYCAS film. Its native project, exports and proof images are grouped together.

## Checks

The drawings in `checks/` have one of everything in rows, and come from oldcad. CYCAS opened each one and exported the EPS beside it.

- `signs`: openings, doors and windows with every sign, and doors with their leaf each way, first without a stop and then with one. Each wall is 3 m long with a 1.2 m opening. At the bottom is an 18 m line.
- `fonts`: every letter in the six fonts, 3.5 mm high. From the bottom they're Simpel, Freihand, Rund, SimpelProp, RundProp and Outline, which are 0 to 5 in the file.
- `dimensions`: chains with the styles 0 to 11 and the marks 0 to 3. The program only knows the styles up to 5, feet, and writes no figures for the others.

## Written by oldcad

The drawings in `written/` are from oldcad too. CYCAS opened each one and saved it again, as `-kept`. It keeps every value and all the settings, and leaves out layers that have nothing on them.

- `KINDS`: lines, curves, texts, areas, hatches and dimensions of every kind.
- `HOUSE`: walls with doors and windows, a room, a roof, and solids. It shows the layer `House`, and the roof is on the next one.
- `DOORS`: 36 doors in six walls at three angles, each drawn in both directions. Every wall has a door for each side with its hinge at each end, and a double one for each side.
- `ADDED`: the pump shed with a line, a text and a filled square.
