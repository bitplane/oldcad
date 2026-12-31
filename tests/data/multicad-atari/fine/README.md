# MultiCAD 1.30 (Atari ST): fine test drawings

Made 31 December 2026 in the public domain version 1.30 of MultiCAD by James H. Taylor (dated 1993, 1994 and 1995 in its About box), in the Hatari emulator with EmuTOS 1.3. 120 drawings, one kind of thing each. The wider drawings in the folder above (`../`) are not repeated.

## Files

- `NAME.MDF`: the drawing, the program's own format. `NAME.INF`: the settings file the program writes with it (746 bytes: view, sheet, level names and display).
- `MIXED.BLK`, `LSHAPE.BLK`: saved blocks (Alt+D), the other format the program writes: the records of an .MDF without the 64-byte header. `MIXED.BLK` holds the 12 records of `MIXED.MDF`, `LSHAPE.BLK` the two lines of `BLBASE.MDF`. Their coordinates are measured from the top left corner of the box that marked them.
- `MIXED.PCL`: `MIXED.MDF` printed to a file as HP Deskjet, 75 dpi, paper A4, Normal.
- `pictures/NAME.png`: the drawing opened again after a restart of the program (640x400 screen). All 120 were opened and the name in the menu bar checked against the one seen on saving.

## How to read the table

Coordinates are in drawing units from the bottom left corner of the sheet, y upwards. Unless said: inches, sheet A4 portrait, scale 1:1, level 1, hollow, solid thin line, square ends, replace mode. The pictures show the whole sheet (Alt+W), except the `TB*` ones, which are zoomed (Alt+F) because bit image text is tiny otherwise. Positions were typed, except where "clicked" or a dimension, move or block says otherwise; those are good to about 0.02 inch, and the figures given are what the file holds.

**Sheet A3 portrait** instead of A4: `ED*`, `BL*`, `SYM*`, `PG*`, `GUIDE`, `MIXED`, `LA3`. These differ from their own bases only in the thing named.

Pictures that look the same are meant to: the pairs differ only in something that does not show (write mode Tr or Xor, rounded ends at width 1, level, level name, units), the object is invisible or off the sheet (`LNOBK`, `LREV`, `LNEG`, `LBIG`, `LTINY`, `TXEMPTY`, and `EMPTY`), or the program makes no difference (`ELL090`, `BOXNOBK`, `DIMLARR`, `DIMALIGN`).

