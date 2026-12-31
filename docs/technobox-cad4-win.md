# Using Technobox CAD4 bhv Edition 4.1 (Windows 3.x, 1996)

[![A bell crank](pictures/technobox-cad4-win.png)](https://youtu.be/wnuXq5DlXSs)

Technobox CAD4 bhv Edition is a two-dimensional CAD program from Technobox Software GmbH (the program says
"©1987-95"; this build is dated 5 February 1996). It was sold in a book edition by bhv. It is a 16-bit Windows
program with a **German** interface and German help. This manual gives every menu and command its exact German
name with the English meaning beside it.

There's a [film of drawing a bell crank](https://youtu.be/wnuXq5DlXSs) in it.

## Read this first

- **DXF export does not work in this edition.** `Datei > Speichern unter` with the Drawing Exchange Format
  writes a DXF file with a header and tables but **no drawing objects**. It reports success, and opening that
  file in CAD4 gives an empty sheet. (The help and read-me describe DXF export as working.) To get a drawing
  out, use a **Windows metafile** (`Datei > Metafile speichern...`), **print to a PostScript file**, or copy it
  through the Windows clipboard. Keep your drawing as `.TCD`.
- **To end a command, hold Shift and click the right mouse button** (Ctrl+right also works). A plain right click
  only finishes the current object and restarts the command. Escape does not end a drawing command.
- **Typed coordinates are relative** to the last point unless you press **Alt+A** (absolute).
- **The dimension toolbox is hidden** after installation. Show it with **`Fenster > Bemaßung`**.
- **Strg+A is not "select all"** (it opens the sheet settings). Select all is **Strg+Pos1** (Ctrl+Home).

Key names: Strg = Ctrl, Entf = Delete, Einfg = Insert, Pos1 = Home, Rück = Backspace.

## Installing and starting

The program came on two floppy disks. It needs Windows 3.1 (or Windows 3.x in an emulator or virtual machine)
and a math coprocessor (FPU).

1. Copy the contents of both disks into one folder (or use the disks) and run `SETUP.EXE` from Windows
   (`Program Manager > File > Run`). The installer asks for a name and company, then a folder
   (`C:\CAD4BHV`). Choose `Installieren` (install). No serial number or hardware key is asked for.
2. Start **CAD4 bhv Edition** from its program group. The group also holds the read-me and the help.
3. Install with `SETUP.EXE` rather than copying an installed folder: the program checks `WIN.INI` and
   `CAD4BHV.INI` entries and complains of a faulty installation without them.
4. Set a `TMP` variable in `AUTOEXEC.BAT` (for example `set TMP=C:\WINDOWS\TEMP`). Without it some functions
   do not run.

On a present-day computer it runs in **DOSBox-X with Windows 3.1** installed, at 800×600 with 16 colours, with
a 486-class processor setting. Note that DOSBox-X uses F11 and F12 itself, so open and save from the menus
there.

When started, CAD4 reopens the drawing you last worked on. With no drawing open the menu bar holds only
`Datei` and `Hilfe`.

## The screen

- **Title bar:** drawing name, window number and view factor, e.g. `[C:\CAD4BHV\HAUS.TCD - 1 - 59%]`.
  A new drawing is called `Blatt1`, `Blatt2`, ... (sheet 1, 2) until saved.
- **Menu bar:** `Datei` (File), `Bearbeiten` (Edit), `Parameter` (Settings), `Ansicht` (View), `Fenster`
  (Window), `Hilfe` (Help).
- **Function line** under the menu: the selection arrow, the pen list (`Stift`), the line type list
  (`Linienart`), view buttons, the origin button, the snap buttons, the coordinate mode buttons and the current
  coordinates. Resting the pointer on a button shows its name.
- **Toolboxes:** `Zeichnen` (Draw, 22 tools), `Bearbeiten` (Edit, 9 tools), `Bemaßung` (Dimensioning, 14
  tools). They float and can be shown or hidden in the `Fenster` menu.
- **Sheet** with rulers and scroll bars. The absolute origin is the sheet's lower left corner.
- **Status line** at the bottom. **Read it:** it names the running command and says what to click next, for
  example `Zeichne Strecke: Bestimmen Sie den Startpunkt!` (Draw line: set the start point). When nothing is
  running it says `Es ist kein Befehl aktiv. Warte auf Eingabe.` (No command active. Waiting for input.)

## Mouse and keyboard basics

| Action | Result |
|---|---|
| Left click | set a point, pick an element, press a tool button |
| Double click on a tool button | the settings dialog of that tool (where it has one) |
| Right click | finish the current object, restart the command (ends a polyline or curve) |
| Shift+right click, Ctrl+right click | end the command |
| Middle button | mark an element; with Ctrl add to the marked ones (settings in `CAD4BHV.INI`) |
| Shift while setting a second point | hold the direction to 0°, 45°, 90° or 135° |
| F1 | help on the running command |

New and just-changed elements are shown green: they are still **marked** (selected). Their pen colour appears
once the marking is removed. This matters because the edit commands act on whatever is marked.

## A first drawing

This draws a 100 × 60 mm rectangle with a circle and a dimension on A4, and saves it.

1. `Datei > Neu...` (new). In the box `Neues Blatt` (new sheet) press `A4`, then `Quer` (landscape), leave
   scale 1.00 / 1.00 and `Millimeter`, then `OK`. A4 landscape is 297 × 210 mm.
2. If the dimension toolbox is missing, choose `Fenster > Bemaßung`.
3. Click the **rectangle** tool (second row, left column of `Zeichnen`). Press **Alt+A**: the coordinate
   display changes to `AX`/`AY`.
4. Type `20`. The entry box opens. Press **Tab**, type `20`, press **Return**. Then type `120`, Tab, `80`,
   Return. The rectangle appears.
5. Click the **circle** tool (`Zeichne Vollkreis`, third row left). Press Alt+A again if the display shows
   `X`/`Y`. Type `70`, Tab, `50`, Return (centre), then `90`, Tab, `50`, Return (a point on the circle:
   radius 20).
6. Click the dimension tool `Bemaße Strecke` (top left of `Bemaßung`). Click near the lower left corner of the
   rectangle, then near the lower right corner (the corners are snapped), then click below the rectangle
   where the figure should stand. `100` appears.
7. **Shift+right click** to end the command.
8. `Datei > Speichern unter...` (save as). Type a name of up to eight characters, for example `FIRST.TCD`,
   and press `OK`.
9. `Datei > Beenden` (quit). Start CAD4 again: the drawing is reopened. To open another, use
   `Datei > Öffnen...`.

## Entering points

### With the mouse and snapping

Five buttons in the function line decide what a click catches. Several can be on at once; the closest point
wins.

| Button | English | Catches |
|---|---|---|
| `Fange Endpunkt` | snap to end point | the nearer end of the element under the pointer |
| `Fange Mittelpunkt` | snap to centre / middle | the element's middle or centre point |
| `Fange nächsten Punkt` | snap to nearest point | the closest point on the element |
| `Fange Schnittpunkt` | snap to intersection | the nearest crossing of elements |
| `Fange Raster` | snap to grid | the nearest grid point; switches the other four off |

`Raster sichtbar` (grid visible) shows or hides the grid, separately for each window. The grid is only drawn
when its points are at least 4 screen dots apart. The catch radius is set in `Parameter > Fangen...`.

### With the keyboard

When a command asks for a point, type a digit: the coordinate entry box opens. Type the first value, press
**Tab** or **Return**, type the second, press **Return**. You may also enter only one value and give the
other with the mouse, and may type units after a number. The same box is `Bearbeiten >
Koordinateneingabe`.

Four coordinate systems, one at a time (buttons in the function line):

| Key | Name | Meaning |
|---|---|---|
| Alt+X | `XY-Koordinaten` | relative: distance in X and Y from the last point |
| Alt+W | `WL-Koordinaten` | polar: angle (`W`) and length (`L`) from the last point |
| Alt+A | `Absolut-Koordinaten` | from the lower left corner of the sheet |
| Alt+U | `Ursprung-Koordinaten` | from a movable origin |

`Setze Ursprung` (set origin, function line button or F7) then a click or typed point moves the movable origin. Changing the system discards a half-typed point. Look at the label of the coordinate
display (`X`, `AX`, ...) before typing.

## Datei (File)

| Entry | Key | What it does |
|---|---|---|
| `Neu...` (New) | Strg+F11 | new sheet |
| `Öffnen...` (Open) | F11 | open or import a drawing or library |
| `Schließen` (Close) | | close the drawing; asks first if it has unsaved changes |
| `Speichern` (Save) | F3 | save under the present name, overwriting without asking; acts as `Speichern unter` for a new or DXF drawing |
| `Speichern unter...` (Save as) | F12 | save as `.TCD` drawing, `.TCB` library or `.DXF` (see the DXF warning above) |
| `Metafile speichern...` (Save metafile) | | write a Windows metafile `.WMF` |
| `Drucken...` (Print) | Strg+F12 | print |
| 1 ... 8 | | the last files used, libraries included |
| `Beenden` (Quit) | Alt+F4 | leave the program |

The help also describes `Alle schließen` (close all) and `Alles speichern` (save all) for when several drawings
are open.

### The new-sheet box (`Neues Blatt`)

- `Zeichnungsmaßstab` (drawing scale): two numbers, e.g. 1 / 50. An entry that is not a number gives
  `Kein gültiger Maßstab.` (invalid scale).
- `Arbeitseinheit` (working unit): `Inch` or `Millimeter`. The rulers and typed sizes may still be in millimetres after
  choosing `Inch`: set `Parameter > Programm`, `Längen` to `Zoll` as well.
- `Format`: `A0`–`A4` (ISO sheets), `A`–`E` (US sheets, in reverse: `A` gives 44 x 34 in,
  `E` gives 11 x 8.5 in letter), `Drucker` (the printable area of the current printer).
- `Lage`: `Quer` (landscape) or `Hochkant` (portrait).
- `Größe X` / `Y`: width and height, for a size of your own.

The same settings can be changed later with `Parameter > Blatt...`.

### Opening and saving

The file boxes are the usual Windows 3.1 ones with a `Dateiformat` (file type) list, `Verzeichnisse` (folders)
and `Laufwerke` (drives). Names follow DOS rules: eight characters plus extension, otherwise
`Der Dateiname ist zu lang.` (the file name is too long). Saving over an existing file asks
`Replace existing file?`. The help says a description and a picture can be stored with a drawing and are shown
when you choose it in the open box. Do not press Escape to close a drop-down list in these boxes: it
closes the whole box.

The program saves by itself every 15 minutes (`Autosave`, adjustable in `Parameter > Programm...`).

### Metafile

`Datei > Metafile speichern...` writes the **visible layers** as they are currently displayed: with line widths
only if they are shown on screen, and with marked and group colours if those are showing. Remove the
marking and switch on `Linienbreiten darstellen` in `Parameter > Programm...` first if you want true widths.
The status line reports `100 Prozent geschrieben.` (written).

### Printing

`Datei > Drucken...` opens `Drucken`:

- `Zeichnung` (drawing): which area: `Fenster` (current window), `Ganzes Blatt` (whole sheet), or `X`, `Y`,
  `Breite` (width), `Höhe` (height).
- `Gewünschte Ausgabe` (wanted output): `Druckerformat` (fit the printer page) or `Faktor` in per cent
  (100 = true size). Output larger than the page is split over several pages.
- `Druckerausgabe`: page format, `Offset` X/Y, `Quer`/`Hochkant`.
- `Einstellungen`: `Kopien` (copies), `Linienbreiten` (line widths), `Farbe` (colour), `Entwurf` (draft).
- `Drucker...` chooses another installed printer; `Einrichten...` opens the printer driver's setup.

**To a PostScript file:** in the Windows Control Panel install a PostScript printer (for example the Apple
LaserWriter II NT), connect it to `FILE:` and make it the default. Print from CAD4; Windows asks for a file name.

## Bearbeiten (Edit menu)

| Entry | Key | What it does |
|---|---|---|
| `Rückgängig` (Undo) | Strg+Z | take back the last step |
| `Wiederherstellen` (Redo) | Strg+Y, Shift+Rück | bring it back |
| `Ausschneiden` (Cut) | Strg+X | move marked elements to the clipboard |
| `Kopieren` (Copy) | Strg+C, Strg+Einfg | copy marked elements to the clipboard |
| `Einfügen` (Paste) | Strg+V, Shift+Einfg | insert from the clipboard |
| `Löschen` (Delete) | Entf | delete marked elements, without asking |
| `Markieren` (Mark) | F2 | the selection tool |
| `Alles markieren` (Select all) | Strg+Pos1 | mark everything on visible, unlocked layers |
| `Ändern` (Change) | Einfg | edit the properties of marked elements |
| `Koordinateneingabe` (Coordinate entry) | any digit | type a point |

**Clipboard.** Cut and Copy put the elements on the Windows clipboard in CAD4's own format, as a metafile and as
a bitmap, so other Windows programs can paste a picture. Paste accepts only CAD4's own format. Pasted elements are placed in the middle of the window, marked, on the active layer. Use `Bewege`
to put them where they belong. You can copy from one drawing and paste into another, even after closing the
first.

### Ändern (change)

Mark one element and press Einfg to get its own form:

- `Strecke ändern` (line): `Stift` (pen), `Linienart` (line type), `Ebene` (layer), `Winkel` (angle), `Länge`
  (length), end point X and Y. The buttons `bezogen auf Startpunkt` / `bezogen auf Endpunkt` choose which end
  you are changing; `XY Eingabe` switches to coordinates.
- `Kreis ändern` (circle or arc): pen, line type, layer, `Mittelpunkt X`/`Y` (centre), `Radius`, `Startwinkel`,
  `Endwinkel` (start and end angle; 0 and 360 make a full circle).
- Ellipse: centre, `Radius 1`, `Radius 2`, `Drehwinkel` (rotation), start and end angle.
- Text: pen, layer, start point, height, angle, line spacing, alignment, style and the text.
- Dimension: pen, layer, the dimension text and its colour, upper and lower tolerance.
- Symbol: pen, line type, layer, name. Filled area: colour and fill type; bitmap: load another file.

With **several** elements marked the form is `Elemente ändern` (change elements): pen, line type and layer.
`Beibehalten` (keep) leaves a property as it is. The boxes show rounded values, but only values you actually
change are written back.

## Marking (selecting)

Choose the arrow in the function line (or F2):

- click an element to mark it (others are unmarked);
- drag a frame: elements lying **completely** inside are marked;
- hold **Strg** while clicking or dragging to add to the marking, or to unmark an already marked element;
- drag marked elements with the left button to move them roughly. There is no snapping then; use `Bewege` for
  exact moves.

`Parameter > Fangen...` sets which kinds of element can be caught and marked. With
`Bewegen / Kopieren einschließlich teilmarkierter Strecken` switched on, a frame around one end of a line marks
just that end (shown as a diamond), and moving it stretches the line.

## Drawing tools (toolbox `Zeichnen`)

The toolbox has two columns. A tool stays active so you can draw one object after another. The rows, top down:

| Row | Left | Right |
|---|---|---|
| 1 | line | polyline |
| 2 | rectangle | regular polygon |
| 3 | circle | arc counter-clockwise |
| 4 | arc clockwise | ellipse |
| 5 | elliptical arc counter-clockwise | elliptical arc clockwise |
| 6 | curve | chained arcs |
| 7 | text | text below text |
| 8 | parallel | perpendicular |
| 9 | trim | chamfer |
| 10 | fillet | break |
| 11 | tangent | tangent to two circles |

- **`Zeichne Strecke`** (line): start point, end point. The next line starts fresh.
- **`Zeichne Polygon`** (polyline): point after point; right click ends.
- **`Zeichne Rechteck`** (rectangle): two opposite corners. It is stored as four separate lines.
- **`Zeichne N-Eck`** (regular polygon): centre, then a corner. Six corners unless changed. Double click the
  button for `Anzahl der Ecken` (number of corners) and whether the second point gives `Eckmaß` (size across
  corners) or `Schlüsselmaß` (size across flats).
- **`Zeichne Vollkreis`** (full circle): centre, then a point on the circle.
- **`Zeichne Kreisbogen links` / `rechts`** (arc counter-clockwise / clockwise): centre; start point (gives
  radius and start angle); a point giving the end angle.
- **`Zeichne Ellipse`**: centre, end of one axis, end of the other.
- **`Zeichne Ellipsenbogen links` / `rechts`** (elliptical arc): centre, end of the main axis, end of the
  second axis (this is also where the arc starts), end angle.
- **`Zeichne Kurve`** (spline): support points, then right click. At least **five** points are needed
  (`Zum Konstruieren der Kurve werden mindestens 5 Punkte benötigt.`). Double click the button:
  `Punkte pro Span` (points per span, smoothness) and `Gewichtung` (weighting, 2–5; smaller follows the points
  more closely). The result is made of straight segments, kept as a group.
- **`Zeichne verkettete Kreisbögen`** (chained arcs): point after point; each arc continues the previous one
  tangentially. The first arc appears at the third point. Right click ends.
- **`Text`**: give the start point, then type in the box `Texteingabe`. **Strg+Return** starts a new line,
  Return is OK; at most 512 characters. The button `Textparameter...` (Alt+T) sets `Font`, `Ausrichtung`
  (`Links`, `Mittig`, `Rechts`: left, centred, right), `Stil` (`Kursiv` italic, `Fett` bold, `Unterstrichen`
  underlined), `Höhe` (height, normally 5 mm), `Winkel` (angle) and `Abstand` (line spacing, 1 mm). Only fonts
  the current Windows printer can print are offered.
- **`Text unter Text`** (text below text): click an existing text, type the new one. It is placed below, spaced
  by height plus line spacing.
- **`Konstruiere Parallele`** (parallel / concentric): click a line, circle, arc or ellipse, then give the
  points of the new element (for a line: start and end). The result is parallel or concentric to the reference.
  Double click for `mit definiertem Abstand` (fixed distance); then the point only chooses the side.
- **`Konstruiere Lot`** (perpendicular): click a line, then start and end point; the new line is at 90° to it.
  Its angle can be changed in the `Lot` box.
- **`Trimmen`** (trim/extend to a corner): click two elements, each **on the part you want to keep**. Both are
  cut or extended to their crossing. Settings: change both or only the first.
- **`Fasen`** (chamfer): click two lines that meet. Settings: `Fasenwinkel` (angle), `Fasenbreite` (width),
  change both, only the first, or only draw the chamfer.
- **`Abrunden`** (fillet): click two elements (lines or circles). Settings: `Abrundungsradius` (radius), change
  both, only the first, or only draw the arc. To make a circle tangent to two elements, draw "only the
  arc" and then change its angles to 0 and 360 with `Ändern`. The settings box leaves a blank patch in the
  drawing; press Home to redraw.
- **`Knacken`** (break): click the part of an element between two crossings; the element is divided there and
  that piece is marked. A line that nothing crosses stays whole.
- **`Konstruiere Tangente`** (tangent): click the circle or ellipse **near the side where the tangent should
  touch**, then give a start point and an end point. Tangency fixes the direction; your two points only fix
  where the line begins and ends. Double click for a fixed angle. If no tangent fits you get
  `Die Tangente konnte nicht angelegt werden.`.
- **`Konstruiere Tangente an 2 Kreise`** (common tangent): click the two circles, each near the wanted touching
  point. There are four possible tangents; the clicks choose one.

Lines, circles and text take the pen and line type chosen in the function line.

## Edit tools (toolbox `Bearbeiten`)

These act on **marked** elements, so mark first (arrow, or Strg+Pos1 for all), then press the tool. If nothing
is marked you get `Es sind keine Elemente markiert!` (no elements marked); after that, the click that marks an
element is also taken as the command's first point, so it is better to end the command and mark first.

From the top:

1. **`Kopiere`** (copy): reference point, then where that point should go. The copy is added.
2. **`Bewege`** (move): reference point, then its new position.
3. **`Drehe`** (rotate): centre of rotation, a reference point, then the new position of the reference point.
4. **`Vergrößere`** (scale): fixed point, a reference point, then the new position of the reference point. **X and
   Y are scaled separately** by the two distances, so a circle can turn into an ellipse. For an equal scale,
   double click the button (`Skalierung`) and set fixed factors, `X-Faktor` and `Y-Faktor`, each with
   `konstant`; then the first point is enough.
5. **`Spiegle`** (mirror): two points of the mirror axis. The original stays and a mirrored copy is added.
6. **`Rotiere`** (polar array): click the centre; copies are placed round it at once. As supplied it adds five
   copies at 60° steps (six objects in all). Double click for `Anzahl der Kopien` (number of copies),
   `Einzelwinkel` (angle between copies) and `Gesamtwinkel` (total angle).
7. **`Lösche Gruppen-Status`** (ungroup): breaks marked dimensions, symbols and hatchings into single lines,
   arcs and texts; the picture does not change. It asks before doing it.
8. **`Symbol definieren`** (make a symbol): see Symbols and libraries.
9. **`Schraffur`** (hatch): see below.

### Hatching and filling

1. Mark the outline (all elements that bound the area; only marked elements count).
2. Press `Schraffur`. The status line says `Fläche definieren` (define the area).
3. Click inside the area, **nearer to the outer outline than to any island**. Islands lying completely
   inside are left out.

As supplied, this draws 45° hatching. An outline with a gap gives a wrong result or none.

Double click the button for `Schraffur`: `Schraffurmuster` (pattern) `Einfache Schraffur` (single),
or `Kreuzschraffur` (cross);
for each set of lines `Winkel` (angle), `Abstand` (spacing), `Stift` (pen) and `Art` (line type), and for the
second set an `Offset`. The settings belong to the open drawing, but only the drawn strokes are saved, so
another drawing starts with the supplied ones again. Mark the outline first: with nothing marked you get
`Es sind keine Elemente markiert!`.

## Dimensions (toolbox `Bemaßung`)

Show it with `Fenster > Bemaßung`. Two columns, from the top:

| Left | Right | How |
|---|---|---|
| `Bemaße Strecke` (length, arrows inside) | `Bemaße Strecke außen` (arrows outside) | two points, then the text position |
| `Bemaße Strecke links` (text to the left) | `Bemaße Strecke rechts` (text to the right) | same |
| `Bemaße Winkel` (angle, arrows inside) | `Bemaße Winkel außen` (arrows outside) | click one leg, the other, then the text position |
| `Bemaße Winkel links` | `Bemaße Winkel rechts` | same; arrows from outside, text at one end of the arc or the other |
| `Bemasse Radius innen` (radius inside) | `Bemasse Radius außen` (radius outside) | click the circle or arc; drawn at once |
| `Bemaße Kreis` (diameter) | `Bemaße Kreis innen` (arrows inside, figure outside the circle) | `Kreis`: one click. `innen`: click the circle, then the text position |
| `Bemaße Kreis außen` (arrows and figure outside) | `Bemaße Hinweis` (leader note) | `außen`: circle, then text position. `Hinweis`: arrow tip, end of the leader, then type the note |

A dimension is one group: figure, lines and arrowheads move together.

Double click a dimension button for `Bemaßungseinstellung` (dimension settings):

- `mit Maßhilfslinien` (with extension lines); `Obere`/`Untere Toleranz` (upper/lower tolerance);
- `Präfix` (ø diameter, ± plus-minus, ~ approximately) and `Suffix` (° degrees);
- `Streckenbemaßungsart` (direction of the dimension line for the four length tools):
  `nach Definitionspunkten` (parallel to the two points), `Horizontal`, `Vertikal`, or `im Winkel von`
  (at a given angle);
- `Weitere...` (more): font, text height, text and tolerance colour, `Nachfolgende '0' abschneiden` (drop
  trailing zeros), `letzte Nachkommastelle hochstellen` (raise the last decimal), number of decimals, end marks
  for each end (`Maßpfeil` arrow, `Maßpunkt` dot, `Maßstrich` stroke, or none), and the extension lines' upper
  and lower length and gap from the object.

## The function line

From left to right: the selection arrow (`Elemente markieren`); the **pen** list; the **line type** list; view
buttons (whole sheet, redraw, zoom window, larger, smaller); `Setze Ursprung` (set origin); the snap buttons
and grid button; the coordinate entry button; the coordinate display.

**Pens** (`Stift`): the pen gives new elements their width and colour. As supplied: 1 = 0.18 mm red,
2 = 0.25 blue, 3 = 0.35 green, 4 = 0.50 black, 5 = 0.70 yellow, 6 = 1.00 magenta, 7 = 1.40 cyan,
8 = 2.00 grey. **Line types:** six, lettered A to F. A dashed or dotted line can look solid at small view
factors; zoom in. Dimensions ignore the line type choice.

## Parameter (Settings)

| Entry | Key | |
|---|---|---|
| `Programm...` | Strg+P | general settings |
| `Blatt...` (sheet) | Strg+A | scale, unit, size, sheet colour |
| `Fangen...` (catch) | Strg+F | what can be snapped and marked |
| `Linienart...` (line types) | Strg+L | pens and line types |
| `Raster...` (grid) | Strg+R | grid |
| `Ebenen...` (layers) | Strg+E | layers |
| `Befehle` (commands) | | settings boxes of the tools |

**Programm... (`Programmparameter`).** `Zeichenfenster` (drawing window): `Text als Rechteck darstellen` (show
texts as boxes), `Linienbreiten darstellen` (show line widths; off as supplied), `Fadenkreuz` (large
crosshair), and colours for locked layers, groups and marked elements. `Konstruktionsvorschau` (preview while
drawing): none, frame (`Rahmenvorschau`) or real. `Einheiten` (units): lengths (millimetre ... mile), angles
(degrees, gon, radians), decimal places. `Sonstiges`: `Autosave Zeit` (autosave interval, minutes), `Warnton`
(beep on errors), `Einstellung speichern` (keep settings), `Tooltips anzeigen`. `Fensterrand`: rulers and
scroll bars.

**Blatt... (`Blattparameter`).** Scale, unit and sheet size as in the new-sheet box, `Blattfarbe...` (sheet
colour), and `Hintergrundbitmap`: load a bitmap as a backdrop, with its position, width and height.

**Fangen... (`Fangen - Markieren`).** `Elemente`: `Punkt`, `Strecke` (line), `Kreis`, `Ellipse`, `Text`;
`Gruppen`: `Symbol`, `Schraffur`, `Bemassung`; `Alle Elemente`, `Alle Gruppen` (all); the partly marked lines
switch (see Marking); `Fangradius` (catch radius).

**Linienart... (`Linienparameter`).** For each of the eight pens a width and, by sliders, an RGB colour. For each
line type A–F a pattern as a list of lengths in 1/100 mm (or 1/1000 inch): `500,200,100,200,0` means 5 mm
drawn, 2 mm gap, 1 mm drawn, 2 mm gap, repeat; 0 ends the list; at most 16 values. The changed table is saved with the drawing. The pen and line
type selected when you close the box become current.

**Raster... (`Raster`).** `Linealraster` (ruler grid) or `2D-Punktraster` (dot grid, selected as supplied),
`X-Abstand` and `Y-Abstand` (spacing, 10 mm), `Rasterfarbe...` (colour).

**Ebenen... (`Ebenenauswahl`, layers).** A new drawing has one layer, `Grundebene` (base layer). `Neu...` adds
one (name up to 30 characters without spaces), `Ändern` renames, `Löschen` deletes after asking. Each layer is
marked **A** `Aktiv` (active: new elements go here; only one, always visible, never locked), **S** `Sichtbar`
(visible), **G** `Gesperrt` (locked: cannot be changed).

**Befehle** (commands submenu) opens the same boxes as a double click on the tool: `Abrunden...` (fillet),
`Bemaßungseinstellung...` (dimension settings), `Fasen...` (chamfer), `Kurve...` (curve), `N-Eck...` (polygon),
`Parallele...`, `Rotieren...` (polar array), `Schraffur...` (hatch), `Skalierung...` (scale), `Tangente...`,
`Textparameter...`, `Trimmen...`.

## Ansicht (View)

| Entry | Key | |
|---|---|---|
| `Gesamtes Blatt anzeigen` (show whole sheet) | Shift+Pos1 | |
| `Bildneuaufbau` (redraw) | Pos1 | repaints the view, e.g. after deletions |
| `Ausschnitt verändern` (zoom window) | F5 | press at one corner, drag to the other, release. The status line asks for the first corner |
| `Darstellung größer` (larger) | Page Down | doubles the view factor |
| `Darstellung kleiner` (smaller) | Page Up | halves it |
| `Darstellungsfaktor...` (view factor) | Strg+D | type a factor; 100% shows the sheet at true size |

The menu labels the two zoom keys `Hoch` and `Runter`, but it is Page **Down** that enlarges. The cursor keys
scroll the view.

## Fenster (Window)

- `Navigator`: opens or closes the symbol library browser.
- `Zeichnen`, `Bearbeiten`, `Bemaßung`: show or hide the three toolboxes (a tick means shown).

With several drawings open the help also describes `Überlappend` (cascade), `Nebeneinander` (tile) and
`Symbole ordnen` (arrange icons).

## Symbols and libraries

A symbol is a named group of elements that can be placed again and again. Libraries are `.TCB` files. An
example library, `BIBLIO\BEISPIEL.TCB`, is installed with the program. Symbols cannot be nested.

**Make a symbol and save it in a library**

1. Mark the elements.
2. Press `Symbol definieren` in the edit toolbox. The box `Neues Symbol definieren` opens.
3. Type a `Name` (at most 12 characters).
4. To keep it for other drawings, tick `In folgender Bibliothek zusätzlich speichern` (also save in this
   library). `Neu anlegen...` creates a new library (type e.g. `TEILE.TCB`); `Bestehende...` adds to an existing
   one. Press `OK`.
5. Click the **first reference point**, then the **second** (`Definiere Symbol: Bestimmen Sie den ...
   Referenzpunkt!`). They say where the symbol is held and which way it points.

The library is written at once; there is no separate save.

**Load a library and place a symbol**

1. `Fenster > Navigator`. In the Navigator's own menu choose `Datei > Öffnen...`, pick the `.TCB` (or old
   `.SY3`) file. The symbol names are listed.
