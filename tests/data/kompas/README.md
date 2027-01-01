# Drawings from KOMPAS-3D LT V8 Plus

All made for these tests, in the 2006 version, by its scripting interface or by hand. They were all opened in the program again after a restart.

`fine/` has a second set with smaller drawings, many of them in pairs that differ in one thing; see its README.

- `*.frw`: flat drawings without a sheet
- `*.cdw`: sheets
- `*.m3d`: parts
- `screen/*.png`: for the corner shoe, the program's screen after the files were opened again. For flat ones, the small picture that the program itself stored in the file. For parts, the program's screen, seen from the corner. `line-endless` has none, as the program stored an empty one.

Millimetres, X right, Y up. Angles run against the clock from the right. Style names: main is the program's Основная, thin is Тонкая. Lines are main unless it says otherwise.

The computer's clock was set to 1 June 2006, so the dates in the files are not real. Every sheet holds the path of the program. The rail bracket's sheets, `sheet-marks` and `sheet-local` hold paths in `C:\draw` too. The corner shoe's sheets hold paths in `C:\shoe`.

## Flat drawings

| File | What is in it |
|---|---|
| `line` | From 0,0 to 30,10 |
| `line-styles` | Level lines from x = 0, at y = 10, 20 and so on to 120, 60 + n long for number n: main, thin, centre, dashed, a wavy one (stored as a curve), helper, thick, dash with two dots, thick dashed, thick centre, thin (as in hatching), ISO dashed |
| `line-endless` | Two endless lines: through 10,5 at 30 degrees, through 0,20 level |
| `points` | Ten points at 0,5, 10,6 and so on to 90,14, one of each kind from 0 to 9 |
| `circle` | Centre 12,7, radius 5 |
| `arc`, `arc-cw` | The same centre and radius, between 30 and 120 degrees: `arc` is the short piece, `arc-cw` the long one, drawn clockwise |
| `ellipse` | Centre 20,10, half axes 25 and 8, turned by 30 degrees |
| `ellipse-arc` | The same, from 20 to 200 degrees |
| `polyline`, `polyline-closed` | 0,0, 20,5, 30,25, 5,30 |
| `rectangle` | Corner at 10,5, 40 x 15, turned by 20 degrees |
| `rectangle-centre` | Corner at 10,5, 40 x 15, with a centre mark |
| `polygon` | Five sides round 20,10, corners 15 from the middle, one straight up |
| `bezier`, `bezier-closed` | Through 0,0, 20,15, 40,5 and 55,30 |
| `nurbs` | Degree 3, control points 0,0, 10,20, 30,25, 45,5 and 60,10. The middle one has weight 3 |
| `contour` | One outline: a line from 0,0 to 40,0, a quarter circle of radius 10 round 40,10, a line from 50,10 to 50,30 |
| `equidistant` | An arc round 20,10, radius 15, from 20 to 160 degrees, and a thin line 4 away from it on the outside |
| `hatch` | Lines at 45 degrees, 3 apart, in the triangle 0,0, 40,0, 40,25. No outline |
| `hatch-hole` | At 30 degrees, 4 apart, in the circle of radius 15 round 20,20, without the circle of radius 6 round 22,18 |
| `hatch-styles` | Patterns 0 to 14, five to a row, 30 apart, the first at the bottom left. Each fills the shape 0,0, 25,0, 25,20, 0,12 |
| `fill` | Orange (240, 96, 32), a circle of radius 15 round 20,20. Green (0, 160, 0), the triangle 50,0, 80,0, 65,25 |
| `macro` | A line from -10,0 to -10,20. A macro with a circle of radius 5 round 10,10 and a thin line from 0,0 to 20,3 |
| `layers` | A line from 0,0, 30 long, on layer 0. Then at y = 10 on layer 1 Walls (red), y = 20 on layer 2 Pipes (blue, locked), y = 30 on layer 3 Notes (green, hidden), y = 40 on layer 4 called Hidden one (purple, not hidden but current). 30, 31, 32 and 33 long |
| `centre-mark` | A circle of radius 12 round 20,10 with its mark |
| `axis-line` | A centre line from 0,0 to 50,10 |
| `text` | "Pipe 25" at 12,7 |
| `text-turned` | "Turned 30" at 10,5, 7 high, width 0.8, turned by 30 degrees |
| `text-paragraph` | "First line", "Second line, 7 high", "Bold and slanted" at 10,40. They were meant as three lines and came out as one |
| `text-styles` | Six texts, 5 high, at y = 0, 10 and so on to 50, each with another style flag |
| `dim-linear` | A line from 0,0 to 40,15 and its size level (40), upright (15) and along it (42,72) |
| `dim-stacked` | The size 40 nine times, 12 apart, from the bottom: 2x40, 40 deep, 40H7, 40 with +0,1 over -0,2, 40H7 with +0,025, underlined, in brackets, in a box, 40mm |
| `dim-arrows` | The size 40 six times, 12 apart, with another kind of end on the left each time |
| `dim-diameter` | A circle of radius 12 round 20,10, size 24 |
| `dim-radius` | An arc of radius 12 round 20,10, from 10 to 130 degrees |
| `dim-angle` | Lines from 0,0 to 40,0 and to 25,30, and the angle 50°12' |
| `dim-height` | A line from 0,0 to 40,0 and a height mark, 15 |
| `roughness` | A line from 0,0 to 60,0 with three surface marks, Ra 3,2: any way, by cutting, without cutting |
| `leader-position` | Position 7, pointing at 5,3 |
| `cut-line` | A cutting line A from 0,30 to 0,-10 |
| `view-arrow` | An arrow B from 10,5 to 25,5 |

