# Fine test drawings made in FelixCAD 5 LT Second Edition (Gräbert GmbH, 2011)

The same kinds as the FelixCAD 3.1b set (`programs/felixcad-31b/new/testdata`), with the same names and coordinates where the LT edition allows. Drawn by us on 29 December 2026 in empty new drawings (layer 0 unless said), typed at the command line. All are native FLX (`00 09 FCAD 2000`). The program was closed and started again, each file was opened, and `screenshots/NAME.png` shows that (title bar included).

What the 15 earlier drawings in `..` lacked, and this set was made for: bulges and widths of polylines; part insertions with scale and rotation; vertical, aligned, radius and diameter dimensions; entity colour, line type and thickness; layer colour; centred and non-ASCII text; NGON, CHAIN, RING, attribute definition; one-thing pairs.

| Name | Exactly what is in it |
|---|---|
| line | LINE (1,1)-(5,3) |
| line-end54 | LINE (1,1)-(5,4). Pair with line |
| line-3d | LINE (1,1,0)-(5,3,2) |
| line-layer-walls | as line, on layer WALLS |
| line-layer-blue | as line-layer-walls, layer colour 5 (blue) |
| line-color-red | as line, entity colour 1 (CECOLOR) |
| line-thick | as line, THICKNESS 1.5 |
| linetype | LINE (1,1)-(8,3), line type DASHDOT; all seven types of SUPPORT\INCH.LIN loaded |
| circle-r2, circle-r3 | CIRCLE centre (5,4), radius 2 and 3 |
| arc | ARC through (3,3), (5,5), (7,3) |
| rectangle | RECTANGLE (2,2)-(7,5) |
| ngon6 | NGON 6 sides, side (4,3)-(6,3) |
| ellipse | ELLIPSE centre (5,4), points (8,4) and (5,6) |
| polyline, polyline-closed | POLYLINE (2,2) (6,2) (6,5), open; closed with _C |
| polyline-arc | POLYLINE (2,2) (5,2), then Arc to (5,5) |
| poly-wide | POLYLINE (2,2) (8,2) (8,5), width 0.3 |
| poly-taper | the same, start width 0.2, end width 0.6. Pair with poly-wide |
| chain | CHAIN (2,2) (6,2) (6,5) |
| point | POINT (3,3). Shows as one pixel |
| point-thick | as point, THICKNESS 1.5 |
| ring | RING inner diameter 1, outer 2, centre (5,4) |
| face2d | 2DFACE (2,2) (6,2) (2,5) (6,5) |
| poly3d | POLY3D (2,2,0) (6,2,1) (6,5,2) |
| text-h02, text-h05 | DTEXT "Test 123" at (2,3), height 0.2 and 0.5, style STANDARD |
| text-rot45 | as text-h05, angle 45 |
| text-center | "Test 123" height 0.5, justification Center at (5,3) |
| text-accent | text `é ü ° ø` (with spaces) at (2,3), height 0.5. The é is stored but the picture shows no glyph for it |
| hatch-a0, hatch-a45 | RECTANGLE (2,2)-(7,5), HATCH ANSI31 from FCAD.PAT, factor 1, associative, angle 0 and 45 |
| dim-hor | DIMHOR (2,3)-(7,3) through (4,5), text 5.00 |
| dim-ver | DIMVER (2,2)-(2,6) through (4,4), text 4.00 |
| dim-ali | DIMALI (2,2)-(6,5) through (3,5), text 5.00 |
| dim-rad, dim-dia | CIRCLE (5,4) r 2 with DIMRAD / DIMDIA picked at (7,4), default text and leader |
| part-insert | part MARK (circle (3,3) r 1 and line (2,3)-(4,3), base (3,3)), inserted once at (3,3) |
| part-insert-s2 | the same, X, Y, Z scale 2 |
| part-insert-xy | X scale 2, Y scale 3 |
| part-insert-r45 | rotation 45 |
| att-partdef | part TAG made from rectangle (1,1)-(3,2) and an attribute definition (PARTNO, "Part number?", 100, height 0.2, at (1.2,1.3)), base (1,1). **No insert**: the value dialog was cancelled, so model space is empty. The path stored inside says `att-insert` |
| viewport | LINE (1,1)-(5,3) and CIRCLE (6,4) r 1.5, then TLMODE; saved in layout mode. Holds only the default viewport the program makes (MVIEW is not a command here) |
| all-flx | line (1,1)-(4,3); circle (6,4) r 1.5; arc (8,1) (9,2) (10,1); hexagon side (2,6)-(3,6); ellipse (8,6), (10,6), (9,7); point (1,8); 2DFACE (7,7) (8,7) (8,8) (7,8), a bow tie; ring 0.5/1 at (12.5,1); "Test 123" height 0.2 at (1,0.3); DIMHOR (4,6)-(6,6) through (5,7) |

Not made, so no counterpart to 3.1b: 3DFACE and SPLINE (both show "This function is a feature of ARES"); DXF and DWG (SAVEAS to `.dxf`, R12, says saving AutoCAD formats needs PowerCAD Pro); FLX 2.1, WMF, BMP (no way tried). No pair for units. LISP files do not load in this edition, though single expressions such as `(setvar "CECOLOR" 1)` work.

The files hold the paths `C:\T\NAME` and `C:\FCAD5LT\...`; no names or accounts of ours.
