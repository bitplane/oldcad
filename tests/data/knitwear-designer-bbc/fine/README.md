# Knitwear Designer: one-of-each test drawings

Knitwear Designer (BBC Micro, Database Publications, 1987; the title screen says "by Kendall Down"), the only release we have (its listing says
"this version 11:13 - 2/6/87"). Made in b-em (BBC B, 1770 DFS) on 31 December 2026 with typed answers and counted arrow-key presses; the list
and every key is in `../../notes/tools/data-set/spec.py`, the driver is `drive.py` beside it.

- `NAME.pattern`: the program's own file (DFS `F.Pattern`, load address 0, exec &3FFFF), copied off the disc after
  the emulator was closed. Each was made on a fresh disc with no earlier PATTERN.
- `NAME.prn`: the printed knitting instructions of the same run for back, front and sleeve, the raw printer bytes (Epson codes). The program's
  only other output. The making-up text that follows was not printed.
- `pictures/NAME.png`: the file opened again with **Edit Pattern** in a fresh emulator, on a disc where it was the only saved pattern:
  back, front, sleeve. The program's own drawing, before editing.
- `points.txt`: every number in every file, in screen units and in cm or inches, as `knit_read.py` reads it.

The base raglan is: centimetres, 3 stitches and 4 rows per cm, chest 60, rib 5, underarm 25, neck 40, "/" pressed 6 times, wrist to shoulder 40.
The base Freehand piece is in the first `free-` row. In Freehand one arrow press is one stitch sideways or one row up or down (L, R, U, d);
each move starts at the previous point. Front editing starts on point 1; N goes to the next point.

The files here were checked against the program's BASIC listing: a model of its arithmetic and of its editor, fed the typed answers and key
presses, gives the same header and the same points (`check.py`).

| File | What is in it / what differs | Points back/front/sleeve | Picture | Opened again |
|---|---|---|---|---|
| raglan-base | the base: Raglan Jumper, cm, 3 sts and 4 rows, chest 60, rib 5, underarm 25, neck 40, "/" 6 times, wrist 40 | 7/8/7 pts | pictures/raglan-base.png | yes |
| raglan-sts4 | pair of raglan-base: 4 stitches per cm | 7/8/7 pts | pictures/raglan-sts4.png | yes |
| raglan-rows5 | pair of raglan-base: 5 rows per cm | 7/8/7 pts | pictures/raglan-rows5.png | yes |
| raglan-chest61 | pair of raglan-base: chest 61 | 7/8/7 pts | pictures/raglan-chest61.png | yes |
| raglan-chest90 | pair of raglan-base: chest 90 | 7/8/7 pts | pictures/raglan-chest90.png | yes |
| raglan-rib0 | pair of raglan-base: rib length 0 | 7/8/7 pts | pictures/raglan-rib0.png | yes |
| raglan-rib10 | pair of raglan-base: rib length 10 | 7/8/7 pts | pictures/raglan-rib10.png | yes |
| raglan-underarm28 | pair of raglan-base: length to underarm 28 | 7/8/7 pts | pictures/raglan-underarm28.png | yes |
| raglan-neck44 | pair of raglan-base: length to neck 44 | 7/8/7 pts | pictures/raglan-neck44.png | yes |
| raglan-neckline-flat | pair of raglan-base: no neckline keys (front neck straight) | 7/8/7 pts | pictures/raglan-neckline-flat.png | yes |
| raglan-neckline-deep | pair of raglan-base: "/" 12 times | 7/8/7 pts | pictures/raglan-neckline-deep.png | yes |
| raglan-neckline-up | pair of raglan-base: ":" 3 times (middle of neck raised) | 7/8/7 pts | pictures/raglan-neckline-up.png | yes |
| raglan-wrist45 | pair of raglan-base: wrist to shoulder 45 | 7/8/7 pts | pictures/raglan-wrist45.png | yes |
| raglan-fractions | pair of raglan-base: chest 60.5, rib 5.5, underarm 25.25, neck 40.75, wrist 40.5 | 7/8/7 pts | pictures/raglan-fractions.png | yes |
| raglan-inches | pair of raglan-base: inches: 7 sts and 9 rows per inch, chest 24, rib 2, underarm 10, neck 16, wrist 16 | 7/8/7 pts | pictures/raglan-inches.png | yes |
| raglan-tension-2 | pair of raglan-base: smallest tension and smallest chest: 2 sts, 2 rows, chest 21, rib 0, underarm 15, neck 30, wrist 20 | 7/8/7 pts | pictures/raglan-tension-2.png | yes |
| raglan-tension-15 | pair of raglan-base: finest tension: 15 sts, 15 rows, chest 21, rib 2, underarm 10, neck 16, wrist 15 | 7/8/7 pts | pictures/raglan-tension-15.png | yes |
| raglan-chest108 | pair of raglan-base: largest chest at 3 sts: chest 108, rib 8, underarm 50, neck 75, wrist 70 (taller than the screen) | 7/8/7 pts | pictures/raglan-chest108.png | yes |
| square-base | pair of raglan-base: Square Jumper instead of Raglan | 7/8/5 pts | pictures/square-base.png | yes |
| square-neckline-flat | pair of square-base: no neckline keys | 7/8/5 pts | pictures/square-neckline-flat.png | yes |
| square-chest90 | pair of square-base: chest 90 | 7/8/5 pts | pictures/square-chest90.png | yes |
| drop-base | pair of raglan-base: Drop Shoulder instead of Raglan | 11/12/11 pts | pictures/drop-base.png | yes |
| drop-neckline-up | pair of drop-base: ":" 3 times | 11/12/11 pts | pictures/drop-neckline-up.png | yes |
| drop-chest90 | pair of drop-base: chest 90 | 11/12/11 pts | pictures/drop-chest90.png | yes |
| raglan-abandoned | pair of raglan-base: left with CTRL+BREAK at the neckline question, before the file was closed | no data | pictures/raglan-abandoned.png | no: "Type mismatch at line 2830" (that is the picture) |
| free-base | the base: Freehand, cm, 3 sts and 4 rows, mirrored; back = base L20, rib U8, side U32, armhole R4 U20, top R16; front unedited; sleeve = L8, U8, L6 U32, R4 U8, R10 | 6/7/6 pts | pictures/free-base.png | yes |
| free-tension | pair of free-base: 5 stitches and 7 rows per cm, the same key presses | 6/7/6 pts | pictures/free-tension.png | yes |
| free-inches | pair of free-base: inches, 6 sts and 8 rows per inch, the same key presses | 6/7/6 pts | pictures/free-inches.png | yes |
| free-side-slant | pair of free-base: back side point R4 U32 in place of U32 (waist taken in), armhole R0 U20 | 6/7/6 pts | pictures/free-side-slant.png | yes |
| free-front-vneck | pair of free-base: front edit: N 5 times, then down 12 (the centre neck point) | 6/7/6 pts | pictures/free-front-vneck.png | yes |
| free-front-move | pair of free-base: front edit: N twice, then right 4 (point 3) | 6/7/6 pts | pictures/free-front-move.png | yes |
| free-front-insert | pair of free-base: front edit: N 4 times, I, down 8 | 6/8/6 pts | pictures/free-front-insert.png | yes |
| free-front-delete | pair of free-base: front edit: N twice (point 3), D, RETURN | 6/6/6 pts | pictures/free-front-delete.png | yes |
| free-front-twice | pair of free-base: front edit twice (Finished? N): first as free-front-vneck, then N and left 2 on point 1 | 6/7/6 pts | pictures/free-front-twice.png | yes |
| free-back-edit | pair of free-base: back edit before Mirror: N twice, then right 4 (point 3) | 6/7/6 pts | pictures/free-back-edit.png | yes |
| free-curve | pair of free-base: armhole of 6 points: R2 U2, R1 U2, R1 U3, U4, U5, L1 U4; top R17 | 11/12/6 pts | pictures/free-curve.png | yes |
| free-same-point | pair of free-base: RETURN pressed again without moving after the side point (two equal points) | 7/8/6 pts | pictures/free-same-point.png | yes |
| free-past-centre | pair of free-base: top point R24, 8 stitches past the centre line | 6/7/6 pts | pictures/free-past-centre.png | yes |
| free-nomirror | pair of free-base: back not mirrored: after the top, R12, R8 d20, d32, d8 typed by hand (asymmetric) | 10/11/6 pts | pictures/free-nomirror.png | yes |
| free-most-points | pair of free-base: back not mirrored with 21 points, the most that gets past Edit for front (one more gives Subscript at line 100) | 21/22/6 pts | pictures/free-most-points.png | yes |
| free-large | pair of free-base: large piece: back L75, U24, U120, R10 U60, R65 | 6/7/6 pts | pictures/free-large.png | yes |
| free-small | pair of free-base: smallest tried: back and sleeve L4, U4, U8, R1 U4, R3 | 6/7/6 pts | pictures/free-small.png | yes |
| free-sleeve-bell | pair of free-base: sleeve side point R4 U32 in place of L6 U32 (narrowing), armhole L2 U8, top R14 | 6/7/6 pts | pictures/free-sleeve-bell.png | yes |

