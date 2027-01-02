# Using MaxonCAD 2.5, full version (Amiga, 1994)

[![A bunkroom for five apple pickers](pictures/maxoncad-full.png)](https://youtu.be/e0qn69Ep28U)

MaxonCAD is a German-language 2D drafting program by Frank Müller, published by MAXON Computer GmbH. The **Info** box in the full release identifies version 2.5 and gives the date 30 April 1994. It handles mechanical and architectural drawings, with layers, reusable symbols, dimensioning and scaled page output.

There's a [film of drawing a bunkroom for five apple pickers](https://youtu.be/e0qn69Ep28U) in it.

The demo, which can't save, has [its own guide](maxoncad.md).

## Install and start

- Boot Workbench first. Disk 1 is the MaxonCAD program disk and is non-bootable. To run from floppies, open disk 1, double-click **Assigns** to assign `CADFonts:`, then double-click **MaxonCAD**. With one drive, follow the Workbench disk requests. Disk 2, **MaxonCAD EXTRAS**, contains examples, sheet frames and tablet files.
- For the hard-disk installer, open **Install_MCA2.5** on disk 1 and choose **Proceed**. **Help...** explains the current step. The script requires Kickstart 2.0 for the Installer, asks for both disks and offers to add the assigns to `S:User-Startup`. Allow at least 1.5 MB for the complete package.
- For a manual installation, copy disk 1's contents to a drawer and keep **MaxonCAD**, **imdata**, **shortcuts**, **schrfdef.mchatch**, **CADFonts** and **BIB** together. Create a `NOR` drawer for standard-part data. The following commands are an example for a drawer on `Work:`. Run them in an Amiga Shell, changing the first path to yours.

```text
Assign CAD: Work:MaxonCAD
Assign CADFonts: CAD:CADFonts
Assign BIB: CAD:BIB
Assign NOR: CAD:NOR
CD CAD:
CAD:MaxonCAD
```

Click **OK** in the version box. If Workbench asks to reset its screen, dismiss the request and use the screen-depth gadget at the upper right to bring MaxonCAD forward. The default screen is 640 × 256 in eight colours. Leave the executable named `MaxonCAD` for opening a drawing by its Workbench icon. The companion `.info` file is the Workbench icon. The drawing itself is the other file.

## First drawing

1. Hold the right mouse button, point at **Zeichnung**, move down to **Neue Zeichnung…** and release. Enter a short name and accept. The new window title shows the drawing name and its active layer, separated by `|`. The initial layer uses the name you entered.
2. With the pointer in the drawing, type `l1`. Click two points for a line. To enter the endpoints exactly, click **X**, replace its contents, then replace **Y** and press Return. Repeat for the second point. For example, enter X = 20, Y = −20 and then X = 80, Y = −20. Use the ordinary minus key. X grows rightward and Y upward.
3. Type `k1`, click a centre and a point on its circumference. Try `v` to fit all geometry, then `x` to redraw.
4. Type `sa` or use **Zeichnung > Zeichnung speichern als…**. Enter `Work:` in **Pfad**, press Return, and enter `first.mcdraw` in **Name**. Choose **MaxonCAD 2.0** and **alle Ebenen**, then **Speichern**. To check the result, close the drawing and use **Zeichnung > Zeichnung laden…**. Enter the same path and name and click **Laden**.

A command remains active for another object. Watch the prompt beside the coordinate fields after every click. In the menus, slide right across the parent row to reach a submenu. Move away before releasing the button to dismiss a menu. Many commands also have palette buttons on the right, including Undo, selection, drawing tools, dimensioning, text, hatch and zoom. The bottom pair of strips set line pattern and width, and the tall strip sets colour.

Type shortcuts over the drawing without Return. For `l1`, for example, press lowercase L and then 1. Shortcuts that include umlauts use the active Amiga keymap. Every such command below also has a menu route. For commands that open a text field or requester, finish the entry before typing shortcuts. Leave drawing text entry by choosing another tool with the mouse.

| Prompt or label | What to supply |
|---|---|
| Anfangspunkt, Startpunkt, Endpunkt | Start or end of the element |
| Mittelpunkt, Zentrum | Centre |
| Element wählen, Berührelement | Pick the element or the tangent object |
| Lage der Maßlinie | Place the dimension line on the appropriate side of the part |
| Drehpunkt, Drehwinkel | Pivot and angle |
| Fixpunkt, Bezugspunkt | Fixed or reference point |
| Anzahl | Count |
| Ja, Nein, Abbruch, Zurück | Yes, no, cancel, back |

**Undo** (`u`) reverses one operation. Press it again to redo that operation. Save separate checkpoints before operations that affect several objects.

## Views, precise input and construction points

| Task | How |
|---|---|
| Zoom by area | `z`, then click the centre of the view you want and a point at its edge. |
| Step zoom, fit, repaint | `+` or `-` to change magnification, `v` to fit the drawing, `x` to redraw. |
| Pan | Use the drawing window's sliders or the arrow keys. Hold Ctrl and drag with the left button to move the drawing directly, including diagonally. |
| Absolute position | Enter X and Y in millimetres and press Return. Mouse entry can be coarse when zoomed out. |
| Polar point | Use **R** for distance and **W** for angle. Enter both and press Return. R and W are relative to the last point. Enter the distance and angle to specify the next point by an offset. |
| Horizontal or vertical input | Toggle **Hilfen > X/Y-Bewegung** (`or`). Useful for an orthogonal leg of a drawing. |
| Grid and angular grid | **Hilfen > Raster** (`ra`), **Winkelraster** (`wr`), **Rastereinstellung…** (`rg`). Use the separate X and Y increments under **dyn. Raster** or **festes Raster**. The dynamic spacing follows zoom. The fixed spacing stays in drawing units. The **Winkelraster** field in this dialog sets the angle increment. Turn off snapping when a grid step prevents picking geometry. |
| Origin and axes | **Hilfen > Neuer Nullpunkt** (`nn`) picks a local zero. **Nullpunkt anzeigen** (`na`) indicates it. **Achsen drehen…** (`ad`) changes the working directions for coordinate entry. These are changes to the input reference system. |
| Number display and cursor | **Hilfen > Zahlenformat…** (`fz`) changes decimal display, for example to `.001`. **Polarkoordinaten** (`po`) toggles the polar display. **Fadenkreuz** (`fk`) toggles the crosshair. |

When a drawing tool asks for a point, **Zeichnen > Punkteingabe** supplies a constructed point to that tool. Activate the method while the prompt is waiting, then provide the requested source objects or locations. Watch for the original prompt to resume. Choose an unambiguous piece of the target object and zoom in when objects overlap. MaxonCAD can also snap while placing dimensions. If a nearby hatch stroke or endpoint pulls a dimension away from the intended geometry, undo it, hide that geometry temporarily, and check the resulting number.

| Punkteingabe menu | Keys | Point construction |
|---|---|---|
| Zentrum | `pz` | Pick a circle or arc for its centre. |
| Mitte | `pm` | Give two points for the midpoint. |
| Teilungspunkt | `pn` | Give two endpoints. Set I for the desired division point and N for the number of equal divisions. |
| Quadrantenpunkt | `pq` | Pick the circle and indicate the quadrant point wanted. |
| Lotfußpunkt | `pl` | Supply the point and the line to find the perpendicular foot. |
| Schnittpunkt | `ps` | Pick both intersecting elements. |
| Berührpunkt | `pb` | Give the reference point and select the curved element. |
| Parallelpunkt | `pp` | Pick the reference element, supply the offset distance and set the point. |
| Distanzpunkt | `pd` | Pick the reference element and supply the distance. |
| Referenzpunkt | `pr` | Use another point as the reference for the current entry. |

A plain click near a vertex may enter the mouse position. Use the point commands for exact joins. **Einstellen > Fangbereich…** controls the picking tolerance.

## Zeichnen menu

The table uses the German submenu and item names. For a choice that offers several geometrically valid solutions, click on the side or near the proposed contact that you want, and check the preview or resulting geometry. **R**, **D**, **W** and **N** in the tool's parameter area stand for radius, distance or width, angle and count where the tool offers them. Enter numeric values in the fields before the deciding click.

### Lines, outlines and walls

| Command | Keys | Input |
|---|---|---|
| Punkt > Punkt / Kreuz / Kreis | `p1` / `p2` / `p3` | Position for a dot, cross or circular point mark. Keep native format to retain these marks. |
| Linie > Anfang &#124; Ende | `l1` | Start, end. |
| Linie > Mitte | `l2` | Midpoint, then one end. The line extends equally the other way. |
| Linie > Parallele | `l3` | Reference line, then positions for the parallel line. |
| Linie > Lot (1) / Lot (2) | `l4` / `l5` | **Lot (1)** starts with the point and asks for the reference line. **Lot (2)** starts with the reference element and offers an angle, initially 90°. |
| Linie > Tangente (1) / Tangente (2) | `l6` / `l7` | Start at an external point and pick the curve, or start by picking the curve. |
| Linie > Tangential 2 | `l8` | Pick the two tangent objects near the desired contacts. |
| Linie > Anlegen an | `l9` | Pick the existing line and the element it should touch. |
| Rechteck > 2 Eckpunkte / Mitte &#124; Ecke | `re` / `rm` | Opposite corners, or centre then corner. |
| Polygon > Polygon | `py` | Pick vertices in order. Double-click the last vertex to end an open chain. For a closed outline, return to the first vertex. |
| Polygon > N-Eck | `nk` | Enter N for side count, then give centre, radius and orientation. |
| Freihand | `fh` | Start the line and trace it. If the prompt still asks for the endpoint when you release the mouse, click the end to finish. |

**Doppellinie** is useful for a wall drawn as two parallel edges. Use **Neue Doppellinie** (`dl`), give start and end, set **D** for width and indicate the side for the second edge. This draws both long edges and the caps in one go. **Doppellinie ansetzen** (`da`) starts from an existing edge or corner, then asks for the end point and construction side. **Ausbruch zeichnen** (`db`) cuts a gap. Pick the first wall edge, enter the opening width in **D**, then pick the second edge near the same position. A zero width produces a seam across the wall. **Abschluss setzen** (`de`) caps a double-line end. Pick near the ends that belong together. Use **Bearbeiten > Gruppe > Gruppierung lösen** if a grouped outline must be edited edge by edge.

### Circles, arcs and ellipses

| Command | Keys | Input |
|---|---|---|
| Kreis > Mitte &#124; Radius | `k1` | Centre and point on circumference. You can enter a radius in the offered field. |
| Kreis > 2 Punkte &#124; Radius | `k2` | Two points on the circle and a radius. Check which side of the chord the centre falls on. |
| Kreis > 3 Punkte | `k3` | Three points on the circumference, spaced apart and off a common line. |
| Kreis > Tangential | `k4` | Pick the tangent element, then locate the centre and radius. |
| Kreis > Tangential 2 | `k5` | Give the radius and select two tangent elements. |
| Kreis > Einpassen | `k6` | Starts by asking for a circle or arc. Follow the contact prompts for the fitted circle. |
| Kreisbogen > Mitte &#124; 2 Punkte | `b1` | Centre, start, end. The sweep follows the way the pointer travels from start to end. With typed points you get the shorter arc, whichever end you enter first. |
| Kreisbogen > 2 Punkte &#124; Mitte | `b2` | Endpoints first, then the centre location. |
| Kreisbogen > 3 Punkte | `b3` | Start, point on the arc, end. |
| Kreisbogen > Tangential | `b4` | Pick the tangent element, then set radius and arc angle. |
| Kreisbogen > Tangential 2 / Einpassen | `b5` / `b6` | Fit to two tangent elements, or start with the requested reference circle or arc. Follow the remaining arc prompts. |
| Ellipse > Mitte &#124; Radien | `e1` | Centre and corner of the bounding rectangle. |
| Ellipse > Radien &#124; Drehung | `e2` | Set centre and radii, then turn the ellipse. |
| Ellipse > Mitte &#124; 2 Radien | `e3` | Centre and one end of each semi-axis. |
| Ellipsenbogen | `eb` | Centre, radii corner, start and end of the arc. |

Circles and circular arcs stay round in DXF. Ellipses and elliptical arcs become polylines. Keep the native drawing to edit the actual curves.

### Lettering

Use **Zeichnen > Text > Linksbündig** (`tl`), **Mittig** (`tm`) or **Rechtsbündig** (`tr`). Click the anchor for the alignment, type the lettering, then press Return to commit the line and begin a new one. A new tool chosen from the menu or palette ends text entry. Letters typed for a shortcut while typing can become part of the drawing.

| Text menu | Keys | Use |
|---|---|---|
| Ansetzen | `ta` | Append or continue lettering from existing text. |
| Einpassen / Nachtrg. einpassen | `te` / `tn` | Fit new lettering to a span, or refit existing lettering. |
| Font/Größe ändern | `tä` | Change font or size on existing lettering. |
| Textfont… / Textgröße… | `tf` / `tg` | Choose a CAD font in `CADFONTS:`, or adjust **Zeichenhöhe** (height), **Breitenfaktor** (width factor) and **Zeilenabstand** (line spacing). The disk supplies `standard.mcfont`, `stdprop.mcfont` and `complex.mcfont`. |
| Unterstreichen / Kursiv | `tu` / `ti` | Turn underlining or italic lettering on or off. |
| Hochstellen / Tiefstellen | `th` / `tt` | Superscript or subscript. |

These keys give the special characters. In an emulator they depend on the key mapping. Use a German keymap. With a US keymap, Alt+O gives ø, Alt+4 gives ¢ and Alt+Y gives ¤.

| Character | Amiga keys |
|---|---|
| Ø | Alt+O |
| ° | Alt+4 |
| ± | Alt+Y |
| © | Alt+E |
| @ | Alt+2 |

### Hatching

**Zeichnen > Schraffur** has four commands. With **Schraffurart…** (`st`), choose the pattern, scale and angle. For a quick test choose simple diagonal lines and the default scale.

- **Begrenzung** (`sb`) uses existing edges. Pick the entire boundary, including any inner boundary around an unhatched hole. Edges should meet at endpoints. Break long edges at corners if they run past the boundary.
- **Schraffurbereich** (`sg`) uses a polygon you supply. Click its vertices in order and repeat the first point to close it.
- **Schraffurstart** (`ss`) asks for a point within the area. Watch the percentage as the strokes are calculated. The **Undo** icon stops a hatch calculation. A large area with a fine pattern can take time.

Use **Bearbeiten > Selektion > Selektion löschen** before starting another area. To hide dense hatching temporarily, use **Hilfen > El. ausblenden > Schraffur** (`ah`). The native file stores the finished hatch as grouped strokes. In DXF they become separate lines.

`schrfdef.mchatch` is the editable pattern file. Keep a copy of the original. MaxonCAD reads the file at startup, so restart to see edits. Start with a display name, then one or more `LINE:` records. Each header gives start X/Y, direction, offset along the line per repeat, spacing between parallels and line-pattern index (0–5, or −1 for the current pattern). Optional following rows are pairs of drawn length and gap length. An optional `ANGLE:` and a value on the next line give the default rotation in degrees. Semicolons introduce comments in the file.

## Bemaßung menu

Dimensions are drawn annotations. The figures are generated from the points or objects you pick. Check or remake the dimension when you change the part. Pick existing lettering and dimensions on the strokes or lettering that represent the dimension, and zoom when closely spaced marks are hard to pick.

| Command | Keys | How to use it |
|---|---|---|
| V/H-Bemaßung | `bv` | Pick two measured points and the dimension-line location. Put it above or below for horizontal dimensions or to the side for vertical dimensions. |
| Parallelbemaßung | `bp` | Pick two points and an offset position for a dimension parallel to the measured span. |
| Durchmesserbemaßung / Radiusbemaßung | `bd` / `br` | Pick the circle or arc, then put the dimension where it reads clearly. |
| Winkelbemaßung | `bw` | Pick the vertex, a point along each ray, and the position of the dimension arc. |
| Maßlinie / Bogenmaßlinie | `bm` / `bb` | For the straight line give start and end. For the arc give centre, radius and start together, then the end. |
| Bezeichnungspfeil > mit Pfeil / mit Punkt | `pf` / `pu` | Place a leader with arrowhead or dot. Give the tip and the far end, then use **Text** separately for a note. |
| Format der Maßzahl… | `bz` | Set units, decimal precision, angular units, decimal separator and trailing zeroes. For a custom dimension label, the **T** field can add text around the measured figure. `#` stands for the number, as in `# mm`. The field persists, so clear it when it no longer applies. |
| Format der Bemaßung… | `bf` | Change text height and offset, arrow size, extension lines and endpoint style, such as arrow, slash, dot or no mark. |
| Strecke messen / Winkel messen / Fläche messen | `ms` / `mw` / `mf` | Give two points for distance, vertex and two ray points for angle, or polygon vertices for area. Read the result in the parameter area. |
| X-Koordinate / Y-Koordinate | `mx` / `my` | Read one coordinate at a point. |

For a plate, use `re` and `k1` to draw an outline with a hole. Pick two corners along the bottom and put the `bv` dimension below them. Choose `br`, pick the hole by its edge and place the dimension clear of the outline. If you need to see the drawing without annotations, **Hilfen > El. ausblenden > Bemaßung** (`ab`) toggles their display. The native plate preserves both dimensions as grouped geometry and text. **Statistik** counts them separately from plain lines.

## Bearbeiten menu

### Selection and groups

Selection is shared by successive operations. A copy can leave its source selected and a hatch can leave its edges selected. Clear the selection deliberately before a different edit. Hidden layers and layers that cannot be edited can affect which geometry is picked.

| Selektion item | Keys | Use |
|---|---|---|
| Alles selektieren / Alles auf akt. Ebene | `al` / `an` | Select the entire drawing or the active layer. |
| Einzelnes El. selektieren | `se` | Pick an individual element. A visible outline may be a group. |
| Mehrere El. selektieren | `sm` | Give two corners of the selection window. |
| El. innerhalb Polygon | `sn` | Sketch a polygon around the objects to select. |
| Elementkette selektieren | `sk` | Start with one element and follow connected edges. At a junction with several branches, inspect the resulting selection. |
| Deselektieren / Selektion löschen | `ds` / `sö` | Remove picked items from the selection or clear all selection. |
| Selektion speichern | `sc` | Write selected objects to a separate drawing. |
| Selektionsfilter… | `sf` | Restrict picks by object kind, colour, line width or pattern. |
| Auto-Selektion | `as` | Toggle automatic selection. The prompt tells you when the operation still needs picks. |
| Sel. voll ausgeben | `sv` | Show selected elements in full during interactive editing. |

**Gruppe > Gruppieren** (`gp`) makes the selected objects one group. **Gruppierung lösen** (`gl`) separates its members. Rectangles, polygons, hatching and dimensions can already be groups when drawn. **Fixpunkt für Gruppe** (`gf`) sets the reference point of a group.

**Element löschen** (`lö`) starts a delete tool. Choose it first, then pick the element that should disappear. **El. auf aktive Ebene** (`ee`) puts picked objects on the layer shown in the window title. Use that to reorganize a drawing without disturbing the coordinates.

### Cutting and joining

| Menu and item | Keys | Use |
|---|---|---|
| Element trennen > Trennpunkt | `s1` | Pick an element, then give the point at which to split it. |
| Element trennen > Trennelement | `s2` | Pick the element to split, then the intersecting cutter. |
| Element trimmen > ein Element | `t1` | Pick the part of the first element that should stay, then pick the cutting element. |
| Element trimmen > zwei Elemente | `t2` | Pick both elements on their retained sides to trim or extend them to their meeting point. |
| Element trimmen > gegen zwei Elemente | `t3` | Pick the two references, then the element to limit between them. |
| Element trimmen > mehrere Elemente / mehrere gegen zwei | `t4` / `t5` | Pick the reference boundary or boundaries first. Trim a set of elements against them. |
| Element runden > ein Element / zwei Elemente | `r1` / `r2` | Set radius **R**. For two edges, pick both and then indicate the side on which the arc centre belongs. |
| Linie fasen > eine Linie / zwei Linien | `f1` / `f2` | Enter the two setback distances **D**. For a corner use **zwei Linien** and pick the two sides to cut back. |
| Polygon glätten | `pg` | Supply the polygon requested by the command and inspect the smoothed result. |
| Neue Attribute | `at` | Change attributes of existing geometry. Set the desired pen first, then choose the command and pick the objects it should affect. |

For a fillet in a rectangular outline, first ungroup the rectangle. Set a radius small enough to fit on both edges. The curved result and the shortened lines are easier to check at a closer zoom. Keep an untouched drawing if you need multiple variants.

### Moving and making copies

Use **Element ändern** to transform the source, or **Element kopieren** to leave the source and transform a new copy. Start the command, select the objects it requests and supply the geometry. If the selection is already active, check it before setting the transformation.

| Item | Element ändern | Element kopieren | Inputs |
|---|---|---|---|
| Verschieben | `äv` | `kv` | Reference point and its new location. |
| Drehen | `äd` | `kd` | Pivot and angle. Follow the start and target direction prompts. |
| Maßst. skalieren | `äm` | `km` | Scale relative to a specified scale. Use the command's reference and scale fields. |
| Skalieren | `äs` | `ks` | Scale the selected geometry about a fixed point. |
| Spiegeln | `äf` | `kf` | Two points on the mirror axis. |
| X/Y-spiegeln | `äx` | `kx` | Use the coordinate-axis mirror variant. |
| Dehnen | `äh` | — | Give opposite corners around the portion to stretch, then a source and destination point. |

**Duplikat** (`du`) duplicates the selection. **mehrfach kopieren > Verschieben** (`mv`) makes a row of copies. Pick the source, give the from and to positions for the step, then enter the number of copies in **N** and press Return. **mehrfach kopieren > Drehen** (`md`) places copies about a pivot. Pick the source, give the pivot, a starting direction and a second direction one step away, then the count. The count of copies excludes the original. **Symbol zerlegen** (`sz`) converts a placed symbol to editable geometry.

## Ebene menu

1. Choose **Neue Ebene…** (`en`) and name the layer.
2. Open **Ebenenaktivität…** (`ea`). **S** controls visibility and **B** controls whether a layer can be edited. Switching **S** off also switches **B** off. Click the layer name to make it the active drawing layer. Check the window title before starting a new object. Creating a layer alone can leave the previous one active.
3. Use **Ebene umbenennen…** (`eu`), **Ebene kopieren…** (`ek`), **Ebene einfärben…** (`ef`) and **Ebene löschen…** (`eö`) for layer-wide changes. Confirm the target in the layer list. To transfer specific geometry, use **Bearbeiten > El. auf aktive Ebene** instead.
4. Save with **alle Ebenen** to preserve hidden layers. Use **aktive Ebene** or **sichtbare Ebenen** in Save As to produce a subset for exchange.

**Hilfen > El. ausblenden** toggles four types independently of layers, **Text** (`ax`), **Bemaßung** (`ab`), **Symbole** (`ay`) and **Schraffur** (`ah`). This helps when selecting edges in a busy drawing. **Zeichnung > Statistik** shows visible and hidden object counts.

## Symbole and Normteil

A symbol library is a separate file, usually `.mclib`. Disk 1 has **Außenarch.mclib** (exterior architecture), **Innenarch.mclib** (interiors), **ETEC** (electrical) and **Fluidik** (fluid power). The suffix can be absent.

### Place symbols

1. Use **Symbole > Bibliothek laden…** (`bl`) to load a library, for example from `BIB:`. Enter the path and filename in the requester.
2. Choose **Zeichnen > Symbol** (`sy`). Select the library and symbol. The preview shows the symbol. During placement a bounding frame follows the pointer.
3. Click the insertion point. The dialog offers alignment with **Objekt** or **2 Punkten** for an orientation based on drawing geometry. Save the drawing as native and keep the referenced library available when reopening it.

The drawing stores the library's name and location. A missing library can leave symbols absent. If the library is found but a named symbol has been removed, MaxonCAD can ask whether to continue loading. For a portable reference, put the library in the program's current drawer, clear **Pfad** in **Bibliothek laden**, press Return and load it by filename before placing the symbols. Reopen with the library available in that context. DXF expands symbols to individual lines. Use this when exchanging bare geometry, or use **Bearbeiten > Symbol zerlegen** for local edits.

### Make and manage a library

1. Draw the geometry. Choose **Symbole > Neue Bibliothek…** (`bo`) and name the library.
2. Choose **Symbol definieren** (`sd`). Pick the geometry and the **Fixpunkt**, the point that will follow the insertion cursor. Enter the symbol name and click **definieren**.
3. Use **Bibliothek speichern…** (`bs`). The full program can write a 2.0 or 1.x library.
4. **Bibliothek umbenennen…** (`bu`), **Bibliothek schließen…** (`bö`), **Symbol umbennen…** (`su`, the menu uses this spelling) and **Symbol löschen…** (`sl`) operate on the chosen library or definition. Keep a copy before changing names already referenced by drawings.

### Insert a standard part

**Zeichnen > Normteil** (`no`) opens **Normteil einsetzen**, with `NOR:` in **Pfad**. Choose the part by file and use its insertion point or align it to an object or two points. **Einstellen > Normteil Vorschau** toggles the preview. The **NOR** drawer on the Extras disk is empty, so you need a MaxonCAD standard-part file of your own.

## Zeichnung menu and file compatibility

| Command | Keys | Effect |
|---|---|---|
| Neue Zeichnung… | `ne` | Open a blank drawing with its own window and layer. |
| Zeichnung laden… | `ld` | Open a drawing in another window. The full release reads its own 2.0, 1.x and DXF drawing exports. |
| Zeichnung hinzuladen… | `hl` | Add another drawing to the current one. In the requester, choose whether to include **unbekannte Ebenen** (new layer names) and **bekannte Ebenen** (existing names). **sammeln in Ebene** collects the incoming objects in a named layer. Check **maßstäb. anpassen** for scale adjustment. Enter the path and name and click **Hinzuladen**. |
| Zeichnung speichern | `sp` | Save the current drawing. Use Save As first to specify a destination or choose a format. |
| Zeichnung speichern als… | `sa` | Explicit filename, format and layer scope. |
| Maßstab ändern… | `mä` | Change the drawing scale. Check the ratio in the output dialog as well. |
| Statistik… | `si` | Inspect counts for lines, curves, groups, symbols and other types, by visibility. |
| Zeichnung ausgeben | — | Open the printer, plotter, PostScript or IFF/TIFF dialog. |
| Info… | `in` | Version and credits. |
| MaxonCAD beenden | `ed` | Quit. Save open work first. |

**Laden** and **Speichern** use different requesters. Enter an Amiga volume such as `Work:`, or a full drawer in **Pfad**, press Return to refresh the directory, then fill **Name** or choose a file in the list. The format button in **Speichern als** controls the actual file type regardless of filename. After Save As, the title takes the saved filename, and the layer keeps its original name.

| Save As format | Use and compatibility |
|---|---|
| MaxonCAD 2.0 | Standard native drawing for 2.5. Conventional suffix `.mcdraw`. Retains native groups, curves, point marks and library references. |
| MaxonCAD 1.x | Older MaxonCAD binary. Use a distinct filename such as `plate.v1`. 2.5 opens these too. Point marks are lost. |
| DXF-Format | Text DXF with coordinates in millimetres. Use `.dxf`. Layer names become uppercase. Point marks disappear, symbols and hatch geometry expand, and elliptical curves and freehand can become polylines. Check the file reopened in the recipient program. |

The older formats lose more than that. A **MaxonCAD 1.x** file brings text back in the standard font. A **DXF** file also loses the font, italic, underline, line width, the hidden state of a layer and slash ends on dimensions.

Files with no extension are common on the Amiga. If you see **Die Zeichnung wurde mit einer neueren Version von MaxonCAD erstellt**, use a newer MaxonCAD version. The included **Rahmen/DINA4-Q** frame and **Beispiele/Bauteil** example are 2.0 drawings without extensions. Open them with **Zeichnung laden**. If MaxonCAD reports **Ein Font zum Nachladen wurde nicht gefunden**, restore the font to `CADFonts:` or use the standard font when offered. Substitution can change the lettering shape or spacing. DXF output has fewer native object types, so a visually similar DXF can have different counts in **Statistik**.

## Page output

The **Zeichnung ausgeben** submenu has four routes. Set the sheet dimensions and page count, choose **alle Ebenen** or **nur sichtbare**, and check the orientation. **Zeichnungsmaßstab** keeps the drawing scale. **ganze Zeichnung** fits the drawing to the page and displays the resulting ratio. **freier Maßstab** accepts your own ratio. **mittiger Ausschnitt** centres the page region. **beliebiger Ausschnitt** or **Ausschnitt mit der Maus wählen** positions it over a specific part of the drawing. Use known dimensions to verify the size of a technical print.

### PostScript and EPS

Open **Postscript…** (`pc`). Enter a destination such as `Work:plate.eps` and press Return to accept the field. Use **EPS Ausgabe** for a vector file with a page box and title. Use **Postscript Ausgabe** with a different destination for a raw page stream. The drawing in both is the same, and the second adds a page eject. These are output files for a viewer, printer or another application.

### HP-GL plotter

Open **Plotter…** (`pt`), then **Plotterparameter**. Set **Gerät** to a path such as `Work:plate.hpgl` to write a file, or to the Amiga device intended for the plotter. Check the paper, origin and pen mapping. The usual layout is landscape paper, 0.025 mm steps (40 plot units per mm), and drawing scale 1:1. Choose **OK** then **Plotten**. Physical plotters may need different resolution, pen assignments and origin. Inspect the file or verify a short test on the plotter first.

### IFF and TIFF page images

Open **IFF/TIFF…** (`if`). Set the path, page, scale and resolution. Select **mittiger Ausschnitt** to centre the drawing on the page. The starting position of **beliebiger Ausschnitt** can crop the picture. Choose **IFF Ausgabe** or **TIFF Ausgabe**, then open the image and check all its edges. A4 at 72 DPI gives a black and white page of 595 × 842 pixels. IFF uses ILBM. The TIFF stores PackBits data and omits a strip byte-count field that some current TIFF libraries require. If an image viewer rejects the TIFF, try IFF or render the EPS.

### Printer

Open **Drucker…** (`dr`). Set the actual graphics-capable driver and paper in Amiga **Printer** and **PrinterGfx** preferences first. In MaxonCAD, **Dichte** is print density, **90° gedreht** rotates the page and **Zeichnungsmaßstab** preserves the drawing scale. If the printable area is smaller than the sheet, use **Ausschnitt mit der Maus wählen** to check the selected region. **Einstellen > wenig Druckspeicher** is the low-memory printing setting. The HP DeskJet driver prints graphics to scale. The Generic driver can crash on graphics.

## Einstellen menu

| Setting | Keys | Use |
|---|---|---|
| Farbe | `c0`–`c9`, `ca`–`cf` | Current colour for subsequent objects. The number of usable colours depends on the screen. The menu and palette can address colours beyond 15 in a suitable mode. |
| Strichstärke / Strichmuster | `d1`–`d6` / `m1`–`m6` | Current width and dash pattern. Use **Neue Attribute** to change existing objects. |
| Bildschirmauflösung… | `ba` | Screen mode and number of colours. Higher resolutions can make text and curves easier to place. |
| Farben ändern… / Farbe Zeichenfläche… | `fa` / `ff` | Edit the palette or choose the drawing area's background. |
| Darstellung > dünn / schnell / hochwertig | `qd` / `qs` / `qö` | Change drawing display between thin, fast and high quality. Use high quality to inspect line appearance. |
| Fangbereich… | `fg` | Set pick tolerance. Enlarge it for hard-to-hit strokes, or reduce it to distinguish close lines. |
| Funktionstasten… | `ft` | Choose one of F1–F10 in the plain, **SHIFT** or **ALT** row, then edit **Belegung**. **löschen** clears the assignment and **OK** accepts it. |
| Icon speichern | `is` | Control the Workbench icon written on saving. |
| Backup beim Speichern | `bk` | Toggle the backup file when replacing a drawing on save. |
| Fenstermenue | — | Toggle the window menu. |
| Workbench | `wb` | Workbench toggle. Use the screen-depth gadget to switch between the CAD screen and Workbench. |
| wenig Druckspeicher | — | Lower-memory printing mode. |
| Normteil Vorschau | — | Toggle the preview for standard parts and symbols. |
| Einst. laden… / Einst. speichern… | `el` / `es` | Load or save a CAD settings file. The requester defaults to `MaxonCAD_2.5.config` in `S:`. You can specify another writable path. This is separate from the drawing. |

AGA and graphics-card modes can show up to 32 colours. Under Kickstart 1.3 or ECS, 32 colours only work in low resolution, with at most 16 in high resolution or high-resolution interlace. More colours can slow drawing. Use a readable contrast between the cursor, strokes and background.

### Hilfen > Tablett

**Digitalisieren** (`td`) turns digitizing on or off. **Tablett eichen** (`ts`) calibrates the tablet.

- Disk 2 has `tab_ca4`, `tab_ca3`, `tab_pod`, their command files and A4/A3 overlay drawings in **Tablett-Treiber**. Choose the driver for the connected tablet. With Podscat turn off its built-in mouse emulation when running the MaxonCAD driver.
- Print the appropriate overlay at **1:1**, using multiple sheets if the printer cannot cover the area. Fit the overlay and align it so that its printed command cells match the input positions. The Podscat uses the A4 overlay against the upper edge and leaves the lower third free.
- Start **Tablett eichen** with the mouse for the first point pair, then follow the calibration prompts. With a pen tablet, Alt plus the pen button simulates the right mouse button for the pick function. The overlay's ISEL fields are for a special edition.

## When a drawing looks wrong

- **A click missed a line.** Turn off the grid, zoom in, or increase **Fangbereich** slightly. Pick text by a letter stroke rather than inside its bounding rectangle.
- **The next command changed the wrong object.** Use Undo once and check for an old selection or an active filter. Clear the selection before repeating the command.
- **A layer, annotation or hatch disappeared.** Check the active name and the **S** visibility switch in **Ebenenaktivität**, then the object toggles in **Hilfen > El. ausblenden**. Check **Statistik** to tell hidden geometry from geometry lost on conversion.
- **A symbol is absent on reopen.** Restore the named library to the path the drawing used. Load the library before inserting new symbols and resaving.
- **Hatch crosses a corner.** Check the selected boundary and use exact intersections. A separately entered hatch polygon works when visible lines extend beyond the intended region.
- **A printed part is the wrong size.** Compare the drawing scale and the page scale, and check for automatic fit in both MaxonCAD and the viewer or printer receiving its output.
- **A file opens but will not save.** Check that the destination volume is writable and that the executable is the full `MaxonCAD`. The 2.5 demo opens drawings and refuses drawing, DXF and library saves. Plotter and page-file export require the full edition.
