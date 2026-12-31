# Using MiniCAD+ 1.0 (Macintosh, 1988)

[![A mill water wheel](pictures/minicad-mac-1.png)](https://youtu.be/AaHJCDPu76Q)

MiniCAD+ is a 2D drafting program with simple 3D, spreadsheets and its own Pascal-like macro language, for the Apple Macintosh. It was made by **Diehl Graphsoft, Inc.** of Ellicott City, Maryland, and published under the Graphsoft name. It is an early member of the family that later became VectorWorks. The version described here calls itself **1.0V1, 2 November 1988** (About box: "Version: 1.0"). The program's menus and splash screen spell it "MiniCad+".

There's a [film of drawing a mill water wheel](https://youtu.be/AaHJCDPu76Q) in it.

## Before you run it: one copy carries a virus

In the set of disk images that circulates, **the copy of MiniCad+1.0 on the first program disk is infected with the old Macintosh virus nVIR. The copy on the second program disk is clean. Use the copy from the second disk.** nVIR copies itself into the System file when an infected program is run, and from there into other programs.

To tell the two apart, open a *duplicate* of each program in ResEdit (opening does not run it):

- infected: the list of resource types contains **`nVIR`**, and there is an extra `CODE` resource with **ID 256**;
- clean: no `nVIR` type and no `CODE` 256.

A virus checker of the time, such as Disinfectant, also recognises nVIR. If the infected copy has already been run on a machine, check the System file and other applications too.

## What you need and how to install it

- A colour-capable or black-and-white Macintosh with System 4.2 or later; it refuses the old 64K ROM. It runs on a 68040 Quadra with System 7.5.3 set to 256 colours.
- The set is five disks: two program disks, a System disk and two template disks (start-up files, macros, sample drawings, symbol libraries).
- Install by copying the program from the second program disk into a folder on your hard disk, with whatever start-up files, samples and libraries you want. No installer and no serial number are needed.

**First start.** A dialog asks for **Customer Name, Company, Address** and **Phone**. Fill in every field (with one left empty, OK does nothing), wait until the watch pointer has gone, and click **OK**. It asks only once. A splash screen follows, and then an empty drawing called Untitled.

The program carries a master-disk check ("Your master copy is required to continue..."). The copy described here starts from a hard disk without showing it.

**Memory.** With the 900K it asks for, arrays of copies soon give "Low on Memory". Select the program in the Finder, choose File > Get Info, and raise the preferred size, for example to 6000K. A RAM cache of at least 32K, set in the Control Panel, speeds it up.

## The screen

- **Menu bar:** Apple, File, Edit, Tool, **==** (layers, groups, classes, symbols), Text, Page, **△** (arranging and 3D), Color, Fill, **//** (line style), **⌘** (macros), **§** (worksheet). This guide calls them by these signs.
- **Tool palette** down the left edge.
- **Drawing window.** Its title is the file name.
- **Bar along the bottom:** the pointer's **X** and **Y** (and **L**, length, and **Angle** while drawing) and, at the right, the name of the **active layer**.

Several drawings can be open at once, each in its own window. Closing the last drawing window leaves the program.

A new drawing is in **feet and inches to 1/16"**, scale **1:1**, with grid lines every 1/2", snapping to a 1/16" grid, to objects and to locus points all on. The origin (0,0) is the middle of the page. X grows to the right and Y upwards.

## A first drawing: a plate with a hole, a dimension and a name

This makes a 4" x 2" plate with a 1" hole. In the dialogs, move between fields with **Tab**. Type the inch mark (`"`).

1. **File > New**.
2. Double-click the **rectangle** tool (the plain rectangle in the palette). In "Create Box" type Height `2"`, Tab, Width `4"`, Tab, X `-2"`, Tab, Y `1"`, then press Return. (The position starts as **Next Click**; typing X and Y replaces that.) A rectangle appears in the middle of the page. Click the **arrow** tool.
3. Double-click the **oval** tool. In "Create Oval" type Height `1"`, Tab, Width `1"`, Tab, X `-1/2"`, Tab, Y `1/2"`, Return. The circle sits in the centre of the plate. Click the arrow tool.
4. **Edit > Select All**, then **Tool > Dimension H…**. The pointer changes to **SET DIST**. Click about half an inch above the plate. A dimension reading **4"** appears, with witness lines.
5. Click the **T** tool, click below the plate, type `PLATE 4 x 2`, then click the arrow tool.
6. **File > Save as…**, type a name, Return.

To check it, **File > Quit** (it asks "Save changes?" for each open drawing, including an empty Untitled you have drawn on), start MiniCad+ again and use **File > Open…**.

## Typing exact sizes: double-click a tool

Double-clicking most drawing tools opens a "Create ..." dialog, the surest way to draw to size.

- **Size:** Height and Width.
- **Position:** X and Y of one point of the object, or **Next Click** (the choice the dialog starts with) to place it where you click next.
- **Align Point To:** a 3 x 3 pattern of buttons choosing which point of the object X,Y (or the click) refers to. With the settings used in the worked drawing it is the top left corner.
- **Create Line** offers **Cartesian** or **Polar** (Polar takes Length and Angle).

**When a dialog is left on Next Click, the very next click places the object, wherever it is, even on the tool palette.**

In all dialogs, delete the old value or Tab into the field before typing. A double-click does not always select the old text, and typing `3` beside `2"` gives `23"`.

## Drawing tools

The palette from top to bottom. After using a tool, click the **arrow** to get back to selecting.

| Tool | How to use it |
|---|---|
| Overlapped squares (top) | Pan: drag the page with the hand |
| Small-then-large squares | Zoom in: drag a box round what you want to see |
| Large-then-small squares | Zoom out: drag a box; the view shrinks. **Page > Fit To Window** (⌘4) shows the whole page |
| Arrow | Select and move (see below) |
| **T** | Click and type; click the arrow to finish |
| **+** | Locus point: click to place a point that other drawing can snap to |
| **\\** Line | Drag from end to end. Double-click: "Create Line" |
| Rectangle | Drag from corner to corner. Double-click: "Create Box": Height, Width, X, Y |
| Rounded rectangle | As rectangle; the dialog adds **Corner Diameters** X and Y, **Proportional**, **Symmetrical** |
| Oval | Drag a box. Double-click: "Create Oval" (equal height and width make a circle) |
| Quarter arc | Drag a box. Double-click: "Create QArc", which adds **Quadrant** |
| **Arc** (the icon with an **R**) | Press at the centre, drag to where the arc starts and release; then move round and click where it ends. The bottom bar shows Radius, Angle and Arc Angle. Double-click: "Create Arc": Height, Width, X, Y, **Start Angle**, **Arc Angle** |
| Freehand (loop) | Hold the button and draw |
| Polyline | Click each corner; click the first point again to close |
| **×** Symbol | Places the chosen symbol at each click. Double-click: the symbol library |
| Worksheet (grid) | Drag a box to make a spreadsheet on the drawing |

**Polyline:** click unhurriedly, leaving a moment between clicks; fast clicking is read as double-clicking and goes wrong. Until the shape is finished, the menus do nothing and clicks on them are taken as points.

## Selecting and changing

### Selecting and moving

With the arrow, click an object to select it; handles (small black squares) appear. Drag it, away from the handles, to move it. **Edit > Select All** (⌘A) takes everything. The **Delete** key or **Edit > Clear** removes the selection. Where an outline lies over a filled shape, clicking may select the filled shape underneath.

For exact moves use **△ > Move…**: "Move Selection" with X Offset and Y Offset (**Cartesian**) or distance and angle (**Polar**). Positive X is right, positive Y up.

**Snap Drag:** hold ⌘, press the mouse close to one of the object's handles and move slightly; a snap cursor appears. Release ⌘ before reaching the object you are snapping to, because ⌘ also switches snapping off.

### Edit menu

| Command | What it does |
|---|---|
| Undo ⌘Z | Takes back a drag, a Move and a rotation. It does **not** take back Duplicate, arrays, Send To Back, Align or Add Surface |
| Cut ⌘X, Copy ⌘C, Paste ⌘V | Clipboard. Nothing happens to a locked object |
| Clear | Deletes the selection |
| Duplicate ⌘D | At once: a copy 1/2" right and 1/2" up, selected |
| **Option** + Duplicate | The "Duplicate" dialog, below |
| Select All ⌘A | Everything |
| Reshape ⌘R | Polygons get handles on corners and mid-sides: drag one, then click elsewhere to finish. 3D objects get a dialog |
| Smoothing | **None**, **Bezier Spline** (curve runs inside the corners), **Cubic Spline** (curve passes through the corners) |

**Arrays.** Hold **Option** while choosing Edit > Duplicate. "Duplicate" offers **Copies**, **Rectangular Array** (Rows, Columns) or **Circular Array** (Copies, Angle, Center X and Y, Rotate), **Resize Duplicate(s)**, **Rotate Duplicate(s)** (Angle), **Offset** X and Y, and **Next Mouse**. Example: Rows 2, Columns 3, offsets 1" and 1" gives six copies in rows going up; with Rotate on, each is turned a further 45° (the angle shown).

For circular arrays, the AngleInfoTool macro on the template disk works out the angle to type.

### Arranging (△ menu, top part)

| Command | What it does |
|---|---|
| Rotate > Rotate… | "Amount of rotation:"; positive is anticlockwise, about the object's own centre |
| Rotate > Left 90° ⌘L, Right 90° | Quarter turns |
| Rotate > Flip Horizontal, Flip Vertical | Mirror about the object's centre |
| Move… | Exact move |
| Send > To Front ⌘F, To Back ⌘B, Forward, Backward | Stacking order |
| Align to Grid ⌘- | Moves the selection onto the grid |
| Align Objects… ⌘= | Left Sides, L/R Centers, Right Sides, Tops, T/B Centers, Bottoms (and Fronts, F/B Centers, Backs for 3D) |
| Preferences… | See below |
| Lock, Unlock | A locked object ignores Move and Cut, without any message. It has no special mark |

**△ > Preferences…** holds the radii of rounded rectangles with **Proportional Corners** and **Symmetrical Corners**; **Dimension Offset** (in points); **Constrain Angle**; **Snap Radius** (10 pixels); **Conversion Res** (36 segments per circle, used when curves become straight segments); and **Auto-rotate dimension text** (vertical dimensions then get vertical text).

### Tool menu: working on shapes

| Command | What it does |
|---|---|
| Add Surface | Melts overlapping shapes into one polygon |
| Clip Surface | Cuts the upper shape out of the one below. A circle on a box, clipped and then deleted, leaves a real hole |
| Intersect Surface | Makes a new polygon of the overlap; the originals stay |
| Convert to Lines | Turns an outline into separate lines |
| Convert to Polygons | Turns the selection into polygons |
| Join ⌘J | Two lines: lengthens them until they meet in a corner |
| Trim ⌘T | Trims lines. Selecting two crossing lines and choosing it does nothing and gives no message |
| Fillet… | "Fillet Radius" with **Remove Lines** / **Split Lines**. On a converted outline every corner is rounded; on two crossing lines an arc is added and the lines stay |
| Intersect ⌘I | Intersects lines |
| Scale Objects… | X and Y scaling factors; 2 and 0.5 make the shape twice as wide and half as high |

Messages you may meet here include "Fillet radius is too large.", "Specified fillet radius will not fit on the lines." and "Two or more unlocked objects must be selected."

## Snaps, grid, constraints, units and scale

### Snaps and grid (Page menu)

| Item | What it does |
|---|---|
| Snap to Grid ⌘5 | Points land on the pen grid (1/16" at first). On by default |
| Snap to Objects ⌘6 | Points catch corners and edges of objects. On by default |
| Snap to Locus ⌘7 | Points catch locus points. On by default |
| Set Grid… ⌘8 | **Current Pen Grid** (1/16"); **Reference Grid** (1/2") with **Show Grid Lines** and **Print Grid Lines**; **Double Line Separation** (1/4") with **Create Lines** or **Create Polygons** |

A tick in the menu means a snap is on. **Holding ⌘ switches snapping off for the moment**. When you zoom in beyond the reference grid, the pen grid shows as snap points. The snap distance is **Snap Radius** in △ > Preferences…, and **Constrain Angle** there sets an angle for constrained drawing.

### Units

**Page > Units…** ("Set Units") has **Unit Name**: Fractional Feet & Inches, mm, cm, inches, meters, Decimal Feet & Inches; **Display Accuracy** (1/2 to 1/64, or decimal places); **Min. Display Unit**; **Angular Accuracy** (degrees, minutes or seconds); and **Custom…**, where you define your own unit (name, units per inch, stored and displayed accuracy, unit marks).

Changing units does not change the size of anything: a 4" dimension becomes **101.600mm**. With mm the display accuracy becomes .000 and the bottom bar shows four decimals. **Min. Display Unit** is offered for feet and inches.

The display accuracy is used only for dimensions. All other read-outs are shown at the stored accuracy, which for a two-decimal unit means four decimals.

### Scale and drawing size

**Page > Scale…** ("Drawing Scale") offers Architectural 1/16" to 3" = 1' and 1" = 10' to 100'; Engineering 1:1 to 1:500; Enlargement 2x to 200x; a typed **Paper Scale**; and the boxes **All Layers** and **Scale Text**. Each layer has its own scale.

At 1:2 the drawing shows half as large on the page and lengths stay what they were. Text keeps its size unless **Scale Text** is ticked, so dimension text can crowd its line.

**Page > Drawing Size…** shows a grid of printer pages; shade the ones the drawing is to use.

### Looking around (Page menu)

**Normal Scale** (⌘3), **Fit To Window** (⌘4), **Save View…**, **Go to View**, **Delete View…**, **Set Origin** (⌘9), **Tablet** (digitizing tablet; Kurta, GTCO and SoftWeaver are named), **Thin Lines** (draws all lines thin on screen). Text can only be edited at Normal Scale.

## Layers

**== > Layers…** opens "Layers Setup": the list of layers (a ◆ marks visible ones); **New** (adds "Untitled" and makes it active), **Remove**; **Move** Top, Up, Down, Bottom; **Rename** (type in the box); **Active**; **Normal**, **Grayed**, **Invisible**; **Scale…**, **Colors…**, **Transfer Mode** (Paint, Overlay, Invert, Erase and their Not forms).

- **== > Set Layer** switches the active layer from a submenu. The bar at the bottom shows its name.
- **== > Gray Other Layers** draws the others faint; **Show Other Layers** shows them at all.
- The active layer is always shown. A file opens with the **first** layer active, so a first layer saved as Invisible appears again.

## Classes and names

A class is a second way of grouping objects, across layers. **== > Classes…** ("Setup Classes") has **Normal**, **Don't Fill**, **Invisible**, **Rename…**, **New…** and **Remove**. A new drawing has the classes **None** and **Dimension**.

**== > Assign Class** ("Assign Object Class": a list and **New…**) puts the selection into a class. Setting a class to **Invisible** in "Setup Classes" hides its objects, and this is saved with the drawing.

Also, **Name Object** gives an object a name that macros and worksheets can refer to.

The class you choose stays current, like a fill pattern: everything drawn afterwards goes into it. Grouped objects go to class None unless you assign another.

## Groups

**== > Group** (⌘G) makes one object with one set of handles; **Ungroup** (⌘U) undoes it. **Enter Group** and **Exit Group** open a group for editing its members and leave it again; **Top Level** returns from nested groups.

## Text

Click the **T** tool, click on the drawing and type; click the arrow to finish. The **Text** menu sets:

- **Font** (those installed on your Mac; Geneva is usual);
- **Size**: 6, 9, 10, 12, 14, 18, 20, 24, 28, 36, 48, 72, 96, 144 or **Set Size…**;
- **Style**: Plain, Bold, Italic, Underline, Outline, Shadow;
- **Left**, **Center**, **Right**; **Single**, **1-1/2**, **Double Space**;
- **lower case**, **UPPER CASE**, **Title Caps**.

## Dimensions

Select the object or objects first, then choose from the **Tool** menu: **Dimension H…** (⌘H), **Dimension V…** (⌘K), **Diagonal Dimension**, **Angular Dimension**. At the **SET DIST** pointer, click where the dimension line should go. **Witness Lines** (ticked by default) switches the extension lines on or off.

With two objects selected, a dialog asks "Dimension from: Left/Top, Center, Right/Bottom of FIRST selected object, to: ... of SECOND selected object", or **Dimension First Object Only**.

A dimension is made of separate pieces: the dimension line, its text and two extension lines, all in the class Dimension. When you change the units, the text changes with them.

## Fills, lines and colours

**Fill menu:** **None** or one of the patterns. It applies to the selection **and stays set for everything drawn afterwards**.

**// menu:** **Set Thickness…** (Points, Mils or Millimeters), ready-made line weights, arrowheads for lines and dimensions, and dash patterns. Like fills, the choice stays set.

**Color menu:**

| Item | Meaning |
|---|---|
| Fill Foreground, Fill Background, Pen Foreground, Pen Background | Colour of the two inks of fills and lines: **Any Color** or the current one |
| Put Down Colors, Pick Up Colors | Apply the current colours to the selection; take them from it |
| Show Colors… | RGB values of the current colours, with **Name Color…** |
| Use Layer Colors | Draw in the colours set for each layer |
| Use B & W Only | Show in black and white |
| Add Named Color…, Delete Named Color… | A list of colour names (1 to 31 characters) |

## Symbols

A symbol is a stored drawing that you can place many times.

**Make one:** select the objects, **== > Create Symbol…**, enter a name (the default is "Symbol #1"), and choose the insertion point with the button **Object Center** or **Origin**. The objects **leave the drawing** and go into the drawing's symbol library.

**Place one:** double-click the **×** tool (or **== > Select Symbol…**), pick it in the "Symbols" dialog and click **Open**. Then every click on the drawing places a copy.

The dialog has a **Symbol Lib** pop-up, the list with small pictures, **Edit Symbol…**, **Edit Fields…**, **New Folder**, **Delete**, **Move…**, **Rename…**, **Open** and **Library**. There is no Close button: click an empty part of the list and then **Open** to leave without choosing. To file a symbol in a folder, select it, click **Move…**, open the folder and click OK.

**== > Symbol To Group** turns a placed symbol into an ordinary group. **== > Edit Item Fields…** edits the data fields carried by a placed symbol, for reports.

The template disks hold libraries: `MiscToolsA.Symb` is a drawing with 34 symbols (bathroom fittings, cupboards and others), and some start-up files define electronic symbols.

## Surfaces and areas

Use **Add Surface**, **Clip Surface** and **Intersect Surface** (Tool menu) to build shapes with holes and irregular outlines. Overlapping or self-intersecting polygons should be removed first; the program says so, and may ask "Split polygon to remove overlap?".

## Worksheets

Choose the **worksheet tool** (bottom of the palette) and drag a box. A sheet with columns A to C and rows 1 to 8 appears, open for entry, with an entry bar at the top. Type a value and press Return to move down. Formulas start with `=`: with 10 in A1 and 20 in A2, `=A1+A2` shows 30. `=SUM(A1..A2)` shows `#FAC?`.

The **§ menu**: **Open Spreadsheet**, **Close Spreadsheet** (the table stays on the drawing, without headings), **Paste Reference**, **Paste Function…**, **Number…** (General, Decimal, Scientific, Fractional, Dimension, Angle; decimal places, commas, header and trailer text), **Alignment…**, **Border…** (Top, Left, Bottom, Right), **Column Width…**, **Recalculate**.

The formulas can ask about the drawing with the same words as macros, such as `COUNT`, `AREA`, `PERIM`, `LENGTH`, `WIDTH`, `HEIGHT`, with criteria like `Object:'Selected'`.

## 3D

MiniCad+ gives 2D shapes a depth and lets you look at them from other directions. The 3D commands are in the **△** menu.

### Extrude, and why it seems to do nothing

Select a 2D shape and choose **△ > 3D Creation > Extrude**. **There is no dialog and nothing changes on screen**, because in the top (plan) view an extrusion looks like its outline. The depth it receives is the **width of the shape**: a shape 2" wide becomes 2" deep. With several shapes selected it makes **one** extrusion of them all, as deep as the whole group is wide. Each newly drawn shape leaves the earlier ones selected too, so click empty paper first if you want only one.

**Fill matters in 3D.** A circle filled with white renders as a closed disc and hides what is inside it. With **Fill > None** it is an open band.

Set the depth with **Edit > Reshape** (⌘R): "Reshape Extrusion" has **Height**, **Width** and **Depth**.

### Example

1. **File > New**. Double-click the rectangle tool: Height `1"`, Width `2"`, X `-1"`, Y `1/2"`, Return. Click the arrow. The rectangle stays selected.
2. **△ > 3D Creation > Extrude**.
3. **Edit > Reshape**, change **Depth** to `3"`, OK.
4. **△ > 3D View > Front**: the box appears as a wireframe, now as high as its depth.
5. **△ > 3D View > Rotate…**: in "3D Rotation" use the **−** and **+** buttons for X, Y and Z (15° a step) to turn the preview, then OK.
6. **△ > 3D Creation > Render**, tick **Hidden Surface** and **Hidden Lines**, OK: a filled picture.
7. **△ > 3D View > Top** returns to the plan. Parts of the rendered picture may stay on screen until it is redrawn.

### Commands

| Command | What it does |
|---|---|
| 3D View > Front, Back, Left, Right, Top, Bottom | Fixed views |
| 3D View > Rotate… | Turn the view by X, Y, Z with **Increment**, **Absolute** and **Set by Value** |
| 3D View > On Screen | Turn the view on the screen |
| 3D Objects > Rotate…, On Screen, Topple Forward, Topple Backward, Swing Right, Swing Left | Turn the selected object itself |
| 3D Creation > Extrude | Give a shape depth |
| 3D Creation > Sweep | Spin a shape round, see below |
| 3D Creation > Multiple Extrude | A solid through several outlines |
| 3D Creation > Convert To Mesh, Convert To 3D | Turn objects into meshes or 3D polygons |
| 3D Creation > Render | "Render selected objects as:" **Hidden Surface**, **Hidden Lines**, **Perspective** with a % |

The perspective percentage is a distance: 100% is the width of the object. A rendered picture stays on screen over later views until the screen is redrawn.

**Sweep** needs no dialog: it turns the selected shape right round its **left edge**, about an axis running up the page. A rectangle 1" wide and 2" high becomes a cylinder of 1" radius: a 2" square in plan and a circle in Front view. **Edit > Reshape** then shows "Reshape Swept Solid": **Height**, **Diameter**, **Connect Sides**, **Start Angle** (0°), **Arc Angle** (360°, may be more), **Segment Angle** (10°) and **Pitch** (for spirals).

**Multiple Extrude:** draw two or more outlines, select them all, and choose it. With no dialog, they are joined into one solid from the first outline to the next, seen at once in plan as lines between them. Two outlines spanning 4" in width gave a solid 4" deep.

Extruding something that is already an extrusion gives "No objects selected!".

## Macros and MiniPascal

MiniCad+ has its own language, MiniPascal. It is used three ways: **macros**, which appear in the **⌘** menu (empty until some are loaded); **start-up files**, which set up a drawing; and the **Text export**, which writes a whole drawing as a program that rebuilds it.

Macros and start-up files are plain text files, brought in with **File > Import… > Text**. A macro file is a `PROCEDURE` followed by `MENUITEM(name);`. To try it, save these lines as a plain text file, import it, and choose **Hello** in the ⌘ menu; it draws a rectangle from (0,1) to (2,0):

```
PROCEDURE Hello;
BEGIN
	Rect(0,1,2,0);
END;
MenuItem(Hello);
```

This one, from the template disk (Origin Setup), asks for a point and moves the origin:

```
Procedure Setup;
VAR
	x,y: REAL;
BEGIN
	PTDIALOG('Enter the Center Point','0','0',x,y);
	SETORIGIN(-x,-y);
END;
MENUITEM(SETUP);
```

The template disk's Macro Folder has AngleInfoTool, ColumnCopyTool, DoubleLineTool, OutlineTool (an offset outline, for walls), PolyByLineTool (a regular polygon from a line), ReportTool, RotateRevertTool, Origin Setup and Scale drawing, described in "Macro Info" beside it. A start-up file saved under the name **"MiniCad StartUp"** is used automatically.

### The text format

Importing a Text export into a new drawing rebuilds it, dimension and text included, with everything selected. An export looks like this (shortened). Lines end with carriage returns.

```
{Global Characteristics}
DrwSize(1,1);
Units(1,16);
GridLines(1/2");
PenGrid(1/16");
DoubLines(1/4");
SetOrigin(0',0');
Snap(TRUE,TRUE,TRUE);
OpenPoly;
{Layer Characteristics}
Layer('Untitled');
SetScale(1.00000e+0);
ShowLayer;
{Object Creation Code}
NameClass('None');
PenSize(1);
PenPat(2);
FillPat(1);
Rect(-2",1",2",-1");
Oval(-1/2",1/2",1/2",-1/2");
TextOrigin(-2",-1 1/2");
BeginText;
'PLATE 4 x 2'
EndText;
```

`Rect` and `Oval` take x1, y1 (top left), x2, y2 (bottom right). Lines are `MoveTo(x,y); LineTo(x,y);`. Distances are written with unit marks, angles as `#90° 0' 0"`. Colours are `FillFore(r,g,b)` and the like with values 0 to 65535. Symbol libraries are written as `BeginFolder; BeginSym('name'); BeginGroup; ... EndGroup; EndSym; EndFolder;`.

Coordinates are always measured from the default origin, the page centre, even after Set Origin. Every procedure that uses angle variables must itself call `AngleVar`. Holding **⌘-Option-Shift** while importing a text file writes an encrypted, read-only copy of it under a new name.

### Routine names

These names are in the program's table of routines:

- **Objects:** `Rect RRect Oval Arc Line LineTo Move MoveTo Poly Poly3D Locus BeginPoly AddPoint EndPoly OpenPoly ClosePoly Smooth BeginGroup EndGroup Group Ungroup Symbol SymLocus BeginSym EndSym BeginFolder EndFolder BeginXtrd EndXtrd BeginMXtrd EndMXtrd BeginSweep EndSweep BeginMesh EndMesh`
- **Text and dimensions:** `TextOrigin BeginText EndText TextFont TextSize TextFace TextFlip TextRotate TextSpace TextJust DimText DimArcText ArrowHead`
- **Setup:** `DrwSize Units SetUnits GridLines PenGrid DoubLines SetOrigin SetScale Snap Layer ShowLayer HideLayer GrayLayer CopyMode NameClass NameObject PenSize PenPat FillPat FillFore FillBack PenFore PenBack Relative Absolute AngleVar NoAngleVar`
- **Editing:** `SelectObj DSelectObj SelectAll DSelectAll DeleteObjs Duplicate MoveObjs Move3D MoveFront MoveBack Forward Backward FlipHor FlipVer Rotate Rotate3D Scale LckObjs UnLckObjs Redraw RedrawAll DoMenu`
- **Dialogs and files:** `AlrtDialog YNDialog StrDialog IntDialog RealDialog DistDialog AngDialog PtDialog SysBeep Write WriteLn Rewrite Close MenuItem ClrMenu`
- **Inquiry:** `Count Area Perim Length Height Width Angle XCenter YCenter LeftBound RightBound TopBound BotBound ObjectType CellValue CellString` and many `Get.../Set...` procedures such as `GetBBox`, `GetType`, `SetSelect`
- **Strings and maths:** `Num2Str Str2Num Concat Copy Delete Insert Pos Len Chr Ord Deg2Rad Rad2Deg ArcTan Sqrt Ln Exp Cos Sin Sqr Abs Round Trunc`

A mistake in a macro gives "A MiniPascal error has occurred. Refer to the file \"Error Output\" for a further explanation."

## Menus at a glance

| Menu | Items |
|---|---|
| Apple | About MiniCad+™ |
| File | New ⌘N, Open… ⌘O, Close ⌘W, Save ⌘S, Save as…, Revert, Import… (PICT, PICT as Picture, Text, MiniCad 3D), Export… (PICT, Text), Page Setup…, Print… ⌘P, Quit ⌘Q |
| Edit | Undo, Cut, Copy, Paste, Clear, Duplicate, Select All, Reshape, Smoothing |
| Tool | Dimension H…, Dimension V…, Diagonal, Angular, Witness Lines, Add/Clip/Intersect Surface, Convert to Lines/Polygons, Join, Trim, Fillet…, Intersect, Scale Objects… |
| == | Layers…, Set Layer, Gray/Show Other Layers, Group, Ungroup, Enter/Exit Group, Top Level, Assign Class, Name Object, Classes…, Create Symbol…, Select Symbol…, Symbol To Group, Edit Item Fields… |
| Text | Font, Size, Style, alignment, spacing, case |
| Page | Normal Scale, Fit To Window, Go to View, Save View…, Delete View…, Snap to Grid/Objects/Locus, Set Grid…, Set Origin, Scale…, Units…, Drawing Size…, Tablet, Thin Lines |
| △ | Rotate, Move…, Send, Align to Grid, Align Objects…, 3D View, 3D Objects, 3D Creation, Preferences…, Lock, Unlock |
| Color, Fill, // | As above |
| ⌘ | Loaded macros |
| § | Worksheet commands |

## Files, import and export

- MiniCad+ saves its own drawing files: file type **`CAD+`**, creator **`CADP`**. The drawing is in the data fork; a resource fork holds the fill patterns, so keep both forks when copying files off a Mac (MacBinary, for example).
- **File > Open…**, **Save**, **Save as…**, **Revert** (back to the last saved copy).
- **Close** and **Quit** ask "Save changes to …?" even straight after saving.
- Older MiniCad files are converted on opening ("Converting MiniCad file to new format").
- The file dialogs stay in the folder last used: after importing from another disk, **Save as…** offers that disk. Look at the folder name before saving.
- **Export > PICT** writes a standard Macintosh picture. **Export > Text** writes MiniPascal.
- **Import:** **PICT** (becomes MiniCad objects), **PICT as Picture** (one picture that looks exactly as made but cannot be edited as objects), **Text** (runs MiniPascal), **MiniCad 3D**.

## Printing

Choose a printer in the Macintosh **Chooser** first. **File > Page Setup…** sets the paper, and **File > Print…** (⌘P) prints. While printing, "Now printing page x of y" shows; ⌘-period cancels. **Set Grid…** decides whether grid lines print. With no printer chosen, **Print** gives "Printer Driver or Printer Resource File missing or corrupted. Prt Mgr error -43." and returns to the drawing. Save before using Page Setup: with no printer chosen it can leave the program hung with a blank window.

## Keys

| Key | Action |
|---|---|
| ⌘N ⌘O ⌘W ⌘S ⌘P ⌘Q | New, Open, Close, Save, Print, Quit |
| ⌘Z ⌘X ⌘C ⌘V ⌘D ⌘A ⌘R | Undo, Cut, Copy, Paste, Duplicate, Select All, Reshape |
| ⌘H ⌘K | Dimension horizontal, vertical |
| ⌘J ⌘T ⌘I | Join, Trim, Intersect |
| ⌘G ⌘U | Group, Ungroup |
| ⌘3 ⌘4 | Normal Scale, Fit To Window |
| ⌘5 ⌘6 ⌘7 ⌘8 ⌘9 | Snap to Grid, Objects, Locus; Set Grid; Set Origin |
| ⌘L | Rotate Left 90° |
| ⌘F ⌘B | Send To Front, To Back |
| ⌘- ⌘= | Align to Grid, Align Objects |
| Delete | Clear the selection |
| Option + Duplicate | Array dialog |
| ⌘ held while drawing or dragging | Snapping off; near a handle, Snap Drag |

## Messages

Some of the program's messages and what they are about:

| Message | Cause |
|---|---|
| No objects selected! | Select something first (also given when extruding an extrusion) |
| Too many objects selected! / Illegal object(s) selected. | The command does not take that selection |
| The selection is locked. | Use △ > Unlock |
| Two or more unlocked objects must be selected. | Surface, join and align commands |
| A rectangular bounding box must be selected! | The command needs a rectangle |
| Enter 'Normal Scale' to Edit Text! | Page > Normal Scale (⌘3) |
| The picture is too large to fit in the clipboard | Copy less, or export |
| Out Of Memory! / Very Low on Memory: Please Save and Quit | Save at once; give the program more memory in Get Info |
| Printer Driver or Printer Resource File missing or corrupted. Prt Mgr error -43. | No printer chosen: use the Chooser |
| This application is an invalid copy. | The program's copy protection; see Traps |

## Traps

- **Do not run the infected copy from the first disk** (see the top).
- **Do not switch off or crash the Mac with a drawing open.** The next start can say "This application is an invalid copy." Replace the program with a fresh copy from your disk.
- Extrude appears to do nothing: look at it from another view. Its depth starts equal to the shape's width.
- Undo covers only some commands. Save before arrays, surface operations and alignment.
- Fill patterns, line weights and classes stay set for later objects.
- A "Create ..." dialog left on Next Click places the object at your next click.
- An empty X or Y field in a Create dialog turns what you type into something like `00'`, and OK then does nothing. Select the whole field first (Tab into it) and type over it.
- Duplicate remembers its kind of array and its numbers from the last time. Look at all of them before OK. With the wrong centre or mode, the copies turn on the spot, one on top of the other.
- A drawing saved in a turned, rendered view opens in that view.
- Typing while no text is being entered and no dialog is open can send the view far from your drawing. Use Page > Fit To Window, or close without saving.
- Slow down when clicking polyline corners.
- A locked object refuses to move without telling you why.
- A first layer saved as Invisible is visible again after reopening.
- Page Setup with no printer chosen can hang the program.
