# Sheet Lightning test drawings

We drew all of these for this purpose, in the unregistered version of Sheet Lightning 3.60 for DOS. There are no names in them, apart from TRUNK and BRANCH in one.

- `NAME.GRD` is a design. It's plain text, and says where the pieces are, how big they are and what they're joined to.
- `NAME.GRP` is the same for the parametric half of the program, and `NAME.PAR` its title and list of sizes.
- `screen/` has each design as the program showed it after a restart, before a cut.
- `seedling-can/` is a watering can whose spout has to clear the rim, with all its exports and a pattern to cut out of paper.

Lengths have no unit. The can is meant in mm. Positions are x,y,z with z up. Diameters are given as "150", and all steps round a curve are 15 degrees except in INC5.

Some were drawn in a room left over from the design before, such as 598.071 by 673.071 by 150. The designs are right all the same.

| File | What is in it |
|---|---|
| EMPTY | Nothing |
| PIPEZ | A pipe of 150, from 200,300,450 straight down to 200,300,100 |
| PIPEUP | One from 20,30,-300 straight up to 20,30,50. It starts below the floor |
| PIPEY | One from 200,700,100 to 200,200,100 |
| SEAM40 | From 300,200,100 to -300,200,100, like all single pieces below. A pipe of 150 with its seam at 40 degrees |
| INC5 | A pipe of 150 with a step of 5 degrees |
| RAD12 | A pipe of 150, after the number of radial lines was changed. The file doesn't show that |
| CONSTR | A pipe of 150 that's only a construction line |
| CONE1 | A cone from 150 to 300, 600 long |
| PROP1 | A cone from 120 to 150, made with `PROPORT` |
| REG6 | A regular piece with 6 sides, 150 over the corners |
| REGT | One with 8 sides, from 150 to 80 |
| RECT1 | A duct 200 wide and 120 high |
| RECT2 | One from a square of 106.066 to 200 by 120 |
| ROOT1 | One of 210 by 130, with corners of 10 across, so a root radius of 5 |
| OVAL1 | An oval, 280 wide and 100 high |
| OV2 | From a round end of 150 to that oval |
| ADAP2 | A duct of 260 by 180 with round corners of 60 across |
| SQRD | From a rectangle of 200 by 120 to a round end of 150 |
| OBL0 | An oblique pipe of 150. Its axis is 299.475 long at right angles to the ends, from 600,500,50. End 2 is at 540.471,105.366,23.157 |
| OBL1 | An oblique pipe from 600,500,300, 300 long along x. End 2 is shifted along y |
| OBL2 | One 323.706 long, from 600,500,300 to 275.1,388.395,233.037 |
| TEE1 | A branch at right angles. Main pipe of 150 from 600,700,100 to 600,100,100. Branch of 150 from 600,300,100 to 150,300,100 |
| TEE1C | The same, with the branch matched in size to the main pipe, and saved after a cut |
| NAMES | The same as TEE1, and the pieces are called TRUNK and BRANCH |
| TEE60 | The same main pipe. The branch leaves from 600,300,100 at 60 degrees, is 450 long and ends at 210.289,525,100 |
| TEE90 | A branch of 90 on a main pipe of 150. The main one runs from 477.521,627.521,75 to 477.521,27.521,75. The branch starts at 477.521,377.521,75, so 250 along it, and is 450 long. The joint still says 0.667, because it was made by changing a size among the parameters |
| TEEOFF | A branch whose axis passes 20 above that of the main pipe, both of 150 |
| BEND1 | A bend of 90 degrees. Pipes of 150 from 600,700,100 to 600,100,100 and on to 150,100,100 |
| BND45 | A sharp bend, that turns by 135 degrees and leaves 45 between the pipes. From 600,800,100 to 600,300,100 and on to 317.157,582.843,100 |
| JUNC | Two pipes in line, from 600,700,100 to 600,400,100 and on to 600,150,100 |
| LOBST | A bend of 90 degrees in segments, with a radius of 250. Seven pipes of 150. Between the long ones are two halves of 49.728 and three segments of 99.456 |
| MATCHT | A cone from 150 to 100, 600 long, and a pipe of 100 at its end, at right angles and matched by taper. The pipe starts with 99.9133 |
| MATCHG | A cone from 26 to 100, 600 long, and a pipe at its end, matched by growing. The whole pipe is 99.8104 |
| SHEET1 | TEE60 with both patterns on the sheet, the second turned by 90 degrees |
| SHEET2 | The same with a view of the wires beside them |
| CAN | A small watering can. The body is 60 across and 100 high, from 60,60,120 down to 60,60,20. The spout starts at 60,60,60 inside it, goes up at 60 degrees from the upright, is 90 long, and goes from 26 to 14. The room is 220 by 300 by 160 |

## Groups

| File | What is in it |
|---|---|
| TEE1.GRP | TEE1, with no title and all its sizes in `TEE1.PAR` |
| TEE2P.GRP | The branch of 90 of TEE90, 250 along the main pipe. `TEE2P.PAR` has the title "Branch pipe" and keeps two sizes |
| TEEOFF2.GRP | A branch of 80 on a pipe of 150, 300 long, 300 along it. Its axis passes 30 above that of the main one. `TEEOFF2.PAR` has the title "Offset branch" |

## Exported from them

The free program only exports designs of up to two pieces without an oblique one.

| File | What is in it |
|---|---|
| `NAMEW.DXF` | 3D wires, exported after `Cut_Wire_Model`: PIPEZ, PIPEUP, CONE1, SEAM40, REG6, REGT, RECT1, RECT2, ROOT1, OVAL1, ADAP2, SQRD, TEE1, TEE60, TEE90, BEND1, BND45 |
| `NAMEM.DXF` | 3D faces, after `Cut_3D_Model`: PIPEZ, RECT1, RECT2, TEE1, TEE90, BEND1, BND45, TEEOFF2, CAN |
| `NAMEF.DXF` | flat patterns: PIPEUP, PIPEZ, CONE1, SEAM40, REGT, RECT1, RECT2, ROOT1, OVAL1, ADAP2, SQRD, TEE1, TEE60, TEE90, BEND1, BND45, MATCHT, TEEOFF2, CAN |
| `TEE90X.DXF` | the patterns of TEE90 without a cut before. The hole is wrong on purpose |
| `TEEOFF2I.DXF` | the patterns of TEEOFF2 seen from the inside |
| `NAMEF.HGL` | flat patterns as HP-GL, 40 steps to 1: CONE1, TEE1, TEE90, CAN |
| `SHEET2S.DXF`, `SHEET2S.HGL`, `SHEET2.TXT` | the sheet of SHEET2, and its points as text |

Edges that meet, measured along the pattern: TEE1 572.517 and 572.517, TEE60 616.814 and 616.814, TEE90 290.268 and 289.744, CAN 73.612 and 73.531.
