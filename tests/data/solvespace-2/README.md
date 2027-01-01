# SolveSpace 2.0 test drawings (made 29 December 2026; SolveSpace 2.0 by Jonathan Westhues)

All in mm, XY workplane unless said. Every `.slvs` was opened again after a restart and its picture is in
`reopened.png` (all pictures looked at; the last row holds the five later files).

- line, line_h, line_dist, line_dist50, line_ref: one line about (-20,10)-(20,10); then +horizontal; +distance 40;
  distance changed to 50; the 50 as reference. line_constr: the line as construction. line3d: one line drawn "anywhere
  in 3d".
- rect 40x20 (with its automatic H/V); circle r 20; circle_dim + diameter 40; arc (semicircle, anticlockwise from
  (20,0) to (-20,0)); point; text 'Abc' (arial.ttf = Liberation Sans here).
- bezier_interp: spline through 3 points. bezier_loop: spline clicked through three points and back near the start (open).
- tangent_arc: rectangle with one corner rounded. split: two crossing lines split into four.
- lines2: two lines; lines2_parallel, _perpendicular, _equal, _angle (6.82 degrees, label far off screen), _online,
  _midpoint, _comment ('Note 1'), _style (first line in a new custom style): each is lines2 plus that one thing
  (angle: constraint added after reopening lines2).
- extrude10: 40x20 rectangle extruded, depth dimension 10. extrude10_two: the same, two-sided.
- lathe: rectangle turned about one of its sides. step_translate, step_rotate: a circle, 3 copies.
- assembly: extrude10.slvs and lathe.slvs imported (lathe.slvs as saved before this set was copied).
- bezier_plain: a line, and a plain 4-point cubic Bezier joining its ends: p0 (-29,-15.2), p1 (-15,14.8), p2 (17,14.8),
  p3 (31,-15.2). Compare bezier_interp (`extraPoints=1`).
- symmetric: one slanted line with "symmetric" added, which made it level and mirrored about the vertical axis.
- constraints_ratio_radius_lock: two lines with a length ratio (0.53), two circles with equal radius, and one line end
  locked where dragged.
- paste_rotate: one line, one plain paste of it, and Paste Transformed 3 times turned 30 degrees about the origin.
- cut: extrude10.slvs, then a circle on a new workplane through the origin, extruded as a **difference** (a through
  hole; volume 7757.787 mm^3).

## exports/ (all from extrude10_two's session, seen at an angle)
extrude10_box.png (Export Image); extrude10_view.{dxf,pdf,eps,svg,step,plt,txt} (2d View; .txt is G code with the
constraint marks in the toolpath, _view_noconstraints.txt has them hidden); section.dxf (2d Section of the face at
z=10); wire.{step,dxf}; mesh.{stl,obj}; surf.step. The view exports were taken after the two-sided change was undone, so
the solid is z 0..10. `trace.csv`: Analyze > Trace Point on the right end of a 60 mm line while Step
Dimension took its length to 80 in 10 steps (x, y, z per line).

`exports.png`: the PDF, the PNG, the EPS (ghostscript) and the SVG (rsvg-convert). All four show the same box and
dimension: the EPS and SVG are good files. The EPS has no `showpage`, so ghostscript alone outputs no page unless given
`-c showpage`. No export was opened in a CAD program. STEP headers carry a fixed 2009 date written by the program.

## axle-block/ (the drawing in the film, 30 December 2026)
`axleblock.slvs`: a grindstone's axle block, in inches (stored in mm). Outline 3 wide, sides vertical, round top
tangent, shaft centre 2.0 above the base (1.5 first, then changed); extruded 1.25; a second extrusion, two-sided,
difference, on the front face: shaft hole 0.75 on the arc's centre, two bolt holes 0.375, 2.0 apart, 0.5 up. Five
groups. Saved with the references and the cut's sketch hidden. Opened again after a restart: `reopened-front.png`,
`reopened-turned.png`. Exports from that reopened drawing: `axleblock-front.{dxf,pdf,svg}` (seen from the front),
`axleblock-wire.{dxf,step}`, `axleblock-surfaces.step`, `axleblock.{stl,obj}` (the STL is 3.0 x 3.5 x 1.25 in) and
`axleblock-exported-view.png` (Export Image, seen at an angle).

