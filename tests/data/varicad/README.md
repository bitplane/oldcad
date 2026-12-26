# VariCAD test drawings

We drew all of these for this purpose, in the trial of VariCAD 9.0-2.3 for Windows, on 24 December 2026. The STEP and IGES files give "Trial" as the author, or nobody. `screen/` has pictures of some of them in the program.

Every part has a `.dwb`. Solids have `.stp` (STEP) and `.igs` (IGES 3D). Flat ones have `.dxf`, `.dwg` and `NAME-2d.igs`. Sizes are millimetres, except in `inch-block`.

X goes right, Y up, Z towards the viewer. A box stands on the middle of its back face, so z runs from 0 to its depth. A cylinder, cone, pipe or hole runs along its own X from its start point.

## One solid each

| Name | Typed values | Place |
|---|---|---|
| block | box z 40, x 60, y 20 | 0,0,0, so x -30 to 30, y -10 to 10, z 0 to 40 |
| placed-block | the same box | 10,20,30, turned 30 degrees about its own Z |
| cylinder | d 30, l 50 | 0,0,0 |
| cone | h 40, d1 40, d2 20 | 0,0,0 |
| pyramid | z 30, x 60, y 40, x1 30, y1 20, x2 15, y2 10 | 0,0,0 |
| pipe | l 50, d1 30, d2 20 | 0,0,0 |
| cone-pipe | l 50, d1 30, d2 20, d3 40 | 0,0,0 |
| pipe-elbow | angle 90, d1 30, d2 20, d 60 | 0,0,0 |
| solid-elbow | angle 60, d1 20, d 50 | 0,0,0 |
| extrude | rectangle 100,100 to 160,130 with a circle at 130,115 r 8, height 12, insertion point 130,115 | 0,0,0 |
| turned | open outline 100,100 100,115 140,115 140,108 180,108 180,100, full turn about its ends, insertion point 100,100 | 0,0,0 |
| part-turn | rectangle 100,110 to 130,125, 270 degrees about the line 100,100 to 150,100 | 0,0,0 |
| loft | square 100,100 to 140,140 to a circle at 120,120 r 10, height 40, insertion points 120,120 | 0,0,0 |
| spring | circle r 2, height 60, 1080 degrees, coil radius 20, normal section | 0,0,0 |

## Joined, cut, bored

All start with the box of `block`.

| Name | Then |
|---|---|
| cut-box-cylinder | cylinder d 12, l 80 at -40,0,20 cut out. The cutter is gone |
| cut-keep | the box cut out of the same cylinder, and the box kept. Two solids: box, and two stubs of cylinder |
| add-box-cylinder | cylinder d 12, l 30 at 30,0,20 joined on |
| hole-plain | hole d 10, l 15, l1 5 at 0,10,20, pointing down |
| hole-kinds | hole d 10, l 15, l1 5 with chamfer a 2 at -15,10,20, and hole d 8, l 15, l1 5 with recess l2 6, d2 14 at 15,10,20, both down |
| round-edge | front top edge (y 10, z 40) rounded, r 5 |
| round-corner | three edges that meet in a corner rounded one after the other, r 5 |
| bevel-edge | front top edge bevelled, 5 |
| milled-box | Mill: z 20, x 30, y 10 at 15,10,20 |
| groove | h 6, h1 5, l 20, b 10 at 0,10,20 |

## Several solids

| Name | Holds |
|---|---|
| four-parts | block in colour 4 (blue), cylinder d 20 l 30 standing at 0,10,20 in colour 7, cylinder d 20 l 30 at 80,0,20 in colour 2 (red) and an identical (linked) copy of it at 80,0,60 |
| crank | hand crank, see below, with two views, 3 dimensions and a line of text |

`crank`: hub d 40, l 30 at 0,0,0 along z. Arm 100 x 20 x 12 from x 0 to 100, z 9 to 21. Boss d 28, l 20 at 100,0,5. Holes d 16 through the hub and d 10 through the boss. One edge of the arm rounded, r 3. The hub's first hole missed (it was put on the arm), so the file has two holes d 16. Handle, a separate solid in colour 8, turned from 100,50 100,56 106,60 150,63 162,58 162,50, at 100,0,26. Flat side: views at 220,200 (front) and 220,120 (top), the outline of the handle, dimensions 16, R 20 and 100.

## The maker's ready parts

The shapes in these two are the maker's, put in from the program's lists with one click.

| Name | Holds |
|---|---|
| bolt-m10x40 | hexagon bolt M10 x 40, DIN EN 24017, at 0,0,0 |
| bearing-6204 | SKF ball bearing 6204 (20 x 47 x 14), at 0,0,0 |

`gear-section` (`.dwb`, `.dxf`) is what the spur gear tool draws for a pinion of module 2, 20 teeth, mating with 40, width 20, shaft 15, at about 150,100. It's a flat half section without teeth.

## Flat side made from solids

| Name | Holds |
|---|---|
| views | `hole-kinds` with front view at 100,100, top view at 100,160 and left view with hidden lines at 180,100 |
| section | `hole-kinds` with a section CUTA by a box z 40, x 100, y 60 turned by 90 degrees at 0,0,20, front and top views of it, front hatched at 45 degrees, 2 apart. `section-cut` is its STEP and IGES "with sections" |
| unfolded-cone | cone pipe l 40, d1 60, d2 56, d3 30, and its outer surface unfolded at about 200,120, with zero marks. Sheet thickness 0 |

