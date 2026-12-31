# Using tbxCAD 2.23 demo (Atari ST CAD, 1993)

[![A key for a blanket chest](pictures/tbxcad-atari.png)](https://youtu.be/egDHRL6HfkI)

tbxCAD is a two-dimensional drafting program for the Atari ST, STe and TT: lines, circles, arcs, ellipses, Bezier curves, fillets, text, dimensions, hatching and layers on an unlimited drawing sheet. It was programmed by Tony Biasutti (TBX Engineering, copyright 1992, 1993) and sold by ABC Solutions of Mississauga, Ontario. The supplied DXF converter also names Peter Zalesak and ABC Solutions, 1993. The demo calls itself version 2.23 on its start box (its help file says 2.2).

Text in `this type` is as the program spells it.

There's a [film of drawing a blanket chest key](https://youtu.be/egDHRL6HfkI) in it.

## What the demo will not do

- **It cannot save a drawing.** `Files > Save`, `Block Save` and `METAfile` only show the About box and write nothing. Whatever you draw is lost when you quit, load another file or choose `New`. A "Do you wish to save the changes?" question does not change this.
- **It cannot print.** No menu has a print entry. The help file says printing is done by a separate print utility that is not included in the demo.
- **You cannot make symbols (blocks)**, because `Block Save` is refused and the disk has no `.BLK` files.

It does open `.TBX` drawings, it can write its settings file, and the disk has a converter that turns DXF files into `.TBX` drawings (see "Files").

## Starting it

The disk has one folder, `TBX`:

| file | what it is |
|---|---|
| `TBX_DEMO.APP` | the program |
| `TBX_DXF.PRG` | DXF to TBX converter |
| `TBX_CAD.TXT` | short help, plain text |
| `DRAFT.DAT`, `NORMFONT.DAT` | the two letter fonts (Draft and Normal) |
| `OFFICE.TBX`, `TRAIN.TBX`, `BEV_GEAR.TBX` | sample drawings |

Copy the whole folder together. The program needs a medium or high resolution screen (low resolution gets `This Application Needs Medium or High Resolution Screen Setting.`). This guide describes the high resolution monochrome screen, 640 x 400.

In the Hatari emulator it runs with the free EmuTOS ROM (1.4) on an emulated ST with a monochrome monitor: put the `TBX` folder in a folder of your own, use that as the GEMDOS hard disk (`--machine st --monitor mono --memsize 4 --harddrive yourfolder`), open drive C and double-click `TBX_DEMO.APP`.

A box appears: `tbxCAD`, `Demo Version: 2.23`, `programming by Tony Biasutti`, the maker's telephone number and `Duplication of Demo Permitted`. Click to close it.

## The screen

- **Menu bar:** `Desk  Files  Tools  Edit  Setup  Extras  Display`. A menu drops as soon as the pointer touches its title.
- **Right end of the bar**, three small boxes: a sample of the current **line style**; an **up arrow** `⇧`; and `Layer: 0`, the working layer. To scroll the view upwards without dropping a menu, move to the arrow.
- **Drawing area:** an endless sheet. The small `+` in the middle at start-up is the origin (0,0). X counts to the right, Y upwards. At the start one unit is one screen pixel, so the screen shows 640 x 400 units.
- **Prompt line:** the black strip at the bottom, starting `>`. It says what the program wants next: read it at every step. When nothing is running it shows the folder or file name, for example `\TBX\` or `\TBX\OFFICE.TBX`.
- **While a command runs** the menu bar changes to `Desk  Specific Location  Extras` and shows `X:` and `Y:`. These are drawing coordinates; while a line is being stretched from its first point they are instead **measured from that point**, and `ANGLE:` and `LENGTH:` appear at the bottom right.
- A selected entity is drawn dotted. Small `+` marks are left at centres and points; they are not lines.

## Mouse, menus and keys

**Digitizing** means clicking the left button. The **right button** ends a repeating command and usually brings back that tool's menu.

Many commands open a **pop-up menu** at the pointer, headed `Main Menu`. It follows the pointer: move away and the menu is dragged along, so you can pull it off the part of the drawing you want to see. Click on an entry; `Main Menu` leaves the tool. Small two-way boxes (such as `WINDOW` / `DIGITIZE`) work the same way. After some choices the program moves the pointer back to where the box opened.

**Edge panning:** pushing the pointer against an edge of the screen scrolls the drawing. This is easy to do by accident. `Display > Edge Panning Off` stops it (a tick shows that panning is off). **While a command is waiting for a point the drawing can still scroll** if the pointer rests against an edge, whatever this setting: keep clear of the edges then.

| key | does |
|---|---|
| `Undo` | takes back the last change; press again for more |
| `Clr Home` | redraws the screen |
| arrow keys | scroll the drawing |
| `Space` | opens the Specific Location menu while drawing |
| `Help` | window panning |
| both mouse buttons at once | calculator |
| `Esc` | according to the help, ends a command. **Do not use it:** see Traps |

## A first drawing

A 200 x 120 plate with a hole, hatched, with a dimension and a name. Read the prompt line as you go.

1. Start the program, click the start box away. Drop `Display` and click `Edge Panning Off`.
2. `Tools > Line`, choose `XY`. Type `X-100 Y-60` and Return, then `x200 y0` and Return. This draws the bottom edge: capital `X Y` are positions, small `x y` are distances from the first point. The Line menu comes back.
3. Choose `XY` again and type `X100 Y-60`, Return, `x0 y120`, Return. Again: `X100 Y60`, `x-200 y0`. Again: `X-100 Y60`, `x0 y-120`. Then click `Main Menu`.
4. `Tools > Circle`, choose `Standard Circle`. Click on the `+` in the middle of the plate, type `40`, Return. The circle menu comes back: click `Main Menu`.
5. `Tools > Xhatch`, choose `Enter Xhatch`. Choose `WINDOW`; click above and to the left of the circle but inside the plate, then below and to the right of the circle, also inside the plate. The circle's outline turns dotted and it fills with slanted lines. Click `Main Menu`.
6. `Tools > Dimension`. If asked `Do you wish tbxCAD to select the optimum dimension height for your current drawing?` click `Yes`. The plate is enlarged to fill the screen and a dimension bar appears: drop `Insert Dim` and choose `Horizontal`. Click near the left end of the bottom edge, then near its right end, then just above that edge, inside the plate, where the number should go. The number (about 200.00) is drawn and the dimension bar returns. Drop `Extras` on that bar and choose `Main Menu`. Then `Extras > Zoom Default` puts the view back as it was at the start.
7. `Tools > Label`, choose `Insert Label`. Click where the text should start, above the plate, type `PLATE`, Return. Click the right button to leave, then `Main Menu`.
8. Check your work: `Extras > Measure`, choose `Point to Point`, click two opposite corners of the plate. The prompt line answers `The distance measured is 233.24 units.` (more or less, depending on how well you hit the corners).

The demo cannot save this drawing.

## Specific Location: clicking exactly

While a command is waiting for a point, the menu bar holds `Specific Location`; `Space` opens the same menu at the pointer. It lists the nine entries below. Choose how the next point is to be found, then answer its prompt:

| entry | prompt and meaning |
|---|---|
| `Intersection` | `Intersection of which two Entities...`, `Select second entity in intersection...`. If there are several crossings they are marked: `Digitize which intersection is desired...` |
| `End Of Entity` | `Digitize near the end of the desired entity...` |
| `Relative To Loc` | `Relative to which point...` (you may use another Specific Location for it), then `Use X,Y coordinates or Polar R,0 coordinates:` and the two numbers: X and Y, or radius and angle |
| `Last Specific Loc` | the point found last time |
| `XY` | `Enter X,Y (Absolute X23 Y14) or x,y (Relative x-23 y16):` |
| `Digitize Point` | an ordinary click: `Use right button on mouse to digitize...` |
| `Tangent To Arc` | `Select circle or arc for tangent...` |
| `Centre Of Entity` | `Select entity whose center is desired...`: the middle of a line, or the centre of a circle, arc or ellipse |
| `On Entity` | `Select Entity where point is to be located...`: the nearest point on it |

If a click could mean several things the program asks `Multiple entities found...` with `Next Entity` / `Select This Entity`.

## Lines: `Tools > Line`

Prompt `Select Option for LINE insertion:`. The menu is `Main Menu, Simple, Polyline, Horizontal, Vertical, Angled, Perpendicular, Parallel, Tangent, XY`, a separator, `Join Entities, Break, Trim`.

- **Simple:** `Select start point of line...`, click, `Select end point of line...`, click. It asks for the next line; right button returns to the menu.
- **Polyline:** click point after point; each click adds a segment (`Press: Left Button==> Digitize  Right Button==> Exit`).
- **Horizontal:** `HORIZONTAL: Specifiy starting point.` Click; `Enter the length of the line...` type it and Return (or click to give the length by eye); `In which direction is the line to be drawn?` click on that side. It then asks for another starting point.
- **Vertical:** the same, `VERTICAL: Starting from what point?`.
- **Angled:** `ANGLED LINE: starting from what point?` Click; `Specify Angle Desired ( Keyboard Entry / Digitize)`: type the angle in degrees and Return. Angles count anticlockwise from the right, so 90 is straight up and 100 leans a little left. Then `What is the length of the line to be drawn:`. To take the angle from the drawing instead: `Digitize the vertex of the angle...`, `Digitize final point defining the angle desired...`.
- **Perpendicular:** `Insert line perpendicular to... (select line with mouse).` Click a line (it turns dotted); `Starting from what point?`; `Enter the length of the line...`; `In which direction is the line to be drawn?`.
- **Parallel:** `Insert line parallel to (select line with mouse).` Click a line; choose `Standard` or `Offset`. `Offset`: `Enter the Offset value to be used to draw the Parallel line:` type the distance, then click on the side wanted. The new line is as long as the old one. `Standard` asks where the line is to go (`Digitize where the Parallel line is to be drawn.`).
- **Tangent:** `Select on which circle, ellipse or arc a tangent is to be created...` Click one, then choose from `TANGENT:` `circle to circle`, `digitize on circle or ellipse`, `point to circle`, `point to ellipse`. For `point to circle`: `Select point where tangent is to begin...`, click; the two possible touching points are marked; `Select which point to use for tangent ...` click near one. The others ask for a second circle, or for the place on the entity, a length (`Enter length of line...`) and a direction.
- **XY:** `Enter first coordinate pair (ie.X5 Y13)-->`, then `Enter second coordinate pair (ieX66 Y23)-->`. Capital letters are absolute positions; small letters in the second pair are measured from the first point. One line, then the menu returns.
- **Join Entities:** `Select first entity, of two, that will be joined...`, `Select second entity that will complete the joining...`. On two lines that do not meet it draws a new line between the two places you clicked; the old lines stay.
- **Break:** menu `Main Menu, Previous Menu, Break to Length, Break to Specific Loc, Break Equally Divided`. `Select line to be broken ...` click it. *To Length:* `Length is: 200  Enter Length of Break Location:` type the distance and Return; a `+` marks the break, that far from one end (click nearer the end you want to measure from, and check the result), and it asks for the next line. *Specific Loc* asks `Specify Location of Break:` and *Equally Divided* `Select break points (type number for equally divided breaks)...`.
- **Trim:** menu `Main Menu, Previous Menu, Trim to Intersection, Trim to Length, Trim to Corner, Trim to Specific Loc`.
  - *Corner:* `Digitize First Line to be Trimmed to a Corner`, then the second. The lines are lengthened or cut so that they end in one corner. Right button: back to the Trim menu.
  - *Intersection:* `Select line to be trimmed ...`; `Select second entity in intersection...` (the one that cuts it); `Select section to be trimmed...` click the part that is to **go**. Then another line, or right button. Picking the same line twice gives `Intersection not possible. Same entity selection.`
  - *Length:* `Select line to be trimmed ...` click the line; `Current Length is: 116  Enter new Length:` type it and Return. The end **nearer your click** moves; the far end stays. Then `Use Left Button to Select another line for Trimming, or Right to Exit`.
  - *Specific Loc:* `Specify Location of Trim:`.
  - Read the crash warning under Traps before using Trim on work you care about.

## Rectangle and Polygon

**`Tools > Rectangle`:** `Digitize one corner of Rectangle...(Right button to Exit)`, then `Digitize opposite corner of Rectangle...`. Four ordinary lines; it asks for the next one until you right-click.

**`Tools > Polygon`:** `Select type of Polygon :` `Main Menu, Triangle, Square, Pentagon, Hexagon, Octagon, User Defined`. `User Defined` asks `Enter the number of sides defining the polygon to be drawn:`. Then `Digitize center of Polygon...` and `Now digitize where one of the corners will be located...`.

## Arcs: `Tools > Arc`

Menu `Main Menu, Fast Arc, Standard Arc, 3-Point Arc, Break Arc, Trim Arc`. It comes back after each arc. **Arcs run anticlockwise** from their first end to their second.

- **Fast Arc:** `Digitize center of arc...`, `Digitize where arc is to begin...` (this sets the radius), `Now digitze end of arc...`. Begin to the right of the centre and end above it, and you get the upper right quarter.
- **Standard Arc:** `Enter center of ARC...` click, `Enter length of radius...` type and Return, `Where is the arc to begin...`, `Where is the arc to end...`. Begin at the right and end below, and you get three quarters of a circle.
- **3-Point Arc:** `Digitize starting point of arc...`, `Digitize ending point of arc...`, `Digitize third point to define and complete the arc...`. The two ends come first. **The third point only fixes the circle:** the arc still runs anticlockwise from the first end to the second, so it may not pass through the third point. With the first end on the left, the second level with it on the right and the third above, the lower half is drawn. If you get the wrong half, give the ends in the other order.
- **Break Arc**: click the arc; `Select location of break ( or type number for equal # of divisions)...` click where it is to break.
- **Trim Arc:** click the arc; `Select location of trim...` click the direction, seen from the centre, where it should now end. The nearer end moves there, so an arc can be shortened or lengthened.

`Warning: Arc or circle radius set to zero.` means the radius point fell on the centre.

## Circles: `Tools > Circle`

- **Fast Circle:** `Digitize center of circle...`, `Now digitze radius of circle...` (click a point on the circle).
- **Standard Circle:** `Enter center of CIRCLE...` click; `Enter length of radius...` type, Return.
- **3-Point Circle:** click three points that lie on the circle.
- **Break Circle:** `Select circle or arc to break...`; `Select location of break ( or type number for equal # of divisions)...` type for example `4` and Return; `Where is the first break to occur...` click: the circle becomes four arcs. They may stay dotted until the screen is redrawn.

## Ellipses: `Tools > Ellipse`

- **Fast Ellipse:** `Digitize center of ellipse...`, then `Digitize horizontal axis of ellipse...`. This one click sets **both** half-axes: it is a corner of the box round the ellipse. Level with the centre gives `Ellipse not specified correctly.` and may leave a flat line.
- **Closed Ellipse:** click the centre, then type the horizontal half-axis (`Specify horizontal axis...`), the vertical (`Specify vertical axis...`) and `Enter Slope of major axis (degrees):`.
- **Open Ellipse**: as Closed, and also `Specify starting angle...`, `Specify ending angle...`.

## Bezier curves: `Tools > Bezier`

`Enter starting point of bezier...Right Button ==> Exit`; `Enter ending point of bezier...`; `Enter first control point of bezier...`; `Enter last control point of bezier...`. Mind the order: both ends first. A box then offers `Continue` or `Modify Bezier`. To modify: `Digitize control point to be modified...` click near a control point, move it (the curve follows) and click to set it down.

## Fillet: `Tools > Fillet`

`Select (digitize) first line to bracket fillet...`, `Select (digitize) SECOND line to complete fillet...`, `Enter radius of fillet...` (type, Return). The arc is drawn and both lines are trimmed to meet it. `Lines are parallel, fillet not possible.` and `Same line selected.` ask you to choose again.

**The order of the two clicks matters.** The arc runs counter-clockwise from the first line to the second. In the wrong order you get a three-quarter loop the long way round: `Extras > Undo`, then pick the lines the other way about.

## Text: `Tools > Label`

The menu is `Main Menu, Insert Label, Move Label, Delete Label, Edit Label, Alter Label Para.`, a separator, then the settings for new text: `Height: 12`, `Rotation: 0`, `Font Type: Normal` (or `Draft`), `Font Modify: None` (or `Skewed`, slanted letters). Click a setting to change it: `Enter new value of Text Height:`, `Enter new value of Text Rotation:`. Height is in drawing units, rotation in degrees.

- **Insert Label:** `Digitize where Label is to be Placed...` click, then type and press Return: `Enter Label to be Inserted.  Press Right button to Exit.` The text starts at the click and runs to the right, above it. A click brings the menu back.
- **Move Label:** `Select Label to be Moved...` click it; it hangs on the pointer, `Click on LEFT button to complete move...`.
- **Delete Label:** `Digitize Label(s) to be deleted.  Right Button to Exit.` (`No labels present.  Deletion not possible.`)
- **Edit Label**: `Digitize label to be altered...`, then `Edit Label using keyboard.  Press Right button to Exit.`
- **Alter Label Para.:** prompt `Digitize label to be altered...` and a box `CANCEL`, `Change Height`, `Change Rotation`, `Change Font`, `Change Font Modify` for one existing label (`Enter new height for selected label:`, `Enter new angular position for selected label:`).

The full program is advertised with a font editor; the demo's menus have none.

## Dimensions: `Tools > Dimension`

The view is first enlarged so that the whole drawing fills the screen (`Extras > Zoom Default` brings back the start view afterwards; with a loaded drawing the view may stay as it is). The first time, the program may ask `Do you wish tbxCAD to select the optimum dimension height for your current drawing?` `Yes` / `No`. The menu bar then becomes `DIMENSIONING  Insert Dim  Edit Dim  Extras`. `Extras` on this bar holds `Main Menu` (the way out), `Redraw`, `Zoom`, `Zoom All`, `Pan`, `Measure`.

### Insert Dim

`Parallel, Horizontal, Angled, Vertical`, a separator, `Radius, Diameter, Angle`. The number is measured from the drawing and written with two decimals, with arrow heads and dash-dot extension lines.

| entry | clicks and prompts |
|---|---|
| `Angled` | `Select where ANGLED DIMENSION LINE is to begin...`, `Where is the ANGLED DIMENSION LINE to end...`, `Digitize where DIMENSION will be placed...` |
| `Horizontal` | `Select where HORIZONTAL DIMENSION LINE is to begin...`, `Where is the HORIZONTAL DIMENSION LINE to end...`, `Digitize the placement of the HORIZONTAL DIMENSION...` |
| `Vertical` | the same three with `VERTICAL` |
| `Parallel` | first `Select which LINE will be parallel to DIMENSION...`, then as above |
| `Radius`, `Diameter` | `Select Circle or Arc for dimensioning of radius...` (or diameter), click it; `Digitize where radius LINE is to be placed...` (or `diameter LINE`), then click where the number goes |
| `Angle` | `Specify FIRST line for which an ANGLE DIMENSION is desired...`, `Specify SECOND line to complete the angle...`, `Digitize where you wish to place the ANGULAR DIMENSION...` |

Use `Specific Location > End Of Entity` for the start and end points when the figure must be exact. With `Snap ON` the clicked points jump to the grid, and the figure is measured between the grid points.

### Edit Dim

| entry | what it asks |
|---|---|
| `Height` | `Select Dimension Height Option...`: `Cancel`, `Change All Existing`, `Change Specific Dim(s)`, `Change Current Height`. Then `Enter new value:`; for specific ones, click them (left = more, right = done) |
| `Arrow Size` | the same choices for the arrow heads: `Enter New Arrow Size Value:` |
| `Arrow Direction` | `Select Dimension which is to have arrow direction changed...` |
| `Follow Line` | `Select Dimension which is to follow line...` |
| `Auto/Non-Auto Loc.` | whether the program places the number or you do: `Select Dimension which is to be affected...`, `Digitize where the dimension value should be located...` |
| `Scale Dimensions` | `Inches to Millimeters`, `Millimeters to Inches`, `Feet to Inches`, `Inches to Feet`, `User defined Scale` (`Enter New scaling factor (ie. feet to inches ->12.0):`), `Restore Original Scale`. Changes the numbers written, not the drawing |
| `Delete` | `Digitize (Left Button) dimension(s) to delete (Right Button to EXIT)` |
| `Move` | `Select dimension to be moved...`, `Digitize new location for DIMENSION...` |
| `Fix` | decimal places: the default, one existing dimension, or all of them |

## Hatching: `Tools > Xhatch`

Menu `Main Menu, Enter Xhatch, Delete Xhatch, Xhatch Spacing: 20, Xhatch Angle: 45`. The hatch lines take the current line thickness, so set it back to 1 first.

- **Enter Xhatch:** capture the closed outline (`WINDOW` or `DIGITIZE`, see Editing). It fills with lines. The area must be completely closed: `Select area to be filled.  Must be totally enclosed.`.
- **Delete Xhatch** removes hatching.
- **Spacing** is in drawing units; **Angle** runs from -90 to +90 degrees: `Enter new Xhatch Angle(-90 to +90):`.

## Editing: the `Edit` menu

### Choosing what to edit

Every edit command first asks `Select Type of Capture Desired...`:

- `WINDOW`: `Enter top left corner of Window...`, `Enter bottom right corner of Window...`. Takes what lies **wholly inside** the window. (A label can be taken when only its starting point is inside.)
- `DIGITIZE`: `Press LEFT button to select entity(s) - RIGHT to end`. Click entities one by one. `Entity already selected...` if you repeat one.

What was taken turns dotted.

### The commands

- **Copy:** capture; `Select Type of Copy Desired...` `DRAG` or `DIGITIZE`. `DRAG`: the block hangs on the pointer by its lower right corner; `Click on LEFT button to complete copy...`; then `Do you wish Another Copy ?` `MORE COPIES` / `CANCEL`. `DIGITIZE`: `Select an origin for the copy within captured block...`, `Select location of copy...`, which places it exactly (combine with Specific Location). Too large a block gives `Graphic window too large to DRAG. Zoom Out and try again.`.
- **Move:** the same, with `Click on LEFT button to complete move...`.
- **Move to Layer:** capture; `Enter new layer for captured block of entites:` type the number and Return; `Do you wish to make layer #3 visible?` `Yes` / `No`. The entities stay dotted until `Redraw`. With `Yes` the new layer is visible but **not active**, so what you moved cannot be edited until you `INSTALL active layer`.
- **Delete:** capture; `Proceed With Deletion ?` `PROCEED` / `CANCEL`. A dotted ghost stays on screen until a redraw. `Extras > Undo` brings the entities back.
- **Rotate:** first a box `ROTATION:` `Single Rotation` / `Multiple Rotation`, **then** the capture. `Select a center of rotation for the captured block...` click; `Enter degrees of rotation (counter clockwise):` type and Return. The turned copy appears (labels turn too), then `Do you wish to delete the original?`: `PROCEED` deletes it, `CANCEL` keeps it. *Multiple* asks `Enter degrees of rotation between each copy:` and `Enter number of rotations to be performed:`.
- **Mirror:** the mirror line comes first: `Insert mirror (line)...` with a menu of ways to draw it (`Simple, Horizontal, Vertical, Angled, Perpendicular, Parallel, Tangent`). Draw it as you would that kind of line; it shows dashed. Then capture. The mirrored copy appears at once, the original stays (no question is asked) and the mirror line goes. A label inside the window was not mirrored.
- **Scale:** capture; `Enter Scaling factor:` type (2 doubles, 0.5 halves) and Return. No base point is asked: the copy keeps the **centre of the captured block**, and labels are scaled with it. Then `Delete Original Entities?`: `PROCEED` **keeps** the original, `DELETE ORIGINAL` deletes it. Note that `PROCEED` means the opposite in Rotate.
- **Scale X**, **Scale Y:** the same, with `Enter X Scaling factor:` (or Y), stretching in one direction. Circles become ellipses and arcs elliptical arcs. Labels are not copied.
- **Project:** capture; `Select focus for Projection...` click a point; `Do you wish projection rays to be shown?` `YES` / `NO`; `Enter Scaling factor:`. A copy is drawn scaled towards the focus (0.5 puts it halfway), with `YES` joined to the original by rays. The original stays; the label was not copied.

`Extras > Undo` (or the `Undo` key) takes back changes one at a time, without limit.

## Settings: the `Setup` menu

- **Line Style** (`Select new line style desired...`): a menu headed `Main Menu` with six styles drawn in it (solid, dashed, dotted, dash-dot, widely spaced dashes, dash-dot-dot; a tick marks the current one), and `Line Thickness`: `Enter new line thickness value (1 to 15) :` type and Return. The sample box in the menu bar shows the style and thickness. These apply to lines drawn from then on.
- **Grid Options** (`Select Menu Item to Change...`): `Main Menu`, `Show Grid` (dots appear; a tick shows it is on), `Snap ON` (clicked points jump to the grid; a tick shows it is on), `Grid Spacing: 10` (`Enter Grid Spacing:`). `Grid too small to show` when zoomed far out.
- **Layer Options** (`Select Layer Option...`): `Main Menu, INSTALL visible layer, INSTALL active layer, REMOVE visible layer, REMOVE active layer, CHANGE working:0, VIEW layer status`.
  - `CHANGE working`: `Enter New Working Layer:` type a number and Return. New entities go there; the menu bar shows `Layer: 5`.
  - `REMOVE visible layer`: `Enter layer no. that is to be invisible (Enter -1 for all layers):` type the number and Return without clicking first. After `Redraw` that layer is gone from the screen.
  - `VIEW layer status` shows a `LAYER STATUS` box: each layer in use with `V` (visible) and `A` (active), and the working layer (at the start `0 VA`; a layer that entities were moved to shows `3 V`). `Press mouse button to continue...`
  - There are up to 254 layers. A *visible* layer is drawn; an *active* one can be edited. A visible but inactive layer is safe from Delete, Move and so on: put walls on one and move furniture on another. The INSTALL and REMOVE entries ask for a layer number, `-1` meaning all layers.

The program's texts also hold a `Screen Color` setting (`Enter new color for background (R,G,B):`) that the monochrome menu does not show.

`Files > Save Settings` keeps settings for next time: thickness, grid spacing, `Snap ON` and `Show Grid` come back after a restart (see Files).

## Looking and measuring: the `Extras` menu

`Zoom, Zoom All, Zoom Default, Vector Pan, Window Pan [Help], Measure, Redraw [Clr Home], Undo [Undo], Calculator, Status, Purge System, High-Lite Entity`.

- **Zoom** (`Select Zooming Action:`): `Main Menu, Zoom IN, Zoom All, Zoom OUT, Zoom Scale, Zoom Default, Set Default`. `Zoom Default` returns to the view you started with, or to the one you recorded. IN and OUT ask for a window (two corners); `Zoom Scale` asks `Enter Scaling factor for Zoom (0 - for Default):`; `Set Default` records the present view (`Default zoom setting recorded.`). `Inward Zoom Limit Reached.` is the closest view. For `Zoom OUT` give both corners with the left button.
- **Zoom All:** fits the whole drawing on the screen.
- **Vector Pan:** `Enter start point of panning (scrolling) vector...`, `Enter end point of panning vector...`. The view moves from the first point towards the second, so the drawing slides the opposite way.
- **Window Pan** (`Help` key): `Move screen over area of interest...`. The drawing is shown enlarged and moves with the mouse; click to return to the previous scale at the new place.
- **Measure** (`Select type of measurement desired:`): `Main Menu, Length of Line, Horizontal Distance, Vertical Distance, Point to Point, Angle Between Lines, Fix`. Point to Point: `Specify starting point of measurement:`, `Specify ending point of measurement:`, answer `The distance measured is 200 units.` The others pick a line, two points or two lines. `Fix` sets the decimal places: `Enter new 'Fix Decimal' place value (0-8):`.
- **Redraw:** clears ghosts and dotted outlines.
- **Calculator:** digits, `.`, `=`, `+ - * /`, `AC`, square root and two more function keys, clicked with the mouse. It also knows logarithms (`Logarithm only for numbers greater than zero`).
- **Status:** a box of `ITEMS  Entries  [Max]` for `Lines, Circle, Ellipse, Bezier, Dimension, Labels, Actions` (undo steps). `Circle` counts arcs too. With 4 MB the maxima were 33210 lines, 11070 circles, 3690 ellipses, 369 Beziers, 1845 dimensions and 1845 labels. Click outside the box to close it.
- **Purge System**: throws away deleted entities for good: `System purged of deleted entities. No undo possible.`
- **High-Lite Entity:** `Digitize entity to be highlited...` click; the entity turns dotted and the prompt line reads, for example, `Entity Type: LINE     Layer No: 5  Right button to Exit.`

## `Display` menu

`Labels Not Visible`, `Xhatch Not Visible`, `Dims Not Visible`: hide text, hatching or dimensions to redraw faster; choose again to show them. `Edge Panning Off`: see "Mouse, menus and keys".

## `Desk` menu

`About tbxCAD` shows the start box. `Accessories` opens GEM desk accessories, or says `Desk Accessories Not Available on this Resolution.`.

## Files

| `Files` entry | in the demo |
|---|---|
| `New` | `Create a new drawing?` `YES` / `NO`; if there are changes, then `Warning!!! Changes have been made to this drawing. Do you wish to save the changes?` `NO` clears the drawing |
| `Save`, `Block Save`, `METAfile` | About box only; nothing is written |
| `Load` | file selector, `Select file to be Loaded:`, `*.TBX`. The drawing on screen is replaced without a question. `Not a tbxCAD file.` for anything else |
| `Block Load` | file selector for `*.BLK` symbol files. `Select Type of Block Placement Desired...`, place it, `Do you wish more copies?` `More Copies` / `Done` |
| `Save Settings` | writes `TBXCAD.DEF` at once, without asking |
| `Quit` | `Are you sure you wish to quit tbxCAD` `YES` / `NO` |

To open a drawing: `Files > Load`, clear the name line with `Esc` (this is the GEM file selector, not the program), type the name, Return. The view is not fitted to the drawing: use `Extras > Zoom All`. All three samples open: `OFFICE.TBX` (an office plan with furniture, labels, hatched walls and dimensions), `TRAIN.TBX` (a locomotive seen from the side) and `BEV_GEAR.TBX` (a bevel gear in cutaway, of the newer version `-4`).

### The files

**`.TBX`** is plain text, one number per line: a version (`-2`, or `-4` in newer files); then the lines (a count, then eight values each: x1, y1, x2, y2, slope, intercept, attribute, layer); circles and arcs (centre x, y, radius, start and end angle in tenths of a degree, attribute, layer; 0 and 0 is a full circle). The attribute is 16 x line thickness + style number (17 = thin solid, 18 = thin dashed, 81 = solid, 5 thick). After these come the ellipses; Bezier curves (four points and a zero); labels (position, two numbers, height, text); then dimensions, hatching and settings. Vertical lines are stored with slope 40000.

**`TBXCAD.DEF`** is a short text file of settings in the same style: line attribute, grid spacing, text height, hatch spacing and angle, the folder paths and others. The program reads it at start-up.

### DXF files: `TBX_DXF.PRG`

A separate program on the disk. Run it, choose the `.DXF` file; it writes a `.TBX` of the same name, which the demo loads. It counts `Lines, Circles, Arcs, Polylines, Strings, 3D Objects, Errors skipped`.

- Converted: LINE, CIRCLE, ARC, POLYLINE (as separate lines), TEXT, 3DFACE (as lines).
- Lost: layers, colours, line types, text rotation, Z heights, the closing segment of a closed polyline, the fourth side of a 3DFACE, POINT, SOLID and ELLIPSE.
- **The first TEXT of a file is lost.** Add a dummy text ahead of the others.
- **Convert one file per run.** A second conversion in the same run gets empty entries left over from the first.
- `No entities found in source file!` means nothing could be read, or the name was wrong.

## Traps

1. **Nothing can be saved in the demo.**
2. **Do not press `Esc` to abort a command**, whatever the help says: the program can crash (`Panic: Address Error`). Use the right button and `Main Menu`.
3. **Trim to Intersection can lead to the same crash** when you leave it and go on with other line commands. The drawing is lost.
4. **Edge panning** moves the drawing when the pointer touches an edge. Turn it off; while a command waits for a point it can scroll even then. `Zoom All` or `Zoom Default` brings the drawing back.
5. `PROCEED` to the question about the original means **delete it** after Rotate (`PROCEED` / `CANCEL`) and **keep it** after Scale (`PROCEED` / `DELETE ORIGINAL`).
6. An `Angle` dimension crashed the program once (`Panic: Address Error`), after a `Multiple entities found...` box. The drawing is lost.
7. A right click where a length is wanted is taken as a length, and draws a line you did not mean: remove it with `Undo`.
8. In line drawing, `X:` `Y:` are measured from the line's first point, not from the origin.
9. The pointer jumps back after many menu choices.
10. The drawing comes out "selected" (dotted) after several commands; `Redraw` cleans the screen.

## Buying the full version

The help file prices tbxCAD at $69 Canadian or $59 US plus $5 shipping, from ABC Solutions, 4040 Creditview Road, Unit 11-151, Mississauga, Ontario L5C 3Y8, telephone (416) 824-8484. Those are 1993 details.
