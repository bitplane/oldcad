# Using TopoCal 2.0.48 (Windows, 2005)

TopoCal is a Spanish-language surveying CAD program. Start with a table of measured points, connect the features you surveyed, and build an **MDT** (*modelo digital del terreno*) from their elevations. From that triangulated surface you can draw contours, cut profiles, and compare earthwork volumes. The 14 April 2005 build identifies its maker as TopoCal.

Drawing, opening and saving all need an activated copy. This guide follows the program's menus and dialogs and the publisher's reference, and small details may differ in your copy.

## Install and start

1. Extract the installer folder. Keep `setup.exe`, `SETUP.LST`, and `TopoCal.CAB` together. Run `setup.exe`, choose **Aceptar**, click the large computer icon, then choose **Continuar** at the program group prompt. The installer registers the Visual Basic 6 controls and TopoCal modules. Start TopoCal from its program group, or run `TopoCal.exe` in the installed directory.
2. In **Bienvenido al Proyecto TopoCal** the checkbox enables **Acepto**. Choose **Acepto** to proceed to **Acceso a TopoCal**. The activation dialog shows **El código de tu ordenador** in two boxes. Enter the publisher-issued **Clave de activación** for that installation and choose **Aceptar**. Closing the prompt without a key gives an activation error and exits, even if the drawing window is already visible. The publisher has a [contact page](https://www.topocal.com/contacto).
3. The program is from the time of Windows XP. The installer also runs in Wine with 32-bit support. For the Spanish decimal convention see **? → Configuración regional**. Compare a decimal coordinate in your source with the value in the point editor before importing a whole survey.

## Make a first terrain

The following points are an exercise you can type into a plain-text file. They describe a 30 by 24 rectangle with an off-centre high point. Use drawing coordinates in metres.

```text
1 100 200 10
2 130 200 12
3 130 224 11
4 100 224 14
5 113 212 19
```

1. Use **Archivo → Importar → Ascii**, choose your text file, then select spaces as the separator. Set the row layout to **N X Y Z** using the corresponding name or number field for the first column. The values 1–5 are survey labels. TopoCal also gives every point its own internal ordinal. Take a moment to check the preview before accepting.
2. Use **Ver → Zoom → Todo** or **F2**. Enable **Puntos** in the side panel and open **Puntos → Editor** to check five rows, especially the height 19 of the fifth point. For points typed one at a time use **Puntos → Teclear → dando XY [ZNC]** and enter coordinates first.
3. Choose **MDT → Triangular**. With all five points on an active layer, set a maximum side of about 45 m so the boundary edges are eligible. The expected surface is four triangles joining the four sides to the middle point. Enable **Mdt** in the side panel to inspect the mesh.
4. Enable **Curvas** and use **Ver → Propiedades → MDT** to set elevation intervals, for example 1 m for ordinary contours and 5 m for index contours. The unsmoothed contours follow the triangle faces. Use **Curvado → Suavizar** to make a smoothed presentation. Inspect both views, especially close to the high point.
5. Use **Archivo → Guardar como** to create a `.TOP` drawing. For checking, exit, restart, and open the file with **Archivo → Leer**. Make a separate **Dxf (3D)** export if you want to inspect the terrain faces in a generic CAD program.

To practise with more data, turn on **Ver → Barra Ptos Aleatorios** in an empty drawing. The bar can generate a specified count of points, build the MDT, and make contours. **Todo** runs the sequence together. Save your current survey first.

## Archivo — Open, save, and exchange drawings

| Command | Use |
| --- | --- |
| **Nuevo** (Ctrl+N) | Start a blank drawing. Answer the save prompt before discarding current work. |
| **Leer** (Ctrl+A) | Open a native `.TOP` drawing. Save current changes first. The file picker is **Abrir dibujo TopoCal**. |
| **Guardar** (Ctrl+G), **Guardar como** | Save to the current native file or choose a different name. Keep the TOP as the editable copy even when exporting to CAD. |
| **Importar → Dxf** (Ctrl+D) | Choose the file, then inspect the entity counts per layer and select which layers to import. Turn off redundant exported contours if you intend to rebuild the MDT from the survey. |
| **Importar → Ascii** (Ctrl+I) | Read one point per line. The installed filters include PUN, XYZ, DAT, TXT, CSV, PRN, and **Todos**. |
| **Importar → Puntos Topcal** | Read the old DOS Topcal point exchange files when you know their source. The ASCII option is for ordinary coordinate tables. |
| **Exportar → Dxf (2D)** (Ctrl+E), **Dxf (3D)** | Use 2D for a plan and 3D for heights and terrain faces. Use the export dialog to choose points, polylines, contours and triangles as appropriate. |
| **Excel** | Send the coordinate data to the spreadsheet integration. This is separate from the built-in Excel-style point grid. Use the built-in grid and its clipboard functions for a standalone installation. |
| **Abrir en** | Create selected entities and layers directly in an installed **AutoCAD 14**, **2000–2002**, or **2004–2005**. Choose dimensions and text height in the transfer dialog. For a standalone interchange file use DXF. |
| **Imprimir**, **Visor** | **Visor** shows DXF and DWG files and needs Autodesk Volo View. Use that viewer or export to another CAD program for plotting if print integration is unavailable. |
| **Salir** | Exit TopoCal. Confirm the save decision when prompted. |

In the ASCII preview choose the delimiter before mapping fields. You can discard unwanted header rows in the preview without editing the source file. **N** denotes a point name or survey number, **X/Y/Z** the coordinates, and **C** the optional code. Match the source order explicitly, especially if a field book has northing before easting. Set the decimal comma and thousands options according to the incoming file. Choose the append option only when the new points should join the current drawing. Keep common layouts in the dialog's configurations. The importer also has a `.FOR` format-file dialog.

DXF import takes points, lines, polylines and triangle faces. Lines come in as two-vertex polylines, and vertices become points. A triangle face can become an MDT triangle. A layer listing may count blocks, text, arcs and circles even when those entities cannot be carried over. The layer dialog offers a choice of blocks or points. Check the geometry after import, and use a simple ASCII DXF if an interchange file from another CAD program fails.

DWG files go through the viewer or AutoCAD. To edit one in TopoCal, convert it to DXF first.

## Ver — Find the work and control what appears

- **Menú lateral** (Ctrl+C) opens the panel with **Capas**, **Principal**, and **Entidades**. A checked layer participates in display. **Principal** is the layer used for new objects. Click the object-category boxes to show points, polylines, the MDT, contours, text, and the grid. This lets you hide point labels temporarily while inspecting the mesh.
- **Zoom** offers **Redibuja** (keypad 5), **Amplia**, **Reduce**, **Todo** (F2), **Ventana**, and **Desplaza**. Window zoom takes opposite corners. Roll the wheel to zoom. Pan with the middle button or Ctrl and the left mouse button. The panel has arrow buttons and zoom controls.
- **Nº de Entidades** reports drawing counts. **Máximos y mínimos** reports XYZ ranges. Compare these with the field book when the drawing looks tiny, far away, or unnaturally flat.
- **Propiedades → Puntos** controls marker size and colour, including colour modes by elevation and by layer. Enable the individual labels for ordinal, name, code and height. The height controls choose a plotted size or a screen size, depending on the mode. Turn off attributes if you need uncluttered point locations.
- **Propiedades → MDT** controls mesh drawing and slope colouring. Triangle lines, slope-coloured fills, and both together are available. The dialog also controls contour interval, colour, and display of unsmoothed or smoothed contours.
- **Propiedades → Cuadrícula** controls interval, colour, lines, labels, and automatic spacing as you zoom. For a grid at a fixed distance turn off the automatic interval. The grid display and the status-bar snap are separate controls.
- **Barra Ptos Aleatorios** opens the point/MDT practice bar. **Color de fondo** changes the plan background. **Cursor** in the side panel shows the full-screen crosshair. **Prefijo** applies the coordinate display convention described under Puntos.

The bar at the bottom gives cursor XY and information about the nearby point or triangle. **Cercano** snaps selection to a nearby existing point. **Orto** constrains motion horizontally or vertically. **Reja** shows a reference grid and accepts an interval on double-click. **Forzar** snaps the cursor to grid positions. The right-click menu has **Cancelar**, **Repetir**, **Deshacer**, **Cercano**, **Editar cercano**, **Zoom desplaza**, and **Scroll automático**. The last option pans at a drawing-edge while you are working.

## Capas — Set visibility, style and the active layer

Use **Capas → Crea una capa** for a separate survey feature, comparison data, or annotation. Set **Principal** before creating points or polylines. For example, put the survey on one layer, breaklines on another, and 2D drafting marks on a third. Turn the drafting layer off before triangulation.

**Editor** (Ctrl+P) lets you set name, active status, colour and line type. The point, polyline and vertex counts help identify imported content. **Eliminar vacías** cleans up empty layers and retains the mandatory layer. **Agrupar iguales** joins equal names after confirmation. When merging, decide whether to retain individual polyline colours or use the destination layer colour.

## Puntos — Create and maintain the point table

A point has an internal ordinal, optional name and code, X, Y, Z, and a layer. Use the ordinal when asked for a TopoCal point number. Names or codes can repeat. A single point may be the vertex of several polylines and triangles. Editing it moves the connected geometry and changes the raw contours. Deleting it can remove dependent triangles and polyline vertices and renumber later points. Save before bulk operations.

| Command | Use |
| --- | --- |
| **Dibujar** | Pick a position on the drawing. The modes make planar points, ask for one fixed height, ask for an individual height at each click, or interpolate Z from the existing MDT. The last mode needs a position inside a retained triangle. |
| **Teclear → dando XY [ZNC]** | Enter X and Y, optionally Z, name and code. For exact points prefer keyboard entry or a table. |
| **Teclear → dando XY y Z del MDT** | Type X and Y and let the surface supply Z. A position outside the MDT has no interpolated elevation. |
| **Enfocar y editar** (F4), **Mover** | Find and centre a point for inspection or editing, or use the graphical move tool. Check its ordinal before confirming. |
| **Editor** (F3), **Editor Excel** | Edit the coordinate table or use the spreadsheet-style editor. Use copy and paste with tab-delimited data, check row/column order, and confirm the changes to the drawing. A point editor holds up to 32,000 points. |
| **Modificar Cotas** | Change a height on the drawing. It can work by point or polyline, or take heights from the MDT by point, layer, sequence or polyline. |
| **Repetidos** | Inspect coincident points before accepting a merge or deletion. A plan coincidence can conceal different elevations or survey codes. |
| **Eliminar** | Choose selected point, zero-height points, sequence, layer, or all points. The zero-height operation affects genuine zero elevations too. |
| **Prefijo XYZ** | Set coordinate prefixes for compact display. Keep the full coordinate origin when exchanging data so that another drawing will align. |
| **Radiación** | Calculate points from field observations. Enter the station coordinates and observation rows, including station, sight identifier, distance and angles. Set the angular and distance conventions, then use **Calcular** and inspect positions before moving them to the drawing. |

In **Radiación**, start from a known first station. Later stations can be observed in the same list, and a known first sight can give the backsight orientation. A station that can't be resolved is flagged, and may get zero coordinates. Check the station table and the horizontal/vertical angle units before using the results.

## Polilíneas — Survey features, paths and boundaries

Use **Dibujar** for graphical creation. The alternatives parallel point drawing at zero, fixed or variable height, or with height from the MDT. Turn on **Cercano** to reuse existing points. A toolbar appears during construction. It lets you enter absolute or relative XY with optional Z, enter azimuth and distance with optional relative Z, add a point sequence, remove the last vertex, set style, finish, close, or discard the line in progress. Closing needs at least three points. Use the explicit close control for outlines that will be used for area, terrain clipping or volume.

**Teclear → Por número**, **Por nombre**, and **Por código** build from existing points. Prefer ordinals when names or codes repeat. **Editar** shows the vertex sequence and allows changes. **Eliminar** offers the selected polyline, segment, vertex, layer, or all polylines. Use the vertex command when the survey point must still exist in the point table.

**Propiedades** reports the layer, colour mode, open/closed state, vertex count, perimeter and area where applicable. **Superficie** measures a closed outline. **Colores** switches between by-layer and individual colours. **Modificar vértices** can give vertices one height, move them to a layer, or derive heights from the MDT. A vertex shared with another object can change that object too. **Aligerar** thins out the vertices. Check the point count and shape afterwards.

**Autocroquis** builds polylines from point codes and can organise the results on layers. Use consistent field codes for each feature and check the order in which it joined points. Keep construction outlines separate from unrelated coded features when preparing the MDT.

## MDT — Triangulate, shape and inspect the terrain

- **Triangular** builds the mesh from points on active layers. It treats visible polylines as breaklines. Put ridges, ditches and other known changes of slope on active layers, and hide unrelated polylines such as utility alignments. Avoid crossing breaklines. At a crossing, the last line made wins. Set a maximum triangle side long enough to span the data and short enough to avoid bridging unmeasured areas.
- **Eliminar → Seleccionado** uses the face under the pointer. **Cercano** selects the nearest face. **Por vértice** clears all incident faces. **Por alineación** takes a line of selection across the faces. **Interiores a Pol.** and **Exteriores a Pol.** take a closed outline for a hole or boundary. **Todos** removes the mesh. Editing faces also affects contours in the affected area.
- **Permutar** takes a shared edge and exchanges it for the other diagonal of the two triangles. Use it when the alternate diagonal follows the observed landform better. **Crear** takes three point ordinals for a single triangle. The points must be distinct.
- **Insertar Polilínea → Existente** changes the mesh to accommodate a chosen breakline. **Crear** inserts one as it is drawn. **Propiedades triángulo** inspects a face. A long triangulation can offer **Abortar triangulación**.

Check the result in plan and in slope-colour mode. A huge triangle, a jump at a boundary, or contours bridging an unmeasured gap normally calls for a layer, breakline, or triangle edit. Use **Ver → Máximos y mínimos** to identify an outlier elevation.

## Curvado — Work with contour lines

The raw contours are intersections of horizontal planes with the triangles. Activate **Curvas** and select the raw or smoothed display mode. Set a positive vertical interval and distinguish **finas** (ordinary) from **maestras** (index lines). **Suavizar** calculates a separate presentation from the mesh. Recalculate it after terrain edits. **Eliminar** clears the calculated contour presentation.

Use **Propiedades curva** to select and inspect a contour. It shows elevation, vertex count, area/perimeter, colour, and conversion to a polyline. **Datos curva** lists its coordinates and measurements. Conversion is useful when downstream CAD needs editable linework. Use a separate layer so converted contours do not become accidental breaklines on the next triangulation. **Aligerar** reduces the contour vertices by distance and angle. Keep a native copy before converting or simplifying.

## Perfiles — Section views and chainage

| Command | What to pick and what to inspect |
| --- | --- |
| **Rápido** | Pick two ends across an existing MDT. The line cuts a straight section through the triangles. |
| **Aproximado** | Pick two ends for an approximate straight profile without a triangulated model. Use the MDT option when measured surface detail matters. |
| **Polilínea** | Select an existing polyline to obtain the elevations and cumulative distances of its vertices. The profile viewer lists ordinals, chainage (**PK**) and elevations. Its toolbar can export a profile to DXF or send it to AutoCAD. |
| **Transversales Polilínea** | Select the plan alignment. Set section spacing, width, origin or reference elevation, label height, and direction. You get a plan with chainage marks, a longitudinal profile, and a set of cross sections. Open the resulting views through the drawing selector. |
| **Transversales 2 MDT**, **Transversales y talud** | Cross sections of two surfaces, or with side slopes. Both ask for a polyline as the axis. |
| **Guitarra Longitudinal** | Adds the table of figures to a longitudinal profile. |

For a road or channel profile, verify the alignment direction and chainage before generating sections. The section settings can reverse an alignment. You can draw a grade line in the longitudinal view, and a design cross section from offsets and elevations. Keep the terrain trace and design geometry on separate layers.

## Herramientas — Measure, offset, translate and calculate

- **Distancia** (Ctrl+L) takes two points. Turn on **Cercano** for point-to-point measurement. Read the plan and sloped distances separately. The report also shows orientation in grads and degrees, slope, and XYZ differences.
- **Superficie polilínea** takes a closed outline. Inspect area, horizontal perimeter and geometric perimeter. **Volumen polilínea** needs an MDT and a closed boundary along triangle edges. Choose a comparison elevation. Compare the area by triangles with the outline area. A mismatch calls for integrating the boundary into the triangulation. Check whether the result dialog gives cut and fill separately before interpreting its total.
- **Eliminar interior polilínea** and **Recortar interior polilínea** use a closed outline to clear or trim geometry. They are separate from removing MDT triangles by boundary.
- **Consulta → Malla** samples an existing MDT on a spaced grid. Set the spacing in metres. Use a copy when you intend to retriangulate the sampled points.
- **Geometría → Paralelas** offsets a selected polyline. The prompt uses a negative distance to the left and positive to the right, relative to its direction. **Translaciones** moves points, a polyline, a polyline in Z, or the whole drawing. Check which vertex heights and connected geometry the operation changes.
- **Acuerdos circulares** is the circular alignment/fillet tool. It asks for a plan polyline under **Eje en planta**. **Resolución de un triángulo** is a separate calculation on the left toolbar.

## 3D and ?

**3D → Manual** opens the view for manually changing the orientation. **Automático** starts an automatically rotating view. Prepare a terrain with elevations and show the mesh first so there is something to inspect. Use the plan drawing for accurate editing and use the 3D view to check the slope and outline of the result.

The **?** menu has **Configuración regional**, **Calculadora**, **Registrarte**, **Ayuda en línea**, and **Acerca de TopoCal**. The regional settings helper specifies a decimal comma and a thousands point for Spanish-format input. The ASCII import preview lets you set separators for a particular file. **Calculadora** calls the Windows calculator. **Acerca de** gives the build number and system information. **Ayuda en línea** points to the publisher's web reference.

The top toolbars repeat the file, zoom, layer, terrain, drawing and measuring commands. The left toolbar repeats snap, properties, point editors, profile tools, radiación, the viewer and the 3D view. Use named commands in the menus when a small toolbar icon is ambiguous.

## More to read

- [The publisher's reference](https://www.topocal.com/manual/introduccion.htm), in Spanish
- [A walk through 2.0.48](https://www.topocal.com/descargas/Manual_Guatemala_2007.pdf), from Agriware, in Spanish
- [A worked study with profiles, volumes and field observations](https://ocw.unican.es/pluginfile.php/2527/course/section/2624/Manual_TopoCal.pdf), from the Universidad de Concepción, in Spanish
