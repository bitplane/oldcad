# Written by oldcad, and opened in Easymodel 2.1

The program opened each `.emd`, and saved it again with the same bytes. The `.png` is the bitmap that it saved of its front view.

| File | Contents | faces/objects |
|---|---|---|
| flat | a blue area with a hole, a disc, a wide line, a green square, a dashed line and a text, all at different heights where they cover each other | 293/6 |
| wagon | `tests/data/draftchoice/wagon.dch`, 30 times bigger | 3006/96 |
| textures | four boxes: `QUARTERS.BMP` on all sides, the same two times across and three times up, the same again, and a plain one. We made the picture | 48/4 |

The front view of `textures` was looked at on the screen, and has no `.png`.

What was seen in the front view: a face only covers one that's drawn before it if its z is higher when both are cut down to a
whole number. If they're the same, the one that comes first in the file is on top.
