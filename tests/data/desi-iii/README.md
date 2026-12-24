# DESI-III test drawings

We drew all of these for these tests in DESI-III 6.03, and `OLD572` in 5.72, with typed positions. DESI-III is a CAD program for DOS that ran in DOSBox-X. The program saved every one of them. There are no names of people or paths in them.

- `NAME.DIN`: the program's own binary form. It's `DESI-III-BIN-V08`, and V07 for `OLD572`.
- `NAME.ASC`: its text export of the same drawing, `DESI-III-ASC-V08`, and V06 for `OLD572`.
- `plots/NAME.PLT`: the program's plot to a file, as references for shapes. It's HPGL with 40 units to the millimetre and 0,0 at the bottom left of the sheet. Wide lines are made of several strokes. The sheet of `UNITS` is upright, so its plot is turned: across is 420 - y and up is x. Only its layer 2 was plotted.
- `screen/NAME.png`: what the program shows, for three drawings. In `PLACED` and `TEXTS`, X is at 2.5 + 1.535 x pixels across, and Y at 686.5 - 1.535 y down. In `WINDOW` it's 1.9 + 1.530 x and 682.7 - 1.530 y. The thin grey cross is the pointer, and the yellow label at the edge of `WINDOW` is a button's name.
- `list.md`: everything that is in each drawing, with its numbers.

`WINDOW` and `WHEEL2` are whole drawings, a round window in coloured glass and a cart wheel. The others show one kind of thing each.

## The window

`WINDOW` is a drawing at a scale of 1:5, in inches, with a moved origin, so it tests all three at once. It has 41 closed curves and 11 circles. All but two circles are filled, and most were made by turning copies round the middle. The dimensions, the texts and a petal by itself are on layer 2, called `SIZES`. `list.md` has the numbers.

Its `.DIN` was imported again and looked the same. The new export differed only in record numbers and dates. The `.ASC` can't be brought back in: importing the text form failed every time in 6.03.

**Its plot isn't complete.** The program plotted the fills of the circles, but left the closed curves empty. Use the screen picture for those. Both layers were marked for plotting.

## Solid fills

A fill with the distance "Full" is stored with a number, the width of its line less 0.05 mm:

| Width | Stored | Where |
|---|---|---|
| 0.25 | 0.2 | `WINDOW`, `HATCH` |
| 0.35 | 0.3 | `WINDOW` |
| 0.5 | 0.45 | `WINDOW`, `WHEEL2` |
| 0.7 | 0.65 | seen in a drawing that isn't kept here |
| 1.4 | 1.35 | the same |

The blue and green panes of `WINDOW` have a distance of 0.5 instead, with widths 1.4 and 0.7. "Full" leaves stripes on the screen with those widths, and 0.5 doesn't.

## Don't trust everything in the text files

- **The layers are wrong.** Version 6.03 writes the number of the drawing where the layer belongs. Take the layers from the `.DIN`.
- The dates are `******`, as years after 1999 don't fit.
- Marks for the beginning and end of a chain are missing.
- The sector of an ellipse has the number and name of a segment, 11 `ESEG`.

## Units

The files hold millimetres on the paper, from the bottom left corner of the sheet: origin + typed number x unit x scale. Only `UNITS` and `WINDOW` have another unit, scale and origin. Everything else is 1 mm, 1/1 and 0,0. In `WINDOW` the unit is 25.4 mm, the scale 0.2 and the origin 198.12,208.28, so an inch is 5.08 mm on the paper.

## What's left out

There's no empty drawing, since the program doesn't store one. There are no irregular polygons, chamfers or bevels, as each of them ends the program, and none with line pattern 9, which hangs it.
