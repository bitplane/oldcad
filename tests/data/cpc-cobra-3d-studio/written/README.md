# Objects that oldcad wrote, saved again by 3D Studio

Each was written by oldcad, loaded in the program with Chargement, and saved from there with Sauvegarde. The program's
files have the same bytes as ours up to the end of the object, apart from HOLES: three numbers in that were about 1e-15
then, and are 0 now. `tests/cobra/samples.py` has the drawings that they were made from.
`NAME.png` is the program's drawing of it in perspective cavalière.

| File | Contents |
|---|---|
| PLATE.OBJ | a flat plate with a round hole, two lines and the text K7, standing up. 78 points, 73 edges |
| SOLIDS.OBJ | a box, a post with six sides and a cone with eight, with 30 faces in all |
| HOUSE2.OBJ | `../fine/everything-house.OBJ` 1.25 higher up, with a path of two edges |
| HOLES.OBJ | a washer as two rings of edges, and a five-sided face |
| FULL.OBJ | 84 points and 83 edges, which is about as much as the program has the memory to draw. It opens 94 and 93 as well, and then stops with "Memory full" when it draws them |
