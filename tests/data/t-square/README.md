# T-Square test drawings

We drew all of these for this purpose, in the shareware version of T-Square, 2.3 SS from December 1990. There are no names in them. Nearly all positions were typed, so the numbers here are exact.

`fine/` has a second set with smaller drawings, many of them in pairs that differ in one thing; see its README.

`.drw` is T-Square's own drawing and `.seg` its symbol file, version 2.3 SS. `.dxf` and `.plt` (HPGL) were exported by the program from the same drawing. In those, symbols, hatches, arrows and dimensions are broken into lines, and sizes are mm on the paper even at 1:50. The `.plt` files draw all lettering as strokes. `direct.dat` is the program's index of the folder.

T-Square gives drawings numbers, so to open one again it must be called `2.DRW` and so on, and have its line in `DIRECT.DAT`. Here they have the names from that index. Record n of `direct.dat` belongs to `n.DRW`: 2 empty, 3 lines, 4 pens, 5 circles, 6 text, 7 dims, 8 hatch, 9 labels, 10 curves, 11 symbols, 12 nested, 13 exploded, 14 copies, 15 scale50, 16 fillets, 17 tangents, 18 sheeta1, 19 origin, 20 settings, 21 nodes, 22 levels, 23 edited, 24 moredims, 25 fromdxf (called SPARE there), 27 belt. Number 26 was a second copy of 25 and is left out. The drawings with symbols need `gate.seg` and `pair.seg`, since a drawing holds only the name, place and box of a symbol.

Every drawing was opened again from its file in T-Square, and its picture was the same as when it was drawn, except that the arrowheads of dimensions in pen 3 had turned white. Those second pictures are in `screen/`. In them pen 1 is white, 2 blue, 3 green, 4 red, 5 cyan, 6 magenta, and 7 and 8 are both yellow.

All are on an A3 sheet at 1:1 with the origin in the corner, except where it says so. Positions are x,y in mm, y up. An object is on level 1, in pen 1 (white) and line type 1 (solid), except where it says so. Hatching is on level 4, text on 5, dimensions on 6, symbols on 2.

