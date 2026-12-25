# CAD-3D 1.0 test drawings

These were all drawn for these tests, in CAD-3D 1.0 (Atari ST, 1986) in an emulator, with the free EmuTOS in place of Atari's system. The program saved every file itself. Only the file names were changed, to small letters, and the ending of `flange.raw`.

- `*.3d`: the drawings, in the format of version 1. Version 2 of the program writes another one under the same ending.
- `*.ani`: animations of two pictures each, from `two.3d`.
- `flange.pi1`, `flange.neo`, `flange.raw`, `flange.pi3`: full-screen pictures of `flange.3d`. In order: DEGAS colour, NEOchrome, C.O.L.R. Object Editor (only the screen, no colours), DEGAS black and white. The first three hold the same picture.
- `printed/two.txt`: what File > Printout sent to the printer for `two.3d`.
- `screen/NAME.png`: the program's four windows with the drawing open, in black and white. Camera at the top left, then top, right and front.
- `screen/NAME-view.png`: a full-screen picture in colour for some of them. The dots are twice as wide and high as the program's.
- `screen/flange-pi1.png` and `flange-pi3.png`: the two picture files, turned into PNG by our own script.
- `screen/shades-7.png`, `shades-14.png`: `shades.3d` from above, with 7 and with 14 shades.

After a restart of the program every `.3d` was opened and saved again. All came out the same, byte for byte. The animations played in the player that comes with the program. The listings of `two` and `flange` have the same points and triangles as the files. There are no paths or names of people in the files. After a short object name there's leftover text of earlier object names.

The program shows no unit. In its drawing tools 10 dots are 1 unit. X goes right and Y up in the top view, and Z comes towards the viewer. The front view has X to the right and Z up, the right view Y to the right and Z up.

## Notes on the format

Everything is big-endian.

| Offset | What |
|---|---|
| 0 | `==` |
| 2 | number of objects, 16 bits like everything up to 34 |
| 4 | lights A, B, C: 1 on, 0 off |
| 10 | their strength, 0 to 7 |
| 16 | their height: 0 top, 1 centre, 2 bottom |
| 22 | their depth: 0 front, 1 centre, 2 back |
| 28 | their side: 0 left, 1 centre, 2 right |
| 34 | the objects |

Each object is a name of 9 bytes that ends with a zero, the number of points (16 bits), all X, all Y, all Z (4 bytes each), the number of triangles (16 bits), then 8 bytes for each triangle: three point numbers from 0, a byte for the sides, a byte for the colour.

Things that are easy to get wrong:

- The name has an odd length, so objects and numbers can start at odd places.
- Coordinates are in Motorola's fast floating point: 24 bits of fraction, then the sign in bit 7 and the exponent plus 64. Zero is all zeros.
- All X come first, then all Y, then all Z. Version 2 keeps the three of a point together, as whole hundredths.
- Sides: 4 for first to second point, 2 for second to third, 1 for third to first. A side without its bit is hidden when the program shows only edges.
- Colour: 1 to 7 is colour 1 in its shades, 8 to 14 colour 2. It's the brightest that the face can get. Which colours they are isn't in the file. The program starts with red and blue.
- With 14 shades, colour 1 uses every second one, 2 to 14, and colour 2 uses 8 to 14.
- Triangles go anticlockwise, as seen from outside.
- Camera, view, light from all sides, outlines for spinning and extruding, and how a solid was made aren't in the file.

The lights are A on, B and C off, with strengths 7, 4, 3 and places A top, centre, right; B bottom, back, centre; C centre, front, left, unless it says otherwise.

## The whole drawing

**`flange.3d`**: a pipe flange with a neck and four bolt holes, one object FLANGE, 300 points and 612 triangles. `flange0.3d` is the same before the holes were cut, with five objects:

- FLANGE, colour 1 shade 7, spun in 24 segments from these points, as distance from the middle and Z: 4.8,7.2; 7.2,7.2; 8,0; 16,0; 16,-4; 4.8,-4.
- BOLT1 to BOLT4, colour 2 shade 5, Z -6 to 6, eight-sided, with their centres at 12,0; 0,12; -12,0; 0,-12. BOLT1 has the corners 13.6,0.8; 13.6,-0.8; 12.8,-1.6; 11.2,-1.6; 10.4,-0.8; 10.4,0.8; 11.2,1.6; 12.8,1.6.