## Flat drawings

A3 sheet, scale 1:1. Everything is on layer `outline` in colour 7 (yellow), unless it says otherwise.

| Name | Holds |
|---|---|
| empty | nothing |
| flat-lines | joined line 50,50 150,50 150,100, line 50,120 100,120, rectangle 180,50 to 220,80, point 120,120, arrow 50,150 100,150 100,170 |
| flat-curves | circle 80,130 r 20, arc 150,130 r 15 from 0 to 90, arc 200,130 r 20 from 200 to 340, hexagon at 320,130 r 25, in there twice, ellipse 80,200 half axes 60 and 30, spline through 150,180 180,220 210,180 240,220 270,180, smooth curve by 300,180 330,220 360,180 390,220 400,180 |
| flat-dimensions | rectangle 50,50 to 150,100, circle 200,75 r 20, lines 250,50 300,50 and 250,50 290,90. Dimensions: upright 50, slanted 111.803, diameter 40, radius 20, 45 degrees, level 100 with +0.1 and -0.2, serial 50 |
| flat-hatching | rectangles 50,50 to 100,90 hatched at 45 degrees, 2 apart, 120,50 to 170,90 cross-hatched at 30 degrees, 5 apart, 190,50 to 240,90 with the first pattern, leaving out a circle at 215,70 r 10 |
| flat-colors | lines 50,50 to 150,50 and so on upwards by 10 in colours 1 to 9, lines 200,50 to 300,50 and upwards in line types 1 to 7, line 50,170 to 150,170, and an unused layer TESTLAYER |
| flat-text | `PLAIN TEXT 1` at 50,200, height 3. Note of three lines at 200,150. `BIG 30` at 50,100, height 10. Diameter, plus-minus and degree signs at 50,50, height 10 |
| inch-block | inches. Box z 1, x 2, y 0.5 at 0,0,0. Flat: line 2,2 5,2 5,4 and a level dimension of 3 with its text far away |

## Checks

We opened 13 of them again: cut-box-cylinder, add-box-cylinder, hole-plain, round-edge, turned, loft, spring, crank, flat-dimensions, flat-curves, views, four-parts and inch-block. All came back. The program's volume at "standard" accuracy against our sums:

| Part | Program | Sum |
|---|---|---|
| cut-box-cylinder | 41257 | 41214 |
| add-box-cylinder | 51423 | 51393 |
| hole-plain | 46830 | 46822 |
| round-edge | 47648 | 47678 |
| turned | 36084 | 36317 |
| spring | 4635 | 4797 |

The differences come from the flat facets that it calculates with. Nobody has opened the STEP, IGES, DXF or DWG files in another program.

## The crank of the film

`wellcrank` (`.dwb`, `.stp`, `.dxf`) is the drawing of the film, saved at the end of the filmed run. There is no IGES or DWG of it, because Save As crashes once the file has a name. The maker's nut is in it. x goes right, y up, z towards the viewer, zero at the back of the hub on its axis.

| Piece | Made with |
|---|---|
| hub | cylinder d 60, l 50, later 60, from 0,0,0 along z |
| boss | cylinder d 40, l 30, from -200,0,10 along z |
| arm | outline, z 17 to 33 (first 17 to 27). First the outline 0,20 -200,15 -200,-15 0,-20. Then the end at the hub replaced by curves of radius 20 that touch the slanted lines and a circle of 30 round 0,0, and an upright line at x -18.6 |
| shaft hole | hole d 25, l 100, l1 5, chamfer a 2, at 0,0,0 along z, so the bevel is at the back |
| grip hole | hole d 10.5, l 50, l1 5, recess l2 10, d2 26, at -200,0,10 along z |
| key slot | box z 15.8 (along x), x 80 (along z), y 8, at 15.8,0,35, turned so that it fills x 0 to 15.8, y -4 to 4, z -5 to 75 |
| rounded edges | the four long edges of the arm, r 3, with the curve at the hub |
| grip | separate, colour 8. Half outline by distance along z and radius: 0,7.5 0,13 2,15 50,18 98,15 100,13 100,7.5. From z 40.5 |
| pin | separate, colour 1. The same way: 0,0 0,5 29,5 29,7 130,7 130,12 136,12 136,0. From z 11 |
| nut | separate, colour 7. DIN 934, M10, from z 12. The shape is the maker's |

The crank itself is colour 9. A section named `cut` with a box z 300, x 200, y 60 takes away y above 0 from the crank and the grip. It's switched off on the solid side.

Flat side: front view with the axis of the hub at 330,228 and the section from the top at 330,172, both on the list for updates. Hatching at 45 degrees, 2 apart, and 135 degrees, 4 apart. Dimensions 200, 60 (length), 25 with +0.02 and 0, 60 (diameter), 16, 28.3, 100, 8, 40, 30, 10 and 17. Five lines of text from 175,79, height 7.

It came back whole when we opened it again. The STEP file has four solids, the DXF file none.
