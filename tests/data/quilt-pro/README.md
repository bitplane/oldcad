# Quilt-Pro 1.0 test files

We drew these in Quilt-Pro (by Quilt-Pro Systems, 1994; the program calls itself version 1.1)
under Windows 3.1. None of them is a copy of a sample that came with the program. The fabrics
and colours in them are the program's own, except the check pattern in `MYCHECK.BMP`, which is
ours.

| Extension | What it is | Open it with |
|---|---|---|
| `.PRJ` | project: a drawing or a quilt layout | File > Open Project |
| `.BLK` | block | Block > Open |
| `.BOR` | pieced border | Border > Open |
| `.SAS` | pieced sash | Sash > Open |
| `.PAL` | palette of 16 colours | Options > Screen > Open Palette |
| `.BMP` | fabric | right-click a fabric swatch |
| `.INI` | the settings file, as File > Save Settings wrote it | (read at start) |

Those are all the files the program writes. It has no export. Its other output is printing
(see `printed/`) and Edit > Copy to Clipboard.

**Every file was opened again after the program had been restarted**, and `screen/` has a
picture of each, under the same name. `MYFAB.png` was taken with the check pattern in fabric
place 1; see `MYFAB.PRJ` below.

Positions are in inches from the top left corner of the drawing, x to the right and y down.
"Colour 5" means the fifth colour of the palette. New patches are white (colour 16) with a
solid black pen 1 wide, unless the table says otherwise.

The title fields of some files have bytes of an earlier, longer title of ours after the
ending zero. Readers should stop at the zero.

## One square, and pairs that differ from it in one thing

`BASE.PRJ` is a single white square from (0.5, 0.5) to (1.5, 1.5), titled "one square".
The others in this table are titled "one square" too.

| File | What is in it |
|---|---|
| `BASE.PRJ` | the square |
| `RED.PRJ` | the square filled with colour 5 (red, c00000) |
| `FABRIC.PRJ` | filled with the fabric in place 2 |
| `DASH.PRJ` | dashed outline |
| `DOT.PRJ` | dotted outline |
| `WIDE.PRJ` | outline 3 wide |
| `NOPEN.PRJ` | no outline |
| `NOBRUSH.PRJ` | no fill, so the grid shows through |
| `PENCOL.PRJ` | red outline (c00000) |
| `SELECTED.PRJ` | saved while the square was selected |
| `REDPAL.PRJ` | filled with colour 5 after that palette entry was changed to red 192, green 0, blue 128. The project stores this colour, and shows it with the ordinary palette loaded |
| `MYFAB.PRJ` | filled with fabric place 1 while our `MYCHECK.BMP` was in it. The file holds only the place number, so it shows whatever fabric is in place 1 when you open it |

## Shapes and changes

| File | Title | What is in it |
|---|---|---|
| `ALLSHAPE.PRJ` | one of each patch | rectangle, square, circle, oval 2 x 1, right triangle, equilateral triangle, hexagon, quarter pie, long diamond, short diamond, line, half-circle arc, five-cornered polygon, Bezier curve |
| `BEZIER.PRJ` | one curve | a Bezier curve with control points (0.5, 2.5), (1, 1.5), (2, 1.5), (2.5, 2.5) |
| `BEZEDIT.PRJ` | one curve | the same, with the second control point moved to (1, 3.5) |
| `RTRI.PRJ` | one triangle | right triangle (1.5, 1.5), (2.5, 1.5), (1.5, 0.5) |
| `FLIPH.PRJ` | one triangle | the same after Flip Horiz: (2.5, 1.5), (1.5, 1.5), (2.5, 0.5) |
| `FLIPV.PRJ` | one triangle | the same as RTRI after Flip Vert: (1.5, 0.5), (2.5, 0.5), (1.5, 1.5) |
| `ROT45.PRJ` | one square | a square turned 45 degrees: (1, 0.292), (0.292, 0.999), (0.999, 1.706), (1.706, 0.998) |
| `SIZED.PRJ` | one square | a rectangle made 1.5 x 1.5 with the Size tool: corners (1, 1) and (2.5, 2.5) |
| `POINT.PRJ` | one square | a square with one corner dragged to (2.5, 2.5) by the Point tool. The file still calls it a square |
| `LINES.PRJ` | three lines | three lines that make a triangle (0.5, 0.5), (1.5, 0.5), (1.5, 1.5) |
| `JOINED.PRJ` | three lines | the same after Edit > Join Lines: one polygon with 6 points |
| `TWO.PRJ` | two squares | squares from (0.5, 0.5) to (1.5, 1.5) and from (2, 0.5) to (3, 1.5) |
| `GROUPED.PRJ` | two squares | the same two, grouped |
| `OVERLAP.PRJ` | two squares | a red square from (0.5, 0.5) to (1.5, 1.5), with a blue one from (1, 1) to (2, 2) in front |
| `FRONT.PRJ` | two squares | the same after Edit > Priority > Front on the red one |