| File | What is in it |
|---|---|
| empty | Nothing. 180 bytes, only the head |
| lines | Eight lines from x 20 to 120. Line k (1 to 8) has line type k, pen k and level k, at y 20 + 15 k. A rectangle 150,30 to 250,90 of four single lines, pen 2, level 15. A rectangle 150,110 to 250,150, drawn as one |
| pens | Eight lines x 20 to 120, y 30, 40 ... 100, in pens 1 to 8. Eight lines x 150 to 250 at the same heights, in line types 1 to 8. Three lines x 20 to 120 in pen 3: y 175 on level 9, y 190 on level 12, y 205 on level 15 |
| circles | Circle 50,50 radius 20. Circle 120,50 radius 30, type 3, pen 2, level 3. Parts of a circle: 60,150 radius 30 from 0 to 90 degrees, pen 3, and 160,150 radius 20 from 90 to 360, pen 4. Arcs through three points: 220,60 280,60 250,90, pen 5, level 4. 220,150 280,150 250,140, pen 6. 320,60 320,120 340,90, pen 8, type 6 |
| text | 14 texts, 8 mm high and 4 mm wide, set by their bottom left corner. "Font 1 Abc 123" at 20,20, the same for font 2 at 20,40 and font 3 at 20,60. "Tall 20 by 10" at 20,80, 20 high and 10 wide. "Turned 30" at 20,115, 30 degrees, pen 2. "Turned 90" at 120,115, 90 degrees, pen 3. "Slant 15" at 150,20, pen 4. "Slant -30" at 150,40, pen 5. "Level 9" at 150,60, pen 6, level 9. The signs !"#$%&()*+,-./:;<=>?@[]^_ at 200,100 after the word Signs. The small alphabet at 200,120, half as wide. The capitals at 200,140, font 2, 5 mm wide. "X" at 200,160. A line of 62 characters at 20,200, 6 high and 3 wide |
| dims | Dimensions in pen 3 with text in pen 1. Nine that read 60.00, from 20,y to 80,y with y 20, 42 ... 196, with arrows 1 to 9. 120 to 180 with a leader line only at the start (y 20), only at the end (y 50) and none (y 80). Upright, 120,110 to 160,140, reads 30.00. Slanting, reads 84.85, for 250,20 to 310,80 and 250,110 to 310,170. 200 to 233.33333 with five decimals (reads 33.33330) and with none in font 2, slant 20. 300,200 to 380,200 with text 10 high and 6 wide in pen 4 |
| moredims | A line 20,20 to 20,60. Three dimensions from that line, 30, 60 and 100 long, at y 80, 90 and 100. A chain of three, x 200, 220, 240, 270 at y 60. All in pen 1 |
| hatch | Rectangle 20,20 to 80,60, hatched in pen 2, 3 mm apart, 45 degrees. Circle 130,40 radius 20, pen 3, 2 mm, 0 degrees. Rectangle 180,20 to 280,90 with two islands, a rectangle 200,40 to 230,70 and a circle 255,55 radius 10, pen 4, 2.5 mm, 90 degrees. Triangle 20,100 80,100 50,150, line type 2, pen 5, 4 mm, 135 degrees, level 7. Half circle 150,100 radius 30 on a line, pen 8, 0.5 mm, 90 degrees, which looks solid |
| labels | Labels with an arrow: "Label", arrow at 20,20, words at 60,50. "To the left", arrow at 200,20, words at 150,60. Balloons: "7", arrow at 20,100, balloon at 60,130. "12", arrow at 200,100, balloon at 150,130 |
| curves | A curve through 20,20 60,60 100,20 140,60 180,20, which became 12 lines. The same points 80 higher as four plain lines. Two lines 220,20 220,60 280,60 with parallel lines 5 mm away on both sides, pen 3 |
| fillets | All in pen 2, radius 20. Three corners, 20,20 20,80 90,80 and the same 100 and 200 mm to the right. In the first the lines were cut off (T), in the second broken (B), in the third left (L). Circle 60,160 radius 30 joined to the line 20,120 to 140,120. Circles 220,160 and 280,160 radius 20 joined by an arc |
| tangents | All in pen 2. Circles 60,60 radius 20 and 150,60 radius 30 with the two outer tangents. Circle 260,60 radius 20 with a line from its top to 340,80. The circles are cut into arcs |
| nodes | Lines 20,20 to 80,60 and 20,60 to 80,20, a line 100,45 to 170,45 on a circle 130,40 radius 20, and circles 220,40 and 245,40 radius 20. The program marked the crossings of each pair with nodes, five in three records |
| symbols | GATE seven times. 20,20. 80,20 twice the size. 170,20 three times as high. 250,20 turned 45 degrees. 330,60 turned 200.5 degrees, level 9. 100,150 mirrored in x. 150,150 mirrored in y |
| nested | PAIR at 50,50, and at 200,50 with scale 1.5 turned 30 degrees |
| exploded | GATE at 50,50, twice the size and turned 30 degrees, broken into three lines and a circle. GATE at 150,50 as a symbol |
| gate.seg | Our own symbol. Triangle 20,20 50,20 35,45 with a circle 35,28 radius 5. Origin 20,20, and both snapping points there too |
| pair.seg | Our own symbol made of others. GATE at 20,20, GATE at 60,20 turned 90 degrees, the text PAIR at 20,60 in pen 2, and a rectangle 60,60 to 80,70 with hatching in pen 3. Origin 20,20, snapping points 50,20 and 20,60 |
| copies | A triangle 20,20 50,20 35,45 and four copies: at 80,20. At 140,20 twice as wide and half as high. At 270,20 mirrored. At 300,20 turned 30 degrees. A triangle 20,100 40,100 30,120 and four more to the right, 35 mm apart. A triangle 280,130 300,130 290,150 and seven more round 250,180, every 45 degrees |
| levels | Lines 20,40 to 80,40 on level 1, 20,120 to 80,120 in pen 2 on level 5, and 120,20 to 180,20 in pen 4 on level 12 |
| scale50 | Scale 1:50. Sizes in this row are the real ones, as typed. Rectangle 1000,1000 to 6000,4000 with dimensions 5000.00 and 3000.00. Circle 10000,3000 radius 2000, hatched in pen 4, 2 mm on paper. Line 8000,6000 to 8000,7000 in pen 3. Text "Scale 1 to 50" at 1000,5000, 8 mm high on paper, pen 2 |
| sheeta1 | A1 sheet. Rectangle 10,10 to 790,570 |
| origin | The origin was moved to 100,50. Lines typed as 10,10 60,10 60,40, so they are at 110,60 160,60 160,90 on the sheet |
| settings | No objects. Every setting has a value of its own. They are listed below |
| edited | What the editing commands leave. Line 20,40 to 80,40 with its end moved to 100,45. Line 20,60 to 80,60 shifted by 10,10. Line 20,80 to 80,80 cut in half. Line 20,100 to 80,100 cut in three. Line at y 120 changed to type 4, pen 2, level 9. Circle 150,40, given a new point on it, so its radius is still 20. Circle 220,40 radius 20 cut in four arcs. Circle 290,40 radius 20 changed to type 2, pen 4, level 2. A quarter circle 150,120 radius 20 with its end moved. An arc 200,120 260,120 230,140 with its end moved, cut in two |
| fromdxf | hatch.dxf as T-Square read it back, with scale 1. Everything is 30 mm further right and higher, and all of it is single lines, circles and arcs in pen 1 |
| belt | A practice drawing, a belt drive. Frame 10,10 to 400,265. Pulley 120,150 with circles of radius 70, 58 and 12 and six holes of radius 10 on radius 36. Pulley 300,150 with circles of radius 30 and 8. The belt is two tangents. Centre lines in type 6, pen 4, level 2. Base 80,30 to 340,45, drawn by eye with the mouse and hatched in pen 8. A dimension of 180.00, labels "140 DIA" and "60 DIA", and the title in font 3, pen 8 |
| saw-drive | The showpiece: a belt drive for a saw, and the pulley to be made. Every size is listed below |
| bolt.seg | The bolt head of saw-drive, our own symbol. A rectangle 484,400 to 516,404, one on it 488,404 to 512,414, and lines 496,404 to 496,414 and 504,404 to 504,414. Made at 1:2, sizes as typed. Origin 500,400, no snapping points |
| arrows | Three dimensions in pen 3. 20,20 to 80,20 with arrow 1. 20,60 to 80,60 with arrow 0, which means none. 120,20 to 126,20 with arrow 2, so narrow that the arrows are outside |
| ring | Two hatched rings, pen 6, 4 mm apart, 45 degrees. Circle 80,80 radius 60 with a circle of radius 24 as the hole. Circle 240,80 radius 60, and in it part of a circle of radius 30 with a slot, 232 to 248 wide and up to y 116. The holes were picked with F9 |

