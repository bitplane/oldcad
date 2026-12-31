# Using ProCAD+ 1.08 evaluation copy (RISC OS)

[![A ball diamond](pictures/procad-plus.png)](https://youtu.be/GtanMRjYFm8)

ProCAD+ is a 2D drawing and drafting program for Acorn and other RISC OS computers, written by David Snell. It grew out of ProCAD, by the same author, first sold by Minerva Software. Its manual also mentions a Windows version, wProCAD+. This page covers version 1.08 as given out in the free evaluation archive `CADeval.arc` from the author's site (www.dsnell.co.uk).

There's a [film of drawing a ball diamond](https://youtu.be/GtanMRjYFm8) in it.

## What the evaluation copy will not do

- **It cannot save.** F3 (CAD file), Ctrl+F3 (Draw file), PDF file and DXF file all answer in a box titled "ProCAD+ Evaluation Copy": **"This function is not available from an evaluation copy."**, with the buttons "Buy full copy on-line" and "Continue". Click **Continue**. Expect the same for the other entries of Save > File. Whatever you draw is lost when the drawing is closed, so use this copy to look at drawings, to import files and to learn the program.
- Printing with no RISC OS printer driver loaded gives **"No current printer driver selected"** [Continue]. That is an ordinary RISC OS message, not the evaluation limit. What the evaluation copy does when a driver is loaded is not known.
- At every start it says **"This evaluation copy of ProCAD+ is limited in what it can do."** Click **Continue**.

## Running it today

- The program runs on RISC OS 5 in the RPCEmu emulator (tried with RPCEmu 0.9.5, screen 1024 x 768 in 16 million colours). The manual asks for RISC OS 3.1 or later, and at least 256 colours for a proper look.
- `CADeval.arc` is a Spark archive. Unpack it on RISC OS with an archiver that reads Spark files, or elsewhere with `nspark -x -T CADeval.arc`, which keeps the RISC OS file types. It gives a folder `CADdemo` holding `!ProCAD+`, `!Plotter+` (the plotter driver), `Samples`, `Docs`, `SymLib` (symbol libraries), `NTF`, `MonitorDef`, `Help` and `ReadMe`.
- RPCEmu needs a three-button mouse. Under RISC OS the buttons are called **Select** (left), **Menu** (middle) and **Adjust** (right).

## Starting, closing and quitting

1. Double-click Select on `!ProCAD+`. Click **Continue** in the evaluation box. An icon appears at the right of the icon bar.
2. Click Select on that icon for a new drawing, titled `<Untitled1>`. Each further click opens another new drawing. (Up to 16 drawings and 32 views; Shift-click gives a blank drawing that ignores any saved `Default` drawing.)
3. To open a drawing, double-click its file.

**Menu on the icon bar icon:** Info, Help, Remove drawing, Preferences..., Desktop, Quit.
- Info: version, date and licence number.
- Help: the manual and Quick Start pages, with a search box. They are HTML pages and need a web browser on the RISC OS machine. They are also plain files inside `!ProCAD+` (folders `Emanual` and `QS`).
- Remove drawing: lists the open drawings; choose one to close it.
- Desktop: saves a `BootCAD` file recording window positions, to be restored in a later session.

**Closing or quitting loses changed drawings without any question.** A `*` after the name in the title bar means unsaved changes, yet the close icon, Ctrl+F8 and Quit on the icon bar menu all act at once. The manual describes a warning; the evaluation copy gives none.

## The screen

- **Message bar** (top): shows prompts. While a drawing or editing action waits for you it changes colour and says what to click next.
- **Snap bar**: snap buttons, the coordinate mode buttons **Abs Rel Pol**, and at its right end the **coordinate box**, which follows the pointer and in which you can type positions.
- **Tool bar** (down the left side), from the top: Line, Curve, Rectangle, Polygon, Circle, Circular arc, Ellipse, Elliptical arc, Symbol, Text, Point, Dimension; then Area fill, Multi-copy, Fillet, Chamfer, Parallel, Geometric, Select; then the File Manager (green folder).
- Message bar, Snap bar and Tool bar together are the **Toolbox**. Ctrl+F1 turns it on and off; Ctrl+T brings it back if it has gone astray.
- **Status bar** (top of each drawing window): current tool, snap, pen ("Pen 1"), line type or font, layer ("0 Layer 0"), text class ("0 Class 0"). Select on the tool icon swaps between Select and the last tool; on the snap icon it switches snaps off and on; Select or Adjust on pen, type, layer or class steps forward or back; Menu opens the matching menu or box.
- The drawing is a sheet of paper, A4 landscape to begin with, measured in millimetres from its **bottom left corner**.

## Mouse and keys while drawing

- **Select** on a tool bar icon chooses the tool, with the settings last used. **Adjust** on it opens the tool's dialogue box (Point and Select have none).
- **Select** on the drawing gives the next point the tool asks for.
- **Adjust** on the drawing steps back one point, or gives up the action. **Escape** abandons it.
- **Menu** on the drawing opens the main menu. Shift+Menu goes straight to the Zoom menu; Ctrl+Menu to the User menu, if there is one.
- In a dialogue box press **OK** after changing settings; an altered box is not in force until you do. The pin icon keeps a box open. Adjust on a number field steps its value; Ctrl+U empties a field.

## Your first drawing

1. Start ProCAD+ as above and click Select on its icon bar icon. Press **Ctrl+Q** once to zoom out.
2. **Rectangle.** Click the Rectangle icon (third on the tool bar). Click in the coordinate box at the right end of the Snap bar, press Ctrl+U to empty it, type `20,20` and press Return. Press Ctrl+U, type `80,60`, press Return. A 60 x 40 mm rectangle appears.
3. **Circle.** Click the Circle icon (fifth). In the same box enter `130,40` (the centre), then `150,40` (a point on the circle).
4. **Line.** Click the Line icon (top). Click Select somewhere above the rectangle, move to where the line is to end and **double-click** there.
5. **Dimension.** Click the Dimension icon (twelfth). The first time, the Dimension box opens: click its **OK** (or move it aside and leave it). In the coordinate box enter `20,20`, then `80,20`, then `50,10` (where the dimension goes). A small box at the top right of the screen asks for the dimension text and holds the measured length, 60: click its **OK**.
6. **Hatch the circle.** Click the Select icon (the arrow near the bottom of the tool bar), click Select on the circle itself, then press **Ctrl+Shift+F6** (Area fill).
7. **Saving** is refused: F3 brings up the evaluation box. Click Continue.
8. **Quit:** Menu over the ProCAD+ icon on the icon bar, then Quit.

## Entering positions

- Click in the coordinate box, type, press Return. The value is used for the point the Message bar is asking for. It keeps the caret while you click on the drawing. Ctrl+Y moves the caret between the box and the drawing.
- A plain pair such as `135.72, -23.5` is read in the current mode and units. Start it with **A** for absolute (from the grid origin), **R** for relative (from the last point) or **P** for polar (distance, angle): `A 10, 3in`, `R -12.7mm,-2cm`, `P 35/2, 270`. Units and sums are allowed.
- The **Home** key gives the position of the last item drawn. **Ctrl+@** asks for two positions and uses the point half way between. Holding left Ctrl+Alt while rubber-banding keeps the pointer vertical, right Ctrl+Alt horizontal.

## Snaps

Snaps pull the cross-hairs on to exact positions. Select on a Snap bar button chooses that snap alone; Adjust adds or removes it, so several can be on. The same list is in main menu > Snap. Buttons in order: **X** and **Y** projection, **Off**, **Grid point**, **Orthogonal**, **End**, **Mid**, **Bend**, **Object**, **Centre**, **Quadrant**, **Point**, **Perpendicular**, **Tangent**, **Intercept**, **Reference point**. The status bar shows the snap in use. A new drawing has Off.

### Drawing with a snap
1. **Adjust** on the Line icon, tick **Two point**, **OK**. Each line now ends at its second point.
2. Click the snap button, then click near the first place on the drawing, then near the second. A click a few millimetres out is pulled on to the exact position (with the whole sheet on screen).
3. To check: choose the Select tool, click the line, press **Ctrl+I**: Item Info gives Start point, End point, Total length and angle.

**If the snap finds nothing, the point goes exactly where you clicked, with no message.** Check anything that matters.

| Snap | Clicked near | Exact result seen |
|---|---|---|
| End | the end of one line, then of another | joins the two ends |
| Mid | the middle of a line, then of a rectangle's side | joins the two middles |
| Centre | a circle's centre, then a rectangle's centre | joins the two centres |
| Quadrant | top, then right side, of a circle of radius 20mm | a 28.28mm line from top to right |
| Tangent | from a typed point 240,130, the left side of a circle (centre 240,60, radius 20) | ends at 220.84, 65.73, touching the circle |
| Perpendicular | from a typed point 70,130, a level line at height 160, close to 70,160 | ends at 70,160, at 90 degrees |
| Intercept | where two lines cross at 140,40 | starts at 140.00, 40.00 |
| Grid point | two places, with the grid shown (**F1**) | 250,130 to 280,110 |

For **Perpendicular** click close to where the foot will be: a click 14mm along the line from the foot did not snap, and near another line it can take that one.

What the others do, and more about these:
- **Orthogonal**: from the previous point, horizontal, vertical or 45 degrees (30/150 on an isometric grid). The Snap menu can set one fixed angle.
- **End**: ends of lines, curves, arcs; start of closed shapes. **Bend**: corners of lines, rectangles, polygons. Turn on both to catch every corner.
- **Mid**: also curves, arcs, circles. A menu field "Divisions" gives thirds, fifths and so on.
- **Object**: anywhere on an item (menu field "Step" gives fixed steps).
- **Centre**: also arcs, ellipses, fillets, polygons, reference points of symbols. Menu field "Radial" snaps at a set distance from a clicked centre.
- **Quadrant** divisions are settable. **Point**: Point items. **Reference point**: any item's reference point.
- **X / Y projection**: line up with a snap position elsewhere, vertically or horizontally. Holding Alt does the same while held.
- Ctrl held down suspends snaps; Ctrl+S swaps back to the previous snap choice. Snaps do not find area fills or the line you are still drawing.

## Drawing tools

Adjust on a tool's icon opens its box; set it, press OK, then work on the drawing. The options named here are in the boxes; how each behaves beyond the basic click order is.

- **Line.** Click each point; double-click Select on the last one. (The manual also gives the Insert key; in RPCEmu it did not end the line.) Options: **Angle** and **Along** (with a fixed length), **Two point** (the second point ends the line, clicked or typed in the coordinate box; the handiest way to type lines), **Free-hand** (drag), **Closed**. A fixed-length line with Angle off takes a second click for direction; Along shifts the start point by that distance along the line. Adjust steps back a point.
- **Curve.** As Line, through the points clicked, as a smooth Bezier curve. **Three point** ends after the third click; also Free-hand, Closed.
- **Rectangle.** By default click two opposite corners. Modes: **Two vertices**, **Cen. Vertex**, **Cen. Wd. Ht.**, **L.L. Wd. Ht.** (lower left corner, width, height), **Three points** (two for a side, one for the other size), **Parallelogram** (three corners). Fields Wd (10mm), Ht (5mm), rotation angle, and **Isometric** with a choice of view. A rectangle is stored as a closed line.
- **Polygon.** By default centre, then a corner; six sides (typed 150,50 then 170,50: a hexagon of radius 20 with a corner to the right). Modes: **Cen Vertex**, **Cen Edge** (middle of a side), **Two Vertices**, **Cen Out Rad**, **Cen In Rad**, **Cen Side** (side length); number of sides at the bottom.
- **Circle.** By default centre, then a point on the circle. Modes: **Centre Point**, **Three Point**, **Two Point** (ends of a diameter), **Cen. Radius**, **Radius 2Tan** (click two lines, circles or arcs to touch).
- **Circular arc.** By default three clicks: start, middle, end. Modes: St. Mid End, **St. End Mid**, **Centre 2Pt**, **Cen Rad 2Pt**, **Cen Rad Ang**, **Radius 2Tan**. Where the direction is not fixed by the points, arcs run anticlockwise.
- **Ellipse.** By default centre, end of an axis, then any point on the ellipse. Modes: **Centre Ax Pt**, **Ax1 Ax2 Pt** (both ends of an axis, then a point), **Rad Cen Ax** (two radii in the box, centre, axis direction), **Rad Cen** (axis angle in the box), **Isom. Circle** (isometric circles at 0, 60 or 120 degrees).
- **Elliptical arc.** By default four points: centre, end of an axis, start of the arc, end of the arc; it runs anticlockwise. Centre 240,50, axis end 270,50, start 240,70, end 210,50 gives the upper left quarter of an ellipse 60 wide and 40 high. Modes: **Cen Ax St En**, **Ax1 Ax2 Pt** (gives half an ellipse), **Rad Cen St En**, **Rad Cen** (start and end angles in the box).
- **Symbol.** Places a ready-made part. A new drawing has none; load some first (see Symbols). Box: list of symbols with preview, **Delete**, **X** and **Y scale** (negative mirrors), **Angle**, **Scale lines**, and four ways of placing: **Ang** (scale and angle from the box), **2pt** (two clicks give the angle), **2pt\*X** (angle and X scale), **2pt\*XY** (angle and both), **Shape** (drag the real outline).
- **Text.** The first time you choose it the box opens. Type the words, set options, OK, then click where it goes. Options: **Use** (leave on "User text"), Left/Mid/Right/Centre, **Offset**, **2pt align**, **Symbol align**, **At Points**, Width and Height (3mm), Angle, **Line spacing**, **Italics** angle (90 is upright), **Enumerate** from/step/qty, **Font** (starts as "Plain"), **Kern**.
  - `|` in the text starts a new line (255 characters, 32 lines). "Use" can instead insert the date, time, file name, creation or revision date, revision number, creator, drawing number or title, layer or class, and keeps them up to date. **Enumerate** counts: put `?` where the number, letter, Roman numeral, day or month goes. **At Points** places texts (or the lines of a dropped text file, a simple mail merge) on Points in the order they were made. Ctrl+S changes the case of letters in the field.
- **Point.** Click to place a small cross. Points help construction and are never printed. No box.
- **Dimension.** See Dimensions.
- **Pens.** Each tool keeps its own pen: choose the tool first, then the pen.
- **Area fill.** Fills a **selected** closed shape: select it first (click its outline), then press Ctrl+Shift+F6, or press **Fill** in the box. Clicking inside a shape with the tool fills nothing. The default is a 45 degree hatch. The box lists Hatch, Cross hatch, Solid fill, Dot fill, Brickwork, Tile or Mesh, Double Rule and more, with **Angle**, **Size 1** (spacing, 5mm), Size 2, Save, `?`, OK and Fill. The shape must be closed and not cross itself; inner closed shapes selected with it are left as holes. Break lines at corners, or trace the outline, if a fill fails. A fill is an item of its own; ungroup it to remove single lines. "Current symbol" fills with the chosen symbol; "Approximate toolpath" joins hatch lines into a cutter path.
- **Multi-copy.** **Select the item first**, then choose Multi-copy. It takes one item only ("This operation requires one item to be selected"): group an outline and its fill with F4 first. In a circular copy the quantity includes the one at the start point. Its box has **Linear** (click or type the two ends of a line), **Circular** (click centre, then start), **Object centre** (turn about its own reference point), **Follow item** (along a line, arc or curve), **Break text**, **Qty** (6), **Angle** (30), **Spacing** (5mm), **Tracking**, **Keep upright**, **Clockwise**, **In situ**. Linear with Qty 6 and Spacing off, from 60,130 to 120,130, puts six copies 12mm apart, the first on the start point and the last on the end point; the original stays where it was. The other modes and settings; In situ counts the original as the first copy.
- **Fillet.** **Adjust** on the icon opens the box: **Radius** (5.00mm to begin with) and **Break points** (ticked). Set it, then **Select** on the icon; the Message bar says **"Select first item."** Click Select on the first line, then on the second. It works on two separate lines that do not touch (the arc goes where their extensions would meet; lines that stop short are not lengthened), on two sides of one rectangle, and on two crossing lines, where the two clicks pick the corner. With Break points on, the items are broken where the arc touches them: a line starting at the crossing point's left and ending 40mm to its right is left with a piece that starts 5mm from the crossing, and a 60 x 40 rectangle filleted at one corner becomes one open line of 190mm with the arc beside it. The cut-off ends of crossing lines stay as separate pieces; delete them. A 5mm arc is very small with the whole sheet on screen, so zoom in before deciding nothing happened. Also joins circles and arcs. To round every corner of a line use Style > Style type > Fillet.
- **Chamfer.** The box has **Length 1** and **Length 2** (each with a tick box, 5.00mm) and **Trim** (off). Press **OK**; at **"Select first line."** click one line, then the other. On a corner of a rectangle, with Trim off, a short line is added across the corner and the sides are left as they were. With a length unticked, the click position is used for it. **Trim** makes the two lines meet the chamfer cleanly, lengthening or shortening them.
- **Parallel.** Click the item, then click the side for the copy; the new line runs through the second click. With **Fixed dist.** on it is made at the distance in the box. Works on lines, circles, ellipses, arcs, curves.
- **Geometric.** Draws one construction line: **Extension** (of a line, or at 90 degrees to it), **Normal**, **Perpendicular**, **Tangent**, **Co-tangent** (touching two arcs), **Ang. bisector**; with Angle and Fixed length fields.

## Selecting and editing

### Selecting
Choose the Select tool. Click on the drawn line of an item (not inside it). Selected items get a dotted red box and a small red cross at the **reference point**: the start of a line or arc, the first corner of a rectangle, the centre of a circle. The Message bar names the item, for a circle with its size (**"CIRCLE radius 20.00mm"**).
- **Select** click: only that item (repeat to step through items lying on each other). **Adjust** click: adds or removes it.
- Drag a rectangle round items; with Ctrl, items partly inside count too. Ctrl+Alt+Select on a selected item deletes just that one.
- **F5** selects all. **Ctrl+Z** clears the selection. **Ctrl+I** opens **Item Info.**, the program's way of checking what you drew. It counts what is selected by type (rectangles count as LINE, circles as ARC) with total length and area, or gives a group's reference point and size. For one line it lists Item type, Vectors, Total length, Start point, End point, Angle of 1st vector, Layer and Pen. It follows the selection while open.

### Changing what is selected
Also in main menu > Select: Select all, Clear, Copy, Move, Delete, Break, Cut out, Area fill, Transform, Extend, Justify, Join, Text class, Level, Bounding box, Group, Ungroup, Convert. With nothing selected all but Select all are grey. Entries with an arrow (Cut out, Transform, Extend among them) need the pointer moved over the arrow to open the next menu.

| To | Do |
|---|---|
| Copy | **F7**, then click where the copy's reference point goes. With several items: click a base point, then its new place. |
| Move | **Shift+F7**, then as for Copy. Or drag one item with Select; drag with Adjust copies it; arrow keys nudge during a drag, Ctrl+arrows move a whole selection. |
| Delete | **Shift+F8** |
| Undo / Redo | **F8** / **F9** |
| Mirror | **Ctrl+Shift+F9** (Reflect), then give two points of the mirror line, clicked or typed. A mirrored copy is made and the original stays. |
| Rotate | **Ctrl+P** (Pivot, one item): click a direction from the reference point, then the new direction. |
| Break | **Ctrl+F7**, then click the break point. The two parts can be selected separately. |
| Group | **F4**, then click the group's reference point. Shift+F4 ungroups. |

#### Trim (Cut out)
1. With the Select tool, click the item that is to do the cutting (not the one to be cut).
2. Menu > **Select** > **Cut out** > **Cut out**. A box says how many breaks were made, for example **"1 break created."** Click **Continue**.
3. Press Ctrl+Z, click the piece you do not want, press **Shift+F8**.

A line from 180 to 260mm crossed at 220 by the cutting line is left, after deleting one side, as two exact halves of 40mm. In the Cut out menu **Crop to rect.** is grey while a line is selected. The key **Ctrl+K** shown in the menu did nothing in RPCEmu; use the menu.

#### Extend
1. Click the line with the Select tool.
2. Menu > **Select** > **Extend**: a small field **By** opens. Type the length, for example `10`, and press Return.
3. The Message bar says **"Select point on end to extend."** Click near the end that is to grow.

A line from 120,100 to 180,100 extended by 10 at its right end runs to 190,100 (length 70mm).

#### Scale (Magnify)
Select the item, then Menu > **Select** > **Transform** > **Magnify**. The field already holds **1.0** with the caret after it: **press Ctrl+U first**, then type the factor and Return. Typing `2` without emptying it gives 1.02. The item is scaled about its reference point (a line keeps its start point; with factor 2 a 70mm line becomes 140mm). The Transform menu holds Rotate, Pivot, Magnify, X scale, Y scale, Line scale, Stretch and Stretch lock. After **F8** (undo), check which item is selected before the next command: it can be a different one.

The manual and menus also give Ctrl+C (copy), Ctrl+V (move), Ctrl+X (delete), Ctrl+B (break) and Ctrl+G. In RPCEmu **Ctrl+C and Ctrl+V did nothing**: use F7 and Shift+F7.

All the rest of the Select menu:
- **Select all > By**, **Clear > By**: add or remove by properties such as colour; **Invert**; "Within groups" looks inside groups.
- **Copy**: Single (to typed coordinates), Multiple, Repeat single (several copies, or a spacing and number), **Extrude** (Ctrl+_: copy and join the corners), **Reflect**, **To layer** (copy in place on another layer), **Isometric group** (four isometric projections of a group), **Shear/Rotate group**.
- **Move**: Single, Multiple, **Move to grid**, **Reverse ends** (drawing direction, for cutting machines), **Square up** (straighten nearly level or upright lines), **To layer**.
- **Break**: Once, Repeat (until Adjust or Escape), Two point (removes the piece between, Ctrl+]).
- **Cut out**: see Trim above. Works with several cutting items on lines, curves and arcs. **Crop to rectangle** cuts away everything outside one selected rectangle and cannot be undone.
- **Transform**: Rotate (each item about its reference point), Pivot, Magnify, X scale, Y scale (negative mirrors), Line scale, Stretch, Stretch lock.
- **Extend** (see above): a minus length shortens; `A` and an angle for arcs; with 0 a second click sets the length.
- **Justify**: line items up by edges or reference points. **Join** (Ctrl+J): close one line, join two, or join many whose ends are within 1mm; same colour, type and layer.
- **Level**: Front, Back and between (drawing and printing order). **Text class**: move texts to a class. **Bounding box**: draw a rectangle round each item.
- **Convert** (cannot be undone): Line fillets to Group, Line to Curve, Parallel to Group, Area fill to Group, Text to Group (outlines), Curve to Line, Arc to Curve, Symbol to Group, **Group to Symbol** (Add, Insert, Replace).

