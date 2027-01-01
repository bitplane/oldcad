# Finer test drawings: Aegis DRAW Plus 2.01

Made on 1 January 2027 in Aegis DRAW Plus V2.01 (Amiga; William Volk, Red Shark Software, for Aegis Development; (c) 1985 Next Frontier Corp.), running on an emulated A500 in FS-UAE. One kind of thing per file, and pairs that differ in one step. The first set, with the part, part list, bitmap, palette, settings and other plotter drivers, is one folder up.

Each drawing has the native file (no extension), `NAME.hpgl` (Project > Save As > Plot, HP 7475A, fitted to the page) and `pictures/NAME.png` (the native file opened again after a restart). Positions are in drawing units, X right, Y up. Mouse positions used Grid Snap 5 and Data Snap off; other numbers were typed into requesters.

`python3 -B -I ../../notes/tools/check-fine.py .` compares the files with the numbers here.

## Line attributes

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| line-base | Line (20,20)-(100,60), black, A0, solid, weight 2 |  | png | yes (checked by eye) |
| line-green | The same line in colour 4 | line-base: colour | png | yes |
| line-yellow | The same line in colour 11 | line-base: colour | png | yes |
| line-colour-15 | The same line in colour 15 | line-base: colour | png | yes |
| line-pattern-1 | The same line in line pattern 1 (menu order from the top, 0 = solid) | line-base: pattern | png | yes |
| line-pattern-2 | The same line in line pattern 2 (menu order from the top, 0 = solid) | line-base: pattern | png | yes |
| line-pattern-3 | The same line in line pattern 3 (menu order from the top, 0 = solid) | line-base: pattern | png | yes |
| line-pattern-4 | The same line in line pattern 4 (menu order from the top, 0 = solid) | line-base: pattern | png | yes |
| line-pattern-5 | The same line in line pattern 5 (menu order from the top, 0 = solid) | line-base: pattern | png | yes |
| line-pattern-6 | The same line in line pattern 6 (menu order from the top, 0 = solid) | line-base: pattern | png | yes |
| line-pattern-7 | The same line in line pattern 7 (menu order from the top, 0 = solid) | line-base: pattern | png | yes |
| line-pattern-8 | The same line in line pattern 8 (menu order from the top, 0 = solid) | line-base: pattern | png | yes |
| line-weight-0 | The same line in weight 0 (0 thinnest, 3 thickest) | line-base: weight | png | yes |
| line-weight-1 | The same line in weight 1 (0 thinnest, 3 thickest) | line-base: weight | png | yes |
| line-weight-3 | The same line in weight 3 (0 thinnest, 3 thickest) | line-base: weight | png | yes |
| line-layer-b0 | The same line on layer B0 (stored 1) | line-base: layer | png | yes |
| line-layer-a1 | The same line on layer A1 (stored 25). Picture blank: only A0 to P0 are shown after a start | line-base: layer | png | yes |
| line-layer-y9 | The same line on layer Y9 (stored 249). Picture blank: only A0 to P0 are shown after a start | line-base: layer | png | yes |