`settings` was saved with these settings. The ones in brackets aren't in the file, as far as we can find.

| Setting | Value |
|---|---|
| Sheet, scale | A2, 1:20 |
| Lines | level 4, parallel lines 2.25 apart (type 2, pen 3) |
| Circles and arcs | level 5 (type 3, pen 4, fillet radius 17.5) |
| Text | height 9.5, width 6.5, pen 6, level 7 (rotation 11, slant 12, line feed 13, font 2) |
| Dimensions | arrow 5, level 8, text 4.5 high and 3.5 wide (leader lines at the start only, 5.5 beyond, pen 7, text pen 5, font 3, slant 14, 4 decimals) |
| Hatching | pen 2, spacing 2.75, angle 33, level 9 (line type 4) |
| Symbols | GATE, scale 1.5 by 2.5, level 10 (angle 35) |
| Copies by box | (scale 3.5 by 4.25, turned 36) |
| Cursor step, grid | (0.125), 6.25 by 7.75 |
| Datum origin | 160,80 |
| Vanishing points | left x 11, right x 22, y 33. Eye point 44,55 |

## saw-drive

Drawn for the film, on an A3 sheet at 1:2. The numbers here are real millimetres, as they were typed. The files hold half of them for positions: the `.drw` and the `.dxf` are in mm on the paper. Letter heights and the hatch spacing are mm on the paper, also as typed.

| Part | Sizes |
|---|---|
| Base | Rectangle 45,60 to 775,90, pen 3 |
| Centre lines | Type 6, pen 4, level 2. 130,200 to 745,200. 215,45 to 215,300. 630,15 to 630,315. 95,455 to 305,455. 200,350 to 200,560. 360,455 to 430,455 |
| Belt | Pen 5. What is left of circles 215,200 radius 40 and 630,200 radius 92, with the two outer tangents |
| Pulleys | Circles 215,200 radius 43 and 630,200 radius 95 |
| Guard | Type 7, pen 7, level 3. 125,90 to 125,290 to 520,325 to 755,325 to 755,90, with the corners at 125,290 and 755,325 rounded, radius 60 |
| Motor and bearings | Pen 3. Circle 215,200 radius 75. Lines 140,90 to 140,102 to 290,102 to 290,90. 525,90 to 525,102 to 595,102 to 595,90. 665,90 to 665,102 to 735,102 to 735,90. Upright lines from y 102 at x 185 and 245 to y 131.3, at x 585 and 675 to y 116.3 |
| Slots | Type 4, pen 3. Lines y 60 to 90 at x 135, 185, 245 and 295 |
| Bolts | BOLT at 160,102, 270,102, 545,102 and 715,102, scale 1 |
| Pulley from the front | Circles 200,455 radius 95, 78 and 30. The bore is part of a circle, radius 15, open at the top for a slot 196 to 204 wide, up to y 473. Six holes radius 16, the first at 200,509, the others copied every 60 degrees |
| Pulley cut open | Middle at 395,455. Rim 20 wide, from radius 78 to 95, with a groove 13 wide at the top, 5 at the bottom and 12 deep. Web 12 wide, open from radius 38 to 70. Hub 45 wide, radius 30. Bore 15, and 18 at the top because of the slot. Hatched in pen 6, 4 mm apart, 45 degrees, level 2. The lower rim is the upper one copied, turned 180 degrees |
| Dimensions | Pen 1, level 6, arrow 2, letters 8 by 5, no decimals. 415, 110, 190, 20 and 45 |
| Labels | Six, letters 8 by 5, level 5: 15 CLEAR, GUARD 30 CLEAR, 6 HOLES 32, HUB 60, BORE 30, SLOTS 50 |
| Title | SAW DRIVE at 520,520, font 3, pen 7, 14 by 8 |
| Note | Seven lines, 8 by 7, from 520,492 down, 18 apart |

`saw-drive.plt` was plotted with level 5 off, so it has no labels, title or note. With them it would hold most of the program's letters as strokes.

`saw-drive`, `arrows` and `ring` were saved later, in folders of their own, so they aren't in `direct.dat`. In `screen/saw-drive.png` the arrows of the dimensions are green. They were white when drawn. The file holds no pen for them, and after opening they get another one.

The dates in `direct.dat` say March 1991, because we had set the PC's date back for those drawings. That turned out not to be needed.