### Editing one item
Select one ungrouped item and use main menu > Edit (Ctrl+E or Ctrl+F6), or Adjust-click it when a drawing tool is active. The Message bar turns light blue and `#` is added to the title. Lines and curves show blue squares at each point: drag them; Menu > Edit offers Insert point (Insert key), Delete point (Delete), Close, Open, and for curves Straighten (Ctrl+Insert) and Tangent lock (Shift+Insert), with orange handles for the shape. Other items open their tool box: change it and press OK. Ctrl+Adjust edits a rectangle or polygon as a line.

## Dimensions

### An ordinary (linear) dimension
Choose the Dimension tool. Click or type the first point, the second point, then where the dimension line goes. The Message bar says **"Enter dimension text."** and a box **"Dimension text"** at the top right holds the measured value: change it if wanted and click **OK**. Type the points or use End and Bend snaps to measure exactly.

### Choosing the type
Open the box with **Adjust** on the icon. Each **Select** click on the **Type** picture steps to the next of 13 types (after the 13th comes the 1st); the **OK** button turns yellow. Press **OK**.

| Type (in stepping order) | Points to give |
|---|---|
| 1. Linear, text above the line (start setting) | first, second, position |
| 2. Linear, text in a break in the line | the same |
| 3. Linear, arrows outside | the same |
| 4. Linear, arrows outside, text to one side | the same |
| 5. Angle, arrows inside | vertex, two points taken anticlockwise, position |
| 6. Angle, arrows outside | the same |
| 7. Radius, arrow from the centre ("R20") | centre, point on the arc, double-click for the label |
| 8. Diameter across the circle ("ø40") | the same |
| 9. Radius, arrow from outside | the same |
| 10. Diameter, arrows from outside | the same |
| 11. Label | point the arrow touches, double-click for the text |
| 12. Tolerance (boxed text) | the same |
| 13. Datum (triangle and boxed letter) | the same |

