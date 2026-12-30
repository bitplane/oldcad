# Using Flexidraw 5.5 (Commodore 64, Inkwell Systems, 1987)

[![A sign for blueberries](pictures/flexidraw-c64.png)](https://youtu.be/9UXVbfnHUz4)

Flexidraw is a light pen drawing program for the Commodore 64 and 1541 disk drive. It draws black and white
pictures on the hi-res screen with lines, boxes, curves, fills, patterns, lettering and copy/paste, keeps two pages
in memory, comes with libraries of electronic, architectural and maths symbols, prints on many printers of its day,
and has a companion, **Pen Palette** ("Add Color"), that colours the pictures. The title screen reads "(C) Copyright
1987 Inkwell Systems"; the program file also names Dwight E. Phillips / Penware.

This guide describes version 5.5.

There's a [film of drawing a blueberry sign](https://youtu.be/9UXVbfnHUz4) in it.

## Running it today

Flexidraw comes on two disk sides. **Side 1** (the master) holds the program, fonts, clip art and printer drivers;
**side 2** holds the colour tutorial, sample pictures, symbol libraries and the sprite programs.

### Without a light pen (VICE)

VICE (tried with 3.9, `x64sc`) emulates the Inkwell pen with your mouse.

1. Set **control port 1** to **Light Pen (Inkwell)**: in the menus under Preferences > Settings, control port
   settings, or on the command line: `x64sc -controlport1device 16 side1.g64`.
2. Keep true drive emulation on. Autostart or `LOAD"FLEXIDRAW 5.5",8` and `RUN`, side 1.
3. At the **System Menu** press RETURN on *Draw Picture* (cursor keys move the bar).
4. At **Select Input Device:** choose **Light Pen** (cursor down three times, RETURN).
5. **Please touch the pen to the line:** click the middle of the short white vertical line. This calibrates the pen,
   so be accurate: everything you touch later is measured from this click.

From now on **the mouse pointer is the pen**: point and click the left button to *touch*, hold the button and move to
drag. The program draws its own green arrow where it last felt the pen.

**The pen needs no button.** Touching is the left click, and the second step of every shape is the **←** key of the
keyboard (End in VICE). The other mouse buttons did nothing in the drawing screen.

| C64 key or action | In VICE | What it does in Flexidraw |
|---|---|---|
| pen touches the screen | left click | chooses a menu word, moves the arrow, draws |
| **←** (left arrow, top left of the C64 keyboard) | **End** (default keyboard layout) | marks the first point of a shape; see *Point mode* |
| SHIFT+F7 (F8) | Shift+F7 | the filer (load, save, fonts, disk) |
| F7 | F7 | scrolls the picture; RUN/STOP (Esc) leaves |
| SHIFT+CLR/HOME | Shift+Home | wipes the page at once, without asking |
| F1 | F1 | chequered background on and off |
| F3 | F3 | changes the border colour |

A real joystick or the numeric keypad set up as a joystick in **port 2** also works if you choose *Joystick* at the
input question, but the pointer cannot be seen over the menu, which makes it hard to aim; the light pen is much
easier. The other answers to the input question are *Mouse* and *Touch Pad*.

Loading is slow. VICE's warp mode (Alt+W) helps; switch it off before drawing.

## A first drawing

Before you start, make an empty disk for your pictures (the program disk is nearly full and saving to it answers
`72, DISK FULL`). With VICE's tool: `c1541 -format "pictures,01" d64 pictures.d64`.

1. Start the program as above, to the blank page with the column of words on the right.
2. The fourth word from the top says **Draw**. Touch it once: it now says **Point**.
3. **A box.** Click where the top left corner should be: the green arrow jumps there. Press **←** (End): a small
   green cross drops onto the arrow and the menu words change. Click where the bottom right corner should be.
   Touch **Box**.
4. **A line.** Click the start point (this can be inside or outside the box), press **←**, click the end point,
   touch **Line**.
5. **A circle.** Click the centre, press **←**, click to the right of the centre at the same height (that distance is
   the radius), touch **Curve**, then **Circl**.
6. **Lettering.** Touch **Pixel** (third word): it now says **Grid**. Click where the writing should start and type.
7. **Save.** Attach your empty disk to drive 8 (Alt+8 in VICE). Press **Shift+F7**. Press `1`, type a name,
   RETURN. Wait for `DISK STATUS: 00, OK,00,00`, which can take half a minute. Press a key, then `7` to return.
8. To see it again another day: start the program, attach the picture disk, **Shift+F7**, `2`, type the name,
   RETURN, wait, press a key, `7`.

Leave VICE with **Alt+Q** (or close its window) after saving, so that the disk image is written completely.

## The screen

The page is 272 x 200 pixels on the left. The column on the right is the menu; touch a word to use it.
From the top:

| row | word | what it is |
|---|---|---|
| 1 | **Page1** / **Page2** | which of the two pictures in memory is shown; touch to change |
| 2 | **Invrt** | swaps ink and paper on the whole page |
| 3 | **Pixel** / **Grid** | single-pixel work, or snapping to 8 x 8 character cells |
| 4 | **Draw** / **Point** / **Rubbr** | drawing mode; each touch goes to the next |
| 5-9 | change with the mode | see below |
| 10 | **Cross** | dotted crosshair through the arrow across the whole page, on/off |
| 11 | **Filtr** | smooths freehand strokes, on/off |
| 12 | **Alpha** / **Font1** / **Font2** / **Symbl** | which characters typing produces |
| 13 | **Print** | print the page |

- In **Draw** mode row 5 is **Sktch** / **Spray**.
- In **Point** mode rows 5-9 are at first **Fill**, **Zoom**, **PASTE**, **Test**; after **←** they are **Line**,
  **Box**, **Curve**, **COPY**, **Shade**. COPY and Shade are used in Grid mode.
- In **Rubbr** mode the second set is just **Line**.

**Arrow and cross.** The *arrow* is where the pen last touched the page. The *cross* is the first point of a shape.

## Point mode: the order of steps

This is what catches everyone. A shape needs two points, and you must give them **before** choosing the shape:

1. Click point 1. The arrow goes there.
2. Press **←** (End). The cross jumps to the arrow and the shape words appear.
3. Click point 2. The arrow goes there; the cross stays.
4. Touch the shape word: **Line**, **Box**, **Curve**, **COPY** or **Shade**.

For a line you may press **←** a second time instead of touching *Line*. That also means: do not press ← twice by
accident, or you draw a line. **←** switches between the two sets of words, so if the word you want is missing,
you are in the other set. After a shape the words flip back; for the next one, start again at step 1.
In Draw mode none of these shapes are available.

## The drawing tools

### Freehand (Draw mode)
Hold the button and drag. **Sktch** joins the positions of the pen into a continuous line; a straight quick drag
gives a straight line. **Spray** (touch *Sktch* to change) sets single dots only where the pen is sampled, so a drag
leaves a dotted trail and holding still leaves one dot. **Filtr** smooths a shaky stroke a little (the line lags
slightly behind the pen).

### Rubber-band lines (Rubbr mode)
Click the start, press **←**: the cross drops there. Each further click moves a line from the cross to the new spot
and removes the previous try. Press **←** again to keep the one you see.

### Line, Box
As under *Point mode*. A box takes the two points as opposite corners. In **Grid** mode the points snap to the grid,
so shapes are not exactly where you click; use **Pixel** for exact work.

### Curves
Touch **Curve** (after giving two points), then one of:
- **Arc**: a quarter of an ellipse that leaves the cross horizontally and arrives at the arrow vertically.
- **Ellps**: an ellipse inside the rectangle that has the cross and arrow as opposite corners.
- **Circl**: a circle with its centre at the cross, reaching out to the arrow. Put the arrow level with the centre.
  It comes out narrower in pixels (top to bottom) than across, so that it looks round on a television.

### Fill
In Point mode click inside a closed area (the arrow goes there), touch **Fill**, then touch one of the fourteen
patterns. The area fills line by line. If you **type a character** instead of touching a pattern, the area is filled
with that character.

### Shade
Shade puts a pattern **into the ink** of a rectangle. In **Grid** mode mark the block with two points (click, ←,
click), touch **Shade**, then a pattern. Black areas turn into the pattern, lines become broken, white stays white.
To shade a white area, first **Invrt** the page or fill the area solid. Above the patterns is the word **Edges**.

### Zoom
Click the spot, touch **Zoom**. You get large pixels, a life-size preview at the top left and the words
`ABORT  RETURN  <<  up  down  >>  INVERT`. Click a square to set that pixel; the arrows move the window;
**RETURN** keeps the changes and goes back.

### Copy and paste
1. Change to **Grid** mode, and Point mode.
2. Click the top left of the block, press **←**, click the bottom right, touch **COPY**. Whole 8 x 8 cells are copied.
3. Click the top left of the destination and touch **PASTE**.

The word below PASTE sets how it is pasted; touch it to change:
- **Test**: the block is combined so that black on black turns white (exclusive-or). Pasting a second time in the
  same place removes it again, so you can try a position.
- **With**: the block is added to what is already there.
- **Over**: the block replaces what is there.

The copied block survives a change of page, so you can copy on one page and paste on the other.

### Pages
**Page1** and **Page2** are two independent pictures. Both are lost when you leave the program; save each one
separately.

### Lettering and fonts
Typing works only when the third word says **Grid**. Click the cell where the text should begin and type; a cursor
shows the place. Unshifted letters are lower case, SHIFT gives capitals, RETURN goes to the left edge of the next
line. After loading a picture the program is in *Pixel* mode, so touch it to get **Grid** again.

The character set is chosen with row 12:
- **Alpha**: the built-in upper and lower case.
- **Symbl**: the C64 capitals and graphic set; SHIFT gives the graphic signs.
- **Font1**, **Font2**: fonts you have loaded from disk. A slot with nothing loaded types horizontal bars.

To load a font: Shift+F7, `3`, type the file name, RETURN. At `FONT ONE OR TWO:1` type `1` or `2` over the figure,
RETURN, wait for `DISK STATUS: 00`, press a key, `7`, then touch row 12 until it names that slot.

Fonts on side 1: `art deco`, `computer`, `fantasy`, `gothic`, `math`, `roman`, `script`, `type`, `/old english`,
`^old english`, `/times`, `^times`. (`^` is the up-arrow key of the C64.) `patterns` is a set of fill tiles.

**Large Times letters.** Each letter takes two cells across and two down. Load `/times` for lowercase or `^times`
for uppercase into a font slot. Select that slot in Grid mode (the menu shows the font's name after it loads).
Touch the start of the top row. For each letter, type it plain for the upper left and with **Shift** for the upper
right. Touch the cell directly below the start, press **Commodore+9**, and repeat the same pairs with the same font
selected. This draws the lower row. Press **Commodore+0** to return to the top halves. In VICE's default symbolic
keymap, use **Tab+9** and **Tab+0** for the Commodore combinations.

## Symbol libraries and clip art

The libraries are ordinary pictures with many small symbols, each framed by corner dots:
- `architect.lib` (furniture, bathroom fittings, stairs, walls), side 2
- `math.lib` (integrals, roots, Greek letters), side 2
- `schematic.lib` (resistors, logic gates, transistors), side 2
- `clip art` (small pictures, signed "by P. Hughes"), side 1

To use a symbol:
1. Insert the disk, Shift+F7, `2`, type the library name, RETURN, press a key, `7`. (This **replaces** the current
   page, so save your drawing first, or load the library before you begin.)
2. In Grid and Point mode, mark the symbol between its corner dots and **COPY** it.
3. Touch **Page1** to go to **Page2** (your drawing), click the destination and **PASTE**.

## Files: the filer (Shift+F7)

`*** flexidraw filer ***  do you wish to:`

| key | entry | what happens |
|---|---|---|
| 1 | save a picture file | type a name, RETURN; wait for `DISK STATUS: 00, OK`, press a key |
| 2 | load a picture file | type a name; replaces the current page |
| 3 | load a font file | type a name, then slot 1 or 2 |
| 4 | list the directory | the list scrolls past, then the disk status; press a key |
| 5 | erase a disk file | `file name to erase:`, then `are you sure? (y/n)`: type `y`, RETURN; answers `01, FILES SCRATCHED` |
| 6 | format a new disk | `new disk name,id:` (for example `pictures,02`), then `y`, RETURN. **Erases the disk in the drive** |
| 7 | return to flexidraw | |
| 8 | exit from flexidraw | asks `are you sure? (y/n)`, then for the master disk and RETURN; goes to the System Menu |

Saving a picture takes half a minute or more on a real or truly emulated 1541. Saving under a name that already
exists answers `63, FILE EXISTS` and writes nothing: erase the old one first or use a new name. A name that is not
on the disk answers `62, FILE NOT FOUND` and the page stays as it was. After a picture has loaded, the drawing screen
is in **Pixel** and **Point** mode. In the erase and format questions, any answer but `y` goes back to the filer.

### The picture file
A picture is a PRG file of 32 blocks (8002 bytes): a two-byte load address ($2000 in files saved by the drawing
program) followed by the 8000 bytes of the C64 hi-res bitmap. It holds no colours. There is no other export format. Libraries and clip art are the same kind of
file.

## Printing

First choose your printer once, under **Set Preferences** in the System Menu. In the drawing screen touch
**Print** (bottom word); it changes to **1X 4X**: touch the size. The border turns red while the printer works.

With the Commodore 1525 (or MPS-801) setting, 1X prints the 272 x 200 page dot for dot, with a left margin.
In VICE you can capture printer output by enabling a printer on device 4 with IEC device emulation
(`-device4 1 -iecdevice4 -pr4drv raw -pr4output text -pr4txtdev 0 -prtxtdev1 out.raw`).

## Set Preferences

In the System Menu. It asks **Select Printer for Flexidraw:** and then **Select Color Printer for Pen Palette:**
(cursor keys and RETURN), and stores the answers on the program disk in the files `fp` and `pp`, so the disk must
not be write-protected. The printers offered: C.Itoh 8510 Prowriter, Canon PJ-1080A, Commodore 1525/801,
Commodore 1526/802, Diablo C150, Epson MX-80, Epson FX-80/RX-80, Gemini-10/15, Gemini-10X/15X, Okidata 84,
Okidata 92/93, Quadram Quadjet, Radix-10/15, or none. For printers other than the two Commodores it first
asks **Are you using a Victree Cable:** (a printer cable for the user port).

A fault in this version: after choosing a Commodore printer the colour printer question offers only *No / Yes*
instead of a list of printers.

## Add Color (Pen Palette)

Pen Palette colours a finished picture. Choose **Add Color** in the System Menu (side 1), answer
**Select Input Device:**, touch the calibration line, and wait while it loads. It opens its own filer:

`*** Pen Palette Filer ***`: 1) Load a Picture file, 2) Save an EDITED Picture, 3) Save a Color file,
4) List the Directory, 5) Rename a file, 6) Print a Picture, 7) Return to Pen Palette, 8) Exit from Pen Palette.
Entries 2, 3, 6 and 7 stay grey until a picture has been loaded. Press `1`, type the name of a picture at `FILE?`,
RETURN.

