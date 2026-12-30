# Test drawings: Technobox CAD4 bhv Edition 4.1 (Feb 5 1996), by Technobox Software GmbH

Drawn in the program under Windows 3.1. Sheet A4 landscape (297 x 210 mm), 1:1, mm; origin bottom left.
Pen 4 (0.50 mm) and solid line unless said. Coordinates typed in as absolute values.
`screens/NAME.png` shows NAME.TCD opened again after restarting the program (TEILE.TCB has no picture of its own;
SYMBOL.png shows its symbol placed). DIMS2 and SYMBOL were drawn with the mouse, so their coordinates are within
about 1 mm of the figures given.

| File | Contents |
|---|---|
| LINE.TCD | one line (20,20)-(120,80) |
| LINEPEN.TCD | same line, pen 6 (1.00 mm) |
| LINETYPE.TCD | same line, 4th line type (dash-dot) |
| RECT.TCD | rectangle (20,20)-(80,60) (stored as 4 lines) |
| CIRCLE.TCD | circle centre (100,100), radius 30 |
| ARC.TCD | arc centre (100,100), radius 40, 0 to 90 degrees |
| ELLIPSE.TCD | ellipse centre (100,100), half axes 60 and 30 |
| ELLARC.TCD | elliptical arc, same centre and axes, 90 to 180 degrees |
| POLYLINE.TCD | open polyline (20,20) (60,80) (100,20) (140,80) |
| POLYGON.TCD | hexagon, centre (100,100), corner (130,100) |
| CURVE.TCD | spline, points (20,50) (60,100) (100,40) (140,90) (180,50), default settings (stored as lines) |
| CHAIN.TCD | chained tangent arcs through (20,50) (60,70) (100,50) (140,70) |
| TEXT.TCD | "TEXT ABC 123" at (30,100), Arial, height 5, angle 0 |
| TEXT2.TCD | same text and point, height 10, angle 30, italic |
| DIM.TCD | line (20,20)-(120,20) with a linear dimension "100", text placed at (70,40) |
| DIMCIRC.TCD | circle centre (100,100), radius 30, with diameter dimension "60" |
| HATCH.TCD | rectangle (20,20)-(80,60), hatched with the default pattern (clicked inside) |
| COPY.TCD | circle centre (100,100), radius 20, and its copy (Kopiere) at (160,130) |
| SCALE.TCD | that circle after Vergrößere (centre fixed, X factor 2, Y 1): ellipse, half axes 40 and 20 |
| ARCCW.TCD | clockwise arc, centre (60,100), from (100,100) to (60,140); clockwise elliptical arc, centre (180,100), half axes 50 and 30; "ERSTE ZEILE" at (20,40) and "ZWEITE" below it (Text unter Text) |
| FILLET.TCD | two corners of 40 mm lines: chamfer 10 at (60,100), fillet radius 10 at (140,100); one line (180,100)-(260,100) |
| DIMS.TCD | dimensions: outside "40", left "10", right "10" (lines at y=180); angle "45" inside and outside (y=100); radius "R20" inside and outside (circles at (40,40), (110,40); third circle (180,40) bare); leader "NOTIZ" from (200,100) |
| DIMS2.TCD | circles r30 at (60,100) and r20 at (160,100); single tangent to the first; two 45 degree line pairs from (200,30) and (200,130) with the angle dimensions "Winkel links" (lower) and "Winkel rechts" (upper); diameter "60" (Kreis innen) and "40" (Kreis außen) |
| SYMBOL.TCD | one placed symbol "quadrat" (square of about 30 mm with a circle, lower left near (40,101)), placed from the library TEILE.TCB; stored as one group (type 20) with its 4 lines and circle |
| TEILE.TCB | symbol library with the one symbol "quadrat" (made with Symbol definieren, reference points at the two lower corners); loaded in the Navigator after a restart |
| LINE.DXF | DXF export of the line: **the program writes an empty ENTITIES section** |
| HATCH.WMF | Datei > Metafile speichern of HATCH.TCD (not reopened) |

Every TCD also holds the program's own base drawing data (from CAD4BHV.TCD: macro variables, paths from the
maker's machine) and its own path, `C:\CAD4BHV\NAME.TCD`. No names or paths of ours.
COPY, SCALE, ARCCW and FILLET were renamed after saving: inside, the path says CP3, SC3, CONS5 and CONS3.

## bell-crank/ (the drawing made in the film, 30 December 2026)

Inch drawing, sheet 11 x 8.5 (letter landscape), 1:1, program units `Zoll`; origin bottom left. An L-shaped bell crank:
pivot at (3.5, 2.5), end holes at (7.5, 2.5) and (3.5, 6.5); outline radius 1.25 at the pivot and 0.75 at the ends,
common tangents between them, inside corner fillet 0.75; holes 0.75 (pivot) and 0.50 (ends) diameter; the plate
hatched at 45 degrees; two length dimensions "4", three radius dimensions, two leader notes and two lines of text.
The second arm is a mirror copy (Spiegle) of the first.

| File | Contents |
|---|---|
| BELLCRNK.TCD | the drawing, saved during the film |
| BELLCRNK.png | BELLCRNK.TCD opened again after restarting the program |
| BELLCRNK.WMF | Datei > Metafile speichern of the reopened drawing (not reopened) |
| BELLCRNK.DXF | DXF export of it: **empty ENTITIES section**, as this edition always writes |