For types 7 to 13 the text box opens right under the pointer where you double-clicked. Single clicks before the double-click bend the leader; `|` divides the boxes of tolerances and datums. In RPCEmu the host's `|` key may type `~`, which gives one undivided box, so look at the field before OK.

### The box
**Type**, **Direction** (linear types only), **Angle**, **Decimal places** (0 to begin with), **Units**, **Text dialogue** (untick to skip the question; it stays on for types 11 to 13), **Use symbols / Pick** (other arrow shapes), **Fixed spacing**, **Horizontal text**, **Boxed text**, **Centre mark** (angle, radius, diameter), **Leader 1**, **Leader 2**, **Save**. Entries that do not apply to the type are grey.
 **Direction**: Horizontal/Vertical (chosen from your points; the start-up setting), Horizontal, Vertical, Given angle, Two point align, and isometric or oblique at 30 or 45 degrees. In the text, `\` puts what follows as a small upper line, for tolerances (`50-0.2\+0.1`). Text size (3mm), font, layer, spacing (6mm) and leader gap (1mm) are set in Preferences. A dimension is a group (the status bar says "Group" when one is selected).

## Changing a text

1. With the Select tool click on the text. The Message bar describes it: **"TEXT 3.00mm high, 3.00mm wide, angle 0.0°"**.
2. Press **Ctrl+E**. The Text box opens, titled **"Text #"**, holding the words and settings of that text.
3. Change the words (click the field; Ctrl+U empties it), **Width**, **Height** (Ctrl+U, then the new figure), justification and so on. Press **OK**.

A 3mm "Hello" changed this way became "World", 6mm wide characters 8mm high, in the same place.

## Layers and text classes

**Ctrl+L**, main menu > Layers..., or Menu on the layer on the status bar opens **"Layers for <name>"**: columns No., Name, **Vis** (shown), **Sel** (can be selected), **Col** (has a colour), **Sty** (remembers style), **Tool** (remembers tool); two All buttons, `?` (find), the current layer's number and name, Cancel, OK. A new drawing has only "0 Layer 0".

**Menu** over a layer in this box opens a menu headed with its name: **Colour**, **Styles**, **Tool**, **Delete** (grey for layer 0), **Create**, **Create to**, **List file**.
 Up to 256 layers with names up to 23 characters. Click a layer to make it current; new work goes there. Delete offers to move a layer's items to layer 0. To rename, edit the name field and press Return. Ctrl-click on Vis shows only that layer. Layer 0 cannot be deleted or renumbered. Misc > View colours > User layer shows layer colours. **Text classes...** works the same way for text only, without colours; classes are also used by reports.

## Style: pens, lines, text

Main menu > Style: **Pen**, **Style type**, **From selection**, **To selection**, **Reset style**, **Save style**. A style set with items selected is applied to them; otherwise to what you draw next.
**To change what is already drawn:** select it with the Select tool, then choose from Style. **Pen** opens a list in the pen colours, Pen 1 to Pen 23 and Self (grey for an ordinary item); click one and the selected item changes colour at once. While it stays selected the status bar shows its pen; after Ctrl+Z the status bar shows the pen for new work again (unchanged). **Style type** lists Line type, Line width, Arrows, Fillet, then Font, Text size, Text height, Line spacing, Rotate angle, Italic angle, Justify, Kern, With layers; entries that do not apply to the selection are grey (with a circle selected only Line type and Arrows can be chosen).

The rest of this section is.
- **Pen**: 23 colours (and "Self" for symbols in their own colours). Misc > Colours... redefines them.
- **Style type, lines**: Line type (standard patterns, thick, parallel and dashed parallel with a width, **None**, **Fill** for solid colour, **!Draw** styles with width, line and fill colour, joins, caps and an overlay line); Line width; **Arrows** at either end (length set by Misc > Arrow head, 4mm); **Fillet** radius for all bends of a line.
- **Style type, text**: Font (Plain, Roman, Bold, Gothic, Barcode CODE39, or up to 32 RISC OS fonts; missing fonts show as Trinity.Medium), Text size, Text height, Line spacing, Rotate angle, Italic angle (45 to 135), Justify (Left, Middle, Right, Centre), Kern, With layers (symbols).
- **From selection** takes a selected item's style; **To selection** gives the current style to the selection; **Save style** writes a CSV file (not in the evaluation copy).

## Zoom and views

- **Ctrl+Q** zooms out, **Ctrl+W** in, **Ctrl+D** 1:1, **Ctrl+R** previous view. The window's toggle-size icon (top right) cannot make the window bigger than the sheet at the present zoom: after Ctrl+Q, press Ctrl+D first, then toggle, to fill the screen.
- **Shift-drag** zooms to a rectangle; Shift+Select toggles 1:1 and whole drawing; Shift+Adjust zooms out by 2. Maximum 32:1.
- **Zoom menu** (Shift+Menu): Scale view (box with ratio and preset buttons, **Zoom lock**), New view, Last view, To view, Store view (up to 8 named views kept in the file), Selection (Ctrl+Tab), All selected (Ctrl+Shift+F8), View layers, Layer order, Tile views (Ctrl+Shift+F4), Auto pan (Tab; Shift+Tab once).
- **Misc > New view** (Ctrl+N): Overview, Detail, Split horizontally or vertically, Horizontal or Vertical strip.

## The main menu

Menu over a drawing: **Misc.**, **Save** (F3), **Style**, **Select** (F6), **Edit** (grey until one item is selected), **Layers...**, **Text classes...**, **Zoom**, **Grid**, **Prompts**, **Tool**, **Snap**, **Find & replace**, **User menu** (grey unless you make one), **Function box...**

### Misc.
Entries: Info, File, Colours..., View colours, New view, Paper size, Page position, Arrow head, Drawing scale, Length units, Angle units, Date format, Purge, Function, Print (Print key), Plot (Ctrl+Print), Undo (F8), Redo (F9). What they do, other than Print and Undo, is:
- **Info**: version and licence number.
- **File**: name, size, number of items and symbols, created and revised dates, revision number, **Creator** (15 characters), **Drg. number** (15), **Drg. title** (47), library file switch, PDF and DXF library switches.
- **Colours...**: the 23 pens and the screen colours (background, grid, construction, selection, edit, print and plot limits, off page). **View colours**: Pen, User layer, Auto layer, Monochrome.
- **Paper size**: A0 to A5, non-standard, Portrait or Landscape, show printer or plotter limits. Changing it does not alter the drawing.
- **Page position**: Relocate LL (drawing to the lower left corner) or Fit to page (also scales), with an optional border `X,Y`.
- **Drawing scale**: defines User Units: name (default `uu`), decimal places, and scale factor in mm of paper per unit (e.g. `12*25.4` for feet at full size, 0.01 for millimetres at 1:100).
- **Length units**: mm (default), cm, inches, User units. **Angle units**: decimal degrees, degrees-minutes-seconds, grads, radians, surveyor's, compass. **Date format** for automatic dates. Units are saved with the drawing.
- **Purge**: unused symbols, dead symbols (grey 10mm squares whose definition is missing), unused layers, unused classes, or all. Cannot be undone.
- **Function**: run a function by number (list in the manual, appendix D, and in `Docs/FuncNos`).

### Grid
Show (F1), On top, Auto adjust, Cm, Inch, Cm (y only), Inch (y only), Rectangular, Isometric, Oblique, Origin. Cm and Inch offer standard and custom spacings; Isometric has lines at 30, 90 and 150 degrees and Oblique at 45, 90, 135, with matching extra cross-hairs. Origin: Reset (Shift+F5), Set by pointer (Ctrl+F5), Enter (coordinates from the paper's lower left), Show.

### Prompts
Toolbox (Ctrl+F1), Status bar, Rulers, Item info. (Ctrl+I), Extension lines, Points, Construction lines, Sprites, Bitmaps, JPEGs, Enhanced Meta Files, GIFs, Animate GIFs, Recover toolboxes (Ctrl+T), Coord. focus swap (Ctrl+Y), No scroll, Fast display. These only change what is on screen. Extension lines show the construction of filleted and parallel lines; Construction lines are drawn through Points; Fast display shows text as boxes and hides fills. Longitude & Latitude is for drawings made by ProOSM+.

### Tool and Snap
The same tools and snaps as the bars. Snap also has writable Absolute, Relative and Polar entries, and **Snap to Self**.

### Find & replace
Text... (Ctrl+F4), Symbol..., Text find only..., Symbol find only.... Fields Find and Replace with; Go (F1), Stop (F2), Find next (F3), Replace (F4), Last replace (F5), Replace all (F6), pointer to item (F7), Undo (F8), Redo (F9), Count (F10); switches Case sensitive, Wildcard (`?` any character, `#` digit, `@` letter, `*` any run), Selection, Groups, Zoom. The "find only" forms also search hidden layers and list results in Item Info.

