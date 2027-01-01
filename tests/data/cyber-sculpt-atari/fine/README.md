# Cyber Sculpt 1.0 test files: one of each, and pairs that differ in one thing

Cyber Sculpt 1.0 by Tom Hudson, Antic Publishing, 1988 (Atari ST), run in Hatari. Every file was made in the program by a script
(`../../notes/tools/drive.py` and `make-fine.py`), and its picture taken after the emulator was restarted and the file loaded again
(`pictures/NAME.png`, for templates, paths and cross-sections `NAME_TMP.png` and so on). `../../notes/tools/checkfine.py` compares every
file with the numbers below. The first, plainer set is in `..`; nothing here repeats it.

The program writes `.3D2` (models, the CAD-3D 2.0 format), `.TMP` (templates), `.PTH` (3D paths) and `.CS1` (cross-sections). It has no
export to another format. Units are the ones typed in the program (the raw 16-bit numbers). The object name is shown as "Active:" in the
pictures of models.

Vertices of typed models were entered in the editor's "New Vertex Position" box (double-click Vertex) and faces by clicking three of them.
A = (-3200,0,-3200), B = (3200,0,-3200), C = (0,0,3200), D = (5440,0,3200). Faces are (points, edge bits, shade).
Files with a point at 4800 or more brought up "This object extends outside CAD-3D's universe!" and were saved anyway.

All 57 files were opened again. The pictures are the editor's wire frame (Top view where depth or turning matters, else Front), so
**shade does not show** (TRICOL1 and TRICOL8 look like TRI), capped-one-end extrusions look alike, and two pairs of pictures are the
same byte for byte: OBJHIDE / TWOOBJ and PLINEAR_PTH / PSPLINE_PTH (the editor does not show which of Linear and Spline was used).

## Points, faces, objects (`.3D2`)

| File | What is in it | Pair of, difference |
|---|---|---|
| EMPTY | object "EMPTY" with no points and no faces | |
| POINT | one loose point (1000, 200, -500) | |
| EXTREME | loose points (5600,5600,5600), (-5600,-5600,-5600), (5600,-5600,0), (-1,1,-7), (0,0,0); 5600 is the most the box takes | |
| TRI | A B C, face (0,1,2, 0, 15) | base |
| TRIREV | the same, corners clicked A C B: face (2,0,1) | TRI: winding |
| TRIEDGE1 | side A-B made an edge: bits 4 | TRI: one edge |
| TRIEDGE3 | all sides edges: bits 7 | TRI: three edges |
| TRICOL1 | shade 1 (the darkest swatch) | TRI: colour |
| TRICOL8 | shade 8 | TRI, TRICOL1: colour |
| NAMES | name "Ab 1-x.z" (lower case, space, punctuation) | TRI: name |
| TRISPLIT | side A-B split: a fourth point (0,0,-3200), two faces | TRI |
| ONELINE | TRI split the same way, then 1-Line on the two halves: one face again | TRI: none in content but the name |
| QUAD | A B C D, faces (0,1,2) (1,3,2), no edges | base |
| QUADOUT | outline edges, the diagonal a construction line: bits 5 and 6 | QUAD: edge bits |
| VERTHIDE | QUAD with point D hidden (Hide) when saved: all four points and both faces are stored | QUAD: nothing |
| TWOOBJ | two objects: TRI1 = A B C; TRI2 = (-4800,0,1600) (-3200,0,1600) (-4000,0,3200) | base |
| OBJHIDE | TWOOBJ saved with TRI2 switched off in Object > View: both stored, same bytes of geometry | TWOOBJ: nothing (same picture) |
| KILLED | TWOOBJ after Object > Kill of TRI2: one object | TWOOBJ: object removed |
| ATTACH | the two triangles of TWOOBJ attached into one object "BOTH": 6 points, faces (0,1,2) (3,4,5) | TWOOBJ |
| QUADDET | QUAD with its second face detached into object "HALF" (its own 3 points, face (0,2,1)); "QUADDET" keeps A B C | QUAD |
| GLUEBASE | one object, two triangles: (-3200,-1600) (-1600,-1600) (-1600,1600) and (1600,-1600) (3200,-1600) (1600,1600) as (x, z), y = 0 | base |
| GLUED | Glue on the two facing upright sides: faces (1,3,5) and (1,5,2) added (the object keeps the name GLUEBASE) | GLUEBASE |
| MANY12 | twelve objects P01..P12, one point each at (-2750 + 500 i, 0, 100 i), i = 0..11 | |
| SPHBIG | Primitives > Sphere "BIGBALL", diameter 6000, 40 sides: 762 points, 1520 faces | |
| SPHOCT | Sphere "OCTA", diameter 3000, 4 sides: an octahedron, 6 points, 8 faces | SPHBIG: sides and size |

