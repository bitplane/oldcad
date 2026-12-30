# Using Cad Master 1.9 (TI-99/4A, year unknown)

[![A ride-on engine](pictures/cad-master-ti99.png)](https://youtu.be/bCLJU4jujSQ)

Cad Master is a drawing program for the Texas Instruments TI-99/4A by John Miller, released as freeware and distributed by Tigercub Software. You draw on one 256 × 192 screen with the keyboard: freehand lines, straight lines, circles, filled boxes and text, with a printer scale and a distance readout. It is a dot drawing program: what you save is the picture, not a list of lines and circles.

There's a [film of drawing a ride-on engine drawn around old wheels](https://youtu.be/bCLJU4jujSQ) in it.

## What you need

- A TI-99/4A with 32K memory expansion and a disk drive.
- One of: the **Editor/Assembler** cartridge, **TI-Writer**, or **Funnelweb**.
- The program disk: `CAD1`, `CAD2`, `CAD3`, `LOAD` and `CAD/INS`, in drive 1. The disk must not be write protected, because drawings are saved on it.

Make a copy of the disk and work on the copy.

## Starting

With Editor/Assembler:

1. At the title screen press a key, then choose **2 FOR EDITOR/ASSEMBLER**.
2. Choose option **5** (run program file).
3. Type `DSK1.CAD1` and press ENTER. Loading takes about half a minute, then the main menu appears.

Other ways: in TI-Writer choose option 3 and change `DSK1.UTIL1` to `DSK1.CAD1`; in Funnelweb choose Utility, "Enter name", Run Program, and type `DSK1.CAD1`. The disk also has an Extended BASIC `LOAD` program that shows `LOADING CAD...` and starts `DSK1.CAD1`.

### In an emulator

The program runs in MAME (driver `ti99_4a`) with a peripheral box holding the 32K card and the TI disk controller, and the Editor/Assembler cartridge as an `.rpk` file:

    mame ti99_4a -cart editass.rpk -ioport peb -ioport:peb:slot2 32kmem -ioport:peb:slot8 tifdc -flop1 cadmaster.dsk

You need the TI console, disk controller and cartridge ROMs. MAME writes changes back to the disk image when you quit it, so quit properly after saving.

## The main menu

    CAD MASTER
    Draw
    Exit
    Load Drawing
    Overlay Load
    Save Drawing

Move the bar with **E** (up) and **X** (down) and press **ENTER**. The keys are read slowly: hold each one briefly and wait for the bar to move.

| Choice | What it does |
|---|---|
| Draw | Go to the drawing |
| Exit | Leave the program. It asks `EXIT Y/N?` at the bottom of the screen; N goes on drawing |
| Load Drawing | Replace the picture with the saved drawing of the current screen number |
| Overlay Load | Add the saved drawing of the current screen number to the picture (it combines the two instead of erasing the old one) |
| Save Drawing | Save the picture under the current screen number |

**After Load or Save the menu stays on screen and nothing says that it is finished.** Wait for the disk to stop, move the bar to Draw and press ENTER. The bar stays on the choice you last made, so pressing ENTER again repeats it.

**FCTN 9** returns from the drawing to this menu.

## The drawing screen

The pencil starts in the middle. A status line at the bottom shows:

    Scale 1.00"=1'   Screen 1   Measure .00

### Moving the pencil

| Key | Direction | Key | Direction |
|---|---|---|---|
| E | up | W | up and left |
| X | down | C | down and right |
| S | left | Z | down and left |
| D | right | | |

The pencil draws as it moves (pen down) until you change the pen.

- **FCTN F** fast cursor, **FCTN S** slow cursor.
- The pencil moves noticeably slower while the automatic measure is on.

### Pen and display keys

| Key | Effect |
|---|---|
| 0 | Erase: every dot the pencil passes over is cleared. The pencil symbol turns into an eraser |
| 1 | Draw |
| 2 | Pen up: move without changing anything |
| 3 | Draw as before FCTN 4 was pressed |
| 4 | Hide the pointer |
| 5 | Show the pointer |
| 6 | Automatic measure off |
| 7 | Automatic measure on |

### The pointer: lines, circles, distances

The **pointer** is a second mark, a small arrow. **CTRL P** puts it where the pencil is. It is the start of a line, the centre of a circle and the zero point of a measurement.

- **CTRL D**: straight line from the pointer to the pencil. With the pen in erase mode it erases that line instead.
- **CTRL K**: the same, and then the pointer moves to the pencil, so you can carry on to the next corner. This is the way to draw walls: set the pointer at the first corner, lift the pen with 2, move to the next corner, CTRL K, move, CTRL K.
- **CTRL C**: circle with its centre at the pointer and its radius the distance to the pencil. It is drawn slowly, a few seconds: wait for it to finish before the next key. Parts that fall off the screen are left out. Large circles come out as dotted at the sides; the author notes that circle drawing is not precise.

### Text

**CTRL T** opens a box headed `Enter text`. Type, then press **ENTER**: the text is put on the drawing at the pencil position. (The instructions say CTRL T again leaves text mode; ENTER is what ends the line.) While the box is open every key is text, including the drawing commands.

### Box mode

**CTRL B** shows four small corner marks. Press CTRL B again to leave.

| Key | In box mode |
|---|---|
| 1 | E, S, D, X now enlarge the box (the mode you start in) |
| 2 | E, S, D, X now shrink it |
| 3 | E, S, D, X now move the whole box |
| E S D X | move a side, or the box, up, left, right, down |
| F | fill the box solid |
| I | invert everything inside it (dots set become clear and the other way round) |

There is no outline box command: the marks themselves are not part of the drawing. Draw an outline with four CTRL K lines. Inverting a filled box may leave its bottom row set.

### Pencil width

**CTRL W** shows `Width` and a number in the status line. **E** makes the pencil thinner and **X** wider. Press **CTRL W** again to leave; until you do, the movement keys do nothing else. Hold CTRL W until the program reacts.

### Scale and measuring

The scale is given as inches on paper = feet in reality, for a printout on an 80-column printer. It starts at `1.00"=1'`.

- **CTRL S**, then a digit 1–9: the inch side becomes 1/digit. CTRL S 4 gives `.25"=1'` (quarter inch scale).
- **CTRL F**, then a digit 1–9: the number of feet. CTRL F 8 with 1 inch gives `1.00"=8'`.

**7** turns on the automatic measure: `Measure` shows the distance from the pointer to the pencil, in feet as a decimal number. 60 screen dots are one inch on paper, so at `1.00"=1'` a line 71 dots long reads `1.18`, and at `.25"=1'` 64 dots read `4.27`. The number changes when the pencil moves. Set the pointer at one end with CTRL P, move to the other end, and read.

While the measure is on, a small scrap of garbled dots can appear near the top right, inside the drawing area. Keep the measure off (6) while drawing, and look at that corner before saving; erase the scrap with pen 0 if it has stayed.

### Screens

**FCTN 8** highlights the word `Screen`; then press **1**–**9**. This only chooses which saved drawing Load, Overlay Load and Save work on. It does **not** change what you see.

So to copy a drawing, change the number and Save. To open drawing 2, choose screen 2, then FCTN 9 and Load Drawing.

### Clearing

**FCTN 4** clears the picture at once, without asking. The instructions list **CTRL O** as an "Oops" key that brings it back, but do not rely on it: in MAME the picture did not return. Save before clearing.

## Saving, loading and files

Save Drawing writes to the file `SCREENS` on **drive 1**, the program disk. (The instructions speak of a blank disk for drawings; the program writes to drive 1.) There are no file names: a drawing is a screen number from 1 to 9.

`SCREENS` is a DIS/FIX 128 file. Each screen is 6,144 bytes: the dots only, including the status line as it looked. Screen N starts at byte 9,216 + (N − 1) × 6,144. The scale setting, pointer, pen and colours are not saved, and the scale is back at `1.00"=1'` after a restart.

The file grows to reach the highest screen saved: screen 1 alone makes a 15,360 byte file (61 sectors), screen 3 makes it 27,648 bytes. On a single-sided 90K disk that also holds the program, the highest screen numbers may not fit (by calculation).

**Only load screens that you have saved.** Loading or overlaying a number that was never saved does not give an error. Depending on what is in that part of the file, you get vertical stripes every 8 dots over the whole screen, or a random pattern. If you then Save, the stripes are saved too.

A device error shows `DEVICE ERROR - Command aborted.` and `Press any key to continue`.

To keep more than nine drawings, rename or copy `SCREENS` with a disk manager, or swap disk copies.

There is no print command, no zoom and no export (the author lists printing and zoom as future improvements). To get a picture out, use a screen dump utility, an emulator snapshot, or convert the `SCREENS` file: each screen is a TI bitmap pattern table, in three blocks of 2,048 bytes (top, middle and bottom third), each block 32 × 8 character cells of 8 bytes, the top bit of each byte being the leftmost dot.

## Worked example: a room with a round table

Start the program and choose **Draw**.

1. Set the scale: **CTRL S**, **4**. The status line shows `.25"=1'`.
2. **6** (measure off), **2** (pen up). Hold **W** until the pencil is up and left of the middle: the first corner.
3. **1**, then **CTRL P** to put the pointer there, then **2**.
4. Hold **D** to move right. **CTRL K**: the top wall appears.
5. Hold **X** to move down, **CTRL K**. Hold **S** left to under the first corner, **CTRL K**. Hold **E** up to the first corner, **CTRL K**. (Wait after each CTRL K until the line is there.)
6. The table: hold **C** to go down and right into the room, **CTRL P**, hold **D** a short way for the radius, **CTRL C**. Wait for the circle.
7. The label: move below the circle with **X** and **S**, press **CTRL T**, type `ROOM`, press **ENTER**.
8. Measure: **CTRL P** at one spot, move to another, **7**. Read `Measure`. Press **6**.
9. Save: **FCTN 9**, move the bar to **Save Drawing**, **ENTER**. Wait, move to **Draw**, **ENTER**.

To open it again another day: start the program, move to **Load Drawing**, **ENTER**, wait, move to **Draw**, **ENTER**.

## Traps

- Nothing confirms a save or a load, and the menu stays up.
- Screen numbers do not switch pictures.
- Never-saved screens load as stripes or rubbish.
- FCTN 4 clears without asking.
- Keys are read slowly, above all with the measure on: hold them until the program reacts.
- Exit does not save.
