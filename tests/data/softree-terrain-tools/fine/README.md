# Softree Terrain Tools 3.11 (3.111B): one of each

Made in Softree Terrain Tools (Softree Technical Systems Inc., 1992–2000) under Windows 3.1 in DOSBox-X. Coordinates were typed into Softree-Terrain ASCII files (our own), imported into a cleared drawing, changed with the program's own commands where the table says so, and saved with **Save As**. Each `.TER` has its `.TLT`, which holds the view and the coordinate origin: keep them together.

Every drawing was opened again after a restart of the program. The pictures show that, with nothing selected. Plan scale is 1:1000. All coordinates are metres. Comments draw as small labels beside their points.

| File (.TER, .TLT) | Contents | Pair: what differs | Picture | Reopened |
| --- | --- | --- | --- | --- |
| `BASE` | `line-0`: (0,0,10) `a`, (50,0,20) `b`, (50,40,30) `c`; connected, elevations, open, black, solid. Everything below that says "BASE" starts from this. | — | BASE, print | yes |
| `POINT` | One point `peg-0` (20,20,15) `a`. | — | POINT | yes |
| `ZUP` | BASE with the middle Z 25. The plan looks the same. | BASE: one Z | ZUP | yes |
| `NOCOMM` | BASE with empty comments. | BASE: comments | NOCOMM | yes |
| `LONGCOM` | First comment typed with 62 characters `ABC…xyz`; the program keeps 25 (`A` to `Y`). | BASE: one comment | LONGCOM | yes |
| `ACCENT` | First comment `é ü ø ß Å °` (Windows-1252). | BASE: one comment | ACCENT | yes |
| `NAME8` | BASE named `abcdefgh`, sub-ID 7. | BASE: name, sub-ID | NAME8 | yes |
| `TWO` | `line-0` as BASE and `edge-0` (0,20,5) `d`, (30,40,5) `e`. | — | TWO | yes |
| `SUBID` | `line-0` as BASE and `line-1` (0,20,10) `d`, (30,40,10) `e`. | TWO: name and Z | SUBID | yes |
| `CLOSEPT` | `box-0` (0,0),(50,0),(50,40),(0,40),(0,0), Z 10, comments `p1`–`p4`, `p1`. | — | CLOSEPT | yes |
| `NEG` | (-30,-20,-5), (20,-20,8), (20,20,-12). | BASE: coordinates | NEG | yes |
| `UTM` | (500000.3,5500000.7,1000.123), (500050.1,5500000.2,1000.25), (500050.1,5500040.6,1000.5). The TER holds offsets from `offset=500000,5.5e+006` in the TLT. | BASE: coordinates | UTM | yes |
| `SMALL` | (0.001,0.002,0.003), (25.125,0.004,0.5), (25.125,20.875,-0.25). | BASE: coordinates | SMALL | yes |
| `UNDEF` | BASE with Z undefined (-9999) at the first and last point. | BASE: two Z | UNDEF | yes |
| `COLOUR` | BASE, colour green (0,128,0). | BASE: colour | COLOUR | yes |
| `NAVY` | BASE, colour navy (0,0,128). | COLOUR: colour | NAVY | yes |
| `LTDASH` | BASE, line type "1 - dash". | BASE: line type | LTDASH | yes |
| `TRIPLE` | BASE, line type "47 - Triple". | BASE: line type | TRIPLE | yes |
| `SYMSQ` | BASE, feature symbol Square. | BASE: symbol | SYMSQ | yes |
| `SYMCIRC` | BASE, feature symbol Circle. | SYMSQ: symbol | SYMCIRC | yes |
| `PTSYM` | BASE, Circle symbol on the second point only (small in the picture). | BASE: one point symbol | PTSYM | yes |
| `HATCHH` | CLOSEPT, hatch Horizontal. | CLOSEPT: hatch | HATCHH | yes |
| `HATCHD` | CLOSEPT, hatch Forward Diagonal. | HATCHH: hatch | HATCHD | yes |
| `OVERLAP` | Squares `one-0` (0,0)–(30,30) Z 10 with "stripes 5 (Opaque)" and `two-0` (15,15)–(45,45) Z 20 with "stripes 6 (Opaque)"; `two-0` in front. | — | OVERLAP, print | yes |
| `TOBACK` | OVERLAP after **Shuffle Display Order → To Back** on `two-0`. | OVERLAP: order | TOBACK | yes |
| `NOCONN` | BASE with **Connected** off: three loose points. | BASE: flag | NOCONN | yes |
| `NOELEV` | BASE with **Elevations** off (status bar `2D`). The Z values stay in the file. | BASE: flag | NOELEV | yes |
| `HIDDEN` | TWO with **Display** off on `line-0`. Its comments still draw. | TWO: flag | HIDDEN | yes |
| `NEGAREA` | CLOSEPT with **Negative Area** on. Looks the same. | CLOSEPT: flag | NEGAREA | yes |
| `REVERSE` | BASE after **Reverse**. | BASE: point order | REVERSE | yes |
| `CLOSECMD` | BASE after **Close** (Reverse unticked): a fourth point (0,0,10) without comment. | BASE: closed | CLOSECMD | yes |
| `MOVE` | BASE moved X 10, Y 20, Z 5 with **Move/Size/Rotate**. | BASE: position | MOVE | yes |
| `ROT90` | BASE turned 90° about (25,20), anticlockwise: (45,-5), (45,45), (5,45). | BASE: rotation | ROT90 | yes |
| `SCALE50` | BASE sized 50 % about (25,20), Z unchanged: (12.5,10), (37.5,10), (37.5,30). | BASE: size | SCALE50 | yes |
| `INTERP` | BASE after **Interpolate Points**, spacing 10, existing points kept: 10 points. | BASE: points | INTERP | yes |
| `DIAMCIRC` | **Shape → Diameter to Circle** on (0,20,10)–(40,20,10): `circ-0`, centre (20,20), radius 20, as 65 points. | — | DIAMCIRC | yes |
| `RADCIRC` | **Shape → Radius to Circle** on the same two points: centre (0,20), radius 40, 65 points. | DIAMCIRC: method | RADCIRC | yes |
| `RECT` | **Shape → Diagonal to Rectangle** on (0,0,10)–(40,30,10): `rect-0`, 5 points. | — | RECT | yes |
| `DELETED` | TWO with `line-0` deleted; only `edge-0` is left. | TWO: deletion | DELETED | yes |
| `ALLGONE` | BASE with every feature deleted: empty tables. (A new empty drawing refuses to save.) | BASE: deletion | ALLGONE | yes |
| `BREAKPT` | BASE broken at its second point: `line-0` two points, `line-1` two points. | BASE: split | BREAKPT | yes |
| `JOINED` | TWO after **Join Two Features**: one `edge-0`, (50,40), (50,0), (0,0), (0,20), (30,40). | TWO: join | JOINED | yes |
| `DUP` | BASE, **Duplicate**, then the copy `line-1` moved X -10, Y -10. | BASE: copy | DUP | yes |
| `NOLABEL` | BASE with **Display** off for the Comments label. | BASE: label shown | NOLABEL | yes |
| `LBLSIZE` | BASE with comment label font size 18 (default 9). | BASE: label size | LBLSIZE | yes |
| `LBLANG` | BASE with comment label angle 90° (default 180° from perpendicular right). | BASE: label angle | LBLANG | yes |
| `PLANROT` | BASE with the plan rotated 30° (TLT only). | BASE: view | PLANROT | yes |
| `GRIDNA` | BASE with grid and north arrow on (TLT only). | BASE: view | GRIDNA | yes |
| `MANY` | 20 features `row-0`…`row-19` of 20 points: X = 3j, Y = 2.5i, Z = 10+i+0.5j, no comments. 400 points. | — | MANY | yes |
| `DXFENT` | Import of our `ENT.DXF` (AC1009), one layer per name: LINES (0,0,1)–(40,0,2); ROUND-0 circle centre (15,25) r 8 (65 points, Z 3) and ROUND-1 arc centre (40,25) r 10, 300°–60° (23 points, Z 4); POLY closed triangle (0,40),(20,40),(10,55), Z 5; NOTES text `DXF TEXT 30deg` at 30° (inserted at (0,-8,6); stored as one point (17.66,3.41,6) and a text label); PEGS point (45,45,7). | — | DXFENT, print | yes |
| `EVERY` | `line-0` as BASE in green; `edge-0` (0,20,5)–(30,40,5) dashed; `box-0` (-30,-25)–(-5,-10) Z 8 with an opaque pattern (number 1111); `peg-0` (20,-15,12) `peg` with a Circle symbol. | — | EVERY, print | yes |

## Other files

- `BASE.PS`, `EVERY.PS`, `OVERLAP.PS`, `DXFENT.PS`: PostScript printed from those drawings (Windows PSCRIPT, Apple LaserWriter II NT on FILE:). They keep the driver's `0x04` delimiters; strip them for Ghostscript. The opaque patterns print as solid black.
- `ENT.DXF`: the input of DXFENT.

## Not here

- Breakline with spacing, bitmap images, a screen layout, symbol and line-type libraries and a DXF with end elevations: in the first set.
- Saving in any other format: **Save As** offers TER only. Export (DXF, ASCII), contours, triangles, volumes and profiles need the licensed or demonstration mode, which does not save.
- An empty drawing: "Nothing to save."
- Drawing with the mouse, floating labels placed by hand, dragging (**Move/Size**, **Edit Points**): the mouse could not be driven in this setup.
- Older TER versions: there is no option to write one.

The reader gets the coordinates, names, comments, flags, colour, line type, symbol and hatch numbers right for this set. It does not read label size, angle or visibility (NOLABEL, LBLSIZE, LBLANG). See the format notes.