The bolts were subtracted in the order 1, 4, 2, 3. The walls of the holes keep the bolts' colour. The solid isn't quite closed: 12 of its sides have no partner that runs the other way, because the program rounds to hundredths after each cut.

## Before and after a cut

**`knob0.3d`, `knob1.3d`, `knob.3d`**: a wooden knob on a pan lid. It was drawn to see how much wood is left round the screw, first drilled and then sawn in half. The same solids are there before and after each subtraction. 0.8 units stand for 1 mm.

- `knob0`: the five solids KNOB, DRILL, LID, SCREW and SAW, before any cut.
- `knob1`: DRILL was subtracted from KNOB, which gave HOLED. LID, SCREW and SAW are the same, byte for byte apart from leftover text after the names.
- `knob`: SAW was subtracted from HOLED, which gave HALF. Then Home moved everything 6.4 up and 0.01 to the left. LID and SCREW are otherwise the same.

Outlines of the spun solids, as distance from the axis and Z:

| Object | Segments | Colour, shade | Outline |
|---|---|---|---|
| KNOB | 16 | 1, 4 | 0,11.2; 5.6,10.4; 10.4,7.2; 12.8,4; 12,0.8; 8.8,-0.8; 6.4,-2.4; 6.4,-8; 8,-9.6; 8,-11.2; 0,-11.2 |
| DRILL | 8 | 1, 3 | 0,4.8; 1.6,4.8; 1.6,-12.8; 0,-12.8 |
| LID | 24 | 2, 6 | 0,-11.2; 8,-11.2; 22.4,-12.8; 35.2,-17.6; 44.8,-19.2; 44.8,-24; 41.6,-24; 41.6,-20.8; 33.6,-19.2; 20.8,-14.4; 8,-12.8; 0,-12.8 |
| SCREW | 8 | 2, 7 | 0,3.2; 1.2,0.8; 1.2,-11.2; 1.2,-12.8; 3.2,-12.8; 3.2,-14.4; 0,-14.4 |

SAW is a block, colour 1 shade 7: X 1 to 16, Y -16 to 16, Z -12 to 12. LID and SAW were drawn at half this size and then scaled to 200 percent.

| Object | Points | Triangles | Volume | Sides without a partner |
|---|---|---|---|---|
| KNOB | 146 | 288 | 5582.8 | 0 |
| DRILL | 18 | 32 | 126.4 | 0 |
| HOLED | 179 | 354 | 5468.2 | 0 |
| HALF | 164 | 321 | 3072.2 | 5 |
| LID | 242 | 480 | 15122.9 | 0 |
| SCREW | 42 | 80 | 104.0 | 0 |
| SAW | 8 | 12 | 11520 | 0 |

These come from the files. The hole can be worked out by hand. It's an eight-sided prism with a radius of 1.6, from Z -11.2 to 4.8. That's 4 x 1.6 x 1.6 x sin 45 = 7.24 for the area, times 16 = 115.9. With the corners rounded to hundredths, as in the file, it's 7.18 x 16 = 114.9. HOLED has 114.6 less than KNOB. The rest of the difference comes from rounding after the cut.

HALF has a crack in the sawn face, up to 0.03 high. A thin triangle was left out there, along the top of the hole on the side of negative Y.

A cut face has the colour of the solid that cut it, so the walls of the hole have shade 3 (41 triangles in HOLED, 40 in HALF) and the sawn face has shade 7 (52 triangles).

In the `-view` pictures colour 1 is set to yellow and colour 2 to white. `knob0-view.png` shows all five solids at once. They overlap, so the program paints them wrongly in places. In `knob1-view.png` SAW is hidden. Saving `knob` on the colour screen, after the colours were picked, gave the same bytes as in black and white.

## One thing at a time

