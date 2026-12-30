# MultiCAD 1.30 (Atari ST) test drawings

Made 29 December 2026 in the public domain version 1.30 of MultiCAD, by James H. Taylor (1993-1995). Each `NAME.MDF` is the drawing, `NAME.INF` the settings file the program writes with it (746 bytes), `NAME.png` the drawing opened again after a restart (640x400 mono screen).

Units are inches and the page A4 unless said. Coordinates are from the page origin, y upwards. "Hollow" means no fill. All are on level 1 unless said.

| Name | Exactly what is in it |
|---|---|
| LINE | one thin line (1,1)-(4,2), solid |
| LINEDASH | the same line in the second line style (dashed/dotted) |
| LINEARR | the same line with an arrowhead at the end point |
| LINELV2 | the same line on level 2 |
| LINETHK | the same line as "Thick", width 0.2: saved as a 4-point polygon, filled with the brick pattern |
| RECT | one rectangle at (1,1), width 2, height 1, brick fill |
| RECTNOFL | the same rectangle, hollow |
| CIRCLE1 | one hollow circle, centre (3,2), radius 1 |
| CIRCLE15 | the same, radius 1.5 |
| ARC90 | one arc, centre (3,2), radius 1, 0 to 90 degrees |
| ELLIPSE | one hollow ellipse, centre (3,2), horizontal radius 2, vertical radius 1 |
| POLYGON | one hollow polygon, a triangle clicked by hand. The file has 5 points: two corners are stored twice |
| PLINE | one polyline of 3 segments (4 points), zigzag, clicked by hand |
| TEXTV | vector text `ABC123`, font "Line", size 0.5, at (1,2), level 4 |
| TEXTB | Atari bit image text `ABC123` at (1,2), level 4. Very small in the picture (low zoom) |
| GRID208 | 208 rectangles 0.2 x 0.15, brick fill, 13 across and 16 up, spacing 0.4, first at (0.2,0.2). 4992 bytes of records: just under the 5k limit |
| OVER5K | GRID208 plus one rectangle 0.2 x 0.15 at (3,7): 5016 bytes, over the limit. It loads, then the program blocks editing. The limit alert covers part of the picture |
| DIMH | the RECT rectangle plus one horizontal dimension (Alt+2) with default settings (Measure off, so no number): two vertical leaders and a dimension line with arrows, left of the page, x -1.50 to -0.20, y 1.40 to 2.64. The Dim setup box shows level 5; the lines read back as level 6 |
| IMPDXF | our `IMPDXF.DXF` imported: line (20,20)-(120,20), circle centre (60,60) radius 20 (stored as an arc 0 to 359.9), text `ABC123` height 8 at (30,100). Units mm, page 297 x 420 |
| IMPCADJA | our `IMPCADJA.ASC` imported: lines (20,20)-(120,20)-(120,80), circle centre (60,50) radius 20 (arc 0 to 360), text `ABC123` height 8 at (30,90). Units mm; lines and circle land on level 11 |
| CHECKERS | the checkerboard of the film (30 December 2026), page A2 landscape (stored as 420 x 594 mm). 120 records. Level 1: 34 rectangles (frame 14 x 14 at (1.5,1.25) in the stripe fill, white-looking hollow 12 x 12 at (2.5,2.25), 32 dotted squares 1.5 x 1.5) and 65 circles (12 white checkers of radii .5 and .35; 12 black of solid .5, hollow .35, solid .28; one spare of each at x 19, y 4 and 6). Level 4: vector text `FEED STORE` (.9) at (16.25,12.5), `CHECKERS` (.9) at (16.25,11), `1 1/2 IN. SQUARES` (.6) at (16.25,9). Level 5: three dimensions reading 14.0, 12.0 and 1.5 (9 lines, 6 polylines for arrows, 3 vector texts). Picture: loaded after a fresh start of the program |

`IMPDXF.DXF` and `IMPCADJA.ASC` were typed by us, not written by MultiCAD. This copy cannot export either format (see `../notes/explored.md`).
