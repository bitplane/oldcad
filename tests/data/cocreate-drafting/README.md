# Test drawings, CoCreate OneSpace Drafting / ME10 11.00 (CoCreate Software; ME10 began at Hewlett-Packard)

Our own drawings, made 29 December 2026 in the makers' evaluation mode. Units mm, one part (`Top`), scale 1:1. Unless said, elements are white (the default) and solid.
The files whose names start with `P` (parts, dimensions, text, layers, every export of one drawing) and `plate` are in the later sections.
Each name: `NAMEc.mi` = `STORE ALL` (gzip-compressed MI), `NAMEp.mi` = `STORE MI ALL` (plain text MI), `NAME.png` = the drawing loaded again after a restart of ME10 (from the `c` file, except line2, arc2, fill1, colour1 from the `p` file), view -10..130 x -10..90, drawing area only. `.dxf` / `.dwg` = `STORE DXF ALL` / `STORE DWG ALL` (AC1014) made when drawn; `.igs` = `STORE IGES ALL` made after reloading. Every DXF, DWG and IGES file here was also loaded back into an empty drawing: `reload-NAME_EXT.png` is that picture (fitted to the window; the small cross is the mouse pointer). `spl1.dxf` and `spl1.dwg` were exported again from `spl1p.mi`, because the first exports held no curve.

| name | exports | exactly what is in it |
|---|---|---|
| line1 | dxf dwg igs | one line (10,10)-(90,60) |
| line2 | | one line (10,10)-(90,50): pair with line1, end point differs |
| linred | | line1 in red: pair, colour differs |
| lindsh | | line1 dashed: pair, line type differs |
| rect1 | | `LINE RECTANGLE 10,10 70,50`: four lines |
| circ1 | dxf igs | circle centre (50,40), radius 20 |
| circ2 | | the same with radius 30: pair |
| arc1 | dxf dwg igs | arc centre (50,40) from (70,40) counter-clockwise to (50,60): quarter |
| arc2 | | centre (50,40) from (50,60) to (70,40): the other three quarters; pair with arc1 |
| point1 | dxf | points (20,20), (40,30), (60,50) |
| cline1 | dxf | construction geometry: horizontal line through y=30, vertical through x=40, line through (0,0) and (80,60), construction circle centre (40,30) r 20 |
| fill1 | dxf | rectangle (10,10)-(70,50) with a fillet r 10 at corner (70,50) |
| cham1 | | the same with a chamfer 10 at that corner: pair with fill1 |
| ellip1 | dxf dwg igs | `Ell_car 50,40 0 30 15`: ellipse centre (50,40), angle 0, radii 30 and 15 (stored as splines) |
| ellip2 | | the same at 30 degrees: pair |
| spl1 | dxf dwg igs | natural spline through (10,10) (30,50) (50,10) (70,50) |
| spl2 | | cyclic (closed) spline through (20,30) (40,60) (70,30) (40,10) |
| parab1 | | `Par_cf 40,20 40,30`: parabola with "center" (40,20), focus (40,30); point elements at both |
| hyper1 | | `Hyp_cfp 40,30 55,30 70,60`: hyperbola centre (40,30), focus (55,30), end (70,60); points at centre and focus |
| cenln1 | dxf | circle centre (50,40) r 20 with a centre line added by `CENTERLINE` (shown yellow dash-dot) |
| hatch1 | dxf dwg igs | rectangle (10,10)-(70,50) with `HATCH AUTO`, default settings (45 degrees) |
| colour1 | dxf dwg | eight lines x 10..90: y=70 white, 60 red, 50 yellow, 40 green, 30 cyan, 20 blue, 10 magenta, 0 black (invisible on the black screen) |
| ltype1 | dxf dwg | eight white lines x 10..90: y=70 solid, 60 dashed, 50 long dashed, 40 dot-center, 30 dash-center, 20 phantom, 10 center-dash-dash, 0 dotted |
| hatch2 | | hatch1 with `HATCH_ANGLE 135`, `HATCH_DIST 10`: pair |
| equi2 | | rectangle (10,10)-(70,50) and its offset 5 mm inward (15,15)-(65,45), made with `EQUIDISTANCE` |
| symln1 | | lines (10,10)-(90,20) and (10,60)-(90,50) with the `SYMLINE` between them (y=35, yellow phantom) |
| bspl1 | | `BSPLINE 10,10 30,50 50,10 70,50`: control spline (order 4) |
| tan2c | | lines from (10,10) to (100,10) and to (10,80), circle r 20 tangent to both (`CIRCLE TAN2_PT`). Stored as four lines and two arcs: split at the tangent points |