2. Click a name. A preview shows it with its two reference points.
3. On the sheet, give the position of the first reference point, then of the second. The **distance** between
   your two points sets the size (twice as far apart as when the symbol was made gives double size), and their
   direction turns the symbol. For a fixed size use `Skalierung...` below.

The Navigator remembers its library when the program is started again. Its menu also has `Datei > Schließen`
(close the Navigator; the library stays loaded) and `Bearbeiten >` `Löschen` (delete the chosen symbol
from the library, after asking; this cannot be undone), `Entleeren` (unload the library without deleting the
file) and `Skalierung...` (place with fixed X and Y factors). A file that is open already as a library
or drawing cannot be opened a second time.

## Hilfe (Help)

`Index`, `Befehle` (commands), `Koordinateneingabe` (coordinate entry), `Benutzeroberfläche` (user interface)
and `Über Technobox CAD4 bhv Edition` (about). F1 shows help for the running command.

## Files

| Type | Use | Read | Write |
|---|---|---|---|
| `.TCD` | CAD4 drawing | yes | yes |
| `.TCB` | symbol library | yes | yes (with `Symbol definieren`, or `Speichern unter`) |
| `.TC3`, `.SY3` | drawings and libraries of the earlier CAD/3 | yes | no |
| `.DXF` | AutoCAD exchange, releases 8–12 to read | yes | **empty of objects** (see above) |
| `.PLO` `.PLT` `.HGL` | HPGL plot files | yes | no |
| `.TC2`, `.SY2` | Technobox CAD/2 (Windows, TOS) | yes | no |
| `.TDR` `.CAD` `.SYM` `.TSY` | Technobox Drafter, CADDesigner, CAD/1 | yes | no |
| `.WMF` | Windows metafile | no | yes |

