# PV Elite test vessels

We made all of these for this purpose, in the demo of PV Elite, version 1.0 of 1995. **They're made up to test a file format, and aren't designs for real pressure vessels.** There are no names in them.

`.PVI` is the only format that holds a vessel. The program has no DXF or other drawing export, only pictures and reports. Every file was opened in it again afterwards.

The numbers in a file are always feet, inches, pounds and degrees Fahrenheit, also in the two that were saved with other units on the screen.

The numbers were chosen to be easy to tell apart. None come from the program's own samples.

Unless it says otherwise: the wall is 0.5 inch, the material SA516-70, both seam efficiencies 1, the wind multiplier 1.2, no corrosion allowance, no pressures or temperatures. Joints are numbered 10, 20, 30 from the bottom, or from the left. "Elli" is an elliptical head with factor 2 and a straight edge of 0.25 ft. A shell of 48 x 8 is 48 inches inside and 8 ft long.

A detail's distance is counted from the lower (left) joint of the part it's on.

## The column from the film

`COLUMN` is the drawing made in the film about this program. A still column stands on a skirt and goes up through a roof 14 ft above the floor. **It's no design.** The sizes were picked so that the readings come out clean, and nobody has worked out whether such a column would hold.

Six parts, from the bottom. Material SA516-70, wall 0.25 in, no corrosion allowance, no pressures or temperatures typed.

| Joints | Part | Inside, in | Length, ft | On the ruler, ft |
|---|---|---|---|---|
| 10 to 20 | skirt, 36 at the foot too, base ring 36 to 43.2 and 5 thick | 36 | 4 | 0 to 4 |
| 20 to 30 | elliptical head, factor 2, curve downwards | 36 | 0.25 | 4 to 4.25, curve down to 3.25 |
| 30 to 40 | shell | 36 | 7 | 4.25 to 11.25 |
| 40 to 50 | cone, own length 18 in | 36 to 24 | 1.5 | 11.25 to 12.75 |
| 50 to 60 | shell | 24 | 5.5 | 12.75 to 18.25 |
| 60 to 70 | elliptical head, factor 2, curve upwards | 24 | 0.25 | 18.25 to 18.5, curve up to 19 |

| Detail | On joint | Distance | The rest |
|---|---|---|---|
| nozzle IN | 30 | 3.5 ft | 3 in, 180 degrees |
| nozzle OUT | 30 | 0.75 ft | 4 in, 0 degrees |
| TRAYS | 30 | 1 ft | 6, 12 in apart |
| PLATFORM | 50 | 2.25 ft, so 15 ft on the ruler | 0 to 180 degrees, 300 sq in, 400 lb |
| insulation WRAP | 50 | 0 ft | 5.5 ft high, 2 in thick, 8 lb a cubic foot |
| nozzle TOP | 60 | 0 in from the middle | 4 in, 0 degrees |

The nozzles are SCH 10, class 150, grade GR 1.1, which is what the form fills in. At the roof the column is 24 in inside, plus two walls of 0.25 and two layers of insulation of 2, so 28.5 in. The picture shows 28, because the program doesn't draw walls.

`reports/COLUMN.LIS` has all the results the demo gives for it. They mean nothing for this column: the demo calculates with a wall of 0.5375 in, 22.5 psi inside and 12.25 psi outside, whatever was typed. `COLUMN.PVI` keeps the typed values.

## Shells and heads

