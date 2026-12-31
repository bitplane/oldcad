# CAD System C+4: one of each

CAD System C+4 is a Hungarian 3D wire-model program in BASIC for the Commodore Plus/4; it names no author and no
year. These files were made in it on 31 December 2026 (VICE 3.9 `xplus4`): the points and edges typed as `DATA` lines,
read by the program (menu items 2 and 3) and saved with its `TARGY MENTES`. It writes this one format only.
The first set is in `..`; this one does not repeat it.

`NAME.seq` is one object file (PETSCII/ASCII numbers, CR); `cadc4-fine.d64` holds them all as SEQ files under the
same names, copied byte for byte. `pictures/NAME.png` is the file loaded again after a restart of the emulator and
drawn. Each load was checked: after the picture, the counts and a weighted sum of all loaded numbers, printed by
BASIC, matched the file.

Check: `python3 -I ../../notes/tools/read_cadc4.py cadc4-fine.d64`

A file holds no view. Pictures use viewer (25,-30,20), main point (5,5,4), unless the table says otherwise. The
picture is always scaled to fill the screen, so size and place alone do not show: compare against the other points.

"Square" below is points (0,0,0), (10,0,0), (10,0,10), (0,0,10). Edges are written as stored. "M" is the number of
edge entries. All opened again.

## Empty and smallest

| File | Contents | Differs from | Picture |
|---|---|---|---|
| nothing | saved without reading anything: N=0, stray point 0,0,0; M=0, stray entry 0 | | black |
| empty-data | `DATA 999` for both, both read: N=0, stray point 999,0,0; M=0, stray entry 999 | nothing: the stray values | black |
| point-one | one point (5,0,8), no edges; stray entry 999 | | black |
| points-unread | square's points, edges never read: M=0, stray entry 0 | `../points-only`: stray 0, not 999 | black |
| edges-only | points never read, edges 1,2,0: N=0, stray point 0,0,0; M=3 | | one upright line at the left (the program draws from leftovers) |
| edge-single | square; M=1: 1 | | black |

## The edge list (square's points)

| File | Edges | Differs from | Picture |
|---|---|---|---|
| pen-two-lines | 1,2,0,3,4,0 | `../square-open` (1,2,3,4,0): a 0 where the second side was | bottom and top |
| pen-lead-zero | 0,1,2,0,3,4,0 | pen-two-lines: leading 0 | the same |
| pen-double-zero | 1,2,0,0,3,4,0 | pen-two-lines: two 0s | the same |
| edge-twice | 1,2,1,0,3,4,0 | pen-two-lines: side 1-2 there and back | the same |
| square-cross | 1,2,3,4,1,3,0,2,4,0 | `../square`: both diagonals | crossed square |
| point-order | 1,3,2,4,1,0 with points 2 and 3 listed the other way round | `../square`: same shape, other numbering | a square |
| edge-beyond | 1,2,9,0 (there is no point 9) | | bottom side and a line to a screen corner |
| edge-fraction | 1,2.75,3,0 | | bottom and right side (2.75 is used as 2) |
| point-unused | square plus point 5 (20,0,0); edges 1,2,3,4,1,0 | `../square`: one unused point | square moved aside to make room for it |

## Planes and numbers (edges 1,2,3,4,1,0 unless given)

