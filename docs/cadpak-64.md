# Using CADPAK-64 version 5 (Commodore 64, 1985)

[![A wheel hoe with new braces](pictures/cadpak-64.png)](https://youtu.be/7S2CddnMAF0)

CADPAK-64 is a drawing and design program for the Commodore 64, written by Roy Wainwright (the menu reads
`(c)1985 rc wainwright`) and published by Abacus Software. A drawing is one hires screen, 320 x 200 dots, that you
work on in inches, centimetres or units of your own, and print. It draws lines, boxes, circles, ellipses and arcs,
fills areas, writes text, copies and turns parts of a picture, and places objects from a sheet of your own.

Its printed manual is the *CADPAK-64 Instruction Manual* (Abacus, 9th printing 1989).

There's a [film of drawing new braces for a wheel hoe](https://youtu.be/7S2CddnMAF0) in it.

## What you need

- A Commodore 64 with a 1541 disk drive. A second drive helps. Printer optional.
- The program disk. The directory is headed `cadpak-64 v5` and holds three starters: `KBCADPAK-64` (keyboard),
  `LPCADPAK-64` (light pen, plugged into control port 1) and `MOUSECADPAK-64` (1351 mouse).
- A second, formatted disk for your own files.

**Never save on the program disk.** A copy of the program disk that had had a picture saved on it would not start any
more (`LOAD` and `RUN` ended back at the BASIC start screen). Keep it write-protected and work from a copy.

**In the VICE emulator** (`x64sc`): attach a G64 image of the program disk to drive 8 with true drive emulation on,
and a blank D64 to drive 9. With VICE's symbolic key map the C64's CTRL key is your left Ctrl, the Commodore key
(written **C=** here) is Tab, RUN/STOP is Esc, F1 to F7 are F1 to F7, HOME is Home, and the ← key is End (or `~`). Turn warp on only to get through loading.
Quit VICE from its menu (or Alt+Q) after saving, so that the disk image is written out.

## Starting

1. `LOAD"KBCADPAK-64",8` then `RUN`. Loading takes a few minutes at real drive speed.
2. `printer` — type the number and RETURN: 1 Epson, 2 Okidata, 3 CBM 1525, 4 Prowriter, 5 CBM 1526,
   6 Siemens PT88, 7 Okimate black and white, 8 Okimate colour, 9 Prowriter 8510SC colour, 10 Epson on the user port.
3. `size:(s)mall (l)large` — S or L. Small is about a quarter of a letter-size sheet, large about the full sheet.
4. `width?`, `height?` — the paper size of the drawing area. RETURN takes the value shown (small, in inches:
   4.5625 wide, 3.21875 high).
5. `ext dimens'ns?` — the name of your units (IN, CM, FEET ...). RETURN keeps the paper units.
6. `# per in?` — how many of your units one inch of paper stands for. For a room plan at 4 feet to the inch, answer
   `FEET` and then `4`. RETURN keeps 1.

The main menu appears. The size, units and scale are **not stored in picture files**: note them down with your
drawing and give the same answers again (here or in CLEAR) before you restore it, or measurements will be wrong.

The paper sizes offered at steps 3 and 4 depend on your printer. The manual describes a `SIZEPRG` program that you run
once to measure what your printer makes and enter it.

## The screens and the keys

The **main menu** is a text screen. The drawing is a graphic screen with a black frame the shape of your paper.
The top right of the menu shows the drawing screen (`screen 1` or `screen 2`), the pen colour (`color 1`) and the
drawing mode (`write`, `erase` or `rvs`). The bottom line shows `c=:key #:div:screen2=` (where # stands for the ← key)
followed by the name of what is loaded in screen 2.

**A command is chosen by typing the two highlighted letters of its name**, for instance `LI` for LINE. No RETURN.
Submenus take one highlighted letter.

**If a menu ignores your letters, press F1 and type them again.** This happens often after looking at the picture,
after coming back from a function and after the pattern editor. It cures it every time.

| key | does |
|---|---|
| F1 | back to the main menu from a function; ends text input |
| F7 | show the graphic screen (from the menu) |
| F5 | show the text screen (menu, or the figures of the point you are setting) |
| F3 | put the cursors behind the lines, and back again |
| F4 (SHIFT + F3) | TRY AGAIN: erase what the current function has drawn |
| CTRL | show the drawing cursor, to set a point with the cursor keys |
| C= | type the point's coordinates instead |
| ← | divide mode: a point part of the way between two others |

To come back after looking with F7, press F5 (the text screen). If the menu then ignores letters, press F1.

## Setting points

Every drawing function asks for points on the graphic screen. There are three ways to give one.

**With the cursor.** Press CTRL and let go: the drawing cursor appears, in the middle of the screen or on the last
point. The cursor keys (with SHIFT for up and left) move it **8 dots** at a time. Press RETURN. The border turns light
blue: this is *Accupoint*, where the same keys move **1 dot** at a time. Press RETURN again to set the point. While you
are in Accupoint, F5 shows where you are in your units (`x=`, `y=`), and for a second point also `dx=`, `dy=` and
`dist=` from the last one; F7 goes back to the picture. DRAW and RUBOUT have no Accupoint; ZOOM and block copy move by
8 x 8 cells.

**By coordinates.** Press C=. The screen shows your units and the last point and asks `abs,rel or crsr(a/r/c)`.
`A`, then `x,y` and RETURN gives an absolute position, measured from the **lower left** corner. `R` asks for the change
in x and y from the last point. `C` goes back to the cursor. Use decimals, not fractions. Do not
type spaces you don't need.

**Divide mode.** Press ←: the border turns purple. Set the first point, then the second (by cursor or
coordinates). At
`ratio (1/2)=1,2?` type the fraction with a comma instead of a slash (`1,3` for one third of the way from the first
point); RETURN alone means halfway. The cursor jumps to the point found, and that is the point the function
uses.

On the small paper one dot is about 1/70 inch across and 1/62 inch up.

## The main menu

| keys | command | keys | command |
|---|---|---|---|
| `PO` | POINTS | `DR` | DRAW |
| `AR` | ARC | `LI` | LINE |
| `ME` | MEASURE | `RA` | RAYS |
| `CL` | CLEAR | `BO` | BOX |
| `TR` | TRY AGAIN! | `CI` | CIRCLE |
| `UT` | UTILITIES | `EL` | ELLIPSE |
| `CO` | COPY | `FI` | FILL |
| `DI` | DISK/SAVE/RESTOR | `TE` | TEXT |
| `SW` | SWAP | `ZO` | ZOOM |
| `OB` | OBJECT/FONT MGR | `US` | USE OBJECTS |
| `PR` | PRINT | `RU` | RUBOUT |

Every drawing function goes on waiting for the next shape until you press **F1**.

## Drawing

### LINE (`LI`)
Choose `S` solid or `D` dashed, then the slope:

| key | slope |
|---|---|
| `J` | jointed: each line starts where the last one ended |
| `A` | any: a line between two points |
| `H` | horizontal, at the height of the first point, as far as the x of the second |
| `V` | vertical, at the x of the first point, as far as the height of the second |
| `P` | parallel to the last line: starts at the first point and runs to the x of the second |
| `R` | at right angles to the last line; it may look askew on screen but prints square |

Set the first point and the other end. Except with jointed, the next line needs both ends again.

### RAYS (`RA`)
Set the common point, then one end point after another. Each draws a line from the common point.

### BOX (`BO`)
Set one corner, then the opposite one. While you move the cursor, red targets show the other corners.

### CIRCLE (`CI`)
Set the centre, then a point at the **3 o'clock** position for the radius. The circle looks **oval on the
screen on purpose**: it is stretched so that it prints round. Set another radius for a further circle round the same
centre.

### ELLIPSE (`EL`)
Three points: one end of the long axis, then one side (the end of the short axis), then the centre. The ellipse may lie
at any angle. It calculates for a long time and the cursor is slow while you set the centre; wait.

### ARC (`AR`)
Set one end, the other end, then the centre of the ellipse the arc is part of. The nearer the centre is to the straight
line between the ends, the flatter the arc; near one of the ends, the rounder it is there.

### DRAW (`DR`)
Freehand. Set the start point. Now each press of a cursor key moves one dot; **RETURN** draws a straight segment from
the last point to where you are. Carry on moving and pressing RETURN, and press F1 to finish. The segments join up, so
a shape drawn this way can be filled. With a light pen you draw while CTRL is held.

### POINTS (`PO`)
Every point you set becomes one dot. The light pen version also offers a spray of dots.

### RUBOUT (`RU`)
An eraser one 8 x 8 dot cell in size. It erases the cell **above and to the right** of the cursor: at once for a typed
point, or when you press RETURN. Move and repeat; F1 ends.

### TRY AGAIN! (`TR`, or F4)
Puts the picture back as it was before the last drawing function, taking away everything that function drew. `TR` shows
no message: look with F7. F4 does the same without leaving the function: carry on drawing.

### MEASURE (`ME`)
Measures between two points without drawing. Set both **with the cursor** (CTRL, cursor keys, RETURN, cursor keys,
RETURN). The text screen then shows, in your units:

     x= 2.89433594   y= 2.253125
    dx= 1.18339844   dy= .64375
    dist= 1.34716218

While you are still in Accupoint on the second point, F5 shows the same figures for where the cursor is, and F7 goes
back. Set another pair, or F1. Set the points with the cursor: after a second point typed as coordinates no
distance appears. The answers are in steps of one dot (about 0.014 inch across on the small paper).

## Filling (`FI`)

- `S` **solid**: set a point inside the area. It is filled with the pen colour.
- `P` **pattern**, then `U` **use**: seven patterns appear down the right side. Move the marker with cursor down/up,
  press RETURN, then set a point inside the area. The area fills solid first and then takes the pattern.

The area must be closed, or the fill runs out over the screen. The **space bar** stops it; then F4 restores the picture.

The other choices under `P`:

- `R` **read** a pattern set from disk: `file name?`, type the name **without** `z.`, RETURN. The menu comes back without
  a message; the new patterns are there at the next `U`.
- `D` **directory** of pattern sets on the disk (see *Picking a file from a list*).
- `E` **editor**, below.

### The pattern editor
It loads from the program disk in **drive 8** (put it there if asked: `CADPAK DISK INTO DEV 8 - ANY KEY`).
Your two screens are kept. The menu is:

| key | does |
|---|---|
| `M` | modify: move the marker to a pattern, RETURN |
| `R` | read a set |
| `D` | directory of sets |
| `S` | save the set: `file name?`, up to 14 characters; `z.` is added |
| `C` | clear one pattern, to draw a new one |

In MODIFY you see four copies of the 8 x 8 pattern, so that you can see how it repeats. The white dot works in the
**lower right** copy: cursor keys move it, **C=** sets a dot, **←** clears it (CTRL flips it). To finish, move
right onto the word `exit` and press RETURN. RETURN anywhere else does nothing. **F1** from the editor's menu (or from
the dots) goes back to CADPAK, which reloads; if the main menu then ignores letters, press F1 again. An edited set stays
in memory until you read another: save it if you want it next time. The standard set is `z.fill.p` on the program disk.

## Text (`TE`)

1. Choose the lettering: `1` capitals and graphics symbols, `2` the same reversed, `3` capitals and lower case,
   `4` the same reversed, `S` special font (below; the manual numbers it 5).
2. Choose the size: `N` normal, `H` double height, `W` double width, `L` both.
3. Set the point: the **upper left** corner of the first letter.
4. Type. RETURN starts a new line, DEL erases, and the cursor keys nudge the writing position one dot at a time, for
   raised and lowered letters. **F1** ends.

## Changing and copying

### ZOOM (`ZO`)
Set a point; for a cursor-set point this is the **lower right** corner of the area. A block of 40 x 24 dots is
shown as large squares with a white dot, and the line `<- force off: c= force on`. Cursor keys move the dot (at the
edge the view scrolls), **C=** sets a screen dot, **←** clears it, CTRL flips it. RETURN leaves the
view, then F1.

### COPY (`CO`)
Copies a rectangle within a screen, or from one screen to the other. You first **extract** it into memory, then
**copy it in** (SWAP in between to move it to the other screen).

| key | does |
|---|---|
| `E` | EXTR-BLK: extract in 8 x 8 cells, colour included |
| `C` | COPY IN-BLK: put a block down |
| `P` | PT EXTR: extract any rectangle, to the dot |
| `M` | MIRROR COPY IN-PT: put it down, sized and mirrored |
| `T` | TURN COPY IN-PT: put it down, sized and turned |

**Extract:** set two opposite corners. The border turns red while it copies, then the menu returns. A block
extract of more than 90% of the screen gives `TOO BIG-any key`.

**Point copy in (`M`, `T`):** set where the **lower left** corner of the original is to go, then where its **upper
right** corner is to go. The copy is added to what is there, and whatever falls outside the screen is lost. The border
is red while it works, which for a large copy takes a while. Then set **both** corners again for another copy, or F1.

How you give the two points matters:

- **With the cursor you can change the size.** Set the first point as usual. Press CTRL for the second: the cursor
  starts at the upper right corner of a copy of the **original size**, and red targets show the corners. Here each press
  of a cursor key moves it by one whole **original width or height**, not by 8 dots. RETURN, RETURN at once gives the
  same size; one press right and one up gives twice the size. Move left past the first point and `M` mirrors the copy;
  left or down, and `T` turns it. Every further press makes it larger, so count them: six is a very big copy.
- **With typed points the copy keeps the original size**, however far apart they are. Its left edge is at the first
  point's x and its top at the second point's y. With `T`, a second point left of and above the first turns the copy 90
  degrees anticlockwise, and one left of and below turns it 180 degrees; the copy then lies on that side of the first
  point. `M` with a second point to the left can come out unmirrored, so mirror with cursor points.

**Block copy in (`C`):** choose how it goes on: `R` replace (over what is there), `C` combine (added), `G` ghost (shown
reversed; doing it twice takes it away again) or `M` match (only dots present in both remain). Then `C` for
color+image or `I` for image only, and set the **lower right** corner of the destination.

The saved area shares memory with disk transfers, pattern fill, USE OBJECTS and special fonts: any of these destroys it.

### SWAP (`SW`)
There are two drawing screens. `SW` changes which one you work on; the menu then says `screen 2`. Screen 2 is also
where object and font sheets are held, so reading a sheet replaces whatever you drew there. Swapping and looking with F7 normally works,
but once it left the program hung on an empty screen: **save before swapping.**

## Objects

An **object** is a 16 x 16 dot picture. A sheet holds 104 of them, each under a key letter; a font is such a
sheet. The sheet lives in screen 2 and is saved as an `o.` file.

### OBJECT/FONT MGR (`OB`)
| key | does |
|---|---|
| `R` | read a sheet from disk into screen 2 |
| `D` | directory of sheets |
| `E` | editor |

If you are on screen 2 when you choose this, you are offered to discard it, copy it to screen 1, or save it.

**The editor:** `M` modify, `R` read, `D` directory, `S` save, `C` clear the whole sheet.

- In MODIFY the sheet is shown with a blue cursor in the middle. Move it with the cursor keys onto a place and press
  RETURN. The object appears enlarged with a white dot: cursor keys move it, **C=** sets a dot, **←** clears it, CTRL
  flips it. RETURN goes back to the sheet. F1 does nothing in the enlarged view; on the sheet it returns to
  the editor menu.
- `S` asks `file name?`; type the name without `o.`.

### USE OBJECTS (`US`)
Read the sheet first (`OB` `R`). Without one you get `load obj/font`, `any key` — also if you have just drawn an object
and then cleared the screen.

1. `US`, then `N` normal, `M` mirror or `T` turn.
2. The sheet appears. Move the cursor onto the object and press RETURN.
3. Set where its **lower left** corner goes.
4. Set where the **upper right** corner of its 16 x 16 place goes. A point one original size away keeps the size;
   farther away enlarges it in steps of 16 dots. With `T` (or `M`), a second point to the left of or below the
   first turns the object. `M` mirrors it; with typed points it can come out unmirrored.
5. For another copy set the next lower left corner. If nothing appears, F1 and choose USE OBJECTS again.

On the small paper the original size is about 0.24 inch across and 0.26 inch up: points (.5,.5) and (.74,.76) place an
object unchanged.

### Special fonts
The program disk has the sheets `o.tech font`, `o.3-d font`, `o.old english` and `o.tutor objects`. You can draw your
own: each letter goes under its key on the sheet. `OB` `D` lists them, so you can pick one by number and then `R`,
RETURN.

**Using a special font**: load the sheet with `OB` `R` first, otherwise special font says `LOAD OBJ/FONT`. Then
`TE`, `S`; set the **lower left** corner of the first letter and then its **upper right** corner, which sets the size;
type. RETURN starts a new line, DEL removes the last letter, the cursor keys nudge. The size goes in steps of
16 dots. **HOME** ends; if the four grey cursors stay, F1 goes back to the menu.

## Utilities (`UT`)

One letter chooses.

- `C` **color/mode**: the sixteen C64 colours numbered 1 to 16 (1 black, 2 white, 3 red, 4 cyan, 5 purple, 6 green,
  7 blue, 8 yellow, 9 orange, 10 brown, 11 light red, 12 dark grey, 13 grey, 14 light green, 15 light blue,
  16 light grey), `PEN->` the current one, and:
  - `C` color chg: `color #?`, number, RETURN
  - `W` write: draw dots (the normal mode)
  - `E` erase: the drawing functions remove dots instead
  - `R` rvs: each dot drawn is flipped, so a line shows over black and white alike

  After `C` the colour screen stays up; F1 leaves it. The mode and colour are shown at the top right of the main menu. Set `write` again when you have finished erasing.
  Colour is held per 8 x 8 cell, so drawing in a second colour recolours the dots already in the cells it crosses.
- `D` **dwg cursor**:
  - `S` spacing: the four grey marks round the cursor stand one inch (or centimetre) of paper away from it, shown as
    `current value = 1 in`. `I` increases and `D` decreases it a quarter at a time; F1. Handy for spacing things
    evenly.
  - `P` priority: put the cursors behind the lines, or in front again, permanently (F3 does it for the moment).
  - The light pen version also has calibrate and smoothing.
- `R` **rvs scrn**: swaps the pen and background colours over the whole screen. Choose it again to swap back.
- `S` **sound**: turns the prompt tones off or on.

## Clearing the screen (`CL`)

`clear yes/no`: `Y`. Then the pen colour (number, RETURN), the background colour (number, RETURN), `S` or `L`, and
RETURN for each of width, height, units and number per inch, or new values. This wipes the screen you are on, draws the
paper frame and sets the scale. It is how you change paper size or units during a session.

## Disk (`DI`)

| key | does |
|---|---|
| `U` | unit chg(dev): `dev (8)?`, the drive number, RETURN |
| `S` | save the picture: `file name?` |
| `R` | restore a picture |
| `D` | directory of pictures (`p.` files) |
| `A` | all-directory: every file |
| `C` | change filename: at `new=old` type the new name, `=`, the old name, with prefixes |
| `F` | file scratch: delete one file; type the full name with its prefix |
| `V` | validate: tidies the disk and removes unfinished files (those marked `*`) |
| `N` | new: **formats the disk, erasing all of it**. Asks a name (up to 16 characters) and a two-character ID; takes about 3 minutes |

**The unit is 8 at every start.** Type `U`, `9`, RETURN before your first save, or the file goes to the program disk.
With one drive, swap in your data disk before saving and put the program disk back before loading the pattern editor.

**Saving.** Type the name without `p.`; CADPAK adds it. The last name used is shown; RETURN alone takes it.
A name that is already used gives `63file exists 00 00`, `any key`: to save over a picture, scratch the old file
first and then save. The main menu comes back after a save. A file
just written can show as `*prg` with 0 blocks until the next disk operation; do not switch off before then.

**Restoring.** `R`, name without `p.`, RETURN. The menu comes back; F7 shows the picture. It replaces the screen you are
on. Clear the screen with the drawing's paper size and units first if they differ from the present ones.

**Picking a file from a list.** A directory shows entries like `1=37 "p.rays" prg`, the blocks free, and
`key # & ret (0=relist)`. Type the number and RETURN: the name is then offered to the next read, restore or save.
`0` lists again; a number past the end leaves. Space pauses a long list, F5 goes on.

Disk errors are shown as the drive reports them, for instance `62 file not found 00 00`, `any key`.

## Printing (`PR`)

The screen offers `size`, `small` and `large`, with `>` against the size the drawing was set up for. Press `S` or `L`. The drawing goes to the printer and the menu returns.
**Only the marked size prints to scale**, with round circles. The space bar stops a print. The printer must be
ready first. Small is about a quarter of a letter page, large about a full page. The sizes depend on the
printer chosen at the start and on what `SIZEPRG` measured; the disk is supplied set up for an Epson FX-80 and inches.

In VICE, attach a printer as device 4 to catch the output.

## Files

CADPAK reads and writes ordinary CBM DOS `PRG` files. There is no export to any other format.

| prefix | holds | size |
|---|---|---|
| `p.` | picture | 37 blocks (9266 bytes) |
| `o.` | object or font sheet | 37 blocks; same layout as a picture |
| `z.` | set of 7 fill patterns | 3 blocks (514 bytes) |

A picture file is: two bytes of load address ($A000); 8000 bytes of hires bitmap in C64 order; 192 unused bytes; 1000
colour bytes, one per 8 x 8 cell (high four bits the pen colour, low four the background); then 72 bytes of the
program's working values. It holds no paper size, units or scale. An empty data disk takes 17 pictures.

Supplied on the program disk: pictures `p.start shuttle`, `p.usa outline` and several `p.tutor` parts, the object and
font sheets above, and the fill patterns `z.fill.p`.

## Settings

| setting | where | kept |
|---|---|---|
| printer type | asked at start | until you quit |
| paper size, units, per inch | start, and CLEAR | until the next CLEAR; write them down |
| pen and background colour | CLEAR; pen also UTILITIES | with the picture, as colours on the screen |
| mode write/erase/rvs | UTILITIES | until changed |
| cursor spacing and priority, sound | UTILITIES | until you quit |
| disk unit | DISK | back to 8 at each start |
| fill patterns | pattern editor | only if you save the set |
| printer dimensions | `SIZEPRG` | on the disk |

## A first drawing: a dimensioned plate

A 3 x 1.5 inch plate with a hole, two dimensions, saved and loaded again. Every point is typed: press **C=**, then
`A`, then the figures, then RETURN. Below, `C= A .5,.5` means just that. Wait for the graphic screen to come back
before the next point. Have a blank formatted disk ready.

1. Start the program: `LOAD"KBCADPAK-64",8`, `RUN`; printer `3` (or yours), size `S`, then RETURN four times (width,
   height, units, number per inch). You have inches on the small paper and an empty screen.
2. The plate: `BO`, `C= A .5,.5`, `C= A 3.5,2`, then F1.
3. The hole: `CI`, centre `C= A 2,1.25`, radius `C= A 2.4,1.25`, then F1. It looks oval; it prints round.
4. The dimension lines: `LI`, `S`, `A`, then six lines, two points each:

 | from | to | what |
   |---|---|---|
 | `.5,2.3` | `3.5,2.3` | width line |
 | `.5,2.15` | `.5,2.45` | tick |
 | `3.5,2.15` | `3.5,2.45` | tick |
 | `3.8,.5` | `3.8,2` | height line |
 | `3.65,.5` | `3.95,.5` | tick |
 | `3.65,2` | `3.95,2` | tick |

   Then F1.
5. The figures: `TE`, `3`, `N`, `C= A 1.7,2.55`, type `3.00 in`, F1. Again `TE`, `3`, `N`, `C= A 3.88,1.35`, type
   `1.50`, F1.
6. Look at it with F7; F5 returns to the menu (then F1 if it ignores your letters).
7. Save: put the blank disk in drive 9 (or swap it into drive 8 and skip `U`). `DI`, `U`, `9` RETURN, then `S`, type
   `plate`, RETURN.
8. To load it again, after switching off: start as in step 1, then `DI`, `U`, `9` RETURN, `R`, `plate` RETURN. When the
   menu is back, F7 shows the plate.

## Traps

- Never save to the program disk.
- Drive number back to 8 after every start.
- A menu that ignores letters: F1, type them again.
- Paper size and units are not in the file.
- The space bar, not F1, stops a runaway fill.
- MEASURE: set the second point with the cursor.
- Swapping screens can hang the program; save first.
- Saving has occasionally hung the program at `file name?`, leaving no file. Save often, under new names.
- In the object editor's enlarged view only RETURN gets you out; in the pattern editor's, move to `exit` and RETURN, or
  F1.
