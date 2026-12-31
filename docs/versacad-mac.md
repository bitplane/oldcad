# Using VersaCAD 2.1 (Macintosh, 1989)

[![A snowshoe](pictures/versacad-mac.png)](https://youtu.be/Z5MmOj0DG8U)

This copy is the **German edition**: the splash screen reads "VERSACAD Macintosh EDITION, Version 2.1 D, Copyright © 1988,
1989 Versacad Corp." Its menus, dialogs, prompts and messages are German (a few words, the Apple menu's help and the
companion VersaLINK are English). This guide gives each German word as it stands, with an English translation, so that it
can also be followed with an English edition, whose wording may differ.

There's a [film of drawing a snowshoe](https://youtu.be/Z5MmOj0DG8U) in it.

## What it is

VersaCAD is a two-dimensional CAD (drafting) program by Versacad Corp. for the Macintosh: scale drawings in millimetres,
inches, feet and other units, 250 levels, attributes per object, dimensioning, hatching, symbol libraries and pen-plotter
output. The package holds:

| Item | What it is |
|---|---|
| "VersacadII 2.1 Deutsch" | the 2D drafting program |
| "Versacad3D Deutsch" | turns a 2D drawing into a 3D model and shows it (see Versacad3D) |
| VersaLINK | English converter between drawings and DXF, IGES and ASCII text |
| Drawings_Libraries | sample drawings and symbol libraries (Library, Office1, Pipe and samples) |
| HyperCAD | HyperCard stacks (Start, Stückliste = parts list, Schedules, Parametric Design, Text to VersaCAD ...); they need HyperCard |
| Utilities | Crunch, fonts |

## Starting it

- Set the Macintosh to **256 colours** first (Monitors control panel). At another depth the program can stop with "Die
  Zeichnung ist zu groß." (the drawing is too large), error 25, or hang on the splash screen.
- **Memory:** as supplied the program suggests 2000 K, has a minimum of 1000 K and a preferred size of 2500 K (Finder, Get
  Info). More does no harm: select the program, File > Get Info, type for example 8000 as the preferred size, close the box.
- **Line types** are read from a file that the program looks for beside itself under the name `VCADstyles`. Where there is
  none, every start opens a file dialog, **"Linientype - File auswählen"** (select the line type file): open the folder
  **Utilities** and choose **VCADpatterns**. To stop being asked, copy that file beside the program and name the copy
  `VCADstyles`. After choosing the file in Utilities, the save and open dialogs start in that folder too, so drawings land
  there unless you change folder. ("Linientyp File nicht gefunden." = line type file not found,.)
- No serial number, key disk or dongle is asked for. It runs under System 7.5.3 on a 68040 Macintosh with a 640×480
  screen.
- Open "VersacadII 2.1 Deutsch". An empty drawing, **Ohne Titel** (untitled), is ready.

## The screen

- The drawing window, whose title is the drawing's name. A grid of dots is shown.
- **Werkzeuge** (tools): a floating palette of drawing and changing tools in two columns.
- **Dialog Fenster** (prompt window): one line that says what the next click means, for example "Definiere den ersten Punkt
  der Linie" (define the first point of the line). Watch it.
- **Koordinaten** (coordinates): the pointer position.
- Further palettes are opened from the **Paletten** menu. Drag them by their title bars; some open at the screen edges.

Menus: Apple, **Ablage** (File), **Bearbeiten** (Edit), **Gruppe** (Group), **Paletten** (Palettes), **Einstellungen**
(Settings). Gruppe is greyed until group mode is on.

The Apple menu has **Über Versacad…** (About) and **Hilfe…** (Help). Hilfe is two pages in English showing the tool and
constraint palettes, and the dimension, construction and window palettes (buttons Next and Done).

## A first drawing: a plate with a hole, a dimension and a text

The result is a 100 × 60 mm rectangle with a circle of radius 15, the word "Lochplatte" (plate with holes) above it and a
dimension below it. All points are typed, so nothing depends on mouse accuracy. "cmd" is the Command key.

1. Start VersaCAD and choose **Ablage > Neue Zeichnung** (New drawing, cmd-N).
2. Set the view: press **Option-Shift-1**. The dialog "Basis Fenster" (base window) opens. Double-click the field **Links**
   (left), press cmd-A, type `0`. Do the same for **Unten** (bottom) with `0` and **Rechts** (right) with `300`. **Oben**
   (top) is worked out by the program. Press Return (OK).
3. **Paletten > Attribute...** (cmd-P). Press Tab twice to reach **Farbe** (colour), type `255` (black), press Tab. Click
   the palette's close box.
4. Press `b` (rectangle). Choose **Paletten > Eingabe...** (Input, cmd-I). In it, "Absolute" is chosen. Type `40`, Tab,
   `100`, Return (first corner). Type `140`, Tab, `160`, Return (opposite corner).
5. Press `c` (circle). Type `90`, Tab, `130`, Return (centre). Type `105`, Tab, `130`, Return (a point on the circle).
6. Press **Option-z**. In the dialog "Text" set **Weite** (width) `5`, press Tab, set **Höhe** (height) `5`, press Return. A
   second dialog, "Text:", appears: type `Lochplatte` and press Return. Press cmd-I, type `40`, Tab, `170`, Return (lower
   corner of the text). "Text:" comes up again for the next text: **press Return with the field empty.** Do not click
   "Abbruch" here.
