# Perspektive 1.1 by Timm Braasch (Braunschweig; Atari ST): one of each, and pairs

Made on 1 January 2027 in Perspektive 1.1 (`HIDDEN.PRG`) under Hatari 2.6.1 (mono ST, EmuTOS 1.4). It has no editor: each model was typed by us as PER text outside the program, loaded, changed in the program where the table says so, **saved by the program** (`.PER`) and exported with Save Campus (`.CAD`) and Save Arabesque (`.AOB`). The typed inputs are not here; `../../notes/tools/data/specs.py` makes them.

`pictures/NAME.png` is the saved `NAME.PER` opened again after a restart (for `H`, zoom, pan and flag rows: the PER it came from, with that setting). 640 x 400; the x marks the Blickpunkt, the dash-dot line is the horizon, the cross bottom right is the mouse pointer. All opened again. Nothing here can open CAD or AOB files, so they have no picture of their own.

Checked with `../../notes/tools/read.py` (`../../notes/format.md`): the 58 PERs hold the typed numbers (transforms: as computed), except JOINBAD, where two points share a number and the order is the program's; every wire-frame export is the projection of its PER to 0.01 mm (except JOINBAD, and NEAR, where a line is dropped); hidden-line pieces lie on those edges; AOB matches CAD to 0.022 mm.

Some pictures are pixel-for-pixel alike on purpose: pairs that differ only in point or object numbers (BOX, NEG, FAR, HUGE, TINY, PNO*, OBJ*; WEDGE, OFF500), Hidden changing only the export (CONCAVE, FRAME, ZIGZAG, SEG, TWICE), unused points (EMPTY, DOTS) and a second face on the same wall (WALL1, WALL2).

Not here, because the program does not have it: drawing or editing (Edit Objekt is not implemented), text, dimensions, colours, line styles, layers, arcs, circles, curves, symbols, units. Magnification and view-angle boxes are not implemented; GEM metafile, GEM image and printing are greyed (they need GDOS). A 100-box grid (800 points, 600 faces) crashed the program, so there is none. The first set one folder up (house, line, square, yard) is not repeated; its one-line `LINE.CAD` matches a Hidden-on export (see SEG, SEGH).

`lines` is the number of lines in the CAD and AOB.


## Flat, seen straight from above (Standort (2,1.5,10), Blickpunkt = Mittelpunkt (2,1.5,0))

| File | What is in it | Pair of: what differs | Has | Lines | Picture |
|---|---|---|---|---|---|
| EMPTY | no points, no faces. Exports are headers only, no lines |  | PER, CAD, AOB | 0 | png |
| DOTS | 5 points (0,0,0) (4,0,0) (4,3,0) (0,3,0) (2,1.5,0), no faces. Nothing is drawn; exports empty | EMPTY: the points | PER, CAD, AOB | 0 | png |
| SEG | one 2-point face (0,0,0)-(4,3,0). Wire export: 2 lines |  | PER, CAD, AOB | 2 | png |
| SEGH | SEG exported with Hidden on: 1 line | SEG: Hidden | CAD, AOB | 1 | png |
| TWICE | the same 2-point face twice: 4 lines | SEG: second face | PER, CAD, AOB | 4 | png |
| TRI | one triangle (0,0,0) (2,3,0) (4,0,0) |  | PER, CAD, AOB | 3 | png |
| PENTA | regular pentagon, radius 1.5 about (2,1.5,0), first corner at angle 0, clockwise |  | PER, CAD, AOB | 5 | png |
| PENTAP | PENTA with the Punkt flag on: screen shows 5 dots, export still 5 lines | PENTA: flag only | CAD, AOB | 5 | png |
| POLY12 | regular 12-gon, same radius | PENTA: corners | PER, CAD, AOB | 12 | png |
| POLY64 | regular 64-gon, same radius | POLY12: corners | PER, CAD, AOB | 64 | png |
| ZIGZAG | 4 two-point faces (0,0)-(1,3)-(2,0)-(3,3)-(4,0), z=0: 8 lines |  | PER, CAD, AOB | 8 | png |
| ZIGZAGH | ZIGZAG exported with Hidden on: 4 lines | ZIGZAG: Hidden | CAD, AOB | 4 | png |
| CONCAVE | one L-shaped face (0,0) (0,3) (1,3) (1,1) (4,1) (4,0) |  | PER, CAD, AOB | 6 | png |
| CONCAVEH | CONCAVE with Hidden on: same 6 lines | CONCAVE: Hidden | CAD, AOB | 6 | png |
| BOWTIE | one self-crossing face (0,0) (4,3) (4,0) (0,3) |  | PER, CAD, AOB | 4 | png |

