# Using CNC-CAD-CAM Package 3 (IBM PC DOS, 1995)

[![The blade of a canoe paddle](pictures/cnc-cad-cam-3.png)](https://youtu.be/OYwrYMm1Mro)

Brian Pfaffl's CNC-CAD-CAM Package 3 from Northland Multisoft contains two programs. **CNC-Trailblazer** is the graphical drawing and plotting program. **CNC-Transedit** lists, identifies, edits, prints and transfers machine program files. Trailblazer uses a two-dimensional working plane. You enter construction geometry, then choose a route through its intersections. Trailblazer saves the drawing and the route together and generates a separate G-code program.

These instructions are for the August 1995 version 3 distribution, run under DOS or in DOSBox-X.

There's a [film of drawing the blade of a canoe paddle](https://youtu.be/OYwrYMm1Mro) in it.

## Install and start

1. Unzip the package into a temporary directory on a writable DOS drive. Run `INSTALL C:` from that directory. It makes `C:\CNC` and `C:\CNC\MACHINE1`, copies the programs and places `CNC.BAT` at the root. The installer also accepts D: and E:.
2. From C:, type `\CNC.BAT`. Transedit opens in `C:\CNC\MACHINE1`. On the first start, acknowledge the missing parameter file and press Enter to accept each default field. If an identification form opens for the current file, Escape returns to the list.
3. In Transedit, press **F10** for a new drawing or **F9** to open the Trailblazer source corresponding to the selected file. The installed `TEMP.SRC` can be opened as `TEMP` from Trailblazer. For direct startup, change into the directory that will hold your drawings, then run `\CNC\TRALBLAZ`.
4. On the first Trailblazer start in a directory, press a key when prompted to make an output setup file. Accept the directory and enter the code identifiers, program start and decimal places. Enter accepts the displayed defaults. Then enter the drawing window limits.

The vendor lists an IBM AT-compatible 286 or later, 640 KB of RAM, MS-DOS or PC DOS 3.0 or later, VGA, a hard disk and a mouse. Use a DOS mouse driver on a physical PC. In DOSBox-X the built-in mouse works. Use a captured mouse or set `autolock=false` and `mouse_emulation=never` under `[sdl]` for an uncaptured pointer. Press **Esc** at the registration notices, including the one that can appear when opening the File panel. The startup **Not Registered** notice leaves the window fields active.

Registration reminders come up again and again: at the File panel, before sending or after receiving a file, and after some setup and print choices. The panel one reads **Register Now! … Press the ESC key to continue. Press any other key to print the Registration form.** The full-screen one reads **Press any key to print. Press ESC to continue.** Press **Esc**; another key sends the form to the printer.

## Coordinates and the drawing window

The left column has the current X and Y, a grid of command icons and the prompt for the active command. The large right pane is the drawing. Blue marks construction geometry, green marks the plotted path, and a deletion candidate turns red.

At **Window Size**, enter Min X, Max X, Min Y and Max Y, in that order. Use the same limits in X and Y for a square working area. With unequal spans the display can include space beyond the smaller entered span to preserve scale. X increases to the right and Y upward. Angles are in degrees, measured counterclockwise from the positive X direction. The top is 90°, the left 180°, and the bottom 270° or −90°.

Type the numbers into the prompt below the icons, pressing Enter after each field. A geometry tool stays selected so you can enter another object of the same kind. Right-click a shape in the work area to inspect its geometry. The right click has a different meaning when the current tool explicitly asks for it, such as when confirming deletion.

## Construction tools

Read each row of the three-column geometry grid from left to right, immediately below the coordinates. The geometric lines extend to the window edges. A finite edge, an arc and a rectangle are represented by the route you plot through the geometry.

| Grid position | Command | What to enter |
|---|---|---|
| Row 1, left | Vertical line | X. |
| Row 1, middle | Horizontal line | Y. |
| Row 1, right | Circle | Centre X, centre Y, radius. |
| Row 2, left | Angle | A point X and Y, then the direction in degrees. |
| Row 2, middle | Parallel line | Click the reference line, then give the signed offset. The manual measures the offset at 90° to the line's angle. The prompt calls it Z. |
| Row 2, right | Line from circle to circle | Click each circle near the desired point of tangency. |
| Row 3, left | Line from circle at angle | Pick a circle, give the angular position of the contact, then the line angle. |
| Row 3, middle | Circle at angle from a circle | Pick the reference circle, give the contact angle and the new radius. The manual says a negative radius selects the inverted solution. |
| Row 3, right | Radius between two lines | Pick each line near the intended contact, then type the radius. |
| Row 4, left | Delete geometry | Click a shape to highlight it red. Left-click to confirm, or right-click to cancel. A yellow dot in the icon means **R** can restore the last deleted geometry. |
| Row 4, middle | Circle-and-line tangent icon | The August 1995 copy displays **Included within Registered Version Only** when you select it. |
| Row 4, right | Radius between two circles | Pick both circles near their intended contacts, then give the radius. |

## Plot a line and a box

This example starts with an empty drawing and makes a single route. The first finite line joins the box at its upper-left corner.

1. Use Min X **−1**, Max X **5**, Min Y **−1**, Max Y **4**.
2. Select the vertical line icon and enter **0** and **2**, each followed by Enter. Select the horizontal line icon and enter **0**, **2** and **3** the same way.
3. Click the **pencil**. Click close to the intersection (0,3) to establish the start. Click near (0,2) to make the one-unit line.
4. Continue by clicking at (2,2), (2,0), (0,0) and back at (0,2). The plotted route turns green. Use the top-left readout to locate the pointer, and the **Plot Path #** and **Heading/Origin** readouts to see what the program picked.
5. Click the disk icon, dismiss the registration reminder with Esc if it appears, type a name such as **LINEBOX**, and click **SAVE**. To reload, use the same name and click **LOAD**.

Click near the intersection, on the geometry you want to include in the route. Start at a line-line crossing. If Trailblazer chooses the wrong crossing or says **Not found**, undo with **D** or the crossed-out pencil, then retry. Zoom in or temporarily delete nearby construction geometry if the program keeps choosing it. The **line/circle indicator** shows the kind of geometry at the last plot selection. When coming from a line and following a circle, select near the circle on the next move. A move follows a circle only when the point before it was picked on that circle; otherwise it comes out as a straight `G01` chord.

**Trap: a starting point where two circles cross.** Start on the circle whose centre is to the **left** of the crossing. If you pick the other one, the program can take a wrong point and gives no warning: with circles of radius 2 at (−1,0) and (1,0), a start at the crossing (0, 1.732) picked on the right-hand circle is saved as (2, 1.732). The order in which the circles were entered makes no difference. Crossings of a line and a circle come out right. Read the generated coordinates before cutting metal. The clockwise/counterclockwise choice stays as you left it when you start a **NEW** drawing, so check it before plotting an arc. Click the two curved arrows to toggle clockwise and counterclockwise. The active arrow is blue. A full circle needs multiple arc moves. The same two endpoints on a circle can give a short or a long arc depending on direction.

## File, tool passes and additional code

The disk icon opens the file panel. Enter up to eight DOS characters as the base name, without an extension. **LOAD** reads the active tool's source, **SAVE** writes it and regenerates machine output, and **NEW** starts empty geometry and prompts for a window. **ESC** closes the panel. Saving under a name that already exists asks **File exists Overwrite?** with **Yes** and **No**. Saving a drawing with no geometry shows **File not found** and writes nothing. The **Tool** box takes two characters, so tool numbers run from 1 to 99 (typing 100 gives tool 10). On a fresh start the **Tool** box can read 0 when you load your first drawing; the tool 1 source (`.SRC`) is what is loaded. Click the desired action on screen. The underlined action depends on what you last did.

| Purpose | File |
|---|---|
| Editable geometry, plot, window and added words for the first tool | `NAME.SRC` |
| Editable source for Tool 2 | `NAME.S02` |
| Generated blocks for individual tools | `NAME.@01`, `NAME.@02`, and so on |
| Combined machine program | `NAME.CNC` |

The **Tool** box lets you change the number before loading or saving. Leave the first drawing as Tool 1. Save the same name with Tool 2 to retain a second editable source and append its block to the combined program. Each tool has its own full source and is opened by entering its number before clicking LOAD. Only the tool 1 block begins with the program start word. Transedit's F9 opens the first source of a selected `.CNC`; with the machine code alone it reports **Source file not found!** Open machine code as text in the Transedit editor.

For **Add Code**, open the File panel and click **Add Code**. Click near a plotted point to select its numbered row. The X/Y readout identifies that row. Type the words in the **Code** field and click **Add Code** to set them. Escape from the editor using the on-screen **ESC**. After saving, the words are stored in the source and appended to that row of the generated tool block. A word holds 12 characters; the rest is cut off. For example, `F123` at point 3 of Tool 2 in the box example is added to the line reaching (2,2) in block `N02`.

Use the Add Code panel to review code before saving a new drawing. **NEW** can leave an added word behind in a plot slot that the next drawing reuses; restarting the program gives a clean start. To keep geometry independently of the generated code, keep the editable source for each tool. Keep all the numbered code blocks with the project if you intend to regenerate the combined output.

## View, run, print and exit

| Icon or panel | Controls |
|---|---|
| **XY** | **Mirror** X or Y, **Change** XY (exchange X and Y), **Window Area** (enter new limits), **Run**, **Setup code** (output settings) and **ESC**. Repeat a mirror to restore the coordinates. Mirror and exchange change the drawing and the path themselves. |
| **Printer** | **Source**, **Graphics**, **setup Form** and **ESC**. See Printing. |
| **Zoom** | The first icon in the lowest row. Enter a factor and then a centre, by X/Y or by clicking the work area. The manual gives a range of −50 to 50 and says 0 or 1 restores the normal view. Choose another icon to leave zoom. |
| **Replot** | The second icon in the lowest row. Refreshes geometry and path from memory. |
| **Calculator** | Memory and recall, reciprocal, square root, square, trig functions with an **Arc** key, arithmetic, percent and sign change. **Clear** resets the entry and **ESC** returns to drawing. |
| **Hand** | The exit panel: **CNC-Transedit**, or **Exit? Yes** (to DOS) and **No**. Save first. Esc from the drawing also brings up this panel. |

### Run: trace the path and send out points

**XY > Run** opens **Run Options**: **Go** traces the whole path, **Block** one block, **Step** one small increment. A yellow dot and the X/Y readout follow the tool. **Accuracy** (default `.0005`) is the length of one step in drawing units. **Esc** stops a run, which is otherwise slow: a 0.7-unit arc is 1419 steps.

**Output** opens **Run Output Options**: **Screen**, **Printer**, **Drive**, **Com port**, **setUp** and **ESC**. Click a destination (it gets a double border), click ESC, then Go. Screen only draws. The other three also write every step as a text line in drawing coordinates, not as G-code:

    X = 001.500400     Y = 001.999700

**Drive** writes the lines to `TEMP.OUT` in the working directory, **Printer** prints them and **Com port** sends them out of the serial port.

### Printing

The program prints to the parallel port; the manual names Epson-compatible 24-pin printers.

- **Source** prints the file name and geometry records on one page and the move blocks on the next.
- **Graphics** asks **All** (geometry and path) or **Path**, shows **Please wait** and sends 24-pin Epson graphics.
- **setup Form** prints a job setup sheet to fill in: Program Name (already filled in), Part Number, Part Name, Material, Customer, Date, Cycle Time and rows of boxes for the tools.

With no printer attached the program can sit at **Please wait**. In DOSBox-X, `parallel1=file file:print.prn` under `[parallel]` captures the output.

### Output setup

**XY > Setup code** asks for the following, in this order. Enter keeps the value shown; Backspace clears it. Esc leaves the screen. Each working directory has its own `CODE.DAT`.

| Prompt | Mill or EDM example | Lathe example (on the screen) | Effect |
|---|---|---|---|
| `Directory >` | | | Where the settings and code go. |
| `X Horizontal` | X | X | Letter written before the horizontal coordinate. Any name is taken, for example U. |
| `Y Vertical` | Y | Z | Letter before the vertical coordinate. |
| `I Hor Radius` | I | I | Letter for the horizontal arc-centre offset. |
| `J Ver Radius` | J | K | Letter for the vertical arc-centre offset. |
| `0 X-Y X-DIA` | 0 | 1 | 1 writes diameters, see below. |
| `Program start` | G20 | G20 | Word at the start of tool 1's first block, for example G90. |
| `3-6 Decmials` | 5 | 4 | Decimal places, held to 3–6. Trailing zeros are dropped to at least one. |

With **X-DIA 1** the drawing is read as a lathe profile, horizontal length and vertical radius. The first output word (X) is **twice the drawing's Y**, and the second is the drawing's X: the point (1.5, 2) comes out as `X4.0 Y1.5`. Arc offsets change places too, without doubling: an arc with I−1.5 J−2.0 in the drawing is written `I-2.0 J-1.5`. G02 and G03 stay as they are. The program start word and the units words only change that word; no numbers are converted. The `.SRC` file stays in drawing coordinates and holds none of these settings.

Keep different machines' work in separate DOS directories, with names of up to eight characters. The manual gives `PATH C:\CNC;C:\DOS` for such a setup; you can also run the programs by their full path.

## CNC-Transedit

The list shows one program at a time: its number in the list, **Program**, **Print/Part #** and **Part Name**, with the file count, directory and port settings above. Use the up/down arrows, Page Up/Page Down, Home and End to choose a file. The top and bottom lines show the commands.

| Key | On screen | What it does |
|---|---|---|
| **Enter** | Identify | Type a Print/Part # and a Part Name for the file. For a file already identified it asks **Change Print/Part # (Y/N)?** and **Change Part Name (Y/N)?**. Kept in `IDENTIFY.DAT`. |
| **F1** | Send | Send the file out of the serial port. |
| **F2** | Receive | Receive into the selected file. It warns **Caution ! File already exists. Continue anyway ( Yes/No )**. |
| **F3** | Print | **PRINT ... Be sure printer is on line. Press any key to start.** Prints the identification and the program. Any key starts it, Esc included. |
| **F4** | Copy | **Select A or B, press ENTER to begin, ESC for menu.** Copies the selected file to the floppy. |
| **F5** | Save All | The same questions. Copies all listed files (with the usual filter, every `*.CNC`) and `IDENTIFY.DAT`. Editable `.SRC` sources are **not** among them under the `*.CNC` filter. |
| **F6** | Edit | The text editor. |
| **F7** | PrtLst | Prints the list with identifications, then **Searching for unmatched identification** (entries whose file is gone). Esc cancels before it starts. |
| **F8** | Unlisted Receive | **Enter RECEIVE file name >**, then receive into that file. |
| **F9** | CAD CAM & File | Trailblazer with the selected file's source. |
| **F10** | CAD CAM | Trailblazer with an empty drawing. |
| **\\** | Machine | A directory box for changing machine directory: **ESC = Exit**, **TAB = Select**. |
| **S** | Setup COM | Port settings and file filter. |
| **Esc** | Exit | To DOS at once, without asking. |

### Settings (S)

**Communacation Parameters** (so spelled) asks for **RS-232 Port**, **Baud Rate**, **Parity**, **Data**, **Stop** and **File extention**. The defaults are COM1, 2400, E, 7, 1 and `*.CNC`. Set the filter to `*.SRC` to list tool 1 sources. They are stored in `PARAM.DAT` in the working directory. Match your controller's settings.

### Sending and receiving (DNC / tape style)

Plug in the cable, select the file, press the key, then start input or output at the CNC. The screen shows **DO NOT TURN OFF CNC, UNPLUG CABLE IF NEEDED ! Press ESC to terminate.**

- **Send (F1)** waits for the other end to send **XON** (Ctrl+Q, byte 17). It then sends byte 18 (tape punch on), CR LF CR, the program, a few NUL bytes, byte 4 (end of transmission) and byte 20 (punch off). If nothing happens, the other end has not sent XON.
- **Receive (F2 or F8)** shows **Ready to receive data.** and sends XON itself. A program framed as byte 18, CR LF, the lines, `%` and byte 20 is stored without the control bytes, and the transfer ends by itself.

**Trap:** answering **y** to overwrite with F2 and then pressing Esc, before any data has arrived, **destroys the old file** (only `%` is left). Receive into a new name with F8, or copy the file first.

Cable, from the manual (computer pin – CNC pin), 7 or more shielded wires: to a DTE device (most common) 1–1, 2–3, 3–2, 4–5, 5–4, 6–6+8+20, 7–7; to a DCE device 1–1 to 7–7 straight. In DOSBox-X, `serial1=nullmodem` or `serial1=directserial` under `[serial]` connects the port.

### The text editor

F6 opens it with **LOAD > name — Press ENTER to load**; you can change the name first, including to a tool block such as `NAME.@01`. Esc at that prompt gives an empty editor.

| Key | Editor command |
|---|---|
| **F1** | Help: the function and editing keys. |
| **F2** | **SAVE >** name, Enter. Asks **Replace existing file ? Yes or No**. Saving drops spaces at the ends of lines. |
| **F3** | Load a file. |
| **F4** | **NEW >** asks for a name and clears the memory. Esc cancels. |
| **F5** | **ERASE >** name. Enter **deletes the file from disk at once**, with no further question. The text stays in the editor. |
| **F6** | Locate: **Searching for >**, type the text, Enter. The cursor goes to it. |
| **Insert** | Switches the mark on or off. Move the cursor to extend it. The program says the right mouse button marks too. |
| **F9** | Cut and paste menu: **Copy**, **Paste**, **Cut**, **Clear**; press y, P, t or r (the highlighted letters). |
| **F10** | Back to the list. |
| **Esc** | Leave. With changes it asks **Save file ?**: **Save** or **Exit** (E leaves without saving). |
| **Alt+F1** | A DOS prompt; type `EXIT` to return. |

Home and End move to the ends of a line, Ctrl+Home and Ctrl+End to the ends of the file. Enter goes to the next line, Delete removes the character under the cursor and Backspace the one to the left.
