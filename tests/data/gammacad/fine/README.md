# GammaCAD PRO test drawings, finer set

Made for these tests in GammaCAD PRO 3.00 for Windows (Gamma Software, shareware, 1996), in Wine. These add to the set in
`programs/gammacad/testdata` (one file per kind of object, and two whole drawings): mostly pairs that differ in one thing.

- `NAME.gc1`: the drawing in the program's own format (version 3.00c95). `round.sym` and `nest.sym` are symbols, in the same format.
- `NAME.dxf`: the same drawing from the program's DXF export (AutoCAD release 12). The program writes nothing else.
- `pictures/NAME.png`: the file opened again after a restart of the program, cut to the drawing area. **All 72 files opened**, the
  right name was in the title bar for each, and the program's own count of objects by type was taken. Most pictures are of Zoom page.
  `view-zoomed`, `numbers-negative`, `numbers-large`, `numbers-small`, `round` and `nest` show the view that's saved in the file.

Drawn through the program's automation with typed coordinates, except: the dimensions (mouse, with a grid snap of .5), the fillet in
`corner-filleted` (mouse, Modify > Fillet) and the paper in `page-a4` and `page-landscape` (mouse, Print/plot setup).

Unless it says otherwise: upright Letter, inches, 0,0 at the bottom left, layer MAIN, solid black lines of width 0.
**The base** is one line from 1,1 to 4,3 (`line-base`). "Rect" is the rectangle 1,1 to 4,3.

## Lines and what's done to them

| File | What is in it | Pair of, and the difference |
|---|---|---|
| `line-base` | line 1,1 to 4,3 | |
| `line-red` | the line, colour 255,0,0 set before drawing | `line-base`: colour |
| `line-changed` | the line drawn black, then changed to red (Change) | `line-red`: how it got its colour |
| `line-dash` | line type 1 | `line-base`: type |
| `line-wide` | width 0.1 | `line-base`: width |
| `line-moved` | moved by 1,2: 2,3 to 5,5 | `line-base`: moved |
| `line-copied` | the line and a copy 1,2 further | `line-base`: copy |
| `line-rotated` | turned 90 degrees about 1,1: to -1,4 | `line-base`: turned |
| `line-scaled` | scaled by 2 from 1,1: to 7,5 | `line-base`: scaled |
| `line-mirrored` | mirrored over x = 5, old one removed: 9,1 to 6,3 | `line-base`: mirrored |
| `line-deleted` | base line and a line 1,4 to 4,4; the base line then deleted | `line-layer`: nothing of the deleted line is kept |
| `line-broken` | line 1,1 to 5,1 with 2 to 3 broken out: two lines | |
| `line-extended` | line 5,0.5 to 5,3; line 1,1 to 3,1 extended to it | |
| `offset` | line 1,1 to 4,1 and circle 3,4 radius 1, each offset by 0.5: the new line is at y 0.5, the new circle has radius 1.5 | |
| `corner-sharp` | lines 1,1 to 4,1 and 1,1 to 1,4 | |
| `corner-filleted` | the same, filleted with radius 0.5: lines from 1.5 and an arc about 1.5,1.5 | `corner-sharp`: fillet |

## Layers

Line 1,1 to 4,3 on WALLS, line 1,4 to 4,4 on MAIN.

| File | WALLS | Pair of |
|---|---|---|
| `line-layer` | on, not locked, prints | `line-base` (second line, and a layer) |
| `layer-off` | off | `line-layer` |
| `layer-locked` | locked | `line-layer` |
| `layer-noprint` | not printed | `line-layer` |

## Arcs, circles, polylines, fills

| File | What is in it | Pair of, and the difference |
|---|---|---|
| `arc-base` | centre 3,3, radius 1, 0 to 90 degrees | |
| `arc-swapped` | the same two ends the other way round: 90 to 0 degrees | `arc-base` |
| `arc-across-zero` | centre 3,3, radius 1, 315 to 45 degrees | |
| `circle-base` | centre 3,3, radius 1 | |
| `rect-base` | rect (an open polyline with the first corner repeated) | |
| `rect-solid` | rect and a solid black fill | `rect-base`: fill |
| `rect-solid-red` | the fill in 255,0,0 | `rect-solid`: colour |
| `rect-hatch-cross` | the fill of type 4, cross | `rect-solid`: pattern |
| `rect-exploded` | rect exploded into four lines | `rect-base`: exploded |
| `fill-hole` | rect 1,1 to 5,5 filled 128,128,128, then 2,2 to 4,4 filled white. The program has no real holes | |
| `order-red-first` | 1,1 to 3,3 filled red, then 2,2 to 4,4 filled blue | `order-blue-first`: order |
| `order-blue-first` | the same two, blue drawn first | |
| `pline-open` | polyline 1,1 3,1 2,3, open | |
| `pline-closed` | the same, closed | `pline-open`: closed flag |

## Text

Arial 0.3 high at 1,1 (top left of the text) unless it says otherwise.

| File | What is in it | Pair of, and the difference |
|---|---|---|
| `text-base` | "Test" | |
| `text-angle45` | angle 45 degrees | `text-base`: angle |
| `text-tall` | height 0.6 | `text-base`: height |
| `text-changed` | "Test" changed to "Changed" (Change text) | `text-base`: words |
| `text-after-dxf` | "Test", saved after a DXF export, so it has `DXFELEMS` records | `text-base`: saved after export |
| `text-accents` | "Àéîõü çñßØ" at 1,1 and "45° ±2 µm £ €" at 1,2 (cp1252) | |
| `text-long` | 200 characters, "word0 word1 ... word29 ", 0.1 high at 0.5,5 | |
| `text-two-lines` | one text with CR LF between "first" and "second", at 1,3. It shows on one line with two boxes. Made by automation; the text box may not allow it | |