## Solids, view ISO: Standort (8,-6,5), Blickpunkt = Mittelpunkt (2,1.5,1). All faces clockwise from outside, object number 1. NAMEH = the same model exported with Hidden on (no PER: Hidden is not stored)

| File | What is in it | Pair of: what differs | Has | Lines | Picture |
|---|---|---|---|---|---|
| TETRA | tetrahedron (0,0,0) (4,0,0) (2,3,0), apex (2,1,2.5) |  | PER, CAD, AOB | 12 | png |
| TETRAH | hidden-line export of TETRA | TETRA: Hidden | CAD, AOB | 5 | png |
| BOX | box 0..4 x 0..3 x 0..2 |  | PER, CAD, AOB | 24 | png |
| BOXH | hidden-line export of BOX | BOX: Hidden | CAD, AOB | 9 | png |
| PYRAMID | pyramid on 0..4 x 0..3, apex (2,1.5,3) |  | PER, CAD, AOB | 16 | png |
| PYRAMIDH | hidden-line export of PYRAMID | PYRAMID: Hidden | CAD, AOB | 5 | png |
| PRISM | triangular prism x 0..4, section (y,z) (0,0) (3,0) (1.5,2) |  | PER, CAD, AOB | 18 | png |
| PRISMH | hidden-line export of PRISM | PRISM: Hidden | CAD, AOB | 6 | png |
| OCTA | octahedron about (2,1.5,1), half-axes 2 |  | PER, CAD, AOB | 24 | png |
| OCTAH | hidden-line export of OCTA | OCTA: Hidden | CAD, AOB | 9 | png |
| CYL16 | 16-sided cylinder, radius 1.5, z 0..2, 18 faces |  | PER, CAD, AOB | 96 | png |
| CYL16H | hidden-line export of CYL16 | CYL16: Hidden | CAD, AOB | 31 | png |
| SPHERE | sphere radius 2 about (2,1.5,1), 12 meridians x 6 bands, 62 points, 72 faces |  | PER, CAD, AOB | 264 | png |
| SPHEREH | hidden-line export of SPHERE | SPHERE: Hidden | CAD, AOB | 65 | png |
| DODECA | dodecahedron about (2,1.5,1), 20 points, 12 faces (coordinates ±1, ±0.618, ±1.618 times 1.2) |  | PER, CAD, AOB | 60 | png |
| DODECAH | hidden-line export of DODECA | DODECA: Hidden | CAD, AOB | 15 | png |

## Hidden-line pairs (view ISO unless said)