## Block, border, sash, palette, fabric

| File | What is in it |
|---|---|
| `TESTBLK.BLK` | "Test block", 2 x 2: red square (1, 1) to (2, 2), blue square (2, 2) to (3, 3), green right triangle (2, 2), (3, 2), (2, 1), white right triangle (2, 2), (1, 2), (2, 3) |
| `TESTBOR.BOR` | "Test border", design length 4, width 1. Bottom strip: red square x 0.5 to 1.5 and blue square x 2.5 to 3.5, both y 4.5 to 5.5. Side strip: green square y 0.5 to 1.5 and red square y 2.5 to 3.5, both x 4.5 to 5.5. Corner: olive right triangle (4.5, 5.5), (5.5, 5.5), (4.5, 4.5) |
| `TESTSAS.SAS` | "Test sash": magenta rectangle (1.5, 4.5) to (3.5, 5.5), cyan rectangle (4.5, 1.5) to (5.5, 3.5), yellow corner square (4.5, 4.5) to (5.5, 5.5) |
| `TESTPAL.PAL` | the program's own palette with one byte changed: the blue of colour 5, from 0 to 128 |
| `MYCHECK.BMP` | our 32 x 32 one-bit pattern of checks and diagonals, recoloured blue and yellow with the program's Color Edit, which rewrote the file |
| `QUILTPRO.INI` | the settings saved during the work. The only paths in it are under `C:\QUILTPRO` |

## Quilt layouts

All use `TESTBLK.BLK`, except `QUILTFAB.PRJ`. A layout project holds its own copy of every
patch, so it opens without the block, border or sash files.

| File | Title | What is in it |
|---|---|---|
| `LAYOUT.PRJ` | plain layout | 2 x 2 blocks of 4 inches, no border or sash: 8 x 8 inches |
| `LAYOUT33.PRJ` | three by three layout | 3 x 3 blocks of 4 inches, border 2, sash 1, both left empty (white frames): 18 x 18 inches |
| `ONPOINT.PRJ` | on point layout | as `LAYOUT.PRJ` with On Point: 11 1/4 inches. The block doesn't fill its square's corners, so the program draws it stretched (see the guide). 16 setting triangles |
| `QUILT.PRJ` | Test quilt | 2 x 2 blocks of 4 inches, border 1 with `TESTBOR`, sash 1 with `TESTSAS`: 11 x 11 inches, 49 objects |
| `QUILTFAB.PRJ` | Fabric test quilt | one square filled with `MYCHECK.BMP`, laid out 2 x 2 with no border or sash. The file names the fabric files, so the fabric comes back when it is opened, if the files are there |

## `printed/`

Printed to a file through the Windows PostScript driver (Apple LaserWriter II NT, Letter
paper). The `.png` next to each is the PostScript drawn at 100 dots an inch.

| File | What it is |
|---|---|
| `ALLSHAPE.PS` | `ALLSHAPE.PRJ`, File > Print, Fit to Page |
| `QUILT.PS` | `QUILT.PRJ`, Fit to Page |
| `QUILT-yardage.PS` | Layout > Calc Yardage for `QUILT.PRJ`, then Print |
| `TESTBLK-templates.PS` | Block > Template for `TESTBLK.BLK`, seam allowance 0.25 |
| `TESTBOR-templates.PS` | Border > Template for `TESTBOR.BOR` |
