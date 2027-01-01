# A drawing that oldcad wrote

`ALL.DIN` is made by `one_of_each` in `tests/desi/test_write.py`. DESI-III 6.03 imported it into an empty database and exported it again, and this is the file that it saved. It numbered the objects again and filled in the date and some of its own settings in the header. Everything else in all 212 objects is as we wrote it. `ALL.PLT` is its plot of the drawing.

Sheet A3, with 1 mm to the unit. Lines are white and fills red, and hatching has lines 4 apart unless it says otherwise.

| Row | From the left |
|---|---|
| bottom, y 20 | rectangles of 60 x 40 at x 20, 100, 180 and 260: hatched at 0 degrees, at 90, at 45 and 135, and at 30 with lines 6 apart and no edge |
| y 110 | hatched at 45 degrees: a circle of radius 25, an ellipse of 30 x 15 turned by 0.4 radians, and a circle of 50 straight lines. The same of 50 lines, filled solid, without an edge |
| y 180 | filled solid: a circle, an ellipse, a polygon with 12 corners, and a rectangle of 60 x 40 without an edge |
| y 230 | a wave of 340 points, which takes 22 curves |

The program doesn't fill closed curves in a plot, so areas are between an area's start and end instead. It only imports the first drawing of a file, and stops at the second with "INVALID CLASS NAME !". It did that with its own files too.
