# Using PolyWog 1.94 (Amiga, 1995)

[![A wire cloche for a seed bed](pictures/polywog.png)](https://youtu.be/0kqiKOjPWzY)

PolyWog is Ben Discoe's polygonal 3D editor for making polyhedra, geodesic forms and other meshes. You draw and select vertices, then join them into lines and faces. It can start a model from a regular solid or build one from a flat outline. The editor shows a wireframe. Front, Side and Top are orthographic views, and Fake3D adds an editable oblique view.

This guide is for the Amiga build of version 1.94. The command reference uses the bundled `wog194.guide`, `wog194.doc`, and the interface definitions in `wog_194.prf`. The bundled text predates some 1.94 commands. Where it and the running interface differ, use the names on the screen.

There's a [film of drawing a wire cloche for a seed bed](https://youtu.be/0kqiKOjPWzY) in it.

## Start PolyWog

Get [Polywog194.lha from Aminet](https://aminet.net/package/gfx/3d/Polywog194) and unpack it into a directory of its own. Keep `Polywog`, `wog_194.prf` and `wog.opt` together. Install `reqtools.library` in `LIBS:` if you lack it. It doesn't come with PolyWog. The [Amiga build of ReqTools 39.3](https://aminet.net/package/util/libs/ReqToolsLib) works. The original documentation says that Kickstart/AmigaOS 1.3 lacks the required GadTools support.

Double-click the Polywog icon, or change to its directory in an Amiga Shell and run `Polywog`. The documentation lists these Shell options.

| Option | Display |
| --- | --- |
| `-c` | Custom screen, the documented default |
| `-m` | Workbench screen |
| `-sm` | Medium-resolution custom screen |
| `-sp` | Use the Workbench palette |

With the supplied settings PolyWog opens on the Workbench screen. Use a tall Workbench screen such as 640 × 512 interlaced so that all of the left-hand tools fit. The window is resizable. There are no documented Workbench ToolTypes or ARexx commands. `wog194.guide` is the separate AmigaGuide manual. The Project menu has an in-program shortcut sheet.

## Find your way around

The main window has the toolbar on the left and the model on the right. The object list shows the current object's name and vertex and polygon counts. The Mlib Custom Console reports actions and errors. Click the title bar of the main window to bring its menus back after using the object list or console. Hold the right mouse button over the Workbench menu bar and release it on a command.

The toolbar buttons with radio marks set a lasting mouse mode. After using a tool such as Add Vertex, switch modes before you click the drawing again. The main window edits the current object. Select another by clicking its row in the object list or pressing `n` in the drawing window.

| Object list control | Use |
| --- | --- |
| **New** | Append an empty object. Click its row to switch to it. |
| **Delete** | Delete the current object. Save first if you want to keep it. |
| **Copy** | Make a copy of the current object as another object. Use Edit > Copy for an internal clipboard copy. |
| **Name** | Rename the current object. Delete the old text, type the name and press Return to commit it. |
| **Hide List** | Close the list. Reopen it with Options > Display Object List. |
| **Find** | Locate an object in the list. |
| **Down/Up buttons** | Move down or up the list. |

## Draw your first face

1. Choose **Top**, turn **Fake3D** off and leave **Grid** and **Snap** on. The visible and snap grids have separate spacing.
2. Choose **Vertex > Add** and click three distinct places. Each point starts at zero depth in the current view.
3. Choose **Create > Poly3** and click each of the three points in order around the boundary. The third click completes the face. For a four-sided face use **Poly4**. For a face with any number of sides use **Poly** and finish by clicking the first vertex again.
4. Switch to **Vertex > Select** before working on the face. Use **Area > Select** and drag a box around it to select all three vertices. Commands generally act on vertices and on the faces or lines defined by the current selection rule.
5. Use **Project > Save to NFF**. In the file requester, type the name, including `.nff`, and confirm with **OK**. You can include an Amiga volume and directory in the filename, such as `Work:Models/triangle.nff`.

The winding is the order in which you click the vertices. It determines which way the face normal points. Use a consistent winding when making a closed object. A loose line is a separate item with two vertex indices. The edge of a face already belongs to the face.

## Toolbar reference

| Group and control | Action |
| --- | --- |
| **Vertex > Add** | Click to make a vertex at the current planar position. |
| **Vertex > Delete** | Click a vertex to remove it. Destroy its faces or lines first if they still use it. |
| **Vertex > Select** | Click to toggle a vertex. Double-click a vertex to select its connected geometry. |
| **Vertex > Move** | Drag one vertex. Its connected faces and lines follow. |
| **Create > Poly**, **Poly3**, **Poly4**, **Line** | Pick existing vertices. Close Poly at the first vertex. Poly3, Poly4 and Line finish after three, four and two points respectively. |
| **Destroy > Poly**, **Poly3**, **Poly4**, **Line** | Pick the existing face or line by its vertices, using the same sequence as Create. The vertices stay available for reuse. |
| **Selection > Stretch**, **Scale** | Drag to size the selected geometry about its centre. Stretch changes the two visible dimensions independently. Scale applies one factor to all three. |
| **Selection > Move** | Drag the selection in the current plane. Hold Shift to snap the drag's start and end to nearby vertices. |
| **Selection > Rotate** | Press at the pivot, drag to set the angle and release to apply it in the current plane. More Options sets the angular increment. |
| **Selection > Set Color** | Apply the current polygon colour to the selected faces. **Require all verts** affects which faces qualify. |
| **Area > Select**, **Deselect** | Drag a rectangle to select or deselect visible vertices. Hold Shift when selecting to add to the existing selection. |
| **Area > Zoom Into** | Drag a rectangle around the area to fit in the drawing pane. |
| **Misc > Zoom** | Left-click to zoom in towards the pointer. Right-click to zoom out from it. |
| **Misc > Glue** | Click near a vertex to merge it with its nearest neighbour. Inspect the result when nearby surfaces are close together. |
| **Misc > Ref. Line** | Drag either end of the measuring line. Double-click by a vertex to attach an end. Read its 3D length at the upper right. Use Options > Reference Line to display it. |
| **View > Front**, **Side**, **Top**, **Fake3D** | Choose the working plane. Fake3D adds an oblique depth offset to the selected view. Turn it off for accurate work in one plane. |
| **Undo**, **Redo** | Step through the current object's edit history. |
| **Grid**, **Snap** | Toggle the visible grid and cursor snapping independently. |
| **Color..**, **Bothsides** | Set the current polygon colour and choose whether newly created faces are two-sided. The Amiga colour requester can report a value different from the visible swatch. Choosing green in palette slot 5, for example, can save RGB (0, 0, 5) in the face. |

## Project menu and file formats

| Command | Use |
| --- | --- |
| **Load from NFF**, **Load from GEO (VScape)**, **Load from PLG (VR386)**, **Load from .3d (Slim)** | Choose the command matching the format. The file requester's pattern filters the directory. The loaded mesh enters the object list. GEO and Slim loads use the title `newobject`. |
| **Save to NFF**, **Save to GEO (VScape)**, **Save to PLG (VR386)**, **Save to .3d (Slim)** | Write the current object. Check the table below before choosing an interchange format. |
| **Save All to NFF** | Write the nonempty objects together in one Sense8 NFF file. |
| **Save to POV-Ray** | Export triangle statements for POV-Ray. Subdivide quadrilateral faces first. For other polygon sizes, make triangles before exporting. |
| **Clear** | Remove all geometry from the current object. |
| **Save defaults** | Write the current preferences to `wog.opt` for the next launch. |
| **About PolyWog...**, **Keyboard Shortcuts** | Show the version and credits or the in-program key reference. |
| **Quit** | Exit. Answer the warning if there are unsaved changes. |

| Format | What to expect in 1.94 |
| --- | --- |
| **Sense8 NFF** (`.nff`) | PolyWog writes the `nff` / `version 2.1` dialect with named meshes and indexed faces. The name NFF is also used by other unrelated file layouts. |
| **VideoScape GEO** (`.geo`) | PolyWog writes the text `3DG1` variant. It uses a limited palette. |
| **VR386 PLG** (`.plg`) | Text polygon list. Coordinates are written as whole numbers. |
| **Slim/ED3** (`.3d`) | Text with a `#simple 3D file` header, point and polygon counts, and decimal RGB face colours. |
| **POV-Ray** (`.pov`) | Export only. A cube with six quad faces produced a comment with no geometry. **Operations > Subdivide Quads** first gave twelve triangles. Add a camera and light in a separate POV-Ray scene to render the result. |

File exports carry the finished mesh. NFF, GEO, PLG and Slim keep the vertices of a loose line but drop the line itself. PolyWog opens all four again. NFF is the most complete choice for this build's editable polygon data because it preserves vertex normals, UV coordinates, two-sided faces and multiple named objects. An object with no faces, only loose points or lines, loses its points in NFF, and PolyWog refuses to load that file ("NFF file has a bogus viewpoint (error 2006)"). GEO, PLG and Slim keep the points and open again. An object with no points at all can't be saved: every save command answers "Problem saving: There was nothing in that file."

Save a copy before operations that change the mesh, especially if you need both the original faces and a triangulated export.

## Edit menu

| Command | Use |
| --- | --- |
| **Cut**, **Copy**, **Paste** | Move or copy selected geometry via PolyWog's own temporary Clipboard object. This clipboard is internal to PolyWog. |
| **Duplicate** | Copy the selection in place. Move the copy immediately if you want to see it separately. |
| **Erase** | Erase selected geometry. |
| **Detach Selection** | Separate the selection from adjoining geometry by duplicating shared vertices where necessary. |
| **Select All**, **Deselect All** | Set or clear the vertex selection. Esc clears a selection and selects all when the selection is empty. |
| **Select Connected** | Extend the selection through faces and lines connected to the selected vertices. |
| **Cut as a new object**, **Copy as a new object** | Put the selection in a new object. Cut removes it from the current object. Copy leaves the source geometry in place. |
| **Affect Verts Only** | Limit Duplicate and Erase to vertices. |
| **Affect Polys Only** | Limit Duplicate and Erase to polygons and lines. |
| **Require all verts** | With this checked, a face or line is selected when every vertex that defines it is selected. Turn it off to include elements touching any selected vertex. |

## View menu

| Command | Use |
| --- | --- |
| **Zoom All** | Fit visible geometry. |
| **Zoom In**, **Zoom Out** | Change magnification by 20 percent. The bare `z` and `Z` shortcuts zoom around the pointer. |
| **Zoom to Selection** | Fit the selected geometry. |
| **Zoom Reset** | Restore nominal one unit per pixel. |
| **VR386/VScape Axes**, **WorldToolKit Axes**, **AutoCAD Axes** | Choose the axis convention for the working views. Use **Display Axes** and **Display Coordinates** to see which plane and signs you are working with. Use **Flip/Swap XYZ** to transform mesh coordinates explicitly. The choice only changes the view: saved files are the same under all three. |
| **Show Only Selection** | Hide unselected geometry. |
| **Hide Selection** | Hide selected geometry. |
| **Show Everyting** | Show the hidden geometry again. The missing letter is on the menu. |
| **Hide Backfaces** | Hide faces turned away from the view. The bundled manual warns that it can behave unreliably. |
| **Set View Colors...** | Set the display colours for the background, vertices, polygons, lines, grid and crosshair. These are screen settings. Use the toolbar colour controls for a face's own colour. |

The arrow keys pan the drawing. Space redraws it.

## Polyhedra menu

Each constructor makes polygonal geometry centred on the origin. Start a new object first when you need a solid of its own. Use View > Zoom All to fit the result and Fake3D to check its depth.

| Command | Parameters |
| --- | --- |
| **Tetrahedron**, **Octahedron**, **Cube**, **Icosahedron**, **Dodecahedron**, **(rhombic)**, **Cuboctahedron** | Enter the dimension and choose Edge Length or Radius. The rhombic entry makes the rhombic dodecahedron. |
| **Globe** | Set its radius, latitude divisions (**phi**) and divisions around the axis (**theta**). |
| **Torus** | Set the large and small radii and the two division counts. Use a small radius below the large radius for an open ring. |
| **Cylinder**, **Cone** | Set radius, height and divisions around the axis. The cylinder-style requester offers end caps of triangles, a single polygon or no cap, and optional vertex normals. The end-cap choice is remembered from the last time. |
| **Box (xyz)** | Type separate width (X), height (Y) and depth (Z). |

The geometry fields in these and other dialogs accept keyboard input. Press Return to commit a value before leaving a field. On a regular-solid dialog Return can also accept the dialog. Check the status in the console and use Undo if the result is wrong.

In the requesters for the globe, torus, cylinder, cone and box, and in Frequency Tesselation, Return in the last field accepts the settings and closes the requester. Don't click OK after it: the click lands in the drawing and, in Vertex > Add mode, makes a stray point.

## Operations menu

| Command | Use |
| --- | --- |
| **Vertex at Center** | Add a point at the centre of the selection, or of the object when nothing is selected. Use it for midpoints and face centres. The centre rule is in More Options. |
| **Stellate...** | Turn faces into pyramids. Enter a magnitude, choose face-normal or radial direction, and choose whether to start at each polygon's centre or at the object's radius. |
| **Extrude...** | Extend selected faces by the magnitude. Choose linear, spherical or cylindrical direction and whether neighbouring faces get double, single or no shared walls. |
| **Frequency Tesselation...** | Divide triangles or quadrilaterals into a finer mesh. In 1.94 the requester accepts frequencies 2 through 7. Try it on an icosahedron, then use Normalize for a geodesic-like result. The manual says that projection after an odd-frequency subdivision is an approximation to subdivision along geodesic arcs. |
| **Flip/Swap XYZ...** | Reverse the sign of one axis or exchange two axes, about the origin or the object/selection centre. Acts on the object when there is no selection. |
| **Spin (Surface of Rev)...** | Rotate selected profile lines around the vertical axis to make a polygonal surface. Set the fraction of a revolution and number of steps, and choose the origin or a reference point. |
| **Bevel...** | Disabled. |
| **Autogenerate vertex norms** | Compute normals at vertices for smooth-shading consumers. Vertex normals are separate from each polygon's face normal. |
| **Normalize all vertices** | Move points radially to the mean distance from their centre. This reshapes the object to a sphere and is separate from calculating normals. |
| **Flatten** | Collapse depth in the current view. From Top, it sent every vertex of a centred cube to Y = 0 and kept the vertex indices and faces, including the collapsed faces. |
| **Spread edges** | Redistribute vertex positions while keeping the mesh connections. The faces stay the same. The release notes name the tool without explaining the algorithm. |
| **Object Center -> Origin** | Translate the object so its centre lies at (0, 0, 0). |
| **Set Clockwisdom of Polys** | Reorient polygon winding consistently. The manual says to use a convex object centred at the origin. |
| **Subdivide Quads** | Replace every quadrilateral with two triangles. This is useful before exporting to POV-Ray. |
| **Subdivide Nonplanar Polys** | Break nonplanar polygons into triangles. Planar n-gons may still need manual triangulation for POV-Ray. |
| **Merge Redundant Vertices...** | Weld near-coincident vertices using a distance tolerance. Choose whether degeneration is allowed. The requester recommends divide-and-conquer for large models. |
| **Remove Redundant Polys** | Remove repeated faces using the same vertices. |
| **Unfold**, **Generate Convex Hull** | Disabled. |
| **Statistics** | Inspect the current object's geometry. |
| **Create Dual as new object** | Make a new mesh by exchanging the roles of faces and vertices. Start with one closed, connected polyhedron. The dual of a cube is an octahedron. |

For a profile made from lines, add the profile vertices in the plane of a vertical view and join consecutive vertices with **Create > Line**. Keep the profile on one side of the vertical axis. Select those vertices, use **Spin**, and choose a full revolution and at least three steps. Check the result in Fake3D. This is the workflow described by the bundled manual.

For a quick geodesic model, create an **Icosahedron** with the default edge length of 100. Choose **Frequency Tesselation...** with frequency 2. It goes from 12 vertices and 20 triangles to 42 vertices and 80 triangles. Choose **Normalize all vertices** to round the subdivided shape, then **Zoom All** and **Fake3D** to inspect it.

## Options menu and defaults

| Command | Use |
| --- | --- |
| **Display Coordinates?** | Show the pointer's model coordinates. |
| **Display Crosshair?** | Show a tracking crosshair. Its colour is in View > Set View Colors. |
| **Display Axes?** | Show the working axes. |
| **Display Object List?** | Show the separate list window. |
| **Reference Line?** | Show or hide the measuring line. |
| **Undo Buffer Active?** | Enable the current object's undo buffer. A large operation can offer to turn it off or let you cancel. |
| **Grid On?**, **Snap cursor to Grid?** | Control the grid marks and the snapping independently. |
| **Display Poly Normals?**, **Display Vertex Normals?** | Show direction indicators for faces or vertices. Generate vertex normals first when there are none. The older bundled text dismisses these controls, but the 1.94 release notes and menus include vertex-normal support. |
| **Display Options...** | Set separate X and Y spacings for the visible and snap grids, choose dots or lines, set how much geometry is drawn during a drag, and set the normal indicator length and display depth. |
| **More Options...** | Set freehand or stepped rotation and scale, choose the centre of the extents or mean vertex position, indicate that the model is a polyhedron, and set whether new objects have undo. The byte and level limits for undo apply on restart. |

The shipped `wog.opt` uses visible-grid steps of 25, snap steps of 5, rotation steps of 5 degrees, and an undo buffer of 8,000 bytes with 100 levels. The program can retain many edits, within the configured buffer. **Save defaults** writes plain text to the program's working directory. Keep a copy of the original preferences if you experiment with the display.

## Keyboard reference

The Amiga-key shortcuts with letters next to the Amiga icon are distinct from bare letters. Bare letter case matters. Press the two keys in a sequence one after the other.

| Keys | Action |
| --- | --- |
| Right Amiga + `L`, `S`, `Q` | Load NFF, save NFF, quit |
| Right Amiga + `X`, `C`, `V`, `D` | Cut, copy, paste, duplicate |
| `v a`, `v d`, `v s`, `v m` | Add, delete, select or move a vertex |
| `p a` / `p d`, `3 a` / `3 d`, `4 a` / `4 d`, `l a` / `l d` | Create or destroy a general polygon, triangle, quadrilateral or line |
| `a s`, `a d`, `a z` | Area select, deselect or zoom |
| `m`, `r`, `E` | Selection Move, Rotate, Erase |
| `c`, `C` | Toggle coordinates, add vertex at centre |
| `f`, `s`, `t`, `F` | Front, Side, Top, toggle Fake3D |
| `g`, `G`, `x`, `R` | Toggle grid, snapping, crosshair, or reference line |
| `u`, `U` | Undo, redo |
| `A`, `j`, `z`, `Z` | Fit all, fit selection, zoom in or out |
| Esc, Space, arrows | Toggle between none and all selected, redraw, pan |
| `o`, `n`, `i`, `q`, `#` | Object list, next object, information, quit, spread edges |

The shortcut dialog is a better reference than the older text for `c`, `C`, `R` and `E`.
