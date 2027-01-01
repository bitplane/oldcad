# CADKEY Light 7: one thing per drawing

Drawn in CADKEY Light 7.0.2 for DOS (CADKEY, Inc., 1995; German distribution by system-partner GmbH), under DOSBox-X. This set adds to the first one in `testdata/`, which has drawings with many things in them. Here each drawing has one kind of thing, and most differ from another in one step.

- `NAME.prt` is the program's own part, saved by it. Each was opened again after a restart, its name checked in the program's save prompt, and pictured: `pictures/NAME.png`.
- `NAME.dxf` (R12) and `NAME.dwg` were written from the reopened part with FILES TRANSLAT, options as they came.
- `oneline.ptn` and `nest.ptn` are patterns.
- The numbers below are what was typed. `../../notes/check.py` compares them with what `../../notes/prt.py` reads. The layout is in `../../notes/format.md`.

Unless it says otherwise: millimetres, level 1, colour 1 (green), solid, width 1, pen 1, view 1 (from above), depth 0. The **base line** is 20,20 to 100,60. Angles are anticlockwise.

## Lines, and one change each

| File | What's in it | Pair of, and what differs |
|---|---|---|
| line-one | the base line | |
| line-c4 | colour 4 (yellow) | line-one: colour |
| line-w5 | width 5 | line-one: width |
| line-pen | pen 3 | line-one: pen. Looks the same on the screen |
| line-das | line type 2, dashed | line-one: line type |
| line-lv2 | on level 2 | line-one: level. Looks the same |
| line-d25 | both ends at depth 25 | line-one: Z. Looks the same from above |
| line-neg | -120,-80 to -40,-40 | numbers below zero |
| line-big | 0,0 to 100000,50000 | large numbers |
| line-tny | 20,20 to 20.001,20.0005 | very short |
| line-frc | 20.125,20.333333 to 100.7,60.000001 | numbers that aren't whole |
| view7 | the base line, saved while looking in view 7 | line-one: the view |

## Two lines, and things done to objects

| File | What's in it | Pair of, and what differs |
|---|---|---|
| two-line | the base line, then 20,60 to 100,20 | |
| two-del | the same, then the first line deleted | two-line: the deleted line isn't in the file, and the other keeps its object number, 10 |
| two-grp | the same two in the group PAIR | two-line: a group |
| trim | the first line trimmed at the crossing (it ends at 60,40) | two-line: trim |
| move | the base line moved by 10,30 | line-one: X-FORM DELTA MOVE |
| turn | turned 30 degrees round 20,20 | line-one: ROTATE MOVE |
| scale | twice the size from 20,20 | line-one: SCALE |
| copy3 | the base line and 3 copies, 20 apart in Y | line-one: DELTA COPY |
| mirror | the base line and its mirror copy in the upright line x=110 | line-one: MIRROR COPY |
| many | 400 short lines: 8i,7j to 8i+4,7j+3 for i and j from 0 to 19, made by two copy commands | |
| corner | lines from 20,20 to 100,20 and to 20,80 | |
| fillet | the corner with an arc of radius 15 | corner |
| chamfer | the corner with a chamfer of 15 by 15 | corner |

## Objects

| File | What's in it | Pair of, and what differs |
|---|---|---|
| point1 | a point at 60,40 | |
| circle1 | a circle of radius 20 round 60,40 | |
| circ-z25 | the same at depth 25 | circle1: depth |
| circ-v2 | the same numbers typed in view 2 (front). Seen from above it's a flat line | circle1: view |
| arc1 | an arc of it from 0 to 90 degrees | |
| arc-x0 | from 270 to 45 degrees, across 0 | |
| ellip1 | an ellipse with half axes 30 and 15, turned 30, round 60,50 | |
| ply-open | a polyline 20,20 60,60 100,20 | |
| ply-clos | a polyline rectangle, 40 by 30, corner 20,20 | closed against open |
| rect | a rectangle of four lines, 50 by 40, corner 20,20 | |
| pgon-out | a polygon 20,20 100,20 60,70, outline | |
| pgon-fil | the same filled with colour 4 | pgon-out: filled |
| spl-open | a 2D spline through 10,20 30,50 50,20 70,50, natural ends | |
| spl-clos | a closed 2D spline through 20,40 40,60 60,40 40,25 | |
| box3d | a wire box 40 by 30 by 20 from 20,20,0, pulled up with X-FORM DELTA JOIN; saved in view 7 | |

## Text

Each is the note "CADKEY 123", 8 high, aspect 0.5, font BOX, anchor lower left, at 60,50 (`txt-one`), with one change.

