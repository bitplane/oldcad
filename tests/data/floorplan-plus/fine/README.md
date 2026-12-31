# FloorPlan Plus: finer test drawings

Drawn by us in FloorPlan Plus for Windows 2.0 (IMSI, 1995) on Windows 3.1, 31 December 2026. Default styles, U.S. units
(but for metric-dimension), level 1, grid 1', view 1" = 8' unless said. Coordinates are **inches**, x right, y up, as stored.

Each `.fp2` has a `.dxf` (File > Export; one building level; DXF y runs downwards from 0 and x starts at 0, so it is shifted).
Some also have `.wmf` (metafile), `.csv` (estimator file) or `.txt` (materials list). The metafiles were not opened elsewhere.

All were closed, the program restarted, and every file opened again: `pictures/` has one picture of each (title bar shows
the 8-letter DOS name it was saved under), zoomed out once after opening. `two-levels-shown-on-level-2.png` is two-levels on level 2.
Pictures that look alike on purpose: line-base / line-one-deleted / grid-2ft / view-scale-4ft / two-levels; layers-all-on /
layer-text-off; arc-ccw / arc-clicked-reverse; two-levels / two-levels-saved-on-2; empty / line-deleted.

Reader: `../../notes/tools/fp2read.py`; `check.py` there compares it with the numbers below. Layout: `../../notes/format.md`.

