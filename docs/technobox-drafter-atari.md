# Using Technobox Drafter light 2.0 (Atari ST, German, 1990)

[![The plate of a meat chopper](pictures/technobox-drafter-atari.png)](https://youtu.be/oAyLftnkKdg)

Technobox Drafter light 2.0 is a two-dimensional technical drawing program for the Atari ST with a monochrome screen, made by Technobox Software GmbH of Bochum (copyright 1985-1990). The menus and messages are German; this guide gives each name exactly as the screen shows it, with the English meaning. It draws lines, circles, arcs and ellipses with layers, hatching, symbol libraries and automatic dimensioning, and saves drawings as `.TDR` files.

The disk has no manual and no help file, only a short introduction, `README.TXT`. The introduction speaks of a full product with a thick manual, sold for DM 798, and says that the Drafter can also read drawings of Campus Draft, Campus CAD and TechnoboxCAD/1.

There's a [film of drawing a meat chopper plate](https://youtu.be/oAyLftnkKdg) in it.

## Running it today

In the Hatari emulator: a plain ST with a **monochrome** monitor and 4 MB of memory; the EmuTOS 1.4 system image works. Put the program's folder on a GEMDOS hard disk (a folder of the host that Hatari shows as `C:`) and start `TBDRAFT\TBDRAFT.PRG`. In another resolution the program's text is `Diese Bildschirmauflösung wird nicht unterstützt!` (this screen resolution is not supported).

## Your first drawing

Names of the tool icons are given as **row and column** of the toolbox on the left, counted from 1. Point at an icon and click it; the line under the window title then shows the tool's name and what it wants next.

1. At the start only the `Datei` (file) menu works. A menu drops down when the pointer touches its title; click the entry. Choose `Datei > Neu...` (new), or press `Control-N`.
2. In the box `Neue Zeichnung erstellen` (create new drawing) type a name of up to 8 letters, for example `ERSTE`. Leave the sheet size `A3`, the format `Quer` (landscape) and the scale `1/1`. Click `O K`. If a drawing of this name exists the program asks `Überschreiben?` (overwrite?).
3. **Rectangle.** Click the icon in row 2, column 3 (`Rechteck: 1.Eckpunkt (a)`, first corner). Type `x=50,y=50` and press Return: a field `Befehl:` (command) opens at the first key. The prompt becomes `Rechteck: 2.Eckpunkt (r)`: type `x=120,y=80` and press Return. These are width and height, because `(r)` means relative to the last point.
4. **Circle.** Click row 4, column 1 (`Vollkreis: Mittelpunkt (a)`, centre of a full circle). Type `x=110,y=90` and Return. A box `Radius:` appears. Press Escape to empty its field, type `20` and press Return.
5. **Line.** Click row 2, column 1 (`Strecke: Startpunkt (a)`, start of a line). Type `x=50,y=200` Return, then `x=120,y=0` Return.
6. **Dimension.** Click row 10, column 1 (`Streckenbemaßung: Strecke definieren (a)`, pick the line to measure). Click on the bottom edge of the rectangle. At `Maß plazieren (r)` click a little below it. The number `120.0` is filled in by the program.
7. **Text.** Choose `Text > Texthöhe...` (text height), press Escape, type `10`, press Return. Click row 2, column 5 (`Text: Einzeiligen Text positionieren`, place a line of text). Type `x=50,y=230` Return. In the box `Text:` type your words and press Return.
8. **Save:** `Datei > Sichern`, or `Control-S`. It asks `Eine Datei mit gleichem Namen existiert bereits. Überschreiben?` (a file of this name exists, overwrite?) even for a new drawing, because `Neu` has already made the file: answer `Ja` (yes).
9. **Leave:** `Datei > Ende`, or `Control-Q`.
10. **Open it again:** start the program, choose `Datei > Laden...` (load, `Control-L`), click in the `Selection` line of the file box, type `ERSTE.TDR` (press Escape first if the line is not empty) and press Return. Clicking the name in the list works too; scroll to it if need be.

## The screen

| part | what it shows |
|--|--|
| menu bar | `Datei` (file), `Blatt` (sheet), `Parameter`, `Linie` (line), `Text`, `Symbol`, `Maß` (dimension), `Schraffur` (hatching) |
| window title | the drawing's path; a `*` in front of it means there are unsaved changes |
| top left | `x:` and `y:`, the position of the crosshair |
| status line | the name of the current tool and what it expects, or an answer such as a measurement. At times `Ebene: >1<(  )`: the layers |
| left | the toolbox, 13 rows of 5 icons |
| middle | the sheet. The crosshair is the mouse |
| right and bottom | scroll bars, for use when zoomed in |

The origin `x=0, y=0` is the bottom left corner of the sheet; y goes up.

## Giving points, values and the end of a tool

- **With the mouse:** click in the sheet.
- **By typing:** `x=20,y=30` then Return. A decimal point is a point. Numbers without `x=` and `y=` do not make a point.
- The prompt ends in **`(a)`**, absolute (measured from the origin), or **`(r)`**, relative (measured from the point before).
- **Pointing at things:** prompts such as `Strecke definieren` (pick a line), `Kreis definieren` (pick a circle) and `Element definieren` (pick an element) want a click on the thing itself.
- **A frame** (`Rahmen`) is given by two opposite corners: the first absolute, the second relative.
- **Value boxes:** several tools open a small box at the pointer (`Radius:`, `Abstand:` distance, `Kreisabstand:` distance between circles, `Winkel:` angle and so on) with a value already in it. Return or `O K` takes it; Escape empties the field so that you can type another. `ABBRUCH` (cancel) drops the entry: nothing is drawn, and the next click brings the box again. While a box is open nothing else reacts, so deal with it first.
- **After an action the tool stays chosen** and asks again. Choose another icon to leave it. A right click does not end a chain of lines or arcs.

The introduction also says that command shortcuts or points such as `x=0,y=0` can be put on the function keys, by typing them into a form.

## The toolbox, icon by icon

Icons are listed by row, then column (1 to 5). The German names are the ones the status line shows. "Box" means a value box as above.

### Row 1: the view

| col | name | how it works |
|--|--|--|
| 1 | `Vergrößerung wählen` (zoom window) | click two opposite corners of the part to enlarge. The scroll bars then move about |
| 2 | `Letzte Vergrößerung` (previous zoom) | goes back to the last enlarged view |
| 3 | `Volles Blattformat` (whole sheet) | shows the whole sheet |
| 4 | redraw | draws the picture again; removes marker crosses |
| 5 | `Ursprung setzen (r)` (set origin) | click a point. From then on the coordinates shown, and the absolute ones you type, count from there. The drawing does not move |

### Row 2: straight things and text

| col | name | order of clicks and prompts |
|--|--|--|
| 1 | `Strecke` (line) | `Startpunkt (a)`, `Endpunkt (r)`. Then it asks for a new start |
| 2 | `Polygon` (chain of lines) | `Startpunkt (a)`, then `Endpunkt (r)` again and again; each piece is an ordinary line starting where the last ended. Choose another icon to stop |
| 3 | `Rechteck` (rectangle) | `1.Eckpunkt (a)`, `2.Eckpunkt (r)`: two opposite corners. Makes four lines |
| 4 | `Dreieck` (triangle) | three corners, each after the first relative to the one before. Makes three lines |
| 5 | `Text` | see Text below |

### Row 3: construction and corners

| col | name | order of clicks and prompts |
|--|--|--|
| 1 | `Lot` (perpendicular) | `Strecke definieren (a)`: click the line. `Startpunkt (a)`, `Endpunkt (r)`: draws a line at right angles to the picked one, from the start point; of the end point only the distance in that direction counts |
| 2 | `Parallele` (parallel) | click the line; box `Abstand:` (distance, at first 10.0); `Startpunkt (r)`, `Endpunkt (r)`: the two points say on which side and how far along the new line runs |
| 3 | `Abrunden` (round a corner) | `1.Strecke definieren (a)`, `2.Strecke definieren (a)`: the two lines get an arc of the radius set in `Parameter > Abrundungsradius...` and are shortened. Parallel lines cannot be rounded, and only lines of the active layer (texts in the program) |
| 4 | `Trimmen` (trim) | click two lines: both are cut back, or lengthened, to where they cross. The side of each that you clicked is kept |
| 5 | `Fasen` (chamfer) | click two lines: the corner is cut off by a straight piece, set by `Fasenbreite...` (width, at first 10) and `Fasenwinkel...` (angle, at first 45) |

### Row 4: circles and arcs

| col | name | order of clicks and prompts |
|--|--|--|
| 1 | `Vollkreis` (full circle) | `Mittelpunkt (a)`: give the centre. Box `Radius:` (at first 10.0, later the last value). Each further centre you give gets a circle of the same radius, without asking. The box does not come back in the same session, even after other icons and a new drawing. Restart the program to type a new radius |
| 2 | `Kreisbogen links` (arc anticlockwise) | `Mittelpunkt (a)` centre, `Kreisanfang (r)` start, `Kreisende (r)` end. Start and end are both measured from the centre |
| 3 | `Kreisbogen rechts` (arc clockwise) | the same, turning the other way |
| 4 | `Kreis durch 3 Punkte` (arc through 3 points) | three points, each relative to the one before |
| 5 | `Verkettete Kreisbögen` (chained arcs) | the first arc takes three points; each further arc takes only two more and starts at the end of the last. The status line says `Kreis durch 3 Punkte: 2.Punkt (r)` and `3.Punkt (r)` in turn |

### Row 5: lines and circles on circles

| col | name | order of clicks and prompts |
|--|--|--|
| 1 | `Normale` (line along a radius) | `Kreis definieren (a)`: click the circle. `Startpunkt (a)`, `Endpunkt (r)`: a line pointing away from the circle's centre; only the part of the end offset in that direction counts |
| 2 | `Tangente` | click the circle; box `Winkel:` (angle of the line, at first 45.0); `Startpunkt (a)`, `Endpunkt (r)`: a line at that angle touching the circle |
| 3 | `Gemeinsame Tangente` (common tangent) | `1.Kreis definieren (a)`, `2.Kreis definieren (a)`: the touching line is drawn at once |
| 4 | `Konzentrischer Kreis` (concentric circle) | click the circle; box `Kreisabstand:` (distance, at first 10.0): a circle round the same centre, that far from the first |
| 5 | `Ellipse` | `Mittelpunkt (a)`, `1. Radius/Hauptachse (r)` (first radius, the main axis), `2. Radius (r)` |

### Row 6: erasing and changing lines

| col | name | how it works |
|--|--|--|
| 1 | `Bereich löschen` (erase area) | two corners of a frame; what lies inside goes |
| 2 | `Element löschen` (erase element) | click the element; it goes at once, without asking |
| 3 | `Löschen zwischen 2 Punkten` (erase between two points) | `1.Punkt (a)`, `2.Punkt (r)` on a line: the piece between them is removed and two lines remain. The program has a prompt for circles too |
| 4 | `Linienart ändern` (change line style) | first set the style and pen you want in the `Linie` menu, then click an element: **that element** takes them |
| 5 | `Linientyp wechseln` (exchange line type) | first set the style and pen you want, then click an element: **every element with the same style and pen** as the clicked one takes the new ones, including text of that pen |

### Row 7: editing made things (`Modi` = modify)

| col | name | how it works |
|--|--|--|
| 1 | `Symbol auflösen` (explode symbol) | click a placed symbol; `Soll dieses Symbol wirklich in einzelne Elemente aufgelöst werden!` (really break this symbol into single elements?) `Ja` / `Nein` |
| 2 | `Text ändern` (edit text) | click a text; in the box `modifiziere Text:` change it and press Return |
| 3 | `Schraffur auflösen` (explode hatching) | click a hatch line; `Soll diese Schraffur wirklich in Strecken aufgelöst werden?` (really turn this hatching into lines?) `Ja`: it becomes ordinary lines |
| 4 | `Bemaßungstext ändern` (edit dimension text) | click a dimension's number. Box `Neues Maß:` (new value); then `Obere Toleranz:` (upper tolerance) and `Untere Toleranz:` (lower tolerance); leave them empty for none |

### Rows 8 and 9: move, copy, turn

| row, col | name | order |
|--|--|--|
| 8, 1 | `Spiegeln` (mirror) | frame the things; then `Spiegelachse definieren (a)`: **click an existing line** as the mirror axis. A mirrored copy is made, the original stays. A click on no line does nothing |
| 8, 2 | `Rotieren` (rotate) | frame; `Rotationsmittelpunkt definieren (a)` (centre); box `Anzahl der Rotationen:` (how many copies); box `Rotationswinkel:` (degrees). 3 and 90 give copies at 90, 180 and 270 degrees. The original stays |
| 8, 4 | `Strecke dehnen` (stretch line) | click a line near the end to move, then click the new place. The end goes where you click, not only along the line |
| 8, 5 | `Kreisbogen schließen` (close arc) | click an arc: it becomes a full circle |
| 9, 1 | `Bereich kopieren` (copy area) | frame, then `1.Punkt definieren (a)`, `1.Punkt plazieren (a)`, `2.Punkt definieren (r)`, `2.Punkt plazieren (r)`: two points of the framed things, each followed by where it shall go. The same offset twice is a plain copy; a different one turns and scales it |
| 9, 2 | `Element kopieren` (copy element) | click the element, then give the offset from the original; repeats for further copies |
| 9, 3 | `Bereich bewegen` (move area) | as 9, 1, but the original goes |
| 9, 4 | `Element bewegen` (move element) | click the element, then give the offset: `x=50,y=-20` moves it 50 right and 20 down |

A frame takes only elements that lie wholly inside it. Crosses left on the screen are markers only.

### Row 10: straight dimensions

The number is measured and written by the program. The four first icons differ in where arrows and number go, as their pictures show.

| col | arrows and number |
|--|--|
| 1 | arrows inside, number in the middle |
| 2 | arrows from outside, number in the middle |
| 3 | arrows from outside, number to the left |
| 4 | arrows from outside, number to the right |
| 5 | not a measurement: an **arrow with your own text** (a leader) |

For columns 1 to 4: `Strecke definieren (a)`, click the line; `Maß plazieren (r)`, click where the dimension line shall be. With `Maß > Punktbemaßung` ticked they measure between two points instead: `1.Punkt definieren (a)`, `Endpunkt definieren (r)`, then the place. Only points that exist in the drawing can be used (`Es können nur vorhandene Punkte bemaßt werden!`).

For column 5: click where the arrow points, click where the text shall go (the status line says `Streckenbemaßung: 1.Punkt definieren (a)` and `Maßabstand definieren (r)`), type the text in the box `Maßeingabe:`.

### Row 11: angle dimensions

`1.Strecke definieren (a)`, `2.Strecke definieren (a)` (click the two lines), `Maß plazieren(r)`. Where you place it decides which angle is measured: it can be the large, outer one. Column 1 has the arrows inside, 2 outside, 3 the number to the left, 4 to the right.

### Row 12: diameter and radius

| col | name | how it works |
|--|--|--|
| 1 | `Durchmesserbemaßung innen` (diameter, arrows inside) | click the full circle, then place the number **outside** the circle |
| 2 | `Durchmesserbemaßung außen` (diameter, arrows outside) | the same, with the arrows from outside. A number placed inside gets `Bei der Durchmesserbemaßung außen muß die Maßzahl außerhalb des Vollkreises plaziert werden!` |
| 3 | `Durchmesserbemaßung` (diameter) | one click on the circle: dimension through the centre |
| 4 | `Radienbemaßung außen` (radius, outside) | one click on the circle or arc: `R30.0` |
| 5 | `Radienbemaßung innen` (radius, inside) | the same, drawn inside |

Diameters can be given to full circles only (`Bei der Durchmesserbemaßung können nur Vollkreise bemaßt werden!`).

### Row 13: asking the program (`i` icons)

The answer appears in the status line.

| col | name | click | answer |
|--|--|--|--|
| 1 | `Koordinateninformation` | an element | its points, for a line `xs= ys= xe= ye= l= w=` (start, end, length, angle) |
| 2 | `Elementinformation` | an element | layer, line style, pen: `Ebene=1 ... Vollinie Stift=3` |
| 3 | `Schnittpunkt Strecke-Strecke` | two lines | where they cross, `xs= ys=`, marked with a cross |
| 4 | `Schnittpunkt Kreis-Strecke` | a circle, then a line | the two crossing points, `xs1= ys1= xs2= ys2=` |
| 5 | `Schnittpunkt Kreis-Kreis` | two circles | the two crossing points |

If there is none: `Kein Schnittpunkt !`

## The menus

A menu drops when the pointer touches its title and stays until you click; keys typed meanwhile are lost. A tick marks a setting that is on. In the menus `^` means hold Control; the other sign means hold Alternate. Grey entries cannot be used at the moment. The Atari symbol at the far left holds the desk menu, with the program's entry and the desk accessories.

### Datei (file)

| entry | key | what it does |
|--|--|--|
| `Neu...` (new) | Control-N | box `Neue Zeichnung erstellen`: `Zeichnungsname` (name), `Blattgröße` (sheet size: `A5 A4 A3 A2 A1 A0`, American `A B C D E`), `Blattformat` `Hochkant` (portrait) or `Quer` (landscape), `Maßstab` (scale), `Abbruch`, `O K`. The file is created at once |
| `Laden...` (load) | Control-L | opens a drawing from the file box |
| `Zuladen...` (merge) | Control-M | adds the elements of another drawing to this one, at their own coordinates |
| `Sichern` (save) | Control-S | saves under the current name, after asking `Überschreiben?` |
| `Sichern unter...` (save as) | Control-C | file box; the new name becomes the current drawing |
| `Plotfile` | | writes `NAME.TPL`, the file that the output program prints or plots |
| `Auto. sichern` (autosave) | | box `Automatisches Sichern alle x Minuten:` (save every x minutes), 0 at first |
| `Arbeit sichern` (save settings) | | writes the present settings to `TBDRAFT.INF` beside the program |
| `An Ausgabe` (to output) | Control-O | starts the printing and plotting screen, below |
| `Metafile` | Control-F | GEM metafile export; refused in this version |
| `Fremdprogramm...` (other program) | Control-P | run another program; refused in this version |
| `Ende` (quit) | Control-Q | leaves the program |

With unsaved changes the program asks `ZEICHNUNG BEENDEN: Möchten Sie die Zeichnung sichern?` (finish the drawing: save it?) `Abbruch` / `Ja` / `Nein`.

The two refused entries answer `Drafter light 2.0 ! Befehl in dieser Version nicht möglich.` (not possible in this version). The program also holds texts for other limits of this edition, among them `In dieser Operation ist der Drafter light in der Leistung eingeschränkt worden` (restricted in Drafter light). Saving works.

### Blatt (sheet)

| entry | key | what it does |
|--|--|--|
| `Ebene aktivieren` (activate layer) | Alternate-A | box `Ebene aktivieren:`, a layer number. New elements go on the active layer. For a layer that does not exist the program's text asks `Ebene erstellen?` (create it?) |
| `Ebene einblenden` (show layer) | Alternate-E | type the number of a hidden layer |
| `Ebene ausblenden` (hide layer) | Alternate-U | type a layer number; its elements disappear. The active layer cannot be hidden |
| `Ebene löschen` (delete layer) | | type a number; `Soll diese Ebene wirklich gelöscht werden!` `Nein` / `Ja`. **`Nein` is preset, so Return keeps the layer**; click `Ja` to delete. The active layer cannot be deleted |
| `Ebene symbolisch` | | a tick-off setting for the display of layers |
| `Blatt Information...` | | name, scale, active layer, sheet size `Blattgröße (x / y)` in mm (fields that can be edited), drawing size and free memory |
| `Raster aktiv` (grid on) | Alternate-R | points you click jump to the grid |
| `Raster sichtbar` (grid visible) | Alternate-I | shows the grid as dots |
| `Linienraster` (line grid) | | shows it as squared paper instead |
| `Rasterabstand` (grid spacing) | | box, 10.000 at first; its title gives the smallest spacing that can be shown at this zoom, such as `Rasterabstand:3.759` |
| `Fangen` (catch) | Alternate-F | a click near an existing point takes exactly that point. Catching goes before the grid (says the introduction) |
| `Fangradius...` | | how near, in screen pixels; 3.0 at first |

The status line shows the layers as `Ebene: >2<1,( )`: the active one in `> <`, then the other visible ones, and in the brackets the hidden ones.

### Parameter

| entry | what it does |
|--|--|
| `Abrundungsradius...` | radius for `Abrunden`, 10.000 at first |
| `Fasenbreite...`, `Fasenwinkel...` | chamfer width and angle, 10.000 and 45.000 at first |
| `Beide Elemente` / `Erstes Element` / `Kein Element` | which lines rounding and chamfering shorten: both (preset), only the first clicked, or neither |
| `Skalierung...` (Alternate-M) | box `Maßstab:` (scale), 1.000 at first |
| `2 - dimensional` | ordinary drawing (preset) |
| `Isometrie`, `Dimetrie` | the crosshair and grid follow isometric or dimetric axes |
| `X-Y-Z Achsen...` | your own axes: boxes `X - Achse:` and `Y - Achse:`. The angle must be more than 5 and less than 75 degrees, says the program's message |
| `Einheiten...` (units) | box `Koordinatenanzeige` (coordinate display): `Einheit` Millimeter, Zentimeter, Dezimeter, Meter, 1/10 Inch, Inch, Foot, Yard; `Darstellung` `Normal`, `Polar`, `Keine` (none); `Kommast.:` decimal places |

With an American sheet size the unit starts as 1/10 inch. Typed coordinates are in the chosen unit (with `Inch`, `x=1,y=1` is the point 25.4 mm from the corner). The unit is not saved in the drawing, and a unit chosen before `Neu` does not carry over to the new drawing.

### Linie (line)

Line styles for what you draw next: `Vollinie` solid (Alternate-V), `Langer Strich` long dash (Alternate-L), `Kurzer Strich` short dash (Alternate-K), `Strich Punkt` dash-dot (Alternate-T), `Strich 2 Punkt` dash-two-dots (Alternate-Z), `Punktlinie` dotted (Alternate-P). Pens `Stift 1` to `Stift 8` (Alternate-1 to 8); pen 3 is preset. `Dicke sichtbar` (thickness visible) is for showing the pens' widths on screen. Dimensions are drawn with pen 2 whatever pen is set.

### Text

| entry | what it does |
|--|--|
| `Texthöhe...` | box `Texthöhe in mm:`, 2.500 at first; 1.0 to 100.0. In mm on the sheet |
| `Textwinkel...` | angle of the writing in degrees |
| `Zeilenabstand...` | box `Textabstand in mm:`, 2.000 at first: the gap between lines. Lines are spaced by text height plus this |
| `Unterstreichen` | underline |
| `Text kursiv` | italic |
| `Linksbündig` / `Mittig` / `Rechtsbündig` | the point you give is the left end, the middle or the right end of the text |
| `Einzeiliger Text` | one line: give the point, type in the box `Text:`, Return |
| `Mehrzeiliger Text` | several lines: after each Return the box comes again for the next line below; Return on an empty box ends |
| `Text unter Text` | click an existing text, type: the new line is set below it |

All these stay as set until changed. Text is placed with the `TEXT` icon (row 2, column 5). At small zoom low text shows only as a mark: zoom in to read it.

### Symbol

A symbol is a group of elements kept in a library file, `.TSY`. Until a library is made or activated, the upper entries are grey.

| entry | what it does |
|--|--|
| `Bib. erstellen...` (Control-E) | makes a new library: file box, type `NAME.TSY` |
| `Bib. aktivieren...` (Control-A) | opens a library |
| `Normal definieren` | `Normal Symbol einrahmen: 1.Punkt (a)`: frame the elements; `1.Fixpunkt angeben (a)`, `2.Fixpunkt angeben (r)`: two reference points; box `Symbolname:` (up to 12 characters) |
| `Fest definieren` (fixed) | the same steps; a fixed symbol keeps its size when placed |
| `Aufrufen...` (Alternate-S) | list `Symbolbibliothek:`; click a name. `Plaziere Symbol: 'box1' 1.Punkt (a)`, `2.Punkt (r)`: where the two reference points go. For a normal symbol they set position, angle **and size**; for a fixed one (`Plaziere Fest Symbol:`) position and angle only |
| `Eintrag ändern...` (change entry) | click a name, then give it a new one in the box `Symbolname:` |
| `Eintrag löschen...` (delete entry) | click a name; `Soll dieses Symbol wirklich gelöscht werden?` `Nein` (preset) / `Ja` |
| `Bib. optimieren...` | file box; rewrites the library tidily, for instance after deleting entries (the file does not shrink by deleting alone) |

A library `BSP_ELEK.TSY` of electrical symbols is in the folder `TSY` (lamps, fuses, switches, coils, motors). Copy it beside the program or choose its folder in the file box.

### Maß (dimension)

| entry | what it does |
|--|--|
| `Punktbemaßung` | straight dimensions go from point to point; it first asks `Bemaßungswinkel:` (angle of the dimension), 0.000 |
| `Manuelle Bemaßung` | before a dimension is drawn the box `Maßeingabe:` shows the measured value, which you may replace |
| `Toleranzangabe` | meant to ask for tolerances with each new dimension. **Do not use it: see Traps** |
| `Maßhilfslinien` | extension lines, on at first |
| `Bemaßungsoption...` | box `Bemaßungsparameter`: `1.Maßend` and `2.Maßend` (each end: `Pfeil` arrow, `Punkt` dot, `Strich` stroke); `Sonderzeichen` (sign added to the number: `Durchmesser` diameter, `Quadrat` square, `Plus Minus`, `Ungefähr` about, `Grad` degree); `Maßhilfslinien` `Obere Länge:` and `Untere Länge:` (length above and below, 2.000 and 0.000); `Bemaßungstext` `Höhe:` (number height, 3.500) |

### Schraffur (hatching)

Hatching works on a copy of the outline, kept on its own layer, shown as `S`:

1. `Kontur kopieren` (copy outline): frame the closed outline with two points. A circle or shape inside it is taken too and left blank as an island.
2. `Schraffieren` (hatch): `Schraffur ausgeführt` (hatching done). Before step 1 it is grey.
3. `Kontur bearbeiten` (edit outline) later shows the outline layer alone, `Ebene: >S<( 1, )`, so that you can change it and hatch again; `Bearb. abbrechen` (stop editing) goes back; `Kontur löschen` (delete outline) throws the copy away.

`Schraffurwinkel...` (angle, 135.000 at first; 0 to under 360), `Schraffurabstand...` (spacing in mm, 10.000 at first; at least 0.1) and `Kreuzschraffur` (crossed) are set before hatching.

## Printing and plotting

1. `Datei > Plotfile` writes `NAME.TPL` from the current drawing.
2. Save the drawing, then `Datei > An Ausgabe`. With unsaved changes the program may ask for the drawing disk in drive A: (`Bitte legen Sie die -- Zeichnungsdiskette -- ...`): choose `Abbruch`, save, and try again.
3. The screen `Technobox Zeichnungsausgabe`:

| field | meaning |
|--|--|
| `Gerät` (device) | the printer or plotter setting, a `.SET` file. Click it for the file box. The disk has Epson FX-80, Epson LQ (A4, A5) and NEC P6 and P7 |
| `Plotfile` | the `.TPL` file to print; click it and choose |
| `Seriell` / `Parallel` / `Datei` | where the output goes |
| `X-Offset`, `Y-Offset` | shift on the paper |
| `Alle Sifte` [sic] / `Nur Stift 1` | all pens, or only pen 1. **Check this**: with `Nur Stift 1` nothing drawn with another pen comes out |
| `Stiftgeschwindigkeit` | pen speed of a plotter, 20.0 |
| `Start` / `Ende` | begin output (grey until a connection is chosen) / back to the drawing |

## Files

| file | what it is |
|--|--|
| `NAME.TDR` | a drawing |
| `NAME.TPL` | a plot file for the output screen |
| `NAME.TSY` | a symbol library |
| `*.SET`, `PRINTER.SYS` | output device settings |
| `TBDRAFT.INF`, `TBOUT.INF` | saved settings of the program and of the output screen |
| `TBDRAFT.PRG`, `TBOUT.PRG`, `.RSC` files | the program and its output part |
| `DXFTOTDR.TTP` | a converter from DXF files to `.TDR`, delivered with the disk |

Example drawings are in the folder `TDR`. A drawing of the older TechnoboxCAD/1 can be loaded, but cannot be turned back (a message in the program).

A drawing has room for 24000 bytes, however much memory the ST has; a line takes 20. `Blatt > Blatt Information...` shows how much is left.

## Traps

- **`Toleranzangabe` crashes the program.** With it ticked, placing a straight dimension ends in a `Bus Error` and the unsaved drawing is lost. Add tolerances afterwards with the `Modi` dimension icon (row 7, column 4).
- A box left open swallows every click.
- `Linientyp wechseln` changes all elements like the clicked one, not one element.
- Settings (text options, line style, ticks in `Maß`) stay on until you change them.
- A radius, once given, is used for every further circle until you choose another icon.
- On the output screen `Nur Stift 1` prints nothing drawn with other pens.
- Questions about deleting a layer or a symbol preset `Nein`; the ones about exploding symbols and hatching preset `Ja`.
- There is room for 24000 bytes only; a hatched area uses it quickly. With several layers a drawing can be too big to open well before that: one of 10800 bytes opened when all of it was on one layer, but not on four.

## Messages

| message | meaning |
|--|--|
| `Die ausgewählte Zeichnung entspricht nicht dem Technobox Drafter - Format!` | not a Drafter drawing |
| `Der verfügbare Speicherplatz reicht nicht zum Öffnen dieser Zeichnung!` | too little memory to open it |
| `Es steht für diesen Befehl zu wenig Speicherplatz zur Verfügung!` | too little memory for this command |
| `Parallele Strecken können nicht abgerundet werden!` | parallel lines cannot be rounded |
| `Die Tangente konnte nicht angelegt werden` | no tangent possible: check the arcs |
| `Die Texthöhe muß größer 1.0 mm und kleiner 100.0 mm sein!` | text height out of range |
| `Das Raster wird ausgeblendet, da es zu dicht werden würde!` | grid too fine to show |
| `Der Bemaßungstext ist zu lang! Trotzdem Bemaßen?` | number too long: draw it anyway? |
| `Die Symbolbibliothek ist nicht vorhanden!` / `ist ohne Symboleintrag` | no such library / library is empty |
| `DISK-FEHLER: ...` | disk error; `Datei nicht gefunden!` file not found, `Zugriff nicht möglich!` no access |
| `WARNUNG -> nn: Bitte beim Support melden.` | internal error |
