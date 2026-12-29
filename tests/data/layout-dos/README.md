# LayOut test drawings

Made in the program by us, 29 December 2026. LayOut was written by Martin L. Waldman. Pictures show the file opened again after a restart.

## TESTPLAN.LY4 (4.0; 22160 bytes, 9 sheets)
Plan "Test Plan One", dot matrix, 640x480. Columns: 1 "Material" 12 C, 2 "Cost" 10 N, 3-5 untitled 11 C, 6 untitled 10 C.

Sheet 1 "Base" (`sheet1-base.png`): 200 x 150 inches, Full, ticks every 12, walls. Door 1 top, at 30, size 36. Window 1 left, at 40, size 48. Blocks: A "Desk" 60x30 at 20,20, Material Oak, Cost 125.50; B "Label only", no size, at 100,100; C "*Hidden wall" 100x4 at 0,90; D "Shelf" 40x12 at 120,20, 30 degrees. (Block H was filled by mistake and cleared again, so its rotation byte is 0, not a space.)

Sheets 2-7 are copies of sheet 1 with a new name and one change:
| Sheet | Change | Picture |
|---|---|---|
| 2 Edges | border Edges (door and window stored, not drawn) | sheet2-edges.png |
| 3 Grid36 | grid lines, interval 36 (two changes) | sheet3-grid36.png |
| 4 Half | ratio Half | sheet4-half.png |
| 5 Rot45 | block D at 45 degrees | sheet5-rot45.png |
| 6 Openings | doors: 2 right 20/30, 3 bottom 100/24, 4 left 100/30, 5 top 150/20, 6 bottom 20/24; windows: 2 top 90/40, 3 right 70/40, 4 bottom 140/30, 5 right 120/20, 6 bottom 60/24 (position/size) | sheet6-openings.png |
| 7 Mouse | block E, unnamed, 35x20 at 27,15, 30 degrees, placed in mouse mode | sheet7-mouse.png |

Sheet 8 "Cm quad" (`sheet8-cm-quad.png`): 60 x 40 cm, Quad, ticks 12, walls, A "Tile" 10x10 at 5,5.
Sheet 9 "Bare" (`sheet9-bare.png`): copy of sheet 8 with no border and no index.

`TESTPLAN.CSV`: the program's .CSV of all nine sheets.

## V3PLAN.LY3 (3.0; 2576 bytes, 1 sheet)
"Version 3 Plan", sheet "Base": 200 x 150 inches, Full, ticks 12, walls, door 1 top 30/36, window 1 left 40/48, A "Desk" 60x30 at 20,20 at 45 degrees. `v3plan-reopened-in-3.0.png`.

## Printouts
Captured from LPT1 while the plan had seven sheets; the PNGs are drawn from them by `notes/tools/prn2png.py` (our rendering, not a real printer's: text placement is close, not exact).
- `print-sheet7-dotmatrix.prn` (Epson ESC/P): sheet 7. The unnamed block E blanks part of the name "Desk".
- `print-sheet7-laser.prn` (HP PCL): the same sheet.
- `print-inventory-dotmatrix.prn`: the inventory of sheets 1-7.
