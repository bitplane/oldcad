# Using Claris CAD 2.0v3 (Classic Macintosh, 1991)

[![A mesh screen for drying seeds](pictures/claris-cad.png)](https://youtu.be/PtBnGgVp2eU)

Claris CAD is a 2D drafting program from Claris Corporation and Craig S. Young of
Computer Aided Systems for Engineering. It combines Macintosh drawing tools with
numeric positioning, geometric snap, scales, layers, walls, hatching and drafting
dimensions. The program's About box identifies this release as 2.0v3, July 1991.

The examples below use System 7.5.3 in Basilisk II. The menu names are from the
running program and its menu resources. Where a less common tool or option is
described from the supplied **Claris CAD Help** stack, the guide gives the
documented procedure. The installed media contained help and tutorial drawings.
The printed User's Guide, Tutorial Workbook and New Features Guide were
referenced by contemporary sources but were unavailable in this session.
[Contemporary review](https://archive.computerhistory.org/resources/access/text/2023/11/102803715-05-005-acc.pdf#page=63)

There's a [film of drawing a screen for drying seeds](https://youtu.be/PtBnGgVp2eU) in it.

## Install and start

1. Expand the five StuffIt archives and mount the 800 KB Macintosh disks named
   **Claris CAD program 1**, **Claris CAD program 2**, **Claris CAD Utilities**,
   **Claris CAD Help**, and **CAD 2.0 Tutorial Files**. Maintain Macintosh files'
   data and resource forks. For an emulator that takes raw floppy images, the
   supplied Disk Copy 4.2 images contain 819,200 disk bytes beginning 84 bytes
   into the image. The tag bytes following the disk data can be left out.
2. Launch **Claris CAD Installer** from program disk 1. The installer asks for
   1,736 KB free. Use **Desktop** in its destination dialog, open the Mac's hard
   disk, and then click **Install**. With all the disks mounted, the installer
   finds its other parts automatically. The installed application has the
   name entered in the destination dialog, normally **Claris CAD**.
3. Start the installed program. The personalization prompt accepts a Name
   with Company blank and the Serial Number field left at its supplied text.
   If you cancel the prompt on the first launch, you go back to Finder.
4. If you see a warning about floater actions, quit. In Finder select the
   application, choose **File > Get Info**, and increase **Preferred size**.
   A preferred size of 8,192 KB worked on a 32 MB guest. The installed default
   was 1,800 KB. On a bigger screen this can be too little for the floaters.
5. For built-in help, put **Claris Help System** and **Claris CAD Help** in
   **System Folder > Claris**. Make the Claris folder if needed. Open
   **Apple menu > Help**. Contents introduces the document, desktop, tools,
   modifiers, editing, copying, customization, layers, libraries and printing.
   The Index and glossary provide other ways to find a topic. The Help disk
   also contains color stationery, fonts and a symbol sampler.
6. To enable the filters on the Utilities disk, put **Claris XTND System** in
   **System Folder > Claris** and the filters in its **Claris Translators**
   folder. Quit and reopen Claris CAD after installing these. Install the
   **GD&T Font** through Finder if you need geometric dimensioning symbols.
   [Claris instructions for the Claris folder](https://savagetaylor.com/til/TA47828.html)

## Start a drawing

- **File > New** opens a sheet. Its title shows the drawing name and active
  layer. White is the drawing page at the current view, and the stippled area
  marks the space outside the page. Scroll to move around the sheet. The
  lower left of the window has layer controls and the view percentage.
- The left palette has drawing and selection tools. Click a tool for one
  operation, or double-click to keep it selected. Press and hold the small
  triangle to expose the tools or methods in that group. Drag onto the
  choice and release. A method is a way of giving points to the same tool,
  for example specifying a circle by its center and edge or by its diameter.
  **Layout > Show Modifiers** brings back the companion palette if hidden.
- With the starting mouse settings, drag for lines, boxes and circles.
  Some methods require a drag followed by a click, or a sequence of clicks.
  The crosshair, status fields and pointer icons show what is being entered.
- To make a simple dimensioned drawing, choose the line tool, drag from one
  intersection of the displayed grid to another on the same row, then choose
  the straight dimension tool. Drag from the middle of the line to a point
  below it and release. Choose **File > Save** and save as **Claris CAD**.
- In **Layout > Preferences**, Mouse can change the drawing gesture to
  click-lock or click-click. Check this if the same tool behaves differently
  on another installation.

## Positions, scales and snapping

**Layout > Rulers** holds six ruler definitions. The drawing ruler shows the
current definition's real-world scale. The two rulers in the dialog relate page
distance to drawing distance. Choose units, divisions, precision and roundoff
there. The small numbered box where the rulers meet names the current ruler.
Option-click advances to the next definition and Option-Shift-click goes back.
Each object keeps the ruler it was drawn with. If something is selected when you
change the ruler, the program asks **Do you want to replace rulers for selected
objects?** Answer Yes to have those objects read in the new units and scale.

Changing the ruler can also change the grid. A drawing's numbers depend on the
ruler in use. For example, an inch on paper can represent four feet in the drawing.

Click a ruler to move the origin on that axis, or drag from the numbered box to
set both axes at once. Click the box to put zero back at the sheet's upper left.
X increases to the right, Y increases upwards in the Location and Info readouts.
Choose **Layout > Turn Autogrid On/Off** to toggle grid snap. The grid's drawn
dots have their own **Show/Hide Gridlines** command. The distance shown by a
rounded readout can differ slightly from the stored value.

The bar below the drawing is **Location**. It shows X/Y from the origin,
H/V from the reference point, A for angle and L for length. Some tools add R,
D, W, S or % fields. During a drag, type the corresponding letter to enter a
value. Tab steps to the next field and Enter or Return applies the values.
To move a selection numerically, press backslash and enter the displacement
in H and V. Fields accept arithmetic and ruler units. You can copy a measured
value from the **Info** floater into a Location field and add an offset there.

The **Graphic Guide** has two parts. Guidelines appear when you pause over
useful points, and the dynamic modifier finds geometry near the cursor.
**G** shows or hides guidelines, **N** toggles dynamic snapping, and **K**
toggles preview cursors. An asterisk marks the point the modifier found.
**Option-A** holds the current guidelines in place and **Option-Shift-A**
releases them. If a point keeps jumping, check dynamic snapping and Autogrid
before moving the origin. Tracking distance, dwell time, guideline weight
and midpoint memory are in the Graphic Guide preferences.

Use the modifiers on the right for explicit snaps. The positional modifiers
are **Dynamic/Any Point**, **End Point**, **Center**, **Intersection**,
**Invisible Intersection**, **Point On**, **Corner** and **Percent**. Invisible
Intersection uses the projected meeting point of two objects. Point On accepts
a distance from the nearer end in D, and Percent accepts a fraction of the way
along in %. **Perpendicular**, **Tangent** and **Offset** constrain geometry
relative to an object. For example, select the line tool, use End Point to
start at an existing endpoint, then use Perpendicular for the second
constraint. **E** invokes End Point. Shift combines modifiers and a double
click keeps a modifier active. Shift also constrains angle to horizontal,
vertical or the configured intermediate angle when dragging freely.

## Drawing tools and methods

The table follows the main groups in the left palette. The method names and
the less common constructions come from the bundled help. The drawings
made and reopened for this guide used Line, Rectangle, Circle, Circular Arc,
caption Text, Wall, Linear Dimension, Hatch, Layers and Library.

| Group | How to use it |
|---|---|
| Selection | Click an object or drag a selection box. Shift adds or removes individual objects. The selection Filter floater includes or excludes specified tools and colors. |
| Text and Label | For a caption, click and type. Drag a text box for a paragraph that wraps. Return makes a new line and Enter or clicking outside commits the text. For a label, drag the leader from its target to the text position, then type. The left bracket toggles the direction of the leader. Set boxing or a balloon in Dimensions. |
| Line and Point | Drag endpoint to endpoint, center to endpoint, or along a construction line according to the method. L sets exact length for an ordinary line and A sets angle. Click for a point. |
| Rectangle and Square | Drag opposite corners, or use center-to-corner. For a rotated rectangle, give the first edge and click the next corner, or give center and edge and click a corner. Shift makes a square in the first two methods. |
| Fillet, Chamfer and Rounded Rectangle | A 1-point fillet or chamfer starts inside the corner. A 2-point operation drags from one side to the other. In the 3-point method, give the two objects and click to locate the result. R sets fillet radius. A and L set chamfer angle and length. **Trim** controls whether to extend or cut back the original sides. Rounded-corner and round-ended rectangles have the same positioning methods as rectangles. |
| Circle, Concentric Circle and Ellipse | For a circle, drag center to edge or across its diameter. The three-edge method starts with a drag across two positions and ends with a click on the third. For a concentric circle use an existing center and a different radius. An ellipse uses opposite corners, center to corner, or center to edge and a final corner. |
| Circular Arc and Elliptical Arc | A circular center-edge-edge arc starts with a drag from the center to one end and then a click at the other end, counterclockwise. The other circular methods include center-edge and radius-edge-edge. For the latter, set R and drag between the ends. The elliptical arc methods are corner-corner, center-corner and center-edge-corner. The elliptical methods use clockwise input. Shift can constrain to a quarter ellipse where the method allows it. |
| Freehand and Spline | Drag to trace a freehand shape. For a spline, click at least four points and double-click the last. Delete backs out a point before completion. |
| Polygon, Double Lines, Regular Polygon and Wall | Click vertices and double-click the end, or click the starting point to close. Preferences controls automatic polygon closure. For a regular polygon enter 3–16 sides, then drag from center to the middle of an edge or to a vertex. For Double Lines set W in Location. Walls use the **Walls** floater for end caps, corner joints, justification and width. Each wall segment can be edited on its own. |
| Linear, Chain, Datum and Ordinate Dimension | With two-point linear dimensioning drag from the measured object to the dimension location. With three-point, drag between measurement points and click the placement. Chain continues from the last point, Datum measures from a common start, and Ordinate gives offsets on a selected axis. Double-click a chain or datum tool before continuing across more points. |
| Angular Dimension | Use the three-point method on two existing sides, or the four-point method with a vertex, the two directions and the position of the label. Shift permits measuring against an axis. |
| Diametral and Radial Dimension, Center Mark | Drag from the circumference to the dimension location. A center mark indicates the center of a circle, arc, ellipse or rectangular object. Use the Dimensions floater to set dimension and label appearance and **Layout > Drawing** for drafting-wide conventions. |

For an oblique item, linear dimensioning measures its length. Shift-drag gives
its horizontal projected distance and Option-Shift-drag gives its vertical
projected distance. Option-drag with the three-point method can measure
perpendicular distance between parallel sides. While placing a dimension,
**[** changes the leader side and **]** changes whether arrowheads are inside
the witness lines. To move the displayed number, select the dimension and
drag the number. Check **Info** for the dimensions of the actual geometry.

## Editing and the menus

Mac shortcuts below use **Command**. Menu commands are available with a
single-button mouse by holding the button on the menu title, moving to the
entry and releasing. Some menus can be flattened with **Layout > Preferences
> General > Hierarchical menus**.

### File and Window

| Command | Use |
|---|---|
| New, Open, Open As Library | New is Command-N and Open is Command-O. With a drawing open, Open As Library (Command-Shift-O) opens a library palette so you can borrow parts. |
| Close, Save, Save As, Revert | Close the front document, save it in place, give it a new name or format, or reload its last saved contents. The shortcuts are Command-W, Command-S and Command-Shift-S for the first three. |
| Place File | Bring a file into the open drawing. The choices depend on built-in support and the XTND filters installed. |
| Window | Tile, Tile Horizontal, Tile Vertical and Stack arrange documents. Open Floaters and Close All Floaters manage floating palettes. Set Gravity Point controls where they open. Choose a drawing name at the bottom of this submenu to switch documents. Preferences can move Window to the menu bar. |
| Page Setup, Print, Quit | Set page and device options, print or plot with the chosen driver, or quit. Command-Shift-P, Command-P and Command-Q. |

### Edit and Arrange

| Command | Use |
|---|---|
| Undo, Cut, Copy, Paste, Clear, Show Clipboard | Standard Macintosh edits. The clipboard floater shows what was copied and has horizontal, vertical, both or no flipping. Use the paste point to position copied parts precisely. |
| Duplicate, Linear Duplicate, Polar Duplicate | Duplicate copies the selection. Linear makes an array with a count and offset or spacing. Polar makes copies through a sweep around the chosen center. |
| Select All, Select Adjoining | The first respects the active layer and selection filter. The second continues a chain of lines and arcs joined by their endpoints. |
| Clean Up | Select the meeting lines or use the tool at the intersection. The Clean Up floater offers ways to trim or extend the ends, including corner and tee junctions. |
| Reshape, Trim | Reshape exposes editable handles. Add a handle by clicking or delete one with Option-click. Unsmooth a spline or smoothed object before adding handles. Trim removes or extends segments. Location gives a length or angle field and can divide a line or arc into equal segments. |
| Smoothing | Spline Smooth makes a cubic B-spline from a polygon with at least four vertices. Smooth rounds corners and Unsmooth restores sharp ones. |
| Move Forward, To Front, Backward, To Back | Reorder overlapping objects on a layer. Use the Layers floater to change layer order. |
| Align, Alignment | Apply the current alignment settings, or open the dialog to set horizontal and vertical alignment and spacing. |
| Rotate, Mirror, Flip Horizontal, Flip Vertical, Scale | Rotate about the reference point, make a reflection with the mirror tool, flip around a horizontal or vertical axis, or scale the selection. Use Info and Location for numeric input. |
| Group, Ungroup, Lock, Unlock | Treat a selection as one object, break it into editable members, or protect and unprotect it. Keep a hatched region and its boundary in a group when moving them together. |
| Join, Unjoin | Join connected lines on the same layer into a polygon. Unjoin breaks a polygon, rectangle or rounded rectangle into lines and arcs. |
| Library | Add the current selection as a named reusable part. Command-click sets its paste point. Use the library window to look up a part and paste a copy. |

### Layout

- **Turn Autogrid On/Off**, **Show/Hide Gridlines**, **Show/Hide Rulers** and
  **Show/Hide Page Breaks** control the drawing aids. **Show/Hide Location**
  and **Show/Hide Modifiers** control the entry bar and modifier palette.
- **Show/Hide Info** opens the object's editable positions, sizes, angle,
  layer and ID. **Show/Hide Dimensions**, **Patterns**, **Walls** and
  **Layers** open their respective controls.
- **Rulers** sets drawing units, scale, divisions, zero-point locking and
  number display. **Patterns** defines the bit patterns the pen or fill
  uses. **Drawing** chooses a standard and the overall rules for dimension
  lettering, arrows, tolerances, extension lines and center marks. The
  supplied standards include ANSI, BS-308, DIN, ISO, JIS and US architectural
  conventions with different sheet sizes.
- **Preferences** includes General, Graphic Guide, Mouse, Object Data,
  geometric tool defaults and Translator options. General also controls
  opening Info on a double-click, tool locking and modifier key labels.
  Mouse controls selection sensitivity and angle constraints. Object Data
  chooses fields for tabular export. Translator settings depend on the
  installed filter.
- **Fit To Window** fits the drawing to its window. Set up a useful
  zoom and position, then choose **Set View** and give it a name to
  return to it later. Option-Shift-Z toggles between the last two zoom
  levels. The percentage and zoom tools can be used while drafting.

### Pen, Font, Size and Style

- **Pen** offers six pen sizes, Plain Line, Dashed Line, Autosize Line,
  Arrow At Start and Arrow At End. The default widths are 0.1, 0.35 and
  0.7 mm, and 0.016, 0.032 and 0.064 inches. **Pens**, **Dashes** and **Arrows**
  customize the definitions. **Show Line Style** opens a palette for a
  combination of pen size, pen pattern, dash and arrows. Set a style before
  drawing or apply it to a selection.
- **Pen > Hatch** creates a group of hatch lines inside a bounded area.
  **Hatches** lets you pick or define its pattern, angle, spacing, origin
  and appearance. Snap the ends of boundary segments together before
  hatching. The **Patterns** floater applies a bit pattern to the pen or
  the fill. Hatch lines work better on a pen plotter because plotting
  bit patterns requires plotting individual dots.
  [Claris on patterns and hatches](https://savagetaylor.com/til/TA41147.html)
- **Font** lists the installed and configured fonts. **Fonts** adds or
  removes menu entries, **Set Style** saves a text style, and **Delete
  Style** appears when there are saved styles. **GD&T** opens the symbol
  picker for geometric tolerance text or labels when the font is installed.
- **Size** includes preset point sizes and spacing, plus **Font Sizes**
  and **Line Spacing** to customize the lists. **Style** offers Plain
  Text, Bold, Italic, Underline, Outline, Shadow, Left, Right, Center,
  Justified, lowercase, UPPERCASE and Title. Choose the font/size/style
  before typing or apply it to selected text.

## Layers, libraries and templates

In the **Layers** floater, click **New** for a layer. It appears at the top.
Click its name and use **Rename** to give it a label, then click the
first column to make it active. The check mark and the title bar show
which layer receives the next object. **Top**, **Bottom** and dragging a
name change stacking. **Hide** and **Show** change visibility. The second
column locks a layer. **Multi-layer selection** allows selections to cross
layers and **Show layers above** controls which higher layers are visible.
Use the pointer's Option-click or Command-Shift-A to select across
layers when multi-layer selection is off. To identify the layer of an
existing object, check **Info**.

Use **Arrange > Library** to name reusable geometry. Library entries
refer to objects in the drawing. Protect library masters from accidental
deletion. With a destination drawing open, use **File > Open As Library**
to open the source library's floater. Double-click the part name to
paste it with its paste point over the drawing reference point.
The set on the tutorial disk includes **FLOORPLAN LIBRARY**.

Use **File > Save As > Stationery** to save defaults or a reusable drawing.
Opening stationery makes an untitled copy. To have the program use a
particular startup sheet, call the stationery **Claris CAD Options** and
put it beside the program or in the Claris folder. Native drawings and
stationery both carry a resource fork. Keep it when transferring between
machines using a Mac disk image, MacBinary or another fork-preserving
method.

## Opening, exchanging and printing files

| File or format | Opening and saving |
|---|---|
| Claris CAD 2.x | **File > Open** or double-click the drawing in Finder. **Save** and **Save As > Claris CAD** write editable drawings. Verified with this release's own drawings and 2.0 tutorial media. Classic Finder type is `CAD2`, creator `CCAD`. |
| Claris CAD 1.0 | Claris described forward conversion into 2.0. A problematic 1.0 document can throw an out-of-memory message during conversion. This session had no 1.0 drawing to verify. [Claris troubleshooting note](https://savagetaylor.com/til/TA41422.html) |
| Stationery | **Save As > Stationery** writes type `CST2` and the drawing opens as a fresh document. The Utilities disk also supplies templates under **Standard Formats**. |
| PICT | **Save As > PICT** writes a QuickDraw picture. Set a printer in **Chooser** and confirm **File > Page Setup** first. LaserWriter 300/LS with US Letter worked even without a connected device. CAD-specific information can be lost in PICT exchange. The program warns before output. |
| Object Data | Select an object, open **Info**, and enter a positive **Object ID**. Use **Save As > Object Data** and **Save All** to include every assigned ID. The result is tab-separated text with Mac carriage returns. It lists object ID, count and any additional columns selected in Preferences. Open it in a text editor or spreadsheet. |
| MacDraw II 1.1 | With that XTND filter installed, select it below the built-in formats in **Save As**. To read one, use **File > Open** with the translator enabled. |
| Other XTND filters | See the available formats in the Open/Place format pop-up. The Utilities disk includes GIF, MacPaint 2.0, PICT and TIFF filters in addition to MacDraw II 1.1. The supplied GIF, MacPaint and TIFF filters did not add Save As choices. Claris documents EPSF export with an additional EPSF filter. [Claris on PICT and EPSF](https://savagetaylor.com/til/TA41385.html) |
| DXF and IGES | Use the separate **Claris Graphics Translator** to convert to or from a native drawing. [Claris translation notes](https://savagetaylor.com/til/TA41316.html) |

For printing, choose the device in the Apple menu's **Chooser**, then use
**File > Page Setup** for paper, orientation and scaling. **File > Print**
uses that driver. To plot with the optional **MacPlot Driver**, install it in
Extensions, configure the model and communications in **MacPlot Configure**,
choose it and the matching port in Chooser, and reset Page Setup. With the
bundled driver the print dialog offered draft/final quality, paper feed and
speed limit for a 7440A ColorPro. If the
program reports no printing program when saving PICT, choose a normal
printer driver and set up the page, even for export to disk.

The tutorial disk has both partial and completed exercises. **Section 1**
and **Section 2** have Macintosh II and other Macintosh variants. **Section
3** includes camera, drill adapter, fan shroud and floor plan exercises.
Open an exercise and use Save As under a different name before practicing
on it.
