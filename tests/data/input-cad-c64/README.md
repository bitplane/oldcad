# INPUT-CAD V4 test drawings

Made in INPUT-CAD V4 (patched, "V4 1"; by M. Gebhardt, M. Niemeyer and F. Rosenschein, INPUT 64) in VICE.
All are "Gesamtdaten" files (`.g`) except `arcs.l`. Each `.png` is the drawing screen after the program was restarted and the file loaded.
Coordinates are sheet pixels, y down. On the C64 disk the name is padded with spaces to 14 characters, then `.g`.
Reader: `../notes/tools/inputcad.py`.

| File | Name typed in the program | Content |
|---|---|---|
| `first-drawing.g` (+ `.png`) | `PLAN 1` | The guide's first drawing: rectangle (40,40)-(200,120) and line (40,160)-(200,160), all thin, type 0. Positions 1-3 stored. |
| `line-thin.g` (+ `.png`) | `TESTPIC20` | One line (40,40)-(200,40), thin, type 0. Positions 1-4 stored (also in 21-26). |
| `line-thick.g` (+ `.png`) | `TESTPIC21` | Same line, thick. Differs from line-thin only in the thick flag. |
| `line-type2.g` (+ `.png`) | `TESTPIC22` | Same line, line type 2. Differs from line-thin only in the type. |
| `line-far.g` (+ `.png`) | `TESTPIC23` | One thin line (40,40)-(400,296), end beyond 255. The picture shows it up to the screen edge. |
| `rectangle.g` (+ `.png`) | `TESTPIC24` | Rectangle (40,40)-(200,120), stored as four thin lines. |
| `circle.g` (+ `.png`) | `TESTPIC25` | Full circle, centre (200,120), radius 42, angles 0-1023, centre dot. |
| `arc.g` (+ `.png`) | `TESTPIC26` | Arc, centre (200,120), radius 74, angles 0-23. Differs from circle in radius and end angle. The picture shows only the centre dot: angle 0 is at the bottom of the circle, so the short arc lies at y=194, just below the screen. |
| `text-tall.g` (+ `.png`) | `TESTPIC11` | Text ABC at (0,0), double height, not turned. |
| `text-turned.g` (+ `.png`) | `TESTPIC12` | Text ABC at (0,0), normal size, turned 90 degrees. |
| `object.g` (+ `.png`) | `TESTPIC10` | One object definition (copied from the screen with F7) placed once at (12,0); a text TESTPIC08 at (0,0), turned, wide and tall, which overlaps it in the picture; four zero-length lines at (0,0). |
| `arcs.g` (+ `.png`) | `ARCS` | Rectangle (40,40)-(200,120); arc centre (120,96) radius 58, angles 0-255 (bottom to right); arc centre (240,96) radius 58, angles 256-767 (upper half); both with centre mark. All thin, type 0. Positions 1-3 stored. |
| `arcs.l` (+ `arcs-lines.png`) | `ARCS`, kind Linien | The lines and arcs of `arcs.g` alone. Pictured after clearing the memory and loading this file. |
| `square.g` (+ `.png`) | `SQUARE` | One object definition (number 1: outline of a square, columns and rows 0-8, drawn in the object editor) placed once at (40,40). No lines, no texts. |
| `coffee-line.g` (+ `.png`) | `COFFEE LINE` | The film's drawing: a line on two wheels from a house to a barn with a coffee can hung on it, 1 dot = half a foot. Ground, house, barn, door and can as lines; wheels, pins, window and two arcs (the moon) as circles; line type 1 (dashed) for the two runs of line; one object definition (wheel on its arm, copied with F7, mirrored) placed once at (105,96); texts HOUSE, BARN, 40 FT. Positions 1-5 and 9 stored. |
| `coffee-line.l`, `.o`, `.t`, `.i`, `.k` | `COFFEE LINE` | The same drawing saved as Linien, Objekte, Texte, Objektdefinitionen and Linientypen, after reloading the `.g`. These have no pictures of their own. A save as Parameter left an unclosed empty file and is not here. |
