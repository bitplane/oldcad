# CC-SURVeyor test surveys

We made all of these for this purpose, in the shareware version of CC-SURVeyor 4 (CC-COGO and CC-PLOT, December 1990). The land is invented. There are no names of people or places in them. All numbers were typed, so the ones here are exact. The computed points were compared with sums of our own, and the largest difference was 0.0000002 ft.

| File | What it is |
|---|---|
| `.ccc` | Points, heights, descriptions, lines and curves. Text |
| `.lay` | Layer names, line types, and which points are on which layer |
| `.set` | Plot settings, written when the survey was plotted |
| `.dxf` | Exported by CC-PLOT, "by layer" and with two decimals for heights. `pracobj.dxf` is `practice` exported "by object", so it has colours and line types. For `field` it's the other way round: `field.dxf` is by object and `fieldlay.dxf` is by layer |
| `.plf` | Plot to file on an A sheet, HPGL. `practice-dm.plf` and `field-dm.plf` are the same plots as DM/PL. Lettering is text, not strokes |
| `edited.ccx`, `field.ccx` | Exported points: number, north, east, height, description |
| `contours.net`, `contours.tic` | **Written by us, not by the program.** Only the contour module makes them, and the shareware version doesn't have it. CC-PLOT read them and drew them in the right places |
| `screen/` | The plot on the screen in CC-COGO. After a restart every survey was opened from its file again, and its picture was the same, dot for dot |
| `printed/` | Raw bytes sent to the printer and the serial port. `bound.prn` is a list of points, the way round the boundary, and the area. `practice.prn` is a dot matrix plot, which has points but no lines. `practice-serial.plf` is a pen plot. `field.prn` is a stakeout list, then two ways round with their areas |

Coordinates here are **north, east**, in feet, as in the `.ccc` files. The DXF files have east as x and north as y. Bearings are as typed: N12.3045E is 12 degrees 30 minutes 45 seconds from north towards east. Everything is on layer 1, CONTROL, with line type 1, except where it says so. "Curve 3 4 5" means from point 3 to point 5 round centre 4.

| Survey | What is in it |
|---|---|
| points | Seven points, no lines. 1 at 2000,300 height 12.5 POST. 2 at 2150,300 height 14.25 NORTH150. 3 at 2000,380 height typed as 0, EAST80. 5 at 2075.125,512.0625, no height or description. 7 at 1880,250 height -3.25 LOW. 20 at 2075,420 height 9.999, no description. 99 at 2012.3456789,333.3333333 height 100 LAST. Point 2 is straight above point 1 on the screen, and 3 is to the right of it |
| negative | A four-sided figure across the zero lines: 1 at -120.25,-75.5 height 1, 2 at 80,-75.5 height 2, 3 at 80,24.5 height 3, 4 at -20,24.5 height 4. Lines 1 2 3 4 1 |
| layers | Seven lines going east from east 500, at north 1000, 1020 ... 1120. Line k goes from point k to point k+7 and is on layer k. It is 145 + 5 k long. Layer k has line type k for 1 to 6, and layer 7 has type 4 |
| bound | A boundary walked round from 1 at 1000,5000: N12.3045E 240, S78.1520E 310.55, S8.4010E 95.4, S63.2230W 205.75, N85.1600W 187.20. Points 2 to 6. Point 6 should fall on 1 and misses it by 0.0709. Lines 1 to 6 and 6 to 1. Area of 1 2 3 4 5: 65299.0 square feet |
| curves | From 1 at 500,2000: N40E 150 to 2, curve to the right 65.3 (65 degrees 30 minutes) radius 120, centre 3, end 4, straight on 80 to 5, curve to the left 110 degrees radius 60, centre 6, end 7, straight on 50 to 8. Three lines and two curves |
| curvbig | Two curves that the program gets wrong. From 300,700, direction N30E, to the right 200 degrees, radius 50: points 1 and 2 (the same place), centre 3, end 4. The same from 300,900 with 180 degrees: 10 and 11, centre 12, end 13. The points are right. The file doesn't say which way round a curve goes. The program draws the first on the wrong side everywhere, and the second on the wrong side on the screen and in the plot file, but on the right side in the DXF |
| inters | Points found by crossing lines and circles. 1 at 1000,1000, 2 at 1000,1400, 3 at 1000,1200. 10: N45E from 1 with N30W from 2. 11: N60E from 1 with 250 from 2. 12: 300 from 1 and 200 from 2. 13: tangent from 1 to the circle round 3 with radius 50. 14: centre of the circle through 10 11 12. Curve 20 21 22: radius 40, in the corner between lines 1-10 and 1-2. 23: a crossing of two offset lines. 30 and 31: side shots from 1. Lines 1 10 and 1 12 |
| culdesac | Two turning circles. The first, round 2 at 1173.2050808,1100, comes from 1 at 1000,1000: road 25 to each side, circle radius 45, corners 20. The second is off to the left, at the end 42 (600,1800) of a line from 41 (600,1500): road 20 to each side, radius 45, corners 18 |
| areacut | Triangle 1 2 3 of 8000 square feet: 1 at 1000,2000, 2 at 1000,2200, 3 found by turning a line. Four-sided 11 12 14 13 of 9000 square feet: 11 at 500,2000, 12 at 540,2210, sides N5W and N10E, the fourth side parallel to 11-12 |
| street | A T crossing at 1, a full crossing at 4 and a bend with a bulge at 7, each made by one command. Only curves, since the commands draw no lines. Fillets have radius 25, the bulge 50 |
| lot | LOT-A: 1 at 1000,2000, 2 at 1100,2000, 3 at 1100,2060, curve 3 4 5 with radius 20, 5 at 1080,2080, 6 at 1000,2080. 7914.2 square feet. LOT-B: 11 at 1000,2200, 12 at 1090,2230, 13 at 1120,2330, 14 at 1060,2300, 15 at 1030,2350. 9150.0 square feet. The curve can't be seen as a line in the file: it is only in the curve list |
| roadway | Points 10 and 11 at the edges of a road, 20 to the left and 30 to the right of the bend at 2. Middle line 1000,1000 1200,1100 1250,1300. No lines |
| topo | Heights from angles. 1 at 1000,1000 height 50. 71 to 75 were shot from it in four ways: a rod, zenith angles, stadia and a traverse. No lines |
| station | Points measured along a line from 1 at 1000,1000 with bearing N70E, and along the curve 41 42 43 of radius 100. No lines |
| edited | What the editing commands leave. 1 2 3 4 at 1000,1000 1000,1060 1030,1060 1080,1000 with heights 1 to 4. 11 to 14 are copies, turned by 30 degrees, made twice as big and moved so that 11 is at 1200,1300. Point 8 was deleted, and so was line 1 2 |
| contours | Five points on layer 2 with heights: 1 at 1000,2000 height 10, 2 at 1000,2100 height 10, 3 at 1080,2130 height 18, 4 at 1060,1980 height 16, 5 at 1120,2050 height 22. The net has seven lines, and the contours are at 12, 14, 16, 18 and 20 |
| practice | A practice piece: a field divided in two equal parts. From 1 at 1000,1000: N8.20E 312.40, N76.45E 268.15, S21.30E 214.60, S9.15W 176.25, N89.30W 356.70, points 2 to 6. The area is 115159.6 square feet. Line 1 7 divides it. Posts 20 to 27 stand every 50 feet along it. The boundary is on layer 3 with line type 5, the posts are on layer 4 |
| field | A field with a bend along one side, divided in two equal halves by a fence. More about it below |