A `.TCD` file stores the full path it was saved under.

### Importing older and foreign drawings

Use `Datei > Öffnen...` and choose the type in `Dateiformat`. An opened DXF becomes a drawing with the same name
and the ending `.TCD`: do not save it over a good drawing of that name, especially as a DXF made by this edition
opens as an empty sheet. From the read-me:

- **DXF:** releases 8 to 12; 3-D values are ignored; texts use the Windows font Modern; line widths are not
  taken over; blocks may be nested up to 10 deep and become groups; dimensions arrive as plain elements; points
  become arrow markers; elements beyond 256 layers go to layer 256. The program warns that the converter is made
  for release 10 and asks before reading other versions.
- **CAD/2 (Windows or TOS) and Drafter for TOS:** install the two vector fonts `TSIMPLE1.FON` and
  `TSIMPLE2.FON`, supplied with the program, in the Windows Control Panel.
- **Drafter for Windows and CADDesigner:** filled areas are lost, texts come out longer, and colours and widths
  are mapped to the eight pens.
- **HPGL:** HPGL-1 commands are converted as far as possible. The converter has a box for scale and area.

The drawing import box can merge the imported layers with the existing ones or put everything on the active
layer.

## Settings file

`C:\WINDOWS\CAD4BHV.INI` (edit only with CAD4 closed): working folders, window position, autosave time,
tooltips and last symbol name in `[Program]`; what the middle and right buttons do in `[Mouse]`
(`RightButton=Start:`, `ShiftRightButton=Break`, `MiddleButton=ElementSelect`); the toolboxes, with
`Visible=` 0 or 1, in `[TOOLBOX1]` to `[TOOLBOX3]`; the import and export filters in `[READFILTER]` and
`[WRITEFILTER]`. The file `CAD4BHV.TCD` in the Windows folder is the base drawing from which new sheets take
their settings; without it no new drawing can be made.

## Traps and messages

- A command will not end: **Shift+right click**.
- A typed point lands in the wrong place: check `X` (relative) against `AX` (absolute).
- An edit command did something odd: end it, mark first, then start it.
- `Der gewählte Befehl und der aktive Befehl schließen sich gegenseitig aus!` (the chosen and the running
  command exclude each other): end the running command first.
- `Die Zeichnung '...' wurde noch nicht gespeichert. Soll die Zeichnung nun gespeichert werden?` (not yet saved;
  save now?).
- **Large drawings:** the program contains a warning that *this version* saves only a limited number of elements,
  breaks up symbols, hatchings and dimensions, and loses the rest, and asks whether to save anyway
  (`Zeichnungen werden in dieser Version nur mit den ersten ... Elementen abgespeichert`). If
  it appears, answer no and split the drawing.
- A title reading `Keine Lizenz - KEIN SPEICHERN` means an unlicensed state in which nothing can be saved; reinstall with `SETUP.EXE`.
- The Vergrößere tool distorts unless X and Y move in proportion or fixed factors are set.
- A metafile shows green where elements were still marked when it was written.