The screen shows your picture with these controls on the right:
- **Pots A to W.** A pot is one pair of colours, shown by the small two-colour triangle beside its letter. Touch a
  letter to choose it (a `>` marks it).
- **Colour bar**, the 16 C64 colours, with the word **FORE** or **BACK** above it. Touching a colour sets the chosen
  pot's foreground (the ink: lines and dots) when the word says FORE, or its background (the empty space) when it says
  BACK. After each colour the word changes to the other one; touch the word to change it yourself.
- **Painting**: touch or drag on the picture. Whole 8 x 8 cells take the chosen pot.
- **?**: touch it, then touch a place on the picture to find which pot painted it; the `>` moves to that letter.
- **EDIT**: opens a screen for correcting the drawing itself, with **RETURN**, **ZOOM**, **ABORT CHG'S** and a white
  frame marking the part to be enlarged. Keep changes with *Save an EDITED Picture*.
- **C**: a switch that lights when touched.

**Changing the colours of a pot changes every cell painted with it.** All pots start out as two greys, so nothing
seems to happen until you have given the pot colours. Because the C64 has only two colours in each 8 x 8 cell, the
ink and the empty space in a cell always take the same pot.

**Shift+F7** opens the Pen Palette filer again. **Saving colours:** press `3`; at `SAVING COLOR  ARE YOU SURE?` type
`y` and RETURN. The colours are saved on the disk as *picture name*`.gp` (5 blocks) next to the picture, and are
loaded together with it the next time. The picture file itself is not changed. When you move or rename a picture,
take its `.gp` file along.

