# Using T-CAD-Y V 295020 by T. S. Rose (Atari ST, 1990)

[![A brick orchard wall with an arched door](pictures/t-cad-y-atari.png)](https://youtu.be/MuRZb3FgsV8)

T-CAD-Y is a small drawing program for the Atari ST by T. S. Rose ("Terry"), written in GFA BASIC 2.0.
Its title screen says `T-CAD-Y (C) T.S.ROSE. 1990`. It is meant mainly for simple building drawings:
boxes, circles, lines, steps and brickwork, with sizes shown in feet and inches or in metres, and a list
of materials with their cost. It is worked almost entirely with the mouse.

It draws **pictures, not objects**. Nothing on the sheet can be selected and changed later, and a saved
drawing is a screen image. There is no DXF or plotter export.

The program's own short manual is the text file `READ_ME.NOW` beside it.

There's a [film of drawing a brick orchard wall with an arched door](https://youtu.be/MuRZb3FgsV8) in it.

## If it stops with "Error # -033": repair the disk image

The preserved disk image `Floppyshop Art 3486 (19xx)(Floppyshop).st` does not run as it is. It starts to
load, then stops with `Error # -033` (file not found).

The cause is in two file names. The program opens files whose names contain the character with code FF
(hexadecimal) in the second and sixth places. In this image those four characters read `_` (code 5F)
instead. Changing the four bytes back cures it.

First check that you have the same image. It is 737280 bytes long, and its SHA-256 is

    0d02ed801c7b538b76551ecf520750a9c2a68c10b4b90023fa9704da56b97be2

(`sha256sum disk.st` on Linux, `shasum -a 256 disk.st` on a Mac, `certutil -hashfile disk.st SHA256` on
Windows.) Then change these bytes **on a copy**, from `5F` to `FF`:

| offset (decimal) | offset (hex) | which character | of the file |
|---|---|---|---|
| 10017 | 0x2721 | 2nd | `T_CAD_Y.OOO` |
| 10021 | 0x2725 | 6th | `T_CAD_Y.OOO` |
| 10049 | 0x2741 | 2nd | `T_CAD_Y.PEX` |
| 10053 | 0x2745 | 6th | `T_CAD_Y.PEX` |

One command does it, where `disk.st` is your image and `fixed.st` the new copy:

    python3 -c "d=bytearray(open('disk.st','rb').read()); [d.__setitem__(o,255) for o in (10017,10021,10049,10053) if d[o]==95]; open('fixed.st','wb').write(d)"

or, in a Unix shell:

    cp disk.st fixed.st && for o in 10017 10021 10049 10053; do printf '\377' | dd of=fixed.st bs=1 seek=$o conv=notrunc; done

Both files are in the folder `T_CAD_Y` of the disk. Leave the name of the program itself, `T_CAD_Y.PRG`,
as it is, with its underscores. If your copy is a different image, look in the directory of that folder for
the names `T_CAD_Y.OOO` and `T_CAD_Y.PEX`. If you copy the files off the disk, the names must keep the FF
characters.

## Running it

You need:

- an Atari ST, or an emulator of one, with a **colour monitor in medium resolution** (640 x 200). The
  picture is garbled on a monochrome monitor;
- the files `T_CAD_Y.PRG`, `T_CAD_Y.OOO` and `T_CAD_Y.PEX`, kept together in one folder and unaltered
  (the program crashes otherwise).

It runs in the **Hatari** emulator with the free EmuTOS 1.4 system (US version) in place of Atari's TOS:

    hatari --machine st --monitor rgb --tos-res med --tos etos512us.img --disk-a fixed.st

On the desktop, open drive A, open the folder `T_CAD_Y` and double-click `T_CAD_Y.PRG`. A title screen
appears. Press a key.

To keep your drawings off the program disk, give Hatari a folder as a hard disk with
`--harddrive some-folder`. It appears as drive C.

The same disk has a second folder, `ST_CAD`. That is **not** part of T-CAD-Y. It is ST CAD 1.2, a separate
shareware drawing program by Yaron Kidron, worked by typed commands, with its own manual `ST_CAD.DOC`. Its
files and commands have nothing to do with this page.

## The screen

- **Menu bar** at the top: `DESK  GRID  DRAW  MEAS PAT  CONFIG  MORE  MAT`. A menu drops when the
  pointer touches its title. Click an entry to use it.
- **The sheet**, the large area in the middle: 550 x 175 screen pixels.
- **Panel at the right**: while you draw, the upper two figures are the sizes in `Y` (up and down) and `X`
  (across), as feet and inches such as `7'5''`, or in metres after you choose `mm`. The lower two figures
  are the same lengths in units of one pixel's width. Lists such as sheet numbers and patterns also
  appear here.
- **Top line while you draw**: `X= Y=` is where you started and `x= y=` where the pointer is, in screen
  pixels. Prompts and questions also appear at the top left.
- **Bottom bar**, from the left: free memory, sheet size, `Ft.` or `Me.`, the current fill pattern, a
  sample of the line with `cr.` (cross wire on) and the letters of the modes that are on (`F` fill, `I`
  invert, `P` pat, `B` blank), free disc space after `DISC FRE`, and a clock of the time spent.

## The mouse

- **Left button**: place a point.
- **Right button**: leave the tool. While a tool is running the menu bar is blank; if the menus are not
  there, you are still in a tool.
- **Both buttons** on a menu entry gives a second form of that command. *(Manual: press the right button
  before the left.)*

The program reads the mouse slowly. Hold each click for a moment, and move to the second point before you
click it.

## A first drawing

1. Start the program and press a key at the title. You have an empty sheet, 45 x 32 feet, in feet and
   inches. On this sheet one pixel across is one inch.
2. **DRAW > BOX.** Click one corner, move to the opposite corner, click. Watch `Y` and `X` at the right:
   they give the size. Click the right button to leave.
3. **DRAW > CIRC.** Click the centre, move sideways to the radius, click. Right button.
4. **DRAW > LINE.** Click the start, move, click the end. Right button.
5. **MEAS PAT > TEXT.** Answer `n` to `do you wish to change type`. At the `?` type a word and press
   Return. The word follows the pointer; click to place it. Press Return on the next empty `?` to leave.
6. **CONFIG > SAVE.** The Atari file selector opens on drive A. Choose the drive and folder you want,
   type a name such as `FIRST.TEX` and press Return.
7. **MAT > END**, then click the right button: you are back at the desktop.
8. Start the program again, choose **CONFIG > LOAD**, go to the same drive, type `FIRST.TEX` and press
   Return. The drawing is back.

## GRID: the size of the sheet

A grid sets what area the sheet stands for, and draws a grid of dots.

| entry (feet) | one pixel across | entry (metres, after `mm`) |
|---|---|---|
| `91.0*65.0` | 2 inches | `27.6*19.6` |
| `45.0*32.0` (start-up) | 1 inch | `13.9*9.80` |
| `22.0*16.0` | 1/2 inch | `6.90*4.90` |
| `15.0*10.0` | 1/3 inch | `4.60*3.30` |
| `11.0*08.0` | 1/4 inch | `3.40*2.40` |
| `09.0*06.0` | 1/5 inch | `2.75*1.95` |

One pixel *up* stands for 2.236 times as much as one pixel across, because the pixels of this screen mode
are tall. Sizes and shapes allow for this.

- **Choosing a grid clears the sheet**. To change the grid under a drawing, first keep it with
  CONFIG > sheet s, choose the grid, then bring it back with sheet l. The drawing keeps its size on screen,
  so it now stands for different measurements.
- The dots are **part of the picture** and are saved with it. The sheet you start with has none.
- After choosing `91.0*65.0`, the right panel offers `1 display *1 *2 *3 *4`. Hold the left button on one:
  `*4` makes the sheet stand for 364 x 260 feet.
- The grid size is not stored in saved files. Note it in the file name or on the drawing.

## DRAW

In all of these, the left button places points and the right button leaves.

| entry | what to do |
|---|---|
| `BOX` | Click a corner, then the opposite corner. **Both buttons** on the entry: a box with rounded corners. |
| `CIRC` | Click the centre, then a point a radius away sideways. The `Dia=` figure shown while drawing is really the radius. |
| `ELLI` | Click the centre, then the corner of the box that would enclose the ellipse. |
| `LINE` | Click both ends. **Both buttons** on the entry: a continuous line, each click pinning a point; the right button leaves and drops the part not yet pinned. If a click after a pinned point does nothing, click again. |
| `POLY` | Click point after point. `A=` counts them; at most 127. The right button ends it; the outline is left open. Don't close it by clicking the first point again: the program then draws one more line, to where you press the right button. Slow. The last polygon can be saved with MORE > poly S. |
| `CLEA` | Clears the sheet **at once, without asking**. UNDO brings it back. |
| `PEN` | Freehand: hold the left button and move. Moving fast gives separate dots. The width is the one set in `S line` (2 to start with). *(Manual: if PEN is chosen with both buttons, a line wider than 1 is horizontal.)* |
| `ARCH` | Click the two ends, move above them to bend the arch, click, then the right button. Bent below its ends, only the two end dots were left. |
| `TRIA` | Triangle: click three corners. |
| `PARA` | Parallelogram: click three corners; the fourth follows. |
| `29`, `30` | Empty places in the menu. |
| `INVERT` | On or off (`I`). What you draw inverts what is under it: black turns white. *(Manual: switches FILL off.)* |
| `PAT` | On or off (`P`). The stretching shape leaves its trail behind, so that a line gives a fan of lines. |
| `UNDO` | Puts the sheet back as it was **before the last menu selection**: everything drawn since you last used the menu goes. *(Manual: does not work with an overlay on.)* |
| `S FILL` | Click inside a closed area to fill it with the current pattern; it can be done again and again until you press the right button. The fill is transparent. |
| `F/shape` | A shape of a size you type: see below. |

### F/shape

At the top left it asks `box/cir/ell/diam?`. Type one of the four words and press Return.

- `box`, `ell` (ellipse), `diam` (diamond): it asks `width`, then `hight`. For `ell` these are **half** the
  size: 96 and 48 give an ellipse 192 inches across and 96 high.
- `cir`: it asks `radius`.

Sizes are in inches, or millimetres after `mm`. The shape hangs on the pointer; click to place it. The
program then asks for a size again, for the next one. Press Return without typing anything (for width, and
again for height) to go back. It may then offer a shape of size zero: press the right button with the
pointer away from the sheet, or it leaves a dot.

A small shape hardly shows on a large sheet (such as a 3 inch diamond on 364 x 260 feet).

## MEAS PAT: measuring, patterns, lines and more

| entry | what it does |
|---|---|
| `inch` | Sizes in feet and inches (the start-up setting). A tick shows which of `inch` and `mm` is on. Changing over redraws the sheet with a grid, so save your work first. |
| `mm` | Sizes in metric units: you type millimetres, and the panel shows metres (labelled `mm`). |
| `measure` | Click the start, move, click the end: the sizes are shown and nothing is drawn. Right button leaves. |
| `FILL` | On or off (`F`). Closed shapes are drawn filled with the current pattern, covering what is under them. |
| `PATERN` | (Spelled so.) Ten patterns are listed at the right; left click picks one. **Both buttons** on the entry shows a second set of ten. |
| `cr/wire` | Cross wire, ticked to start with: while drawing, dotted hair lines run across the whole sheet through the pointer. Choose again to turn them off. |
| `S line` | Line style and width: see below. |
| `steps` | A flight of steps: see below. |
| `bricks` | Fills an area with brickwork: see below. |
| `ERASE` | Hold the left button and rub out. Right button leaves. |
| `TEXT` | Lettering: see below. |

### S line: style and width

Six line styles are listed at the right. **Left** click on one to choose the style. Click with the
**right** button to set the width: how high up the list you click gives the width, with 1 at the top. The
sample in the bottom bar shows the result. It starts as a solid line of width 1.

### steps

It asks `width TREAD?`, `hight RISER?` and `NO.off STEPS?` (at most 45), each in inches or mm.
It shows the slope, for example `angle = 38.66` for a tread of 10 and a riser of 8. Then choose which way
the flight runs: `\` with the left button or `/` with the right. Move it into place and click the left
button. Here an empty Return does not take you back.

### bricks

Click the **bottom left** corner of the area, move to the **top right**, click. Right button leaves.
*(Manual: the brick size allows for mortar; on large sheets the brickwork turns black, so it is best on
sheets smaller than 45 x 32 feet.)*

Brickwork draws only its lines and covers nothing. To make an opening, lay the bricks first and then cut it
out with `FILL` and `BLANK` on: a box for a door, an ellipse for a round arch.

### TEXT

1. `do you wish to change type` (`y` or `n`). With `y` it asks `enter type No.`, `enter angle of print` and
   `enter size of print`.
   - The type number is a text style. The Atari's usual style numbers are 1 bold, 2 light, 4 slanted,
     8 underlined and 16 outlined.
   - The angle is in **tenths of a degree**: `0` reads across, `900` reads upwards.
   - A size of 13 is the ordinary lettering of this screen (called small, medium and large).
2. At `?` type the text, upper or lower case, and press Return.
3. The text follows the pointer. Click to place it.
4. It asks `?` again. An empty Return leaves.

## CONFIG: sheets, files, copying

### sheet s and sheet l: five sheets in memory

The program can hold five copies of the sheet in memory, about 24K each. **They are lost when
you leave the program.**

**CONFIG > sheet s** opens a list at the right:

- `sheet 1` to `sheet 5`: keep the present sheet there.
- `CANCEL`: do nothing.
- `clrS` (in the bottom bar): empties all five.
- `OVERLAY` (bottom right): asks `No. of overlay sheet`. Type 1 to 5 and press Return. That sheet is now
  shown together with the one you are working on, and the bottom bar says `OVERLAY` and its number.

**CONFIG > sheet l** opens the list for loading:

- **Left** click on a sheet: it replaces the present sheet.
- **Right** click on a sheet: it is added over the present sheet, keeping both (transparent).
- `ANIM` (bottom bar): shows the kept sheets one after another, over and over, like a simple animation.
  Press the right button to stop; the sheet last shown stays.
- `OVERLAY` (bottom right): takes an overlay off again.
- `CANCEL`: do nothing.

UNDO does not work while an overlay is on.

### SAVE and LOAD

**SAVE** writes the whole sheet to a `.TEX` file; **LOAD** reads one and replaces the sheet. Both use the
ordinary Atari file selector, which starts at drive A each time. Type the name with its extension and press
Return.

- The extension is **not** added for you.
- Saving under a name that exists **replaces the file without asking**.
- **Asking for a file that is not there stops the program** with `Error # -033` and an `Abort` button, and
  the sheet is lost. This goes for every command that loads. Save first, and pick names from the list.

### part S and part L

**part S** saves a rectangle: draw a box round it (left to right), then give a name ending in `.PEX`.
**part L** asks for a `.PEX` file; the piece then hangs on the pointer, and a left click puts it down.
This is the way to make a stock of parts, such as doors and windows, to use in other drawings.

### COP/MOV: copy or move part of the sheet

- **Click** the entry: copy. Draw a box round the area (click one corner, move, click the other). Move the
  copy and click to put it down. Right button leaves.
- **Both buttons** on the entry: move. The same steps, and the area is taken away from its old place.

*(Manual: take care if an overlay is in use.)*

### BLANK

On or off. With `FILL` on as well, the bottom bar shows `F B`, and the shapes you draw are blank white
areas without outline, which wipe out whatever they cover.

### Tur/Mag: turn an area, or magnify it

- **Click** the entry (turn): draw a box round an area from top left to bottom right. A copy turned 90
  degrees anticlockwise hangs on the pointer. Left click puts it down; right click drops it. The original
  stays where it is. The turned copy keeps its real proportions.
- **Both buttons** on the entry (magnify): a small box follows the pointer over the sheet. Click to choose
  the spot. It appears enlarged in a square at the right. Hold the left button in the square to set pixels;
  the right button rubs them out. Press both buttons to leave.

### DISC FRE

Shows, in the bottom bar, how many bytes are free on the disk in **drive A**.

## MORE

| entry | what it does |
|---|---|
| `poly S` | Saves the last polygon drawn with `POLY` to a `.POL` file. |
| `poly L` | Loads a `.POL` file; the polygon hangs on the pointer, and a left click draws it there. |
| `h-MIR-V` | Mirrors an area in place: draw a box round it. **Click** the entry to flip it top to bottom (the manual calls this "Horizontal"). **Both buttons** to flip it left to right ("Vertical"). Right button leaves. |
| `HAR1/har2` | Printing the screen: see below. |

### Printing the drawing

`HAR1/har2` is a screen dump written for a **Panasonic KX-P1123** printer. A click on the entry
(HAR1) makes a full or quarter size copy, and lets you add more text first; when you have added
it, answer 0 to all the questions and click. It asks `full or quater  F/Q`, `No, of passes` and `text  y/n`. Both buttons (har2) is another hard copy, which the author could not test.

With other printers, or in an emulator, do not count on it. Save the sheet as a `.TEX` file and convert that
to a modern picture (see "Files"), or take a screenshot.

## MAT: list of materials and cost

Choose a material, answer the questions at the top left, then draw the part that is made of it, with the
mouse as in drawing. Press the right button when finished. The program works out the quantity from what you
drew, and the cost from your price. The marks stay on the drawing, so keep a copy first with CONFIG > sheet s.

The quantity depends on the grid. After loading a drawing from disk it is wrong unless you choose the
drawing's own grid first and then load.

Enter a price below one pound with a zero before the point: 32 pence is `00.32`.

| entry | TYPE (examples) | SIZE | PRICE |
|---|---|---|---|
| `concrete` | readymix | depth not shown on the drawing, in feet (metres) | per cubic yard (cubic metre) |
| `glass` | 4oz. plain | type `0` | per square foot (square metre) |
| `bricks` | common | `Single` or `Double` skin | per 100 |
| `blocks` | light | `Single` or `Double` skin | per 100 |
| `timber sheet` | 1/4 ply (6mm ply) | 96*48 (3660*1530) | per sheet |
| `plastic sheet` | 3corrugated, flat | 72*30 (3050*1085) | per sheet |
| `timber lengths` | soft, hard | 4*2 (100*50) | per foot (metre) |
| `plastic lengths` | gutter, down pipe | 4*dia (100*dia) | per foot (metre) |
| `T&G. LAP` | larch | 6*1/2 (100*12) | per foot (metre) |
| `ROOF` | slate, tile | 18*24 (457*610) | per 100 |

(The examples and units are the program's own prompts; those in brackets appear in metric mode.) For bricks
the list shows the price of one: 28 per 100 is printed as 0.28.

- Where the example size has a `*`, type the `*` in the right place: the program reads the figures by it.
- For an area (concrete, glass) draw a box. For lengths draw lines.
- Some drawing only works from left to right and from bottom to top.
- The ten numbered places `68` to `77` in the menu are empty.

Then:

- **`CLR MAT`** forgets everything listed so far.
- **`PRINT`** asks `dis/pri/scr/ser`. Type one and press Return: `dis` writes the list to a `.MAT` file
  (it asks for the name), `pri` sends it to the printer, `scr` shows it on screen, `ser` sends it to the
  serial (RS232) port. When it says `COMPUTER FREE !!!!!!!!!!!!  R.Mo.`, press the right button.

The list has the columns `TYPE  SIZE  AMOUNT  COST  TOTAL`, under a heading for each material. For example,
a pane of glass at `00.68` can give `63 s.ft  £00.68  £42.84`, and 25 feet of 4*2 timber at `00.44` gives
`25 ft  £00.44  £11`.

The list lives in memory only. A `.MAT` file can be read or printed, but T-CAD-Y cannot load it again.

**`END`** leaves the program: it says `if you wish to leave press right mouse button`. A left click takes you
back to the drawing. There is no question about unsaved work.

## DESK

`ABOUT C.A.D` shows the author's name and address. The right button closes it.

## Files

| file | what it is |
|---|---|
| `.TEX` | a whole sheet, always 24508 bytes |
| `.PEX` | a rectangle cut from a sheet |
| `.POL` | the points of one polygon |
| `.MAT` | a list of materials, plain text |
| `T_CAD_Y.PRG`, `T_CAD_Y.OOO`, `T_CAD_Y.PEX` | the program and the two files it needs (the last two with FF characters in their names) |
| `READ_ME.NOW` | the manual |

The disk also has sample drawings to load: `HOUSE.TEX`, `COTTAGE.TEX`, `ROADPLAN.TEX`, `ARTISTIC.TEX`,
`PICPIC.TEX`, `PRETPATE.TEX`, `CITY1.TEX` to `CITY4.TEX`, `DESERT1.TEX` to `DESERT4.TEX`, `ANIM1.TEX` to
`ANIM5.TEX`, a polygon `AEROPLA.POL` and a materials list `MATERIAL.MAT`. To see an animation, load the
`ANIM` pictures one at a time, keep each in a sheet with `sheet s`, then use `sheet l` > `ANIM`.

### Reading .TEX and .PEX files without the program

They are raw Atari screen data as stored by GFA BASIC's `GET` command. All numbers are big-endian.

| offset | bytes | meaning |
|---|---|---|
| 0 | 2 | width in pixels, less 1 (549 in a `.TEX`) |
| 2 | 2 | height in pixels, less 1 (174 in a `.TEX`) |
| 4 | 2 | number of bit planes: 2 |
| 6 | rows | each row is in groups of 16 pixels: one 16-bit word of plane 0, then one of plane 1. The leftmost pixel is the highest bit. A row takes ((width + 15) / 16) x 4 bytes |
| end | 2 | CR LF |

The background is colour 0 and black lines are colour 3.
A `.TEX` picture includes the sheet's border lines at the top and right. Draw each pixel twice as high as it is wide (or,
for true proportions, 2.236 times). No scale, units or grid size are stored.

A `.POL` file is one byte holding a number N, then six digits for each point, three for X and three for Y in
screen pixels, then CR LF. A `.MAT` file is text in the Atari character set (the pound sign is byte 9C hex).

## Traps

- `Error # -033` at start: the two file names need their FF characters (above).
- A garbled picture: the computer is not in colour medium resolution.
- No menus: a tool is still running. Press the right button (both buttons in the magnifier).
- Loading a file that is not there ends the program, and `SAVE` replaces an old file without asking.
- `CLEA` and `END` do not warn you, and choosing a grid clears the sheet.
- `UNDO` goes back to before your last menu selection, so choosing anything else first, even `SAVE`, loses
  the chance to undo.
- The five sheets and the materials list are gone when you leave.
- Saved drawings include the grid dots and do not record their scale.
- The screen goes blank after about 5 minutes on the menu; press the mouse button.
- Messages: `DISC FULL`; `not enough memory left` with `clear sheet` (empty the five
  sheets); `file incorect`; `!NOT CONNECTED !!!!!!!!!!!!  R.MO.` (no printer or serial device answers:
  press the right button).
