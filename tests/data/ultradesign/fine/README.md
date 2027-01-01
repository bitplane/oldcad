# UltraDesign 1.0: one of each

UltraDesign V1.0(44)-F by Scott Halbert (WURBsoft), published by Progressive
Peripherals & Software. Made on an emulated A1200 (FS-UAE, Kickstart 3.1) in
January 2027. All coordinates are in millimetres unless said; new drawings start
with bounds 200 by 140.

Most drawings were made by Dialog command files: each loads the same empty
drawing, sets the units, runs the commands and saves with `save NAME.uvw/view`.
Arrows, symbols, dimensions, pen plot settings and the clip selection were done
with the mouse. The files are the program's own saves, unaltered.

The program was then restarted, every drawing loaded again and pictured
(`pictures/`), and saved again. The second save read back with the same objects
and settings as the first, so all opened. Formats: `.uvw` and one `.ulb`. No
CADVerter exports or plots were made from this set; `../` has those.

Some pictures are the same on purpose, because the difference does not show on
screen: line-base, line-pen-plot, attr-unused, text-empty, group-one and
layers-hidden (the second layer is not drawn); line-pen-colour6 and
line-pen-hardcolor; layers-base, layers-locked, layers-noplot and group-nested;
arc-0-90 and angle-gradians.

Not here: accented text (a command file containing it hangs the console), other
stroke fonts and text handle points (the Dialog qualifiers do not work; not tried
by mouse), line styles and widths (the pens have none), ellipses cut by Razor,
string/sort/paint-order commands, uneven symbol scale, renamed layers, metric
units other than mm, curves or splines (the program has none).


## Lines, pens and layers. Base line: (20,30) to (120,30), Default_Pen, Main_Layer, root group

| File | Contents | Differs from | Picture |
| --- | --- | --- | --- |
| `line-base.uvw` | the base line |  | view |
| `line-end-moved.uvw` | line (20,30) to (120,60) | line-base: end Y | view |
| `line-pen-colour1.uvw` | new pen `Red`, screen colour 1 | line-base: pen | view |
| `line-pen-colour6.uvw` | new pen `Red`, screen colour 6 | line-pen-colour1: pen colour | view |
| `line-pen-hardcolor.uvw` | pen `Red`, colour 6, hardcopy colour 0F0. Looks the same on screen | line-pen-colour6: hardcopy colour | view |
| `line-pen-plot.uvw` | Default_Pen with plot order 3, carousel 1, autopen 2 | line-base: pen plot settings | view |
| `line-palette.uvw` | palette slot 2 set to F00 (the border turns red too) | line-base: palette | view |
| `line-arrow-start.uvw` | (21,29) to (121,29) drawn by mouse, arrowhead button **←** on: arrow at (21,29) | line-base: arrow (and drawn 1 mm off) | view |
| `line-arrow-end.uvw` | same, button **→**: arrow at (121,29) | line-arrow-start: which end | view |
| `line-arrow-both.uvw` | same, both buttons | line-arrow-start: second arrow | view |
| `line-zero-length.uvw` | one line (100,70) to (100,70), the nearest thing to a point |  | view |
| `line-relative.uvw` | (20,30), then 100,0 and 0,50 relative: ends (120,30) and (120,80) |  | view |
| `layers-base.uvw` | the base line on Main_Layer and (20,60) to (120,60) on layer `Second` |  | view |
| `layers-hidden.uvw` | `Second` not displayed | layers-base: layer flag 4 | view |
| `layers-locked.uvw` | `Second` locked (same picture as the base) | layers-base: layer flag 1 | view |
| `layers-ghost.uvw` | `Second` ghosted: dotted | layers-base: layer flag 2 | view |
| `layers-noplot.uvw` | `Second` not plotted (same picture as the base) | layers-base: layer flag 8 | view |

## Shapes

