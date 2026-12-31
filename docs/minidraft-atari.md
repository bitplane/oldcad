# Using MiniDraft 1.10 (Atari ST drafting program, 1992)

[![The front of a brick smokehouse](pictures/minidraft-atari.png)](https://youtu.be/tVHOCoH9RTU)

MiniDraft is a small 2D drafting program for the Atari ST, written in assembler by Jim (J.H.) Taylor of Sunderland, England. It draws lines, circles, arcs, boxes, polygons, ellipses, polylines and text, has libraries of architectural, mechanical and electrical symbols, and prints on 9 or 24 pin dot matrix printers. Its manual thanks Joe Connor of Colchester and Lancelot Dow of London for help and criticism.

This guide describes the freely passed-on version, which the manual calls the "PD version". Some functions are switched off in it: see [What the unregistered version refuses](#what-the-unregistered-version-refuses).

There's a [film of drawing a brick smokehouse front](https://youtu.be/tVHOCoH9RTU) in it.

## Getting it running

The distribution holds:

| File | What it is |
|---|---|
| `MINIDRAF.PRG` | the program |
| `MINIDRAF.RSC` | menus and dialogs; keep it beside the program |
| `MINIDRAF.DOC` | the manual, Oct 1992 |
| `DRAWINGS` | a folder of example drawings (`.DBD`) and blocks (`.BLK`) |

It needs an Atari ST or STE and is meant for the monochrome 640×400 screen; the manual says it also runs in colour and on enlarged screens. Double click `MINIDRAF.PRG`.

To run it today, use the Hatari emulator: machine ST, 1–4 MB, monochrome monitor, a TOS or EmuTOS ROM, and a folder on your computer mounted as the hard disk C: with `MINIDRAF.PRG`, `MINIDRAF.RSC` and a folder named `DRAWINGS` in it. **Make the `DRAWINGS` folder:** the file selector for saving and loading opens at `C:\DRAWINGS\`, and without the folder you get an error. It works with EmuTOS 1.4.

## The screen

- **Menu bar:** Desk, File, Edit, Graphics, Tools. Menus drop down when the pointer touches the title.
- **Status line**, at the right of the menu bar:
  - `Mag:1 :1` is the view scale, magnification: reduction.
  - `Mem:120000` is free drawing memory in bytes. It falls as you add things (a circle takes 14 bytes). While you draw lines it is replaced by `Angle:`, the angle of the line.
  - `X:` `Y:` is the pointer's position measured from the **reference marker** (the small quartered circle), X to the right and Y **upwards**. It shows while you are placing something. All sizes are in screen pixels at 1:1.
- **Icon column** at the left, from the top: house (Architectural library), gear wheels (Mechanical), circuit (Electrical), line, circle, arc, ABC (text), box, polygon, ellipse, elliptical arc, polyline, magnifying glass (mark and zoom), eye (full view). The current drawing object is shown inverted. Clicking an icon does the same as the menu item (and opens its size box, where there is one). If a quick click does nothing in an emulator, hold the button a moment.

The working surface is 32,767 × 32,767 pixels; the screen is a window on it.

## Mouse and keyboard

- **Left button** places a point or an object. **Right button** cancels or ends what you are doing.
- **Space** is Graphics > Add: start drawing the current object.
- From the keyboard: Alt+Insert is the left button, Alt+Clr/Home the right button; Alt+arrows move the pointer 8 pixels, Alt+Shift+arrows 1 pixel.

In menus and in this guide, `^` means Control; the Alt key is shown in the menus by the Alternate symbol.

## A first drawing

1. **Line.** Line is selected when the program starts (it has a tick in the Graphics menu). Press **Space**: the pointer becomes a cross. Click where the line starts, move, click where it ends. The cross stays for the next line. **Right click** to leave. If a line is still stretching from the pointer, the first right click drops that line and a second one leaves.
2. **Box.** Choose **Graphics > Box** (or ^B). Type the width, press **Tab**, type the height, press **Return**. Press **Space**. The box hangs on the pointer **by its lower left corner**. Click to place it; every further click places another. Right click to stop.
3. **Text.** Choose **Graphics > Text** (^T), type a line of text, press Return, press Space, click where its lower left corner goes, right click.
4. **Save.** Choose **File > Save as..** The file selector opens at `C:\DRAWINGS\*.DBD`. Type a name such as `FIRST.DBD` and press Return.
5. **Quit** with File > Quit.
6. To get it back: start the program, **File > Load**, choose the file. It appears as a full view of the sheet (Mag 1:3). Press **Clr/Home** for normal size.

To correct a mistake, **Tools > Undo** removes the last thing added.

## Dialog boxes: read this first

The number boxes **remember what you typed last time, and new typing is added after it**. If a radius box already says `120` and you type `60`, you get `1206` or similar. Press **Esc** to empty the box before typing, and **Tab** to go to the next one. The file selector also keeps the last file name: press Esc before typing a new one.

Angle boxes look like `___._`. Type `30` for 30 degrees and `300` for 300 degrees. Angles run anticlockwise, with 0 pointing to the right (east).

## Graphics menu

**Add** (Space) starts placing the current object. Choosing an object from the menu only selects it (and asks its size, where it has one).

### Libraries: Architectural (^A), Mechanical (^M), Electrical (^E)

Each opens a box of small pictures. Click one, then **Ok** (Cancel leaves things as they were). The symbol goes into the **paste buffer**: use **Edit > Paste (F4)** and click to place it, as often as you like; right click to stop. Before placing it you can rotate, flip or scale it.

A small dot, usually at the bottom left of the picture, marks the point that sits on the pointer.

- **Architectural:** doors in several widths (marked 30×72, 34×72, 66×72), door swings in plan, windows, and bathroom fittings.
- **Mechanical:** drawing symbols such as diameter, straightness, flatness, roundness, position, parallel, perpendicular, angle, concentricity, plus/minus, surface finish marks and springs.
- **Electrical:** resistors, capacitors, diodes, switches, transistors, lamps, earth, plugs, bridge rectifier, logic gates and an op-amp.

Symbols become ordinary lines, arcs and boxes in the drawing.

### Line (^L)

Space, click the start, click the end. The cross stays for the next line. Right click drops a line in progress; right click again leaves. `Angle`, X and Y are shown while you draw.

### Circle (^C)

Box **Circle**: `Rad`, the radius. Space, then the circle hangs on the pointer by its **centre**. Circles are filled with the current fill pattern. For an empty circle choose the blank fill, or draw a 0 to 359.9 degree arc.

### Arc (^R)

Box **Arc**: `Rad`, `Beg ang`, `End ang`. The arc is drawn anticlockwise from the beginning angle to the end angle and hangs by its centre. It takes the line attributes, so a thick circle is an arc with a large line width.

For a full circle use 0 and 359.9, not 0 and 360: flipping a 0–360 arc makes it vanish.

### Text (^T)

The text box has, from top and left:

- `Text:` one line of up to 59 characters, with a column ruler. A 60th replaces the 59th.
- **4, 6, 13, 26:** heights in pixels for **normal** text, and a set of style buttons (bold, light, slanted, underlined, outlined).
- **Four arrows:** direction of normal text. Only these four directions are possible.
- **VECTOR** button: use the built-in scalable font instead.
- **Bk:** black text; switched off, white text for use on black.
- `Vector text angle`: any angle.
- `Vector text size (%)`: percentage of a standard size. It must not be empty or 0 or the text is invisible.
- `Vector Font`: **Filled** or **Line** (single strokes, meant for drawings).

Normal (GEM) text cannot be taller than 26 pixels, however far you zoom in; vector text has no limit and can be filled, mirrored, rotated and scaled. Text hangs on the pointer by its lower left corner.

To use vector text: press the VECTOR button, set angle and size (Tab to reach them, Esc to empty them), choose Filled or Line, Ok, Space, click.

### Box (^B)

Box **rectangle**: `Width`, `Height`. It hangs by its lower left corner. (The manual says top left; version 1.10 uses the lower left.) Boxes are filled with the current pattern.

### Polygon (^P)

Space, click each corner, then **right click**: the shape is closed and filled. You need not return to the first point. A thick black frame can be made as one black-filled polygon that goes round the outer corners and then the inner ones.

### Ellipse (^I) and Elliptical arc (^O)

Box **Elliptical**: `H-rad` and `V-rad`, and for the arc `Beg ang` and `End ang`. They hang by the centre.

### Polyline (^N)

Space, click each point; each click ends one segment and starts the next. Right click ends the line, another leaves. A polyline uses less memory than separate lines. Marking it for cut or copy needs the whole polyline inside the rectangle.

### Regular Polygon and Regular Polyline

Both open a box titled **Regular Polygon**: `Radius` (centre to corner), `#Sides` (3–128) and `Angle` (turns the shape; at 0 one corner points right). An angle that carries a corner past 360 degrees goes wrong: 5 sides at 90 degrees come out skewed. The manual says to enter a diameter; the box asks for the radius.

Nothing appears after Ok. The shape is in the paste buffer: press **F4** and click to place its centre. The polygon is filled; the polyline is a closed outline. With many sides it makes a circle that draws much faster than a real one. The manual warns that the arithmetic is quick rather than exact.

## Attributes (Tools > Attributes, Alt+A)

Set these **before** drawing; they apply to what you add afterwards.

- **Fills:** three rows of patterns. The first is empty, the solid black one and a brick pattern (the one at the start) are in the top row; `WH` at the end of the third row is white with no edge.
- **The square at the right** shows the fill. Its dotted inner frame is the switch for the **outline** round filled shapes.
- **Lines:** six line styles (solid and five kinds of dash).
- **End styles:** for each end of a line, square, arrow or round. Choosing arrows at both ends gives a dimension-like line.
- `Width:` line thickness in pixels (Esc, then type). On screen an even width looks like the odd width below it, and round ends only show on thick lines. The line settings do not change the outline of a box.
- **Guide:** while on, new objects are marked as guides (below).
- **Bk:** black lines; off, white lines on black.
- **Rep, Tr, Xor, Rev:** how new objects mix with what is under them:
  - Rep replaces what is there.
  - Tr (transparent) sets only the object's black dots, so what is underneath shows through.
  - Xor inverts: where two lines cross, the point goes white.
  - Rev (reverse transparent) gives the negative of Tr on a black ground.

Ok keeps the settings, Cancel drops them.

### Guides

Any object except text drawn with the Guide button on is a construction guide. **Tools > Guides** switches their display, and they are left out of printouts unless **Print guides** is chosen. It is the program's only kind of layer; the manual promises 32 levels for a version 1.20. Remember to switch Guide off again. **Trap:** in version 1.10 as described here, a guide line disappears at the next redraw of the screen (after Clr/Home, a zoom or loading the file), whether or not Guides is ticked. It is still in the drawing and in the file, and Mem still counts it, so do not take an empty screen to mean an empty file.

## Edit menu: blocks and the paste buffer

Cut, Copy, Rotate, flips and Scale are grey until there is something to act on.

| Command | Key | What it does |
|---|---|---|
| Mark | F1 | Drag a rectangle from its top left corner. The marked area is shown inverted. Only objects wholly inside are taken. |
| Cut | F2 | Removes the marked objects into the paste buffer. |
| Copy | F3 | Copies them into the paste buffer. |
| Paste | F4 | The buffer hangs on the pointer; each click places a copy; right click ends. |
| Rotate | F5 | Turns the buffer 90° anticlockwise. |
| Vflip | F6 | Mirrors it left to right (about a vertical axis). |
| Hflip | F7 | Mirrors it top to bottom. |
| Scale | F8 | Box **Scale Block**: `Magnify` and `Reduction`. 2 and 1 doubles the size; 1 and 2 halves it. |
| Block Save | Alt+D | Writes the buffer to a `.BLK` file. |
| Block Load | Alt+I | Reads a `.BLK` file into the buffer; then Paste. |

The changes add up: after Rotate and then Vflip the buffer is both rotated and mirrored. Saved blocks are how you build your own symbol library. Identical objects lying exactly on top of each other cancel out visually when marked, because marking inverts the screen.

### Import and export

The menu offers **Import ASCII Text**, **Import ASCII CADja**, **IMG file** (grey, not available) and **Export ASCII CADja**. In the unregistered version all three of the others answer with the "facility is disabled" message.

In the full version, according to the manual: ASCII Text loads a plain text file into the paste buffer in the current text style; CADja import loads a CADja ASCII drawing (`.ASC`) into the buffer, turning its text into single-line vector text; CADja export writes the paste buffer (copy the drawing into it first) as a `.ASC` file, which CADja and other programs on ST, PC and Mac could read.

### Moving around the drawing

- **Mouse** (Alt+M): click a point of the drawing, then click where that point should be. The screen is redrawn. It stays in this mode until you right click.
- **Keyboard** (Alt+K): box **Sceen offsets** (spelled so) with `Horizontal` and `Vertical`; type new offsets for large jumps.

## Tools menu

| Command | Key | What it does |
|---|---|---|
| Undo | Undo | Removes the last object. Repeat to go further back. A pasted symbol can go in one step. |
| Uundo | Alt+Undo | Puts undone objects back, as long as nothing has been added, cut or pasted since. |
| Set Origin | ^F | Click a point: the reference marker moves there and X, Y are measured from it. |
| Last view | Alt+V | Goes back to the previous view, for example after a zoom or full view. |
| Units | ^U | `Magnify`, `Reduction` (the view only, not the data) and `Pixels/grid`, the grid spacing (10 at the start). |
| Attributes | Alt+A | See above. |
| Grid | ^G | Shows or hides the dot grid. |
| Snap | ^S | Points you place go to the nearest grid point. |
| Drawing Edge | ^J | Shows the edge of the sheet as a dotted line (on at the start). |
| Guides | | Shows or hides guide objects. |
| Help | Help | The list of keys. |

## Views and keys

- **Z** zooms in one step, **Alt+Z** out.
- **Arrow keys** page the view by 90% of the screen, **Shift+arrows** by 10%.
- **Clr/Home** returns to the starting position at 1:1.
- **Eye icon:** full view of the whole sheet. You can draw in it, less accurately.
- **Magnifying glass icon:** drag a rectangle from its top left corner to fill the screen with it; magnification up to 99.
- In Hatari the Atari keys Help, Undo, Insert and Clr/Home are reached through Hatari's keyboard mapping; if a key does nothing, use the menu.

## File menu

- **Clear:** new empty drawing. The paste buffer is kept. If the drawing has changed, you get `!! WARNING !! The drawing has been changed` with **Save**, **Lose** and **Cancel**. Load and Quit warn in the same way.
- **Load** (Alt+L): opens a `.DBD` drawing, shown as a full view; Clr/Home for 1:1.
- **Save as..** (Alt+S): asks for a name. Saving an empty drawing writes no file and gives no message.
- **Save:** writes to the current name without asking. It asks for a name only if there is none.
- **Hardcopy** (Alt+H): printing, below.
- **Quit** (Alt+Q).

Extensions are free; the author used `.DBD` for drawings and `.BLK` for blocks.

## Printing (Hardcopy)

The box **Hardcopy Options** holds:

- **9 Pin / 24 pin:** printer type (Epson codes).
- **1:3, 1:2, 1:1:** for 24 pin printers, one screen pixel is 1, 2 or 3 pins, so 1:3 prints at one third of the size of 1:1.
- **Portrait / Landscape.** Landscape turns the picture sideways on the paper. In a full view a dotted frame shows the area that will print: wide for landscape, narrow for portrait.
- **User Setup:** `Dots/col ±` (screen pixels across the page; a negative value puts further Y pages below instead of above, manual), `Columns/page`, `X pages`, `Y pages`, `Copies`.
- **Printer paper width:** A4, A5, A6, 80 column, 132 column.
- **Drawing size:** 2A (1189×1682 mm), A0, A1, A2, A3, A4, A5, A6, 80 (203×279 mm), 80a (203×297), 132 (335×279).
- **Auto setup:** works out the User Setup numbers from paper width and drawing size.
- **User:** take the numbers typed in User Setup.
- **Print guides:** print guide objects too.
- **Print** or **Cancel.** **Esc** stops a printout.

At the start it is set to 24 pin, 1:2, landscape, 719 dots, 125 columns, 1 × 1 pages, 80 column paper and sheet. Set the drawing size here even if you never print: it decides the sheet that the full view shows.

Large drawings are printed in strips to paste together. The manual says that in the PD version only one X page and one Y page are printed and Copies is not available.

In Hatari, turn on printer emulation and give it a file: the program's Epson graphics data goes into that file.

## What the unregistered version refuses

Choosing any of these shows **"MiniDraft v1.10 — This facility is disabled. Send in your registration fee to obtain the full version."** and then **"One-off registration fee £12. Registered users subtract fee already paid."**

- Edit > Import **ASCII Text**
- Edit > Import **ASCII CADja**
- Edit > **Export ASCII CADja**

Also limited, according to the manual: multi-page printing (Y page strips) and multiple copies. Import of IMG pictures is grey in the menu.

Everything else, including saving and loading drawings and blocks, works. Desk > About > **Registration** shows the fee.

## Desk menu

**About The MiniDraft...** gives the version, the author's address (12 West Drive, Cleadon, Sunderland), plans for the future (plotter output, more tools, image handling, more library shapes) and the buttons **Ok**, **Registration** and **History**. History lists:

- April 1992, v1.00: "Released (escaped)".
- August 1992, v1.10: manual updated, restorable undo, ASCII import, portrait printout, saving an empty file fixed, regular polygon, more library shapes, Home key, grid kept inside the window, large screens.

## Files

A `.DBD` file is a 64 byte header followed by one record per object. The header starts with a line of text naming the version: `MiniDraft v1.10 Aug 1992 J. Taylor`, or in files from earlier releases `MINIDRAF v0.30 Nov 1990 Jim Taylor` (also 0.40, 0.41, 1.00, 1.01). Then come the reference marker position, the view offsets, the printer settings, grid size and sheet size. Records are binary, big-endian: a type word (line 0, circle 1, arc 2, system text 3, box 4, polygon 5, ellipse 6, elliptical arc 7, polyline 8, vector text 9; high byte 1 for a guide), then coordinates as 16-bit words with Y upwards, angles in tenths of a degree, then attributes. A `.BLK` file is the records alone, measured from the block's reference point. Version 1.10 opens its own files; the example drawings include files with the older headers.

The only exchange format is CADja ASCII, which needs the registered version.

## Things that catch people out

- Old values stay in dialog boxes: Esc first.
- Nothing happens after choosing Regular Polygon, Regular Polyline or a library symbol: press F4.
- A right click is needed to leave drawing, pasting and Mouse mode; while in one of them the menus do not behave normally.
- Box hangs by its lower left corner; circle, arc, ellipse and regular shapes by the centre.
- A loaded drawing appears at one third size: press Clr/Home.
- A guide line vanishes from the screen at the next redraw.
- Without a `DRAWINGS` folder the file selector reports that it cannot find the folder or file.