| File | What is in it | Pair of | Records | Picture |
|---|---|---|---|---|
| EMPTY | empty drawing: the 64-byte header only |  | none | png |
| LBASE | one line (1,1)-(4,2): solid, width 1, square ends, replace mode, level 1. Base of the line pairs |  | 1 line | png |
| LSTY2 | line style 2 (top of the second column) | LBASE | 1 line | png |
| LSTY3 | line style 3 (middle left) | LBASE | 1 line | png |
| LSTY4 | line style 4 (middle right) | LBASE | 1 line | png |
| LSTY5 | line style 5 (bottom left) | LBASE | 1 line | png |
| LSTY6 | line style 6 (bottom right) | LBASE | 1 line | png |
| LSARROW | arrowhead at the start (1,1) | LBASE | 1 line | png |
| LEARROW | arrowhead at the end (4,2) | LBASE | 1 line | png |
| LSROUND | rounded start: not visible at width 1 | LBASE | 1 line | png |
| LEROUND | rounded end: not visible at width 1 | LBASE | 1 line | png |
| LTR | write mode Tr (transparent): looks like LBASE | LBASE | 1 line | png |
| LXOR | write mode Xor: looks like LBASE | LBASE | 1 line | png |
| LREV | write mode Rev: draws nothing visible on the white screen | LBASE | 1 line | png |
| LWID3 | Attributes Width 3 | LBASE | 1 line | png |
| LNOBK | Bk switched off: a white line, so the picture is empty | LBASE | 1 line | png |
| LTHICK | the line as Thick, width 0.5 units, brick fill: stored as a polygon | LBASE, ../LINETHK | 1 polygon | png |
| LNEG | line (-1,-1)-(-3,-2), left of and below the sheet: picture empty | LBASE | 1 line | png |
| LBIG | line (1000,2000)-(3000,4000), far off the sheet: picture empty | LBASE | 1 line | png |
| LFRAC | line (1.234567,0.333)-(2.5,3.14159) as typed | LBASE | 1 line | png |
| LTINY | line (0.001,0.001)-(0.002,0.003): too short to see | LBASE | 1 line | png |
| LPOLAR | Polar line from (1,1), angle 30, length 3 | LBASE | 1 line | png |
| LGRID | line (1,1)-(2,1.5) repeated 3 x 2, spacing 1.5 and 1 | LBASE | 6 line | png |
| ARC090 | arc centre (3,2) radius 1, 0 to 90 degrees |  | 1 arc | png |
| ARCW | arc 270 to 90: across 0 degrees | ARC090 | 1 arc | png |
| ARCREV | arc 90 to 0: the long way round, 270 degrees | ARC090 | 1 arc | png |
| ELLFULL | ellipse (Ctrl+I) centre (3,2), radii 2 and 1, angles typed 0 and 360, hollow |  | 1 ellipse | png |
| ELL090 | the same with angles typed 0 and 90: the Ellipse command ignores them, the records are the same | ELLFULL | 1 ellipse | png |
| EARC090 | elliptical arc (Ctrl+O) centre (3,2), radii 2 and 1, 0 to 90 |  | 1 elliptical arc | png |
| EARC180 | elliptical arc 0 to 180 | EARC090 | 1 elliptical arc | png |
| EARC9027 | elliptical arc 90 to 270 | EARC090 | 1 elliptical arc | png |
| BOXH | rectangle at (1,1), width 2, height 1, hollow. Base of the fill pairs |  | 1 rectangle | png |
| BOXNEG | width -2, height -1 typed at (3,3): stored negative | BOXH | 1 rectangle | png |
| FILL2 | fill: first row, 2nd cell (pattern 1) | BOXH | 1 rectangle | png |
| FILLBLK | fill: solid black (pattern 8) | BOXH | 1 rectangle | png |
| FILLBRIK | fill: bricks (pattern 9) | BOXH | 1 rectangle | png |
| FILLR2 | fill: second row, 1st cell (pattern 13) | BOXH | 1 rectangle | png |
| FILLR3 | fill: third row, 1st cell (hatch 2) | BOXH | 1 rectangle | png |
| FILLWH | fill: last cell, marked WH (hatch 12) | BOXH | 1 rectangle | png |
| FILLNOUT | bricks with the outline switched off (the dotted square) | FILLBRIK | 1 rectangle | png |
| BOXXOR | bricks, write mode Xor | FILLBRIK | 1 rectangle | png |
| BOXNOBK | bricks with Bk off: no difference in the record (a box does not take Bk) | FILLBRIK | 1 rectangle | png |
| CIRBASE | circle centre (3,2), radius 1, hollow | ../CIRCLE1 | 1 circle | png |
| CIRFILL | the circle filled with bricks | CIRBASE | 1 circle | png |
| PGBASE | polygon, a hollow triangle clicked by hand (stored with two corners doubled). Sheet A3 |  | 1 polygon | png |
| PGFILL | the same clicks, brick fill. Sheet A3 | PGBASE | 1 polygon | png |
| PLCLOSE | polyline clicked round a triangle back to its start | ../PLINE | 1 polyline | png |
| TXBASE | vector text ABC123, font Line, size 0.5, angle 0, at (1,2), level 4. Base of the text pairs |  | 1 vector text | png |
| TXFILL | font Filled | TXBASE | 1 vector text | png |
| TXSTEN | font Stencil | TXBASE | 1 vector text | png |
| TXCADJA | font CADja | TXBASE | 1 vector text | png |
| TXA45 | angle 45 | TXBASE | 1 vector text | png |
| TXSIZE1 | size 1.0 | TXBASE | 1 vector text | png |
| TXORI2 | second Orientation button (mirrored left to right) | TXBASE | 1 vector text | png |
| TXORI3 | third Orientation button (upside down) | TXBASE | 1 vector text | png |
| TXLEV7 | text level 7 | TXBASE | 1 vector text | png |
| TXSER | text R with Serial 5: stored as R5 | TXBASE | 1 vector text | png |
| TXLONG | 64 characters, size 0.2 | TXBASE | 1 vector text | png |
| TXPUNCT | punctuation A-b +(c) =5.5,x;y:z?! size 0.4 | TXBASE | 1 vector text | png |
| TXEMPTY | Ok with an empty Text field: a record with an empty string is stored | TXBASE | 1 vector text | png |
| TBBASE | Atari bit image text ABC123, 13 point, scale 1, at (1,2), level 4. Base of the bit image pairs |  | 1 bitmap text | png |
| TB4 | 4 point | TBBASE | 1 bitmap text | png |
| TB6 | 6 point | TBBASE | 1 bitmap text | png |
| TB26 | 26 point | TBBASE | 1 bitmap text | png |
| TBUP | 26 point, second direction button (reads upwards) | TB26 | 1 bitmap text | png |
| TBSC3 | 13 point, Bit image scale 3: stored as 39 point | TBBASE | 1 bitmap text | png |
| TBEFF1 | effect button 1 (thickened) | TBBASE | 1 bitmap text | png |
| TBEFF2 | effect button 2 (light) | TBBASE | 1 bitmap text | png |
| TBEFF3 | effect button 3 (skewed) | TBBASE | 1 bitmap text | png |
| TBEFF4 | effect button 4 (underlined) | TBBASE | 1 bitmap text | png |
| TBEFF5 | effect button 5 (outline) | TBBASE | 1 bitmap text | png |
| DIMHM | horizontal dimension, Measure on, points about (1,1) and (4,2), line at about y 3: reads 2.997. Level 5. Base of the dimension pairs | ../DIMH | 3 line, 1 vector text, 2 polyline | png |
| DIMV | vertical dimension (Alt+3) of the same points, line at about x 2.5: reads 1.010 | DIMHM | 3 line, 1 vector text, 2 polyline | png |
| DIMI | inclined dimension (Alt+1): reads 3.162 | DIMHM | 3 line, 1 vector text, 2 polyline | png |
| DIMSOLID | dimension arrows: second style (solid) | DIMHM | 3 line, 1 vector text, 2 polygon | png |
| DIMOBL | dimension arrows: third style (oblique) | DIMHM | 5 line, 1 vector text | png |
| DIMDOT | dimension arrows: fourth style (dot) | DIMHM | 3 line, 1 vector text, 2 circle | png |
| DIMNOARR | dimension arrows: fifth style (none) | DIMHM | 3 line, 1 vector text | png |
| DIMLARR | leader arrows: second style; with no offset leader the records are those of DIMHM (but for a junk byte) | DIMHM | 3 line, 1 vector text, 2 polyline | png |
| DIMSFX | suffix mm, precision 1: reads 3.0mm | DIMHM | 3 line, 1 vector text, 2 polyline | png |
| DIMBIG | text size 0.4 and arrow size 0.4 | DIMHM | 3 line, 1 vector text, 2 polyline | png |
| DIMNOLDR | 1st and 2nd leader switched off | DIMHM | 1 vector text, 1 line, 2 polyline | png |
| DIMALIGN | Align on: on a horizontal dimension the records are those of DIMHM (but for a junk byte) | DIMHM | 3 line, 1 vector text, 2 polyline | png |
| DIMWITH | Within dimension line on | DIMHM | 4 line, 1 vector text, 2 polyline | png |
| LLEV16 | the line on level 16 | LBASE | 1 line | png |
| LNAMED | level 1 renamed WALLS (the name is in the .INF, the .MDF is as LBASE) | LBASE | 1 line | png |
| LTWOLEV | line (1,1)-(4,2) on level 1 and line (1,3)-(4,4) on level 2 |  | 2 line | png |
| LHIDDEN | the same with level 2 switched off in Display (the line vanished on screen). The .INF differs at 0x0C; on loading, level 2 shows again | LTWOLEV | 2 line | png |
| LMM | units mm, line (25.4,25.4)-(101.6,50.8): the same place on paper as LBASE | LBASE | 1 line | png |
| LCM | units cm, line (2.54,2.54)-(10.16,5.08) | LBASE | 1 line | png |
| LSCALE2 | drawing scale 1:2 | LBASE | 1 line | png |
| LA3 | sheet A3 portrait | LBASE | 1 line | png |
| LA3LAND | sheet A3 landscape | LA3 | 1 line | png |
| GUIDE | Draw guide, vertical, at position 2, level 16 |  | 1 line | png |
| EDTWO | lines (1,1)-(4,2) and (1,3)-(4,4). Base of Delete, Break, Move and Undo |  | 2 line | png |
| EDDEL | Delete primitive on the second line: its record is gone | EDTWO | 1 line | png |
| EDBREAK | Break near the middle of the first line: first half stays in place, second half is added at the end | EDTWO | 3 line | png |
| EDMOVE | Move one end, Cursor junction: end (4,2) to about (5,3) | EDTWO | 2 line | png |
| EDHORIZ | Move one end, Make horizontal: end (4,2) became (4,1) | EDTWO | 2 line | png |
| EDUNDO | Undo key once: the last line is not in the saved file | EDTWO | 1 line | png |
| EDJOIN0 | lines (1,1)-(3,1) and (4,2)-(4,4). Base of the two joins |  | 2 line | png |
| EDJOIN | Join two, At common node: both now end at (4,1) | EDJOIN0 | 2 line | png |
| EDJOIN2 | Join two, Second to first: end (4,2) moved to (3,1) | EDJOIN0 | 2 line | png |
| BLBASE | an L of two lines, (1,1)-(3,1) and (1,1)-(1,2). Base of the block pairs |  | 2 line | png |
| BLPASTE | marked, copied, pasted at (4,8): the position is the top left corner of the marked box | BLBASE | 4 line | png |
| BLMOVE | marked, cut, pasted at (4,8): a move | BLBASE | 2 line | png |
| BLROT90 | the copy turned 90 degrees anticlockwise before pasting | BLPASTE | 4 line | png |
| BLROT30 | the copy turned by 30 degrees | BLPASTE | 4 line | png |
| BLVFLIP | the copy mirrored with F6 (left to right) | BLPASTE | 4 line | png |
| BLHFLIP | the copy mirrored with F7 (top to bottom) | BLPASTE | 4 line | png |
| BLSCALE | the copy scaled by 0.5 | BLPASTE | 4 line | png |
| BLLEVEL | the copy put on level 13 (F9) | BLPASTE | 4 line | png |
| SYMBASE | Mechanical library, the target symbol (5th of the first row), scale 0.1, pasted at (1,3): four primitives, no symbol record |  | 1 rectangle, 1 arc, 2 line | png |
| SYMMECH | the same at scale 0.2, at (2,3) | SYMBASE | 1 rectangle, 1 arc, 2 line | png |
| SYMTRIPL | placed three times in one paste: X No. 3, spacing 2 | SYMBASE | 3 rectangle, 3 arc, 6 line | png |
| SYMROT45 | rotated 45 degrees before pasting at (2,3): lines and arc angles turn, the rectangle does not | SYMBASE | 1 rectangle, 1 arc, 2 line | png |
| SYMSC2 | F8 scale 2 before pasting at (1,4) | SYMBASE | 1 rectangle, 1 arc, 2 line | png |
| SYMARCH | Architectural library, a door with its swing (2nd row, 1st), scale 0.05, at (2,4) |  | 1 rectangle, 1 polyline | png |
| SYMELEC | Electrical library, a transistor (10th of the first row), scale 0.1, at (2,4) |  | 1 polyline, 3 line, 1 polygon, 1 rectangle | png |
| MIXED | box (1,1) 2x1; circle (5,3) r 0.8; line (1,3)-(3,4); arc (5,6) r 1, 0-180; ellipse (2,6) 1 x 0.5; text MIXED size 0.5 at (1,8); horizontal dimension of the box's width; all hollow. Also MIXED.BLK and MIXED.PCL |  | 1 rectangle, 1 circle, 4 line, 1 arc, 1 ellipse, 2 vector text, 2 polyline | png |

## What the program has and this set does not

- **DXF and CADja ASCII export** write nothing in this copy: "[Drawing or clipboard is empty.]". Imports are covered by `../IMPDXF` and `../IMPCADJA`.
- **Regular Polygon and Bezier** do not work on the emulated ST (nothing placed, or a line that stays straight).
- **Tangent, perpendicular, arc fillet, arc radius, regular polyline:** not tried here; by the manual they make ordinary lines and arcs.
- **Text import, serial numbering beyond one, offset leader, grid and edJe switches, snap settings, Shift+F8 (scale drawing), Load block:** not made.
- **Accented characters** were not typed: the keyboard here does not give them.
- **More than 5000 bytes of drawing** cannot be edited in this version; see `../OVER5K`.
- The program has no object handles, groups, block references, images or 3D. Symbols arrive as plain lines, arcs, rectangles and polygons.
