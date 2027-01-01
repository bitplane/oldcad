# MTcad test drawings

We drew all of these for this purpose, in MTcad 2.22 for Windows, from 1998. There are no names in them. The letters in them are text, and not strokes.

- `.dra` is the program's own drawing, saved with its small preview picture. `.par` is a part, its kind of symbol file.
- `.dxf` was exported by the program from the same drawing.
- `.plw` is HP-GL, plotted to a file with the settings that come with the program, for the sheet as a whole.
- `screen/` has each drawing as the program showed it after a restart.

Sizes are the real ones. In a drawing in mm with precision 1, the numbers in the file are millimetres. Positions are x,y with y up. Everything is on an A4 sheet lying down at 1:100, in mm, on layer 1 in line type 1 (solid), except where it says so. "Frame" is the program's sheet frame, four cyan lines from 0,0 to 29700,21000 (14850,10500 in `plan`). Colours: 1 blue, 2 green, 3 cyan, 4 red, 5 magenta, 6 yellow, 7 white, 8 to 15 up to the user.

| File | What is in it |
|---|---|
| empty | Nothing. No DXF |
| lines | Lines from x 2000 to 12000 in line types 1 to 5 (solid, dotted, dashed, chain, chain with two dots), at y 2000, 3000 ... 6000, white. Lines in colours 1 to 15 from x 14000 to 18000 + 200 times the colour, at y 1000 times the colour. Green 2000,8000 to 11000,13500 and 11000,15000 to 2000,9500. Red 2000,19000 to 2000,16000 to 4000,16000 |
| circles | Cyan: 4000,4000 radius 2000. 10000,4000 radius 1500. 15000,3500 radius 1803. 21250,3250 radius 1768. A point 26000,2000. Magenta 6112,10663 radius 2500. Yellow, dashed, 14000,12000 radius 2000 |
| arcs | Anticlockwise from the first angle to the second. 4000,4000 radius 2000, 0 to 90, cyan. 10000,4000 radius 2000, 90 to 0, so three quarters, red. 16500,3500 radius 1581, 341.6 to 161.6, magenta, and the same at 22500,3500, clicked the other way round, yellow. 4100,10900 radius 2102, 334.7 to 177.3, white. 16000,12000 radius 2500, 14.0 to 108.4, blue. 11112,10663 radius 2500, 69.2 to 147.7, green, chain |
| curves | All are short lines. Cyan ellipse, centre 4000,4000, radii 3000 and 1500. Red ellipse, centre 12000,4000, turned. Magenta curve near the points 17000,2000 19000,6000 22000,3000 25000,7000. Yellow curve through 2000,10000 4000,14000 7000,11000 10000,15000. White closed curve round 13000,10000 15000,14000 19000,11000 14000,9000. Green line 21000,10000 21000,14000 27000,14000 27000,10000 with corners rounded to radius 1000, with real arcs. The helper lines of all of them are dotted on layer 255, which is switched off |
| shapes | Cyan: box 5000 by 2000 from 3000,2000, turned 20 degrees. Box 10000,2000 to 14000,5000. Pentagon round 20000,4000. Red double line 600 wide, from 2000,8000 to 9000,9000, 100 off the middle. Magenta lines 5000 long from 12000,8000 (open arrow at the end), 12000,10000 (closed arrows at both ends) and 12000,12000 (dot at the start). Yellow: break line 19000,9000 to 26000,10000, leader 3000,14000 5000,16000 8000,16000, and balloon with radius 500 at 17000,17000 |
| text | "Bay lb" to "Bay rt" on red points at x 10000, 16000, 22000 and y 3000, 4500, 6000, held at left, centre, right and bottom, middle, top. "Shed 12" 3000,3000. 小屋 3000,4500. "Slope" 3000,8000 at 30 degrees, "Up" 3000,11000 at 90, "Down" 6000,11000 at 315. "Gap" 9000,9000 with 300 more between letters. All 400 wide and 600 high a letter, white. Yellow: vertical 平面図 at 14000,17500 and "Post" at 17000,17500, angle 0, so they lie down. Vertical 平面図 at 24500,17500, angle 270, so it stands. ﾄﾞｱ 2.0 at 20000,17000, A棟 12㎡ at 20000,15500, "Exactly 13 ch" at 20000,14000. Cyan: "Garden shed, north wall" 3000,18000, letters 300 by 300. "Font 1" 20000,12500, 600 by 400, second font |
| dims | Frame. White: 5000 between 2000,3000 and 7000,3000, with dots. 3000 upright from 7000,3000. 5000 between 11000,2000 and 15000,5000, with arrows. Magenta chain 2,500 and 4,500 from 2000,9000. Red angle of 45 degrees at 13000,9000. Green circle 24000,10000 radius 2000 with its diameter at 20 degrees and its radius at 110. Dimensions are plain lines, circles and texts in groups 2 to 8 |
| hatch | Frame. 2000,2000 8000,2000 6000,6000 2000,6000 with lines at 30 degrees, 500 apart. Circle 13000,4000 radius 2000, crossed at 45 and -45, 800 and 400 apart. Box 18000,2000 to 24000,6000 with the hole 21000,4000 radius 1000, double lines at 60 degrees, 1000 apart with a gap of 150. Hatches are plain lines |
| layers | Five L shapes, 4000 high and 2000 wide, with their corners at y 2000. x 2000 on layer 3 "Walls", cyan. x 6000 on 4 "Doors", red, the current layer. x 10000 on 5 壁, magenta, hidden. x 14000 on 6 "Fixed", yellow, locked. x 18000 on 7 "Look", white, where points can't be picked. Layers 8 "Empty one" and 40 "Forty" are named and empty. Layer group "House" holds 3 and 4, and is on. "Rest" holds 5 and 6 |
| layergrp | The same, with only the layers of "House" shown |
| text-nopic, layers-nopic | `text` and `layers` saved without the preview. Nothing else differs. No DXF |
| copies | Frame. A triangle 2000,2000 4000,2000 2000,3000 with a circle 2600,2350 radius 300, as group 2. A live copy of it at 8000,2000, one at 14000,2000 turned 30 degrees, and six from 4000,8000, 2500 apart in x and 1500 in y |
| copies-changed | `copies` with one corner of the original moved, 2000,3000 to 2000,4000, and still in group 2. **The copies don't show the two changed lines.** Those are now at the end of the file, and a copy only shows the records of its group that follow one another without a gap. The DXF has the same |
| copies-updated | The same after the command 実体更新 (update the original). All eight copies show the new triangle, the turned one too. The original has moved to records 28 to 31. **The copies say 34 for its first record**, which is past the end of the file, and the program still finds it by the group's number |
| copies-orphan | `copies` without the original. The eight copies are still in the file, pointing to group 2, which isn't there. The program shows only the frame, and says nothing |
| wedge.par | That triangle and circle as a part, with its base point at the triangle's left bottom corner |
| links | Frame. Three linked drawings: `s100` at 2000,2000. `s50` at 10000,2000, twice as large, since its scale is 1:50. `s100` at 20000,2000, 1.5 times as wide, 0.5 times as high and turned 30 degrees. Needs those two files. The two numbers after x and y in each link are the lowest x and y of the linked drawing, and the program takes them off when it places it. **The DXF has the third one unturned**, which is a mistake of the program |
| links-base | Frame. `s100` linked four times, held at another base point: left top at 3000,8000, middle at 12000,8000, left top at 20000,8000 turned 30 degrees, middle at 20000,15000 turned 30 degrees. Needs `s100.dra`. **The DXF has the two turned ones unturned and in another place**, so use the picture for those |
| extras | Frame. `arcs.dra` shown over it, moved by 5000,1000. `note.txt` as a linked text at 2000,10000, letters 400 by 500, on layer 2, yellow. The same text placed as texts at 15000,10000. `flag.bmp` as a linked picture, 6000 by 4000 at 2000,12000. The DXF has the overlay, but not the linked text and picture |
| edits | Frame. A flag 1000,1000 1000,4000 3000,4000 2000,3000 1000,3000 with "Fg" at 1200,1500. Its mirror copy about x 5000. A copy at 12000,2000, half as large and turned 30 degrees. Red corners at 18000,4000 rounded with radius 1000, and at 24000,4000 cut from 24000,3000 to 24500,4000. Magenta: a line 2000,8000 to 6000,9000 and three parallels, 500 apart. A line from 9000,8000 lengthened to the line 14000,7000 to 15000,10000. A box whose right side was pulled to 24000,9000 |
| plan | 1:50. Frame. The practice piece, a garden shed of 4100 by 2900 over the walls, 3950,2950 to 8050,5850. Walls 100 thick on layer 1. Doors 900 and 700 wide on layer 2, yellow. A window on 3, blue. A bench and a shelf line on 4, red. Dimensions 2,662 1,438 and 2900 on 5, green. "Garden shed", "Bench", 小屋 and "1:50" on 6 |

