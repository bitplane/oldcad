# Using Home Designer 2.4 (Commodore 128, 1987)

[![A privy with a crescent moon](pictures/home-designer-c128.png)](https://youtu.be/EcF6-kMwRMk)

Home Designer is a 2D drafting program for the Commodore 128 in 40-column mode, by James R. Kendall, copyright 1987, supplied by BRIWALL (P.O. Box 129, Kutztown, Pennsylvania). You type commands at a `#` prompt or point at them in a menu, and place points with a crosshair. Drawings are measured in feet, at a scale of .25" = 1'.

The disk also holds a supplement to the printed manual (revision D). Run `READ.ME` to show or print it.

There's a [film of drawing a privy with a crescent moon](https://youtu.be/EcF6-kMwRMk) in it.

## Read this first

- **Use a C128 with the first-issue ROMs**, or an emulator given those ROM files.
- **In the disk copy this guide was written from, nothing can be deleted from a drawing**, and OFFSET, TRIM, DIVIDE, DISPLAY, CHANGE LAYER and the circle by radius do nothing either. See [Commands that do nothing](#commands-that-do-nothing) before you start drawing.
- **After starting the program, load a drawing once** (`NEW`, then `LOA` any saved file). Until you have, a newly drawn picture can be saved only once (see Saving and loading).

## Starting it

You need:

- the program disk (make a copy and work on that),
- a formatted disk for your drawings,
- a joystick, a Commodore 1350 mouse, or a 1351 mouse in control port 2,
- the 40-column screen,
- a 1541 or 1571 disk drive.

Start it with `RUN"HOME DESIGNER"`. The disk also has a boot sector, so a C128 that is switched on or reset with the disk in drive 8 starts it by itself. The main menu offers:

| Choice | What it does |
|---|---|
| 1. EXIT HOME DESIGNER | back to BASIC |
| 2. RUN HOME DESIGNER | the drawing editor (loading takes a while) |
| 3. PRINT A DRAWING | the printer program |
| 4. PLOT A DRAWING | the plotter program |
| 5. CONFIGURE HOME DESIGNER | printer, plotter, screen, drives, colors, pointer |
| 6. FIX SECOND DRIVE | makes a second drive answer as device 9 |

Type the number and press RETURN. When you come back from configuration, the menu lists choices 1 to 5 only.

### Which ROMs

The program needs the ROMs of the earliest C128s:

| ROM | Part number |
|---|---|
| BASIC low | 318018-02 |
| BASIC high | 318019-02 |
| Kernal | 318020-03 |

With the later set (318018-04, 318019-04, 318020-05) the program starts and draws, but **after a drawing is loaded it answers `??` to every command**, rotating can stop it altogether, and mirroring and rotating cannot be relied on. If you see that, the ROMs are the reason.

### In the VICE emulator

VICE uses the later ROMs unless told otherwise. Get the three files above (firmware collections carry them as `basic-4000.318018-02.bin`, `basic-8000.318019-02.bin` and `kernal.318020-03.bin`), set joystick 2 to a real controller or to the keyboard (assign the directions in the settings), and attach a drawing disk as drive 9:

    x128 -40col -basiclo basic-4000.318018-02.bin -basichi basic-8000.318019-02.bin -kernal kernal.318020-03.bin -drive8truedrive -drive9type 1571 -drive9truedrive -9 drawings.d64 -joydev2 2 -keyset -autostart homedesigner.d64

Let the drive finish before you detach or copy a disk image: until VICE has written the image back, a saved file can look unclosed (`*SEQ`, 0 blocks).

## Configure it first

Choose 5, then `1. REUSE EXISTING EXECUTIVE` to change your current settings, or `2. CREATE NEW EXECUTIVE` to start from the defaults. The settings are:

1. **Printer**: C-Itoh 8510, VIC-1525/MPS-801, Epson RX or FX-80, Seikosha SP1000VC, Commodore 1526, Star SG10, Star SG15, Legend 1080, Okidata-120, Panasonic-1091, Gemini 10X, Gemini 15X. Choose with the cursor keys and RETURN.
2. **Plotter**: CBM-1520 or HP 7470A.
3. **Screen ratio**: 1 to 1, 1.25 to 1, or your own figure between 1 and 1.25. Adjust this if squares don't look square.
4. **Library storage device number**.
5. **Drawing storage device number**. Set 9 to keep drawings off the program disk.
6. **Background color** and 7. **foreground color**, 16 of each. Don't make them the same.
8. **Input device**: 1350 mouse or joystick, or 1351 mouse.

The disk as supplied has: Star SG10, CBM-1520, ratio 1.25, devices 8, black background, white drawing, joystick.

Answer `DO YOU WISH TO CHANGE ANYTHING (Y/N)?` with Y or N and RETURN. After Y it asks `SELECT 1 THROUGH 8?` and wants a number; a letter there gives `?REDO FROM START`. The question `IS THIS SATISFACTORY? (Y/N)` takes a single key. At the end, `SAVE THE NEW EXECUTIVE (Y/N)?` writes the settings (the file `EXECUTIVE`) to the program disk.

If you have two drives and the second is not device 9, use choice 6 on the opening menu and follow the prompts before configuring.

**1351 mouse**: select it in configuration and plug it into port 2. Don't hold the right button while switching on; holding it then puts the mouse into joystick mode. In use, the right button acts as RETURN.

## The screen

- Top line: `ACTIVE` layer, and the `INCLUDED` (shown) layers 1 to 5.
- The frame is the drawing area.
- Command words are listed down the right side.
- Below the frame is the command line, starting with `#`.

Move the crosshair with the stick or mouse. The fire button places a point, and `D,` is printed for each one. While you are typing a command, finish it with RETURN before you press fire. ESC abandons a command that is waiting for points or objects.

**Two ways to give a command.** Type it, usually as the first three letters of each word (`INS LIN`, `NEW`, `REP`, `STA`), then RETURN. Or point the crosshair at a word in the right-hand list and press fire: the word is written on the command line and, if it has options, the list changes to show them. Pick an option the same way or type it, then press RETURN.

| Menu word | Options the menu then lists |
|---|---|
| INSERT | LINE, LIN HOR, LIN HOR LEN, LIN VER, LIN VER LEN, LIBRARY, CIR RAD, ARC, BOX |
| CHANGE | TEXT HEI, TEXT WID, LAYER, PARAMETER |
| ZOOM | ALL, WIN, ACR |
| SELECT | TEX ON, TEX OFF, TEX HEI, TEX WIDTH, LAYER, VIEW, CIRCLE, SPEED, DEVICE |
| INCLUDE | ALL |
| TRIM, DIVIDE | INTERSECT |
| DELETE, OFFSET, DISPLAY | none |

The answer `??` means the command was not understood. **After loading or saving, press RETURN once on an empty line** before the next command, or that command can come back as `??`. There is no `HELP` command.

Several commands don't redraw the picture. Type `REP` (repaint) whenever something you drew is missing or something moved is still in its old place.

## A first drawing

Put a formatted disk in the drawing drive.

1. At `#` type `NEW` and press RETURN. **This empties the drawing at once, without asking.**
2. Type `INS LIN` and RETURN. At `LOC` press fire at one end of a line, move, and press fire at the other. Do the same for a second line. Press RETURN to finish.
3. Type `INS BOX` and RETURN. Press fire at one corner, then at the opposite corner, then press RETURN.
4. Type `REP`. Two lines and a rectangle appear.
5. Type `FIL FIRST` and RETURN to save it on the drawing disk under the name FIRST. Wait for the drive light to go out, then press RETURN once.
6. Restart the computer and start the program again.
7. Type `NEW`, then `LOA FIRST`. When the drive stops, the drawing is on the screen. Press RETURN once.
8. `STA` shows two lines and one circle on layer 1: a box is kept as a four-sided "circle". `REP` returns to the picture.

## Drawing (INSERT)

`INS` or the menu word INSERT, followed by one of:

| Command | How to use it |
|---|---|
| `INS LIN` (LINE) | Two points make one line. Keep going in pairs; a new pair starts a new line, not joined to the last. RETURN ends. |
| `INS LIN HOR` | Two points; the line is horizontal, at the height of the first point, and reaches across to the second. |
| `INS LIN HOR LEN n` | A horizontal line n feet long. The first point is its start, the second shows which way it goes. |
| `INS LIN VER` | As HOR, vertical. |
| `INS LIN VER LEN n` | A vertical line n feet long. |
| `INS BOX` | Two opposite corners. Appears after `REP`. |
| `INS ARC` | Three points on the circle it belongs to. The arc is drawn **anticlockwise from the first point to the third**; the second only fixes the curve. Pick them in anticlockwise order to get the arc through all three. Appears after `REP`. |
| `INS LIB` (LIBRARY) | Places a saved library part (see Library parts and text). |
| `INS CIR RAD n` | The menu's circle by radius. Does nothing (below). |

`INS CIR` alone is not accepted.

**A circle** can be had, all but a small gap, with `INS ARC`: press at the left side of the circle, then at the right side, then just **above** the first point. (Just below it gives only a tiny, invisible arc.) The file then holds an arc of about 353 degrees.

The function keys are set up (the disk's `KEY` file) to type `INS LIN`, `INS ARC`, `DIRECTORY`, `STATUS`, `INS LIN HOR`, `INS LIN HOR LEN`, `INS LIN VER` and `INS LIN VER LEN`.

## Looking things up

**VERIFY** (`VER`): at `ENT` point at a line or curve and press fire.

- A line shows `X1`, `Y1`, `X2`, `Y2`, `LENGTH` and `LAYER`.
- A circle, arc or box shows `ORG X`, `ORG Y` (center), `RADIUS A,B` (the two radii), `START, STOP` angles in degrees, `LAYER`, `ENTITY` number and `ANGLE OF ROTATION`.

If nothing is near enough it says `NO ENTITY FOUND`. Coordinates are in feet from the lower left of the drawing.

**STATUS** (`STA`): counts of lines, circles and text strings on each layer, free bytes of drawing memory (about 4,200), and the scale. Each layer holds at most 400 lines, 100 circles and 100 text strings. The table stays on the screen until `REP`.

**DIRECTORY** (`DIR`): lists the files on the disk in drive 8, which is the program disk, not a drawing disk in drive 9.

## Layers

There are five layers.

- `SEL LAY 2` makes layer 2 the active one; new things go on it.
- `EXC 2` (EXCLUDE) hides layer 2 and `INC 2` (INCLUDE) shows it again. Follow with `REP`, as these two don't redraw by themselves.
- The active layer can't be hidden: `CANNOT EXCLUDE ACTIVE LAYER`.
- `NEW LAY 2` empties layer 2: its lines and shapes are gone from the drawing and from the next file saved. This is the way to delete.

## Changing a drawing

The commands that work on existing objects ask first for the objects (`ENT`), then for points (`LOC`). **Type a semicolon, `;`, to say you have finished picking, and don't press RETURN after it.** `LOC` follows. Nothing on the screen tells you this: RETURN alone does not finish picking, and RETURN typed straight after the `;` ends the command with nothing changed.

To pick an object, put the crosshair on it and press fire: `D,` is printed. A press where there is no object prints `/,` and picks nothing. ESC abandons the command.

| Command | After `ENT`, objects and `;` | Result |
|---|---|---|
| `TRA` | a starting point, the point to move it to, RETURN | Moved by the distance and direction between the two points, which need not be on the object. |
| `TRA COPY` | the same | A copy is made there; the original stays. |
| `ROT 90` | the point to turn about, RETURN | Turned by the number of degrees you typed. |
| `MIR` | two points of the mirror line, RETURN | The object is replaced by its mirror image. Text is not mirrored (`TEXT WILL NOT MIRROR`). |

Then type `REP` to see the result.

### Commands that do nothing

These are in the menu, but in the disk copy this guide was written from they change nothing. It is the same whether they are typed or chosen from the menu. Why is not known.

| Typed | What happens | Do this instead |
|---|---|---|
| `DEL` (DELETE) | `ENT` appears and `#` follows at once, before you can pick anything. | See below. |
| `OFF 3` (OFFSET) | back to `#`, no message | Make a parallel copy with `TRA COPY`. |
| `TRI INT` (TRIM, INTERSECT) | back to `#`, no message | Draw lines to the right length in the first place. |
| `DIV INT` (DIVIDE, INTERSECT) | back to `#`, no message | Draw the pieces as separate lines. |
| `CHA LAY 2` (CHANGE LAYER) | back to `#`, no message | Choose the layer with `SEL LAY` before you draw. |
| `DIS` (DISPLAY) | back to `#`, no message | `VER` gives a line's length. |
| `INS CIR RAD 3` | back to `#`, no message | Draw the circle as an arc (see Drawing). |

`OFF`, `TRI` or `DIV` typed alone give `??`. `PAC` (PACK) also returns to `#` without a message.

**To get rid of something**, go back to your last save: `NEW`, then `LOA` it. So save before a step you may want to undo. Keep things you are not sure of on a layer of their own, which you can hide with `EXC`; the supplement also says that `NEW` with the `LAY` modifier empties a layer.

## View and selection

- `REP` REPAINT: redraw.
- `ZOO` ZOOM: change the window you see. The menu offers `ALL`, `WIN` (window) and `ACR`. After `SEL VIE` has stored the present window, `ZOOM` with no option returns to it.
- `SEL` SELECT sets things: `TEX ON`, `TEX OFF`, `TEX HEI`, `TEX WID`, `LAY` (active layer), `VIE` (store the window), `CIR` (number of sides used for circles and curves), `SPE` (speed) and `DEV` (device number).

## Library parts and text

`INS LIB name` (LIBRARY) places a part kept on the library storage device. **Save before you use it.**

There is no command for typing text straight into a drawing. Text comes in as a library part, made from a text file by the utility `TMERG` on the program disk. The last step is not certain to work, as inserting `XFER` once returned to `#` showing nothing.

1. Write the text with a word processor and save it as a sequential (SEQ) file on the disk in drive 8, at most 100 lines.
2. Get to BASIC (choice 1 on the main menu) and type `RUN"TMERG"`. At `FILENAME?` give the file's name.
3. It writes a library file called `XFER` on drive 8, replacing any old one. The letters are .1" high and wide, lines are spaced at 1.5, the angle is 0, and the lower left of the first line is the origin.
4. Copy `XFER` to the disk in the library storage device.
5. In the editor type `INS LIB XFER`.

`CHA TEXT HEI` and `CHA TEXT WID` change the size of text in a drawing.

## Saving and loading

- `FIL name` saves the drawing on the drawing storage device. Without a name it says `?? NO FILENAME`.
- `LOA name` loads it. Type `NEW` first. The drawing appears by itself.
- After either, wait for the drive light to go out and press RETURN once on the empty line.
- A drawing is a sequential file, one disk block for a small drawing.
- **Saving a second time.** After a drawing has been loaded with `LOA`, you can save it again, and again after that, under new names. In a session where nothing has been loaded, a drawing made from `NEW` can be saved only once: a second `FIL` answers `??` to everything after it, or blanks the screen, and leaves no usable file. So after the first save, type `NEW`, then `LOA` the same name. After that one load you can type `NEW`, draw and `FIL` as many drawings as you like (dozens of saves in one session), each under a new name; a save still failed now and then.
- **Load once after starting the program if you can.** A later `NEW` and `LOA` can work, but after a few of them the program shows a drawing and answers `??` to every command, `NEW`, `REP` and `STA` included. Restart it and load only the drawing you want.
- A file marked `*SEQ` with 0 blocks in the directory was never closed. Don't load or `SCRATCH` it; remove it with `COLLECT` (from BASIC, `COLLECT U9` for a disk in drive 9).
- Every `FIL` needs a new name.
- Don't save an empty drawing: the file holds only a `0`, and loading it can leave the program unusable until it is restarted.

When you leave the program, a question `FILE DRAWING (Y/N)` offers to save.

## Printing and plotting

Save the drawing first, then choose 3 (print) or 4 (plot) on the main menu. Both use the device chosen in configuration.

The printer program asks `FILENAME (? FOR DIR)?`, then shows `THE PRINTER SETTINGS ARE`: printer pass (PASS1), scale (.5), number of sides for circles (36), active layers (1 to 5) and a line width for each layer (0), followed by `ARE THESE SATISFACTORY (Y/N)?`. Type Y or N; RETURN alone does nothing. The program's text goes on to a draft mode and `1=PASS 1, 2=PASS 2, 3=CONTINUOUS`.

The plotter program asks for the file name, shows the settings (a pen for each layer 1 to 5, the scale, the active layers) and asks whether you wish to change anything.

Also:

- The printer program lets you give each layer a line thickness in decimal inches (`.25`, not 1/4). 0 means a single line. Other values are rounded to what the printer's pin spacing allows. Text is not thickened. This is handy for circuit boards; for best results use 180 circle sides.
- The Commodore 1526 driver (also for the MPS-802) has no high-resolution graphics and prints only 7-7/16" wide, so keep the top 1-1/8" of the drawing empty.

## Files on the program disk

| File | What it is |
|---|---|
| `HOME DESIGNER` | start program |
| `MENU` | the main menu as shown after configuration |
| `MAIN` | the editor |
| `CONFIG`, `PRINTER`, `PLOTTER` | configuration, printing, plotting |
| `EXECUTIVE` | your settings |
| `CHAR.SET`, `NSPRITES`, `KEY` and the `.O` files | parts of the editor |
| `SPRINT` | small program file |
| `ANALOG.MOUSE` | 1351 mouse driver |
| `TMERG` | text file to library part |
| `READ.ME`, `SUPPLEMENT.DATA` | the supplement |
| `UNICOPY V1.1` | a public-domain copying program, for backups |

UNICOPY copies the files. To make the copy start by itself, add a boot sector with the Boot Sector Maker from the 1571 disk.

## Traps

- `??` to everything after loading: wrong ROM revision (see Which ROMs).
- After `LOA` or `FIL`, press RETURN once before the next command.
- At `ENT`, type `;` alone to finish picking. A RETURN after it cancels the command.
- `NEW` asks nothing. `NEW ALL` does not empty the drawing; `NEW` alone does.
- `DEL` does not delete.
- A box counts as a circle in `STA` and `VERIFY`.
- New boxes and arcs are invisible until `REP`.
- Press RETURN to finish a drawing command before typing the next one, or the next command's letters are lost in it.
- Until you have loaded a file once, save a new drawing only once; `NEW` and `LOA` it before saving again.
- File names can have at most 16 characters.
- The screen goes blank while the program loads or redraws. Wait for it.
- The sheet is 22 ft by 16 ft. A longer line is cut off at the edge; a move that would take a line wholly off the sheet does nothing.
