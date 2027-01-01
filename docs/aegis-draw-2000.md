# Using Aegis DRAW 2000 1.00 (Amiga, 1988)

[![A lid for a sap bucket](pictures/aegis-draw-2000.png)](https://youtu.be/oav3hTVTtYU)

Aegis DRAW 2000 is a 2D drafting program with exact coordinates, 250 drawing layers, reusable parts, plotter output and Amiga IFF bitmap export. **Project > About Draw** identifies this release as version 1.00, credits William Volk for creating it for Aegis Development, thanks C. Heath, J. Goodnow and J. Gutwirth, and reports available Chip and Fast memory.

The command names and procedures here are for the two-disk V1.00 release. The program has no Help menu. Its status strip, numeric-entry prompts and dialogs provide the built-in instructions. The two disks have no manual file. The printed manual was unavailable. Where behavior comes from a program file or a contemporary account, the guide identifies that source.

There's a [film of drawing a lid for a sap bucket](https://youtu.be/oav3hTVTtYU) in it.

## Start DRAW 2000

Put the program floppy in **DF0:** and the data floppy in **DF1:**. The program disk boots to Workbench. The second disk has sample drawings and a parts library, under **Drawings** and **Parts**. [Amiga Museum application archive](https://amigamuseum.emu-france.info/Fichiers/ADF/Utilitaires-Applications/)

For a writable installation, copy `Draw2000`, `Draw2000.info`, `Draw.Defaults`, `drawing.icon`, `part.icon`, `stroke.fnt`, `hires.hcol`, `medres.hcol` and the `Plotters` drawer into one Amiga drawer or volume. Create writable **Drawings** and **Parts** drawers for new work. In Workbench open that volume and double-click **Draw2000**. In the tested installation the icon on the floppy returned to Workbench, and the same executable launched from the writable volume. The tested FS-UAE setup used an emulated A500 with Kickstart 3.1, 2 MiB chip RAM and 512 KiB slow RAM. The following examples call the writable volume **Data:**.

## Mouse, windows and the first drawing

Hold the **right mouse button** to reveal the Amiga menu bar. With the button still down, move to an item and into its submenu when present. Release on the item. The **left mouse button** selects and draws. The red crosshair follows the mouse and the rubber band previews the object. When the pointer says **WAIT**, let the redraw or write complete.

The screen title shows the active tool and layer, then **F** for Filled, **S** for Smoothing, **G** for Grid Snap, **D** for Data Snap and **R** for Rounding. Numeric feedback can precede the tool name. The drawing title is on the bar below it. X increases rightward along the bottom ruler and Y increases upward along the left ruler. Pan with the scroll bars or resize with the lower-right gadget. Use the window depth gadget to reach another drawing. The screen depth gadget at the upper right switches screens.

1. Choose **Tools > Line**. Click the start. Move to the end and double-click. Make the two clicks at the same point. For a connected path, add each intermediate point with one click.
2. Choose **Project > Save As > Drawing**. In the file requester the drawer is the field above the list and the filename is below it. Enter `Data:Drawings` in the drawer and press Return to refresh the list. Enter a short name in the file field and click **OK**. Changing the drawer may clear the file field. The native drawing needs no extension.
3. Use **Project > Save** or **Right Amiga+S** for successive saves. Use **Save As > Drawing** to retain an earlier version.
4. To reopen, choose **Project > Open > Drawing**. If asked **Kill Existing Drawing?**, save any work you want to keep first, then answer **Yes**. The initial drawer is usually `DF1:Drawings`. Enter the actual drawer, press Return, then select the drawing. If a similarly named `.info` file appears, select the extensionless data file. If AmigaDOS has requested a missing disk, cancel that requester, dismiss **Wrong Diskette?** if it appears and replace the drawer path.

## Project menu

| Command | Use |
| --- | --- |
| New Drawing | Make another untitled drawing. Use the drawing window title to identify the active drawing. |
| Open | **Drawing** opens native geometry. **Parts** adds a saved definition to stock. **Colors** loads a palette. **Settings** restores saved program options. |
| Save | Write the active drawing under its current name. |
| Save As | **Drawing**, **Part**, **IFF Bitmap**, **Colors**, **Plot**, **Part List** and **Settings** each write a different file type. See [files and output](#files-and-output). |
| Plot | Send plotter commands to the output device. |
| Print | **Window** opens **Print Size** for the displayed view. **Full Page** renders the drawing for a page with a fit or to-scale option. |
| Pick Plotter | Choose a device profile from the `Plotters` drawer. |
| Plot Size | Set the output area separately from the drawing bounds. |
| Kill Drawing | Close the active drawing. **Kill The Drawing?** confirms the close. |
| Fast Menu | Open the small floating tool panel. |
| Quit | Confirm exit, then decide whether to write the current settings to `Draw.Defaults`. Save the drawing separately. |
| About Draw | Show the version, credits and available memory. |

## Drawing tools and Fast Menu

In **Tools**, the lowercase **f1–f10** labels indicate plain function keys. The uppercase **F1–F10** labels denote the shifted editing tools. Check the tool name in the status strip after using a shortcut. Menus and the Fast Menu also select the tools directly.

| Tool | Key | Mouse procedure |
| --- | --- | --- |
| Line | F1 | Click each vertex and double-click the last. |
| Rectangle | F2 | Click a corner and double-click the opposite corner. |
| Polygon | F3 | Click around the perimeter and double-click the final vertex. This mouse procedure closes the outline to the first vertex. |
| FreeHand | F4 | Hold the left button and trace the path. Release to finish. |
| Arc | F5 | Click the center, click the start of the sweep to set its radius, then double-click at the end angle. Watch the preview for the direction. |
| Circle | F6 | Click the center, then double-click a point on the circumference. |
| Ellipse | F7 | Click one corner of the bounding rectangle and double-click the other. |
| Text | F8 | Click the anchor, type the label and press Return. Set its character dimensions with **Options > Font Size**. Use plain ASCII: é, à, ô, ñ and ü typed with Alt dead keys were not taken, and a lone ¨ was stored but drew nothing. |
| Dimension | F9 | Click one endpoint and double-click the other. The label measures the point-to-point span. For an offset dimension, select a second pair of points parallel to the measured edge. Disable Data Snap if it pulls the dimension onto that edge. |
| Part | F10 | Choose **Tools > Part** from the menu to get **Parts In Stock** (the F10 key selected the tool without opening the list). Select a definition, click **OK**, then double-click at the insertion point. |

**Fast Menu** contains both rows of tools plus **SAVE**, **Z-IN**, **Z-OT**, **FILL**, **SMTH**, **GRID**, **DATA**, **RND**, **NUM**, **UNDO** and a row of color swatches. **GRID** and **DATA** toggle snapping. Use **Display > Grid On/Off** to hide the grid itself. The panel has its own close gadget at the left of the title.

To draw a solid or hatched component, first pick **Options > Fill Pattern**, then turn **Preferences > Filled** on and draw a closed outline. Set the line pattern and weight independently. Use **Smoothing** with the **Line** tool to draw a curve through a chain of picked points. Turn it off for a straight-sided path.

## Exact entry and measurements

Choose a drawing tool, move the pointer into the drawing and press **Esc**. The **ENTER** strip at the top shows the parameter order and prefills the current X,Y. Click the input field. Replace the whole line or append to its trailing comma. Enter comma-separated values and press Return. Use **CANCEL** at the right to dismiss the strip. In regular Amiga string fields, **Ctrl+X** clears a field when it has focus. **Preferences > Numeric Display > On** shows coordinates and measurements in the status strip during mouse work.

| Tool | Numeric values |
| --- | --- |
| Line, Dimension | X, Y, length, angle in degrees |
| Rectangle | Starting corner X, Y, width, height |
| Polygon | X,Y pairs for each vertex. Repeat the first pair to close the path. |
| Arc | Center X, Y, radius, start angle and end angle in degrees |
| Circle | Center X, Y, radius |
| Ellipse | Center X, Y, full width and full height |

For example, a Line entry of `60,40,30,30` draws a 30-unit line rising at 30° from (60,40). `120,75,28,16` in Ellipse makes an ellipse centered at (120,75) with radii 14 and 8. The three pairs `25,75,35,75,30,95` entered in Polygon made an open two-segment path.

To inspect a feature, choose **Tools > Stats** and double-click its line or outline. The requester depends on what you hit. A straight segment opens **Polygon Line**, with its length, angle and layer, even when it belongs to a rectangle. Click **Cancel** to inspect only or change a field and click **Modify**. Try the outline away from another entity if the wrong feature opens. **Edit > Numeric** works on a boxed area and has a different requester.

## Edit one object

Pick on an accessible edge. Give the preview time to update between clicks. Layers, overlaps and the snap settings affect the pick. If an edit tool cannot grab an outline between grid points, turn off Grid Snap and pick directly on the line.

| Tool | Key | Operation |
| --- | --- | --- |
| Drag it | Shift+F1 | Pick geometry, move the preview and click to place it. |
| Rotator | Shift+F2 | Pick the object, move around its pivot and click after the preview reaches the desired angle. |
| Clone | Shift+F3 | Pick an object, move the copy preview and click to place it. |
| Eraser | Shift+F4 | Double-click the outline to remove the object. |
| Explode | Shift+F5 | Set the active layer to the part instance’s layer. Double-click a component outline with Explode active. The B0 CLIP instance broke into two editable paths on B0. Check the resulting objects with Stats or another selection tool. |
| Sizer | Shift+F6 | Pick an object, move to size its preview and click to accept. |
| Back | Shift+F7 | Pick an object to send it behind others. Overlapping solid fills show the stacking effect. |
| Color | Shift+F8 | First choose a swatch. Select Color and double-click the object to apply it. |
| Stats | Shift+F9 | Double-click an individual feature for its dimensions and editable fields. |
| Hook | Shift+F10 | Pick a feature to highlight the hooked geometry. |

## Edit an area

For most **Edit** commands, click a clear first corner, drag out the rubber-band box and double-click its opposite corner. Leave a margin around the geometry. If an object lies on the edge of the box, try a larger selection. The status strip shows the pending edit. For **Mirror**, use the separate direction click described below.

| Command | Use |
| --- | --- |
| Undo | **Right Amiga+Q**. Reverse a change when an undo record is available. |
| Cut | **Right Amiga+X**. Put the selection on the clipboard and remove it. |
| Copy | **Right Amiga+C**. Put the selection on the clipboard. |
| Paste | Move the clipboard preview to its destination and double-click. The preview includes the margin from the original selection box. Use the menu if the indicated **Right Amiga+P** shortcut fails. |
| Erase | **Right Amiga+E**. Remove objects inside the box. |
| Modify > Size, Rotate, Distort | Pick the box and use the preview to resize, rotate or stretch its contents. |
| Modify > Paint, Pattern, Weight | Set the desired color, line pattern or line weight first, then apply it to the selection. |
| Group | Ask for a name, replace the selection with a part instance and add its definition to stock. |
| Mirror | Click the first and opposite box corners once each, then click outside the box in the desired direction. A click to the right reflects a copy across the right edge of the box. |
| Array | Box the original, then set Width and Height offsets, Angle, and # Of Copies in **Array Area**. For example, Width 35, Height −5, Angle 0 and # Of Copies 2 keep the original and add copies 35 units right and 5 down, then 70 units right and 10 down. |
| Numeric | Box the objects to open **Edit Numerically**. The first X,Y pair is the selection origin, the second is the result origin. Width and Height start at the box's dimensions. Adjust either dimension to scale along that axis, or enter an Angle in degrees. Click **Modify**. |

A contemporary V1.00 report also describes the Paste shortcut failure. [John Steiner, *Amazing Computing*, March 1989, p. 54](https://amigaland.com/dataz/press_magazine/Amazing_Computing/PDF_TXT/Amazing_Computing_Vol_04_03_1989_Mar.pdf#page=56)

## Make, insert and share parts

1. Draw the component and use **Edit > Group**. Enclose it in a box and double-click the opposite corner. Click the name field in **Type Name**, enter a short stock name and press Return.
2. Choose **Tools > Part** to reopen **Parts In Stock**. Choose the name, move the preview to the insertion point and double-click. Each placed instance refers to the stock definition. A shape in stock becomes visible in the drawing once you place it. The insertion point of a part is the second corner of the box you drew to group it. Grouping a selection that already holds a part copies that part's objects into the new one, so parts do not nest. Stretching a part unequally leaves its circles round. **Mirror** on a part stores a mirrored reference.
3. Use **Project > Save As > Part** to write an independent definition. Pick its name, click **OK**, then enter a writable drawer and a filename. Open that file in another drawing with **Project > Open > Parts**, then place it using the Part tool.
4. Save the receiving drawing to retain its stock definitions and references. **Save As > Part List** writes a text inventory with the names and counts of placed parts. The data disk's library has **Appliances**, **Electrical**, **Electronic**, **FloorPlans**, **Furnishings**, **PC.Board** and **Plumbing**. Enter a category drawer such as `DF1:Parts/Plumbing` in the requester and press Return to browse its definitions.

## View, zoom and layers

| Display command | Use |
| --- | --- |
| Zoom > In | Click one corner of the area to magnify and double-click the opposite corner. The current drawing window zooms to that area. |
| Zoom > Out | Step back to a wider view. |
| Zoom > Window | Pick a box as for Zoom In. This opens a second window onto the same drawing. Close that view with its own close gadget. |
| Full Display | Return to the full drawing format. Use it after zooming or changing the format. |
| Grid On/Off | Show or hide the visible grid. |
| Ruler On/Off | Show or hide the coordinate rulers. |
| CrossHair On/Off | Toggle the drawing crosshair. |
| Set Color > Grid, Background, Ruler | Choose a swatch from **Colors** first, then assign it to the indicated display item. |
| Repaint Grid | Refresh the grid and view after a change. |
| Layers Shown | Select which layers appear. |
| Resolution > Medium, High, Workbench | Use a 640 × 200 or 640 × 400 private screen, or put the drawing on Workbench. |

**Preferences > Layer** selects the layer that receives new objects. The requester's columns run **A–Y** and rows **0–9**. For example, select B in row 0 for **B0**. Only **A0** to **P0**, the sixteen boxes drawn with an inner outline, can be picked. Clicks on the others do nothing, although drawings on the data disk use higher layers. **Display > Layers Shown** controls visibility separately. It is not saved with the drawing. A hidden layer is left out of a plot. If a known object has vanished, check the visible layers, zoom and pen color. The native file retains layer assignments. Use **Stats** to inspect a selected object's layer.

High mode uses an interlaced display. Medium mode uses fewer scan lines. In Workbench mode the drawing sits in an ordinary desktop window and takes on the Workbench palette. Switch back to High or Medium for the full drawing palette. A 1989 account reports that Workbench mode can use available Fast RAM. · [John Steiner, *Amazing Computing*, March 1989, p. 55](https://amigaland.com/dataz/press_magazine/Amazing_Computing/PDF_TXT/Amazing_Computing_Vol_04_03_1989_Mar.pdf#page=57)

## Drafting settings and colors

| Options command | Setting |
| --- | --- |
| Line Pattern | Choose a solid or broken line by its sample. |
| Line Weight | The menu shows four stroke weights. |
| Fill Pattern | Choose one of eight samples, including solid, horizontal, vertical, grid and diagonal hatch. Enable **Filled** for a closed shape. |
| Grid Size | Set separate X and Y spacing. The supplied settings start at 5 by 5. Click **Modify** to apply the values. |
| Grid Pattern | Set the pattern of the visible grid. |
| Units | Choose **English**, **Decimal** or **Feet**. Decimal is convenient for the exact-entry examples here. In **Feet**, type feet and inches with marks (`20'`, `1'8"`, `80'6"`): a plain `30.5` got **Bad Number Format or Values**, and `2'6.5"` as a length was taken as 2 feet. The drawing then holds feet, and does not record which unit was used. |
| Orient Plot | Choose **Horizontal** or **Vertical**. |
| Set Rounding | Set the numeric rounding increment, then turn **Preferences > Rounding** on. |
| Format | Set the drawing name, lower-left X,Y, width, height and scale in **Drawing Format**. The number fields are short: a width typed as 1000000 became 100000. The initial sheet is (0,0) to (168,120). Use **Full Display** to see the new extent. |
| Font Size | Set independent character Width and Height for new text and dimensions. The default settings list 5 and 10. |

| Preferences command | Effect |
| --- | --- |
| Layer | Assign new objects to the selected layer. |
| Filled | Enable the chosen fill pattern for new closed outlines. |
| Numeric Display | Show coordinates, lengths, angles or box sizes in the status strip as appropriate. |
| Grid Snap | Pick mouse positions on the current grid. |
| Data Snap | Pull the pick toward existing geometry. Turn it off to place nearby, independent features. |
| Rounding | Apply the increment from **Set Rounding**. |
| Smoothing | Smooth a chain of **Line** vertices. |

**Colors** offers 16 swatches in four rows. A swatch sets the active pen index. **Modify Colors** opens channel controls for the palette itself. Choose a swatch, adjust red, green and blue, and click **OK**. **Reset** restores the starting palette in the requester and **Cancel** dismisses the changes. Changing the palette affects every object using the index. For an individual existing object, choose a new swatch and use **Tools > Color**. To improve contrast on the default dark canvas, choose a lighter swatch, use **Display > Set Color > Background**, then choose a darker drawing pen. Set the grid and ruler colors separately if needed.

## Files and output

| Save As item | Result |
| --- | --- |
| Drawing | Editable ASCII drawing. Open with **Project > Open > Drawing**. The geometry is in the extensionless file and the companion `.info` is a Workbench icon. |
| Part | Editable ASCII stock definition. Open with **Open > Parts** and place an instance with the Part tool. |
| IFF Bitmap | ILBM image of the current drawing window, including rulers and grid when enabled. High mode writes 640 × 400 and Medium writes 640 × 200. The program adds `.hpic` to the basename. Open with an ILBM-capable viewer. |
| Colors | A 16-color IFF palette resource, saved as `.hcol`. Load it with **Open > Colors**. The program's `hires.hcol` and `medres.hcol` are palette files. |
| Plot | Device command stream driven by the selected plotter profile. Enter a descriptive extension such as `.HPGL` for HP 7475A. Use a compatible plot viewer or device. |
| Part List | Plain-text part inventory. Supply a filename, for example `CLIP.LST`. |
| Settings | Text resource with program options, palette, plotter data and default paths. Restore it with **Open > Settings**. Quit and answer **Yes** to **Save Current Settings?** to store the options as `Draw.Defaults` for subsequent launches. |

The program reads its own drawing and part formats and the older record layout used on the data disk. It opened the stock **Gear Design** under `DF1:Drawings` and a one-line drawing saved by **Aegis DRAW Plus 2.01**. The program disk also supplies **PlotTest** in **Drawings**. The plot, bitmap and part-list outputs are for other readers and devices. Keep a native drawing for later edits. A stored drawer name in the header can point to an old disk. Use the actual location in the file requester.

## Plotting and printing

1. Choose **Project > Pick Plotter** and select a profile. The disk supplies profiles for HP 7448 Color Pro, HP 7470A, HP 7475A, HP DraftPro, Apple Plotter A and B, Enter Computer SP1200, Epson HI80, HI DMP 52 MP, Mannesmann PIXY 3, Penman, Roland CAM3 and three Roland DXY families.
2. Set **Project > Plot Size** and **Options > Orient Plot**. The HP 7475A profile starts at **15 × 10**, in inches according to its device conversion values. **Options > Format** sets drawing bounds and scale. **Plot Size** sets the output area. For the HP 7475A, a scale of 10 means 10 drawing units per inch, so a sheet 120 units wide takes 12 inches at that scale. Plot coordinates are measured from the sheet’s lower-left origin. Turn off **Display > Grid On/Off** for plots containing just the geometry.
3. Choose **Project > Save As > Plot**. Answer **No** to **Plot Drawing to Scale?** to fit the drawing to the plot area. Answer **Yes** for a scale plot, and check the geometry fits the chosen area. If a file consists mainly of a trailer, check the drawing bounds, scale, visible geometry and output area, or try a fit plot.
4. Enter the filename and let the write finish. The **HP 7475A** file contains HP-GL pen moves and stroke commands. **Epson HI80** writes `MA` and `DA` for movement and drawing. The same line also exported through the Apple size A, Mannesmann PIXY 3, HI DMP 52 MP and Enter Computer SP1200 profiles. Driver files in `Plotters` hold conversion values, pen counts and command templates.

**Project > Plot** is the direct device path. In the tested setup it wrote `DRAWPLOTDUMP` in the program drawer, byte-for-byte identical to the fit plot of the same drawing. The executable contains an AmigaDOS command to copy this file to `PRT:`. A 1989 report describes plotting trouble after launching from Workbench on a hard disk, with launching from the CLI as the remedy. In a CLI, change to the drawer that holds the program and run `Draw2000`. File plot export worked from the Workbench launch in this guide. [John Steiner, *Amazing Computing*, March 1989, p. 54](https://amigaland.com/dataz/press_magazine/Amazing_Computing/PDF_TXT/Amazing_Computing_Vol_04_03_1989_Mar.pdf#page=56)

**Project > Print > Window** opens **Print Size** for the current view. Review the prefilled X and Y fields, then choose **Print** or **Cancel**. **Full Page** starts with **Display Will Be Removed, Continue?**. Choose **Print**, then answer **Print Drawing to Scale?**. In the emulator the program went briefly to Workbench and returned to the drawing. Set up the printer in Amiga system Preferences. Physical printing and plotting were outside the emulator tests. A later review reports that its printing job was hard to abort once sent. [Douglas Bullard, *Amazing Computing*, October 1990, pp. 48, 52](https://amigaland.com/dataz/press_magazine/Amazing_Computing/PDF_Resized_A4/Amazing_Computing_Vol_05_10_1990_Oct.pdf#page=50)

## Solve common problems

- **The screen is blank after opening a file.** Try the scroll bars and **Full Display**. Check **Layers Shown**. Use a background color that differs from the drawing pens. An older drawing may have a very small or unusually positioned sheet.
- **Points land at surprising positions.** The visible grid and snap are separate. Check **Grid Size**, **Grid Snap**, **Data Snap** and **Rounding**. Use exact entry for geometry that must match known coordinates.
- **A tool or shortcut seems inactive.** Read the active tool name after selecting it. Use the menu or Fast Menu if the assigned Amiga keystroke is intercepted by the emulator. For a multi-point tool, pause at the first point and double-click to finish.
- **The file requester stays on the old drawer.** End the drawer edit with Return, then enter the filename again. The data disk's default drawers use **DF1:** even when the writable program volume is somewhere else.
- **The IFF bitmap is empty or truncated.** Wait for the write to finish before quitting or copying it. At cycle-exact A500 speed the bitmap write can be very slow. The verified files completed at faster emulation speed.
- **The drawing shows WAIT for a long time.** Redrawing a large drawing, displaying the grid or writing output can take time. **About Draw** shows memory available for another drawing, screen or edit.

Original practice drawings and output examples ·
