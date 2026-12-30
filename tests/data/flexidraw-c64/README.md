# Flexidraw 5.5 test pictures

Made 29 December 2026 in Flexidraw 5.5 (Inkwell Systems, 1987; Dwight E. Phillips / Penware) on VICE 3.9, with the
emulated light pen. All drawings are our own. Each `.prg` is the program's picture file (8002 bytes, see
`../notes/format.md`); all are also on `flexidraw-testdata.d64` (names with `-` for `_`). Coordinates are screen
pixels, x right, y down, from the top left. `NAME.reopened.png` shows the file loaded again after restarting.

| file | contents |
|---|---|
| blank | empty page |
| line1 | one Line (40,40)-(200,120) |
| line2 | as line1 but to (200,121): pair differing in one end point |
| box | one Box, corners (40,40), (200,120) |
| circle | Circl, centre (136,100), arrow at (196,100): x 76-196, y 55-145 |
| ellipse | Ellps inside (40,40)-(200,120) |
| arc | Arc from (40,40) to (200,120) |
| fill | box.prg's box filled with the palette pattern: left column, third row from the top (diagonal hatching) |
| zoom_pixels | two single pixels set in Zoom: (89,75) and (102,81) |
| sketch | Draw mode, two pen strokes (40,40)-(120,100)-(200,40) |
| drag_line | Draw mode, one pen stroke (40,40)-(200,120): same end points as line1 but drawn freehand |
| text | Grid mode, system (Alpha) font, "cad test 123" from (40,40); 192 pixels, x 41-134, y 40-46 |
| fonts | four typed rows at y 24, 56, 88, 120 from x 16: "abcdefghij 0123ABC" in Alpha, in Font1 = `gothic`, in Font2 with no font loaded (comes out as bars), and in Symbl (capitals; the last three are graphic signs) |
| times | Early `cad` font-slot test. The row at y 32 uses the top halves of lowercase `/times`. The row at y 40 uses the top halves of uppercase `^times`. See `berries` for complete 16×16 letters. |
| paste | AND gate copied from `schematic.lib` and pasted at (40,40) on an empty page; then a Line along y 88 from x 24 to 248, and the gate pasted across it at x 40 (Test = XOR), x 104 (With = OR), x 168 (Over = replace) |
| spray | Draw/Spray strokes: a straight drag at y 30, x 30-120; a 5 s touch near (180,60); a slow saw-tooth drag near y 145 |
| shade | page inverted (Invrt), then Shade with the diagonal pattern (left column, third row) on the cells from (40,40) to (200,120), Grid mode. A black page with a hatched rectangle; 48000 pixels set |
| circle.gp | Pen Palette colour file for circle.prg: pot B = red ink on yellow, 32 cells painted with it, x 120-183, y 96-127; all other cells pot A (two greys). `circle.colour.reopened.png` shows picture and colours loaded again from disk |
| flexidraw-testdata.d64 | all the pictures above on one 1541 disk image (names with `-` for `_`) |

`box.print-1525.raw`: the bytes sent to printer device 4 by Print 1X (driver Commodore 1525) for a page with one Box
(40,40)-(200,120), the same as box.prg. `box.print-1525.png`: those bytes drawn by `../notes/tools/render_1525.py`.

## Blueberry sign from the Flexidraw film

The picture was drawn in Flexidraw 5.5 on VICE 3.9 with the emulated Inkwell light pen. It shows a double rectangular rule, three stippled berries, a checker-filled right arrow, `PICK YOUR OWN` in Alpha and `blueberries` in lowercase Times. Both rows use `/times` in Font 1. The heading starts at (48, 136), and Commodore+9 selects the lower halves for the row at y 144. Each letter is 16×16 pixels.

| file | contents |
|---|---|
| `berries.prg` | The 8,002-byte Flexidraw picture saved as `BERRIES` during the film. `berries.reopened.png` shows it opened in a fresh drawing session. |
| `berries.gp` | The 1,026-byte Pen Palette companion file. Pot A is black on white and pot B is blue on white. `berries.colour.reopened.png` shows Pen Palette loading both files after a restart. |
| `berries.d64` | The 1541 disk image used in the film, with the native `BERRIES` and `BERRIES.GP` files. |
| `berries.print-1525.raw` | The actual 1× output from Flexidraw's Commodore 1525/801 driver after reopening the drawing. |
| `berries.print-1525.png` | The decoded print stream. The drawing starts after a 104-dot left margin and matches the 272 × 200 bitmap pixel for pixel. |
