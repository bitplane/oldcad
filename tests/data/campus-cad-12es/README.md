# Campus CAD 1.2a test drawings

Drawn by us in Campus CAD 1.2a (digital workshop, Bochum; Spanish translation credit Domingo Querol). A5 landscape (210 x 148 mm), scale 1:1, coordinates in mm from the lower left, pen 3 solid unless said. `NAME-CAD.png` is each file loaded again after restarting the emulator (drawing area only; the two thin crossing lines are the cursor).

| File | What is in it |
|---|---|
| ONE.CAD | one line (20,30)-(80,30) |
| STYLES.CAD | six lines x 20-80, y 80 down to 30: Ocup, M_larg, M_P, S_2_P, M_cort, Punto |
| PENS.CAD | eight solid lines x 20-80, y 100 down to 30: Lapiz 1 to 8 |
| SHAPES.CAD | rectangle (20,20)-(60,50); triangle with side (80,20)-(110,60); polygon (130,20) (150,50) (170,40) (180,80) |
| CIRCLES.CAD | circle r10 at (40,100); counterclockwise arc r20 at (100,100), 135°; clockwise arc r20 at (160,100), 225°; three-point arc (20,40)(40,60)(60,40); two chained three-point arcs from (90,30), each +20,+15 then +20,-15 |
| CONSTR.CAD | line (10,50)-(70,50); right corner filleted r10; right corner chamfered 10x10; two crossing lines trimmed to a corner at (150,110); two lines from (110,30) to (160,30) and (140,70) |
| TANG.CAD | circles r20 at about (50,90) and (141,90) and a concentric r25 round the first; line touching both circles on top; horizontal tangent under the second; radial line below the first. Points were placed with the mouse, so values are not round |
| DIMS.CAD | lines (20,40)-(80,40) and (20,40)-(20,90), circle r15 at about (141,70); linear dimension 60.0, angle 90.0, radius R15.0 |
| TEXT.CAD | "ABCabc123" (default height) at (20,100); 7 mm: "Height7" at (20,80), "Angle30" at 30°, "Right" (right justified), "Centre" (centred) |
| TEXTUL.CAD | "Height7" twice, 7 mm Cursiva: at y 80 plain, at y 50 underlined. Its upper text differs from TEXT.CAD's "Height7" only in being italic |
| HATCH.CAD | rectangle (30,30)-(90,80) hatched 45Grad Izqda; the file also holds the copied contour as hidden layer 0 |
| LAYERS.CAD | line (20,40)-(80,40) on layer 1 (hidden), line (20,70)-(80,70) on layer 2 (active) |
| COPY.CAD | line (20,40)-(60,40) and its copy moved by (40,100) |
| MIRROR.CAD | L of two lines from (20,30) to (60,30) and (20,60), axis line x=90 from y 10 to 90, and the mirrored copy |
| ROT2.CAD | L at (100,50) (legs 40 and 20) with copies turned 30 and 60 degrees, then both of the rotation's operands kept: six lines in all (30, 60, 120, 150 degrees and the original 0 and 90); centre clicked by mouse, so not quite round |
| CCOPY.CAD | L at (20,30), circle r10 at about (40,100) and its copy at about (30,0), partly off the sheet |
| MOVES.CAD | CCOPY after three moves: circle to about (100,60), horizontal line up 40, vertical line right by 81 |
| MODIG.CAD | lines y 20, 40, 60; circle r15 at about (141,50); text "Uno"; dimension 60.0. The two lower lines changed to M_P, Lapiz 6 with Modi line; line y=60, circle and text then changed together to Ocup, Lapiz 3 with Modi group |
| TOLA.CAD | line (30,40)-(110,40) with linear dimension 80.0 |
| TOLB.CAD | TOLA with the number changed to 100, upper tolerance +1, lower -2 |
| ERA0.CAD | before erasing: lines through (20..100,100), x=60 and x=80, (120..180,100); circles r20 at about (151,100) and (101,50); text "Tres"; line y=20 with dimension 60.0; two short lines x 170-190 |
| ERA1.CAD | ERA0 after erasing: piece of the line between x 60 and 80, a quarter of the first circle, the two short lines (box), the second circle, the text, the dimension |
| SYMB.CAD | one fixed symbol "ELE" holding one line (100,60)-(100,70) |
| SYMB3.CAD | SYMB.CAD with the fixed symbol "ELE" placed twice more: at typed points 40,40 (turned) and 150,40 (lands partly below the sheet) |
| GENERA.CAD | four corners: fillet r10 with trim `keine` (lines stay full); with `erste` (only the first-clicked line shortened); fillet r20 `beide`; chamfer width 20, angle 30 |
| SNAPC.CAD | two lines clicked at nearly the same offsets, grid 10 mm: upper with Raster `Activo` (20,100)-(50,90), lower with `Inactivo` (21.496,73.169)-(58.287,66.969) |
| OURS.SYM | our symbol library with that one symbol |
| HATCH.PLT | Ficha > Plotdatei of HATCH |
| HATCH.PLO | HP-GL written from HATCH.PLT by the HPGL Spooler (all pens, 200 mm/s, offset 0) |

The .PLT and .PLO have no picture: the editor does not open them. They are complete: HATCH.PLT holds the 4 edges and 8 hatch strokes of the visible layer, HATCH.PLO draws the same 12 lines and ends with "SP 0;PU0,0;".

TOLB, ERA0 and ERA1 were each loaded twice more in a freshly started program and open correctly. All .CAD pictures are of the file opened again after a restart. Drawings made after "Ficha > New" have pen 1, those made after a fresh start pen 3.

- `GUITARRA.CAD` (picture `GUITARRA.png`, opened again after a restart): a guitar top drawn for the film. A2 lying down (594 x 420), scale 1:1, zero at 70,210. Dash-dot centre line; outline of five arcs on each side (chain, then mirrored); neck box in short dashes; sound hole r 45 with rings r 50 and r 62; 36 dots of r 4 at r 56, 10 degrees apart (all circles stored as arcs of 360 degrees); bridge 30 x 160 hatched every 5 mm, its outline on hidden layer 0; saddle 80 long; two point-to-point dimensions reading 310.0 and 440.0; text GUITARRA, 14 mm, pen 6. Campus CAD 1.2a.
