# Using First CADD 1.0 (Atari ST, Generic Software, 1985)

[![A porch rail with sawn balusters](pictures/first-cadd-atari.png)](https://youtu.be/Xk8_iCO_CkY)

First CADD is a small two-dimensional drafting program from Generic Software for the Atari ST. You work by typing two-letter commands (or picking them from a menu at the right) and placing points with the mouse or by typing coordinates. It has lines, circles, arcs, ellipses, curves, text made of its own stroke fonts, reusable components, 256 layers, measuring, and printing to dot-matrix and laser printers. It saves its own `.DWG` files and can write a drawing out as readable text.

No manual comes on the disk. This guide describes the monochrome (640 × 400) screen.

There's a [film of drawing a porch rail](https://youtu.be/Xk8_iCO_CkY) in it.

## Getting it running

The disk holds `CADD.PRG` (the program), `CONFIG.TOS` (setup), `CONFIG.FIL` (saved settings), `CONVDWG.TTP` (drawing converter), `MAIN.FNT` (the text font), `VIDEO.MNU` (the on-screen menu), `READ.ME` and a folder `PRINTERS` of printer drivers.

In the Hatari emulator, choose a monochrome ST with TOS or EmuTOS, then either use the disk image, or copy all the files and the `PRINTERS` folder into one folder on an emulated hard disk. Run `CADD.PRG` from that folder: it must find `CONFIG.FIL` and `VIDEO.MNU` there. There is no password, key disk prompt or date check.

If you work from floppy disks, check that the drive door is closed before the program reads or writes.

## Starting a drawing

1. Start `CADD.PRG` and press any key at the title screen.
2. At `ENTER A DRAWING FILE NAME >>>` type a name of up to 8 characters, without an extension, and press Return.
3. For a new drawing answer `Y` to `IS THIS A NEW DRAWING (Y,N) >>>`.

## The screen

- **Top line:** cursor position `X`, `Y` and the difference from the last point, `△X`, `△Y`, in your units.
- **Right:** the video menu, headed `* ROOT DIR`. Move the cross to the right onto a group so that it lights up and press the **right** mouse button to open it; pick a command the same way. `ROOT DIR` goes back.
- **Bottom:** the prompt `ENTER A COMMAND >>>`, and under it the status lines: drawing name, current layer, zoom (`1: n`, where a smaller n is closer), memory used, line type, line colour, and `PEN IS UP` or `PEN IS DOWN`.

A new drawing is 36 × 24 inches, with the origin (0,0) at the bottom left.

## How to work

### Commands
Type the two letters at `ENTER A COMMAND >>>`. They act at once; do not press Return. The command then asks for what it needs on the prompt line. Values and names are ended with Return; where a value is shown in brackets, Return keeps it. Yes/no questions take `Y` or `N`. Escape cancels a prompt that will not go away, for instance after you have typed letters that are not a command.

### Placing points
- **Mouse:** move the cross and click the left button.
- **Typed, from the origin:** type `MO`, then `x,y` and Return. The text appears after `MANUAL ENTRY / ORIGIN`.
- **Typed, from the last point:** `MR`, then `dx,dy`.
- **Typed, from the base point:** `MB`, then `dx,dy`. Set the base point first with `BP`.
- **On an existing point:** put the cross near it and press **F1** (the key is set to `NP`, nearest point).
- **Grid:** `GS` sets the spacing, `DG` shows the grid, `SG` makes points snap to it.
- **Tolerance:** `TO` sets a distance and `ST` turns snapping to tolerance on and off.

All three typed forms work whenever a command asks for a point or a window corner. They do **not** work at yes/no, name or number prompts: the letters go into the answer.

### The pen
Left clicks in the drawing area while the program is waiting for a command draw line segments from point to point; the status line then says `PEN IS DOWN`. Click the **right** button in the drawing area, or type `PU` (pen up), to stop. A left click on the menu does not pick the entry: it places a point. Typing `MO` at the command prompt only moves the last point.

## A first drawing

This makes a plate with a hole and a label, saves it and leaves.

1. Start a new drawing called `FIRST`. Type `ZL` to see the whole sheet.
2. Type `RE`. At the corner prompts type `MO4,4` Return and `MO12,10` Return.
3. Type `C2`. For the centre type `MO8,7` Return, for a point on the circle `MO10,7` Return.
4. Type `TS`, then `1` Return (text 1 inch high).
5. Type `TP`. Give the start point `MO4,11` Return, type `PLATE`, and press Escape.
6. Type `MD`, then `MO4,4` Return and `MO12,4` Return: the distance shown is 8 (perhaps with a few millionths over). Press Escape.
7. Type `SD`, press Return to accept the name, and you have `FIRST.DWG`.
8. Type `QU`, answer `N` (it is already saved), then `Q`.

To open it again, start the program, give any new name, then type `ED`, `Y`, Return to make sure the screen is empty, and `LD`, `FIRST`, Return.

## All commands

The names in capitals are the headings of the video menu.

### DRAW
| Keys | Command | What it asks for, and what it does |
|---|---|---|
| `PO` | Point | One location. Drawn as a small cross. |
| `SL` | Straight line | Starting point, next point. Typed points give one segment per `SL`. |
| `RE` | Rectangle | Two opposite corners. |
| `RP` | Regular polygon | Centre, one corner, then `ENTER THE NUMBER OF SIDES`. |
| `C2` | Circle, 2 points | Centre, then a point on the circle. |
| `C3` | Circle, 3 points | Three points on the circle. If they lie in a straight line the result is unpredictable. |
| `A3` | Arc, 3 points | Three points on the arc: start, one in between, end. |
| `A4` | Arc from centre | Centre, start, a midpoint, end. Saved as a three-point arc. |
| `EL` | Ellipse | The two ends of the major axis, then the two ends of the minor axis. |
| `CU` | Curve | A series of points; the curve passes through them. Type `PU` to finish. With too few: `NOT ENOUGH POINTS TO CONSTRUCT A CURVE`. |

### COMPONENTS
A component is a named group you can place again and again.

| Keys | Command | What it asks for, and what it does |
|---|---|---|
| `CW` | Create | Two corners of a window round the objects, a name, and a reference point. The originals stay as they are. |
| `CP` | Place | A name, then `ENTER PLACEMENT LOCATION`. |
| `PC` | Place current | Asks only for the location and places the current component again. |
| `CS` | Scale | X scale, then Y scale, for the placings that follow. |
| `CR` | Rotate | Angle in degrees for the placings that follow. |
| `CV` | Save | A name, then the file name (`NAME.CMP`; Return accepts). |
| `CL` | Load | A name; reads `NAME.CMP` into the drawing's list, ready for `CP`. |
| `CX` | Remove | A name, then a warning and `Y`/`N`. Removes the component **and every placing of it**. |

Scale and rotation stay in force until you change them, so check them if a component comes out turned or enlarged. The menu also has a `COMP LIST` entry. There is a limit on the number of components (`NO MORE COMPONENTS ALLOWED`, program text), and a name can be used only once (`ALREADY DEFINED`, program text).

### TEXT
| Keys | Command | What it asks for, and what it does |
|---|---|---|
| `TP` | Place text | A starting point, then characters. Return starts a new line underneath; Escape ends. |
| `TS` | Size | Character height in drawing units (starts at 0.25). |
| `TR` | Rotation | Angle of the text line in degrees, anticlockwise. |
| `TK` | Text colour | A colour number for new characters. |
| `FS` | Font select | A font name (`NAME.FNT`). If there is no such file it asks `IS THIS A NEW FONT ? (Y,N)`. It may then ask `LOAD FONT NOW ?`. |
| `TD` | Define start | The character to define. A grid screen for one character appears; draw it with lines and arcs. The cell is about three quarters as wide as it is high, origin bottom left. |
| `TE` | Define end | Ends the definition: `CHARACTER DEFINITION ENDED FOR: x`. The font file is written. |
| `TF` | Fast text | On/off. While on, each character is drawn as a small cross after the next redraw (`RD`), which is quicker. Type `TF` again to bring the text back. |
| `TV` | Text view | Asks you to place a window. It turns on the display of text that `TF` had turned off. |

To make your own font: `FS`, a new name, `Y`; then for each character `TD`, the character, draw, `TE`. Select `MAIN` with `FS` to go back to the standard lettering. A character with no definition gives `CHARACTER NOT DEFINED`.

### ZOOMS
| Keys | Command | What it asks for, and what it does |
|---|---|---|
| `ZA` | All | Fits everything drawn to the screen. |
| `ZL` | Limits | Shows the whole sheet. |
| `ZW` | Window | Two corners. |
| `ZV` | Value | A magnification (2 gives `ZOOM 1: 0.500000`), then a new centre. |
| `ZU` | Up | A centre; twice as close. |
| `ZB` | Back | A centre; twice as far. |
| `ZP` | Previous | Returns to the previous view. |
| `PA` | Pan | A point, which becomes the centre of the screen. |
| `RD` | Redraw | Draws the screen again. |
| `BR` | Backwards | On/off: redraws the newest objects first. `READ.ME` calls it `BA`; the program answers to `BR`. |

Messages `ZOOM TOO SMALL` and `ZOOM TOO BIG` mean you have reached the end of the range.

### FIND CMDS
| Keys | Command | What it does |
|---|---|---|
| `FD` | Find drawing | Opens the GEM file selector on `*.DWG`. |
| `FC` | Find component | The same for `*.CMP`. |
| `FF` | Find font | The same for `*.FNT`. |

Close the selector with its Cancel button; Escape does not close it.

### LINE EDITS
These act on whatever object is under the point you give. If nothing is there: `OBJECT NOT FOUND !!`.

| Keys | Command | What it asks for, and what it does |
|---|---|---|
| `LB` | Break | Two points on a line; the piece between them is removed. |
| `LG` | Change | A point on an object, then line type, colour and layer for the whole object. |
| `LE` | Erase | A point on the object. |
| `LM` | Move | A point on the object, then `ENTER A NEW REFERENCE POINT OR OFFSET`: where that point should go. |
| `LC` | Copy | As `LM`, then the number of copies (1–100). |
| `LK` | Colour | Line colour for new objects. |
| `LT` | Type | Line type for new objects: 0 solid, 2 dashed, 3 dotted. |
| `LL` | Erase last | Removes the object drawn last. |
| `MP` | Move point | One defining point of an object, then its new location. A rectangle corner moves by itself. |
| `AL` | All layers | On/off: `EDIT ALL VISIBLE LAYERS`. |

### WINDOW EDIT
You give two corners. Only objects lying **wholly inside** the window are taken.

| Keys | Command | What it does |
|---|---|---|
| `WG` | Change | New line type, colour and layer for everything in the window. |
| `WE` | Erase | Erases them. |
| `WM` | Move | Asks `DO YOU WANT STRAIGHT LINE STRETCH (Y,N)`, a reference point in the window and its new location. Answer `N` for a plain move. With `Y`, ends of straight lines move; a rectangle does not stretch. |
| `WC` | Copy | Reference point, new point, number of copies. Each copy is one more step the same distance. |

Things that are to be stretched (slanted text, rescaled components) should not contain arcs or circles, or they will look wrong; use curves instead.

### LAYERS
| Keys | Command | What it does |
|---|---|---|
| `LS` | Current | `SELECT CURRENT LAYER`, 0–255. |
| `DL` | Display | `DISPLAY ALL LAYERS ?` With `N`, type layer numbers one at a time, Escape to finish, then choose the current layer. |
| `AL` | All layers | Lets editing act on all visible layers, not only the current one. |

### DRAWING
| Keys | Command | What it does |
|---|---|---|
| `LD` | Load | Reads a `.DWG` and **adds** it to what is on screen. A single dashed line can look solid just after loading; `ZL` shows the dashes. |
| `SD` | Save | Writes `NAME.DWG`; Return accepts the offered name. |
| `SA` | Save ASCII | Writes `NAME.TXT`. |
| `PD` | Plot | Prints; see below. |
| `ED` | Erase drawing | After a warning and `Y`, clears the drawing **and its components**. |
| `OR` | Re-origin | A point, which becomes 0,0. The whole drawing moves. |

### CONTROLS, GRIDS and DISPLAY
| Keys | Command | What it does |
|---|---|---|
| `TO` | Tolerance | The tolerance distance (starts at 0.25 inch). |
| `ST` | Snap to tolerance | On/off. |
| `LI` | Limits | The sheet's height, then width. (**Not** "line".) |
| `BP` | Base point | Shows the current one and asks for a new one, used by `MB`. |
| `FA` | Fast arcs | Asks `SET ARC SIDES`: circles and arcs are shown with that many sides (3 makes a circle a triangle). Type `FA` again to turn it off. The drawing itself is not changed. |
| `GS` | Grid size | Grid spacing. |
| `SG` | Snap to grid | On/off. |
| `DG` | Display grid | On/off. When zoomed out it shows only some grid points, or says the grid is too small or large to show. |
| `DM` | Video menu | On/off. Off gives the drawing the full width. |
| `DR` | Reference points | Show or hide. |
| `DC` | Construction points | Show or hide. |
| `DP` | Standard points | Show or hide. |
| `DA` | Absolute coordinates | Show or hide `X`, `Y`. |
| `DD` | Delta coordinates | Show or hide `△X`, `△Y`. |
| `DS` | Status line | On/off. |
| `RB` | Rubber banding | On/off. |
| `DK` | Display text colour | A colour number for the program's own screen text. |
| `SR` | Screen ratio | Width, then height, of your monitor's picture in inches (starts at 8 × 5). Set them to the measured size to correct the proportions of the picture. |
| `CZ` | Cursor size | A number (starts at 5; 12 is clearly larger). |

### UTILITIES and MEASURE
| Keys | Command | What it does |
|---|---|---|
| `QU` | Quit | Asks `SAVE CURRENT DRAWING`, then `C` to continue or `Q` to quit. |
| `MO` `MR` `MB` | Manual entry | A typed point from the origin, the last point, or the base point. |
| `NP` | Nearest point | Takes the existing point nearest the cross (F1). |
| `PU` | Pen up | Ends a run of lines or a curve. The right mouse button in the drawing area does the same for lines. |
| `MD` | Distance | Point after point, with a running total. Escape ends. |
| `MA` | Angle | A point at the base of the angle, then a point on it; gives the direction measured from the X axis. |
| `MV` | Area | Corner after corner, then `PU`: `AREA = ... SQUARE"`. |

## Printing (plotting)

Choose your printer first in `CONFIG.TOS`. Then, with the drawing on screen, type `PD` and answer:

1. `SET PAPER WIDTH` (8 inches offered) and `SET PAPER LENGTH` (10 inches).
2. One of `V` (print the current view), `F` (fit the drawing to the paper) or `S` (give a scale).
3. With `S`: `PLOT SCALE ( 1: ? )`, then `PLOT ORIGIN` (Return for 0,0), then `ROTATE 90 DEGREES ? (Y,N)`.
4. `PREVIEW DRAWING ON THE SCREEN ? (Y,N)`. With `Y` you see the page edge on the drawing, then `PLOT SIZE`, `SCALE`, `ORIGIN` and `PLOT THIS DRAWING ? (Y,N)`.

**Trap:** after `F`, answering `N` to the preview question starts printing at once.

While printing the screen says `HIT <ESCAPE> TO QUIT !`. A full page of graphics takes some minutes, and Escape may not stop it quickly. There is no "plot to file" choice; in Hatari, set a printer output file and the printer data lands there.

## Setting up with CONFIG.TOS

Run `CONFIG.TOS` from the GEM desktop. Choose by number and press Return.

1. **Select a Printer.** Numbered pages of drivers (Return for the next page): AMT, Anadex, Brother, Centronics, C.Itoh, Dataproducts, Datasouth, DEC, Diablo, Epson (low, medium, high, very high), Facit, Fujitsu and, going by the driver files in `PRINTERS`, also Gemini, Genicom, HP LaserJet, IBM, NEC, Okidata, Panasonic, Star, Toshiba and others.
2. **Change the Default Drawing Parameters:** grid size, grid display and snap; tolerance and tolerance snap; absolute and delta coordinate display; construction and reference points; video menu; status line; rubber banding; drawing units (**Metric**, shown in mm, or **English**, inches).
3. **Set Keyboard Function Key Commands:** a two-letter command for each of F1–F10. As supplied, F1 is `NP` (nearest point), F2 is `LE` (erase), and the rest are unassigned (`AA`).
4. **Set Drawing Size:** height and width of the sheet. Give the largest real size of the thing to be drawn, not the paper size.
5. **Set Color Selection:** cursor, screen text, line and drawing text colours.
6. **Exit to GEM.** Answer `Y` to `DO YOU WISH TO KEEP THE CHANGES?` to write `CONFIG.FIL`. With `N` it asks whether to abort the session; `Y` leaves without saving.

If the program reports `ERROR DETECTED ON CONFIGURATION`, `CONFIG.FIL` is not in the current folder.

## Files

| Extension | What it is |
|---|---|
| `.DWG` | The drawing (binary). |
| `.TXT` | The drawing as text, from `SA`. |
| `.CMP` | One component, from `CV`. |
| `.FNT` | A stroke font. |
| `.BAK` | Named in the program's messages as the previous copy of a file. Do not count on one being made. |

Saving over an existing file asks `FILE EXISTS, OVERWRITE OR RENAME (O/R)`. Answer it before typing anything else.

A `.DWG` or `.CMP` is a plain run of 10-byte records with no header, ending (in the ST form) with `FF FF` and eight zero bytes. Numbers are big-endian, coordinates in Motorola Fast Floating Point. View, limits and layer settings are not stored in it. Text is stored letter by letter, together with the shape of each letter used.

The `.TXT` file lists each object with its coordinates to six decimals. Small errors such as `10.000005` come from the text conversion. It gives only three of an ellipse's four points, so keep the `.DWG` as the master. No command reads the text file back in.

There is no DXF or IGES import or export.

### Moving drawings to and from the PC

`CONVDWG.TTP` converts drawings between the Atari ST and IBM PC forms, in either direction. Double-click it on the desktop and type the parameters:

    SOURCE.DWG TARGET.DWG

It works on components (`.CMP`) too. The PC form is the same list of records with PC byte order and numbers, without the end record, as used by Generic Software's PC drafting programs (Generic CADD). Do not load a PC-form file into First CADD without converting it first. A file converted to the PC and back loads normally.

## Limits and messages

- Drawings are held in memory. `DRAWING TOO LARGE FOR MEMORY` or `DRAWING TRUNCATED` can appear on loading, and `YOU ARE OUT OF STORAGE SPACE !!` forces a save.
- `BREAK POINT NOT FOUND`, `BREAK POINTS TOO CLOSE`, `POINT CANNOT BE LOCATED`, `COMPONENT NOT DEFINED` mean what they say.

## Traps

1. `LI` is limits, not line. A line is `SL`.
2. The menu is picked with the right button. If lines appear where you only meant to click, the pen is down: right-click in the drawing area or type `PU`.
3. `LD` adds to the current drawing and keeps the old name. Type `ED` first, and give the right name when you save.
4. After `PD` with `F`, `N` at the preview question prints immediately.
5. Window edits ignore anything that sticks out of the window.
6. Component scale and rotation carry over to later placings.
7. `ED` also throws away loaded components, and `CX` removes all placings. **Save before `CX`, and make sure every placing is on the current layer.** With one on another layer and `AL` off, saves can write an empty 10-byte `.DWG` and `SA` can freeze, until you start the program again.
8. Keep a `.DWG` before using `OR`, which moves everything, and save often.
9. Save with `SD` before using `SA`: writing the text file has been seen to freeze the program.
