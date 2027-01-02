# Using Malz++Kassner CAD 4.7 (Windows, 1999)

Malz++Kassner CAD is a 2D drawing and drafting program for 32-bit Windows (95 and NT), made by Malz++Kassner of Braunschweig, Germany, the maker of the later CAD6. This manual is about **CAD 4.7 Professional** in its German shareware test version. Menu words are given in German in bold, with the English meaning.

Words in quotation marks are the program's own.

## The test version: it no longer saves

The test version had a fixed end date. Today it says at every start:

> "ACHTUNG! - ACHTUNG! - ACHTUNG! Die Testfassung dieses Programmes ist Ende Juni 2000 abgelaufen! Es ist NICHT MEHR MÖGLICH, Dateien ZU SPEICHERN, unverfälscht zu drucken oder in die Zwischenablage zu kopieren! ..."

(The trial ran out at the end of June 2000: it can no longer save files, print unaltered or copy to the clipboard. The notice adds that using it more than 30 days without unlocking is not allowed, and that it works fully again once unlocked.) **Gesperrte Version** ("locked version") is written in red over the drawing. So you can open, import, look, measure and draw, but **your work is lost when you quit**.

| You try | What happens |
|---|---|
| **Datei > Speichern** | the file box and the details box appear as usual; at **OK**: "Demoversion oder gesperrte Version. Speichern nicht möglich." |
| **Datei > Drucken** | "Demoversion oder gesperrte Version. Der Ausdruck wird mit einem Gitter versehen!" (a grid is printed across it), **Weiter** (continue) or **Abbruch** (cancel) |
| **Export > DXF** | after the objects are chosen: "Demoversion oder gesperrte Version. Speichern nicht möglich." No file |
| **Export > Erweitertes Metafile** | after the file name: "... Das Metafile wird mit einem Gitter versehen!"; on **Weiter** the file is written, with the grid |