7. Press `d` (linear dimension). Press cmd-I again. Type these four points, each as X, Tab, Y, Return:
   `40 100` and `140 100` (the two ends), `90 85` (how far out the dimension line lies), `75 87` (lower left corner of the
   figure). The dimension reads **100.0000**.
8. Press cmd-S, type `Lochplatte`, press Return. (The dialog's defaults are "Alle Objekte", all objects, and "VersaCAD
   Format".)
9. Quit with **Ablage > Beenden** (cmd-Q). Start VersaCAD again, choose **Ablage > Öffnen Zeichnung** (Open drawing,
   cmd-O), type `Lochplatte`, press Return. The drawing comes back with its objects selected (shown pink).

## Typed input (Paletten > Eingabe, cmd-I)

The palette "Eingabe" has a choice of **Absolute** (spelled so), **Relative** and **Polar**, fields **X** and **Y**,
**Ref X:** and **Ref Y:** (the reference point, which shows the last point), and the buttons **OK** and **Set Ref**.

| Choice | The two fields | Meaning |
|---|---|---|
| Absolute | **X:**, **Y:** | drawing coordinates |
| Relative | **Del X:**, **Del Y:** | offsets from the reference point |
| Polar | **Winkel** (angle), then **Dist:** (distance) | from the reference point; degrees, anticlockwise from the X axis |

For example, with the line tool: `40`, Tab, `150` (Absolute), then click "Relative" and type `60`, Tab, `0`: a line 60 long
to the right. With "Polar", `90`, Tab, `20` goes 20 straight up from the last point. **The angle comes first.**

Typing the two values with Tab and Return does the same as clicking at that point, with whatever tool or construction is waiting for a point.

- After a tool key that opens another palette (`d` opens "Bemaßung"), press cmd-I again, or the digits do not reach the
  Eingabe fields.
- The units are those set under Einstellungen > Einheiten.

## Drawing tools

Click a tool, then give its points by clicking or typing. **Double-click a tool** to open its options (buttons OK and
Abbruch = cancel); Option with the tool's key does the same. The keys are those the program's help lists.

The palette, left column then right: arrow, G; line, multiple line; rectangle, polygon; circle, ellipse; arc,
Bezier/spline; point, text; move, copy; rotate, scale; mirror, explode.

| Tool | Key | Points | Options |
|---|---|---|---|
| **Linien** (line) | l | two ends | "Linie" (single) / "Fortlaufende Linie" (continuous: each click adds a segment until you choose another tool) |
| **Mehrfachlinien** (multiple lines) | m | two ends; the result is ordinary lines | Linie / Fortlaufende Linie, Weite (spacing, 0.25), Anzahl (number, 2), Anbinden (join), Versatz (offset), Rotation, Abschluß (end caps), Handgriff (handle) |
| **Rechteck** (rectangle) | b | two opposite corners | "Ecken" (corners) / "Diagolal" (sic, diagonal) |
| **Vieleck** (regular polygon) | p | centre, radius point | "Segment Anzahl (3 - 180)" (number of sides, 8), "Mitte/Radius" (centre/radius) / "Länge Radius:" (typed radius), "Umkreis / Inkreis" (circumscribed / inscribed) |
| **Kreis** (circle) | c | centre, point on the circle | Mittelpunkt/Radius (centre/radius), Durchmesser (diameter: two points), Länge Radius:, Länge Durchmesser: (typed radius or diameter) |
| **Ellipsen** (ellipse) | j | "Achsen allein" (axes only): two ends of the small axis, then one end of the large axis | or "Mittelpunkt/Achsen" (centre and axes) |
| **Bogen** (arc) | a | three points | "Drei Punkte" (three points), "Mittel-u. zwei Endpunkte" (centre and two ends), "Radius:"; "Uhrzeiger / Gegenuhrzeiger" (clockwise / anticlockwise) |
| **Bezier/Spline** | s | Bezier with one control point: start, end, control point; the next curve goes on from the end; choose the arrow to stop | "Bezier Kurve / Spline Kurve", "Hilfslinien" (guide lines), "1 / 2 Kontroll Punkt(e)" (one or two control points) |
| **Punkt** (point) | w | one click each | none. The help says it draws points, arrows or marker crosses, chosen in the attributes |
| **Text** | z | see Text below | Option-z |

Each object is drawn with the current attributes (colour, level, pen, width, line type).

## Snaps (Paletten > Eingabehilfen)

The palette "Eingabehilfen" (input aids) has these icons:

| German | English | Key |
|---|---|---|
| Frei | free: cancels the X, Y and rotation locks | f |
| Rotation Fangen | snap rotation to the set angle | r |
| X Fest | X fixed | x |
| Y Fest | Y fixed | y |
| Kein Fangen | no snap | n |
| Schnittpunkt | intersection of two objects | t |
| Schrittweise | in steps (**on at the start**) | i |
| Gitternetz | grid points | g |
| Objekt | onto the nearest object | o |
| Oberfläche | onto an object or its extension | e |

There are no separate end point, mid point or centre snaps; lines at right
angles and tangents are construction tools.

Click an icon or press its key. The help's advice for Schnittpunkt: click as near the crossing as possible, or click once on
each of the two objects; for Objekt, make sure you have picked the object you mean. A click on empty
space where an object is wanted gives "Das ausgesuchte Objekt ist zu klein." (the chosen object is too small).

## Selecting and changing

### Selecting

- **Zeiger** (arrow, Shift-q): click an object. It turns pink (the "selected object" colour). The arrow also ends whatever
  tool or construction is active.
- **Alles auswählen** (select all, cmd-A). Backspace deletes what is selected.

### Changing tools (select first)

| Tool | Key | How |
|---|---|---|
| **Bewegen** (move) | Shift-m | click where the object goes ("Verschiebe das Objekt.") |
| **Kopieren** (copy) | Shift-c | click where the copy goes ("Definiere den Versatz in Richtung der Kopien.", define the offset toward the copies) |
| **Rotieren** (rotate) | Shift-r | the object follows the pointer; click |
| **Skalieren** (scale) | Shift-s | "Bewege den Zeiger um das Objekt zu skalieren." (move the pointer to scale); a preview follows; click |
| **Spiegeln** (mirror) | Shift-i | see below |
| **Zerlegen** (explode) | Shift-x | see below |

**Kopier Einstellung** (copy settings, double-click Kopieren): Einfach (single), Eine Richtung (one
direction), Zwei Richtungen (two directions), Kreisförmig (circular); Kopien, X Kopien, Y Kopien (numbers of copies),
Schrittweise Rotation (rotation per step), Anzahl der Kopien, Objekt Rotation.

**Objekt Skalierung** (double-click Skalieren): Punkte / Faktor (by points / by factor), Proportional /
Nichtproportional, Skal. Faktor, X and Y Skal. Faktor.

**Spiegeln:** double-click the tool for the box **Mit Kopie** (with copy; off at first). Select the object, choose the tool:
the prompt is "Definiere die gewünschte Linie." (define the wanted line). A horizontal mirror line follows the pointer, and
**one click** mirrors the object about it. A click far from the object puts the result out of view (Shift-4 shows all).

**Zerlegen** splits an object into parts (lines are halved, other objects become line segments; not text, points or
dimensions). It asks "Sollen expandierte Objekte in die aktuelle Gruppe?" (put the pieces into the
current group?): Ja (yes), Nein (no), Abbruch (cancel). Ja switches group mode on.

### Bearbeiten (Edit) menu

| German | English | Notes |
|---|---|---|
| Widerrufen (cmd-Z) | undo | |
| Ausschneiden (cmd-X), Kopieren (cmd-C), Einsetzen (cmd-V) | cut, copy, paste | |
| Löschen, Wiederherstellen | delete, restore | asks "Weiter mit Löschen?" / "Weiter mit Wiederherstellen?" |
| Duplizieren (cmd-D) | duplicate | the copy lies slightly offset |
| Rotieren > Links (cmd-E), Rechts (cmd-R) | rotate left, right | |
| Alles auswählen (cmd-A) | select all | |
| Zeige Zwischenablage | show clipboard | |
| Objekt Attribute... | the selected object's attributes | |
| Objekt Geometrie... | the selected object's numbers | see below |
| Objekt Handgriff... | handle: fangen (snap, cmd-H), neu plazieren (place anew), Rotationspunkt wechseln (change rotation point, cmd-G) | |
| Objekt Rotationspunkt... | rotation point: fangen (cmd-T), neu plazieren, Handgriff wechseln (change handle) | |

**Objekt Geometrie** shows and lets you read the numbers of the selected object, with a button **Attribute**. For a
rectangle ("Rechteck Geometrie"): Anfang X/Y (start), Gegenüber X/Y (opposite), Weite (width), Höhe (height), Rotation,
Umfang (perimeter), Fläche (area, in square mm). There is one such dialog for each kind of object; their fields are:

| Dialog | Fields besides those above |
|---|---|
| Punkt | X/Y Position, Rotation |
| Linie | X/Y Start, X/Y Ende (end), Delta X/Y, Länge (length), Schraffur |
| Bogen (arc) | Mitte (centre) X/Y, start, end, Durchmesser, Radius, Winkel (angle), Umfang |
| Kreis, Vieleck, Ellipse | centre, Durchmesser, Radius, Seiten (sides), Hauptachse / Nebenachse (major / minor axis), Umfang, Fläche |
| Text | the text, Rotation, start, Weite, Höhe, Schrift (font) |
| Bezier | start, end, Erste / Zweite (first / second control point) X/Y |
| Linear and Winkel Bemaßung | start, end, Länge or Grad (degrees), Tiefe (depth) |
| Symbol | position, handle, Rotation, Bibliothek (library), Symbol # |

## Groups

Click **G** (top right of the tool palette; key Shift-g) to switch between single-object and **group mode**. G is
highlighted, tools then act on the whole group, and the menu **Gruppe** is enabled. In group mode a click on an object
selects it (it turns pink).

| Gruppe menu | English |
|---|---|
| bilden durch Attribute | make the group by attributes |
| bilden durch Rahmen | make by a frame |
| bilden durch Objekte | make by kinds of object |
| bilden durch invertieren | invert the group (asks "Weiter mit Gruppe invertieren", Ja / Abbruch) |
| aktuelle Gruppe auflösen | dissolve the current group |

"Gruppe bilden durch Attribute" has the boxes Ebenen (levels), Stift (pen), Farbe (colour), Dichte (density), Weite
(width), Art (kind), Z Werte (Z values), Gruppenname (group name), Pfeil (arrow), Markierung (marker), Hilfslinien
(extension lines), and the buttons **Hinzufügen** (add), **Wegnehmen** (remove) and Abbruch.

**bilden durch Rahmen:** click two corners of a frame. The dialog "Fenster" then asks **Objekte mit Teilen im Fenster**
(objects with parts inside the frame) or **Objekte außerhalb des Fenster** (objects outside it), with the buttons
Hinzufügen (add to the group), Wegnehmen (remove from it) and Abbruch.

The other forms: "Bilden durch Objekte" has boxes Linie, Rechteck, Vieleck, Kreis, Ellipse, Winkel,
Symbol, Bezier, Punkt, Linear Bemaßung, Winkel Bemaßung, Text; further choices select lines and hatch lines, symbols (all,
from a library, one number), texts (all, by font, width, height) and Z values.

Making a new group or choosing a group function can empty the current group: "Wählen der Gruppenfunktion löscht alle Objekte
aus der aktuellen Gruppe.". Save only the group with "Nur aktuelle Gruppe" in the save dialog.

## Construction tools (Paletten > Konstruktionshilfen)

Eight icons, left to right. A construction tool stays active after use; choose the arrow to leave it. **Click exactly on the
line** you mean, or you get "Kann in der Nähe des Punktes keine Linie finden." (cannot find a line near the point).

| Tool (key) | How | Options (double-click) |
|---|---|---|
| **Ausrichten / Verschneiden** (align / trim, Shift-e) | "Definiere erste Linie oder Kreisbogen zum Verschneiden." For two crossing lines, click once on the part to keep of each: both are cut back to a corner | Manuell, Automatisch, Ausrichten, Kein Ausr. |
| **Objekt brechen** (break, Shift-b) | "Definiere eine Ecke des Rahmens." (one corner of the frame). Give two corners round part of a line: that piece is removed | Fenster, Objekt, Schnittpunkt (window, object, intersection); Löschen, Brechen, Duplizieren (delete, break, duplicate); Gruppe; one or two points |
| **Rundung** (fillet, Shift-f) | "Definiere erstes Objekt, welches die Rundung begrenzt." Click two lines; the rounding is made at once | "Rundungen": Kein Ausrichten / Automatisch Ausrichten (default) / Manuell Ausrichten (no / automatic / manual trimming), Kleine / Große Rundung (small / large), **Radius:** |
| **Fase** (chamfer, Shift-h) | "Definiere die erste Linie zum Abschrägen". Click two lines | Winkel (angle), Länge (length) |
| **Winkel** (perpendicular, Shift-p) | click the reference line, then the first and second point: a line at right angles to the reference | |
| **Parallel** (Shift-l) | "Definiere eine Bezugslinie." (reference line), then two points: a parallel line | Abstand (distance) |
| **Tangente** (tangent, Shift-t) | click a circle (a small "< >" box appears), then a second point: a line from the circle to it | Frei, Tangente, Parallele, Normale |
| **Isometrie** (Shift-o) | makes an isometric view of the current **group** at an angle. Without a group: "Es sind keine Objekte in der aktuellen Gruppe / Erst eine Gruppe bilden." | Rechts, Links, Oben (right, left, top), Ohne / Mit Kopie, Winkel, Isometrisch / Perspektive |

**The default fillet radius is 0.25 mm and the default chamfer is as small**, so they look as if nothing happened. Set the
Radius first (8 gives a clearly visible arc on a drawing 100 mm across).

A radius that does not fit is refused with "Der Rundungsradius ist zu klein. Der kleinstmögliche Radius zwischen diesen
beiden Objekten ist: …" (too small; the smallest possible radius between these two objects is …).

## Attributes, levels, line types

**Paletten > Attribute...** (cmd-P) sets what new objects get. Fields, in Tab order:

| Field | English | Notes |
|---|---|---|
| Ebene | level (layer) | |
| Stift | pen | plotter pen number |
| Farbe | colour | a number in the 256-colour table, also a pop-up. 255 black, 35 red, 0 white (invisible) |
| Dichte | density | |
| Weite | width | |
| Typ | line type | type the number (2 is a broken or centre line in the supplied file) |
| Z oben, Z unten | upper and lower Z | heights used by Versacad3D |
| Name | group name | |
| Arrow, Marker, Template | | |

Buttons: **Object** (apply to the selected object; greyed without a selection), **Default** (make the default values
current), **Revert**. Type a value, press Tab, and close the palette.

- **"Default" discards what you just typed** and loads the default values again.
- To give new objects a Z height: click the "Z oben" field, cmd-A, type the number, Tab, then "Z unten", then Return.
- Use the number field for Typ; opening the Typ pop-up has stopped the Macintosh.

To change an object that is already drawn, select it and use Bearbeiten > Objekt Attribute, whose dialog has Ebenen, Stift,
Farbe, Dichte, Weite, Art, Z oben, Z unten, Name, the boxes Pfeil, Markierung, Hilfslinien and the buttons Grundeinstellung
(default), Aktuell (current) and Geometrie.

### Levels

**Einstellungen > Ebenen...** (cmd-L) has the box **Zeige alle Ebenen** (show all levels), ticked at the start. Untick it
and a list **Ebenen:** of the level numbers appears, all highlighted. **Highlighted levels are shown**; click a number to
switch it off or on, then OK. Objects on a switched-off level disappear from the screen (a selected one still shows its
selection squares). Tick the box again to see everything. Levels run from 1 to 250. Information > Gesicherte Zeichnung shows which levels a drawing uses.

## Hatching (Paletten > Schraffur)

The palette "Schraffur." has **Neu** (new), **Schraffur** (hatch), **Aufnehmen** (pick up the boundary), **Muster**
(pattern), **Grenzen** (boundaries), **Rechnen** (calculate area) and **Zeige Schraffur** (show hatching). At first only
Neu and Aufnehmen can be used.

**First, once:** choose **Einstellungen > Attribute > Arbeits File…**, set "File Typ" to **Schraffur** and "Schraffur File" to
**groß** (large), click OK, quit and start the program again. With the medium size, hatching even a 30 mm square was refused
with "Kein Platz im Arbeitsfile für die Schraffur." (no room in the work file), however much memory the program had.

1. Draw a closed shape, for example a rectangle. Open **Paletten > Schraffur** and click **Aufnehmen**. The palette
   "Schraffur aufnehmen." appears with **Alles** (all), **<**, **>**, **Teilweise** (partly), **Weiter** (next), **Fertig**
   (done), **Abbruch** (cancel), **Gruppe** (group).
2. Click a side of the shape (a cross marks it), then **Alles** to take the whole object. Taking the same object twice asks
   "Diese Objekt ist bereits aktiv. Noch einmal aktivieren?" (already active; activate again?).
3. Click **Fertig**, then **Grenzen**: all buttons are now enabled.
4. For **plain line hatching** click **Schraffur**. The dialog "Schraffur" has **Abstand** (spacing, 0.25), **Versatz**
   (offset, 0), **Winkel** (angle, 45) and **Schraffur Nr.** (number). Set Abstand to about 3 and press Return: the lines are
   drawn.
5. For a **pattern** click **Muster**: another dialog "Schraffur" with a list (sand, beton = concrete, parkett, ziegel =
   brick and more), **Skalierung:** (scale, 1.0), **Winkel:** (0.0), **Schraffur #:**. OK draws the pattern.

The hatching is saved with the drawing and is there again when it is opened.

**Rechnen** leads to "Fläche Rechnen" (area) and "Sektion Rechnen" (section properties: diameter, area, moment, centre of
gravity, moment of inertia, radius of gyration, section modulus).

## Text

1. Press **z**: the dialog "Text:" opens at once. **Option-z** (or double-click the tool) opens the options first: "Frei
   plazieren / Paragraph plazieren" (place freely / as a paragraph), **Weite** (width), **Höhe** (height), **Schrift**
   (font number), X Abstand and Abstand (spacing), "Text lesbar" (keep text readable), "Text ausgerichtet" (aligned),
   "Vektor Text / Mac Text", Ausrichten: Links, Mitte, Rechts (left, centre, right).
2. Type the text and press Return. The prompt is "Definiere die untere Ecke ..." (define the lower corner) and a preview
   follows the pointer. Click, or type the point.
3. "Text:" comes back. Type the next text, or press **Return on the empty field** to finish.

**The default text height is 0.25 mm**, invisible on an ordinary drawing: set Weite and Höhe first. This also applies to
the figures of dimensions.

**Do not finish with "Abbruch":** clicking it on the "Text:" dialog that comes back after placing a typed-point text removes
the text just placed.

If a font is missing: "Schriftart nicht gefunden. Text wird in Fragezeichen dargestellt" (shown as question marks).

## Dimensions (Paletten > Bemaßung)

Four tools: linear, angular, radius, datum. The measured value is filled in by the program.

| Tool | Steps |
|---|---|
| **Lineare Bemaßung** (d) | first point; second point; depth of the dimension line ("Definiere die Tiefe der Bemaßung"); lower corner of the text |
| **Winkel Bemaßung** (angle, v) | five points: the corner and the two ends that define the angle (first point, second point), the depth of the arc, the lower corner of the text |
| **Radius Bemaßung** | "Finde den Kreis oder den Bogen für die Bemaßung": click the circle or arc, then where the figure goes. It reads for example "22.0000 R". Elsewhere: "Es ist kein Kreis oder Bogen neben dem ausgesuchten Punkt." (no circle or arc near the point) |
| **Nullpunkt Bemaßung** (datum) | all dimensions run from a fixed zero point in X and Y |

### Dimension settings

Double-click a dimension tool, or Option with its key. The angle dimension's dialog, "Winkel Bemaßung", shows:

| German | English | At the start |
|---|---|---|
| Einfach / Basis / Kette | single / from a common base / chain | Einfach |
| Gegenuhrzeiger / Uhrzeiger | anticlockwise / clockwise | Gegenuhrzeiger |
| Toleranz | tolerance: keine (none), plus/minus, bis (range) | keine |
| Objekt fangen | snap to object | off |
| Text fest | fixed text | greyed |
| Text mittig | text centred | on |
| Durchgehend / Gebrochen / Außen | dimension line continuous / broken / outside | Gebrochen |
| Einheiten | units: Dezimal, Inch, Fuß | Dezimal |
| Präzision | decimal places: 1 to 1.0000 | 1.0000 |
| Maßlinie | dimension line style, four pictures | |
| Markierung | end marks, six pictures | arrow |

The buttons are OK, Abbruch and **Text** (text settings). The linear settings add "Auf einer Linie" (in one line) and the
upper and lower tolerance (Toleranz oben / unten); the radius settings choose "Radius" or "Durchmesser".

A linear or angular dimension is stored as a dimension object plus a text object. A radius dimension is stored as three
lines and a text, so it is not edited as a dimension later.

## Libraries and symbols

A **symbol** is a whole saved drawing, placed from a **library**.

1. Save the drawing that is to become a symbol.
2. **Ablage > Neue Bibliothek** (New library): type the name; "Anzahl der Symbole:" (number of symbols, 100), "Anzahl der
   Reihen:" (rows, 10), "Anzahl der Spalten:" (columns, 10); click **Neu**. A window of numbered cells opens. Open an
   existing library with **Ablage > Öffnen Bibliothek** (cmd-B).
3. Double-click an empty cell: "Leeres Symbol" (empty symbol) with **Hinzufügen...** (add), **Löschen...** (delete),
   **Handgriff...** (handle), **Umriß...** (outline), OK. Click Hinzufügen and choose the drawing in "Symbol auswählen". The
   dialog then reads "Symbol Name: …" with **Austauschen...** (replace).
4. To place: click the cell once. The prompt is "Definiere die Position des Symboles"; a preview follows; click in the
   drawing.

**Paletten > Bibliothek**: Spiegeln (mirror), Handgriff setzen (set handle), Objekt ausschneiden (cut
out object), Umriße (outlines), Aktuelle Attribute (use current attributes), Skalier. with X and Y, and Komprimieren
(compact).

Messages: a cell already holds a symbol ("Wollen Sie es austauschen?"); "Kein Platz mehr in der
Bibliothek." (library full); a symbol file must not be empty or contain several symbols; "Das vorhergehende Symbol wurde in
dieser Zeihnung benutzt. Starten Sie eine neue Zeichnung, falls Sie ihr Symbol sehen wollen." (start a new drawing to see
the changed symbol).