## Closed shapes and fills

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| rect-base | Unfilled rectangle (20,20)-(100,60) |  | png | yes |
| rect-fill-1 | Filled rectangle (20,20)-(100,60), swatch 0 (solid) | rect-base: filled | png | yes |
| rect-fill-2 | Filled rectangle (20,20)-(100,60), swatch 1 (horizontal lines) | rect-fill-1: swatch | png | yes |
| rect-fill-3 | Filled rectangle (20,20)-(100,60), swatch 2 (vertical lines) | rect-fill-1: swatch | png | yes |
| rect-fill-4 | Filled rectangle (20,20)-(100,60), swatch 3 (square grid) | rect-fill-1: swatch | png | yes |
| rect-fill-5 | Filled rectangle (20,20)-(100,60), swatch 4 (diagonal, falling) | rect-fill-1: swatch | png | yes |
| rect-fill-6 | Filled rectangle (20,20)-(100,60), swatch 5 (diagonal, rising) | rect-fill-1: swatch | png | yes |
| rect-fill-7 | Filled rectangle (20,20)-(100,60), swatch 6 (diagonal cross) | rect-fill-1: swatch | png | yes |
| rect-fill-8 | Filled rectangle (20,20)-(100,60), swatch 7 (open grid) | rect-fill-1: swatch | png | yes |
| rect-fill-blue | Solid filled rectangle in colour 5 | rect-fill-1: colour | png | yes |
| circle-base | Circle centre (60,45) radius 25 |  | png | yes |
| circle-filled | The same circle, solid fill | circle-base: filled | png | yes |
| ellipse-wide | Ellipse centre (60,35), radii 40 and 15 |  | png | yes |
| ellipse-tall | Ellipse centre (55,45), radii 15 and 35 |  | png | yes |
| ellipse-filled | ellipse-wide with fill swatch 3 | ellipse-wide: filled | png | yes |
| polygon-pentagon | Polygon (30,20) (70,20) (85,50) (50,75) (15,50), closed by the program |  | png | yes |
| polygon-filled | The same pentagon, fill swatch 4 | polygon-pentagon: filled | png | yes |
| polyline-open | Line tool: (10,20) (40,60) (70,20) (100,60) (130,20) |  | png | yes |
| polyline-closed | Line tool back to its start: (20,20) (80,20) (50,70) (20,20) |  | png | yes |
| freehand | One FreeHand stroke through about (20,20) (30,45) (45,60) (60,45) (75,25) (90,40) (100,65) (115,70) (130,40). FreeHand ignores Grid Snap, so values are not whole |  | png | yes |
| smooth-closed | Smoothed Line path (20,20) (100,20) (100,60) (20,60) (20,20) |  | png | yes |
| smooth-polygon | Smoothed polygon (30,20) (70,20) (85,50) (50,75) (15,50) | polygon-pentagon: smoothing | png | yes |

## Arcs (centre (60,40); angles counterclockwise from +X)

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| arc-0-90 | Radius 30, picked 0 then 90 degrees |  | png | yes |
| arc-90-0 | Radius 30, picked 90 then 0 degrees: 270 degrees of sweep | arc-0-90: pick order | png | yes |
| arc-270 | Radius 30, 0 to 270 degrees |  | png | yes |
| arc-across-0 | Radius 28.2843, 315 to 45 degrees |  | png | yes |

## Text (anchor (20,40) and font 5 x 10 unless said)

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| text-base | `ABC abc 123` |  | png | yes |
| text-size | The same with Font Size 10 x 20 | text-base: size | png | yes |
| text-quote | `say "hi" now` |  | png | yes |
| text-punct | `a;b,c.d/e\f [g] {h} -1 #` |  | png | yes |
| text-long | Anchor (10,40). Typed `The quick brown fox jumps over the lazy dog 0123456789 END`; the program kept the first 30 characters |  | png | yes |
| text-empty | Text tool, Return with nothing typed: no entity. Picture blank | text-base | png | yes |

## Dimensions

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| dim-horizontal | Picked (20,30) then (100,30): reads 80 |  | png | yes |
| dim-reversed | Picked (100,30) then (20,30) | dim-horizontal: pick order | png | yes |
| dim-vertical | (30,10) to (30,70). Font stored as 60/14 |  | png | yes |
| dim-diagonal | (20,20) to (100,80): reads 100 |  | png | yes |
| dim-size | dim-horizontal with Font Size 10 x 20. Stored as 80/14 for both | dim-horizontal: font | png | yes |
| dim-units-decimal | dim-horizontal with Options > Units > Decimal. Same records | dim-horizontal: units | png | yes |
| dim-units-feet | dim-horizontal with Units > Feet: read `80'` on screen. Same records | dim-horizontal: units | png | yes |

## Parts (PAIR = square (20,20)-(40,40) and circle (60,30) r 10, grouped with the box (10,10)-(80,50))

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| part-base | One instance of PAIR at (80,50) |  | png | yes |
| part-twice | A second instance placed with the Part tool at (100,60) | part-base: one more instance | png | yes (checked by eye) |
| part-unused | The only instance erased with Edit > Erase; the definition is still in the file. Picture blank | part-base | png | yes |
| part-nested | PAIR instance plus line (20,10)-(70,10) grouped as OUTER with the box (5,5)-(100,60). OUTER holds copies of the geometry, not a reference | part-base | png | yes |
| part-mirrored | Edit > Mirror to the right: a second instance with Y scale -1, angle 3.14159 | part-base | png | yes |
| part-rotated-30 | Edit > Numeric, box (10,10)-(80,60), Angle 30 | part-base: angle | png | yes |
| part-half-size | Edit > Numeric, box (10,10)-(90,60), Width 40 and Height 25: scales 0.5 | part-base: scale | png | yes |

