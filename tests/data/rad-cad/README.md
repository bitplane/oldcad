# Rad CAD test drawings

We drew all of these for this purpose, in Rad CAD revision 1.01 of April 1990. There are no names in them; the format has no room for any.

`.cad` is the only format that the program writes. Positions are screen dots, y down, as the program showed them, so the numbers here are exact unless it says so. They're on a VGA screen, 639 by 479 in the head, except `ega`, `turnega` and `cga`.

`screen/` has the program's own picture of each. `handpump` has two, one for each position. The VGA ones were made after opening the file again. `ega`, `turnega` and `cga` were photographed when they were saved, and `mirror` too. `ega` and `cga` were later opened on a VGA screen without trouble. The CGA picture is 640 by 200, so it looks flat.

An object that was changed is followed by its state before the change. That second one isn't part of the picture.

"The L" is a closed outline 60,60 140,60 140,80 80,80 80,160 60,160. "The flag" is 60,60 140,60 140,100 70,100 70,180 60,180.

| File | What is in it |
|---|---|
| lines | Four lines: 40,60 to 140,90. 40,120 to 200,120. 240,60 to 240,200. 300,220 to 330,60 |
| polygons | Open: 60,60 160,60 160,140 260,200. Closed: 360,80 500,80 500,120 400,120 400,240 360,240. Closed: 80,300 180,330 60,400 |
| circles | Seven circles. 3, 5, 6 and 8 sides, radius 40, centres 60,80 180,80 300,80 420,80. 18 and 36 sides, radius 60, centres 80,220 and 240,220. 72 sides, radius 90, centre 440,260 |
| boxes | Squares: 40,40 to 120,120, and 370,90 to 430,150. Rectangles: 40,210 to 200,270, and 480,240 to 520,400 |
| paint | Four freehand lines over the same path, from 60,y to 200,y+50, 360,y and 420,y+60, with y 60, 150, 240 and 330. No thinning, then 1 in 5, 1 in 10 and 1 in 20: 56, 12, 7 and 4 points. The points between came from the mouse |
| points | Single points 60,60 100,80 200,60. One group: 300,100 340,140 420,120 440,200 |
| moved | The L, its centre moved from 100,110 to 300,250 |
| copied | The L, and copies with the centre at 300,150 and 450,300 |
| scaled | The L, scaled "uniformly" with the corner dragged from 140,160 to 180,200: twice as wide, 1.8 times as high. The L 300 further right, scaled freely, corner from 440,160 to 420,210: half as wide, twice as high |
| turned | The L three times, 100 lower, and 0, 180 and 360 further right. Turned 30 degrees about X round 100,210, about Y round 280,210 and about Z round 460,210 |
| mirror | The flag, turned 180 degrees about Y round 160,120 |
| steps | The same outline spun eight times round an upright axis, with steps of 10, 18, 20, 24, then 30, 36, 72, 90 degrees. Axes at x 70, 215, 360, 505, from y 60 to 170 and from 250 to 360. The outline is at 40, 20, 30 and 10 to the right of the axis, 0, 30, 70 and 110 below its top |
| axes | Outlines spun with 24 degrees. 120,60 140,100 100,140 round 80,60 to 80,140. 260,100 300,60 340,80 round 260,130 to 340,130. The same 200 lower, with the axis drawn from right to left, 340,330 to 260,330. 480,100 520,80 540,120 round 450,150 to 570,210 |
| spinkind | What can be spun. With 30 degrees: a line 100,60 to 140,120 round x 80. A closed outline 260,60 300,60 280,120 round x 230. An octagon, centre 440,90, radius 20, round x 390. A group of points 100,250 130,280 110,330 round x 70. A single point 300,300 round x 260. With 72 degrees: an open outline 490,260 520,280 500,330 spun round x 470, then again round x 560. Its earlier state is a 3D shape too |
| undone | `moved`, then Undo. The L is back at its first place, and the other state is the moved one |
| twochg | The L, moved to 300,250, then turned -12.5 degrees about Z round 260,200. The earlier state is the moved one. The first is lost |
| cleaned | `twochg` after Cleanup > UNDO. No earlier state |
| erased | The first three lines of `lines`, the second one erased. It isn't in the file |
| merged | `erased` with `polygons` added by Load > Merge |
| overlap | A square 120,120 to 280,280, a triangle 180,180 220,180 200,230 and a hexagon, centre 200,200, radius 50 |
| animate | For Animate. Still: the flag, and lines 60,220 to 200,220 and 400,60 to 480,60. Moving: the flag 180 to the right, its centre moved from 280,120 to 300,150. The flag 200 lower, turned 20 degrees about Z round 60,380. The flag 180 right and 200 lower, turned 60 degrees about Y round 240,320. The flag 360 right and 200 lower, scaled to half the width and 4/3 of the height |
| ega | EGA screen, 639 by 349. A line 40,60 to 140,90. The L 140 further right. A circle of 18 sides, centre 420,120, radius 50. An outline 100,200 120,220 90,280 spun with 24 degrees round 70,200 to 70,280 |
| turnega | `turned`, opened on the EGA screen and saved. All y are multiplied by 349/479. x and z are as before |
| cga | CGA screen, 639 by 199. A line 40,60 to 140,90. A closed outline 200,40 280,40 280,60 220,60 220,140 200,140. A circle of 18 sides, centre 420,90, radius 50. An outline 100,100 120,110 90,150 spun with 24 degrees round 70,100 to 70,150 |
| pump | A practice drawing, a hand pump that moves. See below |
| handpump | The hand pump from the film, which moves. See below |
| leg | A practice drawing, a table leg. The outline 100,150 180,150 190,165 205,140 230,132 250,145 262,165 275,150 300,160 420,175 435,160 450,175 480,180 spun with 18 degrees round 100,200 to 480,200, cleaned up, then turned 9 degrees about X round 290,200. Both states are 3D shapes |

