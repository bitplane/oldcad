# INPUT-CAD V4 test drawings: one of each

INPUT-CAD V4, patched ("INPUT-CAD V4 1"), by M. Gebhardt, M. Niemeyer and F. Rosenschein, published by
INPUT 64 (Verlag H. Heise), 1986/87. Run in VICE 3.9 (x64sc, PAL, 1541 with true drive emulation), 31 Dec 2026.
Reader: `../../notes/tools/inputcad.py`; format: `../../notes/format.md`. The older, plainer set is in `..`.

**How the files were made.** Each drawing started from the same snapshot of the freshly started program. Keys went
into the C64's keyboard buffer through VICE's monitor. Line ends, text, object and delete points were set by
writing the program's cursor variables (x at `$1AC3`, last x at `$1AC5`, y at `$1AC7`, last y at `$1AC9`), then
accepted with the program's own keys; circles, the copy frame, the object editor and the screen window were driven
with cursor keys. Saved by the program to a blank disk and copied off it with `c1541`. Coordinates are sheet
pixels, x right, y down, on a 1024 x 1024 sheet. On the C64 disk the name has a space for each `-`, padded to
14 characters, then `.g` (or the letter of the kind).

**Opened again.** All 76 files were written to one disk, the emulator was restarted, and each was loaded after
clearing the memory, with the name checked on screen. Each picture (`pictures/NAME.png`, or `NAME-KIND.png` for
the other kinds) is the drawing screen after that load unless the table says otherwise. All loaded without error.

"Thin, type 0" unless said. Point pairs are typed order.

## Lines

| File | Content | Pair of / differs |
|---|---|---|
| `empty.g` | Nothing drawn. | base of all |
| `line-base.g` | Line (40,40)-(200,40). | base for the lines |
| `line-type1.g`, `-type3`, `-type4`, `-type5`, `-type6`, `-type7` | The same line in line type 1, 3, 4, 5, 6, 7. (Type 2 is `../line-type2.g`.) | `line-base`: type |
| `line-thick-t5.g` | The same line, thick, type 5. | `line-type5`: thick |
| `line-reversed.g` | Typed (200,40) then (40,40). Stored like `line-base`; only the header's last point differs, so the pictures are the same. | `line-base`: order |
| `line-vertical.g` | (40,40)-(40,160); stored larger y first. | |
| `line-diagonal.g` | (40,40)-(200,160). | |
| `line-diag-rev.g` | Typed (200,40) then (40,160); stored smaller x first. | |
| `line-zero.g` | (100,60)-(100,60): one dot. | |
| `line-max.g` | (0,0)-(1023,1023), the whole sheet. | |
| `line-low.g` | (40,300)-(300,440), screen window at left 0, top 256. | window top |
| `window-moved.g` | (200,130)-(360,240), window at left 160, top 96. | window left and top |
| `polyline-open.g` | Four lines through (40,120), (80,40), (120,120), (160,40), (200,120). | |
| `triangle.g` | Three lines (40,120), (200,120), (120,32), closed. | |
| `rect-thick-t3.g` | Rectangle (40,40)-(200,120), thick, type 3. | `../rectangle.g`: thick, type |
| `rect-reversed.g` | Rectangle given as (200,120) then (40,40). | `../rectangle.g`: order of records |
| `linetype-edit.g` | `line-base` in type 1, after changing type 1's pattern in the editor from `aa` to `a0`. | `line-type1`: pattern |

## Circles and arcs

Angles in 1024ths of a turn, 0 at the bottom, anticlockwise. Full circle = 0 to 1023. Centre mark off unless said.

| File | Content | Pair of / differs |
|---|---|---|
| `circle-plain.g` | Centre (160,96), radius 60. | base |
| `circle-mark.g` | Same with centre mark. | the mark byte |
| `circle-thick.g` | Same, thick. | thick |
| `circle-type1.g` | Same, line type 1. | type |
| `circle-r127.g` | Centre (160,128), radius 127 (the largest). | |
| `circle-r2.g` | Centre (160,96), radius 2: a dot. | radius |
| `circle-corner.g` | Centre (16,16), radius 60: partly off the sheet. | |
| `circle-far.g` | Centre (600,400), radius 60, window at (440,304). Its picture equals `circle-plain`'s for that reason. | position, window |
| `arc-over-zero.g` | Centre (160,96), radius 60, angles 768 to 255 (lower half). | `circle-plain` |
| `arc-long.g` | Angles 255 to 0 (three quarters). | |
| `arc-equal.g` | Angles 256 to 256. The program draws a full circle, so the picture equals `circle-plain`'s. | |
| `arc-1-degree.g` | Radius 127, angles 256 to 259: one dot at the right. | |

## Texts