## Reader's listing
```
arc.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: arc
assembly.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'; import 'extrude10'; import 'lathe'
  requests: none
  solid: 12 Surface, 32 Curve
bezier_interp.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: cubic
bezier_loop.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: cubic
bezier_plain.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, cubic
  constraints: points coincident, points coincident
circle_dim.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: circle
  constraints: diameter 40.00
circle.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: circle
constraints_ratio_radius_lock.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line, circle, circle
  constraints: length ratio 0.53, equal radius, lock point where dragged
cut.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'; extrude 'extrude'; sketch in workplane 'sketch-in-plane'; extrude 'extrude' (difference)
  requests: line, line, line, line, circle
  constraints: points coincident, points coincident, points coincident, points coincident, vertical, horizontal, vertical, horizontal, distance 10.00
  solid: 12 Surface, 32 Curve
extrude10.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'; extrude 'extrude'
  requests: line, line, line, line
  constraints: points coincident, points coincident, points coincident, points coincident, vertical, horizontal, vertical, horizontal, distance 10.00
  solid: 6 Surface, 12 Curve
extrude10_two.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'; extrude 'extrude'
  requests: line, line, line, line
  constraints: points coincident, points coincident, points coincident, points coincident, vertical, horizontal, vertical, horizontal, distance 10.00
  solid: 6 Surface, 12 Curve
lathe.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'; lathe 'lathe'
  requests: line, line, line, line
  constraints: points coincident, points coincident, points coincident, points coincident, vertical, horizontal, vertical, horizontal
  solid: 6 Surface, 20 Curve
line3d.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line
line_constr.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line (construction)
line_dist50.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line
  constraints: distance 50.00
line_dist.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line
  constraints: distance 40.00
line_h.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line
  constraints: horizontal
line_ref.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line
  constraints: distance 50.00 REF
lines2_angle.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line
  constraints: angle 6.82
lines2_comment.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line
  constraints: comment 'Note 1'
lines2_equal.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line
  constraints: equal length
lines2_midpoint.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line
  constraints: at midpoint
lines2_online.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line
  constraints: pt on line
lines2_parallel.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line
  constraints: parallel
lines2_perpendicular.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line
  constraints: perpendicular
lines2.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line
lines2_style.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line style 00000100, line
  custom styles: new-custom-style
line.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line
paste_rotate.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line, line, line, line
point.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: datum point
rect.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line, line, line
  constraints: points coincident, points coincident, points coincident, points coincident, vertical, horizontal, vertical, horizontal
split.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line, line, line, line
  constraints: points coincident, points coincident, points coincident
step_rotate.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'; step rotating 'rotate'
  requests: circle
step_translate.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'; step translating 'translate'
  requests: circle
symmetric.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line
  constraints: symmetric (mirrored left-right)
tangent_arc.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: line (construction), line, line, line (construction), arc, line, line
  constraints: points coincident, points coincident, points coincident, points coincident, vertical, horizontal, vertical, horizontal, points coincident, points coincident, pt on line, arc-line tangent, points coincident, points coincident, pt on line, arc-line tangent
text.slvs
  groups: sketch in 3d '#references'; sketch in workplane 'sketch-in-plane'
  requests: ttf text
```

## Written by oldcad

The files in `written/` are from oldcad. SolveSpace opened each one and saved it again, as `-kept`.

- `flat`: `fine/everything-flat.slvs` without what holds it together, so its dimensions are lines, areas and texts.
- `filled`: areas that came from Visual CADD, two of which touch.
- `added`: `axle-block/axleblock.slvs` with a frame round it and a text, in a group of their own.