The colour file holds a load address, then one byte for each of the 1000 screen cells with the **pot number**
(A = 1 to W = 23), then the table of pot colours (one unused byte, then one byte per pot: ink colour in the upper
four bits, paper colour in the lower four).

In VICE the paint may land a couple of cells away from the pointer (up and to the left, when tried): aim off by
that much, or restart and touch the calibration line more carefully.

### The colour course
Side 2 has five lessons, `tutor1` to `tutor5`: load each in Pen Palette and follow what it says on the screen
(painting with pots; a pot is a foreground/background pair; painting a scene; cells sharing a colour; a puzzle).
Coloured sample pictures there are `irish spring`, `jaguar` and `satellite`; black and white ones are `brain`,
`new york`, `nike` and `pirate`.

## The other programs

### Show Picture (System Menu)
`DISPLAY FLEXIDRAW PICTURE`: insert your picture disk, type the name of a picture, `$` to list the directory, or
RETURN alone to quit.

### Send Picture Over Modem (System Menu)
`FLEXIDRAW PICTURE TRANSMISSION SYSTEM`: 1) transmit packed picture, 2) transmit unpacked picture, 3) receive
picture file, 4) format new disk, 5) quit. It needs a modem and a second computer.

### Copy Flexidraw (System Menu)
*Make Flexidraw Work Disk* copies the master disk; it says to allow about 20 minutes a side. `backup flex 1541`
on side 1 is a faster copier for the 1541 only ("insert source disk, hit return"). Make a work disk before changing
preferences.

