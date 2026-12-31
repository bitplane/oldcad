# Using CNC-CAD-CAM Package 3 (IBM PC DOS, 1995)

[![The blade of a canoe paddle](pictures/cnc-cad-cam-3.png)](https://youtu.be/OYwrYMm1Mro)

Brian Pfaffl's CNC-CAD-CAM Package 3 from Northland Multisoft contains two programs. **CNC-Trailblazer** is the graphical drawing and plotting program. **CNC-Transedit** lists, identifies, edits, prints and transfers machine program files. Trailblazer uses a two-dimensional working plane. You enter construction geometry, then choose a route through its intersections. Trailblazer saves the drawing and the route together and generates a separate G-code program.

These instructions use the August 1995 version 3 distribution. The supplied `README.DOC`, `VENDOR.DOC` and Transedit's F1 help supply the details of printing, transfer and the less common geometry tools.

There's a [film of drawing the blade of a canoe paddle](https://youtu.be/OYwrYMm1Mro) in it.

## Install and start

1. Unzip the package into a temporary directory on a writable DOS drive. Run `INSTALL C:` from that directory. It makes `C:\CNC` and `C:\CNC\MACHINE1`, copies the programs and places `CNC.BAT` at the root. The installer also accepts D: and E:.
2. From C:, type `\CNC.BAT`. Transedit opens in `C:\CNC\MACHINE1`. On the first start, acknowledge the missing parameter file and press Enter to accept each default field. If an identification form opens for the current file, Escape returns to the list.
3. In Transedit, press **F10** for a new drawing or **F9** to open the Trailblazer source corresponding to the selected file. The installed `TEMP.SRC` can be opened as `TEMP` from Trailblazer. For direct startup, change into the directory that will hold your drawings, then run `\CNC\TRALBLAZ`.
4. On the first Trailblazer start in a directory, press a key when prompted to make an output setup file. Accept the directory and enter the code identifiers, program start and decimal places. Enter accepts the displayed defaults. Then enter the drawing window limits.

The vendor lists an IBM AT-compatible 286 or later, 640 KB of RAM, MS-DOS or PC DOS 3.0 or later, VGA, a hard disk and a mouse. Use a DOS mouse driver on a physical PC. In DOSBox-X the built-in mouse works. Use a captured mouse or set `autolock=false` and `mouse_emulation=never` under `[sdl]` for an uncaptured pointer. Press **Esc** at the registration notices, including the one that can appear when opening the File panel. The startup **Not Registered** notice leaves the window fields active.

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

Click near the intersection, on the geometry you want to include in the route. Start at a line-line crossing. If Trailblazer chooses the wrong crossing or says **Not found**, undo with **D** or the crossed-out pencil, then retry. Zoom in or temporarily delete nearby construction geometry if the program keeps choosing it. The **line/circle indicator** shows the kind of geometry at the last plot selection. When coming from a line and following a circle, select near the circle on the next move. Click the two curved arrows to toggle clockwise and counterclockwise. The active arrow is blue, and the choice stays when you start a **NEW** drawing, so check it before plotting an arc. A move follows a circle only when the point before it was picked on that circle; otherwise it comes out as a straight `G01`. A full circle needs multiple arc moves. The same two endpoints on a circle can give a short or a long arc depending on direction.

## File, tool passes and additional code

The disk icon opens the file panel. Enter up to eight DOS characters as the base name, without an extension. **LOAD** reads the active tool's source, **SAVE** writes it and regenerates machine output, and Saving over an existing name asks first, and saving a drawing with no geometry shows **File not found** and writes nothing. **NEW** starts empty geometry and prompts for a window. **ESC** closes the panel. Click the desired action on screen. The underlined action depends on what you last did.

| Purpose | File |
|---|---|
| Editable geometry, plot, window and added words for the first tool | `NAME.SRC` |
| Editable source for Tool 2 | `NAME.S02` |
| Generated blocks for individual tools | `NAME.@01`, `NAME.@02`, and so on |
| Combined machine program | `NAME.CNC` |

The **Tool** box lets you change the number before loading or saving. Leave the first drawing as Tool 1. Save the same name with Tool 2 to retain a second editable source and append its block to the combined program. Each tool has its own full source and can be opened by selecting its number before clicking LOAD. Transedit's F9 opens the first source of a selected `.CNC`; with the machine code alone it reports **Source file not found!** Open machine code as text in the Transedit editor.

For **Add Code**, open the File panel and click **Add Code**. Click near a plotted point to select its numbered row. The X/Y readout identifies that row. Type the words in the **Code** field and click **Add Code** to set them. Escape from the editor using the on-screen **ESC**. After saving, the words are stored in the source and appended to that row of the generated tool block. For example, entering `F123` at point 3 of Tool 2 in the box example adds it to the line reaching (2,2) in block `N02`.

Use the Add Code panel to review code before saving a new drawing. One test of File > NEW cleared the geometry and route but retained an added word in a reused plot slot during the same session. A fresh launch gives a clean starting state. To keep geometry independently of the generated code, keep the editable source for each tool. Keep all the numbered code blocks with the project if you intend to regenerate the combined output.

## View, run, print and exit

| Icon or panel | Controls |
|---|---|
| **XY** | Mirror in X or Y, exchange X and Y using **XY**, or use **Window Area** to enter fresh bounds. Repeat a mirror to restore the original coordinates. **Setup code** opens the output settings. **Run** opens the plotted-path display controls. |
| **Run** | **Step** advances the on-screen trace by a small increment. **Block** advances by a plot block and **Go** runs the trace. The tracing point and coordinates update on screen. The panel also has **Accuracy**, **Output** and **ESC**. The test observed the trace on screen. |
| **Printer** | **Source** prints the geometry and plot data. **Graphics** prints the work area. The manual describes printing the geometry view or the plotted path and calls for an Epson-compatible 24-pin graphics printer. **Setup Form** is also on this panel. In a session with no printer, Setup Form remained at **Please wait**. |
| **Zoom** | The first icon in the lowest row. Enter a factor and then a centre, by X/Y or by clicking the work area. The manual gives a range of −50 to 50 and says 0 or 1 restores the normal view. Choose another icon to leave zoom. |
| **Replot** | The second icon in the lowest row. Refreshes geometry and path from memory. |
| **Calculator** | The keypad shows memory and recall, reciprocal, square root, square, trig functions with an **Arc** key, arithmetic, percent and sign change. **Clear** resets the entry and **ESC** returns to drawing. |
| **Hand** | Opens the exit panel. **CNC-Transedit** goes to Transedit, **Yes** exits to DOS, and **No** resumes. Save first. Esc from the drawing also brings up this panel. |

### Output setup

Each working directory can have a separate `CODE.DAT`. In the supplied mill/EDM-style setup the identifiers are X, Y, I and J, the X-diameter flag is 0, the start word is `G20` and the precision is five places. The prompt accepts 3–6 decimal places. The manual describes changing axis letters and using diameter conversion for a lathe. Keep the working drawing in radius coordinates if using that conversion. With the flag set to 1, the output's X is twice the drawing's Y and its Y is the drawing's X: (2, 1.1547) comes out as `X2.3094 Y2.0`. A start word of `G21` only changes that word; the numbers are not converted. The .SRC window and XY records use drawing coordinates. The machine setup decides how the code is written.

Keep different machines' work in separate DOS directories, using names of up to eight characters. The manual gives `PATH C:\CNC;C:\DOS` for such a setup. That makes the executables and DOS utilities such as `CHKDSK.COM` available from the working directory. You can also run the executables by their full path.

## CNC-Transedit

The top and bottom lines of the main screen list the commands. Use the up/down arrows, Page Up/Page Down, Home and End to choose a file. The list shows the program filename and any associated Print/Part # and Part Name.

| Key | Main list command |
|---|---|
| **Enter** | Identify the selected file with a print/part number and a part name. |
| **F1 / F2** | Send or receive the listed program through the configured serial link. |
| **F3** | Print the selected file. |
| **F4 / F5** | Copy the selected file, or all matching programs and identification data, to floppy. The manual notes the use of DOS `CHKDSK.COM` when backing up. |
| **F6** | Enter the full-screen text editor. Press Enter at its LOAD prompt to open the selected file, or change the name to edit another file. |
| **F7** | Print the program list and check for missing listed files. |
| **F8** | Receive a file that is absent from the list. |
| **F9 / F10** | Launch Trailblazer with the selected source, or start Trailblazer with an empty drawing. |
| **\** | Machine directory. |
| **S** | Open communications and file filter settings. |
| **Esc** | Exit to DOS. |

The default communications settings are COM1, 2400 baud, even parity, 7 data bits and 1 stop bit. The default list filter is `*.CNC`. Change it to `*.SRC` to list first-tool editable sources. The settings are stored as `PARAM.DAT` in the working directory. The manual's serial setup section describes the connection and cable. Match the selected controller's parameters before using file transfer.

### The text editor

| Key | Editor command |
|---|---|
| **F1** | Help for the editor keys. |
| **F2 / F3** | Save the buffer to disk, or load a file into the buffer. The LOAD prompt accepts a complete DOS filename, including a numbered extension such as `.@01`. |
| **F4 / F5** | Clear the buffer for a new file, or erase a file from disk. |
| **F6** | Locate text. |
| **F9 / Insert** | Cut and paste. Insert sets or clears the selection marker. |
| **F10 / Esc** | Return to the identification list. When the **Save file?** dialog appears, **E** chooses Exit. |
| **Alt+F1** | Shell to DOS. |

Home and End move to the ends of a line. Ctrl+Home and Ctrl+End move to the ends of the file. Arrow keys move the cursor, Enter advances to the next line, Delete removes the current character and Backspace removes the previous character.
