# Using Malz++Kassner CAD 4.5 Economy (version 4.52, Windows, German, 1997)

[![A branding iron for apple crates](pictures/malz-kassner-cad-45.png)](https://youtu.be/raW9QM3P7DI)

Malz++Kassner CAD is a 2D drawing and drafting program for 32-bit Windows, made by the German company Malz++Kassner, the maker of the later CAD6. This manual is about the **Economy** edition, "Version 4.52d, 1997-Nov-24". The package only describes the larger Professional and Workstation editions. The program speaks German; every command below is given by its exact German name with an English meaning.

The help file describes commands the Economy edition does not have; see [What Economy lacks](#what-economy-lacks).

There's a [film of drawing a branding iron for apple crates](https://youtu.be/raW9QM3P7DI) in it.

## Running it today

It runs under Wine (tested: Wine 11, 32-bit program).

- The package is a self-extracting archive (`MALZ_CAD.exe`) holding numbered setup-disk folders. Extract it (7-Zip does), copy the contents of all the `_disk` folders into one folder inside the Wine drive, and run `install.exe` from there.
- Run setup under a **German locale** (`LANG=de_DE.UTF-8`). Without it setup stops with "Fehler MKUNZIP (28)".
- In setup choose *Komplett-Installation*, *Weiter* (next), *Ja* (yes), and *Überspringen* (skip) for the unlock disk and for the shortcut.
- The program is `C:\mkcad4\release4.exe`. A drawing path may be given after it.
- Use an ordinary window manager. In a Wine virtual desktop the toolbars, status bar and hint window drop behind the main window after the first click.
- If menus stop reacting to clicks after a while, set `GrabPointer` to `N` in the Wine registry key `HKCU\Software\Wine\X11 Driver`.

## Trial limits

Unregistered, the program shows **Gesperrte Version** ("locked version") over the drawing. It is a 30-day evaluation. According to its own notice, after 30 days it tells you once, and from the next start it cannot save files, print unaltered or copy to the clipboard. Registration is under *Hilfe > Bestellen & Freischalten* (order and unlock) and needs a key from the maker tied to your user name.

## Starting and the screen

At start you get, in turn: a notice *WICHTIGER HINWEIS!* (important note: this version is quite old), the about box, and on the first run the 30-day notice and a welcome box *Willkommen zu CAD 4.5!* with *Tour*, *Tutorial*, *Referenz* (reference), *Weiter* (continue, Esc) and *Programm beenden* (quit). Untick *Zeige diesen Dialog beim Programmstart* to stop the welcome box appearing.

The window has:
- the **menu bar**: Datei, Bearbeiten, Konfiguration, Gestalten, Zeichnen, Geometrie, Trimmen, Beschriften, Bibliothek, Extra, Hilfe;
- a **top bar**: new, open, save and print icons; line widths `0 .13 .18 .25 .35 .5 .7` (mm); line styles; the coloured line icons set the colour of **lines**, the coloured squares further right the colour that areas are **filled** with;
- a **left toolbar** (*Leiste*): line, rectangle, circle, arc, text, zoom and edit tools;
- a floating tool window (*Werkzeug*) with option buttons, including pens;
- rulers, and the drawing area with the sheet shown as a dashed pink frame. The origin is the sheet's lower left corner;
- the **status line**: coordinates x and y (also dx, dy, length l, angle w while drawing), memory, *Befehl=* (current command) and *Eingabe=* (what the program is waiting for). **Read Eingabe= whenever you are unsure what to do.**
- the **Ratgeber** (adviser), a small window of hints for the current command.

A new drawing is A4 upright, scale 1:1, millimetres, and is called *(Namenlos)* (unnamed). A `*` after the name in the title bar means unsaved changes.

## The basics

### Choosing commands
Menus open with a click. A letter shown at the right of a menu entry is also a hotkey that pops up that submenu at the mouse: **L** Linie, **G** Tangente, **P** Polygon, **K** Kreis (circle), **O** Kreisbogen (arc), **R** Schraffur (hatch), **W** move/copy, **D** rotate, **T** trim object, **F** trim area, **X** text, **M** dimension, **Y** block, **U** move points, **Z** zoom. Then press the number or letter of the entry. A command stays active, so you can repeat it, until you choose another.

### Mouse
- **Left click**: give a point or pick an object.
- **Right click**: cancel the current input. With no input under way it opens the *Grafisches Menü* (a palette of icons); close it with its close button.
- What the right and middle buttons do can be changed in *Konfiguration > Einstellung > Maustastenfunktion*, including a text menu in place of the icon palette.
- **Esc** takes back the last point entered (*Punkteingabe zurück*).
- **Space** redraws the window.

### Selecting objects
When the status line says *Objekte wählen* (choose objects):
- **Click an outline**: that object is chosen and the command runs at once.
- **Hold Strg (Ctrl) and click** several; the command runs when you release Strg. Choosing an object twice deselects it.
- **Hold Umschalt (Shift)** and give two corners: everything in that area. **Umsch+F6** switches whether objects that only reach into the area count.
- **Umsch+Q** or **F10**: everything. Under Wine F10 may be taken by the window system; Umsch+Q works.
- **F11** (or Q): the previous selection again; **F12**: the permanent selection.
- If several objects lie under the click, a small box at the bottom of the screen lets you pick one.
- Objects on hidden or frozen layers cannot be chosen.
- **Umsch+Esc** (or N) during selection opens a selection filter.

### Snapping
**Hold Umschalt while clicking a point** to snap. **F6** switches snapping on permanently. *Extra > Fangmodi* (snap modes) sets what is caught; keys 1–9 are shown beside them:

| Entry | Catches | On at start |
|---|---|---|
| 0 Fangen aktiv (F6) | snap always on | no |
| 1 Mittelpunkt | centre / midpoint | no |
| 2 Quadrant | quadrant points of circles | no |
| 3 Kante | any point on an edge | no |
| 4 Eck- / Endpunkt | corners and ends | yes |
| 5 Schnittpunkt | intersections | yes |
| 6 Geometrie | construction geometry | yes |
| 7 Markierung | marks | yes |
| 8 Sonstiger Punkt | other points | no |
| 9 Relativ | relative to a caught point | no |
| A Fangradius... | snap radius (10) and tolerance (1) | |

### Typing coordinates
Press **F8** and then Enter, or click the x field in the status line (*Koordinateneingabe*). Enter confirms, Esc leaves, Tab moves between the fields. If Tab does not reach the y field (it doesn't under Wine), type x, then click the y field and type y.

The help's variables: `x`, `y` absolute; `dx`, `dy` relative to the last point; `l` or `r` length or radius; `w` or `a` angle in degrees. Sums may be typed (`x=100+30/4`, `x=x+150`), and units (`x=15cm`, `l=-50mm`). Typical pairs: `x= y=`, `dx= dy=`, `w= l=`.

### Grid, right angles, multiples
- **F3** display grid, **F4** position grid (points jump to it). Set them up with Umsch+F3 and Umsch+F4. Under Wine, F4 has been seen to close the program without asking: save first.
- **F5** *Orthogonalmodus* (right angles only); Umsch+F5 its settings.
- **F7** *Duplikat / Mehrfachlinie*: when changing objects, work on a copy; when drawing, draw several parallel or concentric objects at once.
- **Umsch+Esc** or **N**: *Parameter ändern*, the options of the current command; restart the input afterwards.

## A first drawing

A plate with a round hole, hatched, dimensioned and labelled.

1. **Rectangle.** *Zeichnen > Polygon > 4 Rechteck*. Click one corner, then the opposite corner.
2. **Hole.** Press **K**, then **1** (*Kreis > Standard*). Click the centre inside the rectangle, then a point for the radius.
3. **Hatch round the hole.** Press **R**, then **2** (*Generierte Fläche*, generated area). Hold **Strg**, click the rectangle's outline and the circle, release Strg. The status line asks *Bezugspunkt eingeben* (reference point). Click **inside the plate, close to one of its sides**; then click **outside the circle but close to it**, still inside the plate. **Right-click** to finish. 45° hatching appears between the two outlines. If it is wrong, *Bearbeiten > Undo* and try again with the points nearer the outlines.
4. **Dimension.** Press **M**, then **1** (*Strecke, Punkte*). Holding Umschalt, click the lower left corner, then the lower right corner. Then click below the rectangle: that places the dimension line (*Maßlinienposition*) and the figure appears.
5. **Text.** Press **X**, then **1** (*Standard*). Type the text in the box, set *Schrifthöhe* (letter height, mm), press **OK**, and click where it goes. If OK answers *"Kein Eintrag selektiert"* (no entry selected), close that message, choose a font from the *Schrift* list, even the one shown, and press OK again.
6. **Save.** **Strg+S**. Choose a folder and name (`.t4g`), press *Speichern*. A box asks for *Titel*, *Thema* (subject), *Autor*, *Kommentar*; leave them empty if you like and press OK.
7. **Quit** with *Datei > Beenden*, start again, and **Strg+O** to open the file.

Do not use *Schraffur > 1 Objekte* for a part with a hole: it hatches the union of the chosen outlines, straight across the hole.

## Menu reference

Entries are listed as Economy shows them, with their numbers or hotkeys.

### Datei (File)
| Entry | Meaning and use |
|---|---|
| Neu | new drawing; asks *Speichern?* (Ja / Nein / Abbruch = yes / no / cancel) if the current one has changes. The new drawing is based on the standard elements in `RELEASE4.T4G` |
| Öffnen... (Strg+O) | open a drawing |
| Speichern (Strg+S) | save; the first time it works as *Speichern unter* |
| Speichern unter... | save as a new file |
| Zeichnungsliste... (C) | list of up to 14 recently used drawings |
| Import (Strg+I) | see below |
| Export (Strg+E) | see below |
| Drucken... (Strg+P) | print all or part. Needs an installed Windows printer; without one you get "Druckereinstellungen fehlerhaft." (printer settings faulty) |
| Beenden (Alt+F4) | quit; asks about unsaved drawings |

**Import** (add to the current drawing):
- *1 TVG 4.5 (\*.T4G)*: objects, block instances, blocks and settings of another drawing; the *Optionen* button chooses which.
- *2 Erweitertes Metafile (\*.EMF)* and *3 Windows Metafile (\*.WMF)*: converted into drawing objects. Choose the file; a WMF is placed at once at its own position.
- *4 Windows Bitmap (\*.BMP)*: places a picture; give the lower left corner and the size.
- *5 -Integrieren*: store linked bitmaps inside the drawing.
- *6 -Aktualisieren*: reload all bitmaps from disk.

**Export**: *1 TVG 4.5 (\*.T4G)* (chosen objects or elements into a new drawing), *2 Erweitertes Metafile (\*.EMF)*, *3 Windows Metafile (\*.WMF)*. You first choose the objects (Umsch+Q = all), then the file. For WMF the program asks whether the file should have a *"plazierbaren Dateikopf"* (placeable header): answer *Ja* for use in other Windows programs. The export command stays active afterwards; choose another command before going on.

### Bearbeiten (Edit)
| Entry | Meaning and use |
|---|---|
| Undo (Strg+Z / Rück) | take back the last change to objects, one step at a time. The menu also shows the Backspace key (*Rück*); under Wine use Strg+Z |
| Redo (Strg+A) | only directly after Undo |
| Undoinformation löschen | discard the undo memory |
| Ausschneiden (Strg+X) | cut chosen objects to the Windows clipboard |
| Kopieren (Strg+C) | copy them there |
| Einfügen (Strg+V) | paste; an EMF on the clipboard becomes drawing objects |
| Angaben zur Zeichnung... | title, subject, author, comment of the drawing |
| Befehlsliste... (H) | list of the last 20 commands, to run one again |

### Konfiguration
**Blattformate...** (sheet sizes): *Format* list (DIN A4 at start), *Orientierung* (upright or landscape icons), *Breite* (width) and *Höhe* (height) in mm. Objects are not moved by a change.

**Ebenen** (layers)
- *1 Liste...* (Umsch+F12; under Wine use the menu): picks the current layer. A new drawing has *\*Standard*, *Bemaßungen* (dimensions), *Blöcke* (blocks), *Dokumentation* (a sub-group), *Geometrie*, *Markierungen* (marks), *Schraffuren* (hatching), *Texte*, *Zeichnung* (drawing, current at start). *+ Editieren...* and *? Listenfenster anzeigen* (keep the list on screen) are at the bottom.
- *2 Editieren...*: the layer manager. For the selected layer: *Anzeigen* (show), *Ausgeben* (print), *Einfrieren* (freeze: visible but cannot be chosen), *Ignorieren* (not snapped to), *Abdunkeln* (grey). Buttons *Neu* (new), *Name*, *Löschen* (delete), *Aktivieren* (make current), *Bildschirm* and *Ausgabe* (screen and print appearance), *Selektion*, *Ebenenzustand* (layer state), *In Datei* (to file). Tick *Merkmale für Bildschirm und Ausgabe identisch* to use the same look for both.
- *3 Vorgaben...*: which layer each kind of object goes to automatically.
- *4 Normalzustand*: show and print every layer again, unfreeze, un-grey. It cannot be undone with *Undo*.
- *5 Undo*: undoes layer-management changes.

**Koordinatensysteme** (coordinate systems): *1 Liste* (Umsch+F11) choose; *2 Editieren* define, change, delete; *3 Ursprung setzen* (Umsch+U) click a new origin; *4 Anzeigeraster aktiv* (F3); *5 -editieren* (Umsch+F3); *6 Positionsraster aktiv* (F4); *7 -editieren* (Umsch+F4). Scale and units belong to the coordinate system.

**Stifte** (pens): *1 Liste* (Umsch+F10) choose a pen; *2 Editieren* define pens; *3 Vorgaben* which pen each kind of object uses; *4 Linienmuster* (Umsch+F7) define line patterns.

**Zoom** (Z)

| Key | Entry | Shows |
|---|---|---|
| 1 | Ausschnitt (A) | the rectangle you drag out by two corners |
| 2 | Übersicht (B) | all objects as large as possible |
| 3 | Seite (S) | the whole sheet |
| 4 | Originalgröße | true size; set up the monitor size in *Optionen > Allgemein* first |
| 5 | Faktor... | a typed zoom factor |
| 6 | Vorherige Ansicht (keypad ÷) | the previous view, up to 20 back |
| 7 | Mitte festlegen (keypad ×) | centre the view on the cursor |
| 8 | Zoom verdoppeln (keypad +) | ×2 |
| 9 | Zoom halbieren (keypad −) | ÷2 |

Arrow keys, Pos1 (Home), Ende (End) and Bild up/down scroll the view; the step is set under *Extra > Steuertasten > Schritt einstellen*.

**Elemente als Standard sichern**: make the current sheet size, layers, coordinate systems, pens and line patterns the start state of new drawings (stored in `RELEASE4.T4G`).

**Fenster** (windows): *1 Neu anordnen* (rearrange); *2–4 Fenster 2/3/4 vergrößern* (swap an extra drawing window with the main one, Umsch+2…4); then tick entries for what is visible: *Übersicht* (overview, Umsch+V), *Leiste* (toolbar, Umsch+L), *Stiftliste* (pen list, Umsch+I), *Ebenenliste* (layer list, Umsch+E), *Status* (status line, Umsch+S), *Werkzeug* (tool window, Umsch+W), *Merkmalsfenster* (properties, Umsch+J), *Blockliste* (block list, Umsch+Y), *Ratgeber* (adviser, Umsch+R).

**Programmstatus...**: user, memory and system information.

**Optionen**: *1 Fenster...* (Umsch+F) look of the dialogs; *2 Allgemein...* memory and monitor; *3 Pfade...* default folders per file type; *4 Dateioptionen...* how files are loaded and saved, including the default author.

**Einstellung** (preferences): *1 Bildschirm* (Umsch+B) screen layout and some accuracies; *2 Ausgabe* (Umsch+A) how printing looks; *3 Genauigkeit* (Umsch+G) display accuracy; *4 Farben* (Umsch+X) screen colours; *5 Zeitformat* date and time format; *6 Blockliste*; *7 Tastenbelegung ändern* (Umsch+T) assign keys to commands; *8 -anzeigen* show the key list, with a *Standard* button to restore it; *9 Maustastenfunktion* (Umsch+M); *0 Öffnen* and *A Speichern als* load and save a preferences file; *B Angaben* its description.
**-als Standard sichern** saves the preferences for the next start; **-speichern beim Beenden** does so automatically on quitting.

### Gestalten (modify)
| Entry | Meaning and use |
|---|---|
| Merkmale ändern (J) | change colour, width, layer and object-specific values of existing objects |
| Text / Attribute editieren (E) | edit texts, dimension texts, block attributes |
| Objekte löschen (Entf) | delete: choose objects; they go without a question |
| -bearbeiten | handle objects directly with the mouse: move, scale, rotate, shear |
| -bewegen / kopieren (W) | *1 Standard*, *4 Relativ* |
| -skalieren | *1 Faktoren*, *2 Proportional*, *3 Beliebig* |
| -drehen (D) | *1 Mittelpunkt*, *2 Beliebig* |
| -spiegeln | *1 Horizontal*, *2 Vertikal*, *3 Gerade* (mirror) |
| -verzerren | shear *Horizontal* or *Vertikal* about a reference point |
| -ausrichten | align or centre, see below |
| Einzelnen Punkt bewegen | drag one defining point of an object |
| Punkte bewegen (U) | move several chosen points together: *1 Standard*, *4 Relativ* (by typed amounts) |
| Gruppieren | *1 Objekte gruppieren* (group), *2 Gruppierung lösen* (ungroup) |
| Reihenfolge | drawing order: *Nach hinten* (to back), *Hinter Objekt* (behind an object), *Vor Objekt* (in front of one), *Nach vorn* (to front) |

**Move and copy.** *Standard*: choose objects, give *Bezugspunkt* (base point), then *Zielpunkt* (target). Hold **Strg while giving the target** to leave the original; each further click while Strg is held makes another copy. *Relativ*: type the distance.

**Scale.** *Faktoren*: choose objects; a box offers 0,5 0,707 1,0 1,414 2,0 or separate *Horizontaler* and *Vertikaler Faktor*, and *Duplikat* (keep the original). Scaling is about the centre of the chosen objects. *Proportional* and *Beliebig* fit the objects into a rectangle you give.

**Rotate.** *Mittelpunkt*: about the centre of the selection; a box with 0° to 315° in 45° steps, *Rotation [deg]* (positive = anticlockwise) and *Duplikat*. *Beliebig*: give the centre and angle by points.

**Mirror.** *Horizontal* flips each chosen object left to right in place; *Vertikal* top to bottom; *Gerade* about a line you give.

**Align**: centred on the sheet (*Zentriert, Blatt* horizontal, vertical, both) or in a frame (*Zentriert, Rahmen*), or against a line (*Horizontal* left, middle, right; *Vertikal* top, middle, bottom).

Decimal numbers use a **comma** in dialogs.

### Zeichnen (draw)

**Linie (L)**
| Key | Entry | Input |
|---|---|---|
| 1 | Standard | start point, end point (the tool at start-up) |
| 6 | Lot | perpendicular to a line, circle or ellipse |
| 7 | Parallele | parallel to a line; the start point sets the distance |
| 8 | Parallele numerisch... | parallel at a typed distance |
| 9 | Winkel zu Linie... | at a typed angle to a line |
| 0 | Winkelhalbierende | bisector of two lines |
| B | Linienzug | open chain of joined lines |
| D | Zickzacklinie | zigzag line; tooth size follows the line width |

**Tangente (G)**: *1 Objekt - Punkt* (from a point to touch a circle or ellipse), *4 Objekt - Punkt - Endpunkte* (on that tangent, with free end points), *5 Winkel - Objekt - Endpunkte* (tangent at a typed angle), *6 Objekt - Objekt* (touching two circles or ellipses).

**Polygon (P)**: *1 Dreieck* (triangle), *2 Viereck* (four-sided), *3 Parallelogramm*, *4 Rechteck* (two opposite corners), *5 Beliebig* (any closed polygon).

**Regelmäßiges Polygon**: *1 Standard*: a box asks *Seitenanzahl* (number of sides, 3 at start), then give *Mittelpunkt* (centre), radius and angle. *3 Durch 3 Punkte* and *5 Seitenlänge - Mitte* (side length and centre).

**Kreis (K)**
| Key | Entry | Input |
|---|---|---|
| 1 | Standard | centre, then radius |
| 3 | Durch 3 Punkte | three points on it |
| 5 | Inkreis | circle inside a triangle |
| 6 | Konzentrisch | same centre as another circle or arc |
| 7 | Tangential | given centre, touching a line, circle or ellipse |
| 8 | Gerade - Gerade - Gerade | touching three lines |
| 9 | Radius - Punkt - Punkt | typed radius, through two points |
| 0 | Radius - Objekt - Punkt | typed radius, touching an object, through a point |
| A | Radius - Objekt - Objekt | typed radius, touching two objects |

**Kreisbogen (O)**: *1 Standard*: centre, radius, start angle, end angle. **F2** reverses the direction of arcs; **Umsch+F2** changes the arc mode. *3 Durch 3 Punkte* (two ends and a point on the arc) and *5 Konzentrisch zu Kreis*.

**Ellipse**: *1 Rechtwinklig* (axes upright: centre, then one point giving both half-axes), *2 Gedreht* (rotated axes), *3 Beliebig* (the two half-axes given separately, at any angle).

**Ellipsenbogen** (elliptical arc): *1 Rechtwinklig*, *2 Beliebig*.

**Bogenmodus** (Umsch+O): *Bogen* (plain arc), *Sektor* (pie slice), *Segment* (cut off by a chord), for arcs drawn afterwards; also change mode or direction.

**Freihandlinie** (freehand) draws by following the mouse and smoothing into lines.

**Spline**: click the points the curve passes through; right click to end.

**Kurve** (curve): an open chain of line, arc and Bézier pieces.

**Fläche** (area): a closed, fillable outline of the same pieces. Give the start point; a box then offers the next piece: *1 Endpunkt* and *2 Relativpolar* (line); *3 Beliebige Tangente* and *4 Tangentiale Tangente* (Bézier); *5 3 Punkte*, *6 Tangential - Endpunkt*, *7 Mitte absolut - Endwinkel*, *8 Mitte relativpolar - Bogenwinkel* (arcs); *9 Neue Kontur* (another outline, for holes); *Ende* (finish), *Zurück* (step back), *Abbruch* (cancel). **Click the numbered buttons**; typing a digit goes into the *Richtung [deg]* field. After choosing a piece, click points; right click brings the box back. *Ende* closes the outline with a straight line. For *3 Punkte* give the arc's end point first, then a point it passes through.

**Schraffur (R)** (hatching)
- *1 Objekte*: choose closed outlines; the **union** of their areas is hatched at once.
- *2 Generierte Fläche*: choose the outlines that bound the area, then give one or more reference points and finish with a right click (which here **runs** the command). Each reference point goes near an outline element that belongs to the wanted area; which side of it you click decides what is found. The help's picture: paint poured at the point spreads until it meets a chosen object. If it reports an error on a closed area, raise the tolerance.
- *3 Schraffurenliste...* (Umsch+F8, under Wine use R then 3): *0 \*Standard*, *1 Vollinie 0,25 auf 5mm, 135°*, *2 … 45°*, *3 … 45°+135°* (cross-hatch), *+ Editieren*. *Neu* resets the choice to *\*Standard*.
- *4 -Editieren* (hatch types), *5 -Linienfolgen* (line sequences), *6 Fixpunkt setzen* (anchor of block-based hatching).

### Geometrie (construction geometry)
| Entry | Meaning |
|---|---|
| Geometrie anzeigen (F9) | show construction geometry (ticked at start) |
| -einfrieren (Umsch+F9) | so it cannot be chosen |
| -im Hintergrund | draw it behind the objects (ticked at start) |
| Markierung | place a point mark, usable for snapping |
| Teilung | divide a distance (*1 Strecke*), an object's outline (*2 Objekt*) or a two-dimensional field (*3 Feld*); marks are placed at the divisions |
| Mehrfachkopie | multiple copies: *1 Markierungen* (at every selected mark), *2 Rotation* (round a centre), *3 Schrittweise* (fixed step), *4 Strecke* (along a distance), *5 Objekt* (along an object), *6 Feld* (in a two-dimensional array) |

### Trimmen (trim)

**Objekt trimmen (T)**
| Key | Entry | Effect |
|---|---|---|
| 1 | Herausschneiden | cut a piece out. Click the object on the part to lose, then two cut points. A click outside the two points removes both ends and keeps the middle |
| 2 | Aufspalten | split in two |
| 3 | Komplett zerlegen | break into lines, circles and arcs |
| 4 | Länge / Radius bis Punkt | change a line's length or an arc's radius to a point |
| 5 | Länge / Radius bis Objekt | the same, to another object |
| 6 | Winkel bis Punkt | change a line's direction or an arc's angle to a point |
| 7 | Winkel bis Objekt | the same, to an object |
| 8 | Drehsinn umkehren | reverse the direction, without visible change |

**Fläche trimmen (F)**: *1 Fläche generieren* (build an area from separate outline pieces), *5 Konturen kombinieren* (several areas' outlines into one area), *6 Auflösen in Konturen* (split again), *7 Startpunkt festlegen* (set where an outline starts).

**Ecke trimmen** (trim corner): click line 1, then line 2; both are lengthened or cut to meet. Click the parts you want to **keep**.

**Ecke fasen** (chamfer): *Objekt - Objekt* (two lines; type angle and length first), *Eine Ecke* (one corner inside a curve or area), *Komplett* (all its corners).

**-runden, Außenbogen** (round a corner outwards, fillet): the same three. *Objekt - Objekt*: type *Radius*, then click the two lines.

**-runden, Innenbogen** (scooped corner): the same three.

**Objekt wandeln in** (convert object to): *1 Invertieren* (show the other part of a circle or ellipse arc), *A Kurve*, *B Fläche*.

### Beschriften (text and dimensions)

**Text (X)**: *1 Standard*: a box with the text, *Schrift* (font), *Schrifthöhe [mm]* (5,0), *Drehwinkel* (angle), *Zeichenabstand* (letter spacing), *Zeilenabstand* (line spacing), *Stauchung* (width factor), *Neigung* (slant), *Tabulatorabstand*, *Unterstreichen* (underline) and three alignments; OK, then click the position. Up to 8000 characters, several lines. *2 Rahmen*: text fitted into a rectangle you give. *4 Auflösen*: break text into curves or areas.

**Maßlinie** (dimension line on its own): *Gerade* (straight) or *Gebogen* (curved), with end symbols.

**Bemaßen (M)**
| Key | Entry | Measures |
|---|---|---|
| 1 | Strecke, Punkte | distance between two points you click |
| 2 | Strecke, Objekt | length of a line or edge |
| 3 | Abstand, Objekt - Punkt | object to point |
| 4 | Abstand, Objekt - Objekt | between two objects |
| 5 / 6 | Radius, Punkte / Objekt | radius |
| 7 / 8 | Durchmesser, Punkte / Objekt | diameter |
| 9 / 0 / A | Winkel: Punkte / Linie - Linie / Kreisteil | angle |
| B / C | Bogenlänge: Punkte / Kreisteil | arc length |
| D | Koordinaten | label a point's coordinates |

*Strecke, Punkte* takes three clicks: start point, end point, position of the dimension line. With other settings of *Maßparameter* more steps can be asked for (line direction, line end, position and direction of the figure); watch *Eingabe=*.

**Maßparameter...**: settings for new dimensions; change existing ones with *Merkmale ändern*. **Maßlinie editieren**: *Drehen* (turn), *Positionieren* (move). **Maßzahl editieren**: turn, move, or *Aktualisieren* (recalculate after a change of scale) the figure. **Schriften...**: font settings and loading the program's own fonts.

### Bibliothek (blocks and libraries)

**Block (Y)**
- *2 Erzeugen (Einsetzpunkt)* (create with insertion point): choose the objects (Strg+click several), click the *Bezugspunkt* (insertion point), and in the box type a name under *Block:*. *Bibliothek: \* Interne Blöcke* keeps it inside the drawing. Options: *Objekte durch Instanzen ersetzen* (replace the originals by an instance), *Standard-Attribute übernehmen* (on), *Attribute editieren*, *Merkmale editieren*, *Merkmale auflösen* (on). Press OK. New folders are made with *4 Bearbeiten*.
- *3 Erzeugen (Rahmen)*: the same, but you give a frame that sets the block's extent.
- *1 Einsetzen...* (insert): pick the block; set *Skalierung* (scale) and *Rotation* (buttons 0, 45, 90, 180, 270°), *Ebene vererben* (the instance's layer overrides), *Anzeigen* (preview), *Lokale Attribute Übernehmen / Editieren*. Press OK, then click where it goes. **Every further click places another instance** until you choose another tool; a right click may not end it.
- *4 Bearbeiten...*: delete, copy, rename blocks and folders, edit their attributes.

**Interne Blöcke aufräumen** removes blocks no longer used. **Instanzen auflösen** replaces instances by their objects. **Bibliotheken...** loads, saves and sets up libraries. The installed `bibliothek` folder holds `DinDraft`, `DinLQ`, `Forms`, `Helvetic` and `Times` (`.t4l`).

### Extra
| Entry | Meaning |
|---|---|
| Alles wählen (F10 / Umsch+Q) | select everything |
| Vorherige Auswahl (F11 / Q) | previous selection |
| Permanente Auswahl nutzen (F12) | select the permanently marked objects |
| Permanente Auswahl | *Setzen* (mark), *Löschen* (unmark), *Invertieren* |
| Bereichsmodus ändern (Umsch+F6) | how area selection counts |
| Koordinateneingabe (F8 / Eing) | type a point |
| Punkteingabe zurück (Esc) | take back the last point |
| Parameter ändern (Umsch+Esc / N) | options of the current command |
| Duplikat / Mehrfachlinie (F7) | copy mode / parallel lines |
| Orthogonalmodus (F5), -Parameter (Umsch+F5) | right-angle mode |
| Fangmodi | snap modes, see above |
| Steuertasten | menu forms of keys: redraw (space), the mouse buttons, Alt, arrows, page keys, *Schritt einstellen* (scroll step) |

### Hilfe
*Index der Referenz* (reference index), *Hilfe zum aktiven Befehl* (F1), *Hilfezeiger* (Umsch+F1, then click the thing you want explained), *Hilfe verwenden*, *Bestellen & Freischalten* (order and unlock), *Wichtige Informationen* (important information), *Infos über Malz++Kassner CAD* (about). The help is a Windows `.hlp` file (`C:\mkcad4\release4.hlp`), one topic per command; a system without a `.hlp` viewer needs one added.

## Files

| Kind | What it is |
|---|---|
| `.t4g` | the drawing format, "TVG 4.5 Zeichnungen" |
| `.t4l` | block libraries |
| `.emf`, `.wmf` | export and import |
| `.bmp` | import only |
| `.dup` | duplicate copy named in the help; Economy has no command for it |
| `RELEASE4.T4G` | the template for new drawings |

A `.t4g` file is plain text in the Windows Western character set, starting `Malz++Kassner TVG 4.50;`, with sections `=DRAWING=;` … `=END=;` for the description, colours, hatchings, pens, line patterns, layers, windows and objects; block definitions follow at the end. Coordinates are millimetres from the middle of the sheet. It stores two dates and the drawing details you typed. Older TommySoftware drawings have the header *TVG 4.00* or earlier; the program folder includes converters for older generations (`t2g_t3g.exe`, `t3g_t4g.exe` and others). The package has no DXF import or export.

## Traps

- **Circles and letters look too wide:** the monitor size in *Konfiguration > Optionen > Allgemein* doesn't have the shape of your screen. On a wide 16:9 screen with the original setting everything is a third too wide. Enter the width and height of your screen; check it again after a restart, it can go back.
- **After 30 days unregistered you cannot save.** Keep an eye on the date.
- **F4** switches the position grid but has been seen, under Wine, to close the program without asking.
- **"Kein Eintrag selektiert"** on leaving the text box: pick a font from the list first.
- **Right click** cancels; with nothing to cancel it opens the icon palette. In *Generierte Fläche* it runs the command.
- **Hatching with *Objekte* covers holes.** Use *Generierte Fläche*.
- **Commands stay active.** After inserting a block or exporting, pick another tool before clicking about.
- In the *Fläche* box use the mouse, not digit keys.
- Saving after *Speichern unter* may ask "Die Datei ... ist bereits vorhanden." (the file already exists): *Weiter* (continue) overwrites.
- The colours of lines and of fillings are set separately. A line does not change if you only pick one of the coloured squares.

## What Economy lacks

The help file also documents these commands, which are not in the Economy menus:

- **Datei:** *Sonstiges* (destroy drawing, make/load duplicate, archive, automatic saving), *Bereich drucken* (print an area), export to BMP (whole or area).
- **Bearbeiten:** *Kommentartext* (comment text).
- **Konfiguration > Ebenen:** the whole *Ebenenverwaltung* submenu (choose, assign, freeze, hide layers by clicking objects).
- **Gestalten:** move and copy *Lotrecht* and *Parallel* (also for points), scale by *Referenzstrecke*, rotate by *Referenzpunkte*.
- **Zeichnen:** lines *Auf Gerade*, *Horizontal*, *Vertikal*, *Mittelsenkrechte*, *Mittenkreuz*, *Äquidistante*; horizontal and vertical tangents; regular polygons *Auf Kreis*, *Durchmesser*, *Innenradius*; circles *Auf Kreis* and *Durchmesser*; arcs *Auf Kreis*, *Durchmesser*, *Konzentrisch zu Kreisteil* and the three *Radius* methods; *Auf Ellipse*.
- **Geometrie:** drawing construction lines, tangents, circles and ellipses. Only marks, division and multiple copy remain.
- **Trimmen:** *Kurve trimmen*; area union, intersection and difference; conversion to circles, ellipses, zigzags and so on; *Begrenzung* (clipping boundaries).
- **Beschriften:** reference text (*Referenz*), *Berechnen* (area and length).
- **Bibliothek:** position numbers, parts list (*Stückliste*), converting external blocks, replacing blocks or libraries.
