# Using Vector 1.55 demo (4Mation, Acorn Archimedes and Risc PC, RISC OS, 1999)

[![A drum head with a sunflower](pictures/vector-riscos.png)](https://youtu.be/sii3M3Az_us)

Vector is a vector drawing program for Acorn computers, written by Jonathan Marten for 4Mation (Barnstaple, Devon). The start picture reads "Copyright © 4Mation 1992-1999". This guide covers the 1.55 demonstration copy. A short section at the end covers the earlier demonstration copy, `!VectDemo`.

There's a [film of drawing a sunflower drum head](https://youtu.be/sii3M3Az_us) in it.

## Read this first

**The demonstration copy cannot save or print.**

- **F3** (Save) shows "Message from Vector": "Saving is not available in this demonstration version." with a **Continue** button.
- **Print...** and **Setup...** are grey.
- The **Export** entries Sprites, Text area, JPEG image and Text strings are grey.
- You can draw, edit and try the effects, but your work is lost when you quit. Vector warns you: "1 drawing modified but not saved: are you sure you want to quit?" (**Cancel** / **Quit**). A `*` after the window title marks a changed drawing.

**You need RISC OS 3 or 4. RISC OS 5 will not run it.** The program is 26-bit. On RISC OS 5 it stops with "Module 'VectorUtil' is not 32-bit compatible" (after an "Application may have gone wrong..." message). It runs on RISC OS 4.02.

## Running it today

In the RPCEmu emulator, use a RISC OS 4.02 ROM and put the files on the HostFS disc. On a fresh 4.02 disc with no `!Boot`, the message "Machine startup has not completed successfully: 'File '@.!Boot' not found'" appears: click **Cancel**. The desktop starts at 640 × 480; a larger mode (800 × 600 or more, 256 colours or more) makes room for Vector's menus and dialogue boxes.

Keep the file types when you unpack. The 1.55 copy is a Spark archive (unpack it with SparkFS or SparkPlug, or `nspark -x -T` on another system). The earlier copy is a zip made on an Acorn, with the file types stored in the zip's extra fields, so an ordinary unzip loses them.

What is in the 1.55 copy:

| Item | What it is |
|---|---|
| `!Vector` | the program |
| `!System` | system modules the program needs |
| `InfoFiles` | Vector drawings that explain the program, some with exercises |
| `Read` | a short text guide |

**Starting:**

1. Open the folder and double-click `!System` once, so that RISC OS knows where the modules are. On a Risc PC with RISC OS 3.5, merge this `!System` into your own with the System configuration instead.
2. Double-click `!Vector`. A **V** icon appears on the right of the icon bar.
3. Click that icon with **Select** (the left button) for a new, empty drawing window. Or double-click a Vector drawing to open it.

## The mouse

RISC OS uses three buttons: **Select** (left), **Menu** (middle) and **Adjust** (right). In this guide:

- *click* means click with Select.
- Vector has no menu bar. Press **Menu** over a drawing window to get its menu. Move right across the arrow of an entry to open its submenu.
- **Menu** over the icon bar icon gives the program's own menu.

## The window

A new window is titled "Vector: Untitled". The page is ISO A4 upright (21.00 × 29.70 cm) and the grid is shown as dots 1 cm apart. A new window shows one part of the page: use the scroll bars, **Home** or **Page Down** to see more.

Along the top is the **status bar**. It tells you what the program expects or has just done, for example "New drawing: Select mode", "Point 1 placed at (+3.80cm,+25.20cm)", "Path object selected", "4 objects selected", "Edit mode: Path object", "Magnification 54%". Read it when nothing seems to happen.

To its right is the **layer box** with the name of the current layer ("Standard").

Down the left is the **toolbox**, in two columns. With "Show tool tips" on, resting the pointer on a tool names it.

| Row | Left column | Right column |
|---|---|---|
| 1 | straight path | abandon operation (`!`) |
| 2 | closed straight path | Select mode (arrow) |
| 3 | curved path | Edit mode (scissors) |
| 4 | closed curved path | Library mode (folder) |
| 5 | insert move | Text mode (**T**) |
| 6 | arc | zoom on/off; **Adjust** opens the Zoom box |
| 7 | 4-point curve | constraint on/off |
| 8 | rectangle | drag setting on/off |
| 9 | ellipse | set origin |
| 10 | polygon | grid lock on/off (padlock); **Adjust** opens the Rulers box |
| 11 | higher layer | lower layer |

The layer arrows are grey while there is only one layer. Under the toolbox a small box shows the layer number and a line-width sample.

## Your first drawing

1. Start Vector as above and click its icon bar icon. Make the window full size with the toggle-size icon at its top right.
2. **Rectangle.** Click the rectangle tool (left column, row 8). Click where one corner should be, move the pointer, and click at the opposite corner.
3. **Ellipse.** Click the ellipse tool (row 9) and click two opposite corners of the box that the ellipse should fill. The two points must differ in height as well as across, or you get a flat line.
4. **Triangle.** Click the closed straight path tool (row 2). Click the three corners, then press **Return**. The status bar says "Path created, 6 segments".
5. **Text.** Click the **T** tool. Click where the words should start, type them and press **Return**.
6. **Select.** Click the arrow tool. Click right on the line of the rectangle (an unfilled shape is not picked up by a click inside it or beside it). Red handles appear and the status bar says "Path object selected".
7. **Move.** Drag the outline with Select. The status bar says how far: "Moved +(+0.00cm,-0.80cm)".
8. **Fill it.** Press **Ctrl-Shift-F**. In the "Fill/Overlay" box, click a coloured square in the row of swatches (this clears **None**) and click **OK**.
9. **Thicker line.** Press **Ctrl-Shift-W**, click **3 pt** and click **OK**.
10. **Copy, delete, bring back.** Press **Ctrl-C**: a copy of the selected object appears a little down and to the right, selected. Press **Ctrl-X** to delete what is selected and **Insert** to bring it back.
11. **Try to save.** Press **F3** and you get the demonstration message. Click **Continue**.

## The menus

Keys are as the menus show them: ^ is Ctrl, ⇧ is Shift. "Show menu keys" in Choices controls whether the menus list them.

The window menu is headed **Vector**: File, Drawing, Display, Create, Select, Edit, Library, Arrange, Text/Area, Path/Mask, Special. A tick shows the current mode (Create, Select, Edit or Library). Arrange, Text/Area, Path/Mask and Special are grey until something suitable is selected or in use.

### File

| Entry | Key | What it does |
|---|---|---|
| Info | | submenu about the drawing |
| Save | F3 | refused in the demonstration copy |
| Options | | submenu |
| Export | ⇧F3 | submenu: Vector, Compress, Draw, Poster; grey: Sprites (^F3), Text area (^F4), JPEG image (⇧F4), Text strings |
| Print... | Print | grey |
| Setup... | ^Print | grey |
| Save defaults | | the current settings can be saved |

The full program saves four kinds of file: Vector file (compressed, with settings), Compressed (a compressed Draw file), Draw (an ordinary Draw file) and Poster. It can also save all the lines of text in a drawing, and the current settings.

### Drawing

| Entry | Key | What it does |
|---|---|---|
| Rulers... | ^F6 | units, scale, grid and origin (see below) |
| Layers... | ⇧F5 | the Layers box |
| Dashes... | ^F5 | edit the dash patterns for lines |
| Page size... | ^F7 | paper size and orientation |
| Simple setup | | |
| Tidy objects | | |
| Check boxes | | |

The maker's notes do not describe the last three.

### Display

| Entry | Key | What it does |
|---|---|---|
| Scale view | ^Y | zoom on/off at the factor set in its Zoom box |
| Enlarge | Page Up | zoom in |
| Reduce | Page Down | zoom out |
| Full view | Home | zoom so that the page fits the window |
| Constraint | ^O | holds movements to 45° and 90° |
| Corner-Corner (ticked at start), Centre-Corner, About origin | | how shapes are drawn, rotated and scaled **(maker: rotating and scaling options)** |
| Show status, Show tools, Show rulers, Show palette | F1, F2, ^P, ^T | show or hide these |
| Auto scroll | | the window scrolls by itself |
| Dithering | | shows 256 colours in 16-colour modes, RISC OS 3 |

The Zoom box has a **Scale** field in % with arrow buttons, presets 10, 20, 50, 200, 500 and 1000%, a **Zoom** switch and **OK**.

### Create

| Entry | Key | Entry | Key |
|---|---|---|---|
| Box | ^F10 | Line segment | F10 |
| Ellipse | ^F9 | Arc | ^⇧A |
| Polygon | ^F11 | 4-point | ^⇧B |
| Text | ⇧F9 | Move | F11 |
| Bezier segment | ⇧F10 | Closed | ⇧F11 |
| | | Finish | Return |
| | | Delete | Delete |

The entries under the dividing line choose what the next part of a path will be, close it or finish it.

### Select (F6)

All ^A, Clear ^Z, Delete ^X, Undelete Insert, Copy ^C, Order ^⇧O (move in front of or behind other objects), Group ^G, Ungroup ^U, Lock ^H, Unlock ^E, Untag.

There is no general Undo command. **Undelete** brings back deleted objects.

### Edit (F5)

Move F11, Line F10, Bezier ⇧F10 (change the type of a segment), Closed ⇧F11, Insert, Remove (Delete), Segment, Snap point, Snap all, Straighten, Smooth, Horizontal, Vertical, Finish (Return), Continue (carry on drawing the path).

### Library (⇧F6)

Store ^I (put the selection in the library), Retrieve ⇧F6, Show... ^W (open the library window), Reset layer (ticked), Paste scale.

### Arrange

| Entry | Key | Box and choices |
|---|---|---|
| Rotate/Skew | ^R | "Rotate/Skew": Rotate, H skew or V skew; an angle (90.0 degrees at first); Anticlockwise or Clockwise; About origin |
| Flip L-R, Flip T-B | | mirror left to right, top to bottom |
| Scale/Transform | ^S | "Scale/Transform": one Overall factor, or separate H dim's, V dim's and Lines; Enlarge or Reduce; Scale about origin |
| Change layer | ^L | move the selection to another layer (needs a second layer) |
| Snap to grid | ^⇧G | move the selection onto the grid |
| Size/Position | ^⇧P | "Size and Position": pick Left, Width or Right and Top, Height or Bottom, and type the figure |
| Align | ^J | "Alignment": Left, H cent or Right; Top, V cent or Bottom |
| Distribute | ^D | "Distribute": the same choices. Spaces objects so that the sides of their bounding boxes are evenly spaced |
| Space/Pack | ^K | "Space/Pack": Space out or Pack together; Horizontal or Vertical. Gives equal or no spacing between objects |

### Text/Area

| Entry | Key | Box and choices |
|---|---|---|
| Text font... | ^⇧T | "Text font": Typeface list (System, Corpus, Homerton, Sidney, Trinity, WIMPSymbol and any others installed), Style list, a sample line with **Try** |
| Text size | ^⇧S | "Text size": Height (10 pt at first) with buttons 8 to 72; Aspect (100%, 1:2, 1:1, 2:1) |
| Text colour | ^⇧C | colour of the text |
| Background | | the text's background colour |
| Layout | ^⇧K | "Text layout": Justify Left, Centre or Right; Horizontal kerning; Background blending; Line spacing (110% at first) |
| Smart quotes, Reset quotes | | switch typewriter quotes to printer's quotes and back |
| Set as default, Apply default | | make these settings the default, or give the default to the selection |

### Path/Mask

| Entry | Key | Box and choices |
|---|---|---|
| Line/Outline | ^⇧L | colour box: RGB, CMYK or HSV; figures in %; swatches; **None** |
| Fill/Overlay | ^⇧F | the same box; **None** is ticked for a new path |
| Line width | ^⇧W | "Line width": Thin, ¼, ½, 1, 2, 3 pt, or type a figure |
| Overlay width | ^⇧V | width of the overlay line |
| Line pattern | | a dash pattern |
| Cap/Join/Wind | ^⇧J | "Caps, Joins & Winding rule": start and end cap Butt, Round, Square or Triangle (with Width and Length); corners Mitre, Round or Bevel; winding rule Non-zero or Even-odd |
| Set as default, Apply default | | as for text |

### Special

| Entry | Key | What it does |
|---|---|---|
| Text to path | | turns text into path outlines. The System font will not do: "'System Font' text cannot be converted to a path". Change the font first |
| Explode text | | turns a line of text into a group of characters that can be ungrouped |
| Reset object | | makes rotated text level (RISC OS 3) and gives scaled or rotated sprites their first size and direction |
| Bounding box... | ^⇧X | draws a rectangle round the selection |
| Replicate... | ⇧F8 | repeated copies in a row, column, diagonal or grid |
| Radiate... | ^F8 | copies turned round a centre |
| Skeleton... | ⇧F7 | repeat a drawing along the layout of another repeat |
| Mask... | F7 | clip to a shape |
| Interpolate | F8 | make the steps between two paths |
| Reverse path | | the start of the path becomes its end |
| Merge paths | | make several paths into one object |
| Split subpaths | | take a merged path apart into separate objects |
| Split to lines | | make each segment of a path a separate object |

### Icon bar menu

| Entry | What it does |
|---|---|
| Info | program information |
| Choices... | settings (below) |
| Library... | opens the library window |
| Reload fonts | use after changing the font directory |
| Quit | asks first if a drawing has been changed |

## Paths: lines and curves

A **path** is one object made of one or more parts: straight lines, curves, arcs and moves. You can change tools in the middle of a path and the next part is added to it.

- **Straight path** (row 1): click each point, then press **Return**.
- **Closed straight path** (row 2): the same, and the last point is joined to the first.
- **Curved path** and **closed curved path** (rows 3 and 4): click the points the curve goes through, then **Return**. The curve can swing well outside the points, so place them evenly.
- **Arc** (row 6): click the start, then the centre, then the end. Carry on with a new centre and end for a further arc.
- **4-point curve** (row 7): click the start, two control points that pull the curve, and the end.
- **Insert move** (row 5): breaks the path, so that one object can have separate pieces.
- **Finishing.** **Return** finishes straight and curved paths. It does **not** finish an arc or a 4-point curve: there it just places another point where the pointer is. Finish those by clicking the **last** point with **Adjust**. That ends the path and goes to Edit mode ("Path edit started"). Adjust does this for paths generally.
- **Abandon** (`!`, right column, row 1) throws the unfinished path away.

While a path is unfinished, other things answer "Finish the current action first".

**Rectangle, ellipse, polygon** (rows 8 to 10) take two clicks. For the polygon click the centre, move out and click again; the status bar shows the number of sides, the side length and the angle, for example "Polygon 3 side 0.87cm at 0°". It starts with 3 sides. The Create menu has the same shapes (Box, Ellipse, Polygon).

## Selecting and changing objects

In Select mode:

- Click **on the line** of an object (or on a text) to select it. Red handles appear round it and the status bar says what it is.
- Click another object with **Adjust** to add it to the selection ("2 objects selected").
- Or drag a box from an empty place across the objects.
- **Ctrl-A** selects everything on the layer and **Ctrl-Z** clears the selection.
- Drag an object to **move** it. Drag one of its red handles to **resize** it ("Resized (131%,153%)").

What a dragged box picks up is set in Choices, Compatibility, under **Drag select**: **Touch**, **Enclose** or **Centre**.

## Editing the points of a path

The surest way: select the path, then press **F5**. The status bar says "Edit mode: Path object" and red squares mark its points; the pointer becomes a pencil. Drag a point to change the path. You can also click the scissors and then click exactly on a path; if the status bar says "No object selected", you missed the line. Dragging a corner of a rectangle keeps it a rectangle and resizes it. **F6** goes back to Select mode.

The **Edit** menu inserts and removes points, turns a segment into a line, a curve or a move, straightens or smooths, makes a segment level or upright, and snaps points to the grid.

## Text

Click **T**, click in the drawing, type, press **Return**. **Press Return before you choose another tool**, or the text you typed is thrown away. New text is 10 pt in the System font.

To change text, choose Edit mode and click **Adjust** on it ("Editing text"), then press **Return** ("Text edit complete").

**Text of several lines.** Tick **Multi-line text** in Choices, Compatibility. **Return** then starts a new line while you type. To finish, **click somewhere else with Select**: the text is kept, and a new one starts where you clicked. Choosing a tool throws an unfinished text away. Such a text moves and edits as one object. You can also add a line break to existing text: in Edit mode click Adjust on it, put the caret in place with the arrow keys and press **Tab**; Delete, Backspace and Copy delete characters and line breaks; Return finishes. Justification and line spacing are set with **Ctrl-Shift-K** (the maker's examples use 85%, 100% and 150%).

To use an outline font, select the text, press **Ctrl-Shift-T**, choose a typeface and click **OK**. Under RISC OS 3, text can be rotated.

## Colours and the palette

**Ctrl-T** shows or hides the palette window, with the buttons **Text**, **Back**, **Line** and **Fill** above rows of colour squares. Each drawing may have its own palette. Use a 256-colour mode. To fill an empty square, press **Menu** over the palette, choose **New...**, pick a colour and click **OK**.

With "RiscOS colour picker" ticked in Choices, the program uses the system's colour picker.

## Layers

Click **Adjust** on the layer box at the top of the window, or press **Shift-F5**. The "Layers" box lists each layer's number, name, **Sel** (objects on it can be selected) and **Vis** (it is shown). **Add layer** makes "Layer #1" and makes it the current layer. Buttons: **Add layer**, **Delete layer**, **Select all**, **Select this**, **View all**, **View this**. Under "Current" you can change the name. The first layer is number 0, "Standard". **Automatic Sel/Vis following** is an option at the foot. Click **OK**.

With more than one layer, the arrows at the foot of the toolbox change the current layer, and **Ctrl-L** moves the selection to another layer.

## Rulers, grid and origin

**Ctrl-P** shows the rulers. There are four rulers; click the ruler number at the corner, or choose in the box, to change. **Ctrl-F6** (or Adjust on the padlock tool) opens "Rulers":

- **Ruler** 1 to 4.
- **Scales**: so many Drawing units = so many User units, for example 1 centimetre = 1 centimetre, with **Divisions** (5, that is every 0.20 cm).
- **Misc Units**: line width (point), text size (point), scale factor (Percentage).
- **Grid...** and **Origin...** open further settings.

The padlock tool switches the grid lock, which is on at the start. The **set origin** tool moves the ruler's zero point.

## Page size

**Ctrl-F7** opens "Page Size": Paper size (ISO A4), Orientation (Upright), the usable area, and **Cancel**, **Auto Size**, **Set**. "Auto paper size" is a switch in Choices.

## Effects

These are described in the maker's `InfoFiles` drawings, which contain practice objects. Open one (double-click it while Vector is running) and follow the text on the page.

**Mask**: clips objects to a shape. Draw the shape that is to be the mask on top of the objects, select them all and press **F7**. The "Mask" box offers **Create true mask**, **Create substitute** and **Dissolve mask**, and the option **Centre objects**. Click **OK**: "Mask object created". To take the mask off, select it, press **F7** and dissolve it. **(maker: Mask1, Mask2)** Any object can be masked; the mask itself is an ungrouped path object.

**Interpolate**: select two ungrouped paths with the same number of segments (two rectangles will do) and press **F8**. The "Interpolate" box has a **Number** field (3 at first; **Ctrl-U** empties it) and **OK**. The number counts the two paths you started with: 38 gives "36 intermediate objects created". **(maker: Interpol)** The practice page uses 8.

**Merge paths** **(maker: PathMerge1, PathMerge2)**: select the paths and choose Special, Merge paths. The result takes the style of the first (backmost) object. It saves memory and is useful for masks and special effects. A radiated object must first be turned into objects (Radiate, Radiate ⇒ Objects).

**Replicate** (**Shift-F8**): the "Replicate" box has

- **Action**: Copy Object, Create Static, Amend Static, Static ⇒ Dynamic, Dynamic ⇒ Objects, Replicate ⇒ Original;
- **Type**: Horizontal, Vertical, Diagonal, Matrix;
- **Extent**: number and offset, across (H) and down (V).

Choose and click **OK** (or press **Return**). **(maker: Replicate1, Replicate2)** A Static repeat can be changed into a Dynamic one, whose copies can be picked with **Adjust** and moved, copied, deleted, arranged and scaled. Many copies take little more room than one. "Replicate ⇒ Original" gives back the single object.

**Radiate** (**Ctrl-F8**): the "Radiate" box has Number (8), Angle (45.0°), Clockwise or Anticlockwise, a 3 × 3 grid for the **Centre**, and the actions Create radiated path, Amend radiated path, Radiate ⇒ Objects, Radiate ⇒ Original. **(maker: Radiate1)** Only an ungrouped path can be radiated. Enter a Number (under 100) and click **Circle** with Select: the Angle becomes 360 ÷ Number. Enter an Angle (over 3) and click **Circle** with Adjust: the Number becomes 360 ÷ Angle. Turn the radiation into objects before using the drawing in another program. **(maker: Radiate2)** To radiate lettering, turn the word into a path, ungroup it, merge the paths, and add a short line before radiating to leave a space in the middle.

**Skeleton** (**Shift-F7**) **(maker: Skeleton1, Skeleton2)**: a skeleton is the layout of a repeat, shown as boxes. Select a drawing and a skeleton and press **Shift-F7** to repeat the drawing along it. Skeletons are taken from replicates. Two skeleton boxes can themselves be interpolated: double-click **Adjust** on one, click **Adjust** on the other, press **F8** (the example uses 5), space the boxes out with **Ctrl-K**, then apply the skeleton.

## Libraries

A library is a compressed file of objects, a handy store for drawings and sprites used often.

- Open the window with **Library...** on the icon bar menu (or **Ctrl-W** in a drawing). A new one is titled "Library 'Untitled'".
- Load a library file by double-clicking it while Vector runs. The list shows the names; click a name to see it at the right. The foot of the window says what it is, for example "Group of 17 objects", "View at 20%".
- To put an object into the drawing, select its name, click the folder tool in the toolbox (the pointer becomes a folder) and click where it should go. The status bar says, for example, "Placed at (+12.00cm,+7.60cm) 100%".
- **Ctrl-I** stores the selection in the library.
- **Menu** over the library window: File, Object, Save library, Clear library, Delete object, Rename object, Export object, Export contents (grey).

The maker's example library holds "Santa", "flag", "label", "train" and "tree".

## Settings

Icon bar menu, **Choices...**.

**Options** (ticked at the start: RiscOS colour picker, Display while dragging, Auto paper size, Show menu keys, Show tool tips): also Confirm file overwrite, Confirm delete many, Offer JPEG conversion, Quit after printing.

**Compatibility...** (ticked at the start: All control points): Make copies at front, Merge at pointer, All control points, Multi-line text, Old-style selection box; Drag select: Touch (chosen), Enclose, Centre.

Buttons: **Colours...**, **Options...** / **Compatibility...** to change pages, **Cancel**, **Save** (keep for next time), **Set** (use now).

## Files you can open

| Kind | Result |
|---|---|
| Vector drawing (file type &C56) | opens, with the status "Loaded, size N: Select mode" |
| Vector library | opens in the library window |
| Acorn Draw file (&AFF) | opens: drag it onto the icon bar icon. A line, circle, arc, filled triangle and text keep their colours; the text came out in the blocky system font |
| DXF (&DEA), R12 or newer | refused: "Cannot load files of this type" |

Only so many drawings can be open at once. When the limit is reached you get "Cannot load file '...' - Too many documents": close some windows or quit and start again.

## Keys

| Key | Action | Key | Action |
|---|---|---|---|
| F1 / F2 | status bar / toolbox | F3 | save (refused) |
| F5 | Edit mode | F6 | Select mode |
| ⇧F6 | library retrieve | F7 | mask |
| F8 | interpolate | ⇧F7 | skeleton |
| ⇧F8 | replicate | ^F8 | radiate |
| ⇧F9 | text | ^F9 / ^F10 / ^F11 | ellipse / box / polygon |
| F10 / ⇧F10 | line / curve segment | F11 / ⇧F11 | move / close |
| ^F5 | dashes | ⇧F5 | layers |
| ^F6 / ^F7 | rulers / page size | Home | full view |
| Page Up / Page Down | zoom | ^Y | scale view |
| ^A / ^Z / ^X | select all / clear / delete | Insert | undelete |
| ^C | copy | ^G / ^U | group / ungroup |
| ^H / ^E | lock / unlock | ^⇧O | order |
| ^R / ^S | rotate / scale | ^⇧P | size and position |
| ^J / ^D / ^K | align / distribute / space | ^L | change layer |
| ^T / ^P / ^O | palette / rulers / constraint | ^⇧G | snap to grid |
| ^I / ^W | library store / show | ^⇧X | bounding box |
| ^⇧L / ^⇧F | line / fill colour | ^⇧W / ^⇧V | line / overlay width |
| ^⇧J | caps and joins | ^⇧T / ^⇧S / ^⇧C / ^⇧K | font / size / colour / layout |

## Traps

- **Nothing can be saved.** Do not start long work.
- RISC OS 5 will not run it.
- Start `!System` before `!Vector`.
- Text is lost if you choose another tool before pressing Return (with Multi-line text on: before clicking elsewhere).
- Return does not finish an arc or a 4-point curve; click the last point with Adjust.
- A half-drawn path blocks other tools.
- Click on the line itself to select an unfilled shape.
- A shape tool stays chosen after use. Click the arrow tool before you try to select.
- There is no Undo, only Undelete.
- A new path has no fill: **None** is ticked in the fill box.
- The interpolate, mask and merge entries are grey while the selection is not suitable. Grouped objects will not do: ungroup first (**Ctrl-U**).

## The earlier demonstration, !VectDemo

It is the same kind of program in an older form, supplied with its own `InfoFiles`, a library, a `!Help` file and a `KeyStrip` drawing (a strip for the keyboard showing the Ctrl and function keys). It refuses saving in the same words (button **OK**) and also needs RISC OS 3 or 4. Differences:

- The icon bar icon carries the letters **D D**. A new window is titled "&lt;Untitled&gt;", shows rulers at once, and has a **?** icon above the toolbox.
- The toolbox has the same tools in the same places, drawn differently.
- The window menu starts with **Misc**, **Save**, **Display** where 1.55 has File, Drawing, Display. The rest is the same: Create, Select, Edit, Library, Arrange, Text/Area, Path/Mask, Special.
- The icon bar menu has **Preferences...** where 1.55 has Choices...
- The Edit menu calls the curve segment **Curve** (1.55: Bezier).
- A slider at the foot of the toolbox sets the graphics level from 5 (everything in full) down to 1 (all objects as plain boxes), to make redrawing quicker. Objects can still be moved and edited at any level.
- Its help asks you to double-click `!4M Fonts` (the outline font Montclair, made by 4Mation and Sherston Software) before loading it. That folder is not part of every copy; without it the program still starts.
- On a 1 MB machine memory is tight; loading the library file reduces what is left.
