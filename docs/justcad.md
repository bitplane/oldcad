# Using JustCad 4.00 (Windows 95, 2001)

[![A winder for a mason's line](pictures/justcad.png)](https://youtu.be/ZuSAIxycKJk)

JustCad is Jon Hoke's 2D drafting program. It opens and saves native `.jcd`
drawings, exchanges ASCII Release 12 DXF files, and keeps reusable Associates,
hatch tiles and multiple-line tools in separate files. The command descriptions
below use the supplied `justcadhelp.txt`, available at **Help → Display Help**.
Worked examples and observations marked as tested come from running 4.00.

There's a [film of drawing a winder for a mason's line](https://youtu.be/ZuSAIxycKJk) in it.

## Installation and startup

On a 32-bit Windows system, unpack the installer, run `setup.exe`, and launch
JustCad from the installed folder. Keep `justcadhelp.txt` beside the executable
so **Display Help** can find it. The application uses the Visual Basic 6
runtime and Microsoft's Common Dialog control.

With a ReactOS LiveCD in QEMU, the installer reached its dialog but could not
write its installation log. The manual installation tested with a 512 MB
i386 guest used a writable FAT32 disk and the following steps.

1. Extract `JustCad 4.00.CAB`. Copy `JustCad 4.00.exe`, `justcadhelp.txt`,
   `MSVBVM60.DLL` and `COMDLG32.OCX` to a folder on the guest disk.
2. Open a command prompt in that folder and run `regsvr32 COMDLG32.OCX`.
   Repeat registration after each boot of a LiveCD session.
3. Run `"JustCad 4.00.exe"`. Keep drawings in a separate writable folder.

The supplied readme describes ten days of full functionality followed by a
free mode. **Help → Enter Authentication Code** is the program's registration
dialog for a code tied to the installed drive.

## The drawing window

The title bar tells you which command is running and which input it wants.
The black canvas is flanked by the tool buttons and the lower-right list. The
list changes with the command, for example from layers to pattern names.
A left click gives a free point. Select a snap and click near a reference for
an exact point. Many tools take a typed distance after their first point.
Move the pointer in the intended direction, type the distance, then press
Enter. The Entry Display at the upper left echoes the input.

**Ortho/On** confines pointer direction to the orthogonal axes at the angle in
the **Ortho** field. Click the field to change it, or enter `m` and pick two
points to match their direction. This angle also controls orthogonal
dimensions. **Text**, **Associate** and **Hatch** set the respective rotations.
The Text field also accepts the match-line shortcut. **Snap %** sets the
fraction used by SF. **% Used** reports drawing memory use.

The startup drawing is named `untitled.jcd`, with LI already active, Ortho on,
and working layer 1. Open or close drawings through **File**.

**Blank/Off** temporarily suspends the current tool so you can move from a
reference point without adding geometry. For example, start C2, turn on Blank,
snap to a line endpoint, move a typed distance, then turn off Blank and enter
the circle radius at the new position. **ZW** zooms to a window, **ZA** fits the
visible geometry, and **ZO** zooms out. Arrow keys pan. **Undo** and **Redo** are
on the menu bar.

## Drawing and selection buttons

| Button | Input |
|---|---|
| LI | Continuous straight lines. Pick a start and successive endpoints. To draw a box, pick three more corners and snap the last endpoint to the first. |
| C2, C3 | Circle by centre and radius, or by three points on the circumference. C3 takes clicks or snaps. |
| A2, A3 | Arc by centre, start radius point and end direction, or by three points on the arc. A3 takes clicks or snaps. |
| CV | Curve through picked points, made from tangent arcs. |
| EL | Ellipse from the two ends of its first axis and a point for its second axis. |
| PT, PO | Point or regular polygon. Enter a polygon side count up to 64, then a centre and a vertex. |
| ML | Draw from a multiple-line definition with the same point input as LI. |
| OD, RD, AD | Orthogonal, radial and counterclockwise angular dimension. Snap the measured points or locate them using Blank. For RD begin near a circle or arc. Pick or enter the offset when prompted. |
| LE | Leader. Enter the text, then pick the arrow point and the text location. |
| TP, TE | Place text, or click existing text or a dimension to edit it. |
| SP, SO, SM, SI | Snap to a point, an object, a midpoint or an intersection. Ctrl-click is a shortcut for SP, and Shift-click for SO. |
| ST, SN, SF | Snap tangent to an arc or circle, perpendicular to an object, or to a percentage along an object. Each snap is active for one click. |
| OS, WS, WF, SL | Toggle one object's selection, select everything in a window, select a filtered window, or select the last-created objects. |

Right-click the canvas in a selection mode to open **Edits**. **Cancel**
leaves the edit dialog. **SL** selects the most recently created geometry,
which is useful for exporting a new object from a larger drawing. **WS**
encloses geometry using two opposite corners. **WF** first applies the
criteria set on **Filter**. For example, open **Filter**, choose
**Color → 4: Red**, click **Accept**, then use **WF** around overlapping
red and aqua geometry. Only the red items were highlighted in the test.
Use **Reset** in the filter dialog to restore the default criteria.

- **Break** removes a span. On an arc or circle the removed span runs clockwise
  from the first break point to the second. **Trim** takes selected objects to
  a common boundary. On a curved boundary it chooses the intersection closest
  to the click. **Stretch** takes the selected objects and the points you pick
  for the stretch.
- **Copy**, **Concentric Copy**, **Radial Copy**, and **Mirror Copy** take the
  points or offsets prompted for. A positive concentric offset makes an outer
  copy. **Move**, **Rotate** and **Scale** act on the selection. Linear and radial
  dimension values survive Scale for use in enlarged details. The help suggests
  a small Stretch to recalculate them.
- What they ask for: **Move** and **Copy** a reference point and its new position,
  and Copy places another copy at each further left click. **Mirror Copy** the
  two ends of the mirror line. **Rotate** a centre and degrees, positive being
  counterclockwise. **Scale** a reference point, then separate X and Y factors.
  **Radial Copy** a centre, the total angle and the number of copies with the
  original included.
- **Fillet** rounds two lines or arcs. It takes a radius, or a click inside the corner. Select them away from the intersection
  and enter the radius. **Delete** removes the selection. **Change** edits its
  properties. **Deselect All** or choosing a drawing tool clears the selection.

## Menus

| Menu | Commands |
|---|---|
| File | **Open Drawing**, **Close**, **Save Drawing**, **Save Selected**, **Printer Setup**, **Print**, **Exit**. Save Selected writes the highlighted objects. Print centres and fits the selection by default. To specify a scale, enter the denominator, such as 48 for a quarter inch per foot. Modified drawings prompt for a save when closed. |
| Utilities | **Measure Distance**, **Measure Area**, **Numeric Display**, **Angular Display**, **Open DXF**, **Save DXF**. Snap measurement points for accuracy. Select objects before exporting DXF. |
| Multiple Lines | **Create** takes selected parallel lines drawn in the same direction, a name and a reference point. **Open** loads a JCM and replaces an in-memory definition with the same name. **Save** and **Remove** use the definition list. |
| Hatch | **Place** takes a definition and a clicked boundary that must snap shut at its first point. **Scale** sets the tile size. Very small scales can generate many entities and appear to hang. **Create** takes selected lines, circles or arcs, a name, and the upper-left and lower-right tile corners. **Open** loads a JCH and replaces a same-named definition. **Save** and **Remove** use the definition list. |
| Associates | **Create** takes selected objects, a name and a reference point. **Place** takes a list entry and a canvas point. **Reverse** mirrors horizontally. The help says mirroring is limited for text and dimensions. **Open** loads a JCA and starts placement. Remove a same-named definition before opening another. **Save** and **Remove** use the list. |
| Dimensions | **Open Arrow Style**, **Closed Arrow Style**, **Slash Style**, **Arrow Size**, **Move Dimension Text**, **Tolerance**. Arrow Size also sets text height in drawing units. Move Dimension Text is for linear dimensions. Tolerance sets fractional-inch rounding from 1/4 to 1/64 inch in feet-and-inches mode. |
| Text | **Size**, **Font**, left, centre or right justification, **Underlined**, and **Change Selected Font**. Size is in drawing units. The font dialog's own size and style controls have no effect according to the help. Use fonts available on other machines when sharing a drawing. |
| Layers | **Set Working Layer**, **Hide All Layers**, **Display All Layers**, **Hide/Display Layer**, **Name Layer**, **Un-name Layer**, **Add Layer**, **Load**, and **Save**. New objects go on the working layer. Hide All Layers keeps the working layer visible. Name and Add take a new name and Enter. Avoid the word “layer” in names as the help advises. Load imports a JCD into the chosen layer. Save writes that layer as a JCD. List prefixes **Yes/No** indicate whether the layer contains objects, and **On/Off/WK** report visibility or working status. |
| Filter | Sets the layers, object types, pen colours and line styles that WF can select. |
| Line Width | Sets pen 1 through 8, identified on screen by colour. Pen 1 prints thinnest. |
| Line Style | Solid, dash, dot, dash-dot or dash-dot-dot. Broken strokes can look separated at corners even when the underlying endpoints meet. |
| Help | **Display Help** opens the bundled text in the program. **Enter Authentication Code** and the purchase submenu relate to hard-drive registration. The distribution also includes the help as a plain text file. |

Numeric display supports feet and inches, decimal feet, decimal inches, and
metric with a decimal point or comma. In imperial modes `12'3.5` means 12 feet
and 3.5 inches. In metric modes the same syntax means 12 metres and 3.5
centimetres. Angular display supports decimal degrees and degrees, minutes and
seconds. A 120-inch horizontal line measured as 10.00 feet at Ortho 0°
and 9.74 feet at Ortho 13° in the same display mode. Set the Ortho angle
to match the axis you mean to measure.

## Working with files

Choose the drive and double-click the target directory in JustCad's own file
selector. Select the filename from the list when opening. When saving, type the
complete name including its extension. Press Enter while the caret is in the
name field, then press Enter again or click **Save**. In the tested build,
clicking **Save** directly after typing could drop the final character. This
can leave a valid file outside the file type filter. Use Windows Explorer to
restore the extension if needed.
Use consistent letter case. The help warns that a case-only change can bypass
the overwrite prompt on a case-insensitive file system.

The help specifies ASCII Release 12 DXF (`AC1009`). It expects a HEADER section
with `$ACADVER` immediately at the start. It describes single-layer output and
generic text, with dimensions exported as graphics. The line-and-box drawing
round-tripped through this exporter and importer. The trial established native
compatibility with files saved by 4.00 itself.

## Worked examples

### Lines, angles and dimensions

1. Press **LI**, then click the first point near the centre of the canvas.
   Leave **Ortho/On** on and move the pointer horizontally. Type `120` and
   press Enter in an imperial numeric mode. The segment measures ten feet.
   Pick **LI** again to start a separate line. For a rectangle, enter four
   successive segments and use **SP** on the original starting point to close
   the last side.
2. For an orthogonal dimension, choose **OD** and click **SP** before each
   endpoint click. When prompted for the offset, move the pointer vertically
   from the second point, type `30`, and press Enter. This produced a
   horizontal `10'-0"` dimension in the tested build. If a free click at
   this prompt produces no visible dimension, use the typed offset.
3. For a radial dimension, make a circle with **C2**. Pick the centre, point
   right and type the radius. Choose **RD**, click close to the perimeter,
   and click where the dimension leader should meet its text. A 40-inch
   circle produced `3'-4"` in feet-and-inches mode.
4. For **AD**, first snap to the vertex, then to points on each ray in
   counterclockwise order. Click the offset point in the intended sector.
   Using a centre, a point north of it and a point west of it produced
   `90.000°`.
5. For **LE**, type the label and press Enter. Snap to the arrow tip first
   and click the shoulder and text location second.
6. With **A2** at Ortho 0, pick a centre, point right and enter a radius. A
   third click directly below the centre takes the long way around, giving a
   270° counterclockwise arc. Use **A3** when the through-point determines the
   intended sweep. Check the result when going through the 0° axis.

### Text and properties

With **TP**, pick the insertion point first, then type the text and press
Enter. The prompt remains **Enter text** for additional lines. Choose another
tool after finishing the label. When using **TE**, click close to the text
to pick the label, then edit its contents in the entry field. Typing can
append to the old label even when the entry field appears empty. Use
**Text → Size** for the drawing height
and **Text → Font** for the default face. To change an existing label, select
it with **OS**, then choose **Text → Change Select Font** and click a face
in the list. This changed the selected label to Palatino Linotype in testing.
Fonts installed on the target machine affect the display.

**Line Width** lists 1 Blue, 2 Green, 3 Aqua, 4 Red, 5 Purple, 6 Brown,
7 Yellow, and 8 White. A fresh drawing uses Aqua. **Line Style** applies to
subsequent geometry. To change existing geometry, begin with **OS** or **WS**,
right-click, and choose **Change**. The property dialog has a layer list and
Object, Color, Style and Reset menus. Check the resulting layer after applying
the change. Accepting a style change from this dialog moved the selected line
onto layer 0 in the test. Setting **Line Style** before drawing gave a dashed
line on the working layer.

### Layers and reusable geometry

**Layers → Name** puts the chosen layer name in the entry field. Replace it,
press Enter, then use **Layers → Set Working** to see the refreshed list.
After opening a saved drawing, the list can show only layers that contain
objects or have stored names. In the tested file, the working layer and a
custom name survived saving, while a hidden layer became visible again.
**Hide All** keeps the working layer visible for isolated selection.

For a reusable Associate, select the source geometry, choose
**Associates → Create**, type a name and then snap to a meaningful insertion
point. Choose **Associates → Save**, then click the name in the list to write
the JCA. **Associates → Open** loads the file and attaches the symbol to
the pointer. Click to place it and return to a drawing tool when finished.
A test Associate preserved lines, a circle, an arc, an ellipse, a point
and two font faces. The source geometry becomes editable drawing objects
when placed.

For a hatch, draw a small representative tile. Select its geometry and choose
**Hatch → Create**. Enter the name, then pick the top-left and bottom-right
corners of the tile, allowing enough margin for the desired spacing. Save it
by clicking its name after **Hatch → Save**. In the destination drawing,
open that JCH, choose **Hatch → Place**, then click its name. Pick successive
vertices around the region and finish by snapping to the first vertex with
**SP**. Use **Hatch → Scale** and the **Hatch** angle field before placement.

For multiple lines, draw parallel lines in the same direction, select them,
then choose **Multiple Lines → Create**. Name the definition and pick the
point on the reference stroke. Choose **Multiple Lines → Save** and click
the definition name. In the destination drawing open the JCM, click **ML**,
select its name in the list, and pick or enter points as for **LI**. The
other strokes follow at the stored signed offsets. A checked definition kept
an aqua dashed stroke and a red dotted stroke after saving and reopening.
The line preview remains active while placing segments. Choose **LI** to
leave the tool, then use **ZA** if the display still shows the preview.

### DXF exchange

Open an original JCD to keep editable text, dimensions, circles and arcs.
When exchanging a DXF, encircle only the objects to hand over with **WS**
and use **Utilities → Save DXF**. All output entities are on `clay`.
The tested mixed file exported a native ellipse as short LINE segments, a
radial dimension as LINE and TEXT, and ordinary text with a generic
`ROMANC` style. Its isolated drawing point did not appear as a DXF POINT.

Reopen the export in the receiving program and compare it with the JCD.
JustCad reopened its simple five-line export correctly. In its own mixed
export, the CIRCLE and ARC coordinates and radii were correct in the DXF
text. Reimporting that file lost the original circle and arc and produced
one full circle with the arc's 42-inch radius at a different centre. A JCD
resave of the import confirmed the geometry change.

The supplied help specifies Release 12 and a leading HEADER. In tests,
the same five-line file still opened after a leading group-999 comment was
added, or after only its version tag was changed to `AC1015`. These files
still used the Release 12 entity structure. A version tag alone is no
reason to expect later DXF entities to work. In another test, five lines
on two named DXF layers all imported onto native layer 0. A CD-based
open stalled once, then the identical input opened from disk and from
CD in a later run.

## After the ten-day trial

On the same guest installation, relaunching JustCad after fourteen days
removed the **Multiple Lines**, **Hatch** and **Associates** menus.
**Utilities** then offered measurement and display settings. **Open DXF**,
**Save DXF**, and the **Layers → Load** and **Layers → Save** commands
were gone. The ordinary drawing tool buttons, **Dimensions**, **Text**,
the rest of **Layers**, and the **File** commands remained visible.
The ML button remained on the screen, with the definition-loading menu gone.

The free mode opened the mixed trial JCD with its round geometry, dimension,
text and layers, and **Save Drawing** wrote a byte-identical copy. It also
saved a new line with **Save Selected**. One first save from the startup
canvas produced an empty JCD despite a visible line. In a cleared drawing,
explicitly choosing **Layers → Set Working** and selecting the layer before
drawing allowed a new line to save and reopen. Use a separate copy for your
first save and reopen it to verify its contents.
