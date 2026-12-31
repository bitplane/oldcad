# Claris CAD 2.0v3: finer test drawings

Claris CAD 2.0v3 (July 1991), by Claris Corporation and Craig S. Young of Computer Aided Systems for
Engineering, on System 7.5.3 (Quadra 650) in Basilisk II. Drawn with the mouse on the program's 1/8 inch
grid snap, so positions are exact. All files are MacBinary II (`.bin`), with both forks, type and creator.

Positions below are in inches from the sheet's top left corner, **x to the right, y downwards** (the
program's own readout shows y upwards). Ruler 1 is 1 inch = 1 inch unless a row says otherwise.
Line, pen 0.1 mm, black, Geneva 12 are the defaults.

Every file was opened again in the program after a restart, and each picture, for those that have one, is that window
(the Stationery opens as Untitled; PICT and MacDraw II open after a conversion notice).
The `.cad.bin` files are `CAD2`, `.cst.bin` is Stationery (`CST2`), `.pict.bin` PICT, `.md2.bin` MacDraw II (`DRWG`).

The reader `../../notes/read_claris_cad.py` reads all 83 native and Stationery files; 101 checks of its
output against the typed numbers pass. It does not read the PICT and MacDraw II exports.
Format findings from these pairs: `../../notes/format.md`.

