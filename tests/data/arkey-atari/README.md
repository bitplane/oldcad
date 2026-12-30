# Test files from ARKEY CAD 1.30 demo (Arcade Research Groep, Woerden NL, 1987), Atari ST
The demo saves no drawing. These are its outputs (Degas picture, `.lin`/`.pln` line export, `.lst` part list), from our own drawings. `*-screen.png` is the program's screen with that drawing (not a reopened file: it can reopen none of these).

| files | contents |
|---|---|
| SHAPES.PI3, SHAPES.png | Degas picture of the plan: a polygon (right click closed it, so its first side is a diagonal), a circle, two lines, a dimension `2700`, text `TEST TEXT 123`. The black bars and frame pieces in the middle and bottom are left over from the file selector: the program saves them. SHAPES-screen.png is the screen before. |
| BOXPERS.lin/.pln | Save Hidd, perspective view of one box (rectangle of about 3600 x 2200 mm in plan, heights 0 to 2600). 7 lines, 2 faces. |
| LOWPERS.lin/.pln | Pair of BOXPERS: the same rectangle and eye, upper height 1300. 9 lines, 3 faces (the top shows). |
| BOXPAR.lin/.pln | Parallel view of the 2600 box, larger than the window, so clipped: 4 lines forming the window's square -1..1, 1 face. |
| BOXPLAN.lin/.pln | Save Hidd from the plan view of the 2600 box: empty (only the trailing record), 36 and 44 bytes. |
| KNOWN.lin/.pln, KNOWN-screen.png | Save Hidd, perspective view of a box of exact size: 3000 x 2000 mm in plan from the origin (typed with Opt. > Numeric), heights 0 to 2500. 7 lines, 2 faces. Elem Info on it: 6.000 m2, 15.000 m3, 10.000 m. |
| BOXCYL.lin/.pln, BOXCYL-screen.png | Pair of KNOWN with one thing more: the same box (3000 x 2000 mm from the origin, heights 0 to 2500) and inside it a circle, centre 1500,1000, radius 500, same heights (all typed with Opt. > Numeric, index 1). Save Hidd, perspective view, default eye. The circle comes out as a faceted cylinder. The screenshot is the screen straight after saving. |
| OURKIT.lst, OURKIT-screen.png | Util > Part List with product file MONZA.PRD (from the program's disk) on our drawing of one sink, component 2010 of the program's MONZA library. One line and the total, 140.00. The screenshot is after Total View, which shows only part of the sink. |

Eye and view point were the program's defaults at start. The rectangle's corners were clicked, snapped to 100 mm; its exact size was not read off.

## Mounting block from the film

The block has three adjacent 1,200 × 300 mm rectangular treads on layer 1. Each runs from x = −600 to x = 600. From low to high their y ranges are −500 to −200, −200 to 100, and 100 to 400 mm. Their lower surfaces are at z = 0 and their upper surfaces are at 150, 300, and 450 mm. Layer 2 carries the plan dimensions.

| files | contents |
|---|---|
| MOUNTPLN.PI3, MOUNTPLN.png | The native Degas screen picture and its decoded PNG. The plan shows the overall 1,200 mm width, 900 mm run, and 300 mm tread depth. The native picture retains fragments of the file selector. |
| MOUNTPLN-screen.png | The dimensioned plan on screen before opening Save Degas. |
| MOUNTSTP.lin, MOUNTSTP.pln, MOUNTSTP.svg | Save Hidd export from the film's 48° perspective, with the dimensions hidden. The two native files contain 27 line records and nine plane records before their trailing records. The SVG comes from opening the pair with the workshop reader. |
| MOUNTSTP-screen.png | The same perspective immediately after Save Hidd, showing all three treads and the front corner. |
| MOUNTSTP.lst | Part List generated from the same drawing after filming, using the disk's MONZA.PRD table. It contains no item rows and a total of 0.00 because the treads are rectangles with no priced component references. |

The camera stands about 2,300 mm to the right and 2,500 mm in front of the origin, at a height of 1,700 mm. It looks towards the origin at a height of 225 mm. The demo's Save Draw entry is disabled.
