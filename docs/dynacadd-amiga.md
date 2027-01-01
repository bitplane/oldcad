# Using DynaCADD 2.04 (Amiga, 1993)

[![A cradle for a cream can](pictures/dynacadd-amiga.png)](https://youtu.be/dLnAq_1Qs4Y)

DynaCADD is Ditek International’s drafting and 3D surface-modeling program. Its working unit is a **part** with one or more **drawing sheets**. A sheet can hold 2D drafting geometry and show the same 3D model from up to four directions. The German CRP–Koruk edition used here displays 2.04 and identifies itself as 2.04.04. Ditek’s reference credits David Fletcher with leading development and Julius Oklamcak with cross-platform development. [DynaCADD Reference Manual, credits](https://retro-commodore.eu/files/downloads/amigamanuals-xiik.net/Applications/DynaCADD%20Reference%20-%20Manual-ENG.pdf#page=2)

There's a [film of drawing a cradle for a cream can](https://youtu.be/dLnAq_1Qs4Y) in it.

## Installation and first start

Install to a writable Workbench disk. The four-disk package includes **InstallHD**. A manual installation can also combine the application directory from disk 1 with the fonts, drivers, utilities and tutorials from disk 2 and the help and configuration from disk 4. Keep the subdirectories together. Disk 3 carries alternate executables. The disk 1 executable was tested under Workbench and Kickstart 3.1 on an emulated A1200/68030 with a 68882 and 8 MiB fast RAM. The 3D tutorial stalled in one test with the plain A1200 preset.

Double-click **DynaCADD** in Workbench. For a Shell launch, use a larger stack from the installed application directory.

```text
Stack 60000
DynaCADD
```

The supplied **ReadMe!** specifies a stack of at least 30,000. It also advises using the AmigaDOS `Copy ... CLONE` option for manual updates, which preserves file attributes.

If **Auto-Start** appears, **AUTO** reopens the previous active part and sheet, **Nein** takes you to **Aktuelle Zeichnungsparameter**, and **Ausgang** returns to Workbench. From a running drawing, use **Setze → Zeichnung** to reach the same parameters.

### Open or create a part and drawing

1. In **Aktuelle Zeichnungsparameter** (Current Drawing Parameters), click **Teil laden** (Load Part). Open an existing `.PRT`, or navigate to a writable folder and type a new name in **Datei**.
2. Click **Zeichnung laden** (Load Drawing). Open the sheet’s `.DWG`, or enter a new sheet name. The picker starts in the folder belonging to the active part.
3. For a new sheet, choose drawing units, paper and scale. Click **OK** to enter the CAD screen.

In a file picker **Parent** goes up one level, **Laufwerk** lists volumes, **Sortieren** sorts the list, and **Abbruch** cancels. Type a bare filename in **Datei** once you have reached its folder. DynaCADD adds its native extensions. If you are prompted to replace the active part or sheet, save your work before changing files.

The installed 2D tutorial opens as `Parts/Tutor2D.PRT` and `Tutor2D/Tutor.DWG` inside `Parts`. The 3D tutorial uses the equivalent `Tutor3D` pair. Keep `Tutor.DPT` next to the sheet file. Both tutorial parts opened in the tested build.

### Paper, units and scale

The drawing-units buttons govern coordinate entry and display. They include inches, feet, yards and miles and mm, cm, m and km. **Zeichnungsformat** sets the physical sheet. Choose A–E, AA–AE or A4–A0, or enter **B** (width) and **H** (height). The starting metric sheet here was 29.7 × 21 cm. **Zeichnungsmaßstab** has a **Z** row for the drawing side and **A** for the actual side, each with a number and unit. Start with 1 cm to 1 cm for a centimetre practice drawing. The scale of an individual 3D view and the output scale in the print dialogs are separate controls.

## Work at the CAD screen

Hold the right mouse button over the title strip and release on a menu item. In the drawing area the right button finishes a chain, confirms a selection, or supplies a default when the prompt offers one. The keyboard equivalent in drawing commands is `;`. The first row of family icons is Insert, Curve, Dimension and Transform. The second is View, Create, Output and Inform. The stacked-sheets icon opens Layer. Watch the lower-left prompt for the next input. For example, **2-D-Position wählen** requests a location, and **2-D-Objekt wählen** requests an existing object.

The top-left buttons choose a command family. The three changing pads below them offer commands, command-specific options, and position or object-selection controls. Choose the family, choose a command, adjust its options, and supply the prompted objects or points. The **2D/3D** button changes which database you edit. Both databases can be shown together. In 3D, work in a defined view. Switching modes cancels the current command. The **UNDO** button backs out the last main operation after confirmation. **Delete** can remove the last item in a newly inserted chain, or back out items one at a time from a selection. Starting a different command leaves already committed geometry in place.

Enable **Tools → Hilfsmeldungen** to see the command token and short description as you move over the icons. Press the Amiga **Help** key for context help, scroll the window, then use **Esc** or its close box. The **Tab** key and the list icon **SHOWCOM** toggle **Kommandomitschrift**, where command history and measurement reports appear.

### Keyboard and exact coordinates

The German interface accepts English commands. Type each command word followed by **Space**, including the final word. For example, type `INSERT LINE `, with the trailing space. Full names are easiest to identify. The interpreter can also match the first command beginning with a short prefix. Keyboard and icon entry can be mixed in the same command.

When prompted for a position, press **Return** to get **Dateneingabe**, enter `x,y` or `x,y,z`, then press **Return** to place it. Positions are in the current drawing units and coordinate plane. A blank component leaves that component unchanged. Prefix an incremental entry with `i`, as in `i4,0`. For repeated placements, open the requester again for each point. The location pad also has **X**, **Y**, **Z** for absolute coordinates, **IX/IY/IZ** for increments, an angle and a polar distance. An axis button opens the calculator. Commit the requested value with Return and use the comma button or comma key to submit the point. Arithmetic in the calculator proceeds in input order. Use `=` to evaluate, **CLR** to clear the displayed value, **ACL** to reset the calculation and **CNL** to cancel. **M1–M4** store values and **R1–R4** recall them for the current session.

| Key | Action |
| --- | --- |
| F1 / `LOC` | Free position |
| F2 / `END` | Snap to an endpoint, including corners of filled objects and faces |
| F3 / `ORG` | Snap to a center or midpoint, according to the object |
| F4 / `INT` | Snap to an intersection |
| F5 / `BYDIG` | Select objects individually |
| F6 / `BYWIN` | Select objects inside two opposite window corners |
| F7 / `BYPWIN` | Select objects inside a polygonal window |
| F8 / `DZALL` | Fit the sheet |
| F9 / `DZWINDOW` | Zoom to a pair of opposite corners |
| F10 / `REPAINT` | Redraw the display |

The location pad also offers a point on an object and an offset position. Set an object filter if several entities overlap. For object selection, the bottom pad offers **ALL**, inside and outside windows, a view, a polygon, the last object, a layer, color, style, weight, connected objects and a filter. A selected object normally highlights. **Shift**-click it again to deselect it. Finish the set with the right button or `;` when the command asks. The manual’s keyboard chapter describes coordinate entry and the command interpreter. [DynaCADD Reference Manual, user interface](https://retro-commodore.eu/files/downloads/amigamanuals-xiik.net/Applications/DynaCADD%20Reference%20-%20Manual-ENG.pdf#page=170)

### A measured practice drawing

Make a fresh A4 centimetre drawing. Type `INSERT BOX ` and give the positions `4,5` and `20,14` using Return for each requester. This makes four separate lines. Type `INSERT CIRCLE ` and place the center at `8,9`, then give `10,9` for the rim. For a 2 cm radius without a rim point, choose `CIRRAD` under Circle, enter 2, and give the center. Save with **Datei → Teil sichern**.

Use **DIMENSION → Position bemaßen** (`DIMLOC`). Snap with **F2** to the two corners of the lower edge, press **F1**, then place the dimension line below the box. To inspect the actual geometry instead of adding a label, use **INFORM → MEASURE** and choose distance, or select both endpoints again with `INFORM MEASURE MEASDIST `. Read the result with Tab. An on-sheet dimension is a group of drawing objects, so check it again after editing the geometry it describes.

## Insert geometry

The names below are the tokens used in the command interpreter or the online help. Start with `INSERT` unless a different family is shown. For example, `LINE ORTHO` means type `INSERT LINE ORTHO `.

| Operation | Command and inputs |
| --- | --- |
| Points and connected lines | `POINT` places point objects. `LINE LINELOC` draws through successive points, with right-click to end. Each segment is a line object. |
| Constrained lines | `LINE ORTHO` restricts each new segment to a sheet or work-plane axis. `VERTICAL` and `HORIZONTAL` fix one direction. Angle and length options are on the line option pad. |
| Perpendicular and parallel | `LINE PERPEND` or `LINE PARALLEL`. Pick the reference line, then indicate the new line’s position and extent as prompted. |
| Tangents | `LINE TANTO` takes two conics. `TANPOINT` takes an outside point and a circle or arc. The side where you pick can choose between solutions. |
| Circle | `CIRCLE C2POINT` (default) takes center and rim. `CIRRAD` and `CIRDIA` take a number then center. `CIRCIRCUM` takes three points on the rim. `CBETWEEN` takes the endpoints of a diameter. The fixed-radius, two-rim-point option uses the radius and the order of the two picks. |
| Circular arc | `ARC ARC3POINTS` uses center, start and end direction. It sweeps counterclockwise. `ARCRAD` and `ARCDIA` supply a size first. `ARCCIRCUM` takes three points on the arc, `ABETWEEN` constructs between diameter endpoints, and `ARCRADLOC` takes a radius and two rim points. Start/end-angle overrides still require the prompted position picks. |
| Round a corner | `FILLET FILRAD` or `FILDIA` takes radius or diameter, then two lines. `CFILRAD` and `CFILDIA` are three-line corner rounds. Check the trim. On two lines that cross, `FILRAD` keeps the part of each line on the far side of the corner from your pick, so pick the ends you want cut off. |
| Ellipse or elliptic arc | `ELLIPSE` takes center, major-axis position and minor-axis position. `ELLARC` adds start and end directions. The option pad sets major/minor radii or diameters, rotation, and start/end angles for the arc. |
| Rectangle and regular polygon | `BOX` takes opposite corners. `POLYGON` takes center and a second point for size and rotation. The default polygon has six sides. Set sides, rotation, corner radius, corner-to-corner diameter or flat-to-flat width on its option pad. |
| Filled 2D polygon | `SOLID` takes three or four corner positions. Finish after three for a triangle. After a quadrilateral the last two points become the first two for the next filled panel. |
| 3D face | `FACE` takes three or four XYZ corners in 3D mode. Finish after the third for a triangle. After four you can continue a strip with two more corners. Keep each face planar for predictable display. |

### Splines

Use the curve palette or type `CURVE BSPLINE ` or `CURVE BEZIER `. Pick a sequence of control points and finish with the right button. Use **Tools → Kontrollpunkte** to show their control geometry and **Kurve schließen** before insertion when you want a closed curve. The curve pad also provides editing and conversion.

- **Convert** (`CURVE CONVERT TOBEZIER` or `TOBSPLINE`), which changes representation. Inspect the result, especially on curves with several spans.
- **Break** (`CURVE BREAK`), which splits at a control point. **Join** (`CURVE JOIN`) takes two curves and connects the selected ends.
- **Modify** (`CURVE MODCURVE`) with `MOVECP`, `DELETECP`, `INSCPB`, `INSCPA` and `REVERSE`. Pick the control point for moving, deletion or insertion before/after. Reverse changes traversal direction.
- DEF preserves the spline types. DXF interpolates them into polylines in this build.

### Hatching and fill

**INSERT → Fläche schraffieren** has plain lines (`SECTION`) and pattern strokes (`HATCH`). Assemble a closed boundary from connected edges, choose the hatch command, select the whole boundary and finish with the right button. Use the line hatch’s distance and angle controls for simple section lining. Use **Setze → Schraffurmuster** to choose a pattern, then the hatch option pad for X and Y scale and rotation. For a hole, include its closed boundary in the same selection. The help describes alternating filled and empty nested boundaries. A four-line rectangle and a rectangle with an internal circular hole worked in the Amiga build. A lone ellipse produced no hatch in an earlier run. Where selection fails, check for tiny endpoint gaps, the active mode, and layer visibility. The hatch is a group of strokes in the drawing. Use `CREATE RELEASE` if you need to modify the strokes individually.

## Text, dimensions and reusable drawing tools

For ordinary text select the **A** in the insert pad, then **Text an Position einfügen** (`INSERT TEXT TEXTLOC`). Type in **Texteditor**, accept, and pick the origin. Set the current vector font with `CREATE SELFONT`, or load a `.FNT` first with `CREATE LOADFONT`. The font deletion button removes a loaded definition from memory. Use the source font when opening a file with lettering. Native and DEF text records carry a font name.

The text modifiers set character width and height, rotation, slant, spacing, and left, center or right justification. `TEXT2ROT` places and rotates text along two positions. `TEXTDIGI` fits text using three positions, and `TEXTASSUM` takes attributes from existing text before you place the new text. The editor takes up to 800 characters according to help. **Return** starts a new line, **Ctrl+Return** accepts, and Backspace and Delete erase on either side of the cursor. For special characters use `%%c` (diameter), `%%d` (degree), `%%p` (plus/minus) or `%%nnn` with a three-digit character number. The current font must supply the glyph.

To alter lettering already on the sheet, use `TRANSFORM MODIFY EDITTEXT`. The same submenu has width, height, rotation, slant, font and character spacing. **Text-Ursprung & Rotation ändern** (`TXTORIENT`) relocates the origin and uses a second point to set direction.

### Dimension tools

Most linear dimension commands have an additional point for the dimension line offset. Where a dimension requires an object, pick the line or arc first. `DIMENSION` opens the dimension family.

| Token | Use |
| --- | --- |
| `DIMLOC`, `DIMLINE` | Aligned distance between two positions, or dimension along a picked line |
| `DIMHORI`, `DIMVERT` | Horizontal or vertical distance between positions |
| Horizontal/vertical line options | Dimension the horizontal or vertical component of a selected line |
| `DIMRAD`, `DIMDIA` | Radius or diameter of a circle or arc |
| `DIMHCHAIN`, `DIMVCHAIN` | Horizontal or vertical chain between successive features. With typed positions, give the features in order, then the position of the dimension line last, then right-click |
| `DIMHBASE`, `DIMVBASE` | Horizontal or vertical dimensions with a common starting point |
| `DIMCHCHAIN`, `DIMCVCHAIN` | Horizontal or vertical chain with constant placement |
| `DIMCLINE`, `DIMCCLINE` | Centerline on a selected object, or circular center marking from a center and selected objects |
| `DIMLEADER` | Enter text in the editor, accept with Ctrl+Return, give the arrow tip and the leader points, and finish with the right button |
| `DIMANGLE` | Pick two lines and place the angular dimension in the quadrant you want |

**Setze → Bemaßung** controls arrows, circles or ticks, inside/outside placement, filled or hollow heads, extension and dimension lines, text position and formatting, units/precision, and linear and angular tolerances. Tolerances can be shown as limits, deviations or a symmetrical allowance. Dimension text shares the current text size settings. Arrow length follows text height. Right-click after the last feature of a repeated dimension to end the run. If you need to edit only the text or one arrow, release the dimension group first. For a projected sheet dimension of a 3D object, dimension in 2D from the displayed view. For a dimension in model space, work in 3D with the appropriate construction plane.

### Figures, groups, pictures and macros

- **Figur erzeugen** (`CREATE DEFFIG`) saves selected geometry as a `.FIG`. Finish the selection, give a reference point, confirm it, then name the file in **Figures** or another writable folder. **S-Figur(en) einfügen** (`INSERT SUBFIG`) inserts a grouped copy at the picked reference. **P-Figur(en) einfügen** (`INSERT POLYFIG`) inserts the members as loose objects. The help lists `.FIG`, `.PRT` and `.DPT` as source types. Set rotation and individual X/Y/Z scale factors before placing. Negative factors mirror. **Tools → Abstammung** controls whether the figure keeps original layer and color or takes current attributes.
- **Gruppe** (`CREATE GROUP`) makes selected objects act together. **Gruppe auflösen** (`CREATE RELEASE`) restores separate objects. Typical grouped output includes dimensions, hatches and inserted subfigures.
- **Bilddefinition erzeugen** (`CREATE DEFIMAGE`) names the current drawing window. Recall it from **Bilder** to restore scroll and zoom. **Bilddefinition löschen** (`CREATE REMIMAGE`) frees a slot. There are 16 picture slots in the help.
- **Makro-Definition erzeugen** (`CREATE DEFMACRO`) opens the A–Z macro editor. Choose a letter, type the CAD command words including the final space, and confirm. **Ctrl** plus that letter runs it. The bundled help describes saving macros from the File menu. This build’s **Datei** menu has no macro file entries. `INFORM LIST LSTMACRO` lists definitions. The help says macros cannot call themselves and describes **BYALL** and **BYWIN** as the available automatic object-selection paths.
- **Seitenursprung** (`CREATE DEFORIGIN`) redefines the sheet’s 0,0. This changes the reference for drawing positions and output. Use GCP origin instead when you intend to change the 3D work reference.

## Transform existing geometry

Select **TRANSFORM** at the top left. For a command taking several objects, select the set, finish it and then enter reference positions. For instance, **Objekte kopieren** asks for a base point and destination. The difference between those points is the translation. Be aware of which side or end of each entity you pick, especially when trimming. The persistent **Transform:KOPIE** switch at the top makes supported rotations, mirrors, scales and other transforms leave a copy. The dedicated move/copy/multiple-copy translation choices have their own behavior.

| Tool | How to use it |
| --- | --- |
| Delete | Select objects and confirm. The delete icon is in the transform pad. |
| Trim | `TRIMONE` takes an object and the target position. `TRIMCORNR` trims both selected lines/arcs to their intersection. `TRIMINTOF` trims only the first to the intersection with the second. `TRIMMULTI` uses a set and a target. `TRIMINC` trims by an entered increment and `TRIMDIST` to an entered total length. |
| Divide | `DIVIDE DIVLOC` takes a line or arc and a position on it. `DIVNDIV` takes a piece count and the object. `EQUIDIST` adds equally spaced point objects along a connected path. |
| Translate | In the **TRANSLATE** pad choose **Verschieben**, **Kopieren** or **Mehrfach Kopieren**. Select, confirm, then pick source and destination. Multiple copy keeps the original selection for further placements. The 3D face option can bridge between copied profiles. |
| Rotate and mirror | `ROTATE` uses a center and the angle/copy count options. `MIRROR` takes two points on the reflection axis. Apply them in the intended construction plane. |
| Stretch and scale | `STRETCH` moves the affected points by a from/to displacement. Use a selection window around only the ends to stretch. `SCALE` uses two reference positions to change size. Inspect the result about the chosen reference. |
| Align | `ALIGN` takes source origin and direction, then destination origin and direction. It translates and rotates the selected objects into the new alignment. |
| Modify | Under `MODIFY`, choose radius/diameter, position, style, layer or pen attributes. `CHARAD`, `CHALOC`, `CHALAYER` and `CHAPEN` are the main help tokens. Text changes are in the same pad. |
| Array | `ARRAY` takes X/Y spacing and counts and, in 3D, Z spacing and count. Select the source objects and confirm. |
| Offset and paths | `OFFSET THROUGH` copies a parallel curve or line through a point. `DISTANCE` takes a positive distance. Pick the object, confirm it, then pick on the desired side. `TRACEPATH` generates outlines around a connected path, `TRACEENDS` closes the ends, and `SOLIDPATH` fills its entered total width in 2D. |
| Visibility | `MASK` hides selected objects of the current mode, `UNMASK` restores them. **EDITVIEW HIDE/SEEK** controls visibility in one view, and layer visibility is a separate control. |
| 3D to sheet geometry | `BURNVIEW` copies selected model projections from the chosen view into the 2D database. The 3D originals remain available for other views. |

## Layers, pens and reports

DynaCADD provides 256 numbered layers, 0–255. **Setze → Layer** shows the layer name, status, active flag, lock, color, width and style. Click a cell to edit it and use the right-side arrows to page. The active layer is shown above the sheet. The **EDITLAYER** pad has active layer, transparent layer, on/off, lock/unlock, rename and copy-to-layer. `SELLAYER` makes a layer active **and turns every other layer off**. `SELLAYERT` makes it active and leaves the others as they are. Text entry for layer sets accepts names, numbers and ranges such as `3-7,12`. A locked layer prevents edits and an off layer prevents viewing. Use the copy-to-layer tool to duplicate selected objects onto another layer, or **TRANSFORM → MODIFY → Objekt in andere Ebene** to reassign them.

Under **Setze → Stiftparameter**, pick the pen color, line style and width. **Stiftstil definieren** edits the dash pattern and name. The **EDITLAYER** pad’s color, style and weight by layer switches (`COLLAYER`, `COLSTYLE`, `COLWEIGHT`) make the corresponding properties follow the layer. Check these switches if changing the current pen has no visible effect on new geometry. **Programmfarben** and **Papierfarbe** control screen colors. A low-color Workbench mode may make several pen colors look similar.

**INFORM** includes **LIST**, **COUNT**, **VERIFY** and **MEASURE**. **LIST** has drawing settings, stored pictures, GCPs, view settings, used layers, extents and macros. **COUNT** reports entity counts by type. **VERIFY** describes picked entities and their geometry, layer, pen and group. **MEASURE** gives angle between lines, distance between positions, total length or perimeter and enclosed area. Select a closed chain for area and confirm. A 12 × 6 cm rectangle gave 72 square units. The result is in **Kommandomitschrift**, which can open automatically after a measurement. **Tools → Drucker-Echo** echoes these reports to a printer.

## Model in 3D

### Views and construction planes

A **view** is a window into the part’s 3D model, attached to a sheet. A **GCP** is a geometric construction plane, the coordinate frame for placing and transforming geometry. View direction and working GCP are separate choices. Start with **GCP → Oben** (Top) for XY work. The other preset frames are **Vorne** (Front), **Rechts** (Right), **Unten** (Bottom), **Hinten** (Back), **Links** (Left) and **Iso**. The `>>` marker identifies the current choice. In 3D, watch the coordinates and active view before entering a distance along Z.

1. In the **EDITVIEW** group pick **Ansicht erzeugen** (`DEFVIEW`).
2. Use **CVIEWGCP** for the direction and **CVIEWSCL** for the view scale. The default direction is Top and the default factor is 1.
3. Pick the position on the sheet where model coordinates 0,0 should appear, then two opposite corners of the window. Right-click after the origin to use the sheet bounds.
4. Switch to **3D** and enter the model positions in the view. A face at `2,2,0`, `6,2,0`, `4,5,0` followed by `;` makes a triangle, for example. Add a second view with an isometric direction to see the same geometry from another angle.

The **EDITVIEW** commands target a view by a pick in its window. **DELVIEW** removes its definition. **VIEWGCP** changes its direction, **ROTVIEW** sets X/Y/Z angles, **REVCLIP** changes the bounds, **REVORG** moves the displayed origin, **REVSCALE** changes its scale and **RESETVIEW** recalls its original settings. **DYNAMIC** has interactive rotation, zoom and scrolling. **VIEWZIN**, **VIEWZOUT**, **VIEWZEXT** and **SCRVIEW** zoom or pan the view alone. Use **VIEWZEXT** if the model escapes the frame. Turn **Tools → Ansicht-Clipping** on to hide portions outside the view border. `HIDE` and `SEEK` give individual view visibility.

Define a custom GCP with `CREATE DEFGCP`, give it a name, then choose three positions defining a plane (`GCPPLANE`), two defining a Z-axis normal (`GCPNORMAL`), an existing view (`GCPVIEW`), or an arc’s plane (`GCPARC`). Select the named frame from the **GCP** menu. `CREATE TRANGCP` moves the working origin. `CREATE REMGCP` removes a custom definition.

### Build faces from profiles

Use explicit **FACE** polygons for small flat panels. For repeated surfaces, draw a profile in **3D** and choose an appropriate **TRANSFORM** command.

| Command | Use |
| --- | --- |
| `PROJECT` | Extrude along the active GCP’s Z-axis. Set **PROJDEPTH** and optionally **PROJSCALE**. Turn **PROJFACES** on for connecting faces. Select the profile and confirm. |
| `REVOLVE` | Set rotation angle and number of copies. Select the profile, confirm, then give two points of the rotation axis. The mesh setting controls subdivisions. A face switch makes panels between positions. |
| `SWEEP` | Select and confirm the profile first. Then select the path as a connected chain. Set its subdivisions and the face switch if you want panels along it. |
| **TRANSLATE → Copy** | With the 3D face option, translation copies can build bridging faces. An ordinary move simply relocates the selection. |

For a simple test, make a 3D line chain through `1,1,0`, `5,1,0` and `5,4,0`. Finish the chain, then type `TRANSFORM PROJECT PROJDEPTH ` and enter 2. Type `PROJFACES `, select the two model lines and finish. The result is two vertical quadrilateral panels meeting at a corner, with the original and projected profile edges. A top view shows the L, while an isometric view shows the depth.

These commands build wire or faceted geometry. Check which mode is active, whether a face option is selected, and whether the vertices appear in more than one view.

**Verdeckte Linien entfernen** (`EDITVIEW HIDEFACE`) calculates visibility from faces in views selected under **Setze → Hidden Line**. **Zeige alle Objekte** includes the other drawn objects. **Ebenen zusammenfassen** suppresses shared seams of adjacent coplanar faces in the result. **Erstelle 2D-Objekte** instead creates visible edge segments on the active 2D layer, with solid style and width 1 according to **ReadMe!**. Enable **Abstammung** for face colors on those segments. Use ordinary redraw or recompute the view when you return to wireframe work.

## Title-strip menus and display controls

The menu captions below follow the German Amiga program. Use the Right Amiga key for the letter shortcuts shown in the menu. On emulators this key is often mapped to the right Windows or Command key. **ReadMe!** also describes Alt combinations. The screen switcher is at the right of the title strip. Right Amiga+N/M switched between the Workbench and CAD screens in testing.

### DynaCADD and Datei

| Menu item | Action |
| --- | --- |
| **DynaCADD → Information** | Release and system information. |
| **Teil sichern** | Save the part and active sheet. Right Amiga+S. Click **SPEICHERN** when asked to overwrite the working files. |
| **Teil sichern als** | Save a named copy. Reopen the copy to make it active. The original may still be the target of the next ordinary Save or Auto-Start. |
| **Einstellung sichern** | Make the current drawing settings the defaults for later new sheets. |
| **Zeichnung einfügen** | Merge drawing data into the current drawing. Prepare a spare destination and check the mode, layers and placement. |
| **Datei-Transfer** | Import or export an exchange file. Right Amiga+X. |
| **Löschen** | Clear the working database in memory. Undo cannot recover it. |
| **Wiederherstellen** | Read the last saved working files again. Unsaved geometry and settings are lost. |
| **Datenbank sortieren** | Compact the drawing database and reclaim space. Save first if you are working on an important original. |
| **Speicherstatus** | Check available drawing and system memory. |
| **Hintergrundausgabe** | Send an existing disk spool file to a port in the background. |
| **Ende** | Quit. Right Amiga+Q. Save first. |

### Setze

| Menu item | Action |
| --- | --- |
| **Zeichnung** | Choose part, sheet, drawing units, size and scale. Use the menu in preference to the printed shortcut if the emulator intercepts it. |
| **Bemaßung** | Set arrows, extension lines, tolerances and dimension labels. |
| **Koord./Gitter/Achsen** | Set coordinate display style and precision, grid spacing and major markings, and axis options. Turn the aids on and off in **Tools**. |
| **Stiftparameter** / **Stiftstil definieren** | Choose current pen, width and style, or define a named dash style. |
| **Layer** | Edit layer attributes and active/visible/locked status. |
| **Schraffurmuster** | Choose the pattern for a pattern hatch. |
| **Hidden Line** | Configure hidden-line processing and the affected view slots. |
| **Grundeinstellungen** | Serial and parallel defaults and the number of screen colors. |
| **Programmfarben** / **Papierfarbe** | Customize the application palette and sheet background. |

### Tools, Bilder and GCP

- **Rahmen**, **GCP** and **Ursprung** toggle the drawing outline, construction-plane display and origin marking. **Gitter** and **Achsen** toggle grid and axis aids. Check the grid when free picks keep landing on evenly spaced positions.
- **Kontrollpunkte** shows curve control points. **Koordinaten** shows coordinates. **Hilfsmeldungen** shows the icon token and its short help message.
- **Kurve schließen** applies to new curves. **Ansicht-Clipping** constrains model display to view rectangles. **Gummiband** toggles the moving preview as you position a point. **Fadenkreuz** switches between full and small crosshairs. **Text als Symbol** shows a simplified text indication for redraw work.
- **Drucker-Echo** sends reports to the printer. **Abstammung** controls inheritance when deriving objects, including figures and projection or hidden-line output.
- **Bilder** recalls named drawing windows. The **GCP** menu picks a working plane from the presets and your named definitions.

The sheet controls above the drawing include previous zoom (`DZLAST`), zoom in/out around a picked point (`DZIN`, `DZOUT`), fit sheet (`DZALL`), fit objects (`DZEXTENTS`), zoom a window (`DZWINDOW`), pan between two points (`SCROLL`) and center on a point (`CENTER`). End a repeated zoom or scroll command with the right button. **REPAINT** redraws from the current display geometry. **REGEN** recomputes drawing and views before redrawing. If the sheet edge has vanished after zooming, use F8 and check **Rahmen**. For additional command syntax press Help with the specific tool active.

## Keep parts and drawings together

A native part named `Bracket` has `Bracket.PRT` next to a `Bracket` directory. A sheet named `Sheet` has `Sheet.DWG` and `Sheet.DPT` inside that directory.

| File | Contents |
| --- | --- |
| `.PRT` | Part-level 3D geometry shared by its sheets |
| `.DWG` | Sheet settings and view definitions in DynaCADD’s format |
| `.DPT` | The 2D entities on that sheet |
| `.FIG` | Reusable source geometry with an insertion reference |
| `.FNT` | Vector font or hatch-pattern definitions |
| `.STY` | Line-style definitions |

Copy the entire part directory with the `.PRT`. Activating a `.PRT` alone can leave a 2D drawing empty. DynaCADD’s native `.DWG` extension is also used for a different file format by AutoCAD. To exchange with AutoCAD use **DXF**. The bundled 2.0-generation tutorial files and native 2.04 files were opened. For substantially older files, **ReadMe!** advises using the older program to export DEF before migrating. DEF 1.0 import was dropped.

## Bring in or send out a drawing

Open **Datei → Datei-Transfer**. The upper rows are **Import nach DynaCADD**, and the lower rows are **Export aus DynaCADD**. Start an import in a fresh part and sheet. Inspect the result before replacing any master files. Save the import as a native part if you intend to keep editing it.

- **DEF** imports a DynaCADD Exchange Format file. **DEF 3.0** exports the model, sheet, layers, views, and separate conics and spline types. Bundled **DEF300** documents the ASCII exchange. It says the importer recognizes DEF 2.0 and 3.0. DEF 3.0 was round-tripped in this build.
- **DXF 2D** transfers sheet geometry and **DXF 3D** transfers model geometry. Both write ASCII. If a mixed part is being transferred to another CAD package, export both files or use DEF for the combined drawing. The imported 3D file can be framed in a new view. The German **ReadMe!** describes AutoCAD Release 10 compatibility, including UCS/GCP mapping and interpolation of curves. The files from this build carry no `$ACADVER` field. DXF from newer generators may contain entity types and options that require conversion first.
- During DXF import choose **Dunkel** or **Hell** for background-dependent palette translation, or **KEINE** to preserve color indices. Inspect the layers, text, extents, and face geometry. An apparently empty import can be the wrong 2D/3D choice, or a view or layer problem.
- The five 3D surface exports are **Imagine** (`.OBJ`, IFF TDDD), **Sculpt** (`.scene`), **LightWave** (`.LWO`, LWOB), **VideoScape** (`.GEO`) and **Caligari** (`.sobj`). Use them for model faces. This build has export buttons for all five and disabled **IFF CADD** buttons in both directions. The Imagine extension denotes the Imagine format.

## Print, plot and write coordinates

Use the **OUTPUT** group, the plotter icon in the top-left bank. Each output dialog has independent scale and extent controls. **Zeich.** means sheet, **Ansicht** uses the displayed area or views, and **D-Bank** uses object extents. **Passung** fits the selection to paper. **Kein** uses actual size and **Zeich.** in the scale group uses the drawing scale. A plotter also offers **Fenster**, which asks for two window corners after you confirm the dialog, and **User** for a numeric scale factor. Check enabled pens and paper orientation if an output appears blank.

| Task | Procedure |
| --- | --- |
| Pen plot | `OUTPUT PLOTTER`. Use **Laden** and choose a `.PLT` driver from **Drivers**. Select paper, plot extents and scale, and check per-pen speed. Choose **Disk** and **PLOT** for a file. Amiga 2.04 writes device spool files as `.PFL`. The loaded driver controls the language, for example HP-GL, DMPL or Calcomp. The `GEM.PLT` driver writes a `.GEM` vector metafile. Mirroring and rotation are available. Use **Abfragen** only with a connected plotter that supports querying its limits. |
| Printer or bitmap | `OUTPUT PRINTER`. Load a `.PNT` driver and select extent, horizontal/vertical or tiled output, fit or scale, paper length and feed as appropriate. Select **Disk**, then **DRUCKE**. The supplied `ILBM072.PNT` produced a one-plane `.IFF` and `IMG072.PNT` produced a GEM `.IMG`. The 150 and 300 drivers provide higher resolutions. LaserJet and Epson drivers produced device-specific `.PFL` spool files. |
| PostScript or EPS | `OUTPUT POSTSCRPT`. Use **PS** or **EPS**, set page size and pens/width, and choose **Farbe** for color. Select **Disk**, then **DRUCKE**. Tested exports were `.PS` and `.EPS`. Ordinary PS begins directly with drawing commands in this build. EPS has a header and can record the drawing path in its title comment. |
| Background output | Make a device spool file with **Disk** first. In **Datei → Hintergrundausgabe**, select the port and priority, then the spool file. Use a driver compatible with the receiving device. |
| Coordinate list | Click **Punkte-Datei erzeugen** or type `OUTPUT POINTFILE `. Select existing **point objects** and finish the selection. Name the file when asked. The `.PTF` has one comma-separated X,Y pair per line for 2D, or XYZ for 3D according to help. |

**Setze → Grundeinstellungen** has the serial and parallel device name and unit, RTS/CTS and 9600/19200/38400 baud choices, a fast parallel toggle, and 4/8/16 screen colors. On the tested setup the defaults were `serial.device` and `parallel.device`, both unit 0, 9600 baud and four colors. Use **Sichern** where you want the selected configuration retained, or **OK** to accept the dialog. The disk output paths above were tested independently of physical printer and serial hardware.

## Supplied utilities and site setup

**FontEdit 1.18** opens on its own Amiga screen. **Datei → Font laden** opens a vector `.FNT`. **Zeichen auswählen** chooses the character by its code. The drawing area has guide lines for character metrics and control-point tools for editing strokes. Start with a copy of a font, edit a glyph’s lines or curves, then check baseline, ascent, descent, width and kerning before using **Font sichern als**. **Font Status** reports the loaded font. **Buffer laden** and **Buffer sichern** import or save editing buffers. **Edit** provides Undo, cut/copy/paste and switches for guides, control points and kerning. **Ansicht** sets zoom ×2/×4, previous zoom and full view. **Werkzeug** has the snap raster, grid and settings. Right Amiga+Q opens a save-or-exit choice.

Load your revised font in DynaCADD with **CREATE → Load Font**, then make it current with **Select Font**. **HATCH.FNT** defines hatch strokes. The Ditek reference distinguishes editable vector fonts from bundled Compugraphic fonts intended for loading into DynaCADD. [DynaCADD Reference Manual, chapter listing](https://retro-commodore.eu/files/downloads/amigamanuals-xiik.net/Applications/DynaCADD%20Reference%20-%20Manual-ENG.pdf#page=8)

**MakePlot 1.12** edits plotter definitions. Use **Laden** as a starting point or choose the device’s language from **HPGL**, **DMPL** and **CLCP**. Set the pen count and resolution, serial or parallel initialization string, pen commands, clipping, rotation, delimiter and ISO/ANSI bounds. Save under a new driver name with **Sichern**. Then select that driver with **OUTPUT PLOTTER → Laden** and inspect a disk plot before putting it on a physical port.

**SetupWork** is an AmigaDOS script for multi-user installations. The disk’s **Netzwerk** note describes assigning shared resources to `DynaCADD:` and each user’s writable area to `DynaWORK:`. The latter contains the user’s **Config**, **Parts**, **Figures** and **Transfer**. With a standalone installation, keep the corresponding writable directories with the application.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Program fails to start from Shell | Set the stack, launch from the installed directory and include the matching **Config** resources. A writable private copy of Workbench and the application lets it retain its setup. |
| Native sheet opens blank | Choose both the part and sheet. Check for the matching `.DPT`, turn on the necessary layers, and fit the sheet with F8. Model objects need a view. |
| New selections miss visible objects | Check 2D/3D, selection versus snap mode, layer locks/visibility, masks and the object filter. Use F5 to return to individual selection. |
| Position or model depth comes out wrong | Check the active GCP, view origin, entered coordinates, drawing units and grid. Switch to Top for basic XY drawing and enter Z explicitly in the 3D coordinate dialog. |
| An operation seems stuck | Read the prompt. Right-click confirms selection or ends repetition. Cancel a requester with **Abbruch**, or start a different CAD command. Redraw with F10 if graphic traces persist. |
| Hatch leaks or fails | Check endpoints, use a truly closed loop, and select every edge and each hole before confirming. |
| Text appears as boxes or disappears | Check **Text als Symbol**, the font in memory, pen color, and the object’s layer. |
| Edits appear under the wrong name | Reopen the copy after **Teil sichern als**, then check the active part and sheet before saving. |
| Prints are cut off | Check output extent, orientation, scale and pen selection. For a proof, choose **D-Bank** and **Passung**. |

The command reference uses the German on-disk **Help.HLP** and status messages, **ReadMe!**, **Netzwerk**, **DEF300**, and the [Ditek Reference Manual](https://retro-commodore.eu/files/downloads/amigamanuals-xiik.net/Applications/DynaCADD%20Reference%20-%20Manual-ENG.pdf). Menu names, native save/reopen, the tutorials, typed coordinate entry, the practice entity types, 2D area, hatch holes, views the FontEdit and MakePlot interfaces, and the stated transfers and disk outputs were observed on the Amiga build. Additional command variants, network installation, utility workflows and physical device behavior are documented from the supplied references.
