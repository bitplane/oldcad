# Test drawings made in L'Architecte (ARCOS), Atari ST. Maker not known.

Each plan is a pair `NAME.des` (480 bytes, settings and view) + `NAME.elm` (elements). `NAME.png`: opened again after a restart.
Coordinates are mm, big-endian IEEE floats. Type = line type asked by "Type de trait".

| name | content |
|---|---|
| TEST1 | Ligne/Surf, type 1, heights 0/0: 3 points (-4000,2000) (-400,2000) (-400,200) |
| LINE_T1 | the same kind of line, type 1, heights 0/0: (-4000,200) (3300,200) (3300,-1600) |
| LINE_T2 | as LINE_T1 but type 2 (dotted). `.elm` differs in the type byte (offset 3) and the trailing 8 bytes |
| LINE_H1 | as LINE_T1 but top height 1000 (offset 12) |
| BOX | Surf/Vol, type 1, bottom 0, top 2500: 4000 x 3000, corners (-3400,600) (600,600) (600,3600) (-3400,3600) |
| PLAN2D | full circle (made from Ligne/Surf + Cercle Arc), dimension "2200", texts "8" and "SALON 12 m2"; all type 1 or 4 |

`PLOT1.plt`: Impr > Plotter, HP-GL, of PLAN2D after the circle had been moved down and right and the "8" deleted (those two
changes were not saved to PLAN2D). Holds circle (AA), dimension with its number (LB) and "SALON 12 m2" (LB).

## Second round
| name | content |
|---|---|
| SEJOUR | Ligne/Surf walls type 1, heights 0..2500: (500,-2400) (2500,-2400) (2500,1600) (-2500,1600) (-2500,-2400) (-500,-2400), door gap 1000; dimension 5000 at y=-2900; text "SEJOUR 20 m2" (-1600,-400) towards (1500,-400). All level 1 |
| SEJOURH | as SEJOUR, wall top 3000 (the one difference) |
| SEJOURN2 | as SEJOUR, walls on level 2 (the one difference; the record moves to the end and the .des level table changes) |
| COMP1 | component 23 of COMPLIB placed: origin (-3900,1500), direction point (-900,1500) |
| COMP1R | as COMP1 after Deplacer and Rotation (-45 degrees): origin (-3100,3331.37), direction point (-978.68,1210.05) |
| LAYER2 | four L-shaped lines: three type 1, level 1, height 0; one type 2, level 2, height 0..3000, at (-5300,800) (-3600,800) (-3600,2200) |

`COMPLIB.DIR`+`.ELM`: library needed by COMP1/COMP1R (it replaces the one on the disk). Ours: 23 = window, outline (0,0)-(3000,400)
flat and inner volume (300,100)-(2700,300) at 900..2100, type 2; 21, 22 = empty (header only); 1 = a bare header standing in for the
disk's own component, so that 23 stays fourth. COMP1R was opened again with exactly this library; COMP1.png was taken with the fuller one.
`SEJOUR.plt`: Impr > Plotter of SEJOUR. `SEJOUR_persp.png`: screen picture of the perspective (viewpoint height 5000, target 1000).

The last 8 bytes of each `.elm` (and unused text bytes) are leftovers in the program's memory, not elements.

## Third round
| name | content |
|---|---|
| TYPLINE | Ligne/Surf, one level line for each line type 1 to 20, type 1 at the top, heights 0/0. On screen: 1 5 9 11 15 19 20 solid, 2 6 10 12 16 dotted, 3 7 13 17 dashed, 4 8 14 18 dash-dot |
| TYPSURF | Surf/Vol rectangles, one for each type 1 to 20, five to a row (top row 1-5), heights 0/0. `TYPSURF.png` hatching off (types 5, 14, 15, 17 show nothing); `TYPSURF_hatched.png` the same drawing with Parm > Hachures on (taken before closing) |
| VUE1 | made by Prsp > Sauver vue from the perspective of SEJOUR (viewpoint height 5000, target 1000): 16 flat lines, type 1, an ordinary plan |
| COMP345 | components placed from LIB345: 31 (type 3, lower left, stretched in X only), 41 (type 4, lower right, enlarged in X and Y), 51 (type 5, top, a gable that stands upright and so shows as a line) |
| LIB345.DIR + .ELM | library of COMP345: 31 and 41 are rectangles, 51 a five-sided gable, all drawn on a reference length 100 screen dots long. The other numbers are bare headers that hold the places of the other entries |

To open COMP345, load `LIB345.DIR` first (Plan > Bibl. Comp); its picture was taken that way, after a restart.
The other pictures of this round were also taken after a restart, except `TYPSURF_hatched.png`.

## From the film
| name | content |
|---|---|
| ISOLOIR | a voting booth, `film-booth.png` (opened again after a restart): Surf/Vol type 9, heights 0..1600, U of boards 40 thick, 880 x 700 outside; type 1 shelf 800 x 300 at 1000..1040 and ballot 200 x 280 at 1040..1050; a check mark (one line of 3 points at 1050); dimension 880; text "ISOLOIR". Hatching and view are in the `.des`. Uses no component. `ISOLOIR.plt`: Impr > Plotter of the same plan after opening it again (HP-GL, heights not in it) |
