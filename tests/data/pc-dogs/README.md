# PC-DOGS test drawings

We drew all of these for this purpose, in the free edition of PC-DOGS 3.1B for DOS, from January 1988. There are no names in them. The letters in them are text, and not strokes.

- `NAME`, with no extension, is the program's own drawing.
- `NAME.CPS` is the same drawing as text, made by the program ("Compress" in its main menu).
- `NAME.PLT` is its plot file, for a few of them. The initials `XX` and the date 1 January 1988 in it were set for this.
- `NAME.HP` is that plot as HP-GL, which `HPGL.EXE` from the same disks sent to the plotter port. 40 steps are 1 mm.
- `SSPUBL` holds the symbols that the drawings use, all ours. The drawings can be read without it.
- `screen/` has each drawing as the program showed it after a restart. It draws small letters as a bow tie. The circle with a cross at 0,0 and the frame are the screen's.

Sizes are mm on paper, as they are in the file. Positions are x,y from the lower left corner of the sheet, y up. The sheet is 420 by 297, the unit is mm, the scale is 1:1, and everything is in view 1 with pen 1 in a solid line, except where it says so.

| File | What is in it |
|---|---|
| EMPTY | Nothing |
| L2 | Lines 20,30 to 120,30 and 40,60 to 70,110 |
| TYPES | Lines from x 20 to 120. Solid at y 20, short dashes 40, chain 60, long dashes 80, barbs 100, wavy 120 |
| TABLES | Two line types of the drawing's own. 5,2,1,2 at y 30 and 10,3 at y 40, from x 20 to 120. With pen 2, "SIX" at 20,60, 12 high, and "SEVEN" at 20,90, 8 high |
| PENS | Lines from x 20 to 120. Pens 1 to 7 at y 20, 40 ... 140, and construction at 160, which isn't plotted |
| ARCS | Arcs of radius 30. Centre 60,60 from 0 to 90 degrees. Circle at 160,60. Centre 260,60 from 0 to -90, clockwise. An arc through three points, 60,160 90,190 120,160, so half a circle clockwise |
| BENDS | A smooth curve through 40,60 70,90 110,90 140,50 200,70, and another through 40,180 70,210 120,190 180,240 220,230. Both are chains of arcs |
| TEXT2 | At x 40: "Az 12-3" y 40, 3 high. "TWO MM" y 60, 2 high. Then 5 high: "FIVE" y 80, "SLOPED" y 100 in slanted letters, "LINED" y 120 underlined, "TURNED" y 140 at 30 degrees. At x 200: "MIDDLE" y 40 centred there, "RIGHT" y 60 ending there, "PEN 3" y 80, "PRICE=4" y 100 as a property, "BIG" y 120, 15 high. "ROW ONE" y 180 and "ROW TWO" y 174, 3 high |
| CORNER | Two corners of lines, at 20,20 and 120,20, 60 to the right and 50 up. The first is rounded with radius 10, the second cut from 120,26 to 129,20. A construction point stays at the old corner. The changed lines are still in the file, as deleted |
| POINTS | Construction points at 30,40 and 50,70 |
| HATCH1 | A box 40,40 to 120,100 with single lines at 45 degrees |
| HATCH2 | The same box with a hole, centre 80,70 radius 15, and lines 8 apart |
| HATCHES | Ten boxes of 50 by 30 with the hatchings HA2 to HA11. Lower left corners at x 20, 90, 160, 230 and y 20, 70, and at 20,120 and 90,120. The last one is shading, with very close lines. More than one block of data |
| GONE | Lines from x 20 to 120 at y 30, 50 and 70. The one at 50 is deleted, and still in the file |
| GONE2 | The same and then a line 200,30 to 240,30, which comes after the deleted one |
| MOVED | A flag (see SYMMAKE) with "FR", moved from 40,40 to 140,60. The box for that didn't hold the point of the flag, so its two lines stayed behind. All five old objects are still in the file, as deleted |
| PACK1 | MOVED after "Compact Drawing File". The same without the deleted objects |
| CHANGE | A line 20,20 to 80,20, changed to a chain line with pen 2, and the text "OLD" at 20,60, changed to "NEWER". The line was changed in place, the text was deleted and written again |
| COPIES | The flag with "FR", and a copy at 140,100, 1.5 times as large, turned by 45 degrees clockwise. The box round the original cut through it, so the copy has only the pole, the arc and the text |
| MIRROR | The flag with "FR", a chain line 100,20 to 120,120, and the mirror image of it, also in part only. The text isn't mirrored, only turned, and is now held at its right end |
| DIM1 | A box 40,40 to 120,100 with its width, 80 |
| DIM2 | The same with a circle, centre 80,70 radius 15. The height 60, a single arrow from 20,150 to 50,170, a diameter and a radius |
| DIM3 | Lines 60,60 to 140,60 and 60,60 to 110,110. A slanted length, a note "HOLE" with an arrow, 80 with the tolerance 0.1, and a length with the text "ABOUT 80". The file has `80*0.1`: the program writes `*` for the plus-minus sign and draws it as one |
| DIM4 | The same lines. The angle of 45 degrees from the inside and from the outside, 80 with the arrows outside, 70.71 along the slope. A circle, centre 250,80 radius 30, with diameter 60 and radius 30 |
| DIM5 | A line 60,100 to 140,100 with the length 80 four times. No projection lines at y 80, short ones at 60, long ones at 40, and a gap of 8 at 120 |
| DIM6 | Three lines from 40,100, 60, 130 and 200 long. 60 and 130 from the same edge, and 60, 70 and 70 in a chain |
| SCALE | A line of 100 at 1:2, so it is 50 on the paper, with its length 100 |
| UNITS, UNITM, UNITI, UNITF | A line, typed in cm, m, inches and feet. 20,30 to 120,30 in the first two, 25.4,50.8 to 152.4,50.8, and 30.48,60.96 to 182.88,60.96 |
| A4 | L2's first line on a sheet of 297 by 210 |
| VIEWS | Lines from x 20 at y 30 in view 1, and at y 50 and 70 in view 0 |
| GRID | A line 20,40 to 60,40. View C holds a grid of construction lines, 20 apart |
| BIG | 99 upright lines in view 1 and 99 in view 0, drawn in turn, so that the blocks of the two views alternate |
| TILES2 | A sheet in 2 by 2 tiles, each with its own blocks. Lines 250,60 to 190,60, 330,160 to 330,100 and 230,180 to 290,180. A circle, centre 212,200 radius 10. "MIDDLE" at 200,40, "UP" at 300,160, the length 60, and the symbol TAG at 205,20 and 300,220 |
| SYMMAKE | The flag: 40,40 to 40,80 to 65,72 to 40,64, and an arc, centre 50,50 radius 5, from 0 clockwise for 270 degrees. It was made into the symbols FLAG, FLEX (can be stretched) and STIFF (can't be turned) and the shape PIECE. The first drawing of it is still in the file, as deleted. So are the headers of FLAG and FLEX. The objects that belong to those two aren't marked as deleted themselves, but the program drops them too when it compacts the drawing. Only STIFF is left then |
| SYM1 | FLAG at 40,40 |
| SYM2 | FLAG at 40,40, and mirrored at 240,40. (One at 140,40 wasn't drawn, because its box would have left the sheet.) FLEX at 40,140 twice as high, and at 140,140 stretched both ways. STIFF at 240,140. The shape PIECE at 300,140, which was made from STIFF. A shape has no header, so only that of STIFF is there |
| ROT2 | FLAG at 60,100 turned and enlarged a little, and at 160,100 lying down |
| SYMMAKE2 | The symbols TAG (a box with two properties), BASE (can be skewed, made from FLAG and a line) and LINKED being made |
| SYM3 | TAG at 40,40 with the property PART=BOLT. BASE at 40,100, skewed, so that its arc became six arcs, and at 140,100. LINKED at 200,40 and 260,60, joined by a line |
| DXF1 | `PLAIN.DXF` read by the program. The two dashed objects came in solid. The two deleted lines belong to a block that it made into a symbol |
| PLAIN.DXF | The file that we wrote for that: two lines, a circle, an arc, "PLATE", and a block that isn't placed |
| PLATE | The practice piece, a cover plate of 120 by 60 with corners of radius 10, a hole of 30, two holes of 8 that are 64 apart, centre lines, four dimensions and a line of text |
| RACK | A rack for drill bits, drawn by `RACK.PAR` with the answers 8, 3 and 6: eight holes from 3 to 10 mm, 6 apart, in a block of 106 by 20, with its length |
| RACK12 | The same file with 12, 3 and 6, so holes to 14 mm and a block of 180 |
| RACK.PAR | The parametric symbol for both, which we wrote. A text file. Nothing in the two drawings points to it |
| MANGLE | The drawing from our film: an old gear wheel of a laundry mangle, the new one beside it, and a cut through the new one. Coordinates below |
| MANGLE20 | On the way to it: the old wheel, both rollers and the centre lines in view 1, and a wrong wheel with 20 teeth in view 0. The wheel's answers are 20, 10.5, 9 |
| MANGLE18 | The same with 18 teeth in view 0. The answers are 18, 10.5, 10 |
| MANGLE11 | The same 18 teeth half an inch farther out. The answers are 18, 11, 10, so it differs from MANGLE18 in one of them |
| WHEEL24, WHEEL40 | Two more wheels from the same file, in view 1, with the answers 24, 8, 0 and 40, 8, 4.5 |
| WHEEL12 | The same with 12, 8, 0. That is too few for this tooth: its two sides cross before the tip, so the arc over the tip goes 0.75 degrees clockwise. The screen shows each of these arcs as a full circle, but the plot has it as 0.75 degrees. `screen/WHEEL12.png` is therefore no reference for them |
| WHEEL.PAR | The parametric symbol for all these wheels, which we wrote in the program's own editor. A text file, with each line filled up to 80 characters |

Dimensions are finished drawings of their own. They keep the number as text and don't know what they measure.

## MANGLE

All sizes here are inches, on the same sheet of 420 by 297 mm (`FA15`). In the file they are mm.

- **A wheel** from `WHEEL.PAR` has its middle at y 6. It asks for the number of teeth N, the x of the middle, and a turn in degrees. The roller's radius is N/8. The tips are 0.35 outside of it and the bottoms of the gaps 0.45 inside. Each tooth is four arcs that join: one side, the tip, the other side and the bottom. So a wheel is 4N arcs, solid, all with the wheel's middle or a point at 0.97964 N/8 from it as their centre.
- **Old wheel:** 30, 4.5, 0. So it is 8.2 across. The roller is a circle of radius 3.75 in a chain line.
- **New wheel:** 18, 10.5, 10. So it is 5.2 across. The roller is a circle of radius 2.25 in a chain line. A trial wheel in view 0 was deleted three times, and 224 objects of those are still in the file as deleted.
- **Centre lines**, chain lines too: 0.2,6 to 13.1,6, then 4.5,1.2 to 4.5,10.4 and 10.5,1.2 to 10.5,9.2.
- **Hole and hub:** an arc of radius 0.5 round 10.5,6 from 104.48 degrees for 331.04. The slot goes 10.375,6.484 to 10.375,6.625 to 10.625,6.625 to 10.625,6.484. The hub is a circle of radius 1.
- **Cut faces:** 13.9,6.625 to 15.9,6.625 to 15.9,7 to 15.4,7 to 15.4,7.8 to 13.9,7.8 and back. The lower one: 13.9,5.5 to 15.9,5.5 to 15.9,5 to 15.4,5 to 15.4,4.2 to 13.9,4.2 and back. Both are hatched, 0.12 apart.
- **Teeth in the cut:** 13.9,7.8 to 13.9,8.6 to 15.4,8.6 to 15.4,7.8, and 13.9,4.2 to 13.9,3.4 to 15.4,3.4 to 15.4,4.2, not hatched. The hole's ends are x 13.9 and 15.9 from y 5.5 to 6.625, and a line at y 6.5 is the edge of the slot. The centre line is 13.7,6 to 16.02,6.
- **Text**, 7 mm high: "NEW, 18 TEETH" at 10.8,2.2 and "OLD, 30 TEETH" at 0.4,0.6. The first try at "NEW, 18 TEETH", 5 mm high, was undone.
- **Dimensions:** 6 between the middles, 5.2 across the new wheel, 1.5 for its thickness, 2 with the hub, 2 across the hub, and the note "SHAFT 1, KEY 1/4 X 1/8" that points to 10.6,6.6.

Every file here was opened again in the program after saving. `MANGLE.PLT`, `MANGLE.HP`, `WHEEL12.PLT` and `WHEEL12.HP` are the plot files and the plotter output.
