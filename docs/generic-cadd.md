# Using Generic CADD 6.0 (DOS, 1992)

[![A drill jig for drawer pulls](pictures/generic-cadd.png)](https://youtu.be/bSNtnimwfZY)

Generic CADD is a two-dimensional drafting program from Generic Software and Autodesk Retail Products. The retail edition uses `.GCD` drawing files and `.CMP` components. Its drawing area, right-hand menu and bottom command prompt share one screen. Most commands start as soon as you type their second character. You can draft by mouse, by exact coordinates, or by using both in the same command.

This guide covers the March 1992 Limited Demo Version and Autodesk's five-disk retail 6.0. The demo opens and edits drawings and produces stamped plots. The retail edition also saves editable drawings. The instructions draw on the two running editions, Autodesk's bundled *Generic CADD 6.0 On-line Manual*, and the retail `READ.ME`, `HARDWARE.DOC`, `INSTALL.DAT` and menu files. The online manual credits Anita Anderson and Deborah Jay as writers and Brent Bottles, Deborah Jay and Tom Brenner for the online adaptation. The [command reference](#command-reference) covers the right-hand menus and the keyboard commands described in Help.

There's a [film of drawing a drill jig for drawer pulls](https://youtu.be/bSNtnimwfZY) in it.

## Install and start

### Limited demo

Mount the 1.2 MB disk image as A: and run `A:\INSTALL`. Install to a writable DOS directory, for example `C:\GC`, and configure VGA. Change to your installation directory and run `CADD`. The demo opens its welcome drawing. [Autodesk Limited Demo Version disk](https://archive.org/details/Autodesk.Generic.CADD.v6.0.Limited.Demo.Version-31713-PN.75592D1-DOS-5.25HD)

### Retail 6.0

The tested 3½-inch retail edition comes on five 720 KB disks. [WinWorld retail media](https://winworldpc.com/product/generic-cadd/60)

1. Start DOS with a writable C: and mount disk 1 as A:. Run `A:\INSTALL`. Select C: and accept `\CADD6` and the corresponding GCD, CMP, HCH, FNT and MCR subdirectories. The check-box page lets you choose the full installation or the core plus optional Help, drawing samples, libraries, AutoCAD exchange, HP-GL import and Bill of Material. Choose English (inches) or Metric (mm) for the database units. The installer then asks for disks in order. Mount the requested image in A: before acknowledging each prompt. [DOSBox-X floppy image guide](https://github-wiki-see.page/m/Wengier/dosbox-x-wiki/wiki/Guide%3AManaging-image-files-in-DOSBox%E2%80%90X)
2. At the end the installer starts `CONFIG`. Its first screen displays active settings. Press a key to edit or Esc to keep them. The retail archive's defaults worked with `VGA3.VGD` and the `DIG13.IPD` three-button mouse driver in DOSBox-X. The checked editor screen is 640 × 480. `CONFIG` also sets pointing device, database units and memory and Help loading. Keep `GCADD.OVR`, the video and pointer drivers, messages and configuration with the executable. `HARDWARE.DOC` gives the supplied hardware models and `TESTVGD` tests video drivers.
3. Enter `C:`, `CD \CADD6`, then `CADD`. An empty drawing named UNTITLED is normal. `CADD drawingname` loads a drawing at startup. The documented second argument runs a batch file after it. Retail `CADD` can also run from the DOS PATH, per `READ.ME`. Run the standalone HP-GL converter from the CADD directory.

In this check DOSBox-X installed from the first floppy and reached the request for disk 2, but the swap keys did not advance that session. The successfully tested setup was made by unpacking the disks' ZIP self-extractors as directed by `INSTALL.DAT`, then running `CONFIG` and `CADD`. For the same recovery, extract each FAT image into a different directory. Extract the payloads of the EXEs listed under `@DefineDisk` with a ZIP-capable archiver such as 7-Zip. Send each payload to the subdirectory designated by its `@Out` entry, and send the rest to CADD6. The final section of `INSTALL.DAT` shows how to handle video/pointer and metric files. For English VGA use `VGA3.VGD` and `DIG13.IPD`. If CADD looks in the working directory for everything, set the paths inside CADD with `FP`. The five default resource paths are `C:\CADD6\GCD`, `CMP`, `FNT`, `MCR` and `HCH`. In each case use the full DOS directory as the new value.

Run from a writable private drive. CADD writes temporary files while it works and normally updates its configuration files on exit.

## Read the screen and enter points

- **Bottom line.** `Enter a command >` means the editor is waiting for a two-character command. When a command asks for a number, name or typed point, press Enter to submit the value. A blinking cursor in a filename field marks an editable suggestion. At a choice prompt, press the highlighted character or click the choice. Use Esc to back out. Space at the command prompt repeats the previous command. `RD` repaints the current view.
- **Right menu.** Click a family to open it. Root Menu goes back to the top. Menu headings identify which command or file list is active. For command names and keys, use the [command reference](#command-reference). The bundled `HELP6.MNU` shows command codes beside menu labels. `LV` loads it from the menu path. The Limited Demo already uses the annotated layout.
- **Points.** In Origin mode (`MO`), type `12,4` and press Enter to give drawing X and Y. A mouse click also supplies a point. In Relative mode (`MR`), the pair is an offset from the last point. For a chain moving 12 units right and 4 up per segment, type `12,4` repeatedly in that mode. `BP` sets a temporary reference location and `MB` measures typed values from it. The coordinates across the top and the manual-entry mode in the status line let you check which mode is active.
- **During a command.** Use a point snap at a point prompt. It supplies the point and returns control to the command. Zoom and redraw can be used while picking an object. For a linked construction such as a boundary hatch or a spline, `PU` finishes the current construction. Esc can cancel the unfinished object. Straight-line segments already entered with `LI` remain when its chain ends. The keyboard shortcut to undo an operation is the two-key command `OO`, and `UU` redoes it.
- **Help.** Alt+H or `HE` opens Autodesk's separate text-mode help viewer. F1 explains help controls, F2 opens the alphabetical index, Enter follows a selected topic, Esc goes back, and F10 returns to the editor. Use the specific command topic for prompts and related topics. The command reference supplies a lookup even if Help was left out during installation.

## Open, combine and save

1. To start from a clean drawing, finish or save work in memory, then use `DX` and confirm with Y. The old name can remain on the status line until you load or rename. `DL` lists drawings in the current drawing path. Type a basename for a listed `.GCD`, or type a full DOS path including the extension.
2. When a diagonal-crossed box appears, the drawing is ready to be placed. Press Enter at this stage to keep origin `0,0`, or give the insertion point. `ZA` fits the result. With geometry already in memory, the same load command inserts the incoming geometry into the existing drawing. That is useful for assembling separate sheets, but clear with `DX` first when inspecting a single file.
3. In retail, type `DS`, then Enter to accept the proposed filename. Type a new name or full path before Enter to save a separate copy. `DN` changes the name proposed on the next save. For an existing file, O overwrites it, and R renames the previous copy to `.BAK` before saving. `SV` saves a selection as a drawing, and `YS` saves layers. Esc at that question cancels the save without a message. Use distinct names while experimenting. In the demo, `DS` reports that save is unavailable.
4. To test a disk save, quit with `QU`, restart and reopen the file from a clear drawing. For commands that use a file list, the File Selector can browse drives and directories and show other extensions. `FP` sets independent paths for drawings, components, fonts, batches, hatches, menus, shell programs, miscellaneous files, AutoCAD drawings and DXF. Press Esc when done with the path menu. Turn on Lock file path there if you want loads from another directory to leave the configured paths in place. A full path can still be used at the prompt.

The demo opened its `COFFEE4` and `ELECT` drawings with 5.0 headers and its `DEMO`, `FONTS`, `HATCHES` and empty `ENVIRON` drawings with 6.0-family headers. It also displayed `ELLIPSE.GCD`, `HATCH.GCD` and `COMPS.GCD` from the retail editor. That writer identifies its files as `GENERIC CADD Ver 6.0.1`. Older native drawings can carry `.DWG`. It was also the suffix used by an unrelated AutoCAD drawing format. To load Generic CADD geometry start with `DL`. Retail opened the exported Level 3 line through `DL` with the explicit `.DWG` name. For AutoCAD DWG use `LO` then A. The retail media supplies the `DWG2GCD` utility. For DXF use `LO` then X and read `ACON.RPT` if the converter reports trouble. Retail re-imported its own single-line DXF. On the demo, two earlier DXF tests stayed at the loading screen, and a Release 11/12 AutoCAD DWG led to a font prompt and conversion errors. Autodesk advertised the full 6.0 with DWG input and DXF in and out. Its later 6.1 advertised AutoCAD DWG output. [6.0 announcement](https://vintageapple.org/pcworld/pdf/PC_World_9205_May_1992.pdf#page=140) · [6.1 announcement](https://www.usmodernist.org/PA/PA-1993-10.pdf#page=79)

Leave the keyboard alone while an image or plot is being written. A key pressed then can cut the file short. If CADD was stopped while Help was open, the next start says "Shell file detected. Restore session (Y/N)?". Answer N for a fresh start.

## Draft a stepped plate

Leave `MO` on. The database is in inches on the English installation, so choose a drawing scale or use coordinates suitable to the object. The example uses drawing units and illustrates the geometry independently of its intended paper size.

1. Type `LI` and enter `0,0`, `48,0`, `48,15`, `32,15`, `32,31`, `0,31`, then `0,0` again. Press Enter after each pair and Esc to end the chain. `ZA` fits the outline. `L1` would draw just one segment.
2. Type `C2`. Enter center `10,9`, then rim point `13,9`. Repeat for `23,22` and `26,22`. Both holes have radius 3. `C3` is for three known points on the circumference. Choose separated points so a nearly straight triple does not produce a huge circle.
3. On a fresh drawing, `RE` takes two opposite corners. Its sides are separate lines, as are the sides of `RP` regular polygons. `RP` offers center or side construction. `A3` takes start, a point along the arc, and end. For a center/radius construction, `A2` starts from the center and uses the next point for the radius and starting direction.
4. Use `EP` for an ellipse. Specify the major-axis endpoints and set the minor axis. After the minor-axis point, press Enter for a true ellipse or C for one constructed from four arcs. The four arcs can be separated and used with more of the arc tools. For `CV` pick at least three points the spline must pass through and finish with `PU`. `BV` makes joined Bézier segments, choosing the control points for you. `BW` lets you give the controls for a single segment. Turn on construction points with `PC` before editing them.
5. To draw an offset pair of lines, start with `DB` for width and justification and draw with `L2`. Use `MS` then `MU` when you need successive parallel traces with repeatable spacing. The settings apply to the next operation. Until you change them, `MU` draws sixteen traces.

## Position and change objects

**Snaps and constraints.** At a point prompt use `SC` for a stored endpoint or other point, `SM` for a midpoint, `SN` for the center of a circle or arc, and `SI` for the meeting point of two objects. `SO` snaps directly to the geometry of a line, arc or circle. `NP` is the keyboard-only counterpart of `SC` for its stored points. With several candidates, use `QP` and set a useful pick aperture with `TO`. `OR` constrains input to orthogonal axes, with `OA` turning those axes. Tracking (`TK`) makes orthogonal alignment easier to see and `SD` reports distances during placement. `GR` shows a grid, `GS` sets its spacing, `GO` sets its origin and `SG` snaps a point to the grid. Use `CF` to move freely again. For a perpendicular construction, start `L1`, give a start point, then invoke `SP` and pick the reference line. The snap supplies the foot.

**Select before editing.** The main edit commands such as `MV`, `CO`, `RO` and `ER` ask for a selection. Choose O to pick objects, W for a window wholly containing the objects, C for an intersecting window, Y for a layer, D for the whole drawing, or L to reuse the last selection at the beginning of the prompt. F adds a filter by entity type, style or layer. Use combinations to add objects, Ctrl with a selection key to subtract, and Enter when the selection is ready. A drawing-wide selection can include hidden geometry. If an object refuses to highlight, check visibility, current layer, `AL` (all-layers edit) and `EF` (filter). `SE` lets you prepare or inspect a selection without committing a particular edit.

**Transform.** For Move or Copy, specify a reference point and then its destination. For example, `CO`, D, Enter, `0,0`, `15,0` copies the selected drawing 15 units to the right in Origin mode. It then asks for the number of copies, 1 to 99, and spaces them by the same step. Use `MI` to copy about a reflecting line, `RC` for copies about a center, `RO` for a signed angle about a pivot, and `SZ` for scale about a fixed point. Positive rotation in `RO` is counterclockwise. Stretch (`SS`) asks for the selection first and then for a window round the points to move. It moves just the construction points inside its stretch window. Fully enclosed geometry moves with them. For text and components, scaling changes the object while a stretch can only move the reference point. The Edits → Shortcuts menu offers object/window/drawing forms with fewer selection prompts.

**Finish intersections and corners.** In `RM` (trim) and `XT` (extend) select the cutting or target geometry and then the affected object as prompted. The position of a pick determines which end or portion the tool acts on. `RM` keeps the part you pick and removes the rest. Use `IT` for an X, T or L intersection of line pairs, and `MT` or `MX` to act on multiple lines against one target. Set `FR` before `FI` to round a corner, or `CA` before `CH` to bevel it. `CA` asks for two distances, and Enter at the second keeps its old value, so type both for an even bevel. For fillets, choose each parent object on the side you intend to keep. `AF` is the automatic fillet mode. Zoom in to check closure before hatching the finished boundary.

**Undo and erase.** `EL` erases the last object placed. `UE` recovers the last erase operation, including groups. `OO` and `UU` are undo and redo for supported edits. `PD` packs the database and discards recoverable erased objects. `DU` also unloads unused definitions, so save a working copy before doing housekeeping on a library drawing.

## Annotate and organize

### Text and dimensions

Use `TS` for font, height, fill, justification, slant, width, angle, color and spacing. The default height is easy to miss in a zoomed-out drawing. For the plate, set a height around 1.5 drawing units with `TZ` and choose `TL`. Give the insertion point, enter the text, press Enter to place it and Esc to leave line placement. A bounding box during entry is normal. You can pick up and reposition it before committing. `TA` appends, `TE` edits a line and `TG` changes its settings. `TP`, `TI`, `TD` and `TX` work on individual characters. `LA` brings in a DOS text file as drawable text, subject to your text settings. `TV` speeds up the display of small text. Use `FS` to select a loaded or disk font and `WT` to create a font from drawn characters.

Use Dimensions → Horizontal, Vertical, Aligned or At an Angle for a linear dimension. These set direction with `UD` and then run `LX`. Give both measured points, accept or edit the measurement text, and locate the dimension line as prompted. The number placeholder `#` keeps the measured value when adding a prefix or suffix. With `PF` on, the spacing is fixed by settings and the cursor chooses the side. With it off, locate the line yourself. Adjust arrow size, extension gap, numeric format, text height, color and dimension layer in `US`. `UM` switches between separate, partitioned and cumulative linear dimensions.

For an angle, `AX` takes the vertex, a point on each ray and the location of the dimension arc. Accept or edit the measurement text after locating the arc. With `RX` or `IX`, pick a circle or arc, accept its radius or diameter text and position the dimension. Use `LE` for a leader and `LL` to set the shoulder. `UV` repositions a dimension and `UG` applies changes to one or more dimensions. Labels measured by CADD and any replacement text need separate checks after scaling or exchange.

### Layers, display styles and views

`YC` activates a layer by number or name. New geometry goes on the active layer. `YN` names one, `YH` hides it and `YD` displays it again. `AL` controls whether ordinary selections span layers. `YG` changes the layer or appearance of all objects on a selected layer. `YE`, `YR` and `YZ` erase, rotate and scale selected layers. `UL` sets the dimension layer. The drawing can carry layer names and named views even with little geometry.

Set the color (`LC`), line type (`LT`), width (`LW`) and dash scale (`LZ`) before drawing. Use `MH` on a reference object to pick up parameters for future drawing, or `CG` and its Shortcuts equivalents to change existing geometry. `OI` reports object information. `UN` and `NF` affect how quantities are displayed. Changing display units does not rescale existing geometry. `DC` controls the coordinates in the header and `DI` groups screen settings. `PR`, `PC` and `PS` switch reference, construction and standard points on display.

`ZA` fits the geometry, `ZW` frames two corners, `ZI` and `ZO` change magnification, `PA` pans, and `ZP` returns to the previous view. `LS` enters limits for `ZL`. Limits govern that view, so geometry can exist outside it. `NV` remembers a view by name, `ZV` restores it, and `NX` deletes it. `VP` splits the screen into viewports. Move the cursor into a viewport before zooming, and use `VS` to set which viewport follows which changes. `RD`, `BR` and `WD` repaint, redraw in reverse order and repaint a window respectively.

### Hatch and fill

For a simple test, use `BH` and give `0,0`, `10,0`, `10,6`, `0,6`. Type `PU` to close the last edge and hatch the enclosed area. `BF` uses the same free boundary for a solid fill. `HS` chooses a supplied `.HCH` pattern, scale, rotation, color and whether the hatch and its boundary show. Set the hatch path in `FP` if the pattern list is empty. `FC` chooses the solid fill color. `DF` toggles the display of fills.

For an existing closed object, use `OH` or `OF`. For a closed outline and one or more islands, use `WH` or `WF` around the entire area. Nested closed edges alternately switch hatching or filling on and off. Fitted hatch and fill (`FH`, `FF`) follow surrounding geometry from a picked region. Gaps, crossing ends and hidden layers can give unexpected boundaries. Once checked, save in GCD to keep hatch and fill data. The Help manual says `SB` leaves them out.

### Reusable components and attributes

1. Draw a small symbol from lines and a circle. Use `CC`, select the objects and press Enter, then give an eight-character-or-shorter name and a meaningful insertion point. `CW` takes a surrounding window instead of a general selection. Choose R when prompted to replace the original primitives with a placed component, or Enter to keep the primitives and create only the definition.
2. Type `CP`, choose the component name and place it. Object drag (`OD`) shows a preview. `CZ` sets X/Y insertion scale, `CR` sets rotation, and `IP` gives a temporary alternative insertion point. `GC` controls snapping to the internal geometry. `CN` replaces placements, `CX` removes a definition as prompted, and `CE` explodes a placement into editable objects. `XY` controls the layer of exploded objects.
3. Save an independent `.CMP` with `SA` then C. Select the definition and accept or enter the target file. `LO` then C imports the definition and `CP` places it. In a GCD, keep at least one placement of each component you want saved, or save that definition separately.
4. Attributes start as named groups of labels and default values. `AC` creates a definition. Give its name, then each label and default value. F10 finishes the definition. `AS` sets appearance and whether values can be changed at placement. Set its font after setting the font path, since failure to load that font can interrupt attachment. Choose Attach attribute at the end of `CC` or use `AT` for a component already placed. Use `AE` to edit values, `AD` for display and `DE` to detach. `SA` then T saves the definition in `.ATB`, and `LO` then T reloads it. The Help Save topic calls this option A. The menus in these builds bind T, and the active prompt or menu is authoritative. `XA` exports attribute data as ASCII or a row- or column-oriented Lotus `.WK1` worksheet. `BI` gathers bill-of-material data and the separate BOM utility lays out the report.

## Output and exchange

| Need | Command and result |
| --- | --- |
| Editable drawing | `DS` or `SA D` writes `.GCD` in retail. `SV` writes a selected subset. `YS` writes selected layers. |
| Older Generic CADD | `SA L` writes a Level 3 `.DWG`. Help says attributes, text lines and associative dimensions are exploded for this format. |
| DXF | `SA X` writes a `.DXF` via AutoConvert. Set the exchange rules first in `XG` or the external converter. Converters map fonts, line types and other features, so reopen the result and confirm key shapes. |
| Replay commands | `SB` or `SA B` writes a readable `.MCR` for the drawing. `BS` writes commands for a selection. `LB` or `LO B` executes the file. Read a macro before running it because it can change the drawing or invoke other commands. `MA` assigns macros to keys and `WB` inserts a wait in a batch. |
| Image | `SA I` offers PCX, TIFF, BMP, GEM IMG, MSP 2 and MSP 1. After choosing a format, set color count/background where offered, press Enter to continue, and give the destination. The active video driver here did not offer Generic Software GX2. Only GX2 can be read back as a screen image through `LO I`, when the driver offers it. Use a vector or drawing export for editable geometry. |
| Drawing setup | `EN` writes settings to `ENVIRON.GCD` as a template. The current geometry stays in memory. Drawing saves also carry drawing settings. `ENVIRON.FIL` keeps program-level settings such as paths and output configuration. |
| Plot, print and PostScript | `DP` opens Output. Option 1 selects Plotter, Printer or PostScript. Configure its device and output port before starting. `PL` selects only part of the drawing for output. |

For an HP-GL file, set the drawing view, enter `DP`, select plotter, select HP 7475A in the device setup and choose the disk-file port. The checked route is option 2 then 6 for the port and option 7 on the main menu to start. The usual result is a `.DPF` pen stream. For an Epson printer stream, choose Printer and use option 2 then 6 for Disk file and option 7 to print. The tested Epson 8-pin driver produced `.PRF`. For PostScript, choose that output type and select 6 for Device file (`.DEV`) or 7 for EPS (`.EPS`) in its device options, then start the plot from the main menu. Page Setup sets paper size, rotation, scale and offsets. Check View Type before plotting, especially if you use a selected group or have multiple views. The PostScript Device stream includes page advance, and the EPS is suitable for placing on another page. The demo stamps plots. The same stamped plate is available as `PLATE.DPF`, `PLATE.DEV` and `PLATE.EPS`.

## Customization, diagnosis and reference

The File → Menus page controls video and digitizer menus separately. A video menu is an editable `.MNU` file. Use the installed `CADD6.MNU` or `HELP6.MNU` as a syntax reference. Menu pages start with `*` and entries send command tokens and arguments. Work on a copy, load it with `LV` and use `VM` to control display. `VX` removes the video menu. Keep the digitizer and video files in the same menu path if you want both restored on startup. Digitizer users can load a template via `LD`, select a digitizer menu via `DM`, set an active area with `AA`, align a drawing with `DA` and set tracing mode and scale with `TM` and `RZ`.

The File → Convert page also offers the standalone HP-GL utility (`HP.EXE`), which converts compatible pen paths to GCD. AutoCAD DWG input runs a separate converter. `SH` offers a DOS program or shell action from inside CADD. `SF` flips to the text screen, useful for finding converter messages. Use `G1` for version and program information. Use `QU` at the end so paths and device settings are written.

- **Can't find a file.** Confirm DOS drive and path with `FP`, especially the hatch, font, component and batch directories. Use a short DOS basename. Component and attribute files load as definitions. Place or attach them to display the result.
- **Blank after loading.** Finish the insertion prompt, use `ZA` and `RD`, then check layers and the visibility of dimensions, text, hatch and fill. A `.GCD` can contain just settings. `LO I` displays pixels only until a redraw.
- **Tiny or unreadable annotation.** Inspect at a smaller window with `ZW` and check text/arrow size and unit display. The paper and viewport scales differ. Set dimension sizes before batch placing them.
- **Slow redraw.** Try `FA`, turn off drag previews (`OD`) or rubberbanding (`RB`) for the current job, and hide detailed layers or hatches temporarily. The installation notes also discuss memory, message buffering and locating the overlay on a RAM disk.
- **Lost geometry after conversion.** Reopen the original with `DL` and compare it with the imported file. Components, fonts, fills, types and associative dimensions can be reduced or mapped differently in exchange. Keep the original GCD for further editing.

## Command reference

Type command codes at the editor prompt or during an appropriate nested prompt. Spaces below mark the separate stages of a command or menu sequence. This reference follows the retail `CADD6.MNU`, the annotated `HELP6.MNU` also used by the demo, and Autodesk's 6.0 online manual. Menu wording differs a little between the two files. The workflows above identify which procedures were exercised in the editor. Where a device or utility is required, the entries describe the supplied Help or menu behavior.

### Draw

| Key | Action |
| --- | --- |
| `PO` | Place standard drawing points. Use `PS` to show them for inspection or output. |
| `LI`, `L1` | Draw a chain of straight segments, or one independent line. |
| `RE`, `RP` | Give opposite corners for a rectangle. For a regular polygon, choose the number of sides and choose to construct from the center or a side. The resulting edges are separate lines. |
| `C2`, `C3` | Circle from center and rim, or from three points on its circumference. |
| `A2`, `A3` | Arc using a center and starting radius followed by the end direction, or an arc through three points. |
| `EP` | Ellipse from the major-axis endpoints and minor-axis location. Follow the construction mode and axis prompts. |
| `BV`, `BW`, `CV` | Chained Béziers with generated controls, one Bézier with explicit controls, and a cubic spline through input points. `PU` finishes a point chain. |
| `L2`, `DB`, `TH` | Draw a pair of parallel lines, set double-line spacing/placement, or enter its offset directly. |
| `MU`, `MS` | Multidraw and its settings. Use these for up to sixteen parallel lines or offset curves, with independent offsets, layers and styles. |

### Snaps

Use at prompts for a point. The lateral pick tolerance and which layers are visible/editable matter.

| Key | Action |
| --- | --- |
| `SC`, `NP` | Snap to the closest eligible point. Help describes `SC` as the menu-accessible equivalent of `NP`. |
| `SO` | Project the cursor onto the geometry of the closest line, arc or circle. |
| `SM`, `SR` | Snap to the midpoint or a specified percentage along an object. Arc percentages are measured counterclockwise from the first point. |
| `SI` | Provide the intersection of two selected objects. |
| `SL` | Construct geometry parallel to a picked line, arc or circle at a supplied offset. |
| `SP`, `ST` | Obtain a perpendicular or tangent point. The prompts depend on which ends and shapes are already supplied. |
| `SN` | Snap to the center of the picked arc or circle. |
| `SG` | Snap to the grid. |
| `GC` | Control snapping to points within components. |
| `SY` | Allow snaps to visible, noneditable layers. |
| `TO`, `QP` | Set the search tolerance and control quick picking when several nearby points qualify. |

### Trims

| Key | Action |
| --- | --- |
| `RM`, `XT` | Trim to a boundary or extend to a target. Pick the affected segment with attention to the retained side or end. |
| `FI`, `FR`, `AF` | Fillet two objects, set the radius, and switch automatic filleting using the current radius. |
| `CH`, `CA` | Chamfer a corner and set its distances. |
| `IT` | Trim an intersection of two sets of nearly parallel lines, such as X, T and L corners. Follow the choice of intersection cut. |
| `MT`, `MX` | Apply trim or extend to multiple objects. |
| `QP` | Change quick picking before choosing trim targets. |

### Constraints

| Key | Action |
| --- | --- |
| `OR`, `OA` | Control orthogonal input and the angle of the orthogonal axes. |
| `TK`, `SD` | Tracking aids point input. Show Distance measures a pair of points and can pass the result to a waiting numeric prompt. |
| `CF`, `CM` | Free the constrained cursor or set cursor movement for constrained positioning. |
| `GR`, `SG`, `GS`, `GO` | Show the grid, snap to it, set spacing and shift the grid origin. The 1.0 Grid and .5 Grid entries feed preset spacing values to `GS`. |
| `MO`, `MR`, `MB`, `BP` | Use the drawing origin, the last point or a temporary base point for manual offsets. `BP` sets the temporary base point. |

### Edits and Shortcuts

| Key | Action |
| --- | --- |
| `MP`, `BE` | Move a defining point. Bézier Edit moves paired controls to shape joined curves. |
| `MV`, `CO` | Move or duplicate a selection by a reference point and destination. |
| `MI`, `RC`, `RO`, `SZ` | Mirror-copy about a line, copy around an axis, rotate through an angle, or scale about a point. |
| `CG` | Change selected geometry's layer, line type, width and color. |
| `OB`, `SS` | Break an object or move all its construction points within a stretch window. |
| `ER`, `EL`, `UE` | Erase selected objects, erase the last object created, or recover the last erase operation. |
| `OO`, `UU` | Undo and redo supported actions. |
| `OC`, `WC` | Copy a picked object or the contents of a window. |
| `OE`, `WE` | Erase a picked object or the contents of a window. |
| `OM`, `WM`, `WS` | Move an object, move a window selection, or stretch the points inside a window. |
| `WR`, `DR` | Rotate a window selection or the entire drawing. |
| `WZ`, `DZ` | Scale a window selection or the entire drawing. |
| `OG`, `WG`, `DG` | Apply Change to an object, a window selection or the entire drawing. |
| `WI` | Mirror the objects in a window. This shortcut is documented in Help. |

### Text

| Key | Action |
| --- | --- |
| `TL`, `TA`, `TG`, `TE` | Place a line, append text, change text parameters, or edit a line's content. |
| `TP`, `TI`, `TD`, `TX` | Place, insert, delete or replace individual characters. |
| `WT`, `LA` | Draw a new character for a font using window selection, or import ASCII file contents as text lines. |
| `TS`, `MH` | Show text settings, or match parameters by picking an existing object. |
| `FS`, `TZ`, `TR`, `TC` | Direct access to font selection, text size, rotation and color. |

For a custom glyph, use a small drawing in the same scale as its neighbors. `WT` starts from the character code, a new or existing font name, the glyph's reference and font spacing points, and the window containing its geometry. Select the resulting font with `FS` and type a proof. Select a new font in `FS` or `TS` before drawing its first glyph. The supplied standalone `FILLFONT` turns suitable outline fonts into fillable fonts. Its own Help topic covers file selection and operation.

### Components and Attributes

| Key | Action |
| --- | --- |
| `CP`, `CC`, `CW` | Place a definition by name, define one from a selection, or define one using a window. |
| `CZ`, `CR`, `IP` | Set future component scale and rotation, or temporarily shift the insertion point during `CP`. |
| `CE`, `CN`, `CX` | Explode a placement, substitute a different definition at some or all placements, or remove a definition and all its placements. |
| `CI`, `GC`, `XY` | Place component geometry as individual objects, allow internal snaps, or choose the destination layer rule for exploding. |
| `SA C`, `LO C`, `CL`, `CD` | Save or load a component file, use the keyboard loading shortcut, or dump all component definitions to separate disk files. |
| `AC`, `AT`, `DE` | Define an attribute schema and defaults, attach it to a component, or detach a placed attribute. |
| `AE`, `AD`, `AS` | Edit a definition or a particular placement, choose display on/off/per placement, or configure placement prompts and appearance. |
| `LO T`, `SA T`, `XA` | Load or save an attribute definition, or export attached data. |

### Zooms

| Key | Action |
| --- | --- |
| `ZA`, `ZW`, `ZI`, `ZO`, `PA`, `ZP` | Fit the drawing, frame a window, zoom in, zoom out, pan, or return to the preceding magnification and position. |
| `VP`, `VS`, `AV` | Pick a multi-viewport layout, set viewport activation and layer scope, or select which view responds to commands. |
| `RD`, `BR`, `WD` | Redraw, redraw in reverse order, or refresh a selected window. |
| `ZL`, `ZM` | Fit the drawing limits or enter a zoom ratio. |
| `ZV`, `NV`, `NX` | Apply, define or delete a named view. |

### Dimensions

| Key | Action |
| --- | --- |
| `UD H LX`, `UD V LX`, `UD A LX`, `UD E` then angle and `LX` | Horizontal, vertical, aligned or specified-angle linear dimensions. `LX` uses the active direction until changed. |
| `UM`, `PF` | Choose single/partitioned/cumulative placement, and fixed or freely positioned offset. |
| `AX`, `RX`, `IX` | Angular, radial and diameter dimensions. |
| `LE`, `LL` | Place a leader and set its horizontal shoulder length. `LE` takes the arrow point, the bend, and a third point for the shoulder's direction. |
| `UV`, `UG` | Relocate dimension graphics or change dimension properties. `UG` can use one dimension as a template for a selection. |
| `US` | Dimension settings menu covering text, extensions, arrows, dimension line, modes, visibility, numeric display, layer and color. |
| `DT`, `XS`, `AR`, `AW` | Settings for dimension text, extensions and arrows. Arrow Switch changes whether the arrows sit inside or outside the extensions. |
| `DD`, `UL`, `UY` | Display controls for dimension parts, and the dimension layer command/menu setting. |

### Layers

| Key | Action |
| --- | --- |
| `AL`, `YC`, `YD`, `YN`, `YH` | Allow edits on all visible layers, select the current layer, show a layer, name a layer or hide a layer. |
| `YE`, `YR`, `YZ` | Erase, rotate or scale by layer. |
| `YG` | Use Change on a layer. Its objects can take a new layer, line type, width or color. |
| `UL` | Select the layer for new dimensions. |
| `YL`, `YS` | Load an existing drawing onto a single layer, or save objects by layer. |

### Hatch/Fill

| Key | Action |
| --- | --- |
| `WH`, `OH`, `FH`, `BH` | Hatch closed boundaries in a window, hatch selected boundary objects, find a boundary using fitted hatch, or give the boundary points yourself. |
| `HS`, `HN`, `HZ`, `HR`, `HC`, `DH` | Hatch Settings, and direct access to pattern name, scale, rotation, color and visibility. |
| `WF`, `OF`, `FF`, `BF` | The corresponding four ways to place a solid fill. |
| `FC`, `DF` | Set fill color or toggle fill display and plotting. |
| `PU` | Finish a free hatch or fill boundary. The dashed divider in the supplied menu binds this command. |

### Display

| Key | Action |
| --- | --- |
| `LC`, `LT`, `LW`, `LZ` | Current line color, type, width and type scale. |
| `CS`, `DK`, `CK`, `CU` | Color settings, display and cursor color, and cursor size. |
| `UN`, `DC`, `NF`, `DV` | Display units, coordinate readout, numeric formatting and decimal places. |
| `DI`, `RA` | Screen Display options and screen proportions for accurate view scaling. |
| `PR`, `PC`, `PS` | Show reference, construction and standard points. |
| `OD`, `RB`, `FA`, `HI` | Object outlines while dragging, live previews during point input, fast redraw, and selection highlighting. |

### Utilities

| Key | Action |
| --- | --- |
| `EX` | Break a compound object into its available constituent objects. |
| `ME`, `MD` | Measure distance, area or an angle. The shortcut measures distance. |
| `SF`, `OI` | Flip to the text screen, or view information about objects. The Utilities menu supplies the pick-and-finish sequence for an object. |
| `EF`, `SE`, `=` | Set the entity filter, work with a selection, or obtain a prompt value from an object using Like. |
| `LS`, `MH` | Set view limits, or match drawing parameters. |
| `SH`, `TV` | Run a DOS executable, or control fast display of text. |
| `DO` | Relocate the drawing origin, changing coordinates throughout the drawing. |
| `SB`, `BS`, `LB`, `MA`, `WB` | Save a whole drawing or selection as batch commands, execute a batch, assign a macro, or pause a batch. |
| `BI`, `SH BOM` | Create a bill of material from the drawing and start the separate report application. |
| `A`, `D`, `V` | At compatible prompts derive a two-point angle, distance or three-point angle for the waiting command. |
| `G1` | Show information about Generic CADD. |

The retail BOM utility uses its own text interface. Its File menu has Open, New, Close, Close All, Regenerate, Save, Save As, Import, Export, Print and Quit. Its row and column editing menus work on a tabular report, with layout files controlling its presentation. The shipped BOM and AutoConvert `.MSG` and menu files document their prompts. The shortcut inside CADD assumes the shell path leads to the utility.

### File, Menus and Convert

| Key | Action |
| --- | --- |
| `DP`, `DP 1 1`, `DP 1 2`, `DP 1 3`, `PL` | Open Output, preselect plotter/printer/PostScript from the menu, or select the items to plot. Configure device, port, page, view and pens in Output. |
| `EN`, `PD`, `DU` | Save the environment template, compact erased data, or unload unused definitions. |
| `SV`, `DN`, `DX` | Save a selection as a drawing, change the in-memory name or remove the current drawing from memory. |
| `LO`, `DL`, `SA`, `DS` | Open the load menu, load a drawing, open the save menu, or save a drawing. |
| `FP`, `P1`, `P2`, `P3` | File Paths or the individual drawing, component and font paths. |
| `QU`, `HE` | Quit and write environment settings, or open Help. Help is on the root menu. |
| `LV`, `VX LV`, `VX`, `VM`, `PG` | Load a video menu, remove the current menu and load a new one, remove the menu, show/hide it, or jump directly to a menu page. |
| `LD`, `DM`, `DA`, `AA`, `TM`, `RZ` | Load a digitizer menu, set its active areas, align a drawing, set the digitizer active area, and choose tracing mode and scale. |
| `LO A`, `LO X`, `SA X`, `XG` | AutoCAD DWG import, DXF import/export, and AutoConvert configuration. |
| `SH HP`, `LA` | Start the HP-GL-to-GCD converter or load an ASCII text file. |

The Help index also has a short list of historical two-character aliases. For commands that open a longer prompt, the active menu is the best source of available sub-options. A menu key described by Help may require a driver, optional utility or full edition.
