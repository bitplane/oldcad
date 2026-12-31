# Using Knitwear Designer (BBC Micro, 1987)

[![The pattern of a raglan sweater](pictures/knitwear-designer-bbc.png)](https://youtu.be/wYaI2kAQ80o)

Knitwear Designer makes a sweater pattern from your measurements and tension. It draws the back, front and sleeve on a grid, writes the
knitting instructions for each (stitches to cast on, rows to work, increases and decreases) and can print them. It was published by
Database Publications in 1987; the title screen says "by Kendall Down". There is no help screen; what is said here comes from the
program's own BASIC listing and from running it.

There's a [film of drawing a raglan work sweater](https://youtu.be/wYaI2kAQ80o) in it.

## What you need and how to start

A BBC Micro Model B with a disc drive and the program disc. In an emulator (b-em, for example) pick a BBC B with a DFS disc interface
and put the disc image in drive 0.

The disc does not start by itself with SHIFT+BREAK. At the BASIC prompt type

    *EXEC !BOOT

This does the same as typing `*DIR F`, `PAGE=&1500`, `CHAIN"PATMENU"`. All the programs and saved patterns are in DFS directory `F`; `!BOOT`
itself is in `$`, so after `*DIR F` use the three commands instead. Leave the disc **write-enabled** if you want to save. Keep CAPS LOCK on.

ESCAPE is switched off in the menu. To leave the program press CTRL+BREAK.

## Main menu

First comes **Printouts?** (Y/N).

- **Y**: the program tests for a printer. With none it says "Printer absent", "Press any key". With one it asks **Epson type?**;
  Y sends the Epson code for elite (12 per inch) type.
- **N**: nothing is printed and you are not asked again until you return to this menu.

Then "Use cursor keys and <RETURN> to select": up and down arrows move the bar, RETURN chooses.

| Item | What it does |
|---|---|
| Raglan Jumper | pattern with sloping raglan seams |
| Square Jumper | straight body, straight-topped sleeve |
| Drop Shoulder | dropped shoulder with a shaped armhole |
| Freehand Style | you place the outline point by point |
| Edit Pattern | reload a saved pattern, change its shape, get new instructions |

The program text also has "Leave Knitting", but the menu shows only the five items above.

## First garment: a walk-through (Raglan, centimetres)

1. `*EXEC !BOOT`, answer **N** to Printouts, choose **Raglan Jumper**.
2. **Inches or centimetres? I/C**: press **C**.
3. **Number of stitches per cm?** type `3`, RETURN. **Number of rows per cm?** type `4`, RETURN. (Take these from your tension square.)
4. **Save? Y/N**: **Y** (the file is called PATTERN and replaces the last one).
5. **Chest size:** `100`. **Rib length:** `6`. **Length to underarm:** `40`. **Length to neck:** `62`. Press RETURN after each.
6. The back is drawn and its instructions start. **When the text stops with a full screen, press SHIFT** to see the next screenful
   (or hold SHIFT down to run through). At the end it says **Press <SPACE>**.
7. **Neckline:** "Use * and ? keys to draw neckline, <RETURN> to end". These are the keys marked `* :` and `? /`; no SHIFT is needed.
   `:` raises the middle of the front neckline by one row, `/` lowers it by one row. Press `/` nine times, then RETURN.
   Only lowering changes the instructions: a neckline raised with `:` is drawn and saved, but the printed front is the same as a straight one.
8. Read the front instructions (SHIFT for more), then SPACE.
9. **Wrist to shoulder:** `70`, RETURN. Read the sleeve instructions, SPACE.
10. The making-up instructions follow (seams, neck rib). SPACE returns to the menu.

## The questions, and what they accept

The same for Raglan, Square and Drop Shoulder. A value outside the limits gets "Too small" or "Too big" and is asked again.

| Question | Limits |
|---|---|
| Inches or centimetres? | I or C |
| Number of stitches per cm (or inch)? | 2 to 15 |
| Number of rows per cm (or inch)? | 2 to 15 |
| Chest size | at least 21; at most 325 divided by stitches per unit (108 cm at 3 stitches per cm). Only whole numbers count: 60.5 is used as 60 |
| Rib length | 0 to the chest size |
| Length to underarm | rib length to the chest size |
| Length to neck | underarm length to underarm length plus 92 divided by stitches per unit |
| Wrist to shoulder | underarm length to the chest size |

Lengths are measured from the bottom edge (wrist edge for the sleeve). Because of the limit on chest size, give the tension in the unit
you measure in, and expect a fine tension to limit the size you can design. The smallest chest is 21 in either unit.

What the program works out for itself (from its listing):

- The body is made about 5% wider than the chest size: the finished width is the whole number of units in chest × 1.05265, half for
  the back and half for the front.
- The neck opening is a little under a third of the width of the piece.
- Raglan: a few stitches (about chest ÷ 57 units each side) are cast off at the underarm, then both sides slope to the neck.
- Square: the sides go straight up to a shallow shoulder slope; the sleeve ends straight.
- Drop: the armhole is a short curve and the sleeve head matches it.

## The screen

The grid is on the left, text on the right. Grid lines are 5 cm apart (1 inch in inch mode; 10 cm in Freehand with centimetres).
While instructions are written the piece fills in yellow from the bottom as far as the text has got, so you can follow where you are.
A tall piece scrolls the drawing down.

## The instructions

They read like a knitting pattern: "Cast on 157 stitches, and work 27 rows of rib. Continue in pattern ... work 137 rows in pattern.
Cast off 5 stitches on the left, ... Decrease 1 stitch on the left, decrease 1 stitch on the right, and work 2 rows in pattern. ...
Work one row in pattern and cast off the remaining 54 stitches."

With printouts on, each piece asks **Printout? Y/N**. **Y** prints the piece's name in wide type (Epson code) and then the text. **N**
shows it on screen a page at a time (SHIFT for the next page). The pictures are not printed.

## Freehand Style

After units, tension and **Save?**, you place points with the arrow keys (one press is one stitch sideways or one row up or down;
holding repeats) and fix each with RETURN. Only one half is needed if you mirror it.

1. **Base:** left/right only: the bottom corner, measured from the centre line.
2. **Rib height:** up/down only.
3. **Top of rib to armhole:** any direction. After each point **Another point? Y/N**.
4. **Armhole:** as many points as you need.
5. **Top:** finish at the centre line (bring the point right across).
6. **Edit? Y/N**: change points (below); you are asked again until you answer N.
7. **Mirror? Y/N**: **Y** draws the other half. **N** lets you go on placing points round the other side until you answer N to
   "Another point?" or see "No room" (22 points after the start). **Do not go that far:** an unmirrored back that reaches "No room" stops at
   "Edit for front" with "Subscript at line 100" and nothing is saved. A back of 21 points goes through.

Then come the back instructions, **Edit for front** (the back's outline, to be changed into the front, usually by lowering the neck),
**Finished? Y/N** (after **N** the editor comes up twice, so press RETURN twice before the question returns), the front instructions, and the sleeve, entered point by point like the back.

**Edit keys** (shown on screen): **arrows** move the point that carries the cursor; **N** goes to the next point; **I** makes a copy of
the point (moving it then leaves the old position as the following point); **D** deletes, but see below; **RETURN** ends the editing; **@** shifts the view to reach the top of a tall piece, and again to shift back.
**D** followed by RETURN does not remove the point you are on: that point stays and the **next** one disappears.
"Arrow=Top" means that the arrow-shaped marker shows the point the program treats as the top of the armhole.

## Edit Pattern

**Filename?** Press RETURN for `PATTERN`, or type the name under which you kept another one. The back is drawn ("Scale 1:5", 1:1 or 1:10 is
the grid spacing) with **Edit? Y/N**. Y gives the edit keys above; N goes on to the instructions, then the front and the sleeve.

**Edit Pattern does not save.** Your changes are used for the instructions and the printout only; the file stays as it was. Print, or
write down, what you need before leaving.

A name that is not on the disc stops the program with "Channel at line 2830" and leaves you in BASIC; type `CHAIN"PATMENU"` to get back.

## Files

- **F.PATTERN** (listed as `Pattern` if the program created it): the one saved design. Every new design saved with **Y** overwrites it. Only the measurements' results are kept (the
  tension, the unit and the outline points), not the chest size or the other answers.
- To keep a design, press CTRL+BREAK and type `*DIR F` then `*RENAME PATTERN MYNAME`. Start again with `PAGE=&1500` and
  `CHAIN"PATMENU"`, and in Edit Pattern type `MYNAME`.
- The programs: F.PATMENU (menu), F.RAGLAN, F.SQUARE, F.DROP, F.FREE, F.EDIT, F.RIB (making-up text), F.KNIT (title picture),
  F.PTC (a small machine-code file that none of the listings loads), and `$.!BOOT`.
- The original disc image has a saved F.PATTERN with only two sectors (512 bytes) before the next file. A large Freehand design may
  not fit and give "Can't extend": rename the old PATTERN out of the way, or `*DELETE F.PATTERN`, before designing.

### File format

BASIC `PRINT#` data: an integer is `&40` and four bytes, high byte first; a decimal number is `&FF`, four mantissa bytes (low first)
and an exponent. In order: grid step (5 or 10 = centimetres, 1 = inches), stitches per unit, rows per unit; then for back, front and
sleeve: last point number n, mirror flag (-1 yes, 0 no), number of the "top" point, and n+1 pairs X, Y. X and Y are screen units:
one stitch and one row are 4 units each, Y = 20 is the cast-on edge, and the first point is at the centre line.

## Traps

- The text waits for **SHIFT** and gives no sign that it is waiting.
- The disc needs `*EXEC !BOOT`; SHIFT+BREAK does nothing.
- "Save?" replaces the previous PATTERN without asking.
- There is no way out in the menu: CTRL+BREAK. Leaving in the middle of a design leaves an unfinished PATTERN (a file of zeros on a disc
  that had none), and Edit Pattern stops on it with "Type mismatch at line 2830".
