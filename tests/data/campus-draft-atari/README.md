# Original Campus Draft and ZZ-Draft drawings

The two editors were given the same clicks to draw a single thin, solid diagonal segment on layer 1 of a blank A5 landscape sheet. There are no other entities. Endpoints in the files are approximately (51.673, 95.079) and (157.500, 48.366) mm from the lower-left paper corner. The raster crosshair in a reopened DRA screenshot is the current pointer.

| File | Contents | Reopened view |
| --- | --- | --- |
| LINEDE.DRA | Campus Draft's 84-byte native drawing | Campus Draft |
| LINEFR.DRA | ZZ-Draft 1.0's 84-byte native drawing | ZZ-Draft 1.0 |
| LINEDE.PLT | Campus Draft's 44-byte plot file of the same drawing | Campus Output screen preview |
| LINEFR.PLT | ZZ-Draft 1.0's 44-byte plot file of the same drawing | Campus Output screen preview |

Each DRA was opened in its source edition after exiting and restarting Hatari. German Campus Output reopened and previewed both PLTs with its own `SCREEN.SYS`. The two DRA files are byte-for-byte identical. The two PLT files are also byte-for-byte identical. Each remains separately named to record its source edition.

## Geometry and layers

French ZZ-Draft produced LAYERS and HIDDEN using the original German one-line drawing as their starting point. German Campus Draft produced the other geometry fixtures. The native screenshots show each DRA opened in a separate German editor session. The plot screenshots show each PLT opened and rendered in German Campus Output using `SCREEN.SYS`.

| Files | Drawing | Reopened |
| --- | --- | --- |
| RECT.DRA, RECT.PLT | A5, one solid axis-aligned rectangle, stored as four segments | DRA, PLT |
| CIRCLE.DRA, CIRCLE.PLT | A5, one solid circle set with its centre and a point on its circumference | DRA, PLT |
| ARCS.DRA, ARCS.PLT | A5, one solid 90° counterclockwise arc from centre and two ends, and one solid three-point arc through the top of an approximately semicircular curve | DRA, PLT |
| COORD.DRA, COORD.PLT | A5, one solid layer-1 segment from (20, 30) to (100, 30) mm entered by keyboard | DRA, PLT |
| LAYERS.DRA, LAYERS.PLT | A5, the diagonal line on visible layer 1 and a horizontal line added on active layer 2 | DRA, PLT |
| HIDDEN.DRA, HIDDEN.PLT | Same two lines, layer 1 active and layer 2 hidden. The DRA retains both and the PLT contains the diagonal alone | DRA, PLT |
| STYLES.DRA, STYLES.PLT | A3, seven parallel horizontal segments from x=20 to 145 mm. From bottom, the first six use pen 3 and the six menu styles in order. The top line repeats the last style with pen 4 | DRA, PLT |
| POLY.DRA, POLY.PLT | A5, three chained solid segments through (25,30), (100,30), (100,90) and (150,110) mm | DRA, PLT |

## Transformations, lettering, dimensions and hatch

| Files | Contents | Opened again |
| --- | --- | --- |
| XFORM.DRA, XFORM.PLT | German A5 drawing made from one rectangle. Copies produced by mirror and two 45° rotation steps overlap near the original, and a moved, slightly rotated copy sits below and to the right. There are 28 ordinary segments. | DRA, PLT |
| LABELS.DRA, LABELS.PLT | French A5 sheet with four text records. `PLAIN` is 2 mm upright. `SLOPE` is 8 mm, italic, underlined and rotated 30°. `ONE` and `TWO` use the same settings and were entered as consecutive lines of multiline text. The editor image is zoomed after opening. | DRA, PLT |
| DIMS.DRA, DIMS.PLT | German A3 dimensioning trials. A rectangle has point-to-point horizontal dimension `87.7` and interior angle `90.0`. A circle has across-circle and outside leader dimensions, both `34.8`. A short arc has radius `R7.8`. At the editor's full-sheet scale, the bow ties indicate dimension text too small to render. | DRA, PLT |
| HATCH.DRA, HATCH.PLT | German A5 sheet with a rectangle, a smaller rectangular island, and diagonal hatching at 45° with 5 mm spacing. The DRA also stores the hidden temporary contour layer, `S`. Both contain 35 visible hatch strokes. | DRA, PLT |
| HATCLR.DRA | The same hatch and original outlines after clearing the temporary contour layer. The only remaining DRA layer is layer 1. | DRA |
| MARKS.SYM, MARKS.DRA, MARKS.PLT | French A5 sheet and handmade library entry `ELBOW`. The entry has two joined segments with two reference points. The drawing shows the source outline and two insertions at different rotations and scales, six ordinary segments in total. | Library, DRA, PLT |

