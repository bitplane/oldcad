# Using TechSoft Perspectives, demonstration version (Acorn Archimedes, RISC OS, 1992–93)

Perspectives is "a simple 3D drawing package" (its own help) by TechSoft UK Ltd, coded by Dave Coathupe. A 3D object is made of points (vertices) joined by straight edges. You see it as three flat (orthographic) views and one pictorial view, and it can be shown in red/green stereo.

**This is the demonstration version. It cannot draw new shapes, save, export or print.** It can open its three sample objects, show them in many ways, and let you move (and delete) their points.

## Starting it

The program runs on RISC OS 4.02, for example in the RPCEmu emulator. The three mouse buttons are **Select** (left), **Menu** (middle) and **Adjust** (right).

1. Put the `Perspect` folder on the RISC OS disc with its file types intact (unpack the zip under RISC OS, or with a tool that keeps Acorn types).
2. Open the folder. Double-click `!Perspect`; its icon appears on the icon bar.
3. Double-click `Chair`, `Computer` or `Lamp`, or drag one onto the icon. A window opens with a small **Toolbox** over it.
4. Click the window's toggle-size icon (top right) with **Adjust**, so the Toolbox stays on top, and drag the Toolbox out of the way by its title bar.

Use a large screen mode. The ReadMe recommends mode 39; 1024×768 works well.

Only one object can be open. Opening another gives "To load a new object, close the current document."

## First job: look round the chair and change it

Based on the tutorial in the ReadMe.

1. Open `Chair`. You see the front elevation (XZ) top left, the side elevation (YZ) top right, the plan (XY) bottom left and a perspective picture bottom right.
2. In the Toolbox's bottom row, press **Select** on the second icon (rotate vertical) and hold it. The picture turns. **Adjust** turns it the other way. The third icon rotates horizontally; the fourth zooms (Select larger, Adjust smaller).
3. Click the first icon of that row (the eye) to restore the picture.
4. Press **Menu** over the window, choose **View ▸ Front (XZ plane)**: the front view fills the window. **View ▸ 1st angle projection** brings back the four views.
5. Click the red/green glasses icon. Move the mouse to turn the chair; hold **Menu** and move to zoom. Click **Adjust** to return.
6. In the front view, put the pointer below and left of the top of the chair back, hold **Select** and drag a box round it. The caught points get blue dots in every view.
7. Put the pointer on a blue dot, hold Select and drag. All the dotted points move together.
8. Click Select in an empty part of a view to remove the dots.
9. Close the window. In the "has been modified" box choose **Discard**.

## The views

**Menu ▸ View**:

| Entry | Shows |
|---|---|
| 1st angle projection | front top left, side top right, plan bottom left, pictorial bottom right (the start-up layout) |
| 3rd angle projection | pictorial top left, plan top right, side bottom left, front bottom right |
| Pictorial view | the pictorial view alone |
| Front / Back (XZ plane) | one elevation alone |
| Side (left / right, YZ plane) | one side alone |
| Plan (top / bottom, XY plane) | the object from above or below |
| Stereoscopic view... | red/green stereo, whole screen |
| Pictorial view scale | a box holding 1.00 |

**Type of pictorial view.** The submenu to the right of *1st angle projection*, *3rd angle projection* or *Pictorial view* offers **Isometric**, **Cavalier**, **Cabinet** and **Perspective** (the start-up choice). The submenu of the projection you are *not* using is shaded: choose that projection first.

**Pictorial view scale:** move the pointer into the box without clicking, press Ctrl-U to empty it, type a number (2 gives double size) and press Return. The eye icon puts the picture back to normal.

The red cross in each view marks the origin.

**Turning the picture.** The rotate icons act on the pictorial view. Holding Shift makes each step half as big, Ctrl a quarter, both together less still. The zoom icon changes the size by a factor of 1.1 per step, between 0.1 and 5, and beeps at the ends.

**Stereo** needs red/green glasses (supplied with the software). The screen changes mode, the object turns as the mouse moves, Menu plus movement zooms, Adjust returns.

**Zoom ▸ Magnifier** (in the main menu) is the usual RISC OS magnification box for the drawing window; its arrows change the ratio. The ReadMe tutorial sets it to 3:1, where only part of the window shows, and back to 1:1.

**Coords** (main menu) opens *Cursor Coordinates*, with X, Y and Z of the pointer in the flat views. At 1:1, moving 100 screen pixels changes a coordinate by 60. The program does not name the unit. Its OK button does nothing you can see in the demo.

## Selecting and moving points

Selection by dragging a box is permanently on. Start the drag below and left of the points. Drag any dotted point in one of the flat views to move them all; the other views follow. The window title gets a `*`, and **Misc ▸ File info** says *Modified? YES*. There is no undo: to get the original back, close and Discard, then open it again.

Keys:

| Key | Effect |
|---|---|
| Ctrl-A | select all points |
| Ctrl-Z | remove the selection |
| Ctrl-X | **delete the selected points and their edges at once, without asking** |

