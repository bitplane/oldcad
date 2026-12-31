# Using Sailcut CAD 1.2.4 (Debian Linux i386, 2006)

[![The mainsail of a pond skiff](pictures/sailcut-cad.png)](https://youtu.be/oKBjipdOUek)

Sailcut CAD designs boat sails from dimensions, edge curves and a mould. It shows the assembled sail in three dimensions and opens its panels out into flat patterns for cutting. Robert Lainé devised the original Sailcut and the profile and panel algorithms. Jeremy Lainé developed the geometry library, graphics and file handling for this edition.

This guide covers the English interface of Debian package 1.2.4-1. The bundled Sailcut CAD Handbook and the source for 1.2.4 supply the meaning of the controls, construction rules and older-file guidance.

There's a [film of drawing the mainsail of a pond skiff](https://youtu.be/oKBjipdOUek) in it.

## Start the program

The Debian archive has `sailcut_1.2.4-1_i386.deb` and the companion `sailcut-doc_1.2.4-1_all.deb`. The first contains `/usr/bin/sailcut`, its language files and an X11 application icon. The second installs the illustrated Handbook in `/usr/share/doc/sailcut/html/`. You need Qt 4 Core, GUI, XML and OpenGL, plus X11, GL and GLU. Run `sailcut` for a new sail or `sailcut drawing.saildef` to open a definition. [Debian package archive](https://archive.debian.org/debian/pool/main/s/sailcut/)

On a 64-bit PC the i386 program runs with QEMU user mode, Debian's Qt 4.8.7 i386 libraries and matching 32-bit X11 and GL libraries. Set `LIBGL_ALWAYS_SOFTWARE=1` where the display has no hardware GL. If Sailcut crashes while drawing its first window, with `XSetWMProperties` in the backtrace, the cause is that it hands Qt 4 an argument count that doesn't stay in memory. A small preloaded library that replaces `QApplication`'s constructor and keeps the count in a static variable cures it. [Debian Qt 4 archive](https://archive.debian.org/debian/pool/main/q/qt4-x11/)

If the packages are merely unpacked, start Sailcut in a directory that has a sibling `doc` containing the Handbook's language directories, such as `../doc/en/index.html`. Put a `ts` directory containing the application's `.qm` translation files in the starting directory. The installed default paths are also searched.

## Find your way around

The first window starts with a complete, editable example design. **File → New** starts a fresh copy of those defaults. Change the design through **View → Dimensions** and **View → Mould**. Save the result with **File → Save As**. Save before using **New**, **Open** or **Quit**. This release can replace or close an edited definition without prompting to save it.

| Tab | What you see |
| --- | --- |
| **shaded view** | Surface and seams as filled alternating panels. This tab requires an OpenGL build and working GL. |
| **wireframe view** | The assembled sail as lines, with the seams and an optional panel-label overlay. The program draws a deck reference for mains and jibs in the main views. |
| **development** | Flattened patterns, moved apart for inspection. Blue is the finished or draw line and red is the cut line with allowances. |

The vertical slider changes elevation. The horizontal slider changes azimuth. The angle readouts update as you move them. Click a point in the drawing to centre it. Use the wheel, **Zoom in**, **Zoom out**, **Ctrl++** (also **Ctrl+=**) or **Ctrl+-** to change the scale. **Reset view** restores the fit and the original view. **Labeling** toggles the panel identifiers on the wireframe and development tabs. The development stays flat and has no rotation sliders.

## Enter the dimensions

Open **View → Dimensions** to get the **Sail definition** dialog. Enter lengths in millimetres, angles in degrees and depths and round positions in percent. Use a decimal point. The same dialog defines the rig, outline, cut and cloth.

### Rig geometry and identification

| Control | What to enter |
| --- | --- |
| **Main sail** | A sail attached at its luff to a mast. The head can be short for a triangular sail or broad for a gaff sail. |
| **Jib** | A sail on a stay. The fore-triangle and tack height determine the jib's luff direction and tack position. The dialog disables direct tack distance and rake entry for this type. |
| **Wing** | A paired kite or sail symmetric about the foot. Set the **Dihedral angle** between the two halves. Sailcut selects **Horizontal cut** for its wing layout and disables the other cuts and the gaff inputs. |
| **Boat length LOA** | Overall boat length for the deck reference. |
| **Distance tack to stem**, **Tack height** | Tack coordinates fore-and-aft from the stem and vertically from the deck reference. |
| **Fore triangle base J**, **Fore triangle hoist I** | Horizontal base and vertical hoist of the fore-triangle. Use consistent values for a main and jib that will be put together in the same rig. |
| **Mast / Luff rake** | The horizontal displacement along the luff, entered in millimetres. |
| **Sail ID** | A description of up to 40 characters, including spaces. This is saved inside the definition and used in exports. The filename is independent. |

### Outline and computed measurements

The four edges are **luff** (leading edge), **foot** (bottom), **leech** (trailing edge) and **gaff** (top edge). The corners are **tack** (luff and foot), **clew** (foot and leech), **head** (luff and gaff) and **peak** (gaff and leech).

- Enter **Luff length**, **Foot length**, **Leech length** and **Gaff length** as straight distances between the adjacent corners. The path along a curved edge can measure longer. A mainsail gaff of 5 mm produces a near-pointed head.
- **Gaff angle from luff** sets the included angle at the head. The usual upper limit is 90°. Limits also depend on sail type and length.
- **Luff round**, **Foot round**, **Leech round** and **Gaff round** set the greatest deviation of each edge from its straight chord. Positive adds cloth outside the chord and negative hollows the edge. The luff and leech **Round position** boxes place that maximum in percent along the edge from its lower end. The native file also has positions for foot and gaff, both 50% in a new sail.
- **Diagonal** and **Sail area** are calculated. **Compute** checks the inputs and opens a result box with tack, clew, head and peak XY, luff perpendicular (LP) and IRC widths at half, three-quarter and seven-eighths height. The area readout is in square metres.
- If an entry exceeds a limit, the dialog substitutes a value. Read it before confirming. Red identifies a high limit and low limits use magenta in this build. A leech of 3300 mm, for example, caps the cloth width at 1100 mm. Press **OK** after reviewing the corrected entries. **Cancel** discards changes made in this dialog.

### Lay out the panels

Changing the layout redistributes seams over the moulded sail. The Handbook describes six main and jib cuts.

| Layout | Seam direction and use |
| --- | --- |
| **Cross cut** | Across the sail, approximately perpendicular to the peak–clew line. A straightforward starting point. Check the last panel: whatever lies above the peak is left as one piece, which can be much wider than the cloth. With a 2000 mm luff, 2500 mm leech, 500 mm gaff and 100 mm cloth the last was 1402 mm wide. |
| **Twist foot** | A cross-cut variant whose lower seams turn to avoid crossing the foot. |
| **Horizontal cut** | Seams at horizontal levels, useful for inspecting or exporting chord sections. |
| **Vertical cut** | Seams run parallel to peak–clew. |
| **Mitre cut** | A join from the clew to the luff divides the sail into two regions. The two regions are cut with seams approximately perpendicular to the foot and leech respectively. |
| **Radial cut** | Tapered gores fan out. **Number of sections**, **Number of radial gores** and **Number of luff gores** control the main subdivisions, fan pieces and the strip of pieces near the luff. The Handbook's gores diagram identifies each region. Check resulting widths in the development. |

**Cloth width** sets the stock width. The program uses it together with allowances to calculate the panels for the non-radial cuts. **Seam width** is the extra material where adjacent panels join. **Leech hem** is the allowance at the trailing edge and **Other hems** applies to other exposed edges. All four values are in millimetres. A four-panel cross cut made with 1100 mm cloth produced five panels when the cloth width alone was reduced to 720 mm.

### Shape and mould

**Top depth**, **Mid depth** and **Foot depth** set maximum camber as a percentage of the chord at each control height. **Twist angle** rotates the upper part of the sail relative to the foot. **Sheeting angle** sets the sail's base angle to the boat centreline and is especially useful for comparing a main and jib in the rig window.

Open **View → Mould** for the profiles themselves. **Top profile**, **Middle profile** and **Bottom profile** each show the chord shape. The **Depth** spin boxes are another way of editing the depths in Dimensions. **Luff shape** and **Leech shape** alter the entry and exit of the chord. The displayed angles are relative to the chord. To interpret an angle relative to the boat, account for sheeting and the twist at that height. The number below **Depth**, such as `0.34 cord`, locates maximum camber 34% of chord back from the luff. The **Vertical repartition** slider places the middle control profile between 30% and 70% height and shows how depth varies over the height.

Use **Cancel** if you only want to look. **OK** uses the integer spin-box values even if you touched nothing. This can raise the bottom luff-shape coefficient from 0 to 1, or round the top leech-shape coefficient from 0.03 to 0.02. The widget offers luff shape 1–16, depth 1–20% and leech shape −4 to 14. Its leech display is 50 times the coefficient stored in the file.

The Handbook explains the design in terms of two curvature coefficients, a maximum depth and a chord. Sailcut blends the control profiles vertically, solves their endpoints on the rounded edges and twists each chord about its luff end. The edge rounds use paired parabolic segments, with their common point at the specified round position. The Handbook describes the foot as a circular arc. This build also offers bottom shape controls in Mould, so check their values when comparing files or versions. See the Handbook's surface-formulation chapter for the equations and its coordinate diagram.

## Assemble and inspect a rig

1. Save the sails first, then open **View → Rig**. Use **File → Add sail → sail definition** to calculate a shape from a `.saildef`, or **File → Add sail → 3D sail** to import the sampled panels from a `.sail3d` file.
2. Each imported sail gets a tab in the lower half. Select its tab. The **file** entry shows the source, and the **name** box can be edited. Enter offsets in **x**, **y**, **z** and click **Update**. The rig uses millimetres. X points aft, Y up and Z across the sail plane.
3. **Reload** rereads that sail's external source. This is useful after editing the definition in the main window. **Remove** deletes the selected rig entry. Use the rotation sliders, centred panning and zoom controls above the tabs to compare the shapes and the space between them.
4. Use the rig's **File → Save** or **Save As** to write a `.sailrig`. Its **Open** and **Open recent** commands load whole rigs. **New** clears the assembly. Use **Save As** after clearing a loaded rig to give its replacement a fresh filename. **Close** returns to the main window when it covers the main design.
5. A saved rig contains the last sampled panels and their offsets, along with the source filename for each entry. You can reopen a rig for viewing without the original sources. **Reload** needs its source file. A relative filename is resolved from the running program's working directory. The two file types can be mixed in one rig.

An exported flat XML cut also uses the `.sail3d` suffix and can be added by **3D sail**. Its panels lie in the same plane and have local origins, so they overlap in the Rig view. Use **development** on the definition to inspect Sailcut's spaced layout.

## Save, reopen and export

| File command | Result |
| --- | --- |
| **New** | Replace the current definition with the built-in starting design. |
| **Open**, **Open recent** | Read a `.saildef` or pick a recently accessed definition. The main Open dialog is for definitions. |
| **Save**, **Save As** | Write the editable `.saildef` as XML, including mould, cut and cloth parameters. Use **Save As** for a variant. |
| **Export 3D sail → to DXF** | ASCII DXF with 3D triangular faces arranged by panel. Open in a CAD viewer and use a 3D view to see the camber. |
| **Export 3D sail → to TXT sail** | A panel-by-panel list of four sampled side curves, with XYZ and label data. Interior faces can be obtained separately from the 3D DXF. |
| **Export 3D sail → to XML sail** | `.sail3d` with XYZ samples on each panel edge. Load through the Rig's **Add sail → 3D sail**. |
| **Export development → to Carlson plotter** | A `.sp4` panel file with a draw and cut circuit and a plotter label per panel. |
| **Export development → to DXF** | Blue finished and red cut polylines on numbered panel layers in the spaced arrangement shown on screen. This is convenient for full-size plotting in CAD. |
| **Export development → to Hand-plotting format** | A `.txt` file, still very close to the ordinary panel dump in 1.2.4. Use the printed development pages for tables of hand-plotting dimensions. |
| **Export development → to TXT sail** | A `.txt` panel dump with finished and cut sides. Each panel uses its own flat coordinates. |
| **Export development → to XML sail** | A `.sail3d` with the finished and cut sides in panel-local XY and Z at zero. |
| **Quit** | Close the main window. Save work before quitting. |

File dialogs add the expected suffix if needed. Give 3D and developed exports different basenames where they share an extension. DXF and TXT are output formats. Use Sailcut's definition again to edit the design. A CAD program or plot converter serves for opening the DXF, TXT or SP4 geometry.

Sailcut opens its own `.saildef`, `.sailrig` and XML panel exports again. The bundled Handbook says versions before 0.6.5 used `.xml` for definitions. Work on a copy renamed to `.saildef` and check or re-enter the old mould before saving.

## Print a data sheet, drawing or cutting pattern

Use the **File → Print** submenu. **data** prints the design parameters. **drawing** prints a complete projected sail with its seams. **development** prints one flattened panel per page, in landscape, with coordinate tables. The first two use portrait. Choose the printer or **Print to File (PDF)** or **Print to File (Postscript)** from the Qt print dialog. **Properties** opens the selected printer's paper settings. **Options** shows Qt's additional print controls. For file output enter **Output file** and press **Print**.

The whole sail and largest panel are fitted to a page. For patterns at exact size, export **development → to DXF** and print in CAD in millimetres at 1:1. On the printed development sheet, X and Y are measured from the lower left of the bounding box of the cut contour. The dX and dY columns are relative to the straight chord between the ends of the edge. Their origin is the edge's left endpoint and positive dY is to the left of that directed chord. Use the labels and diagram to match up readings.

## Language, preferences and help

**View → Language** switches among English, Français, Nederlands, Deutsch, Italiano, Norsk, Dansk, Portuguese and Russian. Available translations depend on the installed `.qm` files. **View → Patches** is visible and disabled in this version.

**Help → Sailcut CAD Handbook** opens the installed illustrated manual. If nothing opens, locate `html/en/index.html` in the documentation package and open it directly in a browser. That package also has French and Spanish Handbook pages. **Help → About Qt** identifies the toolkit and **Help → About Sailcut CAD** identifies the design program and its authors.

On Linux, `.sailcutrc` in the user's home directory is an XML preferences file. It holds language, recent sail and rig lists, and main, rig and help window sizes. Sailcut writes it at normal exit. Move it aside with Sailcut closed to reset preferences. Keep the definition and rig files for the drawing itself.
