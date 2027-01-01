# Using DynamicCAD Rev 2.10 (Amiga, 1986)

[![A faceplate for a letter box](pictures/dynamiccad.png)](https://youtu.be/hhctyXMCUD8)

DynamicCAD is a keyboard-driven 2D drafting program with an isometric presentation mode and tools for electrical schematics. Drafting Dynamics Inc. made it and MicroIllusions marketed it. The startup sequence calls this release 2.1. The executable identifies it as Rev 2.10, dated October 10, 1986.

There's a [film of drawing a faceplate for a letter box](https://youtu.be/hhctyXMCUD8) in it.

## Start DynamicCAD

Boot the program floppy in `DF0:` with the samples and libraries floppy in `DF2:`. Keep a disk in `DF1:` as well. A spare data disk or a second copy of the samples disk worked. An empty drive can produce a disk-wait message during file work. Keep the program disk inserted while you work. The gray drafting screen with the `DYNAMIC-CAD 2.10` title appears after the boot messages.

The supplied startup sequence starts `DC` with a 5,000-byte CLI stack. It sets the following AmigaDOS assignments.

| Name | Location on the supplied disks |
| --- | --- |
| `DynCAD_files:` | `DF2:samples/`, the sample drawings and net lists |
| `DynCAD_libs:` | `DF2:libraries/`, the symbol libraries |
| `DynCAD_patterns:` | `SYS:pat.dat`, the program's pattern data |

When launching from an AmigaDOS CLI, reproduce those assignments for your disk layout and keep `DC`, `DC.DBM` and `DC.HLP` available from the program disk. The supplied startup sequence is the working example. The two-disk set booted in FS-UAE 3.2.35 with an A1200, Kickstart 3.1, 8 MiB of fast RAM and three enabled floppy drives. A writable Amiga volume named `Drawings:` was used for data.

## Find your way around

The top edge is both a command prompt and the place to open the menus. To use a menu, hold the **right** mouse button, move across to **File**, **Parameters** or **Plot**, slide down to the item and release. Use the **left** button for drawing points and requester controls. A requester is an Amiga dialog. Most have a **Do**, **OK**, **Run**, **IN** or **OUT** button and a **Cancel** button.

Keyboard commands are single keys. For `E L`, press and release `E`, then press `L`. Position the pointer before invoking a command that uses its present location. The title bar changes as the command advances. The two characters at its right mark command stages. For example, the same `L` selects a line for editing at the main prompt and draws a line after `E`. `X` cancels many operations or backs out a stage. Use the displayed exit key when a tool gives one. `N` repaints from the drawing buffers.

`?` opens help for the main, entry or group command stage. Use **More** to advance through the help pane and **Quit** to close the pane. The shipped `DC.HLP` lists the commands for those three stages. Its later editing stages contain placeholders, so use the live prompts for those. Wait for **BUSY DRAWING** or the magenta **BUSY** pointer to finish before sending another key or opening a menu.

The toolbox runs from top to bottom as shown here.

| Control | Function |
| --- | --- |
| **ENTER** | Entry mode, like `E` |
| Line, A, triangle, **PSEUDO**, arc | Choose the corresponding line, lettering, symbol, pseudo or arc operation. Watch the title for entry versus find/edit. |
| Double quote marks | Repeat entry (`E Z`) |
| Box with G at its corners | Group selection (`G`) |
| Dotted box | Grid overlay (`O`) |
| Dividers and ruler | Live measurement (`M`) |
| Magnifier | Zoom functions (`Z`) |
| **REDRAW** | Repaint (`N`) |
| **TURN OFF** | Hide the toolbox. Use **TURN ON** at the top right to bring it back. |

## Open, create and save drawings

### Open or inspect a drawing

1. Start with an empty canvas if you want to see a file by itself. Use **File → Clear → All → Do** after saving any current work, or start a fresh session.
2. Choose **File → In**. In **Move Drawing In**, the **Directory** and **File** fields are separate. Use a volume name such as `Drawings:`, an assign such as `DynCAD_files:` or an Amiga directory such as `DF2:samples/`. Press Return in the directory field to refresh its list.
3. Select the drawing by its base name and click **IN**. Allow redraw to finish. If the selection shows too little geometry, check **Parameters → Level**, **Partial Elements Select** and the row, column and display scale. **Clear** in the Display column resets that list and leaves the geometry in memory. The **SORT OFF** control in the file list switches the sorting state.
4. For a sample, `sampledwg1` is available under `DynCAD_files:`. `imposiso` is an example of the three isometric planes.

Keep the `.drw` and same-name `.dbm` together. The DRW is editable drawing geometry. The DBM sets the drawing's paper, units, pens, view, snap, text and levels when moved in. Changing the view or selected entry level can affect what you see after reopening. A raster `.pic` is for viewing in an IFF image program.

### New work and saving

1. Choose **File → New**. Set the paper size, **Unit Size**, **Drawing Percentage** and **Alpha/Numeric ratio** as needed. Enter a writable Amiga directory and a fresh base name such as `plate`, then click **Do**. A name that already exists in this directory is rejected by **New**.
2. Draw the geometry. If there was already a drawing on the screen, use **Clear** before creating a separate drawing. **New** can leave earlier geometry displayed.
3. Use **File → Out**. Verify both fields before clicking **OUT**. Use the name already set by **New**, or enter a base name in the **File** field and confirm it with Return. The gray **NEW** or **EXISTS** label reports whether the file is already on disk. The program appends the file extensions. If the file already exists, read the overwrite prompt before continuing.
4. Wait for disk activity to finish. To verify a saved pair, start a fresh session, load it with **File → In** and check the geometry and levels. The Out operation can leave earlier geometry on screen as old geometry. In a test after Out, geometry from the preceding drawing remained visible while the next file contained the newly drawn line.

Use a data directory containing several drawings or working copies. This release produced Amiga software error `#80000005` with a directory containing a single drawing, on both a floppy and a hard-drive directory. A populated directory worked. If an early attempt produces files named only `.drw` and `.dbm`, set a base name through **File → New** and save again. Hold on to the program disk when a file requester asks for it.

| File menu item | Use |
| --- | --- |
| **New** | Set a new drawing name, directory, size, units, plot percentage and lettering ratio. |
| **In** | Move a native drawing into the working area. |
| **Out** | Move drawing data to a DRW/DBM pair on disk. |
| **Clear** | Choose **New**, **Old**, **Patterns** or **All**, then **Do**. New and Old are drawing buffers. Patterns are loaded definitions. Save first. |
| **Auto** | Run automatic schematic processing using a net list. See [Electrical work](#electrical-work). |
| **Net** | Extract connectivity and make net-list or parts reports. See [Electrical work](#electrical-work). |
| **Save Sys** | Save the current system defaults to `DC.DBM` on the program disk. Use a writable working copy of the disk if you want these changes to persist. |
| **Quit** | Exit DynamicCAD. A confirmation requester appears. Save first. |

## Draw lines, arcs and lettering

### Line entry

At the main prompt press `E`, then the line command. For a plain line choose `L`, point and click at each endpoint. The next pair of clicks makes another line while the tool is active. For an outline made of straight edges, place the pointer at the first vertex before `E T`, then click at each subsequent vertex. Click the first vertex again to close the outline. Use `X` to leave entry before selecting a different tool. Use `N` to see what is stored if a preview or highlight is still visible.

| After `E` | Geometric entry |
| --- | --- |
| `L` | Solid line |
| `T` | Connected string of lines |
| `D`, `C` | Four-unit and two-unit dashed lines |
| `Q` | Line with a 45-degree section |
| `H` | Line with a quarter circle at the end |
| `I` | Line with quarter circles at both ends |
| `U` | Line, two quarter circles and another line |
| `V`, `W` | Dogleg starting horizontally or vertically |
| `R` | Arc or circle |

The construction names and dash lengths are from `DC.HLP`. For `Q`, `H`, `I`, `V` and `W`, click a start point and then an end point, with room for the bends. The heading changes back after the tool stores the construction. Both dogleg orientations, the 45-degree transition, one- and two-quarter-circle transitions, and both dash lengths were verified in saved drawings. For `U`, keep entering points until **Hoop, type (space)** appears. Indicate the final point with Space. A left click at that point also completed the construction in the test. **Grid Set** quantizes the cursor. **Set Line Snap** can limit it to horizontal and vertical for line placement. Change it to **Any angle for line placement** before drawing an oblique free line.

### Arcs and circles

Press `E R`. The arc runs **clockwise on the screen** from the first point to the second, so swap them to get the other part of the circle. Select the starting point and the point on the direction of the other end. At **ARC, select center with (R)**, move to the center and press `R`. The center-to-start distance determines the radius. Give the same start and second point for a full circle. Inspect the result before the next `R` because additional input can start another arc. The saved examples include an open arc and a full circle. A point snapped just off the start produces an arc rather than a circle.

### Lettering and repeats

Place the pointer at the text anchor before selecting the command. Type the label at **Alpha-numeric** and press Return. `E A` gives left-justified horizontal lettering. The anchors in `DC.HLP` are arranged here by direction and justification.

| Direction | Left/bottom | Center | Right/top |
| --- | --- | --- | --- |
| Horizontal | `E A` | `E F` | `E J` |
| Vertical | `E B` | `E G` | `E K` |

Set the normal lettering size in **Parameters → Alpha Size**. Main-prompt `C` opens the one-time **Set Case to** requester. The size choices include 80, 100, 120, 140, 175 and 200, plus **140 Lower case**, **150 Reverse Lettering** and **NON-PRINT**. Use **Set Lettering** for slashed O or slashed zero. **Window Size Percent** and **New** both expose an alpha-to-numeric ratio. `E Z` repeats the last symbol, alpha or pseudo at the pointer, as listed in `DC.HLP`.

## Select, edit and dimension

Leave entry mode first. Point directly at a visible element and press the key for its type. For a line, aim near the segment. For lettering or a pattern, start at its placement point. The highlight and the record at the right of the edit prompt identify what was found. If the wrong element is highlighted, cancel and reposition the pointer. Check the **Search** column under **Parameters → Level** if visible elements cannot be found. `N` restores the normal display after editing.

| Main-prompt key | Selected item | Choices shown by the program |
| --- | --- | --- |
| `L` | Line | `D` delete, `M`, `J`, `K`, `L` move ends (below), `F` dimension or turned copy, `X` cancel |
| `A` | Lettering | `D` delete, `M` modify, `X` cancel |
| `S` | Two-character symbol | `D` delete, `M` modify, `X` cancel |
| `P` | Named pseudo | `D` delete, `M` modify, `X` cancel |
| `R` | Arc | `D` delete or `X` cancel when the arc edit prompt appears |

With a line picked, move the pointer to the new place and then press the letter; no click is needed.

- `M` moves the end of the line nearer the pointer to the pointer. Lines joined there stay where they are.
- `J` moves that end and carries a line joined there along, parallel to where it was.
- `K` moves the shared corner: both joined lines follow it and stay joined.
- `L` splits the line into two that meet at the pointer.

At the other edit prompts, `M` moves lettering, a symbol or a pseudo to the pointer. There is no command to turn, mirror or scale a symbol or pseudo.

The bare `M` at the main prompt is a coordinate readout. While it is on (`M TO QUIT`), other keys do nothing. Move the cursor to see X and Y in the title bar and press `M` again to turn the readout off. A mouse click can still act on the underlying drawing tool, so use the pointer alone while reading coordinates.

### Add a dimension to a line

1. Draw a horizontal line and return to the main prompt. Hover over the line and press `L` until its edit prompt appears. Press `F`, then `H` for a horizontal dimension. The same prompt offers `V` for vertical.
2. Move the pointer to the desired offset from the original line. Press `C` to center the label along the dimension or Return to position it at the pointer. Give the extension lines enough room between the dimension and the object.
3. Press `C` at the calculation prompt to compute the label from the current units, or Return to type your own value. Use `X` to leave the dimension tool and `N` to repaint.
4. A tested line produced the value `3.625` with extension lines and opposing arrowheads after repainting. Its DRW records store separate lines, arrow symbols and lettering. Repeat the dimensioning operation if you change the measured line. Despite sitting in the same prompt, `+` and `-` are not dimensions: they **draw a turned copy of the line**. Type the angle at `degree =` and press Return, then press `A` to add the arc between the two lines or Return for none. The copy has the same length and turns about the end nearer the pointer, `+` counterclockwise and `-` clockwise. The first line stays.

### Traps with lettering and number fields

- **Number fields seem dead.** In the Parameters dialogs (unit size, weights, levels, view percent, row and column) typing is ignored while the field holds its old value. Click on its last digit, press Shift+BackSpace and then Shift+Delete, type the new number and press Return. Seen under Kickstart 3.1.
- **Lettering sizes move by one after reloading.** Labels typed at different **Alpha Size** settings came back after **File → In** each at the size of the label typed before it, and the first at 140. Check sizes after reopening a drawing.
- `@` is not accepted in a label, and some punctuation (among `: ; < = > ? [ \ ] ^ _ { | } ~`) draws as long lines across the sheet.

## Groups and cross-hatching

Point at the first corner of the intended box and press `G`. Move to the opposite corner and press `G` again. The two corners snap to the grid. The prompt offers `S`, `D`, `F`, `V`, `I` and `?`.

- `S` searches the group for a symbol to use as the reference point. Include a simple built-in symbol in the box. Once the reference is found, the next prompt offers `M` to move, `R` to repeat or `P` to define a named pseudo. For repositioning, use the reference point as the origin of the move or repeat.
- `D` deletes the contents of the selected group.
- `F` hatches the selected rectangular area. Choose `E`, `S` or `F` for every grid, every second or every fourth. Choose `L` or `R` for one diagonal direction, or `B` for both. Choose weight `M`, `N`, `O` or `P` to finish. The screen draws the four alike. The tested keys after the two corners were `F S B M`. The result was a rectangle of separate diagonal line records, with the rectangle governed by the two selected corners.
- `V` puts new group geometry on the current entry level. Leave it unused to keep the original levels. `I` limits the operation to the displayed partial elements. The unmodified operation includes all elements. These two options are described in `DC.HLP`.

If a subsequent line edit still offers the group choices `M`, `R` and `P`, dismiss that prompt and repaint. Finish or cancel the group operation before attempting a dimension.

## Symbols and pseudos

A symbol uses a two-character pattern code. Move to the anchor, press `E S` and type the two characters at the title-bar prompts. For example, `E S E G` places a small open circular mark. `EA` to `EM` all have shapes (a dot, quarter arcs, a square, circles, diodes, short lines); `ZB` is an arrowhead. A code with no shape is stored without showing anything. The `S` is supplied by the command. A DRW record ending in `SEG` refers to code `EG`.

A pseudo can contain several primitives, symbols or fields. Point at the anchor and press `E P`, type its name and press Return. A large library such as `LIB7400` takes a long while to load from floppy. A click in this requester can also place a copy of the pseudo under the pointer, so check for a stray one afterwards. If the **Select Library File** requester opens, use `DynCAD_libs:` and select by base name. The supplied libraries are `ARCH1.LIB` for architectural items, `MISC.LIB` for miscellaneous electrical components and `LIB7400.LIB` for logic components. Their plain-text definitions begin on lines with `P` followed by the name. Enter the name without that leading `P`. For example, place `OUTLET` or `RECPT1` from `ARCH1` or `RES1` from `MISC`. For a component with numbered pins and variable text, the question marks separate fields. The tested `RES1?1?2?R1?1K` placed pin labels `1` and `2`, reference `R1` and value `1K`.

To make your own reusable pseudo, draw the component and add an `EG` mark at its intended anchor. Enclose the entire shape with `G G`, then press `S`. When the group prompt offers `M`, `R` and `P`, press `P`, enter a name at **NAME P**, and press Return. The original geometry stays in place. Move to a new anchor and place the name with `E P`. At another point, `E Z` repeats the same definition. A test with a triangular outline and an `EG` anchor stored the custom definition and both placed references inside the DRW. The reopened drawing displayed them without a separate library file.

## Control the view and drawing settings

### Quick keys

| Key | Effect |
| --- | --- |
| `V`, number, Return | Set the entry level. With default display/search settings, the active level governs which geometry is visible and editable. |
| `O K`, `O F`, `O Space` | Overlay a coarse, fine or full grid. The overlay is a viewing aid. Use **Grid Set** to change which drawing points can be entered. |
| `D O`, `D N`, `D C` | Partial draw of the old buffer, the new buffer, or clear the partial display. The title bar offers Old, New and Clear. Use `N` to repaint from memory. |
| `Z S`, `Z R` | Save and restore the view inside the running session. |
| `Z H`, `Z Q`, `Z T` | Half, quarter and tiny view choices. Follow the prompt or use **Window Size Percent** and **Position** to recover a known view. |
| `Z Z` | Zoom by selecting the region indicated on the canvas. |
| `N` | Repaint. Use it after a visibility change, or when temporary strokes or highlights are still showing. |

### Parameters menu

| Item | What to set |
| --- | --- |
| **Window Size Percent** | View percent and **Alpha/Numeric ratio**. Start with 33% if you need the supplied default view. |
| **Position** | Upper-left position in drawing rows and columns. Try row 1 and column 0 to return to the default origin. |
| **Level** | One entry level and up to eight slots each for display and search. The two **Clear** controls act on their respective lists. Set a level in Display so it can be seen and in Search so it can be picked for editing. |
| **Unit Size** | Basic grid size, P/M/N/O line weights, **Third Line showing**, and inches, metric or neither. A grid size of 625 represents 0.0625 in the selected unit. The ordinary distinction between drawing units and current zoom applies to the measurements. |
| **Grid Set** | Snap at every grid, or every 2nd, 4th, 8th, 16th, 32nd, 64th or 128th grid. The supplied default is every second. In a DRW, one major row or column has four basic grid positions. Row increases down the drawing and column increases to the right. |
| **Set Line Snap** | Horizontal and vertical only, or any angle. |
| **Alpha Size** | Persistent choice of lettering size or case. See [Lettering and repeats](#lettering-and-repeats). |
| **Set Lettering** | Slash letter O or slash number zero. |
| **Partial Elements Select** | Show alphas, symbols and lines. Also provides **Isometric Presentation**. Repaint after changing these settings. |
| **Off Screen Arc-Pseudo Display** | Individually enable arcs and pseudos whose defining locations are outside the view. Use these controls if part of a curve or a large symbol disappears as you pan or zoom. |

### Isometric presentation

Enable **Isometric Presentation** in **Parameters → Partial Elements Select**. Geometry is stored on drawing levels with plane codes. In the supplied `imposiso` drawing and in a new test, level `2005` was the blue vertical plane with a down-right horizontal axis, `1007` was the brown vertical plane with an up-right horizontal axis, and `3008` was the ochre horizontal plane. Use the complete level number. Some geometry moves out of the current viewport when the projection is enabled.

To make a small test, select one of the plane levels with `V` and draw a two-segment right angle. Repeat on the other plane levels at different points. For a combined view, set the entry level back to `1`, tick **Clear** under both Display and Search in **Parameters → Level**, and click **Do**. The tested combined view had **Isometric Presentation** on, entry 1 and all eight display and search fields zero. Press `N` to repaint. To inspect a plane's underlying coordinates in a flat view, turn **Isometric Presentation** off, select its complete level number and repaint.

## Electrical work

Place components with their pin fields and references before drawing the wiring. For example, place `RES1?1?2?R1?1K` and `RES1?1?2?R2?2K` in the same row. Snap each wire endpoint to the component's actual terminal. A gap of one snap interval can be hard to see at low zoom, so enlarge the view or use the grid to check alignment. The supplied `schm` and `auto` drawings show more elaborate component fields and wiring.

**File → Net** opens **Net List Extract**. The controls are **Print Report**, **Report Errors Only**, **Merge**, **Net List for Auto**, **Sort on Reference Designator**, **Sort on Signal Name** and **Parts List**. Choose the required report and click **Run**. The **Enter Net List Name** requester takes an output directory and base name. After changing the directory, press Return to refresh the list, then re-enter the file name if the field was cleared. Press Return in the name field and check it before clicking **OUT**. The result has a `.net` extension. The two-resistor drawing produced a one-byte file containing a NUL, including after the wire gap was closed. A successful disk write alone does not confirm connectivity. Inspect the actual report or net list before using it. The original text net-list sample has signal and reference-pin pairs on separate lines, for example the general form `SIGNAL U1-1`.

**File → Auto** opens **Auto parameter setup** with **Skew line**, **Signal names only** and **Send to line printer**. **Run** opens a net-list requester. Choose a `.net` file by its base name and press **IN**. Use a separate drawing when trying it. With the supplied `auto.net` under `DynCAD_files:`, the router reached net 28 and offered a signal label. A click placed that label. That test verified entry into the router and label placement. The 1987 product description identifies Auto as schematic generation from connectivity information. See the [DynamicCAD product description in AmigaWorld, January 1987](https://electronicsandbooks.com/edt/manual/Magazine/A/Amiga%20World/AmigaWorld0301-JanFeb1987.pdf#page=117).

## Plot, print and capture the screen

| Plot menu item | Controls |
| --- | --- |
| **Plot Drawing** | Set **Drawing Percentage**, single or multiple pens, horizontal or vertical orientation, **Return to Front**, **Check Plot** or **Ink Plot**, and paper size. Click **Run** once the plotter and sheet are set. |
| **Print Drawing** | Choose **Print Amiga Screen**, **Print Dynamic-CAD Screen** or **Print Dynamic-CAD All** and click **Run**. The three choices distinguish the Amiga screen, the CAD viewport and the whole CAD drawing. |
| **Plotter Setup** | Choose Hewlett-Packard, Sweet.P, Cal-Comp, Houston Instrument or Roland. The Houston and Roland choices have model requesters. Set the paper size and number of pens. |
| **Printer Setup** | Choose EPSON, C.ITOH, OKIDATA or PRINTRONIX 300. OKIDATA has a model requester. The printers in the supplied `DCDBM.DOC` include the OKI 82A, 83A and 92A and the C.ITOH 1550. |
| **Save Screen** | Enter a full Amiga path such as `Drawings:plate`, then click **Do**. DynamicCAD adds `.pic` and writes the current viewport as an IFF ILBM bitmap. |

Save Screen was verified at 640 × 400 pixels. It captures what is visible in the current view, including the drafting title bar. Before capturing, turn off any overlay or temporary selection that you do not want in the picture and wait for the repaint to finish. Save the DRW and DBM as well if you will need editable geometry. The other Plot commands were inspected through their requesters. Physical output requires a compatible configured device and was outside the verified workflows.

## Files, defaults and installation utilities

| File or utility | Purpose |
| --- | --- |
| `DC` | Drafting executable launched by the program disk's startup sequence. |
| `DC.DBM` | System defaults. The program reads it at startup. **File → Save Sys** records current parameters, device choices and directory/name defaults. `DCDBM.DOC` documents the line order and device IDs. |
| `name.drw` and `name.dbm` | The editable drawing and its companion settings. `FILEDBM.DOC` documents the settings loaded with the drawing. |
| `DC.HLP` and `PAT.DAT` | Command help text and built-in pattern data. Keep the startup assign for the pattern file valid. |
| `.lib` | Reusable pseudo definitions. Saved drawings embed definitions for the pseudos they used. |
| `.net` | Electrical connectivity output and Auto input. A report may contain different data from a net list intended for Auto. |
| `.pic` | IFF ILBM bitmap from **Plot → Save Screen**. |
| `DCWINSTALL`, `DCWIN` | The included hard-drive instructions and copy script. The script expects the master in `DF0:`, the samples in `DF1:` and a target `DH0:`. It copies the program, help and pattern data and makes samples and libraries directories. Copy any separate libraries you need, and update the startup assigns for your layout. |
| `DCSSET` and `start11` | `DCSSET` opens the floppy startup sequence in the Amiga editor to change assigns. `start11` illustrates a layout using `DF1:` for data. |
| `DCPREP` | Initializes a data floppy in `DF1:` as `DCDATA`, then creates samples and libraries directories. Running it formats that disk. |
| `DC12UPINSTALL`, `DC12UP` | Instructions and update script for preparing a DynamicCAD master from an AmigaDOS 1.1 setup for 1.2. Use the supplied instructions and a backup working disk. |