### User menu and Function box
Files you write in `!ProCAD+`: a user menu of up to 32 lines; **FuncBox** (also Alt+Menu), up to 96 buttons with up to eight combinations of Shift, Ctrl, Alt, one line each as `number, "name", function, ... / message`, sprites in `KeySprites`.

## Symbols, groups and the File Manager

- To make a symbol: group the items (F4), select the group, then Select > Convert > Group to Symbol. The group's reference point becomes the symbol's. It then appears in the Symbol tool; rename it there and press Return. Replace swaps every placed copy. Symbols can be nested.
- **File Manager** (green folder button at the foot of the tool bar): a window titled **"ProCAD+ File Manager"** with a folder list, a file list, a preview pane, a row of buttons, a **Symbols** switch, "Selected 0" and `?`. It is empty until folders are set up. Adjust on the icon bar icon opens it too. Without **Symbols** on, it lists folders of drawings with previews, with buttons for your Drawings and Blanks folders (Menu > Save directory as); Ctrl or Shift+Select opens a drawing; Menu has rename, delete, print, plot, new directory. With **Symbols** on it lists symbol files; select symbols and drag them into a drawing. Ready-made libraries are in `SymLib`.
- **Reports**: drop a text file that starts with `{` on a drawing and a filled-in report is offered for saving. Header lines like `{0}=COUNT("Doorway")`, then the text with `{0}` where the value goes (functions in manual appendix E).

