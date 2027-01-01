# LayOut: one of each (fine test set)

LayOut 4.0 and 3.0 (DOS area planning, by Martin L. Waldman of San Antonio, Texas; distributed as shareware by Software Co-op). Made in the programs by us on 1 January 2027, in DOSBox-X. Every size and position was typed on the keyboard, except `mouse-*`, made in mouse mode with the arrow keys. Made by claude-sonnet.

- 69 `.LY4` (4.0) and 7 `.LY3` (3.0) plans. The two formats are laid out the same.
- `NAME.CSV` beside a plan is the program's own export of it (all but the two untouched new plans).
- Each plan was opened again after the emulator was restarted, alone in its folder. Opening and leaving changed none of the files. `pictures/NAME.png` is the drawing screen then; `-menu` is the menu screen that shows what a drawing cannot (names, items, columns, titles, doors and windows); `-sheets` the sheet list; `-sheet-last` the drawing of the last sheet. The clock on the menu screens is the time of reopening.
- `print-*.prn` are printouts captured from LPT1 (dot matrix: Epson ESC/P; laser: HP PCL; inventory: text). Their PNGs are our own rendering by `notes/tools/prn2png.py`, not a real printer's.
- Units are inches unless said. Positions are "right of, down from" the top left corner.
- "Pair" names the file it was made from, by opening a copy and making the one change.
- Pictures can look alike where the difference is not visible on the drawing (printer, inventory, titles, names: a plan draws block letters, not names). Use the `-menu` picture.

## Empty plans and the room

| File | What is in it | Pair: what differs | Picture |
|---|---|---|---|
| `new-plan.LY4` | A plan just created and left at once: no title, sheet "New sheet added", 0 x 0, video and printer never set |  | drawing, menu |
| `room.LY4` | Title "Fine set", sheet "Base", video 640x480, 200 x 150 inches, Full, ticks 12, walls. Nothing in it. **The base for most pairs** | new-plan: titles, video, size | drawing |

## Blocks

| File | What is in it | Pair: what differs | Picture |
|---|---|---|---|
| `block.LY4` | Block A "Box", 60 x 30 at 20,20, 0 degrees. **Base for the block pairs** | room + block A | drawing, menu |
| `block-rot30.LY4` | Rotation 30 degrees | block: angle | drawing, menu |
| `block-rot45.LY4` | Rotation 45 degrees | block: angle | drawing, menu |
| `block-rot60.LY4` | Rotation 60 degrees | block: angle | drawing, menu |
| `block-moved.LY4` | Position 100,80 | block: position | drawing, menu |
| `block-resized.LY4` | Size 30 x 60 | block: size | drawing, menu |
| `block-noname.LY4` | Name blanked | block: name | drawing, menu |
| `block-name-star.LY4` | Name "*Box" (hidden on paper, left out of the inventory) | block: name | drawing, menu |
| `block-name-14.LY4` | Name "Fourteen chars" (the longest) | block: name | drawing, menu |
| `block-name-accents.LY4` | Name é ü ñ ç Ä without spaces (cp437 82 81 A4 87 8E), typed with Alt codes | block: name | drawing, menu |
| `label-only.LY4` | Name "Just a label", position 20,20, no size: text on the plan | room + label | drawing, menu |
| `block-size-only.LY4` | Name "Box", size 60 x 30, never given a position: kept, not drawn, left out of the CSV | room + block | drawing, menu |
| `block-a-cleared.LY4` | two-blocks with block A cleared, then B's size typed again (without that the clear is not saved) | two-blocks: A gone | drawing, menu |
| `block-decimal-typed.LY4` | Size typed as "3.5" and "12.5": stored as 305 x 1205 | block: size | drawing, menu |
| `block-negative-typed.LY4` | Position typed as -10, -5: the minus signs are dropped, stored 10,5 | block: position | drawing, menu |
| `block-outside.LY4` | Position 250,180, beyond the 200 x 150 area | block: position | drawing, menu |
| `two-blocks.LY4` | A as above and B "Shelf" 40 x 12 at 120,20 | block + B | drawing, menu |
| `overlap-big-first.LY4` | A "Big" 80 x 60 at 40,40, B "Small" 20 x 10 at 60,60 inside it |  | drawing, menu |
| `overlap-small-first.LY4` | The same two boxes with the letters the other way round (draw order) | overlap-big-first: order | drawing, menu |
| `mouse-moved.LY4` | A moved in mouse mode by 30 arrow presses right and 20 down: at 50,40 | block: position | drawing, menu |
| `mouse-drawn.LY4` | B drawn in mouse mode: 40 x 30 at 135,112, turned with Tab to 30 degrees, no name | block + B | drawing, menu |
| `blocks-26.LY4` | Blocks A to Z, "Item A".."Item Z", sizes (16+c) x (12+r) at (6+27c),(10+34r), seven to a row | room | drawing, menu |

