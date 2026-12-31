# Test drawings: one of each, Sierra LandDesigner 3D 7.0 (Sierra On-Line, 2000)
Made in Windows 98 SE (QEMU) by driving the program; `.3dl` is its only design format. Each picture in `pictures/` is the
file opened again after the program had been closed and started afresh (1024x768, 256 colours).

Positions are the screen pixels clicked, in Top view on the default 100' x 100' lot: the lot spans x 385..842, y 147..604,
so east = (x - 385) / 4.57 feet and south of the north edge = (y - 147) / 4.57 feet. The program has no typed positions.
Read a file with `../../notes/tools/read3dl.py`; the layout is in `../../notes/format.md`.

| file (.3dl) | what is in it | pair of, and what differs | picture | opened again |
|---|---|---|---|---|
| `empty` | New design, default 100' x 100' lot; only what the program puts there (camera, north compass) | - | png | yes |
| `lot-200x150` | Lot Wizard: width typed 200', depth 150' | empty: lot size | png | yes |
| `lot-30m-20m` | Lot Wizard: width typed 30m, depth 20m (stored in feet: 98.43 x 65.62) | empty: lot size typed in metres | png | yes |
| `fence` | Iron Fence, two segments (450,250)-(700,250)-(700,400); height 6' | empty | png | yes |
| `fence-height4` | Spec Sheet: Height typed 4' | fence: height | png | yes |
| `fence-raised2` | Spec Sheet: Height Above Ground typed 2' | fence: height above ground | png | yes |
| `fence-locked` | Spec Sheet: Lock Size & Location ticked | fence: lock flag | png | yes |
| `fence-moved` | Fence dragged by +50,+50 px (10.94' east and south) | fence: position | png | yes |
| `fence-deleted` | Fence selected, Delete key | fence: object gone (same size as empty) | png | yes |
| `fence-copied` | Ctrl+C, Ctrl+V (copy lands 1.5' east and south), then the original, listed first, dragged +200 px south | fence: two objects | png | yes |
| `fence-many` | Ctrl+C once, then Ctrl+V 100 times | fence: many objects | png | yes |
| `fence-picket` | The same two segments with the other metal fence (Iron Fence with Finial) | fence: library object | png | yes |
| `fence-single` | Iron Fence, Single Line tool, (450,300)-(700,300) | fence: one segment | png | yes |
| `wall` | Ashlar Stone Wall along the fence's two segments; height 3', depth 1' | fence: class BTWWallExt | png | yes |
| `patio-rect` | Brick patio, rectangle tool, dragged (450,250)-(600,400) | empty | png | yes |
| `patio-circle` | Same patio, circle tool, same drag | patio-rect: four Beziers | png | yes |
| `patio-polygon` | Same patio, polygon tool: (450,250) (650,250) (700,350) (600,450) (450,400) | patio-rect | png | yes |
| `patio-freeform` | Same patio, free form tool, the same five clicks | patio-polygon: five Beziers; the program draws the curve about 14 px (3') up and left of the clicks | png | yes |
| `patio-moved` | patio-rect dragged by +100,+100 px | patio-rect: position | png | yes |
| `patio-resized` | Corner handle dragged from (615,415) to (715,465): 32.8' square becomes 43.74' | patio-rect: size | png | yes |
| `patio-rotated` | Round handle dragged: turned 45 degrees | patio-rect: angle | png | yes |
| `patio-two` | A second patio (the grey paving of patio-setts) drawn (550,300)-(700,450), over the first | patio-rect: two areas, order | png | yes |
| `patio-setts` | The first patio of the toolbar (grey paving, library path .../Brick 2) instead of the third, same drag | patio-rect: material | png | yes |
| `deck` | Low Porch deck, rectangle (450,250)-(600,400) | patio-rect: class BTWDeck, height 8" | png | yes |
| `raised-bed` | Brick Sided Bed, same rectangle | patio-rect: raised bed, height 2' | png | yes |
| `road` | Site > Roads/Driveway: asphalt, rectangle (450,250)-(700,350) | empty | png | yes |
| `property-lines` | Lot Wizard 2 of 3: the second lot shape of the toolbar, placed by a click at (614,375) | empty | png | yes |
| `house` | House Wizard: square template (45' x 30', hip roof), left at step 4 | empty | png | yes |
| `mound` | Slope Wizard 2 of 2: the rounded mound (fourth shape), one click at (500,300); not drawn after placing while Slope Detail is unticked, but drawn when the file is opened again | empty | png | yes |
| `mound-shown` | The same with Visible Layers: Slope Detail ticked (same picture as mound) | mound: one layer bit | png | yes |
| `marker` | Site > Symbols: second utility marker line, (450,450)-(600,450), ended by a double-click | empty | png | yes |
| `diving-board` | Diving Board, one click at (500,350) | empty | png | yes |
| `diving-board-turned` | Round handle dragged: turned 90 degrees | diving-board: angle | png | yes |
| `wading-pool-offlot` | Childrens Wading Pool, placed east of the lot (beyond x = 100') | empty | png | yes |
| `plant` | Design > Plants > Annuals > Generic Shapes: Mounded Annual, click at (500,450) | empty (saved on the Plants tab) | png | yes |
| `plant-two` | A second Mounded Annual at (650,300) | plant: two records | png | yes |
| `plant-other` | The plant replaced by a Rounded Annual at the same place | plant: species | png | yes |
| `plant-moved` | Plant dragged from (500,450) to (600,500) | plant: position | png | yes |
| `plant-labels` | Visible Layers: Plant Labels ticked | plant: one layer bit | png | yes |
| `tape` | Ruler tool, (450,450)-(700,450): reads 54' 8" | empty | png | yes |
| `note` | Note: arrow point (500,300), label at (650,380), text TEST NOTE, Arial 8, black on yellow, border, arrowhead | empty | png | yes |
| `note-noarrow` | Show Arrowhead unticked (the leader line is not drawn either) | note: one flag | png | yes |
| `note-noborder` | Draw Border unticked | note: one flag | png | yes |
| `note-courier16` | Courier New, size 16 | note: font and size | png | yes |
| `note-bold-italic` | Font style Bold Italic | note: weight and italic | png | yes |
| `note-red` | Text colour Red | note: text colour | png | yes |
| `note-bg-green` | Background colour Green | note: background colour | png | yes |
| `note-multiline` | Three lines: FIRST LINE / second line / Third: 0123456789 | note: text with CR LF | png | yes |
| `note-long` | 315 characters on one line | note: long text | png | yes |
| `note-empty` | Text deleted: opened again, the object is drawn as a tape measure reading 37' 2" (its own length) | note: empty text (no text field) | png | yes |
| `note-accents` | Text pasted: Été à côté, façade naïve; Ångström 25° ±1 | note: cp1252 text | png | yes |
| `note-hidden` | Visible Layers: Your Notes unticked. Opened again the tick is off but the note is drawn all the same | note: one layer bit | png | yes |
| `everything` | house plus an iron fence (420,200)-(800,200)-(800,560), a patio (450,470)-(600,550) and a note from (300,500) labelled Notes at (420,560) | several kinds | png | yes |

Pictures that look the same: `empty` and `fence-deleted`; `fence`, `fence-height4`, `fence-raised2` and `fence-locked` (height
and lock do not show in Top view), and `fence-picket` (a finial fence looks like the iron fence from above); `mound` and
`mound-shown`. In `fence-many` the 100 copies lie on top of each other, 1.5' from the first.
## Not here
- Exports: the only others are a BMP of the 3D view and a tab-separated shopping list (see `../`); there is no DXF or plot file.
- Layers are only the six Visible Layers ticks; there are no line styles, widths, hatches, dimensions, symbols or blocks.
- Not made: irrigation and garden beds (see `../irrig.3dl`, `../garden.3dl`), slope tilt, north angle, grouping, material
  picker changes, metric display (a program option), own objects and materials, price and personal notes.
