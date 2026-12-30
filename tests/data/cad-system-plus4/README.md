# CAD System C+4 test objects

Made in the program on 29 December 2026 (VICE 3.9 `xplus4`): our points and edges typed as `DATA` lines, read by
the program and saved with its own `TARGY MENTES`. Each `NAME.seq` is one object file; `cadc4-tests.d64` holds all
ten as SEQ files (copied byte for byte from the disk the program wrote to; disk name `cadc4 tests`).
Each `NAME.png` is the file loaded again after a restart and drawn. A file holds no view settings; the viewer and
main point used for the pictures are given below.

The program was made by an unknown author; it names nobody.

Check: `python3 -I ../notes/tools/read_cadc4.py cadc4-tests.d64`

| Name | Points | Edge entries | Contents | Differs from |
|---|---|---|---|---|
| line | 2 | 3 | (0,0,0)-(10,0,0); edges 1,2,0 | |
| triangle | 3 | 5 | (0,0,0), (10,0,0), (5,0,8); 1,2,3,1,0 | |
| square | 4 | 6 | (0,0,0), (10,0,0), (10,0,10), (0,0,10); 1,2,3,4,1,0 | |
| square-open | 4 | 5 | same points; 1,2,3,4,0 (three sides) | square: closing edge |
| square-noend | 4 | 5 | same points; 1,2,3,4,1 (no final 0; same picture) | square: final 0 |
| cube | 8 | 24 | side 10 from the origin; bottom 1-4, top 5-8, four uprights (6 chains) | |
| cube-moved | 8 | 24 | point 7 is (10,10,15) instead of (10,10,10) | cube: one number |
| numbers | 4 | 5 | number formats: (-1,.5,-.25), (100,1000,12345), (.001,1e10,123456789), (998,-.001,-123456.5); 1,2,3,4,0 | |
| points-only | 4 | 0 | square's points, no edges; one stray entry 999 follows the count 0; picture is empty | square: edges |
| house | 14 | 32 | walls 8 x 6 x 4, ridge at z 7, door on the y=0 wall | |
| picnic | 28 | 40 | picnic table in inches: top 72 x 30 at z 29 with two plank lines, seats at z 17, two end frames with feet at y 3 and 55 (the drawing of the film) | |
| picnic-old | 28 | 40 | the same with the legs straight down, feet at y 20 and 38 | picnic: y of the four feet |

`picnic` and `picnic-old` are separate `.seq` files, not on the d64. Their pictures are reopened after a restart.

Views (viewer / main point): house (20,-18,10) / (4,3,3); picnic (170,-140,110) / (36,29,15); picnic-old, from the end, (3000,28.9,15) / (36,29,15); all others (25,-30,20) / (5,5,4).

The guide's picture `house.png` is this house.
