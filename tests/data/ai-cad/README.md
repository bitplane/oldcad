# AI-CAD 1.13 test files

Made in AI-CAD（測量）1.13 by 妹尾 氏房 (PC-98 MS-DOS, 1995), in DOSBox-X. Points only: the program has no lines or areas. PAIRA, PAIRB and TWOPT pictures are the coordinate list (一覧) after a restart and load; SQUARE, CIRCLE and SQINS pictures are the plot and main menu after a restart and load.

| file | points (name X Y Z) | picture |
|---|---|---|
| PAIRA.XYZ | P1 100 200 10; P2 150 **260** 12.5; P3 120 300 8 | PAIRA.png |
| PAIRB.XYZ | the same, but P2 Y = **261** | PAIRB.png |
| TWOPT.XYZ | PAIRA with point P2 deleted: P1 100 200 10; P3 120 300 8 | TWOPT.png |
| SQUARE.XYZ | 100 m square: P1 100 100; P2 200 100; P3 200 200; P4 100 200; Z all 0 | SQUARE.png |
| CIRCLE.XYZ | SQUARE plus point 5 O1 150 150 0, computed by ３点円の中心・半径 from P1, P2, P3 (R 70.711) | CIRCLE.png |
| SQINS.XYZ | SQUARE with a point inserted (f.8) as number 2: 150 100. Its name is `M1----------`: the insert's name box is pre-filled with dashes | SQINS.png |
| PECAD1.ATZ | PE-CAD export of the two points of TWOPT: centre X 110, Y 250, sheet A1, 1/500, tilt 0, without heights (標高無) | PECAD1-export-screen.png is the export screen; AI-CAD can't open .ATZ, so there is no reopened picture |

The program wrote PAIRB.XYZ as `PAIRAPAB.XYZ` (typed name appended to the old one); only the file name was changed. PAIRB.png shows that name.

## Traverse files
.2DK, .2DH and .3D hold the typed observations of a traverse (station P1, backsight P4; angle as degrees.mmss, distance). Pictures were taken after a restart, registering P1(100,100) and P4(100,200) again, and loading the file.

| file | contents | picture |
|---|---|---|
| TRAV.XYZ | P1, P4 and the registered points of TRAV.2DK: T2–T5 (closed square), E2–E5 (second round; E5 = 100.0048506, 99.9500001) | TRAV.png |
| TRAV.2DK | open traverse, 8 sights of 270.0000 / 100; the last (E5) is 270.0010 / 100.050 | TRAV.2DK.png |
| ZIG.2DK | open traverse: Z1 315.0000 141.421; Z2 225.0000 50; Z3 150.0000 100; Z4 210.3000 100 | ZIG.2DK.png |
| RAD.2DH | radial: R1 270.0000 100; R2 315.0000 141.421; R3 300.0000 100; R4 45.3000 100 (the program writes five decimals here) | RAD.2DH.png |
| VERT.3D | 3-D radial, instrument height 1.500, P1 Z=10: V1 270.0000 100, height difference 2, target 1; V2 315.0000 141.421, -1.5, 1.5 | VERT.3D.png |

## The old mill ring (from the film, `../film/ai-cad.mp4`)

* `MILLRING.XYZ`: 14 points, metres, all Z 0. 1-2 barn corners W (100, 100) and E (100, 124); 3-5 stones S1 S2 S3 (radial traverse from E, backsight W); 6 MID, centre of the circle through them (114.349, 113.199, R 6.100); 7-14 posts P1-P8, 7.20 m from MID every 45 degrees, backsight S1. `MILLRING.XYZ.png` is it loaded again after a restart.
* `MILL1.2DH`: the observations of the first traverse (station E, backsight W; S1 33.1100 17.09, S2 67.3300 13.27, S3 56.0400 23.96), saved in a rehearsal with the same entries.