## Sheets

Upright A4 in the standard frame, 210 x 297, unless it says otherwise. The frame isn't in the file. Only its number is, and the small picture shows it.

| File | What is in it |
|---|---|
| `sheet-a3` | A3, lying, nothing drawn |
| `sheet-a4-type0`, `sheet-a4-type14` | No frame, and only a border. Nothing drawn |
| `sheet-line` | A line from 50,100 to 80,110 |
| `sheet-views` | Only a border. View 1 "Front", 1:1, at 40,200, and view 2 "Half turned", scale 0.5, turned by 30 degrees, at 120,200: each has a line from 0,0 to 40,10 and a circle of radius 10 round 20,20. View 3 "Detail", 5:1, at 60,100: a line from 0,0 to 8,2 |
| `sheet-marks` | A plate of 80 x 40 with its corner at 60,150, and a circle of radius 10 round 100,170. By hand: a note "2 holes" with an arrow, datum А (a Russian A), a tolerance frame with the sign for concentric, 0,05 and A, two notes above the title block, "Break sharp edges." and "Paint black.", a surface mark Ra 6,3 in the corner, and the title block: Plate, AB-01, Oak |
| `sheet-local` | The same, with a second set of axes called СК 1 |
| `rail-bracket` | Views of `rail-bracket.m3d` from the front, from above and from the side, 1:1, hidden lines dashed. Sizes 60, 50, 8, R5 in the first, 45, 20, 10 and 9 across in the second, 40, 30, 16 across and R10 in the third |
| `rail-bracket-section` | The same with cutting line А through the lower hole and the section А-А, hatched |

## Parts

"Plate" means the outline 0,0, 60,0, 60,20, 20,40, 0,40 on the XY plane, 10 high. Volumes in mm³ follow from the sizes. Steel, 7.82 g/cm³, unless it says otherwise.

| File | What is in it |
|---|---|
| `rail-bracket` | An L of 60 x 50, 8 thick, 40 deep. Two holes of 9 in the foot, 45 from the corner, 10 and 30 deep. A hole of 16 in the upright, 30 high, in the middle. Outer corners of the upright rounded by 10, the inner corner by 5. Drawn by hand, name "Rail bracket", 0.23 kg |
| `solid-box` | From 5,0,0 to 35,20,12. 7,200 |
| `solid-plate` | The plate. 20,000 |
| `solid-turned` | Turned round X: radius 20 up to x = 15, a cone down to 8 at x = 40, then 8 to x = 50 |
| `solid-ball` | Radius 12 round 0,0,0 |
| `solid-ring` | A ring round X, 25 to the middle of a round section of radius 6 |
| `solid-draft` | 30 x 20 pulled up by 12, sides opening outwards by 10 degrees |
| `solid-thin` | 30 x 20 pulled up by 12 as a wall 2 thick, outside the outline |
| `solid-add-cut` | The plate with a round boss of radius 8 at 15,20, 18 high above the plate, so that its top is at z = 28, and a hole of radius 4 at 45,10 |
| `solid-fillet` | The plate, edge at the front above and the upright edge at 60,0 rounded by 3 |
| `solid-chamfer` | The plate, front upper edge cut by 2 and 4 |
| `solid-shell` | The plate hollowed out from the top, walls 1.5 |
| `solid-pattern` | The plate with 4 x 2 holes of radius 2, the first at 6,6, 9 and 12 apart |
| `solid-colour` | The box, orange (240, 96, 32) and half see-through, "Oak", 0.7 g/cm³ |
| `solid-loft` | From a square of 30 at z = 0 to a circle of radius 8 at z = 30 |
| `solid-spring` | A wire of radius 2 along a spiral of radius 15, one and a quarter turns |
| `solid-mirror-all` | The plate and its mirror image, from x = -60 to 60. 40,000 |
| `solid-face-draft` | The plate, front side sloped by 8 degrees |
| `solid-rib` | A foot of 40 x 20 x 5, an upright 5 thick to z = 30, and a rib 2 thick between them |
| `solid-cut-plane` | The plate cut off at z = 6, upper part kept. 8,000 |
| `solid-thread` | A rod of radius 8, 25 high, with the sign for a thread, 12 long, 2 to a turn |
| `solid-two` | Two separate boxes of 20 x 20, one 12 high at 0,0, one 20 high at 40,0. 12,800 |