## Things these show

- The chest size is kept in an integer variable: `raglan-fractions` types chest 60.5 and the body is that of chest 60 (the other lengths keep
  their fractions).
- `raglan-neckline-up` differs from `raglan-neckline-flat` in the file, but their printed instructions are byte for byte the same: the
  instructions stop at the height of the neck point.
- In the editor **D then RETURN removes the point after the one you were on** (`free-front-delete`: point 3 stays, point 4 goes).
- A design left before the end (`raglan-abandoned`) leaves a 16384-byte file of zeros under the name PATTERN.
- Front pieces are stored mirrored (to the right of the centre line) and, in Freehand, with one extra point 2 stitches inside the last but one.

- An unmirrored Freehand back with 22 points (the program's "No room" limit) stops at Edit for front with "Subscript at line 100" and leaves no
  pattern; `free-most-points` has 21, the most that goes through.
- After **Finished? N** in the front edit, the editor comes up twice (RETURN, RETURN) before the question is asked again.
- Pictures that look alike for a reason: `free-past-centre` looks like `free-base` because the part past the centre line lies under its own
  mirror image; `free-same-point` because a line of no length shows nothing; a style's back looks the same whatever the neckline, and the front
  and back of an unedited Freehand piece are mirror images. The files differ.
- Edit Pattern puts the centre line where it likes: wide pieces (`raglan-tension-15`) run off the right, tall ones (`raglan-chest108`) off the top.
- `free-back-edit` and `free-side-slant` are byte for byte the same: a point moved in the editor and a point put there to begin with cannot be
  told apart (no history is stored).
- `drop-chest90`: the sleeve head crosses over itself. That is the program's own arithmetic for a chest large beside the wrist length.

## Not here, and why

- The program has no curves, text, colours, styles or layers: a file is three outlines, the unit and the tension.
- **Edit Pattern does not save**, so there is no "edited and saved again" file. The edits here are those made while designing.
- Save? N writes nothing. A second design replaces PATTERN; keeping one is done outside the program with `*RENAME` (same bytes).
- No other format: the file is 17 bytes of header and, for each of three pieces, 15 bytes and 10 a point.