## Files

### Opening and importing

Double-click a CADfile (type &C33) to open it, or drag a file from a Filer window onto a drawing window. Older files are converted as they load, with **"Your drawing file has just been upgraded. Please save the new version."** [Continue]; the drawing is then marked as changed.

**The maker's samples** in `CADdemo/Samples` show what the program can do: among them BandStand (a bandstand elevation, marked AED Limited), Chainset, Kingpin and SmallBlock (marked Highpath Engineering) and KeyStrip (a function key strip).

**DXF** (type &DEA):
1. Open a new, blank drawing with the paper size you want.
2. Drag the DXF file into it. A drawing that has anything in it answers **"DXF and DWG files may only be loaded into a blank drawing, with no symbols, that has been set to the required paper size."** [Continue].
3. A box **"Input scale factor"** appears (default 1). Click OK. The drawing takes the file's name, and text class 0 becomes "TEXT" if the file holds text.

What arrives:
- From a DXF of release 12: LINE, CIRCLE, ARC and TEXT all appear. In a file with no table section, layer names on the items did not become layers (everything on layer 0).
- From a newer DXF (AC1015): LINE, ELLIPSE and MTEXT appear. **A closed LWPOLYLINE comes in open** (one side missing) and **a SPLINE is left out**, with no message. Check newer DXF files against another viewer.