| File | Points | Differs from | Picture, view |
|---|---|---|---|
| square-flat | (0,0,0), (10,0,0), (10,10,0), (0,10,0): in x-y | `../square`: which coordinate is 0 | |
| square-side | (0,0,0), (0,10,0), (0,10,10), (0,0,10): in y-z | same | |
| square-negative | (0,0,0), (-10,0,0), (-10,0,-10), (0,0,-10) | `../square`: signs | main point (-5,0,-5) |
| square-decimal | (.5,.25,.125), (10.75,.25,.125), (10.75,.25,7.875), (.5,.25,7.875) | fractions | |
| square-million | side 1000000, stored `1000000` | `../square`: size | view x 100000 |
| square-e10 | side 10000000000, stored `1E+10` | size | head-on: viewer (0,-99999999,0), main point (0,0,0) (the view fields take 9 characters) |
| square-thou | side .001, stored `1E-03` | size | view x .0001 |
| numbers-digits | typed (.333333333333,.666666666666,3.14159265358979), (123456789.5,1.0000000001,-2.00000000049), (100.000001,-7.123456789,65536.5); edges 1,2,3,0 | stored to 9 digits: .333333333, .666666667, 3.14159266; 123456790, 1, -2; 100.000001, -7.1234568, 65536.5 | |
| numbers-limits | typed (.01,.009999,0), (999999999,1000000000,-999999999.4), (-.01,-.001,1e-30), (-1e-9,250000,-32768); edges 1,2,3,4,0 | where `E` notation starts: `.01`, `9.999E-03`, `999999999`, `1E+09`, `-1E+09`, `-1E-03`, `1E-30`, `-1E-09` | |

## Shapes (the program has points and edges only)

| File | Contents | Differs from |
|---|---|---|
| hexagon | 6 points, radius 5 about (5,0,5) in x-z, rounded to 3 places; 1..6,1,0 | |
| circle-24 | 24 points, the same circle; 1..24,1,0 | hexagon: point count |
| arc-0-90 | 7 points, radius 10 about the origin, 0 to 90 degrees every 15; 1..7,0 | |
| arc-across-0 | the same from -45 to 45 degrees | arc-0-90: start angle |
| square-hole | square and an inner one 3..7; two closed chains | `../square`: a second chain |
| pyramid | base (0,0,0)-(10,10,0), apex (5,5,8); 1,2,3,4,1,0,1,5,3,0,2,5,4,0 | |

## Things done to an object

Each has fixed axes (points 1-4: origin, (3,0,0), (0,3,0), (0,0,3); edges 1,2,0,1,3,0,1,4,0) and an L-shaped flag
(points 5-10, edges 5,6,7,8,9,10,5,0). The program has no editing: each change is in the typed numbers.

| File | Flag points 5-10 | Differs from |
|---|---|---|
| flag | (4,0,4), (8,0,4), (8,0,5), (5,0,5), (5,0,10), (4,0,10) | |
| flag-moved | x+6: (10,0,4), (14,0,4), (14,0,5), (11,0,5), (11,0,10), (10,0,10) | flag |
| flag-turned | turned 90 degrees into y-z: (4,0,4), (4,4,4), (4,4,5), (4,1,5), (4,1,10), (4,0,10) | flag |
| flag-mirrored | x becomes 12-x: (8,0,4), (4,0,4), (4,0,5), (7,0,5), (7,0,10), (8,0,10) | flag |
| flag-wide | x stretched twice about 4: (4,0,4), (12,0,4), (12,0,5), (6,0,5), (6,0,10), (4,0,10) | flag |
| flag-resaved | flag loaded from disk and saved under a new name | flag: nothing, byte for byte |

## Larger

| File | Contents | View |
|---|---|---|
| grid-10 | 44 points, 66 entries: 11 lines each way, 10 x 10 in x-y, pairs `a,b,0` | |
| helix-300 | 300 points and 300 entries (the most the listing allows): a helix, see below | |
| everything | house with door and window, a pyramid tree and a 16-sided ring | (26,-28,16) at (6,3,2) |

helix-300: point k (0..299) is (5+5 cos(12k°), 5+5 sin(12k°), k/30), rounded to 3 places; edges 1,2,...,300 with no 0.

## Not here

The program has only points and edges: no other objects, colours, line styles, layers, text, dimensions, hatches,
symbols, units or views in the file. It has no export: its printer choice has no code, and its plotter lines (broken in
this copy) would send drawing moves to a Commodore 1520, not a file. Points past 300 are beyond its arrays.
