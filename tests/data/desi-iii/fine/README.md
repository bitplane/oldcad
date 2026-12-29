# DESI-III 6.03: finer test drawings

Made by us in DESI-III 6.03 (by Hugo Marien) with typed positions, under DOSBox-X. Unless said: sheet A2, unit mm, scale 1/1, layer 1, width 3, solid. `.DIN` is the binary export, `.ASC` the text export (its layer numbers are wrong, see the other README).

"Reopened": program restarted with a database that did not hold the drawing, the .DIN imported, the drawing opened, its name in the title bar checked, and the picture taken. BASE to COORD3 (not CIRCLE onwards) were made in the database with the samples; the rest in an empty one, so their files have 16 blanks as the project name.

**Only ERASE has been reopened.** Import stops at "INVALID CLASS NAME !", also for files that carry 0Learn, with each database tried (`../notes/how-to.md`). Every picture marked NOT reopened was taken while drawing and doesn't show that the file opens again. DIMRAD is not here: the radius dimension was never made.

| File | What is in it | Picture |
|---|---|---|
| BASE (DIN, ASC) | one line 50,50 to 150,50, layer 1. Exported in the session in which it was made. | screen/BASE-drawn.png: NOT reopened, taken while drawing |
| BASE2 (DIN, ASC) | BASE opened a second time, with a line 50,100 to 150,100 added. Its drawing name is also Base. | screen/BASE2-drawn.png: NOT reopened, taken while drawing |
| TWO (DIN, ASC) | lines 50,50-150,50 and 50,100-150,100, drawn in one session. Pair of ERASE. | screen/TWO-drawn.png: NOT reopened, taken while drawing |
| ERASE (DIN) | the two lines of TWO, then the one at y 100 deleted. | screen/ERASE.png: reopened |
| CIRCLE (DIN, ASC) | circle, centre 100,100, radius 30. | screen/CIRCLE-drawn.png: NOT reopened, taken while drawing |
| ARC (DIN) | arc, centre 100,100, radius 30, from 0 to 90 degrees anticlockwise. Pair of CIRCLE. | screen/ARC-drawn.png: NOT reopened, taken while drawing |
| RECT (DIN) | rectangle 50,50 to 110,90. | screen/RECT-drawn.png: NOT reopened, taken while drawing |
| HATCH1 (DIN, ASC) | the rectangle of RECT, hatched: one direction, 45 degrees, distance 1, width 1. Pair of RECT. | screen/HATCH1-drawn.png: NOT reopened, taken while drawing |
| DASH (DIN) | the line of BASE in line pattern 2. | screen/DASH-drawn.png: NOT reopened, taken while drawing |
| WIDTH7 (DIN) | the line of BASE in width 7. | screen/WIDTH7-drawn.png: NOT reopened, taken while drawing |
| ACT7 (DIN, ASC) | the line of BASE on layer 7, which is the active layer. | screen/ACT7-drawn.png: NOT reopened, taken while drawing |
| MULT (DIN, ASC) | one multiple line along y 100 from x 50 to 150, stored as three lines: y 100 (width 3), 105 and 95 (width 2). | screen/MULT-drawn.png: NOT reopened, taken while drawing |
| TEXT3 (DIN) | the text "Text" at 50,50, size 3 (3.5 mm), colour 3, oblique. | screen/TEXT3-drawn.png: NOT reopened, taken while drawing |
| TEXT5 (DIN) | the same in size 5 (7 mm). The text colour went to 5 with it. | screen/TEXT5-drawn.png: NOT reopened, taken while drawing |
| ANGLE45 (DIN, ASC) | the text "Slope 45" from 50,50 in the direction of 150,150 (two points), size 3, roman. The .ASC was read: one TEXT record, 50,50, angle 45.0, `Slope 45`, size 3, font 0. | screen/ANGLE45-drawn.png: NOT reopened, taken while drawing |
| FEET (DIN) | units feet; one line from 1,1 to 1.5,1 (feet). | screen/FEET-drawn.png: NOT reopened, taken while drawing |
| DIMROM (DIN) | one linear dimension 50,50 to 110,50 (level -1, reads 60), roman. | screen/DIMROM-drawn.png: NOT reopened, taken while drawing |
| DIMOBL (DIN) | the same, oblique. | screen/DIMOBL-drawn.png: NOT reopened, taken while drawing |
| COORD3 (DIN) | coordinate dimensions from 50,50 to x 110, 170 and 230 (60, 120, 180). | screen/COORD3-drawn.png: NOT reopened, taken while drawing |
| DIMDIA (DIN) | circle of CIRCLE with a diameter dimension (reads φ60), level reference 100,150. | screen/DIMDIA-drawn.png: NOT reopened, taken while drawing |
| DIMANG (DIN) | lines 50,50-150,50 and 50,50-110,110 and an angle dimension that reads 180 degrees: both legs were taken from the level line. Kept for that case; DIMANG45 is the intended one. | screen/DIMANG-drawn.png: NOT reopened, taken while drawing |
| DIMANG45 (DIN, ASC) | lines 50,50-150,50 and 50,50-110,110 and an angle dimension between them that reads 45°. Made in a copy of the database with the samples; the project name in the header is 16 blanks all the same. | screen/DIMANG45-drawn.png: NOT reopened, taken while drawing |