**Draw files** (type &AFF): drag into a drawing. Lines, curves (a circle made of Bezier curves), colours and filled shapes arrive; system font text is redrawn in ProCAD+'s plain font. Preferences control how Draw line styles are read; with styles on, holes in filled shapes may be filled.

**Other kinds:** squashed CADfiles; files from CADet and the original ProCAD; binary DXF; DWG (type &0F9, into blank drawings); IGES (lines, arcs, points, text, symbols, solid polygons only); Vector (&C56) and DrawPlus files and Vector libraries; Sprite, JPEG, GIF, BMP pictures (dropped where you let go); Ordnance Survey NTF; Gerber and drill files; **CSV** (&DFE) commands; **Text** (as words if the Text tool is active or the preference is set, otherwise as CSV). PC files of type DOS work if the name ends in `/dxf`, `/dwg` and so on. Dragging one drawing into another merges them, lower left corners together unless "Merge at pointer" is set.

### CSV drawing files
One `X,Y` pair per line, optionally followed by a letter: **L** start a line, **C** a curve, **A** arc or circle (radius, start angle, end angle, minor radius, axis angle), **P** Point, **S** symbol (angle, name), **T** text to the end of the line, **Z** new origin. Lines starting `%%` change settings, such as `%%Pn` pen, `%%Ln` layer, `%%Hn` text height, `%%Fn` font, `%%Jn` justification, `%%Tn,w` line type, `%%Rn` fillet radius.

