# Home Designer 2.4 test drawings

Drawings made in the program (by James R. Kendall, supplied by BRIWALL), saved to a 1541 or 1571 disk and copied off with c1541. SEQ files; format in `../notes/format.md`. No names or paths inside.

| File | What is in it | Picture |
|---|---|---|
| `first.seq` | two lines and a box, layer 1 (the first drawing of the guide) | `first.png`: reopened after a restart |
| `vline.seq` | one vertical line (INSERT LIN VER). | `vline.png`: reopened after a restart |
| `box.seq` | one box (INSERT BOX), kept as a four-sided circle record. | `box.png`: reopened after a restart |
| `arc.seq` | one arc (INSERT ARC): anticlockwise from the first to the third picked point. | `arc.png`: the screen before saving (reopening not confirmed) |
| `layer2.seq` | one line on layer 1 and one on layer 2. | `layer2.png`: the screen before saving (reopening not confirmed) |
| `moved.seq` | one line moved down with TRANSLATE. | `moved.png`: the screen before saving (reopening not confirmed) |
| `rotated.seq` | one line turned 90 degrees with ROTATE 90 about its start. | `rotated.png`: the screen before saving (reopening not confirmed) |
| `mirrored.seq` | one slanted line mirrored with MIRROR about a vertical axis. | `mirrored.png`: the screen before saving (reopening not confirmed) |
| `circle.seq` | an arc of about 353 degrees, the nearest to a circle. | `circle.png`: the screen before saving (reopening not confirmed) |


## Earlier drawings

| `line.seq` | one line on layer 1, (3.555, 12.444) to (12.533, 12.444) |
| `line2.seq` | one sloping line on layer 1, (3.733, 12.444) to (11.999, 3.555); compare `line.seq` |
| `hor.seq` | one line made with `INS LIN HOR`, (3.644, 12.222) to (12.355, 12.222) |
| `horlen.seq` | one line made with `INS LIN HOR LEN 5`, (3.555, 12.444) to (8.555, 12.444): 5 feet; compare `hor.seq` |
| `text-tmerg.seq` | not a drawing: the library file `XFER` written by the program's `TMERG` from two lines, `OLDCAD TEST` and `SECOND LINE 123` (letters .1", spacing .15"). No picture. |

## The film's drawing

| File | What is in it | Picture |
|---|---|---|
| `privy.seq` | a privy front on, layer 1: 6 lines (ground 16 ft, two walls 8 ft with `INS LIN VER LEN 8` and `TRA COPY`, plate, two rafters 5.515 ft, the second copied and mirrored), 3 boxes (door 3 x 6 ft, two hinges) and 2 arcs with the same ends (a crescent moon). Note: the door's record has `a` for its half height and `b` for its half width, unlike the hinges. | `privy.png`: loaded with `LOA` after a reset |
