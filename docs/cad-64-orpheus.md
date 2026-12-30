# Using CAD 64 by Orpheus (Commodore 64, 1985)

[![A wedding cake as a wire frame](pictures/cad-64-orpheus.png)](https://youtu.be/w8S0a-mg4Ks)

CAD 64 draws wire-frame 3D objects on the Commodore 64. You draw an outline, give it depth by adding "slices", look at it from any angle, touch up the picture with a small paint editor and save the figure or the picture. It is worked with a joystick and icon menus; the keyboard is only needed for file names, text and printing. The publishers are recorded as Orpheus Ltd and Aackosoft International (C64-Wiki, which lists it as also known as "CAD 3-D"); no author's name appears in the program or on the screen.

This guide describes a disk copy (a program called `cad 64` that loads a second file, `-cad 64`). It shows no title screen or version number. The original release is documented as a cassette and has not been compared with this copy. The disk carries no instructions for CAD 64 and no manual was found, so what follows comes from using the program, except where it says otherwise.

There's a [film of drawing a wedding cake](https://youtu.be/w8S0a-mg4Ks) in it.

## Start

- Joystick in **port 2**, then `LOAD"CAD 64",8,1` and `RUN`. It goes straight to the screen **CREATE FIGURE 1**, with the cursor at X 142, Y 085.
- In VICE (`x64sc`): attach the disk to drive 8 with true drive emulation and set a keyset or a real stick as joystick 2 (or autostart the disk image). Loading takes a while; warp mode (Alt+W) helps, and also speeds up 3D views and disk access.
- Keep a **separate blank disk** for your work. A figure file takes 29 blocks, a screen file 33.

## Read this first

1. **Give a figure at least two slices before you view it.** With only its first outline the 3D view draws a mass of scattered lines. Neither the drawing nor a file of it is damaged; the program just has no slice table yet. Use *ADD SLICE*.
2. **A saved file is not finished until the disk is used again.** After saving, load the same file back before you switch off (see *Saving and loading*).
3. **Don't press P or Q on the keyboard** except when you type a name or text: they are printing keys for a printer on the user port.
4. **C, D, F, R, T, X, 5 and 6 cannot be typed**, so leave them out of file names.
5. **The Q icon in the main menu quits to BASIC at once**, without asking.

## How to work it

- The drawing area is on the left; the icons are in a column on the right, with read-outs below.
- **White hand:** the stick moves the drawing cursor (a small cross) or changes the value being set. **Fire** ends it and opens the menu.
- **Black hand:** the stick moves up and down the icons; **fire** chooses one.
- Menus do not wrap round: push the stick up until the hand stops and you are on the top icon.
- Wait for the screen to settle after each choice. Stick moves and keys made while the program is loading or drawing are lost.
- A value changes in steps as long as the stick is held, and fast enough to overshoot. Give short pushes near the figure you want.

## Your first figure: a triangular prism

Drawing:

1. At CREATE FIGURE 1 press fire (the hand turns black), and fire again on the top icon, the dot in a circle (**set point**). This puts the first corner where the cursor is.
2. Move the cursor right and down. Fire (the menu opens), then fire on the top icon, now a **line**: a line is drawn from the last corner to the cursor.
3. Move the cursor left. Fire, fire again: the second side.
4. Fire, move the hand down one to the square with dots at its corners (**close**) and fire. The outline is joined back to the first corner and the screen reads **AMEND FIGURE 1**.
5. The hand is on the fifth icon, an arrow standing on a line (**ADD SLICE**). Fire. The screen shows SLICE 02, Z (the depth of the new slice) and SET WIDTH. Leave Z at 0035, or push the stick up or down, then fire.
6. Move the hand down two, to the **eye**, and fire: **VIEW FIGURE**.
7. Move down to the eye (sixth icon) and fire. Wait: the prism is drawn, low and left of centre.

Saving:

8. Fire to open the menu, move down two to the **left arrow** and fire: **MAIN MENU**.
9. Move down to the **cassette** (fifth icon) and fire. The screen shows `SAVE 1 / LOAD 0 C`: saving, to cassette.
10. Move down one to the **floppy disk** and fire. It now reads `LOAD 1 D`. **Fire again**: `SAVE 1 D`.
11. Move down two, to the **plain cube** (figures), and fire. Put your blank disk in the drive, type `BOWL` and press Return. Wait until the drive stops.
12. **Close the file by loading it back.** When the drive stops the menu is still open (black hand on the cube). Move up to the floppy and fire (`LOAD 1 D`), down two to the plain cube, fire, type `BOWL`, Return, and wait.

Reopening after switching off:

13. Restart the computer and CAD 64. It starts at CREATE FIGURE 1, and the only way to the main menu is through a finished outline, so make a throw-away one: fire, fire (set point), fire, move down to the **circle** (bottom icon), fire, fire. You are in AMEND FIGURE.
14. Move down two to the eye, fire; move down to the left arrow, fire: MAIN MENU.
15. Choose the cassette, then the floppy once (`LOAD 1 D`), then the plain cube. With your disk in the drive, type `BOWL`, Return, and wait.
16. The menu is still open: move down to the left arrow and fire (main menu). Choose the eye (second icon): VIEW FIGURE. Choose the eye there: your prism is drawn again.

To look from another side, fire, choose the top icon of VIEW FIGURE (curved arrow), push the stick (left and right change LONG, up and down LAT), fire, and choose the eye again.

## Create figure

Read-outs: CURSOR AT, X CORD, Y CORD, SIDES. X grows to the right and Y downwards.

| Icon | Does |
|---|---|
| Dot in a circle (**set point**) | Places the first corner at the cursor. |
| Four small arrows (before the first point) | A move function; the program does not say what it moves. |
| Line | Draws a side from the last corner to the cursor. |
| Square with corner dots (**close**) | Joins the last corner to the first and goes to AMEND FIGURE. |
| Circle (**polygon**) | Set SIDES with the stick (it starts at 3) and fire: a regular many-sided outline is drawn by the cursor and you are in AMEND FIGURE. |

An outline is flat. Every slice added to it has the same number of corners.

## Amend figure

Read-outs: cursor position and SLICE (number of slices so far). Icons from the top:

1. **Square with an arrow out**: switches to the white hand; nothing visibly changes on a new figure.
2. **Arrows pointing in**: makes the outline narrower at once, one step per fire.
3. **Arrows pointing out**: makes it wider.
4. **Square with arrows**: a small square cursor with X/Y read-outs, moved with the stick; fire returns to the menu.
5. **Arrow on a line** (where the hand starts): **ADD SLICE**. The new slice copies the outline at depth Z. Change Z with the stick, then fire. A Z of 0000 lays the slice on top of the one before.
6. **Box with +**: starts another figure (CREATE FIGURE 2).
7. **Eye**: VIEW FIGURE.
8. **Box with −**: by its picture, removes a figure.

Give the last slice you want before you leave: the main menu has no item that leads back here.

## View figure

Read-outs: LAT and LONG (the direction you look from), DIST (viewing distance), MAG (magnification); at first 045, 060, 1500, 0750. The picture is **not** redrawn as you change them: choose the eye each time. The view takes some seconds. Redrawing clears the drawing area, including anything painted with Edit.

| Icon | Does |
|---|---|
| Curved arrow | Stick left/right changes LONG (right lowers it), up/down changes LAT (up raises it). Fire ends. |
| Double arrow | Stick up/down changes DIST. |
| Magnifying glass | Stick up/down changes MAG (up is larger; slowly at first, faster the longer the stick is held). After a figure is loaded, set MAG and H again: the view is back at MAG 0750 with hidden lines shown. |
| Four arrows | Moves the picture: push the way you want it to go. Takes effect at the next redraw. |
| **H** | Hidden lines on/off, at the next redraw. |
| Eye | Draws the view. |
| Backwards R | AUTO VIEW (animation, below). |
| Left arrow | Main menu. |

## Main menu

| Icon | Does |
|---|---|
| **C** | CREATE: back to CREATE FIGURE 1 with a blank drawing area. Save first. |
| Eye | VIEW FIGURE. |
| Box | Clears the drawing area. The figure stays in memory. |
| **E** | EDIT, the paint editor. |
| Cassette | SAVE / LOAD (tape or disk). |
| Circle | OPTIONS. |
| **Q** | Quits to BASIC at once. |

## Edit (the paint editor)

EDIT works on the picture on the screen only. It does not change the figure, so keep the result by saving a **screen** file, and do it after the last redraw. Read-outs: BRUSH TYPE, SHADE, FIGURE, SLICE.

The tools draw **from where the cursor is when you choose them**, so place the cursor first with the move tool.

| Icon (from the top) | Does |
|---|---|
| Octagon | Asks for a FIGURE number (stick up/down, fire) and then a SLICE number. Only numbers that exist are accepted: with any other, fire does nothing. |
| Four arrows | **Move the cursor.** Read-outs X CORD and Y CORD. Fire returns to the menu. |
| **TEXT** | Type at the cursor; the letters appear as you type. **Return** ends. Fire does not. C, D, F, R, T, X, 5 and 6 do not register (see *Keyboard*). |
| Dotted arrow | **Line**: move the cursor to the far end and fire. The line is drawn from the start point and the menu opens again. |
| Wavy arrow | **Freehand**: a trail is drawn wherever the cursor goes. Fire ends. |
| Patterned disc | **Fill**: set SHADE (stick up/down), fire, move the cursor to the area, fire. The area around the cursor is filled with the pattern, outwards until lines stop it. It is slow, and on the open background it floods a large part of the screen. |
| Brush | **Brush type**: set BRUSH (stick up/down, starts at 1), fire. The freehand tool then draws with it; 3 is a broad stroke, and some numbers draw nothing. |
| Left arrow | Main menu. |

There is no undo. Save the screen before a fill.

## Options

Each of the first six draws something into the picture as soon as you choose it. To get rid of them, clear the drawing area (the box in the main menu) and draw the view again.

| Icon (from the top) | Does |
|---|---|
| Dashed box | A dashed frame round the drawing area. |
| Box | A frame; on a clear screen nothing shows. |
| Corner, top left | A line along the top and one down the left side, a little in from the edges. |
| Corner, bottom left | A line down the left side and one along the bottom. |
| Cross | A line across the middle and one down the middle. |
| Grid | A grid, six squares across and five down. |
| **C** | ZONE and COLOUR: set the ZONE number with up/down and fire, then a COLOUR number appears to be set the same way. The program does not say what the zones are. |
| Left arrow | Main menu. |

## Auto view and animation

The backwards R in VIEW FIGURE opens **AUTO VIEW**, "CHANGE BY": how much the view changes from one frame to the next. All its read-outs start at zero: HIDDEN, LAT, LONG, DIST, MAG.

Its icons are the rotate, distance, magnify and H tools as in VIEW FIGURE, then **I**, **+**, **−** and an arrow leaving a box. With the rotate tool, a push of the stick sets LAT or LONG per frame; fire ends. The last icon goes on to **ANIMATE FRAME**:

| Icon | Does |
|---|---|
| **F** | Stick up/down sets FRAMES (36 at first). Watch the number while you push: it can fall faster than the pushes. |
| **R** | Switches RESTART between 0 and 1. |
| Clock | Stick up/down sets TIME (50 at first). |
| **G** | Go. The screen shows `COMPILE` and a frame number while the frames are prepared, then `ANIMATE`. |
| Left arrow | Back. |
| Backwards R | As its picture: back to AUTO VIEW. |

Compiling is very slow on a 1 MHz machine, because every frame is a whole view. Set few frames, and don't let FRAMES run down to 0000: then the screen stays at `COMPILE`, frame 001.

## Saving and loading

The SAVE/LOAD screen shows the mode (a `1` beside SAVE or LOAD) and the device, **C** (cassette) or **D** (disk). It starts at SAVE, cassette.

| Icon | Does |
|---|---|
| Cassette | Chooses tape; choosing it again switches SAVE/LOAD. |
| Floppy disk | Chooses disk; choosing it again switches SAVE/LOAD. So the first choice after start shows **LOAD**, the second SAVE. |
| Cube in a box | The **screen** (`.scr`): the picture as it is, with the menu panel. |
| Plain cube | The **figures** (`.fig`). |
| Left arrow | Main menu. |

After choosing a cube, type a name of up to eight characters and press Return. **Eight keys do not work: C, D, F, R, T, X, 5 and 6** (see *Keyboard*). When the drive stops, the menu is still open on the cube you used; firing on it again asks for another name. The name is filled out with `@` in the directory: `AB` becomes `AB@@@@@@.FIG`. Check it on the screen before Return, and load with the same name.

**Finish every save.** The program leaves a new file open: the directory shows `*PRG` with 0 blocks until the drive is used again. Straight after saving, switch to LOAD and load the file back. A second save also closes the file before it, but the last one still needs a load.

A loaded `.fig` replaces the figure in memory, but the screen does not change until you view it (main menu eye, then the eye in VIEW FIGURE). A figure saved with two or more slices comes back exactly. A loaded `.scr` replaces the whole screen with the saved picture.

## Keyboard and printing

Apart from names and text, the joystick does everything.

The program sets one line of the C64's keyboard port as an input, so that the joystick in port 2 reads properly. The eight keys on that line, **5 R D 6 C F T X**, therefore never register, in file names or in text. Choose names without them.

**P** and **Q** are printing keys, for a printer on the user port (going by the program's code). While a name or text is being typed they are ordinary letters. At the main menu, with a user-port printer attached in VICE, pressing P and then Q sent nothing to it, and the program carried on.

## Files

- `NAME.fig`: figures. A program file that loads at $0400, 7169 bytes, holding every corner's X, Y and depth Z and where the last view put it.
- `NAME.scr`: the hi-res screen, a program file that loads at $6000, 8193 bytes; the first 8000 bytes are a plain C64 bitmap (320 × 200).

The program writes no other format.

## Traps in short

- Letters missing from a name or text: C, D, F, R, T, X, 5 and 6 do not work.
- Scattered lines in the 3D view: the figure has only one slice.
- A `*` file in the directory: the save was never finished by another disk operation.
- Nothing changes after altering LAT, LONG, DIST or MAG: choose the eye.
- Painting vanished: the view was redrawn. Save the screen first.
- A menu choice seems ignored: the program was still drawing or loading; wait and repeat.
