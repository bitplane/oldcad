# CAD/DRAW: finer test drawings

Made for this purpose in CAD/DRAW 1.11a for Windows 3.1 (TommySoftware, Berlin, 1990-1993; authors Stefan Malz and Olaf Kassner), under Wine. They add to the set in `tests/data/cad-draw/`. No names or paths of ours are in them.

Every drawing was opened again after a restart. `screen/NAME.png` shows it then: top ruler and sheet, 2.73 pixels to a millimetre. The `.mpi` pairs were opened with File > Load and the box MPI ticked.

Positions are x,y in mm from the top left corner of an A4 sheet, as typed (y negative downwards). In a file: x - 105, y + 148.5. Unless said otherwise: black, 0.25 mm, full narrow line, outline only, layer 1, no group.

"line" is 20,-30 to 120,-70. "triangle" is 40,-40 90,-50 50,-75. "dim" is a distance dimension of 30,-60 to 120,-80, clicked with the dimension line at 75,-40 and the number at 75,-38, with the program's default settings (it reads 92.2).

## Splines (`.mpg`)

| File | What is in it |
|---|---|
| spl3 | Spline through 20,-80 70,-40 120,-80 |
| spl3res | The same after Construction > Resolve. The program leaves a spline as it is |
| splbig2 | Two points, 10,-200 200,-40: a straight line |
| splbig3 | 10,-200 105,-40 200,-200 |
| splbig3h | 10,-200 105,-120 200,-200: as splbig3 with the middle point lower |
| splbig3u | 10,-200 40,-40 200,-200: unequal spacing |
| splbig4 | 10,-200 60,-40 150,-40 200,-200 |
| splbig5 | 10,-150 50,-50 105,-250 160,-50 200,-150 |

## Dimensions: each is "dim" with one setting changed in Special > Parameters

| File | The change |
|---|---|
| dim | none |
| dimnoex2 | "Extension line - end" off |
| dimnoa1 | Arrow head at the start: No symbol |
| dimnoa2 | Arrow head at the end: No symbol |
| dimah2 | Two changes: start "outside, filled", end "Oblique, normal" |
| dimah9 | Two changes: start "Point, normal", end "Circle, normal" |
| dimcent | "Centered" on |
| dimopen | "Close to line" off (the number stays where clicked) |
| dimred | Dimension colour 100,0,0 |
| dimdig0 | Fractional digits 0 (reads 92) |
| dimh7 | Number height 7 mm (default 3.5) |
| dimtolh | Tolerance height 4 mm (default 2.5) |
| dimlw | Line width 0.7 mm |
| dimfree | "Fixed distance to object" (10 mm) off: the line goes where clicked |
| dimperp | "Moved perpendicularly" off |

## Arrow lines (Special > Dimension line, straight)

| File | What is in it |
|---|---|
| arrow | From 30,-40 to 120,-60 with the default arrow heads (inside, filled) |
| arrow2 | The same with "Point, normal" at the start and "Oblique, normal" at the end |

## Groups, colour, layer, details, lettering

| File | What is in it |
|---|---|
| grp2 | Triangle and a line 20,-100 120,-130 as one group; circles centre 150,-50 and 150,-110, radius 15, as a second |
| grpfree | grp2 with the first group released. The circles' group is now number 1 |
| lred | line in 100,0,0 |
| lay5 | line on layer 5 |
| chauthor | line, with "Change words" typed as Change author in Edit > Drawing details |
| text | "A1" from the line editor at 30,-40, height 10, angle 0 |
| textnar | The same, narrow |
| textita | The same, italic |

## Settings file (`.mpg` + `.mpi`)

Each `.mpi` differs from `mbase.mpi` in one setting (and in the file name and time it keeps).

| Files | The setting | The drawing |
|---|---|---|
| mbase | none | line |
| msheet | Sheet changed to A3 on its side (420 x 297) in View > Sheet format | line |
| minch | Units: inches | from 1,-1 to 5,-3 inches |
| miso | Isometric grid | line |
| mname | Layer 2 named Plate (also `screen/mname-layers.png`) | line |
| morigin | Origin of the rulers put at 50,-100 | from -30,70 to 70,30 counted from the new origin |
| mscale | Scale 2:1 | typed 10,-15 to 60,-35, the same on paper as line |

## Symbol library (`.tvl`)

`shapes.tvl`: a new library with one symbol named "Ring", a circle of radius 15 (drawn at 40,-40), reference point on the circle at 40,-55. It loads again after a restart and shows in Insert symbol (`screen/shapes.png`). The library keeps leftover memory in its text fields, with words of the program's own.
