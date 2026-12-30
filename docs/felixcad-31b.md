# Using FelixCAD 3.1b (Windows 95 / NT 4.0, 1997)

[![A water wheel](pictures/felixcad-31b.png)](https://youtu.be/vTCTQL1Jiv4)

FelixCAD 3.1b is a 2D/3D CAD program by FELIX Computer Aided Technologies GmbH of Berlin, with portions by FCAD Canada Software. Its own readme is dated 3 December 1997 and calls it "the first real AutoCAD alternative". If you know AutoCAD you will recognise the command line, the command names, layers, blocks (here called **parts**) and the built-in Lisp.

This page covers the program as installed from its evaluation setup. The programming side (Lisp, menu and dialog files) has its own manual beside it, `PGUIDE.PDF`.

There's a [film of drawing a water wheel](https://youtu.be/vTCTQL1Jiv4) in it.

## Install and start

- Run `SETUP.EXE` from the CD or cover-disc folder. Choose **Install Evaluation Version** (the other choices are a licensed install, which needs a CD key, and conversion of an evaluation to licensed). The default folder is `C:\FELIX31`. The program is `C:\FELIX31\FCAD_BIN\felix31.exe`.
- The evaluation is time-limited to 30 days with full functions. It saves and exports normally. At every start a box says how many days you have used ("You are using the program since 1 days with the 30-day evaluation period."); press OK. The window title is "FelixCAD - Evaluation Version".
- The manual describes an older "demo" mode that cannot save. That does not apply to this evaluation.
- System: Windows 95 or NT 4.0; Windows NT 3.51; Windows 3.1x with Win32s from the CD.
- **Today:** it runs in Wine 11 on Linux (`wine felix31.exe`, started from the `FCAD_BIN` folder).
  - **In Wine, many menu items stay greyed even with a drawing open** (the whole Draw menu; Save, Save As, Save All, Print and Close). Type the command name instead, or use the toolbar. Every command in this page is given by its typed name for that reason.
  - If the file dialogs in Wine are empty and OK does nothing, your Wine user profile lacks the usual folders (Desktop, Documents and so on); create them.

## The screen

- **Menu bar:** File, Edit, Draw, Modify, Detail, Dim, Parts, Options, View, Window, ?.
- **Toolbar** (top left): new, open, save, print and others, and below them cancel (Esc), undo and redo.
- **Command line** (top, in the middle): where you type commands and read prompts. The **T** button beside it, or the command `TSCREEN`, opens the larger **Command History / Lisp Interpreter** window with everything that was asked and answered. Keep it open while learning.
- **Option bar** (the row of buttons under the command line): the choices for the command that is running, for example Undo and Close during `LINE`. With no command running it offers PreSelect, Delete, ChangeProp, CopyProp, Pan, View, Planview, Identify, Distance and IntEndSnap.
- **Side bar** (left): check boxes Ortho, Snap, Grid (with a button that opens their settings), boxes for the current layer, linetype and colour, the layer manager button, and zoom and pan buttons (arrows pan; the others are Zoom Fit, Window, Back, In and Out).
- **Status line** (bottom): help text, `WCS` or `UCS`, and the cursor's X, Y, Z.
- Up to four drawings can be open, each with up to four views. A new drawing shows about 13.6 by 9 drawing units, with inch-style defaults. A red and green axis symbol sits at the lower left.

## Working with commands

- Type the name and press Enter. Answer each prompt with a click or by typing.
- **Enter** at an empty command line repeats the last command. So does the right mouse button, which stands for Enter everywhere. One Enter too many leaves you inside the command again: press **Esc**.
- **Esc** cancels (`*** Cancel ***`).
- A value in angle brackets, `<0.50>`, is taken by pressing Enter.
- Options appear on the option bar; you can also type them, usually the first letter (`C` close, `D` diameter, `R` radius, `W` width, `A` arc).
- **Transparent commands** run inside another command when typed with an apostrophe: `'ZOOMOUT`, `'PANLEFT`, `'DIST`.
- Middle button, or Ctrl + left button: a pop-up of object snaps during a command, or of common commands when idle.

### Giving points

| Kind | Type | Meaning |
|---|---|---|
| Absolute | `3,8` or `3,8,6` | X, Y (, Z); the decimal sign is a point |
| Relative | `@3,8` | from the last point |
| Polar | `7.5<45`, `@7.5<45` | distance and angle |
| Cylindrical / spherical | `10<60,5` / `10<60<45` | 3D forms |
| Filter | `x,10`, `15,y` | take the missing value from a picked point |
| From | `from`, base point, then `@3,3` | offset from a temporary point |

Angles are in degrees, counter-clockwise from the X axis, unless changed in `SETUP`.

Where a prompt asks you to pick an object, typing coordinates of a point **on** the object works like a click.

**Object snaps** for one point: type the abbreviation at the point prompt, then pick the object at `of object:`. `end` end point, `mid` midpoint, `cen` centre, `qua` quadrant, `int` intersection, `imp` implied intersection, `per` perpendicular, `tan` tangent, `nxt` nearest point on object, `ins` insertion point of text or part, `pnt` point object. The same are on the Snap palette (Options > Palette Tools). Running snaps are set in `SETTINGS`, tab Object Snap.

### Selecting objects

Modify commands ask `Select objects:`. Click objects, then press Enter to finish. A first corner on empty space starts a window. `ALL` takes everything, `L` the last drawn. The option bar offers WPolygon, CPolygon, Fence, Last, Previous and Remove; typed forms are `a`, `wp`, `cp`, `f`, `l`, `p`, `ad`, `re`, `w` (window: only what is wholly inside), `c` (crossing: also what the frame cuts) and `si` (single). Objects on frozen layers are never selected; locked ones cannot be changed.

## A first drawing

Type each line and press Enter. Where a line shows only "Enter", just press it.

1. `NEW`. In the "New File" dialog replace the proposed name `NONAME_0.FLX` with `FIRST` and press OK. Select the whole old name first: typing may simply add to it, giving `FIRSTNONAME_0.FLX`.
2. `RECTANGLE`, `1,1`, `9,6`.
3. `CIRCLE`, `5,3.5`, `1`.
4. A diagonal between two corners, using snaps: `LINE`, `end`, `1,1`, `end`, `9,6`, Enter.
5. Cut the diagonal inside the circle: `TRIM`, pick the circle (`6,3.5`), Enter, pick the line at `5,3.5`, then press Esc.
6. Dimension the width: `DIMHOR`, `1,1`, `9,1`, `5,0.4`, Enter to accept the measured text.
7. `TEXT`. Type `My first drawing` in the box, leave **Interactive** ticked, OK, then give `1,6.5` at `Insertion point:`.
8. `ZOOMFIT` shows everything; `ZOOMBACK` returns.
9. `SAVE`. Leave with File > Exit or Alt+F4. Next time, `OPEN` and choose `FIRST.FLX`.

## Files

| Command | Menu (File) | What it does |
|---|---|---|
| `NEW` | New... | Asks for name and folder first (default `NONAME_0.FLX`); warns before overwriting. |
| `OPEN` | Open... | Opens FLX, DWG (R2.5 to R14) and DXF. The dialog has a preview, Find... and "Open as read-only" (changes to such a drawing must be saved under another name). |
| `SAVE` | Save | Saves under the current name; the previous version becomes `NAME.BAK`. |
| `SAVEAS` | Save As... | "Files of type": **FLX 3.0, FLX 2.1, AutoCAD R12, R13 or R14 DWG, DXF**. |
| `SAVEALL` | Save All | Saves all open drawings. |
| `CLOSE` | Close (Ctrl+F4) | Asks "... changed and not yet saved! Save Drawing?" |
| `FILEMAN` | File Manager... | File manager and file information. |
| `DELFLK` | Delete File... | Deletes files, above all left-over lock files. |
| `SENDFLX`, `SENDALL` | Send | Mails the current or all open drawings. |
| `EXIT` | Exit (Alt+F4) | Leaves; unsaved drawings are offered for saving. |

- **Templates:** in "New File", tick Load Template and press Template Drawing to start from another drawing with its layers, styles and settings. `TEMPLATE` (File > Resource Manager) sets the default one.
- **Lock files:** an open drawing has a `NAME.FLK` beside it. After a crash, opening says `File ... locked on <date> by <user>!`. Delete that `.FLK` (`DELFLK` or Explorer).
- **Without dialogs:** `(setvar "FILEDIA" 0)` makes `NEW`, `OPEN` and `SAVEAS` ask `File name:` on the command line. The extension then chooses the format; `.DWG` gives R12, `.DXF` gives R12 DXF. `(setvar "FILEDIA" 1)` brings the dialogs back; check it after a restart or other work.
- Auto-save can be switched on in the configuration.

## Drawing (Draw menu)

New objects go on the current layer in the current colour and linetype.

| Command | Menu item | Prompts and options |
|---|---|---|
| `LINE` | Line | `From point:`, `To point:` ... Enter ends. Undo, Close. Also: Segments (separate lines), Append (continue a line or arc), TT (tangent to two circles or arcs). |
| `CIRCLE` | Circle | `Center point:`, `Radius <..>:`. Other ways on the option bar: `2P` (two points across the circle); `D` or `R` ask for the diameter or radius first, then the centre; 3P and Tangent (two objects and a radius). |
| `ARC` | Arc | Three points: `Start point:`, `Second point:`, `Endpoint:`. Also: SEnd (start, end, then radius, angle or direction), SCenter, CStart, CRadius (centre, radius, two angles), Append. |
| `NGON` | N-gon | `Number of sides <4>:`, `First corner of side:`, `Distance or second corner of side:`. Width. Also: Outside (centre and distance to corners), Inside (circle touching the sides). 3 to 1024 sides. |
| `RECTANGLE` | Rectangle | Two opposite corners. Width sets a line width. |
| `TRAPEZOID` | Trapezoid | `Insertion point:`, `Insertion angle <0>:`, `Diameter of first side:`, `Length:`, `Diameter of second side:`. Second diameter 0 gives a triangle. Enter at the last prompt asks for a taper ratio instead. |
| `ELLIPSE` | Ellipse | `Center point:`, `Primary radius:`, `Secondary radius:` (points). Endpoint option: both ends of an axis first. The result is a closed polyline. |
| `CHAIN` | Chain | Like `LINE` but one object. `C` closes. Width before the first point; TT. |
| `POLYLINE` | Polyline | `First point:`, `Next point:` ... `A` draws arcs (`Endpoint of arc:`), `W` sets `Start width <0.00>:` and `End width <..>:`, `C` closes. Halfwidth, Append, TT. |
| `PCONTOUR` | Polyline Contour | Makes a closed boundary polyline: select the boundary objects, Enter, then pick a point inside. Options choose the search direction: Next, +X, -X, +Y, -Y. |
| `2DFACE` | Filled Faces | Solid 3- or 4-corner faces. Give corners in a **zig-zag**: 1 and 2 on one edge, 3 and 4 in the same direction on the other. Going round the outline makes a bow tie. After the fourth it asks for a third and fourth again (a strip); Enter ends. Close makes a triangle. |
| `RING` | Rings | `Center point:` repeats. `D` sets inner and outer diameter; inner 0 gives a filled disc. Rings are wide polylines. |
| `POINT` | Construction Points | `Point:` repeats. Measure (points at a spacing) and Segments (divide into n parts). The symbol and size are in `SETTINGS`. |
| `3DFACE` | 3D Faces | Corners in order round the face; wireframe. Append, Invisible edge, Close. |
| `POLY3D` | 3D Polyline | Straight segments in space; Undo, Close. |
| `DRAWMODE` | Drawing Modes... | Linetype scale, fill on/off, attribute display, 3D edge display, arc segments, point symbol: the same as the `SETTINGS` tabs. |

Palette Draw puts these on a floating toolbox. There is also a `SKETCH` freehand command.

## Changing things (Modify menu)

Select, press Enter, then answer.

| Command | Prompts and behaviour |
|---|---|
| `MOVE` | `Basepoint:`, `Second point of displacement:`. Rel.Point gives an offset dX,dY,dZ. |
| `COPY` | `Basepoint:`, `Target point:`. Rel.Point. |
| `ROTATE` | `Basepoint:`, `Rotation angle:` (positive is counter-clockwise). Reference angle. |
| `SCALE` | `Basepoint:`, `Scale factor:`. Reference: old length, new length. |
| `FLIP` | Mirrors and **removes** the original: `First point of mirror axis:`, `Second point:`. |
| `MIRROR` | The same, **keeping** the original. Both offer Horizontal/Vertical axis through one point; note the manual uses "Horizontal" for an axis parallel to Y. Whether text is mirrored is set in `EDITPAR`. |
| `STRETCH` | Select with `C` (crossing window) or CPolygon: corners inside move, lines crossing the frame stretch. Then `Basepoint:`, `Second point of displacement:`. Displacem. takes dX,dY. |
| `ARRAY` | First choose the kind at `Individual>`: `I` copies to points you pick; `R` rectangular (`No. of columns:`, `No. of rows:`, distances); `N` circular, copies not turned; `C` circular, copies turned (`Center point:`, `Number of items:`, `Angle to fill <360>:`). Positive distances go right and up. |
| `OFFSET` | Pick the object first (line, circle, arc, 2D polyline), then `Offset through point:`; repeats. `D` (Distance) takes a number, then `Side to offset ?`. |
| `TRIM` | Pick cutting edges, Enter, then pick the pieces to remove; Esc ends. |
| `EXPAND` | Pick boundary edges, Enter, then pick the lines or arcs to extend, near the end that should grow. |
| `FILLET` | `Select first entity:`, `Second entity:`. `R` sets the radius (0 at first). `P` rounds every corner of a polyline. No_Trim keeps the old ends. |
| `CHAMFER` | `D` sets the first and second distance (the first is cut off the first line picked). `P` chamfers a whole polyline. No_Trim. |
| `INTERSECT` | Two lines are cut at their crossing; pick each on the part to **keep**. |
| `LENGTHEN` | Pick a line or arc near the end to change; it shows the current length. Drag (Dynamic), or Total, Percent, Relative. Angle for arcs. |
| `DELPARTIAL` | Pick the object, then two points: the piece between goes (on a circle, clockwise from first to second). "1 Point" just splits. |
| `REJOIN` | Joins two pieces of a line, or of an arc, back into one. |
| `CHANGE` | Select, Enter, `Modification point:`: a line's nearer end moves there; a circle or arc takes a new radius. For text, attribute definitions and parts it asks in turn for point, style, height, angle and text. |
| `EDITPAR` | Modify Parameters...: mirror text/hatch, default offset, trim mode, fillet radius, chamfer distances, highlighting, group selection. |

### Polylines (Modify > Edit Polyline)

| Command | Use |
|---|---|
| `POLYEDIT` | `Select a 2D polyline:`, `Select option:` Close (or Open), Join (lines, arcs, polylines meeting at an end), `W` width for the whole line, Back to undo. A line or arc can be turned into a polyline (Close, Join, Open, Back: manual). |
| `VTXEDIT` | Steps through vertices: Enter or Next, Previous, `M` move (`New position:`), Insert, Delete, Width of one segment. Esc ends. |
| `SPLINE` | Smooths a polyline into a B-spline: pick it (on the line), give `Number of segments for approximation (2 to 1024) <8>:`. The curve need not pass through the vertices. `SPLINE D` restores it. |
| `PCURVE` | Curve **through** the vertices: `Number of steps ... (0...6) <3>:`, `Tension (0.0 ... 1.0) <0.50>:`. `PCURVE D` restores. |
| `FILLET P`, `CHAMFER P` | All corners at once. |

`SPLINE` and `PCURVE` do not accept `L` for the last object: point at the polyline.

## Editing and information (Edit menu)

| Command | Use |
|---|---|
| `U` | Undo one step (repeat as wanted). Zoom, pan and settings are not undone. |
| `UNDO` | Asks `<Number>` of steps; anything else gives `* Input Error! *` until Esc. |
| `REDO` | Takes back the last undo (only directly after it). |
| `DELETE` (or `ERASE`) | Select, Enter. |
| `UNDELETE` | Brings back deleted objects. |
| `COPYSELECT` | `Insertion base point:`, select: copies to the clipboard, for another drawing. Use base 0,0 to keep positions. |
| `PASTE` | Insertion point (options Factor, Rotation), scale, angle. |
| `BMPOUT` | Window, View or Extents; width and height 10 to 2000 pixels; File or Clipboard. Writes a black-and-white BMP for a drawing in the default colour. |
| `WMFOUT` | Window, View or Extents; File or Clipboard (Windows metafile). In the file dialog of both, give paths with backslashes. |
| `PROPEDIT` | Modify Object Properties: layer, linetype, colour and thickness of the selected objects. |
| `COPYPROP` | Pick a reference object, then the objects that should get its layer, linetype and colour. |
| `PROPLAYER` | Moves objects to a layer chosen from a list. |
| `XPLODE` | Explode parts, polylines, hatches or dimensions into their pieces, after the dialog "Explode Complex Objects" (Parts, Polylines, Hatches, Dimensions, All Types; only Parts ticked at first). `EXPLODE` skips the dialog. |
| `EINFO` | Entity Information window for the selection (points, length, layer, colour, handle and so on), with Copy to Clipboard. |
| `TABLES` | Lists the drawing's layers, linetypes, fonts, parts, dimension styles, views, coordinate systems and settings. |
| `TABSERVICE` | Renames, deletes or purges table entries. |
| `ID` | `Point:` gives X, Y, Z. |
| `DIST` | Two points: distance, angle in and from the XY plane, delta X, Y, Z. |
| `AREA` | Pick corner points, Enter: `Area = ...`, `Length = ...` (length of the path given; repeat the first point to include the closing side). Object, AddArea, SubArea. Enter again ends. |

## Text and hatching (Detail menu)

**`TEXT`** opens a dialog: the text; insertion point X, Y, Z or **Interactive** (ticked); Height (0.20); Angle; Font (STANDARD); Insertion Reference TL TC TR CL CC CR **BL** BC BR UL UC UR; Align, Fit or Center. After OK you are asked for the `Insertion point:`. Keep Interactive ticked and type the point there; coordinates typed into the dialog's boxes may be ignored. Align takes two points and scales the text; Fit squeezes it between two points at the set height.

| Command | Use |
|---|---|
| `RTEXT` | `Select reference text:`, then type new text in its style and place it. |
| `TEXTEDIT` | Pick a text and change it in the text dialog. |
| `TCORRECT` | Select several texts or attribute definitions; change height, font and so on for all, with search and replace, or line by line. |
| `FONT` | Text styles: font file (`.FSH`), height (0 leaves it free), width factor, slant, backward, vertical, upside down. |
| `FCOMPILE` | Compiles a shape source into a font. |

A file `C:\FELIX31\CFG\FONTS.TAB`, section `[FONTTAB]`, lines `sourcefont=felixfont`, substitutes fonts when opening other programs' drawings.

**`HATCH`:** select the outline (click on its edge), Enter. Dialog "Cross Hatching": pattern file (default `APPLIC\FCAD.PAT`; Find), patterns such as ANSI31 to ANSI38, Angle, Factor (spacing), Pattern / Standard / Cross (your own parallel or crossed lines), Associative (follows the outline when stretched). Open outlines can be hatched too.
**`HPEDIT`** (Modify Hatching): pick an associative hatch, optionally add objects, and change it in the same dialog.

## Dimensions (Dim menu)

Each shows the measured value in `< >`; press Enter or type other text.

| Command | Prompts |
|---|---|
| `DIMHOR`, `DIMVER`, `DIMALI` | `First point:`, `Second point:`, `Position of dimension line:`, `Dimension text <2.00>:` |
| `DIMROT` | `Rotation angle<0>:` first, then as above. |
| `DIMCON`, `DIMBAS`, `DIMSER` | After a linear dimension: `<Continued>:`, `<Baseline>:` or `Serial dimension <Continued>:`; give the next point. Esc ends. Continuing and serial make chains; baseline measures all from the same start. |
| `DIMDIA`, `DIMRAD` | `Select arc or circle:`, `Dimension text:`, `Leader length:` |
| `DIMCENT` | `Select arc or circle:` draws a centre mark. |
| `DIMA3P` | `Identify vertex:`, `First point:`, `Second point:`, `Position of dimension arc:`, text in degrees. |
| `DIMA4P` | `Select line, polyline or arc:`, `Select line or polyline:`, `Position of dimension arc:`, text. |
| `DIMORD` | `Ordinate <X> :` (the point), `Leader length:` (end of leader), text. |
| `DIMTNEW` | `Dimension text <>:` type the new text, then select dimensions. |
| `DIMTMOVE` | `Select a dimension:`, `Text position:` |
| `DIMTROT` | `Rotation angle<0>:`, `Select dimension(s):` |
| `DIMTHOME` | Puts moved or turned text back: select dimensions. |
| `DIMOBL` | `Obliquing angle: <0>:` (e.g. 60), then select dimensions: the extension lines slant. |
| `DIMUPD` | Selected dimensions take the current settings. |
| `DIMTYPE` | The "Dimension Type" dialog, below. |

`DIMDRAW` (Detail > Dimensioning) and `DIMEDIT` (Modify Dimensions) offer the same as toolboxes.

**`DIMTYPE`** has a style name (`*UNNAMED` at first), a preview (Linear, Radial, Angular) and:
- **General Settings:** Scale 1, Linear Factor 1, Rounding 0.00, Dimension Layer, Zero Suppression (Feet, Inch, 0.0, .0, 0), Drag mode, Associative.
- **Lines and Arrows:** extension line distance 0.06 and extension 0.18, hide line 1 or 2; dimension line increment 0.38, interior lines; centre mark 0.09 (Lines); arrows Arrow, Circle, Slash or User block; size 0.18.
- **Dimension Text:** always inside / outside; horizontal inside and outside (both on); above or relative position; style BY_TSTYLE; height 0.18; factor; gap 0.09; Frame; prefix `<>` suffix.
- **Tolerance and Alternative:** variance or limits with positive and negative values; alternative units (factor 25.40, 2 decimals).

`DIMSAVE` and `DIMREST` store and recall named styles inside the drawing; put them in a template to reuse them.

## Parts and attributes (Parts menu)

A **part** is a block: several objects kept and inserted as one.

### Make and insert
- **`PARTDEF`** (Define Part): dialog with the name (up to 31 characters), existing parts, a preview, and what happens to the chosen objects: **Delete Defining Objects** (default), Maintain Objects, or Replace by Instance. Then `Insertion base point:`, `Select objects:`. Redefining a name updates all its inserts.
- **`INSERT`** (Insert Part): dialog with Part Name, External (a file: FLX, DWG or DXF) or Internal, insertion point (or Interactive), scale X Y Z, rotation, Default, Exploded. Scale and rotation go back to 1 and 0 each time.
- **`QINSERT`** (Quick Insert): `Part name <..>:`, `Insertion point:`, scale factors, `Rotation angle <0>:`. A leading `*` on the name inserts it exploded; a full path inserts a file.
- **`INSERTQ`** (Paste Internal Part 1:1): pick from a list with preview, give the point (options Factor, Rotation).
- **`MERGE`** (Merge External Part 1:1): the same for a part file. `PINSERT` loads a file's parts, layers and styles without placing it.
- **`PARTEXP`** (Write Part File): writes selected objects, an internal part or the whole drawing to an FLX, DWG or DXF file. "All" also purges unused layers, parts and styles. Selected objects are removed from the drawing (`UNDELETE` brings them back).
- Parts on layer 0 take the current layer when inserted; others keep their own.

### Part library
`LIBRARY` inserts from a catalogue with pictures. The first time, it asks for a library file (`.PLB`); `SETLIB` changes it. Supplied: `C:\FELIX31\PARTLIB\OFFICE.PLB` (office furniture and equipment, as "Office Library"), `PARTLIB\PARTLIB.PLB` and `DRAWING.PLB`. In the window choose an item and press **Insert** (Open opens the file, Information shows its data); set Scale Factor, Rotation Angle and **Explode** (ticked for the office library); Quick Mode shows pictures only. Then give the insertion point, `Scale factor <1>:` and `Rotation angle <0>:`.
`PLBSETUP` (Part Library Setup) makes and edits libraries: choose the drawing files of one folder, default scale and angle, title, buttons and information fields.

### Attributes
Attributes are texts that travel with a part (a number, a material).
1. **`ATTDEF`**: Name, Request (the question asked at insertion), Value (default); insertion point; height, angle, font, reference point; Align, Fit, Center; flags **Invisible**, **Constant** (no question), **Preselect**. The drawing shows the name.
2. Include the definition among the objects in `PARTDEF`.
3. `INSERT` the part: after the insertion point the window "Modify Attribute Values" lists each request and value.

| Command | Use |
|---|---|
| `ATTXEDIT` | `Select part:` then all its attribute values in one window. |
| `ATTEDIT` | `Select part:` then "Edit Single Attributes": value, position, height, font, angle, layer, colour; `<<<` and `>>>` step through them. |
| `ATTVALUE` | `Select attribute of part:` new value, with Move and Rotate boxes. |
| `ATTMOVE` | Pick the attribute, `Target point:`. |
| `ATTROT` | Pick the attribute, `New angle <0>:`. |
| `ATTDEDIT` | Changes an attribute definition. |
| `ATTEXP` | Exports attribute data: select objects, then in "Attribute Export" **Add...** the attributes (text or numeric, field width), optionally part properties, set the separators (`,` and `'`), the file (default `C:\FELIX31\CFG\ATTEXP.TXT`), Display or OK. A line looks like `'250'`. |

### Groups and external references
- **`GROUP`**: Create, Explode, Rename, Add, Remove, Selectable. Picking one member of a selectable group selects all; copies of groups get names like `*A1`. A group has no insertion point and editing one copy does not change others.
- **`XLINK`**: links another drawing without copying it in: Attach, Reload, Path, Bind (make it an ordinary part), Detach, Open, Insert. Its layers appear as `NAME|LAYER`; set `VISRETAIN` to 1 to keep their settings. `XINSERT` attaches directly.

## Layers, colours, linetypes, settings (Options menu)

**`LAYER`** (Layer Manager): the current layer, how many are used (up to 4096), fields for New, Rename, Current and Select, and per layer On/Off, Unlk/Lock, Thw/Frz, Linetype, Color; the list can be sorted alphabetically. To make one: type the name, press New, select its row, press Current, OK. A new layer is On, unlocked, thawed, CONTINUOUS, black. Layer 0 cannot be deleted or renamed; the current layer cannot be frozen.

| Command | Use |
|---|---|
| `SETLAYER` | Just choose the current layer. |
| `QLAYER` | Layer by picking an object: set current, or Off, Lock, Freeze, Unlock, On, Thaw. |
| `LINETYPE` | Loads linetypes: choose `APPLIC\INCH.LIN` or `MM.LIN`, then CENTERLINE, DOT, DASHED1, DASHED2, DASHDOT, DASH2DOT, BORDER. Load before use. |
| `SETLINETYPE`, `SETCOLOR` | Current linetype or colour for new objects (also the side bar boxes). |
| `(setvar "CELTYPE" "DASHDOT")`, `(setvar "CECOLOR" 1)` | The same by variable; `"BYLAYER"` and 256 mean "as the layer". |
| `THICKNESS` | Height in Z given to new lines, arcs, circles, 2D polylines and faces (0 off). |
| `TGRID`, `TSNAP`, `TORTHO` | Grid, snap grid and ortho on/off. They act on clicked points; typed points are not forced onto them. |
| `PRECPAR` | "Precision Helps": snap, grid, object snaps, ortho and cursor box sizes in one dialog. |
| `SETUP` | "Drawing Setup: Units": linear format (Decimal, Fractional, Architectural, Engineering, Scientific) and precision, angle units (degrees, deg/min/sec, grads, radians, surveyor), direction and angle 0. Saved with the drawing. |

**`SETTINGS`** has six tabs:
- **Object Snap:** OFF; Intersection, End Point, Mid Point, Point, Next on Entity, Center Point, Quadrant, Insertion Point, Tangent, Perpendicular; cursor snap box and select box in pixels (5).
- **Snap/Grid:** snap on, width and height (1.00), origin; grid on, factor of the snap spacing; ortho on. The grid covers the area between `LIMMIN` and `LIMMAX`.
- **Draw Modes:** linetype scale, Fill Solid Entities, arc segments (48; 8 to 1024), attribute display (as defined, all invisible, all), 3D face edges.
- **Construction Points:** 20 symbols; absolute size or percent of screen (5).
- **View Parameters:** zoom-in factor 0.5, zoom-out 2, pan 0.5; plan view follows UCS; show coordinate symbol.
- **Edit Parameters:** as `EDITPAR` above.

## Looking at the drawing (View menu)

| Command | Use |
|---|---|
| `ZOOMFIT`, `ZOOMBACK` | Everything; previous view. |
| `ZOOMWIN` | `First corner:`, `Second corner:` of the area to show. |
| `ZOOMIN`, `ZOOMOUT`, `ZOOMFAC` | In, out, or by a factor (above 1 enlarges; menu items 4.00 and 0.25). |
| `(ZOOMPAGE)` | Shows the printer's page size. |
| `PAN`, `PANUP`, `PANDOWN`, `PANLEFT`, `PANRIGHT` | Move the view. |
| `VIEW` | View Manager: New (current view or a window) with a name, Show, Delete. |
| `VIEWPAR` | The View Parameters tab. |
| `3DVIEW` | "View Direction": Phi and Theta sliders, buttons for top, bottom, sides and four isometric views, preview. |
| `SETVIEWDIR` | `Viewpoint (x,y,z):` e.g. `-1,-1,1`. |
| `PLANVIEW` | Back to looking straight down on the construction plane. |
| `REDRAW`, `REGEN`, `REGENALL` | Refresh the screen, or recalculate one or all views (Window menu). |

The View palettes give the isometric and side views and the hide and render commands as buttons.

### Coordinate systems (Options)
**`UCS`** asks `UCS origin <0,0,0>:`. Give a new origin, or an option: Control, World, Z-direction, 3point (origin, point on +X, point in +XY), View (parallel to the screen), Rotate (`R`, then `Rotation around X, Y, or Z axis?`, then the angle). `UCS` then `C` opens the manager: the list of named systems (WORLD always), New (names the current one), Current, Delete, Rename, Previous; changes count only on OK. `UCS` then `W` returns to World. `UCSFOLLOW` makes the view turn with the UCS. The status line shows `UCS` while one is active.

### Hidden lines and rendering
- **`HIDE`** makes a **new drawing** of the current 3D view with hidden lines removed. Dialog "Hidden Lines": target file (default `NONAME_0.FLX`), either no hidden lines, or put them on layer HIDE with the original's or that layer's colour and linetype. The new drawing opens. With several drawings already open it can answer "Unable to create another drawing!": close some.
- **`FHIDE`** hides lines on screen only, until the next redraw or zoom.
- **`RENDER`** shades to Screen, File or Clipboard. `RCONFIG` sets lights on/off, anti-aliasing (2 to 8 passes), smoothing, backface culling. `LIGHT` places distant, point or spot lights (on layer `RENDER_LIGHTS`, at most eight on), `LIGHTEDIT` changes them and the ambient light (20 %). `ARENDER` is animated rendering.
- **Raster images** (View > Raster): after loading `raster.dll`, scanned images in **RLC** format can be placed behind the drawing, moved, rotated, mirrored, clipped by a closed polyline and stretched to fit with four vectors, at most two at a time.

## Layout mode and printing

- **`TLMODE`** switches between the model and the layout (paper) sheet. The sheet starts empty.
- **`VIEWPORT`** (in layout): `First corner:`, `Opposite corner:` makes a window showing the whole model. Options New, ON, OFF, Layer (freeze layers in one viewport), PLayer, View (go inside to zoom, pan or turn it). Viewports are objects: move, stretch (keeps the scale), copy, delete. To print to scale, zoom inside with whole-number `ZOOMFAC` and afterwards only pan.
- A drawing saved in layout mode opens in layout mode, also as DXF or DWG.
- **`PSETUP`** chooses the Windows printer. Without one, `PRINT` says "No standard printer installed!".
- **`PRINT`**: choose View, Extent, Window or NView (a named view), then the dialog: paper and resolution, orientation, margins, **Fit to Margins** (on by default) and Centered, or else scale (drawing unit in mm or inch, e.g. 1 = 20), number of pages, Fill Polygons (off by default), Color/Width (a line width per colour, savable as a named set), rotation, offset and preview.

## Windows, help, customising

| Command | Use |
|---|---|
| `WOPEN` | Another view of the same drawing, with a standard direction. `QWOPEN` copies the current one. |
| `WCLOSE` | Closes the current view. |
| `WCASCADE`, `WTILE`, `WICONARR` | Arrange windows. |
| `?`, `TUTOR`, `ABOUT` | Help (`APPLIC\FCAD.HLP`), the tutorial, program information. |
| `CONFIG` | Desktop and device configuration. |
| `PALMAN`, `PALETTE`, `PALCLOSE` | Floating toolboxes (`APPLIC\*.MNP`), up to ten at once. |
| `MENU` | Loads another pull-down menu (`.MNU`). |
| `DLGEDIT`, `BMPEDIT`, `EDITOR`, `LISTFILE` | Dialog and menu editor, bitmap editor, Notepad, show a text file. |
| `LOADLISP`, `RUNMACRO` | Load a Lisp file; run a `.MCR` macro (samples in `APPLIC`). |
| `TABLET`, `TABCONFIG`, `DIGICONFIG`, `DIGION`, `DIGIOFF` | Digitising tablet. |

### Lisp
Anything in brackets typed at the command line is Lisp. `(getvar "FILEDIA")` reads a variable, `(load "C:/T/draw.lsp")` loads a file (forward slashes), and `(command "LINE" "1,1" "5,3" "")` runs a command, so drawings can be generated by script. Commands that have dialogs (`TEXT`, `HATCH`, `LAYER`, `INSERT`, `LINETYPE`) open them even from Lisp.

## Files and folders

| Path under `C:\FELIX31` | Contents |
|---|---|
| `FCAD_BIN` | `felix31.exe`; Lisp tools in `UTILS` |
| `APPLIC` | menu `FCAD31.MNU`, palettes `FC_*.MNP`, linetypes `*.LIN`, hatch patterns `*.PAT`, help, macros |
| `CFG` | settings, `FONTS.TAB`, attribute export |
| `FONTS` | `.FSH` fonts |
| `PARTLIB` | libraries (`.PLB`) and their part drawings |
| `MANUALS` | `FELIXCAD.PDF`, `PGUIDE.PDF` |
| `TUTOR`, `FDT_32` | tutorial, developer toolkit |
| the folder itself | sample drawings such as `HOUSE.FLX`, `MECH_1.FLX`, `3D-TRAFO.FLX` |

**Drawing formats.** `.FLX` is the native format; a FelixCAD 3.0-style file begins with the bytes `00 04` and the text `FCAD 97`. FLX files store full folder paths (their own, the font's, the hatch pattern file's). `.DWG`/`.DXF` written by `SAVEAS` can carry drawings to other programs; an R12 DXF begins with version `AC1009`, DWG files with `AC1009`, `AC1012` (R13) or `AC1014` (R14).

## Traps

- Menus greyed (seen in Wine): type the command.
- A stray Enter repeats the last command. Esc.
- `UNDO` wants a number; use `U`.
- `2DFACE` corners zig-zag.
- `ARRAY` asks for the kind (`R`, `N`, `C`, `I`) before anything else.
- `OFFSET` asks for the object before any distance.
- `FLIP` removes the original; `MIRROR` keeps it.
- "locked on ... by ..." after a crash: delete the `.FLK`.
- `FILEDIA` 0 stays in effect for file commands until set back to 1.
- Linetypes must be loaded before you can choose them.
- `HIDE` creates another drawing and needs a free window.