## pump

| Part | Sizes |
|---|---|
| Ground | Line 60,420 to 580,420 |
| Body | 275,150 268,165 282,180 282,370 262,392 250,420, spun with 30 degrees round x 300 |
| Bucket | 150,330 160,412 185,412, spun with 30 degrees round x 195, then turned 15 degrees about X round 195,370 |
| Spout | Closed: 282,215 205,215 190,235 190,255 204,255 204,240 212,232 282,232 |
| Bracket | Closed: 325,165 345,132 345,150 330,190 |
| Handle | Closed: 292,116 345,128 480,175 520,215 512,222 474,186 338,146 290,128. Turned 25 degrees about Z round 340,138 |
| Rod | Rectangle 296,123 to 304,167. Moved so that its centre is at 300,162 |
| Water | Line 197,262 to 197,300. Moved so that its centre is at 197,310 |

Cleanup > UNDO came before the handle was turned, so only the handle, the rod and the water move.

## handpump

Drawn for the film, where it was saved as `PUMP`. It has 12 objects, 4 of them with a second position. Ten dots stand for an inch.

| Part | Sizes |
|---|---|
| Platform | Rectangle 90,402 to 490,446 |
| Body | 280,176 262,182 262,196 270,202 270,396 246,408 246,424, spun with 30 degrees round 290,176 to 290,424, then turned 15 degrees about X round 290,424 |
| Bucket | 144,340 154,424 186,424, spun with 24 degrees round 186,340 to 186,424, then turned 15 degrees about X round 186,424 |
| Spout | Closed: 270,218 208,218 188,228 178,246 178,264 194,264 194,250 202,238 214,234 270,234 |
| Bracket | Closed: 311,200 334,172 338,116 346,111 354,116 354,186 330,240 311,250 |
| Bolts | Two circles of 6 sides, radius 5, centres 322,212 and 322,234 |
| Pin | A circle of 8 sides, radius 6, centre 346,120 |
| Handle | Closed: 280,102 288,96 298,97 346,109 440,136 500,172 534,206 526,214 494,184 434,150 346,131 296,115 284,113. Turned 30 degrees about Z round 346,120 |
| Rod with plunger | Closed: 287,98 293,98 293,296 306,296 306,308 274,308 274,296 287,296. Moved so that its centre is at 290,233, which is 30 down |
| Small pin | A circle of 8 sides, radius 4, centre 290,105. Moved to 290,135 |
| Water | Freehand: 184,265 182,285 182,310 185,336 183,367 182,389 187,392 189,367 189,336 187,303 188,277 189,265. Turned 90 degrees about X round 186,264, so that only a short level line is left of it |

| Position | In the file | Picture |
|---|---|---|
| Handle up, no water | the first of each pair, which the program shows on opening | `screen/handpump.png` |
| Handle down, water | the second of each pair | `screen/handpump-down.png` |

The second picture was made with Undo on the four parts, then Redraw. The point where the handle meets the rod goes from 290,105 to 290.003,135.010, so the two stay together.
