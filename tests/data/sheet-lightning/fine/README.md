# Sheet Lightning 3.60: one thing per file

Made in the unregistered DOS version 3.60 of Sheet Lightning (RevCAD of Nottinghamshire), in DOSBox-X, by keys and mouse from a script. This adds to the set one level up (`../../../testdata`), which has the basic pieces, joints, sheets and the first exports. No names or paths are in the files.

- `.GRD` is a design. Every one was loaded again after a restart, with the name checked in the title bar, and `pictures/NAME.png` is that screen. Pictures of NEG, HUGE, TINY, SCALE2 and MIXED were taken after `Scene`, `Centre View`.
- `.DXF`, `.HGL`, `.TXT` are exports. The program does not read them back, so `pictures/NAME-EXT.png` is drawn by our own script.
- Positions are x,y,z with z up, lengths have no unit. **The base pipe** (PIPE0) is 150 across, from 600,700,100 to 600,100,100. All steps round a curve are 15 degrees unless said.
- Typed with F5, except where "by mouse" is said.

## Designs

| File | What is in it | Pair of, and what differs |
|---|---|---|
| PIPE0 | The base pipe. | base |
| TWO | Two pipes: number 1 is the base pipe, number 2 the same at x=300. | PIPE0: a second piece |
| DEL1 | TWO after `DELETE` of piece 1. One piece is left, and it keeps number 2. | TWO |
| COPY1 | The base pipe and a `COPY` of it placed by mouse, from -140,-40,100 to -140,-640,100. | PIPE0 |
| DRAG1 | The base pipe moved with `DRAG`, by mouse, to the same place as the copy. | PIPE0, COPY1 |
| ROT45 | The base pipe after `ROTATE`, axis Z, 45 degrees: from 387.868,612.132,100 to 812.132,187.868,100. | PIPE0 |
| SCALE2 | After `Compute`, `GRID`, `Scale` by 2: 300 across, from 600,1000,100 to 600,-200,100. | PIPE0 |
| STRAIGHT | A cone from 150 to 250, then `STRAIGHT` at its 150 end. Byte for byte the same file as PIPE0: nothing is kept of the cone. | PIPE0: none |
| DIAM1 | `DIAM` 250 at the far end. The number of sides says 8, apparently left over from the design before; the piece is round (kind 1). | PIPE0 |
| NEG | From -600,-700,-100 to -600,-100,-100. | PIPE0: negative numbers |
| FRAC | 87.65 across, from 123.456,456.789,12.5 to 123.456,123.456,12.5. | PIPE0: numbers that are not whole |
| HUGE | From 100000,200000,50000, 300000 long along -y. The picture shows it as a line. | PIPE0: very large |
| TINY | 0.5 across, from 1,2,0.25 to 1,-1,0.25. | PIPE0: very small |
| INC45 | Base pipe, then `Compute`, `Increment` 45. The file has a step of pi/4. The screen and the exports made after loading it are the same as PIPE0's. | PIPE0: the step |
| SEAM180 | Seam turned to 180 degrees. | PIPE0: seam |
| SEAMNEG | Seam at -30 degrees, stored as a negative angle. | PIPE0: seam |
| LONGNAME | The piece was named ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ABCD. Only ABCDEF is kept: a name has 6 characters. | PIPE0: name |
| REG4 | Regular, 4 sides, 150 over the corners at both ends. | PIPE0 |
| REG10 | Regular, 10 sides. | REG4: sides |
| RECT0 | A duct 120 wide and 200 high. `RECT` asks for the height first. | PIPE0 |
| WIDTH1 | RECT0, then `WIDTH` 300 at the far end (300 wide, 200 high). | RECT0 |
| HEIGHT1 | RECT0, then `HEIGHT` 300 at the far end (120 wide, 300 high). | RECT0 |
| ADEND1 | `ADAPTEND` at end 1: 120 wide, 200 high, corners 40 across; end 2 stays round, 150. | PIPE0 |
| ROOTEND1 | RECT0, then `ROOTEND` at end 1: 150 wide, 200 high, corners 10 across (twice the default root radius). | RECT0 |
| TEERECT | RECT0 with a branch of the same section at 300 along it, 450 long towards -x, ending at 150,400,100. | RECT0: a tee between pieces with corners |
| BENDRECT | RECT0 with a bend at its far end: a second duct from 600,100,100 to 150,100,100. | TEERECT |
| TEE3 | The base pipe with two branches of 150, at 200 and 450 along it, each ending at x=150. Piece 1 has two joints on its side. | PIPE0: three pieces |
| CROSS | The base pipe and one from 900,400,100 to 300,400,100 that goes through it. No joint is stored. | TWO |
| CROSSC | CROSS after `Cut_Wire_Model`. Only the two states differ (4 instead of 2); still no joint. The picture looks the same. | CROSS: state |
| AXIAL | The base pipe, a second one at z=300, and 7 copies of the first round the second, 45 degrees apart (`Compute`, `GRID`, `Axial Copy`). Radius 200, and each copy's seam is turned with it. In the file the pieces are in the order 1, 3 to 9, 2. Answering Yes or No to "Relate Duplicates" gave the same file. | TWO |
| MIXED | TEE3 with `File`, `Append` of REG10, NEG and WIDTH1: 6 pieces of four sorts. | TEE3 |
| MANY | 256 pieces, made by appending a design to itself again and again. Half are the base pipe and half the one at z=300, lying in the same places. | TWO: number of pieces |
| SHTWICE | TEE90 after `Cut_3D_Model`, with the pattern of piece 1 put on the sheet twice: upper left corners at 309.089,0 and 195.453,440.906 from the top left of the sheet. | `testdata/TEE90.GRD`: the sheet |

