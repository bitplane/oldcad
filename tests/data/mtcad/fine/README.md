# Dairy boot-wash vestibule in MTcad 2.22

Drawn from a blank sheet in M. Takeuchi’s MTcad 2.22 for the filmed tutorial. The sheet is A4 landscape at 1:20. Drawing coordinates are in whole millimeters.

The outside wall measures 4350 × 3150 mm, with 150 mm walls around a 4200 × 3000 mm centerline rectangle. A 150 mm partition divides the boot wash from the washroom. The 900 mm yard door opens into the boot wash and the 800 mm partition door opens into the washroom.

The cyan trough is 900 × 500 mm with a rim inset 50 mm. Its first position crosses the yard door swing. In the saved plan it sits 650 mm farther down the drawing, from (900, 1050) to (1800, 1550). The 100 mm dimension measures from its top edge to the level of the lower yard jamb, along the wall. The four yellow dimensions are 900, 800, 100 and 4350. The four labels are DAIRY BOOT WASH, BOOT WASH, WASHROOM and TROUGH.

| File | Contents and check |
| --- | --- |
| bootwash.dra | Native drawing with embedded thumbnail. Reopened in MTcad. |
| bootwash.dxf | MTcad's DXF export. Linework and text are visible after import back into MTcad. The door and dimension groups are flattened on export. |
| bootwash.par | Full drawing as a reusable part. Its insertion point is the lower-left outside wall corner, (525, 625). Placed at that point in a blank drawing. |
| bootwash.plw | One-pen HP-GL plot with a 297 × 210 mm A4 window. Plot preview renders the strokes, arcs and text positions with a substitute font. |

Trial position and moved trough are screen captures during the take before dimensions and lettering.

## Small drawings for the reader (MTcad 2.22, by M. Takeuchi)

A4 lying down, mm, precision 1, 1:100 and line type 1 unless said. Numbers are real mm, y up.
"Frame" is the program's sheet frame from 0,0 to 29700,21000 (to 14850,10500 at 1:50), red (4) unless said.
"Base" is the frame and a red line 10000,1000 to 12000,1000.
`screen/NAME.png` is each drawing as reopened after a restart. `.dxf` and `.plw` (HP-GL, the program's standard settings,
whole sheet) were made by the program for `ovsame part30 txarc txprint lkfit lkrtfit`.
`s100.dra`, `s50.dra` and `wedge.par` are copies of our earlier drawings, needed here: `s100` and `s50` each have a cyan line
1000,500 to 3000,1500, a circle 2000,3000 radius 500 and "Ab" at 4000,1000 (200 x 300), at 1:100 and 1:50.
`wedge.par` is a triangle 0,0 2000,0 0,1000 with a circle 600,350 radius 300.

| File | What is in it |
|---|---|
| ovsame | Base, with `s100` as overlay 1 (shown, snap on, offset 0,0) |
| ovs50 | The same with `s50`. It appears the same size |
| ovoff | `ovsame` with offset 5000,4000 |
| ovtwo | `s100` as overlay 1 at 0,0 and `s50` as overlay 2 at 10000,4000 |
| part1 | Frame, and `wedge.par` placed at 10000,5000, scale 1, angle 0 |
| part2 | Scale 2 |
| part30 | Turned 30 degrees |
| partlr | Mirrored left to right |
| partcol | With the current colour, red. The others keep white |
| part50 | `part1` in a 1:50 drawing |
| partfit | `part50` with the scale fitted: half size |
| txreal | 1:50, frame white. "Ab" at 10000,5000, typed as 300 x 450 real size, white |
| txprint | The same, typed as 3 x 4.5 mm "as printed". Same header and records as `txreal`. `screen/txprint-print-mode.png` shows it with that setting on: half size |
| wide1 | Frame white. "Ab平面" 500 x 500 at 10000,5000 with 全角=半角幅 on |
| wide0 | The same with it off. Same header and records as `wide1`; `screen/wide0-setting-off.png` is how it looked before the restart |
| txarc | Frame, arc and texts cyan. Arc centre 15000,8000 radius 5000, 0 to 180 degrees. A straight "AbCdEf" at 10000,10500 and "AbCdEf" along the arc from near its top, clockwise, one text a letter. Letters 500 x 700 |
| col8 | Frame and a line 5000,5000 to 20000,5000, all colour 8, which was set to 128,255,255 at the time |
| lkfit | Base, with `s50` linked at 5000,5000, typed scale 1.5, scale fitted (x 2) |
| lknofit | The same with the fitting off. After a restart the program fits it again: `screen/lknofit-as-placed.png` is before, `screen/lknofit.png` after |
| lkpath | Base, with `sub\s100.dra` linked at 5000,5000. Stored as `c:\d\sub\s100`. The file there is a copy of `s100` |
| lklong | The same from `sub\longer\`: the path takes two text records |
| lkbase6 | Base, red marks (radius 150) at x 5000, 14000, 23000 and y 6000, 15000. `s100` linked at each, held at: middle bottom, middle top, right bottom (lower row), left middle, right middle, right top (upper row) |
| lkrtsc | Base, mark at 15000,12000. `s100` held there by its right top, scale 2 x 0.5 |
| lkrtfit | The same place and base point: `s50`, scale 1.5, fitted, turned 30 degrees |

The linked and overlaid files must be beside the drawing (`lkpath` and `lklong` look for their full paths).
