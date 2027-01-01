# Using CAD GEM (Commodore 64, 1985)

[![A tool tote](pictures/cad-gem-c64.png)](https://youtu.be/PjgSqolLYyk)

CAD GEM is a small three-dimensional wireframe drawing program. A drawing is made of **points** (X, Y, Z)
and **lines** between them, grouped into named **figures** that can be turned, shifted and resized.
Its start screen says "Programmed by: Wesley James & Anthony Manso". The picture exporter on the disk
credits the design to Wesley James, names Evelyn Rosa as its programmer and Computer Tools as publisher.

It has no tool for text and none for circles or arcs.

There's a [film of drawing a tool tote for fence mending](https://youtu.be/PjgSqolLYyk) in it.

## Starting it

On a C64 with a 1541, or in the VICE emulator (x64sc): attach the disk as drive 8, then

    LOAD"CAD GEM",8,1

In VICE, autostarting the program `cad gem` does the same. Loading takes a while. Keep true drive
emulation on. A joystick in control port 2 moves the arrow; its button chooses.

## The screen and menus

The main menu runs along the top: **CREATE, EDIT, VIEW, DISK, RESTART**. Move the arrow onto a word and
press the button.

**Push the arrow right up to the top edge first** (hold the joystick up until it stops). With the arrow only
a few pixels lower, still touching the word, the button does nothing and no message appears. **RUN/STOP** (Esc in VICE) backs out of point entry and the EDIT functions.

## Coordinates

- The origin is the **middle of the screen**.
- **X grows to the right. Y grows downward.** Z is depth.
- X can go to 160 either side of the middle and Y to 100.
- Each entry takes at most **three characters**, the minus sign included: typing -125 enters -12.
  Use whole numbers; the decimal point is not taken. So X runs from -99 to 160, Y from -99 to 100 and Z from
  -99 to 160. (Multipliers at SCALE take a decimal point, such as `.5`.) Numbers are stored as typed, with no scaling.
- A value out of range is not accepted: the prompt simply clears and waits. It is easy to miss, and then
  the next number you type lands in the wrong field. Read the top line as you type.
- Stay inside the edges. A point at the very corner (160, 100, with Z 99) stopped the program with
  `?ILLEGAL QUANTITY ERROR`, losing the drawing.

## Your first drawing: a box

1. Choose **CREATE**. At `FIGURE NAME:` type `BOX` and press Return.
2. At `USE KEYBOARD?` type `Y` and press Return. (Without it, points are placed with the joystick,
   keypad or light pen, according to the set-up.)
3. At `POINT #001 X=` type each value and press Return, waiting for the next prompt each time.
   Tap the keys: a held key repeats (`BOX` can come out as `BOXX`), and a field takes only three characters.
4. Press **RUN/STOP** to stop entering points. The arrow jumps to point 1 and the top line reads
   `X= 040 Y= 020 Z= 000  POINT #001`.
5. Join them. **+** moves to the next point. Press **Return** to mark the start of a line (`SET` appears),
   move to the other end with **+**, and press **Return** to draw it. So: Return, +, Return draws side one.
   Do the same three more times (Return, +, Return); + goes from the last point round to the first.
   Pressing Return twice on the same point stores a line of no length.
6. Press **RUN/STOP** to return to the main menu.
7. Save it: **DISK**, **SAVE**. At `SAVE UNDER WHAT NAME:` put your own disk in the drive, type `BOX`
   and press Return. The program goes back to the main menu.
8. Open it again (for instance after switching off and loading CAD GEM anew): **DISK**, **LOAD**, put your disk
   in the drive, press the button, then put the arrow on `BOX` in the list and press the button. The program
   returns to the main menu **without drawing anything**.
9. Choose **VIEW**. Now the box is on the screen. (Press the button there for the VIEW menu.)

Choosing CREATE again with a new name adds a second figure; the first stays in memory.

## EDIT

With more than one figure in memory, the program first asks
`MOVE CURSOR TO FIGURE NAME AND PRESS THE BUTTON WHEN DONE.` Then the menu shows
**POINTS, LINES, LIST, ADD, DELETE**.

**POINTS** shows one point at a time, with its X, Y, Z and number.

| Key | Does |
|---|---|
| + and - | next and previous point |
| G | `GOTO WHICH POINT:` type a number |
| Return | pick the point up; the joystick now moves it and the numbers follow |
| button | put it down; the figure is redrawn |
| RUN/STOP | back to the EDIT menu |

**LINES** shows one line at a time (`LINE # 1  FROM PT.  TO PT.`).

**Deleting one point or line:** in POINTS or LINES, go to it and press **D**; at `DELETE THIS POINT?` or
`DELETE THIS LINE?` answer `Y`. A point that still has lines is not deleted.

**DELETE** on the EDIT menu is different: it asks `ARE YOU SURE?` (YES, NO) and YES removes the whole figure.

**ADD** asks POINTS or LINES. ADD > LINES works like joining at CREATE. **Avoid ADD > POINTS:** the new point
shows on the screen, but the program does not raise its point count, so SAVE leaves the point out of the file.
Deleting a point afterwards can then write a file whose lines use a point that is not there.

**LIST** asks POINTS or LINES, then SCREEN or PRINTER. The printer gets a table with four decimals (cut, not
rounded); line ends are point numbers counted from 1.

## VIEW

ROTATE, SHIFT, SCALE and DISTORT **change the figure itself**: the new numbers, often fractions, are what
EDIT shows and SAVE writes. Rotations are slightly inexact, so save first if you want the typed values back.

VIEW draws what is in memory, in perspective: a point with a positive Z is farther away and is drawn nearer the
middle of the screen. The screen on which you enter and join points shows no perspective.
Press the button for the menu **ROTATE, SHIFT, SCALE, DISTORT, MOVE**.

- **ROTATE**: DOWN, UP, LEFT, RIGHT, CLKWISE, COUNTER, then `ANGLE (0-180):`. The view has perspective,
  so a turned rectangle has its nearer side longer.
- **SHIFT**: LEFT, RIGHT, UP, DOWN, CLOSER, FARTHER, then `HOW MANY UNITS?`.
- **SCALE**: `MULTIPLY BY:`
- **DISTORT**: WIDTH, HEIGHT or DEPTH, then `MULTIPLY BY:`
- **MOVE**: positions a figure. It first asks **ALL** or **ONE**.

## DISK

The menu shows **LOAD, SAVE, SCRATCH, MASTER, FILES**.

**Saving.** The program disk refuses new files: saving to it gives `DISK ERROR 73`. Keep a separate,
formatted disk for figures and put it in the drive when asked for the name.
With several figures in memory it first asks `SAVE AS ONE FIGURE?`; N keeps them as separate figures in
one file. Then `SAVE UNDER WHAT NAME:`. With a single figure in memory, the figure is stored under this file name,
whatever you called it at CREATE.

Spaces in a name are not kept (`PART 2 OF 10` becomes `PART2OF10`). Keep names short: a file saved under a
15-character name stopped the program with `?STRING TOO LONG ERROR` when loaded.
SAVE with points but no lines writes nothing and goes back to the main menu.

On disk the file is a SEQ file whose name is an invisible control character (byte 1) followed by what you typed.
Many directory listers show it as a dot, as in `.BOX`. **LOAD lists only files whose name starts with this byte**:
a figure copied to another disk under a plain name, or typed with a real dot, does not appear.
Join at least one line before saving.

**Loading.** `INSERT DISK CONTAINING YOUR FILES. PRESS BUTTON WHEN DONE.` Point at a name and press the
button; moving to the top of the screen shows the next page. The list says
`CHOOSE FILE TO LOAD OR MOVE TO THE TOP OF THE SCREEN TO SEE NEXT PAGE.` and shows names without that first byte. Loading **adds** to what is in memory.
If a figure of that name is already there you are asked `GIVE NEW NAME FOR ...`.

The program disk carries ready-made figures (symbols and shapes, for example `resistor`, `cube`,
`circle.`) that load the same way.

**SCRATCH** deletes a figure file. It asks for your disk with the same words as LOAD, then shows
`CHOOSE FILE TO SCRATCH OR MOVE TO TOP OF THE SCREEN TO SEE NEXT PAGE.` RUN/STOP does not cancel the disk
prompt, and the button on an empty part of the list does nothing, so be careful which disk is in the drive. **MASTER** leaves CAD GEM to run the disk backup
program `master.copy`; unsaved figures are lost, and it asks first.

## RESTART

Asks `ARE YOU SURE?` YES or NO.

## Set-up program

`LOAD"CONFIGURE",8` then `RUN`. F1, F3, F5 change the character, screen and border colours, F7 goes on.
Then choose the input device (joystick/trackball, paddles/KoalaPad, light pen) and the printer
(CBM 1515/1525, Gemini/Epson or compatible, Okidata, C.Itoh 8510/NEC 8023). The choices are written to
`!params` on the program disk.

## Picture exporter

`LOAD"EXPORTER",8` then `RUN`. It converts a CAD GEM **screen picture** (not a figure file) to Koala,
Paint Magic, Sorcerer's Apprentice, CAD Pic, Movie Maker, Print Shop or Doodle. (CAD Gem and Micron Eye
are named in its list but cannot be chosen.) Type the name of the picture, choose the format, give the
new name. While adjusting: cursor keys shift the picture, A adjusts resolution, R restores, 1-4 step the
colours, M returns to the menu, Space shows the bitmap, Return finishes.

## The figure file

A sequential (SEQ) file of text values, each ended by a carriage return: number of points, number of
lines, number of figures, the figure names, then for each figure its first point, last point, first line
and last line (counted from 0), then X, Y, Z for every point, then two point numbers (from 0) for every
line.

## Traps

- Save to your own disk, not the program disk.
- A menu word does not answer: push the arrow to the very top of the screen.
- LOAD does not draw: choose VIEW.
- A number that will not "take" is out of range or too long.
- Y points downward.
- The program contains a message saying that load, save and print are disabled on a copy that is not
  legal.
