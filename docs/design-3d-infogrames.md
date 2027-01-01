# Using Design 3D 1.0 (Amiga, 1988)

[![Two ramps for a loading bay](pictures/design-3d-infogrames.png)](https://youtu.be/slq240-ggqA)

Design 3D is Arnaud Ribadeau Dumas’s polygon modeller for the Amiga, published by Infogrames and distributed in North America by Gold Disk. It works with points, connections, facets and objects. Model in three orthographic views, then turn or shade the same geometry in the perspective view. The native files are usually extensionless. There are also VideoScape objects, flat vector drawings, IFF pictures and IFF animations. [Centre for Computing History collection record](https://www.computinghistory.org.uk/det/20331/Design-3D/)

This is the English 1.0 editor. The tools disk contains a ReadMe and an automated tutorial. Labels may differ in other editions.

There's a [film of drawing two ramps for a loading bay](https://youtu.be/slq240-ggqA) in it.

## Start the program

Use a mouse and at least 1 MB of emulated Amiga memory. Leave more free memory for filled high-resolution images and animation. A1200 emulation with Kickstart 3.1, 2 MB chip RAM and 8 MB fast RAM ran the editor. Choose 2, 4, 8 or 16 colors on the title screen. Sixteen gives the palette shown here. Follow the prompt for your edition.

1. Put the program disk, labeled **3D**, in the first drive and the **TOOLS** disk in the second. Boot to Workbench and double-click **DESIGN 3D**. The two disks also contain **ANIMATION 3D**, an animation player, and **TUTORIALS**, which plays recorded mouse actions. If the two disk icons coincide, allow Workbench to finish placing them.
2. Give your own files a writable destination. In an emulator a host directory mounted as **Work:** makes a convenient Amiga volume. **RAM:** is temporary and disappears on a reboot. Stay clear of the small amount of free space on the program floppy.
3. An archival copy can reach the title screen while failing to start the editor. A working pair is the **Design 3d v1.0.adf** and **Design 3d v1.0 d2.adf** pair listed in Bamiga Sector One archive part 18, CRC-32 **839981bd** and **f019f284**. With that pair the CLI executable is `design`, lower case here as it appears on disk. Open it from Workbench or use the CLI procedure below. [Belgian Amiga Club archive index](https://www.amigaclub.be/projects/bs1)

### Hard-disk or directory installation

The supplied ReadMe recommends at least 2 MB of free disk space and copying both disks with `COPY … ALL`. This makes both the program resources and the samples available. A single drawer works by assigning both volume names to it. For a real Amiga with one floppy drive, swap disks between the two copies.

```text
MAKEDIR HD1:D3D
COPY DF0: HD1:D3D ALL
; Insert the TOOLS disk, then copy it into the same drawer.
COPY DF0: HD1:D3D ALL
ASSIGN 3D: HD1:D3D
ASSIGN TOOLS: HD1:D3D
CD 3D:
RUN "Design 3D"
```

Restore the assignments after each boot or add them to your Startup-Sequence. Use `RUN design` if that is the executable name on your disk. You can also mount the two extracted disks as separate volumes named **3D** and **TOOLS** and run from **3D:**. Keep the `c` drawer, `3D_fonts`, `SCRIPTS`, `design0`, `design1`, `PLOTTER` and the supporting drawers in position. File names containing spaces need quotes in the CLI.

## The screen and mouse

| Where | What it shows or does |
|---|---|
| Upper left | Front view, X horizontal and Z vertical. |
| Upper right | Side view, Y and Z. |
| Lower left | Top view, X and Y. |
| Lower right | Perspective view, initially aligned with the front. Turn it to see depth. |
| Small square in a pane’s lower-left corner | Enlarge that pane. Use it again to restore the four views. **Options > Full screen** controls whether the enlarged pane uses the entire editor screen. |
| Top title bar | Hold the right mouse button over the bar, slide to a menu and its item, and release to select. Traverse a submenu sideways first, then move down inside it. |
| Left strip | New-object and picking aids, grid, clearing and redraw, Undo, line patterns and color swatches. |
| Right strip | Creation, point/facet/object editing, rotation, solid preview and other display tools. The active tool lights up orange. |
| Bottom strip | Current X, Y and Z, arrow controls for shifting the working view, and the zoom control. |

Moving the pointer in an orthographic pane changes the two coordinates shown by that plane. The third coordinate is supplied from an orthographic view that shows it. Watch the orange projected guides when a tool asks for another point. The dotted **Grid** gadget in the left strip shows and snaps to the steps set in Parameters. The **Cross** option changes the picking aid. The bottom arrows let you shift the center along the displayed coordinate axes. The period French review describes enabling this with the small **C** gadget. [Jacques Harbonn, *Tilt* 65, April 1989, pp. 82–83](https://amigaland.com/dataz/press_magazine/tilt/PDF_TXT/TILT_Numero_065_avril_1989.pdf#page=80)

**DRS** redraws all views and restores the wire display after a solid preview. It is also a way back to a responsive menu bar after a display export. **CLR** clears geometry, so save first. **CLS** clears the display. **UNDO** is the visible reversal command. Save intermediate objects during edits with several steps.

## Create geometry

The program represents an edge through connections between points. A facet is an ordered loop of points. An object is an editable collection whose frame and dimensions can be inspected separately. Connected wire edges can exist without any facets. The solid renderer needs facets to fill. For simple drafting use the three orthographic panes and leave the fourth pane available to check the result.

### A flat profile and a part with depth

1. Enable the grid and choose a bright color. Select **Rectangle**, the outlined box at the top of the right strip in the high-resolution editor.
2. In the top pane mark a corner and the opposite corner. If the preview still follows the pointer, confirm the opposite corner before leaving that pane. Use the guides in the front and side panes to set the remaining position. A click in the front pane selects the profile’s elevation.
3. Look for a rectangle in the top view and edge-on lines in the other orthographic views. A rubber-band rectangle by itself can still be a construction preview. Move away and check the other panes before saving.
4. *From the Tilt tutorial.* Make a second matching profile at another elevation. Link the two using the connection tool and confirm each picked profile. Turn the perspective view to check the new sides. If you need a separately reusable component, save it as a **Part**.

The on-disk tutorial also demonstrates an alternate roof construction for the printed manual’s third exercise. Run **TUTORIALS** from **TOOLS:**. The playback program announces Ctrl+C to cancel. Its recorded clicks are tied to the expected screen layout, so treat them as a demonstration on a compatible setup.

### Text with depth

1. Pick the **A** tool. Enter a short string in **ENTER YOUR TEXT** and choose **CONFIRM**.
2. Size the text in the front pane with a bounding rectangle. Left-drag from one corner to the opposite corner, then confirm that corner. You can also double-click there.
3. Click in the top pane to give the remaining position. Check the front for the letter outlines and the top or side for their thickness. The library glyphs become editable geometry, one object per letter. A one-letter **L** made this way saved as a mesh and reopened.
4. Use **Preferences > Font Editor** to work on the 3D glyphs themselves. The bundled font is `3D:3D_fonts/initial.f`.

### Other tools at the right

The strip wraps differently between resolutions. The 1989 Amazing Computing review identifies these tools by function. Rectangle, Text, Rotate and Solid Model were exercised directly. Treat the remaining gestures as starting points where they depend on the currently selected tool or plane. [Shamms Mortier, *Amazing Computing*, September 1989, pp. 39–40](https://amigaland.com/dataz/press_magazine/Amazing_Computing/PDF_TXT/Amazing_Computing_Vol_04_09_1989_Sep.pdf#page=41)

| Tool | Use |
|---|---|
| Rectangle, Ellipse, Polygon, Arc | Trace the profile in an orthographic view and finish its placement in the second view. Ellipse and arc results use points, so increase **Points / Circle** when you need a smoother outline. |
| Clone | Make a second copy of a profile or geometry for placement. |
| Text | Generate geometry from the 3D font and set its extent in the drawing panes. |
| Connect | Relate existing points or profiles. The period table tutorial uses it to join two parallel profiles into one thickness. |
| Spin | Revolve a cross-section around an axis. Draw one side of a simple profile, then select it and set the axis or starting placement. **Sectors / Spin** controls the number of angular divisions. A saucer or vase is a suitable first exercise. |
| Point Select | Work with a vertex. The point inspector shows the coordinates, links, color and line pattern. |
| Polygon/Facet Select | Work with a face. The face inspector shows its points, color, pattern, joining, dimensions and position. |
| Object Select | The overlapping box-and-arrow icon opens **Turn**, **Move**, **Copy**, **Delete** and **Info** across the title strip. Click one, then pick the object by an edge in an orthographic pane. **Info** worked on the outline of the saved letter and opened its numeric fields. |
| Rotate | Pick the curved arrow and click in the perspective pane away from its center. The direction and amount depend on the click’s position relative to the pane center. Use repeated small turns for orientation. |
| Solid Model | The box icon below Rotate runs hidden-surface rendering of the perspective pane. It leaves the orthographic editing views as wires. |
| Fill | Apply a surface fill to a picked area or facet. Check the result in a solid preview. |
| Curve-shaped tool at the bottom | A drawing tool shown with a curved sketch icon. |

The program has separate point, facet and object editing screens. The object inspector replaces the perspective pane with object number, point and facet totals, X/Y/Z position and X/Y/Z dimensions. The position is the low corner of the object's frame. Use the numeric fields for precise changes and click **OK** to close the pane. For a table built in pieces, move one leg into place in both front and top, then copy it around the other corners. Verify both coordinates and the perspective after each copy. [Tilt’s construction and placement walkthrough](https://amigaland.com/dataz/press_magazine/tilt/PDF_TXT/TILT_Numero_065_avril_1989.pdf#page=81)

## Project menu and file requester

| Item | Result |
|---|---|
| New | Erase the current drawing after confirmation (**ERASE EVERYTHING ?**). The palette of the last file loaded stays. |
| Save as > Object | Native editable drawing. Saves the model and 16-entry palette. |
| Save as > Part | Native reusable geometry. Uses the same basic layout as Object, with differences in object ranges. |
| Save as > VSO | VideoScape-compatible **3DG1** text. The requester may ask for a disk in **DF0:** first: choose **Cancel**, and if **Can't find directory !** follows, choose **OK** and press Return in the **Drawer** field. Faces are polygon records with zero-based indices. One saved wedge emitted two opposite-winding copies of each face. |
| Save as > Screen | IFF **ILBM** picture of the current display. Without interlace it is 640 × 256 with 4 bitplanes. |
| Save as > Wire drawing | Flat **32086** text vector projections. It contains the orthographic views and the perspective as outlines. |
| Save as > Solid drawing | Flat **32086** text vector output from the solid projection. Fills and outlines are separate paths. |
| Load > Object | Read a native design into the current scene. If geometry is present, the loaded object can be added to it. Starts in `TOOLS:OBJECTS` until you change the destination. |
| Load > Part | Load reusable native geometry. Starts in `TOOLS:PARTS`. |
| Load > VSO | Import a VideoScape **3DG1** text object. Some copies initially ask for `DF0:`. If the drive is empty, dismiss the Amiga disk prompt and enter the correct drawer. |
| Print | Send the current rendering to the Amiga printer system. Set the printer type in Amiga Preferences. |
| Plot | Device output. The bundled `PLOTTER` file contains paper dimensions and offsets, and the application has HP-GL output for `SER:`. |
| Quit | Confirm and return to Workbench or the launching CLI. |
| About | See version and credit. |

In a file requester, **Drawer** is the Amiga volume and optional path, and **File** is the basename. Pick a displayed file to fill in its name, or type both fields. Holding the left mouse button inside a field while typing works reliably. Click near the end of an existing value before backspacing. Choose **CONFIRM** to read or write. The **DF0:**, **DF1:** and **RAM:** buttons change the drawer. If it keeps asking for an empty floppy, dismiss the system requester first and change the drawer after it returns.

For an isolated open, save your current work and choose **Project > New** first. **Load > Object** adds the object to what is already there, which is also a way to assemble several objects. Native files usually have no suffix. Use the corresponding **Load** item regardless of filename. An accompanying `.info` is a Workbench icon. In the editor use the main file. The **TOOLS** examples are from the same generation and include objects such as **House**, **Room** and **Tea Pot** and a **rocket** part. The stock `showilbm` and an ILBM-aware reader can show pictures. Read flat vector exports in a compatible drawing program or a 32086 reader. Keep the native object for further 3D editing.

### Text conversion from the Amiga CLI

The official 1989 disk utilities provide a second route into and out of the native binary. Change to the destination drawer first so you control the file that is created. The text dump starts with object, polygon and point totals, followed by object ranges and frames, ordered face lists, point coordinates and connections, and the RGB palette. Inspect a small native file with `DESIGN_ASC` before preparing your own text for `ASC_DESIGN`.

```text
3D:c/DESIGN_ASC Work:Wedge Work:Wedge-geometry.txt
3D:c/ASC_DESIGN Work:Wedge-geometry.txt Work:Wedge-copy
```

The text’s **Number of objects** is a zero-based final object number. It is 0 when there is one object. Point and facet references are one-based. The ASCII utility writes the source name in its first line. Use a generic Amiga drawer and basename if the text will be shared. The converter and the application both read and write the same fundamental geometry.

## Preferences

| Item | Controls |
|---|---|
| High resolution | Switch the editing screen between the available modes. The menu item switches between **High resolution** and **Low resolution**. There are 2, 4, 8 or 16 palette entries depending on the startup choice. |
| Palette | Edit the red, green and blue channels, with four bits per channel on the Amiga. **Gradation** makes a ramp. The native object holds 16 entries. |
| Parameters | **System** selects mm, cm, m, km, inch or feet. **Scale** controls the working or import ratio. The disk ReadMe suggests 0.5 to halve an import and 2 to double it. Set X, Y and Z grid increments separately. The observed defaults are 5.0 per axis, 24 points per circle and 16 sectors per spin. X/Y/Z Rotation fields are alongside the grid settings. Select one of four lights and enter its X/Y/Z values. Confirm to return to the model. |
| Font Editor | Pick a character from the grid of keys at the right. Its outline and vertices appear at the left. **Draw** and **Move** switch editing modes. **CLR** clears the selected work, and **DRS** redraws. **Grid X**, **Y** and **Depth** appear below the outline. The bundled A displayed 8, 4 and 20 in those fields. Use **Load**, **Save** and **Exit** on the lower right. Start from `initial.f` and choose a different output name for an edited set. |
| Printing | Sets the output proportions. Observed format labels include 1:4, 1:2, 1:1, 3:2, 2:1 and Auto. The period review describes this as the printer and plot scale control. |
| Rotations | Select the rotation plane. The on-disk program lists X/Y, X/Z and Y/Z choices. |

## Options

| Item | Shortcut | Effect |
|---|---|---|
| Axis | Right Amiga+A | Toggle coordinate-axis indicators. |
| Cross | Right Amiga+C | Toggle the reticle. |
| Dimensions | Right Amiga+D | Toggle dimension display. Inspect a point, face or object for its numeric details. |
| Full screen | Right Amiga+P | Allow an enlarged pane to fill the working display. Use its little square to enlarge or restore it. |
| Section | Right Amiga+T | Section display in the solid model. The period review describes it as a way to inspect a cut of the model. |
| Copy 3D | | Copy the perspective to an orthographic view, as described in the period review. |

## Solid Model

**Start** renders the perspective once. **Automatic** requests recalculation as the view changes. Use **Fast** or **Normal** for hidden-surface elimination. Fast is intended for simpler previews. Try Normal for overlapping faces. A period review reports that Escape interrupts rendering. A large model, a greater color depth or a high-resolution screen may leave insufficient free chip memory.

- **Wireframe > Solid** and **Highlight** choose whether the preview draws the wire edges plainly or highlighted.
- **Polygons > Wire** retains facet boundaries in the selected preview mode.
- **Color** fills with the model’s colors. Some facets are stored as not to be filled (state 2 or 3 in the file) and stay as outlines.
- **Solid 1** shades using palette shades. **Solid 2** uses dot-pattern shading. Set the four lamps in **Parameters**. The shading modes are described in the period review. [Solid-model menu and rendering discussion](https://amigaland.com/dataz/press_magazine/Amazing_Computing/PDF_TXT/Amazing_Computing_Vol_04_09_1989_Sep.pdf#page=42)

## Animations

Open an object first. **Animations > Load** opens a text script. Example scripts on the program disk are `rot`, `simple`, `tumble` and `zoom`. The first text line gives a frame count, and each subsequent line is six integers. The first three are turns about the axes. The remaining three drive the changes of view or position. To make a small script, change one column at a time. Choose **Real Time** and **Wire** as separate options in the Animations menu for a preview. The editor’s **Solid** display option recalculates surfaces for every frame.

Choose **Recorded** with a script already loaded. **SAVE ANIMATION** asks for a destination and writes IFF ANIM via the companion `c/anim`. Let the writer finish. A recording can end up with only its first picture. Save a native object and its script as well when you are recording. **ANIMATION 3D** on the program disk opens **LOAD AN ANIMATION**, which defaults to `TOOLS:ANIM`, and calls the supplied `animplay` companion. The tools disk’s **DEMO** is a playable example. Use a larger perspective pane for a recording intended to show just that view.