| File | What is in it | Pair of: what differs | Has | Lines | Picture |
|---|---|---|---|---|---|
| BOXREV | BOX with the front face (y=0) wound the wrong way | BOX: one face reversed | PER, CAD, AOB | 24 | png |
| BOXREVH | hidden-line export: that face and its edges are missing | BOXH | CAD, AOB | 7 | png |
| WALL1 | one face (0,1.5,0)-(4,1.5,2), seen from behind: Standort (-4,9,5) |  | PER, CAD, AOB | 4 | png |
| WALL1H | hidden-line export: **no lines** | WALL1: Hidden | CAD, AOB | 0 | png |
| WALL2 | the same with a second face the other way round, object 2 | WALL1: back face | PER, CAD, AOB | 8 | png |
| WALL2H | hidden-line export: the wall shows | WALL1H | CAD, AOB | 4 | png |
| DOORIN | BOX plus a face (object 2) x 1.5..2.5, z 0..1.2 lying in the front wall y=0 |  | PER, CAD, AOB | 28 | png |
| DOORINH | hidden-line: door gone, and the wall edge under it | DOORIN: Hidden | CAD, AOB | 11 | png |
| DOOROUT | the door at y=-0.05 | DOORIN: 0.05 forward | PER, CAD, AOB | 28 | png |
| DOOROUTH | hidden-line: door visible | DOORINH | CAD, AOB | 14 | png |
| FRAME | a wall 4 x 3 (y=0, upright) with a hole x 1..3, z 1..2, made of 4 faces |  | PER, CAD, AOB | 16 | png |
| FRAMEH | hidden-line export | FRAME: Hidden | CAD, AOB | 12 | png |
| BEHINDB | two boxes, (0,0,0) 2x1x2 and (1,2,0) 2x1x3, object numbers 1 and 2 |  | PER, CAD, AOB | 48 | png |
| BEHINDBH | hidden-line: the far box partly covered | BEHINDB: Hidden | CAD, AOB | 18 | png |
| CROSS | two boxes through each other: (0,1,0.5) 4x1x1 and (1.5,0,0) 1x3x2 |  | PER, CAD, AOB | 48 | png |
| CROSSH | hidden-line export | CROSS: Hidden | CAD, AOB | 23 | png |

## Numbers: the box 4x3x2 (or a tetrahedron), point and object numbers

| File | What is in it | Pair of: what differs | Has | Lines | Picture |
|---|---|---|---|---|---|
| NEG | box at (-6,-5,-4); view ISO moved by the same | BOX: moved | PER, CAD, AOB | 24 | png |
| FAR | box at (1000000,2000000,0); view moved by the same | BOX: moved | PER, CAD, AOB | 24 | png |
| HUGE | box 40000 x 30000 x 20000; view ISO times 10000 | BOX: scaled | PER, CAD, AOB | 24 | png |
| TINY | box 0.004 x 0.003 x 0.002; view ISO times 0.001 | BOX: scaled | PER, CAD, AOB | 24 | png |
| FRAC | tetrahedron typed as (0.000001,0.0000005,0) (3.141593,0.1234567,0) (1.4142136,2.7182818,0.3333333) (1.7320508,1.0000001,2.2360680); saved with 6 decimals |  | PER, CAD, AOB | 12 | png |
| PNOHI | BOX with point numbers 32001..32008 | BOX: numbers | PER, CAD, AOB | 24 | png |
| PNOGAP | BOX with numbers typed as 3000,10,200,4,5000,60,7,800; saved sorted | BOX: numbers | PER, CAD, AOB | 24 | png |
| PNONEG | BOX with numbers -8..-1 | BOX: numbers | PER, CAD, AOB | 24 | png |
| OBJSIX | BOX with faces numbered 1..6 | BOX: object numbers | PER, CAD, AOB | 24 | png |
| OBJODD | BOX with faces typed as 0,-5,30000,32767,40000,100000; saved 0,-5,30000,32767,-25536,-31072 | OBJSIX: numbers | PER, CAD, AOB | 24 | png |

## Transformations, done in the program (Alternate+K). WEDGE: points (0,0,0) (4,0,0) (4,1,0) (0,1,0) (0,0,2) (0,1,2), 5 faces, view ISO

