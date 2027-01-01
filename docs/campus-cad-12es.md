# Using Campus CAD 1.2a (Atari ST, about 1987), Spanish release

[![A guitar top](pictures/campus-cad-12es.png)](https://youtu.be/l-5c9IH0MTA)

Campus CAD is a 2D technical drawing program for the Atari ST by **digital workshop** of Bochum, Germany (its HPGL plotter driver is dated 1987). The program's own information text reads `CAMPUS CAD Version 1.2a (D)`, `Traducido por: digital workshop`, and names Domingo Querol. The Spanish release (the disk image carries the name Burosoft S.A.) is only partly translated: menus and prompts mix Spanish and German. This guide gives each name exactly as it appears, with the meaning in English.

There's a [film of drawing a guitar top](https://youtu.be/l-5c9IH0MTA) in it.

## What you need, and starting it

- An Atari ST or an emulator, with the **monochrome monitor (640 x 400)**.
- The disk holds `CAMPUS\CAMPUS.PRG` (the program), `CAMPUS\CAMPUS.SET` (remembered folders), `CAMPUS\SYM\` (symbol libraries), `CAMPUS\DRUCKER\` (printer programs and drivers), the desk accessories `HPGL.ACC` and `GRAPHTEC.ACC` (plotter drivers), and `INFO_ACC.DOC` (German notes on the plotter drivers).
- Today it runs in the **Hatari** emulator with the free **EmuTOS** 512 KB ROM: machine ST, 4 MB, monitor `mono`. Copy the disk's files into a folder, give that folder to Hatari as hard disk C:, and start `CAMPUS\CAMPUS.PRG`. The desk accessories load only if they are in the top folder of the boot drive.
- No key disk or dongle is asked for.

At the start a title screen with `Anwender:` (user) appears, then the box `ABRIR UN PLANO: Desea Comenzar o Cargar un Plano/Dibujo.` (open a drawing: start or load). Its buttons, from left to right, are **`Fin`** (leaves the program), **`Nuevo`** (new drawing) and **`Cargar`** (load). Before a drawing is open only the `Datei` menu (`Nuevo`, `Cargar`, `Fin`) works; anything else gives `Bitte erst eine Zeichnung laden oder neu erstellen !` (first load or create a drawing).

## Your first drawing

This makes a rectangle, a circle, a line of text and a dimension, saves them and opens them again. Coordinates are millimetres from the lower left corner of the sheet.

1. Start the program and click **`Nuevo`**.
2. In `Realizar un Dibujo Nuevo:` (make a new drawing) type the name `PRIMERO` at `Nombre del Dibujo`. Click **`A5`** under `Dimensiones DIN`, leave `Escala 1 / 1` and `HORZ` (landscape), and click **`O K`**. The sheet appears.
3. The left edge holds three groups of icons below the two top rows. The middle group is the drawing tools. Click the **rectangle** (first row, third icon). Type `x=30,y=40` and press Return, then type `x=60,y=30` and press Return. The second entry is measured from the first corner, so the rectangle is 60 x 30 mm. **Click the right mouse button** to leave the tool.
4. Click the **circle** (third row, first icon). Type `x=150,y=80` and press Return. At `Radius:` press Escape to clear the preset 10.0, type `20` and press Return. Right-click.
5. Move to the menu title **`Texto`** (the menu drops by itself) and click **`7.0`** (letter height in mm). Click the **TEXT** icon (first row, fifth). Click on the sheet where the text should begin, well above the rectangle, type `PRIMERO` at `Text:`, press Return, then right-click.
6. Click the **dimension** symbol (top row of icons, fifth). A box `SELECC. MENU: Dónde debe Colocarse este Menu` (where should this menu go?) offers `Arriba` (top), `Centro`, `Abajo` (bottom): which of the three icon groups it replaces. Click **`Abajo`**. Click the first icon of the new group (length of a line). At `Medida del Tramo: Definir la Línea` click the bottom edge of the rectangle; at `Maß platzieren` (place the dimension) click a little below it. `60.0` appears. Right-click.
7. Open the **`Ficha`** menu and click **`Grabar como`** (save as). In the file selector press Escape, type `PRIMERO.CAD` **with the extension**, and press Return.
8. `Ficha` > **`Fin`** leaves the program. It asks `Möchten Sie die Zeichnung s i c h e r n ?` (save the drawing?): answer **`N O`**, as you have just saved.
9. Start the program again, click **`Cargar`**, type `PRIMERO.CAD` and press Return. Your drawing is back.

## The screen and the mouse

- **Menu bar**: `Desk` (the Atari symbol), `Ficha` (file), `Genera` (general settings), `Linea` (line), `Texto` (text), `Rayado` (hatching), `Medidas` (dimensions), and at the right the coordinate readout `x: y:`, which is itself a menu. A menu drops when the pointer reaches its title; click an entry.
- **Message line** under the menu bar: prompts, questions and answers.
- **Two rows of group symbols** at top left: drawing, erasing, transforming, view, dimensioning (top row); symbols, information (second row). Clicking one opens the box `SELECC. MENU` with `Arriba` / `Centro` / `Abajo`: the slot it goes to. At the start the three slots hold view (top), drawing (middle) and erasing + changing (bottom).
- **Sheet**: the rest of the screen, with a crosshair.
- **Left button** picks tools and places points. **Right button** ends the tool.
- While the program computes, `In Arbeit ....` (working) shows at the right.

### Entering points and numbers

Click on the sheet, or type a point: typing opens `Kommando:` in the message line; `x=20,y=30` and Return gives the point. Prompts marked **(a)** take an absolute point, **(r)** one relative to the point before; after the first point the readout shows relative values too. A numeric question (`Radius:`, `Abstand:`, `Winkel:` ...) shows its preset value; press Escape, type the new one and press Return. Nothing else can be done until it is answered.

A left click on the sheet (or Return) while no tool or question is active opens `Befehlseingabe:` (enter a command). While it is up the menus do nothing: pick any tool to clear it, then right-click.

## Menus

### Desk
`C A M P U S Info` (version and makers), `HPGL Spooler` and `Graphtec Spooler` (plotter drivers, see Output).

### Ficha (file)
Under the heading `Dibujar` (drawing):
- `New`: start another drawing. It asks `Möchten Sie die Zeichnung s i c h e r n ?` even straight after saving: `Salir` cancels, `S I` saves, `N O` discards. The title screen and the new-drawing box follow.
- `Carga`: load a drawing. With a drawing open it first asks the same save question as `New`, even if nothing was changed; after `N O` a splash screen shows for a few seconds before the file selector.
- `Complem`: add (merge) another drawing into this one.
- `Grabar`: save under the drawing's own name; if the file exists it asks to overwrite (`Ja`). A drawing with no elements in it is not saved (`Grabar como` does nothing).
- `Grabar como`: save under a name. An existing name asks `Eine Datei mit gleichem Namen existiert bereits. Überschreiben?` (overwrite?) `Nein` / `Ja`.
- `Plotdatei`: write a plot file (`.PLT`) for printing or plotting.

Under `Planos` (layers): `Activarlos` (make a layer current), `Enfocarlos` (show a layer), `Desenfocar` (hide a layer), `Borrar` (delete a layer). Each asks for the layer number.

Under `Simb.Bibl.` (symbol libraries): `Crearlos` (create), `Activarlos` (open one), `Optimizar` (tidy the file).

Under `Programa`: `Fin` leaves the program, after the question `ZEICHNUNG BEENDEN: Möchten Sie die Zeichnung s i c h e r n ?` (`Salir` stays, `S I` saves, `N O` does not).

### Genera (general settings)
- `Moverlo/Copiar/Simbolo` `sin` / `con Escalas` (moving, copying, symbols: without or with scaling; preset `sin`). With `con`, a box copy asks `Vergrösserung:` (enlargement) after its four points; `2` doubles the copy.
- `Filter` `sin` / `con` for `Texto`, `Medicion` (dimensions), `Rayados` (hatching), `Simbolo`; preset `con`. What they filter is not evident: with `Texto` on `sin`, texts stay on screen and box erase and box copy still take them.
- `Trimmen/Abrunden/Fasen` (which lines a trim, fillet or chamfer shortens): `beide` (both, preset), `erste` (only the line clicked first), `keine` (neither: the arc or chamfer is added and both lines stay whole).
- `Abrundungsradius` (fillet radius, preset 10.0), `Fasenbreite` (chamfer width), `Fasenwinkel` (chamfer angle, preset 45.0). A width of 20 with an angle of 30 cuts 20 mm from the first line at 30 degrees to it.
- `Fangradius` (catch radius: how near a click must be to pick an element): `1.0mm`, `3.0mm` (preset), `6.0mm`. A click 5 mm from a line misses it at 3.0 and hits it at 6.0.
- `Raster` `Activo` / `Inactivo`: whether clicked points snap to the grid. Snapping goes to the grid point to the lower left of the pointer, not to the nearest one.

### Linea (line)
- `Forma` (style): `Ocup` (solid), `M_larg` (long dashes), `M_P` (dash-dot), `S_2_P` (dash-dot-dot), `M_cort` (short dashes), `Punto` (dotted).
- `Anchos`: pens `Lapiz 1` to `Lapiz 8`; `Lapiz 3` is ticked at the start.
- `sichtbar` (`Dicke sichtbar`): show line widths. `Ebene symb.`: a choice about symbols' layers (the program also has the words `Ebene real`).

### Texto (text)
`Alto Texto` (height): `1.8`, `2.5`, `3.5`, `5.0`, `7.0`, `X mm` (any height, asks `Texthöhe in mm:`). `Angulo Tex`: asks `Textwinkel:` in degrees. `Texto Subrayado` (underline) `aus` / `ein` (off/on). `Tipo Texto` `Normal` / `Cursiva` (italic). `Ajustarlas` (justify) `Izqda` / `Centro` / `Dcha` (left, centre, right). `Textsatz`: `una linea`, `varias lineas` (several lines), `Text abajo` (text under the previous text).

### Rayado (hatching)
Patterns `45Grad Izqda` (left, preset), `45Grad Cruz`, `45Grad Dcha` (right), `Vertical`, `Modo Cruz` (crossed), `Horizontal`, `Variable` (asks `Schraffurwinkel:`, angle); `Distanc` (spacing, asks `Schraffurabstand:`); `Copiarlo` (copy the outline), `bearbeiten` (edit it), `löschen` (delete), `ausführen` (hatch), `abbrechen` (abandon).

### Medidas (dimensions)
- `Punktbemaß.` / `Streckenbem.` (dimension between points / along lines; the latter is preset).
- `Automatico` (preset) / `Manual`: the figure is measured, or typed.
- `Toleranzangabe` (give tolerances); arrow entries `↑ Maßl.` and `↓ Maßl.`; signs to set with the figure: diameter, square, `±`, `~`, `Grad` (degrees).
- Ends of the dimension line, separately for `1.Punto` and `2.Punto`: `Maßpfeil` (arrow, preset), `Maßpunkt` (dot), `Maßstrich` (tick), `LEER ohne Alles` (nothing).

### The coordinate menu (on the `x: y:` readout)
- `Normal` (preset) shows x and y; `Polar` shows `w:` (angle) and `l:` (length); `sin` (without) hides the readout.
- `Fließk.` (ordinary decimals, preset) / `Expon.` (`1.0E02`).
- `Kommastellen` (decimal places): `keine` (none), `eine` (1, preset), `zwei`, `drei`, `vier`.
- `Einheit` (unit): `Milimetro` (preset), `Centimetro`, `Decimetro`, `Metro`, `1/10 Zoll`, `Zoll` (inch). Typed values are in the chosen unit: in `Centimetro`, `x=2,y=3` means 20 mm, 30 mm.

## Tools

Icons are counted by row and position, left to right, within their group.

### Drawing

| Row, icon | Tool | What it asks |
|---|---|---|
| 1, 1 | Line | `Tramo: Punto Inicio (a)`, `Punto Final(r)` |
| 1, 2 | Polygon | `Poligono D: P. Inicio (a)`, then `P. Final (r)` again and again, each from the last point; right-click ends |
| 1, 3 | Rectangle | `Rectangl: 1.P Angulo (a)`, `2.P Angulo (r)`: opposite corners |
| 1, 4 | Equilateral triangle | `Triángl: 1.P Angulo (a)`, `2.P Angulo (r)`: the two ends of one side; the third corner lies to the left, seen from the first to the second |
| 1, 5 | Text | `Posicionar una línea de Texto`, then `Text:`; stays on for further texts |
| 2, 1 | Perpendicular | `Une: Definir los Tramos` (pick a line), `Punto Inic.`, `P. Final`: a line at right angles to it, as far as level with the end point |
| 2, 2 | Parallel | `Paralelas: Definir los Tramos`, `Abstand:` (distance), `Punto Inicio`, `Punto Fin.`: a line at that distance, on the side of the start point, as long as the two points span |
| 2, 3 | Fillet | `Redondea:` click two lines |
| 2, 4 | Trim | `Cortar:` click two crossing lines on the sides to keep |
| 2, 5 | Chamfer | `Fasen:` click two lines |
| 3, 1 | Circle | `Circunf.: Punto Medio` (centre), `Radius:` (preset 10.0, asked once: every further click is another circle of that radius) |
| 3, 2 | Arc anticlockwise | `Circulo a la Izda:` `Punto Medio` (centre), `Kreisanfang` (start, relative to the centre), `Kreisende` (end: only its direction counts) |
| 3, 3 | Arc clockwise | `Circulo a Dcha:` the same three points |
| 3, 4 | Arc through 3 points | `Circulo 3 Puntos:` `Punto Inicio`, `2.Punto`, `3.Punto` |
| 3, 5 | Chain of arcs | `Encadenamiento Arcos:` three points, then each further two points continue from the last end |
| 4, 1 | Radial line | `Normal: Definir el Rádio` (pick a circle), `Punto Inicio`, `Punto Fin`: a line along the radius direction |
| 4, 2 | Tangent | `Tangente: Definir el Radio` (pick a circle), `Winkel:` (angle, preset 45.0; 0 is horizontal), then start and end |
| 4, 3 | Tangent joining two circles | `Uniones de Tangente:` click both circles near the side you want |
| 4, 4 | Concentric circle | `Concentricas:` pick a circle, `Kreisabstand:` (distance, preset 10.0), click inside or outside |

### Erasing (bottom slot at the start, upper two rows)

| Row, icon | Erases | Prompt / how |
|---|---|---|
| 1, 1 | Everything inside a box | `Borrar Zonas: 1.Punto de Caja`, `2.Punto de Caja` |
| 1, 2 | A circle | `Borra Círculo`: click it |
| 1, 3 | A line | `Borra un Tramo`: click it |
| 1, 4 | A dimension | `Borra Mediciones` |
| 1, 5 | A text | `Borra Textos` |
| 2, 1 | A symbol | `Borra Simbolos` |
| 2, 2 | Hatching | `Borrar el Rayado` |
| 2, 3 | Part of a line between two points | `Borrar los Tramos entre dos Puntos:` click the two points |
| 2, 4 | Part of a circle between two points | `Borrar el Círculo entre dos Puntos:` the part clockwise from the first to the second goes |

**Undo**: the `UNDO` icon in the view group brings the erased element back as soon as you click it (message `Volver a Llamarlo:`).

### Changing (bottom slot, lower two rows, marked `Modi`)

- **Line style** (row 3, first): answer the notice `AVISO: Para poder Cambia la Línea se utilizaran los mismos Parámetros!` (the current settings are used) with `O K`; then each line clicked takes the current `Forma` and `Lapiz`.
- **Line group** (row 3, second): the same notice; clicking one element changes **every element with the same pen and style**, circles and texts included.
- **Dimension** (row 3, third): click the figure; `Neues Maß:` (new figure), then `Neue Toleranz:` twice (upper, lower). Tolerances are drawn very small beside the figure.
- **Text** (row 3, fourth): `Text editieren`: click the text, clear the old one with Escape at `modifiziere Text`, type the new one, Return.
- **Symbol** (row 3, fifth, `Modi SYM`) and **hatching** (row 4, first).

### Transforming

Box tools work on what lies wholly inside a box given by two clicks (`Enmarcar la Zona`); an empty box gives `Die Auswahlbox ist ohne Inhalt!`. Copies keep the originals.

| Row, icon | Tool | Steps after the box or pick |
|---|---|---|
| 1, 1 | Mirror `Reflejo` | `Spiegelachse definieren`: **click an existing line**, which is the axis (a click on empty paper does nothing) |
| 1, 2 | Rotate `Girarlo` | `Rotationsmittelpunkt definieren` (centre), `Anzahl Rotation:` (number of copies), `Rotationswinkel:` (step, anticlockwise) |
| 2, 1 | Copy box `Copiarlo` | `1.Definir Punto` (reference point), `1.Punkt platzieren` (where it goes), `2.Punkt definieren`, `2.Punkt platzieren`: the copy is turned so that the first direction matches the second; give the same offset twice to copy without turning |
| 3, 1 | Move box `Moverla` | the same four points |
| 2, 2 / 3, 2 | Copy / move a line | pick it, then `Linie platzieren (r)`: the offset, e.g. `x=0,y=40` |
| 2, 3 / 3, 3 | Copy / move a circle | click its edge, then `Kreis platzieren (r)`: the offset counted from the point clicked |
| 2, 4 / 3, 4 | Copy / move a text | `Copiar Textos:` / `Mover Textos: Definir Textos`, then `Text platzieren` |
| 2, 5 / 3, 5 | Copy / move a symbol | `Copiar Simbolos:` / pick the symbol, then place it |

The program also has the words `Linie dehnen` (stretch a line: define it, then place it).

### View

| Row, icon | Does |
|---|---|
| 1, 1 | Zoom to a window: `Fenster setzen`, two corners |
| 1, 2 | Previous view |
| 1, 3 | Move the window: `Fenster verschieben`; a dotted frame follows the mouse |
| 1, 4 | Whole sheet |
| 1, 5 | Redraw |
| 2, 1 | Grid: `Raster>1.65 mm:` (the smallest spacing that can be shown now); type the spacing, e.g. `10` |
| 2, 2 | `UNDO` |
| 3, 1 | Catch points: while it is highlighted, a click near the end of a line takes that end |
| 3, 2 | Set the origin: `Ursprung setzen (r)`; click a point and the readout counts from there |

At the limits the program says `Zoomgrenze erreicht!` (zoom limit) or `Keine Verschiebung möglich` (cannot move).

### Information

The answer appears in the message line.

| Row, icon | Shows |
|---|---|
| 1, 1 | Circle: `xm= ym=` centre, `xs= ys=` start, `r=` radius, `w=` sweep |
| 1, 2 | Line: start, end, `l=` length, `w=` angle |
| 1, 3 | Text: start, `tw=` angle, `th=` height |
| 2, 1 | Element status, e.g. `Linie / Ebene 1 / Volllinie / Stift 3` (line, layer 1, solid, pen 3) |
| 2, 2 | Sheet: the box `Blattinformationen` with name, scale, active layer, sheet size, file size, free memory |
| 2, 3 | Layers: `Aktiv:` `Aus:` (hidden) `An:` (on) |
| 3, 1 | Where a circle and a line cross |
| 3, 2 | Where two lines cross: click both |

### Dimensioning

Pick the icon, pick what to measure, then click where the figure goes. Dimensions are drawn with pen 2, whichever pen is selected.

| Row | Icons |
|---|---|
| 1 | first: length of a line (`Medida del Tramo: Definir la Línea`); second and third: the same, but with the arrows coming from outside and the figure between them (second) or to the right of the line (third), for short lines; each asks for a line and then the place of the figure; fifth: an arrow with a note (two points, then the note at `Maßeingabe:`; the arrow is as long as the note needs) |
| 2 | three variants of a dimension between two points (`Medición: 1.Definir el Punto`, then `Maßabstand definieren`, the distance of the dimension line) |
| 3 | first: angle between two lines (`Medición (Angulo Inter):` first line, second line, place); second: the other angle form |
| 4 | inner circle (`Medida Círculo Interior`), outer circle (`Medida Círculo Exterior`), diameter (`Medida de Diámetro`), inside radius (`Medida Radio Interno`, writes e.g. `R15.0`), outside radius |

## Text

- One line holds 40 characters; further keys overwrite the last one.
- Accented letters are typed as their Atari code on the number pad with Alt held (with Num Lock on, in Hatari): 130 é, 164 ñ, 129 ü, 168 ¿. The program's lettering draws ü, but shows é, ñ and ¿ as a small triangle (they are saved correctly).
- `Modi TEXT` changes the words of a text already drawn.

## Layers

Lines go to the active layer (`Aktiv:1` at first). `Ficha` > `Activarlos` asks `Ebene aktivieren :`; a number that has no layer yet gets `Diese Ebene ist nicht vorhanden. Ebene erstellen?` (create it?), answer `Ja`. `Desenfocar` asks `Ebene ausblenden:` and the layer's contents vanish from the screen (they stay in the file); `Enfocarlos` asks `Ebene einblenden:`. `Borrar` asks `Ebene löschen:` and then `Soll diese Ebene wirklich gelöscht werden!` (really delete this layer?), where `Nein` is preset: click `Ja`. A deleted layer is gone from the saved file. The active layer cannot be hidden, deleted or activated again.

## Hatching

1. `Rayado` > `Copiarlo`; at `Schraffurkontur kopieren:` click two corners of a box round the closed outline (only what lies wholly inside is taken; it turns dotted). Right-click.
2. Choose the pattern and, if wanted, `Distanc`.
3. `Rayado` > `ausführen`: the area is hatched at once.

With the preset `45Grad Izqda` the strokes cross the sheet edges 14.1 mm apart (10 mm between strokes). The copied outline is kept in the drawing as hidden layer 0.

## Symbols

A symbol framed inside a new fixed symbol is not taken into it: symbols do not nest. The symbol group (second row of group symbols, first) has five buttons: `Fixiert Def.` (define a fixed symbol, placed at its own size), `Normal Def.` (define one that can be enlarged: placing it asks `Vergrösserung:` only if `Genera` > `con Escalas` is set; with `sin`, the preset, it goes in at its own size), `Umbenennen` (rename), `Borrar` (delete), `Aufruf` (place).

**Libraries** are `.SYM` files. The disk comes with `ARCHITEK`, `BEISPIEL`, `DEMO`, `ELEKTRO`, `LAYOUT`, `SCHRIFTF` and a furniture library (`MÖBEL`) in `CAMPUS\SYM\`. Open one with `Ficha` > `Simb.Bibl.` > `Activarlos`, or make one with `Crearlos`. The program first looks in `A:\CAMPUS\CAMPUS\SYM\` (the setting is in `CAMPUS.SET`). From a hard disk it says `This application cannot find the folder or file you just tried to access.`: click `OK`, then the drive letter and the folders in the file selector.

**Defining**: `Fixiert Def.`; `Fix. Symbol einrahmen`: two corners round the elements; `1.Fixpunkt angeben` and `2.Fixpunkt angeben` (two reference points); type the name at `Symbolname:`. It goes into the library, and the boxed elements in the drawing become a symbol too.

**Placing**: open a library, click `Aufruf`, click a name in the window `Symbolbibliotek:`. At `1.Punkt angeben` give where the first reference point goes; at `2.Punkt angeben` give the direction for the second (a typed value counts from the first point). The two points set position and turn. The tool stays on for further copies, and the right button may not end it: pick a drawing tool.

## Saving, loading and files

The file selector starts in the last folder used. Type the full name with its extension, **the program adds none**. Press Escape first to clear an old name.

| File | Holds |
|---|---|
| `.CAD` | the drawing (sheet size, scale, layers, elements in millimetres) |
| `.SYM` | a symbol library |
| `.PLT` | plot file made by `Ficha` > `Plotdatei`: the visible layers, for printing |
| `.PLO` | HP-GL plotter commands made by the HPGL spooler |
| `CAMPUS.SET` | the program's remembered folders |

A new drawing can be `A5`, `A4`, `A3` (preset), `A2`, `A1` or `A0`, `VERTICAL` or `HORZ`, at a scale `__ / __`; `Pfadname` gives the folder.

## Printing and plotting

First make the plot file: `Ficha` > `Plotdatei`, and type `NAME.PLT`.

**HPGL plotter** (`Desk` > `HPGL Spooler`; its notes are in `INFO_ACC.DOC`). The box `HPGL Plottervoreinstellung:` offers:
- `Einen Stift gebrauchen` (everything with one pen) or `Alle Stifte gebrauchen` (sorted by line width, up to 5 pens; preset).
- `Ausgabe ->` `Printer Schnittst.` (parallel port, preset), `Modem Schnittst.` (serial: 8 bits, no parity, no XON/XOFF, RTS/CTS on) or `Datei` (writes `NAME.PLO`).
- `Stiftgeschw. in mm/sek.:` pen speed (preset 200); `Offset x-Achse in mm` and `y`: shift of the origin.
- `O K`, then choose the `.PLT` file. `Abbruch` leaves. Control-C stops a plot. Do not change the disk holding the plot file while it plots.

**Graphtec plotter**: `Desk` > `Graphtec Spooler`.

**Dot matrix printer**: leave Campus CAD and run `CAMPUS\DRUCKER\DRUCK_9.PRG` (9-pin) or `DRUCK_24.PRG` (24-pin), titled `Druckertreiber`.
1. Copy the `.PLT` file into `CAMPUS\DRUCKER\`, or browse to it.
2. `Datei` > `Treiber` > `Definieren`: choose a driver in `SETUP\` (for example `FX1000A3.SET` for an Epson FX1000, `NEC_P7A2/A3/A4.SET`, `ND10_A3.SET`).
3. `Datei` > `Plotdatei` > `Definieren`: choose the plot file. The box shows the number of elements.
4. `Schalter` (switches): `Ausgabekanal` `Datei` or `Drucker` (file or printer), `Strichstärke` `ein` / `aus` (line widths), `Plotliste` `benutzen` / `nicht benutzen` (use a plot list or not).
5. `Ausgabe` > `START`. It first computes (`Elemente laden/berechnen:`), which takes a while. Control-C quits, as does `Datei` > `Ende`.

## Traps

- **After `Ficha` > `New`, lines are drawn and stored with pen 1 although `Linea` still ticks `Lapiz 3`.** Click the pen again after `New`. Text then also starts at 2.5 mm instead of 2.0, and the three icon groups go back to their starting contents.
- Menus do nothing while a tool, a prompt or `Befehlseingabe:` is active, and the first click after loading is sometimes ignored. Right-click, and click the entry again.
- A question in the message line takes whatever you type next and blocks everything until Return.
- `Fin` in the opening box sits just left of `Nuevo`.
- Leaving out `.CAD` in the file selector gives a file without it.
- Text smaller than a few millimetres looks like a bow tie on the whole-sheet view: zoom in.
- With a grid and `Raster Activo`, points snap down and to the left.
- `Modi` line group changes far more than the line you click.
- To mirror you need a real line as the axis.

## Messages

| Message | Meaning |
|---|---|
| `Bitte erst eine Zeichnung laden oder neu erstellen !` | Load or create a drawing first |
| `Möchten Sie die Zeichnung s i c h e r n ?` | Save the drawing? |
| `Eine Datei mit gleichem Namen existiert bereits. Überschreiben?` | File exists; overwrite? |
| `Die Auswahlbox ist ohne Inhalt!` | Nothing lies wholly inside the box |
| `In Arbeit ....` | Working |
| `[3][DISK-FEHLER: ...]` notices | Disk error, e.g. `Datei nicht gefunden!` (file not found), `Pfadname nicht gefunden!` (folder not found), `Diskette ist schreibgeschützt!` (write protected), `Nicht genügend Speicher vorhanden!` (not enough memory) |

The program also has typed commands and macros (`Befehlseingabe:`, `Befehlsliste laden:` load a command list, `Makro aufrufen:` run a macro, `Taste F-` function keys, `Tabletbefehle laden:` commands for a graphics tablet). Their words are not listed in its menus.

## Where this comes from

Tool behaviour is as the program behaves. The plotter driver details are from `INFO_ACC.DOC` on the disk. Taken from the program's own texts and words: the meanings of `Enfocarlos`, `Optimizar`, `Umbenennen`, symbol `Borrar`, the hatch patterns other than `45Grad Izqda`, `Distanc`, `bearbeiten`, `löschen`, `abbrechen`, the `Medidas` menu entries, `Textsatz`, `sichtbar`, `Ebene symb.`, copying and moving texts and symbols, erasing symbols and hatching, `Modi` for symbols and hatching, `Linie dehnen`, macros and command lists, and the Graphtec spooler.
