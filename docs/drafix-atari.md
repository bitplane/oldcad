# Using Drafix 1.00 (Atari ST, 1988)

[![A delivery bicycle with its chain guard](pictures/drafix-atari.png)](https://youtu.be/d8RnEPWeYrs)

Drafix 1 is a two-dimensional drafting program from Foresight Resources Corp., brought to the Atari
ST from the PC. You draw lines, arcs, shapes, notes, dimensions and hatching to real sizes on a
drawing sheet, keep parts on layers, make symbols, and save the drawing as a `.DWG` file. It is
worked almost wholly with the mouse, from rows of words along the top of the screen.

Ian Chadwick reviewed the Atari version in ST-Log issue 30, April 1989. The program shipped with three
printed manuals: an introduction and installation guide, *Getting Started*, and a *Technical Reference
Guide*.

There's a [film of drawing a chain guard for a delivery bicycle](https://youtu.be/d8RnEPWeYrs) in it.

## Read this first

- **The mouse has three actions:** left button, right button, and **both buttons together**. The
  panel at the lower left says what each of them does at this moment.
- **Right button gets you out.** Most commands repeat until you cancel them, and while a command is
  waiting for a point, the pointer stays inside the drawing area. Cancel before you go to a menu.
- **The file name field keeps the last name.** What you type is added to it. Remove the old name
  with Backspace first; Escape is not enough.
- **Notes can all come up in one font.** In the **Fast font** display mode a redrawn drawing shows
  every note in the current font, so a loaded drawing may look all Block. Nothing is lost: choose
  **Params > Font > Mode > Detailed font**, then **Display > Redraw**.
- **Setting Extent overrun to 0.25 crashes it** (Params > Dimens > Lengths). It also crashed once in
  **Draw > Dimen > Contin** with no linear dimension to carry on from, so draw one first.
- **A typed point far off the sheet can crash it.** On the 17 by 11 inch B sheet, a line typed from
  `-20,-10` to `20,10` closes the program. From `-10,-6` to `10,6` works.
- **Save often.** Under the EmuTOS system a bus error can also strike
  while a pick list is opening.
- **Pen 0 is White.** On a monochrome screen, anything drawn or changed to pen 0 disappears from
  view.

## Getting it running

The program is `DFX.PRG`. It needs its configuration file `DFX.CNF` and the font files
`DFXF*.FNT` in the folder it is started from. The set also holds `DFXSETUP.TOS` (chooses screen,
pointer, plotter and printer), `DFXPORT.TOS` (converts drawings to and from text) and some sample
drawings.

To run it today, use the Hatari emulator with a monochrome monitor; EmuTOS 1.3 works as the ROM.
An ST with 4 MB, with the program folder mounted as hard disk C:, shows the editor at 640 x 400.
Start `DFX.PRG` from its own folder. `DFXINIT.BAT` is left over from the PC and isn't needed. The
program was sold for colour and monochrome ST screens; everything here is the
monochrome one.

## The screen

- **Top line:** File, Params, Display, Draw, Erase, Modify, Group, Copy, Check, Mask. Click a word
  and a second line of words appears under it; many of those open a third line. The last lines
  chosen stay open, so you can pick a related command with one click.
- **Left side, top:** **Pen #**, **Lintyp**, **Layer**: the pen, linetype and layer for what you
  draw next.
- **Left side, middle:** the point mode (**Coord, Rel, Polar, Gridpt, Endpt, Intsec, Midpt,
  ArcCen, OnItem**), which says how a click is turned into a point. Below it, how angles
  (**2pt, 3pt, Item**) and distances (**2pt, Item**) are picked for the Check menu.
- **Lower left:** the button panel, three upright columns naming what the mouse will do now: the
  left column is the left button, the **middle column is the right button**, and the right column is
  both buttons together.
- **Middle:** the drawing. You start with a blank B sheet (17 x 11 inches) with a grid of dots and
  crosses, and a large cross at the origin in the centre. x grows to the right and y upwards.
- **Bottom:** prompts and questions, the **dial** showing the x and y of the pointer, free memory
  and the clock.

## Mouse and keyboard

In this manual **left**, **right** and **both** mean the mouse buttons. The usual pattern is left
to do the thing named first, right to **Cancel** or end, and both for the extra choice (for
example *Move*, *Flip*, *SetRad*, *Filled*). Many results are first shown as a preview that you
**Accept** with left or **Reject** with right.

- **Pick lists** (units, linetypes, fonts, markers and so on) open with a question-mark pointer.
  Move until the row you want is highlighted and press left. Right cancels.
- **Values** appear as a prompt ending in a colon, for example `Circle radius - 0.500" :`, with
  **Set** and **Okay** in the button panel. Type the number and press Return, or press right
  (**Okay**) to keep the old value.
- A few questions, such as the scales (`Scale [Drawing: Actual]`, the symbol scaling factor),
  show a value without waiting for typing: press **Set** (left) first.
- **Verify** questions, such as `** VERIFY save drawing`, are answered with a left press anywhere
  to go on, or right to cancel.
- `Push any key to continue.` wants a key, not the mouse.

The program ignores the function, Help and Undo keys.

## A first drawing

1. Start `DFX.PRG`. **Gridpt** is highlighted at the left, so clicks land on grid points; watch the
   dial to see where you are.
2. **Draw > Shape > Box.** Click one corner, then the opposite corner. At `Open or Filled?` press
   left (Open). The command waits for another box; press right to end it.
3. **Draw > ArcCir > Circle.** Press both buttons (**SetRad**), type `1`, press Return. Click the
   centre, then press left to accept. Press right to end.
4. **Draw > Line > Single.** A line starts wherever you last left off. Move to your start point and
   press both buttons (**Move**). Click the next points one after another; each gives a line. Press
   right to end.
5. **Draw > Note > Height**, type `0.5`, Return. Then **Draw > Note > Enter**: type a line of text,
   Return, and Return again on the empty line. Click where it goes and press left (**Okay**). At
   the next text prompt press Return on the empty line to leave.
6. **Draw > Dimen > Horiz.** Click the two bottom corners of the box as the extension points, then a
   point where the dimension line should run (at the two corners the panel reads **1stExt** and then
   **2ndExt**: press left). The measured length is offered as the text: press
   Return, Return again on the empty line, wait for **Accept / Reject** and press left. Press right
   to end.
7. **File > Drawing > Save.** Press left at the question, clear the name field with Backspace, type
   a name of up to eight characters and press Return. `.DWG` is added.
8. **File > End**, then left.

Next time, start the program, choose **File > Drawing > Load**, press Return at
`Select file name - C:\*.dwg` to list the drawings, and click yours.

## Placing points

Choose the point mode at the left. You can change it while a command is waiting for a point.

| Mode | Prompt | What you do |
| --- | --- | --- |
| Gridpt | `Select grid coordinate` | Click; the point snaps to the grid lock spacing (0.125" at first). The normal mode. |
| Endpt | `Select item endpoint` | Click near an end of an item; that end is used. |
| Intsec | `Select 1st item of intersect`, then `2nd` | Click two items; their crossing point is used. |
| Midpt | `Select arc or line midpoint` | Click a line or arc; its midpoint is used. |
| ArcCen | `Select arc or circle center` | Click an arc or circle; its centre is used. |
| OnItem | `Select point on line or arc` | Meant for a point lying on an item. |
| Coord | `Enter absolute coordinate >` | Type `x,y`, Return, then press left to accept. |
| Rel | `Enter relative coordinate >` | Type `dx,dy` from the last point, Return, left. |
| Polar | `Enter polar coordinate >` | Type `distance,angle`, Return, left. |

The two numbers are separated by a comma. One number alone gives
`Values must be separated by a comma`. The program's messages show that typed values may carry
units (inches, feet, meters, cm, mm, degrees, radians) and may be written as sums with
parentheses. While a typed-coordinate prompt is up the pointer doesn't move; right
leaves the command.

Angles are in degrees unless you change the units, and positive angles turn anticlockwise.

## Pens, linetypes and layers

Click **Pen #**, **Lintyp** or **Layer** at the left and pick from the list; what you draw from
then on has that value. To change things already drawn, use the [Modify](#modify) menu.

- **Pens** are numbered 0 to 15. In monochrome pen 0 is White and 1 to 15 are Black. The number
  also says which plotter pen is used. Default: 1.
- **Linetypes:** 0 Solid, 1 Short dash, 2 Long dash, 3 Centerline, 4 Phantom, 5 Dotted, 6 Divided,
  7 Border.
- **Layers** are numbered 0 to 255, listed as sixteen ranges of sixteen. Pick a range, then a
  layer. A tick marks layers that have something on them. Layers and ranges can be named
  ([Params > Layer](#layer)) and hidden ([Mask > Layer](#mask)).

## Draw

Eight groups: **Ptmark, Note, ArcCir, Line, Shape, Symbol, Dimen, Hatch**.

### Ptmark (point markers)

A point marker is a small mark at a point.

- **Select:** choose the marker. The list has Cross +, Cross x, Box, Diamond, Circle,
  Solid box, Solid diamond, Solid circle, Omega cross, Hemi cross, Break mark, several arrows,
  Crosshair and others. The default is Cross +.
- **Size:** `Marker size - 0.125" :`. Type the new size.
- **Angle:** `Marker angle - 0.000°`. Turns the marker; it makes no difference to a round one.
- **Enter:** `Select marker position`. Click to place one. To place more, choose Enter again.
- **Align:** `Select line or arc`. Click one and a preview of the marker appears on it, with
  **Okay**, **Cancel** and **Flip**.

### Note (text)

- **Enter:** type a line at `Enter note (empty line to stop).` and press Return, then Return on an
  empty line. `Select note basepoint -`: click the place. **Okay** (left) keeps it, right cancels,
  both (**Move**) lets you choose another place. The prompt for the next note follows; Return on
  the empty line ends.
- **Align:** like Enter, but after the basepoint it asks `Select note alignment direction -`; click
  a second point and the text runs towards it.
- **Angle:** `Note angle - 0.000°`; type the angle for the notes that follow.
- **Height:** type the text height in drawing units. The default, 0.125", is only a few pixels high
  with the whole sheet on screen; zoom in or use a larger height.
- **Just:** where the text sits on its basepoint: Left side, Centered or Right side.
- **Font:** Block, Slant, Santura Bold, Century Bold, Century Bold I, Cursive Bold, Greek / Math,
  Gothic Bold, Santura, Century, Century Italic, Special.

Set height, angle, justification and font **before** entering the note. Each note is saved with its
own font. To see them that way after loading, use **Params > Font > Mode > Detailed font** and
redraw.

### ArcCir (arcs and circles)

Each arc or circle is previewed; **Accept** with left, cancel with right. Where there is a
**Flip** (both), it mirrors the arc to the other side.

- **3ptArc:** `Startpoint of 3Point Arc`, `Endpoint of 3Point Arc`, `Point on Arc`.
- **2ptArc:** first set the included angle: at `Arc startpoint or set arc angle` press both
  (**Setang**) and type it (default 180°). Then click the start and the end.
- **Cen2pt:** `Arc center`, `Arc starting edge and radius`, `Arc ending edge direction`.
- **Circle:** `Center circle or set radius`. Both (**SetRad**) sets the radius (default 0.5");
  click the centre, accept, and go on placing circles of that radius.
- **2ptCir:** a circle from two points. At `Circle center or diameter point` left (**Center**)
  means you give the centre and then a point on the circle; both (**Diamtr**) means you give the
  two ends of a diameter.
- **Offset:** a concentric copy of an arc or circle at a set distance. At
  `Select reference arc or Set offset` press both (**Setoff**) to set the distance (default 0.25"),
  then click the circle. Flip chooses inside or outside.
- **Parato:** a concentric arc or circle through a point. Click the reference, then
  `Parallel arc point`.

### Line

- **Single:** connected lines. The first line starts at the current pen position, which is the last
  point used. Left draws to the pointer and goes on from there; both (**Move**) moves the pen to
  the pointer without drawing; right ends.
- **Double:** two parallel lines at once. First set `Double line width` and
  `Double line offset` (Set / Okay for each), then click points as with Single; end with right.
- **Tanto:** a line touching two circles or arcs. Click the first, then the second; which tangent
  you get depends on where on the circles you click.
- **Perpto:** click a line, then a start point; the new line runs from the point to the reference
  line at a right angle.
- **Parato:** click a line, then `Point on parallel line`; a line of the same length, parallel, is
  drawn through the point.
- **Offset:** a parallel copy at a set distance. At `Select reference line or set offset` press
  both (**Setoff**), type the distance (default 0.25"), then click just beside the line on the side
  where you want the copy.
- **Angto:** a line at an angle to another. At `Select reference line or arc` press both
  (**SetAng**) and type the angle. Click the reference line, then at `Direction of line` choose
  **Left** (left) or **Right** (both). The line starts at an end of the reference and its length
  follows the pointer.

### Shape

A shape ("poly") is one item made of several corners, open or closed, outlined or filled.

- **Box:** first corner, opposite corner, then `Open or Filled?`: left **Open**, both **Filled**,
  right cancels.
- **Poly:** pick Triangle, Square, Pentagon, Hexagon, Septagon, Octagon, or 10, 12, 16, 24 or 32
  sides. At `Polygon center or side`, left (**Center**) gives the centre first and then a point;
  both (**Side**) starts from a side. Then `Polygon side endpoint or midpoint`: left (**Endpt**) or
  both (**Midpt**) says what the point you click is. Then Open or Filled.
- **Ellipse:** `Ellipse axis startpoint`, `Ellipse axis endpoint`, `Point on side of ellipse`. Left
  (**Normal**) gives an ellipse; both (**Skew**) a slanted one. Then Open or Filled. An ellipse is
  stored as a shape with 24 corners.
- **Path:** turns connected lines into a shape. At `Beginning of path` press left (**Make**) on one
  of them. The new shape lies on top; the lines it was made from stay. Both is **Break**.
- **Fill:** `Select poly to fill or blank`: left **Solid** fills, both **Blank** empties, right
  leaves.
- **Close:** `Select shape to open/close`: left **Close** joins the ends, both **Open** removes the
  last side.
- **Undo:** breaks a shape into separate lines. `Pick poly to explode`: click its outline, then
  **Accept**.

### Symbol

A symbol is a group of items with a base point, placed as often as you like, each time with its
own size and angle. There are two kinds:

- a symbol **inside the drawing**, made with **Draw > Symbol > Save** (or Group > Save > Indraw);
  no file is written;
- a symbol **file** on disk (`.SYM`), made with **File > Symbol > Save** or
  Group > Save > Ondisk.

To make one inside the drawing: **Draw > Symbol > Save**. At `Select items to be used` choose
**Use Group** (the items you grouped) or **Use Visible** (all that shows). Click the base point
(`Select basepoint for indrawing symbol -`) and type a name. The original items stay, with a copy
of the new symbol laid over them.

- **Select:** choose the current symbol: **From Disk** (press Return at `*.sym` and click the file
  in the list; then use Enter) or **From Drawing**
  (click a symbol already placed; `Selected symbol - name`, Okay).
- **Enter:** click the insertion point; then **Accept** (left), **Reject** (right) or **Move**
  (both). It repeats until you press right at the insertion point.
- **Align:** place it turned towards a point. At `Select symbol insertion basepoint -` press both
  (**Align**) after pointing at the place, then click the point at
  `Select symbol alignment direction -`, and **Okay**.
- **Scale:** `Current symbol scaling factor is - 1.0000`. Press **Set**, then give two sizes:
  `Scale symbol from size -` and `Scale symbol to size -`. The factor is the second divided by the
  first: from 1 to 3 triples it, from 2 to 1 halves it.
- **Angle:** `Current symbol rotation angle is - 0.000°`. Type the angle and press Return.
- **Save:** as above.
- **SelLib:** choose the folder where symbol files are looked for, `Select symbol path`.

Scale and angle stay in force for later insertions.

### Dimen (dimensions)

A dimension is built from your clicks. Where the text is asked for,
`Dimension:  (Enter empty line to stop).`, the measured value is already filled in: press Return
to keep it (or edit it), then Return on the empty line, and **Accept** the preview. The result is
made of ordinary lines, markers and a note, so it doesn't update if you change the drawing, and it
is erased piece by piece.

- **Horiz, Vert:** click the two points to measure (the bottoms of the extension lines), then the
  place of the dimension line.
- **Parlel:** the same, with the dimension line parallel to the line through your two points.
- **Angle:** click the first line, the second line, `Select point on dimension arc`, then
  `Select location for dimension text`.
- **RadDia:** `Select Radius or Diameter dimension`: left **Radius**, both **Diamtr**. For a
  diameter, `Select Terminator location on Arc or Circle`: **In** (left) or **Out** (both) says
  which side the arrows sit, and you click a point on the circle. Then
  `Select angle and location of dimension`, accept the text (`R ...` or `D ...`), and
  `Accept text location, or move`.
- **Leader:** first type the label and end with an empty line, then
  `Select startpoint for Leader dimension` (the arrow end), then the text point; **Accept**.
- **Cenlin:** centre lines for a circle or arc: left **Select**, click it, **Accept**. Both
  (**Align**) is for lines at an angle.
- **Rotate:** a dimension measured along a direction you choose. At `Rotation angle` type the angle
  (say 30, Return), then pick the two points and the place of the dimension line as for Horiz.
- **Contin:** carries on from the linear dimension you have just made. At
  `Select Chain or Baseline dimension`, **Chain** (left) starts each new one where the last ended;
  **Baseln** (both) measures all from the first point. Then only the next extension
  point is asked for. Type Return at each text prompt; don't click. **Make a Horiz, Vert or other
  linear dimension first**, or the program may crash.
- **Ordin:** ordinate dimensions, measured from a zero point. At `Select point or Set origin` press
  both (**Set**) and click the origin. Then click a point (left, **Start**), and at
  `Select text point and x-y direction` click where the label goes: which way you go from the point
  picks the value, above or below for x (to the side for y). Press Return twice at the text, then **Accept**. It
  goes on to the next point.

At each extension point the panel offers **1stExt** or **2ndExt** (left), which draws that
extension line, or **NoExt** (both), which leaves it out. You may also be asked
`Do you want the first extension line?`. How dimensions look is set under
[Params > Dimens](#dimens).

### Hatch

Hatching fills the area bounded by the **grouped** items.

1. Group the outline (**Group > Region**, two corners around it, then left for All).
2. **Draw > Hatch > Pattrn** to choose a pattern, if you don't want the default: Iron (31), Steel
   (32), Brass (33), Plastic (34), FireBrick (35), Glass (36), Insulation (37), Aluminum (38),
   Clay, Diamond, Grate, Square grid, Triangle, Dashed, Dotted.
3. **Draw > Hatch > Build.** After `Building crosshatch...`, **Accept** or **Reject**.

With nothing grouped you get `Nothing in group to shade.` **Angle** (`Crosshatch angle`, default 0°,
which draws Iron as diagonals) and **Space** (`Crosshatch spacing`, default 0.100") change the
pattern; in the emulator the typed values didn't take.

The hatching is ordinary lines, often a hundred or more, so it is slow to erase one by one. Put it
on its own layer first and you can hide it.

## Working on several items: All, Group, Region, Item

Modify, Copy and some other commands ask what to work on, with a line reading
**All, Group, Region, Item**:

- **All:** everything.
- **Group:** the items in the working group (shown thick), built with the [Group](#group) menu.
- **Region:** click two corners, then `All in region or Limit -`.
- **Item:** click items one at a time; right ends.

**Limit** (both, where offered) narrows the choice: by layer, pen, linetype or item type
(point markers, lines, arcs and circles, notes, shapes, symbols), or by where the items lie:
inside & edges, inside only, outside & edges, outside only.

## Erase

- **All:** `** Do you really want to erase all items ?` Left is Yes. Grouped items may stay on
  screen; use Group > Clear first. Erasing a large drawing this way is slow, as it goes item by item.
- **Group:** erases the working group, after `** Do you really want to erase the group ?`
- **Region:** two corners, then All.
- **Item:** click items; each goes at once. Right ends.
- **Last:** removes the last item drawn.
- **Restore:** brings back what you just erased.

After erasing, traces of notes can stay on screen; **Display > Redraw** clears them.

## Modify

- **Layer:** pick the new layer (range, then layer), then All, Group, Region or Item.
- **Pen:** `New pen # - 0  0 - White`: **click the pen in the list**, then choose All, Group,
  Region or Item. Don't type the number: that gives pen 0, White, and the item vanishes from a
  monochrome screen.
- **Lintyp:** choose the linetype from the list, then the items.

### Stretch

- **Line:** the target comes first. `Select point to stretch to`, then `Select line to stretch`:
  left (**Stretch**) on a line moves its end nearer your click to the target. Both (**Project**)
  instead lengthens or shortens the line until it is level with the target. **Accept**. The target
  stays for further lines; right ends.
- **Region:** `Start basepoint -`, `End basepoint`, then two `Region corner -` points, then
  **Normal** (left) or **Revers** (both). With Normal, line ends inside the box move by the
  distance between the two basepoints while the other ends stay. Press right to leave.

There is no plain undo for a stretch, so save first.

### Bevel and Round

Both work on two lines that form a corner.

- **Bevel:** at `Select first line to bevel` press both (**SetBev**) to set
  `Bevel offset` (default 0.25"). Click the first line. The panel then offers **Trim** or **Add**
  for the second click: Trim shortens both lines to the bevel, Add keeps them and adds the bevel
  line. **Accept** or **Reject**. The bevel may appear on the other side of the corner from the one
  you meant, so check the preview before accepting. Trim sometimes gives no preview.
- **Round:** `Select first line or arc to round`; both (**Radius**) sets the radius (default
  0.25"). Click each line close to it but **slightly inside the corner**. A preview appears:
  **Accept**, **Reject** or **Flip** (both). If it shows the long way round, Flip gives the quarter
  round. Accept trims both lines to the arc.

### Trim

- **Edge:** `Select edge line or arc`, then `Select line or arc to trim`, clicking the part you
  want to **keep**. Accept. Trim more lines against the same edge; right ends.
- **Intsect:** trim two lines to their crossing, leaving a clean corner. Click the parts to keep;
  for the second, **Both** (left) trims both, both buttons (**First**) only the first.
- **Divide:** splits two lines where they cross, without removing anything.
- **Break:** `Select line to break`, then `Select break point`: a gap is cut, centred near the
  point. Both (**SetDis**) sets the gap width (default 0.25").
- **Channel:** `Select first channel point`, `Select second channel point`, then
  `Select line to cut`: the part of each line you click that lies between the two points is
  removed. Use it to open walls for doors.

### Symbol and Shape

- **Symbol > Undo:** `Select symbol to be undone`; breaks a placed symbol back into its parts.
- **Symbol > Replace:** `Select symbol in drawing to be replaced`, then `Replace single or all?`
  and puts the current symbol in its place.
- **Shape > Fill, Close, Undo:** the same as under [Draw > Shape](#shape).
- **Shape > Smooth:** `Select poly smooth or straighten`, **Smooth** or **Edge**.
- **Shape > Edges:** `Select poly to show or hide edges`, **Show** or **Hide**.

Smooth and Edges made no visible change in the emulator.

## Group

The **working group** is a selection that stays until you clear it. Grouped items are drawn thick.
A drawing can come back from disk with its group still set.

- **Clear:** empty the group. The items stay.
- **Item:** `Select items to add or remove`: left **Add**, both **Remove**, right done.
- **Region:** two corners, then **All** (left) or **Limit** (both).
- **Path:** `Select starting line or arc in path`: one click takes the whole chain of connected
  lines and arcs. **Add** (left) or **Remove** (both).
- **Save:** keeps the group as a symbol. Choose where, then click the base point and type a name.
  - **Ondisk:** writes a `.SYM` file.
  - **Indraw:** a symbol inside the drawing.
  - **SelLib:** choose the folder for symbol files, `Select symbol path`.

  An empty group gives `Nothing to save.`

## Copy

Each of these ends with the choice All, Group, Region or Item, and then **Copy** (left), **Exit**
(right) or **Move** (both): Copy leaves the original, Move takes it away. The new copy usually
becomes the group.

- **Align:** `Select align from basepoint`, `from direction point`, `to basepoint`,
  `to direction point`. The items are carried from the first base point to the second and turned
  so that the two directions match.
- **Mirror:** `Mirror axis basepoint -`, `Mirror axis endpoint -`.
- **Move:** `Start basepoint -`, `End basepoint -`. The copy is shifted by the difference.
- **Rotate:** click the basepoint, then **type** `Rotation starting angle -` and
  `Rotation ending angle -`; the turn is the difference (0 and 45 gives 45° anticlockwise).
- **Scale:** click `Scaling basepoint -`, then type `Scale items from size -` and
  `Scale items to size -`. From 2 to 1 gives half size.

## Check

These report on the drawing without changing it. Right ends.

- **Area:** area and perimeter. In the emulator it only ever answered `No area found`.
- **Angle:** pick the method at the left first. **2pt:** the angle of the line through two points.
  **3pt:** click a point, the corner, a second point; the order matters (the other way round gives
  360° less the angle). **Item:** the angle of a line, measured in the direction it was drawn.
- **Coord:** the x and y of a point, using the current point mode.
- **Dist:** **2pt:** distance between two points. **Item:** length of a line.
- **Item:** click something to see its type, pen, layer and geometry (end points, or centre,
  radius and angles; height and angle of a note; corners, filled and closed for a shape).
- **Symbol:** `Select item in symbol`; names the symbol.
- **Symlist:** lists the symbols in the drawing, or `No symbols present in drawing`.
- **Disk:** pick a drive to see the free bytes on it.

## Mask

Masking hides items from view without erasing them.

- **Item:** click items to hide (**Mask**). **Display > Redraw** if they still show.
- **Group:** hide the working group.
- **Region:** two corners, All, then **Mask** (left) or **Unmask** (both).
- **Layer:** pick a range and layer, then **Mask** or **Unmask**.
- **Clear:** show everything again.

## Params

Settings: **Layer, Project, Units, Scale, Sheet, Grids, Font, Dimens, Color**.

### Layer

- **Range:** name a range of sixteen layers: pick it, `Enter new range name -`.
- **Name:** name one layer: pick range and layer, `Enter new layer name -`.

### Project

Six fields, one after another: Title, Project, Company, Draftsman, Drawing #, Revision #. Type a
new text or press Return to keep what is there. They are saved in the drawing. The starting
values name the publisher (`Drafix 1`, `Micro CAD`, `Foresight Resources`, `lgp`, revision
`1.00`), so change them in your own drawings.

### Units

- **Angular:** Degrees (default), Deg Min Sec, Radians.
- **Linear:** Inches (default), Feet, Feet-inches, Meters, Centimeters, Millimeters, Inches
  fraction, Feet fraction, Ft-in fraction.
- **Precis:** how many places are shown, 1 to 0.0000001 (default 0.001). With fractional units the
  choices run from 1/2 to 1/128.
- **DecPt:** Period or Comma.
- **Leading:** whether numbers below one start with a zero (`0.500` or `.500`).
- **Dial:** what the bottom line shows: Absolute x,y; Relative x,y; Absolute Polar; Relative
  Polar; Dial off.

### Scale

`Scale [Drawing: Actual]`, at first 1: 1. Press **Set** and give `Drawing size` and then
`Actual size`. With 1 and 4 the drawing shows at a quarter of the size; the items keep their real
dimensions.

### Sheet

- **Origin:** where x 0, y 0 is: **Lower left**, **Center** (default) or **Select** (click the
  point).
- **Size:** A (8.5 x 11), B (11 x 17, default), C (17 x 22), D (22 x 34), E (34 x 44 inches),
  A4 to A0, or **Special size**, `Special size (length, width) -`. A preset takes effect at once;
  a special size is noted in the list but the outline on screen did not change in the emulator.
- **Margins:** left (default 0.750"), right, top (0.500") and bottom, each with Set / Okay.
  `Margins cannot be wider than paper`.

### Grids

- **On/off:** **Show grids** or **Hide grids**. Hiding them also makes redrawing quicker.
- **Origin:** click a point for the grid to start from. This moves the dots, not the drawing origin.
- **Aspect:** give the y and then the x grid distance; 2 and 1 makes the vertical spacing twice
  the horizontal.
- **Lock:** the spacing that clicks snap to (0.125").
- **Hilite:** spacing of the crosses (1").
- **Dot:** spacing of the small dots (0.125"). At that value they are too close to be drawn with
  the whole sheet on screen.
- **Curlock:** **Lock cursor** (default) makes the drawing cursor jump from grid point to grid
  point; **Free cursor** lets it follow the mouse, while clicks still snap.

### Font

- **Select:** the current note font (the same list as Draw > Note > Font).
- **Mode:** how notes are drawn on screen. **Fast font** (the usual setting) redraws every note in
  the current font; **Detailed font** draws each in its own. Redraw after changing it.

### Dimens

- **Lengths:** terminator size (default 0.125"), extension line break length, extension line
  overrun past the dimension line (default 0.094"; see the crash warning at the start), and
  minimum leader length.
- **Termtyp:** the arrowhead or mark at the ends, from the marker list (default Solid lg arrow).
- **Centyp:** the mark used at centres, same list.
- **Txtsize:** dimension text height (0.188").
- **Txtang:** **Unidirectional** (all text level) or **Aligned** (along the dimension line).
  Aligned has further settings: a text lock angle and which way round the text reads.
- **Txtloc:** **Above** the dimension line or **In** it.

### Color

In monochrome each choice is Black or White.

- **Backgnd:** the drawing background. Redraw to see it.
- **Grid:** grid dots and sheet outline. White hides them.
- **Menu:** menu text, then menu background (and border) colour.
- **Prompt:** prompt text, then prompt background colour.
- **Pen:** pick a pen 0 to 15, then its screen colour.

Choose with care: you can make menus, lines or prompts invisible.

## Display

- **Reset:** back to the whole sheet, unpanned.
- **Redraw:** draw the screen again.
- **Zoom:** `Zoom screen view`. To zoom in, press left at the middle of the new view and
  left again farther out: the second click sets its size. Both buttons is **Out**, which shrinks the view.
- **Pan:** `Pan view from`, then `Pan view to`.
- **Last:** the view before this one.
- **Save:** keep the view in one of eight slots, View #0 to #7.
- **Recall:** return to a kept view.
- **Full:** hide the menus and use the whole screen. Left brings them back.
- **Extent:** fit everything drawn to the screen.

## File

### Drawing

- **Load:** if something is open, `** VERIFY load drawing.  You have an active drawing`. Then
  `Select file name - C:\*.dwg`: press Return for the list, or erase the mask and type a name
  including `.DWG`; then click the file in the list.
- **Save:** `** VERIFY save drawing`, then `Drawing file name -`. If the file is there already you
  are asked `already exists.  Verify update` (**Update** or **Cancel**). Erase the old name in the
  field before typing a new one, or you get a name made of both.
- **Merge:** bring another drawing into this one. Pick the file, then answer
  `Merge rotation angle`, the merge scale (from size, to size) and
  `Select origin for Merged drawing`. In the emulator it ran to the end without
  anything appearing.
- **Delete:** pick a file; `CONFIRM DELETE of drawing file`.
- **Dir:** lists drawings.
- **SelLib:** choose the folder drawings are loaded from and saved to, `Select drawing path`.

### Symbol

- **Save:** writes a `.SYM` file. **Use Group** or **Use Visible**, then
  `Select desired basepoint for new symbol` and `Enter symbol filename -`. If the items contain
  symbols these must be undone first.
- **Delete:** remove a symbol file, after a confirmation.
- **Dir:** list symbol files.
- **SelLib:** choose the symbol folder.

### Slide

A slide is a picture of the screen, for showing; it can't be edited as a drawing.

- **View:** pick a `.PIC` file; it fills the screen. A mouse button brings the editor back.
- **Save:** `** VERIFY save slide`, then `Slide file name -`. It writes a 32,000-byte `.PIC`: a
  plain copy of the monochrome screen (the layout of a Doodle `.DOO` picture). The ST-Log review says to
  rename it for use in DEGAS.
- **Delete:** remove a slide file.
- **Dir:** list slides.
- **SelLib:** choose the slide folder.

### Library

A library is just a folder holding drawings, symbols or slides.

- **Create:** pick the drive, then `Enter library name -`. Give a full folder name with a
  backslash at both ends, such as `\CADLIB\`; without the last one you get
  `Improper library name`.
- **Open:** pick Drawing, Symbol or Slide library, the drive, and the folder.
- **Close:** pick the library type to close.
- **Delete:** delete a library folder.

### Plot

The plotter, its port and the printer are chosen with [DFXSETUP](#dfxsetup). The program drives
HP, Roland and Houston Instrument plotters.

- **Setup:** `Select Preference to Set`: Line types, Font types, Text fill, Poly fill, Pens. Under
  **Pens** are Map, Width and Velocity. The choices inside: line types and fonts drawn
  by the plotter's hardware or by the program; text filled always, by height or never; solid or
  barred shape fill; for each plotter pen the Drafix pen that uses it, its width (0.002 to 25 mm)
  and its speed (1 to 255).
- **Fit**, **Scale**: plot to fill the paper, or at the drawing's scale.
- **Start:** `Load 17.00 x 11.00 paper, <Enter> plot <Space> abort`. Space aborts, also during
  `Preparing plotter, Please wait!`

In the emulator, with no plotter to answer, nothing was sent.

### Print

- **Setup:** printer settings. It showed nothing in the emulator.
- **Screen:** `Check Printer and verify print screen`; **Print** or **Cancel**. Prints the screen
  to the configured printer. The ST-Log review mentions a bundled dot-plot program for better printed
  drawings on dot-matrix printers.

### End

`** VERIFY session end.  You have an active drawing`. **End** (left) returns to the desktop
without saving.

## DFXPORT

`DFXPORT.TOS` (version 1.00c, copyright 1986 Foresight Resources) converts between drawings and
text files. Run it from the desktop.

1. At `(E)xport ... or (I)mport ... (I/E)?` press **E** or **I**, without Return.
2. **Export:** type the drawing name (`PLAN.DWG`), Return, then the text file name (`PLAN.ASC`),
   Return.
3. **Import:** at `Optional blank template file (ENTER for none):` press Return, then type the text
   file and the name of the new drawing.

It does one conversion and leaves. The text file has CR LF line ends and gives the items with
their coordinates in drawing units, angles in radians. It may list them in another order, and a
drawing made by importing is not byte for byte the original. This is the simplest way to get
geometry out of Drafix into something else.

## DFXSETUP

`DFXSETUP.TOS` (version 1.00) writes `DFX.CNF`. First answer 1 (hard disk), 2 (two floppy drives)
or 3 (one). Then press a letter:

| Key | |
| --- | --- |
| A | Show the current configuration |
| B | Video display (keep Atari ST) |
| C | Pointing device: mice and tablets |
| D | Plotter: asks about a second serial port, then None, HP, Roland or Houston Instrument |
| E | Printer: None, IBM / Epson MX-FX-LX and other dot-matrix, HP ThinkJet, LaserJet |
| F | Drive list |
| G | Save and leave |
| X | Leave without saving; also goes back from the submenus |

## Files

| File | What it is |
| --- | --- |
| `*.DWG` | A drawing. Starts with the text `Drafix-II gpsi/lgp`. Holds the settings and project fields too, and the path it was saved as. |
| `*.SYM` | A symbol saved to disk |
| `*.PIC` | A slide: 32,000 bytes of monochrome screen |
| `*.ASC` | Text form, made and read by DFXPORT (any name will do) |
| `DFX.CNF` | Configuration, written by DFXSETUP |
| `DFXF*.FNT` | Lettering fonts |

The release the review saw had a utility for moving drawings between the PC and ST versions.

## Good to know

- Nothing is saved until you choose File > Drawing > Save. There is no general undo: **Erase >
  Restore** and rejecting a preview are what you have.
- A line starts at the last point used. Use **Move** (both) before the first line.
- To select by clicking, click near the item; the point mode doesn't have to be changed.
- If a command seems stuck, press right, perhaps twice.
- Dimensions, hatching and exploded shapes are loose lines. Give them their own layer.
- What it doesn't have: splines and curves, freehand sketching, stretching single points, and
  function-key macros, all found in the PC version of the time.