| File | What's in it | Pair of, and what differs |
|---|---|---|
| txt-one | the note as above | |
| txt-h12 | height 12 | txt-one: height |
| txt-a45 | turned 45 degrees | txt-one: angle |
| txt-slnt | slant 15 | txt-one: slant |
| txt-bold | font BOLD | txt-one: font |
| txt-cc | anchor middle. Stored at 40,46, its lower left corner | txt-one: anchor |
| txt-und | underlined | txt-one: underline |
| txt-long | "The quick brown fox jumps over the lazy dog 0123456789 times" at 5,60 | long text |
| txt-3ln | "first line", "second line", "third line" at 40,80 | several lines |
| txt-acc | ÄÖÜäöüßé°± at 40,50, typed as Alt codes | characters above 127 |

## Dimensions and hatching

| File | What's in it | Pair of, and what differs |
|---|---|---|
| dim-h | the base line and its horizontal dimension, 80.000, placed at 60,8 | |
| dim-th5 | dimension text 5 high | dim-h: height |
| dim-dec1 | one decimal, 80.0 | dim-h: decimals |
| dim-ang | lines 20,20 to 100,20 and to 80,70, and the angle between them, 39.806 degrees | |
| ang-tol | with a tolerance of plus and minus 0.05 degrees. **No DXF or DWG:** the translator crashes on it | dim-ang: tolerance |
| hat-base | `rect` hatched with iron, 45 degrees, 4 apart | rect: hatching |
| hat-a0 | angle 0 | hat-base: angle |
| hat-s8 | 8 apart | hat-base: spacing |
| hat-m6 | brass, which has dashed lines between solid ones | hat-base: material |
| hat-hole | with a circle of radius 10 round 45,40 as a hole | hat-base: a hole |

## Levels, patterns, units

| File | What's in it | Pair of, and what differs |
|---|---|---|
| two-lv | a line 20,20 to 100,20 on level 1 and one at y=50 on level 2 | |
| lvl-off | the same with level 2 hidden | two-lv: the level isn't shown |
| pat-one | the pattern `oneline` (the base line, base point 20,20) placed at 20,20, as the group `oneline` | line-one: placed from a pattern |
| pat-two | the pattern `PLATE` (`testdata/PLATE.PTN`) at 20,20 as it is, and at 120,60 twice the size and turned 30, as the groups `plate` and `second` | |
| pat-nest | the pattern `nest` placed at 40,50. `nest` was made from a placed `oneline` and a circle of radius 10 round 60,40 | a pattern in a pattern: it ends up as one group, `nest` |
| unit-mm | a line 1,1 to 3,2 in a new part, with the program set to millimetres | |
| unit-in | inches | unit-mm: unit |
| unit-ft | feet | unit-mm: unit |
| unit-cm | centimetres | unit-mm: unit |
| unit-yd | yards | unit-mm: unit |
| unit-m | metres | unit-mm: unit |

## What the DXF does

- Colour 1 is written as ACI 3 and colour 4 as ACI 2. A level becomes the layer `CK_LEVEL_n`. Line type 2 is `DASHED`. Width and pen aren't written.
- A hidden level is exported all the same (`lvl-off`). A group isn't written (`two-grp`).
- A circle in view 2 has the extrusion direction 0,-1,0 (`circ-v2`). Slant is written with the other sign, -15 (`txt-slnt`).
- Ellipses and splines are polylines of many points, a filled polygon is a SOLID, hatching is a block that's inserted.

## Notes

- `ang-tol`: "Caught signal: page fault" every time, twice for DXF and once for DWG, each after a fresh start. `dim-ang`, the same without the tolerance, exports.

- Pictures that look the same are meant to: `line-pen`, `line-lv2` and `line-d25` differ from `line-one` only inside the file. `pat-one` shows the same line, too. After Alt-A, `line-big`, `line-tny` and `unit-*` fill the screen alike (all slope 1 in 2); the `S=` scale at the left tells them apart. `lvl-off` shows one line of its two.
- The pictures of `line-neg`, `line-big`, `line-tny`, `many`, `circ-v2`, `view7`, the three `dim-` files, `txt-long` and `unit-*` were taken after Alt-A (zoom to everything), which isn't saved.
- Not here, as Light lacks it: meshes, surfaces, solids, plot files, CADL, IGES, ordinate and chamfer dimensions, sheets, uneven scaling of a pattern. Not here but in `testdata/`: radius and diameter dimensions, labels, arrows, witness lines, other dimension units and arrowheads, own views, 3D splines.