These three work although their entries in **Select** are shaded. Take care with Ctrl-X.

## The menus

Press Menu over the drawing window. The menu is headed **Perspect**.

- **Misc**: *Info* (Perspectives, "3D Editor", Techsoft UK Ltd, Demo version); *File info* (Modified?, type 3Dobject (c0b), path, size, date); *Object info* (name, number of vertices and edges); *Plot object...* and *Print object...* (shaded).
- **Save**: *Object*, *Draw* (both shaded).
- **View**: see above.
- **Enter**: drawing commands (all shaded).
- **Select**: *All ^A*, *Clear ^Z*, *Delete ^X*, *Delete edges* (all shaded; see the keys above).
- **Process**: *Flip, Rotate, Scale, Mirror, Sweep, Copy, Extrude* (all shaded inside).
- **Zoom**: the Magnifier.
- **Grid/Snap**: *Grid*, *Grid size*, *Snap* (ticked), *Snap size* (all shaded).
- **Toolbox**: shows or hides the Toolbox.
- **Coords**: shows or hides Cursor Coordinates.

**Icon bar icon** (Menu over it): *Info*, *User* (License: Single user; Serial No: Demo version), *Quit*.

## The Toolbox

The top two rows follow the order of the *Enter* and *Process* menus. **Every icon in these two rows answers Select with** "This function is not implemented in the demonstration version."

- Row 1: arrow (select), open line, closed line, rectangle, polygon, circle, scissors, grid.
- Row 2: flip, rotate, scale, mirror, sweep, copy, extrude, padlock (snap).
- Row 3 (all work): eye (reset picture), rotate vertical, rotate horizontal, zoom, stereo.

The padlock icon can look unlocked after you click it, although the click was refused.

## What the full version's commands are for

None of these can be used in the demo. Names and preset values are from its menus.

| Command | Preset | Purpose |
|---|---|---|
| Enter ▸ New object | | start an empty object (the program has the question "Are you sure you want to create a new object?") |
| Enter ▸ Open line, Closed line, Rectangle | | draw those shapes |
| Enter ▸ Polygon | Sides 5 | regular polygon, 3 to 32 sides |
| Enter ▸ Circle | Steps 16 | circle made of 3 to 32 straight steps |
| Enter ▸ Abandon | | listed in the menu file; going by its name, gives up a shape being entered |
| Select ▸ All, Clear, Delete | | select, deselect, delete points |
| Select ▸ Delete edges | | remove edges (by its name) |
| Process ▸ Flip | | horizontally or vertically |
| Process ▸ Rotate | Angle 10° | turn the selection |
| Process ▸ Scale | To origin 1.10; Width, Height, Depth 1.00 | resize |
| Process ▸ Mirror | | mirrored copy or reflection, horizontally or vertically (by its name) |
| Process ▸ Sweep | Steps 10 | spin the selection through 360° in that many steps, making a solid of revolution |
| Process ▸ Copy | Offset 10 | copy the selection, offset |
| Process ▸ Extrude | Distance 20 | pull the selection out to give it depth; −10000 to 10000 |
| Grid/Snap ▸ Grid, Grid size | 5, 10, 25, 50, 100 | a drawing grid |
| Grid/Snap ▸ Snap, Snap size | 5, 10, 25, 50, 1 | make points fall on set steps |
| Save ▸ Object | | save the 3D object in the program's own format |
| Save ▸ Draw | | save as a RISC OS Draw file |
| Misc ▸ Plot object | Parallel or Serial | pen plotter |
| Misc ▸ Print object | | printer |

## Files

The samples are RISC OS files of type **&C0B**, which the program names "3Dobject". Each is 16384 bytes. The demo writes no files.

| Sample | Vertices | Edges |
|---|---|---|
| Chair | 360 | 524 |
| Computer | 157 | 184 |
| Lamp | 144 | 204 |

Only &C0B files can be opened. A Draw file, a DXF file or a text file dragged to the icon bar icon or onto the window is ignored without a message.

## Closing and quitting

Closing a changed object shows "'...' has been modified." with **Save**, **Discard**, **Cancel**. Choose **Discard**. *Save* opens a "Save as:" box filled in with the path of the file you opened; do not press OK there, so that your sample is not written over. Press Escape instead.

*Quit* on the icon bar menu, with a changed object open, asks "1 file edited but not saved in Perspectives: are you sure you want to Quit?" with **YES** and **NO**.

## Messages

- "This function is not implemented in the demonstration version."
- "To load a new object, close the current document."
- "'...' is not a 3Dobject file"
- "You cannot view in stereo as no object has been defined."
- "Maximum number of vertices exceeded.", "Maximum number of edges exceeded.", "Insufficient space for this operation."

## Manual

The ReadMe says the full program had a 24-page manual, and that TechSoft sent a shortened one with the demo on request.