## Extrude (`.3D2`)

The template is THOLE.TMP (a square with a square hole, so a shape with a hole), unless said. Length 1000 along y, 1 segment, both
caps, no twist, unless said.

| File | Settings | Points, faces | Pair of, difference |
|---|---|---|---|
| EXHOLE | as above | 16, 32 | base |
| EXNOCAP | no caps | 16, 16 | EXHOLE |
| EXCAPST | Cap Start only | 16, 24 | EXHOLE |
| EXCAPEND | Cap End only | 16, 24 | EXCAPST: which end |
| EXSEG3 | 3 segments | 32, 64 | EXHOLE |
| EXLEN | length 1010 (y = -505..505) | 16, 32 | EXHOLE |
| EXTWCW | linear twist 90 degrees Clockwise, 4 segments | 40, 80 | |
| EXTWCCW | the same Counter-CW | 40, 80 | EXTWCW: direction |
| EXTURN | linear twist 1 turn 80 degrees Counter-CW, 8 segments | 72, 144 | |
| EXVTW | Variable Twist, 8 segments: one graph point added at position 50 (the box read "Turns:-01 Degrees:-255") | 72, 144 | EXTURN: kind of twist |
| EXLINE | template = one open line (-1600,0)-(1600,0): the wall twice, facing both ways | 4, 4 | |
| PEXCONT | square template (+-576) along the path below, 8 segments, Contour, scale 100% | 36, 68 | base |
| PEXFIXED | the same, Fixed ("... will result in an odd object!", Continue) | 36, 68 | PEXCONT: alignment |
| PEXSCALE | the same, Template Scale 60% set with the path's last point current (the last segments narrow) | 36, 68 | PEXCONT: scale |

The path of the three PEX files is PHEIGHT.PTH (PEXSCALE: PSCALE.PTH).

## Spin (`.3D2`)

Template: the square x 1024..2048, z -512..512, spun round z.

| File | Settings | Points, faces | Pair of, difference |
|---|---|---|---|
| SPRING4 | full turn, 4 segments | 16, 32 | base |
| SPRING8 | full turn, 8 segments | 32, 64 | SPRING4 |
| SPPART | partial, 180 degrees, 8 segments, both caps | 36, 68 | SPRING8 |
| SPNOCAP | the same without caps | 36, 64 | SPPART |

## Sectional

Three sections at positions 0, 50, 100: A = Poly 4, B = Poly 8, C = Poly 3 (each radius 4608), length 1000.

| File | What is in it | Pair of, difference |
|---|---|---|
| SEC3.CS1 | the definition, both caps | base |
| SEC3NC.CS1 | Cap Start off. Saved after Create had been used once, which had also turned the order of the points in the sections | SEC3: cap flag (and point order) |
| SECT3.3D2 | Create from SEC3: 15 points, 26 faces | |
| SECT3NC.3D2 | Create from SEC3NC: 15 points, 24 faces | SECT3: start cap |

## Templates (`.TMP`), from the Extrude template editor

Points were clicked (32 units a pixel), so they are a pixel off round numbers.

| File | What is in it |
|---|---|
| TPOINT | one point (3232, 1600) |
| TLINE | an open line (-3168,0) (3232,1600) |
| TSQUARE | closed square (-1568,-1600) (1632,-1600) (1632,1600) (-1568,1600) |
| THOLE | TSQUARE plus an inner square (-608,-640) (672,-640) (672,640) (-608,640): a pair with TSQUARE |
| TSPLINE | TSQUARE's kind of square, all selected, Spline 5: 5 points on a smooth curve |
| TPOLY3 | the Poly 3 button: (0,4608) (-3990,-2303) (3990,-2304) |

## Paths (`.PTH`)

Four points clicked in the 3D Path Editor's Top view: (-3132,-2457) (-1242,1593) (1188,-2457) (3078,2403), z 0.

| File | What differs |
|---|---|
| PLINEAR | [Linear] clicked: flag 10 on the last point |
| PSPLINE | [Spline] clicked: flag 11. Pair of PLINEAR |
| PHEIGHT | last point raised to z = 35 (x reads 3079, stepped once). Pair of PSPLINE |
| PSCALE | Template Scale 60% at the last point: its fifth value is 140 instead of 180. Pair of PHEIGHT |

## Not here

Bend, Magnet, Mirror, the scales, skews, drags, Rotate, Center, Delete, Del-Fc, Flip, 2-Way and the other primitives are in the first set
(`..`). Not made: Spin along a path or for more than one turn; sections along a path or matched with Keys; the template editor's Mirror,
Clone, Align and Glue; Import and Export between templates; Merge of files; coloured objects in medium resolution (Palette is greyed in
monochrome).