### Saving
**The evaluation copy refuses these** (see the top of this page). Save menu: **File**, **Selection**, **Symbols only**, **Colours**, **DXF O/P scale**. Save > File: **CAD file** (F3), **Draw file** (Ctrl+F3), **PDF file**, **DXF file**, **Binary DXF file**, **Symbol CSV**, **Text file**, **Extd. Gerber**, **Drill only (1)**, **Drill & rout (2)**.
In the full version, Selection can also write Sprite, Bitmap, JPEG, GIF and CNC path CSV files; Colours writes palette files. A drawing saved as `Default` inside `!ProCAD+` is what each new drawing starts as. Auto Save, a save folder and squashing are set in Preferences. The PDF output is version 1.3; only JPEG pictures go into it. CADet and ProCAD cannot read ProCAD+ files.

## Printing and plotting
 Load a RISC OS printer driver, then Misc > Print (Print key; Shift+Print prints one copy at once). The box has Copies, Monochrome, Screen colours or Printer palette, Scale to fit (off prints 1:1), Print sprites, Background. Hidden layers and classes, grid, Points and construction lines are not printed. Without a driver: "No current printer driver selected".

**Plotting** (Ctrl+Print) sends the drawing to the separate **!Plotter+** application, which must be loaded. It drives HPGL and HPGL/2 plotters over parallel, serial, network or USB, or writes an HPGL file; its icon menu sets plotter type, paper size, scale to fit, half size and pens. For circuit boards there are Extended Gerber and Excellon drill outputs.

