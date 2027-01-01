# Using JIL2D 1b (Atari ST, 1988)

[![A wrench for a feed grinder](pictures/jil2d.png)](https://youtu.be/hHLaEU78WNg)

JIL2D is a monochrome 2D drafting program from JIL Corporation. This guide covers
**Shareware 1b**, dated 2 February 1988 in the startup script, which credits
Harvest Software Inc. The readme names L. T. Hall as the JIL contact and the
screen-menu script carries the initials LTH. JIL2D saves native drawings and
reusable geometry, and handles construction, dimensioning, lettering and hatching.
The startup message gives a limit of **400 saved lines**. Several file and
plotting commands belong to the commercial JILCOMP.

The examples and file behaviour below come from running 1b in Hatari. The menu
and icon reference also uses the installed `JIL2D.CFG`, `INIT2D.JIL`,
`SCRNMENU.JIL`, the in-program Help pages and the release's `3_README.JIL`.
Where a command's description comes from the supplied configuration, the
description gives the intended operation. Hardware output and features that
need add-on software are identified where they occur.

There's a [film of drawing a wrench for a feed grinder](https://youtu.be/hHLaEU78WNg) in it.

## Start JIL2D

Use Atari **ST High**, 640 × 400 monochrome, and a mouse. The release calls for
1 MiB RAM or more and about 700 KiB of storage. An emulated STE with 4 MiB and
EmuTOS 1.3 works in Hatari 2.6.1. On a monochrome Atari or in monochrome
emulation, you can start JIL2D directly. The release includes `MONOWARE.PRG`
and `MONOWARE.DOC` for trying it on a physical colour system.

Keep `JIL2D.PRG`, `INIT2D.JIL`, `JIL2D.CFG`, `SCRNMENU.JIL`,
`STANDARD.FNT`, `ANSIVERT.FNT` and `STANDARD.LIB` together. Open their
directory on the GEM desktop and double-click `JIL2D.PRG`. Wait while it reads
the configuration, fonts and library. Click **OK** in the startup box, then
**Back to work!** in the information box. Wait for **READY**. Open
**JIL > About JIL 2D** to see the information box again. The startup box also
shows free RAM and drawing counts when available.

The large area is the drawing, the small area below it is the command and
message scroll, and the right edge contains the icon pad. The title in the
drawing shows the view zoom, drawing scale, layer and style. The top strip
also shows cursor information when the pointer pauses. To leave, use
**System1 > quit**, confirm and answer the save question.

## Mouse, keyboard and prompts

- A left click in the drawing drops a point. The cross is the pointer and the
  diamond marks the current point in the drawing database. With the normal
  snap mode, a click favours nearby geometry or an intersection and otherwise
  uses the grid. The common snap icon switches between the available point
  drop modes. The initial grid spacing is **0.25** in the inch setup.
- Hold the **right button** with the pointer already over the drawing. The
  cross freezes at the location the command will use. Move while holding to
  highlight an icon, read its italic hint in the scroll and release to run it.
  The top nine icons switch pads. The bottom common icons pick a line,
  switch snap mode and select using a box.
- Hover over a menu title, move through its entries and click one. An
  uppercase entry usually posts another title to the right. **prev** and
  **next** change the System page. Click outside an open drop-down to close
  it. In the graphics area a subsequent click can add a point.
- Press **Insert**, or click in the scroll, to type a command. Press
  **Return** to run it. Return or the right button accepts a prompt's displayed
  value. Start typing to replace it, or use Left, Right and Backspace to
  edit it. Esc clears the prompt's value, Down continues onto the next line,
  and **Delete** aborts an input in progress. The Atari **Undo** key has a
  separate drawing function.
- Outside a prompt, letter keys act as commands. Shift, Control and Alternate
  can have different bindings. **S** ends the current line. **X** and
  **Shift+X** advance and retreat within a line. **N** and **Shift+N** move
  between lines. **D** deletes the current point and **Shift+D** deletes the
  current line. Arrow keys pan. The keys **1** to **9** post Construction,
  Geometry, Drawing, Change, Calculator, File, Dimension, Text and Figures.
- Press the Atari **Help** key or type `help-scrn` for the mouse, key,
  typed-command and line-style pages. Return advances. Many commands give a
  usage line when entered with missing arguments. Interpret commands without
  arguments carefully. For example, `fit` runs immediately and `add-pt`
  starts a prompt. On a PC keyboard emulator use its Atari Help, Undo and
  Insert mappings. In the tested Hatari setup, the keypad minus entered the
  hyphen in command names reliably.

The left button also accepts **strokes**. Hold it in the drawing, draw a
gesture fairly quickly, then release. The release readme teaches a closed
circle or triangle starting and ending at the top to zoom to the enclosed
area and a square **Z** beginning at top left to fit the drawing. Prefer
`fit` and **View > window** when you need predictable results. The
configuration includes strokes for panning, grid, selection, picking, deletion,
line navigation and construction. Their precise shapes matter.

## Draw a part

To enter a level segment and an upright segment, type these commands one at
a time with Insert and Return.

```text
add (1 2) (4 2) (4 5)
newln
fit
```

JIL2D calls a polyline a **line**. Each point extends the current line until
you end it with **S** or `newln`. Use `add-pt 1 2` for one exact point or
`add` for up to three parenthesized XY pairs per command. Repeat the first
coordinate to close an outline explicitly. A fourth pair in one `add` is
ignored without a message. X increases to the right, Y
upwards, and a 0° direction points right. The Geometry and Drawing pads also
offer point entry by X offset, Y offset, XY offset and angle plus distance.
A point by itself is valid database geometry. `fit` needs a nonzero extent
and can report a small rectangle or give an impractical zoom for a lone point.

To add a hole, start an empty line, add its centre and give a radius.

```text
add (2.5 3)
circle 0.5
newln
fit
```

The Geometry pad's **circle** icon asks for **diameter**. Its **two-point
circle** uses a centre followed by a point on the rim. **Three-point circle**
takes three rim points. **arc+** and **arc−** use a start point, centre and
end point in opposite senses. **arc3** takes three points on the curve. Try
it on an isolated line and inspect the sweep before saving. The example
`add (4 2) (3 3) (2 2)` followed by `arc3` reopened as a lower
semicircle. Reversing that particular arc with `reverse` left a record
that reopened with no visible segment.

The following procedures use the supplied Geometry pad and macros.

| Tool | Points and prompts |
| --- | --- |
| Polygon | Place a centre, then choose Polygon and give the number of sides and the radius. From an empty line it asks for the centre as well. |
| Ellipse | Put down a centre. Give full major and minor axis lengths, start and end angles (0 and 360 for a full ellipse), and rotation. From an empty line it uses the pointer for the centre. With two current points it uses those as the ends of the major axis and asks for the minor axis. A third point is available as the minor-axis reference. The macro builds straight segments at approximately five-degree intervals. |
| Fillet | Make the corner itself current, with a point on either side of it on the same line. From the last point of a three-point elbow, press Shift+X once. Choose Fillet and supply the radius. A radius of 0.5 rounds the corner of the example at (4, 2). Unfillet tries to replace the arc with the intersection of the straight legs. |
| Tangent to point | Start with a current point outside an arc or circle. Put the cross on the curve and choose the point-tangent tool. |
| Tangent between arcs | Put the current point near one arc and the cross near the other. Choose the arc-tangent tool. The indicated sides help choose the solution. |
| Arc to points, close, reverse, visibility | Arc to points converts the current arc to its control-point form. Close advances to the next point and toggles the connecting segment. At the end, this can close the line back to the first point without adding another point. Reverse changes point order. Visibility toggles the segment at the current point. Save a copy before changing a curve's point order. |

### Construction and tracing

The first pad supplies horizontal, vertical and angled guides through the
snapped pointer. Put the cross where the guide should pass, hold the right
button and choose a tool. The angled guide asks for an angle. There are also
construction circles and tangents, a guide through an existing segment, a
bisector, and combined horizontal and vertical construction. The offset and
parallel tools use a segment near the cross. The perpendicular tool projects
the current point onto the line or arc near the cross. The geometry carried
by a construction line is saved in native drawings. Use **Delete > cnstrct
lns** to remove guides after tracing the outline with ordinary points.

### Pick, select and change geometry

Use the common **Find** icon over an object to make its line current. Then
use **X** and **Shift+X** to get the right point. This changes the editing
location. To operate on several objects, use **Select** or the common box
icon. To form a box, start at one corner and use the right button to grow it
to the opposite corner. **Parms** switches its general selection rule between
fully enclosed and intersecting. The explicit **enclosed** menu items use
enclosure. Point selection has a **pt first** option for creation order.

**Attributes** sets the *chosen attribute*, the target of many Change, Text
and Bins icons. It can be current, selected, points, a style, a layer,
construction, text or all. For example, select the parts to copy, choose
**Attributes > selected**, then use **Copy** in Change. The move and copy
icons normally use a typed XY displacement or the difference of two
temporary current points. Start from an empty current line when supplying a
typed offset. The typed forms let you name the target explicitly.

```text
move selected (2 0)
copy (layer 19) (0 3)
rotate selected (0 0) 90
scale selected (0 0) 0.5
mirror selected (0 0) (0 5)
```

Rotate and scale use a pivot. Mirror uses two points on the mirror axis. The
Change pad supplies horizontal, vertical and XY moves, move, rotate, scale,
mirror and mirrored copy, stationary copy, blink to identify the target,
circular and rectangular arrays, repeated copy and delete. The array tools
ask for the centre or increments and counts appropriate to their layout.
Start with a small selection to check where the copies go. **Delete >
safety on** uses the last deletion's recovery bin. The Atari **Undo** key or
`undo` retrieves it. Save before complex edits since the recovery bin is
for deletion.

### Layer, style and view

New drawings start on numbered layer **0**, style **1**. **Parms > layer**
and **style** apply to the current and selected lines and set the working
values. For exact assignments use `set-layer current 19` and
`set-style current 3` for the current line, or use `selected` instead.
Styles 1–7 have different stroke patterns and weights. The final Help page
shows them. **Hidden lines are not saved:** a drawing written while a layer is
hidden does not contain that layer's lines, so unhide everything before
saving. The Layers menu can hide or reveal layers, move or copy geometry
to another layer, and give numbered layers session names. Check hidden
layers before judging whether a load or a change worked.

**View > fit** or `fit` fits the drawing. Zoom in and out change magnification
by a factor of two. **zoomto** asks for a factor, **window** asks for a box,
and the arrow keys pan. `redraw` repaints the drawing and grid. Save and
recall named viewpoints in the View menu. **Parms > dwgscl** changes
the drawing scale separately from the view zoom. **Parms > units** switches
the interface between in and mm. A unit toggle and scale change did not
change the stored XY values in the basic native-save tests. Verify a known
length when moving a file between systems.

### Dimension, letter and hatch

For a horizontal dimension, use a **fresh line** and enter:

```text
add (1 2) (5 2) (3 3.25)
hdims
```

The first two points are the measured endpoints and the last point places the
dimension line. This example displays **4.00**. Use `vdims` for vertical
measurements and `skdims` for a dimension parallel to the measured line.
For a 90° angle, enter `add (1 2) (4 2) (4 5)`, then `add-pt 2.5 3.5`
and `angdim` on a fresh line. The first three points are the two ends and
their shared corner, in line order. The fourth point places the dimension.
For a radius dimension on a circle centred at (3, 4) with radius 1.25,
end the circle's line and enter `add (4.25 4) (3 4) (5.5 5.75)` followed
by `raddim 1`. The rim point and centre give the radius, and the last
point positions the label. `diamdim 1` uses the same inputs for a diameter.
Use the corresponding `2` command for the alternate arrow layout. The program
stores the defining points and format and regenerates the label and arrows
when it opens the drawing.
The dimension formatting pad offers decimal inches, fractions, feet and
inches, mm, dual units, tolerance and a dimension value control. Use the
precision icon to set a format such as `#.##`. For a symmetric tolerance,
type `toldim`, enter `0.03`, then make a horizontal dimension with `hdims`.
The four-unit example displays **4.00±0.03**. Invoke `toldim` again to
switch off the tolerance for later dimensions. The **What** menu's distance,
angle and area items report measurements in the scroll. The `textdim`
command takes custom dimension text and an h, v or s direction.

For text, finish the preceding line, give one anchor point and then choose
the **text** icon and type the wording. Set text height, rotation and
justification beforehand. For the following typed example, a height of
0.5 and angle of 30° give a rotated standalone label.

```text
add (2 3)
text 0.5 30 (-1 -1) Tab
newln
```

`(-1 -1)` is the initial justification. Use `(two words)` as one
command argument for text containing spaces. The Text pad also offers title
text, edit text, leader labels, balloons, surface finish marks, centre lines
and arrows. Start a label or balloon with at least the arrow target and the
label location. It asks for the wording. Set balloon diameter and label
height before placing one. The standard figure library supplies the arrow and
finish symbols.

Hatching uses a closed boundary. End the boundary line, select it, select
**Attributes > selected**, then choose the Text pad's **steel** or **iron**
hatching icon and supply spacing and angle. The repeat-hatch icon uses the
last hatch settings. On a sheet containing only the closed boundary you can
use the following tested command for steel hatching with spacing 0.45 at
45 degrees.

```text
crosshatch all 1 0.45 45
```

If no strokes appear, check that the outline closes, the target includes it,
and the spacing is small enough for the shape. Native files retain the
clipped hatch strokes.

### Make a font glyph

In a font drawing the integer X position selects the character cell. For an
original chevron in the `A` cell, start with a clean sheet and enter:

```text
add (65 0.8) (65.4 0) (65.8 0.8)
newln
.write-binary all STEP.FNT
```

**Fonts > save font** uses the same writer. On a fresh sheet, use
`.loadfont 0 STEP.FNT` to put this font into slot 0. Place text containing
`AAA` and three chevrons appear. The one-glyph file defines only `A`.
**Fonts > ansi** restores the default font to slot 0. **Fonts > edit font**
opens font geometry so you can work on its strokes.

### Place and reuse figures

A **definition** is named geometry in the figure library. An **instance**
places that definition at a point, with its own angle and scale. The startup
script loads `STANDARD.LIB` if it is beside the program or in the
`FIGURES` directory. It supplies `arrow`, `finish` and drawing title
figures `typea` through `typee`.

1. Post **System3 > FIGURES** and set the instance angle and scale. The
   defaults are 0° and 1.
2. Put the cross at the placement point, or put down a single point to give
   the location exactly.
3. In the Figures pad choose **define instance**. Read the figure names in
   the scroll and type one. For an exact placement without a temporary point,
   enter `.definst arrow (2 2) 90 0.75`. This placed a 90° arrow at
   (2, 2) with scale 0.75 in the tested drawing.
4. Save and keep the matching library available when reading the drawing.
   **Explode** turns instances of the named figure into ordinary geometry.
   **Delete figure** removes the definition and associated instances. Use a
   fresh drawing or save a copy before trying either operation.

The File pad can read and write `.LIB` files. **File2 > read figure**
expects a `.FIG` and a name for its definition. The tested 1b program
rejected its own newly saved standalone FIG at this step with **bad version
number**, because figure import reads only file version 1 and 1b writes
version 15. In a copy of the FIG, changing bytes 3 and 4 from `00 0f` to
`00 01` made it import, and `.writefiglib` then saved it in a library. The
same FIG reopened as geometry using `.read-binary`. A figure definition keeps
only lines. Figure instances in an imported file are placed loose in the
current drawing instead.
A library supplied with the program loaded and its named figures placed
normally. The architectural and electrical icon pages expect separate
figure files and libraries. The configuration looks for `ARCHFIGS.LIB` and
`ELECFIGS.LIB` beside the program or under `FIGURES`. The individual part
icons also name files such as `RESIST1.FIG`; those add-ons are absent from
the 1b release tested here.

## Open, save and exchange files

Post **System2 > FILE**, then hover over **File1**. Select **next** there
to change the same title to **File2**. Use the Atari file selector to set the
drive and directory and enter an 8.3 name. For a new file, make sure the
filename field contains the name you intend to save.

| Entry | What it does |
| --- | --- |
| File1 **edit** | Opens a DWG as a replacement. Confirm erasing the current drawing. Save your work first. |
| File1 **load** | Adds a DWG to the current drawing. This can create overlapping geometry. Fit afterwards and check a reference point. |
| File1 **save selct**, **save all** | Writes selected objects or the full drawing as DWG. The optional buffers prompt is for named JIL text buffers. For an ordinary drawing, answer No. |
| File1 **snapshot** | Sends a screen image to a printer, according to the command hint. Requires a suitable Atari printer setup. |
| File1 **PLOTTER**, **METAFILE** | Posts the output parameters described below. |
| File2 **read figure**, **save figure** | Imports a named figure definition or writes the drawing as standalone FIG geometry. See the version behaviour above. |
| File2 **wrte IGES**, **wrte dxf**, **wrte ascii** | Attempts IGS, DXF or ASC export. Each displayed a JILCOMP-only alert in the tested shareware program. |

To start a clean drawing without opening a file, use **Delete > all**
and confirm. To inspect a FIG as a drawing, clear or save the current sheet,
then use Insert, `.read-binary PART.FIG`, Return and `fit`. This is the
same binary reader underlying the DWG load command. In 1b's own saves the
first four bytes are `01 4d 00 0f` for both DWG and FIG. The release also
ships the older native drawings `JIL.DWG` and `MOUSE.DWG`, with
`01 4d 00 01`. In 1b the binary reader displayed both older examples. A fit
on the larger `MOUSE.DWG` took longer than loading it. JIL2D's DWG extension
refers to its own format. Use a known working native copy before trying an
unfamiliar drawing.

**Save origin.** When the current point is live, both native writers can
use it as the saved origin. A translated triangle or polyline can therefore
reopen at the same position as its untranslated counterpart. In a simple
test ending the line with `newln` before saving preserved the entered
positions. Check a known point after reopening whenever position matters.

**Reopen copies in Hatari.** On a writable Hatari GEMDOS drive some reads
displayed the geometry and then appended bytes to the DWG. Keep the original
save elsewhere and open a disposable copy for verification. The FIG copies
used for the corresponding tests did not gain that trailer. A native file
may use figure names, so keep the matching library beside it.

The Plotter menu takes arc resolution, extra options, paper size A through E
or custom width and height, and HP or Houston plotter type. **direct**
targets the Atari auxiliary output. **write-plt** asks for a PLT file.
The Meta menu sets world extents, paper size, window extents and scale.
Its **WRITE** asks for a GEM metafile. Both PLT and GEM file output gave
the JILCOMP-only alert here. Direct plotting and printer output require
hardware or an emulated peripheral and were not tested. The File pad also
shows 3D model import by front, top, right, isometric or prompted view.
Those icons refer to JILMOD `.MOD` input, whose translator and modeller
are separate products. The release's MONOVIEW slideshow illustrates those
products.

Use **System1 > SCREEN** to **make .MON** or **make .PI3** and to view either
kind again. These commands handle monochrome screen images. The **view**
items open the chosen image over the interface. Left-click to return to
the editable drawing. The separate
`MONOVIEW.PRG` slideshow uses `MONOVIEW.DAT` to order the bundled slides.

## Menus and settings

The side menus stay posted when the System page changes. If a menu reports
that it is already posted, look for its title on the bar. Lowercase **w**
runs the stock command to remove posted secondary menus. The following names
use the capitalization and abbreviations that appear in the configuration.

### System1

| Menu | Commands |
| --- | --- |
| **System1** | **prev** goes to System3. **SETUP**, **ICONS**, **BINS**, **PARMS**, **SCREEN** post their respective menus. **next** goes to System2. **quit** asks whether to quit and then whether to save. |
| **Setup** | **set grid** gives spacing. **draw grid** toggles grid dots. **def key** waits for a key and asks for its command, with confirmation for an existing binding. **backgnd** selects black or white. **SETTIMER**, **SETSCROLL** and **CURSOR** post the menus below. |
| **Timer** | Presets **30**, **60**, **90**, **120** and **200 sec**, or **choose**, set idle time before the screen begins cycling. **blkrate** sets its pattern cycling rate. |
| **Scroll** | Set the message area to **2**, **3**, **5**, **10** or **15** lines, or use **choose**. More lines help when a macro prints a list or measurements. |
| **Cursor** | **delay** changes how soon the pointer displays information. **none**, **delta**, **polar**, **current** and **time** choose the display. |
| **Icons** | **edit icons** invokes the configured external icon editor. **read icons** loads a CFG and reposts pads and menus. **post icon** asks for an icon name, column 1–3 and row 1–8 of the user pad. **post user** shows that pad. **make cnfig** writes a new `MCCOMP.CFG` using the current configuration. Keep a separate copy of the original CFG. |
| **Bins** | **edit** swaps the current drawing with an internal bin. **store** sends objects with the chosen attribute to a bin. **clear** empties it. **get** retrieves its objects. **draw** displays what is in it. **lncnt** counts lines in a bin or all bins. The menu prompt offers **0–13** but **edit** and **get** rejected 0 in the test. Use **1–9** for temporary work. The shipped macros also use bins for Help, hidden layers and Undo. Save important drawings to disk. |
| **Parms** | **layer** and **style** set the current and selected lines' values. **precis** sets precision for the measurement/verification tools. **ovrsht** sets dimension overshoot. **htrad** changes the pointer's hit radius. **dwgscl** sets drawing scale. **units** toggles in/mm. The **enclosed/intersect** item changes the box rule. |
| **Screen** | **view .MON**, **make .MON**, **view .PI3**, **make .PI3**. They use the file selector and ask before replacing an existing screen file. |

### System2

| Menu | Commands |
| --- | --- |
| **System2** | **prev** goes to System1. **VIEW**, **LINES**, **FILE**, **DELETE**, **SELECT** and **UNSELECT** post the corresponding titles. **next** goes to System3. |
| **View** | **zoom in**, **zoom out**, **zoomto**, **fit**, **window**. **saveview** names the current centre and zoom in the session. **get-view** asks for one of those names and restores it. **clearviews** clears the stored names. |
| **Lines** | **n next ln**, **N prev ln**, **s new ln**, **x next pt**, **X prev pt** navigate and end lines. **start ln** prompts for a layer and style. Use **s new ln** first if you intend to end the old line. |
| **File1**, **File2**, **Plotter**, **Meta** | See [Open, save and exchange files](#open-save-and-exchange-files). **next** switches between File1 and File2. |
| **Delete** | **D curln**, **d curpnt**, **cnstrct lns**, **selected**, **style ?**, **layer ?**, **all**, and the **safety** toggle. The last-deletion recovery is enabled only by **safety on**. |
| **Select**, **Unslect** | **current**, **style**, **layer** and **all** act on whole lines. **points** boxes points, **pt first** uses creation order, and **enclosed** boxes whole objects. The two menus apply or remove selection. Posting **UNSELECT** gives a title spelled **Unslect**. |

### System3

| Menu | Commands |
| --- | --- |
| **System3** | **prev** goes to System2. **WHAT**, **LAYERS**, **FONTS**, **FIGURES**, **ATTRIBUTES**, **MANAGEMENT** post their menus. **next** goes to System1. |
| **What** | **line** and **segment** report the current line and segment. **dist** measures the segment. **area** uses the current outline for the outside and the selected objects for the inside, and reports area and perimeter. **angle** measures the corner around the current point with adjacent points. **calc** prompts for an expression. |
| **Layers** | **hide** and **unhide** alter display of specified layers. **change** and **copy** choose a layer, selected lines or another attribute, then a destination layer. **name**, **list** and **clear** manage the numbered layers' session names. |
| **Fonts** | **ansi** and **standard** load the supplied fonts into library slot 0. **loadfont** opens a user-file selector. **edit font** reads FNT geometry into the drawing interface. **save font** writes current geometry in a file named FNT. Use a separate sheet for font editing. The bundled fonts use the older native drawing header. |
| **Figures** | **angle** and **scale** set the next instance's rotation and size. **arch figs** and **elect figs** try to load the separate libraries. |
| **Attribs** | **points**, **current**, **selected**, **style**, **layer**, **const**, **text**, **all** set the chosen attribute. Enter a number when selecting a single style or layer. |
| **Manage** | **editor** and **shell** invoke external programs if configured. **date-time** displays or changes the Atari clock. **dumpmac** writes a named macro to a JIL file. **readmac** reads and runs a JIL file. **sound** toggles sound. |

## Icon pad reference

Names below describe the stock pads. Read the hint for the exact icon before
releasing the button. A pad can open another pad with more settings.

| Pad | Tools below the nine selectors |
| --- | --- |
| **Construction** | Horizontal, vertical and angled guides. Construction circle and tangent. Guides through a segment, bisector, horizontal/vertical pair, offset, parallel through the current point and perpendicular. End line. |
| **Geometry** | Positive and negative arc, three-point arc, radius/diameter circle tools, two- and three-point circles, tangent between two arcs or from a point, polygon, ellipse, fillet/unfillet, add/delete point, arc to points, X/Y/XY/polar offsets, close and reverse. |
| **Drawing** | Next/previous/end line, next/previous/delete point, polar and XY offsets, delete line, exact point and X/Y offset, close, reverse, visibility, construction offset and horizontal, vertical and angled construction. The rubber band toggle changes the pointer preview while drawing. |
| **Change** | Scale, move, X/XY/Y move, rotate, mirror, copy, stationary copy, mirrored copy, blink, circular array, rectangular array, repeated copy along a temporary line, delete by chosen attribute and delete all. |
| **Calculator** | Segment length, coordinates of current point/pointer (with an option to store in a vector or buffer), arc information, divide into equal segments, perpendicular/intersection, fractional length, extend to a length or by a distance, midpoint, centre of an arc, bisector and offset. Use **What > calc** for arithmetic. |
| **File** | Write IGES and GEM metafile, load and save native DWG, read and write figure library, plot file, write named macros, five JILMOD view imports and drawing-title figure selection. Export restrictions are described above. |
| **Dimension** | Horizontal, parallel and vertical dimensions, format and precision, angular dimension, outside/inside radius and diameter, centre point, offset, perpendicular, horizontal/vertical construction and the older horizontal/vertical/sloping verification tools. The **format** subpad sets feet/inches, inch↔mm conversion, dual-unit options, decimal or fractional inches, tolerance, dimension value and return. |
| **Text** | Angle, justification, height, title text, balloon diameter, place/edit text, label, balloon, finish symbol, arc centre line, arrow, steel/iron hatch and repeat hatch. |
| **Figures** | Switch between electrical and architectural symbols. Electrical pages include resistors, capacitors, batteries, microphone, antennas, crystal, fuse, ground, chassis, transistors, key, module and speaker. Architectural subpads cover windows and doors, plumbing fixtures, outlets, switches, appliances, buzzer, bell and telephone. The last row includes explode, place a named instance and delete figure. |

## Typed commands, calculation and macros

The calculator accepts expressions. Try **What > calc**, then
`2*{3+4}`. From Insert, `= 2*{3+4}` gives **14**. Use braces to
group arithmetic inside the expression. Geometry interfaces often
accept expressions and fractional values. For repeated sizes, set a named
buffer and use it in an expression or pass it to a command. Write numeric
settings with an equals sign, `set PX = 3.5`. In testing, `set PX 3.5` stored
text that counted as 0 inside an expression such as `[= PX/2]`. The supplied
startup script is an example of using variables to set the grid, cursor,
format, scale and options. Numeric vectors such as `@v1` can hold
coordinates. `@c0` is the current point, and adjacent current-line points
can be addressed by index.

A JIL file is plain text containing commands. Use short command lists with
semicolons between statements and parentheses for grouping. Try saving the
following as `CORNER.JIL` in the current Atari directory.

```text
macro corner (
    add (1 2) (4 2) (4 5);
    newln;
);
```

On a fresh sheet type `.read-macro CORNER.JIL`, then `corner` and
`fit`. The first command loads the definition. The second runs it.
Top-level commands in a file run as it loads. From **Manage > readmac**
you can use the file selector instead. **dumpmac** writes a named
definition. The File pad's macro writer accepts a list of names.
A long, approximately 4 KiB test script ran only its final portion in
the tested setup. Split long imports into short JIL files and wait for
**READY** between them.

The configuration itself defines menus, keyboard actions, icon layouts and
strokes. The Help page gives `menu <id> <title> <entry> <action> …` as
the form for a custom menu. Try a disposable definition with
`menu 20 MyMenu redraw redraw`, then remove it with `menu 20`.
**Setup > def key** changes a binding in the active session, and
**Icons > make cnfig** exports the configuration. To investigate an
existing macro, `expand name` shows its body in the scroll. Raise the
scroll area first when reading long results. Back up configuration and macro
files before changing startup behaviour.

## When a drawing looks wrong

- Check **READY** before typing. A pending prompt consumes the same keys
  you would use as shortcuts. Delete cancels the prompt. Use Insert again
  after cancelling.
- If nothing seems to have been added at exact coordinates, use **View >
  fit**, then zoom out once if text or a leader clips the view. Check
  hidden layers, visibility and whether the current tool actually wrote
  geometry.
- If a new command changes an earlier line, end the old one with **S**
  first. Many curve, lettering and dimension tools convert the current
  points in place.
- If paste or macro content appears garbled, use the Atari **Insert** prompt
  with short commands and check the scroll. A typed dash and an emulator's
  top-row minus can differ. Use the keypad minus if your map requires it.
- If you need to inspect an older native file or compare saves, work against
  a copy. Check a dimension or known pair of coordinates, the visible
  layers and the required figure library after loading.
