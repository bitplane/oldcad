# SolveSpace 2.0 fine test drawings (1 January 2027)

SolveSpace 2.0 (2013) by Jonathan Westhues, under Wine on a hidden display. Made by script with mouse and keys; positions
are the clicked ones in mm, XY workplane, unless said. The 45 drawings of the first set (`../`) are not repeated.

Each `NAME.slvs` has `NAME.dxf` (File > Export 2d View, from the top, constraints shown as lines) and
`pictures/NAME.png`: the program's own picture after a restart with the file opened again (flat ones at 5 px/mm with the
origin in the middle, solids isometric and zoomed to fit). "-" in "pair" means none. Extra exports: `everything-flat.`
png/pdf/eps/svg/step/plt/txt; `.stl`/`.obj`/`.step`/`-wire.*` beside some solids. Exports were made from the reopened
drawing. `python3 ../../notes/tools/check_fine.py .` compares the reader's numbers with these.


## Basics

| file | in it | pair of, what differs | opened again |
|---|---|---|---|
| empty | new drawing, nothing added | - | yes |
| base-line | line (-20,10)-(30,20) | - | yes |
| polyline-open | 3 joined lines (-30,-10) (-10,20) (10,-10) (30,20); last point saved as x=30.1 | - | yes |
| polyline-closed | triangle (-20,-10) (20,-10) (0,20); first corner saved as x=-19.9 | - | yes |
| polygon-hexagon | 6 joined lines: (±20,0), (±10,±17.4); the first corner saved as x=20.1. No polygon tool in 2.0 | - | yes |
| circle-r10 | circle centre (10,6) radius 10 | - | yes |
| circle-r16 | same, radius 16 | circle-r10: radius | yes |
| arc-semi-ab | arc, centre (5,10), from (20,10) anticlockwise to (-10,10): the upper half | - | yes |
| arc-semi-ba | ends clicked in the other order: from (-10,10) to (20,10), the lower half | arc-semi-ab: direction | yes |
| arc-across-0 | arc, centre (14,0), from (14,-16) to (14,16), passing 0 degrees | - | yes |
| arc-quarter | arc, centre dragged to (0,0), from (24,0) to (0,24) | - | yes |
| points-3 | datum points (-12.2,-7.4) (4.2,6.4) (33.4,21.6) | - | yes |
| points-3-snapped | the same, selected and Edit > Snap to Grid (5 mm): (-10,-5) (5,5) (35,20) | points-3 | yes |
| bezier-4points-closed-click | spline through (-20,0) (0,20) (20,0) (0,-20), closed by clicking the first point again: request type 301 | - | yes |

## Numbers, units, and things done to objects

| file | in it | pair of, what differs | opened again |
|---|---|---|---|
| line-dist-frac | base-line + distance 33.333 (the line shrinks about its middle) | base-line | yes |
| line-dist-inches-view | the same drawing with View > Dimensions in Inches on (shows 1.312): the file is byte for byte the same | line-dist-frac: nothing | yes |
| line-dist-huge | distance 500000 (ends near ±245000); picture is zoomed to fit | line-dist-frac | yes |
| line-dist-tiny | distance 0.001 | line-dist-frac | yes |
| two-lines | (-30,10)-(-5,25) and (5,-25)-(30,-10) | - | yes |
| two-lines-one-deleted | the second selected and deleted: nothing of it stays in the file | two-lines | yes |
| line-moved | base-line dragged down to (-20,-30)-(30,-20) | base-line | yes |
| line-end-moved | base-line with its right end dragged to (20,-20) | base-line | yes |
| paste-none | two joined lines (6,4)-(30,8)-(30,24) | - | yes |
| paste-mirrored | + copy and Paste Transformed, scale -1: mirror image in the Y axis | paste-none | yes |
| paste-scaled-half | + Paste Transformed, scale 0.5 about the origin | paste-none | yes |
| many-lines-100 | line (8,3)-(30,8) + Paste Transformed 99 times, 3.6 degrees: 100 lines (199 times is refused: "Too many items to paste") | - | yes |

## Styles (the rectangle is (-20,-10)-(20,10), all four lines in custom style s100; H and V constraints)