## Doors and windows

| File | What is in it | Pair: what differs | Picture |
|---|---|---|---|
| `door-top.LY4` | Door 1, top wall, at 30, size 36 | room + door | drawing, menu |
| `door-bottom.LY4` | Door 1, bottom wall | door-top: wall | drawing, menu |
| `door-left.LY4` | Door 1, left wall | door-top: wall | drawing, menu |
| `door-right.LY4` | Door 1, right wall | door-top: wall | drawing, menu |
| `door-number-6.LY4` | The same door entered as door 6 | door-top: slot | drawing, menu |
| `door-whole-wall.LY4` | Door at 0, size 200: takes out the whole top wall | door-top | drawing, menu |
| `door-overrun.LY4` | Door at 180, size 60, running past the corner: accepted as typed | door-top | drawing, menu |
| `door-top-cleared.LY4` | door-top with the door cleared, then interval 12 typed again. **Sheet name has lost its first letter** (byte 0) | room: sheet name byte | drawing, menu |
| `window-top.LY4` | Window 1, top wall, at 40, size 48 | room + window | drawing, menu |
| `window-bottom.LY4` | Window 1, bottom | window-top: wall | drawing, menu |
| `window-left.LY4` | Window 1, left | window-top: wall | drawing, menu |
| `window-right.LY4` | Window 1, right | window-top: wall | drawing, menu |
| `door-window-overlap.LY4` | Door 1 top 30/36 and window 1 top 50/48, overlapping |  | drawing, menu |
| `openings-12.LY4` | All six doors and six windows, as door (wall position size): 1 top 10 20, 2 right 20 30, 3 bottom 100 24, 4 left 100 30, 5 top 150 20, 6 bottom 20 24; windows 1 left 20 48, 2 top 90 40, 3 right 70 40, 4 bottom 140 30, 5 right 120 20, 6 bottom 60 24 |  | drawing, menu |
| `openings-edges.LY4` | openings-12 with border Edges (openings stored, not drawn) | openings-12: border | drawing, menu |
| `openings-noborder.LY4` | openings-12 with border none | openings-12: border | drawing, menu |

## Sheet frame

| File | What is in it | Pair: what differs | Picture |
|---|---|---|---|
| `index-grid.LY4` | Grid lines | room: index type | drawing, menu |
| `index-none.LY4` | Index not drawn | room: index type | drawing, menu |
| `index-ticks-chosen.LY4` | index-grid set back to tick marks from the menu: index byte is 1, not 0 | room: index byte | drawing, menu |
| `interval-24.LY4` | Index interval 24 | room: interval | drawing, menu |
| `units-cm.LY4` | Units "cm" | room: units | drawing, menu |
| `units-8-chars.LY4` | Units "furlongs" (the longest) | room: units | drawing, menu |
| `size-max-full.LY4` | 264 x 228, the largest at Full size | room: size | drawing, menu |
| `small-full.LY4` | 60 x 40 with A "Box" 20 x 10 at 5,5, Full. **Base for the ratios** |  | drawing, menu |
| `small-double.LY4` | Ratio Double | small-full: ratio | drawing |
| `small-quad.LY4` | Ratio Quad | small-full: ratio | drawing |
| `small-half.LY4` | Ratio Half | small-full: ratio | drawing |
| `small-quarter.LY4` | Ratio Quarter | small-full: ratio | drawing |
| `ratio-double-too-big.LY4` | block (200 x 150) changed to Double, too large for it: accepted | block: ratio | drawing, menu |

## Titles, printer, video, sheets

