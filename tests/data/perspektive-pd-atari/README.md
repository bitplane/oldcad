# Perspektive 1.1 (Timm Braasch, Braunschweig; Atari ST), test files

Every file here was written by the program itself. The models were typed by us as PER text outside the program (it has no editor), loaded, and saved or exported from it.
`pictures/NAME.png` is `NAME.PER` loaded again after the program and the emulator had been restarted (wire-frame, 640x400). Nothing can open the CAD and AOB files in Perspektive, so they have no picture of their own.

The base house: walls 0..4 x 0..3 x 0..2, a gable roof with its ridge at y=1.5, z=3.5, a door 1.5..2.5 x 0..1.2 standing 0.05 in front of the wall y=0, and a single line from (5,0,0) to (5,0,3). 16 points, 11 faces. Viewpoint (12,-9,7), target and picture centre (2,1.5,1.5).

| File | What is in it |
|---|---|
| HOUSE.PER | the base house |
| HOUSE90.PER | the house after Transformationen with α = 90 (turned about the vertical axis through the centre) |
| HOUSEX10.PER | the house after Transformationen with a shift of 10 in X |
| HOUSEVP.PER | the house, Standort X changed from 12 to -12 |
| HOUSEBP.PER | the house, Blickpunkt X changed from 2 to 4 |
| LINE.PER | one line (0,0,0)-(4,0,0), as the face `1 1 2 1` |
| SQUARE.PER | one face with the corners (0,0,0) (0,3,0) (4,3,0) (4,0,0) |
| TWO.PER | the house with its point numbers raised by 100 (Nº-Offset), then a box 0..4 x 0..3 x 0..2 and a line (5,0,0)-(7,3,3) loaded on top with Zuladen. 26 points, 18 faces; the view is that of the second file |
| HOUSEW.CAD / .AOB | export of HOUSE.PER, wire-frame: 40 lines |
| HOUSEH.CAD / .AOB | the same view with Hidden on: 17 lines |
| LINE.CAD / .AOB | export of LINE.PER: 1 line |
| SQUARE.CAD / .AOB | export of SQUARE.PER: 4 lines |
| SQUTOP.CAD / .AOB | SQUARE.PER seen from above (Vogelperspektive): 4 lines, a rectangle |

.CAD is the "Save Campus" export (TechnoBox / Campus CAD), .AOB the "Save Arabesque" export (Arabesque object file). Neither has been opened in those programs.

## The yard from the film

A barn with a silo, and a henhouse on legs; one unit is a yard. Sizes and places are in `../film/plan/description.md`.

| File | What is in it |
|---|---|
| BARN.PER, HENS.PER | the two models as typed by us (from `../film/tools/models.py`), not written by the program: barn 67 points and 43 faces, henhouse 34 points and 16 faces. HENS.PER has the view from the kitchen window (0,0,2) |
| BARN5.PER | BARN.PER loaded, shifted by 5 in X with Transformationen, and saved |
| YARD.PER | the shifted barn with its point numbers raised by 100, HENS.PER loaded on top, Standort (-12,2,7) typed in, and saved |
| YARD.CAD | Save Campus of that view, Hidden on, picture enlarged twice with `<` |

`pictures/YARD.png` is that view on the screen (Hidden on, enlarged twice), after the saved yard was loaded in a freshly started program.