**The same L-shaped block**, one object, colour 1 shade 7. Its outline is -8,9.6; -1.6,9.6; -1.6,-3.2; 11.2,-3.2; 11.2,-8; -8,-8, and Z is -6 to 6.

| File | What |
|---|---|
| `lshape` | as drawn, name LONE, 1 segment |
| `lright90` | then turned 90 degrees clockwise in the right view |
| `lfront30` | `lright90` turned 30 degrees clockwise in the front view |
| `lseg3` | the same L with 3 segments, name LTWO |
| `lgroup90` | `lseg3` turned 90 degrees clockwise in the top view, round its own middle |
| `luniv90` | the L with 1 segment, name LTHR, turned 90 degrees clockwise in the top view, round 0,0,0 |

**Spun**, colour 1 shade 7, outline as distance and Z:

| File | What |
|---|---|
| `spin12` | VASE, 12 segments: 0,9.6; 2.4,9.6; 2.4,0; 6.4,-4.8; 6.4,-8; 0,-8. It touches the axis at both ends |
| `ring16` | RING, 16 segments: 8,4; 12,2.4; 12,-0.8; 8,-2.4 |
| `cuff16` | CUFF, the same as RING without Connect. So it has no inner wall, and it's open there |

**Two blocks**, and what was done with them:

| File | What |
|---|---|
| `two` | BLUE, colour 1 shade 7: X -6.4 to 6.4, Y -6.4 to 5.6, Z -6 to 6. CORNER, colour 2 shade 5, 3 segments: X 0 to 10.4, Y 1.6 to 12, Z -6 to 6. In spite of its name BLUE is red on the screen |
| `reshade` | CORNER changed to colour 1 shade 2 |
| `dragv`, `dragh` | BLUE dragged up in the top view with Vertical on, and to the right in the front view with Horizontal on |
| `home` | `dragh` after Home, which puts the middle of all at 0,0,0 |
| `joinadd` | BLUE + CORNER |
| `joinsub`, `joinbus` | BLUE - CORNER, CORNER - BLUE |
| `joinand` | what both have in common |
| `joinsta` | CORNER stamped on BLUE |

`joinsub` and `joinbus` have a skin 0.01 thick at the bottom, where both blocks end in the same plane. You can see it in `screen/joinsub-view.png`. `joinsta` has 3 sides without a partner.

**Lights**, all with the blocks of `two`:

| File | What differs from `two` |
|---|---|
| `lightc` | C on |
| `lightbc` | B and C on |
| `lighta3` | A has strength 3 |
| `lightab` | A at the bottom |
| `lightal` | A at the left |
| `lightak` | A at the back |
| `lights` | all on. A 5, centre, back, left. B 6, top, centre, right. C 2, bottom, back, right |

**The rest:**

| File | What |
|---|---|
| `shades` | 14 posts of 2.4 by 2.4, Z -6 to 6, the first with 3 segments. C1SHADE1 to 7 start at X -16, -12 and so on to 8, Y 4, in colour 1. C2SHADE1 to 7 at Y -6.4, in colour 2 |
| `twenty` | the same and six more at Y -12, EXTRA15 to EXTRA20. 20 objects is the most that it takes |
| `names` | six posts called `A`, `small`, `two w`, `a-b_c.1`, `12345678` and `(x&y)#`, X -12, -8 and so on, Y 0 |
| `apart` | a block and a post that don't touch, joined to one object. The second one was moved by 0.005 in each direction |
| `solids` | the six ready-made ones, dragged apart: Sphere 1 (colour 1 shade 7), Sphere 2 (1, 6), Cube (1, 5), Wedge (2, 4), Torus (2, 7), Sphere 3 (2, 3) |
| `edge447` | one block of 89.4 by 44.7 by 17.88. The space goes from -45 to 45 |
| `edgedrag` | the same, dragged past the edge to X -48.03 |

**Animations**, two pictures each of `two`, with the camera 50 degrees further round in the second: `wire`, `hidden`, `solid` and `outlined` for the 320 x 200 colour screen, with the four ways of drawing. In `mono`, for the black and white screen, drawn as solids, the camera went round by 90 degrees. The files hold flat triangles in screen dots.