## View

| Command | Key | What it does |
|---|---|---|
| Basis Fenster (base window) | Shift-1; Option-Shift-1 to type it | the size of the drawing: Links, Unten, Rechts typed, Oben follows |
| Zoom rein (zoom in) | Shift-2; Option-Shift-2 | click two corners of the new window |
| Zoom raus (zoom out) | Shift-3; Option-Shift-3 | click two points to shrink the view |
| Fenster voll (fit all) | Shift-4 | the whole drawing fills the window |
| Neuzeichnen (redraw) | k or Shift-5 | cleans up the screen |

The drawing window is larger than a 640×480 screen: with the base window 0 to 300 only about X 0–185, Y 77–211 mm are
seen. Shift-4 shows everything.

**Einstellungen > Dokument...** (dialog "Zeichnung"): Roll-Grenzen (scroll limits, 3 to 33 screens), Schritt Rollen (scroll
step, 1/10 to 1 screen), Fenster Rollen (page scroll, 1/2 to 2 screens).

## Settings (Einstellungen)

- **Einheiten...** (units, cmd-U): "Linentype Maßst." (line type scale, 1.0); "Koordinaten:" Absolut / Relativ / Polar (the
  coordinate display); "Winkeleinheiten:" Grad dezimal / Grad/Minute/Sekunde / Richtung (bearing); "Maßeinheiten:" (units)
  Millimeter, Zentimeter, Meter, Kilometer, Inch, Fuß (feet), Meilen (miles), the forms "Inch als Fuß", "Inch dezimal",
  "Fuß als Inch", "Fuß dezimal", and Benutzer definiert (user defined).
