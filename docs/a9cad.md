# Using A9CAD 2.2.1 (Windows, 2005), a free 2D DWG and DXF drawing program

[![A guide plate for a bell rope](pictures/a9cad.png)](https://youtu.be/w0FYAwuII8s)

A9CAD is a small two-dimensional drafting program from A9Tech Inc. (copyright 2004), given away as freeware. It looks and works much like a very reduced AutoCAD: you draw with menu items or toolbar icons, answer prompts in a command window, and save AutoCAD 2000 DWG or DXF files. The installer is `A9CADV2Setup.exe`.

There's a [film of drawing a bell rope guide plate](https://youtu.be/w0FYAwuII8s) in it.

## Running it

- It was made for Windows 98, Me, 2000 and XP.
- Run `A9CADV2Setup.exe` and follow the installer. The help says to remove any A9CAD 1.x first. The program goes into `Program Files\A9Tech\A9CAD` (`A9CAD.exe`), with a Start menu group A9Tech > A9CAD.
- It runs under Wine (Wine 11 works). Set the Wine prefix to **Windows XP** before installing. A message that `cleanupa9caddll.dll` was not found can be dismissed with OK.
- Under Wine, if clicks or drags are ignored, set the string `GrabPointer` to `N` under `HKEY_CURRENT_USER\Software\Wine\X11 Driver` and restart the program. Panning and the snaps behave as described here with that setting.
- Printing needs a printer installed in Windows.
- Uninstall from Start > Programs > A9Tech > A9CAD > Uninstall A9CAD, or from Add or Remove Programs.

## Read this first: the traps

1. **The object snap icons are on/off switches and stay on.** Click one once and it applies to every clicked point, in this command and later ones. Clicking it again turns it **off**, so do not click it anew for each point. **Clear OSnaps** turns all off.
2. **The screen can lag behind.** If something you drew is missing, or part of the drawing is blank after closing a dialog, choose View > Regen.
3. **Text you type at the command line is stored in CAPITALS.** You can edit it in the properties panel afterwards.
4. **The angle you type when placing text is ignored.** Set it afterwards in the properties panel, and there it is in **radians**.
5. **Modify > Rotate takes degrees**, although the help says radians.
6. **Layers cannot be switched off.** There is only Freeze/Thaw and Lock/UnLock.
7. **A newly made layer becomes the current layer** when you close the Layer Manager with OK. Look at "Current Layer:" on the top toolbar.
8. **Saving is AutoCAD 2000 only** (DWG or DXF).
9. **An opened drawing may look empty.** Use View > Zoom > Extends.
10. **A locked layer is not protected:** its objects can still be selected and erased.
11. **With the Intersect snap on, click every point twice** (under Wine). The first click only shows a yellow mark and the prompt does not move on.
12. **Esc does not close** the General Settings, Active Document Settings or Dim Style Editor boxes. Use OK or Cancel.

## The screen

- **Menu bar:** File, Edit, View, Draw, Modify, Window, Help.
- **Top toolbar:** new, open, save, print and print preview; copy, cut, paste; undo, redo; Zoom Window, Zoom Extends, Zoom Previous, Zoom All, Zoom In, Zoom Out, Pan; Dim Style Editor, Text Style Editor, Active Document Settings, Layer Manager; and the name of the current layer. Rest the pointer on an icon to see its name.
- **Left, first column (Draw):** point, line, rectangle, arc, circle, ellipse, polyline, text, image; below them six dimensions: aligned, vertical, horizontal, angular, diameter, radial.
- **Left, second column (Modify):** select, deselect, erase, move, copy, scale, rotate, explode, trim, extend, fillet, offset, break, mirror, join; below them the object snaps (see Snaps).
- **Middle:** the drawing, black by default, with scroll bars.
- **Right:** the properties panel.
- **Bottom:** the command window with the prompts and a log of what you did; under it the pointer's coordinates and the buttons **SNAP, GRID, ORTHO, OSNAP**.

## Giving commands and points

Start a command from the menu or a toolbar icon, then watch the command window. Where it asks for a point you can either **click in the drawing** or **type `x,y` and press Enter** (for example `2.3,4.5`). Numbers such as a radius are typed and followed by Enter. **Esc** cancels a command (the log shows `(*Cancel)`). Some commands are ended with a **right click** on the drawing. Right click or Esc also cancels a selection.

Commands cannot be started by typing their names: use the menus or icons. A toolbar click is occasionally ignored, often the first one after starting; if no prompt appears, click again or use the menu.

## A first drawing

This makes a plate with a hole, a title on its own layer and a width dimension, saves it and opens it again. Type each value into the command window and press Enter after it.

1. Start A9CAD. An empty drawing called Drawing is open.
2. Draw > Rectangle. `First corner:` `0,0`. `Other corner:` `6,4`.
3. Draw > Circle. `Circle center point:` `3,2`. `Circle radius:` `1`.
4. View > Zoom > Extends. The plate and the hole fill the window.
5. Draw > Layer Manager. Click in the box beside **New**, type `notes`, press **New**, then **OK**. The top toolbar now reads "Current Layer: notes".
6. Draw > Text. `Start Point:` `0,4.5`. `Rotation angle:` `0`. `Text:` `plate`. It is stored as PLATE (it may be outside the view until step 8).
7. Draw > Dimension > Horizontal. `First point:` `0,0`. `Second point:` `6,0`. `Position:` `3,-1`.
8. View > Zoom > Extends.
9. File > Save As. Choose the folder, type the name `plate.dwg`, leave "Files of type" at DWG File, and save.
10. File > Exit. (With unsaved changes it asks "Do you want to save the changes?": Yes, No, Cancel.)
11. Start A9CAD again. File > Open, choose `plate.dwg`. If you see nothing, View > Zoom > Extends.

## Drawing commands (Draw menu)

| Command | Prompts, in order | Notes |
|---|---|---|
| Point | click in the drawing | No prompt. Move it later by changing its coordinates in the properties panel. |
| Line | `First point:`, `Second point:`, `Line next point:` ... | Keeps asking for the next point until Esc. Each piece is a separate line. |
| Rectangle | `First corner:`, `Other corner:` | Becomes a closed polyline. |
| Arc | `Arc center point:`, `Arc radius:`, `Arc start angle:`, `Arc end angle:` | Angles in degrees, counter-clockwise, 0 to the right. |
| Circle | `Circle center point:`, `Circle radius:` | |
| Ellipse | `center of ellipse:`, `Axis1 endpoint:`, `Distance to other axis:` | A tilted first axis gives a tilted ellipse. |
| PolyLine | `PolyLine start point:`, then `PolyLine second point(Ctrl+A) arc/line toggle:` repeatedly | **Right click** to finish. There is no "close" option: repeat the first point to close the shape. The prompt offers Ctrl+A to switch to arc segments, but under Wine it gave no arcs. |
| Text | `Start Point:`, `Rotation angle:`, `Text:` | See Text below. |
| Image | file box first, then `Select Point :`, `Scale factor:` | A picture file (the help says BMP). The drawing keeps only the **full path** of the picture, not the picture itself: move the two together, and remember that the path is visible in the file. |
| Dimension | see Dimensions | |
| Layer Manager... | | See Layers. |
| Dim Style Editor... | | See Dimensions. |
| Text Style Editor... | | See Text. |
| Active Document Settings... | | See Settings. |

The help also describes a **Draw > Block** command for inserting another file as a block. The Draw menu of 2.2.1 has no such item.

## Dimensions

Six kinds, on the Draw > Dimension submenu (Align, Vertical, Horizontal, Angular, Diameter, Radial) and as icons in the Draw toolbar, in the same order:

| Kind | Prompts |
|---|---|
| Aligned, vertical, horizontal | `First point:`, `Second point:`, `Position:` (where the dimension line goes) |
| Angular | `Angle vertex:`, `First angle endpoint:`, `Second angle endpoint:`, `Position:` |
| Diameter, radial | `Select circle or arc:` (click on the circle, or type a point that lies on it). Nothing else is asked. |

The **Dim Style Editor** holds the look of dimensions. Starting style: STANDARD. Fields: current style with a **Current** button; a list of styles with **New...**, **Rename...**, **Delete**; Arrow Size (0.2); Linear Mode (Decimal) and Precision (4); Angular Mode (Decimal degrees) and Precision (0); Enable Tolerance; Text Style (STANDARD); Text Color (with **Change...**); Text Height (0.2); Vertical Justification ("In the line"); **Apply**, **OK**, **Cancel**. Close it with OK or Cancel.

Changing the style (for example Text Height or Arrow Size to 0.5) and pressing OK changes the dimensions already in the drawing at once. The defaults are small for large drawings. The first dimension also adds a layer called **Defpoints**.

## Text

Text is one line, 1 unit high unless you change the setting, placed by its lower left corner.

To change a text, click it and use the properties panel: Text String, Text Height, Rotation Angle, X, Y, Horizontal Justify, Vertical Justify, Text Style, Color, Layer Name and so on.

**Turning text:** click the Rotation Angle value, select all of it, type the angle in radians and press Enter. 45° is `0.785398163397`, 90° is `1.570796326795`. (Typing `45` there means 45 radians, which looks like about 58°.)

**Pen Width** (a screen line thickness in drawing units, in the properties panel) is kept for lines, but a rectangle or polyline comes back with Pen Width 0 when the file is opened again, although the number is in the file. Use Lineweight if it has to last.

**Horizontal Justify: "Center" and "Right" are the wrong way round** in the properties panel. Choose "Center" and the text ends at its point (right-justified, and saved so); choose "Right" and it is centred on the point. "Left", "Aligned" and "Fit" do what they say. Vertical Justify offers Baseline, Bottom, Top and Center. A text whose Text String you delete is not saved at all.

The **Text Style Editor** has: Current Text Style with a **Current** button; the list of styles with **New...**, **Rename...**, **Delete**; Font: Font Name, Height (0), Bold, Italic; **Apply**, **OK**, **Cancel**. A style Height other than 0 sets the height of new text, in place of the drawing's Text Height setting.

## Selecting and changing objects

**Click an object** to select it: it is marked and its properties appear on the right. **Modify > Select** does the same by prompt: at `Select entities:` click the objects, then right click. **Modify > Deselect** (or Esc) clears the selection. Clicking on empty space starts a `Window select:`, which asks for a second corner.

Two ways of working, depending on the command:

- **Select first, then choose the command:** Erase, Move, Copy, Scale, Rotate (and Cut).
- **Choose the command first, then pick when asked:** Explode, Trim, Extend, Fillet, Offset, Break, Join.

| Modify command | What to do |
|---|---|
| Erase | Select, then Erase. Gone at once. |
| Move | Select. `Move from point:`, `Move to point:`. |
| Copy | Select. `Copy from point:`, `Copy to point:`. |
| Scale | Select. `Scale base point:`, `Scale factor:` (2 doubles the size). |
| Rotate | Select. `Rotation base point:`, `Rotation angle:` in **degrees**. |
| Mirror | Select, choose Mirror. `Specify first point of mirror line:`, `Specify second point of mirror line:`, `Delete source objects? [Yes/No] <N>:` (`n` keeps the original). |
| Explode | Choose Explode **first** (an earlier selection is ignored, whatever the help says). At `Select entities: :` click the object with the mouse (a typed point does not pick it), then right click. A polyline or rectangle becomes lines; a dimension becomes lines, a text and two arrowhead blocks. A message "Not entities has been selected!" may appear even though it worked. |
| Trim | `Select entities:` click the cutting edge, right click. `Select entity to trim:` click the part to remove, right click. |
| Extend | `Select entities:` click the boundary, right click. `Select entity to extend:` click the line, right click. The last right click may print `Error in [Extend] : Wrong paramateres!`; the extension stays. |
| Fillet | `Select 1st Line :`, `Select 2nd Line :`, then `Enter the Fillet radius :`. The radius comes **last**. The arc is added and both lines are cut or extended to meet it. |
| Offset | `Select entity to offset:`, `Offset distance:`, `Side to offset:` (click on the side you want). Makes a parallel line or a concentric circle. |
| Break | `Select entity:`, `First point:`, `Second point:`. Removes the part between the two points. |
| Join | `Select entities:` click each piece, right click. Lines that meet end to end become one polyline. |

## Editing and the clipboard (Edit menu)

- **Undo** Ctrl+Z, **Redo** Ctrl+Y (or the arrow icons). Zoom commands appear to count as steps, so after zooming you may have to undo more than once.
- **Cut** Ctrl+X: removes the selected objects at once and keeps them for pasting.
- **Copy** Ctrl+C: at `Select entities:` click the objects, then right click.
- **Paste** Ctrl+V: at `Insertion point :` click where they should go; a preview follows the pointer. What is pasted arrives as **one block**, not as separate objects (saved as a block named `VDRAWCLIP` and a number, with an insertion of it). It moves, rotates, scales and mirrors as one thing; Modify > Explode turns it back into ordinary objects. This is the only way to make a block in 2.2.1. With nothing copied you get `Error in [Clipboard Paste] : Invalid Entity!`

## Snaps, grid and ortho

**Status bar buttons** (click to turn on and off):

- **SNAP**: clicked points jump to the snap spacing (1 by 1 to begin with; set it under Draw > Active Document Settings > Geometry). A yellow square marks the point taken, and the command window shows the snapped coordinates.
- **GRID**: shows dots at the grid spacing.
- **ORTHO**: the second and later points of a line are forced horizontal or vertical from the one before. The command window still shows the spot you clicked; the line itself is square.
- **OSNAP**: the object snap button of the status bar. The kind of object snap is chosen with the icons below; you do not need to press OSNAP first.

**Object snaps**, the icons under the Modify column, in order: **endpoint, midpoint, nearest, perpendicular, center, insert, intersect**, and **Clear OSnaps**.

Each icon is a switch: it looks pressed while on, and clicking it again turns it off. It stays on from one command to the next. **OSNAP** on the status bar lights by itself while any snap is on; Clear OSnaps turns them all off and then looks pressed itself. Several can be on at once.

A snap works on any clicked point, the first of a command as well as later ones. Click within a few pixels of the place. Typed coordinates are taken as typed.

| Snap | Where to click | The point you get |
|---|---|---|
| Endpoint | near the end of a line | that end |
| Midpoint | near the middle of a line or a rectangle's side | the middle |
| Nearest | beside a line | a point exactly on the line |
| Perpendicular | on a line, as the second point | the foot of the perpendicular from the first point. As a first point it measures from the last place you clicked, which is rarely wanted |
| Center | **on the circle itself**; clicking at its centre does not snap | the centre |
| Insert | near a text's insertion point (its lower left, as normally placed) | the insertion point |
| Intersect | near a crossing, **twice** (under Wine) | the crossing |

Example: Draw > Line, click the Snap to Endpoint icon once, click close to one end, then close to another. The line joins the two ends exactly. It may not appear until View > Regen, and the command window shows where you clicked, not the snapped point, so check Start X/Y and End X/Y in the properties panel.

## Looking at the drawing (View menu)

- **Redraw**, **Regen**: draw the screen again. Regen is the one to use when something is missing.
- **Zoom > Window**: click two opposite corners.
- **Zoom > Extends** (sic): everything in the window.
- **Zoom > All**, **Zoom > ZoomIn**, **Zoom > ZoomOut**.
- **Zoom > Previous**: goes back to the view before the last zoom.
- **Pan**: choose it, then drag in the drawing with the left button held down. The scroll bars also move the view.

## Layers

Draw > Layer Manager, or the layers icon. The box lists each layer with Name, Frozen, Locked, Colour, Ltype and LWeight. Click a layer's name, then a button:

| Button | Effect |
|---|---|
| Current | New objects go on this layer. |
| New | Type a name in the box beside it first. Capitals and small letters are kept. The new layer is white, CONTINUOUS, 0.00 mm, and becomes current on OK. |
| Select All, DeSelect All | Select every row, or none. |
| Delete | Refused for layer 0, the current layer and layers that hold objects. |
| Freeze, Thaw | Frozen layers are hidden. The current layer cannot be frozen. |
| Color | Choose the layer's colour. |
| LineType | Choose the layer's linetype. |
| Lock, UnLock | Marks the layer as locked. Do not rely on it: objects on a locked layer can still be selected and erased. |
| OK, Cancel | Keep or drop the changes. |

To move an object to another layer, click it and change Layer Name in the properties panel.

## The properties panel

Click an object. The panel lists its values, sorted Alphabetic or Categorized. Click a value to change it, type, press Enter. Grey rows (Area, Length) cannot be changed.

| Object | Rows |
|---|---|
| Line | Color, Start X, Start Y, End X, End Y, Layer Name, Linetype, Lineweight, Pen Width, Length, Area |
| Circle | Center X, Center Y, Radius, Color, Fill Color, Fill Bk Color, Fill Mode, Layer Name, Linetype, Lineweight, Pen Width, Length, Area |
| Polyline, rectangle | Vertex (which one), Vertex X, Vertex Y, the colour and fill rows, Layer Name, Linetype, Lineweight, Pen Width, Length, Area |
| Text | Text String, Text Height, Text Style, Rotation Angle, Horizontal Justify, Vertical Justify, X, Y, Color, Layer Name, Linetype, Lineweight, Pen Width |

- **Color:** the "..." button opens Select Color: a colour number box, BYLAYER, BYBLOCK, the standard colours, greys and the full palette. In 2.2.1 the **BYBLOCK** button of this box may not work: it puts 256 in the number box, and OK leaves the colour as it was. The BYLAYER button (which shows 0) works.
- **Linetype:** BYLAYER, BYBLOCK, CONTINUOUS, APIDASH, APIDOT, APIDASHDOT, APIDOTDOT, CENTER, DASHDOT, DASHED, HIDDEN, HIDDEN2, BORDER, BORDER2 and more.
- **Lineweight:** ByLayer, ByBlock, Default, 0.00 mm, 0.05, 0.09, 0.13, 0.15, 0.18, 0.20, 0.25, 0.30 and more.
- **Fill Mode** (hatching a closed shape): None, Solid, Hatch BDiagonal, Hatch Cross, Hatch DiagCross, Hatch FDiagonal, Hatch Horizontal, Hatch Vertical. Fill Bk Color paints the background of the shape; only A9CAD sees it, as other programs find nothing of it in the HATCH. Hatch lines are drawn a fixed distance apart on screen, and the spacing saved in the file is whatever that came to at the zoom in force when saving, so zoom to the scale you want before you save. In the saved file a fill is a separate HATCH object beside the shape.

## Settings

**File > General Settings** (for the program): Cross Size (20, the arms of the crosshair; 100 makes them long), Grip Size (5), Pick Size (10, the pick box), Background Color (Black); OK, Cancel (the help speaks of an Apply button; there is none). Changes apply to the open drawing at once.

**Draw > Active Document Settings** (for the current drawing); Apply, OK, Cancel:

| Tab | Settings (starting values) |
|---|---|
| Line | Color, Lineweight, Linetype (BYLAYER, each with Change...), Linestyle Scale (1), Pen Width (0) |
| Geometry | General Origin X and Y; Snap Space X, Y (1, 1); Grid Space X, Y (1, 1); grid limits Lower X, Y (-30, -20) and Upper X, Y (30, 20) |
| Hatch, Point and Dim | Fill Color and Fill Bk Color (BYLAYER), Fill Mode (None), Point Style (Dot, Dot Square, Cross Square; Cross Square draws a cross with a circle), Point Size (0), Dimension Style (STANDARD, with Edit...) |
| File Properties | File Name (full path) |
| Text | Text Style (STANDARD, with Edit...), Text Height (1), Horizontal Justify (Left), Vertical Justify (Bottom) |

**Pressing OK in this box changes what new objects look like, even if you changed nothing.** Afterwards they get colour BYBLOCK (number 0), linetype Continuous and lineweight 0.00 instead of BYLAYER, so they no longer follow their layer. Close it with Cancel if you only looked. To repair objects, click them and set Color, Linetype and Lineweight back to BYLAYER in the properties panel.

There is no separate units or drawing-limits box. The number format of dimensions is in the Dim Style Editor.

## Files (File menu)

| Item | What it does |
|---|---|
| New | A new empty drawing with default settings. Several drawings can be open at once. |
| Open... | Opens DWG and DXF. |
| Save | Saves the drawing under its name without asking. For a drawing that has no name yet it opens the Save As box. |
| Save As... | "Files of type": DWG File (*.DWG) or DXF File (*.DXF), both **AutoCAD 2000** (AC1015). The name offered is Drawing.DWG. |
| Export to EMF... | Writes a Windows enhanced metafile. Check the name in the box: it offers the drawing's name, with its old extension. |
| Print..., Print Preview | The same Print box, with the preview area on the left. |
| Print Setup... | Printer setup. With no printer installed it only says that you need to install one. |
| General Settings... | See Settings. |
| recent files, Exit | |

**Old versions it opens:** DWG from AutoCAD R2.5 (AC1002), R10 (AC1006), R11/R12 (AC1009), R13 (AC1012) and 2000 (AC1015); DXF R12 (AC1009) and 2000. Saving one of them writes the 2000 format, so keep the original.

A saved file is an ordinary AutoCAD 2000 file. A9CAD adds its own extra data (application name `VDEXTRAPARAM`) to filled objects. Even an empty drawing is about 64 KB as DWG and 27 KB as DXF.

## Printing

File > Print opens one box: Plot Margins (mm or inches; Top, Bottom, Left, Right), Orientation (Portrait, Landscape), Scale (Printer Units in mm = Drawing units, or Scaled to Fit), Color (B & W, Pen Assignments), Print Area (Extends, Window, Choose >), and the buttons Refresh, Select Printer, Print, Exit. With no printer installed the fields stay empty and Select Printer tells you to install one.

The help's "Known Issues": some drawings do not print properly; export to EMF and print that from another program.

## Window and Help menus

- **Window:** Cascade, Tile Horizontally, Tile Vertically (the drawings side by side), Close (the active drawing), Close All Windows, and the list of open drawings.
- **Help:** Contents... (opens `A9CADHelp.chm`; under Wine the help window stays blank), Check Web for Update (the maker's web site of the time; there is nothing to fetch now), About A9CAD.
