# Using Supercharged Easy-Draw 2.26 (Atari ST, 1988)

[![A label for an egg carton](pictures/easy-draw-atari.png)](https://youtu.be/enT0FhOSJkY)

Supercharged Easy-Draw is Migraph's object drawing and page-layout program for the Atari ST. Build a page out of lines, shapes, text blocks and linked bitmap pictures. You can move, resize and stack the pieces, keep them in groups, and print the same drawing at the resolution of the output device. The About box in 2.26 names Paul Mazurek and Kevin Mitchell. It credits Migraph, Inc. and gives 1986–87 copyright dates. The supplied release notes are dated March 30, 1988.

There's a [film of drawing a label for an egg carton](https://youtu.be/enT0FhOSJkY) in it.

## Start it

1. Set the ST to **ST High** (640×400 monochrome) or **ST Medium** (640×200 colour). Restart after changing the monitor if the emulator requires it. The program explicitly rejects ST Low. The Supercharged disk notes call for at least 1 MB.
2. Boot from a copy of the Easy-Draw program disk, or set up a writable hard disk and boot from that. GDOS has to run at boot from `AUTO\GDOS.PRG`. Keep `ASSIGN.SYS` on the boot drive and point its `PATH` line at the drive holding `GEMSYS`. For a hard disk copy on C:, use `PATH = c:\GEMSYS\`. Keep the font files and device drivers together in that directory, including `META.SYS` for device 31. Match screen fonts to the monitor. In the supplied assignment, the medium-resolution fonts are listed under 03 and the high-resolution fonts under 04.
3. Keep `EASYDRAW.PRG` and `EASYDRAW.RSC` in the same folder. Double-click the PRG, or set it as the autostart program in an emulator. Also keep `OUTPRINT.PRG`, `OUTPRINT.RSC`, `DEFAULT.OPT` and `DEFAULT.REM` handy for printing. Run `SCHARGER.PRG` with its own RSC when you need the bitmap converter.
4. Wait for the empty page `EMPTY_1.GEM` to be drawn. The hourglass can remain visible for several seconds. If you get a GDOS, font or META.SYS error, check the boot and assignment paths and reboot. If you get a resource error, check the current folder and the RSC.

## The page and the mouse

The main window shows part of a sheet of paper at Normal zoom. Use the scroll bars and arrows to see the rest. The left margin holds the Clipboard and Trash. The title bar names the file. Use the corner gadget to change between full and reduced window size, and the bottom-right handle to resize a reduced window.

The right button changes what the mouse does. In the normal selection state, right-click inside the sheet to open the **Draw** palette at the pointer. Choose a tool with the left button. A tool can stay active for more than one figure. After drawing, right-click to finish or leave that tool and return to selecting. The selected figure usually has a box with handles. If you can still see an outline or line following the mouse, finish placing it before going to a menu. Hover over a menu title and click the command. Click away to dismiss a menu.

A left click on a figure selects it. Click on an exposed edge when shapes overlap. Click on blank page to clear the selection. Drag the body of a selected figure to move it, or use its handles to change its size. **Edit → Size** and **Stretch** choose how the handles resize objects. Hold Shift to build a multiple selection, or sweep a box over the figures from a blank part of the sheet. The larger shape can be hard to deselect if it covers the entire window. Zoom out or scroll to expose some empty space. A period review describes copying objects to and from the Clipboard and dragging selected figures between the two drawing windows. Use reduced windows so both are exposed.

## Make a drawing

1. Choose **Page → Size** first, then select the paper and orientation. The choices are Letter, Legal, Double, B5, DIN A4 and DIN A3. Select inches or metric for the ruler and grid, and Portrait or Landscape for the sheet.
2. Enable **Page → Rulers → Display** if you want scales along the axes. **Grid → Spacing** has separate horizontal and vertical spacing and ruler offsets. Enable **Grid → Display** to see the dots, and **Grid → Snap** to place points on the spacing you set. **All Points** (the menu shows F19) changes snapping from a reference point to all applicable points. Use the menu if the keyboard lacks the ST's shifted function-key equivalent. You can hide the dots while leaving snap on.
3. Right-click over clear page and choose a tool. On ST High the Draw palette is two columns. Use the left column for the circular forms and the right column for corresponding elliptical forms.

| Draw palette, from the top | Left | Right |
|---|---|---|
| Row 1 | Rectangle | Rounded rectangle |
| Row 2 | Circle | Ellipse |
| Row 3 | Circular pie or sector | Elliptical pie or sector |
| Row 4 | Circular arc | Elliptical arc |
| Row 5 | Straight line | Polyline |
| Row 6 | Freehand stroke | Text block |
| Bottom | **IMAGE** spans both columns | |

For a rectangle, drag out the two corners. Then place or accept the outline at the intended spot and right-click to return to selection. For a straight line, set the first end, move the pointer to set the second end and finish it there. If it still rubber-bands after button release, left-click the endpoint. Circular and elliptical tools start from the centre and use the pointer to set the radius or radii. Keep room between the centre and the page edge for both halves of the ellipse. The sector tools include the radial sides. For an arc or pie, select the result and use **Edit → Arc / Pie** to switch to arc editing. The menu bar becomes a readout for **Begin**, **End** and the percentage of a full turn. Right-click to return to selection. A new circular pie starts as a 90° quadrant. For a polyline, press at the start, drag to the end of the first segment and release. Right-click, move to where the figure should sit, and right-click again. Clicking does not add more points. Add them afterwards with **Edit → Polyline** (below). In point editing the keyboard's **Insert** key asks Before or After the current point (the one nearest the pointer, marked with a square) and adds a copy of it; hold the button down on the square for a second or two and drag it to its place. Right-click to leave point editing. Use **Open/Close** to change whether the endpoints are joined. The freehand tool records a path as you move the mouse with the button down.

To prepare an illustration for printing, keep the page shape in mind at Normal zoom and check **Zoom → Full Page** before saving. A one-to-one scale drawing on standard paper can use rulers and a snapping grid. For larger subjects, choose a paper scale yourself and set the grid to its paper-space equivalent. For example, at 1:20 a 200 mm spacing in the subject is 10 mm on the sheet. The grid is a placement aid. Include a drawn scale or descriptive measurement where the printed drawing needs one.

### Zoom and view controls

- **Zoom → Area** magnifies a dragged rectangle. The program rejects an area when the work area is off screen. **Normal** returns to original scale. **Full Page** fits the current sheet in the window. **Last** returns to the preceding view.
- **Page → Image → Display** toggles the display of linked bitmap objects. Remember to turn it on when checking a layout with pictures.
- **Page → Select All** selects the figures on the active sheet. **Erase All** asks for confirmation, clears the page and gives it an empty drawing name. Save the current work first if you need it.

## Select, modify and arrange

| Menu item | What to use it for |
|---|---|
| **Edit → Delete / Undelete** | Discard the selection and recover a deletion from Trash. Empty Trash if the program reports that it has run out of figures. |
| **Copy** | Make a copy of the selected figure or figures. Position the copy with the mouse. Use Clipboard or the second window to carry pieces between drawings. |
| **Flip / Mirror / Rotate** | Reflect or turn the selection. The original Easy-Draw review describes quarter-turn rotation and cautions that fill patterns and text do not turn with the figure. If you need arbitrary numeric rotation, see the separate Easy Tools accessory. |
| **Open/Close** | Switch an eligible outline between open and closed. Closing a polyline makes its ends meet and makes it suitable for fill. |
| **Size / Stretch** | Select the resizing mode for the handles. Use Size to resize as a whole and Stretch to adjust the proportions. |
| **Arc / Pie** | Select one arc or sector for quick editing. Watch the angle readout in the top bar. |
| **Image Info** | Inspect a linked image and choose Preserve or Ignore for aspect ratio before resizing. |
| **Polyline** | Enter point editing. Move points with the mouse and use the point controls to insert or delete a point. The insertion prompt offers Before or After the current point. F1 toggles open/closed, F2 toggles snap, and F10 splits the line at the current point. Endpoints cannot serve as a split point and a polyline needs at least two points. |
| **Text** | Open the selected text block for editing. F10 is the short route when exactly one block is selected. Switch to Normal zoom first. |
| **Arrange → Put in Front / Put in Back** | Change the stacking order of the selection. Useful when an opaque shape covers another. |
| **Create / Explode** | Group selected figures so they can be moved or resized together. Explode restores the individual editable figures. |
| **Left / Center / Right** | Align selected figures horizontally by edge or centre. |
| **Top / Middle / Bottom** | Align selected figures vertically by edge or centre. |
| **Center of Page / Even Distance** | Centre selected work on the sheet, or space several selected figures evenly. The menu enables commands when the selection is eligible. |

The shortcuts printed in menus use the ST modifier symbol. If an emulator maps it differently, use the menus. **Desk → EASY-DRAW info** displays the version, credit and the number of figures in each window. The rest of Desk lists any accessories loaded at boot. The supplied `SNAPSHOT.ACC` is an optional screen capture accessory.

## Lines, fills and text

Select a figure before changing its appearance. A change made without a selection can become the default for subsequent figures. A drawing tool may inherit the style used in the session, so check the Line and Pattern ticks when a new object looks unexpected.

- **Line** offers None, solid and several broken strokes. It also shows width swatches and separate starting and ending cap or arrow choices where available. Apply a style to an existing line by selecting it first. Select **None** for an outline-free filled shape.
- **Pattern → Styles** opens a panel of basic fills. **Transparent** lets the objects behind show through the gaps in a pattern. **Shadow** toggles an offset shadow.
- **Pattern → User Pattern** edits one 16×16 tile. Click squares to toggle them, use **Clear** or **Invert**, and use the **Move** and **Copy** controls to reposition or copy areas within the tile. **Save** and **Load** work with `.PAT` files. **OK** accepts the tile. Choose the user tile in **Styles** to apply it to a figure.
- **Color** offers indexed colour swatches. **Settings** opens separate selections for Line, Fill and Text. On a monochrome monitor most distinctions are visible only on a colour output device. Use contrasting fill patterns if the drawing is going to monochrome output.

### Text blocks

At Normal zoom, choose **TEXT**, drag out the size of the text block and place it with the mouse. The editing menu bar changes to a line headed **F1:Load Ascii**. Type the text there, using Return for a line break. Right-click to leave the editor. To change the wording later, select the block and choose **Edit → Text** or press F10.

**Text** lists Normal, Bold, Light, Italic, Outlined, Underlined and Justify, with point sizes and the faces installed in GDOS below. The available sizes depend on the fonts in `ASSIGN.SYS`. Switch to Normal zoom and check the block after changing face or size. The on-screen rendition at magnified views can use the nearest available bitmap strike, which affects alignment.

While editing, **F1** imports plain ASCII into a block. The program asks whether to preserve all carriage returns, replace all with spaces or replace returns beyond column 60. **F2** toggles justification in the editor. **F10** splits the block at the current position, with a confirmation. The 2.10 disk notes identify the selected-block F10 shortcut and the expanded ASCII editing buffer as changes. The March 1988 notes warn that older 2.x files keep their original text line spacing until you reselect the block and set its point size again. You may then need to resize the block. Those notes give the same advice for updating older thick line widths.

## Save, load and transfer pages

- **File → Save** (F1 outside the text and point editors) saves the current drawing, asking for a name the first time. **Save As** asks for a different name. Use a short Atari 8.3 filename, such as `PLATE.GEM`. The selector is already filtered to `*.GEM`. Select a drive on the right, double-click a directory to enter it, and use the folder icon at the top of the list to go back up. For a new drawing, type the base name in Selection and click OK. A read-only master disk cannot hold your new files.
- **File → Load** first asks **REPLACE** or **MERGE**. Replace opens the selected drawing in the current window. Merge reads its objects into the current page. Save before replacing work you need to keep. Choose a filename in the selector and click OK.
- **Open #2** creates or opens the second working window. **Close #2** closes it, with a save prompt when required. Reduce and move the windows to make switching and dragging between them easier.
- **.BAK files** toggles backup generation when replacing a drawing on disk. A backup contains the preceding drawing. Keep the .GEM filename for the copy you intend to open.
- **OUTPRINT** invokes the companion output program, and asks whether to save the active drawing first. **Quit** also offers to save. Returning to the desktop does not preserve the contents of the Clipboard or Trash.

This release writes editable GEM metafiles with extension `.GEM`. The same file is the input for OUTPRINT. Some accounts of the original release describe separate `.EZD` and `.GEM` saves. The July 1986 update announced a move away from the dual format. Use `.GEM` with 2.26. Migraph documents compatibility with older 2.x `.GEM` drawings, with the spacing and width caveats above. General GEM metafiles can contain graphics commands this editor does not understand. A file with that extension alone is no guarantee of full editability. [Early ST-Log review and 1.1 update note](https://www.atarimania.com/mags/pdf/st-log-magazine-issue-04.pdf#page=37)

## Import and convert bitmaps

The SuperCharger converter reads a bitmap, reduces it to monochrome if necessary, and saves a GEM `.IMG`. It can also save a small `.GEM` companion to place the image. Keep the companion and bitmap together. In Easy-Draw, choose **IMAGE** from the Draw palette. Drag a rectangle for the picture, move its floating outline into position and right-click to confirm. The chooser filters for **.IMG**, so select the bitmap itself. Right-click again if the image tool is still active. The small GEM companion is useful when a program expects a metafile for an image. Once placed, select the image and use its sizing handles to resize it. **Edit → Image Info** controls whether resizing preserves the original aspect. Carry the IMG file along with the final drawing. Easy-Draw saves the Atari drive and path used for a placed image. Put the bitmap back at that location when reopening on another ST, or import it again from the new location. If the sheet opens with a rectangle in place of a bitmap, check **Page → Image → Display** and the image location.

| SuperCharger menu | Commands |
|---|---|
| **Desk** | **SuperCharger info** identifies the converter and credits Paul J. Mazurek. Other entries are the computer's loaded accessories. |
| **File → Load** | **Degas**, **Degas Elite**, **.IMG**, **MacPaint**, **NEOchrome**. Pick the source format first, then the file. For MacPaint with an extra MacBinary-style header, use the prompt to skip the first 128 bytes when appropriate. The converter resource reports that colour IMG is unsupported. |
| **File → Save** | **Clip (.IMG)** writes the defined region. **Full (.IMG)** writes the whole source. Accept the companion GEM prompt if you want to place the result in Easy-Draw. **Quit** returns to GEM. |
| **View** | **Open Full / Close Full** toggles the full-image view. **Normal**, **2x** and **4x** control magnification. Use **Define** under Clip to mark a rectangle, **Redisplay** to see the clip and **Show Size** to read pixel dimensions, the clip's position, and source pixel size in microns. |
| **Edit** | **Pen** retouches the monochrome image. **Invert Image** swaps foreground and background. **Clear Image** clears the working bitmap. |

When loading colour material, the converter offers **Colors to Black**, **Auto-Mapping 2×2**, **Auto-Mapping 4×4** and **Table-Mapping 4×4**. Mapping to black suits a crisp line drawing. The other mappings use dot patterns to suggest shades. Choose based on screen preview and print scale. [Period SuperCharger overview](https://www.atarimania.com/mags/pdf/Portland_Atari_Club_1988_09.pdf#page=6)

## Print with OUTPRINT

OUTPRINT 1.04 is a separate GEM program. Start it from **File → OUTPRINT** in Easy-Draw or run `OUTPRINT.PRG` from GEM after booting with the same GDOS configuration. It takes a list of drawings in one folder. When launched from Easy-Draw it adds the current drawing to a new list and can open the Start Outprint dialog immediately. Cancel the dialog if you want to edit the list first. The print list uses `.LIS`, and an options file uses `.OPT`. Keep each list beside the drawings it names. Use a master copy of the program configuration and a working copy for edits.

| Menu | Commands |
|---|---|
| **Desk** | **Outprint Info** shows the version and attribution. Other slots belong to desk accessories. |
| **File** | **New** makes a list, **Open** reads a saved list, **Close** closes it, **Save / Save As** write it. **Get Options / Save Options** load and save a settings file. Type the full filename with `.OPT` when saving options. **Start Outprint** asks for Screen, Printer, Plotter or Camera and the copy count. **Quit** exits the utility. |
| **Edit** | **Add Name** chooses a drawing, **Duplicate Name** repeats an entry, **Remove Name** removes an entry from the queue. All entries must come from one directory. |
| **Options → Device** | Choose the printer device ID and paper size. The dialog reports resolution and has notes fields. The supplied `DEFAULT.REM` stores the default ID, paper size and remarks. |
| **Options → Screen** | Set the hold time in seconds and whether to cycle the list. Choose Key to wait for a keystroke, or 2, 5, 10 or 20 seconds. This is a convenient visual check before printing. |
| **Options → Printer** | Full Scale or Best Fit, initial/final form feed, horizontal and vertical alignment, and background printing where supported by the installed driver. Use Full Scale for measured drawings. |
| **Options → Plotter** | Full Scale or Best Fit and horizontal and vertical alignment. Requires the relevant GDOS driver. |
| **Options → Camera Film / Camera Color** | Film stock and lightness, or indexed colour and per-channel colour settings for the camera driver. |
| **Options → Make Default** | Store the current defaults for the next run. Use a writable setup folder. |

The disk release notes list 21 for FX-80-compatible 9-pin devices, 23 for LQ-800-compatible 24-pin devices, 25 or 27 for 150 or 300 dpi HP LaserJet Series II, and 29 for the Atari SLM804 laser. The supplied assignment names drivers that may not be present on a given copy. The 2.26 disk carries `FX80.SYS` and `SLM804.SYS`. Check that fonts required by the chosen driver are installed as well. The release notes say to choose 11×17 paper in OUTPRINT if printing an 11×17 landscape sheet on a wide-carriage printer.

## Sources and version scope

The program identifies itself as 2.26. The bundled `HOUSE.GEM` also opens in ST Medium, with the medium-resolution fonts. `READ.ME`, `REL210.TXT`, `FIX_NOTE` and `ASSIGN.SYS` on the program disk explain changes and configuration. These period accounts provide context, including features of earlier releases and the optional Easy Tools accessory.

- David Plotkin describes the original editor, mouse modes, grouping and printing. [Antic, July 1986](https://www.atarimagazines.com/v5n3/EasyDraw.php)
- The February 1988 review covers the second window, Clipboard, ASCII text and SuperCharger changes. [ST-Log, issue 17](https://www.atarimania.com/mags/pdf/st-log-magazine-issue-17.pdf#page=44)
- The Easy Tools accessory adds numeric inspection, measurement, rotation, conversion and polyline text. Its features are described in the period article and require that separate accessory. [ST-Log, issue 36](https://www.atarimagazines.com/st-log/issue36/32_1_THE_PERSONAL_PUBLISHER_USING_THE_MIGRAPH_ART_DEPARTMENT.php)
