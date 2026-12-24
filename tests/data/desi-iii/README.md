# DESI-III test drawings

We drew all of these for these tests in DESI-III 6.03, and `OLD572` in 5.72, with typed positions. DESI-III is a CAD program for DOS that ran in DOSBox-X. The program saved every one of them. There are no names of people or paths in them.

- `NAME.DIN`: the program's own binary form. It's `DESI-III-BIN-V08`, and V07 for `OLD572`.
- `NAME.ASC`: its text export of the same drawing, `DESI-III-ASC-V08`, and V06 for `OLD572`.
- `plots/NAME.PLT`: the program's plot to a file, as references for shapes. It's HPGL with 40 units to the millimetre and 0,0 at the bottom left of the sheet. Wide lines are made of several strokes. The sheet of `UNITS` is upright, so its plot is turned: across is 420 - y and up is x. Only its layer 2 was plotted.
- `screen/NAME.png`: what the program shows, for two drawings. X is at 2.5 + 1.535 x pixels across, and Y at 686.5 - 1.535 y down. The thin grey cross is the pointer.
- `list.md`: everything that is in each drawing, with its numbers.

`WHEEL2` is a whole drawing, a cart wheel. The others show one kind of thing each.

## Don't trust everything in the text files

- **The layers are wrong.** Version 6.03 writes the number of the drawing where the layer belongs. Take the layers from the `.DIN`.
- The dates are `******`, as years after 1999 don't fit.
- Marks for the beginning and end of a chain are missing.
- The sector of an ellipse has the number and name of a segment, 11 `ESEG`.

## Units

The files hold millimetres on the paper, from the bottom left corner of the sheet: origin + typed number x unit x scale. Only `UNITS` has another unit, scale and origin. Everything else is 1 mm, 1/1 and 0,0.

## What's left out

There's no empty drawing, since the program doesn't store one. There are no irregular polygons, chamfers or bevels, as each of them ends the program, and none with line pattern 9, which hangs it.