| File | What is in it | Pair: what differs | Picture |
|---|---|---|---|
| `title-30-chars.LY4` | Plan title "Thirty characters of plan name" | room: title | drawing, menu |
| `sheetname-20-chars.LY4` | Sheet name "Twenty character one" | room: sheet name | drawing, menu |
| `printer-dot-chosen.LY4` | Dot matrix chosen from the menu: byte 110 = 1 | room: printer byte | drawing, menu |
| `printer-laser.LY4` | Laser | room: printer byte | drawing, menu |
| `video-640x200.LY4` | Video 640 x 200 | room: video byte | drawing, menu |
| `two-sheets-copy.LY4` | Sheet 2 is a copy of sheet 1 ("COPY of Sheet #  1") | block + sheet | drawing, sheets, sheet-last |
| `two-sheets-blank.LY4` | Sheet 2 added empty ("New sheet added", 0 x 0) | block + sheet | drawing, sheets, sheet-last |
| `sheets-26-blocks-676.LY4` | blocks-26 copied to 26 sheets: 676 blocks, 63,776 bytes | blocks-26: sheets | drawing, sheets, sheet-last |

## Inventory

| File | What is in it | Pair: what differs | Picture |
|---|---|---|---|
| `columns.LY4` | Column 1 "Material" 12 C, column 2 "Cost" 10 N (the program cut column 6 to 10) | block: column definitions | drawing, menu |
| `inv-text.LY4` | A item 1 "Oak" | columns: item | drawing, menu |
| `inv-number.LY4` | A item 2 125.50 | columns: item | drawing, menu |
| `inv-number-negative.LY4` | Item 2 -42.5 | inv-number | drawing, menu |
| `inv-number-large.LY4` | Item 2 1234567.89 (fills the column) | inv-number | drawing, menu |
| `inv-number-small.LY4` | Item 2 0.001 | inv-number | drawing, menu |
| `inv-six-items.LY4` | Oak, 125, Red, Study, 1988, Good | columns: six items | drawing, menu |
| `everything.LY4` | "Everything plan", 2 sheets. Sheet "All of it": grid 24, doors top 30/36 and right 40/60, windows top 90/48 and left 50/36, blocks A-F (45, 30, 60 degrees, a *wall, a label, items). Sheet 2 is a copy with Edges, Half, cm |  | drawing, menu, sheets, sheet-last |

## Version 3.0 (.LY3)

| File | What is in it | Pair: what differs | Picture |
|---|---|---|---|
| `v30-new-plan.LY3` | New plan in 3.0: the same bytes as new-plan.LY4 | new-plan: program version | drawing, menu |
| `v30-room.LY3` | "Fine set 3.0", sheet "Base", 200 x 150 | v30-new-plan | drawing |
| `v30-block.LY3` | A "Box" 60 x 30 at 20,20 | v30-room + block | drawing, menu |
| `v30-block-rot45.LY3` | 45 degrees | v30-block: angle | drawing, menu |
| `v30-door-window.LY3` | Door 1 top 30/36, window 1 left 40/48. **3.0 zeroed the first letter of the sheet name** | v30-room + openings | drawing, menu |
| `v30-columns-items.LY3` | Columns Material 12 C, Cost 10 N; A items Oak, 125.50 | v30-block: columns | drawing, menu |
| `v30-everything.LY3` | Door, window, grid 24, A, B (30 degrees), *Wall, label |  | drawing, menu |

## Printouts
| File | Of |
|---|---|
| `print-block-sheet.prn` | block, dot matrix |
| `print-block-rot45-sheet.prn` | block-rot45 |
| `print-openings-12-sheet.prn` | openings-12 |
| `print-block-name-accents-sheet.prn` | block-name-accents |
| `print-everything-sheet.prn`, `print-everything-laser.prn` | everything, sheet 1, dot matrix and laser |
| `print-everything-inventory.prn`, `print-inv-six-items-inventory.prn` | the inventory prints |

## Not here, and why
- LayOut has only rectangles (blocks, doors, windows): no lines, circles, arcs, text sizes, colours, line styles, layers, symbols or 3D, so none of the brief's drawings for those.
- Not published because they are byte for byte the same as another file: "block with A cleared and nothing else" and "rotation typed as 0" (both equal `block`: a clear on its own is not saved, and 0 degrees is what the block already had), "door cleared and nothing else" (equals `door-top`), a second door clear and a window clear (both equal `door-top-cleared`).
- A deleted block, door or window leaves no trace in the file.
- The 4.0 conversion of `.LY3` files is a rename only (see the guide), so there are no converted copies.

## What the reader can't read
Nothing in this set: `notes/tools/ly4.py` reads all 76 plans, and its numbers were compared by script with the ones typed, and with the program's `.CSV`.

## Findings
- Clearing a block, door or window is not saved unless something else is changed too.
- 4.0 zeroes the first letter of the sheet name when a door or window is cleared; 3.0 does it when one is added.
- Minus signs typed for sizes and positions are dropped.
