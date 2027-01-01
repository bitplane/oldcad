# Drawings that oldcad wrote

oldcad made these. CAD Vantage 1.00 opened them in Windows 3.1 and saved them again, and these are the files that it saved. It changed nothing in them but the right edge of the view, which depends on its window. `screen/NAME.png` is its drawing area (527x397, with the pointer as a cross in the middle).

| File | What |
|---|---|
| `ALL` | everything that the writer can make from a general drawing: the line types, widths, arcs, an ellipse and a curve as lines, two filled areas, dots, a point, 11 fonts, 3 angles and 3 alignments. `one_of_each` in `tests/cadvantage/test_write.py` has the numbers |
| `COMPASS2` | `compass.dwg` with red letters, one mark of the dial swapped for a blue line, and a round point added |
| `LINES` | `ABC` in Roman, Modern and Script at 9 angles, each on a red line |
| `TURNED1`, `TURNED2` | `ABC` in Windows' Roman font with an angle and an orientation, each with its place marked by a red x |

The angles and orientations, from the top left, five to a row:

- `TURNED1`: 0 and 60, 0 and 90, 0 and 180, 0 and 270, 0 and 300; 60 and 0, 90 and 0, 135 and 0, 180 and 0, 270 and 0; 44 and 0, 46 and 0, 0 and 44, 0 and 46, 0 and 134.
- `TURNED2`: 30 and 30, 30 and 60, 90 and 90, 90 and 180, 180 and 90; 90 and 270, 270 and 90, 45 and 45, 20 and 20, 60 and 330; 180 and 180, 100 and 0, 10 and 80, 0 and 314, 0 and 316.

Windows adds the two angles, takes the nearest quarter of a circle (45 goes up), and turns each letter back by that much from the line that it's on. So an angle of 90 alone gives upright letters that climb. An orientation that cancels the angle keeps the letters on their line.
