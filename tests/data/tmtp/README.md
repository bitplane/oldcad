# Test drawings: Tau Meta Tau Physica (tmtp), snapshot 329b8cc

tmtp by Susan Spencer and Steve Conklin (2010-2012). Its output is SVG; its input is a Python design
and a JSON measurement file. Designs and measurements here are our own; the measurements are round
numbers of no real person. Made with the unchanged package (PyPy 2.7, pysvg 0.2.1, styles `tmtp_styles.json`
of the package). Each `.png` is the SVG rendered afresh by rsvg-convert, 500 px wide.

## Input

- `box_panel.py`: one piece "A": rectangle hip/4 wide and `length` long, a dart in the top edge
  (`dart_width` x `dart_length`, at mid width), a 5 mm V notch pointing out half way down the right side,
  a curved hem (one cubic, control points 4 cm below), grain line with arrows, corner and control points,
  title block and test grid.
- `style_sheet.py`: one piece "S": a 15 cm line in each of 13 line styles, then five lines with the
  markers Arrow2M, DotM, SquareM, DiamondM, StopM at both ends; each labelled.
- `test-cm.json`: hip 100, length 40, dart_width 2, dart_length 10 (cm), customername "Test Figure",
  plus what the package's two designs need.
- `test-cm-hip108.json`: the same with hip_circumference 108. `test-cm-length50.json`: length 50.
  `test-in.json`: the same numbers with measureunit "in".

## Output (design + measurements + option)

| File | Made from | What differs from `panel.svg` |
|---|---|---|
| `panel.svg` | box_panel, test-cm | (base: panel 25 x 40 cm) |
| `panel-hip108.svg` | box_panel, test-cm-hip108 | 27 cm wide |
| `panel-length50.svg` | box_panel, test-cm-length50 | 50 cm long |
| `panel-inch.svg` | box_panel, test-in | 25 x 40 in; notch still 5 mm and hem controls 4 cm (fixed in the design) |
| `panel-pattern-only.svg` | `--printgroups=pattern` | no points, title block or grid |
| `panel-reference-only.svg` | `--printgroups=reference` | only the points |
| `panel-tooltips.svg` | `--tooltips` | script link to `tmtp_mouse.js`, mouse handlers on points, hidden text |
| `panel-noinkscape.svg` | `--cfgoptions=noinkscape` | NOT well-formed XML (program bug), so no picture |
| `style-sheet.svg` | style_sheet, test-cm | |

The test grid is partly or wholly outside the page on narrow drawings: that is the program, not a fault of
the file. In most files the grid path appears five times over, also the program's doing.
