# MiniCad+ 1.0 test drawings (Macintosh; Diehl Graphsoft, 1988)
Made in the program (the clean copy, disk 2: `vers` 1.0V1, 2 Nov 1988), each saved, the Mac restarted, opened again (`pictures/NAME.png`).
`NAME.mcd` = data fork (type CAD+, creator CADP); `NAME.bin` = MacBinary with both forks (the resource fork is 5310 bytes, `ppat` patterns only).
Units inches, scale 1:1. Coordinates: X right, Y up, origin mid-page. Sizes below are what was typed; positions are as stored.

| file | contents |
|---|---|
| box4 | rectangle X -2..2, Y -1..1; black pen weight 1, white fill (pattern 1) |
| box3 | as box4 but 3" wide (X -2..1) |
| boxthick | as box4 but heavy line (pen byte 70, unit not confirmed). Meant to be extruded; the extrude did not take |
| fill | as box4 but hatched fill (pattern 13) |
| thick | as fill but heavy line (pen 70) |
| oval | circle 1" across at the origin, fill pattern 13 |
| line | one line from (0,0) to (-2,0) |
| rrect | round rectangle X -2..2, Y -1..1, default proportional corners |
| qarc | quarter arc (upper right quadrant) in the box X -2..2, Y -1..1 |
| text | the text TEXT_A, default font settings |
| dim | rectangle as fill, plus one horizontal dimension reading 4" |
| plate | box4 + circle 1" at the origin + horizontal dimension 4" + text PLATE_4x2 |
| plate-export.pict | plate through File > Export > PICT (data fork of a PICT file, as written) |
| plate-export.txt | plate through File > Export > Text: a MiniPascal program (CR line ends) that rebuilds it |

## Second round (31 Dec 2026)
Saved, then copied onto a freshly built disk, the Mac restarted and each opened again (`pictures/NAME.png`).

| file | contents |
|---|---|
| poly | one closed polyline, clicked; as stored (snapped to the 1/16" grid): (-1.9375,0.9375) (0.0625,0.9375) (1.0625,-1.0625) (-1.9375,-1.0625) |
| free | one freehand stroke, a zigzag like the letter M |
| group | two 1" squares (lower left corners (-2,0) and (1,0)), grouped |
| layers | layer `Untitled`: 1" square at (-2,0); layer `PARTS`: 1" circle at (1,0); PARTS active when saved |
| layers-hidden | as layers, but layer Untitled set Invisible. On opening, the program showed Untitled anyway (it came up as the active layer); the file differs from layers in 2 bytes |
| symbol | symbol `BOLT` (a 1" x 1/2" rectangle), placed twice |
| sheet | worksheet 3 columns x 8 rows: A1 10, A2 20, A3 =A1+A2 (shows 30), A4 =SUM(A1..A2) (shows #FAC?) |
| extrude | 2" x 1" rectangle extruded, depth as the program made it (2"); `pictures/extrude-front.png` = front view |
| extrude-deep | the same, then Reshape: Depth 23"; `pictures/extrude-deep-front.png` |

## Third round (31 Dec 2026)
Saved, the Mac shut down and restarted, each opened again (`pictures/NAME.png`).

| file | contents |
|---|---|
| classes | the plate of the guide (4" x 2" box, 1" circle, horizontal dimension, text), units mm, scale 1:2, the box assigned to a new class PARTS, PARTS set Invisible (so the box does not show) |
| sweep | rectangle X 0..1, Y 0..2 swept (no dialog, full turn about its left edge); saved in Top view. `pictures/sweep-front.png` = Front view before saving (a circle of 1" radius) |

## Colours (31 Dec 2026)
Imported as text with File > Import > Text and saved by the program.

| file | contents |
|---|---|
| colours | fill colours red and green (front, back), pen colours blue and yellow: rectangles with fill patterns 2, 1 and 5 (the last with pen pattern 1), an oval with fill pattern 13, and a line |
| colours-export.txt | File > Export > Text of the same |

`pictures/millwheel-with-line.png` is millwheel with a line from (0,0) to (2'-6",1'-8") added to the file by oldcad, as the program shows it.

## The mill water wheel of the film (31 Dec 2026)
Made at scale 1/2" = 1', units feet and inches, saved, the program quit and started again, and opened (`pictures/millwheel.png`: it opens turned and rendered, as saved).

| file | contents |
|---|---|
| millwheel.mcd, .bin | ONE extrusion, 2' deep, of: ovals 7' and 6' across (fill None) and 1'4" across (white), all on the origin; one box 6" wide x 2'4" at Y 1'10" and 7 copies of it at 45° steps (Circular Array, Rotate on); one box 3" wide x 9" at Y 3'10 1/2" and 11 copies at 30°. View turned with 3D View > Rotate: Y + twice and X - once, 15° a press; then Render (Hidden Surface, Hidden Lines, no perspective) |
| millwheel-export.txt | File > Export > Text of the same (MiniPascal: `BeginXtrd(0',2'-0")` round the shapes; the turned boxes come out as `Poly`) |
| millwheel-export.pict | File > Export > PICT of the same view |

## Saved again from files of ours (31 Dec 2026)
`written/everything.bin` and `written/windpump.bin` are conversions that oldcad wrote from AllyCAD's `everything.drg` and X-CAD's
`windpump.xdr`. MiniCAD+ opened each, showed it as it should be, and saved it again under this name.