- **Ebenen...** (cmd-L): see Levels.
- **Dokument...**: see View.
- **Zeichnungs Optionen...**: Zeige Markierung (show markers), Zeige Vorlage (show template), Zeige Symbol (show symbols)
  — ticked; Symbol Umriß (symbol outlines only), Langer Cursor (long cross-hair).
- **Attribute > Farbe…**: Hintergrund (background, 0), Gitternetz (grid, 255), Selektiertes Objekt (selected object, 14).
- **Attribute > Arbeits File…** (work file): File Sicherung (where it is kept): VersaCAD Ordner / System Ordner (folder);
  File Typ: Objekte, Symbole, Schraffur; size klein / mittel / groß / Größe (a typed size).
- **Attribute > Fenster…**: "Paletten Position": Sichern aktuelle Pos. (keep the palette positions) / Grundeinstellung
  (default).
- **Pause**: the program waits for a click.

## Files

| Ablage (File) | English | Key |
|---|---|---|
| Neue Zeichnung | new drawing | cmd-N |
| Öffnen Zeichnung | open drawing | cmd-O |
| Schließen | close; a changed drawing asks "Änderungen abspeichern?" (save changes?) Ja / Nein / Abbruch | cmd-W |
| Sichern... | save | cmd-S |
| Sichern unter... | save as | |
| Information > Gesicherte Zeichnung... / Aktuelle Zeichnung... | about a saved file / the current drawing | |
| Neue Bibliothek, Öffnen Bibliothek | libraries | cmd-B |
| Papierformat... | page setup | |
| Drucken | print | cmd-; |
| Plotter auswählen..., Plotter Einstellungen..., Plotten | plotting | cmd-' |
| Beenden | quit | cmd-Q |

