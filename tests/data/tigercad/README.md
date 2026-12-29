# TigerCad 1.004 test drawings

Our own drawings, made in TigerCad. Each name has a `.tgc` and the program's `.dxf` of it; `pictures/` shows each `.tgc` opened again after a restart (zoomed to fit; the blue line and square in the pictures are the cursor's origin line, not part of the drawing). TigerCad was made by TigerCad.com (2003).

All lengths are drawing units from the first origin (0,0), y up. Unless said, lines are standard, continuous, plain-ended, black. **DXF holds no text, dimensions, hatching or line styles.**

**Warning:** the program says it refuses drawings made during a different free trial. These were all made in one trial installation (header value 10961); opening them in another has not been tried.

| File | Contents |
|---|---|
| line | line (0,0)-(100,50) |
| line-end | as line, but ends (100,80) |
| line-thick, line-thin | as line, thickness thick / thin |
| line-dashed, line-chain | as line, dashed / chain |
| line-arrow-end | as line, arrow at the end (arrow length 1.25) |
| line-bullet-start | as line, bullet at the start (diameter 1) |
| line-construction | as line, drawn in construction mode |
| circle-d40, circle-d60 | circle at (0,0), diameter 40 / 60 |
| arc-quarter | centre (0,0), radius 50, 0 to 90 degrees |
| arc-3point | through (0,0), (50,50), (100,0): radius 50, upper half |
| semicircle | from (0,0) to (100,0), lower half |
| rectangle | (0,0) to (100,50), four lines |
| polygon-6 | hexagon, centre (0,0), centre to corner 100, a corner to the east |
| parallel-3 | line (0,0)-(300,0) and three parallels at y = 60, 120, 180 |
| ellipse | lines (0,0)-(300,0) and (300,0)-(300,200), and the ellipse fitted to them (short lines) |
| curve-fit | zigzag (0,0) (100,150) (200,0) (300,150) (400,0) and its fitted curve (short lines) |
| fillet | lines (0,0)-(300,0) and (250,-50)-(250,200), filleted with radius 40 |
| join | the same two lines, joined into a corner |
| extend | lines (0,0)-(150,0) and (250,-50)-(250,200), the first extended to x = 250 |
| line-tangent | circles diameter 100 at (0,0) and 160 at (300,0), and a tangent line over them |
| arc-tangent | circle diameter 100 at (0,0), line (100,-100)-(100,150), and a radius 40 arc touching both |
| text | `TEXT ABC 123` at (0,0), height 31.64 (the default in that window) |
| text-h25 | as text, height 25 (pictures look alike: the view scales) |
| text-rot30 | as text, turned 30 degrees |
| dim-linear | line (0,0)-(300,0), linear dimension "300", label at (150,80) |
| dim-linear-text | as dim-linear, additional text `TYP` |
| dim-radial | circle radius 100 at (0,0), radius dimension, label at (150,120) |
| dim-angular | lines (0,0)-(300,0) and (0,0)-(200,200), angle dimension, label at (220,90) |
| region | rectangle (0,0)-(300,200) with a region on the bottom line, no hatch |
| hatch-left, hatch-right | as region, hatched left / right |
| hatch-arc | line (0,0)-(300,0) and the semicircle above it (radius 150), region on the line, hatched left |
| plate | the guide's example: rectangle 200 x 100, circle diameter 40 at its centre, thin chain centre line (-20,50)-(220,50), width dimension "200", text `PLATE 1` height 10 |
