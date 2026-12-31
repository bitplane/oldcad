# Using BobCAD-CAM V16.0 demo (16-bit Windows 3.1 / Windows 95, 1997)

[![A serving board shaped like a fish](pictures/bobcad.png)](https://youtu.be/W9mtV9MnoDQ)

BobCAD-CAM is a small CAD and CAM program: you draw a part as points, lines and arcs (with some 3-D), and it writes the
G-code for a CNC machine from the drawing. It has no tool library or material settings in the sense of later CAM
programs: the code follows the drawn geometry, and its format is set in a "Setup" box. The version described here is
the V16.0 demonstration, made by BOBCAD-CAM. It is a 16-bit Windows program. Its own resources still say "BOBCAD 15.0"
in places.

Some statements are retold from the program's own Help file (BOBCAD.HLP), which describes the full
program as its maker wrote it. The rest describes what the demo does.

There's a [film of drawing a fish-shaped serving board](https://youtu.be/W9mtV9MnoDQ) in it.

## What the demo refuses

**Nothing can be saved.** File > Save, File > Save as, and in the NC editor Save and Send File all answer with a box
titled "Bobcad for Windows":

    BOBCAD 16.0
    for the Windows Operating System
    This is a demo version...
    NC code is limited to 1000 lines.
    Saving anything is disabled.
    Copy/paste is limited.
    Copyright - BOBCAD-CAM
    Dealer Information: Code Generation, 44634 N 14th st PHX AZ 85027, (602) 465-0357, code@primenet.com

(The address and telephone number are those of 1997.) So a drawing or a program lasts only until you close BobCAD.
Opening files and printing work. The installer's agreement says the demo is "for EVALUATION only! There are no time
limits".

## Running it today

- Windows 3.1 in DOSBox-X works (800 x 600, 16 colours). Under Wine the program crashed.
- It needs **CTL3D.DLL**, Microsoft's 16-bit "3D Windows Controls" library, which many Windows 3.1 programs brought
  along. The demo's disk does not include it. Put a 16-bit copy in the BobCAD folder (C:\BobCad16). A 32-bit file of
  a similar name (CTL3D32.DLL) is not the same thing.
- Install: in Program Manager, File > Run, `A:\SETUP.EXE` (or wherever the files are). Steps: Welcome (Install),
  "Demonstration Agreement" (Continue), "User Information" (User name, Company name), Target Directory (default
  `c:\BobCad16`), Program Group (default "BobCad-Cam V16.0 demo"). Sample drawings go to the folders SAMPLES,
  CADDRAW and CNCCODE. Files on the disk whose names end in `_` are compressed; the installer unpacks them.

## The screen, the mouse and the keyboard

The title reads "Bobcad - New File" (or the file's name). Menus: **File, Edit, Point, Line, Arc, Other, 3-D,
Dimensions, Views, NC-Cam, Help**. Below them is a toolbar (open, save, print, calculator, verify, delete, undo, redo
and zoom buttons). The black drawing area shows the X and Y axes as dashed lines with ticks. The status bar gives the
pointer's **X, Y, Z**, the number of **Entities**, the view **Scale**, and a **message line**.

**Read the message line.** It tells you what the current command wants next.

- A command stays active and asks for the next pick until you press Escape or choose another command.
- Selected entities turn red; new lines are drawn blue.
- A **right click** ends a list of picks (drill points, pocket islands).
- When a chain of lines and arcs is wanted: click the first one, click again a little further along the way you want
  to go, then press **`]`** to take the whole chain (or click the last entity). The box "Selection OK" has OK, No and
  Cancel.
- In dialogs **Enter moves to the next field** (the setting "ENTER = TAB"). To press OK, click it, or Tab to it and
  press Space.
- Dialogs open near the pointer, not in a fixed place.

| Keys | Command |
|---|---|
| Ctrl+N, Ctrl+O, Ctrl+S, Ctrl+P | New, Open, Save (refused), Print |
| Ctrl+A, Ctrl+G | Select all, select single |
| Ctrl+Z, Ctrl+Y | Undo, redo |
| Del | Delete the selection |
| Ctrl+B | Blank the selection |
| Z | View Region |
| F1 | Help contents |
| Alt + underlined letter | Open a menu: F, E, P, L, A, O, 3, D, V, N (NC-Cam) |

Once a menu is open, press the underlined letter of the item. These are given below as, for example, **Alt+O, R**.

**Trap: Alt+F4 when no dialog is open closes BobCAD at once, without asking**, and the drawing is gone.

## A first job: a plate with a pocket and two holes

A plate 100 x 60 mm, a rectangular pocket 40 x 30 mm in its middle and a hole at each end, from drawing to G-code.

**Warning: the code this produces is not fit to run on a machine as it stands.** The tool centre runs on the drawn
lines (no cutter compensation), and there is no program header, no units code, no spindle start, no tool change and no
program end.

1. **Units.** File > Environment (Alt+F, E). Under Units click **mm**, then OK.
2. **Outline.** Other > Rectangle (Alt+O, R). For "1st Corner" choose **Abs X,Y** and type 0 and 0. For "2nd Corner"
   choose **Abs X,Y** and type 100 and 60. Leave the corner radius at 0. Click OK.
3. **Pocket wall.** Other > Rectangle again: 1st corner 30, 15; 2nd corner 70, 45; OK.
4. **Hole centres.** Point > Coordinates (Alt+P, C). Type X 10, Y 30, click **Continue**; type X 90, Y 30, click **OK**.
5. **Look at it.** Views > View All (Alt+V, A). The status bar shows Entities: 10.
6. **Rough the pocket.** Other > Pocket > Auto (Alt+O, P, A).
   - "Pocket: Indicate Outside Shape": click one side of the inner rectangle. It turns red.
   - Box "Selection OK": OK.
   - Box "Auto Pocket Parameters": Tool Diameter **6**, Step **4**, Stock Distance **0.5**, Pocket Type **Horizontal**;
     OK.
   - "Pocket: Indicate Island": click the **right** button (there are no islands).
   - A zig-zag path appears (Entities: 23).
7. **Open the NC window.** NC-Cam (Alt+N). It takes the right half of the screen. Click in the black drawing and choose
   Views > View All so that the whole plate is visible, then click in the white NC window.
8. **Check the output settings.** In the NC window, Setup...: Coordinate Values should be **Absolute** (the choice is
   remembered from the last session). OK.
9. **Drill.** In the NC window, Machine > Drill (Alt+M, D). Select the cycle **G81 Drilling Cycle Spot Boring**, set
   Clearance R **2** and Feed F **100** (the box starts at 0.1 and 1.1, also in mm), OK. "Pick point to drill": click the point at the left, then the point at the
   right, then click the right button.
10. **The rest.** Machine > All (Alt+M, L). Everything on the screen is turned into code, nearest shape first.
11. Close BobCAD when you have noted what you need: neither the drawing nor the program can be saved.

The NC window then holds:

    G81 X10. Y30. Z-25.4 R2. F100.
    X90.
    G00 Z2.54
    X0. Y0.
    G01 Z-25.4F6.
    X100.F8.
    Y60.
    X0.
    Y0.
    G00 Z2.54
    X30. Y15.
    G01 Z-25.4F6.
    X70.F8.
    Y45.
    X30.
    Y15.
    G00 Z2.54
    X33.5 Y18.5127
    G01 Z-25.4F6.
    X66.5F8.
    Y22.5127
    X33.5
    Y26.5127
    X66.5
    Y30.5127
    X33.5
    Y34.5127
    X66.5
    Y38.5127
    X33.5
    Y41.5
    X66.5
    G00 Z2.54
    X0. Y0.

How to read it: lines 1-2 drill the two holes; then the outline is cut (counter-clockwise), then the wall of the pocket, then
the zig-zag, which keeps 3.5 mm (tool radius plus stock) from the walls in X. Its first pass sits 0.0127 mm off the
round figure. Things to notice before using any of it:

- **The depth is Z-25.4 and the clearance Z2.54** (one inch and a tenth of an inch). Change them in the text if the
  plate is not an inch thick.
- **F6. and F8. are inch feeds** and are not converted to millimetres.
- Machine > All also runs along both rectangles **with the tool centre on the line**. With a 6 mm tool the plate would
  come out 3 mm small on every side and the pocket 3 mm large on every side. Other > Offset > Chain draws the tool
  centre path for you; machine that instead of the drawn shape.
- There is no finishing pass round the 0.5 mm of stock.
- There is no G80 after the drilling cycle.
- The **Custom** and **Tools** menus of the NC window insert ready-made header, spindle, tool change and end lines (see
  below).

## File menu

- **New** (Ctrl+N): an empty drawing. It does not ask first (there is nothing it could save to). The NC window and its
  text stay.
- **Open...** (Ctrl+O): see "Files" below.
- **Merge...**: adds another drawing to the one on screen.
- **Save** (Ctrl+S; the menu prints "Ctlr+S"), **Save as...**: refused in the demo.
- **Print...** (Ctrl+P): Printer, Print Scale (Drawing scale / Scale 1:1 / Fit all), Print Quality, Copies, Print to
  File, Setup... It prints in the demo, to a printer or to a file. With Drawing scale, the page keeps the screen's black
  background and colours.
- **Print setup...**: the Windows printer setup.
- **Environment...**: the box "Environment Settings":
  - Coordinate Axis Display, Button tooltips, **ENTER = TAB** (all on by default);
  - "# of decimals for coordinate Display" (4);
  - Units **mm / inch / dm / cm** and "1 Unit is ... mm". The units govern what you type and what the NC code is written
    in. A new installation is set to inch.
  - Autosave: Auto Save and Time Interval (15 minutes);
  - Accuracy: Chain Gap, General, Smash Text (0.001, 0.001, 0.01 in inch mode).

  These settings are kept in BOBCAD.INI in the program folder and are still in force after a restart, even in the demo.
  The full version has here a choice for a hardware key on LPT2.
- **Exit**: leaves BobCAD.

## Edit menu

### Selecting (Edit > Select Entities)

Several commands (Delete, Mirror, Rotate, Translate, Blank, and changing colour, style or layer) work on the selection.

- **Single** (Ctrl+G): "Pick an entity".
- **Chain**: "Pick first curve of chain", click further along, then `]` ("Pick Next/Last Entity .. Or Hit ] or F3");
  "Selection OK".
- **Region**: click two opposite corners. Only entities wholly inside are taken.
- **Layer...**: box "Layer Selection" lists the layer names in use; click one or more, OK.
- **Color...**: box "Color Selection" shows a bar for each colour in use; click, OK.
- **Pick and Match Layer**: pick an entity, and all on its layer are selected.
- **All** (Ctrl+A).

**Deselect All** (Alt+E, L) clears the selection. **Escape does not.** **Undo** (Ctrl+Z) and **Redo** (Ctrl+Y) take back
and repeat. **Delete** (Del) removes the selection.

### Moving and copying

- **Mirror...**: box "Mirror Around": Existing Line / Coords. / Sketch / X-Axis / Y-Axis / Z-Axis, start and end points,
  **Make Copy**. With Existing Line, press OK and then pick the line ("Pick the line to mirror in").
- **Rotate...**: Rotation Point by Coordinate / Sketch / Existing; Angle Around Axis (Z in 2-D), counter-clockwise;
  Scale, Make Copy, Copies.
- **Translate...**: Translation Method **Sketch / By Points / Increment / Coords.**; with Increment the fields are headed
  "Delta" X, Y. **Scale**, **Make Copy**, **Copies**; buttons OK, Drag, Cancel. Copies is the total wanted minus one.
- **To change the size** of something: select it, Translate, Increment with Delta 0 and 0, type a Scale, OK. It scales
  about the origin (0,0): a circle of radius 5 at (20,10) scaled by 2 becomes radius 10 at (40,20). Views zooming does
  not change sizes.

### Blank and unblank

**Blank** (Ctrl+B) hides the selected entities. **Unblank > Layer..., Region, All** brings them back. The entity count
includes blanked entities.

### Trim/Extend

Lengthens or shortens lines and arcs. **Always click the part you want to keep.** Lines that do not reach are extended
to where they would meet.

| Kind | Clicks |
|---|---|
| **Screen** | the line, then a place on the screen to cut or stretch it to |
| **One Entity** | the line (on the part to keep), then the line to trim against |
| **Two Entities** | two lines, each on the part to keep; both are cut back to their corner |
| **Modal** | first the line to trim against, then line after line to be trimmed to it |
| **Strings** | line after line; each is joined to the one before at their corner |

### Break

Splits lines and arcs.

- **Screen**: "Break Entity: Indicate break position" (click where), then "Indicate Entity to be broken" (click the
  line). A small mark shows the break.
- **Point**: break near an existing Point entity: pick the point, then the line.
- **Angle**: "Indicate arc to be broken", click the arc, then type the angle (default 180) in "Enter angle at which to
  break".
- **Break Many**: first a box headed "Select Cross-section" asks how you will pick (Single, Chain, Region, Layer, All);
  OK, then pick. The picked entity is broken at every place where others cross it.
- **Divide**: the same box, then pick the entity, then "Enter number of divisions" (default 2).

### Layer...

"Layer Settings": a layer name (type a new one or pick from the list; the first is "number three") and **Active Layer**
(new entities go there) or **Modify Layer** (moves the selection there; grey when nothing is selected). Layers have
names, not only numbers.

### Color/Style...

"Color Settings": 16 colour buttons, Styles **Solid, Dashed1, Dashed2**, and an Assignment: **Active Color/Style** (for
new entities), **Modify Color**, **Modify Style** (change the selection), Active Dimension Color, Picking Color (how
selected entities show), Axis Color, Background; OK, Cancel, Edit Color. To recolour: select, open the box, choose Modify
Color, then a colour, OK. The entities stay selected (and so red) until Deselect All.

### Verify Data

- **Single Entity...**: click one; a box "Line Data" (start and end X, Y, Z, Angle, Length, Layer) or "Arc Data"
  (centre, Radius, Start and End Angle, rotations, Layer). Then pick the next.
- **Show Entity Layer...**: pick an entity to see its layer.
- **Two Entities...**: the distance or smallest angle between two.
- **Area/Circumference...**: pick a closed contour for its area and circumference.

## Point menu

| Command | Order of clicks and prompts |
|---|---|
| **Sketch** (Alt+P, S) | "Draw point: Indicate location": click |
| **Coordinates...** (Alt+P, C) | box "Draw point: Enter coordinates": X, Y (and Z in 3-D). **Continue** draws and keeps the box; OK draws and closes |
| **Incremental...** (Alt+P, I) | "Increment point: Indicate existing point": click a point or line end; box "Point: Enter increments": X and Y Increment |
| **End** (Alt+P, E) | "Draw point at end: Indicate line or arc": click near the end |
| **Intersecting** (Alt+P, T) | "Intersct. point: Indicate first entity", "... second entity". The two need not touch |
| **Arc Center** (Alt+P, A) | "Draw point: Indicate an arc" |
| **Perpendicular** (Alt+P, P) | "Draw normal point: Indicate a point", then "... Indicate line or arc": the foot of the perpendicular |
| **On Entity...** (Alt+P, O) | click a line near one end; box "Point on line, Enter ratio" (0.5 = middle), measured from that end. For an arc or circle you type an angle from the X axis |
| **Point Toolbox** | a floating tool bar of the same commands |

## Line menu

- **Sketch** (Alt+L, S): "Draw line: Indicate start position", click; "Indicate end position", click. If the line is
  nearly level (or upright) a box offers to make it exactly so: type the coordinate, OK; Cancel keeps it as drawn.
- **Coordinates...** (Alt+L, C): box "Line: Enter start and end coordinates": XS, YS, XE, YE; Continue, OK, Cancel.
  The quickest way to draw exactly.
- **Join** (Alt+L, J): "Line join: Pick first entity", pick two points or line ends.
- **Tangent** (Alt+L, T): pick two arcs, or an arc and a point. The side you click decides which tangent.
- **Parallel...** (Alt+L, R): pick a line or arc, "Indicate on which side", box "Line: Parallel": Distance, OK.
- **Angle...** (Alt+L, A): "Line at angle: Pick Entity" (the new line starts at the end nearest your click); box
  "Line Angle": Relate to **X-Axis** or **Line**, Angle (counter-clockwise degrees), Length; Continue, OK.
- **Chamfer...** (Alt+L, F): "Chamfer: Pick First Line", "... Second Line"; box "Chamfer": type **Distance / Distance**,
  Distance / Angle or Length; Trim Entities Both, First, Second, None; the distances. Distances are measured along each
  line from the corner end.
- **Continuous...** (Alt+L, O): a chain of lines. A first box asks how to give the start point (Sketch / Coordinate /
  Join), a second how to give each next point (Sketch / Absolute / Incremental / Join / Sketch H/V).
- **Line Toolbox**: a floating tool bar.

## Arc menu

Arcs and circles run counter-clockwise; 0 degrees is at 3 o'clock. A circle is an arc from 0 to 360.

- **Sketch Center...** (Alt+A, S): box "Arc: Indicate Center": Radius, Start Angle, End Angle; OK, then click the centre.
- **Coordinate Center...** (Alt+A, C): box "Arc: Enter Data": X-Coord, Y-Coord, Radius, Start Angle, End Angle;
  Continue, OK, Cancel.
- **Point Center...** (Alt+A, P): the same, then "Arc: Pick Point Center": click a point.
- **Fillet...** (Alt+A, F): pick two entities ("Fillet: Pick Second Entity"); box "Fillet": Radius, Trim Entities Both /
  First / Second / None; Continue, OK.
- **3 Entities** (Alt+A, E): "Arc 3 entities: pick 1st entity (F3 = Sketch)", three picks; the arc tangent to all three,
  starting at the first and ending at the last. F3 switches between picking entities and free points.
- **Ellipse...** (Alt+A, L): box "Ellipse: Enter Data": X-Center, Y-Center, X-Length, Y-Length (the full width and
  height), Slope, Number of Arcs. The result is that many separate arcs, not an ellipse entity.
- **Arc Toolbox**: a floating tool bar.

## Other menu

### Rectangle... (Alt+O, R)

"1st Corner": Sketch or Abs X,Y. "2nd Corner": Sketch, Inc X,Y or Abs X,Y. **Corner radius** rounds the corners (the
result is then 4 lines and 4 arcs). Continue, OK, Cancel.

### Offset (the tool-centre path)

- **Single...**: box "Enter Offset Distance"; "Offset: Pick Existing Line or Arc"; "Offset: Indicate on which side".
- **Chain...**: the distance; "Pick contour to be offset"; "Indicate Direction And Side Of Tool": click a little along
  the contour and on the side wanted (a green arrow shows); "Pick Next/Last Entity .. Or Hit ] or F3": press `]`;
  "Selection OK"; then "Continue next offset?". This is the cutter compensation of the program: offset by the tool
  radius and machine the new contour. It rounds sharp corners and checks for tool interference.
- **Connect**: joins successive offset contours into one roughing path; start with the first and take the next as near
  as possible.

### Hatch... (Alt+O, A)

Box "Cross Hatch": Area Selection **Chain / Region**, Hatch Distance, Hatch Angle (45), Layer Name. Choose **Region**, OK,
and click two corners around the shapes: the outline is hatched and closed shapes inside it (a circle, say) are left
blank. With Chain, no hatching appeared.

### Hole Pattern

- **Bolt Center...**: centre by Screen / Coord. / Point; BC Dia (circle of holes), Hole Dia, Start Ang, End Ang, # Holes.
  Draws circles.
- **Grid Patern...** (spelt so; Alt+O, H, G): 1st and 2nd corner (Screen / Coord. / Point / Inc. X,Y), Hole Diameter,
  # X Holes, # Y Holes. With Screen corners, two clicks after OK.

### Pocket (roughing)

**Auto...** (Alt+O, P, A): "Pocket: Indicate Outside Shape" (click the closed outline), "Selection OK", box "Auto Pocket
Parameters": Tool Diameter, Step (sideways step, about half the tool), Stock Distance (material left on the wall), Pocket
Type **Horizontal** or **Spiral**; then "Pocket: Indicate Island": pick shapes to be left standing, right click to
finish. The path is ordinary lines and arcs added to the drawing, on layers 1000-1002, with a green "Start Here"
label in the spiral kind. Where a path crosses an island it is dashed, and the NC output lifts the tool there.
A spiral path runs from the middle outwards.

**Manual...** (Alt+O, P, M): outline, "Selection OK", island (or right click), then box "Manual Pocket Parameters":
Distance between cuts, Horizontal or Spiral. It knows no tool diameter or stock: the path runs right up to the outline
you pick, so pick an outline already offset by the tool radius.

### Clean Circle... (Alt+O, C)

Box "Enter Distance Between Cuts". **It starts at 0: type a distance.** OK, "Select Circle To Clean", click the circle.
A spiral of arcs is drawn from the centre out to the circle itself.

### Spiral... (Alt+O, S)

Box "Spiral Thread Generator": Start Radius, End Radius, Z-Depth, Nr Turns, Lines Per Turn; OK, "Pick A Point As Center
Of Spiral". **You must have a Point entity there**: a click on empty screen draws nothing. The spiral is made of short
straight lines.

### Gear... (Alt+O, G)

Box "Involue Gear: Enter Values" (spelt so): Nr. Teeth, Pitch Diameter, Press. Angle, Out Diameter, Res. Angle. It draws
one tooth outline of small arcs, at the top of the pitch circle around (0,0). Repeat it with Edit > Rotate, Make Copy and
Copies.

### Simulate... (Alt+O, U)

Shows a tool running round a contour. Box "Tool Diameter"; "Pick contour to be offset": click it, click a little along it,
press `]`, "Selection OK". The path is painted as a band the width of the tool, with a box of **Slower**, **Faster** and
Cancel (OK when it is done).

### Smash Text (Alt+O, T)

Click a text; it becomes ordinary lines that can be machined. The accuracy is set in Environment.

## 3-D menu (Alt+3)

- **Turn 3D ON / OFF**: in 3-D mode coordinate boxes also ask for Z, the status bar's Z moves, and the view becomes a
  tilted "Default" 3-D view. Off returns to the flat view. Views > Select 3D View needs 3-D on.
- **Turn Inc Mode ON** (or ABS): whether Move to Z and the like set Z or add to it.
- **Move to Z > Single, Chain, Region**: pick, then box "Move to Z": Z-Coord., OK.
- **Z From Point.Y > Single, Chain, Region**: gives entities the Z taken from the Y of a picked point.
- **Cross Section > Front View, Side View**: combines a top view with a front or side view into a 3-D surface: pick the
  entities, then the cross-section curve.
- **Interpolate**: divides arcs and lines into short lines, by accuracy, number of divisions or maximum length; the
  originals are blanked onto layer 100.
- **Surface**: all of these make a mesh of lines that the tool can follow.
  - **Skin...**: box of the "3D skin" operation, which creates a tool path.
  - **Ruled**: straight lines between two curves that you have interpolated yourself into equal numbers of pieces.
  - **Auto Ruled...**: box "Enter Nr Divisons Per Entity" (10); pick the first curve as a chain (click, click along,
    `]`, "Selection OK"), then the second the same way. A zig-zag path between them is drawn. Both curves need the same
    number of entities.
  - **Follow Curve**: one curve carried along another, interpolated one.
  - **Radial...**: box "Radial Surface": Center (X-Y plane) Radius, Start and End angle, # Divisions; End Faces Start and
    End Radius, angles, # Divisions; Machining **Lengthwise / Radial**; OK. The defaults (in mm: radius 254, end faces 127
    and 50.8) draw a half-ring surface of over a thousand lines at once.
  - **Revolved...**: first "Pick first curve of chain": a curve turned about an axis.

## Dimensions menu (Alt+D)

- **Horizontal**, **Vertical**: "Dimension: Indicate FIRST entity...", "... SECOND entity...", "... TEXT position...".
- **Other Dist**: the same three clicks; the direction follows the first line picked, or the shortest distance.
- **Angle**: two lines (the second counter-clockwise from the first), then the position.
- **Radius**: "Radius: Select Arc", then the text position.
- **Text...**: box "Enter Text"; type, OK, click where it goes. The box comes back; Escape closes it.
- **Attributes...** (Alt+D, U): box "Text / Dimension": Dimension Value **Enter Dimension / Actual Dimension**, Decimals
  (0-4), Scale (factor applied to the figure), Trailing zeroes, Italic, Underline, Strikeout, Bold, Textangle, Textheight,
  Font ("Bobcad", the default stroke font, or a Windows font). The default height is large (0.5 inch): set it before
  dimensioning a small part.
- **Move/Align > Move** (Alt+D, M, M): "Select Dimension/Text To Move", click it, click its new place. **Align
  Horizontal / Vertical**: pick one dimension, then the others that should line up with it.
- **Dimension Toolbox**: a floating tool bar.

## Views menu (Alt+V)

Zooming changes only the view, never the sizes.

- **View All** (Alt+V, A): everything visible.
- **View Region** (Z): "Zoom Region: Indicate lower left corner", "... upper right corner".
- **Shift Center**: click the new middle of the screen.
- **Repaint** (Alt+V, T), **Previous Scale**, **Reduce Half**, **Increase**.
- **New Scale...** (Alt+V, N): box "New Scale": the scale number, and Indicate Screen Center or type its X, Y.
- **Select 3D View...** (Alt+V, L): box "3D-Views": Top, Front, Right, Left, Bottom, Back, Default, Iso; Orient (pick a
  new origin, X axis and X-Y plane), Rotate Model, Rotate Screen; Sort surfaces.

## NC-Cam: the G-code window (Alt+N)

NC-Cam opens a second window on the right: a text editor for the program, with its own menus **File, Edit, Machine,
Tools, Custom, Setup...**, a row of icons, and a status line with the tool's Z and Rapid or feed state. The drawing stays
on the left. **Click in a window to give it the keyboard.** The text stays when you start a new drawing or close the NC
window (its File > Exit).

### Machine

Code is added to the text, and the drawn entities that have been cut turn red. Rapid moves are dashed on the drawing.

- **Move to Point**: takes the tool to a point or line end, as G00 with the rapid icon set or G01 with feed.
- **Single** (Ctrl+G): one entity at a time: pick the first and its direction; each further Single follows the chain.
- **Drill...** (Alt+M, D): box "Drilling Parameters". The cycles listed include G73 peck drilling, G80 cancel, G81 spot
  boring, G82 counterbore, G83 peck drilling, G84 tapping, G85 boring, G87 back boring; Clearance R, Feed F, Peck Q.
  After OK, "Pick point to drill": **click the points now**, one by one, and end with the right button. (The help says to
  select the points beforehand.)
- **Auto**: from the current position, pick the first entity of a shape and its direction; the whole shape is cut.
- **All** (Alt+M, L): everything on screen, taking the nearest shape each time.
- **New Zero At**: a new program origin.

### Tool Depth Settings (the third icon of the NC window)

The NC window's third icon ("u d", tooltip "Tool Depth Settings") opens a box headed "Auto Pocket Parameters": **Z Tool Up**
(clearance), **Z Tool Down** (cutting depth), **Automatic Roughing** (Enable, Max. Z-depth each Cut, Max. 3D-Arc
interpolation Error) and **Feed Rate Plunge / Along** (in inch mode 0.1, -1, 0.1, 0.001, F6., F8.). Set it before making
code: Machine > Auto then repeats a chain in steps down to Tool Down, and Machine > Drill uses Tool Down as its Z.
Machine > All went straight to Tool Down in one pass. This is where the depth
and feeds mentioned above are changed.

### Setup... (the post-processor)

The box is headed with the configuration's name, "default.CFG".

| Setting | Choices (the first of a new installation in bold) |
|---|---|
| Coordinate Values | **Absolute**, Incremental |
| Coordinate Output | **Modal**, Non-Modal |
| G-Code | Non-Modal, **Modal**, No Codes |
| Spacing (between words) | **On**, Off |
| G02 G03 Circular | **Incremental I J**, Absolute I J, X Y R |
| Circular Movement | **Full**, Half, Quarter (how large one arc move may be) |
| Tick boxes | Lathe Output (X,Y -> Z,X); Y = Y*2 (diameter programming); /X and /Y for rapid move |

Buttons: **Coordinates** ("Coordinate Format": Leading Zeroes, Trailing zeroes, No + sign, Field width 5, Decimal digits
4, Initial position 0,0,1, Scale Factors 1,1,1), **Tools** and **Custom** (edit those two menus: name, commands, order,
submenus), **Load...** and **Save as...** for .CFG files. Supplied: DEFAULT.CFG, CUSTOM.CFG, FANUC.CFG, FANUC18T.CFG,
YASNAC.CFG. **A change made here is still in force after a restart, even in the demo** (the help says the settings are
saved automatically in the current configuration).

**What a setting does.** The same rectangle of 60 x 40 and circle of radius 8 at (30,20), first Absolute, then with
Coordinate Values set to Incremental (both cut with Machine > All; the lines from the first plunge on). Incremental values count from the tool's position:

| Absolute | Incremental |
|---|---|
| G01 Z-25.4F6. | G01 Z-27.94F6. |
| Y40.F8. | Y40.F8. |
| X60. | X60. |
| Y0. | Y-40. |
| X0. | X-60. |
| G00 Z2.54 | G00 Z27.94 |
| X38. Y19.9996 | X38. Y19.9996 |
| G01 Z-25.4 | G01 Z-27.94 |
| G02 X38. Y20. I-8. J0. | G02 X0. Y0. I-8. J0. |
| G00 Z2.54 | G00 Z27.94 |
| X0. Y0. | X-38. Y-20. |

The setting adds no G90 or G91 to the text. (The 19.9996 is the program's own rounding.)

### Tools and Custom menus

Each entry types ready-made text into the program **at the text cursor**, so click where it belongs first.

- **Tools**: Tool 1 to Tool 20, each with "Tool change", "Precall w/H M8" and a "D31"-style offset entry, and **End
  Mills** (1/8 to 1.00 inch).
- **Custom**: Program Start, Spindle On, Tool Down, G12 and G13, Threading, Cutter Comp, End Tool, Fixture Offsets, Sub
  Programs, Coolant, Feedrates, Tool Change, Program End, each with a submenu. For example Program Start > "Info+Modal
  line" types:

      O0001
      (PART NUMBER)
      (X0 Y0 Z0 INFO)
      G98 G90 G80 G40 G17 G0

The texts are written for Fanuc-style controls. Read them against your machine's manual.
The **Tool change** entry types only the change itself (`T2 M6` and a line number): **after a tool change add the spindle
line yourself** (for example `S4500 M3`).

### NC window: File and Edit

- **File**: New, Open..., Merge..., **Save**, **Save As...** (refused), **Send File...** (refused), **Receive File...**,
  Print..., Print Setup..., Exit.
  - The help says Save writes **.CNC**, BobCAD's own form, "not an ASCII file"; for plain text choose the file type
    **.TAP**.
  - **Receive File** takes a program from a machine over a serial port: Port (COM1), Baud Rate (9600), Data Bits (7),
    Parity (Even), Stop Bits (2), Flow XON/XOFF, DTR/DSR, RTS/CTS; "File is complete after 20000 milliseconds of silence
    after last receive"; Strip at end of line.
  - **Send File** has the same port settings, a delay after each line, and lines to add first and last (a `%`, for
    instance).
- **Edit**: Undo, Cut, Copy, Paste, Delete, Select All, **Find...** (Ctrl+F), **Replace...** (Ctrl+R: Find What, Replace
  With, Match Case, Find Next, Replace, Replace All; close it with Cancel), **Renumber...** (box "Line Numbering": Start
  number, Increment, Start text, End text, Field width, Leading zeroes, **No number**, which is ticked at first: untick
  it to number), **Font...**. Copy and paste are limited in the demo.

The demo limits NC code to 1000 lines.

## Help menu

**Contents** (F1), **Using Help**, **About Bobcad**.

## Files

| File | What | In the demo |
|---|---|---|
| .CAD | BobCAD for Windows drawing | opens |
| .DGN | BobCAD for DOS drawing | unreliable, see below |
| .DXF | AutoCAD exchange | imports, with losses |
| .IGS | IGES | imports geometry |
| .CNC, .TAP | NC programs (BobCAD's own / plain text) | cannot be saved |
| .CFG | NC setup, with the Tools and Custom menus | supplied ones in the program folder; changes to DEFAULT.CFG are kept |
| BOBCAD.INI | units, colours, accuracy, autosave time, default layer | rewritten by the program |
| Print | to printer or to file through the Windows driver | works |

**File > Open** has "List Files of Type": `BobCad-Files (*.CAD)`, `Bobcad(DOS)-Files (*.DGN)`, `DXF-Files (*.DXF)`,
`IGES-Files (*.IGS)`, and a Preview box (click a name once; drawings saved by BobCAD for Windows have previews, help). If
a drawing is large or far away, use View All. **A failed Open leaves you with an empty drawing.**

- **Samples**: the SAMPLES folder has, among others, `brake1.cad` (a 3-D part, 4521 entities, shown shaded) and
  `spiralpk.cad` (a part with its pocket path).
- **DXF** (R12): LINE, CIRCLE, ARC and POINT come in at the right places and keep their layers.
  Colours are ignored (all blue). **TEXT, SOLID, INSERT (blocks) and ELLIPSE are dropped without a word.** **POLYLINE
  comes in wrong**: a closed triangle gave two sides, no closing side, and one of the two started at the wrong point
  (its coordinates multiplied by 25.4, in inch mode). Explode polylines before exporting, and check the result with
  Verify Data.
- **IGES** (a version 5.3 sample): "Do you want to read the 2D or 3D-model?", then a report of lines read, entities not
  read and the total. Geometry is read; dimensions, notes and drawing entities (types 106, 212, 214, 216, 404) are listed
  as "Entity not processed".
- **DGN**: the sample `columbia.dgn` loads as 749 entities of which nothing shows; opened while another drawing is loaded
  it gives "Problems opening ... file !".

## Traps, together

- Nothing can be saved, and New and Alt+F4 throw the drawing away without asking.
- Enter does not press OK in dialogs (ENTER = TAB).
- Escape does not clear the selection; use Deselect All.
- The status bar says what to click next.
- Trim: click the part to **keep**.
- Spiral needs a Point; Clean Circle's distance starts at 0.
- Drill points are clicked after the drill box, not selected before. The drill box's Clearance R and Feed F are not
  converted to mm.
- Units and NC Setup choices are remembered; look at them before you start.
- The NC code follows the drawn lines: no cutter compensation, header, spindle, tool change or end unless you add them.
- Changing to mm converts neither the feeds in the code (F6., F8.) nor the depth's inch origin (Z-25.4).
- DXF polylines and text do not survive import.