## The corner shoe

A cast corner for the base frame of a greenhouse, in three states of the part and three of its sheet. All six come from one unbroken drawing session, by hand. Two of the sheet's states are finished steps. The one in the middle holds a size that no longer fits its shape.

**The part**, name "Corner shoe", Сплав АЛ2 ГОСТ 1583-93, 2.65 g/cm³:

- Outline 0,0, 100,0, 100,52, 52,52, 52,100, 0,100 on the XY plane, pulled 26 up and 26 down, so z runs from -26 to 26
- A socket from the end at x = 100, 48 deep: y 6 to 46, z -20 to 20
- A socket from the end at y = 100, 48 deep: x 6 to 46, z -20 to 20
- Hole 1, 7 across, along X from x = 0 to 52, at y = 26
- Hole 2, 7 across, along Y from y = 0 to 52, at x = 26
- The upright edge at 52,52 rounded by 12

The steps of the tree are in the same order: one pull, four cuts, one rounding. The socket at x = 100 comes first, then the one at y = 100, hole 1 and hole 2. Only the holes' heights differ between the files:

| File | Hole 1, z | Hole 2, z | Metal between the holes | Volume, mm³ |
|---|---|---|---|---|
| `corner-shoe-1.m3d` | 0 | 0 | none, they run into each other | 244,425.2 |
| `corner-shoe-2.m3d` | 0 | -8 | 1 | 244,196.5 |
| `corner-shoe-3.m3d` | 8 | -8 | 9 | 244,196.5 |

The volumes are worked out by hand: the outline times 52 is 400,192. Less the two sockets of 76,800 each and the two holes of 2,001.2 each, plus 1,606.9 for the rounding. Where the holes cross in the first one, 16/3 x 3.5³ = 228.7 is shared and counts only once. The program shows 0.65 kg for all three.

**The sheet**, upright A4, 1:1:

- The first view, from above on the part: the part's 0,0 lies at 37,156 on the sheet, so it runs from 37 to 137 and from 156 to 256. Hidden lines dashed
- The second view, from the end of the arm along Y: 37 to 137 and 79 to 131. The part's z points down there, with zero at 105
- Cutting line А through hole 2, at x = 26 on the part, so 63 on the sheet
- The section А-А, hatched: 149 to 201 and 156 to 256. The part's z points right there, with zero at 175

| File | Fits the part | Sizes and what is right or stale |
|---|---|---|
| `corner-shoe-first-size.cdw` | 1 | One size, 26, from the outside at 201 to the middle of hole 1's circle at 175,182. Right |
| `corner-shoe-stale-size.cdw` | 3 | The views and the section are right: the circle is at 183,182 now, and the slot of hole 2 runs from 163.5 to 170.5. The size is stale. It still reads 26 and still ends at 175, where there is no circle any more. The true distance is 18 |
| `corner-shoe.cdw` | 3 | All sizes right. Section: 40, 18, 9 (from the slot's edge to the circle's), 52. First view: 100, 48, R12. Second view: 18 and 26. A note above the title block: "1. Both arms the same. Drill both holes 7, after casting" |

The program doesn't move a size when a view is rebuilt from the part. A reader should keep the 26 as it is in the file, and must not measure it anew.

Each sheet points to `C:\shoe\corner-shoe.m3d`, the name all three parts had when they were drawn. To open one in the program, put the matching part there under that name. If the part's file has another date than at the time of saving, the program draws a cross through each view. The pictures in `screen/` were taken after Вид > Перестроить, which clears the crosses. The views were the same before and after. Each part has two pictures, and `-outside` shows the sides with the holes.