- The save dialog ("Sichern unter:") offers **Alle Objekte** (all objects) or **Nur aktuelle Gruppe** (current group only),
  and **VersaCAD Format** or **PICT Format**. A drawing is a file of type `2D  `, creator `VCAD`; all of it is in the data
  fork. A library is of type `2DL `.
- The open dialog has the boxes **Zuladen** (add to the drawing on screen) and **Objekte in die aktuelle Gruppe** (objects
  into the current group).
- Saving over a file asks the system's "Replace existing …?" (Cancel / Replace).
- **Information > Aktuelle Zeichnung** shows object and symbol memory used and free, the number of symbols, total drawing
  time and time since the last save. **Gesicherte Zeichnung** shows a chosen file's name, levels used (a chart of 1–250),
  plotter pens, total objects and symbols, and time.
- An old drawing is converted on opening: "Konvertierung der alten Zeichnung... Sichern Sie diese Zeichnung unter einem
  anderen Namen um das Original zu behalten." (save under another name to keep the original).
- "Der Name ist schon vergeben (kein VersaCAD File)": the name is taken by a file that is not a VersaCAD drawing.

### Import and export: VersaLINK

VersaLINK (version 2.0, © 1988) is a separate program in English. Quit VersaCAD first.

| Transfer menu | Key |
|---|---|
| VersaCAD to ASCII Text… | cmd-1 |
| ASCII Text to VersaCAD… | cmd-2 |
| VersaCAD to IGES… | cmd-3 |
| IGES to VersaCAD… | cmd-4 |
| VersaCAD to DXF… | cmd-5 |
| DXF to VersaCAD… | cmd-6 |
| Options… | cmd-O |

