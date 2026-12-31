# Using FloorPlan Plus for Windows 2.0 (Windows 3.1, IMSI, 1995)

[![The plan of a seed packing room](pictures/floorplan-plus.png)](https://youtu.be/ltiieOdtalY)

FloorPlan Plus is a program from IMSI for drawing house plans: walls with doors and windows
in them, floors, stairs and railings, furniture and fixtures from symbol libraries, wiring and
pipes, dimensions, and a list of materials at the end. A drawing can have up to 20 building
levels. Drawings are saved as `.FP2` files and can be exported as DXF or Windows metafiles.

This page also covers the [1992 version](#the-1992-version-floorplan-plus-for-windows-10e),
Floorplan Plus for Windows 1.0e from ComputerEasy International, which saves `.FPW` files.

**The Help and the PDF manual that come with 2.0 don't quite match the program.** They are
versions written for a product called *Dream House*. They speak of `.dh2` files, a 3D viewer
and a roof editor. The program saves `.FP2` files and has **no 3D view and no roof editor** in
its menus. A few boxes still mention "Floorplan Plus 3D", a separate product. Everything else
in them is a fair guide.

There's a [film of drawing a seed packing room](https://youtu.be/ltiieOdtalY) in it.

## Read this first

- **File names are DOS names: 8 letters at most, plus the extension.** With a longer name in
  a file box, Enter and OK do nothing and no message appears.
- **A wall lies to one side of the two points you click**, not centred on them. Press the
  space bar while drawing to flip it. See [Walls](#walls).
- **A door or window goes where you click only if you click on the wall itself.**
- **DXF export and printing do one building level at a time**, the one you are on, even
  with "All layers". See [More than one level](#getting-every-level-out).
- **File > Load default styles clears the drawing.** It asks whether to save, then empties
  the screen before asking for the style file.
- **Clicking a single object often misses.** Drag a box right round it instead.
- **A tool stays on** after you finish a shape. Choose the arrow at the top of the tool bar
  to select things again.
- **Alt+F4 quits the program.** Don't use it to close a box.

## Getting it and running it today

- [FloorPlan Plus 2.0 CD image](https://archive.org/details/FloorPlan-Plus2) (`FP20.iso`)
- [Floorplan Plus for Windows, 1992](https://archive.org/details/floorplan-plus-for-windows-1992)
  (a zip with the installer)

Neither asked for a key, serial number or dongle. Both run under **Windows 3.1 in DOSBox-X**,
with an S3 SVGA machine (`machine=svga_s3`), 32 MB of memory and Windows set to 800 x 600.

- **2.0:** mount the CD image as a drive, and in Windows choose File > Run `D:\SETUP.EXE`.
  It installs to `C:\FP2`. You can decline the Acrobat Reader licence: the reader is only
  for the PDF manual. Then run `C:\FP2\FP2WIN.EXE`.
- The manual is `C:\FP2\FP2.PDF`, and F1 or the Help menu opens `FP2.HLP`.
- Five sample drawings come with it: `TUTOR.FP2` and `SAMPLE1.FP2` to `SAMPLE4.FP2`.

## The screen

The title bar reads `FloorPlan Plus 2.0 - name.fp2`. Below the menus (File, Edit, Draw,
Options, Symbols, View, Help) are:

- the **ribbon**, a row of buttons: Floor, straight Stair, spiral Stair, Rail, Door, Window,
  Load (a symbol), Adjust (walls), In, Out, Window zoom, Extents, Dimension, Area, Paste,
  Undo, Redo;
- the **style bar**: the style of the current tool or selection, then Color, Line, Fill and
  an **Edit...** button for its other settings;
- the **tool bar** on the left, from the top: select (arrow), wall, wire and pipe, area,
  line, rectangle, polygon, arc, text, circle, ellipse, filled shape, freehand;
- the **drawing area** with scroll bars;
- the **help/status bar** at the bottom. The **H** and **S** buttons at its right switch it.
  **H** shows what the program is waiting for, such as
  `WALL: Set start point (LEFT) or reference point (RIGHT)`, and at the right `D=`, the
  distance from the reference point to the cursor. **S** (status) shows the level (`L:01`),
  the view scale (`1" = 8'`), the grid size, and **Snap** and **View** buttons, red when on.
  Clicking the level, scale or grid opens its box.

## A first drawing: one room

1. **File > New**. Open the **Options** menu and make sure **Auto wall dimensioning** is
   ticked. Click the **H** button so that the prompts show.
2. Choose the **wall** tool. The style bar shows
   `Exterior, 6" thick, 16" centers`, which will do.
3. Click where the top left corner of the room should be. Move right and click for the top
   right corner. The help bar shows the length as you move.
4. A dimension label now follows the cursor
   (`WALL: Set location of dimension line, ESC to abort`). Move above the wall and click.
5. Draw the right wall from that corner downwards, then the bottom wall leftwards, then the
   left wall upwards, each with its dimension. **Going round clockwise like this puts the
   walls outside the points you click**, so the points are the inside corners of the room.
   The corners join by themselves. The labels don't all measure the same face: in a room
   25' by 18' inside, drawn this way, they can read `25'`, `18'6"`, `25'6"` and `19'`,
   because later walls take in the corners.
6. Click the **Door** button on the ribbon. Click on the bottom wall itself (the help bar
   goes from `DOOR: Click on a wall` to `MOVE:`), move the door to the right place, and
   click again. To make it swing the other way, use **Edit... > Change orientation**.
7. Click the **Window** button and do the same on the top wall.
8. Choose the **text** tool (T). Click where the label should start, click again to the
   right of it to give the direction, type `STUDY` and press Enter.
9. **File > Save as**, type `ROOM` and press Enter; the program adds `.fp2`. Then
   **File > Exit**.

Start the program again and use **File > Open** to get `ROOM.FP2` back. It opens zoomed to
fit the drawing; Ctrl+O zooms out to give some space round it.

## Drawing

Every tool is also in the **Draw** menu. Choose a style in the style bar *before* drawing.
While drawing, the right button (before the first point) sets a **reference point** to
measure from, Esc abandons the shape, and in shapes made of many points Backspace or Delete
takes the last point away. With **Snap to grid** on, points land on the grid.

### Walls

Click the start and then the end. While you do, the help bar reads
`Set end point, SPACE=Flip, ENTER=Enter wall, Length: 17'`.

- The wall is drawn to one side of the line between your points: on the **left as you go**
  (drawing left to right, it lies above the line). The **space bar** flips it.
- **Enter** instead of the second click opens *Draw Wall*, where you type the **Length** and
  **Horizontal angle**.
- With **Options > Auto wall dimensioning** on, a third click places the wall's dimension.
  A label can read the inside length, the outside length or something between, depending
  on which walls were already joined; the manual warns of this for walls at odd angles. For
  dimensions that all measure the same way, turn this off and add them with the
  [Dimension](#dimensions) tool.
- Walls that meet end to end join at the corner.
- **Edit > Adjust walls** (or the **Adjust** button): click near one end of a wall, move it
  to the new place and click. The tool stays on.

*Wall Options* (the Edit... button): description, part number, category, height, thickness,
color, line style, fill style. Height is used only by the separate 3D product.

### Doors and windows

Click the **Door** or **Window** button, click on a wall, move along it
(`MOVE: Move to desired location`) and click. The wall is broken at the opening and a door
gets its swing arc. They start as `Door: Int. Left Hinge 2'8"` and `Window: Double Pane 6'`;
choose other styles in the style bar. A wall section holds at most 20 doors and windows.

The new door or window stays selected, so **Edit...** opens its options straight away:

- *Door Options:* symbol, **Change orientation** (four ways to swing, *manual*), color, line
  style, width, height, and **Constrain to width of wall** (for sliding doors and the like,
  *manual*).
- *Window Options:* symbol, color, line style, fill style, width, height. The width in this
  box need not agree with the size in the style's name.

A door or window is copied or cut only together with its wall.

### Floors and areas

A **floor** (ribbon) and an **area** (tool bar) are both filled outlines that count as
material. A floor is a slab with a thickness; an area is a covering such as carpet or grass.

- **Floor:** click each corner and click the first one again to finish. Styles: Cement slab,
  Decking. *Floor Options* include height (the top of the floor; leave 0 except for landings
  and the like) and thickness.
- **Area:** click each corner and press the right button (or Enter) to close. Styles:
  Carpeting, Floor Tile, Grass, Hardwood floors, Linoleum, Walkway.

A floor drawn after a door may hide it. Select the floor and use **Edit > Send to back**.

### Stairs

- **Straight stairs:** click the bottom, move, click the top. An arrow points up. Set the
  stairs up first with **Edit...**: width, total rise, total run, number of steps, color,
  line style, and a railing on the left or right side with its own **Railing options...**.
  The box shows the rise, run and angle of a step.
- **Spiral stairs:** click the centre; move and click for the diameter
  (`Set stair diameter`); click for the bottom step (`Set bottom step`); then click for the
  top step (`Set top step and UP direction`). *Spiral Stair Options:* pole height and
  diameter, stair height and diameter, minimum step angle, riser height, starting and ending
  angle, clockwise or counter-clockwise, **Add railing**; it works out the step angle, number
  of steps and headroom. The screen shows a circle and an arrow, not each tread.

Use a click, a move and a click for stairs: dragging doesn't finish them.

### Railing, wire and pipe

- **Rail:** click the two ends. *Railing Options:* height, handrail width and thickness,
  opening size between the uprights, color, line style.
- **Wire and pipe:** click the start, move, click the end. Styles: PVC Pipe, Copper Pipe,
  Phone Cable, Standard 120 Volt Wire, Standard 220 Volt Wire.

### Lines and shapes

These are plain drawing. They are not counted in the materials list unless saved as a symbol.

| Tool | How |
|---|---|
| Line | click the two ends |
| Rectangle | click two opposite corners |
| Polygon | click the centre, then a corner. 5 sides unless changed in **Options > Polygon sides** (3 to 16) |
| Arc | click the centre of its circle, then where the arc starts, then where it ends |
| Circle | click the centre, then a point on the circle |
| Ellipse | click the centre, then a point that gives half the width and half the height |
| Filled shape | click each corner and press the right button to close. The Help says to double-click, which doesn't close it. The Fill in the style bar sets the pattern, which may be hollow |
| Freehand | hold the left button down and draw |

### Text

1. Choose the text tool. Click for the start of the baseline
   (`TEXT: Set base point (LEFT) or reference point (RIGHT)`).
2. Move in the direction the text should read and click (`TEXT: Set text direction`).
   Upwards gives text read from below.
3. Type in the *Enter text* box and press Enter.

The **Edit...** button (before drawing, or with text selected) opens *Text Options*: font,
size, color, italic, bold, underline, with a sample. The size is a size on the plan, not on
paper: `1'` is a foot high, and without the `'` the figure is in inches. Very
small text shows as a box on screen but prints properly.

With **Options > Dynamic text sizing** ticked there is an extra step: after the base point,
move away until the help bar shows the height you want
(`TEXT: Current text Height: 4'`) and click; then give the direction.

To change the words later, select the text and press **T**.

### Dimensions

Walls can label themselves (above). For any other distance use the **Dimension** button or
**Options > Measure a distance**: click two points, and a *Measure* box shows the length.
**Add dimension line** puts it in the drawing at once, along the two points you clicked
(click beside the object to have the line stand off it); **Cancel** just
measures. You can type a different length in the box before adding it. The tool
stays on afterwards; press Esc. Select the Dimension tool and press **Edit...** for the
look of new labels (format, color, line style, font and size).

## Styles

Each of areas, doors, floors, railing, walls, windows and wire/pipe has a list of **styles**:
a name with a part number, category, colour, patterns and sizes.

- **For one thing:** select it and use the style bar or **Edit...**. This changes only it.
- **For what you draw next:** choose the tool, then pick from the style bar.
- **The lists:** **File > Edit default styles** and then the kind. The box has the list and
  **Add...**, **Delete...**, **Edit...**, **OK**. Click a name to make it the one the tool
  starts with, and press OK. Delete and Edit wake up once a name is clicked. Delete asks
  `Delete style "name"?`, and a style that is in use can't be deleted. Each list
  holds up to 20 styles. Add is greyed for doors. These boxes don't close with
  Esc: use OK.

**File > Save default styles** writes the current set to a `.STY` file, and **File > Load
default styles** brings one back, with the starting choice for each tool. **Loading starts a
new drawing:** if yours has changes it asks `Save changes?`, and after Yes or No the drawing
is gone, even if you then cancel the file box. So load styles before you begin. The program's
own set is `C:\FP2\DEFAULT.STY`.

## Selecting and editing

Choose the arrow tool (or **Edit > Select**).

- **Select** by dragging a box round things; only what lies wholly inside is taken. Clicking
  on an outline also selects, but it often misses. Shift+click adds more.
  **Edit > Select all** and **Deselect all** do what they say. What is selected turns red.
- **Move:** drag the selection. It then follows the cursor until you click. To move things
  to another building level, cut and paste them.
- **Edit tools:** with something selected, press the **right button** for a box of tools, or
  use **Edit** menu keys:

| Key | Tool | How it works |
|---|---|---|
| R | Rotate | click the centre of rotation, turn with the mouse (`Rotation Angle:` is shown), click |
| S | Scale | eight handles appear; click one, move, click. A side handle changes one direction, a corner both; hold Shift on a corner to keep proportions |
| A | Adjust lines | click a point of a line shape, move it, click; right button when done. Not for symbols until broken |
| T | Edit text | change the words in the box |
| H | Flip horizontal | mirrors the selection within its own box |
| V | Flip vertical | likewise |
| E | Save symbol | see [Symbols](#symbols-and-libraries) |
| Del | Delete | |
| Ctrl+C | Copy | to the clipboard |
| Ctrl+X | Cut | to the clipboard |

- **Paste** (Ctrl+V, or Edit > Paste) puts an outline of the copy on the cursor
  (`MOVE: Move to desired location`); click to set it down.
- **Undo** and **Redo** are ribbon buttons and in the Edit menu (Alt+Backspace and
  Shift+Alt+Backspace). Up to 20 steps.
- **Edit > Send to back** (Ctrl+B) and **Bring to front** (Ctrl+F) reorder overlapping
  things, within these groups, drawn in this order: walls and floors of lower levels; floors;
  areas; walls; doors and windows; symbols and lines; text and dimensions.
  **Ctrl+R** redraws the screen.
- **Edit > Convert lines to walls:** select line shapes, choose it, and give the shortest
  wall length to use for curves. It is a quick way to sketch a house with the line or
  rectangle tool and then turn it into walls.

## Symbols and libraries

Symbols are ready-made drawings: appliances, cabinets, doors, furniture, landscaping,
windows and more. Each library is one `.LIB` file in `C:\FP2`.

**To place one:** the **Load** button (or Symbols > Load symbol). Pick a library on one side
and a symbol on the other (tick **Show preview** to see it), press OK, move it into place and
click. Turn it afterwards with R, H or V.

**To make your own:** draw it, select it all, press **E** (or Symbols > Save symbol), fill in
*Symbol Options* (description, part number, category, length, width, color, line style, fill
style), then pick the library.

The **Symbols** menu:

| Command | What it does |
|---|---|
| Create symbol library | asks for a description, then a file name (`.lib`) |
| Rename symbol library | pick one, type a new description |
| Delete symbol library | asks `Remove entire library contents from disk?` and deletes the `.LIB` file |
| Write symbol catalog | writes a library's symbols (name, part number, category) to a text file |
| Load symbol | place a symbol |
| Save symbol | save the selection as a symbol |
| Edit symbol in library | pick a symbol and change its details in *Symbol Options* |
| Delete symbol from library | asks `Remove symbol from library?` |
| Break symbol | turns a placed symbol back into its separate lines, so they can be edited |

A broken symbol no longer appears in the materials list. To give your library to
someone else, copy the `.LIB` file into their program folder; it then appears in Load symbol.

## Looking around

| Command (View menu) | Key | |
|---|---|---|
| Zoom in | Ctrl+I | twice as large |
| Zoom out | Ctrl+O | half as large |
| Zoom to window | Ctrl+W | then two corners |
| Zoom to extents | Ctrl+E | the whole drawing |
| Layers | Ctrl+L | what is shown |
| Current view scale | Ctrl+Z | type the feet per screen inch, such as `4'`, from `1/16"` to `39'` |
| Grid size | Ctrl+D | the distance between grid points |
| Snap to grid | Ctrl+S | points land on the grid |
| View grid | Ctrl+G | dots on or off; a very dense grid isn't drawn |
| Edit building levels | | see below |
| Display help mode / status mode | Ctrl+H / Ctrl+T | what the bottom bar shows |
| Redraw | Ctrl+R | |

Ctrl+S is **not** Save.

**Layers** are kinds of object, not layers you choose: Areas, Dimensions, Doors, Floors,
Lines, Lower levels, Rails, Stairs, Symbols, Text, Walls, Windows, Wire & pipe. Untick to
hide; **View All** brings everything back. What's hidden isn't saved with the drawing, which
opens with everything shown, zoomed to fit and on level 1. The grid size is saved. Unticking Walls also greys out Doors and Windows.

### Building levels

**View > Edit building levels** (or the `L:01` button in status mode) lists 20 levels. Pick
one and press OK to work on it. For each level there is a **height**, a **description**, the
colour in which higher levels show it, and **Enable this level** (untick to hide it from the
levels above). On level 2 and up you see the walls of lower levels in grey as a guide, but
not their lines and other objects.

### Getting every level out

Printing and DXF export work on **the level you are on**. "All layers" means all kinds of
object, not all levels.

- **DXF:** switch to each level in turn and export it to its own file. A file holds only that
  level's objects (no grey walls from below). All the files share one origin, so they line up
  when laid over each other.
- **Printing:** print from each level in turn. A page printed from an upper level also shows
  the walls of the levels below. To leave them off, untick **Lower levels** in Layers *and*
  print **Visible layers**; with All layers they are printed even when unticked.
- **Metafile:** likewise, level by level. One exported from an upper level includes the
  walls below.
- The **materials list** and **Estimator file** are different: their box offers **All
  levels** or **Current level**. Choose All levels for the whole house; Current level is what
  is selected at first.

## Measuring

- **Options > Measure a distance:** see [Dimensions](#dimensions).
- **Options > Measure area and perimeter** (or the **Area** button): click the corners and
  press the right button. A box gives `Perimeter is 40'` and `Area is 96.0 sq ft`. Nothing
  is added to the drawing.
- **Options > Set cursor reference point:** click a point, then choose Horizontal (X),
  Vertical (Y) or Straight line (the usual). A crossed circle marks it, and the `D=` box in
  the help bar shows the distance from it to the cursor. **Display reference distance** turns
  that box off and on.

## Options and preferences

The **Options** menu:

| Command | |
|---|---|
| Style bar, Ribbon bar, Status bar | show or hide each |
| Tool bar | Disabled, Floating (a small two-column palette) or Left side |
| Maximum drawing size | 325, 650, 1300, 2600 or 5200 feet square (100 to 1600 m in metric). Pick the smallest that fits; precision is 1/16" |
| Polygon sides | 3 to 16 |
| Auto wall dimensioning | label each new wall |
| Dynamic text sizing | set text height while drawing |
| Measure a distance, Measure area and perimeter | above |
| Display reference distance, Set cursor reference point | above |

**File > Preferences** holds settings that stay from one session to the next (they are kept
in `C:\FP2\FP2.CFG`):

- **Undo levels**, 0 to 20;
- **Measurement system:** U.S. (feet and inches) or Metric, **Fractions** (off gives
  `18'3.0"`), and decimal places (0 to 3). In metric the status bar reads like `1cm = 0.3m`;
- **Auto backup** (on, every 5 minutes) and the number of minutes;
- **Colors:** foreground, background, cursor, selection;
- **Cursor:** Small, Medium or Large, and the **Aiming rectangle**;
- **Symbol libraries:** which library the Door button and the Window button use
  (`doors.lib`, `windows.lib`), each with a **Load...** button.

## Files

### New, open, save

**File > New** starts an empty drawing and **Close** puts the current one away, leaving an
empty one; **Open** loads a `.FP2`; **Save** and **Save as** write one. If there are unsaved
changes, New, Open and Exit ask
`File untitled has changed. Save changes?` (Yes, No, Cancel).

**Auto backup** writes the drawing to `BACKUP.TMP` in `C:\FP2` while you work. To go back to
it, open `BACKUP.TMP` with File > Open and save it under a new name. Do that
before you draw anything new, or the next backup writes over it.

### Export

**File > Export** has four kinds. DXF and Metafile first ask *All layers* or *Visible
layers*; the two materials kinds ask *All levels* or *Current level*. Then type the file name.

| Export | What you get |
|---|---|
| DXF | the drawing as lines, polylines, text and solids (walls), in **inches**. Curves become polylines. Colours are kept |
| Metafile | a Windows `.WMF` picture |
| Estimator file | a `.CSV` for IMSI's Estimator Plus, one line per material |
| List of Materials | a `.TXT` table: part number, quantity, description, length, and number of studs for walls |

A note on the DXF: the drawing runs right from x = 0 and **downwards** from y = 0, so all y
values are zero or negative, although the file's header gives its extents as positive. If a
program shows an empty view after loading it, zoom to extents.

A materials line looks like
`5.811    1  Exterior, 6" thick, 16" centers    17'    14`.

### Print

1. **File > Printer setup:** pick the printer that Windows has installed; **Setup
   Printer...** opens its settings.
2. **File > Print drawing:** choose
   - **Region:** Entire drawing, or Selected area;
   - **Layers:** All, or Visible;
   - **Color conversion:** Use color, or Map to black (the usual);
   - **Print scale:** Fit to page, or a scale typed after `1"=` (`1cm=` in metric).

With a PostScript printer on `FILE:` the program asks for an output file name. Walls print as
black hatched bands. Remember that this prints [one level](#getting-every-level-out).

### Import

**File > Import** brings in work from other versions:

| Command | For |
|---|---|
| Floorplan Plus/DOS drawing | a `.FPD` drawing from the DOS Floorplan Plus |
| Floorplan Plus/DOS library | a DOS symbol library |
| Floorplan Plus/Windows drawing | a `.FPW` from the 1992 Windows version |
| Floorplan Plus/Windows library | a `.WOL` object library from 1992. It asks for a name for the new `.LIB` and then says `Library imported successfully.` |

The Help also says that "basic Floorplan files can be opened" without importing.

## All the menus

- **File:** New, Open, Close, Save, Save as | Import (four kinds) | Export (DXF, Metafile,
  Estimator file, List of Materials) | Printer setup, Print drawing | Edit default styles
  (Areas, Doors, Floors, Railing, Walls, Windows, Wire & pipe), Load default styles, Save
  default styles | Preferences | Exit (Alt+F4)
- **Edit:** Select | Undo, Redo | Cut, Copy, Paste, Delete | Edit tools: Scale (S), Rotate
  (R), Edit text (T), Adjust lines (A), Flip horizontal (H), Flip vertical (V), Save symbol
  (E) | Send to back, Bring to front | Select all, Deselect all | Convert lines to walls |
  Adjust walls
- **Draw:** Arc, Area, Circle, Door, Ellipse, Filled shape, Floor, Freehand, Line, Polygon,
  Railing, Rectangle, Straight stairs, Spiral stairs, Text, Wall, Window, Wire & Pipe
- **Options, Symbols, View:** see the sections above
- **Help:** Contents, Using help, About FloorPlan Plus 2.0

Editing keys also given by the manual: D deletes, C copies and U cuts.

## The 1992 version: Floorplan Plus for Windows 1.0e

The earlier Windows program is by **ComputerEasy International** (copyright 1992; product
development manager Jerry Foster). It is a simpler 2D drafting program with its own file
format. Its Help matches it, and much of what follows comes from that Help.

**Installing:** from the zip, run `INSTALL.EXE` (File > Run in Windows); it installs to
`C:\FPWIN`. Then run `FPWIN.EXE`. If it complains `Invalid or missing FPWIN.INI`, copy the
`FPWIN.INI` from the zip to `C:\WINDOWS` and make it say (with DOS line ends):

    [Options]
    DefaultSetup=C:\FPWIN\FPUS.DEF

    [FilePaths]
    UserFiles=C:\FPWIN
    SystemFiles=C:\FPWIN

Without `DefaultSetup` it says `File is not a valid Setup file`.

### What differs from 2.0

- A black drawing area, and the title `Floorplan Plus - name`.
- Menus: File, Edit, Draw, Options, **Objects**, View, **StatusBar**, Help.
- A bar with **Color, Layer, Style** and **Opts** lists. The bottom bar can show help,
  status or a **colour bar** (Ctrl+C).
- **16 numbered layers** that you name and draw on as you like. **No building levels.**
- **No floor, stair, railing, door or window tools.** Draw walls; use **Edit > Cut Wall** (or
  its icon) to make an opening (click where it starts, stretch, click), then put a door or
  window **object** in it.
- Symbols are called **objects**, kept in `.WOL` libraries. The **Objects** menu: Edit
  Drawing Objects, Create, Select, Rename and Remove Object Lib, Load, Save, Edit Info,
  Remove and Break Object. The libraries supplied include furniture and fixture files
  (`F1.WOL`, `F2.WOL`, `F3.WOL`, with metric `...M` versions) and electrical ones.
- Sixteen wall types, sixteen wire and pipe types and sixteen fill-area types, edited under
  **File > Configure > Modify Configuration**.
- **Configurations:** measurement system, size, window colour, inches as decimals or
  fractions and auto backup are saved in setup files (`.DEF`; `FPUS.DEF` and `FPMET.DEF`
  come with it). Commands: Set Startup, Load and Save Configuration. A new startup file takes
  effect after a restart. A drawing's measurement system and size can't be changed once it
  is drawn.
- **Select** with the **right button** on an outline, or drag a box. Then the **left
  button** opens the editing box (or press a letter), and the right button deselects. The
  box offers Move (M), Copy (C), Rotate (R), Update Styles (U: give the selection the current
  colour, layer and style), Adjust Lines (A), Scale (S), Edit Text (T), Mirror (O: a mirrored
  copy above, below, left or right), Flip Horizontal (H) and Vertical (V), Erase (E), and
  Copy to Clipboard (L).
- **Undo** (Ctrl+U) takes back only the last action; a second Undo puts it back.
- **Keys:** Ctrl+G is **grid size** and Ctrl+V **view grid** (in 2.0 they are Ctrl+D and
  Ctrl+G). Ctrl+I, O, W, E, L, Z, S, H and T are as in 2.0.
- **Options:** Toolbox, Side Tool Bar, Icon Bar, Polygon Sides, Text (font Roman, Modern or
  Script, size, dynamic sizing), Labeling (automatic wall labels and their font), Measure,
  Area and Perimeter.
- **File:** New, Open, Save, Save As; Export to MetaFile and DXF; Convert Old Drawing
  (`.FPD`) and Convert Old Library from the DOS version; Estimator File, Materials List,
  Printer Setup, Print Drawing, Print Object Catalog, Quit.

Walls work as in 2.0: click the start, then the end; the space bar flips the side. The
prompt is `Use <Space>, <Enter> or Choose End Point, Length`.

### `.FPW` files and moving to 2.0

The 1992 program saves and opens `.FPW` drawings. `SAMPLE.FPW` and `TUT1.FPW` to
`TUT3.FPW` come with it.

**To open one in 2.0:** File > Import > **Floorplan Plus/Windows drawing**, pick the file,
then File > Save as to keep it as `.FP2`. 2.0 cannot write `.FPW`, so keep the original. For
object libraries use Import > Floorplan Plus/Windows library.

The imported drawing takes the old name with `.fp2` and is not yet saved. With the
supplied `SAMPLE.FPW`, walls, floor patterns, furniture and planting come across, but its
long outer dimension lines and the words in its title box don't show on screen. Compare an
imported drawing with the original.

**DXF from the 1992 program:** File > Export DXF file asks *All Layers* or *Visible Layers*,
then the file name. Its units are not the inches of 2.0: a wall 6" thick comes out 60 units
wide, so **divide by 10 to get inches**.