## Preferences

Icon bar menu > **Preferences...**. **OK** uses the settings now, **Save** keeps them, **Restore** goes back to the saved ones (Shift+Restore: factory settings), **Cancel**. Sections:
- **Save directory**, **Auto Save** (interval, with prompt).
- **Dimensions**: spacing 6mm, leader offset 1mm, layer and class for dimensions, outline font, text width and height 3mm, offset 1mm.
- **Display**: cross-hairs on or off, dotted grid and construction lines. **Printing**: the print defaults and limit borders.
- **Angles** and **Lengths**: decimal places and what Adjust adds or multiplies in number fields.
- **Files**: CNC output options, import Text files as text, Draw styles on import, thin Draw lines, DXF POINT handling and line endings, merge at pointer, squash on saving, warning on upgrade.
- **Find & Replace**, **File manager** (what it lists and loads), **Group & Symbol selection**.
- **Miscellaneous**: layer for Points, centre reference point for new groups, Shift-pan while drawing, drag symbol shape, zoom lock, copy grid to new views, snap lock to grid, snap to selectable items only, snap sound, horizontal tool bar, icon names in the message bar, clear the icon bar, Adjust in menu fields, Return in Text acts as OK, coordinate box follows the pointer, clear it after each entry, join closed lines, close parallel lines on break, colour of a pending OK.

## Settings files

In the `!ProCAD+` folder:
- **Params**: one `NAME value` per line, `;` for comments. Examples: `RECT 10mm,5mm`, `SNAP`, `TOOL`, `COORDMODE` (start-up state), `ARROWHEAD 4mm`, `FILLGAP 0.25mm`, `DIMFONT`, `DIAMCHAR`, `DRAWCOL p,r,g,b`, `PRINTCOL`, `MONOCOL`, `DRAWMINW`, `PRINTMINW`, `FONTMAP`, `JOINLIMIT`, and `KEY...` values for keyed sizes, rotations and scalings.
- **KeyDefs**: `key number, function number` per line, e.g. `2,201` makes Ctrl+B "Back". Key numbers are in manual appendix C and `Docs/Keys`. Escape, Insert, Delete and F12 combinations cannot be changed.
- Also `ConKeyDefs` (concept keyboard), `PlotSizes`, `FuncBox`.

## Keys

| Key | alone | +Shift | +Ctrl | +Ctrl+Shift |
|---|---|---|---|---|
| Print | print box | print one copy | plot | |
| F1 | show grid | lock grid | toolbox | help on what is under the pointer |
| F2 | step snap | step tool | step snap mode | recover toolboxes |
| F3 | save CAD file | save selection | save Draw file | save Draw selection |
| F4 | group | ungroup | find text | tile views |
| F5 | select all | reset origin | set origin | coordinate focus |
| F6 | Select tool | clear all | edit | area fill |
| F7 | copy | move | break | pivot |
| F8 | undo | delete | close window | zoom to selected |
| F9 | redo | front | back | reflect |

Ctrl with: A all, B break, C copy, D 1:1, E edit, F fill, G group, I item info, J join, K cut out, L layers, M click, N new view, O group centre, P pivot, Q zoom out, R previous view, S previous snap, T recover toolboxes, U ungroup, V move, W zoom in, X delete, Y focus swap, Z clear, `_` extrude, `\` reverse ends, `]` two point break, `@` mid-way point. Tab auto pan; Insert ends a line; Home last item; Escape abandons.

## Traps

- Nothing can be saved in the evaluation copy.
- A changed drawing closes with no question.
- DXF and DWG only go into an empty drawing; newer DXF files lose splines and open closed polylines without saying so.
- Area fill works on selected shapes, not on a click inside one.
- If a typed position lands somewhere odd in an emulator, type more slowly: keys can be dropped. F8 undoes.
- Ctrl+C and Ctrl+V may do nothing in an emulator; F7 and Shift+F7 work.
- Select by clicking an item's outline.
- The title-bar `*` also appears on old files that have only been converted on loading.
- A box **"ProCAD+ may have gone wrong. Click Continue to try to resume or Quit to stop ProCAD+."** (buttons Describe, Quit, Continue) can appear after closing a drawing. Continue can recover; Describe shows the error.
- A snap that finds nothing leaves the point where you clicked, without saying so.
