# Using UltraDesign 1.0 (Amiga, 1990)

[![A slide that meters seed](pictures/ultradesign.png)](https://youtu.be/OhGEZmkNFRg)

UltraDesign is a 2D drafting program by Scott Halbert of WURBsoft, published by Progressive Peripherals & Software. This guide covers the two-disk release with **UltraDesign V1.0(44)-F**, **CADVerter V1.0(44)** for conversion, and **Paste-Up V1.0(44)** for arranging drawings on sheets and plotting them. The author credit is also given in the [ARexx Application List](https://groups.google.com/g/comp.sys.amiga.applications/c/JRitAb0yBxw).

There's a [film of drawing a slide that meters seed](https://youtu.be/OhGEZmkNFRg) in it.

## Start the program

Boot the Workbench disk, **UD_Disk1**, and mount **UD_Disk2**. Double-click **UltraDesign** on the first disk and wait for the title drawing to finish. The second disk supplies the default drawing, stroke fonts, examples, conversion and plotting programs, and drivers. The first supplies the menu, Dialog scripts, templates, symbol libraries, and the standard hatch library.

With two virtual hard drives, mount copies of the disk contents as `UD_Disk1:` and `UD_Disk2:`. The shipped configuration uses those volume names. UltraDesign ran with an emulated A1200, Kickstart 3.1 and 8 MiB of fast RAM. From an Amiga shell on this setup, set `Stack 50000`, change directory to `UD_Disk1:`, and run `UltraDesign`. The **HDInstall** Workbench icon on disk 2 is the supplied hard-disk installer. Create the destination drawer first. The period review describes this installation method. [Amiga World, August 1990](https://electronicsandbooks.com/edt/manual/Magazine/A/Amiga%20World/Amiga_World_Vol_06_08_1990_Aug.pdf#page=14)

### Screens, menus and prompts

- Hold the right mouse button over the top strip. Move through the menu while holding it down, then release over the command. For an item marked with an ellipsis, move right into its submenu before releasing. The left mouse button operates the canvas and gadgets.
- Read the title strip after picking a command. It tells you whether the next click is a point, an object, a handle, a direction, or a render. Right-click in the drawing area to end a line chain or abort a pending point operation. Use the menu if a shortcut is intercepted by your emulator. In FS-UAE the host Alt combinations can take priority over Amiga Alt shortcuts.
- The left toolbar changes with the drawing mode. An object may appear as a green preview while you set its parameters. In Ellipse/Circles, Text, Dimensioning and Hatching/Filling, click the quill-and-ink **Render** gadget when the preview is ready. The red highlighting that follows can mark the current object. A blue or red palette entry can also be an actual object color.
- The black drawing area is bounded by the sheet margins. The bars along the bottom and right pan the view. The coordinate readout appears near the upper right while you are pointing. X increases rightward and Y upward. The readout follows the current units, origin and snap.
- **Left Amiga+M** cycles screens. The screen-depth gadget at the top right also changes which screen is in front. Workbench, the drawing, and the Dialog console can remain open together.

In the shortcut tables, **LAmiga** and **RAmiga** mean the left and right Amiga keys. Unmodified letters are drawing-screen shortcuts. The supplied menu binds **Ctrl+R** to three operations. Choose **Remove from Clip**, **Rotate** or **Restore** by menu to select one explicitly.

## Project and files

| Command | Keys | Use |
| --- | --- | --- |
| **Load** | LAmiga+L | Replace the current drawing with a native `.uvw`. |
| **Save As** | LAmiga+S | Write a named native drawing and make it the current file. |
| **Save** | LAmiga+R | Write to the current drawing name. Use Save As for revisions. |
| **Merge → At Root** | LAmiga+M in the supplied menu | Bring a second drawing into the root of the current one. Use the menu if the Amiga screen-cycling shortcut takes precedence. |
| **Merge → At Current** | | Merge into the current group. Set the group first in Setup. |
| **New** | LAmiga+N | Clear the drawing for a new project. Save before proceeding if asked about unsaved work. |
| **Quit** | Q | Return to Workbench or the launching shell. |

**Save As** opens a requester with a **Path** field and a separate **Entry** field. Choose a writable Amiga volume from **List Devices**. Open the destination drawer or type its path and press Return. Put a bare filename in **Entry**, press Return, then click **Save**. A device prefix typed in Entry can be treated as part of the name. The program appends `.uvw` when appropriate and can create a Workbench `.info` icon alongside it. Load by browsing to the same drawer, choosing the file and clicking **Load**. If you type the name for Load, include the extension. Check the title-strip result and the geometry. If the view seems blank, try **Display → Zoom → Full**, check the attribute display flags, then check the drawing limits.

The 1.0 native files are IFF drawings with form type `2DOF`. This release opens its own saved UVW drawings. The shipped files in this format are `Default.uvw`, `ModemCase.uvw`, `Nut-Bolt.uvw` and `Hatch_Lib_One.uvw`. Library mode uses `.ulb`, which shares the native container. Use CADVerter for interchange formats and keep the native file for editing. Compatibility with 1.1 drawing files is unverified.

## Display

| Command | Keys | Use |
| --- | --- | --- |
| **Repaint** | R | Regenerate the drawing after a display or visibility change. |
| **Zoom → In** | Z | Pick the upper-left corner of a box, then its size with a second point. |
| **Zoom → Full** | F | Return to the full drawing view governed by the margins. |
| **Zoom → Center** | C | Click the point to bring to the center of the view. |
| **Zoom → 50%, 100%, 200%** | 5, 1, 2 | Use the three percentage views. |
| **Palette** | | Edit the on-screen indexed colors. Multiple attributes can refer to one palette entry. |
| **Color By → Pen Color, Layer Color, Group Color** | | Choose which attribute supplies display color. For example, change to Layer Color to diagnose objects drawn on the wrong layer. |

**Setup → Options → Coord Disp** toggles the coordinate display, and **Draw Info** toggles drawing information. **Q Hatching** is useful when pattern redraws are slow. The drawing data stays available for a full patterned redraw.

## Draw with the mouse

### Seek To

Seek is a one-shot way to get a drafting point from existing geometry while placing a point. Start the drawing or editing operation, invoke Seek, and choose near the required object or endpoint. Use the title-strip prompt to tell when it returns you to the pending operation.

| **Draw → Seek To** | Keys | Pick |
| --- | --- | --- |
| **EndPoint** | Alt+F1 | Near the end of a line or arc you mean to use. |
| **MidPoint** | Alt+F2 | Near the object whose halfway point you want. |
| **Perpendicular** | Alt+F3 | A reference line for the foot of a perpendicular from the working point. |
| **Center** | Alt+F4 | Near the circular or elliptical outline whose center you want. |
| **Intersection** | Alt+F5 | The first line and then the intersecting line. If it finds neither a valid line nor an intersection, choose again or abort. |

### Lines (F1)

Click the start, then a sequence of endpoints. Right-click to finish the sequence before trying a different operation. To draw another independent chain, start at the new first point. For a closed contour, finish on the original start point, using EndPoint seek or matching exact coordinates if necessary.

The line toolbar has arrowhead controls for the start and end, a box mode for opposite corners, vertical and horizontal constraints, a plain diagonal/line control, and controls for constructing related lines. The line-construction tools include polygon, perpendicular, parallel and multiple equally spaced lines. Read the title strip when switching into a construction mode. For a draw-through construction, supply the point the next line must pass through after setting its reference. For Multiple Line mode, set **#Multi-Lines** and **Line Spacing** in **Setup → Margins** before drawing. Set **Arrow Angle** and **Arrow Length** there for line ends with arrowheads. Connected turns can mitre the neighbouring lines. The contemporary review describes these line tools and reports a crash when combining conflicting horizontal and vertical constraints. [Amiga World, August 1990](https://electronicsandbooks.com/edt/manual/Magazine/A/Amiga%20World/Amiga_World_Vol_06_08_1990_Aug.pdf#page=15)

### Ellipse/Circles (F2)

1. Click the center, then click again to set the X and Y radii. Equal radii give a circle. A full sweep is the starting case.
2. Use the first five toolbar gadgets to revisit the center, radii, arc start angle, arc end angle or ellipse rotation, in that order. For each angle, pick a direction from the center and read the angle at the top as you move. Each of these is a separate pending input. The arc angles mark which part of the ellipse to draw. Rotation turns the ellipse as a whole.
3. Use **Render** to commit. If the nib says that the center and radii are required, complete both picks first. **Setup → Options → Centers** displays the centers to help with subsequent construction.

### Text (F3)

Enter the lettering in the text requester, press Return and accept the string. Choose a handle point on the drawing. Set alignment and rotation while the preview is active, then render. Set glyph height, aspect, slant and the stroke font under **Setup → Attributes → Lettering Styles**. Rotation is a property of the placed text, while slant belongs to the lettering style. Use **Edit → Edit Text** to pick existing text and change the string. The on-disk object retains the string and a style reference.

### Dimensioning (F4)

Change the defaults first with **Setup → Dimensioning** if the result needs a particular pen, layer, label style or arrow size. In **Draw → Dimensioning**, supply the two witness points and place the dimension line/box away from the feature. The title strip can also request a witness-line position or box position, according to the toolbar mode. Use the toolbar to adjust points and components before rendering. A normal linear dimension refers to two points. For horizontal or vertical measurement on a slanted feature, choose a fixed direction in the dimension setup before picking. The setup has separate layer, group and pen settings for witness lines, dimension lines and the label box, plus a style for the label. Adjust witness pick and overshoot, dimension-line and box offsets, and the fixed or aligned label angle there. Set arrow length and angle in **Setup → Margins**. Rendered dimensions save as ordinary lines and text, so a later edit to a measured object leaves that label as drawn. For a new measurement, replace the dimension. The period review also describes this behaviour. [Amiga World, August 1990](https://electronicsandbooks.com/edt/manual/Magazine/A/Amiga%20World/Amiga_World_Vol_06_08_1990_Aug.pdf#page=15)

### Hatching/Filling (F5)

1. Start with a closed contour made of connected lines or an ellipse. Choose the mode and pick a boundary edge when prompted.
2. Use the second toolbar gadget to choose solid or patterned fill. For a pattern, open the setup requester, choose **Load Hatch File**, then **Select Pattern** and choose one of the names in the loaded library. Set the scale and rotation and accept **OK**.
3. Render with the nib. If the tool says no boundary or pattern is selected, supply that input before rendering. Keep the `.uhat` library in the configured hatch drawer when reopening the drawing. A UVW records the pattern and library names.

To make a hatch library, draw a four-sided tile in a child group. Put the four sides on a layer named `Boundary` and the line strokes inside it on `Hatch`. The child group name becomes the pattern name. Save the UVW and use CADVerter's **Save → UltraDesign Hatch File**. For multiple patterns, give each tile its own child group. Use a small repeat and test it on a simple region before attempting a large plot.

## Edit individual objects

Editing distinguishes the **current object** from the **clip buffer**. The current object can be identified by the red flash. When a different object is highlighted, explicitly select the one you intend to edit or delete. Turn off limiting options under Setup when an eligible object keeps being missed.

| **Edit** command | Keys | Procedure |
| --- | --- | --- |
| **Current Obj → Find Obj** | Alt+F | Click near the object. Zoom in if several objects compete for the same pick. |
| **Current Obj → Kill Obj** | Alt+K | Delete the current object. Find it first and verify the highlight. |
| **Current Obj → Add to Clip**, **Remove from Clip** | Ctrl+A, Ctrl+R | Change the current object's membership of the selected set. |
| **Line → Hook** | Alt+H | Pick the line, then place a new point on it to split it at a hook. |
| **Line → Unhook** | Alt+U | Pick the common endpoint of the two lines to remove the joint. |
| **Line → Move Vertex** | Alt+V | Pick the existing endpoint, then its new position. |
| **Line → Extend** | Alt+X | Choose the line to change and its intersection reference as prompted. Pick the end you want affected. |
| **Line → Filet** | Alt+C | Set **Filet Radius** in **Setup → Margins**, then pick the first and second lines of the corner. The program spells the command `Filet`. |
| **Razor** | Alt+R | Pick a start and finish for a crossing cut line. Save before cutting across a crowded area. The 1990 review reports that Razor could split lines while circle and ellipse cutting was unsupported in its version. [Amiga World, August 1990](https://electronicsandbooks.com/edt/manual/Magazine/A/Amiga%20World/Amiga_World_Vol_06_08_1990_Aug.pdf#page=15) |
| **Edit Text** | Alt+E | Pick a lettering object and enter its revised contents. |

## Work on a set with Clip Buffer

The clip buffer marks objects in the current drawing. It has separate actions for removing the marks and deleting the drawing objects. Save a revision before destructive operations, especially where the selected set may include hidden objects.

| **Clip Buffer** command | Keys | Use |
| --- | --- | --- |
| **Current Obj → Add, Remove** | Ctrl+A, Ctrl+R | Mark or unmark the current object. |
| **Clipping Box → Box In** | B | Pick the position and size of a box to mark objects inside. |
| **Clipping Box → Box All** | Alt+B | Use the inclusive box selection. |
| **Clipping Box → Box Out** | Ctrl+B | Select using the exterior of the box. |
| **Empty** | Ctrl+E | Clear the clip selection. |
| **Kill** | Ctrl+K | Delete the clipped objects. |
| **Save** | Ctrl+Z | Write the clipped subset to its own UVW file. This shortcut saves the clip. |
| **Drag** | Ctrl+D | Pick a source handle and a target handle to move the selected set. |
| **Clone** | Ctrl+C | Pick an original handle, then click one or more destination handles. Right-click to stop. |
| **Scale** | Ctrl+S | Specify a steady point, a distinct source point and a target point. The distance ratio controls the scale. |
| **Rotate** | Ctrl+R | Specify the steady point, then a starting direction and an ending direction. |
| **Flip → Horizontal, Vertical** | Ctrl+H, Ctrl+V | Reflect the selected objects with the chosen flip direction, using the picked point to set the axis. |
| **Set Attrib → Clip=Cur Pen, Clip=Cur Layer, Clip=Cur Group, Clip=Cur Style** | Ctrl+P, Ctrl+L, Ctrl+G, Ctrl+F | Set the destination attribute in Setup first, then apply it to the clipped objects. Style applies to lettering. |
| **String → Clip=Open String, Clip=Closed String** | RAmiga+O, RAmiga+C | Form the selected lines into an open or closed string. Use on connected linework and inspect endpoints before saving. |
| **Sort** | | Reorder the clipped objects. |
| **Paint Order → Beginning, End** | | Move the set earlier or later in paint order. Use this when fills obscure other objects, then repaint. |

A practical copy operation is **Empty → Box In → Clone**. Draw the selection box around the whole part, choose an easily identified corner as the handle, then click where that corner should appear in each copy. Right-click and save under a second filename. For just one object, use **Find Obj → Add to Clip** instead of the selection box.

## Setup

### Margins, options and units

**Margins (M)** groups the working settings for both axes. Change them before starting precision work.

| Fields | Use |
| --- | --- |
| **X/Y View Min, View Max** | Set the working bounds, then use Zoom Full to see the new view. A drawing may still contain geometry outside the margins. |
| **X/Y Snap, Offset** | Set the cursor lattice spacing and origin. For example, use 1 mm snap intervals to pick whole-millimeter positions. |
| **X/Y Grid Size, Grid Offs, Grid Div** | Set the displayed grid spacing, phase and subdivisions. **XY Snap** and **Grids** are independent switches. |
| **Paper Unit, View Unit** | Set the paper-to-drawing scale relationship. |
| **Arrow Angle, Arrow Length** | Set the size and spread of new arrowheads. |
| **Lin Toleranc, Linear Pts, Ang Toleranc, Angular Pt** | Give tolerances and point/precision settings for linear and angular work. |
| **Qtext Box** | Set the quick-text display limit. |
| **Ortho Angle** | Set the orthogonal reference angle used when **Ortho Swit** is active. |
| **#Multi-Lines, Line Spacing, Filet Radius** | Set values used by the multi-line and fillet tools. |

| **Setup → Options** | Keys | Effect |
| --- | --- | --- |
| **Centers** | Ctrl+F1 | Show construction centers. |
| **Auto Sel** | Ctrl+F2 | Control automatic current-object selection. |
| **Coord Disp** | Ctrl+F3 | Show or hide the coordinate readout. |
| **Draw Info** | Ctrl+F4 | Show or hide drawing information. |
| **XY Snap** | Ctrl+F5 | Constrain picks to the snap lattice. |
| **Grids** | Ctrl+F6 | Show the visual grid. |
| **Bound Lock** | Ctrl+F7 | Constrain the working cursor to the bounds. |
| **Ortho Swit** | Ctrl+F8 | Toggle orthogonal drafting constraint. |
| **Q Hatching** | Ctrl+F9 | Substitute a quick display for patterned hatching. |

**Linear** sets the coordinate and measurement representation. Choices are decimal feet and inches (**Eng X' X.X"**), feet with fractional inches (**Eng X' X-X/X"**), decimal feet, decimal inches, miles, millimeters, centimeters, meters and kilometers. **Angular** offers decimal degrees, degrees with decimal minutes, degrees/minutes/seconds, radians and gradians. Select the wanted format before typing numbers into command or setup fields. The file keeps millimeters whatever the setting; decimal feet are converted as US survey feet (304.8006 mm), inches as 25.4 mm.

**Origins → Set Temporary (Ctrl+T)** picks a local reference point. **Restore** removes that temporary reference. **Set Permanent (Ctrl+O)** picks the new drawing origin. Save a separate copy before a permanent change if other drawings use the old reference.

**Scan Limits** restricts object searches to **In Clip**, **Same Pen**, **Same Layer**, **Same Group** and **Same Style**. Turn on only the restrictions useful for the current operation. Turn them off again for a general find or seek.

**Reports** produces listings for **Menus**, **Margins**, **Pens**, **Layers**, **Groups** and **Styles**. The shipped `REPORT_DEV/PRT:` is a printer destination. Check the configuration if the output cannot be opened.

### Attributes

Each drawing object belongs to one layer and one group and references a pen. Lettering also references a lettering style. Choose the current attributes **before** drawing. A group is a branch of the drawing hierarchy, a layer is a cross-cutting category such as construction or annotations, and a pen describes how marks appear and plot.

| **Setup → Attributes** | Keys | Use |
| --- | --- | --- |
| **Pen Styles** | P | Choose or add pens. Edit display color, hardcopy color, plotting order, carousel and autopen settings, and a comment. The V1.0(44)-F requester has no line pattern or line width. |
| **Layers** | L | Choose or add a named category. Manage its display, lock, ghosting and plotting properties. |
| **Groups** | G | Choose a group in the drawing tree. Add a child relative to the current path. Manage group color, comment and the assembly setting when building a library. |
| **Lettering Styles** | S | Choose or add a style, load/select a stroke font, and set font height, sheet height, slant and aspect ratio. |

The requesters give the current item plus management operations for renaming, merging, killing and expunging. Merge reassigns contents into the target name. Kill can delete geometry using the attribute. Expunge removes unused entries. In the group tree, **Branch** moves a subtree and **Prune** can remove all objects and descendants under a group. Read the counts in the confirmation notice. Change the current record before trying to remove it. Required defaults and the dimension attributes can be protected from deletion.

To hide an attribute temporarily use its display setting. Ghosting gives a reference appearance, locking protects picks/edits, and the plotting switch controls inclusion on paper. Use **Dialog → Cmds → Pens On** or **Layers On** to restore all corresponding display flags when a drawing looks incomplete.

## Libraries and assemblies

Library **Maintenance** opens or writes a library as the working document. **Use Library** makes an external library available while the current drawing stays on screen. This is the path for adding a reusable symbol to a project.

| **Libraries** | Keys | Use |
| --- | --- | --- |
| **Use Library** | RAmiga+U | Choose a `.ulb` as the source. |
| **Insertion Setup** | RAmiga+S | Set **Rotation** and **Scale**. Use **X-Flip** or **Y-Flip** for a reflected part and **Clip** to select the inserted geometry for further operations. |
| **Select Assembly** | RAmiga+I | Browse the group tree in the chosen library. Clicking a name opens that branch, so to choose an item type its name in **Entry**, then click **Select**. |
| **Insert Assembly** | RAmiga+P | Follow the request for the insertion handle point on the destination drawing. |
| **Maintenance → Load, Save As, Save, New** | | Open, name, update or create a working library. Finish and save the current drawing before changing document mode. |

To build a library, create a separate group per reusable part and put its geometry under that group. Prepare a meaningful origin or insertion reference and check the group's assembly flag. Save with **Maintenance → Save As**. Test with a new drawing by loading that library with **Use Library**, selecting the assembly and placing it. The first disk also supplies electronic and architectural examples in **Libraries**. The `.ulb` load/save workflow was verified. The insertion steps follow the menu and program prompts.

## Dialog commands and ARexx

| **Dialog** command | Keys | Use |
| --- | --- | --- |
| **Open** | Alt+W | Open the console on the drawing screen. |
| **OpenWB** | W | Use the Workbench console. Cycle to Workbench if it opens behind the drawing. |
| **Close** | Ctrl+W | Close the console. |
| **Cmds → Pens On, Layers On** | | Run the supplied commands to set the display flags on all pens or layers. |
| **Cmds → Array** | | Launch `arraycopy.uurx` in ARexx. |
| **Cmds → Example** | | Read and execute the disk's `example.uucm`. Use a scratch drawing, since the script changes settings and adds geometry. |

Put each command on its own line and press Return. The following example creates a pen and adds a three-sided chain and label, in the drawing's current units (millimeters in a new drawing). Use it on a fresh drawing.

```text
$$linear_units=mm
create pen Detail/color=6
set current/pen Detail
line 35,28 105,28 105,65 35,65
text 40,75 "Plate"
```

The coordinate pair is `x,y` and quotation marks delimit a string with spaces. Use `!` for comment lines in a command file, and `take example.uucm` to execute a file from the configured Dialog drawer. `LOAD_DIALOG` in the configuration names the command file to run at launch.

### Commands that work

These were run in V1.0(44)-F. Qualifiers start with `/` and follow a word or value with no space.

| Command | What it does |
| --- | --- |
| `line x,y x,y ...` | A chain of lines. Add `/rel` to a point to give it relative to the one before: `line 20,30 100,0/rel 0,50/rel`. |
| `ellipse cx,cy,rx,ry` | Circle or ellipse. `/start=0/end=90` makes an arc (counterclockwise from start to end), `/rotate=30` turns it. |
| `text x,y "string"` | Lettering in the current style. `/rotate=45` turns it. |
| `hatch/fill x,y` | Solid fill of an outline. |
| `hatch/file=Hatch_Lib_One/pattern=Grid/scale=1/rotate=45 x,y` | Patterned fill. Keep another qualifier after the pattern name: a space straight after the name stops the pattern being found. |
| `create pen Name/color=6/hardcolor=0F0` | New pen. `/template=Default_Pen` copies one. |
| `create layer Name/nodisplay`, `/lock`, `/ghost`, `/noplot` | New layer with that setting. |
| `create group Name` | New group under the current group. |
| `create style Name/height=10/slant=20/aspect=2` | New lettering style. |
| `set current/pen Name`, `current/layer`, `current/group`, `current/style` | Choose what new objects use. |
| `set color 6 0C0` | Set a palette slot from three hexadecimal RGB digits. |
| `clip/drag/offset=80,20`, `clip/clone/from=x,y/to=x,y`, `clip/scale/steady=x,y/factor=1.5`, `clip/rotate/steady=x,y/angle=90`, `clip/flip/x=100`, `clip/flip/y=70` | Work on the clip buffer. Fill it on the drawing screen first, for example with **B** (Box In). Flipping mirrors lettering too. |
| `save name.uvw/view`, `load name.uvw/view`, `new/view` | Save, load, clear. `new/view` keeps the pens, layers, groups and styles; load an empty drawing to reset them. |
| `new/library`, `save name.ulb/library` | Start and save a symbol library. |

The console prints `parse error` after `save/view`, `load/view` and `new/view` although they have worked. A command file prints nothing.

### Traps

- **The two unit variables are swapped.** `$$linear_units=` sets the angle unit and `$$angular_units=` sets the length unit, by position in the other list. `$$angular_units=grad` gives millimeters, `=rad` inches, `=degms` decimal feet; `$$linear_units=edi` gives degrees, `=di` radians, `=mm` gradians. The disk's `example.uucm` says `$$linear_units=mm`, which leaves the lengths alone and switches angles to gradians. The **Setup → Linear** menu is the safe way.
- `/ghost` stays on: layers, pens and groups created later in the same session come out ghosted (dotted) until the program is restarted.
- `line` with `/toarrow` or `/fromarrow`, and `text` with `/handle=`, are accepted and have no effect. Use the toolbar arrow buttons.
- `create style .../font=triplex_times` reports `Could not find font`. Choose fonts in **Lettering Styles**.
- `set current/group` found only groups directly under the root.
- A command file with accented (Latin-1) characters in a string hung the console.
- `save name.uvw/view` to another volume reported success and left no file. Save to the current directory.

The supplied `arraycopy.uurx` requests the column and row counts and spacing, then a corner pick. Prepare a clip selection before running it. The script uses `RESULT @` for an interactive point and `CLIP/CLONE/FROM=` and `CLIP/CLONE/TO=` for the copies. ARexx needs a working ARexx host and `rexxsyslib.library`. The program's port names use `UltraDesign_P` followed by an instance number. Use the disk script as the syntax reference for this release. The interactive console and command files were tested. The ARexx array example was examined from disk.

### Configuration

Copy the text files before editing them. `ultradesign.config` uses one `SETTING/value` line per setting. The second disk has its own copy that CADVerter and PasteUp can read when started from that disk.

| Settings | Purpose |
| --- | --- |
| `DRAWING_DRAWER`, `LIBRARY_DRAWER`, `FONT_DRAWER`, `HATCH_DRAWER` | Starting drawers for the drawing, symbol library, stroke font and pattern requesters. |
| `TEMPLATE_DRAWER`, `LOAD_DRAWING`, `LOAD_DIALOG` | Icon templates, starting UVW and startup commands. Point a copied configuration to a writable drawing drawer. |
| `DIALOG_DRAWER`, `REXX_DRAWER`, `DIALOG_DEF`, `DIALOG_WB1/2`, `DIALOG_MN1/2` | Script drawers and console definitions. The shipped primary console strings use `CNC:` with ConMan. If you boot without ConMan, use the supplied `CON:` strings in the primary entries as well, or specify a standard console geometry there. |
| `DXF_DRAWER`, `DXY_DRAWER`, `HPGL_DRAWER`, `INTRO_DRAWER`, `AEGIS_DRAWER`, `PIX_DRAWER` | CADVerter input or output drawers. `AEGIS_FONT` and `AEGIS_ASPECT` affect Aegis lettering. |
| `DRIVER_DRAWER`, `DEFS_DRAWER`, `PASTEUP_DEF`, `PASTEUP_UNITS` | Driver and setup locations, initial printer definition and PasteUp unit convention. |
| `PAUSE_PAGE`, `PAUSE_PLOT`, `PLOT_DOT_SIZE`, `FILL_HATCH_FILE`, `FILL_HATCH_NAME`, `FILL_HATCH_SCALE` | Output pauses, dot size and default fill hatch. |

`UltraDesign.menus` defines the drawing menu and its keys. Its own header documents the fields and gives the level, menu text, binding and command order. For the binding prefix, `L` and `R` designate the two Amiga keys, `C` Control, and `A` Alt. A leading `$` in the last field makes the menu action a Dialog command, as in the Pens On example. Leave the executable's internal command codes intact when moving or rebinding a built-in item.

## CADVerter

Start **CADVerter** from disk 2 or from its installed drawer with the companion configuration available. The menus are **Load**, **Edit** and **Save**.

| Menu | Choices |
| --- | --- |
| **Load** | **UltraDesign File**, **DXF Interchange File**, **IntroCAD File**, **Aegis Draw File**, **HPGL File**, **Roland DXY File**, **Quit** |
| **Edit** | **Palette**, **Margins**, **Repaint**. Adjust the conversion view or its settings, then repaint to see the result. |
| **Save** | **UltraDesign File**, **DXF Interchange File**, **ILBM IFF Picture**, **UltraDesign Hatch File** |

To export a native drawing, select **Load → UltraDesign File**, confirm the loaded geometry, then choose the target entry under Save and name the output. To import, choose the source format under Load, then **Save → UltraDesign File** and reopen the UVW in UltraDesign. A picture is an ILBM raster of the drawing. A hatch file contains the tile patterns prepared as described above.

Tests of native-to-DXF conversion preserved basic lines and names and saved the tested unequal-radius ellipse as a scaled block. Filled and patterned regions were omitted, while text imported from DXF looked different from native lettering. Inspect both the converter view and the imported result when exchanging files. The tested DXF variants came from this converter. Its exact external DXF version range is unverified. CADVerter also displayed the test plot written by the HPGL driver. Its Roland DXY importer returned a blank view when given the corresponding plot from the supplied Roland driver.

## PasteUp and plot files

Start **PasteUp** from disk 2. Pasting opens UVW drawings as views to arrange for output. A magenta rectangle represents the sheet once a driver is active. Green outlines show the view limits. Use **Plot → Preview** to draw the contents. Each pasted view has its own X and Y origin, rotation and scale.

| Menu | Command | Use |
| --- | --- | --- |
| **Setup** | **Load Setup**, **Save Setup As** | Read or write a `.upd` device preset. |
| | **Change Setup** | Edit the plotting definition. The requester includes a driver preset, step and inch extents, and the number of automatic pens. Its Load/Don't Load and Save/Don't Save controls determine which parts of the definition are stored. A partial `.upd` can require a driver to be loaded first. |
| | **Load Driver** | Load a `.Pdr` plotting driver. |
| | **Quit** | Exit PasteUp. |
| **Pasteup** | **Load Pasteup**, **Save Pasteup** | Read or write a `.upu` composition. The file refers to the UVWs, so keep those drawings accessible when reopening it. For relative drawing names, launch PasteUp with the drawing directory as the current directory. |
| **Plot** | **Preview**, **Plot Out** | Check placement, then send the output to the configured file or device. |

1. Choose **Setup → Load Driver** if there is no active plotting bed or Plot File is disabled. Disk 2 supplies **Preferences**, **HPGL**, **Roland**, **DMPL**, **Encapsulated-PS** and **Print-PS** drivers. On a real printer, choose the driver and its preset for that device. With no physical printer, **Encapsulated-PS.Pdr** works for plotting to an EPS file.
2. Use **Load** below the preview and choose a UVW. Use **Load** again to add another drawing. The arrows beside the drawing name cycle through the pasted views. **Del** removes the current view from the composition. Change **X Org**, **Y Org**, **Scale** and **Rotation** for the current drawing and press Return after edits. The arrangement gadgets on the right also position it against the sheet.
3. Use **Poster X** and **Poster Y** for a job spread over several sheets. Preview before committing and check that the drawing geometry fits the sheet or intended poster grid. A view's bounds may be larger than its inked content.
4. For a file, replace the default device in **Plot File** with a complete writable Amiga file path, for example `Work:plate.eps`. Preview, then choose **Plot Out** and allow it to finish. Preview can create an empty output file. Check the file after Plot Out. If the setup pauses for forms or pen changes, respond to the prompt.
5. Save the arrangement with **Pasteup → Save Pasteup** to reuse it. Reopen it through **Load Pasteup** and verify the drawing and plot driver paths. Save the device setup separately if you want to use it with other compositions.

File output was checked with **Encapsulated-PS**, **Print-PS**, **HPGL**, **DMPL** and **Roland**. The pen plotter drivers can ask you to mount pens even when writing to a file. Click **Proceed** for each pen prompt when capturing a file. Physical devices and printer Preferences output were outside these checks. [Amazing Computing, October 1990](https://amigaland.com/dataz/press_magazine/Amazing_Computing/PDF_Resized_A4/Amazing_Computing_Vol_05_10_1990_Oct.pdf#page=53)

## Sources and version limits

Menu names and shortcuts come from the original `UltraDesign.menus` and the menus in V1.0(44). The Draw keys are F1 through F5 on the supplied disks. A customised menu can move any of those bindings. Requester labels, prompts, disk configuration, the example script and the programs' native saves supplement the hands-on procedures. A scan of the printed manual was unavailable. The contemporary [Amiga World review](https://electronicsandbooks.com/edt/manual/Magazine/A/Amiga%20World/Amiga_World_Vol_06_08_1990_Aug.pdf#page=14) and [Amazing Computing review](https://amigaland.com/dataz/press_magazine/Amazing_Computing/PDF_Resized_A4/Amazing_Computing_Vol_05_10_1990_Oct.pdf#page=52) provide context where hardware or a specialised mode was beyond the checks.
