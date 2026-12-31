# Using AutoSketch 2.0 (Acorn Archimedes, 1989)

[![A compass rose](pictures/autosketch-acorn.png)](https://youtu.be/cehmiEGtJN4)

AutoSketch 2.0 is Autodesk's small 2D drafting program, in its version for the Acorn Archimedes. It draws lines, arcs, circles, curves, boxes, polygons, filled areas and text, edits them, dimensions them, keeps them on 10 layers, reads and writes DXF, and plots. Its own `Information` box gives: release 2.0, 3 April 1989; by Ben Halpern, Kern Sibbald and John Walker; Archimedes conversion by David Thompson and Mike Somekh.

It is not a desktop (window) program. It takes over the whole screen, has its own menu line and dialog boxes, and returns to the command line when you quit.

There's a [film of drawing a compass rose](https://youtu.be/cehmiEGtJN4) in it.

## 1. Getting it running

### What you need
- The AutoSketch program disc (an 800K Acorn ADFS floppy, image name `AutoSketch2_0_Prog.adf`). The sample drawings are on a second disc and are not needed.
- An Archimedes, or an emulator. **RPCEmu with RISC OS 4.02** runs it: copy the whole disc into a folder or hard disc that the emulated machine can see. Under RISC OS 5 the disc's boot file stops with `Application may have gone wrong`.
- No key, serial number or password is asked for.

### Installing and starting
The disc holds `!SKETCH` (the program), `LIBRARY` (helper commands and fonts) and `!BOOT`. Its `!HELP` file says:

- From floppy: run `*SETUP0`, then `*SKETCH`.
- From hard disc 4: run `*SETUP4`, then `*SKETCH`.
- `*ASINSTALL` copies the program to a hard disc, `*ASFORMAT` makes a data floppy with the folders AutoSketch wants, `*ASRECONFIG` is the same as `*SKETCH /R`.

The scripts assume drive :0 or :4. If you copied the disc into a folder instead, type the same things yourself at the command line (press F12), or put them in an Obey file and double-click it. With the files in `HostFS::HostFS.$.AS`:

```
Set Sketch$Dir HostFS::HostFS.$.AS.!SKETCH
Dir HostFS::HostFS.$.AS
Lib HostFS::HostFS.$.AS.LIBRARY
WimpSlot -min 3072K -max 3072K
Run HostFS::HostFS.$.AS.!SKETCH.sketch
```

**The current directory matters.** AutoSketch saves drawings in a folder `SKD` in the current directory, and uses `BAK`, `DXF`, `PLT`, `SLD` and `SPRITE` in the same way for other files. Make these folders if they are not there.

Command line options: `*SKETCH /R` asks the set-up questions again, `*SKETCH /C` shows the set-up, `*SKETCH /?` shows help. A drawing name may follow: `*SKETCH [options] [filename]`.

### The set-up questions
At the first start you answer by typing a number and Return.

| question | choices |
|---|---|
| `Select pointing device:` | 1 `Arch mouse`, 2 `Keyboard cursor keys` |
| `Select display device:` | 1 `Mode 12 (640x256, Standard Monitor)`, 2 `Mode 20 (640x512, Multiscan Monitor)`, 3 `Mode 27 (640x480, VGA-type Monitor)` |
| `Select colour scheme:` | 1 `White background, red text`, 2 `Black background, red text`, 3 `Grey backgound, dark blue text` (spelt so), 4 `Blue background, white text` |
| `Select plotter:` | 1 No plotter, 2 Epson/IBM Graphics Printer, 3 Hewlett-Packard LaserJet, 4 Hewlett-Packard Plotter, 5 Houston Instrument Plotter, 6 PostScript Laser Printer, 7 Plotmate Plotter (BBC mode), 8 Roland DXY 880 |
| then, for some plotters | a model list (for Hewlett-Packard plotters 7220, 7470, 7475, 7550, 7580, 7585, 7586) and `Plot connection:` 1 Parallel port, 2 System printer, 3 Hardware handshake serial port, 4 File |

A good choice for an emulator: mouse, mode 27, white background, and for the plotter Hewlett-Packard, 7475, File.

**Keeping the answers.** They are saved in the file `SketchCfg` in a folder `Resources` in the root directory of the current disc (`$.Resources.SketchCfg`). If there is no such folder, you are asked every time: make one, and you are asked only once. To be asked again, use `*SKETCH /R` or delete the file.

## 2. The screen, the mouse and the keyboard

- **Top line:** the menus `Draw`, `Change`, `View`, `Assist`, `Settings`, `Measure`, `File`, then free memory and the clock.
- **Middle:** the drawing. With the standard settings it is 12 units wide and 9 high, with 0,0 at the bottom left.
- **Bottom line:** the current command and what it wants (`Line  Enter point:`), the coordinates if `Coords` is on, and the drawing's name, or `(Untitled)`. After `Open` this can be the start of the file's full path, cut short.

Click a menu name, then click an entry. A click of the left mouse button picks menu entries, points and objects. A command **stays active and repeats** until you choose another one.

In dialog boxes, click a box to tick it, or click a value box and type: what you type replaces the old value. Press Return (or click the small `OK` that stands beside the box while you type), then click the dialog's own `OK` or `Cancel`. A dialog must be answered before anything else works. `Escape` closes a dialog like `Cancel`. If a value box holds something the program cannot take and nothing else responds, click the small `Cancel` beside the box.

`View` and `Measure` commands can be used **in the middle of another command**: the bottom line then shows both names, and the first command carries on afterwards. A half-finished zoom is still waiting for its points even after you have picked something else.

### Keys
`F1` to `F10` are the function keys; the menus mark further entries `A1` to `A10`, which in AutoSketch for MS-DOS are Alt with a function key. This is the list as the menus give it.

| key | command | menu mark | command |
|---|---|---|---|
| F1 | Undo | A1 | Line |
| F2 | Redo | A2 | Polygon |
| F3 | Erase | A3 | Arc |
| F4 | Break | A4 | Circle |
| F5 | Move | A5 | Ortho |
| F6 | Copy | A6 | Grid |
| F7 | Stretch | A7 | Snap |
| F8 | Pan | A8 | Attach |
| F9 | Last view | A9 | Group |
| F10 | Zoom box | A10 | Ungroup |

The plain keys work (`F1` Undo, `F3` Erase, `F10` Zoom box). In RPCEmu, holding Alt with a function key did not give the `A` command (Alt+F1 did not choose Line): use the menus for those.

### Typing coordinates
When a point is wanted you can type it instead of clicking: what you type appears on the bottom line after the prompt; end it with Return.

| you type | meaning | example |
|---|---|---|
| `x,y` | a position in drawing units; decimals are fine | `1.25,1.3` |
| `r(dx,dy)` | so far right and up from the last point | `r(2,0)` |
| `p(distance,angle)` or `p(distance<angle)` | so far from the last point, in the direction of the angle in degrees (0 is to the right, 90 is up) | `p(2,90)` |

- The relative forms also work as the **first** point of the next line, measured from the last point you gave.
- **Typed points are not snapped**, so you can place points between snap positions. **Ortho does apply** to them: with Ortho on, `1,3` then `5,4` draws to 5,3.
- `(x,y)`, `distance<angle` without the `p`, and `r(2<30)` are refused with `Bad point specification.` After that message your text is still on the bottom line and new typing is added to it: choose the command again from the menu to start clean.

### Pointing with the keyboard
If you chose `Keyboard cursor keys`: the arrow keys move the pointer, **Insert** picks (Return does not), Page Down makes the steps smaller, Page Up larger, Home jumps to the menu line and End jumps back. This is from the supplement for the RM Nimbus version.

## 3. A first drawing, from empty paper to a saved file

A plate 8 by 5 units with four holes, two dimensions and a title.

1. Start AutoSketch. The paper is empty and the bottom line says `(Untitled)`.
2. Choose `Assist` then `Coords`, `Assist` then `Grid`, `Assist` then `Snap`. A dot appears at every unit, the pointer position is shown at the bottom, and clicks land on whole units.
3. **The plate:** `Draw` > `Box`. At `First corner:` click 2,2. At `Second corner:` click 10,7.
4. Snap must allow half units for the hole radius: `Settings` > `Snap`, set X Spacing to 0.5 and Y Spacing to 0.5 (click the value box, type, Return), `OK`. The grid dots now come every half unit too.
5. **The holes:** `Draw` > `Circle`. Click 3,3 (`Center point:`), then 3.5,3 (`Point on circle:`). The command repeats: do the same at 9,3, at 9,6 and at 3,6, each time with the second click half a unit to the right.
6. **Width:** `Measure` > `Horiz dimension`. At `Points to dimension:` click 2,2, at `To point:` click 10,2. At `Dimension line location:` click 6,1. The dimension reads `8.000`.
7. **Height:** `Measure` > `Vert dimension`. Click 10,2 and 10,7, then 11,4.5 for the line. It reads `5.000`.
8. **Title:** `Draw` > `Text`. Click 2,8 at `Enter point:`, type `PLATE`, press Return.
9. **Save:** `File` > `Save as`. Click the file name box, type `PLATE`, press Return, click `OK`. The drawing goes to `SKD.PLATE`, and the name appears at the bottom right.
10. **Leave:** `File` > `Quit`. If you started it from the desktop, the screen says `Press SPACE or click mouse to continue`: press space or click, and you are back. From the command line you get the `*` prompt.
11. **Open it again:** start AutoSketch, choose `File` > `Open`, find `PLATE` (the list shows 12 names at a time: `Page down` for more), click the small box to the left of it (a click on the name itself does nothing), then `OK`. The plate comes back with its holes, dimensions and title, and with the grid and coordinate display as you left them. After `Open` the bottom right shows the start of the file's full path, such as `HostFS.P>>`, instead of the bare name.

## 4. Drawing (`Draw` menu)

| entry | what you do |
|---|---|
| **Arc** | Three points: `Start point:`, `Point on arc:`, `End point:`. |
| **Box** | `First corner:`, `Second corner:`. A box is one object (a closed polygon). |
| **Circle** | `Center point:`, `Point on circle:`. |
| **Curve** | `First point:`, further points; click the last point a second time to end. The points are control points and the smooth curve follows them. |
| **Fill Region** | Click the corners, then the first corner again. The area is filled solid. |
| **Line** | `Enter point:`, `To point:`: one straight line. |
| **Part** | Inserts a saved drawing into this one: see section 9. |
| **Point** | One click makes a dot. With the grid on it looks just like a grid dot. |
| **Polygon** | Click the corners, then the first corner again to close. |
| **Text** | Click the start, type, press Return. |

New objects get the current colour, line type and layer.

## 5. Selecting and changing (`Change` menu)

**Selecting.** When a command says `Select object:`, click on the object. A click on empty paper instead starts a rectangle (`Crosses/window corner:`): drawn from **left to right** it is a *window* and takes objects wholly inside; drawn from **right to left** it is a *crossing* box and takes what it touches. How close a click must be is set by `Settings` > `Pick`.

| entry | what you do, and what happens |
|---|---|
| **Undo** (F1) | Takes back the last operation. |
| **Redo** (F2) | Puts it back. |
| **Erase** (F3) | Click the object; it is gone. |
| **Group** (A9) | Choose objects with a window, and more with another one. They are drawn dotted while being picked. **They become one object when you choose the next command**, so do that before you save. |
| **Ungroup** (A10) | Click a group to take it apart. |
| **Move** (F5) | Object, `From point:`, `To point:`. |
| **Copy** (F6) | The same, but the original stays. |
| **Stretch** (F7) | Draw a crossing box around the ends or corners to be moved, then `Stretch base:` and `Stretch to:`. What is inside the box moves, the rest stays, so a box can become a slanted shape. |
| **Property** | Click an object: it takes the current colour, line type, layer and so on. Which properties are changed is chosen in `Settings` > `Property`. |
| **Rotate** | Object, `Center of rotation:`, `Second point:`; the bottom line shows `(Angle: …)` as you move. |
| **Scale** | Object, `Base point:`, `Second point:`; the bottom line shows `(Factor: …)`. The base point stays still. The factor grows with the pointer's distance from the base point but is **not** that distance in drawing units (on the standard drawing, 2 units away reads 2.2): watch the figure. |
| **Mirror** | Object, then `Base point:` and `Second point:` of the mirror line. A mirrored **copy** is made and the original stays. |
| **Break** (F4) | Object, `First break point:`, `Second break point:`; the piece between is removed. Some objects answer `Cannot break this entity.` |
| **Chamfer** | `Select line(s):` click two lines; the corner is cut off at the distances in `Settings` > `Chamfer`. |
| **Fillet** | Two lines; the corner is rounded with the radius in `Settings` > `Fillet`. |
| **Box Array** | Copies in rows and columns: see section 10. |
| **Ring Array** | Copies around a circle: see section 10. |

Chamfer and Fillet work on two lines. On a box or polygon you are asked `The selected object is a polygon. This operation requires 2 lines. Convert polygon to line segments?` Answer `Yes`, then pick the two sides. Messages such as `Radius is too large.` and `Lines are parallel.` mean what they say.

After a change, leftover marks or half-drawn shapes are cleared by `View` > `Redraw`.

## 6. Looking around (`View` menu)

| entry | what it does |
|---|---|
| **Last view** (F9) | Goes back to the view before, for example after a zoom. |
| **Last plot box** | Shows the plot box; with none it says `No plot box found.` |
| **Zoom X** | A dialog `Zoom factor` asks for a `Magnification factor` (it opens at 1): 2 shows everything twice as large, about the middle of the screen. |
| **Zoom box** (F10) | Click two corners of the part to fill the screen. |
| **Zoom limits** | Shows the whole paper (the drawing limits). |
| **Zoom full** | Shows everything drawn, even outside the limits. |
| **Pan** (F8) | Click a point, then where it should go (`Pan reference:`, `Pan destination:`). |
| **Redraw** | Draws the screen again. |

## 7. Drawing aids (`Assist` menu) and settings

The `Assist` entries switch on and off:

A tick in the menu shows what is on.

- **Ortho** (A5): the second point is pulled level with or straight above the first, so lines go only horizontally or vertically. Typed points too.
- **Frame**: shows the control frame of curves, the straight lines joining the points you clicked.
- **Coords**: shows the pointer position at the bottom.
- **Grid** (A6): dots. If they would be too close: `Grid is too dense to display. Grid turned off.`
- **Snap** (A7): clicked points jump to the snap spacing.
- **Attach** (A8): a point picked on or close to an object jumps to its end point, midpoint, quadrant, centre or node, whichever kinds are on in `Settings` > `Attach`. Point at the object itself: **to get a circle's centre, click on the circle, not in its middle**. It wins over Snap.

A new drawing starts with the standard settings: Grid, Snap and Coords off, standard font, height 0.3. A saved drawing remembers Grid, Snap and Coords.

**Snap moves your click before the program looks for an object.** With Snap on, an object that lies between snap positions can be missed, both when selecting and with Attach: switch Snap off.

### `Settings` menu

| entry | dialog contents (standard values) | what it does |
|---|---|---|
| **Attach** | End point, Midpoint, Quadrant, Center, Node point (all On); Attach mode (Off) | click an `On`/`Off` to change it. Attach mode is the same switch as `Assist` > `Attach` |
| **Box Array** | `Point` (ticked) or `Fit`; Row distance 1, Column distance 1, Rows 2, Columns 2, Baseline angle 0 | with Rows 3, Columns 4 you get 12 objects; see section 10 |
| **Chamfer** | First and second chamfer distance, 0.5 | |
| **Color** | Red, Yellow, Green, Cyan, Blue, Magenta, Black; `Color code` (1 = Red to 7 = Black; black is standard) | colour of new objects |
| **Curve** | Drawing Segments 8; Frame Off | the number of straight pieces a curve is drawn with: on a curve with four control points, 8 gives a fair curve and 2 gives just two straight lines |
| **Fillet** | Fillet radius 0.5 | |
| **Grid** | X Spacing 0, Y Spacing 0, Grid On/Off | X and Y can differ, such as 2 and 1 |
| **Layer** | Layers 1 to 10, each with `Current` and `Visible` | see Layers |
| **Limits** | Left 0, Right 12, Bottom 0, Top 9: the size of the paper | the view does not change until you choose `View` > `Zoom limits` |
| **Line type** | Solid, Dashed, Hidden, Center, Phantom, Dot, Dashdot, Border, Divide, Dots; `Scale factor` 0.5 (length of the dashes) | |
| **Part base** | X and Y of this drawing's insertion point (0,0), or `Set by pointing` | see section 9 |
| **Pick** | `Pick interval` 1: how close you must point to select, in percent of screen height | at 10 you can pick a line from well away |
| **Property** | ticks for color, dimension units, font, layer, line type, text | only the ticked ones are changed by `Change` > `Property`: with color unticked a line takes the current line type and keeps its colour |
| **Ring Array** | `Point` or `Pivot point`; centre; Number of items 4, Included angle 360, Degrees between items 90; Draw clockwise; Rotate items as copied (ticked) | typing 6 items changes Degrees between items to 60 |
| **Snap** | X Spacing 1, Y Spacing 1, Snap On/Off | |
| **Text** | Fonts, Height 0.3, Angle 0, Width factor 1, Obliquing angle 0 | see section 8 |
| **Units** | Decimal (0 to 6 digits, 3 standard) with `Decimal suffix`, or Architectural (1/1" to 1/64", 1/4" standard) | see section 8 |

A grid spacing of 0 follows the snap spacing.

### Layers
There are 10 layers, numbered, without names. `Settings` > `Layer`: tick `Current` on the layer that new objects should go to, and take the tick off `Visible` to hide a layer. A hidden layer vanishes from the screen, even if it is the current one, so if a drawing seems to be empty, look here. To move an object to another layer, make that layer current and use `Change` > `Property`.

### Colour and line type
Choose in `Settings` > `Color` and `Settings` > `Line type` before drawing, or change existing objects with `Change` > `Property`. Colours matter for plotting, where they choose the pen.

## 8. Text and dimensions

**Text** is one line at a time; Return ends it, and very long text stops with `Maximum text length reached.`. Set the look in `Settings` > `Text` before typing:

- `Height`: in drawing units.
- `Angle`: turns the whole line, in degrees anticlockwise.
- `Width factor`: 2 makes letters twice as wide.
- `Obliquing angle`: slants the letters; 20 gives an italic look.

**Fonts.** The `Standard Font` is there from the start. `italicc`, `monotxt`, `romanc` and `romans` (the program's `SHX` folder also has `scriptc` and symbol files) are loaded like this: in `Settings` > `Text`, tick the font in the left list, click `Load Font`, then tick its name under `Pick Active Font`. `New` forgets the loaded fonts. `Fonts must be located in current directory`: the list shows what is in `SHX` there. If a drawing's font is missing, its text is shown in the standard font.

**Units.** `Settings` > `Units` decides how figures are written:

- Decimal with 1 digit and suffix `mm`: a dimension reads `5.0mm`; `Distance` answers `5.7`, without the suffix.
- Architectural with 1/8": one drawing unit counts as an inch; a dimension reads `5"` and a distance `5 5/8"`.

Set the units **before** dimensioning: dimensions already drawn keep their old text.

**Dimensions** are in the `Measure` menu:

| entry | picks |
|---|---|
| **Horiz dimension** | two points, then where the dimension line goes: measures the horizontal distance |
| **Vert dimension** | the same, vertical |
| **Align dimension** | the same, along the straight line between the two points |
| **Angle dimension** | `Select first line:`, `Select second line:`, then the place of the arc |

Numbers follow `Settings` > `Units` (`8.000` as standard; angles have a degree sign). If the text will not fit: `Text does not fit. You must enter a new text location.` Click where it should stand. After changes that move dimensions, AutoSketch may say that angular dimension text no longer fits, and to relocate it with `Change` > `Property`.

### Measuring without drawing

| entry | what you get |
|---|---|
| **Distance** | two points: `Distance is 5.657` |
| **Angle** | click the corner first, then a point on each side: `Angle is 90` |
| **Area** | click the corners (each is marked with a cross, the bottom line says `Next point:`) and click the first again to close: `Area = 12.000`, `Perimeter = 14.000` for a 4 by 3 rectangle |
| **Point** | the coordinates of a clicked point: `Coordinates: 3.000,2.000` |
| **Bearing** | the direction from a first point to a second, in degrees: `Bearing is 45` |
| **Show properties** | click an object: `Object type: Circle`, `Layer: 1`, `Color: 7 (Black)`, `Line type: Solid`; no sizes. For text also font, height, width factor and angles |

## 9. Parts

A part is nothing special: **any saved drawing can be inserted** into another.

1. Draw the symbol and set its insertion point with `Settings` > `Part base`: type X and Y, or tick the box beside `Set by pointing`, click `OK`, and click the point at `Part insertion base:`. Then save it.
2. In the other drawing choose `Draw` > `Part`, tick the file in `Select part file`, `OK`.
3. The part hangs on the pointer by its base point: click at `To point:`. Keep clicking for more copies.

The part's objects are copied into the drawing; changing the part's file later does not change drawings that used it.

## 10. Patterns: Box Array and Ring Array

Set the numbers first in `Settings` > `Box Array` or `Settings` > `Ring Array`.

**Box Array:** choose `Change` > `Box Array`, click the object. Show the column spacing with two points (`Column spacing  First point:`), then the row spacing with two points: the pointed distances set the spacing, and `Settings` > `Box Array` sets the number of rows and columns. A choice `Accept` or `Modify` appears: `Accept` keeps the copies, `Modify` lets you change the figures. With the standard 2 rows and 2 columns you get four objects in a rectangle.

**Ring Array:** choose `Change` > `Ring Array`, click the object, then click the centre (`Center point of array:`), then `Accept` or `Modify`. The standard is 4 items around the full circle. `Pivot point` in the settings is the other method, turning the copies about a point you give on the object.

## 11. Files (`File` menu)

| entry | what it does |
|---|---|
| **New** | Empty drawing, at once if nothing has changed. If the current one has changed you are asked `The current drawing has been modified…` with `Save`, `Discard`, `Cancel`. |
| **Ureset** | For changing floppy discs. It asks `Are you sure you want to mount new floppy (old undo file will be lost)` and warns `DO NOT CHANGE DISKS UNTIL PROMPTED`; `OK` or `Cancel`. |
| **Open** | `Select drawing file`. Tick the box beside a name, `OK`. Names in `<…>` are folders, `<^>` goes up. `Up`, `Down`, `Page up`, `Page down` scroll. |
| **Save** | Saves under the current name; an unnamed drawing is asked for a name. |
| **Save as** | `Save as file`: click the name box, type, Return, `OK`. |
| **Make DXF** | Writes the drawing as ASCII DXF into `DXF`. The drawing's name is offered; for an untitled drawing type one, or you get `Unable to open DXF file.` In a drawing with groups, a DXF made straight after `Open` has the drawing's disc path in the block names (such as `HOSTFS.YARD.SKD-G1`); after `Save as` they are just `SKD-G1` and so on |
| **Read DXF** | `Select DXF file`: tick the box beside a name, `OK`. The objects are **added to the drawing on screen**, so choose `New` first if you want only the file. Text DXF only: `BINARY DXF format is not supported.`; things it does not know are reported as `Ignored … entity.` The file must have a `TABLES` section. Save your work first, as AutoSketch can stop answering after `Error in DXF file on line ...`. |
| **Make sprite** | Saves the screen, or a part of it, as a RISC OS sprite in `SPRITE`. `OK` to the question means only a part, `CANCEL` the whole screen. |
| **Pen info, Plot area, Plot name, Plot** | See section 12. |
| **Information** | Version, authors and the current set-up. |
| **Game** | A board of eight columns headed `Get 4 in a row or fill column`, with the column numbers 1 to 8, `OK` and `Help`. You play against the computer as X. |
| **Make slide** | Saves the picture on screen as an AutoCAD slide in `SLD`. |
| **View slide** | `Select slide file`: shows the picture. It is only a picture, not part of the drawing: `View` > `Redraw` brings the drawing back. |
| **Quit** | Leaves, asking first if there are unsaved changes. Press Return at the `*` prompt for the desktop. |

### File types

| folder | RISC OS type | what |
|---|---|---|
| `SKD` | &DE9 | drawings (AutoSketch's own binary format, header `AutoSketch drawing database`; not the format of AutoSketch for MS-DOS or Windows as far as known) |
| `BAK` | | backup copies of drawings |
| `DXF` | &DEA | DXF |
| `PLT` | &DEB | plot files |
| `SLD` | &DEC | slides |
| `SPRITE` | &FF9 | sprites |

Keep names to 10 characters or fewer, the limit of Acorn discs of the time. On a disc that allows longer names, very long ones (16 characters) can be missing from the file list. To move drawings to other programs use DXF.

## 12. Printing and plotting

The device is the one chosen in the set-up questions (`*SKETCH /R` to change it).

- **Plot area** opens the `Paper Size` dialog (below) with `Create Plot Box` on and `Create Clip Box` off; the *plot box* marks in the drawing what is to be plotted. Keep only one visible: `More than one plot area is visible. Please hide or erase all but one.`
- **Plot name** (`Plot file name`) sets the name of the plot file; it offers the drawing's name.
- **Pen info** (`Pen Specifications`) sets a pen number and a pen speed for each of the seven colours. With the HP 7475 there are pens 1 to 6 and speeds 1 to 5; as standard every colour uses pen 1 at speed 5.
- **Plot** opens `Paper Size` (for an HP 7475: A 11 x 8.5 in., B 17 x 11 in., A4, A3; other devices offer up to A0 and E), `Inches` or `Millimeters`, `X Plot Size`, `Y Plot Size`, `Scaling` (`Drawing Units` = `Plotting Units`, 1 = 1 as standard), `Rotate by 90 degrees`, and buttons to make a plot box or clip box.

With the connection `File`, the output goes into `PLT` (HP-GL for a Hewlett-Packard plotter, PostScript for the PostScript choice). That is the easy way to get a drawing out of an emulator: convert or print the file on a modern machine. Messages such as `The Plot Box in the drawing is larger than the maximum size for this plotter.` or `Plot was truncated.` mean the scale or the paper must change.

If plots come out clipped: start a new drawing, make a plot box of the paper size with scale 1 = 1 and no rotation, zoom full, draw a box from 0,0 to just beyond the plot box, plot it, and measure what your device really printed.

## 13. Traps

- **Asked the set-up questions every time:** there is no `Resources` folder in the root of the disc.
- **Saving fails or files are not found:** the current directory lacks `SKD`, `DXF` and the other folders, or is not the one you saved from.
- A command keeps running until another is chosen; a stray click after a command starts a selection rectangle.
- **Mirror** keeps the original.
- A click on a file **name** in a file list does nothing: click the box beside it.
- **Read DXF** adds to what is on screen.
- With **Snap** on, objects between snap positions can be hard to pick or attach to.
- Changing **Units** does not rewrite dimensions already drawn.
- **New** goes back to the standard settings: Grid, Snap and Coords off, loaded fonts gone.
- Fillet and Chamfer need two lines; boxes and polygons have to be broken up first.
- Undo keeps a scratch file on disc; if it cannot be opened you see `Undo/Redo disabled.`. `ASUNDO` names another place for it, `ASVECT` for the temporary file of printer plots.
- If the program meets a fatal error it says that it cannot continue but your drawing can be saved, and asks for a file name: give one.
- Save often. An interrupted session loses everything since the last save.