**Curves.** A curve is always the short way round from its first point to its last. At exactly 180 degrees that isn't clear, and the program's own outputs don't agree with each other. See `curvbig`.

## The field

`field` is the drawing made in our film about the program. The files are the ones saved while it was recorded, after the last change, and `field.ccx`, `fieldlay.dxf` and `field-dm.plf` were written from them after a restart.

Typed: 1 at 1000,1000, then N10.30E 104.5 to 2, a curve to the right of 58 degrees with radius 190 (centre 3, end 4), straight on 322.4 to 5, S14.15E 284.7 to 6, S31.20W 172.3 to 7. The last side runs from 7 to 1. Point 8 was the end of the traverse, N81.49W 421 from 7. It missed point 1 by 0.127 and was deleted.

| Point | North | East | |
|---|---|---|---|
| 1 | 1000 | 1000 | the start of the fence |
| 2 | 1102.7501 | 1019.0436 | the curve begins |
| 3 | 1068.1254 | 1205.8620 | its centre |
| 4 | 1244.9047 | 1136.2268 | the curve ends |
| 5 | 1363.0647 | 1436.1934 | |
| 6 | 1087.1247 | 1506.2733 | |
| 7 | 939.9535 | 1416.6745 | |
| 9 | 1230.7029 | 1469.8091 | the end of the fence, on the side 5 6, 136.564 from 5 |
| 11 to 30 | | | posts, every 25 along the fence from 1: 11 at 25 and 30 at 500 |

- Lines: 1 2, 4 5, 5 6, 6 7, 7 1 and 9 1. One curve, 2 3 4.
- The whole field has 142569.31 square feet. The triangle 1 5 9 was made to have 34970. The halves are 71284.65 (1 2 4 5 9) and 71284.66 (1 9 6 7).
- The fence is 523.397 long, N63.5047E.
- Layers: the boundary is on 3, BOUNDARY. The fence and point 9 are on 4, renamed FENCE, with line type 2. The posts are on 7, renamed POSTS. Point 3 is on 1, CONTROL, and that layer is switched off in `field.set` (0, where the others have -1).
- CC-PLOT doesn't show or write a layer that's off, so point 3 isn't in `screen/field-plot.png`, the DXF files or the plot files. It's in `field.ccc`, `field.ccx` and `screen/field.png`, since CC-COGO shows it.
- The points agree with sums of our own to 0.0000002 ft, and the ends of the lines in both DXF files agree with `field.ccc` exactly. The plot files are rounded to whole steps, which is less than 0.1 ft here. The scale is 1 inch to 80 ft, on an A sheet.