## Pairs that differ in one thing

Each has a cyan line 1000,500 to 3000,1500, a circle 2000,3000 radius 500, and "Ab" at 4000,1000 with letters 200 wide and 300 high.

| File | What differs from `s100` |
|---|---|
| s100 | Nothing. mm, precision 1, 1:100, A4 lying down |
| s50 | 1:50 |
| s1 | 1:1 |
| s2to1 | 2:1. The file holds the scale as -2 |
| sheet | An A3 sheet, upright |
| p01 | Precision 0.1, so the numbers in the file are 10 times as large |
| p0001 | Precision 0.0001, so they're 10000 times as large |
| cm | Unit cm with the same numbers typed, so the shapes are 10 times as large |
| metre | Unit m with precision 0.001. 1, 0.5 to 3, 1.5 and so on were typed, so the shapes have the same size and the file the same numbers |

## Opened and saved again: `written/`

oldcad wrote these, and MTcad 2.22 opened them, showed them as in `written/screen/`, exported the DXF and saved the `.dra` under another name. The records are the same ones that oldcad wrote. Only the part of the drawing on the screen differs.

| File | What is in it |
|---|---|
| made | A new drawing at 1:100. Five lines in the five line types and colours 1 to 5, from 1000,1000, 8000 long and 500 apart. White box 1000,5000 to 5000,8000 on layer 2 壁と柱. Red circle 12000,3000 radius 1500. Yellow arc 16000,3000 radius 1500, 300 to 60 degrees. Green arc 20000,3000 radius 1500, -45 to 90. Points at 24000,3000 and at 12000,7000 12000,8500 12000,10000, with yellow texts held there at their left, centre and right. 平面図 A-1 at 20000,7000, turned 30 degrees. Upright 平面図 at 25000,12000. "Two lines" and "of text". A hatched triangle, as lines. A text of 255 figures. A line on layer 9, hidden. Layer groups "House" and "Notes" |
| copies-edited | `copies` with a yellow line 4000,2000 to 4000,4000 added to the group, which all eight copies show too, and a magenta line in front of it in the file |
| layers-edited | `layers` with 5 renamed and shown, 3 hidden, the last line deleted, and another layer group before the two |
| plan-edited | `plan` with its first text changed to "Changed 変更" |
| jw-plan | `jw-cad/plan.jwc`, from Jw_cad |