| file | in it | pair of, what differs | opened again |
|---|---|---|---|
| style-base | style as made: white, 1.5 px | - | yes |
| style-red | line colour 1,0,0 | style-base: colour (stored 00BBGGRR) | yes |
| style-width-6px | width 6 pixels | style-base | yes |
| style-width-2mm | width 2 in mm | style-width-6px: width and widthAs | yes |
| style-filled | "contours are filled" | style-base | yes |
| style-filled-blue | fill colour 0,0,1 | style-filled | yes |
| style-hidden | "show these objects on screen" off: the lines are not drawn | style-base | yes |
| style-noexport | "export these objects" off (see the .dxf); looks like style-base | style-base | yes |
| style-renamed | style renamed "outline"; looks the same | style-base | yes |

## Comments (a comment placed at (0,10))

| file | in it | pair of, what differs | opened again |
|---|---|---|---|
| comment-base | "Style test" in a custom style | - | yes |
| comment-height-30 | text height 30 (pixels) | comment-base | yes |
| comment-angle-30 | text angle 30 | comment-base | yes |
| comment-left-bottom | alignment left, bottom | comment-base | yes |
| comment-right-top | alignment right, top | comment-base | yes |
| comment-red | colour red | comment-base | yes |
| comment-accents | no style; "Café ångström øre ß µ ±°", stored as Windows-1252 bytes; the screen font has no glyphs for them | - | yes |
| comment-long | no style; a long comment typed, cut by the program to 63 characters | - | yes |
| comment-default | no style; the text a new comment has | - | yes |

## TrueType text (from (-20,0) up to (-20,15); arial.ttf here is Liberation Sans, times.ttf Liberation Serif)

| file | in it | pair of, what differs | opened again |
|---|---|---|---|
| text-abc | "Abc" | - | yes |
| text-hello | "Hello World 123" | text-abc: string | yes |
| text-accents | "Café ångström øre ß" (Windows-1252); drawn as boxes | text-abc | yes |
| text-empty | empty string: no `str` line; drawn as a box | text-abc | yes |
| text-long | a long sentence typed, cut to 63 characters | text-abc | yes |
| text-height-30 | height 30 | text-abc: top point | yes |
| text-angle-30 | turned 30 degrees: top point (-30,17.4) | text-abc: top point | yes |
| text-serif | font times.ttf | text-abc: font | yes |
| text-construction | made construction (G) | text-abc | yes |

## Constraints

| file | in it | pair of, what differs | opened again |
|---|---|---|---|
| c-vertical | line (7,-10)-(7,20) made vertical | - | yes |
| c-points-horizontal | two points + H: both y=14 | - | yes |
| c-points-vertical | two points + V: both x=-16 | - | yes |
| c-points-distance | points (-20,10) (20,14) + distance as measured (40.1995) | - | yes |
| c-point-line-distance | line y=-10, point (0,15), distance: valA -25 (signed) | - | yes |
| c-projected-distance | two points and a line + D: distance along the line, valA -40 | - | yes |
| c-point-on-circle | point + circle + O; the solver moved the point and changed the radius to 19.76 | - | yes |
| c-equal-angle | four lines, equal angles (type 54) | - | yes |
| c-equal-line-arc | a line and an arc, Q: line length = arc length (type 55) | - | yes |
| c-symmetric-horizontal | line + Y: mirrored top to bottom (type 62) | - | yes |
| c-symmetric-about-line | two points + a line + Y (type 63) | - | yes |
| c-angle | two lines, angle 45 | - | yes |
| c-angle-supplement | U: the other angle, 135, `Constraint.other=1` | c-angle | yes |
| c-angle-ref | E: reference, shows "45.00 REF" | c-angle | yes |
| c-angle-label-moved | label dragged: `disp.offset` | c-angle | yes |
| c-diameter-measured | circle radius 10 + diameter as measured (20) | - | yes |
| c-diameter-25 | diameter typed 25 | c-diameter-measured | yes |

## Groups

