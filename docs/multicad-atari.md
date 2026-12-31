# Using MultiCAD 1.30 (Atari ST, 1995)

[![A checkerboard for a feed store](pictures/multicad-atari.png)](https://youtu.be/zC20DJAwm5s)

MultiCAD is a 2D drawing and drafting program for the Atari ST by James H. (Jim) Taylor, dated 1993, 1994 and 1995 in its About box and written with HiSoft Lattice C5. This guide covers the freely distributable "public domain" version 1.30, which stops you at 5000 bytes of drawing data (see [The 5k limit](#the-5k-limit)).

The disk carries a manual, `MANUAL.DOC`, which describes version 1.20.

There's a [film of drawing a feed-store checkerboard](https://youtu.be/zC20DJAwm5s) in it.

## Starting it

Run `MULTICPD.PRG`, with `MULTICAD.RSC` and the program's folders beside it. It uses the ST's high resolution (640×400, monochrome monitor).

In the Hatari emulator it runs as an ST with 4 MB, a monochrome monitor and EmuTOS 1.3 (1024k image), with the program's files in a folder that Hatari mounts as hard disk C:. The boot sector of the floppy image is unusual, and some PC disk tools refuse to read it.

## The screen

- **Menu bar:** Desk, File, Graphics, Tools, Edit, then the name of the current drawing. Menus drop when the pointer touches the title. At the right are the pointer position (x, y) and the distance from the last point (dx, dy).
- **Status line:** `l:1` (the level you draw on), `Mag:` (magnification), `Angle:`, `Mem:` (free drawing memory in bytes, 249000 when empty) and `Snap:` (shows which snaps are on). `Mem:` is not always brought up to date until your next action.
- **Icon column at the left:** LIB (symbol libraries), PRIM (shapes), BLOCK, XFER (import and export), TOOL, LAY (layers), LOOK (views). Click one to open its row of icons. The TOOL row stays open, and takes your keys, until you press Return (its Quit icon).
- **Drawing area:** dotted lines show the edges of the sheet. The origin is the bottom left corner of the sheet, x to the right and y upward.

## A first drawing

1. Press **Alt+A** (Attributes). Click the first fill, at the top left, which is hollow; the start setting is a brick pattern. Click **Ok**.
2. Press **Ctrl+B** (Box). Type width `2`, height `1`, Xpos `1`, Ypos `1`, moving between fields with **Tab**. Press **Return**.
3. Press **Ctrl+C** (Circle). Type radius `0.5`, Xpos `2`, Ypos `3`. Return.
4. Press **Ctrl+L** (Line). Click **Cart**, then type the start Xpos `1`, Ypos `4`. Click in each of the two end fields under Cart and type `3` and `4` (Tab does not go straight to them). Return.
5. Press **Alt+W** to see the whole sheet.
6. Press **Alt+S** (Save as). In the file selector press **Escape** to empty the name, type `FIRST.MDF` and press Return.
7. Press **Alt+Q** to quit.

To get it back, start the program, press **Alt+L**, press Escape, type `FIRST.MDF` and press Return. Units are inches until you change them.

## Entering things

**Dialog boxes.** Tab moves between fields and Escape empties the current field. Return presses the button with the thick border.

- Fields such as **X No.** already hold `1`, with the cursor in front of it. Typing `14` gives `114`. Press Escape first.
- Every shape dialog has a **Mouse** button to place the shape by hand instead of typing its position.

**Mouse placing.** Dotted crosswires appear. The left button places a point; the right button ends or cancels. **Space** (Graphics > Add) brings back the dialog of the last shape from the PRIM set. The manual gives these keys: Alt+Insert = left button, Alt+Clr Home = right button, Alt+arrows move the pointer 8 pixels, Alt+Shift+arrows 1 pixel.

**Repeated shapes.** **X No.**, **Y No.**, **X spacing** and **Y spacing** draw a grid of copies. The program does **not** check that the grid fits in memory: a 114×114 grid of boxes ran on until `Mem:` showed a negative number. Restart if that happens.

## Shapes (PRIM)

| Key | Shape | What you give |
|---|---|---|
| Ctrl+L | Line | Start point; then either **Polar** (angle in degrees, anticlockwise from the x axis, and length) or **Cart** (end point). **Thin** or **Thick** with a width. Repeat grid. |
| Ctrl+C | Circle | Radius, centre, repeat grid. |
| Ctrl+R | Arc | Radius, begin angle, end angle, centre, repeat grid. |
| Ctrl+T | Text | See [Text](#text). |
| Ctrl+B | Box (rectangle) | Width, height, bottom left corner, repeat grid. |
| Ctrl+P | Polygon | No dialog. Click each corner; the right button closes and fills it. |
| Ctrl+I | Ellipse | Horizontal and vertical radius, centre, repeat grid. The begin and end angles in the dialog are ignored. |
| Ctrl+O | Elliptical arc | As the ellipse, drawn anticlockwise from the begin angle to the end angle. |
| Ctrl+N | Polyline | Click the points; the right button ends. |

- A box with no width or height typed is stored but cannot be seen.
- A **Thick** line is really a filled polygon: it takes the current fill, its width is in drawing units (5 means 5 inches when you work in inches), and the line editing commands cannot change it. The Line dialog stays on Thick until you set it back.
- A polyline takes much less memory than the same run of separate lines.

### Text

The Text dialog has the text (up to 65 characters), **Text level** (starts at 4), **Serial**, a choice of two kinds of lettering, the position and a **Mouse** button.

- **Atari bit image:** the system font, with a scale, sizes 4, 6, 13 and 26 point, effects and four directions. It cannot be taller than 26 pixels on screen at any magnification.
- **Vector text:** the program's own fonts (Filled, Line, Stencil, CADja), any angle, any size in drawing units, and mirroring. Vector text of size 6 is 6 mm high in millimetres and 6 inches high in inches.
- **Bk** draws the system font white instead of black.
- **Serial:** a number here is added to the end of the text and goes up by one each time you place it, so `R` with serial `1` gives R1, R2, R3.

**Trap:** the text can come out with `@______` stuck on the end (the empty Serial field). Click in **Serial** and press Escape before you press Ok.

## Attributes (Alt+A)

One box, "Graphic Attributes", sets what new shapes look like:

- **Fills:** 36 patterns. The first looks hollow, but in replace mode (`Rep`) it paints white and covers what is under it; use it for white areas. The last is marked `WH` (white), but can draw a grid pattern instead. The dotted square sets whether a filled shape gets an outline.
- **Lines:** 6 styles (solid first) and three end shapes (such as an arrowhead) for each end of a line.
- **Width:** line width.
- **Bk**, and the write modes **Rep** (replace), **Tr** (transparent), **Xor** and **Rev**. A white fill in Rep mode punches a hole, such as a window, in a filled wall.

Clear does not reset these settings.

## Editing lines (Edit menu)

These work on lines. Where a box asks you to select something, press Return (Ok), then click on the object.

- **Delete primitive:** click an object to remove it. Crosswires stay for the next one; right button ends.
- **Break:** click on a line to split it in two there; a small `x` marks the cut. Right button ends.
- **Move one end:** select the end of a line, choose a method in "Change a line", then click the new place. **X ortho** moves the end sideways only, **Y ortho** up or down only, **X extnd** and **Y extnd** lengthen or shorten the line at the same angle to reach the vertical or horizontal crosswire, **Cursor junction** moves it to the crosswire point, **Make horizontal** and **Make vertical** square it up **. Making a vertical line horizontal, or the reverse, shrinks it to a dot that you can hardly select again.
- **Join two, At common node:** pick two lines; both are extended or cut back to where they would meet, keeping their angles.
- **Join two, Second to first:** pick an end of each; the second end moves onto the first.

**Undo** (the Undo key, or Tools > Un-undo to bring things back): each press of Undo hides the last object; Un-undo restores them as long as nothing has been added, cut or pasted since.

## Special lines and curves (Graphics menu)

**Regular shapes > Polygon** asks for Radius, number of sides (3 to 128) and angle; the manual calls the size an outside diameter and describes a matching regular polyline. On an emulated ST (Hatari with EmuTOS) nothing is placed after Ok, by any mouse button or Space. Draw the shape with Ctrl+P instead.

**Bezier shapes > Lines, Polyline, Polygon** ask for the number of sections (12) and Pull (3). You click the two end points, then bend the curve by holding the left Shift key (first control point) or right Shift key (second) while moving the mouse; the left button fixes it and the right button quits. Bezier lines become separate lines; the polyline and polygon forms are one object and use less memory. The manual warns that more than 256 sections may crash the computer. On Hatari with EmuTOS the curve stays straight and no button ends the mode, so **save before trying it**.

The rest of this section is:

- **Tangent->XY:** pick an arc or circle, then a point outside it; draws the tangent line.
- **Tangent->tangent:** pick two arcs; draws the line tangent to both.
- **Perpendicular:** pick a base line, then points; each gets a line perpendicular to the base. Right button ends.
- **Arc fillet:** give a radius and whether to trim the first and second line, pick two lines, then click near where the fillet's centre should be. Right button or Quit abandons it.
- **Arc radius:** pick a point on an arc; draws the line from its centre to that point. Two of these, one level and one upright, help find the centre.

## Blocks (BLOCK)

Press **F1**, then hold the left button and drag a box from its top left corner to its bottom right (dragging upward marks nothing); what is marked turns black.

| Key | Action |
|---|---|
| F2 | **Cut**: removes the marked objects and keeps them in the clipboard (the manual calls it the paste buffer). |
| F3 | **Copy** to the clipboard. No message appears. |
| F4 | **Paste**: type a position, optionally a repeat grid, or click **Mouse** and click for each copy; right button ends. |
| F5 | **Rotate** the clipboard: **90 degrees ACW** (anticlockwise), or **Above angle ACW** with your angle. |
| F6 | **Vflip**: mirror left to right. |
| F7 | **Hflip**: mirror top to bottom. |
| F8 | **Scale block**: factors for shapes (Primitives), bit image text and vector text; for text, **Scale** multiplies and **Abs** sets the size. |
| Shift+F8 | The same for the whole drawing; it changes the stored sizes. |
| F9 | **Change level** of the clipboard's contents. |

F5 to F9 change the clipboard, so paste afterwards to see the result. By angle, bit image text, rectangles and ellipses are left out of the rotated copy, according to the manual. In 1.30 a rectangle turned by 45 degrees stayed in, but upright. Mirroring a circle stored as an arc from 0 to 360 degrees can make it vanish; use 0 to 359.9.

With the start setting **Cut Refer.: Block** (see Preferences) a mouse-pasted copy hangs from the pointer by the top left corner of the marked box; **Origin** uses the drawing's origin.

## Symbol libraries (LIB)

**Ctrl+A** is Architectural, **Ctrl+M** Mechanical and **Ctrl+E** Electrical (Alt+A, not Ctrl+A, is Attributes). Each shows a panel of symbols and a **Scale** box. Pick one, set the scale and press Ok: the symbol goes to the clipboard. Place it with **F4** and **Mouse**. You can rotate, flip or scale it first.

Symbols have a fixed size and at scale 1 are far too big for an A4 sheet in inches, so try a small scale and note what works. A dot in the icon marks the reference point. Some Electrical slots hold only `?`.

## Dimensions

- **Alt+1** inclined (parallel to the two points), **Alt+2** horizontal, **Alt+3** vertical.
- Click the first point, the second point, then where the dimension line should go. Right button ends. If Offset with leader is on, two more clicks draw a leader and its extension.
- **Alt+B** (Dim setup) opens "Dimension Settings": arrow style for the dimension line and for the offset leader (line arrow, solid arrow, oblique, dot, none), **Level**, **Text size**, **Arrow size** (both 0.200 inches at start), **Suffix**, **Precision** (3), and the switches **Align**, **1st leader** and **2nd leader** (both on), **Within dimension line**, **Offset with leader** and **Measure**.
- **No number is written unless Measure is on.** With the start settings you get only the leaders and the arrowed line. Dimension text is always vector text.

## Tools menu and TOOL icons

| Command | What it does |
|---|---|
| Un-undo (Undo key) | See above. |
| Attributes (Alt+A) | See above. |
| Draw guide (Alt+G) | "Guides": position, level (16, "Guides"), horizontal or vertical; **Draw guide** adds it. |
| Snap-to-guide (Ctrl+Y) | Points near a level or upright line on the guide level jump to it; `Guide` shows in the status line. |
| Setup drawing (Alt+U) | Sheet size. |
| Preferences (Ctrl+D) | Program settings. |
| Snap to grid (Ctrl+S) | Points jump to the nearest grid point; `Grid` shows in the status line. |
| Grid (Ctrl+G) | Dot grid on or off; a grid finer than 5 pixels is not drawn. |
| edJe (Ctrl+J) | Shows or hides the sheet edges. |
| Units (Ctrl+U) | See below. |
| Set reference (Ctrl+F) | Click a point; positions are then shown from it. |
| Help (Help key) | A box of key shortcuts. |

**Units:** Pixels, mm, cm, Mtr, Km, Inches (start), Feet, Yards or **Other** (inches per unit); **Scale** as two numbers (1:1); **Grid** spacing (0.1); **Mag**; **Guide snap range** (0.1). The scale changes how the drawing is shown and printed, not the stored sizes: at 1:1000 in metres a 1.234 m line comes out 1.234 mm long.

**Setup drawing:** width and height in millimetres (210 × 297), portrait or landscape, and buttons that fill them in:

| 2A | A0 | A1 | A2 | A3 | A4 | A5 | A6 | A7 | 80 | 80a | 132 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1189×1682 | 841×1189 | 594×841 | 420×594 | 297×420 | 210×297 | 148×210 | 105×148 | 74×105 | 203×279 | 203×297 | 335×279 |

(Sizes in mm. The sheet size limits what is printed.)

**Preferences:** Crosswires Solid, Broken or **Dotted**; Paste mode **Drawing**, Outline or Both; Cut Refer. Origin or **Block**; Text **Normal** or Outline; Expert Yes or **No**; **Data memory** (249000) and **Clipboard memory** (70000) in bytes. Bold is the setting seen at start. **Save** writes your settings to `MULTICAD.INF`; loading a library or a block file sets Paste mode back to Drawing.

## Layers (LAY)

**Ctrl+X** opens "Levels": 16 levels with a **Display** column (which are visible), editable names (4 is "Text", 16 "Guides") and a **Draw** column (the one new objects go on). Buttons: **User** (your previous display choice), **All** (show the levels in use), **Refresh** (close and redraw), **Ok** (close without redraw), **Cancel**. **Ctrl+V** shows all levels and **Ctrl+W** hides all. A level you hide in **Display** is shown again after the drawing is saved and loaded.

## Views (LOOK and keys)

| Key | Action |
|---|---|
| Z / Alt+Z | Zoom in / out. |
| Alt+W | World view: the whole sheet. |
| Alt+R | Redraw. |
| Clr Home | Back to the base position at magnification 1. |
| Alt+F | Mark-and-zoom: hold the button and drag a box. |
| Alt+V | Previous view. |
| Alt+K | Move the view by typing screen offsets. |
| Alt+M | Move the view with the mouse: click a point, click where it should go; right button ends. |
| Arrow keys | Page the view by 90%, with Shift by 10%. |

A drawing may open at a different magnification from the one you saved it at. If it looks empty, press Alt+W or Alt+R.

## Files

| Where | What |
|---|---|
| `DRGS\NAME.MDF` | Drawing: the program's own binary format. |
| `INFFILES\NAME.INF` | Settings saved with each drawing under the same name (746 bytes), read back when it is loaded. |
| `INFFILES\MULTICAD.INF` | Your default settings, written by Preferences > Save. |
| `*.BLK` | A saved block: the objects only, without a drawing header, with positions measured from the top left corner of the marked box. |
| `CADJA\*.ASC` | CADja ASCII drawings. |
| `LIBS\` | The symbol libraries (`ARCH`, `MECH`, `ELEC`, each `.LIB` and `.LIX`). |
| `FONTS\` | Vector fonts. |

### File menu

- **Clear:** empty the drawing. The name stays in the menu bar, so a later **Save** would overwrite that file.
- **Load drg.** (Alt+L): open a `.MDF`.
- **Load .INF** (Alt+N): load `MULTICAD.INF`, your preferences, units, sheet size and level names.
- **Save as..** (Alt+S): save under a new name. **Save:** save under the current name.
- **Print** (Alt+P), **Setup** (Alt+O, printer).
- **Quit** (Alt+Q).

**Traps with files**

- After a change, Clear or Quit may ask "The drawing has been changed." **Save / Lose / Cancel**. Return means **Save**, and opens the file selector. To throw the drawing away, click **Lose**.
- After you press Escape in the file selector, type the extension too. `PLAN` instead of `PLAN.MDF` saves a file with no extension; loading such a name that does not exist gives an empty drawing with no message, and the name appears in the menu bar as if it had worked.

### Import and export (XFER)

| Key | Action |
|---|---|
| Alt+J | **DXF import** (`.DXF`). |
| Alt+C | **CADja ASCII import** (`.ASC`). The file selector starts in the top folder; open `CADJA`. |
| Alt+X | DXF export. |
| Alt+E | CADja ASCII export. |
| Alt+D | **Save block:** writes the clipboard to a `.BLK` file. |
| Alt+I | **Load block** into the clipboard; then paste with F4. |
| Alt+T | **Text import:** a plain ASCII file into the clipboard, in the current text settings. |

In the public domain version 1.30, DXF export and CADja ASCII export write nothing: whether you choose Drawing or Clipboard, the program answers "[Drawing or clipboard is empty.] [Abort]".

Import works. A DXF file switches the drawing to millimetres, so a file with very small coordinates can be too small to see. A DXF circle arrives as an arc from 0 to 359.9 degrees. In a CADja file, lines and circles arrive on level 11, and a circle whose start and end angles are both 0 shows only as a dot; text becomes CADja vector text. CADja ellipses are made of arcs, and the program does not convert its own ellipses to these.

## Printing

1. **Alt+O**, "Printer Setup": **Epson compatible** (9 pin at 72 dpi; 24 pin at 180, 90 or 60 dpi) or **HP Deskjet** (300, 150, 100 or 75 dpi). Ok.
2. **Alt+P**, "Hardcopy Options": **Copies**, **Normal** or **As displayed**, and a paper button from A4 to 132 (80, US fanfold, is selected at start). **Print** prints; **OK** and **Cancel** leave the box.

The screen turns black with "PROCESSING & PRINTING" and a percentage; **Esc** aborts. Printing is slow at 300 dpi. With Deskjet output in **Normal** mode, a 2 × 1 inch box comes out 2 × 1 inches, in its place on the sheet, whatever the screen magnification. An empty drawing gives a blank page. In Hatari, point the emulated printer at a file (`--printer FILE`): the Deskjet setting writes PCL raster graphics there.

## The 5k limit

The public domain version allows **5000 bytes** of drawing data. A line or a box takes 24 bytes, so 208 boxes (4992 bytes) are accepted and the 209th is not. `Mem:` counts down from 249000, so the limit is reached when it falls below 244000.

The check comes after a command finishes. A chain of boxes then appears. **More** (or Return) goes on to the next one:

1. "<< MultiCAD v1.30>> Public domain version v1.30. Restricted use. 5k limit on drawing size." [More | No more]
2. "Public domain version v1.30 Obtain an 80 page manual and advice service when you register for the full version." [More | No more]
3. A request to send £24.95 to the author, with a postal address. [Go for it!]
4. "You can only Save, Quit or move around your drawing." [Register now]

**To save the over-sized drawing:** go through the boxes to the last one, click **Register now**, then press **Alt+S** at once. The boxes come back afterwards, so editing is over for that drawing. A saved over-sized drawing opens and goes straight to these boxes; to work again, quit, restart and load something smaller. It is safest to save before you get near the limit (watch `Mem:`). A large repeat grid or a library symbol can jump past the limit in one step.

## Common tasks

- **Draw to exact sizes:** set Units first, then type positions in the dialogs.
- **Repeat a shape:** X No./Y No. in its dialog, or mark it, F3, F4 and click Mouse as often as needed.
- **Mirror a part:** F1 and mark, F3, F6 or F7, F4.
- **Make a part half size:** F1 and mark, F2, F8 with Primitives `0.5`, F4.
- **Move objects to another level:** F1 and mark, F2, F9, type the level, F4.
- **Dimension with numbers:** Alt+B, switch Measure on, Ok, then Alt+2 or Alt+3.
- **Recover a lost view:** Alt+W, or Clr Home.