## Exports

The TEE1, TEE90 and SHEET2 designs are the ones in `testdata/`.

| File | What is in it | Pair of |
|---|---|---|
| PIPE0W.DXF | Wires of PIPE0 after `Cut_Wire_Model`: 74 lines. | base |
| PIPE0F.DXF | Pattern of PIPE0: 471.239 by 600, 23 ruling lines. | base |
| ADENDW.DXF | Wires of ADEND1: 151 lines. | PIPE0W |
| ADENDF.DXF | Pattern of ADEND1. | PIPE0F |
| RTENDW.DXF | Wires of ROOTEND1: 151 lines. | ADENDW |
| RTENDF.DXF | Pattern of ROOTEND1. | ADENDF |
| TRECTW.DXF | Wires of TEERECT: 361 lines. | BRECTW |
| TRECTF.DXF | Patterns of TEERECT: two outlines and a hole (L1). | BRECTF.DXF |
| BRECTW.DXF | Wires of BENDRECT: 302 lines. | TRECTW |
| BRECTF.DXF | Patterns of BENDRECT: two mitred ducts. | TRECTF |
| TEE1LIN.DXF | Patterns of TEE1 with `Output`, `LINES`, `DXF Lines` on Lines: outlines are `LINE`, not `POLYLINE`. | `testdata/TEE1F.DXF` |
| TEE1BLK.DXF | The same with `DXF Blocks` On: each outline is a `BLOCK`, put in with `INSERT`. | TEE1F.DXF |
| TEE1NRA.DXF | `Radials` None: no lines on L2. | TEE1F.DXF |
| TEE1NPE.DXF | `Perimeters` None: no outlines. | TEE1F.DXF |
| TEE1BL3.DXF | 3D faces of TEE1 with `DXF Blocks` On. | `testdata/TEE1M.DXF` |
| TEE1FED.DXF | 3D faces with `Face Edges` Show: only the edge flags (group 70) of the faces differ, 0 instead of 10. | TEE1M.DXF |
| T9NOH.DXF | Patterns of TEE90 with `Holes` None: nothing on L1. | `testdata/TEE90F.DXF` |
| T9LIN.DXF | The same with `DXF Lines` on Lines: lines on L0, L1 and L2. | TEE90F.DXF |
| SH2M3D.DXF | `DXF Sheet` of SHEET2 after `Cut_3D_Model`: the view of the wires has faces. | `testdata/SHEET2S.DXF` |
| SHFRAME.HGL | `HPGL Sheet` of SHEET2, `Frame Sheet` On: a border and the label 1. `Output`, `PLOTTER OUTPUT`, `Plot Sheet` to a file, part 1, gave the same bytes. | `testdata/SHEET2S.HGL` |
| SHNOFRM.HGL | The same with `Frame Sheet` Off: no border, no label. | SHFRAME.HGL |
| PLOTP2.HGL | `Plot Sheet` to a file (`Device/Port` File) of part 2 of the 2x2 sheet: everything is shifted 46320 plotter units to the left, and the label is 2. | SHFRAME.HGL |
| PRINTP1.TXT | `PRINTER OUTPUT`, `Print XY Coords` to a file, part 1. Whole numbers, y down. | `testdata/SHEET2.TXT`: printer, and faces in the view |
| PRINTP2.TXT | The same for part 2: every X is 1158 less. | PRINTP1.TXT |

Pictures that come out the same: TEE1LIN and TEE1BLK (same shapes, stored differently), TEE1BL3 and TEE1FED (the same again), PRINTP1 and PRINTP2 (the same, shifted).

## What is not here

- `Print Sheet Image` stops with "Error 1: Out of memory" in our setup, where `Select Printer` lists nothing.
- `LENG` and `DEACT` answer "Element Not Active"; we did not find how to make an element active. `OFFSET`, `PERP`, `AXES`, `UNHOOK` and `LOBSTER` (see LOBST in `testdata/`) were not tried here.
- Accented names: Alt codes typed into a name were dropped, and only the plain letters stayed.
- Outline colours (`Scene`, `COLOUR`) are not saved: the design was the same as PIPE0.
- The switches `Nets`, `Seams` and `Divisions` under `LINES`, `Holes` for TEE1, and `Face Data` under `DATA` changed nothing in the exports of TEE1.
- Crossing pieces never got the joint kind 2 that the maker's samples have.
- The robot menu only shows a demonstration; its help says there is no output format.
- Exports of more than two pieces, or of oblique ones, are refused without a key.
