# Using Pythagoras 10.21 (ADW Software, Spanish demo for Windows, 2004)

[![The contours of a washed-out bank](pictures/pythagoras-cad.png)](https://youtu.be/5KF-a1R_s_U)

Pythagoras is a surveying and civil-engineering CAD program: it brings in surveyed points, draws plans, computes traverses, resections and coordinate transformations, builds terrain models with contours and volumes, and cuts profiles and cross sections. It was made by ADW Software of Vosselaar, Belgium. This guide is for the Spanish demo, **V 10.21** (licence line `Codigo: DEMO VERSION`, program file dated 15 November 2004; installer `Pyt10Demo_ESP.exe`).

The demo installs **no help file and no manual**. Menu and button names are given exactly as they appear, spelling mistakes included, with the English meaning in brackets.

There's a [film of drawing netting for a washed-out bank](https://youtu.be/5KF-a1R_s_U) in it.

## What the demo cannot do

**Your drawing cannot be saved, exported or printed. Everything is lost when you close it, and there is no warning.**

| Item | State in the demo |
|---|---|
| `Archivos > Guardar` ^S (save), `Guardar como ...` (save as) | grey; ^S does nothing, with no message |
| `Archivos > Exportar` (export), every entry: `Lista de Coordenadas`, `DXF / DWG`, `Modelo de Terreno`, `Imagen`, `SHAPE`, `SICAD SQD`, `Lista de Objetos`, `Lista de Replanteo` | grey |
| `Archivos > Imprime...` ^P (print) | grey (with no Windows printer installed) |
| `Cargar Libreria de Macros`, `Manejador de Librerias de Macros`, `Editor de Macros` (macros) | grey |
| `Archivos > Importar > SICAD-SQD` | grey |
| `Archivos > Documentos Recientes` (recent files) | grey |
| Text editor: `Guardar`, `Guardar como`, `Imprimir` | grey |
| ^W (close) and ^Q (quit) | discard your work without asking |

**What it does write:** the results of a volume calculation, as a plain text file (`Calculos > Volumenes... > Calcular > Guardar Resultados`). See [Volumes](#volumes).

The program holds two demo messages: `Esta funcion NO esta soportada en la version DEMO.` (this function is not supported in the demo) and `El numero de lineas nuevas y puntos nuevos esta limitado en la version demo.` (the number of new lines and points is limited). The limit's size is not stated. Importing 25 points and drawing a handful of new lines and points stays within it.

Some entries are grey only until the drawing holds what they need:

| Entry | Needs |
|---|---|
| `Calculos > Modelo de Terreno...DTM`, `Fijar por Minimos Cuadrados` | points selected |
| `Remover triangulos en limites..`, `Curvas de Nivel...`, `Volumenes...`, `Vista-3D` | a terrain model |
| `Perfiles Longitudinales y Secciones Transversales`, `Intersecciones 3d GRAFICAS` | a line selected |
| Many `Formato` entries | objects of the matching kind selected (line style needs a line, and so on) |

## Running it today

The demo runs in Wine (version 11) on Linux.

1. Run `Pyt10Demo_ESP.exe`. It is a WinZip self-extractor: press `Setup`, then in the InstallShield wizard `Siguiente` (next) three times and `Finalizar`.
2. Start `C:\Program Files (x86)\Pythagoras\pythagoras.exe`.
3. With no printer set up, a box says `Pythagoras no puede imprimir. Si desa imprimir: Use el panel de control para seleccionar el impresor por defector.` (cannot print; choose a default printer in the Control Panel). Press OK.
4. Maximise the window.

The program's own text is Spanish; the file dialogs are Windows' own and follow your system (English under Wine). Under Wine, after a dialog, mouse clicks can stop having any effect while the keyboard still works. To prevent this, add the string value `GrabPointer` = `N` under `HKEY_CURRENT_USER\Software\Wine\X11 Driver` in the Wine registry (`wine reg add "HKCU\Software\Wine\X11 Driver" /v GrabPointer /d N /f`) and restart the program.

## The screen

- **Menu bar:** `Archivos` (files), `Editar` (edit), `Herramientas` (tools), `Formato` (format of the selected objects), `Por Defecto` (defaults for new objects), `Ver y Diseñar` (view and design), `Calculos` (calculations).
- **Toolbar:** `Nuevo` (new), `Abrir` (open), `Guardar` (save), `Imprimir` (print), `Poner pagina` (page setup), `Deshacer` (undo), `Rehacer` (redo), `Cortar` (cut), `Copiar` (copy), `Pegar` (paste), `Buscar` (find), `Copiar atributos del objeto seleccionado` (copy attributes of the selection), `Aplicar atributos copiados al objeto seleccionado` (apply them), and the `Capa` (layer) list, which shows `Datos de Campo` (field data) in a new drawing.
- **Left panel**, top to bottom: the screen scale (`S: 1/829` in a new maximised window); the unit (`m`); the coordinate order (`NEZ`); the coordinate system (`Local`); the boxes `N`, `E`, `Z` (north, east, height), which follow the pointer and take typed values; then 32 tool icons.
- **Drawing window:** titled `Sin titulo 1 - Plan 1` (untitled 1). The dashed rectangle is the page. North is up, east is right.

### The 32 tools

Hover over an icon to see its name. Four columns, eight rows:

| Row | Column 1 | Column 2 | Column 3 | Column 4 |
|---|---|---|---|---|
| 1 | `Seleccione Objectos/ Mostrar info` (arrow: select, show information) | `Reducir` (zoom out) | `Ampliar` (zoom in) | `Desplazar` (pan) |
| 2 | `Crear punto` (point) | `Crear Linea` (line) | `Dibujar paralela` (parallel) | `Crear perpendicular a linea/arco` (perpendicular) |
| 3 | `Crear arco tangencial` (tangent arc) | `Crear arco tangencial a 2 lineas/arcos` | `Crear arco usando 3 puntos` (arc, 3 points) | `Crear arco: punto centro + radio` (arc, centre and radius) |
| 4 | `Crear circulo: punto centro + radio` | `Crear circulo usando 3 puntos` | `Crear punto de interseccion` (intersection) | `Crear objeto paralelo (desplazado)` (offset copy) |
| 5 | `Crear texto horizontal` | `Crear texto alineado` (aligned text) | `Anotar longitud de la linea/dimensiones del poligono` (dimension) | `Crear Sistema de Coordenadas` (coordinate system) |
| 6 | `Crear poligono` (polygon) | `Crear alineamiento` (road axis) | `Crear curva abierta` (open curve) | `Crear curva cerrada` (closed curve) |
| 7 | `Cortar dentro` (clip inside) | `Cortar fuera` (clip outside) | `Borrador de imagen` (image eraser) | `Lasso: borrar data raster` (lasso erase of raster data) |
| 8 | `Cortar objeto` (cut an object) | `Dividir objeto` (divide) | `Extender linea` (extend) | `Recortar / Extender / Alinear` (trim / extend / align) |

## How input works

Learn this first; every tool depends on it.

- **A click only proposes a position.** The `N`, `E`, `Z` boxes become editable, sometimes with a length (`L :`), radius (`R :`) or angle (`C :`) box and `Cancelar` / `Ok`. Press **Return** or `Ok` to accept. You may type other values first, moving between boxes with **Tab**.
- **Snap:** a click near an existing point takes that point; its number appears under the boxes as `-25-`, with its height.
- **North comes before East**, in the boxes and in import files.
- **Angles** are in gon (400 to the circle) by default, and turn clockwise.
- There is **no status line**: no tool says in words what to click next. The only prompts are these boxes and message windows.
- The tool stays active for the next object. **Right-click** abandons an unfinished object and returns to the arrow. Escape cancels a pending box.
- New points are numbered automatically. If the number is taken: `El numero de punto asignado por Pythagoras ya esta en uso. Desea asignarle un nuevo Numero?` (assign a new number?); `Yes` is the default.

## Bringing in points and drawings

### A list of coordinates

Make a plain text file, one point per line: **number, north, east, height**, separated by commas. This complete example is a 40 m square on a tilted plane, heights 100 to 108. Type it into Notepad and save it as `points9.txt`:

```
1,10,10,100
2,30,10,102
3,50,10,104
4,10,30,102
5,30,30,104
6,50,30,106
7,10,50,104
8,30,50,106
9,50,50,108
```

Then:

1. `Archivos > Importar > Lista de Coordenadas`.
2. The dialog `Importar Datos de COORDENADAS en ASCII ( Texto, Excel)` appears. Keep `Tipo de Coordenadas` (type) at `XYZ - NEZ (Rectangular)` and `Formato` at `Nr N E Z (codigo)`. Press Ok.
3. Choose the file (file type `Texto`). Nine crosses appear. There is no report.

The dialog's other choices:

| Setting | Choices |
|---|---|
| `Tipo de Coordenadas` | `XYZ - NEZ (Rectangular)`; `HDZ` (horizontal angle, distance, height); `HVD` (horizontal angle, vertical angle, horizontal distance); `HVS` (horizontal angle, vertical angle, slope distance) |
| `Formato` | `Nr N E (codigo)`; `Nr N E Z (codigo)`; `Nr N E Z Hstat Hrefl (codigo)` (adds instrument and reflector heights) |

Points are placed relative to the current coordinate system (`Local` in a new drawing). To see their numbers, press **^I** (`Ver y Diseñar > Mostrar en Pantalla ...`) and tick `Mostrar Numero de Punto`.

### DXF and DWG drawings

`Archivos > Importar > DXF / DWG` opens `Importacion DXF/DWG (Archivos AutoCAD)`:

| Setting | Meaning and choices |
|---|---|
| `Escala del Dibujo DXF / DWG 1/` | plot scale of the source drawing, preset 500 |
| `Importar Bloques` (blocks) | `Como Puntos` (as points), `Como Simbolos` (as symbols, preset), `Desempacado` (exploded) |
| `Importar Sombreado` (hatching) | `No Importar`, `Como Simbolos` (preset), `Desempacado` |
| `Use Tabla de Conversion` (conversion table) | grey |

Choose the file (type `AutoCAD Drawing o DXF Archivo`). A text window `Reporte del estado de la importacion DWG/DXF` then counts what was made: points, lines, arcs, circles, curves, texts, rich texts, polygons, new layers, symbols, line styles and patterns. While it is open the menu bar belongs to it; press **^W** to close it and get the drawing menus back.

What worked:

- A minimal **DXF** holding only an ENTITIES section (a line, a circle, an arc and a text): all four arrive, with their layer names and colours.
- **DWG release 12** (`AC1009`): lines, rectangle, circle, arc, ellipse (as a curve) and text; a dimension arrives as loose lines and text.
- **DWG 2000** (`AC1015`): an arc, with line styles.

The import dialog speaks of no version numbers. The program names R13, R14 and 2000 for its DXF/DWG support; files much newer than the program are unlikely to open.

A tiny DXF to try (save as `basic.dxf`; each value is on its own line):

```
0
SECTION
2
ENTITIES
0
LINE
8
LINEA
10
0
20
0
11
50
21
0
0
CIRCLE
8
CIRCULO
10
15
20
20
40
10
0
ENDSEC
0
EOF
```

DXF x is east and y is north. This one reports `Puntos: 2`, `Lineas: 1`, `Circulos: 1`, `Nuevas Capas: 2`.

### Other imports

- `SHAPE` (GIS shapefiles). Its preferences set style, colour, width and pattern for points, lines and polygons, and whether a measure value is ignored or taken as height.
- `Colector de Datos` (field data collector or total station): `Importar Archivos de Colector de Datos`, everything (`Todo`) or a range `Desde ... Hasta` (from ... to), relative to the current coordinate system. Choose make and model first under `Por Defecto > Estacion Total / Colector de Campo / Codigos / Tablas`. If the field data hold a traverse, the program offers `No Ajustar`, `Ajustar 2D ( Solo Coordenadas )` or `Ajustar 3D ( Coordenadas + Cota )`, and imports the detail points relative to the adjusted stations.
- `Imagen > Conectar a Archivo` (link an image file) or `Adjuntar a Documento` (embed it), and `Lista de Imagenes` (image list). BMP, TIF and JPEG.
- `Archivos > Abrir Archivo Existente ...` (^O) opens the program's own drawings, `.PYT`, and prototypes, `.PPD`. The program distinguishes PYT versions 7, 8, 9.5 and current. No sample drawing comes with the demo.

## A first job: points to terrain, contours and volume

Start the program and use the `points9.txt` file above.

1. **Import** it as described: `Archivos > Importar > Lista de Coordenadas`, Ok, choose the file.
2. **Select everything:** click the arrow tool, then press **^A**. The nine points are marked with squares.
3. **Terrain model:** `Calculos > Modelo de Terreno...DTM`. In `Nuevo Modelo de Terreno` type a name in `Nombre` and press Ok. Green triangles cover the square.
4. **Contours:** `Calculos > Curvas de Nivel...`. The boxes are filled from the data: `Elevacion Minima` 100, `Maxima` 108, `Intervalo de las Curvas` 1.000. Press Ok. Dashed diagonal lines cross the square, one per metre of height.
5. **Outline the area:** choose the polygon tool (row 6, column 1). Click point 1 (the lower left corner), press Return; click point 3 (upper left), Return; point 9 (upper right), Return; point 7 (lower right), Return; then click point 1 again.
6. **Select** with the arrow tool and ^A.
7. **Volume:** `Calculos > Volumenes...`. Set `Elevacion` (the level to compare with) to **100**. Keep `No de Secciones` 10. Press `Calcular`. `Corte` (cut) reads **6400.0 m³** and `Relleno` (fill) 0.0: a 40 × 40 m square whose ground averages 4 m above the level, 1600 × 4.
8. **Save the figures:** press `Guardar Resultados`, give a file name and save.

Remember that the drawing itself cannot be saved. Keep your point file; it rebuilds the job in under a minute.

## Survey calculations

All are under `Calculos`. The examples use round numbers so that you can check your typing. Angles are in gon, clockwise; coordinates are north then east.

### Resection (Pothenot)

`Inversa o funcion de Pothenot..` (dialog `Pothenot o Problema Inverso`) finds where you stood from the angles measured to three known points. Enter `N` and `E` of `P1`, `P2`, `P3` (the `Id` boxes can be left), then `P1-P2` and `P1-P3`: the angles at your station from P1 to P2 and from P1 to P3. Press `Calcular`; `Crear Punto` puts the station in the drawing; `Salir` closes.

| Input | North | East | |
|---|---|---|---|
| P1 | 200 | 100 | |
| P2 | 100 | 200 | angle P1-P2 = 100 |
| P3 | 0 | 0 | angle P1-P3 = 250 |

Result: **N 100.000, E 100.000**.

If the station lies on the line through two of the known points (for example P3 at N 0, E 100 with angle 200), the result stays blank and no message appears.

### Helmert transformation, two points

`Transformacion Lineal / Helmert > 2 Puntos...` opens `Transformacion de Coordenadas`: enter P1 and P2 in `Local CS` (your system) and in `Global CS` (the target).

| Point | Local north, east | Global north, east |
|---|---|---|
| P1 | 0, 0 | 1000, 2000 |
| P2 | 100, 0 | 1000, 2200 |

The dialog shows `d(n) 1000.000`, `d(e) 2000.000` (the shift), `Fi 300.0000` (rotation) and `f(d) -100.0000`.

- Note the sense of `Fi`: here local north becomes global east, a turn of 100 gon clockwise, shown as 300.
- `f(d)` is the local distance P1-P2 minus the global one (100 − 200). It warns that the scales differ; the `Escala` (scale) button then becomes active.
- Other buttons: `Limpiar` (clear), `Examinar Coordenadas` (inspect the coordinates), `Ok` (apply), `Cancelar`.

`N Puntos...` is a least-squares Helmert over several pairs, listing local `x y`, global `X Y` and residuals `Dx Dy`. `Use Coordenadas Globales (UTM, Kruger,Lambert)` uses global map grids. Both are grey in a new drawing.

### Closed traverse

`Poligonal > Cerrada...`:

1. Set `Nr. de Puntos (n =)`, the number of stations.
2. Enter `Pnt 0`, the point you sighted back to, and `Pnt 1`, the starting station.
3. For each station type `A` (angle from the back sight to the forward sight), Tab, `L` (distance), Tab. `<` and `>` step back and forward.
4. After station n comes station n+1, which asks only for the closing angle, measured to `Pnt 0`.

Example, a 100 m square: n = 4, Pnt 0 = (N 100, E 0), Pnt 1 = (N 100, E 100).

| Station | A | L |
|---|---|---|
| 1 | 100 | 100 |
| 2 | 300 | 100 |
| 3 | 300 | 100 |
| 4 | 300 | 100 |
| 5 (closing) | 200 | |

The stations go north, east, south and west and return to N 100, E 100: `f(A) 0.0000` (angular misclosure), `f(xy) 0.000` (position misclosure), against `Max f` 0.0084 and 0.008 (the allowances). Typing 300 as the closing angle instead gives `f(A) 100.0000`. Once the closing angle is in, there is a tick box under `Cierre` (closure) beside each misclosure and a button `Crear Puntos` (create the points). The dialog can show `UnClosed` even when both misclosures are zero.

### Open traverse

`Poligonal > Abierta...` first asks which coordinates are known (`Coordenadas Conocidas`), which decides what can be checked (`Tipo de Cierre`: `Angular` and `xy`):

| Known | Angle check | Position check |
|---|---|---|
| `Puntos 0, 1 (o definidos por user)` | no | no |
| `Puntos 1, n` | no | yes |
| `Puntos 0, 1, n` | no | yes |
| `Puntos 0, 1, n, n+1` | yes | yes |
| `Puntos 0, 1, n+1` | yes | no |

`Puntos 0, 1, n, n+1` is preselected. Press Ok to go on to the entry boxes.

### Other calculations

| Command | What it is |
|---|---|
| `Intersecciones 2d con tablas de Puntos...` | a point from two known points P1, P2 and two measurements: `Angulo - Angulo`, `Anglulo - Distancia`, `Distancia - Angulo` or `Distancia - Distancia`, with `Solucion 1` / `Solucion 2` |
| `Intersecciones 3d GRAFICAS` | intersections in three dimensions picked on the drawing; needs a selected line |
| `Centros geometricos` | centres of figures |
| `Cuadricula del dibujo / Grilla` | a grid over the plan: `Cuadricula de Puntos` (grid points, optionally `Puntos en DTM`, on the terrain) or `Cuadricula de Lineas`, with `Intervalo`, `Desplazamiento` (offset), layer, colour, style, width, and coordinate labels (`Poner Texto`) |
| `Fijar por Minimos Cuadrados... > Linea / Arco / Circulo` | best-fit line, arc or circle through the selected points |
| `Ajustar Elevacion...` | changes heights |

## Terrain

### Terrain model (DTM)

Select the points (arrow tool, ^A), then `Calculos > Modelo de Terreno...DTM`, give it a `Nombre`, Ok. The model is drawn as green triangles. Whether it shows is set by ^I (`el Modelo de Terreno`). Choose among models under `Por Defecto > Capas/Activar DTM/Confirmacion/Proximo Punto.... > Activar Modelo de Terreno...` and manage them under `Modelos de Terreno...`.

`Remover triangulos en limites..` trims the long thin triangles at the edge: pick the `Modelo de Terreno`, remove by `Angulos Pequeños` (small angles) or `Aristas>` (edges longer than), press `Remover`.

### Contours

`Calculos > Curvas de Nivel...`: `Elevacion Minima`, `Maxima` and `Intervalo de las Curvas` (interval) are filled in from the model; `Estilo` (preset `Punteada`, dotted), `Ancho` (width, 0.10 mm), `Color` (`Negro`) and `Capa`. Press Ok. For two weights of contour, run it twice with different intervals and widths.

### Volumes

Draw a polygon round the area and select it (^A will do), then `Calculos > Volumenes...`. Without a selected polygon: `Para calcular Volumenes, debe tener al menos un Poligono seleccionado.`

The dialog `Movimiento de Tierras - Volumen dentro del Poligono seleccionado` has the model, `Elevacion` (the flat level to compare with, **preset 0.0, so set it**), `No de Secciones` (number of sections, 10) or `Distancia` (spacing), and `Calcular`. `Corte` is cut, the ground above the level; `Relleno` is fill, below it. A second choice at the top of the dialog takes two terrain models in place of a model and a level, for the volume between them. The dialog states the direction of the sections: `Las Secciones Transversales son paralelas al eje E del Sistema de Coordenadas Local.`

`Guardar Resultados`, grey until you have calculated, writes a text file with a column of section numbers, `+` (cut) and `-` (fill), separated by tabs, and totals at the foot. Sections run parallel to the east axis and are numbered from the south. For the 40 m example with 10 sections the rows run from 0.0, then 352.0 rising by 64.0 to 928.0, total 6400.0. Cancelling the file box shows `Calculo cancelado`.

### 3D view, slopes, area

- `Vista-3D > Lineas...` or `Cuadricula...`: a perspective of the model, with the number of grid lines (`Nr. of Lineas Reticulares`) and vertical exaggeration (`Z- Exageracion de la Cota`, %). The view goes to the clipboard.
- `Diseño de Terrazas y Taludes ... > Talud con Pendiente Fija...` (slope at a fixed gradient: level, left or right side, cut and fill slopes in %, step, maximum width) or `Talud de Longitud Fija...` (fixed distance: level, side, distance).
- `Area Inclinada...`: the true area of a sloping figure on the terrain model. It is grey until there is a model and a polygon alone is selected: draw the polygon, then `Editar > Seleccion Global > Todos los Poligonos`. The box shows `3D-Area` (on the slope), `2D-Area Reducida` (flat) and `Precision`; for a bank 60 by 40 feet rising 23 to 29 feet it gave 2913.6 against 2400.0 sq.ft. Under Wine the box is sometimes painted as noise: close it and choose the command again.
- `Ver y Diseñar > Diseño de Vialidad y Terrazas` and `Agregar Obstaculos al Proyecto`: road and terrace design, and obstacles to it.

The maker's support site, pythagorasbv.freshdesk.com, has articles on terrain models, but they describe later versions with menus that 10.21 does not have.

## Profiles and cross sections

Draw a line across the model and select it with the arrow tool.

**Longitudinal profile:** `Calculos > Perfiles Longitudinales y Secciones Transversales > Perfiles Longitudinales`. The dialog `Seccion Longitudinal` has `Cota de Referencia` (datum, 100.00 here), `Escala - X` and `Escala - Z` (1/500), `Datos Horizontales de Distancia` (distance data, unticked), `Inclir datos del Alineamiento` (include alignment data, ticked) and `Seleccione el Modelo de Terreno...`. Press Ok. **A new drawing opens with the profile**, and a copy goes to the clipboard. For the line from point 1 to point 9 of the example the table reads `Progresiva (Estacion)` (chainage) 56.57, with heights 100.00 and 108.00 in the terrain row `T`.

**Cross sections:** same submenu, `Secciones Transversales`. In `Calculo de las secciones transversales`:

- `Desde` / `Hasta` (from / to, along the line) and `Incremento` (spacing);
- `use el ancho del terreno` (full width of the model) or `use ancho fijo de` (fixed width, 50 + 50);
- `Poner 4 seciones por fila` (four to a row), or `Distancia fija` with `Dx` / `Dy` in cm;
- `Calculo Automatico de distancia` as the alternative to `Distancia fija`;
- `Elevacion de Referencia`, the scales, `Seleccione un Modelo de Terreno...`, `Seleccione el dibujo prototipo...` (a prototype sheet), and `Dibujar secciones en el plano` (also mark the sections on the plan).

With `Incremento` 20 on the same line you get four sections, at 0, 20, 40 and the end, in a new drawing. At station 20 the ground is **102.83** at offsets −20, 0 and +20.

To get back to the plan, open `Ver y Diseñar` and press the number of the drawing listed at the foot.

A profile window has its own menus: `Archivo` (`Generar Perfil Longitudinal`, `Generar Seccion(es) Transversal(es)`, `Actualizar Plano Horizontal`, update the plan); `Editar`; `Herramientas` (`Seleccionar`, `Puntos de Interseccion -- IPs Vertical`, the vertical intersection points of a road grade, `Secciones Transversales`, `Subrasante`, formation level); `Param. Por Defecto` (`Razon de Escala` 1/1 to 1/10, `Confirmacion de Punto`, `Curva Vertical` as `Circulo` or `Parabola`, `Parametros de Corte y Relleno`, cut and fill settings); `Ver en Pantalla`; `Calculos de Volumen > Corte y Relleno`.

## Roads and alignments

An **alignment** (`alineamiento`) is the plan axis of a road or other line work, made of straights, arcs and clothoid spirals. Profiles can carry its data.

- Tool `Crear alineamiento` (row 6, column 2): click the points of the axis, pressing Return after each; then **click the first point again** to finish. The path shows as a thick line while you draw it. No segment is added back to the first point: points 1, 9, 7 and then 1 again give the axis 1-9-7 (tried over lines already drawn between those points).
- Changing tool or right-clicking before that discards the path. Selecting lines first does not help: choosing the tool drops the selection.
- To check that the alignment exists: `Editar > Seleccion Global > Todos los Alineamientos` highlights it.
- `Herramientas > Ajustar Alineamiento > Agregar punto / Remover punto` adds or removes a point.
- `Herramientas > Espiral` draws clothoids: `Tangencial a linea/arco/circulo`, `Tangencial a linea y circulo / 2 circulos`, `K, R y Puntos Conocidos`, `Espiral - arco-Espiral`. The dialog `Espiral RL= K² ( Clotoide )` takes a start point P1, an end point P2, radii `R1`, `R2`, the parameter `K`, and whether the spiral lies above (`sobre`) or below (`bajo`) the line P1-P2.
- `Editar > Seleccion Global > Todos los Alineamientos` selects them.
- Points, arcs and circles used by a polygon or alignment cannot be deleted until that object is deleted first.
- Alignments cannot be exported to DXF, nor can circles and polygons.

## Coordinate systems

The list in the left panel holds `Local` (the drawing's own), `Pagina` (positions on the paper) and any systems you make.

To make one, choose the tool `Crear Sistema de Coordenadas` (row 5, column 4), click the new **origin**, press Return, then click a second point that gives the **north direction**. The system is named after the two point numbers (`1-3`, for example) and becomes current at once. All readings are then relative to the origin, height included: with the origin at point 1 (N 10, E 10, Z 100) and the second point due north of it, a point at N 50, E 50, Z 108 reads N 40, E 40, Z 8.

Choose `Local` in the list to go back. `Editar > Borrar Sistema de Coordenadas` deletes a system; `Editar > Adaptar / Imagenes / Polilineas > Local -> Pagina` and `Page -> Local` convert between ground and page; `Por Defecto > Capas/... > Escala de Pagina CS...` sets the page scale.

## Drawing

| To draw | Do this |
|---|---|
| Line | line tool: start, Return, end, Return. The box `L :` shows the length |
| Circle, centre and radius | click centre, Return, a point on the circle (or type `R :`), Return |
| Circle through 3 points | click each of three existing points, pressing Return after each |
| Arc, centre and radius | centre, Return, start point, Return, then move for the sweep or type `C :` (100 = a quarter turn), Return |
| Arc through 3 points | pick existing points; clicks on empty paper give nothing |
| Polygon | click each corner followed by Return, then click the first corner again |
| Point | `Crear punto`: click, then Return |
| Parallel | `Dibujar paralela`: click the reference line, then a point on the wanted side; type the distance in `D :` and press Return. **Nothing is drawn yet:** now click where the new line starts, Return, where it ends, Return. It lies at that distance from the reference line |
| Perpendicular | `Crear perpendicular a linea/arco`: click the line where the perpendicular is to start (a marker appears there); click on empty paper to one side; the box `D :` holds the length; press Return; click once more in the drawing, and the line is drawn |
| Offset copy | `Crear objeto paralelo (desplazado)`: click the line; a copy follows the pointer and `D :` shows how far it is; click on the wanted side, type the distance, Return. The copy is made at once, with the same length |
| Tangent arc | `Crear arco tangencial`: click the line where the arc is to leave it; the boxes show the distance to each end (`1 <-`, `9 <-`), and can be retyped; Return; move (the arc follows, with its radius `R :`), click where it ends, Return |
| Closed curve | `Crear curva cerrada`: click each point and press Return, then click the first point again. A smooth curve is drawn through the points |
| Open curve | `Crear curva abierta`: click each point and press Return; the path shows as a thick line. Right-click, double-click on the last point, Escape or choosing another tool discards it |
| Intersection | `Crear punto de interseccion`: click one line, then the other; a point appears at once where they cross. With the arrow tool, point at it to read `N`, `E`, `Z` |
| Text | `Crear texto horizontal`, click the place: the dialog `Edicion de Texto` opens |
| Aligned text | `Crear texto alineado`: click the line the text is to follow, Return; click where the text goes, Return; type it in `Edicion de Texto` and press Ok. It runs along the line (`Orientacion` is preset to `Siempre Legible`, always readable) |
| Hatching | select the polygon (`Editar > Seleccion Global > Todos los Poligonos`), then `Formato > Patron de Poligonos` and a pattern, such as `Vertical` |
| Crop inside | `Cortar dentro`: drag a rectangle and press Return. What lies inside goes: points are removed and lines are cut at its edges. The rectangle stays as an outline. ^Z brings everything back |
| Dimension | `Anotar longitud...`, click a line: its length is written at its middle at once, for example `-56.57-` |

Worked examples on the `points9.txt` points, to check your own clicks by:

- **Intersection** of the lines 1-9 and 3-4: the point reads `N 23.333`, `E 23.333`, `Z 102.667`.
- **Perpendicular** from the line 1-9 with `D :` 9.26: clicking the new line shows `L: 9.26`.
- **Offset copy** of the line 1-9 by 10: it lies 10 m from the line and shows `L: 56.57`.
- **Tangent arc** leaving 1-9 at about N 40, E 40, ending 10 m due east of there: `R: 7.10`, `L: 11.15` (a quarter circle).

The text dialog has the text itself; horizontal and vertical alignment (`Alineada a la Izquierda`, `Alineado a la Base`); `Fuente` (the built-in `Fuente para vectores Pythagoras`); size, `Estilo`, `Color`, `Subrayado` (underline), `Borde`, `Espacio Lineas`, `Opacidad`, `Orientacion` (`Siempre Horizontal`, always level) and `Jerarquia Visual` (drawing order). `Herramientas > Texto Enriquecido` makes rich-text blocks with their own editor: standard texts, find and replace, font, sizes 4 to 72, bold ^B, italic ^I, underline ^U, colours, line spacing, alignment, zoom 10 to 300 %.

Labels for existing objects are under `Herramientas > Anotacion` (and `Formato > Operaciones y Anotacion > Anotacion`): polygon `Perimetro`, `Area` or both; `Coordenadas`; `Numero de Punto`; `Elevacion`; `xy-Desplazamientos` (offsets); `Comentario`; `Distancia Horizontal`; `Distancia Inclinada` (slope distance); `Acimut`; `Diferencia en Altura`; `Pendiente` (gradient); `Radio`; `Angulo`.

## Selecting and editing

**Select** with the arrow tool; **^A** selects everything (pick the arrow tool first). Click a line to see, in the left panel, the position clicked (height interpolated), `L :` and the distance to each end (`1 <- 21.22`). For a circle `L` is the circumference. `Editar > Seleccion Global` selects all points, lines, texts, polygons, alignments or coordinate systems. `Motor de Busqueda y Seleccion...` (^F) selects by kind, colour, layer, point number or height, and can add to or remove from the selection.

**Edit:** double-click a line for `Editar Linea, Arco o Circulo`: `Comentario`, `Estilo`, `Ancho`, `Color`, `Jerarquia`, `Capa`, `Factor de Escala`, `Rotar`. The point dialog `Editar Punto` has number, comment, style, colour, layer, scale and drawing order.

| Action | How |
|---|---|
| Delete | **Del**, at once. **^Z** undoes |
| Move | ^M, click a base point, type that point's **new** N, Tab, E, Return. Pressing Return with nothing typed moves nothing |
| Rotate | ^R, click the centre, click a second point, type the angle in `C :`, Return. 100 turns a quarter clockwise |
| Duplicate | ^D, click a base point, type the copy's N, Tab, E, Return |
| Copy, paste | ^C (`Copiar > Panel Pythagoras`; `Panel de Windows` is the Windows clipboard), ^V |
| Scale or mirror | copy, then `Editar > Pega Especial / Reflejo y Escala`: `Escalar Datos del [100] %`, `Reflejar` about the N or E axis, `Z --> Y; -Y -->Z`, `Esquema de Ajuste`, Ok |

A move of +10 north and −10 east, for example: take a point at N 10, E 10 as base and type 20, Tab, 0. When pasting points whose numbers exist, `Uno o mas de esos numeros de puntos ya estan en uso.` appears; press OK.

The cut, divide and extend tools (`Cortar objeto`, `Dividir objeto`, `Extender linea`, the first three of row 8) gave no prompt and changed nothing in this demo when a line was clicked (with or without Return), when the pointer was dragged across a line, or when another line was selected first.

Other editing commands: `Herramientas > Unir` (^J, join), `Cortar objecto` (cut), `Dividir objecto` (divide), `Extiende linea` (extend), `Alinear objecto`; `Ajustar Curva` and `Ajustar Poligono` (move, add, remove a point); `Editar > Agrupar / Desagrupar` (group, ungroup), `Desempaquetar` (explode); `Clipping > Fuera / Dentro` (remove outside or inside, for all objects, without images, or images only); `Lasso` and `Borrador` (white or black, for scanned images).

## Layers and appearance

**^L** (`Por Defecto > Capas/... > CAPAS...`) opens `Capas`: layer groups on the left, layers on the right. To add a layer, type a name and press Return (or `Nueva`). Also `Renombrar`, `Eliminar`, `Configurar`, `Remover Capas Vacias` (remove empty layers). Beside each layer are three boxes, `V`, `P`, `S`:

- **V** ticked: the layer is visible.
- **S** ticked: its objects cannot be selected, even by ^A. If something on screen will not select, look here.
- `P` is off in a new drawing. It has no tooltip, and ticking it changes nothing on screen or in selecting. It may stand for printing (a guess), which the demo cannot do.

To move objects to another layer: select them, `Formato > Capa...`, choose it under `Mover el Objeto Seleccionado a la Capa :`, Ok.

`Formato` changes **what is selected**; `Por Defecto` sets what **new** objects get.

| `Formato` entry | Choices |
|---|---|
| `Atributos > Pegar por Defecto` | give the selection the current defaults |
| `Estilo del Punto` | `Oculto` (hidden), `Cruz`, `X Cruz`, `Raya` (dash), `Punto Redondo` (round), `Punto Redondo Sin Relleno` (hollow), `Punto Cuadrado`, `Punto Rectangulo Sin Relleno`, `Triangulo`, `Punto de Insercion (Punto ROJO)`, `Punto de Referencia`, `Punto de Arranque de Talud` (slope start point) |
| `Estilo de Linea` | `Solida`, `Rayada` (dashed), `Punteada` (dotted), `Punto y Raya`, `Raya Punto Punto`; also libraries of line styles |
| `Ancho de Linea` | 0.05 to 2.11 mm |
| `Linea Flecha` (arrow) | `Si`, `No` |
| `Curvatura de Splines` | 0 to 10 |
| `Atributos del texto...`, `Contenido del texto...` | look and wording of text |
| `Patron de Poligonos` (fill) | `Ninguno`, `Horizontal`, `Vertical`, `Diagonal 45°`, `Diagonal -45°`, `Cruz`, `Cercado Simple` / `Doble` (also `Abierto`), 100, 75, 50, 25, 12 % |
| `Poligono ...` | polygon properties |
| `Escala`, `Alinear` | of symbols, text, images, lines, patterns |
| `Capa...`, `Jerarquia Visual` | layer; drawing order |
| `Color` (^K) | `Negro`, `Rojo`, `Amarillo`, `Verde`, `Cian`, `Azul`, `Magenta`, `Blanco`, `Gris`, `Mas Colores...` |
| `Operaciones y Anotacion` | `Renumere Puntos...` (renumber), `Lista de Coordenadas`, `Lista de Poligonos`, `Ajuste Elevacion...`, `Cambie Comentarios...`, `Anotacion` |

## View

| Command | Key | Effect |
|---|---|---|
| `Zoom Ampliar` | `>` | zoom in; drag a rectangle to fill the window with it |
| `Zoom Reducir` | `<` | zoom out; click |
| `Tamaño Real` | `=` | actual size |
| `Tamaño de la Ventana` | `-` | fit to window |
| `Mostrar en Pantalla ...` | ^I | tick what is shown: text, patterns, point numbers, special line styles, areas, terrain model, images, and which layers |

The pan tool drags the plan. `Mostrar Info del Poligono...` reports on a polygon; `Archivos Info de Objetos` attaches outside files to objects and opens them (Shift+D select, Shift+V activate); `Barra de herramientas` shows or hides toolbars.

## Settings

`Por Defecto > Preferencias generales/Angulos/Lineas/Poligonos...` (`Preferencias Generales`): distance unit (`m`, `cm`, `mm`, `feet`, `US feet`); axis convention (`Norte-Este`, `X-Y`, `Y-X`); decimal sign and places; angle unit (`GON`, `DEC` degrees, `DMS`, `MIL`, `Surveyor` bearings, `Radians`), direction and zero; vertical angle; how coordinates, lines and areas are shown. **If your angles are in degrees, change this before typing any.**

Also under `Por Defecto`:

- `Snap -- Enganchar`: what clicks snap to: everything, nothing, points, symbols, lines, arcs, circles, clothoids, polylines, curves, polygons, alignments, texts, images.
- Default point style, symbols, line style, width (0.1 to 2.0 mm), arrows, `Texto...`, `Poligono ...`, `Jerarquia Visual` (−10 to 10) and `Color`.
- `Parametros del Usuario.....Restaura/Guarda`: manage, restore (^U) and save sets of settings; load standard texts and comments.
- `Capas/Activar DTM/...`: layers, terrain models, `Confirma Operacion` (^T, ask before acting), page scale, `Numero del Proximo Punto` (next point number).
- `Estacion Total / Colector de Campo / Codigos / Tablas`: station accuracy (`Tolerancia de la Estacion`, angle and distance), data collector make and model, code description file, conversion tables (printer colour to width and back, DXF export width to colour, DXF symbols and layers), terms for cross sections and profiles.

(The list of settings in this section comes from the program's menus and dialogs.)

## Menu by menu

Entries explained above are only listed here. Meanings of entries not mentioned earlier are read from their names.

**`Archivos`:** `Nuevo` ^N · `Abrir Archivo Existente ...` ^O · `Cerrar` ^W · `Guardar` ^S and `Guardar como ...` (grey) · `Informacion del Dibujo ...` (project, name, date, description) · `Manejador de Subdocumentos...` (sub-documents) · `Importar` · `Exportar` (grey) · `Abrir Archivos de Texto` (text editor) · `Crear ...Simbolos/Estilos/Seccion Tipica (plantilla)`: `Simbolo`, `Estilo de Linea`, `Patron`, `Seccion Tipica` (typical section); grey in an empty drawing · `Manejador de Simbolos` · `Cargar Libreria de Macros`, `Manejador de Librerias de Macros`, `Editor de Macros` (grey) · `Seleccionar Hoja` (sheet or form) · `Impresora...` · `Selecciona Area de Impresion...` · `Imprime...` ^P · `Documentos Recientes` · `Salir` ^Q · `Acerca de...` (about)

**`Editar`:** `Deshacer` ^Z · `Rehacer` · `Seleccion Global` · `Motor de Busqueda y Seleccion...` ^F · `Cortar` ^X · `Copiar` · `Pegar` ^V · `Pega Especial / Reflejo y Escala` · `Borrar` Del · `Clipping` · `Mover` ^M · `Rotar` ^R · `Duplicar` ^D · `Borrar Sistema de Coordenadas` · `Adaptar / Imagenes / Polilineas` (`Guardar Todas las Imagenes Editadas...`, `Convertir a Polilineas`, `Local -> Pagina`, `Page -> Local`) · `Agrupar` · `Desagrupar` · `Desempaquetar` · `Establecer Area de Impresion`, `Limpiar Area de Impresion` (set, clear the print area) · `Estacion Total`: `Estacion Local`, `Estacion 2 puntos`, `Estacion n puntos` (set up from 2 or n known points), `Datos Medidos` (measured data), `Punto de Replanteo` (setting-out point)

**`Herramientas`:** `Activa Macro` · `Tipo de Puntero`: `Flecha`, `Cursor en Cruz` (crosshair), `Libre Trazado` · `Alinear objecto` · `Unir` ^J · `Cortar objecto` · `Dividir objecto` · `Intersecciones 3d` · `Extiende linea` · `Clipping` · `Simbolo` · `Texto Enriquecido` · `Alinea Texto Enriquecido` · `Curva`: `Abierta`, `Cerrada` · `Espiral` · `Ajustar Curva`, `Ajustar Poligono`, `Ajustar Alineamiento` · `Lasso`, `Borrador` · `Dimension` · `Anotacion` · `Herramientas Privadas`

**`Formato`**, **`Por Defecto`:** see [Layers and appearance](#layers-and-appearance) and [Settings](#settings).

**`Ver y Diseñar`:** zoom entries · `Mostrar en Pantalla ...` · `Mostrar Info del Poligono...` · `Archivos Info de Objetos` · `Diseño de Vialidad y Terrazas` · `Agregar Obstaculos al Proyecto` · `Barra de herramientas`

**`Calculos`:** `Intersecciones 3d GRAFICAS` · `Centros geometricos` · `Cuadricula del dibujo / Grilla` · `Fijar por Minimos Cuadrados...` · `Poligonal` · `Intersecciones 2d con tablas de Puntos...` · `Inversa o funcion de Pothenot..` · `Transformacion Lineal / Helmert` · `Ajustar Elevacion...` · `Modelo de Terreno...DTM` · `Remover triangulos en limites..` · `Curvas de Nivel...` · `Volumenes...` · `Perfiles Longitudinales y Secciones Transversales` · `Vista-3D` · `Diseño de Terrazas y Taludes ...` · `Area Inclinada...`

## Other windows

- **Text editor** (`Archivos > Abrir Archivos de Texto`): menus `Archivo` (new ^N, open ^O, close ^W, redo F1, page setup, recent files; save and print grey), `Editar` (undo ^Z, cut, copy, paste, select all, find ^F, replace ^R, indent F9 / F10), `Ver` (next and previous error).
- **Symbol manager** (`Archivos > Manejador de Simbolos`): symbols and line styles, by library. The library `Ejemplo` (example) holds `Escalon` (step), `Marca` (mark), `Sumidero` (drain) and `Tapa de Inspeccion` (inspection cover). Each can be scale-dependent (`Dependiente de la escala`), rotatable (`Rotable`) or a north sign (`Simbolo del Norte`); groups and symbols can be renamed, deleted or moved to a library.
- **Macro editor** (grey in the demo): a programming window with `Correr > Compilar` F1, `Correr` F2 and `Form` F3, and import and export of forms.

## Files

| File | What it is |
|---|---|
| `.PYT` | the program's drawing; `Abrir Archivo Existente ...` opens it; the demo never writes one |
| `.PPD` | prototype drawing |
| `.txt` coordinate list | input: `number,north,east,height` |
| `.DXF`, `.DWG` | input |
| volume results text | the demo's one output: Windows line ends, a header line `Nr + -`, one row per section, totals at the foot, columns separated by tabs |
| `PYTHAGOR.DEF` | settings, written beside the program when you quit |

The full program may ask for a hardware key: its messages include `La llave correcta de Pythagoras no esta conectada` (the right Pythagoras key is not connected). The demo does not ask for one.

## Traps

1. **Nothing is saved.** Close and quit do not warn you. Keep your point lists and source drawings, and take volume figures out as text.
2. A click is only a proposal until Return or `Ok`. Other clicks seem to be ignored while the boxes are waiting.
3. North before east, everywhere.
4. Angles are gon, not degrees, unless you change the preferences.
5. In `Volumenes`, `Elevacion` starts at 0.0. Set it, or the figures are measured from zero.
6. Changing tool or right-clicking abandons an unfinished object.
7. An object that shows but will not select is on a layer with `S` ticked.
8. If the coordinates read strangely, look at the coordinate-system list: it should say `Local` unless you mean another.