To export, choose the command, open the drawing, type a name at "Transfer to:" and click **Do It**. To import, choose the
command, pick the file and name the new drawing; there is no message at the end. A drawing imported from DXF comes up in
inches. Options: Drawings or Libraries, Short or Long Form, error file (create or append), carriage
return and line feed. To cancel, hold Command and type a period.

The ASCII export is a readable list of every object with named fields, useful for getting a drawing's numbers out.

## Plotting

1. **Ablage > Plotter auswählen...**: a list of plotters and printers (Apple LaserWriter, Bruning, Calcomp and many more)
   with icons for the connection: modem port, printer port, or **disk, which plots into a file**.
2. **Ablage > Plotter Einstellungen...**: Papier (paper: Plot Fläche = plot area, Papier Größe = paper size, for example
   "A Portrait"), Schirm (screen: Zeichenfläche = drawing area), a pop-up "Beide Proportional" (screen and paper in
   proportion; also not proportional, paper to screen, screen to paper), Grundeinstellung (defaults), Skalierung (scale,
   "Skal. Faktor"), Spezifikation (saved set-ups: Sichern, save; Löschen, delete).
3. **Ablage > Plotten** (cmd-'): for a printer, "Kopien" (copies) and "Farbe" (colour). To a file, click OK and give the
   name at "Plot File sichern unter:". The file holds HPGL plotter commands.

While plotting: "Plott in Bearbeitung..." with Pause and Weiter (continue). If the scale does not fit the paper:
"Skalierung auf dem Schirm ist zu groß für das Papier.". Printing through the system is refused by one
message: "Drucken aus dem System ist noch nicht eingebaut." (not built in yet).

## Versacad3D

Versacad3D **is a viewer and model maker, not a modeller**: it has no drawing or editing tools. It opens a 2D drawing and
either raises each object from its "Z unten" to its "Z oben", or sweeps the drawing round an axis. So draw, and set the
heights, in VersaCAD (see Attributes), save, quit, and start "Versacad3D Deutsch". It needs colour (256 colours), a maths
coprocessor and System 6.0 or later. A window "untitled" opens with the menus Ablage, Kamera,
Zeichnungs Art and Einstellungen.

### A box from a rectangle

1. In VersaCAD: cmd-P, click "Z oben", cmd-A, type `20`, Tab to "Z unten" (leave 0), Return. Draw a rectangle. Save.
2. In Versacad3D press cmd-O and select the drawing. Click **Optionen…** if you want other than the defaults, then
   **Öffnen**.
3. Press cmd-3 (zoom out) if the model is cut off: the first view fits the flat outline only.

A drawing with Z 0 and 0 gives a flat outline. A rectangle becomes a box, a circle or ellipse an open cylinder of facets, a
polygon a prism, an arc a curved wall, a line a flat face.

### Import options ("Optionen…" in the open dialog)

| Option | English | Default |
|---|---|---|
| Z Koordinaten aktiv | use Z: extrude from Z unten to Z oben | on |
| Kontur Rotieren | revolve the outline; then X Achse / Y Achse / Z Achse (axis), Segment Anzahl (segments, 32), Start Winkel (start angle, 0), Rot. Winkel (sweep, 360) | off; X axis |
| Hauptrichtung | main direction: which axis the model is built along | Z |
| Objekt Versatz X, Y, Z | offset of the added object | 0 |
| Max. Auflösung | finest resolution | 20 |

A rectangle revolved about X gives a ring-shaped tube; with "Rot. Winkel" 180, half of it. **The options stay as last set
until you quit.**

**Zuladen** (checkbox in the open dialog) adds the drawing to the model on screen instead of replacing it. The window takes
the added drawing's name, and the view is not fitted again.

### Menus

| Ablage | English |
|---|---|
| Öffnen… (cmd-O) | open a 2D drawing or a .3D model |
| Sichern… (cmd-S) | save the model ("Save drawing as:", type `3D  `, creator `VC3D`); the view is saved with it |
| Sichern als 2D File… | save the view as a VersaCAD 2D drawing |
| Sichern als EPSF File… | save as encapsulated PostScript |
| Drucken Postscript (cmd-P) | print to a PostScript printer on a serial port; "AppleTalk muß ausgeschaltet sein …" (AppleTalk must be off) |
| Beenden (cmd-Q) | quit. **It does not ask to save.** |

| Kamera (camera) | English | Keys |
|---|---|---|
| Zoom rein, Zoom raus | zoom in, out | cmd-1, cmd-3 |
| Schwenk Links, Rechts, Unten, Oben | swing round the centre point: left, right, down, up | cmd-4, 6, 2, 8 |
| Schritt Links, Rechts, Unten, Oben | step the camera sideways or up and down (Links moves the picture to the right) | cmd-J, L, K, I |

| Zeichnungs Art (drawing style; the current one is greyed) | English |
|---|---|
| Oberfläche | filled faces, hidden parts removed, no edge lines |
| Drahtmodell (default) | wire frame |
| Lichtquelle | lit faces |
| Perspektive | perspective |
| Isometrie (default) | parallel projection |

**Objects drawn in colour 255 (black) show as solid black shapes in Oberfläche**, with no edges to tell the faces apart.

**Einstellungen > Voreinstellungen...** (preferences): "Ansicht" X Y Z (camera position), "Mittelpunkt" X Y Z (point
looked at), "Schwenk Schritt" (swing step, 18), "Verschiebe Schritt" (move step, 1). Typing a new Ansicht moves the camera.

**Einstellungen > Fenster** (windows): **Ein Fenster** (one), **Zwei Fenster** (two), **Vier Fenster** (four: plan view top
left, camera view top right, front bottom left, side bottom right).

## Keys

| Key | Action | Key | Action |
|---|---|---|---|
| Shift-q | arrow | Shift-g | group mode |
| l m b p | line, multiple line, rectangle, polygon | c j a s | circle, ellipse, arc, Bezier/spline |
| w z | point, text | d v | linear, angle dimension |
| Shift-m c r s i x | move, copy, rotate, scale, mirror, explode | Shift-e b f h p l t o | trim, break, fillet, chamfer, perpendicular, parallel, tangent, isometry |
| f r x y n t i g o e | the snaps, in the order of their table | Shift-1 … 5, k | view commands |
| Option + a tool key | that tool's options | cmd-I, cmd-P | input, attributes |
| cmd-U, cmd-L | units, levels | cmd-Z, cmd-D, cmd-A | undo, duplicate, select all |

The keys b, c, d, z, k, i, o, t, Option-z, Option-Shift-1 to 3 and Shift-4 are confirmed; the others are as the program's
help lists them.

## Messages

| Message | Meaning |
|---|---|
| Linientype - File auswählen | choose Utilities > VCADpatterns (see Starting it) |
| Die Zeichnung ist zu groß. | drawing too large; at start, usually the wrong colour depth or too little memory |
| Das ausgesuchte Objekt ist zu klein. | the click picked nothing |
| Kann in der Nähe des Punktes keine Linie finden. | click exactly on the line |
| Es sind keine Objekte in der aktuellen Zeichnung | the drawing is empty |
| Es sind keine Objekte in der aktuellen Gruppe. Erst eine Gruppe bilden. | make a group first |
| Kann keine Linie / Rundung / Fase …, weil kein Objekt auf dem Schirm ist. | nothing on screen to work on |
| Die Objekte schneiden sich nicht. | the objects do not cross |
| Kann nicht zwei Punkte auf dem selben Patz bearbeiten. | two points in the same place |
| Diese Zahl ist nicht in dem erlaubten Bereich. / nicht im erlaubten Format. | number out of range / wrong form |
| Ungültige Fenster Größe. | invalid window size |
| Kein Platz im Arbeitsfile für die Schraffur. | make the hatch work file larger |
| Arbeitsfile ist voll! | work file full; quit to save the Bezier curves made |
| Kann Zeichnung nicht speichern. | the drawing cannot be saved |
| Die neuen Einstellungen werden erst nach Neustart aktiv. | settings apply after a restart |
| TRIG nicht lesbar. Programm-Ende. | a support file cannot be read; the program ends |

## Traps

1. Run in 256 colours.
2. If new objects are invisible or very pale, the current colour is 0 or 1: set **Farbe 255**.
3. Text and dimension figures start 0.25 mm high. Set Weite and Höhe (Option-z) first.
4. End text entry with Return on the empty "Text:" field, not with "Abbruch".
5. "Default" in the Attribute palette throws away what you typed.
6. Fillets and chamfers start too small to see.
7. After a tool key that opens a palette, press cmd-I again before typing points.
8. Hatching needs the large hatch work file, and a restart after choosing it.
9. The window is bigger than a small screen: Shift-4 shows everything.
10. An opened drawing comes up with its objects selected: click the arrow on an empty place before pressing Backspace or
    moving things.
11. In Versacad3D: colour 255 renders black, import options stay as last set, and quitting does not ask.
12. **Mirroring more than one object** needs group mode (the G button): without it only one selected object is mirrored.
    "Mit Kopie" stays as last set, also after a restart.
13. In group mode, **click** the mirror point; don't type it. After a typed one the Eingabe palette kept a wrong number that
    could not be replaced ("Diese Zahl ist nicht im erlaubten Format.", this number is not in the permitted format) until
    the program was started again.
14. Hatching can stay **invisible** when a side of the shape lies exactly on another line. Draw the shape to be hatched just
    inside its neighbours.
15. cmd-A pressed while a palette is open can run Alles auswählen (select all) in the drawing.