| File | Parts, from the bottom or the left |
|---|---|
| `CYLSTAND` | standing: elli 30, shell 30 x 5, torispherical head (crown 30, knuckle 1.8, straight 0.25 ft) |
| `CYLLYING` | the same, lying |
| `HEADELLI` | elli 40, shell 40 x 3, elliptical head with factor 3 |
| `HEADTORI` | torispherical head (crown 40, knuckle 2.4), shell 40 x 3, torispherical head (crown 36, knuckle 6) |
| `HEADHEMI` | half sphere 40 with 0.25 ft straight, shell 40 x 3, half sphere with 1 ft straight |
| `CONES` | elli 48, shell 48 x 4, cone 48 to 24 in 3 ft, shell 24 x 4, cone 24 to 36 in 1.5 ft, elli 36 |
| `TORICONE` | elli 48, shell 48 x 4, cone 48 to 30 in 3 ft with knuckles (large 5 and 0.625 thick, small 3 and 0.75 thick, cone length 36 in, half angle 14), shell 30 x 4, elli 30 |
| `FLANGES` | elli 30, shell 30 x 5, two flanges back to back (1.25 ft long, outside 40, thick 3, hubs 0.5 and 0.75), flat head 0.25 ft with factor 0.3 |
| `SKIRT` | skirt of 5 ft from 60 at the foot to 42, base ring 54 to 72 and 1.5 thick, top ring 60.5 to 72 and 1 thick, 9 in above the base ring, so 10.5 above zero, 12 gussets 0.5 x 8; elli 42, shell 42 x 6, elli 42 |

## Nozzles

| File | What is on it |
|---|---|
| `NOZZLES` | standing: elli 48, shell 48 x 8, half sphere. On the shell: N1 at 1 ft, 8 in, 0 degrees, SCH 40; N2 at 2.5 ft, 6 in, 90, SCH 80; N3 at 4 ft, 4 in, 180, SCH 40, with a blind flange; N4 at 5.5 ft, 3 in, 270, SCH 40; N5 at 7 ft, 2 in, 45, SCH 80 |
| `LYING` | the same, lying |
| `NOZZMM`, `NOZZSI` | `NOZZLES` again, saved with the program set to MM and to SI |
| `ANGLES` | elli 48, shell 48 x 12 with a 4 in nozzle at every foot from 1 on, at 30, 60, 80, 100, 120, 150, 200, 250, 280, 300 and 330 degrees |
| `HEADNOZ` | elli 48, shell 48 x 4, elli 48. On the lower head: B0, 4 in, 0 degrees; B1, 2 in, 90, both in the middle. On the upper head: T1, 6 in, 0 degrees, 0.25 in from the middle |
| `HEADOFF` | the same three parts. On a head, the distance is in inches from the middle. Lower head: L18 at 18, 4 in, 0 degrees; L12 at 12, 2 in, 180. Upper head: U0 at 6, 3 in, 0; U20 at 20, 3 in, 180; U15 at 15, 2 in, 90 |
| `CONENOZ` | elli 48, shell 48 x 3, cone 48 to 24 in 3 ft. On the cone, at 1.5 ft: C1, 4 in, 0 degrees; C2, 4 in, 180 |

## Everything else that hangs on a vessel

These vessels have an elli at each end, unless it says otherwise.

| File | What is on it |
|---|---|
| `SADDLES` | lying: elli 48, shell 48 x 8, torispherical head (crown 48, knuckle 2.88). S1 at 1.5 ft: 6 wide, 24 high, 120 degrees, plate 0.5, wear plate 8 x 0.375, 132 degrees. S2 at 6 ft: 9 wide, 24 high, 150 degrees, plate 0.75, wear plate 12 x 0.25, 160 degrees |
| `LEGS` | shell 36 x 6. At 1 ft, 2 in from the wall: 4 legs W8X24, 5 ft long |
| `LUGS` | shell 36 x 6. At 3 ft: 4 lugs on a circle of 44, 10 high, 8 wide, 30 lb each |
| `RINGS` | shell 36 x 6. Stiffening rings from 37 inches inside: at 1.5 ft 0.5 thick and 43 outside, at 4 ft 1 thick and 49 outside |
| `PLATFORM` | shell 36 x 12. At 4 ft from 0 to 180 degrees, 500 sq in, 900 lb. At 9 ft from 90 to 360 degrees, 600 sq in, 1200 lb |
| `PLATANG` | shell 36 x 16 with platforms at 1, 5, 9 and 13 ft, from 100 to 170, 190 to 260, 280 to 350 and 0 to 360 degrees, each 500 sq in and 900 lb |
| `INSIDE` | three shells of 36 x 6. In the lowest: liquid from 0, 4 ft high, 60 lb a cubic foot. In the middle one: packing from 1 ft, 3.5 ft high, 25. In the upper one: four trays from 1 ft, 15 in apart, 20 lb a square foot, 2 in of liquid of 50 |
| `HEADLIQ` | shell 48 x 4. In the lower head: liquid from -0.75 ft, 0.5 ft high, 60 lb a cubic foot. Round it: insulation from -1 ft, 1.25 ft high, 2 in thick, 8 |
| `COVERS` | two shells of 36 x 6. On the lower: insulation from 1 ft, 4 ft high, 3 in thick, 12. In the upper: lining from 0.5 ft, 5 ft high, 2 in thick, 140 |
| `LOADS` | shell 36 x 6. A weight of 500 lb at 2 ft. A force at 5 ft: 100, 200 and 300 in X, Y and Z, moments 40, 50 and 60 |