Plot files in this group were reopened in German Campus Output. Cross markers on the editor pictures are cursor or reference markers.

## Campus Output: plot lists and plot-to-file output

Made with Campus Output (German) or Output 1.2 (French, DUO only). PLO files come from the output channel `Datei` with a plotter driver. The program cannot open a PLO, so the PLO pictures are drawn from the coordinates in the file (frame added, every line solid), not screenshots. Plot origin is the sheet's lower-left corner.

| File | Contents | Picture |
| --- | --- | --- |
| ONE.LST | Plot list, one row: `C:\LINEDE.PLT` (33 bytes) | none |
| DUO.LST | French list, rows 1-2: `LINEFR.PLT`, `RECT.PLT` (44 bytes) | reopened |
| TRIO.LST | Rows 1, 2 and 5: `LINEDE`, `RECT`, `STYLES`; rows 3-4 empty (57 bytes) | reopened |
| LINEDE.PLO | `HPGL.SYS`: LINEDE.PLT, no offset, pen 3, VS3 | drawn |
| SHIFT.PLO | `HPGL.SYS`: the same line moved x +10, y +5 mm, VS6 | drawn |
| MP3200.PLO | `MP3200.SYS`: the same line moved x +10, y +5 mm (speed code `!1`) | drawn |
| STYLES.PLO | `HPGL.SYS`: STYLES.PLT, default parameters: six line types, pens 3 and 4 | drawn |
| STYLEMP.PLO | `MP3200.SYS`: STYLES.PLT no offset, all pens; line types as `B..,L..`, pens as `J3`, `J4`, speed `!3` | drawn |

## The head gate hand wheel (from the film)

A3 sheet, Campus Draft (Technobox GmbH, 1988), drawn and saved in the film. Origin moved to
(150, 148) on the sheet; all on layer 1, with the hatch outlines on the hidden layer S. Full circle of radius 125; five windows
between spokes (each two lines and two arcs, radii 103 and 35), one drawn and four made by Rotate at 72°; spokes 22 wide, the
first straight up; a 20 × 20 square hole; hatching at 45°, 6.5 mm apart; one full-circle dimension (250.0); five text lines of
height 8, the first underlined: HEADGATE WHEEL, PLATE 12 THICK, 5 SPOKES 22 WIDE, HOLE 20 SQUARE, BURN OUT THE WHITE.

| File | Contents | Picture |
| --- | --- | --- |
| HEADGATE.DRA | the drawing as saved in the film | opened again after a restart |
| HEADGATE.PLT | its plot file, as written in the film | Campus Output's screen preview |
| HEADGATE.SYM | library with one symbol, WHEEL: the wheel without the dimension and text; reference points at the middle and the rim's right edge | placed in a new drawing |
| HEADGATE.PLO | HPGL from Campus Output (`HPGL.SYS`, to file) | drawn by `../film/tools/plot_png.py`, not by the program |
| HEADMP32.PLO | the same through `MP3200.SYS` | drawn by the same script |
| HEADGATE.LST | Output's list file holding `C:\HEADGATE.PLT` | none: the list was not loaded again |
