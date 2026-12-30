# Using Home Design 3D 2.0, evaluation version (RiverSoft, Windows 3.1, 1995)

[![The plan of a bicycle repair shed](pictures/home-design-3d.png)](https://youtu.be/kDZ46FX_F7I)

Home Design 3D draws house plans in two dimensions, up to three floors, and lets you walk through them in three dimensions. It was made by RiverSoft of Leavenworth, Kansas. Its help file calls it **Expert Home Design 3D** and describes the full version. This page is about the **Evaluation Version 2.0**.

There's a [film of drawing a bicycle repair shed](https://youtu.be/kDZ46FX_F7I) in it.

## Read this first: the evaluation keeps nothing

Save, Save As, Print, Costing, Cut, Copy, Paste From and the Window and Door tools answer:

> **Home Design 3D - Information**
> This feature is only available in the full/registered version of this program. Call (913) 651-3201 for help or (800) 391-7582 to order the full version.

Paste stays greyed. The program's `README.WRI` puts it like this: "Certain features have also been disabled", and lists File Save, Save As, Print, Costing, Edit Cut, Copy, Paste, Paste From, and the Windows and Doors libraries.

**Closing throws your drawing away without asking.** File > Close, Window > Close All, File > Exit and Alt+F4 all act at once. Nothing you draw can be kept.

What works: drawing walls, floors, roofs, dimension lines and text, placing furniture, editing, three floors, opening designs, and the 3D walk-through.

## Getting it running

It needs Windows 3.1 or later, a mouse and VGA graphics or better (`README.WRI`). Windows 3.1 inside the DOSBox-X emulator, at 800 x 600, runs it.

The download is a zip (`3dhome.zip`). Unpack `SETUP.EXE` and `DISK1.RCF`, run `SETUP.EXE` under Windows, and it installs to `C:\HDW3D-EV`. The program is `HDW3D.EXE`. With it come the help file `HDW3D.HLP`, `README.WRI`, the order form `ORDER.WRI`, the furniture library `FURNITUR.LIB` and three sample designs, `GARAGE.HD3`, `DECK.HD3` and `GAZEBO.HD3`.

## The screen

From the top: the menu (File, Edit, Tools, Plan, Options, Window, Help), the toolbar, the white plan with a dot grid and scroll bars, and the status bar.

The status bar shows the floor (`Floor 1`), then the pointer's position (`X: 33.33 Ft  Y: 19.25 Ft`), then a hint. While you draw it shows lengths instead. Positions count right and down from the **origin**, at first the top left corner of the plan. The dashed line at the right is the edge of the page.

At the start the grid dots are 24 inches apart. At 800 x 600 and no zoom, one screen pixel is one inch.

**Toolbar, left to right:** New, Open, Save, Print; Undo, Cut, Flip, Paste, Rotate; 3D; Pick, Scroll, Origin, Floor, Wall, Roof, Window, Door, Dimension, Text; Help. Point at a button to read its hint in the status bar.

**The button of the current tool is drawn greyed.** It looks switched off, but it is the one in use. Most tools stay on until you choose another.

## A first drawing: a one-room house

This makes a 24 ft by 16 ft room with a floor, a roof, a label and a dimension, then walks up to it. Use the X and Y figures in the status bar to place the pointer.

1. Open **Options > Grid**. If **Align** has no check mark, choose it (the program remembers it from one session to the next). New points now jump to the grid dots, so you only need to get near.
2. Click the **Wall** button. Press at X 10, Y 8, drag to X 34, Y 8, and release. The status bar shows `Length: 24.00 Ft` while you drag.
3. Draw three more walls the same way, **going clockwise**: from (34, 8) to (34, 24), from (34, 24) to (10, 24), and from (10, 24) to (10, 8). Drawn clockwise like this, each wall's thickness falls outside the line you drag, so the inside of the room is exactly 24 ft by 16 ft. The outer corners show a small square notch where two walls do not quite cover each other.
4. Click the **Floor** button. Click once at (10, 8), (34, 8) and (34, 24), then **double-click** at (10, 24). A pale yellow floor appears.
5. Click the **Roof** button. Drag from (36, 6) to (8, 26), that is from **right to left**, so that the ridge runs from side to side. A red outline with a ridge line appears.
6. Click the **Text** button, then click at about (18, 16). Type `LIVING ROOM` and press Enter.
7. Click the **Dimension** button. Drag from (10, 28) to (34, 28). The line labels itself `24.00 Ft`.
8. Click the **Pick** button (the arrow). This must be a tool that can go to 3D.
9. Click the **3D** button. The pointer becomes an eye. Press at about (50, 38), where you want to stand, drag towards the house to about (36, 24), the way you want to look, and release. Wait while the view is drawn: you see two walls and the red roof from a corner.
10. Press the **Down** arrow key to step back, **Ctrl+Left** or **Ctrl+Right** to turn. Click the **2D** button to go back to the plan.

You cannot save it. Choosing File > Save shows the message above.

## Tools

The Tools menu has the same ten tools as the toolbar.

### Pick
Selects and edits. Click an object to select it; small black squares (handles) appear.

- Click a wall anywhere on its band, and a floor, roof, text or piece of furniture anywhere inside it. Click a dimension line on the line.
- **A roof covers what is under it:** a click or double-click anywhere inside its rectangle picks the roof, not the floor or room below. Draw the roof last.
- **Move:** drag the object, away from its handles.
- **Resize:** drag a handle. Press exactly on the black square.
- **Change attributes:** double-click a wall, floor, roof, dimension line, text or library object.
- The help says Shift+click adds to the selection, and Ctrl+click on a selected object picks the one underneath.

### Scroll
Drag to move the view. (The help says objects are moved "by dragging with the Scroller"; moving is done with Pick.)

### Origin
Click a point, and X and Y in the status bar are measured from there. The help says lines mark the origin; do not count on seeing any. **Options > Reset Origin** puts it back at the top left corner; it is greyed when the origin is already there.

### Floor (Floor/Slab)
Click each corner and **double-click the last one**. Each corner gets a handle that reshapes the floor.

**Trap:** while the tool is on, any click on the plan starts a polygon. Escape and the toolbar do not cancel it. Finish it with a double-click, then press Ctrl+Z.

### Wall
Press, drag, release. The status bar shows the length. The wall is a filled band, 8 inches thick and pale cyan unless you change it. The band lies to one side of the line you drag, not centred on it: draw left to right and it is above the line; go clockwise round a room and it is outside.

A wall is **Close** (solid) or **Open**, chosen under Options > Object Attribute > Wall. An open wall has extra handles in the middle of its length: with Pick, drag one along the wall to open a gap. The gap reaches the "Opening height", 84 inches, above which the wall goes on. (The help says to pull the centre handle right or down.)

### Roof
Drag a rectangle. With the Hip/Gable type, **the direction of the drag sets the ridge**:

- left to right: the ridge runs up and down the plan;
- right to left: the ridge runs from side to side.

There are handles at the corners and at both ends of the ridge. **Drag a ridge end inwards** to turn that gable end into a hip.

A Flat roof is a plain rectangle with no ridge (the help calls its outline dotted). The help advises drawing the roof last, and suggests overlapping two pitched roofs where they join.

### Window and Door
Refused in the evaluation. In the full version (from the help) each opens a library at the left, and you drag a window or door onto a wall.

### Dimension (Dimension Line)
Drag from one end to the other. The line gets arrow heads and **writes its own length** above it. (The help says you type the figure; here you do not.) With Pick there is a handle at each end: drag one and the length is worked out again. Double-click it for its font and colour.

### Text
Click where the text should go. In the **Text** box type it, then Enter or Ok. The same box has "Text font/color" (Set), "Text background" (Opaque or Transparent, the default), "Border width" (0) and "Border color". Double-click a text with Pick to change its words.

## File menu

| command | what it does |
|---|---|
| New Design (Ctrl+N) | a new untitled design, `Untitled 2` and so on; the others stay open |
| Open... (Ctrl+O) | the "Open Design" box |
| Open Library... (Ctrl+L) | opens a furniture library (`*.lib`) |
| Close (Ctrl+F4) | closes the design or library, **without asking** |
| Save (Ctrl+S) | refused; greyed while the design is empty |
| Save As... | refused |
| Print Preview... | shows the current floor on a portrait page; Ok returns |
| Print... (Ctrl+P) | refused; greyed while the design is empty |
| Print Setup... | the Windows "Select Printer" box |
| Costing... | refused |
| Exit (Alt+F4) | leaves at once, **without asking** |

The help says that the program asks whether to save a changed file on Close and Exit. The evaluation does not.

## Edit menu

| command | what it does |
|---|---|
| Undo (Ctrl+Z) | takes back the last change; the menu names it ("Undo add", "Undo rotate") |
| Cut, Copy | refused |
| Paste | greyed |
| Paste From... | refused |
| Move To > Upper Floor / Lower Floor | takes the selection to the next floor, same position |
| Copy To > Upper Floor / Lower Floor | puts a copy there |
| Flip > Horizontal / Vertical | mirrors the selection; the help says walls and roofs cannot be flipped |
| Rotate... | turns an object (below) |
| Change Attribute... | the settings box of the selected object, as a double-click |
| Select All (Ctrl+A) | selects everything on the floor |
| Delete (Del) | asks "Do you want to delete selected objects?" (the help names a `k` key) |
| Delete All (Ctrl+Del) | asks "Do you want to delete all objects?" |

**Rotate:** select an object, then choose Edit > Rotate or the toolbar button. The pointer becomes a cross with a curved arrow and the status bar shows `Angle: 0.00 degrees`. Drag on the object; it turns in steps of the rotation angle, 45 degrees unless changed. **The mode stays on until you press Escape.**

## Plan menu

- **Floors > Floor 1, Floor 2, Floor 3:** shows that floor alone; the status bar names it. Draw on it as on the first, or send objects there with Copy To and Move To. The help says the upper floors sit on top of the highest walls, so keep wall heights the same, and that changes made before you switch floors can no longer be undone.
- **Mode > 2D, 3D:** the plan or the walk-through.
- **Reposition...:** in 3D, choose a new place to stand.
- **Zoom > In 2X, Out 2X:** the pointer becomes a magnifier; each click zooms by 2 about that part. **Press Escape to leave.** (The help lists toolbar buttons for zoom; there are none.)

## The 3D view

Choose the Pick tool, click **3D**, then press where you want to stand, drag the way you want to look, and release. The help warns that a complex design can take minutes, and that the right button or Escape stops the drawing.

The toolbar now holds New, Open, Save, Print, Flip, **2D**, the **eye** (Reposition), Help, and arrows: turn left, forward-left, back-left, step left, forward, back, step right, back-right, forward-right, turn right.

| key | move |
|---|---|
| Up, Down | forward, back |
| Left, Right | step sideways |
| Home, Page Up | forward-left, forward-right |
| End, Page Down | back-left, back-right |
| **Ctrl+Left, Ctrl+Right** | turn (the help says Shift) |
| Shift with an arrow | a much smaller step |
| Ctrl+Shift+Left, Right | a smaller turn |

The **vertical scroll bar** raises or lowers your eye. The help says the grid spacing sets the length of a step: a 24 inch grid moves you 2 feet.

In 3D, the Edit menu still has Undo, Move To and Copy To. Object Attribute leaves the Options menu.

## Options menu

The settings here apply to what you draw **next**. To change something already drawn, double-click it. Every box has Ok, Cancel and Help. "Set" beside a colour opens the Windows "Color" box.

### Object Attribute

| box | settings, with the values of a new installation |
|---|---|
| Floor | Elevation 0 in; Height (thickness) 0 in; Color pale yellow |
| Wall | Type Close; Thickness 8 in; Elevation 0 in; Wall height 120 in; Opening height 84 in; Color pale cyan |
| Roof | Type Hip/Gable; Pitch 3/12 (14 degrees), also 4/12 (18) and 6/12 (27); Elevation 120 in; Height 8 in; Color red |
| Dimension | Text font/color; Text background Transparent; Line color black |
| Text | the same as the Text box without the words |

Library objects have their own box, "Library Object", with Elevation and Height.

### The rest

| command | what it does |
|---|---|
| Undo... | "Undo levels", 16; from 0 to 16380 |
| Rotation... | "Rotation angle", 45; from 0 to 359 |
| Scaling... | "Scaling to a foot": 1/32", 1/16", **1/8"**, 1/4", 1/2", 1". In metres: 0.25, 0.5, 1, 2, 4, 8 cm to a metre |
| Tool Bar > Display | shows or hides the toolbar |
| Tool Bar > Position | Top, Left or Right (the help: Left and Right need 800 x 600) |
| Status Bar | shows or hides the status bar |
| Grid > Align | new points jump to the grid; things already drawn stay until you move them |
| Grid > Display | shows or hides the grid |
| Grid > Type | Dots or Solid Line |
| Grid > Spacing... | "Grid spacing", 24 in |
| Measure Unit | Feet or Meters |
| Reset Origin | origin back to the top left corner |
| Measure Area | below |

On scales, the help says to pick one before drawing: in print, 1 inch stands for 4 ft in its "small" scale, 8 ft in "medium" and 16 ft in "large", for houses about 25, 50 and 100 ft long.

### Measure Area

Choose Options > Measure Area. The pointer becomes a cross with a ruler. Drag a box, and the status bar shows, for example, `W: 12.00 Ft  H: 8.00 Ft  Length: 14.42 Ft  Area: 96.00 Sqr Ft` (Length is the diagonal).

**Press Escape to finish.** While measuring, the menus do not answer: a click on the menu bar is taken as part of a measurement.

The figure is for the last box only, so add up the parts of an irregular room yourself. (The help promises a running total, a question whether to add to or clear an earlier measurement, and a second printed page with the result.)

## Furniture

File > Open Library, choose `FURNITUR.LIB`. A library window opens at the left, holding a Chair, Glass table, Full Size Bed, Bush, Kid's desk set and a Stove cooktop, with the note: "These are just a few of the over 150 objects included with the full version of this program. Hundreds more objects are also available separately."

**Drag** an item from the library onto the plan and let go. A copy to scale appears there, selected. While the library window is active most of the toolbar is greyed: click in the plan to draw again. Placed furniture can be moved, rotated, flipped and resized, and shows as solid shapes in 3D.

The help adds that the library window's control menu box has Select all and Copy, and that dragging its right edge widens it.

## Window menu

**Cascade** overlaps the open windows with their titles showing; **Tile** puts them side by side; **Arrange Icons** lines up minimized ones; **Close All** closes everything **without asking**. The open windows are listed below; Ctrl+F6 steps through them.

## Help menu

**Contents** opens the Windows help, "Expert Home Design 3D Help": Menu Commands, QuickStart, Basics, Using the Toolbar Buttons. The menu shows F1 beside it, but F1 may open nothing; use the menu. Close the help window with its own File > Exit: Alt+F4 pressed while the program itself is active quits it, without asking. **QuickStart** is a two-part lesson (it uses libraries and tools that only the full version has). **Using Help** is Windows' own help on help. **Customer Service** shows "Call RiverSoft at (913) 651-3201 for help or (800) 391-7582 to order the full version." **About Home Design 3D** shows "Home Design 3D (R) Evaluation Version 2.0, Copyright (C) RiverSoft 1995. All Rights Reserved." (The help file gives another support number, and `ORDER.WRI` a price of $14.95 plus shipping.)

## Files

| kind | what it is | in the evaluation |
|---|---|---|
| `.hd3` | design | opens |
| `.dg3` | "Old Home Design 3D", a design from an earlier version | offered in the Open box |
| `.lib` | library of furniture and objects | opens |
| `.cst` | the costing program's file; offered in the Open box | costing is refused |
| `.wmf`, `.bmp`, `.dib`, `.pcx` | pictures written by Save As | not available |

A `.hd3` file starts with the text `Home Design 3D Document`, then `Version 2.0`. Coordinates inside are in inches. The program has these messages for files it cannot take: "Not a Home Design file!", "Unknown file format!", "Error when opening or reading from file!".

To open a sample, choose File > Open and pick `GARAGE.HD3`, `DECK.HD3` or `GAZEBO.HD3`. **If the 3D button is then greyed, click the Pick tool first.**

The help says a `.hd3` file can also be dragged from File Manager onto the program.

### Settings

The program keeps its settings in `C:\WINDOWS\HDW3D.INI`: the wall, floor, roof, text and dimension attributes, undo levels, rotation angle, scaling, grid, units, toolbar and status bar. They carry over to the next session, so another copy may not start with the values above. Delete the file (with the program closed) to get them back.

## What the full version adds

All from the help and `README.WRI`:

- **Save and Save As:** `.hd3` designs, `.lib` libraries, and `.wmf`, `.bmp`, `.dib` and `.pcx` pictures. File names have up to eight letters or digits.
- **Print:** *All* prints the three floors, *Selection* what is on screen, *Pages* the floors you choose. The grid is not printed.
- **Clipboard:** Cut, Copy, Paste, and **Paste From**, which brings the contents of a `.hd3`, `.dg3` or `.lib` file into the current design.
- **Window and Door libraries.**
- **More furniture:** over 150 objects, in libraries such as `liv-furn.lib` and `misc.lib` (with staircases).
- **Costing program:** its own window, started from File > Costing or its own icon. *Estimate* menu: Living/Family Room, Dining room, Kitchen, Adult Bedroom, Child Bedroom, Bath, General Construction and Building Estimate (rate per square foot, area and land price). *Mortgage* menu: qualification, fixed rate and adjustable rate tables. *View* shows the reports. It saves `.cst` files.

## Traps, in short

1. Nothing can be saved or printed, and closing never asks.
2. A greyed tool button is the tool in use.
3. A click inside a roof picks the roof, not what is under it.
4. In the Floor tool every click starts a floor; finish with a double-click, then Undo.
5. Rotate, Zoom and Measure Area stay on until Escape.
6. Walls lie beside the line you drag, not on it.
7. The roof's ridge depends on which way you drag.
8. In 3D, turn with Ctrl, not Shift.