The `.mi` files hold the date, time, file name and a preview picture; the IGES files name `C:\work\NAME.igs`. No user or machine names found.

## Parts, dimensions, text, layers, exports

Made 29 December 2026 by us in CoCreate OneSpace Drafting (ME10) 11.00, evaluation mode (makers: CoCreate Software; ME10 began at Hewlett-Packard). Units mm unless said. Stored from `C:\work`.

`NAME.mi` is plain MI (`STORE MI ALL`); `NAMEZ.mi` is the same drawing stored without `MI` (gzip). Every one was loaded again after a restart; `NAME.png` is that picture (drawing area). The picture of each `Z` file was pixel-identical to the plain one, so it isn't kept. In the pictures, magenta dotted lines are geometry in parts that are not being edited.

"rect" = rectangle (0,0)-(60,40).

| name | contents |
|---|---|
| PPART1 (Z) | part `plate` under Top: rect, circle centre (15,20) r 5 |
| PNEST1 (Z) | PPART1 plus subpart `boss` inside `plate`: circle centre (45,20) r 7 |
| PSHARE1 (Z) | PNEST1 with `plate` marked shared (one placement). Differs from PNEST1 only in that |
| PSHARE2 (Z) | PSHARE1 with a second placement of `plate`, 80 to the right |
| PSHARE3 (Z) | PSHARE2 plus one line drawn while the right copy was active: in part coordinates (-80,0)-(-20,40), so it shows once over the left copy and once further left |
| PSCALE1 (Z) | PSHARE2 after `PART_DRW_SCALE "plate" 2`: both placements and `boss` scale 2:1 |
| PONEPART | one part stored alone (`STORE MI "plate"`): PSHARE3's `plate` with its line and `boss` |
| PDHOR (Z) | rect; horizontal dimension `60` from (0,0) to (60,0), text at (30,-12) |
| PDTOL (Z) | PDHOR plus tolerance ±0.1 |
| PDPRE (Z) | PDHOR plus prefix `2x ` |
| PDVER (Z) | rect; vertical dimension `40`, text at (75,20) |
| PDDIA (Z) | circle centre (20,20) r 10; diameter dimension `20`, text at (40,35) |
| PDRAD (Z) | same circle; radius dimension `R10` (pair with PDDIA) |
| PDANG (Z) | lines (0,0)-(40,0) and (0,0)-(40,30); angle `36.87°` |
| PDARC (Z) | arc centre (0,0) from (30,0) to (0,30); arc length `47.12` |
| PDCHM (Z) | rect with its lower right corner chamfered 8 x 8; chamfer dimension `C8` |
| PDCRD (Z) | rect, circle centre (30,20) r 10; coordinate dimensions `30`, `60` from x 0 |
| PDDAT (Z) | the same drawing with datum (stacked) dimensions `30`, `60` |
| PDCHN (Z) | the same drawing with chain dimensions `30`, `30` |
| PLAY1 (Z) | rect, circle centre (30,20) r 10, all on layer 1 |
| PLAY2 (Z) | the same with the circle on layer 2 |
| PINFO (Z) | rect with info text `material steel` on the bottom line (nothing visible) |
| PTEXT1 (Z) | text `Plain drawing 123` at (10,10), size 3.5 |
| PTEXT2 (Z) | the same, size 7 (the pictures look alike: each is fitted to the window) |
| PTEXT3 (Z) | the same as PTEXT1 at 30 degrees |
| PLEAD (Z) | circle centre (0,0) r 8; leader (8,0)-(25,15)-(45,15), arrow at (45,15); text `M8` at (30,17) |
| PFRAME (Z) | the program's sheet `format.a4` (two dashed borders, top part `format_A4`), plus our box (192,5)-(292,35) with texts `Test sheet A4` (size 5) and `Scale 1:1  mm` |
| PINCH (Z) | drawn after `UNITS INCHES`: rectangle (0,0)-(2,1) inch, dimension reading `50.8` (mm) |