| File | What is in it | Pair of: what differs | Picture | Opened |
|---|---|---|---|---|
| `ln-base.cad.bin` | Line (1,1) to (4,1), pen 0.1 mm. The base of the line pairs. |  | png | yes |
| `ln-moved.cad.bin` | Line (1,2) to (4,2). | ln-base: position | png | yes |
| `ln-vert.cad.bin` | Line (1,1) to (1,4). | ln-base: direction (90°) | png | yes |
| `ln-45.cad.bin` | Line (1,4) to (4,1). | ln-base: direction (-45°) | png | yes |
| `ln-rev.cad.bin` | Line drawn from (4,1) to (1,1). | ln-base: drawn the other way (180°) | png | yes |
| `ln-two.cad.bin` | Lines (1,1)-(4,1) and (1,2)-(4,2). | ln-base: a second line | png | yes |
| `ln-two-grp.cad.bin` | The two lines of ln-two, grouped. | ln-two: grouped | png | yes |
| `ln-deleted.cad.bin` | ln-two with the second line deleted. The record stays in the file. | ln-two: one deleted | png | yes |
| `ln-locked.cad.bin` | ln-base, locked. | ln-base: locked | png | yes |
| `ln-dash.cad.bin` | ln-base with Dashed Line. | ln-base: dashes | png | yes |
| `ln-arrst.cad.bin` | ln-base with Arrow At Start. | ln-base: arrow | png | yes |
| `ln-arrend.cad.bin` | ln-base with Arrow At End. | ln-arrst: which end | png | yes |
| `ln-penpat.cad.bin` | ln-base with a grey pen pattern. | ln-base: pen pattern | png | yes |
| `ln-w035.cad.bin` | ln-base, pen 0.35 mm. | ln-base: width | png | yes |
| `ln-w070.cad.bin` | ln-base, pen 0.7 mm. | ln-base: width | png | yes |
| `ln-w064in.cad.bin` | ln-base, pen 0.064 inch. | ln-base: width | png | yes |
| `col-ln0.cad.bin` | Line (1,1) to (4,1) in a drawing where a colour was added to the pattern list; line black. |  | png | yes |
| `col-ln1.cad.bin` | The same, pen colour blue. | col-ln0: pen colour | png | yes |
| `ln-scaled50.cad.bin` | ln-base scaled 50 % about its centre: (1.75,1) to (3.25,1). The old line is still in the file, in the Undo area. | ln-base: Scale | png | yes |
| `ln-origin.cad.bin` | ln-base, with the ruler zero moved to about (4,4) before drawing. | ln-base: ruler origin | png | yes |
| `ln-ruler-4ft.cad.bin` | ln-base, then ruler changed to 1 inch = 4 feet with the line selected and 'replace rulers' = Yes. Reads 12 ft. | ln-base: ruler of the object | png | yes |
| `ln-ruler-mm.cad.bin` | ln-base, then ruler changed to millimetres (1:1) with nothing selected. The line keeps its ruler. | ln-base: ruler of the drawing | png | yes |
| `layer-two.cad.bin` | (1,1)-(4,1) on Layer#1, (1,2)-(4,2) on Layer#2. | ln-two: second layer | png | yes |
| `layer-renamed.cad.bin` | The same, Layer#2 named DETAIL. | layer-two: name | png | yes |
| `layer-hidden.cad.bin` | The same, Layer#2 hidden. | layer-two: hidden | png | yes |
| `layer-locked.cad.bin` | The same, Layer#2 locked. | layer-two: locked | png | yes |
| `rect.cad.bin` | Rectangle (1,1) to (4,3). |  | png | yes |
| `square.cad.bin` | Square (1,1) to (3,3). | rect | png | yes |
| `rrect.cad.bin` | Rounded rectangle (1,1) to (4,3), default radius. | rect: corners | png | yes |
| `rndend.cad.bin` | Round-ended rectangle (1,1) to (4,3). | rrect: ends | png | yes |
| `rect-w070.cad.bin` | rect with pen 0.7 mm. | rect: width | png | yes |
| `rect-hatch.cad.bin` | rect with the default hatch (rectangle plus a group of lines). | rect: hatch | png | yes |
| `col-none.cad.bin` | Rectangle (1,1) to (4,3), no fill, colour in the pattern list. |  | png | yes |
| `col-fillred.cad.bin` | The same, filled red. | col-none: fill colour | png | yes |
| `col-redblue.cad.bin` | Filled red, pen blue. | col-fillred: pen colour | png | yes |
| `rect-fill1.cad.bin` | rect filled with a dark grey pattern. | rect: fill | png | yes |
| `rect-fill2.cad.bin` | rect filled black. | rect-fill1: pattern | png | yes |
| `rect-rotated.cad.bin` | rect turned about 19° anticlockwise by dragging with Rotate (about its bottom left corner). | rect: angle | png | yes |
| `rect-dup.cad.bin` | rect and its copy made with Duplicate (offset 1/8 inch). | rect: copy | png | yes |
| `order-two.cad.bin` | Rectangles (1,1)-(4,3) and (2,2)-(5,4). |  | png | yes |
| `order-toback.cad.bin` | The same, the second moved To Back. | order-two: order of records | png | yes |
| `circ-r1.cad.bin` | Circle, centre (3,3), radius 1. |  | png | yes |
| `circ-r2.cad.bin` | Circle, centre (3,3), radius 2. | circ-r1: radius | png | yes |
| `cmark.cad.bin` | circ-r1 with a centre mark. | circ-r1: centre mark | png | yes |
| `ellipse.cad.bin` | Ellipse in the box (1,1)-(4,3). |  | png | yes |
| `arc-90.cad.bin` | Arc, centre (3,3), radius 1, from 12 o'clock 90° clockwise. |  | png | yes |
| `arc-180.cad.bin` | Arc, centre (3,3), radius 1, from 9 o'clock 180° clockwise. | arc-90: sweep | png | yes |
| `ellarc.cad.bin` | Quarter ellipse, radii 3 across and 2 down, centre (1,3). |  | png | yes |
| `point.cad.bin` | Point at (2,2). |  | png | yes |
| `freehand.cad.bin` | Freehand stroke from (1,1) to (3,2) (drawn straight). |  | png | yes |
| `poly-3.cad.bin` | Open polygon (1,1) (3,1) (3,3). |  | png | yes |
| `poly-4.cad.bin` | Open polygon (1,1) (3,1) (3,3) (1,3). | poly-3: one more point | png | yes |
| `poly-cl.cad.bin` | Closed polygon (1,1) (3,1) (3,3). | poly-3: closed | png | yes |
| `poly-fliph.cad.bin` | poly-3 flipped horizontally. | poly-3: Flip Horizontal | png | yes |
| `poly-flipv.cad.bin` | poly-3 flipped vertically. | poly-3: Flip Vertical | png | yes |
| `regpoly.cad.bin` | Regular hexagon, centre (3,3), drag to (4,3). |  | png | yes |
| `spline.cad.bin` | Spline through control points (1,3) (2,1) (3,3) (4,1). |  | png | yes |
| `dblline.cad.bin` | Double line along (1,1)-(4,1), 1/8 inch wide. |  | png | yes |
| `wall-1.cad.bin` | Wall along (1,1)-(4,1), 0.125 inch wide, no end caps. | dblline: wall tool | png | yes |
| `fillet-r025.cad.bin` | Lines (1,1)-(4,1) and (1,1)-(1,4), then a 1/4 inch fillet. The two old lines stay as deleted records. | chamfer-025 | png | yes |
| `chamfer-025.cad.bin` | The same corner with a 1/4 inch chamfer. | fillet-r025 | png | yes |
| `text-abc.cad.bin` | Caption ABC at (1,2), Geneva 12. |  | png | yes |
| `text-abd.cad.bin` | Caption ABD. | text-abc: one letter | png | yes |
| `text-2line.cad.bin` | ABC and DEF on two lines. | text-abc: two lines | png | yes |
| `text-long.cad.bin` | One long caption that wraps at the page edge. |  | png | yes |
| `text-para.cad.bin` | Paragraph text in a box from (1,2), 2 inches wide. |  | png | yes |
| `txt-24pt.cad.bin` | ABC selected and set to 24 point. | text-abc: size | png | yes |
| `txt-bold.cad.bin` | ABC set to bold. | text-abc: bold | png | yes |
| `txt-ital.cad.bin` | ABC set to italic. | text-abc: italic | png | yes |
| `txt-times.cad.bin` | ABC set to Times. | text-abc: font | png | yes |
| `label.cad.bin` | Label NOTE with its leader from (2,3) to (3,2). |  | png | yes |
| `dim-lin.cad.bin` | Line (1,1)-(4,1) with a linear dimension at y=2. | ln-base: dimension | png | yes |
| `dim-vert.cad.bin` | Line (1,1)-(1,4) with a linear dimension at x=2. | dim-lin: vertical | png | yes |
| `dim-chain.cad.bin` | Chain dimension, one link from x=1 to 2 at y=2. |  | png | yes |
| `dim-chain2.cad.bin` | Chain dimension x = 1, 2, 4, 5. | dim-chain: more links | png | yes |
| `dim-datum.cad.bin` | Datum dimension, one step from x=1 to 2. | dim-chain | png | yes |
| `dim-datum2.cad.bin` | Datum dimension from x=1 to 2, 4 and 4. | dim-datum: more steps | png | yes |
| `dim-angular.cad.bin` | Lines at 0° and 45° with an angular dimension. |  | png | yes |
| `dim-diam.cad.bin` | circ-r1 with a diameter dimension. | circ-r1 | png | yes |
| `dim-radius.cad.bin` | circ-r1 with a radius dimension. | dim-diam | png | yes |
| `many-200.cad.bin` | 200 circles of radius 1/8, 20 across by 10 down, centres from (0.5,0.5) every 0.375 (Linear Duplicate). |  | png | yes |
| `mix.cad.bin` | Line, rectangle, circle, arc, closed triangle, text MIX 1, hatched rectangle, line with dimension. |  | png | yes |
| `mix-turned.cad.bin` | mix with everything selected and turned 14° clockwise by dragging with Rotate. | mix: angle |  | yes |
| `text-para-turned.cad.bin` | text-para turned 16° clockwise the same way. | text-para: angle |  | yes |
| `ellipse-turned.cad.bin` | ellipse turned 10.5° clockwise. | ellipse: angle |  | yes |
| `ellarc-turned.cad.bin` | ellarc turned 10.5° clockwise. | ellarc: angle |  | yes |
| `spline-6.cad.bin` | Spline through (1,4) (2,1) (3,3) (4,1) (5.5,2) (6.5,4). | spline: more points |  | yes |
| `mix-stationery.cst.bin` | mix saved as Stationery. | mix: file type | png | yes |
| `mix-pict.pict.bin` | mix exported as PICT. | mix: format | png | yes |
| `mix-macdraw.md2.bin` | mix exported as MacDraw II 1.1. | mix: format | png | yes |

## Not here, and why

- **Ordinate dimension**: the tool gave only a `.000` datum or nothing with the mouse sequences tried.
- **Accented text**: the Option key could not be sent through this emulator setup.
- **Justification, lowercase/UPPERCASE styles, outline, shadow, underline**: not drawn.
- **Mirror tool, Align, Join, Reshape, Trim, Clean Up, Polar Duplicate, Smooth**: not drawn.
- **Negative coordinates, very large numbers, other sheet sizes and dimension standards**: not drawn
  (`ln-origin` moves the ruler zero; the stored positions are sheet positions).
- **Library, Object Data, blank drawing**: in `../` already.
- **Fonts other than Geneva and Times, GD&T symbols**: not drawn.
- **DXF and IGES**: the program writes neither; they need the separate Claris Graphics Translator, which we do not have.
- **Claris CAD 1.0 files**: no 1.0 program.
