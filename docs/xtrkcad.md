# Using XTrkCad 1.1.2 (Windows 3.1, 1997)

[![Model railway track beside a creamery](pictures/xtrkcad.png)](https://youtu.be/H-GPo90IFI8)

XTrkCad is Dave Bullis's model railroad planner from Sillub Technology. It saves track plans as `.xtc` and selected track or scenery as `.xti`. This guide covers the 1997 Windows 3.1 release. Draw the room, benchwork and track in model-sized dimensions, join track into routes, and print the plan or make a parts list. The screen can show a single centreline or both rails. A line drawn across a track is scenery. A properly joined track has a connection at its end that the program can follow and edit.

There's a [film of drawing railway track beside a creamery](https://youtu.be/H-GPo90IFI8) in it.

## Getting it running

The Windows 3.1 release is on PC Media CD27 under `SHARE/UWIN/XTRKCAD`. The original README gives the Windows installation procedure. Unpack the distribution into a temporary directory, run `SETUP.EXE` from Program Manager's **File > Run**, choose the install directory, then run the XTrkCad icon. This installer gave a file-size error when tested. An already installed XTRK directory, with its Help, parameter files, demos and examples, ran in a fresh Wine 11 prefix with Win16 support. A Windows 3.1 guest is the documented installation route. Close or move the small Map window if it covers the startup About box. Dismiss About, then resize the main window using its frame if necessary. In the 1280 × 900 Wine desktop used for testing, a window around 1100 × 775 fit comfortably. Maximizing could push part of the window off screen. [Cover disc listing](https://discmaster.textfiles.com/browse/21733)

The unregistered editor saves layouts. Its editable room limit is 96 × 48 inches. The bundled Help's **Registering** topic also lists a 50-track-segment limit, restricted printing at 1:1 and commands available only at Level 1. On the unregistered editor, **Circle** track, **Parallel**, **TableEdge** and **Edit > Tunnel** can be disabled. **Draw > Circle** is available for drawing scenery. See [Registration](#registration) for the original full version and its successors.

## First layout

1. Choose **File > New**. Open **Options > Setup** and choose the room width, depth and scale. For this example, use 96 × 48 in and N. Clear or replace the two titles before printing. The dimensions are those of the model room. N scale is 1:160, independent of how far in or out you zoom.
2. Choose **Tools > Straight**. On the canvas, drag right from a point several inches up and to the right of the origin. Release to lay the first track. For a second track try a vertical straight farther right, leaving room for a wide curve between them.
3. For a simple connection, open **Options > Easements** and choose **None**. Choose **Tools > Join**. Click the first straight just inside the end to connect. Press on the second straight near the end to connect and drag along its body until a suitable curve appears. Release. With **Normal** instead of **None**, a sufficiently wide join can add transitions at both ends.
4. Choose **Tools > Describe** and click the new curve. Read its radius, length and centre in the status line. Zoom in to check the turnout or end marks around a junction. Coincident ends can be unconnected, so check that the Join succeeded.
5. Use **File > Save As** to write a `.xtc` layout. For example, create `C:\work` and save to `C:\work\FIRST.XTC`. Open that file again to check it. **Ctrl+A** opens Save As in this version. **Ctrl+Shift+A** selects all.

## Screen and mouse

- The main canvas has its origin at the lower-left room corner. X increases right and Y increases up. The bottom and left rulers and the live X/Y boxes locate the cursor. The status bar also gives the view scale, track count, command prompts, results and errors. Routine results appear in the status line and errors can beep. A notice opens its own small dialog.
- A view of 8:1 reduces the model by a factor of eight. Zoom In reduces that ratio and reveals more detail. The two-rail threshold is configurable. The Help describes a dashed centreline at 1:1. Use **View > Redraw** or Ctrl+L if the old display leaves marks behind.
- The Map shows the whole layout. Its highlighted region is the canvas viewport. Move it by left-dragging on the Map. Right-drag a region to set view origin and zoom. A larger room may be mostly off the canvas at the current zoom. Use the Map or Zoom Out before deciding an opened drawing is empty. **Window** brings the Main or Map window forward, including reopening the Map in the tested setup.
- The left button picks or drags geometry. The right button has a command-specific use. For placement palettes it commonly rotates around the first point of the drag. A short click and a drag may do different things even if the pointer ends up in almost the same place. The status prompt, **Drag Distance** and **Drag Timeout** help diagnose that.
- **Enter** behaves like **OK** in a command dialog. **Escape** cancels the current gesture or command and can clear the selection. The usual resting tool is Describe. Change it to Select in **Options > Preferences**. **Options > Sticky** keeps chosen tools active after use. With a sticky tool, reselect it or use Escape if its current prompt describes a second stage from a prior operation.
- In the Win16 file dialogs, you can type an absolute DOS path into the file-name field. Tab out of number or text fields before clicking the drawing area if the previous value appears to be in use. With the old edit controls, Home then Shift+End selects an existing line for replacement.

## Menu reference

| Menu | Commands and where to find the procedure |
| --- | --- |
| **File** | New, Open, Save, Save As and Exit under [Layouts and selections](#layouts-and-selections). Parameter Files under [Libraries](#libraries). Print, Print Setup and Print to Bitmap under [Printing and parts](#printing-and-parts), along with Parts List. Notes under [Scenery, text and notes](#scenery-text-and-notes). Register under [Registration](#registration). |
| **Edit** | Undo, Redo, Cut, Copy, Paste, Delete, Select All, Select Current Layer and Move To Current Layer under [Selection and layers](#selection-and-layers). Tunnel under [Editing track](#editing-track). Import and Export under [Layouts and selections](#layouts-and-selections). Turnout Designer and Structure Designer under [Designing parts](#designing-parts). |
| **View** | Redraw, Zoom In, Zoom Out and Tool Bar. The toolbar magnifiers are shortcuts. The zoom-factor control offers ratios directly. Tool Bar enables groups of buttons, including the layer buttons. Switching off every group hides the toolbar. |
| **Tools** | Describe, Select, Straight, Curve, Circle, Turnout, Turntable, Parallel, Modify, Join, SplitTrack, Text, Draw, TableEdge, Note, Structure and Ruler. See the drawing and editing chapters below. |
| **Options** | Setup, Easements, Fonts, Grid, Sticky, Preferences and Colors. See [Options](#options). |
| **Macro** | Record and Play Back. See [Help, demos and macros](#help-demos-and-macros). |
| **Window** | Main, XTrkCad Map. Selecting a window in this menu is useful when it is behind a dialog. |
| **Help** | Contents, Search for Help on, How to Use Help, Demos and About. About identifies the running version. |

Use the key equivalents printed in your menus. Confirmed ones include Ctrl+O for Open, Ctrl+G for Straight, Ctrl+Shift+C for Curve, Ctrl+T for Turnout, Ctrl+J for Join, Ctrl+Shift+S for SplitTrack, Ctrl+Shift+D for Draw, Ctrl+Shift+X for Text, Ctrl+Shift+U for Structure, Ctrl+Alt+I for Import and Ctrl+Alt+X for Export. The tested menu displayed a shared shortcut for Note and Turntable. Use their menu entries or the separate toolbar buttons.

## Track, points and structures

| Tool | Procedure |
| --- | --- |
| **Describe** | Click a track or object and read the status bar. On a note marker it opens the note. Use this to inspect before making a change. |
| **Straight** | Drag between endpoints. Enable snapping on each required grid axis to control both endpoints. |
| **Curve** | Drag from the first endpoint in the direction the track should leave it. Release, press again near the desired second endpoint and drag to set it. Release to commit. A second point on the tangent can produce a straight. For the ordinary Draw arc use the same two gestures. |
| **Circle** | In Level 1, enter a track radius in the status bar and drag the centre into place. A new circle has a full 360° sweep and no open ends. Joining to it converts it to an arc. The bundled Help and demos describe this procedure. |
| **Parallel** | In Level 1, set a positive **Separation** in the status bar, then pick a straight or curve and move to the side where the parallel should go. It can connect aligned abutting ends. Use separate Join/Modify work for easements and sectional track. |
| **Turntable** | Enter a **diameter** in the status bar, leave the field with Tab, then place the centre. An empty turntable shows a bridge and no approach tracks. Use Modify to add a radial stall, or Join with the turntable as the second object. To add a stall with Modify, left-drag outward from the rim at the intended exit. The attached straight follows the radius. Repeat at another point on the rim. Set **Turntable Angle** in Setup for minimum angular spacing, for example 7.5°. Compare one and two approaches in `STALL1.xtc` and `STALL2.xtc`. |
| **Turnout** | Opens the part picker for the current layout scale. It places turnouts, crossings and sectional pieces. A preview shows the fixed endpoints and the active one. |
| **Structure** | Opens the structure picker. Select a part and check the preview and dimensions. Left-drag it to position. With a preview on the plan, press the right button at the pivot, start the drag in the preview's original direction, then swing the cursor round the pivot. Release and click OK or press Enter. This gave a quarter-turn in the `SHEDTURN.xtc` shed example. A structure is an outline, and has no traversable ends. |

### Place a turnout or sectional piece

1. Load a suitable library first if the list is empty. Pick a part and click an endpoint in the diagram to make it active. The highlighted square marks the anchor. A right-click in the layout can cycle the active endpoint.
2. Left-drag the part into place. Over existing track, the active end aligns with it. On flex track, slide the pointer across the centreline to choose the orientation. Over another turnout, the nearest endpoint is the target. Away from existing track, right-drag to set orientation around a pivot.
3. Click **OK** or press Enter. Ends that meet the distance and angle tolerances can connect automatically. Check the new joints before placing the next piece. Use **Join** to add flex approaches where needed. The `SIDING.xtc` example shows two connected approaches and a free diverging end.
4. **Preferences > Hide Selection Window** can temporarily hide the picker while you drag. Use this if the dialog covers the track you need. If you change the layout scale, revisit the picker. Its catalogue filters by scale and existing objects retain their own saved scale.

## Editing track

- **Modify, left-drag.** Start close to a free endpoint and drag to shorten or lengthen the piece. At an open turnout end it constructs a straight extension. On an arc you can drag along its curvature to change the sweep. Drag out beyond about 110% of the radius to start a tangent straight. Drag back within the radius to return to changing the curve length.
- **Modify, right-drag.** Start at a free end and drag to the new endpoint. The new track leaves in the original direction and bends to the cursor as necessary. Start the drag along the old tangent and then swing to the target to give the tool time to preview the arc. The `EXTEND.xtc` example shows the original straight and the connected added curve. A right-click without a drag switches to Join. A turntable stall uses a drag outward from the turntable to the desired angle and length. Save and check connected ends because clicking directly on an empty turntable creates no stall.
- **Join, left button.** Pick the first track near a free end. Press on the second near the intended end and drag along the track if a connector is needed. The program previews a connecting piece and adjusts the two original ends. Collinear straight pieces may merge. A click beyond the physical end can miss. Pick the actual track body. Where the second object is a turntable, the bundled Help and **Joining to turntables** demo specify selecting it second. A turnout can gain a straight extension as part of the join.
- **Join, right button.** For moving to join, select the components that should move. In Join, right-click one free end on the selection and one on an unselected piece. The selection moves and rotates to meet the other end. This preserves the aligned geometry of pieces moving together.
- **Easements.** Join and Modify can insert transition curves between different radii. A smaller minimum radius can make an otherwise rejected join possible. Leave enough track on both sides and use **None** for fixed sectional geometry. New pieces from Modify or Join inherit track properties such as scale and layer from the parent or first picked track.
- **SplitTrack.** Click inside a straight or curve to divide it while retaining a connected joint. Click the resulting joint again to disconnect it. You can also disconnect at a pre-existing endpoint. The minimum track length still applies. Use a joint outside a turnout to isolate a route. Compare the connected `SPLIT.xtc` and disconnected `UNLINK.xtc`. Their two middle points coincide in both files.
- **Tunnel.** With Level 1, select the tracks to hide and choose **Edit > Tunnel**. It toggles the hidden state, and a connected boundary with surface track marks the portal. Split first to position that boundary. **Setup > Draw Tunnel** controls whether the hidden track is omitted, dashed or solid. This per-track state is independent of layer visibility.
- **Delete** acts on the current selection. The Help notes that deleting a piece connected to an easement also deletes that easement. Use **Undo** to recover the previous state.

## Selection and layers

Choose **Tools > Select**. Typically selected objects are red. The Help gives these gestures for this release.

| Gesture in Select | Effect |
| --- | --- |
| Left-click | Toggle the object at the pointer. |
| Left-double-click on track | Select connected unselected track, stopping where it encounters selected pieces. Make sure the result has the intended extent before editing. |
| Left-drag / right-drag | Select / deselect objects enclosed by a rectangle. |
| Shift+left-click | Clear the selection. |
| Shift+left-drag / Shift+right-drag | Move / rotate the selected objects. Rotation uses the start of the drag as its pivot: drag a short way east first, then swing round the pivot. A single straight drag does not turn anything. |
| Right-click / right-double-click | Switch to Modify / Join. |
| Shift+right-click | Cycle how much detail is drawn during movement. |

Moving only one side of a connection breaks that connection. When zoomed sufficiently close, a red X on the joint warns you before release. Select both sides or use Join afterward if the route should stay connected. **Edit > Select All** selects visible objects. **Undo** steps back through up to ten changes according to Help. **Redo** reapplies the last undone change. **Cut** copies and removes selected objects and **Copy** leaves the originals in place. **Paste** inserts a selected copy for you to move and deselects the previous selection. Use Export if the selection needs to be a file.

The toolbar dropdown sets the current layer for new, independent objects. The numbered buttons toggle visibility. Selecting a hidden layer as current shows it, and the current layer cannot be hidden. Hiding a layer also deselects its objects. The Map can still show them. To move items between layers, select them, choose the destination in the dropdown, and use **Edit > Move To Current Layer**. **Select Current Layer** collects objects on the current layer. **Setup > Color Layers** enables the per-layer colours shown by the buttons. Use layers for scenery, benchwork or alternative routes that you want to hide and show as a group.

## Scenery, text and notes

- **Draw** opens a palette for Lines, Arc, Circle, Box and Delete, with Color and Width. Drag to start a line; a click without a drag makes one of no length. Subsequent clicks in the tested palette continued from the last end, and right-click started a new line. The Help also describes Shift+left-drag for continuation. Use two gestures for an arc, drag from centre to rim for a circle, and drag between opposite corners for a box. Delete in the palette removes the shapes you pick. The Help predates a 1.1.2 change documented in `xtrkcad.fix`. The saved box sides in 1.1.2 are four independently selectable objects. Width is set in pixels at the current zoom and scales with the view.
- **TableEdge** is the thick benchwork-edge tool. In Level 1, drag between its endpoints. Near another table-edge end it shares the same position without making a track joint. **Modify** can move or adjust an endpoint. Use ordinary Draw lines for visible benchwork in the unregistered editor.
- **Text** puts visible lettering on the plan. Click for the position, type the label, then press Enter. Small, Medium and Large appear on the status bar once a position is clicked, and the choice stays for later labels. **Options > Fonts** sets the font and base size; the file keeps the resulting size, not the font. The Help describes Medium at the chosen size, Small at half and Large at double. Text scales with the drawing.
- **Note** places a small marker carrying longer text. Drag it into place and release to open the Note Editor. In Describe, click the marker to return to the editor. The editor's own File menu has Close, Save As, Clear, Modify, Print and Print Setup. Use **Modify** to edit an existing note. Use the explicit **Tools > Note** command. In Wine the editor accepted the marker but neither typing attempt persisted. The empty note in `MARKER.xtc` reopened as a page icon.
- **File > Notes** is for a notebook about the whole layout, such as its theme, railroad or period. Save the drawing first. A previous Wine run crashed after typing and closing this dialog. Use an external text file as a fallback for important notes. The tested editor also carried a layout-wide note from a bundled example into a subsequent file, even after New. When checking sample plans, use a separate XTrkCad session before creating new fixtures. **Tools > Text** still works for visible labels.
- **Ruler** measures from an arbitrary origin. Drag from the point of interest and read the length in the status bar. Clicking the Ruler button again can hide the ruler. It is a view aid. It persisted on the screen across Open in the earlier test and was absent from the saved layout.

## Libraries

Open **File > Parameter Files**. A plus marks a loaded library and a minus an unloaded one. Select a row and use **Unload** or **Reload** to control availability. **Show File Names** switches between file names and the descriptions inside the files. **Browse** adds an `.xtp` file. The supplied `params` directory has definitions for Atlas, Kato, Märklin, Peco, NMRA, others and example scenery. Each file has scale-specific entries. For an N parts list, for example, browse to `C:\XTRK\params\atlasn.xtp` or `nmra-n.xtp` and work in an N layout. The Help describes a first install with libraries loaded. The copied Wine setup can start with an empty picker, so check the dialog. Unloading takes catalogue entries out of the pickers. A saved layout carries its placed part geometry.

The designers write `xtrkcad.cus` in the Windows directory. Back up this file if you make parts. For exchanging definitions, copy the file under a new `.xtp` name and use Parameter Files to load that copy. The example library `CUSTOM.xtp` can be loaded this way and contains two turnouts and a shed made in the program.

## Designing parts

**Edit > Turnout Designer** and **New** in the Turnout picker offer Regular, Curved, Wye, 3-way, Crossing, Single Slipswitch, Double Slipswitch, Right Crossover, Left Crossover, Double Crossover, Straight Section and Curved Section. Each form has a diagram tying its fields to endpoints. Use the straight and curved section forms for a single fixed piece. Use the crossover and slip forms for assemblies with more than one route.

- Measure lengths parallel to the reference track from the base to the ends, and lateral offsets between centre lines. At an angled or curved end, the Help recommends averaging the two rail measurements to find the centre-line distance. Enter the direction of the track at its end. If the rail continues curving beyond the frog, use the end angle. **Frog Number / Degrees** changes the input convention.
- For a Regular turnout, enter the through length, branch length and offset, branch direction and separate Left/Right descriptions. Use distinct descriptions such as a trailing L or R so the parts can be found again. For example, the example pair uses 8.5 in through, 8 in branch, 1.25 in offset and 12°. Its angled exit and straight exit can be seen together in the preview. The Help describes **Print** as a full-size check against physical track on an accurate printer. Refine lengths and offsets before the angle. The calculation approximates turnout geometry.
- **OK** adds the new definitions for the current scale and saves the custom library. Cancel exits the designer. Back in Turnout, choose the newly named entry and place it as with a standard part.

**Edit > Structure Designer** and **New** in the Structure picker open a separate drawing canvas. Give the part a name and tab out of the field. Draw its outline with the same line, arc, circle and box gestures. Delete picks individual lines or arcs. Set the colour and width as needed. Use Spacing and Division for grid snapping, with a nonzero Division to constrain endpoints. The designer has pan arrows, zoom controls, Undo and a scale readout. **Import** starts a design from a library structure or turnout outline. Give the edited outline a new name and click **OK** to save; load the custom library if the entry is missing from Structure. Place it on the layout using the Structure tool.

## Options

### Setup

**Room Size** is in model inches or centimetres, depending on Preferences. **Title** holds two lines used on output. **Scale** chooses the model ratio and gauge for new track and filters the catalogue. The shipped `xtrkcad.xtq` lists N, Nn3, HO and narrow-gauge variants, O and S variants, TT, Z, 1 and Gn3. For example N is 1:160 with gauge 0.3531 in and HO is 1:87.1 with gauge 0.6486 in. The internal demo scale is also defined. `local.xtq` and `fntalias.xtq` are included by the main file. Keep the originals if experimenting with definitions or aliases.

**Draw Tunnel** sets how hidden track appears. **Draw EndPts** sets whether to mark connected endpoints for all track, turnouts only or neither. **Draw Moving Tracks** chooses the detail during moves and rotations. Normal shows all details, Simple substitutes simpler lines and outlines, and End Points shows just marks. **Turntable Angle** sets the minimum angular separation of turntable approaches. **Label Scale** sets how far you must zoom in before turnout names, attached flex lengths and structure labels are displayed. **Color Layers** uses layer colours on the canvas.

### Grid and easements

In **Grid**, enter major **Spacing** and **Divisions** for each axis. For instance, 12 inches and 6 divisions gives two-inch steps. In a grid test, starting around (11.0, 12.17) and ending around (26.83, 16.5) produced (12, 12) and (26, 16) with both axes enabled. Zero or one division suppresses minors. **Enable** controls snapping for each axis independently. **Show** controls display. Drag left to move the grid origin on the canvas, or right to rotate it with the positioning control active. The Help lists Straight, Curve, Circle, Modify, TableEdge and Turntable as snapping tools. At a wide zoom the minimum pixel spacing can hide minor marks and even the major grid.

**Easements** has None, Sharp, Normal and Broad at values 0, 0.5, 1 and 2. Use the custom value field to fine tune from 0.5 up. **R** is the minimum radius, **X** the offset between unmodified straight and curve in the reference case, and **L** the reference transition length. The actual transition can be shorter, or absent when its offset is small. S-bends can use two transitions end to end. Read the status bar if an attempted join has too little radius or length. Compare `CORNER.xtc` with `EASED.xtc` to see the effect of adding a curve with Normal easements.

### Preferences, colours, fonts and sticky commands

| Preference | What it changes |
| --- | --- |
| **Check Pointing** | How often the recovery state is written. Zero turns it off. |
| **Balloon Help** | Shows or hides brief hints when hovering over controls. |
| **Hide Selection Window** | Hides the Turnout and Structure pickers during positioning drags. |
| **Units** | English uses inches and Metric uses centimetres. The 96-inch room reads 243.84 cm and the saved coordinate system still uses inches. |
| **Angles** | Polar measures clockwise from up. Cartesian measures counterclockwise from the right. |
| **Minimum Track Length** | Rejects new pieces or splits that would go below this length. |
| **Connection Distance / Angle** | The allowed mismatch at ends when joining or automatically connecting pieces. Leave these at normal values when diagnosing geometry. |
| **Two Rail Scale / Map Scale** | Zoom threshold for drawing two rails and the separate overview scale. |
| **Drag Distance / Timeout** | Pixel movement or hold time that distinguishes clicks and drags. |
| **Min Grid Spacing** | Screen spacing threshold for showing grid lines and ticks. |
| **Live Map** | Redraws the main canvas during movement in the Map. Turning it off lets slower systems redraw when you release. |
| **Default Command** | Choose Describe or Select for the resting tool. |

**Colors** controls the snap grid, ruler pointer markers, border and table edges, primary and secondary positioning axes, and normal and selected track colours. **Fonts** opens the system font selector for layout Text. **Sticky** chooses commands that remain active after committing a piece. With many similar pieces, Sticky can spare repeated menu selections, while Describe after each placement makes inspection convenient.

## Layouts and selections

| Command or file | Use |
| --- | --- |
| **New** | Starts an empty drawing. Respond to the save prompt if the open plan has changed. |
| **Open**, `.xtc` | Opens a whole plan. Use the file dialog and the Map to find the drawing if it opens zoomed in. |
| **Save** | Writes the current `.xtc`, prompting for a path if there is none. |
| **Save As**, `.xtc` | Writes the complete layout with room, titles, layer state and absolute placement. Use a different name to keep a legacy source copy. |
| **Exit** | Closes the program after offering to save changes. |
| **Edit > Export**, `.xti` | Writes selected objects and their connections. The objects move to a new lower-left reference point in the export. It has no room, title or visibility settings. |
| **Edit > Import**, `.xti` | Inserts objects into the receiving current layer near the lower left and selects them. Switch to Select to move or rotate the new selection. |
| **Parameter Files**, `.xtp` and `.cus` | A library contains reusable part definitions. The designers' `.cus` lives in the Windows directory. |
| **Print to Bitmap**, `.bmp` | Raster output for viewing elsewhere. **File > Open** opens layouts. |
| **Macro**, `.xtr` | Recorded command playback and built-in demos. |

Version 1.1.2 saves text `VERSION 4` layouts and selections. The unregistered editor opened bundled `VERSION 3` layouts `ntrak4.xtc` and `katoxing.xtc`, and the `VERSION 4` `cascade.xtc`. Both Kato Xing and Cascade exceed the unregistered room-size limit for designing new layouts. The later 5.3.1 example used `VERSION 12` and was refused by 1.1.2. Filename changes cannot convert the file's contents. The old project and newer XTrackCAD releases can be found at the [XTrackCAD project download page](https://sourceforge.net/projects/xtrkcad-fork/files/).

Settings and recovery files live in the Windows directory of the active prefix. The Help lists `xtrkcad.ini` for settings, `xtrkcad.cus` for designs, `xtrkcad.key` for registration and `xtrkcad.ckp` and `xtrkcad.ck1` for the newest and previous checkpoints. After a crash copy both checkpoints under separate scratch `.xtc` names before restarting, then try the newest copy with **Open**. The active checkpoint file can be overwritten by later work.

## Printing and parts

**File > Print Setup** opens the Windows printer and paper settings. Set the desired printer, orientation and paper size first. **File > Print** overlays a page grid on the model. Click pages to select or deselect them. Set **Scale** for the print reduction, **Width / Height** for page coverage, and **Max** to use the maximum coverage at that scale. **Snap Shot** chooses a one-page reduction, origin and angle. **Style > Gaudy** adds titles, author and date. **Plain** suits tiled plans. Use physical page size to butt sheets together, allowing for the printer's unprintable margins. Change the grid with left-drag to move and right-drag to rotate in positioning mode. **Reset** restores the origin and angle. **Clear** deselects pages. Print sends the selected pages to the printer. Check the output against a known model distance before using it as a bench template. The 1:1 print option is a Level 1 feature in the original Help. The isolated Wine setup reported “No Printers are defined.” The physical print controls above are documented from the original Help.

**File > Print to Bitmap** is the Windows raster print command. Toggle **Titles** and **Borders** independently and choose the resolution in dpi (or dots/cm under Metric). The Help gives a 0.1–100 range and a limit of 32,000 pixels on either axis. Check the pixel dimensions and estimated size before pressing OK; a high resolution on a large room needs substantial memory. Supply a filename in the save dialog. The program writes the file as if it were text, with a byte 13 before every byte 10. Remove those if a viewer shows the picture skewed. For a small check, a 96 × 48 in room without titles or borders at 5 dpi yields 480 × 240 pixels. The `CORNER.bmp` print is one 480 × 240 example.

For **File > Parts List**, use **Select** or **Edit > Select All** first. The report counts the selected library pieces and totals selected flex-track length. Select a single piece to measure only that section. The report has its own File menu for saving, printing and closing. In Wine 11 the report window appeared blank and XTrkCad faulted before the list could be saved. Save your layout first. The part descriptions from the designer or library distinguish entries when you build a shopping list.

## Help, demos and macros

**Help > Contents** opens the bundled `xtrkcad.hlp`. Use **Search for Help on** for the WinHelp keyword index. **How to Use Help** opens the viewer's help about navigating WinHelp. On current systems, open the supplied file with a compatible WinHelp reader, or extract topics locally with helpdeco. Wine Help opened a blank context window in the tested setup. The **Help** button in a command dialog or F1 can call up a command topic. **About** shows the program identity.

**Help > Demos** runs scripts from the `demos` directory. The Introduction demo opened its window and then faulted in Wine 11. The demo files and original Help are the source for the controls and exercise list below. The Main canvas is driven by playback. Use **Step** to advance through pauses, **Next** to skip to another demo, **Quit** to leave and **Delay** to adjust speed. The commentary window gives the instructions. The Help says your layout and ordinary working settings are restored afterward.

| Demo menu | Exercises |
| --- | --- |
| Introduction; Moving about | Screen, tools, and navigation. |
| Describe and Select | Describe; Select. |
| Simple tracks | Straight tracks; Curved tracks; Circles; Turntables. |
| Modifying tracks | Modifying end points; Extending. |
| Joining Tracks | Straight to straight; Curve to straight; Circle to circle; Joining to turntables; Easements; Abutting tracks; Move to Join. |
| Turnouts | Select and Placement; Building a yard throat; Designing turnouts. |
| Misc track commands | Delete and Undo; Splitting and Tunnels; Parallel. |
| Other commands | Ruler; Lines and Table Edges; Notes. |

**Macro > Record** (Ctrl+Alt+R) asks for a destination and starts recording the current layout state and subsequent actions. Use **Message** to insert an explanation and **End** to finish the message. **Stop** ends recording. **Macro > Play Back** (Ctrl+Alt+B) asks for the recording and runs it with demo-style controls. The recorded EXTEND file opened in the playback window and the canvas returned to the earlier plan on exit. Wine left the commentary pane blank. The playback dialog also has a **Save** control. The Help says playback temporarily replaces the working layout and then restores it. Keep a `.xtc` save for the final drawing. A recording can include the starting geometry and communications entered while recording, so use an empty draft layout for a small reproducible example.

## Registration

For the historical full editor, the disc README and Help describe the same distributed program with a Level 1 name and key. **File > Register** takes the exact registered name and key. Sillub Technology later [published a free registration for XTrkCad](https://www.oocities.org/sillub%40rogers.com/sillubtech/) alongside its 3.1.4 release. The Windows 1.1.2 build tested here rejected that later registration. A working Level 1 registration specific to this build was unavailable. The archived page identifies the vendor's full 3.x edition and gives its registration instructions. The [open-source successor](https://sourceforge.net/projects/xtrkcad-fork/files/) is available as a full download.

## Sources and scope

The menus, open/save and selection import, snapped track, turntable stalls, split/disconnect, turnout and section placement, structure rotation, empty Notes marker, bitmap print and recording were checked in the Windows 1.1.2 editor. The procedures also use the original distribution README, the bundled WinHelp topics and `demos/*.xtr`, `xtrkcad.xtq`, `xtrkcad.fix`, `xtrkcad.bug` and `xtrkcad.enh`. The Level 1 drawing operations, printer settings and designer forms beyond Regular, 3-way, Straight Section and Curved Section are described from those files and the visible dialogs. The original Help retains some older menu names and line-grouping behaviour. Prefer the menu labels visible in 1.1.2 and the current guide's steps where they differ. Features of later releases such as train simulation, grades/elevations and CAD interchange should be looked up in the manual for that release.

The example plans were reopened in a fresh Wine prefix. Selection files were checked by importing into an empty plan and comparing the geometry and connections after saving. Imported objects take the receiving current layer, and their object IDs may change.
