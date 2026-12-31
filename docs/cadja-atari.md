# Using CADja 1.2 Demo (Atari ST CAD, 1989)

[![A hinge for a hayloft door](pictures/cadja-atari.png)](https://youtu.be/B7GjMRcI9Ww)

CADja 1.2 is a German 2D drafting program for the Atari ST with a black-and-white monitor. It was published by
Computer Technik Kieckbusch (Vielbach); its about box says `(c)1989 Michael Rauch`. This guide describes the
free demo (`Demoversion`), program file `CADJA_D.PRG`. Screen texts are German and are quoted as shown.

There's a [film of drawing a hayloft door hinge](https://youtu.be/B7GjMRcI9Ww) in it.

## What the demo refuses

The demo does not write drawings. These answer `nicht in der Demoversion`:

- `ZEICHN. SICHERN` (save drawing)
- `ASCII SICHERN` (export as text)
- `ASCII ELEMENTENLISTE` (export chosen elements)
- `PLOT DATEI` (plot file)
- `PRG END` with `Beenden und speichern` answered `JA`

So **anything you draw is lost when you leave the program.** What does come in:

- **`.ASC` files** (`ASCII LADEN`): plain text, which you can write yourself. This is the way to keep a drawing
  with the demo: type it as a text file.
- **`.ZEI` files** (`ZEICHN. LADEN`): CADja's own drawings, such as those shipped in the folder `ZEI`.

**Your own symbols do not work either**: see [Symbols](#symbols).

### A complete .ASC file to type

Save this as `TEST.ASC` with a plain text editor. **Every line must end in CR LF** (Windows/Atari style). With
LF only, the text record swallows the rest of the file.

```
M,1,1
D,4,Q
x0=0,y0=0
LI,1,3,Vo
x=20,y=20,x1=100,y1=20
KR,1,3,Vo
xm=100,ym=80,r=20,aw=0,ew=360
x1=120,y1=80,x2=120,y2=80,g=3
TE,1,3,Vo
x1=20,y1=40,th=10,tw=0
Test
```

It gives a horizontal line, a circle and the word `Test` on an A4 landscape sheet. The format is described
under [The .ASC format](#the-asc-format).

The programs MiniDraft and MultiCAD for the Atari ST use the same `.ASC` format.

## Running it today

In the Hatari emulator: monochrome monitor, ST, 4 MB, TOS or the free EmuTOS (1.4 US works). Put the whole
contents of the demo disk in a folder, give it to Hatari as a hard disk (`--harddrive FOLDER`), and start
`CADJA_D.PRG` from the desktop.: the program needs at least 1 MB, TOS in ROM dated 6.2.86 or later
(Blitter TOS included) and a monochrome screen; a Mega ST with hard disk is recommended.

## Starting

1. The title screen asks `Zeichnung` (drawing): `NEU` (new), `LADEN` (load), `ABBRUCH` (cancel).
2. After `NEU` the box `Voreinstellungen` (presets): sheet `A0` to `A5`, `HOCH` (portrait) or `QUER` (landscape),
   `Maßstab` (scale, 1 / 1), then `O K`. A4 `QUER` at 1/1 is preset.

## How to work it

**The menu screen** is a grid of 10 rows of 16 picture squares. There are no words for most of them. This guide
numbers them left to right, top to bottom: **no. 1-16 are the first row, 17-32 the second,
and so on to 160**. So no. 151 is row 10, square 7. Empty grey squares: 54, 63, 95, 115, 123, 148, 150, 156, 159.

- **Left click** a square to start a command. The drawing sheet appears; the two top lines show the command name
  and what it wants next, for example `Linie- Startpunkt def` (line: define start point), and a read-out
  `x y l w` (x, y, length, angle). After a first point the read-out is measured from that point.
- A command **stays active** for the next element. **Right click** (or the Space bar) returns to the menu.
- Toggles (grid, snap, pen, line style and so on) just turn their square black.
- `def` in a prompt means "click (or type) it".

**Question boxes:** Return presses the button with the heavy frame.

**Number fields have a trap.** The cursor stands *in front of* the offered value: typing `2` into `10` gives
`210`. Press Delete once per digit to remove the old value, type yours, press Return. Esc is taken as a letter
(`nur Zahlen eingeben`, numbers only).

**Undo key:** brings deleted elements back, one per press, last deleted first. Pieces cut out with
`Linienteil` / `Kreisteil löschen` (no. 68, 69) do not come back. Redraw (no. 80) to see the true state.

### Typing exact points

At any "point" prompt, instead of clicking:

- **X** value Return, then **Y** value Return: that point. For a second point, x and y are **from the first point**.
- **L** value Return, then **W** value Return: length and angle (degrees, counter-clockwise from the x axis).
- You can type only one of them and set the other with the mouse.

### Snap keys

Hold the mouse near the place and press: **E** end point, **M** middle (of a line, or centre), **K** the nearest
point on a line or circle, **S** intersection (the prompt `Schnittpunkt mit ?  2. Element def` then wants a click
on the second element).: **D** definition point, **P** recall a numbered point.

### All keys

| Key | Does |
|---|---|
| X, Y, L, W | type x, y, length, angle |
| E, M, K, S | snap (above) |
| D, P | snap to definition point, recall point |
| Undo | restore deleted elements |
| Space | back to the menu (drawing, copy and move commands) |
| Esc | same as the left button; stops a redraw |
| A | change the active layer in the middle of a command |
| N | redraw during a command |
| R | grid on/off during a command; in no. 153, enter a remark |
| G | straight piece inside `Kurve` (no. 26) |
| F | fixed distance in `Parallele` (no. 11) |
| Alternate+Help | print the screen |

## Your first drawing

1. Start the program, click `NEU`, then `O K` (A4 landscape, 1:1, millimetres).
2. **A line.** Click no. 2 (row 1, square 2). Press `X`, type `50`, Return; `Y`, `50`, Return. For the end press
   `L`, `100`, Return; `W`, `0`, Return. Right click.
3. **A box.** (Here the second pair of numbers is a width and a height.) Click no. 7 (row 1, square 7). `X` `60` Return, `Y` `70` Return for one corner; then `X` `80` Return,
   `Y` `40` Return for the size. Right click.
4. **A circle.** Click no. 17 (row 2, square 1). Centre: `X` `200` Return, `Y` `100` Return. Radius: `L` `30`
   Return, `W` `0` Return. Right click.
5. **Dimension the line.** Click no. 81 (row 6, square 1). `X` `50` Return, `Y` `50` Return; `L` `100` Return,
   `W` `0` Return; then click a little below the line to place the dimension. Right click. The figure is too
   small to read at full view and shows as a small bracket.
6. **Look closer.** Click no. 76 (`ZOOM`, row 5, square 12): click where the new screen centre should be (under
   the middle of the line), move the mouse to size the frame, click. Now the figure `100` can be read.
   No. 79 (`BLATT GANZ`) shows the whole sheet again.
7. **Clear the sheet.** Click no. 149 (`ZEICHN. LÖSCHEN`, row 10, square 5) and answer `JA`. (`NEIN` is preset.)
8. **Load the example file.** Copy `TEST.ASC` (above) into the program's folder. Click no. 151 (`ASCII LADEN`,
   row 10, square 7). In the file selector type `TEST.ASC` and press Return. The menu comes back; click no. 80
   (`BLATT NEU`, row 5, square 16) to see the line, circle and text.
9. **Quit.** Click no. 160 (`PRG END`, last square), then `NEIN` at `Beenden und speichern`. (`JA` is preset, so do not
   just press Return.) You are back on the desktop.

## All commands

German names are the program's prompts or the manual's headings.

### Points and lines (row 1)

| No. | Name | What it does |
|---|---|---|
| 1 | `Punktdefinition` (define point) | Stores a numbered point, 1-2000, in any order, by absolute coordinates; recall it later with key P |
| 2 | `Linie` (line) | start point, end point |
| 3 | `X- Linie` (horizontal line) | start point, end point; only the x distance counts |
| 4 | `Y- Linie` (vertical line) | the same, vertical |
| 5 | `Strahlen` (rays) | one start point, then any number of end points |
| 6 | `Polylinie` | joined segments; right click ends |
| 7 | `Box` (rectangle) | two opposite corners |
| 8 | `n-Eck` (regular polygon) | centre, then one tip |
| 9 | `PARAM n` | `Eckenzahl( >=3 & <=12)= 3` (number of corners), then goes on to 8 |
| 10 | `Lot` (perpendicular) | click the line, then start and end of the perpendicular |
| 11 | `Parallele` (parallel) | click the line, then start and end; key F sets a fixed distance |
| 12 | `gemeinsame Tangente` (common tangent) | click two circles; where you click decides which tangent |
| 13 | `Tangente` (tangent) | click the circle, the start point, then about where it should end; the line ends exactly tangent |
| 14 | `Zentrumlinie` (line to a centre) | click the circle, the start point, then about where it should end; the line heads for the centre |
| 15 | `Fasen` (chamfer) | click line 1, line 2: both are shortened and joined by a slant. Widths come from 16 |
| 16 | `PARAM L1-L2` | `Breite 1.-Linie (>0)= 10`, `Breite 2.-Linie (>0)= 10` (width along each line), then starts 15 |

### Circles, arcs, curves (row 2)

| No. | Name | What it does |
|---|---|---|
| 17 | `Kreis` (circle) | centre, radius |
| 18 | `Kreis über 3-Punkte` | circle through three points |
| 19 | `Konzentrische Kreise` | centre, then one radius after another; clicking an existing circle takes its centre |
| 20 | `Kreis/Kreis tangierend` (touching circle) | click a circle, then the centre of the new circle: it is drawn just touching |
| 21 | `Ellipse` | `Mittelpunkt def` (centre), `Radius X/Y def` (one point), `Winkel def` (angle). It is stored as many small arcs |
| 22 | `Bogen (Uhrzeigersinn)` (arc, clockwise) | centre, radius, start angle, end angle |
| 23 | arc, counter-clockwise (`Gegenuhrzeigersinn`) | the same |
| 24 | `Kreisbogen über 3 Punkte` | arc through three points |
| 25 | `Bögen über 3-Punkte` (chained arcs) | as 24; each end is the start of the next arc. A right click on the last point says `1. und 2. Punkt ist gleich`: press `OK`, then Space |
| 26 | `Kurve` (tangential curve) | asks `absolut` or `relativ` (relative, preset) coordinate entry. The first arc is three points; each further click adds an arc that runs on tangentially. Key **G** puts in a straight piece. Starting on an existing element continues from its nearest end |
| 27 | `R-Box` (rounded rectangle) | two corners; radius from 28. `Box für Radius zu klein` if it does not fit |
| 28 | `PARAM R` | radius for 27, then starts 27 |
| 29 | `Bogen an Kreis tangierend` (join circles with an arc) | click `1.` circle, `2.` circle. All possible arcs are shown; at `gewünschten Bogen def` click the one you want. `Radius ist zu klein` if the radius cannot reach |
| 30 | `PARAM R` | `Radius (>0)= 10` for 29, then starts it |
| 31 | `Runden` (fillet) | click the two elements; lines are shortened to the arc |
| 32 | `PARAM R` | `Radius (>0)= 10`, then a box `LIN/LIN` (two lines, preset) or `LIN/KR` (line and circle,), then starts 31 |

### Text and changing geometry (row 3)

| No. | Name | What it does |
|---|---|---|
| 33 | `TEXT` | `Text- eingeben (max 72 Zeichen)`, Return, then click where it goes: the text is centred on the click |
| 34 | `PARAM TEXT` | `Texthöhe in mm (>=1.5)= 3.5` (height), then `Textwinkel = 0` (angle) |
| 35 | `Linie aufteilen` (divide line) | click the line, `Anzahl (>=2)=` number of parts, `Punkt Nr. (>=1)=` first number: numbered points are set at equal spacing (4 parts give 3 points) |
| 36 | `Linienlänge ändern` (change length) | click the line near one end, then the new end; the line keeps its direction |
| 37 | `Linie biegen` (bend) | click the line, then a point: an arc through the line's two ends with its top there. The line stays |
| 38 | `Linie zerren / Radius ändern` (stretch / change radius) | Line, clicked in the middle: it becomes two lines from the old ends to your new point. Clicked at an end: that end can be moved. Circle: `Radius def`, click the new radius |
| 39 | `Bogen zu Kreis` (arc to circle) | click an arc: full circle |
| 40 | `Linien trimmen (beide)` (trim both) | click two crossing lines: both are cut at the crossing, **the sides you clicked are kept** |
| 41 | `Linien trimmen (erste)` (trim first) | only the first line is cut or lengthened to the second |
| 42 | `ÄNDERE LINIE ALLE` (change group) | first choose the wanted style and pen (129-139), then click one element: **all** with its style and pen get the new ones |
| 43 | `ÄNDERE LINIE EINZELN` (change one) | the same, only the clicked element |
| 44 | `0-Setzen` (set origin) | click: coordinates are read and typed from there; a marker shows it |
| 45 | `0-Punkt unten links` | origin back to the lower left corner |
| 46-48 | hatching | see [Hatching](#hatching) |

### Copy, move, turn, mirror (row 4)

| No. | Name | What it does |
|---|---|---|
| 49 / 55 | `Linie kopieren` / `bewegen` (copy / move line) | click the line, then the new place: **the point where you picked it** lands there |
| 50 / 56 | `Kreis/Bogen kopieren` / `bewegen` | the same for circles and arcs |
| 51 / 57 | `Bereich kopieren` / `bewegen` (region) | frame: `Startpunkt (Rahmen) def`, `Endpunkt (Rahmen) def`; `Festpunkt def` (reference point); `Festpunkt setzen` (where it goes); then `Größe und Winkel bleibt gleich` (same size and angle) `JA` / `NEIN`. After `NEIN`: `MASSTAB` (type a factor, e.g. 0.5) or `EINPASS` (fit). for EINPASS: click a third point relative to the first and a fourth relative to the second; they set scale and direction |
| 52 / 58 | `Text kopieren` / `bewegen` | click the text, then the new place; the text is **centred** there |
| 53 | `Bereich mehrfach kopieren` (X-COPY) | frame, then `Abstand (>0)=` distance, `Anzahl (>0)=` count, `Winkel =` direction |
| 54 | (empty) | |
| 59 | `Bemaßungstext bewegen` | click a dimension figure, then its new place |
| 60 | `Bereich rotieren` (rotate) | frame, `Rotationsmittelpunkt def` (centre), `Rotationswinkel =`, `Anzahl (>=0 )=` count. Makes turned **copies**; the original stays |
| 61 | `Bereich rotieren ohne zu drehen` | copies go round a circle but are not turned: frame, `Ursprung. def` (reference point), `Rotationsmittelp. def`, angle, count |
| 62 | `Bereich spiegeln` (mirror) | frame, then click an existing line as the axis. Original stays. A text in the region was not copied |
| 64 | `Text editieren` | click a text; box `PARAM` (height, angle, pen) or `EDIT` (change the words) |

### Deleting (row 5, squares 1-11)

| No. | Name | What it does |
|---|---|---|
| 65 | `Punkt löschen` | click the point |
| 66 | `Linie löschen` | click the line |
| 67 | `Kreis löschen` | click on the circle or arc |
| 68 | `Linienteil löschen` | two points on a line: the piece between goes |
| 69 | `Kreisteil löschen` | two points on a circle or arc; on a full circle the part under 180 degrees goes. It fails if the second click also lands on the end of a line |
| 70 | `Text löschen` | click inside the text, at half its height |
| 71 | `Bemaßung löschen` | click the dimension figure: the whole dimension goes. Zoom in if the click misses |
| 72 | `Bereich löschen` | frame: everything inside goes |
| 73 | `Schraffur löschen` | click one hatch line: the whole hatching made in that run goes |
| 74 | `Schraffurlinie löschen` | only that hatch line |
| 75 | `Schraffurstatus löschen` | click a hatching: its lines become ordinary lines |

### View (row 5, squares 12-16)

| No. | Name | What it does |
|---|---|---|
| 76 | `ZOOM` | `Zoom- Ausschnitt def`: click the new screen centre, move to size the frame, click |
| 77 | `Zoomfenster verschieben` (pan) | click a new screen centre (`Zoommitte def`); the zoom factor stays |
| 78 | `Vorheriges Zoomfenster` (previous zoom) | shows the last zoom window again |
| 79 | `BLATT GANZ` | the whole sheet |
| 80 | `BLATT NEU` | redraws; shows `Zoomfaktor` |

### Dimensioning (row 6)

A dimension between points takes: start point, end point, then a click where it goes. Switch on end-point snap
(116) to hit ends exactly. Figures and arrows are placed by the program from your points.

| No. | Name | What it does |
|---|---|---|
| 81 | `Punktbemaßung`, figure inside | arrows and figure between the extension lines |
| 82 | arrows outside | arrows come from outside, figure stays between the lines |
| 83 | figure outside | arrows from outside, figure beyond one extension line: the side nearer to where you click |
| 84 / 85 | `Durchmesserbemaßung` (diameter), figure inside / outside | click the circle, click to place |
| 86 / 87 | radius (`Radiusbemaßung`), inside / outside | click the circle or arc, click to place; figure like `R20` |
| 88 / 89 | `Winkelbemaßung` (angle), inside / outside | click line 1, line 2, place. Always the inner angle |
| 90 | `Hinweispfeil` (leader) | arrow tip, second point (direction), `Bemaßungstext editieren- max 45 Zeichen`, Return; the text runs along the leader |
| 91 | measure at 0° | a switch for 81-83: horizontal distance |
| 92 | measure at 90° | a switch: vertical distance |
| 93 | measure at an angle | box `Bemaßung direkter Abstand oder Eingabe eines Winkels`: `DIREKT` (point to point, preset) or `WINKEL` (type `Bemaßungswinkel =`), then choose 81-83 |
| 94 | `PARAM BEMASSEN` | see below |
| 96 | `Elementeninfo` | see [Information](#information-and-measuring) |

The `WINKEL` field offers the previous angle; use Delete to clear it. The menu square of the chosen one of
91-93 stays black.

**`Parameter Bemaßung` (no. 94):** end symbols of the dimension line at each end (`P.1`, `P.2`); `Kommastellen`
(decimal places) 0-4; `Maßhilfslinien` (extension lines) `JA`/`NEIN` and their `Abstand` (gap); `Toleranzangabe`
(tolerance) `JA`/`NEIN`; `vorg. Zeichen` (sign before the figure): diameter, square, `R`, `M`, `=`, `~`;
`Automatisch` / `Manuell`; `O K`.

## Information and measuring

| No. | Name | What it does |
|---|---|---|
| 96 | `Elementeninfo` | click an element: its data appear in the two top lines; the next click only clears them |
| 97 | `Schnittpunkt` line/line | click two lines: the top line shows `Schnittpunkt x ... \|y ... \|=F1` and the crossing is marked `F1`; key F1 then gives it as a point |
| 98 | line/circle | circle, then line: the crossings go on F1 and F2 and stay there until the next such calculation |
| 99 | circle/circle | the same for two circles |
| 100 | `Winkelinfo` | click two lines: `Innenwinkel = ... Grad` (inner angle) |
| 101 | `Blattinfo` | sheet size, scale and element count, e.g. `Din A 4 \| x 297mm y 210mm \| Maßstab 1.0 / 1.0 \| Elemente 47` |
| 102 | `Strecke messen` (measure distance) | two points: a measuring line with the distance written on it, gone at the next redraw |

`Elementeninfo` shows:

| Element | Data |
|---|---|
| Linie | `Ebe.` (layer) `Stift` (pen) `X1 Y1 X2 Y2`, `L` length, `W` angle |
| Kreis, arc | layer, pen, `Xm Ym` centre, `R`, `G` direction, `Aw Ew` start and end angle, end points |
| Punkt | layer, `X Y`, `Nr.` |
| Text | layer, pen, `X1 Y1`, `Texthöhe`, `Textwinkel` |
| Schraffur | layer, pen |

## Symbols

| No. | Name | What it does |
|---|---|---|
| 103 | `SYM DATEI` (library) | `Symbolbibliothek aktivieren`: choose a `.SYM` file. The disk has `SYM\DEMO.SYM` |
| 104 | `SYM AUFRUF` (place) | pick a name (`CADja`, `GF-200`, `Kurve`, `Mutter`), click the reference point (`Festpunkt def`), then `Größe und Winkel bleibt gleich`: `JA` places it as stored; `NEIN` offers `EINPASSEN` (fit with a second point) or `MASSSTAB` (type the factor) |
| 105 | `SYM DEF` (define) | frame the elements, `Festpunkt def`, box `SETZEN` (click the insertion point, preset) or `L1/W0` (length 1, angle 0), `Name eingeben ( Max 20 Zeichen)` |
| 106 | `SYM LÖSCH` | choose a symbol in the list to delete it |
| 107 | `SYM UMBEN.` | choose a symbol, type the new name |

**Do not define your own symbols in the demo.** The new name is written into the library's `.SYM` file, but no
shape data is written to its `.DAT` file. Calling such a symbol gives `Fehler # -064` and the program **ends**,
taking your drawing with it. In a new, empty library `SYM DEF` itself gives `Fehler # -037`. This is probably
a limit of the demo. Keep a copy of `DEMO.SYM` and `DEMO.DAT`. The shipped symbols can be placed.

## Layers

There are 40 layers (`Ebene`) and one hatch layer (`Schraffurebene`, layer 41 in `.ASC` files). Drawing goes on
the active layer. Delete, copy and move work on all layers that are switched on; copies go to the active layer.

| No. | Name | What it does |
|---|---|---|
| 108 | `EBENE AKTIV` | **click** the layer in the table to make it active (typing a number does nothing here) |
| 109 | `EBENE EINBL` | click layers to show them again |
| 110 | `EBENE AUSBL` | click layers to hide them (`-AUS-geschaltet`); right click closes the table |
| 111 | `EBENE LÖSCH` | delete the contents of layers (not the active one), with a safety question |
| 112 | `Ebeneninfo` | table of all layers: `-EIN-geschaltet` (on), `nicht benutzt` (unused), `- A K T I V -` |
| 124 | `EBENE SYMBOLISCH` | click layers (not the active one) to show them "symbolically" |
| 125 | `ALLE` (show all) | all layers on |
| 126 | `ALLE` (hide all) | all off but the active one |

## Grid and snap (row 8)

| No. | Name | What it does |
|---|---|---|
| 113 | `Raster` (grid) | on/off |
| 114 | `PARAM RASTER` | `Raster x= 10`, `Raster y= 10`, `Raster sichtbar` (visible) `JA`/`NEIN`, `Raster snap` `JA`/`NEIN`. A 5 mm grid is refused as too small to show on a whole A4 sheet (it shows on A5), but snap still works. With snap the cross moves in grid steps; typed points are not affected |
| 116 | `FANGEN ECK` | snap clicks to end points |
| 117 | `FANGEN KONT` | snap clicks to the nearest point of an outline |
| 118 | `FANGEN ECK+KONT` | both |
| 119 | `PARAM FANGEN` | `Vorrangig fangen bei Eck+Kontur`: `ECK-P` or `KONTUR` (which wins); `Fangradius wirkt auf ...`: `ALLE` layers or `AKTIVE` |
| 120-122 | `FANGGR. 3 / 5 / 9 RADIUS` | catch radius in screen pixels; 3 is preset |
| 127 | `ZEIGE STIFTE` | redraw with line widths |
| 128 | `ZEIGE ECKPUNKTE` | small squares on all end points until the next redraw |

## Line styles and pens (row 9)

Click one; everything drawn afterwards uses it. To change existing lines, see 42 and 43.

| No. | Style |
|---|---|
| 129 | `Vollinie`, solid (preset) |
| 130 | `Strichlinie kurz`, short dashes |
| 131 | `Strichlinie lang`, long dashes |
| 132 | `Strich-zwei-Punktlinie`, dash dot dot |
| 133 | `Strich-Punktlinie`, dash dot |
| 134 | `Punkt-Punktlinie`, dotted |

| No. | Pen (`Stift`) | Plot width |
|---|---|---|
| 135 | 1 | 0.25 mm |
| 136 | 2 | 0.35 mm |
| 137 | 3 (preset) | 0.5 mm |
| 138 | 4 | 0.7 mm |
| 139 | `Stift-Nr (Max 12)=`: pens 5-12 | printed at 0.35 mm |
: hatch lines and dimension lines always use pen 1, dimension figures pen 2.

## Hatching

Three steps:

1. **`DEF`** (no. 46): drag a frame (two corners) round the outline. Everything inside is copied to the hatch
   layer, which becomes active; only it is shown. From the second time on it asks
   `Bestehende Schraffurebene wird gelöscht` (the old hatch layer is emptied): `OK`. Earlier hatch lines stay.
2. **`BEARB`** (no. 47, optional): edit the outlines on the hatch layer with any command.
3. **`AUSFÜH`** (no. 48): `Schraffurabstand (>=1)= 10` (spacing in mm; clear the field first), Return, then
   frame the area (`Schraffurbereich- Startpunkt (Rahmen) def`, two corners).
: each outline must be a closed chain whose end points meet exactly; outlines may be nested; elements
lying exactly on top of each other are treated as not there.

Choose the direction before step 3:

| No. | Direction |
|---|---|
| 140 | 45° rising to the right (preset) |
| 141 | 45° falling to the right |
| 142 | vertical |
| 143 | horizontal |
| 144 | `Schraffurwinkel =` any angle from 0 to 360 |

## Files and settings (row 10)

| No. | Name | What it does |
|---|---|---|
| 145 | `ZEICHN. LADEN` | open a `.ZEI` drawing (also `LADEN` on the title screen). The drawing brings its own sheet size, which stays after you clear the sheet. If something is on the sheet it first asks `Zeichnung löschen` |
| 146 | `ZEICHN. SICHERN` | refused in the demo |
| 147 | `DATEI REORGANISATION` | removes deleted elements for good; Undo cannot bring them back afterwards |
| 149 | `ZEICHN. LÖSCHEN` | clear the sheet: `JA` / `NEIN` (preset) |
| 151 | `ASCII LADEN` | load a `.ASC` file, **added** to what is on the sheet, without asking |
| 152, 153 | `ASCII SICHERN`, `ASCII ELEMENTENLISTE` | refused in the demo |
| 154 | `FLUSSRICHTUNG` | show and change the direction of lines and arcs (`Flußrichtung zeigen/ändern- Element def`) |
| 155 | `PLOT DATEI` | refused in the demo. It writes a `.PLO` file of the layers that are on |
| 157 | `PARAM SICHERN` | writes the settings to `cad_1.par` |
| 158 | `ACC PARAM` | a second screen with a menu bar, below |
| 160 | `PRG END` | quit: `Beenden und speichern` (end and save) `JA` / `NEIN` / `ABBRUCH` (cancel) |

**`ACC PARAM` menu bar:**

- `CADja`: `Info` (`CADja V 1.2`, maker, `Tel 02626/78336`); desk accessories are reached here.
- `Speicher` (memory): `Frei` shows the free bytes; `Datenspeicher` shows used and free room for elements,
  coordinates and texts (with 4 MB about 38,000 elements).
- `Parameter`: `Maßstab ändern` (change scale; asks `Zeichnungsmaßstab wirklich ändern` `JA` / `NEIN`), sheet
  `Din-A 0` to `Din-A 5`, `Lage Blatt Quer` / `Hoch` (landscape / portrait).
- `Maßeinheit` (unit): `mm`, `cm`, `dm`, `m`, `Zoll` (inch), `1/10 Zoll`.
- `Hauptmenü`: back to the main menu.

### Files

| File | What it is |
|---|---|
| `CADJA_D.PRG` | the demo program |
| `LESEMICH.TXT` | German manual |
| `*.ZEI` | drawings. The disk's folder `ZEI`: `BEISP_1`, `BEISP_2`, `ELEKTRON`, `KUPPLUNG`, `KURVE`, `SHUTTLE` |
| `*.ASC` | drawings as text; the disk has `ASC\BEISP_1.ASC` |
| `*.SYM` + `*.DAT` | symbol library: names and shapes |
| `*.PLO` | plot file (full version) |
| `CAD.PAR`, `CAD.STA`, `cad_1.par` | settings |

The shipped `.ZEI` files begin with the text `"CADJA",1,1,` and go on in binary; the text of the drawing can be seen
near the end.

## The .ASC format

Text in the Atari character set, every line ending CR LF, no end marker, decimal point. Three header lines
(without them: `falsches Format`, wrong format):

| Line | Meaning |
|---|---|
| `M,1,1` | scale a:b. `M,1,2` is 1:2 (drawn half size) |
| `D,4,Q` | sheet A0-A5 (`0`-`5`), `Q` landscape or `H` portrait |
| `x0=0,y0=0` | the user origin. It does not move the elements, only where coordinates are read from |

Elements are in millimetres from the lower left corner of the sheet, y upwards, angles in degrees
counter-clockwise. (This is with the unit set to mm.) Each record starts `TYPE,layer,pen,style`:

| TYPE | Element | Following lines |
|---|---|---|
| `LI` | line | `x=,y=,x1=,y1=` |
| `KR` | circle or arc | `xm=,ym=,r=,aw=,ew=` then `x1=,y1=,x2=,y2=,g=` |
| `PU` | numbered point (drawn as a star) | `x=,y=,nr=` (1-2000) |
| `TE` | text | `x1=,y1=,th=,tw=` then the text on its own line |
| `SC` | one hatching | any number of `x=,y=,x1=,y1=` lines, then `SCE` |

- Layer 1-40; 41 is the hatch layer. Pen 1-12. Style: `Vo` solid, `S-k` short dashes, `S-l` long dashes,
  `S-p-p` dash dot dot, `S-p` dash dot, `P-p` dotted; anything else is drawn solid.
- Arcs run **counter-clockwise from `aw` to `ew`** (270 to 45 passes 0). A circle has `aw=0,ew=360`. `x1,y1` and
  `x2,y2` are the end points (at `aw` and `ew` with `g=3`, swapped with `g=2`); give them correctly, because
  they are kept as written.
- Text: `x1,y1` is the lower left of the baseline, `th` the height of the capitals, `tw` the angle. Umlauts and
  ß must be in the Atari character set (ß is byte hex 9E).
- A dimension in an export is broken into lines, arcs and text, between lines `BE` and `BEE`. On
  import those two words are skipped and the parts stay loose.
- Unknown lines are skipped without a message. Loading adds to the drawing, takes the file's scale, sheet and
  origin, and may change the active layer.
- A wrong file name gives `Datei existiert nicht` (file does not exist).

## Traps

- Nothing can be saved in the demo. Quitting loses the drawing.
- Calling a symbol you defined yourself ends the program.
- Clear number fields with Delete before typing.
- In the file selector press Esc to empty the name line before typing a name.
- `.ASC` files need CR LF line ends.
- Text and dimension figures that are too small for the screen show as a bracket shape; zoom in. On a whole A4 sheet dimension figures always do, on A5 they can be read. `PARAM TEXT` does not change the size of dimension figures.
- Trim (40) keeps the sides you clicked.
- Rotate and mirror make copies; the original stays.
- On a slow or emulated machine, rest the pointer a moment before clicking, or the click may go to the wrong place.

## Full version
 The full version cost DM 998 from Computertechnik Kieckbusch GmbH, Baumstammhaus, 5419 Vielbach. It
writes `.ZEI`, `.ASC` and plot files, supports HP-GL plotters, 9- and 24-pin matrix printers, Atari and HP
compatible laser printers and large monitors, and has a link to the documentation system STEVE.
