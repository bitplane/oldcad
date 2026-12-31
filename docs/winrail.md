# Using WinRail 5.0 (Windows 95, 2001)

[![A railway bridge over a farm lane](pictures/winrail.png)](https://youtu.be/IkpQHWCNX7U)

WinRail lays out model railways using libraries of real track pieces. Gunnar Blumert wrote it. Dirk Frieborg wrote the original help, which Blumert revised for version 5. The main drawing is a plan with connected track, height at track ends, scenery, wiring, notes and dimensions. The same plan can provide a 3D view, a tiled printout and a list of parts to buy.

This guide uses the German menu labels of the 5.0 shareware edition. The less common commands are described from its built-in **Hilfethemen**, the accompanying **Handbuch.rtf** and the compiler manual **Partcomp.rtf**.

There's a [film of drawing a railway bridge over a farm lane](https://youtu.be/IkpQHWCNX7U) in it.

## Start WinRail

1. Install into a new writable folder. The period manual lists Windows 95, 98, Me, NT with the Windows 95 shell, and 2000. The original Wise setup launcher is 16-bit. The installed `WinRail.exe` is a 32-bit Windows program.
2. Configure a default printer in Windows before launching WinRail. A file-only printer is sufficient. WinRail reads the printer even when you just want to draw. An error mentioning **PrintDialog1.Copies** and **kein Standard-Drucker** means it could not get the default printer.
3. Start `WinRail.exe` from its program folder. Dismiss **Info zu WinRail**. The shareware edition shows this notice on exit too.
4. If the part strip is empty, choose **Element → Bibliothek laden…** and open `H0\Demo.blb`. The demonstration library is H0. Double-check the library name and manufacturer under **Element → Informationen…** when you switch systems.
5. If **Währungs-Umrechnung** appears, the file and Windows use different currency symbols. Review the direction of conversion before entering a rate. A rate of 1 preserves the numeric values for a drawing exercise. Use the appropriate rate when pricing a real layout. The demo library and example plans use DM.

The installed program, its Windows Help and the 3D viewer run in Wine 11, but the 16-bit installer reports an error there. Set up a PostScript file printer in Wine first. The 3D viewer needs OpenGL, for which Mesa's software OpenGL is enough. Without it the view stays black. Keep `WinRail.hlp` and `WinRail.cnt` together beside the program.

When upgrading from an earlier WinRail, install to a new directory. The first run can copy earlier preferences and `Bestand.DBF`, the stock database. Before uninstalling the older edition, copy any plans, libraries and source files you want to keep out of its install folder.

## Read the work area

Below the menus are file buttons, the tools, the alignment palette, and the **A**, **B**, **H**, sleeper and layer buttons. The part strip (**Auswahlleiste**) has thumbnail tiles and its own scroll controls. The alternative **Auswahlfenster** is a floating parts window. Hover over a tool for its name. With **Hilfe → Symbolbeschreibungen anzeigen** off, these tooltips are hidden.

The rulers and lower-left status fields show the pointer position. With the default coordinate convention, x increases right and the ruler's y increases down from the top-left corner. The status bar names the current tool or part. Use **Ansicht → Eigenschaften → Oberfläche** to set the board's horizontal and vertical working limits in millimetres. The default is 4000 × 2000 mm. The maker gives a maximum working area of 30 × 30 m.

The **Zoom** box is a scale denominator. Enter `10` and press Enter for 1:10. A smaller number enlarges the plan. **Ansicht → Vergrößern** and **Verkleinern** also work with **+** and **−**. The current scale and layer visibility matter when printing. **Übersicht** gives a miniature plan. Click to jump to a region or drag its viewport rectangle to pan. The arrow keys move the canvas pointer and Enter acts like a left click. Ctrl with an arrow moves faster.

## Lay two connected straights

1. Use **Datei → Neu** for a blank plan. In the H0 demo library select the first straight, **Fl-6101**, a 200 mm part. Its tile is near the left edge of the part strip.
2. Choose **Werkzeug → Element platzieren** (**E**) and left-click well inside the board. For an exact location, Ctrl-click and fill in **Element platzieren**. Select the centre or the bounding-box corner to which the x and y coordinates apply.
3. WinRail switches to **Schiene anlegen** (**S**) when a track part is placed. Move over a free end until the pointer indicates attachment and click. A second straight appears and the joint has a small circle. The trailing end stays free. To start another disconnected stretch, choose **Element platzieren** again.
4. Select **Markierungspfeil** (**M**) and click either straight to select the connected stretch. Hold Shift to add items to a selection. Drag the stretch to move it, or hold Shift while dragging for horizontal or vertical motion.
5. Set a different part in the strip while using **Schiene anlegen** to attach a curve or turnout. **Element → Anschluß tauschen** (**N**) cycles which end of the latest attached part is used. **Werkzeug → Anschlüsse tauschen** (**A**) works on a part already in the plan. Use this when a curve points the wrong way or a turnout is attached by the wrong leg.

If two free ends are already coincident and aligned, select **Schienen verbinden** (**V**) and click the joint. If they are separate, click the end on the stretch to be moved and then the destination end. WinRail moves the first stretch. **Ansicht → Eigenschaften → Toleranzen** controls the distance and angle allowed. **Verbindung trennen** (**T**) removes just the chosen joint. **Schiene lösen** (**L**) disconnects all joints of the chosen piece. The geometry remains in place, so adjoining ends can look coincident even after disconnection.

**Isolierung** (**U**) changes the electrical state of a selected joint. Each click cycles the mark through both rails isolated (cross), one rail isolated (one of two directional marks), and ordinary joined rails (circle). The attached pieces stay connected for selection and movement. This makes it possible to mark isolation for a block boundary without breaking the drawing into two movable stretches.

## Draw a line, a box and annotations

1. Open **Element → Eigenschaften… → Linien**. Set **Lötaugen-Durchmesser** to `0` for an ordinary line. A positive value makes a wire with solder pads. Set **Breite**, **Farbe** and **Mausfang** for width, colour and snap. **Vorgabe setzen** applies the values to new objects. If Ctrl+A leaves a value in an older dialog field, use Home then Shift+End to replace the whole field.
2. Choose **Werkzeug → Verdrahtung** (**G**). Left-click a start, left-click any bends, then right-click the final point. For a box, click three successive corners after the start and right-click back on the start. Use the same snap point to close it exactly. Shift constrains segments to horizontal or vertical. There is one object for the whole chain of segments.
3. When asked **Farbe bezeichnen**, give the colour a short name. WinRail can show this name like a part number and uses it to total wire lengths in the parts list. Switch off the appropriate global label with **A** or **B** if you want uncluttered linework. **Element → Eigenschaften → Allgemein** controls whether the individual object's labels are eligible to display.
4. With **Markierungspfeil**, select a line and drag one of its vertices to reshape it. An ordinary drag on a selected object moves the whole object.
5. **Textfeld** (**X**) places a text box. Ctrl-click to enter the text immediately, or edit it later on **Element → Eigenschaften → Textfelder**. Use the **Schriftart** dialog and its rotation control to rotate the text. **Beschriftung verschieben** (**B**) instead drags an attached article number or description relative to its part.
6. **Bemaßung** takes two clicks and places a dimension between the points. It uses the line snap and can snap to track connectors when the cursor changes near an end. The **Bemaßungen** properties set the font and can flip the text 180°. Use a TrueType font for rotation.

For a group, select its members with Shift-click or a dragged selection rectangle and choose **Element → Gruppieren**. **Gruppierung aufheben** restores individual selection. The pointer chooses by an object's bounding rectangle. Repeated clicks at the same place cycle through overlapping objects. Change the paint and pick order with **Nach vorne stellen** or **Nach hinten stellen**.

## Use heights, terrain and the 3D viewer

A track can have different heights at its connection points. Use **Werkzeug → Höhe** (**H**) and click the end mark. Enter the height in millimetres and use **Höhe anzeigen** to give that point a label. The global **H** toolbar button controls label visibility. For a grade, click the far end of a simple connected stretch, enter its target height and enable **Steigung errechnen**. With two 200 mm straights and 20 mm at the far end, the joint comes to 10 mm. Setting height without the grade option can lift the whole connected stretch. Inspect the other end and the joint before relying on the result. The manual says grade calculation follows an unbranched path and turnouts and crossings must be level. For buildings and other non-track objects, height is also available in **Element → Eigenschaften → Allgemein**.

A quick way to shape the ground:

1. Set the board size in **Ansicht → Eigenschaften → Oberfläche**.
2. Draw a closed line around the area to raise. Set its height, select the line and choose **Spezial → Geländehöhe anpassen**. The documented operation fills the bounding rectangle of a closed line. For an open line it adjusts the ground beneath the line. The line can live on a separate layer so the outline can be hidden in the finished plan.
3. For local edits choose **Werkzeug → Landschaft**. Double-click a location or right-click and choose **Punkt einfügen…**. Select a height and colour. Holding Ctrl when double-clicking uses the last point settings. WinRail adds a row or column when it needs one and interpolates between the resulting grid intersections. The line snap controls spacing. The manual suggests 100 mm for rough work. Use finer snap to pick the points made by **Geländehöhe anpassen**, whose snap is at most 10 mm.
4. Drag a selection rectangle in the landscape tool to edit multiple points. The context menu can insert or edit, shift heights or RGB values while retaining differences, colour by a height-to-colour table, or delete points, rows and columns. Deleting a single grid point removes its row and column. The outer corner rows and columns are retained. Switch back to **Markierungspfeil** when finished to restore ordinary plan tools.
5. Open **Ansicht → 3D-Ansicht**. Drag the **Rotation X**, **Y** and **Z** sliders. The first button toggles land, **A/B/H** toggle article, description and height labels, and the sleepers and axis cross each have a toggle. Use the layer button to choose visible layers. The other buttons show page outlines, enable cutting planes, set land and axis display, and toggle the whole-plan view. Turn the whole-plan view off to use the zoom slider. **Immer oben** keeps the window above the plan.
6. For a section or cutting pattern, enable the cutting planes. If the view vanishes, move the left, back and bottom sliders to their minima and the right, front and top sliders to their maxima. Bring the planes in around the section you want. The manual suggests an X rotation of 90° for one set of cross-sections and a further Z rotation of 90° for the perpendicular set. The second toolbar has print, margins/overlap and copy at printer resolution.

**Spezial → Rampe/Sockel…** makes a ramp or plinth from a selected object or stretch. Set the base below the lowest selected part, the extra top width, slope angle (5° to 90°) and upper and lower side colours. The result is a separate terrain-related object. This lets you keep a road-shaped ramp after deleting the track used as its template.

## File and Edit commands

| Command under **Datei** | Use |
| --- | --- |
| **Neu** | Start a blank plan. Confirm what to do with changes in the current plan. |
| **Öffnen…** | Open an editable `.ral`. Both names of the supplied 3D example and fresh 5.0 saves opened. |
| **Speichern** and **Speichern unter…** | Save the editable plan as **WinRail-Dateien (*.ral)**. Save As also writes BMP, PCX, JPG, PNG, WMF, EMF and AutoCAD DXF. Choose the type explicitly before entering the filename. The dialog can remember the previous export type even if the filename has `.ral`. |
| **Automatisches Speichern…** | Set the automatic-save interval or turn automatic saving off. Give the plan a filename first and use ordinary Save before closing. |
| **Hinzufügen…** | Add another RAL to the current one. The incoming objects act as a selected group so you can position them with the arrow. |
| **Drucken…** and **Gespiegelt drucken…** | Print the current zoom, display and layer settings, normally or mirrored. Use all pages, a range, or a selection when offered. The PostScript file printer produced a 2D print file. |
| **Seite einrichten…** | Choose the printer and paper settings, enter margins and set tile overlap under **Überlappung**. Turn on **Ansicht → Seitenvorschau** to check page rectangles before printing. |
| Recent files and **Beenden** | Open a recent plan or close the program. |

Use RAL for future editing and the exports for sharing the drawing's appearance or exchanging plan geometry. Check the edges of reopened raster exports. They can lose a line or a caption at the bottom edge. WinRail's PCX output uses a packed 24-bit image and WinRail can insert it again. Some other PCX readers reject it. DXF is export only. It writes drawing entities and blocks, so keep the RAL for track joints, electrical insulation, terrain and planning data. Press **Home** and **Shift+End** to replace a Save As filename if ordinary selection fails.

| Command under **Bearbeiten** | Use |
| --- | --- |
| **Rückgängig** and **Widerrufen** | Undo with Ctrl+Z, redo with Ctrl+Shift+Z. Set the undo depth in **Ansicht → Optionen**. |
| **Ausschneiden**, **Kopieren**, **Einfügen**, **Löschen** | Cut, copy, paste and delete selected objects. These commands use Ctrl+X, Ctrl+C, Ctrl+V and Ctrl+Delete. |
| **Inhalte einfügen…** | Paste a format of your choice from the clipboard. The help describes inserting an editable OLE object from a compatible application. |
| **Objekt einfügen…** | Create or insert an OLE object from a registered provider. Double-click an inserted OLE object to invoke its editor. Finish editing via the provider's return-to-WinRail command when it opens in place. The installed OLE providers determine the choices. |
| **Grafik einfügen…** | Import BMP, PCX, WMF, EMF, JPG, PNG or GIF as a graphic. Choose the file and click in the plan to place it. For a problematic PCX, convert it to BMP first. The PNG and PCX file formats stay useful as external copies. |
| **Suchen…**, **Ersetzen…** | Find plan objects by part and select one or all matches. Replace with parts from the current library. A replacement with different geometry can break the old connections. |
| **Alle Gebäude/Schienen/Linien/Verdrahtungen/Textfelder auswählen**, **Alles auswählen**, **Auswahl umkehren** | Select by type or select the entire plan. Invert selection to work on everything outside the chosen set. |

## View settings and drawing tools

**Ansicht** also toggles the vertical and horizontal rulers (**Vertikales Lineal**, **Horizontales Lineal**), floating toolbar (**Bewegliche Werkzeugleiste**), part strip (**Auswahlleiste**), parts window (**Auswahlfenster**) and status bar (**Statuszeile**). **Seitenvorschau** shows printable page divisions. **Nur Böschungen** displays the beds or embankments instead of track detail for work such as cutting templates. **Optionen…** controls the part-strip tile size and the number of undo steps.

| Tab in **Ansicht → Eigenschaften** | Use |
| --- | --- |
| **Oberfläche** | Working board size, single/double/filled rail display, sleepers and highlighting fixed parts. |
| **System** | Metric or inches, fast or slow drawing for arcs and flex, selected-object appearance and choice of Delete versus Ctrl+Delete. If arcs disappear, try WinRail's own drawing mode. If flex drawing fails or looks wrong, try its slower drawing mode. |
| **Beschriftungen** | Global fonts and visibility for article numbers, manufacturer marks, descriptions and heights. Individual labels must also be enabled on their objects. |
| **Gitterlinien** | Grid intervals, colour, width and front/back placement. The drawing grid and the line snap are separate settings. |
| **Layer** | Choose visibility and name up to 256 drawing layers. A new plan shows only layer 000, so an object moved to another layer disappears until you show that layer. To edit a name, click its row and then click the name again. A double-click is a different action. |
| **Sounds** or **Töne** | Assign WAV files to program events. |
| **Toleranzen** | Adjust picking and join tolerances, including connector distance and angle. A small mismatch between pieces can accumulate around a loop. |
| **Seitenzahlen** | Set page numbering and its position. |
| **Böschungen** | General display for embankment edges and their line colour and width. |

Set **Vorgabe setzen** when you intend to use the settings in new plans. **Standardwerte wiederherstellen** returns to factory settings. The current document also carries plan-specific settings.

The **Werkzeug** menu and toolbar share the same tools. Keys apply when the canvas has focus.

| Tool | Use |
| --- | --- |
| **Markierungspfeil** (M) | Select and drag items or connected stretches. Shift adds to a selection. |
| **Beschriftung verschieben** (B) | Move an attached label while keeping its offset relative to the part. |
| **Element platzieren** (E), **Schiene anlegen** (S) | Place the current library part independently, or attach it to a free end. |
| **Textfeld** (X), **Verdrahtung** (G) | Place editable text, or draw a chain of line or wire segments. Right-click finishes the chain. |
| **Flexgleis einfügen** (F), **Flexgleis formen** (O) | Insert flexible track between existing ends, then adjust its curve handles. |
| **Schienen verbinden** (V), **Verbindung trennen** (T), **Schiene lösen** (L) | Join compatible ends, disconnect a single joint or disconnect a part from all its neighbours. |
| **Anschlüsse tauschen** (A) | Cycle the connector used on a previously placed switch, curve or other part. |
| **Isolierung** (U) | Cycle electrical isolation at a joint. |
| **Höhe** (H), **Landschaft** | Set connector or object height and grade, or edit the surface grid. |
| **Element duplizieren** (Z) | Pick an existing item as the current part for the placement and attachment tools. |
| **Bemaßung** | Pick two points for a measurement. |
| **Zoom** | Activate the magnifying tool. The scale box, +/− and Overview provide direct ways to control scale and position. |

## Element commands and properties

**Bibliothek laden…** reads a `.blb` part library. **Bibliothek konfigurieren…** hides seldom-used parts from the chooser. The change belongs to the library, and recompiling it can restore the parts. **Bauteile-Compiler starten** opens the current library's source in PartComp if its matching `.bdf` is present. **Informationen…** shows library version, name, author, date, currency, manufacturer and supplier as provided by the library.

**Element drehen** (**D**) rotates the selection about its common centre. **Anschluß tauschen** (**N**) is for the last attached piece. **Ausrichtung…** and the alignment palette align either edge, centre horizontally or vertically, or distribute the selected items with equal spacing. Joined track moves as one stretch. Fixed objects can contribute to the bounds and stay in place. **Verschieben…** moves the selection by entered X and Y offsets in whole millimetres. Positive Y moves down the plan. Do not type a decimal point: `100.5` moved the selection 1005 mm. **Spiegeln** adds a mirrored copy beside the right edge of the selection and keeps the original, so delete the original if you only wanted the mirror image. Mirroring an asymmetric track part needs a matching counterpart in the plan or library, such as the opposite turnout. WinRail prompts if there are several candidates. **Nach vorne stellen** (**R**) and **Nach hinten stellen** (**I**) change overlapping items' display order. **Farbe…** colours existing items by layer or height. **Gruppieren** and **Gruppierung aufheben** change how items are selected and moved together. Joining rails also works within a group.

Open **Eigenschaften…** (**C**) to edit a selection or change defaults. **Vorgabe setzen** changes new items. For batch edits, choose the fields on **Filter** and enable applying properties according to the filter for the selection.

| Properties tab | Use |
| --- | --- |
| **Allgemein** | Item identifiers, label eligibility, relative position and angle, layer, fixed flag and price. For ordinary items set height here. Enable new-item height equal to ground to place buildings on terrain. Track and track-like buildings with connectors use the Height tool. |
| **Gleise** | Track fill and colour, ballast shoulders, sleepers, grade and the circle, cross-stroke or other display at joins. Sleepers also have a global switch. |
| **Flexgleise** | Article and description, supplied stock length and price, curve iteration depth and optional caches for centreline and full-width points. A finer curve costs memory and drawing time. |
| **Linien** | Colour, width, solder-pad diameter, snap and colour names. The same snap is used by dimension and terrain tools. |
| **Textfelder** | Text and font. The manual describes macros for date/time, total price and filename or path. Use literal text when a portable label is wanted. |
| **Bemaßungen** | Font and text orientation for dimensions. |
| **OLE-Container**, **Metafile**, **Bitmaps** | Inspect the imported object, original and current dimensions, and whether it scales with zoom. Graphic-specific tabs can save or replace the graphic and offer screen or printer original sizing. |
| **Filter** | Choose which properties apply to a multiple selection. Check the boxes for the changes you intend to make, such as layer with height left alone. |

## Flexible track and layout generators

- **Flexgleis einfügen** connects two existing open ends. For a free end use a temporary ordinary piece as an anchor, then take it out after insertion. **Flexgleis formen** shows the Bézier control lines for a picked flex piece. Adjust the handles along the end tangents. With **Schienen verbinden**, Shift when picking a flex piece lets it change shape while the other stretch stays in place.
- **Spezial → Flexgleis formen…** constructs a new straight or curved flex piece by length or radius and angle. Confirm the dialog and click where to place it. It is distinct from the tool of the same name that reshapes an existing piece.
- **Gleisübergangsbogen…** constructs an easement into a curve. Set radius, **Winkel**, **Bogen** and left/right direction, then place it with a click. For example, use 285 mm, 15°, 30° and **links**. The result is saved as flex track. The help includes Thomas Rödel's discussion of transition geometry and setting out the physical curve.
- **Gleiswendel…** designs a climbing helix. Choose a fixed or flexible radius, entry/exit angle, total rise, rise per turn and winding direction. The dialog can print the computed values for cutting supports.
- **Parallelgleise…** works from a selected unbranched stretch and makes a parallel stretch at the entered centreline spacing.
- **Gleisverbindung/Harfe** builds a crossover between parallels or a ladder of 2–100 parallel yard tracks using turnouts. Choose the spacing measured centre to centre. Geometry limits how close the tracks can be. Inspect **Benötigtes Ausgleichsgleis** for the required adjustment piece.
- **Gleislänge** sums selected track lengths. The documented result counts the paths through a double-slip crossing.
- **Kreise schließen…** controls automatic gap search. It can restrict radii and direction, specify which radii to prefer and enable or disable filling an oval with a mix of straights and curves. With **Schienen verbinden**, the search can fill a loop when its ends already belong to the same stretch. Hold Ctrl at the second endpoint to ask for fill between independent stretches.
- **Grundplatte laden…** reads an earlier `.gpl` board outline and adds it as ordinary linework. Save a RAL to keep the result in the editable plan. The historical GPL file was edited outside WinRail.
- **Geländehöhe anpassen** and **Rampe/Sockel…** build ground and ramp geometry from selected objects, as described above.

## Check quantities, stock and prices

**Statistik → Stückliste…** shows parts and the total cost of the current plan. **Bedarf…** shows what remains to buy after subtracting stock. **Bestand…** shows existing stock. These dialogs have a print tab and can copy report rows to the clipboard. The main data files are the plan's RAL, the BLB library and `Bestand.DBF` in the program directory.

Use **Bestand editieren…** with the right library loaded. Enter the quantity already owned and the current price for each article. Click **OK** to record the edits. To update the prices in a plan already drawn, choose **Preise in Layout übernehmen** and save the RAL again. Repeat with each library used in that plan. For example, a shed at 12.50 remained at that price in the original plan. Editing stock to 3 at 14.50 and applying prices created a second plan with the same geometry and a 14.50 report row.

Library parts may be supplied in packs. The compiler's `PPP` parameter gives pieces per pack and `Preis` then gives the pack price. The parts report can show the quantity of packs and the quantity of actual items needed. Flex track can likewise have a supplied length and price. The manual says its estimate allows for total length and omits cutting waste. Wire lengths use the name assigned to the colour.

## Make a part library with PartComp

PartComp 3.0 is separate from the layout editor. Keep `PartComp.exe`, `PCLib.dll` and the optional console `pcc.exe` with WinRail. The demo compiler accepts a library containing one part. The included multi-part demo library can be used in WinRail. The manual also describes a building-library compiler bundled with full WinRail and a separately supplied complete compiler. To make a library, start PartComp and create or open a plain-text source file. Use the same base name for the source `.bdf` and compiled `.blb`. Put both in a writable directory. If WinRail has already loaded the corresponding BLB, **Element → Bauteile-Compiler starten** opens the BDF directly.

The following original part gives a rectangular 2D footprint with a middle line and a box in 3D. BDF uses millimetres, angles in degrees and a period for decimals. Use plain text without rich-text formatting.

```text
Header
  Name=Plain structures
  Currency=$
  Version=1
EndHeader

Haus "SHED01" "Shed"
  Rechteck 0 0 160 100
  Linie 80 0 80 100
  Preis 12.50
  PPP 2
  3DSquare
    0 0 0 Hellgrau
    160 100 80
  End3D
EndHaus
```

In PartComp, **Datei** has New, Open, Close, Save, Save As, **Compilieren** (Ctrl+F9), Print, Printer Setup, Exit and recent sources. **Bearbeiten** provides the text editing actions. **Fenster** cascades or tiles the source windows, arranges the icons, minimises or closes all sources, changes the editor font and jumps to a listed source. PartComp's **Hilfe** opens its own help or version information. Use **Compilieren** or run `pcc SHED.BDF` from a command prompt. The compiler writes the BLB next to the source. Load that BLB in WinRail and use the part strip to place the part. WinRail can reload a library changed by a compile.

**Partcomp.rtf** documents stock straights, arcs, regular and curved turnouts, three-way turnouts, crossings, double slips, turntables, transfer tables, custom connectable track and structures. A stock part needs a quoted article code and description. Custom track also needs geometry and explicit connector positions and headings. A shape can have extra lines, arcs, fills and separate 3D blocks. The 3D primitives include lines, triangles, quadrilaterals, polygons, boxes, discs, cylinders and spheres. The source can include other source files and has German, English and Dutch keyword sets. Keep the opening and closing keyword of a block in the same language.

## Help and common problems

**Hilfe → Hilfethemen** opens the contents, introduction, menu reference, FAQ and easement notes. Dialog **Hilfe** buttons are contextual. **Symbolbeschreibungen anzeigen** switches tooltips, **Bestellformular…** opens the bundled order text and **Info…** gives the version and author. In Wine, its Windows Help viewer shows the original contents.

| Symptom | What to check |
| --- | --- |
| Startup reports **kein Standard-Drucker** or a `PrintDialog1.Copies` exception | Install a working Windows default printer. A local file-only PostScript printer is enough. |
| Parts strip is empty or shows the wrong system | Load the intended BLB and check **Element → Informationen**. |
| Selecting a single rail moves its neighbours | It belongs to a connected stretch. Use **Verbindung trennen** or **Schiene lösen** before moving it alone. |
| Track ends meet visually but never attach | Use the attachment or join tool. Check that the ends are free and the spacing and headings are within tolerance. Try the alternate turnout connector if necessary. |
| Labels, sleepers or heights are absent | Turn on the global control and enable the corresponding item property. |
| Save As made a file that WinRail cannot open | Choose **WinRail-Dateien (*.ral)** in the type list for an editable save. Use **Grafik einfügen** to place a supported picture export. |
| 3D view is black, or a cut makes the plan disappear | Check OpenGL first. For a clipping problem open all cutting planes again, then narrow the section. |
| Prices in the report differ from the edited stock list | Confirm the conversion rate and currency, then run **Preise in Layout übernehmen** with the correct library and save. |
| Zoom number changes without changing the drawing | Press Enter in the zoom field. Check the current scale before printing. |
| Some curves disappear under an old display driver | In **Ansicht → Eigenschaften → System**, try WinRail's arc renderer and slower flex mode. |