Unlocking is under **Hilfe > Bestellen & Freischalten** (order and unlock: **Benutzername**, user name, and **Freischalt-Code**, unlock code, from the maker). Saving as the full version does it is described under [Saving](#saving-full-version).

## Starting

### Installing
The test version comes as one self-extracting ZIP archive (an unzip tool can open it too). Unpack it and run `install.exe`. Choose **Komplett-Installation** (full installation), **Weiter**, and **Überspringen** (skip) for the unlock disk and for the desktop shortcut. It installs to `C:\mkcad4`; the program is `mkcad4.exe`, sample drawings are in `C:\mkcad4\zeichnung`.

Under Wine:
- run setup and program with a German locale (`LANG=de_DE.UTF-8`); without it setup stops with "Fehler MKUNZIP (28)";
- use an ordinary window manager rather than a Wine virtual desktop;
- if menus open but clicks or drags are ignored, set the string `GrabPointer` to `N` under `HKCU\Software\Wine\X11 Driver`.

### The boxes at start
In turn: "WICHTIGER HINWEIS!" (important note: ask the maker for the current version), the "ACHTUNG!" notice above, **Bestellen & Freischalten** (leave with **Abbruch**), and the welcome box "Willkommen zu CAD 4.7!" with buttons for the **Tour** (videos), the **Tutorial**, the **Referenz** and **Weiter**. Untick **Zeige diesen Dialog beim Programmstart** to drop the welcome box.

## The screen

- **Menu bar**: Datei, Bearbeiten, Konfiguration, Gestalten, Zeichnen, Geometrie, Trimmen, Beschriften, Bibliothek, Extra, Hilfe.
- **Top bar**: pointer, new, open, save and print buttons; then list boxes for the current **layer** (*Zeichnung*, "drawing", at start), **pen** (*\*Standard*), **coordinate system** (*Maßstab 1:1, Millimeter*) and a further *\*Standard* setting.
- **Leiste** (toolbar, floating at the left): buttons for snap modes and drawing aids, a large button picturing the current command, then line widths and pens.
- Rulers, and the drawing area with the sheet as a dashed pink frame carrying its number. A new drawing is one A4 sheet upright, scale 1:1, millimetres. **The origin is the sheet's lower left corner**, x to the right, y up.
- **Übersicht** (overview) window, and the **Ratgeber** (adviser), which lists hints for the current command.
- **Status line**: x and y (also dx, dy, l for length and w for angle while drawing), memory used, **Befehl=** (current command) and **Eingabe=** (what the program is waiting for). **Read Eingabe= whenever you are unsure what to do.**

The title bar shows the file name, *(Namenlos)* for a new drawing, and `*` when there are unsaved changes. Numbers are shown with a decimal **comma**.

## The basics

### Choosing commands
Menus open with a click. A letter at the right of a menu entry is also a hotkey that pops up that submenu **at the mouse pointer** (have the pointer over the drawing): **L** line, **G** tangent, **P** polygon, **K** circle, **O** arc, **R** hatching, **I** construction line, **W** move/copy, **D** rotate, **U** move points, **T** trim object, **F** trim area, **X** text, **M** dimension, **Y** block, **V** layer management, **Z** zoom. Then type the number or letter of the entry. A command stays active, so you can repeat it, until you choose another.

### Mouse
- **Left click**: give a point or pick an object.
- **Right click** while input is under way ends or cancels it. With nothing under way it opens the **graphic menu**, a window of icons; close it with its close button. What the right and middle buttons do can be changed under **Konfiguration > Optionen > Maustastenfunktion**.
- **Esc** takes back the last point entered.
- **Space** redraws the window.

### Choosing objects
When the status line says **Objekte wählen**:
- click an outline: that object is taken and the command runs at once;
- hold **Strg** (Ctrl) and click several; the command runs when you release Strg;
- hold **Umschalt** (Shift) and give two corners: everything in that area (**Umsch+F6** switches whether objects only partly inside count);
- **F10** or **Umsch+Q**: everything; **F11** or **Q**: the previous selection; **F12**: the permanent selection.

If two objects lie under the pointer, a small box **Objekt wählen... (1 von 2)** appears at the bottom, showing layer and pen: **Nächstes >>** and **<< Vorheriges** step through them, **OK** takes one.

### Snapping
**Hold Umschalt while clicking a point** to snap to a point of an object. **F6** keeps snapping on. **Extra > Fangmodi** sets what is caught: **Mittelpunkt** (centre, midpoint), **Quadrant**, **Kante** (any point on an outline), **Eck-/Endpunkt** (corner, end), **Schnittpunkt** (intersection), **Geometrie** (construction geometry), **Markierung** (point mark), **Sonstiger Punkt** (other), **Relativ** (a point relative to a caught one). In the submenu they are numbered 1 to 9, **0 Fangen aktiv** (F6) is the permanent switch, **A Dialog** and **B Parameter editieren** (radius and tolerance) follow. At the start **Eck-/Endpunkt, Schnittpunkt, Geometrie** and **Markierung** are ticked. The toolbar has buttons for them too.

### Typing coordinates
When a point is asked for, **click the x= field in the status line**, or press **F8**. Type the value, go to the other field, type, and press **Enter**; **Esc** leaves. The help says **Tab** moves between the fields; under Wine it did not reach y, so click the **y=** field. The input starts in the field you used last, so look where the cursor is.

The pair of fields that is active when you press Enter decides how the point is read:

| Type | Meaning |
|---|---|
| `x=150 y=100` | absolute point |
| `x=100+30/4 y=7*18` | sums are allowed (also `sqrt(3)`) |
| `x=x+150 y=y+100` | from the reference point |
| `dx=0 dy=100` | relative to the reference point |
| `w=45 l=2*50` | angle in degrees and length |
| `x=15cm y=10cm` | with units, whatever the current unit is |
| `r=15`, `r=r+10` | radius, where one is asked for |

### Grid, right angles, duplicates
- **F3** display grid, **F4** position grid (points jump to it); set them with **Umsch+F3** and **Umsch+F4** (**Konfiguration > Koordinatensysteme**).
- **F5** **Orthogonalmodus** (right angles only), **Umsch+F5** its settings.
- **F7** **Duplikat / Mehrfachlinie**: while changing objects, work on a copy; while drawing, draw several parallel lines or concentric circles at once.
- **Umsch+Esc** or **N**: **Parameter ändern**, the options of the running command.

## A first drawing

A plate 80 × 70 mm with a hole, hatched, dimensioned and labelled. Positions are read from x and y in the status line.

1. **Plate.** Press **P**, then **4** (*Polygon > Rechteck*). Click the x= field, type `20`, click the y= field, type `190`, Enter. Do the same for the opposite corner, `100` and `260`.
2. **Hole.** Press **K**, then **1** (*Kreis > Standard*). Click the centre at about x=60 y=225, then a point at about x=70 y=225 (radius 10).
3. **Hatch round the hole.** Press **R**, then **2** (*Generierte Fläche*, generated area). Hold **Strg**, click the rectangle's left side and then the circle, release Strg. Now give reference points: click inside the plate **near the left side** (x=30 y=225), then **near the circle but outside it** (x=40 y=225), then **right-click**, which runs the command. 45° hatching fills the plate and leaves the hole open.
4. **Dimension.** Press **M**, then **1** (*Strecke, Punkte*). Holding Umschalt, click the lower left corner and the lower right corner, release Umschalt, then click below the plate at about y=170. The figure **80** appears.
5. **Text.** Press **X**, then **1** (*Standard*). Type `PLATE 80 x 70`, press **OK**, and click where it goes. If OK answers "Kein Eintrag selektiert" (no entry selected), close the message, choose a font in the **Schrift** list, and press OK again.
6. **Copy the hole.** Press **W**, then **1** (*Standard*). Click the circle's outline, click its centre as reference point, then **hold Strg** while clicking the target: a copy is placed and the original stays.
7. **Keep something.** The test version cannot save; **Datei > Export > 2 Erweitertes Metafile** writes the picture (with the grid): choose the command, press **Umsch+Q**, give a file name, press **Weiter**. The command stays active, so press **L**, **1** before going on.

Do not use *Schraffur > Objekte* for a part with a hole: it hatches the union of the chosen outlines, straight across the hole.

## Menu reference

Entries with a number or letter are chosen by typing it in the open submenu.

### Datei (File)

| Entry | What it does |
|---|---|
| **Neu...** (Strg+N) | new drawing. A changed one is asked about first ("... wurde geändert. Speichern?" **Ja / Nein / Abbruch**), then "Welche Vorlage soll für die neue Zeichnung benutzt werden?": **Standard-Vorlage**, **Vorlage wählen...**, **Abbruch** |
| **Öffnen...** (Strg+O) | open a file, see [Files](#files) |
| **Speichern** (Strg+S), **Speichern unter...** | save; refused by the test version |
| **Zeichnungsliste...** (C) | recently used drawings |
| **Import** (Strg+I) | add a file's contents to the current drawing |
| **Export** (Strg+E) | write chosen objects to a file |
| **Sonstiges** | **1 Zeichnung vernichten** (remove the drawing and delete its file), **2 Duplikat erzeugen** / **3 laden** (a `.dup` copy), **4 Zeichnung archivieren**, **5 Automatisches Speichern** (autosave every 1 to 60 minutes) |
| **Drucken...** (Strg+P), **Bereich drucken** | print the drawing, or a rectangle given by two corners. Needs an installed Windows printer; without one: "Druckereinstellungen fehlerhaft." |
| **Automatisches Archivieren...** | plug-in: archives a whole folder with its subfolders and drawings |
| **Beenden** (Alt+F4) | quit; unsaved work is asked about |

**Import**: **1 Malz++Kassner CAD (\*.MKD)** (objects, blocks and settings of another drawing; **Optionen** chooses which), **2 Erweitertes Metafile (\*.EMF)**, **3 Windows Metafile (\*.WMF)** (converted to drawing objects), **4 Windows Bitmap (\*.BMP)** (places a picture), **5 -Integrieren** (store linked bitmaps inside the drawing), **6 -Aktualisieren** (reload them), **A DXF (\*.DXF)**, **B HP-GL/2 (\*.PLT)**, **C Koordinaten (\*.TXT)** (points from a text file). The plug-in entries have the letters.

**Export**: **1 MKD** (chosen objects into a new drawing), **2 EMF**, **3 WMF**, **4 Windows Bitmap (\*.BMP)**, **5 -Bereich (\*.BMP)** (a rectangle as a bitmap), **A DXF**, **B HP-GL/2**, **C Koordinaten**. First choose the objects, then the file. The export command **stays active** afterwards: choose another command before clicking about or typing.

### Bearbeiten (Edit)

| Entry | What it does |
|---|---|
| **Undo** (Strg+Z / Rück) | take back the last change to objects, step by step |
| **Redo** (Strg+A) | only directly after Undo |
| **Undoinformation löschen** | discard the undo memory |
| **Ausschneiden** (Strg+X), **Kopieren** (Strg+C), **Einfügen** (Strg+V) | Windows clipboard; copying is altered in the test version |
| **Kommentar** | notes on the drawing: **Erzeugen** (a reference point, then the note's centre), **Editieren**, **Löschen** (no question), **Parameter**, **Anzeigen**, **Im Vordergrund**, **Alle löschen**, **Importieren**, **Exportieren** |
| **Angaben zur Zeichnung...** | title, subject, author, comment of the drawing |
| **Variablen editieren...** | the drawing's global variables |
| **Befehlsliste...** (H) | the last commands, to run one again |

### Konfiguration

**Seitenrahmen** (page frames; a drawing can have several numbered sheets): **1 Neu** (choose the format, then place it), **2 Editieren** (size), **3 Bewegen** (move), **4 Aktivieren**, **5 Sortieren** (renumber), **6 Löschen**. 4 to 6 are grey while there is one sheet. Changing frames does not change the objects.

**Koordinatensysteme** (coordinate systems; scale and unit belong to them): **1 Liste** (Umsch+F11), **2 Editieren**, **3 Ursprung setzen** (Umsch+U, set the origin), **4 Anzeigeraster aktiv** (F3), **5 -editieren** (Umsch+F3), **6 Positionsraster aktiv** (F4), **7 -editieren** (Umsch+F4).

**Ebenen** (layers): **1 Liste** (Umsch+F12, choose the current layer), **2 Editieren** (show, print, freeze, ignore, grey, new, name, delete), **3 Vorgaben** (which layer each kind of object goes to), **4 Normalzustand** (everything visible again), **5 Undo** (undo layer management).

**Ebenen -Verwaltung** (V) acts on the layer of an object you click: **Wählen** (make current), **Editieren**, **Zuweisen** (move objects to the current layer), **Deaktivieren / Aktivieren**, **Einfrieren / Auftauen** (freeze: visible but not choosable), **Ignorieren / Beachten** (not snapped to), **Abdunkeln / Aufhellen** (grey), **Ausblenden** (hide), **Alle ausblenden außer**, **Konzentrieren auf**.

**Stifte** (pens) and **Stifte -Verwaltung** work the same way for pens (colour, width, pattern), with **Linienmuster** (line patterns) besides.

**Zoom** (Z): **Ausschnitt** (A, a rectangle), **Übersicht** (B, all objects), **Seite** (S, the sheet), **Alle Seiten**, **Originalgröße** (true size, after the monitor size is set under **Optionen > Allgemein**), **Faktor...**, **Vorherige Ansicht** (keypad ÷), **Mitte festlegen** (keypad ×, centre on the pointer), **Zoom verdoppeln** (keypad +), **halbieren** (keypad −). The arrow keys, Pos1 (Home), Ende and Bild up/down scroll the view. A plug-in entry **Zoom > Zoombereiche...** is at the bottom of the Konfiguration menu.

**Zeichnungs-Einstellungen**: **1 Bildschirm** (Umsch+B, what is shown), **2 Ausgabe** (Umsch+A, how it prints), **3 Genauigkeit** (Umsch+G), **4 Farben** (Umsch+X).

**Vorlage** (template): **Öffnen**, **Speichern als**, **Als Standard speichern**. The template holds page format, layers, coordinate systems, pens, line patterns and settings; the default is `mkcad4.mkd`.

**Programmstatus...**: information about the running program.

**Fenster**: **1 Neu anordnen**, **2-4 Fenster 2-4 vergrößern** (extra views), then show or hide **5 Übersicht**, **6 Leiste**, **7 Stiftliste** (pen list), **8 Ebenenliste** (layer list), **9 Status**, **0 Werkzeug** (tool window), **A Merkmalsfenster** (properties), **B Blockliste**, **C Ratgeber**.

**Optionen**: **1 Fenster** (look of dialogs), **2 Allgemein** (memory, monitor), **3 Pfade** (folders), **4 Dateioptionen** (loading and saving), **5 Zeitformat**, **6 Blockliste**, **7 Tastenbelegung ändern** (assign keys), **8 -anzeigen** (list them), **9 Maustastenfunktion**, **0 Öffnen** / **A Speichern als** (an options file) .

### Gestalten (modify)

| Entry | What it does |
|---|---|
| **Merkmale ändern** (J) | click an object: box **Objektmerkmale editieren** with **Ebene** (layer), **Stift** (pen), **Muster** (line pattern), width buttons 0,13 0,18 0,25 0,35 0,5 0,7 1,0 or **Breite** [mm], colour, line ends and joins, **Füllmodus** (filling), a **Fixieren** tick beside each, and **Duplikat** |
| **Merkmale kopieren** (Umsch+C), **-Vorgaben** | give chosen objects the properties of a reference object; Vorgaben sets which |
| **Text / Attribute editieren** (E) | edit a text, dimension text or block attribute |
| **Objekte löschen** (Entf) | delete the chosen objects, without a question |
| **-bearbeiten** | move, scale, rotate, shear directly with the mouse |
| **-bewegen / kopieren** (W) | **Standard** (choose, reference point, target; Strg at the target copies), **Lotrecht** / **Parallel** (held square or parallel to an object), **Relativ** (typed distances) |
| **-skalieren** | **Faktoren**, **Proportional**, **Beliebig** (into a rectangle), **Referenzstrecke** (make one distance a new length) |
| **-drehen** (D) | **Mittelpunkt** (about the selection's centre), **Beliebig** (centre and angle by points), **Referenzpunkte** |
| **-spiegeln** | mirror **Horizontal**, **Vertikal** (each object in place) or about a **Gerade** (line) |
| **-verzerren** | shear **Horizontal** or **Vertikal** |
| **-ausrichten** | centre the selection on the sheet (**Zentriert, Blatt**) or in a frame (**Zentriert, Rahmen**), each horizontally, vertically or both; or line objects up on a reference line, **Horizontal** left/middle/right, **Vertikal** top/middle/bottom |
| **Punkte bewegen** (U) | move chosen defining points, connected lines follow: **Standard**, **Lotrecht**, **Parallel**, **Relativ**, **Einzelnen Punkt** |
| **Gruppieren** | **Objekte gruppieren** (group), **Gruppierung lösen** (ungroup) |
| **Reihenfolge** | drawing order: **Nach hinten**, **Hinter Objekt**, **Vor Objekt**, **Nach vorn** |

Plug-ins: **Farbbehandlung** (colour treatment): **Aufhellen** (lighten), **Abdunkeln** (darken), **Einfärben** (tint), **Wandeln in Graustufen** (to greys), **Direkte Farbmanipulation** (colour matrix). **Perspektive**: **Projizieren** (onto a face of a cube drawn in central perspective), **Extrudieren** (give depth by adding side faces), **Umrechnen** (from one perspective to another), **Power-Projektor** (to perspective, optionally extruded).

### Zeichnen (draw)

**Linie** (L). The tool at start is *1 Standard* (start point, end point).

| Key | Entry | Draws |
|---|---|---|
| 1 | Standard | a line |
| 2 | Auf Gerade | on the extension of a reference line |
| 3 / 4 | Horizontal / Vertikal | level or upright, at a reference point |
| 5 | Mittelsenkrechte | on a line's mid-perpendicular |
| 6 | Lot | perpendicular to an object |
| 7 / 8 | Parallele / numerisch | parallel through a point / at a typed distance |
| 9 | Winkel zu Linie | at a typed angle to a line |
| 0 | Winkelhalbierende | bisector of two lines |
| A / B | Tangential / Lotrecht anfügen | continue an object smoothly / at right angles |
| C | Mittenkreuz | centre cross on a circle or ellipse |
| D | Linienzug | open chain of lines, right click ends |
| E | Zickzacklinie | zigzag line |

**Tangente** (G): from a point to a circle or ellipse (also horizontal, vertical, with free end points, at a typed angle), or between two of them.

**Polygon** (P), closed fillable areas: **1 Dreieck** (triangle), **2 Viereck** (four corners), **3 Parallelogramm**, **4 Rechteck** (two opposite corners), **5 Beliebig** (any; right click closes).

**Regelmäßiges Polygon**: number of sides in a box, then **Standard** (centre, radius, angle), **Auf Kreis**, **Durch 3 Punkte**, **Durchmesser**, **Seitenlänge - Mitte**, **Innenradius - Mitte**.

**Kreis** (K)

| Key | Entry | Input |
|---|---|---|
| 1 | Standard | centre, radius |
| 2 | Auf Kreis | on top of another circle |
| 3 | Durch 3 Punkte | three points |
| 4 | Durchmesser | both ends of a diameter |
| 5 | Inkreis | inside a triangle |
| 6 | Konzentrisch | same centre as a circle, new radius |
| 7 | Tangential | given centre, touching an object |
| 8 | Gerade - Gerade - Gerade | touching three lines |
| 9 / 0 / A | Radius - Punkt - Punkt / Objekt - Punkt / Objekt - Objekt | typed radius, through points or touching objects |

**Kreisbogen** (O, arc): **1 Standard** (centre, radius, start angle, end angle), **2 Auf Kreis**, **3 Durch 3 Punkte**, **4 Durchmesser**, **5 Konzentrisch zu Kreis**, **6 zu Kreisteil**, **7 Tangential anfügen**, **8 Lotrecht anfügen**, **9 / 0 / A** typed radius as for circles. **F2** reverses the direction of arcs.

**Ellipse**: **Rechtwinklig** (axes level and upright), **Gedreht** (turned), **Beliebig** (free axes), **Auf Ellipse**. **Ellipsenbogen** (elliptical arc): **Rechtwinklig**, **Beliebig**, **Auf Ellipse**.

**Bogenmodus** (Umsch+O): arcs drawn from then on are **Bogen** (plain), **Sektor** (pie slice) or **Segment** (cut off by a chord); **Bogenmodus ändern** and **Bogenrichtung ändern** step through.

**Bézier-Kurve**: **Standard**, **Tangential anfügen**, **Lotrecht anfügen**. **Freihandlinie**: a line following the mouse. **Spline**: through the points you click, right click ends.

**Kurve** (open) and **Fläche** (closed, fillable, may have holes): a chain of lines, arcs and Bézier pieces; after the start point a box offers the kind of the next piece.

**Äquidistante**: a line at a typed distance all round an object.

**Schraffur** (R, hatching)
- **1 Objekte**: hatches the union of the chosen outlines at once.
- **2 Generierte Fläche**: choose the bounding outlines, give reference points inside the wanted area, **right-click to run**. The help's picture: paint poured at each point spreads until it meets a chosen object.
- **Schraffurenliste** (Umsch+F7): choose the hatch type; **-Editieren** (types), **-Linienfolgen** (line sequences), **Fixpunkt setzen** (anchor of block-based hatching).

**Plug-ins** in this menu:
- **Beispiel-Plug-In**: a sample extension.
- **Funktionsplotter > Graph erzeugen**: box **Funktionsparameter**: **F(x) =**, range **Von / Bis**, **Schrittweite** (step) or **Stützpunkte** (number of points, 100), value range **Auto / Manuell / Begrenzen**, drawn as **Markierung**, **Linienzug** or **Spline**, **Achsen** (axes), **Schaar** (family of curves), **Proportional** or **Beliebig** placing.
- **Textur / Farbverlauf**: fill with a block (chosen objects or generated area), **Fixpunkt setzen**, or fill with a colour gradient.
- **Zeichnen**: three ways to draw an **Oval** (two half circles and two lines), **Direkte Freihandlinie**, and Bézier curves over a chain of lines or over De Boor points.

### Geometrie (construction geometry)

Helper geometry on its own layer, to draw against and snap to.

- **Geometrie Linie** (I), **-Tangente**, **-Kreis**, **-Ellipse**: the methods of the Zeichnen menu, drawing construction geometry.
- **Geometrie anzeigen** (F9), **-einfrieren** (Umsch+F9, cannot be chosen), **-im Hintergrund** (behind the objects); **-Objekte löschen**, **-komplett löschen** (delete some or all).
- **Markierung**: a point mark.
- **Teilung**: divide a distance, an object's outline or a field, putting marks.
- **Mehrfachkopie**: multiple copies at marks, by rotation, by steps, along a distance or an object, or in a field.

### Trimmen (trim)

**Objekt trimmen** (T): **1 Herausschneiden** (click the part to lose, then two cut points), **2 Aufspalten** (split in two), **3 Komplett zerlegen** (break into lines, circles, arcs), **4 / 5 Länge / Radius bis Punkt / Objekt** (lengthen or cut to a point or object), **6 / 7 Winkel bis Punkt / Objekt**, **8 Drehsinn umkehren** (reverse direction) .

**Kurve trimmen**: **Editieren**, **Zusammensetzen** (build from pieces), **Zerschneiden** (cut at a node).

**Fläche trimmen** (F): **1 Fläche generieren**, **2 Vereinigung (A=A+B)** (union), **3 Schnitt (A=A×B)** (intersection), **4 Differenz (A=A−B)**, **5 Konturen kombinieren**, **6 Auflösen in Konturen**, **7 Startpunkt festlegen**, **8 Zusammensetzen** .

**Objekte verbinden**: trim two lines, arcs or elliptical arcs into one continuous outline.

**Ecke fasen** (chamfer), **-runden, Außenbogen** (round outwards), **-runden, Innenbogen** (hollow corner): each **Objekt - Objekt** (two lines), **Eine Ecke** (one corner of a curve or area), **Komplett** (all its corners).

**Objekt wandeln in** (convert to): **Invertieren** (the other part of a circle or ellipse), **Zickzacklinie**, **Kreis**, **Kreisbogen**, **Kreissektor**, **Kreissegment**, **Ellipse**, **Ellipsenbogen**, **-sektor**, **-segment**, **Kurve**, **Fläche**.

**Begrenzung** (clipping): **Erzeugen, innerhalb** (only what is inside a shape shows), **außerhalb**, **Auflösen**.

Plug-in **Geometriedaten editieren**: edit the numbers of lines, circles and curves.

### Beschriften (text and dimensions)

**Text** (X): **1 Standard**: box with the text, **Schrift** (font), **Schrifthöhe** [mm] (5,0), **Drehwinkel** (angle), **Zeichenabstand** (letter spacing), **Zeilenabstand** (line spacing), **Stauchung** (width factor), **Neigung** (slant), **Tabulatorabstand**, **Unterstreichen** (underline), **Einfügen >**, three alignments; OK, then click the position. **2 Rahmen** (text fitted into a rectangle), **3 Referenz** (with a leader to a point), **4 Auflösen** (letters into single objects).

**Maßlinie**: a dimension line on its own, **Gerade** or **Gebogen**.

**Bemaßen** (M). Watch **Eingabe=**; how many clicks are asked for depends on the settings.

| Key | Entry | Measures |
|---|---|---|
| 1 | Strecke, Punkte | between two points, then the line's position |
| 2 | Strecke, Objekt | length of a line or edge |
| 3 / 4 | Abstand, Objekt - Punkt / Objekt | distance from an object |
| 5 / 6 | Radius, Punkte / Objekt | radius |
| 7 / 8 | Durchmesser, Punkte / Objekt | diameter |
| 9 / 0 / A | Winkel, Punkte / Linie - Linie / Kreisteil | angle |
| B / C | Bogenlänge, Punkte / Kreisteil | arc length |
| D | Koordinaten | label a point's coordinates |

**Berechnen**: **Fläche** (area) or **Umfang / Länge** (perimeter, length) of chosen objects, written into the drawing.

**Maßparameter...**: settings for new dimensions. **Maßlinie editieren**: **Drehen**, **Positionieren**. **Maß editieren**: **Drehen**, **Positionieren**, **Aktualisieren** (recalculate), **Texte editieren**.

**Werte ermitteln** (determine values, nothing is drawn): **Koordinaten**, **Strecke**, **Abstand Objekt - Punkt**, **Abstand Objekt - Objekt**, **Radius**, **Relativer Winkel**, **Fläche / Umfang**.

**Schriften...**: font settings and the program's own fonts.

**Plug-ins**:
- **Bemaßen**: **Kettenmaß, Standard** and **architektonisch** (chain dimensions), **Bezugsmaß, eine Maßlinie** and **gestaffelt** (from one datum, on one line or stacked).
- **Beschriften**: **Oberflächen** (surface symbol, ISO 1302), **Form-/Lagetoleranz** (ISO 1101), also **mit Bezugslinie**; **Toleranzbezugszeichen** (datum symbol), also **lotrecht zu Kante**; **Werkstückkante** (edge symbol, DIN 6784); **Zentrierbohrung** (centre hole, DIN 332).
- **Text an Pfad ausrichten**: set text along a path.

### Bibliothek (blocks and libraries)

**Block** (Y): **Einsetzen** (insert: pick the block, set scale and rotation, then click; each click places another), **Erzeugen (Einsetzpunkt)** (choose objects, give the insertion point, name the block), **Erzeugen (Rahmen)** (with a frame as its extent), **Bearbeiten** (delete, copy, rename blocks and folders).

**Positionsnummer**: **Zuordnen** (balloon numbers), **Löschen**, **Neu ordnen**.

**Stückliste generieren**: a parts list from block attributes.

**Interne Blöcke aufräumen** (drop unused blocks), **Externe Blöcke umwandeln** (copy library blocks into the drawing), **Instanzen auflösen** (turn block copies back into objects), **Blockname ersetzen**, **Bibliotheksname ersetzen**, **Bibliotheken...** (load, save and manage libraries). The two greyed entries wake when external blocks are in use.

Plug-in **Bibliotheksliste erzeugen**: writes a text list of the loaded libraries.

### Extra

| Entry | Meaning |
|---|---|
| **Alles wählen** (F10 / Umsch+Q), **Vorherige Auswahl** (F11 / Q), **Permanente Auswahl nutzen** (F12) | ready-made selections |
| **Permanente Auswahl** | **Setzen** (mark objects), **Löschen**, **Invertieren** |
| **Bereichsmodus ändern** (Umsch+F6) | how area selection counts |
| **Selektionsfilter** (0), **-Parameter** (Umsch+0) | restrict selection to certain kinds of object |
| **Koordinateneingabe** (F8 / Eing) | type a point |
| **Punkteingabe zurück** (Esc) | take back the last point |
| **Parameter ändern** (Umsch+Esc / N) | options of the running command |
| **Duplikat / Mehrfachlinie** (F7), **-Parameter** | copy mode, parallel lines |
| **Orthogonalmodus** (F5), **-Parameter** (Umsch+F5) | right angles |
| **Fangmodi** | snapping, see above |
| **Steuertasten** | menu forms of space, the mouse buttons, Alt, arrows and page keys |

### Hilfe
**Index der Referenz**, **Hilfe zum aktiven Befehl** (F1), **Hilfezeiger** (Umsch+F1, then click the thing you want explained), **Hilfe verwenden**, **Bestellen & Freischalten**, **Wichtige Informationen**, information on the plug-ins, **Infos über Malz++Kassner CAD** (about). The help is in Windows `.hlp` files in the program folder; a system without a `.hlp` viewer needs one added.

## Plug-ins

Entries marked with a small cross-shaped icon come from plug-ins (`.dll` files): DXF, HP-GL/2, coordinates and bitmap export, archiving, the drawing, dimension, symbol and colour tools, and others. Each plug-in's help says it can be tried free for 30 days and then needs its own unlock code, so a plug-in command may refuse even where the menu shows it. In the expired test version DXF import still worked and DXF export did not.

## Files

| Kind | What it is |
|---|---|
| `.mkd` | drawings of CAD 4.6 and 4.7 ("MKCAD Zeichnungen"; the help calls the format MKD 4.6) |
| `.dup` | duplicate copy of a drawing |
| `.t4g` | CAD 4.5 drawings ("TVG 4 Zeichnungen") |
| `.emf`, `.wmf`, `.bmp` | metafiles and bitmaps |
| `.dxf`, `.plt`, `.txt` | DXF, HP-GL/2, coordinates |
| `mkcad4.mkd` | the template for new drawings |

### Opening
**Datei > Öffnen** starts in `C:\mkcad4\zeichnung`. Its list **Dateitypen** offers all of the kinds above. Buttons **Pfade >**, **Optionen...** (which parts of a file to load), **Info...** and **Hilfe** are beside the list.

- A **4.5 drawing (`.t4g`)** opens directly.
- **DXF**: use **Datei > Import > A**, not **Öffnen**. Although **Dateitypen** lists DXF, **Öffnen** answered a `.dxf` with "Der Dateityp der Datei ... kann nicht ermittelt werden. Unbekanntes oder fehlerhaftes Format." Import read both a plain R12 file (lines, circles, arcs, text and colours arrived) and an AutoCAD 2000 file. The file's point (0,0) lands in the middle of the sheet and its numbers are taken as millimetres, so a drawing made in inches arrives very small.
- Older TommySoftware drawings (TVG 2 and 3): the program folder has converters (`t2g_t3g.exe`, `t3g_mkd.exe` and others; help `convert.hlp`).

### Saving (full version)
**Speichern** (Strg+S) the first time, or **Speichern unter**, opens a file box (**Dateityp** MKCAD Zeichnungen, `.mkd`) and then a details box: **Titel**, **Thema** (subject), **Autor**, **Erstellzeit** (created), **Änderungsautor** (changed by), **Letzte Änderung** (last change), **Kommentar**. Press **OK**.

Saving a drawing opened from a `.t4g` first asks "Die aktuelle Datei benutzt ein altes Dateiformat. Soll die Datei mit dem neuen Dateiformat überschrieben werden?" **Nein** keeps the old file and offers the same name ending `.mkd`. Keep the old file: 4.5 is an older program than this format.

An `.mkd` drawing holds: window defaults, settings, plug-in settings, page frames, user colours, hatch types, line sequences, coordinate systems, pens, line patterns, layers, bitmaps, variables, internal blocks, groups and position numbers, objects and block instances. **Optionen** in the file box chooses which are written or read.

### Printing
**Drucken** (Strg+P) opens the print box with its settings; only chosen objects can be printed too. **Ausgabe** settings of layers, pens and the drawing decide how it looks on paper, separately from the screen. The test version puts a grid across the print.

## Keys

| Key | Does |
|---|---|
| Strg+N / O / S / P | new, open, save, print |
| Strg+I / E | import, export |
| Strg+Z (or Backspace) / Strg+A | undo, redo |
| Strg+X / C / V | cut, copy, paste |
| Del / J / E | delete, properties, edit text |
| Umsch+C | copy properties |
| C / H | drawing list, command list |
| L G P K O R I W D U T F X M Y V Z | submenus, see Choosing commands |
| F1 / Umsch+F1 | help on command, help pointer |
| F2 | arc direction |
| F3 / F4 | display grid, position grid |
| F5 / F6 / F7 | right angles, snap on, duplicate |
| F8 | type coordinates |
| F9 / Umsch+F9 | construction geometry shown, frozen |
| F10 / F11 / F12 | all, previous, permanent selection |
| Umsch+F7 / F11 / F12 | hatch list, coordinate system list, layer list |
| Esc / Space | take back point, redraw |
| N or Umsch+Esc | command options |
| 0 / Umsch+0 | selection filter |
| Alt+F4 | quit |

## Traps

- **Nothing can be saved in the test version.** Do not put real work into it.
- **Commands stay active** (text, export, block insert): choose another before clicking about.
- **Hotkeys are swallowed** while a coordinate field or a box is open; and with no box where you expect one, **typed letters run commands**.
- **Right click** with nothing to cancel opens the graphic menu.
- **"Kein Eintrag selektiert"** on leaving the text box: choose a font from the list first.
- In **Generierte Fläche** a right click **runs** the command, and reference points are needed near both outlines of a ring.
- **Schraffur > Objekte** covers holes.

## If you have files from 4.5 or 5

- **From 4.5**: drawings are `.t4g`; 4.7 opens them and writes `.mkd`. Compared with 4.5 Economy, 4.7 Professional adds DXF, HP-GL/2, coordinate and bitmap files, page frames, comments, variables, layer and pen management, construction drawing, many more draw and trim commands, parts lists and the plug-ins.
- **From 5**: CAD 5 drawings are also named `.mkd`, but come from a later version; do not expect 4.7 to read them. CAD 5 opens 4.x drawings. The menus are much alike: the English edition of 5 calls **Gestalten** "Shape", **Geometrie** "Construction Aid" and **Trimmen** "Trimming".
