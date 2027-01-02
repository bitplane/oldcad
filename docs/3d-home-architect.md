# Using 3D Home Architect 1.1 and the 1994 demo (Windows 3.1, 1993)

[![A summer kitchen](pictures/3d-home-architect.png)](https://youtu.be/gq0DYe_DwiY)

Brøderbund published 3D Home Architect and Advanced Relational Technology wrote the program. The retail editor identifies itself as **Version 1.1, October 5, 1993**. The two-floppy distribution is dated March 1994. The separately distributed April 1994 **3D Home Architect Demo** is a self-running product presentation. The 1.1 editor can draw, save and reopen floor plans. The presentation shows those operations on screen and has no plan editor, Open dialog or save command.

There's a [film of drawing a summer kitchen](https://youtu.be/gq0DYe_DwiY) in it.

## Read this first

- **Undo is switched off** in a new plan. Before you start, open **Options > Plan Setup**, tick
  **Undo enable**, and press OK. It undoes **one step only**.
- **Fixtures and furniture can't be resized** until you also tick **Fixture/Furniture resize
  enable** in the same box.
- Both ticks belong to the plan you are working on, so check them for each new plan.
- **A click makes a doorway, not a door.** To get a door that swings, press on the wall and
  **drag** towards the side it should open to.
- **Don't press F4 in the Materials window.** It doesn't just close the list: the whole program
  ends (after asking to save, if the plan has changes). Use **File > Close** instead.
- **Save before you export a materials list**, or prices typed since the last save go out as zero.
- A second floor or foundation is made with **Window > Show Floors**, not with File > New.
- **Save All** saves every floor in memory. **Save** saves only the floor you are looking at.

## Starting the presentation

1. Extract the files from the demo ZIP together on a Windows-accessible drive. In Windows Program Manager, choose **File → Run**, enter the path to the extracted **SETUP.EXE**, and accept the default install directory **C:\3DHADEMO** or give it another directory on a fixed drive. Leave at least 4 MB free.
2. Open the **3D Home Architect** group and run **3D Home Architect demo**. You can also run **3DHADEMO.EXE** from the installation directory. **Read Me** opens **README.WRI** in Windows Write.
3. Click **Click for demo** at its title screen. The Read Me gives about one minute for the demo to start or replay on its own. The presentation advances through planning and remodeling examples, drawing and naming a room, fitting doors and windows, placement warnings, the object library, and the rendered kitchen. It cycles back to the introductory material.
4. Press **Esc** to exit. If you switched tasks, use **Alt+Tab** or the Windows Task List to return to **3DHADEMO** so it receives the keystroke. The separate **Projector** task is the presentation's Macromedia Director component.

The demo's Read Me specifies Windows 3.1, a 386 or faster processor, 4 MB of RAM, and VGA or better. It recommends SVGA and Arial TrueType. The fallback font is the first font Windows offers, so missing Arial can shift the text. Disable the screen saver and avoid task switching during playback. Windows for Workgroups 3.11 under DOSBox-X played the presentation at 640×480. The artwork was heavily dithered in this VGA mode.

## Installing the retail editor

1. Start Windows 3.1 or Windows for Workgroups 3.11. Run **SETUP.EXE** from retail Disk 1. Supply Disk 2 when requested. In DOSBox-X, you can put all four files from Disk 1 and **NEW.002** from Disk 2 in one DOS directory before running Setup. Keep Disk 1's **DISK.ID** with the combined files. Setup then runs without a disk swap.
2. Accept **C:\3DHOME** or choose another fixed-drive directory with at least 7 MB free. Setup creates a **3D Home Architect** Program Manager group with the editor and **Read Me**. Use a separate installation from the presentation if you want to retain both Program Manager groups, since both installers use the same group name.
3. Launch **3D Home Architect** or run **3DHOME.EXE** from its installation directory. On first launch the About dialog asks for a name. Enter one and click **OK**. An empty name leaves the dialog open. It is kept under **[Username]** in **3DHOME.INI**.

DOSBox-X with Windows for Workgroups 3.11, 32 MB of RAM, an emulated 486 and VGA ran the editor and its WinHelp. Use **Ctrl+F10** in DOSBox-X to capture or release the mouse with the standard Windows PS/2 mouse driver. Capture it before dragging objects.

## Open a plan and find the tools

Choose **File → Open**, select a floor from the file-type list, and open the appropriate **.PLn** file. For a project with several floors, start with **.PL1** and keep the other floors in the same directory under the same stem. Use **Window → Show Floors** to change the floor you are editing. **SAMPLE.PL1** is a two-storey house with a foundation, and **TUTORIAL.PL1** is the companion drawing to the original manual's extended tutorial. The installer also includes examples under **SAMPLES\HOMES** and **SAMPLES\REMODELS**. Open a copy if you want to make changes.

The menu bar changes what is available according to which document window is active. For instance, the **Build** menu is disabled in an overview or materials list. Click the plan window, choose it by name at the bottom of **Window**, or press **Ctrl+Tab** to cycle through the program's windows. A menu command often chooses a tool and waits for a click or drag in the plan.

In a plan, the left side of the toolbar selects a family of tools, including Pointer, Wall, Door, Window, Cabinet, Fixture, Furniture, Stairs, Electrical, Text, Dimension, Zoom and 3D View. The right side changes with the selected family. The box between them shows the current tool or a temporary measurement. The top of the application displays a short hint about the highlighted menu command or button.

**Pointer**, the leftmost arrow, returns you to selection mode. Click an object for its handles and double-click it for its specification. Typically you move with the centre handle, resize with the end handles and rotate with a triangular handle. Available handles depend on the object and active view.

## Draw a rectangular room

1. Choose **File → New**. In the upper-left tool group, choose **Wall**, then **Std Wall** on the right. The **Build → Wall → Std Wall** menu command selects the same drawing tool directly. Start with the default **4″** thickness.
2. Press the left mouse button in the drawing area and drag to make the first wall. Watch the length box, then release. Walls snap to directions in 15-degree steps. Start the next wall on the endpoint of the first and continue around the room. End the fourth wall at the starting corner. The program joins the ends and trims the intersections.
3. Pick **Pointer** and double-click a wall. **Wall Specification** lets you change its thickness and set options such as Invisible, No Room Def., No Locate, Beam or Railing. Click once to expose handles for moving or stretching. When an adjacent wall is attached, its end follows the join. If an endpoint misses, zoom in and drag it onto the joint before relying on room area or exterior dimensions.
4. To designate a room, double-click inside its boundary with **Pointer**. In **Room Specification**, choose a room name from the list and accept it. The room label and area are generated from the enclosed space. To see them, open **Options → Show Items…** and tick **Room Labels**, then **Size** for the inside width and depth, such as 20' x 9'10, or **Area** for square feet. Only one of the two can be ticked. A room without a name shows no size. Flooring affects the materials list. You can also set ceiling height, whether to show the ceiling in 3D, and sizes for crown moulding, chair rail and base moulding. The room dialog's **Default** button opens **Plan Defaults**.
5. Choose **Build → Door → Std Door(way)**. Hold the left mouse button on a wall and move along it until the temporary dimensions show the desired position. Release to place the doorway. A standard doorway initially has no visible door leaf. With **Pointer**, click the doorway and drag an endpoint away from the wall to set a swing. Drag the triangular handle on the leaf to change the swing angle.
6. Choose **Build → Window → Std Window** and place a window on an exterior wall. The default labels are **3068** for the doorway and **3030** for the window, meaning 3′0″ wide by 6′8″ or 3′0″ high. Double-click an opening with **Pointer** to change its design, dimensions or placement settings.
7. Choose **File → Save As**, enter a short DOS filename such as **ROOM.PL1**, and choose **OK**. For later edits use **File → Save** or **F3**. For a project with more than one floor use **Save All** before quitting.
8. Select **3D → Plan Overview** for a rendered view. Close the overview and use **File → Open** on the saved plan to continue editing.

## Build menu

| Command | Operation |
| --- | --- |
| **Wall → Std Wall, Railings, Room Definition, Beams** | Drag to draw. Use Railings for a balcony, deck or stair opening. A Room Definition wall closes an area for room recognition and is omitted from 3D views and materials lists. Beams can mark the plan while remaining hidden in 3D. Double-click an existing wall and use its specification to change flags. For railing styles use **Define** in that dialog. |
| **Wall → Hatch Walls, Break Wall** | Click an existing wall to hatch it or indicate a break. Hatching is a mark on a wall. Use the Door or Window command to cut and fit an opening. |
| **Wall → 2, 4, 6, 8, 12 Inch Walls** | Choose the width for future walls. The toolbar's numeric button cycles through the first three. Use the menu for 8″ and 12″. Walls of different widths can join. |
| **Door → Std Door(way), Sliding Doors, Pocket Doors, Bifold Doors, Garage Doors** | Place the selected opening in a wall. For bifolds, drag toward the intended opening direction while placing. Use an exterior wall for a garage door. Select and drag the middle handle to slide an opening along its wall. The ends resize it. |
| **Window → Std Window, Bay Window, Box Window, Bow 5/7/9/11 Sect** | Place on an exterior wall. A bay or box projects from the wall, and a bow uses several panes along a curve. Double-click the unit for Window Specification. Double-click an individual component to configure it where the component's specification is available. The **Window Defaults** dialog sets initial dimensions, separation, type and materials. |
| **Cabinet → Base Cab, Full Height, Wall Cab, Shelf/Rod** | Select a type and click where the item should go. A base unit sits on the floor, a wall cabinet hangs above, and a full-height unit takes tall fittings. Shelf/Rod also works in a closet. Cabinets orient and join against existing walls and other cabinets. Double-click one to set its size, finish, door/drawer arrangement and special shapes. |
| **Fireplace** | Place a masonry fireplace against a wall or in an open area. Use its specification to set hearth, firebox and offset. The metal fireplace is a library fixture. |
| **Fixtures…, Furniture…** | Browse the relevant library by category. **Active Library** selects a library, **View** previews the selected item in 3D, and **Back** returns to browsing. Choose the item, click **OK**, and then click in the plan. A built-in sink or appliance can require a compatible cabinet already placed. |
| **Stairs** | Drag in the direction of ascent. Hold **Shift** and drag for a downward stair. To join two existing stairs at compatible positions, click between them in Stairs mode for a landing. Attached landings can move or be deleted with the stair. For circular stairs choose **Fixtures → Utility → Circular Stairs**. Double-click a staircase for riser height, treads, sections, railing style and the **Make Reach** button when a stair falls short of the next floor. |
| **Foundation Piers → Round Pier, Square Pad** | Place a round pier or square footing pad on a foundation plan. The **Foundation Setup** dialog controls whether the foundation uses footings or piers and their sizes and spacing. |
| **Electrical → 110V Outlets, 220V Outlets, Lights, Switches, Symbol Library, Connect** | Place standard symbols or choose a special symbol from the library. Click on the wall, floor or ceiling according to what the tool accepts. Switches require a wall. **Connect** links existing symbols. Electrical objects and connection lines are shown in the plan. |
| **Place Outlets** | Place a set of 110V outlets for an enclosed room. Use the room boundary to control where this applies. |
| **Text** | Click its position, then type in **Edit Text**. It supports a character height of 2–120 scaled inches, and a text block can have a leader. Double-click to edit. Drag its centre to move and its ends to change the width and wrapping. |
| **Dimension Lines → Dimension, Exterior Dimen** | For a manual dimension, drag a line across two parallel walls, then move the dimension into position with Pointer. **Exterior Dimen** creates or refreshes the exterior dimensions. A closed outside wall perimeter is needed for reliable results. |

With cabinets, double-click the unit and select the part of the cabinet preview you want to change. **Item Type** assigns a door, drawer or another component to that part. For an end cabinet, attach its back and one side to a wall or another cabinet and choose the end shape under **Special**. The depth must be at least the width. In a materials list, codes such as **BDR24** describe a 24″ right-hinged base unit. The Read Me gives the full code scheme, including type, width, height, depth, number of drawers and optional built-in equipment.

## Edit and view settings

| Menu and command | Operation |
| --- | --- |
| **Edit → Undo** | Reverses the last edit with Undo enabled. Turn it on in **Options → Plan Setup** before editing. The default is off. |
| **Edit → Cut, Copy, Paste, Delete** | Clipboard operations apply to the supported selected objects. Paste chooses a placement tool for the next click. Delete removes the object without placing it on the clipboard. Use Delete for a wall, which cannot be cut or copied. |
| **Edit → Delete Items…** | Remove selected categories such as text, dimensions, cabinet, electrical, furniture or fixture objects from the current room or floor. |
| **Edit → Select Items, Open Item…** | Switch to Pointer, or open the specification for the currently selected item. Double-clicking the item is another way to open its specification. |
| **Edit → Move Area** | Drag out a box, then drag the box to its new position. An object is included when more than half lies inside the box. The tool can split intersected walls. |
| **Options → Show Items…** | Choose which types of object are visible. The active plan, overview, elevation or camera view has its own visibility choices. Check this if a label, symbol or dimension seems to be missing. |
| **Options → Set Plan Colors…** | Change the plan-view color of each object category. Use **3D → Select Color** for rendered surfaces. |
| **Options → PlanCheck** | Lists the program's checks and observations for the plan. **Next** works through the messages and **Hold** lets you resume the same sequence later. Room types supply context for its checks. |
| **Options → Materials List** | **Build from Plan** uses the active floor. **Build from Area** waits for a rectangle. For **Build from Room**, first select an enclosed room with Pointer. **Calculate Totals** refreshes subtotals and the grand total after price edits. |
| **Options → Plan Setup…** | Per-plan switches for Undo, fixture/furniture resizing and sizing openings without casing. Also controls the minimum free-wall length and the distance scrolled by arrow keys. Enable resizing here if the library object's handles refuse to change its size. |
| **Options → Dimensions Setup** | Control whether numbers go above or on the line, whole-inch versus eighth-inch display, and whether exterior dimensions locate openings. Set interior measurements from a wall centreline or face, dimension-number height and the wall/opening snap increment. |
| **Options → Reverse Plan** | Mirrors the plan left to right. Repeat it to reverse the mirror. |
| **Window → Zoom, Undo Zoom, Move Out (x2), Fill Window** | Drag a region to magnify, reverse a drag zoom, zoom out to half the current magnification, or fit the plan to the current window. Undo Zoom applies to the rectangle zoom. |
| **Window → Color Off/On, Hide/Show Toolbar** | Toggle color display or the toolbar in the current view. |
| **Window → Reference Toggle, Swap Work-Ref, Show Floors…** | Overlay a designated reference floor, exchange the reference and working floor, or manage the floors in the project. |
| **Window → Tile, Cascade, Arrange Icons** | Arrange windows side by side, stack them, or line up minimized document icons. The bottom of the menu lists the open windows by name. |
| **Help → Index, Basics, Current Mode, Using Help, About** | Open the topic index, a getting-started section, help for the current tool, Windows Help instructions, or the version dialog. The index also links to the menu reference, keyboard guide and object library guide. |

### Floors, foundation and alignment

**Window → Show Floors** has columns for foundation and floors 1–4. Click **Build** under the level you need. **Derive new plan** takes the exterior walls from the source floor and leaves out openings and internal partitions. **Make new (blank) plan** starts that level empty. **Switch current plan** changes the level represented by the current working drawing, so use it only when you intend to reassign that drawing. Check the desired **Working Plan** box and close the dialog to display it. The **In Memory** row keeps a floor loaded when it is neither the working nor reference plan.

For a foundation, **Build** under **Found.**, choose a source, confirm both dialogs, then fill in **Foundation Setup**. Choose wall thickness and height, and either a footing width or a pier diameter, depth and maximum separation. The defaults observed were 8″ walls, 24″ wall height and 18″ footings. Foundation geometry is visible in its plan view. WinHelp says the foundation is omitted from the 3D views.

For alignment, designate a different level as **Reference Plan**. Use **Reference Toggle** to overlay it, or use **Swap Work-Ref** to edit it. Save the whole project with **File → Save All**. The program uses **.PL0** for the foundation and **.PL1** through **.PL4** for the four floors. Keep their basenames and directories together.

### Render a view

- **3D → Place Camera**. In the plan, press at the viewpoint and drag in the direction to look. The camera opens a separate 3D window. Help gives a limit of four cameras per plan. Select a camera symbol in plan and drag its centre to move, or its triangle to rotate. In the rendered view the arrows move forward, backward, left and right. The turn buttons rotate. Hold **Shift** while making several moves to defer redraw until release. **Camera Setup** controls move and turn increments, eye height and near-wall clipping.
- **3D → Plan Overview** produces an axonometric view of the active floor. Choose **View Angle** while the overview is active to adjust elevation, distance and angle using the three sliders and preview.
- **3D → Elevate Wall**. Click near the wall in plan to get a view looking straight at it, with its attached objects. WinHelp excludes railings and room-definition walls from elevation.
- **3D → Select Color**. Click a surface in an active rendered window to open its palette. Adjust RGB, brightness and contrast, or copy a color from one surface and paste it to another. Some surfaces allow a secondary color. **Window → Color Off/On** toggles color viewing.
- **3D → Remove 3D** clears the plan's cameras and generated views. **Window → Tile** is handy when working in plan and watching the render. Export a view as a WMF if you need to retain the picture.

## Save, export and print

| File command | What it does |
| --- | --- |
| **New, Open…** | Start a separate plan project, or load a saved plan. Add a storey using **Window → Show Floors**. |
| **Close, Close All, Exit** | Close the active window, close the open windows, or quit to Windows. Confirm saves for plans you changed. |
| **Save, Save As…, Save All** | Save the current floor, save under a new basename, or save every floor of the active project. Use **Save All** even if just one of several changes was on another floor. |
| **Export → DXF Current…, DXF All…** | In a plan window, write the current floor or the whole project to an ASCII AutoCAD R10 DXF. DXF All groups the floors by layer names such as **FL0-WALLS**, **FL1-WALLS** and **FL1-OPEN**. Use the native files to retain editable walls, room data and openings. The retail Read Me reports successful import into AutoCAD, EasyCAD and Generic CADD 6. |
| **Export → Metafile (WMF)…** | In a plan or rendered view, drag a box around the region, choose a filename, then set the picture width in inches in **Metafile Size**. Its proportions determine the height. This produces a Windows vector picture for placing in another application. |
| **Export → Materials (TXT)…** | Activate a materials list and export it. The result is a tab-delimited table suitable for a spreadsheet. |
| **Print…, Print Setup…** | Select a printer and its settings, then choose the current screen or the entire plan/view, copies, wall line weight and scale. A full-page fit and an inches-to-feet drawing scale are available. The printer driver controls color and supported options. |
| **Recent files** | Choose a numbered filename below **Exit** to open it again. |

The materials list is generated from the plan. Enter a number such as **12.50** in the price cell and press **Enter**, then choose **Options → Materials List → Calculate Totals**. Save the plan to retain the materials data. **.MT1** is the companion for a first-floor materials list. If you move the plan, move its corresponding **.MTn** files too. The warning about a missing materials file means the saved prices are unavailable, and you can still open the plan.

When a plan is replaced, the editor can preserve the previous content as **.PBn**. The retail Read Me warns that a failed write can leave the backup as the remaining file. To recover, copy the backup to a safe directory and give the copy the matching **.PLn** extension. Keep any sibling floors with it. **PROFILE.PL1** is the program's template for plans. If its defaults were changed accidentally, quit, set aside the current profile and restore it from the supplied **PROFILE.BAK**.

Printing a large sheet across pages uses the values in the Windows printer driver. The Read Me recommends **Print TrueType as graphics** if text is cut at page boundaries, and describes the **Overlap** number in the **[Printing]** section of **3DHOME.INI** (default 2) for aligning tiled pages. It also reports color mapping on thin DeskJet lines and suggests monochrome printing for troublesome multi-page output on Okidata 393+ and Star NX-1000. When a text block overlaps itself in the plan, move it slightly with Pointer to make the program lay it out again.

For compatibility, the retail 1.1 editor reopened its own saved plans and the supplied tutorial. Use **File → Open** for native plan floors. The DXF, WMF and TXT commands are export paths. Later versions need separate testing even when the extension matches. Chief Architect's support article puts its legacy 3D Home Architect import cutoff at Deluxe 3.0 and 4.0 for the older Home Designer converters, so that procedure does not cover 1.1. [Chief Architect, Opening Legacy Files](https://www.chiefarchitect.com/support/article/KB-00279/opening-legacy-files.html)

## Keyboard reference

| Key | Action |
| --- | --- |
| **F1** | Help. Hover a tool or command before pressing it for that item's help. |
| **F3**, **F4** | Save, close the active document. |
| **F5**, **F6**, **F9** | Toggle toolbar, fill the window, run PlanCheck. |
| **Shift+F5**, **Shift+F6** | Cascade, tile. |
| **Ctrl+Tab** | Cycle through open document windows. |
| **Ctrl+X**, **Ctrl+V**, **Ctrl+Z**, **Del** | Cut, paste, undo if enabled, and delete. |
| **Alt+F4** | Exit. Use **File → Exit** if an emulator or host window manager intercepts it. |
| **Tab**, **Shift+Tab**, **Alt+Down**, **Esc** | Move forward or back through a dialog, open a drop-down list, or cancel a dialog. |

## Documentation used

Both releases supplied a **README.WRI**. Retail **3DHOME.HLP** supplied the menu, keyboard, toolbar, object library and dialog details. The retail Read Me references a printed 1.1 manual and sample-plan booklet. [Retail floppy catalogue](https://winworldpc.com/product/3d-home-architect/10)
