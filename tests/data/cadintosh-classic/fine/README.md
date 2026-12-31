# CADintosh 6.1.1 Classic: one thing per file

CADintosh by Lemke Software GmbH, the unregistered English PowerPC release of 5 August 2009, on Mac OS 9 in SheepShaver.
Made on 31 December 2026 with typed coordinates (clicks only where the program asks to pick an element, and for
chain, multiple parallel and reference dimension points, on a 10 mm grid). Every file was opened again after
CADintosh and the Mac had been shut down and started again; the picture shows that (text-h10.dxf was exported
and reopened after that restart). The text box was drawn by dragging its frame.

Lengths are millimetres. Files are the data forks; `appledouble/._NAME` holds type, creator and resource fork
(FZEI/Fcad for drawings, TEXT/Fcad or PICT/Fcad for exports). The starred (*) text files were made after the
Text dialog had been opened and confirmed: they carry font word 2002 (Charcoal), height 3.50012 where not 10,
and 1.00076 in the double after the height. Compare them with each other, not with text.cad.

The files are read by `../../notes/read_cadintosh.py`; see `../../notes/format.md`.

| File | What is in it | Differs from / in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| blank.cad | Empty drawing. |  | picture | yes |
| line.cad | One line (0,0)-(80,0): layer 1, pen 1 (0.25 mm), solid, black, no group, scale 1:1. | base of the line pairs | picture | yes |
| line-negative.cad | Line (-80,-40)-(-10,-20). | line: coordinates | picture | yes |
| line-fraction.cad | Line (0.001,0.3333)-(45.6789012,12.5). | line: coordinates | picture | yes |
| line-huge.cad | Line (-100000,-50000)-(100000,50000). | line: coordinates | picture | yes |
| line-pen2.cad | The base line with pen 2 (0.35 mm). | line: pen, width | picture | yes |
| line-dashed.cad | The base line, style 2 (dashed). | line: style | picture | yes |
| line-layer5.cad | The base line on layer 5. | line: layer | picture | yes |
| line-group3.cad | The base line in group 3. | line: group | picture | yes |
| line-end-arrow.cad | The base line with end symbol "Arrow to End" (drawn at the first point). | line: end symbol | picture | yes |
| line-end-circle.cad | The base line with end symbol "Circle". | line: end symbol | picture | yes |
| line-individual.cad | The base line drawn with Options > Pens in Individual mode. | line: drawing mode only | picture | yes |
| line-red.cad | Individual mode, the line red (65535,0,0). | line-individual: colour | picture | yes |
| line-blue.cad | Individual mode, the line blue (0,0,65535). | line-individual: colour | picture | yes |
| line-width-1.cad | Individual mode, width typed as 1 mm (the file then stores pen 5, 1.00 mm). | line-individual: width | picture | yes |
| scale-1-10.cad | Scale 1:10; typed (0,0)-(800,0). Stored as (0,0)-(80,0), paper millimetres, with scale 0.1 in the record. | line: scale | picture | yes |
| line-moved.cad | Line (0,0)-(40,0), then Move by dx,dy = 10,20. | the line is rewritten; no trace of the old place in the entity list | picture | yes |
| line-copied.cad | Line (0,0)-(40,0), copied 3 times with dy 15. | line-moved: copies | picture | yes |
| line-deleted.cad | Lines (0,0)-(40,0) and (0,20)-(40,20); the second deleted. Only one record remains. | delete | picture | yes |
| lines-two.cad | Lines (0,0)-(80,0) and (0,20)-(60,50). | line: a second record | picture | yes |
| lines-201.cad | 201 lines x -100 to 100, y -80 to 80 in steps of 0.8 (one line and 200 copies). Stored newest first. | many objects | picture | yes |
| line-rect-4.cad | Rectangle 80x40 as four Point-to-Point lines. |  | picture | yes |
| circle.cad | Circle, centre (0,0), r 20. | base of the circle pairs | picture | yes |
| circle-offset.cad | Circle, centre (35,30), r 12.5. | circle: centre, radius | picture | yes |
| arc-20-130.cad | Arc centre (0,0) r 30, 20 to 130 degrees. | base of the arcs | picture | yes |
| arc-300-60.cad | Arc 300 to 60 degrees (across 0). | arcs: angles swapped | picture | yes |
| arc-60-300.cad | Arc 60 to 300 degrees. | arc-300-60: the other part | picture | yes |
| polyline-open.cad | Polyline (0,0) (40,30) (80,0). | base of the X-lines | picture | yes |
| polyline-closed.cad | The same, closed with `1`+Return: the first point is stored again at the end. | polyline-open: closed | picture | yes |
| markers.cad | Marker tool at the same three points. | polyline-open: type word | picture | yes |
| bezier.cad | Bezier (0,0) (20,40) (60,40) (80,0). |  | picture | yes |
| spline.cad | Spline through (0,0) (20,40) (60,-20) (80,30). |  | picture | yes |
| ellipse.cad | Ellipse centre (0,0), radii 30 and 15, 0 to 360. Stored as the four corners of its rectangle. |  | picture | yes |
| ellipse-arc.cad | The same ellipse, 30 to 200 degrees. | ellipse: angles | picture | yes |
| roundrect.cad | Rounded rectangle from (0,0), width 60, height 40, corner radius 8. |  | picture | yes |
| hexagon.cad | N-agon, centre (0,0), r 25, 6 corners, start 0. A closed polyline. |  | picture | yes |
| slice-line.cad | Slice line (0,0)-(60,0), text `AA`, viewing direction picked by a click above. Stored as 2 lines, 2 texts, 2 X-lines (arrows). |  | picture | yes |
| text.cad | Horizontal text `HELLO` at (0,0), 3.5 mm, font word 0, catch point bottom left. | base of the texts | picture | yes |
| text-45.cad | Text at an angle: `HELLO` at 45 degrees. | text: angle | picture | yes |
| text-long.cad | 91 characters at (-100,0). | text: length | picture | yes |
| text-accents.cad | Meant to be `café naïve`; the é and the space were lost in typing. Stored `cafna\x95ve` (MacRoman), shown as `cafnaïve`. | text: non-ASCII | picture | yes |
| text-h10.cad | `HELLO`, height 10 mm (typed 0.3937007874 inch; stored 9.99999999996). * | text-frame: height | picture | yes |
| text-slant15.cad | Inclination 15 degrees. * | text-frame: inclination, frame | picture | yes |
| text-center.cad | Catch point centre (word 4). * | text-frame: catch point, frame | picture | yes |
| text-frame.cad | Rectangle frame (byte 0x40). * | base of the starred texts, plus frame | picture | yes |
| text-courier.cad | Font Courier (font word 22). | text: font | picture | yes |
| text-box.cad | Text box, two lines `first line` / `second line`, 3.5 mm. Has a TextEdit style block. | text: box layout | picture | yes |
| note.cad | Note: arrow point (0,0), text point (30,30), `NOTE1`. One text record. |  | picture | yes |
| item-number.cad | Item number 7: arrow (0,0), circle at (30,30). One text record (frame byte 0x80). | note: kind | picture | yes |
| dim-horizontal.cad | Horizontal dimension (0,0)-(60,0), line at y -10. | base of the dimensions | picture | yes |
| dim-vertical.cad | Vertical dimension (0,0)-(0,40), line at x -10. | dim-horizontal: direction | picture | yes |
| dim-parallel.cad | Parallel dimension (0,0)-(40,30), third point (14,23). | dim-horizontal: direction | picture | yes |
| dim-chain.cad | Chain dimension, points x = 0, 30, 70 (grid on while clicking), at y -20. Two records. |  | picture | yes |
| dim-multiple-parallel.cad | Line y = -60 and Multiple Parallel dimensions from it to (0,0), (30,0), (70,0), first at (15,-20). |  | picture | yes |
| dim-reference.cad | The same line and points with Reference (coordinate) dimensioning. | dim-multiple-parallel: kind | picture | yes |
| dim-diameter.cad | Circle r 20 and its diameter dimension `Ø40.0`, placed (35,30). |  | picture | yes |
| dim-radius.cad | Circle r 20 and its circular dimension `R20.0`, placed (-35,30). | dim-diameter: kind | picture | yes |
| dim-angle.cad | Lines (0,0)-(60,0) and (0,0)-(40,40) and the angle dimension `45.0°`. |  | picture | yes |
| hatch-45.cad | Circle r 20 hatched: distance 5, angle 45. | base of the fills | picture | yes |
| hatch-30-d2.cad | Distance 2, angle 30. | hatch-45: angle, distance | picture | yes |
| hatch-hole.cad | Circles r 30 and r 12, hatched with the inner one as island. | hatch-45: two contours | picture | yes |
| hatch-gray50.cad | Grayscale 50 % on circle r 20 (stored value 11). | hatch-45: fill type | picture | yes |
| hatch-gray20.cad | Grayscale 20 % (stored value 5). | hatch-gray50: grey | picture | yes |
| hatch-material.cad | Material `Cast iron` (the default offered). | hatch-45: fill type | picture | yes |
| hatch-pattern.cad | Pattern `Brick` (the default offered). | hatch-45: fill type | picture | yes |
| sym-once.cad | One symbol `sym1` = lines (0,0)-(20,0) and (0,0)-(0,10) and a circle r5 at (20,10), grab point (0,0), placed where it was drawn. | base of the symbols | picture | yes |
| sym-twice.cad | Placed again at (40,-30). | sym-once: second instance | picture | yes |
| sym-rot90.cad | Second instance turned 90 degrees. | sym-twice: angle | picture | yes |
| sym-scaled.cad | Second instance scaled x 2, y 0.5. | sym-twice: scale | picture | yes |
| sym-mirrored.cad | Second instance x scale -1 (mirrored). | sym-twice: scale | picture | yes |
| everything.cad | Lines solid, dashed and on layer 5; circle, arc, ellipse, closed polyline, spline, rounded rectangle (from (40,20), 80x40, r 5), hexagon, text `EVERYTHING`, dimension 60.0, hatched circle, symbol `part` twice (the second at (80,0), 30 degrees). |  | picture | yes |
| everything-areas.cad | everything.cad after defining PICT and HPGL areas. | everything: export areas in the header | picture | yes |
| everything-stationery | everything saved as Stationary Pad; opens as an untitled drawing. | everything: Finder flag | picture | yes |
| everything.dxf | DXF of everything. Reopened: no hatch lines, the spline comes in as straight segments. | | picture | yes |
| everything.igs | IGES of everything. Reopening first warns "The document couldn't be interpreted complete"; the spline comes in as straight segments. | | picture | yes |
| everything.hpgl | HPGL of the chosen area. Reopened without the hatch lines. | | picture | yes |
| everything.pict | PICT of the chosen area. Reopened as an imported picture, small, lower left. | | picture | yes |
| dim-horizontal.dxf | DXF of dim-horizontal: a DIMENSION with its block. | | picture | yes |
| ellipse-arc.dxf | DXF of ellipse-arc: a POLYLINE of 341 vertices. | | picture | yes |
| spline.dxf | DXF of spline: a POLYLINE of the 4 points only; the curve is lost. | | picture | yes |
| hatch-45.dxf | DXF of hatch-45: the circle and an INSERT; the reopened drawing shows no hatch. | | picture | yes |
| sym-scaled.dxf | DXF of sym-scaled: a BLOCK and two INSERTs. | | picture | yes |
| text-h10.dxf | DXF of text-h10. | | picture | yes |
| text-long.dxf | DXF of text-long. | | picture | yes |

## What is not here

- Layer definition, layer filter and Open 2nd are disabled in the unregistered program, so no renamed, hidden or locked layer.
- Not made: tangent, parallel, perpendicular and angle line constructions and the other circle and arc constructions (they store plain lines and arcs); trim, fillet, chamfer, split, join; rotate, mirror and stretch of single objects; groups made through the Group menu (the group number is in line-group3); bitmaps (TIFF import) and imported PICT objects; variables, named print areas and views, symbol libraries (all in `../`); notes and item numbers in other frames; tolerances and other dimension settings; other units and paper sizes; drawing data fields.