| File | Contents | Pair of: what differs | Also | Reopened |
|---|---|---|---|---|
| empty | nothing | - | dxf | yes |
| line-base | line (0,0)-(120,0), colour 9 bright blue, solid | - | dxf | yes |
| line-moved | line drawn at (0,24)-(120,24) | line-base: position | dxf | yes |
| line-long | line (0,0)-(144,0) | line-base: length | dxf | yes |
| line-diagonal | line (0,0)-(120,60) | line-base: end point | dxf | yes |
| line-red | colour 12 red | line-base: colour | dxf | yes |
| line-dashed | line style 2 (dotted look) | line-base: line style | dxf | yes |
| line-two | lines at y=0 and y=24 | line-base: one more object | dxf | yes |
| line-negative | line (-120,-60)-(-24,-24) | line-base | dxf | yes |
| colours-16 | 16 lines 120 long at y=180 down to 0 in steps of 12; colours 0..15 from the top | - | dxf, wmf | yes |
| line-styles | 6 lines at y=60 down to 0; line styles 0..5 from the top | - | dxf | yes |
| fill-styles | 12 rectangles 48x36 in two rows of six (x from -180 every 60; y 60 and 0); fill styles 0..11 | - | dxf, wmf | yes |
| rect-base | rectangle (0,0)-(120,60), hollow | - | dxf | yes |
| rect-fill-solid | fill 11 solid | rect-base: fill | dxf | yes |
| rect-fill-hatch | fill 2 diagonal hatch | rect-base, rect-fill-solid: fill | dxf | yes |
| rect-dashed | line style 2 | rect-base: line style | dxf | yes |
| rect-red | colour 12 | rect-base: colour | dxf | yes |
| circle-r60 | circle centre (0,0), radius 60 | - | dxf | yes |
| circle-r72 | radius 72 | circle-r60: radius | dxf | yes |
| ellipse | centre (0,0), half axes 120 and 48 | - | dxf, wmf | yes |
| arc-ccw | centre (0,0), clicked start (60,0), end (0,60) | - | dxf | yes |
| arc-clicked-reverse | clicked start (0,60), end (60,0): the same arc is stored | arc-ccw: click order (no difference in the points) | dxf | yes |
| arc-across-0 | centre (0,0), from (48,-36) to (48,36), across 0 degrees | arc-ccw | dxf | yes |
| polygon-3 | 3 sides, centre (0,0), first corner (60,0) | polygon-5: sides | dxf | yes |
| polygon-5 | 5 sides | - | dxf | yes |
| polygon-6 | 6 sides | polygon-5: sides | dxf | yes |
| filled-triangle | filled shape (0,0) (120,0) (60,72), solid | - | dxf | yes |
| filled-triangle-red | colour 12 | filled-triangle: colour | dxf | yes |
| freehand | one stroke, 8 points from (0,0) to (120,0) | - | dxf | yes |
| text | `SAMPLE TEXT`, Arial, height 24 (2'), at (0,0), angle 0, black | - | dxf | yes |
| text-45deg | 45 degrees | text: angle | dxf | yes |
| text-90deg | 90 degrees | text: angle | dxf | yes |
| text-size-4ft | height 48 | text: size | dxf | yes |
| text-times | Times New Roman | text: font | dxf | yes |
| text-bold-italic-underline | bold, italic and underline, all three | text: style | dxf | yes |
| text-red | colour 12 | text: colour | dxf | yes |
| text-accents | `Café Über 45° ±2` | text: characters | dxf, wmf | yes |
| text-long | 60 characters (ABCDEFGHIJ six times) at (-288,0) | text | dxf | yes |
| text-two | `FIRST` at (0,0), `SECOND` at (0,-48) | text: two objects | dxf | yes |
| dim-horizontal | dimension of (0,0)-(120,0), reads 10' | - | dxf, wmf | yes |
| dim-vertical | of (0,0)-(0,96), reads 8' | dim-horizontal: direction | dxf | yes |
| dim-aligned | of (0,0)-(96,72), reads 10' | dim-horizontal: direction | dxf | yes |
| wall | one wall (-120,0)-(120,0), "Exterior, 6\" thick, 16\" centers", height 8', no dimension | - | dxf | yes |
| wall-dimensioned | the same with its automatic dimension line (20'), placed above | wall: dimension record | dxf | yes |
| wall-flipped | Space pressed while drawing: thickness below the line, not above | wall: side | dxf | yes |
| wall-short | (-60,0)-(60,0) | wall: length | dxf | yes |
| wall-corner | walls (-120,0)-(120,0) and (120,0)-(120,-96) | wall: second wall | dxf | yes |
| wall-room | four walls round (-120,48) (120,48) (120,-96) (-120,-96) | - | dxf | yes |
| wall-door | wall plus door "Int. Left Hinge 2'8\"" at the middle (stored: 104 from the wall's start, width 32, height 84) | wall: door | dxf | yes |
| wall-door-at-60 | door centred at x=60 (164 from the start) | wall-door: position | dxf | yes |
| wall-window | wall plus window "Double Pane 6'" at the middle (90 from start, width 60, height 48, sill 36) | wall: window | dxf | yes |
| wall-door-window | door centred at x=-60 (44 from start) and window at x=60 (150) | both | dxf, wmf, csv, txt | yes |
| floor | floor (0,0) (120,0) (120,96) (0,96), "Cement slab" | - | dxf | yes |
| area | area (0,0) (120,0) (60,72), "Carpeting" | - | dxf | yes |
| wire | wire/pipe (0,0)-(120,0), "PVC Pipe" | - | dxf | yes |
| railing | railing (0,0)-(120,0), "Standard Railing" | - | dxf | yes |
| stairs-straight | start (0,0), run 168 to the right; width 36, rise 96, 10 steps (defaults) | - | dxf | yes |
| stairs-straight-moved | start (48,-96), going up (90 degrees) | stairs-straight: position, direction | dxf | yes |
| stairs-spiral | centre (0,0), diameter 120, start angle 0, end 90 (pole height 120, pole 6, stair height 96) | - | dxf | yes |
| stairs-spiral-moved | centre (-120,48), diameter 144, start 90, end 180 | stairs-spiral: position, size, angles | dxf | yes |
| triangle | filled (0,0) (120,0) (96,72), solid | - | dxf | yes |
| triangle-flip-horiz | triangle, then Flip horizontal: (120,0) (0,0) (24,72) | triangle | dxf | yes |
| triangle-flip-vert | Flip vertical: (0,72) (120,72) (96,0) | triangle | dxf | yes |
| line-moved-by-move | line-base, then moved up 48 with Move | line-base: moved | dxf | yes |
| line-rotated | line-base, then rotated 90 degrees about (0,0): (0,0)-(0,120) | line-base | dxf | yes |
| rect-scaled | rect-base, then Scale by a corner handle: (0,0)-(192,96) | rect-base | dxf | yes |
| rect-corner-moved | rect-base, then Adjust lines: the corner (120,60) moved to (168,96) | rect-base | dxf | yes |
| line-one-deleted | two lines (y=0 and 48), the upper one deleted | line-base: same but for leftover bytes | dxf | yes |
| line-deleted | line drawn, then deleted | empty: differs only in the current style at 0x6f85 | dxf | yes |
| line-copied | line-base, copied and pasted 48 below | line-two | dxf | yes |
| order-red-front | blue solid rectangle (0,0)-(96,72), then red (48,36)-(144,108) | - | dxf | yes |
| order-red-sent-back | red one sent to back | order-red-front: record order | dxf | yes |
| grid-2ft | line-base with grid size 2' | line-base: grid (f32 at 0x7787) | dxf | yes |
| view-scale-4ft | view scale 4' set first; the line ends at (60,0) | the view scale is NOT in the file | dxf | yes |
| metric-dimension | Metric units: line (0,0)-(120,0) and a dimension snapped to (0,0)-(118.11,0); read 3.0m, and reads 9'10 1/8" when opened in U.S. units | units are not in the objects | dxf | yes |
| symbol-own | our symbol "Test table" (rectangle 96x60 with a circle, 2 parts) at (0,0) | - | dxf, wmf | yes |
| symbol-twice | the same at (0,0) and (144,0) | symbol-own: second copy | dxf | yes |
| symbol-rotated | rotated 90 degrees about (0,0) | symbol-own: rotation | dxf | yes |
| symbol-stretched | stretched by a corner handle to x -48..96, y -30..36 (unequal scale) | symbol-own: scale | dxf | yes |
| symbol-broken | Symbols > Break: two plain shapes | symbol-own: no symbol record | dxf | yes |
| symbol-clock-radio | the program's "Appliance : Clock Radio" at (0,0), 10.5 x 6.25, 25 parts | - | dxf | yes |
| symbol-clock-flipped | the same, Flip horizontal | symbol-clock-radio: mirrored | dxf | yes |
| two-levels | line at y=0 on level 1, line at y=48 on level 2; saved while on level 1 | - | dxf | yes |
| two-levels-saved-on-2 | the same, saved while on level 2: the file is identical; it opens on level 1 | two-levels: nothing | dxf | yes |
| layers-all-on | line (0,0)-(120,0) and text `LABEL` at (0,24) | - | dxf | yes |
| layer-text-off | the same with the Text layer hidden when saved; it opens with the text shown | layers-all-on: one leftover byte only | dxf | yes |
| large-coordinates | view 32': line (-1236,-696)-(1260,648), as clicked | line-base | dxf | yes |
| fraction-coordinates | view 1', snap off: line (0.375,-0.75)-(13,5.875), as clicked | line-base | dxf | yes |
| many-lines | 256 lines 120 long in 8 columns (copy and paste) | - | dxf | yes |
| everything | room of four walls with door and window, line, rectangle, circle, red arc, text, dimension, filled triangle, our table symbol (14 records) | - | dxf, wmf, csv, txt | yes |

## Not here

- The 1992 version (`.FPW`): only the line and wall in `../` exist. It was not installed for this set.
- Other wall, floor, area, wire and railing styles; railings on stairs; Options boxes (heights, colours of building objects).
- Line colour and style of building objects changed one at a time; reference points; printing (`../LEVELS.PS` covers it).
- The program has no 3D, ellipse rotation, spline, or hatch other than the fill styles.