## Symbols

| File | What is in it |
|---|---|
| `round.sym` | circle at 0,0 radius 0.5 and line 0,0 to 1,0; base point 0,0 |
| `nest.sym` | `ROUND` inserted at 1,1, and a rectangle 0.25,0.25 to 2.5,1.75; base point 1,1 |
| `circle-symbol-once` | `ROUND` at 2,2. Its circle is a polyline of 54 vertices in the block |
| `circle-symbol-twice` | `ROUND` at 2,2, and at 5,2 at scale 2 |
| `symbol-nested` | `NEST` at 3,3, and at 3,6 at scale 2: a symbol inside a symbol |
| `symbol-library` | the program's own `CAR` at 3,3 and `N_ARROW` at 5,6 |

## Dimensions

Our own `D_ARROW` (a filled triangle 0,0 1,.2 1,-.2) was used, not the program's. Text Arial 0.2, arrows 0.2, offset 0.1.

| File | What is in it | Pair of, and the difference |
|---|---|---|
| `dim-horizontal` | rect 1,1 to 5,3; horizontal dimension of its top, line at y 4, "4.00" | |
| `dim-override` | the words typed over: "about4" | `dim-horizontal`: words |
| `dim-arrow-large` | arrow size 0.5 | `dim-horizontal`: arrows |
| `dim-vertical` | rect 1,1 to 5,3; vertical dimension of its right side, line at x 6, "2.00" | |
| `dim-parallel` | line 1,4 to 4,6 dimensioned above it, "3.61" | |
| `dim-radial` | circle 3,5 radius 1, radial dimension to 5,6, "1.00" | |
| `dim-leader` | rect 1,1 to 5,3; leader from 5,3 to 6,4, "Corner" | |

## Numbers, settings, page

| File | What is in it | Pair of, and the difference |
|---|---|---|
| `numbers-negative` | line -3,-2 to -1,-1; circle -2,-4 radius 1; point -1.5,-0.5 | |
| `numbers-large` | line 0,0 to 1000000,2000000; circle 500000,500000 radius 123456.789 | |
| `numbers-small` | line .000001,.000002 to .000003,.000004; circle .000002,.000002 radius .000001 | |
| `numbers-fraction` | line 1.123456789012, 2.000000001 to 3.3333333333333, 6.6666666666667 | |
| `plot-scale-4` | the base, plot scale 4 | `line-base`: scale |
| `plot-metric` | the base, metric scale 1 (stored as 2.54) | `line-base`: metric |
| `page-origin` | the base, corner of the page at -2,-3 | `line-base`: origin |
| `units-feet` | the base, feet and inches, 2 places, 1/16 | `line-base`: number format |
| `units-scientific` | the base, scientific, 2 places, 1/16 | `line-base`: number format |
| `units-4-places` | the base, decimal, 4 places, 1/16 | `line-base`: places |
| `grid-shown` | the base, grid 0.5 by 0.5 from 0,0, shown | `line-base`: grid |
| `base-point` | the base, drawing's base point 2,2.5 | `line-base`: base point |
| `view-zoomed` | the base, saved looking at 0,0 to 2,2 | `line-base`: view |
| `page-a4` | the base on A4 | `line-base`: paper |
| `page-landscape` | the base on Letter sideways | `line-base`: orientation |
| `many-objects` | 400 objects: rows j 0 to 19, places i 0 to 9, x = .5+.75i, y = .5+.5j: a line from x,y to x+.5,y+.25 and a circle at x+.25,y+.25 radius .1. Row colours in turn black, red, 0,128,0, blue | |
| `dxf-imported` | `testdata/objects.dxf` read into an empty drawing. No `.dxf` of it, see below | `testdata/objects.gc1`: came through DXF |

## What the pictures don't show

These groups give the same picture, which is right, because the difference isn't visible at Zoom page:
`line-layer`, `layer-locked`, `layer-noprint`; `layer-off` and `line-deleted`; `rect-base` and `rect-exploded`; `line-red` and
`line-changed`; `line-base`, `base-point` and the three `units-` files.

## Not here, and why

- **DXF of `dxf-imported`**: export of that drawing failed twice, right after the import and after opening the saved file, and left
  186 bytes. Only tried through automation, in Wine.
- **An empty text**: automation refuses `CreateText` with no words.
- **Dimensions through automation** (`CreateLinearDim`): the drawing then couldn't be saved ("Error writing to the output file!"),
  though `D_ARROW` was in the program's folder. That's why they're drawn with the mouse.
- `Fillet` through automation returned true and changed nothing.
- The program has no splines, freehand lines, groups, attributes, 3D or angular dimensions. It can't save older versions.
- Printing to a file gave no file in the earlier set and wasn't tried again.
- Fills and bitmaps are left out of every DXF.

## Reading them

`new/notes/gc1read.py` reads all 72, with no unknown record. `new/notes/check-set.py` compares them with the numbers above:
1715 checks, none differ. `new/notes/format.md` has the format, with the page settings that these files explained.