| File | Contents | Differs from | Picture |
| --- | --- | --- | --- |
| `polyline-open.uvw` | (20,20) (60,80) (100,30) (140,90) |  | view |
| `polyline-closed.uvw` | triangle (20,20) (60,80) (100,30) |  | view |
| `rectangle.uvw` | (40,30) to (120,80), four lines |  | view |
| `hexagon.uvw` | (130,70) (115,95.981) (85,95.981) (70,70) (85,44.019) (115,44.019) |  | view |
| `circle.uvw` | centre (100,70), radius 30 |  | view |
| `ellipse.uvw` | centre (100,70), radii 50 and 20 |  | view |
| `ellipse-rot30.uvw` | same, turned 30° | ellipse: rotation | view |
| `arc-0-90.uvw` | centre (100,70), radius 40, 0° to 90° |  | view |
| `arc-90-0.uvw` | 90° to 0°: the other three quarters | arc-0-90: start and end swapped | view |
| `arc-300-60.uvw` | 300° to 60°, across zero |  | view |
| `arc-ellipse-rot.uvw` | radii 50 and 20, 0° to 135°, turned 30° |  | view |

## Text. Default style: simplex2, height 5. A style `Tall` is used for the style changes

| File | Contents | Differs from | Picture |
| --- | --- | --- | --- |
| `text-base.uvw` | `ABC abc 123` at (20,30) |  | view |
| `text-45deg.uvw` | turned 45° | text-base: angle | view |
| `text-90deg.uvw` | at (100,30), turned 90° | text-base: angle and X | view |
| `text-height10.uvw` | style `Tall`, height 10 | text-base: style | view |
| `text-slant20.uvw` | height 10, slant 20° | text-height10: slant | view |
| `text-aspect2.uvw` | height 10, aspect 2; runs past the right edge | text-height10: aspect | view |
| `text-long.uvw` | `0123456789` twelve times at (2,70); runs past the right edge |  | view |
| `text-two-lines.uvw` | `First line` at (20,60), `Second line` at (20,45) |  | view |
| `text-empty.uvw` | the base line and a text with no characters at (20,60) | line-base: empty text | view |

## Numbers, units and angle units

| File | Contents | Differs from | Picture |
| --- | --- | --- | --- |
| `num-negative.uvw` | bounds (-60,-40) to (80,50); lines (-50,-30) to (-10,-5) and (-50,40) to (60,-20) |  | view |
| `num-large.uvw` | bounds 0 to 700000; lines (0,0) to (100000,70000) and (123456.789,1) to (1,654321.5). The picture shows only the second clearly |  | view |
| `num-small.uvw` | (10,10) to (10.001,10.0005); (20,20) to (20.5,20.25); (0.1,0.2) to (100.333333,70.666667) |  | view |
| `units-inch.uvw` | inches: line (1,1) to (4,3), ellipse at (3,3) radii 1 and 0.5, text `inches` at (1,4). Bounds 8 by 6 inches |  | view |
| `units-feet.uvw` | the same numbers in decimal feet, text `feet` (a dot at this size). Stored with the US survey foot, 304.8006 mm | units-inch: unit | view |
| `bounds-a3.uvw` | bounds 420 by 297, both diagonals |  | view |
| `angle-degrees.uvw` | degrees: arc of radius 40 at (100,70), 0 to 100 |  | view |
| `angle-gradians.uvw` | gradians: 0 to 100, so a quarter circle (same picture as arc-0-90) | angle-degrees: angle unit | view |
| `angle-radians.uvw` | radians: 0 to 1.5 | angle-degrees: angle unit and end | view |

## Fills and hatching. Outline (20,20) to (80,60) unless said; hatch file Hatch_Lib_One from disk 1

| File | Contents | Differs from | Picture |
| --- | --- | --- | --- |
| `fill-rectangle.uvw` | solid fill |  | view |
| `fill-red.uvw` | solid fill, pen `Red` colour 6 | fill-rectangle: pen | view |
| `fill-circle.uvw` | solid fill of a circle, centre (100,70), radius 30 |  | view |
| `fill-inner.uvw` | rectangle (20,20)-(120,100), then (50,45)-(90,75). The fill takes the one drawn last, although the picked point was on the outer one |  | view |
| `hatch-grid.uvw` | pattern `Grid`, scale 1 |  | view |
| `hatch-diagonal.uvw` | pattern `Diagonal_Lines` | hatch-grid: pattern | view |
| `hatch-grid-scale2.uvw` | `Grid`, scale 2 | hatch-grid: scale | view |
| `hatch-grid-rot45.uvw` | `Grid`, turned 45° | hatch-grid: angle | view |