### Picture dumps to plotters
Load these from side 1 with `LOAD"name",8` and `RUN`:
- `1520 plotter`: `1520 PLOTTER DUMP` for the Commodore 1520. Set up the paper and choose the pen colour:
  0 black, 1 blue, 2 green, 3 red.
- `sweetp plotter`: `SWEET-P 100 DUMP` for the Sweet-P plotter: reset it, insert paper, give the picture name.

`flexiplot`, also on side 1, returns straight to BASIC's `READY.` when run on its own.

### Sprite editor and animator (side 2)
`LOAD"sprite editor",8` or `LOAD"sprite animator",8`, then `RUN`. Both bring up the **Sprite System Loader**:
1) sprite animator, 2) sprite editor, 3) exit.

- **Sprite editor**: a large grid for drawing one sprite, with *normal* and *expanded* previews beside it. The screen
  names the controls: `BORDER: DRAW/ERASE` (touch the border to change between drawing and erasing; the mode is shown
  at the lower right), `F2: LIST`, `F4: LOAD`, `F6: ANIMATE`, `F8: QUIT`.
- **Sprite animator**: starts with `DO YOU WANT TO AUTO-LOAD FILES?`. Typing `end` leaves it for the system menu.

Sample sprites `man1` to `man8` are SEQ files on side 2.

## Traps

- Shapes: **give both points first, then touch the shape**. The order is point 1, ←, point 2, word.
- A second ← draws a line from the cross to the arrow.
- No lettering unless the third word says **Grid**; no shapes in **Draw** mode.
- **SHIFT+CLR/HOME** wipes the page without asking. So does loading another picture.
- Save to a disk of your own; the program disk is nearly full.
- Saving again under the same name saves nothing (`63, FILE EXISTS`).
- F7 starts the picture scrolling and other keys do nothing until RUN/STOP.
- A wrong calibration touch puts everything off by the same amount; leave the program and start again.
