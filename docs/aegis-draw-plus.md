# Using Aegis DRAW Plus 2.01 (Amiga, 1985)

[![A wall rack for garden rakes](pictures/aegis-draw-plus.png)](https://youtu.be/BjrE7y0JXPg)

DRAW Plus is a 2D drafting program for the Amiga. It draws in real coordinates, supports layers and reusable parts, and can render a drawing to an Amiga bitmap or send it to a printer or pen plotter. The About box credits William Volk as designer, Red Shark Software and William Volk as creators for Aegis Development, Next Frontier Corp. for the 1985 copyright, and C. Heath and J. Goodnow in the thanks.

This guide follows the Amiga build that identifies itself as **Aegis DRAW Plus V2.01**. Menu names, requesters and command steps come from running that build. Disk-file observations and contemporary accounts are identified where used. There is no Help menu. The top status line, numeric-entry prompts and requester labels provide on-screen guidance. The supplied disk has no manual or help drawer. A surviving boxed copy is listed with preliminary documentation and *Inside Aegis Draw*. The printed manuals were unavailable for this guide. [Boxed Draw Plus 2.0 and its manuals](https://shop.myamigashop.com/collections/amiga-software/products/aegis-draw-plus-v2-0-%C2%A91986-aegis-development-inc-for-commodore-amiga)

There's a [film of drawing a wall rack for garden rakes](https://youtu.be/BjrE7y0JXPg) in it.

## Start it

The full 2.01 program is in the Amiga Museum ADF archive. The disk boots Workbench 1.2. In the tested setup the floppy drawer did not expose the DrawPlus icon. Use the extracted program on a writable Amiga volume, keeping the original disk read-only. [Amiga Museum application archive](https://amigamuseum.emu-france.info/Fichiers/ADF/Utilitaires-Applications/)

This was tested in FS-UAE with an emulated A500, Kickstart 3.1, 1 MiB chip RAM and 512 KiB slow RAM. Mount a private drawer as **Data** and boot the floppy. On Workbench, open **Data** and double-click **DrawPlus**. Allow time for the blank drawing and its rulers to appear. The program expects `Draw.Defaults`, `stroke.fnt`, `drawing.icon`, `part.icon`, `hires.hcol`, `medres.hcol` and the `Plotters` drawer alongside the executable.

## Mouse, windows and the first line

- Hold the right mouse button to display the menu bar. Keep holding it as you move from a menu heading through an item into its submenu. Release over the command you want. Release outside the menu to cancel it.
- Work in the white area with the left mouse button. A moving black outline shows a preview. Wait for the red crosshair to come back if the pointer says **WAIT**.
- The screen title reports the current tool and flags. `L` is the active layer, `F` is Filled, `S` is Smoothing, `G` is Grid Snap, `D` is Data Snap, and `R` is Rounding. The drawing name appears in the window title beneath it. The horizontal ruler increases to the right, and the vertical ruler increases up.
- Use the window's scroll bars to pan and the lower-right gadget to resize it. Click the window you want to work in. The screen depth gadget at the upper right switches between the DRAW Plus and Workbench screens.
- Choose **Tools > Line**, click its start, then double-click its end. A chain uses a single click at each intermediate vertex and a double-click at its last vertex. Wait for the preview to begin before moving on. **Return** can discard an unfinished line preview.
- Choose **Project > Save As > Drawing**. The requester has a **drawer** field above its file list and a **file** field below it. Edit the drawer, press Return to refresh the list, enter the basename in **file**, and choose **OK**. An empty drawer field targets the program drawer in this setup. Use a short, extensionless name. **Project > Save** or **Right Amiga+S** writes subsequent changes to that drawing.
- To reopen, choose **Project > Open > Drawing**. If AmigaDOS asks for `DF1:`, cancel its requester, dismiss **Wrong Diskette?**, and clear or replace `Df1:Drawings` in the drawer field. If DRAW Plus asks **Kill Existing Drawing?**, answer **Yes** after saving work you want to retain. The same remedy applies to the initial `Df1:Parts` setting.

## Project menu

| Command | Use |
| --- | --- |
| New Drawing | Open another blank drawing window. |
| Open → Drawing, Parts, Colors, Settings | Load a native drawing, a reusable part into stock, a palette, or saved settings. |
| Save | Write the active drawing under its current name. |
| Save As → Drawing, Part, IFF Bitmap, Colors, Plot, Part List, Settings | Write a native drawing, one stock part, the window bitmap, a palette, a plotter stream, a stock tally, or a settings file. See [files and output](#files-and-output). |
| Plot | Send drawing output to the configured plotter. For a disk file use Save As → Plot. |
| Print → Window, Full Page | Dump the displayed window or render the drawing for a page. Full Page has its own sizing and scale prompts. |
| Pick Plotter | Choose a driver from the `Plotters` drawer. |
| Plot Size | Set the plot area for output. See [printing and plotting](#printing-and-plotting). |
| Kill Drawing | Close the active drawing. Confirm **Kill The Drawing?** only after saving. |
| Fast Menu | Open the compact command window. |
| Quit | Confirm exit, then decide whether to save current settings to `Draw.Defaults`. Save drawings separately before quitting. |
| About Draw | Show the version, program credits and available Chip and Fast memory. |

## Tools menu and Fast Menu

The left column of **Tools** uses plain F1–F10. The uppercase F1–F10 labels mark the shifted editing shortcuts. Check the screen title after a keypress. In the tested FS-UAE mapping Shift+F7 left the previous tool active. The menus give direct access to every tool. **Project > Fast Menu** shows both rows of tools in a floating window. It also has **SAVE**, **Z-IN**, **Z-OT**, **FILL**, **SMTH**, **GRID**, **DATA**, **RND**, **NUM**, a pattern button and the palette. The **GRID** and **DATA** buttons control snapping. Close the panel with the small gadget at its top left. Fast Menu screenshot

| Tool | Key | How to draw |
| --- | --- | --- |
| Line | F1 | Click each vertex and double-click the last. |
| Rectangle | F2 | Click opposite corners. |
| Polygon | F3 | Click around the outline, then double-click the final vertex. DRAW Plus closes it to the first vertex. |
| FreeHand | F4 | Hold the left button and trace a stroke. Let go to finish. The file stores the sampled points. |
| Arc | F5 | Pick the center, a point defining the starting radius and angle, then the end of the sweep. The arc always runs counterclockwise from the first angle to the second. Watch the preview before clicking the last point. |
| Circle | F6 | Pick the center, then a point on the circumference. |
| Ellipse | F7 | Pick opposite corners of the bounding rectangle. |
| Text | F8 | Click the text anchor, type the label, and press Return. Set the character size in **Options > Font Size** before placing it. |
| Dimension | F9 | Pick two endpoints. DRAW Plus draws the dimension on that span. To place it parallel to an edge with clearance, use a separate pair of points and turn off Data Snap if the existing edge keeps attracting the pointer. |
| Part | F10 | Choose a stocked definition, then double-click in the drawing to place an instance. |

Two limits seen when making test drawings: the Text tool keeps only the first 30 characters of a label, and a coordinate or Format value of one million or more can be saved with its last digit missing (1000000 is written as 100000), so keep drawings below 1,000,000 units.

To make a filled outline, select **Options > Fill Pattern**, then choose **Preferences > Filled > On** before drawing. The Fill flag can be on even when you use a tool that cannot make a filled area. **Options > Line Pattern** and **Line Weight** set the stroke independently.

For a smooth path, choose **Preferences > Smoothing > On**, then use **Line** with several vertices and double-click the last one. The saved drawing retains the vertices and flags the path for smoothing. Turn it off again for ordinary straight-sided outlines.

A first technical drawing can be made with **Polygon** for the perimeter, **Circle** for the holes, **Text** for a label and **Dimension** for the width. Use the grid to place repeated offsets. The BRACKET reopen view shows a stepped perimeter, two holes and a separate width dimension.

## Enter and inspect exact geometry

With a drawing tool active, move the pointer into the drawing and press **Tab**. The **ENTER** strip at the top shows that tool's parameter order and starts the entry with the current snapped X,Y. Replace the prefilled coordinates to place the object elsewhere. Separate the numbers with commas, press Return to accept, or click **CANCEL** at the right. For a line, enter `110,25,22.5,30` for a line 22.5 units long at 30 degrees from (110,25). Turn off **Grid Snap** for free mouse placement and **Data Snap** if nearby geometry interferes. Tab entry supplies the coordinates directly.

| Tool | Numeric input |
| --- | --- |
| Line, Dimension | X, Y, length, angle |
| Rectangle, Ellipse | X, Y, width, height |
| Circle | X, Y, radius |
| Polygon | X,Y pairs for successive vertices |
| Arc | X, Y, radius, first angle, second angle |

The line example was verified in the running program. If Tab doesn't open the entry strip in an emulator, **Edit > Numeric** and the grid snap give exact positions too. The parameter order for the other tools is recorded in the executable's entry prompts.

**Tools > Stats** inspects individual geometry. Double-click the feature on its outline or at a point to open its requester. A rectangle's edge produces **Polygon Line**, with length, angle and layer. Use **Modify** after changing its fields or **Cancel** to inspect only. **Edit > Numeric** is a separate area operation. Enclose objects in a selection box and use the **Edit Numerically** requester to enter coordinates, width, height and angle for the selection. The first X,Y pair starts at the selection origin and the second pair starts at the same position for the result. Enter a smaller Width or Height to scale along that axis. Angles are entered in degrees.

## Editing single objects

The editing commands share the right column of **Tools**. Where you are changing an object, pick on its geometry. The highlighted outline indicates which object is hooked. Waiting between the pick and the next click gives DRAW Plus time to update the preview.

| Tool | Key | Operation |
| --- | --- | --- |
| Drag it | Shift+F1 | Pick the object, move the preview to the destination, and click to set it down. |
| Rotator | Shift+F2 | Pick an object, swing the pointer around the pivot while watching the preview, and click to finish. |
| Clone | Shift+F3 | Pick an object, move the copy preview and click to place it. The original stays in place. |
| Eraser | Shift+F4 | Double-click an edge of an object to remove it. |
| Explode | Shift+F5 | Try to break a picked part into editable components. The transformed CLIP still saved as a reference after the tested picks. |
| Sizer | Shift+F6 | Pick an object, move the pointer to size its preview, and click to accept. |
| Back | Shift+F7 | Double-click an object’s accessible edge to send it behind other geometry. The effect is visible with overlapping solid fills. |
| Color | Shift+F8 | Choose the new swatch, then double-click the object’s edge with Color active. |
| Stats | Shift+F9 | Open the selected feature's measured and editable fields. |
| Hook | Shift+F10 | Pick and highlight geometry without initiating a transform. |

## Editing areas

For most box selections, click a first corner in clear space, then move the pointer to surround the objects and double-click at the opposing corner. Mirror uses a separate direction click after you pick the box. Keep the area clear of unrelated objects. The operation appears in the status line while the selection is pending. The prior tool returns after the area operation finishes. Use the ordinary single-object tools or Stats for a single edge or point.

| Edit command | Use |
| --- | --- |
| Undo | Right Amiga+Q. Reverse the preceding change when an undo record is available. |
| Cut | Right Amiga+X. Put selected geometry on the clipboard and remove it from the drawing. |
| Copy | Right Amiga+C. Put selected geometry on the clipboard for Paste. |
| Paste | Right Amiga+P. Move the clipboard preview into position and double-click to place the contents in the active drawing. The box preview includes the margin from your original selection. |
| Erase | Right Amiga+E. Erase objects in a box selection. |
| Modify → Size, Rotate, Distort | Transform the selected area. Size changes scale, Rotate turns it, and Distort changes proportions. |
| Modify → Paint, Pattern, Weight | Apply an attribute across the selected area. Set the desired drawing color, line pattern or weight before the operation. |
| Group | Replace selected geometry with a named part instance and add its definition to the drawing's stock. |
| Mirror | Copy and reflect an area. Click its first corner, click the opposite corner once, then click outside that box in the direction of the copy. Clicking to the right reflects the contents across the right edge. The original stays in place. |
| Array | Make successive copies. Select an area, then enter the Width and Height offsets between copies, the Angle, and the number of additional copies in **Array Area**. For example, Width 30, Height 15, Angle 0, and # Of Copies 2 retains the original and adds copies at offsets (30,15) and (60,30). |
| Numeric | Open the area geometry requester for exact changes. |

## Parts

1. Draw the component. Choose **Edit > Group**, enclose it in the selection box, and double-click the second corner. At **Type Name**, give the part a short unique name and press Return.
2. The selected objects become a part instance. **Tools > Part** brings up **Parts In Stock**. Choose a definition, move to an insertion location and double-click. A new instance refers to the same stock definition.
3. To keep a component for other drawings, use **Project > Save As > Part**, pick a stock definition and save it in a writable drawer. To bring it into a different drawing use **Project > Open > Parts**. It appears in the receiving drawing's stock. Use the Part tool to place it. An existing stock name can cause a duplicate-name error.
4. **Save As > Part List** writes a count of placed instances by name. Saving a native drawing retains the definitions it needs along with the instances. To transform an instance numerically, enclose it with **Edit > Numeric** and change the selection Width, Height or Angle. Scaling or rotating this way keeps the stock definition and stores the transform on the instance. Check that **Explode** actually decomposed the instance before editing an individual component.

The CLIP reopen view shows a standalone part loaded into stock and placed. GROUPED and PLACED show one and two insertions respectively.

## Display, zoom and layers

| Display command | Use |
| --- | --- |
| Zoom → In | Magnify a chosen area. Click one corner of the region and double-click the other. |
| Zoom → Out | Return toward a wider view. |
| Zoom → Window | Mark a region as for Zoom In. DRAW Plus opens a detail window for the same drawing. Keep the overview behind it, or close the detail with its upper-left gadget. |
| Full Display | Return the active view to the full drawing format. |
| Grid On/Off | Show or hide the grid. **Grid Snap** is independent of grid visibility. |
| Ruler On/Off | Show or hide the coordinate rulers. |
| CrossHair On/Off | Switch the crosshair display. |
| Set Color → Grid, Background, Ruler | Set those window colors using the palette. |
| Repaint Grid | Redraw the on-screen grid. |
| Layers Shown | Open the **Layers Displayed** grid and choose which layers appear in the active view. |
| Resolution → 640 x 200, 640 x 400 | Choose the medium or interlaced high-resolution display. The display is rebuilt and redrawn in the new mode. The same drawing geometry remains active. |

Use **Preferences > Layer** to select where the next object will go. The **Active Layer** requester labels columns A–Y and rows 0–9. Click the cell and check the layer in the title bar after confirming. The default is A0. Initially only A0–P0 are enabled. To draw on B1 or any other unmarked cell, first enable it in **Display > Layers Shown**, choose **OK**, then select it under **Preferences > Layer**. To see a B1 entity after a fresh launch, enable B1 in the view again. For a simple layered drawing, draw a base outline on A0, switch to B0 and draw reference geometry, then hide B0 with **Layers Shown** to inspect the outline. Restore B0 before checking the complete drawing. Active Layer requester · LAYER fixture

## Options, preferences and colors

| Options command | Settings |
| --- | --- |
| Line Pattern | Solid and eight broken patterns. Select by the line sample. |
| Line Weight | Four stroke weights, from thinnest at the top to thickest at the bottom. |
| Fill Pattern | Eight swatches, including solid, horizontal, vertical, grid and diagonal hatching. Set **Filled** separately. |
| Grid Size | X and Y spacing, initially 5 and 5. Click **Modify** to accept. |
| Grid Pattern | Set the pattern used to draw grid lines. |
| Units | **English**, **Decimal** or **Feet** for numeric presentation. Check the format before entering or reading measurements. |
| Orient Plot | **Horizontal** or **Vertical** plot orientation. |
| Set Rounding | Set the numeric rounding increment. Choose **Preferences > Rounding > On** to use it. |
| Format | Set drawing name, lower-left X and Y, Width, Height and Scale. The initial rectangle starts at (0,0) and is 168 by 120. Use **Display > Full Display** to see the resulting extent. |
| Font Size | Set stroke character Width and Height for subsequent text and dimensions. The defaults are 5 and 10. |

Choose **On** or **Off** from a flag’s submenu. Check the corresponding status flag after changing it.

| Preferences command | Effect |
| --- | --- |
| Layer | Set the active drawing layer. |
| Filled | Enable fills for newly drawn closed shapes, using the current Fill Pattern. |
| Numeric Display | Show numeric feedback as you work. |
| Grid Snap | Pull mouse placement to increments from Grid Size. |
| Data Snap | Pick up points from existing geometry. Turn it off to place features close to an existing edge without attaching to it. |
| Rounding | Enable the rounding increment entered under Set Rounding. |
| Smoothing | Turn a chain of Line vertices into a smooth curve. It uses the same input points. FreeHand continued to display its sampled segments in the tested strokes. |

**Colors** has a 4 × 4 array of swatches. Choose a swatch to set the drawing color for new marks. **Modify Colors** opens a swatch selector with red, green and blue sliders. Select a swatch, adjust its channels, and choose **OK**. **Cancel** dismisses the changes. **Reset** restores the requester’s starting palette. Changing one entry changes how all objects using that index look. To recolor one existing object, choose its new swatch and use **Tools > Color**. Keep the pen and background colors distinct so the preview and finished geometry remain visible.

## Files and output

The **Open** menu is divided by file type. Open an extensionless DRAW drawing under **Drawing**, a stock part under **Parts**, a color map under **Colors**, or an options file under **Settings**. **Save As** chooses which kind of file to write. Keep your native drawing so that geometry, text and part instances stay editable.

| Save As item | Result and how to reopen it |
| --- | --- |
| Drawing | Native ASCII geometry, including bounds, entities, stock definitions and part placements. No extension required. Open with **Open > Drawing**. |
| Part | Native ASCII stock definition. A filename such as `CLIP.part` is convenient. Open with **Open > Parts** and place the definition with the Part tool. |
| IFF Bitmap | An ILBM image with the resolution's palette, written from the drawing window. Enter the basename. Both 640 × 200 and 640 × 400 exports end in `.hpic`. View it in an ILBM reader. |
| Colors | An IFF palette resource containing a 16-color map. In 640 × 200 mode the exporter appends `.hcol`. Load the resource with **Open > Colors**. |
| Plot | Plot commands in the current driver's language. Supply a descriptive extension yourself, for example `.HPGL` for the HP 7475A. Inspect the stream in an appropriate plot viewer or send it to the corresponding plotter. |
| Part List | A text inventory of parts used and their quantities. Supply a filename such as `CLIP.LST`. Read it in a text editor. |
| Settings | A text settings resource. Supply a name. **Open > Settings** restores settings, including the active tool. **Quit**, followed by **Yes** at **Save Current Settings?**, writes the startup copy `Draw.Defaults`. |

The distributed `hires.hcol` and `medres.hcol` are palette resources. `stroke.fnt` is the drafting font. A saved native file may have a separate Workbench `.info` companion. The native geometry is in the drawing file itself.

Save with a blank drawer if you want a native file header with a bare name. If the header includes a drawer from an older installation, browse to the actual file location when opening it. DRAW Plus 2.01 opened the disk’s PlotTest drawing, the smeagle drawing from the separate Draw Plus 2.0 ADF, and a one-line file from Amiga DRAW 2000 1.0. The 2.0 drawing’s geometry was above the initial viewport. Scroll with the right-hand bar if a small-format older drawing initially looks empty. The Draw Plus 2.01 and DRAW 2000 1.0 line files shared the 81086 drawing signature and used different line record size fields. Validate representative geometry before relying on interchange. Read **Not a Drawing File** and **Not a Part File** as signals to check the chosen file type and version. A palette or bitmap may both begin with IFF framing, but only a palette resource belongs in **Open > Colors**.

## Printing and plotting

1. Under **Project > Pick Plotter**, select a driver. The disk has HP 7448 Color Pro, HP 7470A, HP 7475A and HP DraftPro drivers, plus Apple, Enter Computer, Epson, Houston Instruments, Mannesmann, Penman and Roland drivers in `Plotters`. These are command templates supplied as files. Picking a driver sets its plotter defaults.
2. Set **Project > Plot Size** and **Options > Orient Plot**. The HP 7475A profile starts at Width 15 and Height 10. **Options > Format** controls the drawing extent and scale. Plot Size is the output area.
3. Use **Project > Save As > Plot** and answer **Plot Drawing to Scale?**. For a quick check, answer **No** to fit the drawing to the configured page. Answer **Yes** when you need the drawing scale and the geometry fits the area. Off-page geometry can be omitted. If the output contains only a plotter trailer, try the fit option and check the size and scale.
4. Wait for the file to finish before reading it or issuing another command. The tested HP 7475A stream includes pen selection, line type, pen up/down and absolute coordinates. The same drawing was exported with the Epson HI80, Mannesmann PIXY 3 and HI DMP 52 MP drivers, each in the driver’s own command language. **Project > Plot** is the direct-output route.

**Print > Window** uses the current view. **Print > Full Page** asks for print size and scale and may temporarily remove the display. The printer selection is the Amiga **Preferences** printer setup. The Full Page route was tested through the display-removal confirmation. Actual printer output and direct plotting require a suitable peripheral connection. The contemporary packaging describes the window dump and full-page print routes. [Draw Plus packaging](https://shop.myamigashop.com/collections/amiga-software/products/aegis-draw-plus-v2-0-%C2%A91986-aegis-development-inc-for-commodore-amiga)

## When something seems wrong

- A command can take several seconds to redraw the view. IFF bitmap saves took about twenty seconds at 640 × 200 in the earlier run. Let the write finish before quitting or copying the file off the guest volume.
- Holding the right button displays the menus. A quick press can miss the command. When entering a second point immediately after tool selection, leave a short pause between clicks.
- Check the active layer, visible layers, pen color and zoom when geometry seems to vanish. A white pen on a white background still produces geometry in the file.
- If points jump near an existing edge or vertex, turn off Data Snap. Check Grid Size after zooming if the spacing seems to have changed. A contemporary DRAW Plus report describes grid behavior changing with zoom. [1987 DRAW Plus user discussion](https://decnotes.datacellar.net/showtopic.php?conf=25&topic=1073745106&userno=101)
- If a part is in stock but absent from the canvas, use **Tools > Part** to place it. Part definitions and part placements are separate.
- Watch **About Draw** for available memory. Many windows and interlaced resolution use more chip memory, and complex drawings can redraw slowly. If an edit warns that memory for undo is low, save a separate copy before trying it again. A period review describes the redraw delay on complex drawings. [Commodore Magazine, February 1989, p. 105](https://electronicsandbooks.com/edt/manual/Magazine/C/Commodore%20Magazine%20US/Commodore_Magazine_Vol-10-N02_1989_Feb.pdf#page=107)

