# MegaCAD test drawings, second set

Drawn for this purpose in MegaCAD Lt 1.5 PL for Windows 95 (1997, MegaTech Software GmbH), under Wine, by script, with typed positions. No names in them. The first, older set is in the folder above.

Each `.PRT` is `MegaCad11`. `.DXF` (program's converter, `WDXF5`) is there for every one; `.DWG` (AutoCAD 12, `AC1009`) and `.PLT` (HP-GL, from `WPLOT5`) for a few, as the table says. The two `.MAC` are symbol files. Positions are x,y in mm, y up. Where nothing else is said: style 1, pen 1, width 1, layer 0, group 0; lines colour 6, circles and arcs 2.

Every `.PRT` and `.MAC` was opened again after a restart, with its name seen in the title bar: the picture is from that (`pictures/`, zoomed to fit the drawing). The symbol records hold the path `C:\F\FLAG.MAC` or `C:\F\PAIR.MAC`.

The letters are the program's `tfont1.vft`, which isn't here.

Some pictures are the same, pixel for pixel, and rightly so: pen, layer, group and a layer's name don't show on screen (`line-base`, `-pen5`, `-layer3`, `-layer3-named`, `-group3`, and `two-lines-deleted`, which is the same one line); `line-colour12` and `line-recoloured` are both the red line; and lines from 0,0 with the same slope look alike when zoomed to fit (`line-large` and `units-metre`; `units-inch` and `units-foot`).

## Lines and what is set on them

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| line-base.PRT | One line 20,20 to 80,50. Colour 6, style 1, pen 1, width 1, layer 0, group 0 | - | DXF | pictures/line-base.png | yes |
| line-colour12.PRT | The same, colour 12 (red) picked before drawing | line-base: colour of the line and of the top bar in the settings | DXF | pictures/line-colour12.png | yes |
| line-recoloured.PRT | line-base, then changed to colour 12 with `EA` | line-base: one byte. line-colour12: the top bar in the settings | DXF, DWG | pictures/line-recoloured.png | yes |
| line-style3.PRT | Line style 3 | line-base: style | DXF, DWG | pictures/line-style3.png | yes |
| line-width4.PRT | Width 4 | line-base: width | DXF | pictures/line-width4.png | yes |
| line-pen5.PRT | Pen 5. Looks the same on screen | line-base: pen | DXF | pictures/line-pen5.png | yes |
| line-layer3.PRT | Layer 3. Looks the same on screen | line-base: layer | DXF | pictures/line-layer3.png | yes |
| line-group3.PRT | Group 3. Looks the same on screen | line-base: group | DXF | pictures/line-group3.png | yes |
| line-layer3-named.PRT | Layer 3, which is named "Walls"; group 3 is named "Frame" and is empty | line-layer3: the two names | DXF | pictures/line-layer3-named.png | yes |

## Things done to a drawn line

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| two-lines.PRT | 20,20 to 80,50 and 20,70 to 80,70 | - | DXF | pictures/two-lines.png | yes |
| two-lines-deleted.PRT | The second erased. Nothing of it is left in the file | two-lines: one line fewer, the box round all | DXF | pictures/two-lines-deleted.png | yes |
| two-lines-moved.PRT | The second moved by 0,20: 20,90 to 80,90 | two-lines | DXF | pictures/two-lines-moved.png | yes |
| two-lines-turned.PRT | The second turned 30 degrees round 20,70: ends at 71.96,100 | two-lines | DXF | pictures/two-lines-turned.png | yes |
| two-lines-mirrored.PRT | The first mirrored in the line x = 100: 180,20 to 120,50 | two-lines | DXF | pictures/two-lines-mirrored.png | yes |

## Numbers, units and grid

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| line-negative.PRT | -80,-50 to -20,-10 | - | DXF | pictures/line-negative.png | yes |
| line-large.PRT | 0,0 to 1000000,500000 | - | DXF | pictures/line-large.png | yes |
| line-fraction.PRT | 12.345,6.789 to 87.654,43.21 | - | DXF | pictures/line-fraction.png | yes |
| line-tiny.PRT | 10,10 to 10.004,10.002, and 20,20 to 80,20. The short one is too small to see | - | DXF | pictures/line-tiny.png | yes |
| units-inch.PRT | Unit inch. 0,0 to 4,2 typed: 101.6,50.8 mm in the file | the other units | DXF | pictures/units-inch.png | yes |
| units-foot.PRT | Unit foot. 0,0 to 1,0.5 typed: 304.8,152.4 | the other units | DXF | pictures/units-foot.png | yes |
| units-metre.PRT | Unit m. 0,0 to 0.1,0.05 typed: 100,50 | the other units | DXF | pictures/units-metre.png | yes |
| grid-origin.PRT | Origin for typed positions 7,13, second origin 3,4, dots every 12.5, snap every 2.5. 20,20 to 80,50 typed: stored as 27,33 to 87,63 | - | DXF | pictures/grid-origin.png | yes |

## Points, lines and polygons

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| point.PRT | A point at 40,30 | - | DXF | pictures/point.png | yes |
| rectangle.PRT | 20,20 to 80,60, as four lines | - | DXF | pictures/rectangle.png | yes |
| lines-double.PRT | The two-lines tool, distance 8, through 20,20, 100,20, 120,60: four lines, the second pair 8 to the left, mitred at 95.06,28 | - | DXF | pictures/lines-double.png | yes |
| line-parallel.PRT | 20,20 to 100,40, and a parallel 10 above it | - | DXF | pictures/line-parallel.png | yes |
| line-tangent.PRT | Circles 40,40 radius 10 and 100,60 radius 20, and a line touching both from above | - | DXF | pictures/line-tangent.png | yes |
| polygon-5.PRT | Five sides, radius 25 round 60,50, first corner at 60,75 | - | DXF, DWG | pictures/polygon-5.png | yes |

## Circles

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| circle.PRT | Centre 60,50, radius 20 (centre and point) | - | DXF, DWG, PLT | pictures/circle.png | yes |
| circle-radius.PRT | Centre 60,50, radius 12.5 (radius and centre) | - | DXF | pictures/circle-radius.png | yes |
| circle-3points.PRT | Through 40,40, 60,60, 80,40: centre 60,40, radius 20 | - | DXF | pictures/circle-3points.png | yes |
| circle-concentric.PRT | The circle, and one round it 5 further out: radius 25 | circle | DXF | pictures/circle-concentric.png | yes |
| circle-tangent-2lines.PRT | Lines 20,20 to 120,20 and 20,20 to 20,100, and a circle of radius 10 touching both: centre 30,30 | - | DXF | pictures/circle-tangent-2lines.png | yes |
| circle-tangent-3lines.PRT | Triangle 20,20, 100,20, 20,80 and the circle in it: centre 40,40, radius 20 | - | DXF | pictures/circle-tangent-3lines.png | yes |

## Arcs (all run anticlockwise in the file)

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| arc.PRT | Centre 60,50, radius 20, 0 to 90 degrees | - | DXF | pictures/arc.png | yes |
| arc-other-side.PRT | The same points, the other part kept: 90 to 360 | arc | DXF | pictures/arc-other-side.png | yes |
| arc-across-0.PRT | -60 to 60 degrees, radius 20 (ends typed as 70,32.679 and 70,67.321) | - | DXF, DWG | pictures/arc-across-0.png | yes |
| arc-3points.PRT | Through 20,20, 40,40, 60,20: centre 40,20, radius 20, 0 to 180 | - | DXF | pictures/arc-3points.png | yes |
| arc-ends-90deg.PRT | From its ends 20,30 and 60,30 and an angle of 90: centre 40,50, radius 28.28, 225 to 315 | - | DXF | pictures/arc-ends-90deg.png | yes |
| arc-ends-180deg.PRT | The same ends, angle 180: centre 40,30, radius 20, 180 to 360 | arc-ends-90deg | DXF | pictures/arc-ends-180deg.png | yes |
| arc-concentric.PRT | arc-3points and one round the same centre, radius 26 | - | DXF | pictures/arc-concentric.png | yes |
| arc-tangent.PRT | Line 20,20 to 80,20 and an arc touching it: centre 80,30, radius 10, -90 to 90 | - | DXF, DWG | pictures/arc-tangent.png | yes |

## Ellipses

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| ellipse.PRT | Centre 60,50, half axes 30 and 15 | - | DXF, DWG | pictures/ellipse.png | yes |
| ellipse-turned.PRT | The same turned 30 degrees | ellipse: tilt | DXF | pictures/ellipse-turned.png | yes |
| ellipse-part.PRT | Part of it, from the direction of 85,70 to that of 30,40: stored as parametric angles 57.99 and -146.31 | ellipse: record type 20, two angles | DXF, DWG, PLT | pictures/ellipse-part.png | yes |

## Text (the program's own letters, height 3.5, colour 3, at 20,40)

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| text-base.PRT | "Text ABC 123" | - | DXF | pictures/text-base.png | yes |
| text-polish.PRT | "Zażółć gęślą jaźń - ĄĆĘŁŃóŚŹŻ" (code page 852) | - | DXF, DWG, PLT | pictures/text-polish.png | yes |
| text-signs.PRT | `12° +0,5 × 3 ÷ 2 § u {} [] \ \| ~ @ # $ % ^ &`. We typed ± and µ, which code page 852 lacks: they became + and u | - | DXF | pictures/text-signs.png | yes |
| text-long.PRT | `w000 w001 ... w014 w01`: we typed 40 such words, and a line keeps **78 characters** | - | DXF | pictures/text-long.png | yes |
| text-block-own-font.PRT | A block at 20,80: "First line", an empty line, "Third line, after an empty one", "   indented by three" | - | DXF | pictures/text-block-own-font.png | yes |

## Hatching (pattern `Kadrat`, squares, unless said; colour 7)

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| hatch-base.PRT | Rectangle 20,20 to 80,70, scale 1, angle 0 | - | DXF | pictures/hatch-base.png | yes |
| hatch-scale3.PRT | Scale 3 | hatch-base: scale | DXF | pictures/hatch-scale3.png | yes |
| hatch-angle45.PRT | Angle 45 | hatch-base: angle | DXF | pictures/hatch-angle45.png | yes |
| hatch-two-holes.PRT | Rectangle 20,20 to 100,80 with holes: circles 40,50 radius 10 and 80,50 radius 8 | - | DXF | pictures/hatch-two-holes.png | yes |
| hatch-island.PRT | Rectangle 20,20 to 120,100, a hole 35,35 to 105,85, and in it a circle 70,60 radius 12 that is hatched again | - | DXF, DWG, PLT | pictures/hatch-island.png | yes |
| hatch-patterns-1.PRT | Twelve squares of 25, left to right and top to bottom: TYP1 to TYP12 | the others: pattern names | DXF | pictures/hatch-patterns-1.png | yes |
| hatch-patterns-2.PRT | Twelve squares of 25, left to right and top to bottom: TYP13 to TYP16, MEGATEC, MegaCad, Krata, L-kąt, Trójkąt, Schody, Krzyże, Gwiazdy | the others: pattern names | DXF | pictures/hatch-patterns-2.png | yes |
| hatch-patterns-3.PRT | Twelve squares of 25, left to right and top to bottom: Kadrat, Trawa, Bagno, 6-kąty, Pajeczy, Mur, Pudełko, Korek, Kamieni, Ziemia, Gięte, Kran | the others: pattern names | DXF | pictures/hatch-patterns-3.png | yes |
| hatch-patterns-4.PRT | Twelve squares of 25, left to right and top to bottom: Isolacj, Błoto, Trójkąt, Plastik, Plastik, Beton, Ciepło, Mosiądz, Glina, Sieć, linie, Punkty | the others: pattern names | DXF | pictures/hatch-patterns-4.png | yes |
| hatch-patterns-5.PRT | Twelve squares of 25, left to right and top to bottom: dash, ansi31 to ansi38, A-bieżn, A-łączn, A-gotyk | the others: pattern names | DXF | pictures/hatch-patterns-5.png | yes |
| hatch-patterns-6.PRT | Twelve squares of 25, left to right and top to bottom: A-merki, A-block, A-Krzyż, A-816, A-816B, A-88, A-STAN, A-STA2, A-BET2, A-PAKET, A-PAK2, A-DACH | the others: pattern names | DXF | pictures/hatch-patterns-6.png | yes |
| hatch-patterns-7.PRT | Twelve squares of 25, left to right and top to bottom: A-DAC2, A-piase, Krzyże2, Kwadr45, dachówk, ok1, ok2, ok3, ok4, 8-kąty, 4-krzyż, 7-kąty | the others: pattern names | DXF | pictures/hatch-patterns-7.png | yes |

## Symbols of our own

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| FLAG.MAC | A symbol: lines 50,50 - 50,70 - 60,65 - 50,60, handle 50,50, texts `NAZWA:Flag`, `TYP:20x10` | - | - | pictures/FLAG_mac.png | yes |
| PAIR.MAC | A symbol made by placing FLAG at 50,50 and 70,50: six lines, no trace of FLAG. Texts `NAZWA:Pair`, `TYP:2` | - | - | pictures/PAIR_mac.png | yes |
| symbol-placed.PRT | FLAG at 40,40 | - | DXF | pictures/symbol-placed.png | yes |
| symbol-turned-30-scale-2.PRT | Turned 30 degrees, scale 2 | symbol-placed | DXF | pictures/symbol-turned-30-scale-2.png | yes |
| symbol-mirrored.PRT | symbol-placed mirrored in x = 100: its record says scale -1, angle 180, at 160,40 | symbol-placed | DXF, DWG | pictures/symbol-mirrored.png | yes |
| symbol-nested.PRT | PAIR at 60,40: one symbol record and six lines | - | DXF, DWG | pictures/symbol-nested.png | yes |

## Many things

| File | What is in it | Differs from | Also | Picture | Opened again |
|---|---|---|---|---|---|
| many-objects.PRT | 200 lines zigzag from 20,20 to 220,20 between y 20 and 40, one unit apart in x, and 80 circles of radius 3 at x 30, 50 ... 210, y 55, 67 ... 139 | - | DXF | pictures/many-objects.png | yes |

## What the exports keep

- **DXF** symbols come out as loose lines, without a block. An ellipse, or part of one, is a circle or arc in a block that's inserted squashed. A hatching is a block of lines.
- We didn't read this set's `.DWG` files back.

## Not here

- Dimensions, text settings, fillet, chamfer, trimming, stretching, layers switched off: the first set has them.
- Bold, italic and TrueType text: the first set has them. TrueType letters turned into outlines: not tried.
- Curves: the first set has them. We found only one kind of curve box (`Epsilon`), though the hint speaks of five ways.
- Paper sizes other than A4: choosing one puts the program's own frame into the drawing.
- Older file versions: the program saves only `MegaCad11`.
- Frames for form tolerances (record type 12): we found no way to make one.
- No 3D in the program.