## Groups and collections

| File | Contents | Differs from | Picture |
| --- | --- | --- | --- |
| `group-one.uvw` | the base line in group `Part` | line-base: group | view |
| `group-nested.uvw` | (20,30)-(120,30) and (20,60)-(120,60) in group `Outer`; `Inner` is an empty child of `Outer` |  | view |
| `attr-unused.uvw` | the base line with an unused pen, layer and group, each called `Spare` | line-base: unused attributes | view |
| `many-300.uvw` | 20 by 15 grid, 9.5 by 9 apart from (5,5): 200 lines and 100 circles of radius 3 |  | view |
| `everything.uvw` | frame, circle, turned ellipse, half circle, line, red filled rectangle in group `Part`, two texts on layer `Notes` (one turned 90°), Grid hatch |  | view |

## Clip buffer operations. Base: lines (30,30)-(70,30)-(70,50), circle (50,75) radius 12, text `R1` at (30,95); all selected with Box In

| File | Contents | Differs from | Picture |
| --- | --- | --- | --- |
| `clip-base.uvw` | the base |  | view |
| `clip-moved.uvw` | dragged by (80,20) | clip-base | view |
| `clip-cloned.uvw` | cloned from (30,30) to (110,40) | clip-base | view |
| `clip-rotated.uvw` | turned 90° about (100,60); part falls below the view | clip-base | view |
| `clip-scaled.uvw` | scaled 1.5 about (30,30); the text keeps its size | clip-base | view |
| `clip-flipped-x.uvw` | Flip about x = 100: lettering is mirrored | clip-base | view |
| `clip-flipped-y.uvw` | Flip about y = 70 | clip-base | view |
| `clip-deleted.uvw` | only the circle selected, then Kill: it is gone from the file | clip-base | view |

## Symbols. `symbols.ulb` has assemblies `Tri` (0,0)-(20,0)-(0,10) and `Pin` (circle radius 4 at 0,0, line down to 0,-12)

| File | Contents | Differs from | Picture |
| --- | --- | --- | --- |
| `symbols.ulb` | the library itself. The picture is the item list after **Use Library** (loaded for editing it shows an empty screen) |  | view |
| `sym-once.uvw` | `Tri` placed at (40,44) |  | view |
| `sym-at100.uvw` | `Tri` placed at (100,60) | sym-once: position | view |
| `sym-twice.uvw` | `Tri` at (100,60) and at (40,44): groups `Tri` and `Tri[1]` | sym-at100: second copy | view |
| `sym-rot90.uvw` | rotation 90 in Insertion Setup | sym-at100: rotation | view |
| `sym-scale2.uvw` | scale 2 (the program has one scale for both axes) | sym-at100: scale | view |
| `sym-flip-x.uvw` | X-Flip | sym-at100: mirror | view |
| `sym-flip-y.uvw` | Y-Flip | sym-at100: mirror | view |
| `sym-pin.uvw` | `Pin` at (100,60) | sym-at100: assembly | view |

## Dimensions, rendered with the Dimensioning tool

| File | Contents | Differs from | Picture |
| --- | --- | --- | --- |
| `dim-level.uvw` | line (40,40)-(120,40), dimension above: 80.00 |  | view |
| `dim-horizontal.uvw` | line (40,40)-(120,80), horizontal mode: 80.00 |  | view |
| `dim-vertical.uvw` | same line, vertical mode: 40.00 | dim-horizontal: mode | view |
| `dim-aligned.uvw` | same line, third (angled) mode with the dimension line sloping down: 65.93 | dim-horizontal: mode | view |