## Edit > Numeric (each pair is the object before and after)

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| rect-40 | Rectangle (20,20)-(60,40) |  | png | yes |
| rect-40-turned-30 | Turned 30 degrees about (10,10): still a path | rect-40: angle | png | yes |
| ellipse-40 | Ellipse centre (50,30), radii 30 and 10 |  | png | yes |
| ellipse-turned-30 | Turned 30: centre (34.641,47.3205), angle 0.523597 | ellipse-40: angle | png | yes |
| arc-40 | Arc centre (40,30), radius 30, 0 to 90 degrees |  | png | yes |
| arc-turned-30 | Turned 30: 30 to 120 degrees | arc-40: angle | png | yes |
| text-40 | `ABC abc 123` at (20,30) |  | png | yes |
| text-turned-30 | Turned 30: text angle 0.523597 | text-40: angle | png | yes |
| text-half-width | Width of the box 80 -> 40: font width 2.5 | text-40: width | png | yes |
| circle-40-half-width | Circle (60,40) r 20, box width 80 -> 40: centre (35,40), radius still 20 |  | png | yes |
| dim-turned-30 | Dimension (20,30)-(80,30) turned 30 about (10,10) |  | png | yes |

## Other edits

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| edit-erased | Two lines at Y=20 and Y=50, (20..100); the upper removed with the Eraser tool. Only one record |  | png | yes |
| overlap-blue-under | Solid blue (20,20)-(70,50), then solid magenta (50,35)-(100,70) |  | png | yes |
| overlap-blue-over | The same after Tools > Back on the magenta one: record order swapped | overlap-blue-under: order | png | yes |
| array-3 | Rectangle (20,20)-(30,30), Edit > Array width 20, height 10, 3 copies |  | png | yes |
| everything | Line, blue rectangle, green circle, magenta ellipse, triangle, arc, text `ALL`, dimension 50, hatched rectangle, dashed thin line, smoothed path |  | png | yes |
| many-200 | 200 rectangles 5 x 5: 20 across in steps of 8, 10 up in steps of 8, made with two Arrays from (5,5)-(10,10) |  | png | yes |

## Numbers (line (20,20)-(80,60), then Edit > Numeric on the box (10,10)-(100,70))

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| num-negative | Box origin moved to (-500,-250): ends (-490,-240) and (-430,-200). Off the sheet, so the picture is blank |  | png | yes |
| num-far | Box origin moved to (1000000,-2000000). Off the sheet (blank). The file holds 100001..100007, -199999..-199995 where ten times that was meant |  | png | yes |
| num-huge | Box origin typed as (123456789,10): shows the precision the file keeps. Off the sheet (blank). Ends stored as 1.23457e+08 |  | png | yes |
| num-fraction | Box origin typed as (12.3456789,9.87654321) |  | png | yes |
| num-tiny | Box Width 0.09 and Height 0.06 (scale 0.001): ends (10.01,10.01) and (10.07,10.05). Too small to show: picture looks blank |  | png | yes |

## Sheet and layers

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| format-big-sheet | No objects. Format X -1000, Y -500, Width 100000, Height 60000, Scale 48 | testdata/EMPTY: format | png | yes |
| layers-two | Line Y=20 on B0 and line Y=50 on A0, both shown |  | png | yes |
| layers-two-b0-hidden | The same with B0 hidden in Layers Shown when saved: hiding is not stored | layers-two: display only | png | yes |
| format-million | No objects. Format Width 1000000, Height 2000000 typed; the file holds 100000 200000 (see format.md) | testdata/EMPTY: format | png | yes |

## Not here

- Accented letters: Alt dead keys did not reach the program as Alt in this emulator setup.
- Tab numeric entry did not open with FS-UAE here, so drawing positions are clicks on a 5-unit grid.
- Direct Plot and Print need a plotter or printer.
- Part library, Part List, IFF bitmap, Colors, Settings and the Epson, PIXY and DMP plot drivers: one example of each is in `testdata/` one folder up.
- Line patterns are visible in the pictures at screen resolution only as far as 640 x 200 allows.