| File | What is in it | Pair of: what differs | Has | Lines | Picture |
|---|---|---|---|---|---|
| WEDGE | the base |  | PER, CAD, AOB | 18 | png |
| TRA30 | α=30 | WEDGE | PER, CAD, AOB | 18 | png |
| TRB30 | β=30 | WEDGE | PER, CAD, AOB | 18 | png |
| TRD30 | δ=30 | WEDGE | PER, CAD, AOB | 18 | png |
| TRA270 | α=270 | WEDGE | PER, CAD, AOB | 18 | png |
| TRMOVE | shift (1.5,-2,0.25) | WEDGE | PER, CAD, AOB | 18 | png |
| TRABD | α=β=δ=30 at once | WEDGE | PER, CAD, AOB | 18 | png |
| TRALL | α=β=δ=30 and shift (1.5,-2,0.25) | WEDGE | PER, CAD, AOB | 18 | png |
| TRCEN | typed with Mittelpunkt (0,0,0), then α=90: turns about the origin | WEDGE: Mittelpunkt, turned | PER, CAD, AOB | 18 | png |

## Other things the program does, starting from WEDGE unless said

| File | What is in it | Pair of: what differs | Has | Lines | Picture |
|---|---|---|---|---|---|
| OFF500 | Nº-Offset 00500: points 501..506 | WEDGE: numbers | PER, CAD, AOB | 18 | png |
| OFFNEG | BOX typed with numbers 101..108, Nº-Offset -0100: points 1..8 |  | PER, CAD, AOB | 24 | png |
| JOINOK | Nº-Offset 00100, then Zuladen of a box (5,0,0) 2x2x3 with points 1..8 | WEDGE | PER, CAD, AOB | 42 | png |
| JOINBAD | the same Zuladen without the offset: six point numbers occur twice. The re-opened picture differs from the one before saving (`JOINBAD-before-saving.png`); **the exports show the latter** | JOINOK | PER, CAD, AOB | 42 | png |
| VOGEL | Vogelperspektive (V): saved Standort (2,1.5,51) | WEDGE: Standort | PER, CAD, AOB | 18 | png |
| MITTE | typed with Standort (8,-6,5), Blickpunkt (4,0,2), Mittelpunkt (2,1.5,1); then `=`: saved Mittelpunkt (4,0,2) |  | PER, CAD, AOB | 18 | png |
| PARS | Standort typed in its box: (-3.5,-4.25,6.125) | WEDGE: Standort | PER, CAD, AOB | 18 | png |
| PARB | Blickpunkt typed: (3,0.5,0.5) | WEDGE: Blickpunkt | PER, CAD, AOB | 18 | png |
| PARM | Mittelpunkt typed: (3,0.5,0.5) | WEDGE: Mittelpunkt | PER, CAD, AOB | 18 | png |
| ZOOMIN | export after `<` twice: 1.44 times as big about (160,105.25) mm (no PER) | WEDGE: zoom | CAD, AOB | 18 | png |
| ZOOMOUT | export after `>` twice: 1/1.44 | WEDGE: zoom | CAD, AOB | 18 | png |
| ZOOMOFF | export after `<` eight times (x 4.30): lines run off the screen, negative coordinates, not cut | WEDGE: zoom | CAD, AOB | 18 | png |
| PANLEFT | export after the left arrow once: every x + 319 mm, all off the screen | WEDGE: panning | CAD, AOB | 18 | png |
| NEAR | view ISO; 2-point faces (0,0,0)-(4,0,0) and (2,1.5,1)-(14,-10.5,9), the second ending behind the viewer: it is **not drawn and not exported** |  | PER, CAD, AOB | 2 | png |

## Many and mixed

| File | What is in it | Pair of: what differs | Has | Lines | Picture |
|---|---|---|---|---|---|
| GRID50 | 10 x 5 boxes of 1 x 1, heights 0.5..1.25, spacing 1.5: 400 points, 300 faces, objects 1..50; Standort (-6,-10,10), Blickpunkt (7,3,0). 1200 lines |  | PER, CAD, AOB | 1200 | png |
| GRID50H | hidden-line export of GRID50 | GRID50: Hidden | CAD, AOB | 389 | png |
| MIX | box, tetrahedron, pyramid (objects 1..3) and two 2-point faces (9); Standort (11,-9,8), Blickpunkt (2.5,2,1) |  | PER, CAD, AOB | 56 | png |
| MIXH | hidden-line export of MIX | MIX: Hidden | CAD, AOB | 23 | png |
