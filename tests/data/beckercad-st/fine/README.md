# BeckerCAD ST: one of each

Made in BeckerCAD ST, Abacus US-1.29 (program by Jürgen Meyer, published by Data Becker and Abacus), in Hatari 2.6.1 as an ST with 4 MB, monochrome 640 x 400, EmuTOS 1.4 US. Every file carries the header `BCAD V1.2` and was saved to a floppy in drive B:. Sheet A4 landscape, millimetres, 1:1, STANDARD font, unless the table says otherwise.

Most drawings were made by running a short macro in the program's own interpreter (Work > Interpreter) on a new sheet, so the numbers are typed ones. The macros are in `../../notes/tools/fine_spec.py`. The rest (dimensions, hatch, layers, range commands, symbols, font, text settings) used the menus; positions given by mouse are only as near as a screen pixel (about 0.7 mm), and the stored values are quoted where that matters.

The base for the line pairs is `2 setpen 1 setdash  80 60 moveto 130 60 lineto`: a solid 0.35 mm line on layer 1. Coordinates are millimetres from the upper left corner of the sheet, Y downwards.

Pictures were taken after a fresh start of the emulator, with the file opened again from B:. "yes" under Opened means that the drawing area then matched, pixel for pixel, the screen at the time of saving; "yes*" that it opened but the picture differs (see the notes below).