### PMIX: one drawing in every format
rect; circle centre (15,20) r 5; arc centre (45,20) r 10 from 0 to 90 degrees; dimension `60` as PDHOR; text `Test 123` at (5,45); part `pin` with a circle centre (80,20) r 5.

| file | how | loaded back |
|---|---|---|
| `PMIX.mi`, `PMIXZ.mi` | `STORE MI ALL`, `STORE ALL` | yes |
| `PMIX250.mi`, `260`, `270` | `STORE_250 MI` and so on, then `CONFIRM` | yes, look the same |
| `PMIX.dxf`, `PMIX.dwg` | `STORE DXF ALL`, `STORE DWG ALL` (R14) | yes; all there, but the dimension line now runs through the `60`; top part comes back as `TOP` |
| `PMIX.igs` | `STORE IGES ALL` | yes, all there |
| `PMIX.dwf` | `STORE DWF ALL` | the program can't load DWF |
| `PMIX.wrl` | `STORE VRML ALL` | the program can't load VRML |

Pictures of the reloads: `PMIXdxf.png`, `PMIXdwg.png`, `PMIXigs.png`, `PMIX250.png`, `260`, `270`.

### Others
- `PINCH.plt`: HPGL/2 plot of the PINCH drawing (`PLOT_DESTINATION DEL_OLD "C:\work\...plt"`, `PLOT ALL NORM_VIDEO`). Not loaded back.
- `PMACRO.mac`: a macro of ours with two parameters, as `SAVE_MACRO` wrote it.

## The plate drawing

| file | contents |
|---|---|
| `plate.mi` | plain MI: rectangle (100,80)-(200,140); circle centre (150,110) radius 15; four circles radius 5 at 10 from the edges; automatic hatch of the plate face (45 degrees, spacing 5); five centre-line crosses; dimensions 100, 60, 80, diameter 30 and `4x 10`; text `PLATE 100 x 60` (5 high) at (20,20); the program's sheet `format.a4` as a subpart, centred at (148.5,105) |
| `plate.dxf` | the same, `STORE DXF ALL` (R14), stored before the MI |
| `plate.png` | `plate.mi` loaded again after a restart |
| `reload-plate_dxf.png` | `plate.dxf` loaded back: the diameter dimensions show magenta |

## The school bell clapper (the drawing made in the film, `../film/`)

Drawn 30 December 2026 in the makers' evaluation mode. Millimetres, scale 1:1, bell axis x = 0, mouth at y = 0. The pictures `bell.png` and `clapper.png` are the saved files loaded again after a restart of ME10. Other parts than the active one are shown magenta and dotted, which is how ME10 draws them.

| file | exactly what is in it |
|---|---|
| `bell.mi` (`STORE MI ALL`, plain text) | **Top**: half a bell section drawn with two interpolation splines (outside through 40,240 75,225 85,180 95,120 115,60 150,10; inside through 140,0 115,25 100,70 85,120 75,180 65,215 35,230) and lines closing crown and lip, mirrored in x = 0 and hatched; a strap 30 wide under the crown with an arc end round a pin circle of radius 4 at (0,205). **Part `clapper`**: eye circles 24 and 12 across at the pin, ball 40 across with its centre 190 below the pin, two rods and stubs 10 wide, a 5 mm hole; yellow dimensions 190, 40, 10, 12 and the texts `SCHOOL BELL CLAPPER` and `SIZES IN MM` (height 10); geometry cyan. It was drawn with the ball 130 below the pin and then stretched by 60, and the dimension followed. **Part `strike`**: a copy of rod, ball and stub turned 27.5 degrees about the pin |
| `bellc.mi` (`STORE ALL`, gzip-compressed MI) | the same drawing as `bell.mi` |
| `clapper.mi` (`STORE MI "clapper"`) | the part `clapper` alone, with its dimensions and texts: pair with `bell.mi` |
| `bell.dxf`, `bell.dwg`, `bell.igs` | `bell.mi` exported with `STORE DXF / DWG / IGES ALL`. Each was loaded back into an empty drawing (`reload-bell_EXT.png`). The IGES load says `Some problems in translation` (one warning, for a composite curve) and shows the whole drawing |