## Settings and text

| File | What is in it |
|---|---|
| `METALS` | elli 36 of SA516-70, shell 36 x 5 of SS410-PL, elli of CU96-PL |
| `SETTINGS` | elli 36, shell 36 x 6, elli 36. Heading lines `FIRST LINE`, `SECOND LINE`, `THIRD LINE`, and two title lines. Design pressure 150, temperature 400, projections 5 and 6, lowest metal temperature -10, flange distance 3, other weight 7 %, design boxes 1, 3 and 4 ticked. Wind 81 mph, exposure 2, elevation 11, 34 % for the hydrotest, importance 1.05, roughness 2. Earthquake importance 1.25, soil 1.5, force factor 2.5, 12 %, zone 3 |
| `TITLE` | elli 30, shell 30 x 3, elli 30, three heading lines, and ten lines of title page |
| `FIXED` | skirt 5 ft, elli 40, shell 40 x 5, elli 40. Skirt wall 0.75. The other parts have a wall of 0.375, corrosion 0.125, 100 psi inside at 300 F and 15 psi outside at 200 F. The shell is full of water at 62.4. For seeing which numbers the demo replaces when it calculates |

## Practice pieces

Drawn at hand speed, to see how long it takes. They're no designs either.

| File | What is in it |
|---|---|
| `AIRTANK` | lying: elli 24, shell 24 x 5, elli 24, wall 0.25. Saddles S1 at 0.75 ft and S2 at 4.25 ft, 4 wide, 18 high. Nozzles SCH 40: INLET at 1 ft, 1 in, 0 degrees; SAFETY at 2.5 ft, 1.5 in, 0; DRAIN at 2.5 ft, 1 in, 180; HAND in the middle of the right head, 6 in, with a blind flange |
| `STILL` | standing, wall 0.375: skirt 30 x 3 ft, elli 30, shell 30 x 8, cone 30 to 18 in 1.5 ft, shell 18 x 4, elli 18. On the lower shell: six trays from 1 ft, 12 in apart; nozzles FEED at 4 ft, 3 in, 180 degrees, and RETURN at 0.5 ft, 4 in, 0. On the heads: BOTTOM 2 in, VAPOR 4 in. On the upper shell: a platform at 2 ft, 0 to 180 degrees, 300 sq in, 400 lb, and insulation 2 in thick over the whole 4 ft |

## Pictures

- `NAME.PCX`: the program's own picture of each vessel, from `Dump Graphics to PCX`. 640x480, black on white, with the ruler, the file name and the date.
- `screen/NAME.png`: the same vessel on the program's Define page, in its colours, after opening the file again.
- `printed/still.png` and `printed/column.png`: what `Print Graphics` sends to an Epson printer for `STILL` and `COLUMN`, a pixel for each dot.
- `reports/FIXED.LIS` and `reports/COLUMN.LIS`: all the reports of the calculation of `FIXED` and `COLUMN`, saved as text from the report list. They have the demo's own values where the `.PVI` files have the typed ones.
