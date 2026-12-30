# Using The CAD System V3.0D (Commodore 64, 1984)

[![The wiring of a barn light with two switches](pictures/cad-system-c64.png)](https://youtu.be/jWBin06OFBA)

The CAD System is a drawing program for the Commodore 64 by Stephen P. Nye, written for electronic schematics and other line drawings. It draws on the C64's 320 x 200 hi-res screen with a joystick (or a Commodore 1350 mouse) in control port 2. Its title screen reads "The CAD System V3.0D by Stephen P. Nye, Copyright (C) 1984". A drawing is a picture of dots, not a list of objects: once a line is drawn it cannot be picked up, moved or edited, only erased or drawn over. Parts of the program are machine-code routines; the commands themselves are BASIC programs that are loaded from the disk when you press their key.

The program's own manual is the text file `caddoc3.txt` on the program disk ("Documentation for The CAD System, Version 3.0"). A faster rewrite of the program, FastCAD by Brian Eddy, is described near the end.

There's a [film of drawing a barn light switched from two doors](https://youtu.be/jWBin06OFBA) in it.

## Contents

1. What you need, and starting
2. Your first drawing
3. The screen, the cursor and markers
4. Keys that work almost everywhere
5. Drawing commands
6. Erasing and editing
7. Figures and text
8. Colours, measuring and settings
9. Saving and loading (four picture formats)
10. Printing
11. Figure Draw
12. FastCAD
13. Traps

## 1. What you need, and starting

- A Commodore 64 and at least one 1541 disk drive. Two drives are more comfortable: the **program disk** in drive 8 and a **file disk** for your drawings in drive 9.
- A joystick or 1350 mouse in **port 2**.
- A program disk. The program is often passed around as the archive `CADV3.ARC`; unpack it on a C64 with an ARC extractor, or on a modern computer with `cbmconvert -D4o cadv3.d64 -a CADV3.ARC`.
- A formatted disk for your drawings. A full program disk has little room, and a hi-res picture takes 33 blocks.

Keep the program disk in its drive the whole time: nearly every command loads something from it.

### Starting on a C64

    LOAD"BOOT",8
    RUN

1. The first question is **"Files are on which drive ?"**. Press RETURN to accept the other drive (normally 9). With only one drive press `8`; no RETURN is needed after the digit.
2. A credits screen appears while three machine-code packages load.
3. **"Erase the present screen ?"** Press `y` for a clean drawing screen. Any other key keeps whatever picture is still in screen memory, which recovers your drawing after a restart without power-off.
4. After a short load the **main menu** appears.

### Starting in the VICE emulator

Use `x64sc` with true drive emulation, drive 8 and drive 9 set to 1541, your program disk in 8 and a data disk (made with `c1541 -format "data,01" d64 data.d64`) in 9. Put the joystick in port 2 (a numeric-keypad "keyset" works). With VICE's default symbolic keyboard the C64 keys used by this program are:

| C64 key | Host key |
|---|---|
| Commodore key (written `C=` here) | Tab |
| Left arrow (top left of the C64 keyboard) | End |
| Pound sign £ | Backslash |
| CLR (shift CLR/HOME) | Shift + Home |
| DEL | Backspace |
| RUN/STOP | Esc |

Then `LOAD"BOOT",8` and `RUN`, or autostart `cadv3.d64:boot`. Quit VICE through its own Quit command after saving, so that the disk image is written out completely.

## 2. Your first drawing

This walk-through draws a box, a circle and a line, saves the picture, and opens it again. Start the program as above and have a formatted disk in the file drive.

1. At the main menu press `b` (boxes). Wait for the drive to stop; the drawing screen appears with a black **crosshair**.
2. Move the crosshair with the joystick towards the upper left. Press **fire**. A small cross, the **marker**, stays where you pressed.
3. Move down and to the right and press fire again. A rectangle is drawn between the two corners.
4. Press `C` (shift c: circles by radius). Wait for the drive. Move inside the box and press fire for the centre, then move a few steps to the right and press fire again. The circle is drawn.
5. Press `l` (lines). Fire at one point, move, fire at another: a line.
6. Press **DEL**. The line disappears (one step of undo).
7. Draw another line with two presses of fire.
8. Save: press `C=w`. The screen says **SAVE Hires** and asks **File Name:**. Type `first` and press RETURN. The program adds `.hr`. Saving takes about half a minute on a real 1541.
9. When **Press a key** appears, press the space bar.
10. Quit with `Q`, which resets the computer. Start the program again (`LOAD"BOOT",8`, `RUN`) and answer `y` to erase the screen.
11. Load: press `C=r`, type `first`, press RETURN, wait, and press space at **Press a key**. You are back at a menu; press `b` to look at the drawing screen. Your picture is there.

## 3. The screen, the cursor and markers

- The drawing area is the whole screen, 320 dots across (x 0 to 319) and 200 down (y 0 to 199), counted from the top left.
- The **crosshair** is moved by the joystick. It moves **6 dots** per step at first. Press `1` to `9` to set the step to that many dots, or `0` for "speed 0", 25 dots, for crossing the screen quickly. The value of speed 0 can be changed in the disk functions menu (`C=d`, `s`).
- **Fire** places a marker. Most commands need two or three markers and draw when the last one is placed; you can then start the next shape straight away with the same command.
- There are two picture screens. You always see "screen 1"; screen 2 is a spare that you can swap, copy to and merge from (section 4).
- To leave a command, press **RETURN** (back to the main menu) or simply press the key of the next command. Keys the program does not know also bring back the main menu.
- Three menus list the commands: the main menu, `m` (more drawing routines), `M` (even more) and `C=m` (special functions, the Commodore-key commands). You do not need to open a menu to use a command: just press its key.
- While a command or a picture loads or a large shape draws, wait. Keys pressed then act late or are lost.

## 4. Keys that work almost everywhere

| Key | Effect |
|---|---|
| `!` | Switch screens: swaps screen 1 and screen 2, so you see the other one |
| `=` | Copy screen 1 to screen 2 (the old screen 2 is lost) |
| `&` | Add screen 2 to screen 1: every dot set on either screen is set on screen 1; screen 2 is unchanged |
| `#` | Invert screen 1: set dots are cleared and clear dots are set |
| CLR | Clear screen 1 |
| DEL | Undo the last drawing operation (one level only, and only until you press fire or another command key) |

A simple way to protect work in progress: press `=` before a risky operation. If it goes wrong, press CLR and then `&` to bring the copy back.

`#` is not available in the zoom, stamp and figure-window screens.

## 5. Drawing commands

Capital letters mean Shift plus the letter.

### Lines

| Key | Command | How it works |
|---|---|---|
| `l` | Lines | Two markers: the two ends. |
| `L` | Continuous lines | Like `l`, but the end of each line becomes the start of the next. To start somewhere else, press fire a second time at the end of a line, which releases the first marker. |
| `s` | Snap lines | Two markers. The smaller of the horizontal and vertical distances is ignored, so the line is always exactly horizontal or vertical. |
| `r` | Recti-linear lines | Two markers give a right-angled pair: first horizontally from marker 1 to the column of marker 2, then vertically to marker 2. |
| `R` | Radial lines | The first marker is a hub; every further press draws a line from the hub to that point. Fire again on the hub to move it. |
| `j` | Vertical fanout | For the leads of a chip in a schematic. The first marker is the common origin. Each press draws a line up or down from the origin to the height of the point, then across to it. |
| `J` | Horizontal fanout | The same, but across first, then up or down. |
| `A` | Broken (dashed) lines | Asks for the length of the line segment and of the space, in dots (defaults 3 and 3), then takes two markers. Only horizontal and vertical dashed lines can be drawn: a diagonal pair draws nothing. |
| `P` | Polar line | Fire at the start point. The program asks `R=` and `Theta=`. **R is in inches, counted as 60 dots** (so R=1 is 60 dots), Theta in degrees anticlockwise from "east". If the end would be off the screen it says "R value is too large." and you hit a key to try again. |
| `K` | Parallel lines | Draws a line parallel to a reference line. (1) Put two markers on the two ends of the reference line, as far apart as you can. (2) Press fire where the new line should start. (3) The crosshair now moves only along the parallel direction: move it and press fire for the other end. Further pairs of presses draw more parallel lines. The reference line may **not** be exactly horizontal or vertical: the markers are just dropped. For those use `s`. |
| `F` | Freehand | Hold fire while you move the joystick; the crosshair draws as it goes. |

### Boxes, circles and other shapes

| Key | Command | How it works |
|---|---|---|
| `b` | Box | Two markers at opposite corners; both corners are part of the box. |
| `B` | Solid box | The same, filled. |
| `c` | Circle by diameter | Two markers at the ends of a diameter. |
| `C` | Circle by radius | First marker the centre, second a point that sets the radius. |
| `d` | Disc | A filled circle, marked like `c`. It is filled column by column and takes 20 seconds or more. Large discs (radius about 40 dots) are left with thin vertical gaps; a radius of about 30 comes out solid. |
| `a` | Arc | A quarter circle, drawn **anticlockwise** from the first marker to the second. |
| `k` | Ellipse | Three markers: one side of the ellipse (this also sets the height of its horizontal axis), the other side (only its column matters), then the height (only its row matters). |
| `h` | Hexagon | Markers for the two side points on the horizontal axis; the height is worked out and the hexagon appears at once. (The manual speaks of three markers.) |
| `p` | Parallelogram | Three corners; the fourth is worked out. If it would fall off the screen, nothing is drawn. |
| `w` | Waveforms | A menu: `a` horizontal sine wave, `b` vertical sine wave, `c` square wave. The first marker is the start and the axis, the second the end, the height and which half comes first; one cycle is drawn. Parts that would leave the screen are cut off. |
| `x` | Crosshatch | First asks "Horizontal or Vertical (h,v)" (default `v`) and "Displacement (1-5-9)", the line spacing in dots, then takes two markers as for a box and hatches that rectangle. |
| `G` | Grid | Warns "An overlaid grid cannot be erased. Do you wish to continue?" Answer `y`, then give the X spacing (default 36 dots; 72 dots per inch) and Y spacing (default 30; 60 dots per inch). The grid covers the whole screen. |
| `z` | Draw border | A single line around the edge of both screens. |
| `Z` | Erase border | Removes that edge line from both screens. |

For circles (`c`, `C`) and discs, press `+` before the first marker to switch a **centre mark** (a small +) on or off.

Circles and discs are deliberately squashed to 83% of their width vertically, so that they look round on a C64 screen and printer.

## 6. Erasing and editing

| Key | Command | How it works |
|---|---|---|
| `e` | Erase line | Two markers at the ends of a line; that line is erased. |
| `E` | Erase box | Two markers at opposite corners; everything inside is erased. DEL brings it back. |
| `D` | Disc erase | Marked like a disc; the circle is cleared. |
| DEL | Undo | One step. |
| `o` | Zoom | A corner-marked box appears. Move it over the spot and press **fire** or **left arrow**: the area is magnified to fill the screen. Move the cursor; fire switches a single dot on or off. Press **left arrow** to return: the changes are in the picture. While the small box is showing, any other key (including the step digits) leaves the command. |

### Stamp: `O`

Copies small pieces of the picture. A box-shaped cursor the size of a sprite (24 x 21 dots) appears.

1. Move it over what you want and press `p` to pick it up. The cursor now carries a copy.
2. Choose how it is stamped: `o` (OR: adds the dots), `x` (XOR: flips the dots under it) or `a` (AND: keeps only dots that are set in both). **The default is AND, so on an empty area nothing appears until you press `o`.**
3. Move and press fire, as often as you like.

`h` mirrors the copy left to right, `v` top to bottom, `i` inverts it. CLR gives back the empty box so that you can pick up something else. DEL undoes. RETURN leaves; at **Press a key.** press a key.

### Window: `W`

Like stamp but simpler, and it can make figures. Move the box, press fire to pick up what is inside, move, press fire to put a copy down. After picking up, **F1** saves the piece as a figure: answer the drive (RETURN keeps the file drive), then type **one letter** at `Filename:` (`$` shows the directory; RETURN alone saves nothing). The file is `letter.fig` and replaces a figure of that name without asking.

## 7. Figures and text

A **figure** is a small pattern of dots, up to about the size of the window box, stored on the file disk as `a.fig`, `b.fig` and so on: one file per letter or key. Character sets and symbol libraries are disks full of such files. You make them with `W` (section 6) or with Figure Draw (section 11).

### `f`: place figures

The program shows the file drive (press `8` or `9`, or RETURN). Back on the drawing screen press a key: the figure of that name is loaded and becomes the cursor. **Fire** stamps it, the **£** key turns it 90 degrees anticlockwise, another letter loads another figure, RETURN leaves.

### `t`: type text

`t` types with figures as characters, so the file disk must hold a figure for every character you type.

1. Choose the file drive, then enter **Character spacing (pixels)** and **Line spacing**.
2. The cursor becomes a crosshair with an arrowhead. Move it with the joystick to where the text starts.
3. Type. Each figure is drawn and the cursor moves past it in the direction of the arrow, by the figure's width plus the spacing.
4. Cursor down / cursor up move by one line. The **£** key turns the arrow, and the characters with it, by 90 degrees, for vertical or upside-down lettering. Space leaves a gap, DEL takes back the last character.
5. Fire erases a rectangle, as `E` does. RETURN ends.

## 8. Colours, measuring and settings

### `C=c`: colours

A menu lists **F1** border, **F3** background, **F5** plot (drawing) colour and **F7** crosshair colour. **Press the function key you want while the menu is showing**; any other key leaves the command. The drawing screen then appears, and each further press of F1, F3, F5 or F7 steps that colour to the next of the C64's 16 colours. Give the crosshair a colour that differs from the background, or you will not see it. RETURN leaves. The colours last until you restart. They do not change what is in your drawing.

### `n`: enquire

Press fire on two points. A screen shows their coordinates (X1 Y1 X2 Y2), the four colour numbers, the program drive and file drive, and the free bytes of memory. Press a key to go back.

### Rulers and marks

| Key | Command |
|---|---|
| `i` | Indicators on: scales along the left and bottom edges, with marks that show where the crosshair is. The scales are set up for the Star SG-10 printer. The program then waits for a key. |
| `I` | Indicators off: erases the scales. |
| `y` | Fire puts a small tick on the **left edge of screen 2** at the crosshair's height. |
| `Y` | Fire puts a tick on the **bottom edge of screen 2** at the crosshair's column. |
| `u` | RLE border: move the large box (256 x 192 dots) and press fire; a line is drawn just outside it, showing what an RLE save of that position will contain. Edges that fall off the screen are not visible. |
| `U` | Erase RLE border: put the box in the same place and press fire. |

Use `!` to look at the ticks on screen 2.

### `C=d`: disk functions

| Key | Function |
|---|---|
| `c` | Change which drive is the program disk and which the file disk |
| `s` | Change the value of speed 0 (default 25) |
| `d` | Show the file disk's directory |
| `>` | Send a command to the file drive, in 1541 DOS syntax, for example `s0:old.hr` to delete a file or `r0:new.hr=old.hr` to rename |
| `x` | Return to the drawing program (then press a key at **Press a key.** if asked) |

### Permanent settings

The starting values are plain BASIC lines in the file `BOOT` on the program disk: border colour `bo=11`, plot colour `fc=01`, background `bc=14`, crosshair `cu=00`, cursor step `sf=6`, speed 0 `ss=25`. To change them, work on a copy of the disk: `LOAD"BOOT",8`, edit the line, `SAVE"@0:BOOT",8`. The default file drive is set in the same program.

## 9. Saving and loading: four picture formats

All four save the whole of screen 1 as dots (RLE saves a part of it). Save and load are pairs of Commodore-key commands:

| Save | Load | Format | Name on disk | Longest name you can type | Size |
|---|---|---|---|---|---|
| `C=w` | `C=r` | Hires bitmap | `name.hr` (PRG) | 13 characters | 33 blocks |
| `C=s` | `C=l` | Doodle! | `ddname` (PRG) | 14 | 37 blocks |
| `C=b` | `C=a` | Compressed Doodle (CSlide) | `jjname` (PRG) | 14 | a few blocks for a sparse drawing |
| `C=f` | `C=e` | CompuServe RLE, 256 x 192 | `name.rle` (SEQ) | 12 | depends on the drawing |

Type the name **without** the prefix or extension: the program adds it. Longer names are cut off. `$` at the `File Name:` prompt shows the directory. After a save or load, **Press a key**: `!` switches to the second screen (so that you can save it too, or load into it), `*` tries again, any other key returns. After loading, press a drawing key such as `b` to look at the picture.

- **Hires** is the normal format: 2 bytes of load address ($6000) and the 8192-byte screen.
- **Doodle** files include colour memory, so other C64 art programs can open them.
- **Compressed Doodle** is the smallest for line drawings.
- **RLE** is for exchanging pictures with other computers over the phone lines of the day. It holds only a 256 x 192 part of the screen: before the name is asked, you move a large box over the part you want and press fire (18 positions are possible). On loading you again choose where to put it.

### RLE files load inverted

A picture saved with `C=f` and loaded with `C=e` comes back with the 256 x 192 area **filled and your lines dark**. Nothing is lost. After loading, press `#` to invert the screen and it is right again. Note that `#` inverts the whole screen, including the margin outside the RLE area, which was not loaded: if that margin was empty it now shows as solid. Clear it with `E` (two boxes: the strip to the right and the strip below), or load the file onto a screen that you have first inverted with `#`.

Other programs that read CompuServe RLE may also show these files with the colours the other way round.

## 10. Printing

`C=p` opens the print menu:

| Key | Printer | Printout |
|---|---|---|
| `s` | Star SG-10 | one screen, single density |
| `S` | SG-10 | one screen, double density |
| `d` | SG-10 | both screens, single density |
| `D` | SG-10 | both screens, double density |
| `c` | SG-10 | one screen, compressed |
| `p` | Commodore 1525 / MPS-801 | print screen "vertical": the picture is turned a quarter turn on the paper |
| `h` | 1525 / MPS-801 | print screen "horizontal" |

The printer is device 4. `p` asks **Screen Link (Y/N) ?** and, if you answer `n`, **Print at Left, Center, or Right ?** (`l`, `c`, `r`). Other print routines ask for the position too, and afterwards may offer `!` (switch screens and print), F1 (print again) or any other key to leave. In VICE, attach a printer as device 4 with the MPS-803 driver and graphics output; the page is written when you quit the emulator.

## 11. Figure Draw

`FIGURE DRAW` is a separate BASIC program on the program disk for drawing figures dot by dot.

    LOAD"FIGURE DRAW",8
    RUN

**If the computer hangs** after `READY.` (no flashing cursor), your copy of the file is damaged: some copies of the program circulate with the end of `FIGURE DRAW` overwritten by padding left from a file transfer. It can be repaired on a modern computer by cutting the file off after its last complete BASIC line and adding the two zero bytes that end a BASIC program:

    c1541 cadv3.d64 -read "figure draw" fd.prg
    python3 -c "d=open('fd.prg','rb').read(); b=d[2:]; i=0
    while b[i+2]+256*b[i+3]!=8224: i=b.index(0,i+4)+1
    open('fdfix.prg','wb').write(d[:2+i]+bytes(2))"
    c1541 cadv3.d64 -write fdfix.prg "figure fixed"

Using it:

1. **Reference (l,r,t,b)**: where the reference point of the figure (the spot that will be at the cursor) sits on the editing screen: left, right, top or bottom. `l` is the usual choice.
2. A crosshair of `X:` and `Y:` coordinates is shown. Move with the joystick, and tap fire to set a dot (holding it stores the same dot over and over and makes the file longer). DEL removes the dot under the cursor. CLR starts again.
3. **F7** loads a figure (type its one-letter name). **F8** saves: type one letter at `SAVE filename:`. The program then restarts.

Figure Draw saves and loads on **drive 8**, not on your file disk. Copy the `.fig` file to the file disk to use it with `f` or `t`.

## 12. FastCAD

FastCAD (version 1.1 in the copy described here) by Brian Eddy is an enhanced version of this program. It is a separate disk (`FASTCAD.ARC`), with its own documentation file (`FASTCADDOCS`, readable with `FASTSEQREAD`) and a copy of the original manual.

    LOAD"FASTBOOT",8
    RUN

The title screen credits Stephen P. Nye (original program, 1984) with help from Betty Knight, Jake Lund, Ray Bowman, Bob Onda, Wayne Schmidt, Steve Sileo, Brent Dane and Guy Molinari. At **Which drive are files on (8/9)?** press `8` or `9`. It loads and asks **Erase the present screen (Y/N)?** RETURN shows its help menu; `m` and `M` show the other two. `Q` quits to BASIC.

What differs: the common commands stay in memory, so they start at once with no disk access; text figures are held in memory too, in combined files made with the included `Createbasicv1.5` program (5x5, 5x7 and underlined 5x7 character sets and electrical symbols come ready made). Some keys differ from the original: on the help screen `e` is erase box and `E` erase line, `z` is zoom, `s` is stamp, `f` is freehand, `w` and `r` write and read a hires picture, and `@` opens the disk commands. If it crashes, RUN/STOP + RESTORE and `SYS64738`, then run it again and answer `n` to the erase question to rescue the picture.

## 13. Traps

- **A full file disk loses your picture without any message.** A blank 1541 disk holds 20 hires pictures (33 blocks each). The 21st save seems to work and ends at **Press a key**, but only an empty, unclosed entry is left (`0 *PRG` in the directory). Before saving, check the free blocks (`C=d`, `d`): you need at least 33 for hires, 37 for Doodle.
- **RLE files load inverted** (section 9): press `#`.
- **Wait while it loads or draws.** Keys pressed during a disk load or while a disc is filling are lost or act later. A picture saved too early holds a half-drawn shape.
- Keep the program disk in its drive.
- The stamp's default AND mode shows nothing on an empty area: press `o`.
- In zoom, a digit key or any other unexpected key drops you back to the menu.
- Parallel lines cannot use an exactly horizontal or vertical reference line.
- `Q` resets the computer at once, without asking. Unsaved work is lost unless you restart the program and answer the erase question with a key other than `y`.
- A grid cannot be removed afterwards except with DEL right away. Copy the screen first (`=`).
- Large filled discs have vertical one-dot gaps.
- If a BASIC error stops the program, the screen looks scrambled. Press RUN/STOP + RESTORE, type `SYS64738` (you may not be able to read it), start the program again and keep the screen by answering the erase question with a key other than `y` **(FastCAD documentation, about both programs)**.