| File | Contents | Pair with, and what differs | Picture | Opened |
| --- | --- | --- | --- | --- |
| empty.CAD | Nothing. A new A4 sheet saved at once. |  | png | yes |
| line.CAD | Base: line (80,60)-(130,60) mm, pen 0.35, solid, layer 1. |  | png | yes |
| line-diagonal.CAD | Line (80,60)-(130,90). | line: end Y | png | yes |
| line-two.CAD | Lines (80,60)-(130,60) and (80,80)-(130,80). | line: second line | png | yes |
| line-pen-hairline.CAD | The base line with `0 setpen` (hairline). | line: width | png | yes |
| line-pen-025.CAD | The base line with `1 setpen` (0.25 mm). | line: width | png | yes |
| line-pen-050.CAD | The base line with `3 setpen` (0.50 mm). | line: width | png | yes |
| line-pen-070.CAD | The base line with `4 setpen` (0.70 mm). | line: width | png | yes |
| line-dash-0.CAD | The base line with `0 setdash`. | line: pattern | png | yes |
| line-dash-2.CAD | The base line with `2 setdash`. | line: pattern | png | yes |
| line-dash-3.CAD | The base line with `3 setdash`. | line: pattern | png | yes |
| line-dash-4.CAD | The base line with `4 setdash`. | line: pattern | png | yes |
| line-dash-5.CAD | The base line with `5 setdash`. | line: pattern | png | yes |
| line-dash-6.CAD | The base line with `6 setdash`. | line: pattern | png | yes |
| line-dash-7.CAD | The base line with `7 setdash`. | line: pattern | png | yes |
| line-dash-8.CAD | The base line with `8 setdash`. | line: pattern | png | yes |
| polyline-open.CAD | Open chain (40,40) (100,40) (100,80) (60,100). |  | png | yes |
| polyline-closed.CAD | The same chain closed with `closepath`. | polyline-open: closing leg | png | yes |
| rectangle.CAD | `box` from (40,40) to opposite corner (100,80). |  | png | yes |
| rectangle-relative.CAD | `rbox` from (40,40), 100 x 80 mm. | rectangle: size given relative | png | yes |
| circle.CAD | Circle, centre (80,60), radius 30. |  | png | yes |
| arc-ccw.CAD | `80 60 30 0 90 arc` (counterclockwise on screen). |  | png | yes |
| arc-cw.CAD | `80 60 30 0 90 arcn`: the same numbers, clockwise. | arc-ccw: direction | png | yes |
| arc-across-0.CAD | `80 60 30 315 45 arc`. Asked to cross 0 degrees; BeckerCAD stores 315 and 45 and draws the 270 degree arc between them, open to the right. |  | png | yes |
| arc-past-360.CAD | `80 60 30 315 405 arc`, the end written past 360. | arc-across-0: end angle | png | yes |
| ellipse.CAD | Ellipse, centre (80,60), radii 35 x 20. |  | png | yes |
| ellipse-tall.CAD | Ellipse, centre (80,60), radii 20 x 35. | ellipse: radii swapped | png | yes |
| line-negative.CAD | Line (-10,-20)-(30,40), partly off the sheet. |  | png | yes |
| line-decimals.CAD | Line (80.1234,60.4567)-(130.9999,60.0005). | line: fractions | png | yes |
| line-huge.CAD | Line (1000,2000)-(100000,50000), far off the sheet. |  | png | yes |
| line-tiny.CAD | Line 0.001 mm long from (80,60). |  | png | yes |
| text.CAD | `ABC`, 10 mm, at (20,60). |  | png | yes |
| text-5mm.CAD | `ABC`, 5 mm, at (20,60). | text: height | png | yes |
| text-accents.CAD | Atari characters 0x81 0x82 0x84 0x94 0x9A 0x8E 0x99 (u e a o U A O with accents), 10 mm. |  | png | yes |
| text-long.CAD | The pangram with digits, 3.5 mm, at (10,60). |  | png | yes |
| text-empty.CAD | The base line, then `() show` of an empty string. | line: empty string | png | yes |
| text-ascii-digits.CAD | Space, punctuation and digits, 5 mm, at (10,30). |  | png | yes |
| text-ascii-upper.CAD | @, A-Z and [\]^_, 5 mm, at (10,45). |  | png | yes |
| text-ascii-lower.CAD | `, a-z and {\|}~, 5 mm, at (10,60). |  | png | yes |
| text-pen-070.CAD | The `ABC` text with `4 setpen` (0.70 mm). | text: pen | png | yes |
| many-lines.CAD | 300 lines: line i runs from (10+13c,10+12r) to (20+13c,18+12r), c = i mod 20, r = i div 20. |  | png | yes |
| mix.CAD | Box (20,20)-(200,150); circle (60,60) r25; ellipse (150,70) 35x20; arc (100,130) r30 200-340; 0.25 mm pattern-3 line (30,120)-(90,140); `Mix` 7 mm at (100,40). |  | png | yes |
| text-attr-base.CAD | `Wij ABC`, 10 mm, at (20,60), no attributes (character column 5 = 0, column 6 = 180, column 7 = 2). |  | png | yes |
| text-bold.CAD | The same with Bold on (column 5 = 1). Looks no different on screen. | text-attr-base: bold | png | yes |
| text-italic.CAD | The same with Italic on (column 5 = 2). | text-attr-base: italic | png | yes |
| text-underline.CAD | The same with Underline on (column 5 = 4). | text-attr-base: underline | png | yes |
| text-mirrored.CAD | The same with Mirrored on (column 5 = 8). Runs leftwards from (20,60), mostly off the sheet. | text-attr-base: mirrored | png | yes |
| text-width-2half.CAD | The same with width 2 1/2 (column 7 = 5). | text-attr-base: width | png | yes |
| text-angle-45.CAD | The same with Angle 45 (column 6 = 225). | text-attr-base: angle | png | yes |
| text-width-condensed.CAD | The same with width Cond. | text-attr-base: width | png | yes |
| text-typed-two-lines.CAD | TEXT tool, 10 mm: `ABC`, Return, `DEF`, Escape. Clicked near (20,60); stored first character at (22.475,61.806). |  | png | yes |
| dim-base.CAD | No dimension: line (40,100)-(150,100) and circle, centre (100,150) radius 30. |  | png | yes |
| dim-auto.CAD | dim-base with Measure > Auto on the line, left click (label above). Reads 110. | dim-base: one dimension (mode 1) | png | yes |
| dim-diameter.CAD | dim-base with Measure > Diameter on the circle. Points (70,150) and (130,150). | dim-base: mode 2 | png | yes |
| dim-radius.CAD | dim-base with Measure > Radius. Points (100,150) and (130,150). | dim-base: mode 5 | png | yes |
| dim-manual.CAD | dim-base with Measure > Manual, two clicks near (40,60) and (150,60): stored (42.140,61.806) and (153.110,61.806). | dim-base: mode 3 | png | yes |
| dim-angle.CAD | Lines (60,150)-(160,150) and (60,150)-(60,60) with Measure > Angle, 90 degrees (mode 10). |  | png | yes |
| dim-unit-precision.CAD | dim-auto with Unit On and Precision 1.000. Header line 9 = 1000, line 14 = 0. | dim-auto: unit and precision | png | yes |
| dim-end-point.CAD | dim-auto with end character Point. Header line 13 = 2. | dim-auto: end mark | png | yes |
| hatch-base.CAD | Box (40,40)-(160,120) and circle, centre (100,80) radius 25. No hatch. |  | png | yes |
| hatch-vertical-hole.CAD | hatch-base, all in the range, Crosshatch tool with the factory pattern (vertical, 5 mm). The circle stays empty. 34 strokes of type 18. | hatch-base: hatch | png | yes |
| hatch-grid-diagonal.CAD | The same with the diagonal grid pattern, 5 mm. 74 strokes of type 18. The program left a narrow unhatched gap low on the right of the circle. | hatch-vertical-hole: pattern | png | yes |
| line-layer-2.CAD | Layers > Add, then the base line: object column 10 = 2, header lines 7 and 8 = 2. | line: layer | png | yes |
| two-layers.CAD | Base line on layer 1, Layers > Add, line (80,80)-(130,80) on layer 2. | line-two: second line on layer 2 | png | yes |
| line-two-grouped.CAD | line-two, both lines marked, Work > Group. | line-two: group | png | yes |
| line-deleted.CAD | line-two, then the second line picked with the arrow and removed with Backspace. | line-two: one line removed | png | yes |
| triangle.CAD | Triangle (40,60) (70,40) (90,80), closed. |  | png | yes |
| triangle-mirrored.CAD | triangle, marked, Range > Mirror (X-axis). The mode stayed on, so there are two copies: one mirrored about Y=102.5, one about Y=210 (off the A4 sheet). | triangle: mirrored copies | png | yes |
| triangle-symbol-saved.CAD | triangle marked and saved with Range > Save symbol as TRI.SYM (symbol-triangle.SYM here). The three lines keep column 11 = 1. | triangle: marked for range | png | yes |
| symbol-placed-twice.CAD | New sheet, TRI.SYM loaded twice with Range > Load symbol, clicked near (60,60) and (150,100). Upper left corner of the box goes to the click. |  | png | yes |
| text-font-antiqua.CAD | text-attr-base after Work > Load fonts ANTIQUA.FNT. Header line 2 names the font. | text-attr-base: font | png | yes |

`symbol-triangle.SYM` is the symbol that `triangle-symbol-saved` wrote and `symbol-placed-twice` loaded.

## Worth knowing when reading these

- `line-hairline` to `line-070` look alike: the screen does not draw pen widths at this zoom. The difference is column 7 of the object.
- `line-dash-0` is the same line as `line`: 0 and 1 both mean solid (stored pattern 0).
- `text-pen-070` is byte for byte `text`: `setpen` has no effect on lettering. `text-empty` is byte for byte `line`: an empty string adds no record.
- `line-huge` is entirely off the sheet, so its picture is blank. `line-tiny` is one pixel.
- `arc-past-360` draws as a single dot: `315 405` is stored as 45 and 45. `arc-across-0` was meant to be the 90 degree arc through 0 and is drawn as the other 270 degrees. BeckerCAD draws from the smaller stored angle to the larger one.
- The layer on/off state is not in the file, so there is no hidden-layer drawing here; `../advanced/LAYERON.CAD` and `LAYEROFF.CAD` show that.
- Save picture, the plotter drivers, the printer program and its GEM metafile are the program's other outputs. They are not repeated here; `../outputs/` has one of each from one drawing. Apart from CAD, only the SYM above was written again.

## Not here

- Two lines of text written by one macro with two `show` commands (or by two macro runs): US-1.29 fell back to the desktop each time. `text-two-lines` is typed with the TEXT tool instead.
- Freehand, polygon, rays, parallel lines, segments, fillet, chamfer, tangents and the other drawing tools: they make ordinary lines and conics, and `../geometry/` and `../work/` have some.
- Moved, copied, turned, rotated and stretched ranges, Fix, scale, page size and units other than millimetres (`../settings/` has a scale pair).
- Version 1.2, which writes the same format (`../LINE12.CAD`).
- There is no spline, solid fill or attribute in the program.