| File | Content | Pair of / differs |
|---|---|---|
| `text-base.g` | `ABC` at (40,40), normal size, 0 degrees. | base |
| `text-wide.g`, `text-tall.g`, `text-wide-tall.g` | Same, double width, double height, both. | size bits |
| `text-90.g`, `text-180.g`, `text-270.g` | `ABC` at (160,96) turned. At 180 and 270 the file has `CBA`. | direction |
| `text-digits.g` | `0123456789 +-*/=.,:;()?!%&` at (40,40). | |
| `text-graphic.g` | Eight graphic and special characters: screen codes 41 53 5a 61 70 5b 20 1c (the reader shows `{..}` for graphics). `@` and `↑`, typed after them, were not taken by the text field. | |
| `text-reverse.g` | `ABCDEF` with `CD` in reverse video (+80 hex). | |
| `text-long.g` | At (0,40): typed `A`-`Z` then `A`-`P`; the field holds 34 characters, so it reads `A`-`Z`, `ABCDEFG`, `P`. | |
| `text-three.g` | `FIRST` (40,40), `SECOND` (40,56), `THIRD` (40,72); stored in the order third, second, first. | |
| `text-far.g` | `FAR` at (700,300), window at (544,208). | |

## Objects

An object is a bitmap in a field of 96 x 42 (wide) or 48 x 84 (tall) points. Positions below are inside the field.

| File | Content | Pair of / differs |
|---|---|---|
| `obj-unplaced.g` | Object 1 = outline of the square 0..8, drawn in the editor, not placed. Picture: empty screen. | base |
| `obj-twice.g` | That square at (40,40) and (120,80). | `../square.g`: second place |
| `obj-ell.g` | Object 1 = L: column 0 rows 0..16, row 16 columns 0..10; at (40,40). | base for mirroring |
| `obj-ell-mirx.g` | The L mirrored left to right in the editor (`X`): columns 85..95. | `obj-ell` |
| `obj-ell-miry.g` | Mirrored top to bottom (`Y`): rows 25..41. | `obj-ell` |
| `obj-filled.g` | The square filled with `F`. | `obj-unplaced`: pixels |
| `obj-wide.g` | Row 0 columns 0..90, column 90 rows 0..20; at (40,40). | |
| `obj-tall.g` | Tall object: column 0 rows 0..80, row 80 columns 0..20; at (40,40). | shape byte |
| `obj-copy.g` | Rectangle (200,96)-(240,128) drawn as lines, copied with F7 (frame at 192,88, so points 8..48 x 8..40) to object 1, placed at (40,40). | |
| `obj-copy-tall.g` | Rectangle (200,96)-(224,160), copied with a tall frame at (192,88): points 8..32 x 8..72; at (40,40). | `obj-copy`: shape |
| `obj-two-defs.g` | Object 1 = the square, at (40,40); object 2 = an L without its corner dot at (0,0) (column 0 rows 1..16, row 16 columns 0..10), at (100,40). | two definitions |

## Editing, moving, settings

| File | Content | Pair of / differs |
|---|---|---|
| `two-lines.g` | (40,40)-(200,40) and (40,80)-(200,80). | base for delete |
| `line-deleted.g` | The same, first line deleted with DEL. | `two-lines` |
| `all-deleted.g` | One line drawn and removed with F2: the same records as `empty`. | `empty` |
| `text-deleted.g` | `KEEP` (40,40) and `DELETE` (40,80); the second removed with F6. | |
| `obj-deleted.g` | Square placed at (40,40) and (120,80); the second removed with F4. | `obj-twice` |
| `shapes-base.g` | Rectangle (40,40)-(120,100), line (40,130)-(200,130), circle (200,80) r 40, text `TEST 1` (48,150). | base for moving |
| `shapes-moved.g` | The same after "move drawing" 40 right, 24 down. | `shapes-base` |
| `shapes-wrapped.g` | Moved 920 right: coordinates wrap at 1024. The program no longer draws the lines whose ends are on both sides; the picture shows only the rectangle's right side (now at x 16) and the circle. | `shapes-base` |
| `positions.g` | Nothing drawn; positions 1-9 = (10,20), (30,40), (50,60), (300,70), (80,500), (600,700), (1023,1023), (1,1), (256,256). Pictures: `positions.png` (empty drawing), `positions-menu.png` (the list). | `empty` |
| `positions.p` | The same memory saved as Parameter. Picture: `positions-p.png`. | |

## A bit of everything, and many

| File | Content |
|---|---|
| `everything.g` | Frame (8,8)-(312,184); lines from x 20 to 100 at y 20 (plain), 30 (thick), 40 (type 1), 50 (thick, type 5); triangle (20,160), (60,120), (100,160); circle (160,60) r 30 with mark; upper half circle (160,130) r 30, 256-767; `TITLE` (200,20) wide and tall; `SMALL TEXT` (200,48); `UP` (296,60) at 90 degrees; the square object at (220,100) and (250,100); positions 1 (8,8), 2 (312,184). |
| `everything.l`, `.o`, `.t`, `.i`, `.k`, `.p` | The same memory saved as Linien, Objekte, Texte, Objektdefinitionen, Linientypen, Parameter. Pictures show what each brings back alone: `-l`, `-o`, `-t` the drawing screen, `-i` the object editor, `-k` the line type editor, `-p` the list of positions. |
| `many-200-lines.g` | 200 lines: for i 0..9, j 0..19: (8+16i, 8+8j)-(20+16i, 14+8j), drawn row by row. |

## Not here

The program has no colours, layers, points as objects, ellipses, splines, freehand, dimensions, hatches, area fill
on the drawing (only inside an object), or turning and scaling of objects, and writes no other program's formats.
Its printout is a raster and was not captured. An empty text was not tried. Line type 2, a plain line, rectangle,
circle and arc are also in `..`.
