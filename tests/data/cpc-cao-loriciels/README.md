# C.A.O. (Loriciels, Amstrad CPC, 1986): test drawings

Made in the program (Mode 1 side), saved with SAV. Each is an AMSDOS binary with its 128-byte header, 19200 bytes, holding all five
cells. Pictures show the file opened again with LOD after it was saved. Nodes are numbered from 1 here; Z is 0 unless said.
Cells not mentioned have no nodes. **Bytes past a cell's node count are not part of the drawing**: SAV writes the whole memory
block, and in cell 0 the unused parts of the screen-position and X arrays hold text and code that are in memory as soon as
the program has started (from the disc copy of the program, not from the sample drawings). `../notes/format.md` has details.
The files are as the program wrote them.

| File | Cell 0 | Differs from | Picture |
|---|---|---|---|
| SQUARE.BIN | nodes (-200,-200) (200,-200) (200,200) (-200,200); links 1-2 2-3 3-4 4-1; pen 2 | - | SQUARE.png (SH3) |
| SQOPEN.BIN | the same without link 2-3 | SQUARE: one link | SQOPEN.png (SH3) |
| SQZ.BIN | the square with node 1 at Z=100 | SQUARE: one coordinate | SQZ.png (SH3, on the Mode 2 side) |
| SQINK.BIN | the square after INK1 (pen byte &33) | SQUARE: pen | SQINK.png (SH3, red) |
| CIRCLE.BIN | 8 nodes from the editor's C: plane XY, Z 0, centre 0,0, radius 200, 0 to 360 step 45; no links; pen byte &33 | - | CIRCLE.png |
| RING.BIN | the same 8 nodes linked 1-2 ... 7-8, 8-1 | CIRCLE: links | RING.png |
| CUBE.BIN | 8 nodes, x y z of +-100: 1(-,-,-) 2(+,-,-) 3(+,+,-) 4(-,+,-) 5(-,+,+) 6(+,+,+) 7(+,-,+) 8(-,-,+); links only the loop 1-2 2-3 3-4 4-5 5-6 6-7 7-8 8-1, so eight of the cube's twelve edges (not a whole cube); pen 2 | - | CUBE.png (SHP, rho 1000, theta 30, phi 60, screen 600) |
| CUBE12.BIN | a whole cube: CUBE's 8 nodes and 8 links plus 1-4, 2-7, 3-6, 5-8 (made with the editor's P and V), so all twelve edges; pen byte 2 | CUBE: four links | CUBE12.png (SHP, rho 1000, theta 30, phi 60, screen 600) |
| CUBERED.BIN | the whole cube after INK1 (pen byte &33) | CUBE12: pen (in the file also the name and checksum in the AMSDOS header) | CUBERED.png (SHP, the same view) |
| DECIM.BIN | (-150.5,-100.25,0) (150.5,-100.25,0) (0.5,125.75,50.5); links 1-2 2-3 3-1; pen 2 | - | DECIM.png (SH3) |
| DECIM2.BIN | the same with node 2 at X=150.75 | DECIM: one coordinate | DECIM2.png (SH3) |
| CELLS.BIN | cell 0 = CIRCLE; cell 1: (-100,-100) (100,-100) (0,150), links 1-2 2-3 3-1, pen 2 | CIRCLE: cell 1 | CELLS-cell0.png, CELLS-cell1.png |

## Firewood rack from the film

`WOODRACK.BIN` is the saved wireframe of a covered firewood rack. X runs along the rack, Y across it, and Z up, in centimetres. The rack spans 360 × 140 cm, with the deck at 35 cm, the eaves at 200 cm and the ridge at 255 cm. `WOODRACK.png` shows `SPO` after reopening the drawing on the Mode 1 side with POV 1050, 60, 69, 560.

| Cell | Contents | Nodes | Links |
|---|---|---:|---:|
| 0 | Green end frame at X = −180. Front foot, deck joint, eave, ridge, back eave, deck joint, foot | 7 | 1–2, 2–3, 3–4, 4–5, 5–6, 6–7 |
| 1 | Green end frame copied from cell 0 with a 360 cm move along X | 7 | 1–2, 2–3, 3–4, 4–5, 5–6, 6–7 |
| 2 | Yellow front eave rail, ridge rail and back eave rail. Each spans X = −180 to +180 | 6 | 1–2, 3–4, 5–6 |
| 3 | Red rectangular deck at Z = 35, spanning X = ±180 and Y = ±70 | 4 | 1–2, 2–3, 3–4, 4–1 |
| 4 | Empty | 0 | 0 |

A file holds only the five cells: `TXT` lettering and `MAD` macros are not stored in it (from the program's code).

The program writes no other format. Read them with `../notes/tools/caoread.py`.