| file | in it | pair of, what differs | opened again |
|---|---|---|---|
| group-base | rectangle in the usual sketch group | - | yes |
| group-renamed | group renamed "outline" | group-base | yes |
| group-hidden | group "outline" not shown: empty screen (the name differs from group-base too) | group-base | yes |
| group-relaxed | "relax constraints and dimensions" ticked; looks the same | group-base | yes |
| two-groups | rectangle, then Sketch In New Workplane at the origin with a circle (10,5) r4 | - | yes |
| group-sketch-3d | Sketch In 3d group holding a line (-20,-10)-(30,20) | - | yes |
| 3d-line-in-space | Sketch In 3d group, view isometric, two lines clicked in the turned view, so the ends are off the XY plane (see the reader's -v) | - | yes |

## Solids (rectangle 40x20 unless said; the extrusion is the program's default: one-sided z 0..80)

| file | in it | pair of, what differs | opened again |
|---|---|---|---|
| 3d-extrude-rect | extrude, one-sided | - | yes |
| 3d-extrude-rect-twosided | two-sided: z -40..40 | 3d-extrude-rect | yes |
| 3d-extrude-rect-red | solid colour 1,0,0 | 3d-extrude-rect | yes |
| 3d-extrude-rect-mesh | "force NURBS surfaces to triangle mesh": Triangle lines; looks the same | 3d-extrude-rect | yes |
| 3d-extrude-circle | circle r15 extruded | - | yes |
| 3d-extrude-with-hole | rectangle with circle (10,0) r6 inside: a hole | 3d-extrude-rect | yes |
| 3d-extrude-L | L outline (-20,-15) (20,-15) (20,-5) (-10,-5) (-10,20) (-20,20) | - | yes |
| 3d-extrude-text | the letters "Abc" extruded | - | yes |
| 3d-two-extrudes-union | plus a second group: circle (10,0) r6 on a new workplane, extruded, union | - | yes |
| 3d-two-extrudes-difference | the second extrusion as difference: a hole | 3d-two-extrudes-union: meshCombine | yes |
| 3d-lathe-torus | circle (20,0) r5 turned about a construction line on the Y axis | - | yes |
| 3d-step-translate | circle (-30,0) r6, Step Translating, 3 copies (with the original), each (14.17, 0.97) on from the last, the program's default | - | yes |
| 3d-step-translate-6 | repeat 6 | 3d-step-translate | yes |
| 3d-step-translate-two-sided | two-sided: centred on the original | 3d-step-translate | yes |
| 3d-step-rotate | circle r5, drawn at (20,0) and then dragged to (0,20), Step Rotating about the origin, 3 copies 120 degrees apart | - | yes |
| 3d-step-rotate-6 | repeat 6, 60 degrees apart | 3d-step-rotate | yes |

## Parts placed in other drawings (Import: 2.0's only symbols). Each needs its part file beside it (path C:\d\... inside).

| file | in it | pair of, what differs | opened again |
|---|---|---|---|
| part-flat | the flat part: L outline (0,0)-(12,16) and circle (9,11) r3 | - | yes |
| asm-flat-once | part-flat placed once, left where the program first puts it, (28.28,28.28) | - | yes |
| asm-flat-twice | placed twice; one dragged to (-19.9,-14.9) | asm-flat-once | yes |
| asm-flat-scaled-2 | scale 2 | asm-flat-once | yes |
| asm-flat-scaled-neg | scale -1 (mirrored) | asm-flat-once | yes |
| asm-flat-turned | key 9, Rotate Imported 90° | asm-flat-once | yes |
| asm-flat-nested | asm-flat-twice itself imported: a part inside a part (one copy is partly off the picture) | - | yes |
| asm-solid-once | 3d-extrude-L imported, "assemble" | - | yes |
| asm-solid-union | "solid model as union" | asm-solid-once: meshCombine | yes |
| asm-solid-suppressed | "suppress this group's solid model" | asm-solid-once | yes |
| asm-solid-scaled-2 | scale 2; the picture is zoomed to fit, so looks alike | asm-solid-once | yes |

## A bit of everything

| file | in it | pair of, what differs | opened again |
|---|---|---|---|
| everything-flat | line with distance, circle with diameter, arc, spline, point, rectangle, text, comment; exported in every 2D format | - | yes |

## Not here

No ellipse, freehand, polygon, hatch, layer, point style or arrowhead setting, or multi-line text in 2.0 (groups and line
styles are what it has). Not made: background picture, a workplane from Sketch > Workplane, Same Orientation, a mesh
import, "treat all dimensions as reference", a depth dimension (the first set has one) and a section export (also
there). No export was opened in a CAD program.
