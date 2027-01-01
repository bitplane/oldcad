# Using Elite Software Drawing Board 6.01 (Windows, 2001-2011)

[![The air ducts of a deer camp](pictures/elite-drawing-board.png)](https://youtu.be/7pVYV8mzqeU)

Drawing Board is a small 2D drafting program for heating and air-conditioning work, made by Elite Software Development of Bryan, Texas. It draws floor plans (rooms, walls, windows, doors) and duct layouts that Elite's calculation programs read: Rhvac (residential loads), Chvac (commercial loads) and Ductsize (duct sizing). It also draws ordinary lines and shapes on its own. The drawing engine inside it is the MetaDraw control by Bennet-Tec. This guide was made from version 6.01.195, the demonstration version whose installer files are dated February 2011. It installs with Ductsize 6, and Ductsize has the same drawing board built in.

There's a [film of drawing a deer camp duct plan](https://youtu.be/7pVYV8mzqeU) in it.

## Contents

Starting and installing; the screen; your first drawing; drawing and editing; rooms, walls, windows and doors; ductwork; the menus; settings; files; printing; traps; running it today.

## Installing and starting

- Drawing Board is not sold by itself in this form. The setup program of Ductsize 6 (also of Rhvac and Chvac) installs it in its own folder, `Elite Software\Drawing Board 6`. The program is `DrawBrd.exe`. Older installs used `C:\Elite\DrawBrd`.
- You can use it two ways: the stand-alone program, or the Drawing Board window inside Rhvac, Chvac or Ductsize (menu **Project > Drawing Board**). Only the second links the drawing to calculations: room areas, wall and window data and duct lengths are read from the drawing. Use the stand-alone program when you only want to draw and print.
- Install a printer before you start (any Windows printer driver will do). Without one, **File > New** can leave an empty window and the program stops responding.
- It was written for the Windows of the XP and Vista years; its version history (`Readme.doc`, 2001-2010) records changes made for Vista.
- The demonstration version shows "Demonstration Version" in **About**. It asked for no key or serial number, and drawing, saving and exporting were not limited. Ductsize's demonstration has limits of its own on the number of trunks and runouts.
- If a box at startup says `TIPOFDAY.TXT` was not found, untick **Show Tips at Startup**.

## The screen

- **Menus:** File, Edit, Draw, Format, View, Drawing Board Tools, Tools, Window, Help. With no drawing open there are fewer.
- **Toolbars:** new, open, save; select, zoom and pan, zoom buttons, zoom percentage, rulers, catalog, print preview; undo, cut, copy, paste, delete; properties, units, scale, grid, a **layer** list, a **sheet** list, page setup, fill colour, line colour, line style.
- **Catalog Browser** (left, top): the ready-made objects, one catalog at a time. Pick a catalog from the drop-down list or from the small icon tabs on its right edge.
- **Object Properties** (left, bottom): everything about the selected object, in four tabs: Standard, Special, Appearance, Font.
- **Drawing window** with rulers. The white sheet is the page. Each open drawing has a button on the program's taskbar at the bottom.

## Your first drawing: a room plan

1. **File > New** (Ctrl+N). In **New Drawing File**, on the **Templates** tab, pick `8.5 x 11 Qtr. Scale with Border` and click OK. That is a Letter page at 1/4" = 1'-0", measured in feet and inches.
2. The template's border and title block are a single object. To start on a blank page, click the border line and press **Del**. To keep it, leave it.

Steps 3 to 5 use the Catalog Browser and come from the help. **Under Wine they do not work:** dragging places nothing, and the Rhvac catalog's **Copy** is greyed. Skip to step 6, which draws a plain room that has no room data in it. (Furniture, appliances and other objects from the plain catalogs can still be placed: see "Running it today".)
3. **The room.** In the Catalog Browser choose **Rhvac MJ8 Drawing Objects** and drag **Room/Walls** onto the page. You get a room with four walls. Drag one of its white handles to size it, or drag a single wall.
4. **Window and door.** Drag **Window** onto a wall, and **Single Door** onto another wall. Doors and windows can only be dropped on a wall.
5. **North arrow.** Drag it onto the page, then right-click it to pick the direction.
6. Without the catalog: **Draw > Rectangle** and drag from one corner of the room to the other. The corners snap to a 6" grid.
7. **Dimension it.** **Draw > Dimension Line**, then drag along one side from corner to corner. The length is written in the middle, for example `10'-0"`.
8. **Label it.** Zoom in first, for example **View > Zoom To Fit All** (text is real size and very small on a whole page). **Draw > Text**, click where it should start, type the name, press **Enter**. The label gets a thin box round it.
9. **File > Save** (Ctrl+S), give a name. The file is a `.dbp`.
10. To check it, close the program and open the file again with **File > Open** (Ctrl+O).
11. To hand the drawing to another program, use **File > Export...** and choose **WMF** or **EMF**, not DXF (see *Traps*).

## Drawing shapes (the Draw menu)

Pick a tool, then use the mouse. A finished shape is not left selected; the pointer goes back to selecting.

| Command | How to draw it | Notes |
|---|---|---|
| Line | drag from end to end | Shift keeps it horizontal or vertical; Ctrl turns snapping off |
| Rectangle | drag corner to corner | Ctrl: no snap |
| Rounded Rectangle | drag corner to corner | two yellow handles set the corner radius |
| Ellipse | drag its bounding box | equal width and height give a circle |
| Arc | drag a box | you get a quarter ellipse; drag the two yellow end handles to change its sweep |
| Pie | drag a box | a quarter slice; same two handles |
| Chord | drag a box | arc closed by a straight edge; same two handles |
| Bezier Curve | drag | four control points on a straight line at first; right-click > **Edit Bezier Curve** to bend it. Snapping is off unless you hold Ctrl |
| Polyline | click each point, **Esc** ends | points do not snap unless you hold Ctrl; Shift gives horizontal or vertical segments |
| Polygon | click each corner, **Esc** ends | closes itself from the last point to the first |
| Text | click, type, **Enter** (or Esc) | right-click > **Edit Text Object** to change it |
| Dimension Line | drag from point to point | arrowheads and the distance; the text follows the line and cannot be moved by itself |

**Editing points** of a polyline or polygon: right-click > **Edit Polyline Points** (or **Edit Polygon Points**). Drag a yellow handle to move a point; hold the mouse on a point and press Backspace to delete it; drag a segment to add a point; right-click away from it and choose **Close Open Object** when done.

To set how **new** shapes will look, click on empty paper so that Object Properties shows **Background (Defaults)**, or right-click empty paper and choose **Background Properties (Defaults)...**, and set colours, line and font there.

## Selecting and editing

- Click an object's outline to select it.
- Drag a box to select everything **wholly inside** it. **Ctrl**+drag selects everything the box touches. **Shift**+click adds objects one by one. The properties panel then says **Multiple Objects**.
- Drag a selected object to move it; drag its handles to resize it. A tooltip can show the X and Y distance moved.
- **Del** deletes. Some catalog objects cannot be deleted with Del; right-click them and use their own **Delete** command.
- **Cut** (Ctrl+X), **Copy** (Ctrl+C), **Paste** (Ctrl+V, or the toolbar button). Paste puts the objects in the middle of the window, in the same drawing or another one. Copying a box around a room takes its walls, door, window and labels with it.
- **Edit > Undo...** opens a window with a preview and the buttons |<, < Undo, Redo >, >|, a **Position** box (how many steps), **Maintain Current View**, OK and Cancel. Nothing changes until you press OK.
- **Edit > Edit Object** opens a group (container), Bezier curve, polyline, polygon or text for editing; it then reads **Close Open Object**.

**Right-click on an object** gives: Object Properties..., Special..., Appearance..., Font..., Rotate/Flip, Order, Zoom and Pan, Zoom Window, Delete (catalog objects add their own commands). **Right-click on empty paper** gives: Background Properties (Defaults)..., Units..., Scale, Grid, Layers, Sheets, Page Setup, Zoom and Pan, Zoom Window.

## Object Properties

**Format > Object Properties** (Alt, O, R). Type a value and press Enter.

- **Standard:** Object (its kind), Layer, Sheet, then Left, Top, Width, Height; lines show StartX, StartY, EndX, EndY, Length, Angle. Measurements are from the top left corner of the page.
- **Special:** the engineering data of catalog objects (below).
- **Appearance:** Fill Color, Fill Style, Line Color, Line Style (Auto, Solid, Dash, Dot, Dash dot, Dash dot dot, Invisible), Line Width, Shadow (None, Light, Normal, Solid), Shadow X, Shadow Y, Shadow Color. With nothing selected also: Dimline Color, Arrow Width and Arrow Length (2.76" by default), Arrow Style.
- **Font:** Size, Name, Bold, Italic, Strikethrough, Underline, Horizontal Alignment, Vertical Alignment, Text Style, Color, Rotation.

A default value is shown in blue in brackets after the name, a read-only value in blue, a hidden property in square brackets; Ctrl+right-click in the list shows or hides hidden ones. To change several objects at once, Shift+click them all first; on the Special tab they must all be the same kind of object.

## The Catalog Browser

Drag an object's icon onto the drawing to place it; under Wine use right-click > **Copy** and then **Paste** instead (see "Running it today"). Each drawing remembers which catalogs were open in it.

- Buttons at the top: **New Catalog** (asks for a file name; changes to a catalog are saved by themselves), **Open Catalog**, **Close Catalog**, **Change Catalog Icon**, **Help On This Figure**.
- Right-click an object's icon: Change Object Icon..., Use Default Object Icon, Change Object Name..., Help on this Figure, Cut, Copy, Delete. These change the catalog, not the drawing. In the supplied Rhvac catalog everything but **Help on this Figure** is greyed.
- The X at the panel's top closes it; **View > Show Catalog Browser** brings it back.
- Catalogs supplied (`.dbc` files in `Public\Documents\Elite Software Data\Drawing Board 6\Catalogs`): Rhvac MJ8 Drawing Objects, Ductsize Drawing Objects, Appliances, Architecture, Electrical, Furniture, HVAC Equipment, Heating, Landscaping, Plumbing Fixtures, Miscellaneous and Custom Example, among others.
- **Rhvac MJ8 Drawing Objects** holds Room/Walls, Window, Sliding Glass Door, Single and Double French Door, Skylight, Single, Double and Roll-Up Door, and more further down.
- **Ductsize Drawing Objects** holds Supply Main Trunk, Supply Trunk, Supply Runout, Return Main Trunk, Return Trunk, Return Runout and Trunk with End Cap.

## Rooms, walls, windows and doors

All of this section is from the program's help, except the property names, which are as the program shows them. These objects ("Smart Figures") carry data that Rhvac and Chvac calculate with.

**Room** (called **Zone** in Chvac): a coloured polygon with four or more walls round it. Drag a white handle to resize, or drag single walls. Drag inside the room to move it. Do not let rooms overlap. Right-click: **Room Name Options** (add area, system and zone number to the names), **Zone Colors**, **Delete Room** (also removes it from the Rhvac project). Its Special tab has Room Name, Room Name Options, Zone Colors, System Number, Zone Number, Room Height (8'-0"), Number of People, Equipment Sensible, Equipment Latent, Number of Registers and more, in groups All, General, Roof, Floor, Internal Loads, Display.

**Room Name** is a separate object, so you can put it where you like.

**Wall:** drag an end and it stretches, and the room follows.

| Action on a wall | Effect |
|---|---|
| Double-click | include it in the calculations or not (an excluded wall turns transparent and dotted) |
| Shift+double-click | hide it (drawn white) or show it |
| Ctrl+double-click | split it in two at that point |
| right-click | Divide Wall, Remove Wall (only when the room has more than four), Include Wall, Hide Wall |

For an L-shaped room or a bay window, split a wall with Ctrl+double-click, drag the new end points, and repeat.

**Window, Glass Door:** drop on a wall. It stays in that wall; drag the ends to size it and the middle yellow handle to slide it. Right-click: Window or Glass Door appearance, Delete.

**Skylight:** size it freely inside the room's bounding rectangle; it moves with the room.

**Doors:** drop on a wall. Ends size it, the middle handle slides it. Double-click reverses the swing; Ctrl+double-click moves the hinge of a single door. Right-click: Swap Hinge Side, Reverse Swing, Single, Double or Roll-Up, Delete. A door in an excluded wall is left out of the calculations.

**North Arrow:** right-click to point it Up, Upper Right, Right, Lower Right, Down, Lower Left, Left or Upper Left. The yellow handle moves only the word "North". Without an arrow, north is the top of the page.

**Floor** and **Roof:** drop on a room's background, only needed when a room has more than one floor or roof type or a different area. Right-click > **Edit Floor/Roof Polygon**: drag to add or move points, Ctrl to snap, Backspace to delete a point. Enter a sloped roof's pitch as **Slope**.

**Several floors** of a building: one **sheet** per floor (**Format > Sheets**, Add, name it), choose the sheet in the toolbar list, and set the other sheets to "Visible and grayed" to line the rooms up.

**Too little space:** turn off the catalog or toolbars, maximize the windows, or choose a smaller scale. **Moving a whole plan:** zoom out, drag a box round everything, then drag one room's background; save first.

## Ductwork (Ductsize)

From the help, except the property tabs.

- A **Main Trunk** starts at the fan symbol and ends in a junction circle. **Trunks** have a plug at the upstream end and a junction at the other. **Runouts** have a plug and a diffuser (the square with an X). Drag the plug's yellow handle onto a junction circle until **Connected** appears. A trunk is valid only when plugged in upstream and with at least one duct downstream; a runout only when plugged into a trunk. **Trunk with End Cap** draws a capped run.
- Double-click a trunk: flexible duct on or off. Ctrl+double-click adds a bend, Shift+double-click removes one.
- Right-click a duct: Add Bend, Remove Bend, Duct Name Options, Delete, and **General Duct Settings** with **Duct Appearance Options** (yes/no looks for chosen ducts), **Ductsize Drawing Colors**, **Find Duct** (zooms to a duct by name) and **Delete Multiple Ducts**. Layer colours override the drawing colours; a duct's own Appearance settings override both.
- **Length** is measured from the plan. For a riser, size the duct to zero length and type its real Length; a typed value holds until you move or resize the duct. A duct can plug into one on another sheet if that sheet is "Visible and grayed".
- A duct's Special tab has groups All, General, Fittings, Constraints, Display, Results: Show as Double Line, Show as Flex Duct, Display Width, Duct Name, Takeoff Angle, Active, Length, Additional Length, Percent Diversity and more.

In a new, empty Ductsize project **Project > Drawing Board** is greyed until the project is set to enter duct data with the Drawing Board.

**From loads to duct sizes**: in Rhvac, make a project, choose **Project > Room Data Entry Mode > Enter room data with Drawing Board**, open **Project > Drawing Board**, pick a template, draw rooms; **Project > Load Preview** shows the loads. In Ductsize, make a project, **File > Import > From Rhvac/Chvac**, **Project > Duct Data Entry Mode > Enter duct data with Drawing Board**, then **Project > Drawing Board** and on the **Rhvac Drawings** tab pick the Rhvac drawing; leave **Copy to new file** unticked to share it. Draw the trunks and runouts, then **File > Select Reports** (Trunk output, Runout output). Ductsize comes with sample projects (`Sample DB.dsw`, `Sample Metric.dsw`) that show a finished plan.

## Menu reference

### File
New (Ctrl+N; tabs Templates, RHVAC Drawings, Ductsize Drawings, CHVAC Drawings, with Browse... and a preview), Open (Ctrl+O), Close (greyed under Wine even with a drawing open: use **Window > Close** or the X of the drawing window, which ask to save a changed drawing), Save (Ctrl+S), Save As..., **Save Copy As Template...** (makes a `.dtp` for the Templates tab), Print Setup..., Import..., Export..., recent files, Exit.

Inside Ductsize the same menu works on projects: New Project, New Project From AutoCAD, Open Project, Save Project, Save Copy of Drawing As Template..., Select Reports, Print Preview Drawing, Import, Export, Check Drawing File Link and others.

### Edit
Undo..., Cut, Copy, Paste, Delete, Edit Object (above).

### Draw
The twelve tools above.

### Format
- **Object Properties** (above).
- **Units, Scale, Grid, Layers, Sheets** are tabs of one window, **Drawing Properties**; close it with OK or Cancel.
  - Units: Twips, Points, Inches, Feet, Feet And Inches, Yards, Miles, Millimeters, Centimeters, Meters, Kilometers, and the number of decimal places.
  - Scale: a list of standard scales (metric ratios from 1:10 to 1:1000, 1"=1", and architect's scales down to 0'-0 3/16"=1'-0" and beyond) and a **Multiplier** (48 for 1/4" = 1').
  - Grid: Snap to grid (Yes/No), Grid style, width and height (6 by 6 inches in the quarter-scale template). Snapping works whether or not the dots are visible.
  - Layers: Name, Visible, Select (untick to freeze a layer), Line Style, Line Color, Fill Style, Fill Color; anything other than **Auto** overrides the objects' own settings. Add and Remove. Click a name twice to rename. Ready-made layers include Floor Plan, Room Background, Room Names, Supply Ductwork, Appliances and Electrical. The toolbar layer list moves the selection to another layer.
  - Sheets: Name, Active, and how an inactive sheet looks: hidden, grayed or normal. Only objects on the current sheet can be selected.
- **Page Setup:** page size (Letter and others), width, height, portrait or landscape, four margins (normally 0). A page bigger than the printer's paper prints on several sheets with crop marks.
- **Bring to Front, Send to Back:** put the selected object over or under all the others. A rectangle brought to the front hides what lies inside it, because its fill is white. **Bring Forward, Send Backward** move it one step.
- **Group** joins selected plain shapes into one **Container** that can be moved and resized as one; **Ungroup** splits it. Catalog objects cannot be grouped.
- **Free Rotate Mode:** the selected shape gets yellow handles and a green centre point. Drag a yellow handle to turn it to any angle; **Esc** ends. Drag the centre point first to turn about another spot, and a double-click also ends.
- **Rotate Right / Rotate Left:** 90 degrees. Text and dimension figures in a rotated group may then fail to show (seen under Wine).
- **Flip Horizontal / Flip Vertical:** mirror the selected shape where it stands; plain shapes only.
- **Font** (submenu): Bold (Ctrl+B), Italic (Ctrl+I), Underline (Ctrl+U); Left, Center, Right; Standard, Stretchable, Enclosed Multiline, Boxed; Text Color. It is greyed while a rectangle is selected.
- **Fill Color**, **Line Color:** Auto, 20 swatches, Other..., Copy, Paste. Fill does nothing on lines and polylines.
- With nothing selected, Font and the colours set the default for new objects.

### View
- **Select Objects** (Esc).
- **Zoom and Pan:** drag down with the left button to zoom out, up to zoom in; drag with the right button to pan.
- **Zoom Window** (drag a rectangle), **Zoom In**, **Zoom Out**.
- **Zoom To Page Width**, **Zoom To Whole Page**, **Zoom To Fit All** (everything drawn).
- **Show Rulers:** on and off.
- **Show Catalog Browser:** brings back a closed browser. It does not close an open one.
- The mouse wheel zooms, and dragging with the wheel pressed pans (version history).

### Drawing Board Tools
Drawing Board Options..., Special Property Category Manager... (categories of special properties: Component Object, Smart Figure; Add, Edit, Delete, Copy, Paste, Move Up, Move Down), Print Preview Drawing, Save Copy of Drawing As Template..., Customize Toolbars, Reset All Drawing Board Toolbars.

### Tools
Options... (the same window as Drawing Board Options), Toolbars (Customize, Reset All), TaskBar (visible; top, bottom, left, right), StatusBar.

### Window
**Cascade**, **Tile Horizontally**, **Tile Vertically**, **Arrange Icons** (lines up minimized windows), **Minimize**, **Restore** (the drawing fills the program again), **Close** (asks "Do you want to save the changes to 'NAME'?"), then the list of open drawings. Each drawing window has its own toolbars and panels, so tiled windows leave little room for the drawing.

### Help
- **Getting Started** (the tutorial), **Overview**, **Frequently Asked Questions:** topics of the help file `Drawbrd2.chm` in the program's folder. If it is missing they show nothing; the same Drawing Board topics are inside Ductsize's `Ductw.chm`.
- **Tip of the Day...:** a box with Next Tip, Previous Tip and **Show Tips at Startup**. It can say `TIPOFDAY.TXT` was not found even when the file is in the program's folder.
- **Read Me:** opens `Readme.doc`, so you need something that reads Word files.
- **Elite Software On The Web:** Free Online Instructional Videos, Free Software Demos, News Room, Program Updates, Training Services, Elite Software Home Page. These point at Elite's services of the time.
- **Send Mail To Technical Support Desk:** starts your mail program; without one you get "Shell Error".
- **About Drawing Board...:** version number, "Demonstration Version", and a **License...** button.

## Settings (Drawing Board Options)

| Setting | Default | What it does |
|---|---|---|
| Recent files | 4 | files listed in the File menu (stand-alone only) |
| Display precision | | decimals shown, for units other than Feet And Inches |
| Maximum Undo Operations | 200 | undo history uses temporary disk space |
| Buffered repainting (slower) | on | smoother redraw |
| Full object moving for native objects (slower) | on | off shows only an outline while dragging |
| Compress drawing file when saving | on | off writes a much larger file (about ten times for a small drawing) |
| Default to Save as Internal on New Drawing Options | on | |
| Move to next property on pressing Enter | on | |
| Load all available catalogs upon opening drawing | on | off loads only the catalogs saved with the drawing |
| Show X,Y distance tooltip while moving objects | on | |
| Enable the Undo feature (slower) | on | |

## Files

| Extension | What it is |
|---|---|
| `.dbp` | a drawing. A compressed LHA (lh5) archive holding one file, `DBArch.~db`; with compression off, the bare MetaDraw data |
| `.dtp` | a template, the same kind of file, listed on the New dialog's Templates tab |
| `.dbc` | a catalog |
| `DrawBrd.wef` | a file the program needs to start, installed in `Public\Documents\Elite Software Data\Drawing Board 6`. Without it: "Wef file is not valid. Program aborting." |
| `.dsw`, `.rhv` | Ductsize and Rhvac projects, which can have a drawing linked to them |

A drawing names the catalog files it uses, with their full paths. Keep the catalogs where they are if you move drawings between computers.

**Import...** reads DXF (AutoCAD 10 and 14), WMF, EMF, BMP, MetaDraw `.mdp` (also JPG). A DXF file opens the **DXF File Conversion Guide**: choose **DXF drawing units** (Inches by default), then **Next**, set the **Conversion scale factor** (try 1, 10, 100...), **Preserve layering scheme** (layers become DXF1, DXF2...), and use **Preview...** before **Finish**. The import arrives as one group; ungroup it to edit. Check the size: it can come in much larger than the page.

**Export...** writes DXF (AutoCAD 10 or 14), WMF, EMF, BMP or MetaDraw. Choose the type in **Files of type**: typing another extension does not change the format, and the box remembers the last type used. BMP files are very large (tens of megabytes).

## Printing

**Drawing Board Tools > Print Preview Drawing** shows the page, with buttons to print all or one page, open and save a report file (`.rep`), and save as **PDF** (it warns that some objects may be distorted). Zoom with left and right click or + and -, scroll by dragging. Leave with **Close Preview**: Alt+F4 there closes the whole program. **File > Print Setup** chooses the printer.

## Traps

1. **DXF export can come out empty.** It wrote layers and line types but no drawing objects at all, for shapes and for room plans alike (seen under Wine). Look into the file before you rely on it, and use WMF or EMF to take a drawing elsewhere.
2. **No printer, no new drawing:** see *Installing*.
3. **Feet and inches can show a foot too much:** a length just under a whole foot, such as 4'-11.83", is shown as 5'-11.83". Unsnapped points show this.
4. **Text looks missing** on a whole-page view: it is real size. Zoom in.
5. After typing in Object Properties, the keyboard stays in that box. Click the drawing before typing anything else.
6. Alt+F4 in Print Preview closes the program.
7. The Export box keeps the last file type.
8. **Negative numbers can't be typed** in Object Properties: `-10'` and `-10` were taken as 10 inches (in feet-and-inches and in feet). Dragging stops at the page edge too.
9. **A hatch is drawn in the Fill Color**, so with the usual white fill a Fill Style such as Cross shows nothing: pick a colour. "Upward diagonal" draws lines that run down to the right.
10. **A shadow needs an offset:** set Shadow X and Shadow Y, or Shadow Light or Solid shows nothing.
11. In Wine, **a Font > Name typed by hand isn't saved** (it stays Arial), and turned text (Rotation, Rotate Right) is saved but drawn level.

## Running it today

Under **Wine 11** on Linux:

- The setup program crashes partway, after copying a few hundred files; the program still runs, but its help file `Drawbrd2.chm` is missing (read `Ductw.chm` instead).
- Add a printer to Wine first (a PostScript printer is enough).
- **Dragging an object from the catalog places nothing.** The drag begins, but no object appears, with a quick or a slow drag, and with Wine's pointer grab switched off (`GrabPointer`=`N`). Double-clicking the icon or pressing Enter on it does not place it either.
- **Place catalog objects with right-click > Copy, then Paste.** Right-click the object's icon in the Catalog Browser, wait for the menu to finish sliding open, take **Copy** (near the bottom), then press the toolbar's **Paste** button. The object arrives in the middle of the drawing window. This was done with **Furniture** (Twin Bed, 4' Round Table & Chairs) and **Heating** (Boiler); an earlier session also reported it working in **Appliances**. The other plain catalogs were not each tried. In the **Rhvac** and **Ductsize** catalogs **Copy** is greyed, so rooms, windows, doors and ducts with engineering data cannot be placed this way.
- A pasted object can arrive out of shape (the Twin Bed about 1'-8" wide, the round table about twice as wide as deep). Set it right on the **Standard** tab: click **Width**, type the size, press Enter, then click **Height** before typing the next one.
- What does work: all the Draw tools, saving and reopening, import and export, layers, sheets, grouping, rotating, colours and line styles, print preview, and Ductsize 6 with its sample projects and the plans in them.
- **To get Rhvac or Ductsize objects into a drawing,** take them from an existing one: in Ductsize open `Sample DB.dsw`, **Project > Drawing Board**, then **File > Save Copy of Drawing As Template...**. Open that `.dtp` in Drawing Board, drag a box round what you want, **Copy**, and **Paste** into your own drawing. Before counting on a pasted room's data, look at it in Object Properties: its coloured background may report itself as a plain Polygon.
- **Help > Getting Started**, **Overview** and **Frequently Asked Questions** show nothing without the help file, and **Read Me** gives a "Shell Error" unless something can open `.doc` files.
- Ductsize starts its **Update Manager**, which reports "Invalid handle" with no network; close both windows.

It does **not** run on **Windows 98**:

- The 2011 setup stops with "A fatal exception 06 has occurred" on an emulated Pentium II. On an emulated Pentium III the machine freezes after you press **Setup**.
- Copying the program folder over from another installation and registering its `MDraw32p.ocx` and two DLLs does not help: the program ends as it starts, with no window and no message.
- The older 2005 release (Drawing Board 6.01.136) installs, but crashes as it starts with "DRAWBRD caused an invalid page fault in module DRAWBRD.EXE".
