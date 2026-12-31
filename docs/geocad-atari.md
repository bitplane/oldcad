# Using GeoCAD 1.0 (Atari ST, German map and globe generator, 1995)

[![A map of the north of Ireland](pictures/geocad-atari.png)](https://youtu.be/VskH8_IRapI)

GeoCAD ("GEOgraphical Computer Aided Design", its author calls it "Das universelle Kartographieprogramm") draws maps and globes of the Earth in a choice of map projections. It is by **Benedikt Stratmann**, Recklinghausen, and is shareware dated April 1995.

**It is not a drawing program.** You cannot draw lines or shapes. You choose a projection, a section of the world, which things to show and how they look, and GeoCAD computes the picture from its coordinate files. A saved map is just those choices.

All menus and dialogs are in German. This page gives each name as it appears on screen, with its meaning in English.

There's a [film of drawing a map of the north of Ireland](https://youtu.be/VskH8_IRapI) in it.

## What you need

- An Atari ST, STE, TT or Falcon with at least 1 MB, better 2 MB or more (program's manual, `DOKU/GEOCAD.TXT`).
- A hard disk or large disk. The manual recommends 2 MB free.
- A screen of 640×480 or larger and colour are recommended by the manual; it also runs in ST high resolution, 640×400 monochrome.
- Optional: NVDI 2.5 or later for colour and GDOS fonts on screen; a GDOS (NVDI or Speedo GDOS) for printing and GEM metafiles; a 68881/68882 maths coprocessor for speed.

### Running it in an emulator

In the Hatari emulator it runs with the EmuTOS 1.3 system ROM, machine type ST, 4 MB memory, monochrome monitor, and a folder of your computer mounted as GEMDOS drive C:. Put the `GEOCAD` folder in that folder and start `C:\GEOCAD\GEO.PRG`. Computing a map is slow: set the CPU to 32 MHz (`--cpuclock 32`) or use Hatari's fast forward while it computes; switch fast forward off before typing, or keys repeat.

## Files of the package

| File | Meaning |
|---|---|
| `GEO.PRG` | the program, for machines without a coprocessor |
| `GEO_FPU.PRG` | the program for a 68881/68882 FPU; it will not run without one |
| `GEOCAD.RSC` | menus and dialogs |
| `GEOCAD.INF` | saved settings and search paths |
| `DATEN.GEO\EUROPA.GEO` | coordinates: coasts, borders, rivers, towns, roads and so on |
| `KARTEN\*.MAP` | sample maps (`BRD_SW1`, `ERDKUGEL`, `EUROPA_1` to `_3`, `EURO_B&W`, `IRLAND`, `RH_RUHR`) |
| `DOKU\GEOCAD.TXT` | short German manual |
| `DOKU\README.TXT` | late news and known faults |
| `METAFILE\`, `RASTER\` | empty folders for exported pictures |

The supplied coordinate file does **not** cover the whole world. The manual says it is partly limited to Ireland, Britain, the Netherlands and parts of Germany. A world map therefore shows the graticule with a few small patches of land in the north.

## First start

1. Start `GEO.PRG`.
2. A window **"GEOCAD: Nicht registriert?"** ("not registered?") says regular use of shareware is only allowed for registered users. You can carry on with it behind your maps.
3. If GeoCAD warns that it cannot find the coordinate files, choose **Parameter > ..Pfade einstellen** (Alternate+P), click each path and select the folders, above all **Koordinaten** (the `*.GEO` files). Click OK, then **Parameter > ..speichern** so that the paths are kept in `GEOCAD.INF`. (Manual.)

## Your first map

1. **Datei > ..neu** (Control+O). A small window opens, titled like `2: Mercator - C:\GEOCAD\KARTEN\NONAME.MAP`.
2. For a larger sheet choose **Parameter > ..Größe**, pick **fest**, enter for example 540 × 320 points and press **OK**. GeoCAD asks "Entwurfblatt von Fenster 2 neu dimensionieren?" (resize the sheet of this window?): answer **JA**. Then make the window large with the full box at its top right.
3. Press **Control+J**, click **KEINE**, tick only **Küste** and **Insel** (coasts and islands) and press **OK**. This first map then computes quickly and has no place names in the way.
4. Press **Control+N** to compute. The line under the title shows `Berechne ...` ("computing ...") with the name of the thing being drawn, and `o.k.` when finished.
5. Cut out the British Isles: click the **scissors**, press the mouse button at the upper left corner of the area you want, release, move to the lower right corner and press again (see "Cutting a section"). Press **Control+N**.
6. Save with **Control+A** (save as), for example `INSELN.MAP`. Later changes are saved to the same file with **Control+S**.
7. To come back another day: start GeoCAD, press **Control+L**, choose the file, then press **Control+N**.

**A new or newly loaded map stays blank until you press Control+N.** This is intended: computing can take minutes, so you can change settings first. A full map with all kinds of object can take a long time on a plain ST.

Keys and clicks made while GeoCAD is computing may be ignored, so wait for `o.k.` (or stop with Control+C).

To save time while designing, raise **Filter** (Control+F) to 10–25, or up to 100 for world maps, or switch off object types you don't need. Set it back to 0 for the final output.

## The map window

The title is `number: projection - file`. The number identifies the window; dialogs show it in their title, for example `GEOCAD: Kartentyp für (2)`, and act on the **top** map window. If no map window is open, such a dialog is replaced by the message "Dieser Dialog bezieht sich auf ein Kartenfenster!..." ("this dialog needs a map window; open one or bring one to the top").

The line under the title reports:

| Text | Meaning |
|---|---|
| `o.k.` | map is complete |
| `Berechne ...` | computing |
| `Parameter wurden verändert!` | settings changed; the picture is out of date. Press Control+N. The title may keep the old projection name until then |
| `Berechnung wurde abgebrochen!` | computing was stopped |
| `Redraw wurde abgebrochen` | redraw was stopped |

The window can't be made larger than the map sheet. A large window has a toolbar of eight icons on the left, from top to bottom:

| Icon | Purpose |
|---|---|
| Atlas | projection (as Control+T) |
| Scissors | cut out a section |
| Square with outward arrows | full size, the whole map (as Control+V) |
| Graticule with a point | set the centre (Hauptpunkt) of conic and azimuthal maps, see below |
| Ruler | graticule (as Control+Z) |
| Arc with arrow | rotation (as Control+R) |
| Printer / output | output of the map |
| Calculator | compute (as Control+N) |

## Centre of the projection

Conic and azimuthal maps are built round a centre point, the **Hauptpunkt**, which a new map has on the equator. To move it, compute the map, click the fourth toolbar icon (the icon turns black) and press on the place that is to be the centre; then compute again. If the projection was changed and not yet computed, GeoCAD says "Da der Kartentyp verändert wurde, kann diese Operation erst nach einer Neuberechnung des Bildes durchgeführt werden!" ("compute first"): press Return and press Control+N.

## Cutting a section (zooming)

1. Compute the map first, so that you can see what you are cutting.
2. Click the **scissors**. The icon turns black and the line under the title shows the position of the pointer as **latitude | longitude**, for example `26°17'' | 51°30''`.
3. Move to one corner of the area you want, **press the button, hold it for a moment and release**. Do not drag: from now on a dotted frame follows the pointer by itself.
4. Move to the opposite corner and press again. The frame becomes solid, the scissors turn white again and the line shows `o.k.!`.
5. Press **Control+N**. The section now fills the sheet (the sheet takes the shape of your frame).

**Arbeiten > ..volle Größe** (Control+V) goes back to the whole world; press Control+N again.

Traps: a very short click may not be noticed, especially in a fast emulator. While the scissors are black, **every** press on the sheet or the toolbar counts as a corner: a second corner next to the first, or on the scissors icon itself, gives a tiny or very thin section that takes very long to compute and looks empty.

## Menus

### GEOCAD (desk menu)

- **über GeoCAD**: about box: "GEOCAD Version 1.0", "Copyright 4/1995, Benedikt Stratmann, Recklinghausen", and whether this is the build with or without FPU support.

### Datei (file)

| Entry | Key | Meaning |
|---|---|---|
| *Kartenentwurf..* | | heading: map design |
| ..neu | Control+O | new map: Mercator, all continents, graticule on |
| ..laden | Control+L | load a `.MAP` ("Karte laden..") |
| ..schließen | Control+U | close the top map, **without asking** to save |
| ..speichern | Control+S | save to the same file, without asking |
| ..speichern als | Control+A | save under a new name ("Karte speichern..") |
| *Rasterbild..* | | heading: raster picture |
| ..speichern als | | export as `.IMG` |
| *GDOS..* | | heading; greyed without GDOS |
| ..einstellen/ausgeben | Control+E | set up and output to a GDOS device |
| ..direkt ausgeben | Control+P | output at once |
| *Programm..* | | |
| ..beenden | Control+Q | quit |

### Arbeiten (work)

| Entry | Key | Meaning |
|---|---|---|
| *sel.Objekt..* | | heading: selected object |
| ..zeige Info | Control+I | information on the selected object. With nothing selected: "Es ist kein Objekt selektiert!" |
| *Berechnung..* | | heading: computation |
| ..neu | Control+N | compute the map afresh. If nothing relevant has changed it asks "Karte wirklich neu berechnen?" (OK or Abbruch) |
| ..fortsetzen | Control+G | carry on after stopping, if no setting has changed |
| ..abbrechen | Control+C | stop computing |
| *Ausschnitt..* | | heading: section |
| ..volle Größe | Control+V | show the whole map |

The object information dialog (from the program's dialog file) has the fields **Typ** (type), **Name**, **Größe** (size), **Fläche** (area), **Parent**, **Id.** and **Anzahl Koordinaten** (number of points).

### Parameter

| Entry | Key | Meaning |
|---|---|---|
| ..speichern | | save settings to `GEOCAD.INF` |
| ..Pfade einstellen | Alternate+P | search paths |
| *akt. Karte..* | | heading: current map |
| ..Typ | Control+T | projection |
| ..Kontinente | Control+K | continents |
| ..Gitter | Control+Z | graticule |
| ..Filter | Control+F | leave out points |
| ..Rotation | Control+R | turn the map |
| *Darstellung..* | | heading: appearance |
| ..Objekte | Control+J | which objects, and their looks |
| ..Netzlinien | Alternate+N | looks of the graticule lines |
| *Fenster..* | | heading: window |
| ..Größe | | size of the map sheet |
| ..Farbdarstellung | | colour or monochrome drawing |

## Dialogs

Most dialogs are windows with three buttons: **Setzen** (apply and keep the dialog open), **OK** (apply and close) and **Abbruch** (cancel). Each control can also be chosen with Alternate and its underlined letter.

### Path settings (Pfade)

Four paths: **Koordinaten** (`*.GEO`, coordinate files, required), **Karten** (`*.MAP`), **Metafiles** (`*.GEM`, needs GDOS) and **Rasterbilder** (`*.IMG`). On OK the coordinate files are reloaded from the new path.

### Projection (Typ): "Kartentyp"

| Group | Names on screen | English |
|---|---|---|
| Zylindrische Karten (cylindrical) | Mercator, Plattkarte, Flächentreu | Mercator, plate carrée (equirectangular), cylindrical equal-area |
| Konische Karten (conic) | Mittelabstandstreu, Flächentreu, Konform (Lambert) | equidistant, equal-area, Lambert conformal |
| Azimutale Karten (azimuthal) | Mittelabstandstreu, Flächentreu, Stereograph. Proj., Zentralprojektion, Parallelprojektion | equidistant, equal-area, stereographic, gnomonic (central), orthographic (globe seen from space) |
| Unechte Entwürfe (pseudo-projections) | Hammer, Mercator-Sanson, Winkel, Stab-Werner | Hammer, Sanson sinusoidal, Winkel, Stabius-Werner |

That is 15 projections (the 1995 manual speaks of 12). After OK the line shows "Parameter wurden verändert!"; press Control+N. The title may keep the old name until the computing is finished.

What each is good for (general cartography, not from the program):

| Name in the title bar or dialog | Good for |
|---|---|
| Mercator | compass directions and local shapes; polar areas hugely enlarged |
| Plattkarte | a plain latitude/longitude grid |
| Zylinder, Flächentreu | comparing areas over the world; shapes squashed towards the poles |
| Kon. mittelabstandstreu | countries in middle latitudes, true distances along meridians |
| Konisch flächentreu | the same, with true areas (statistics maps) |
| Konisch konform (Lambert) | the same, with true local angles (aviation, survey maps) |
| Az. mittelabstandstreu | true distance and direction from the centre |
| Az. flächentreu | continents and hemispheres with true areas |
| Stereogr. Proj. | polar areas; circles stay circles |
| Zentralprojektion | great circles are straight lines (shortest routes); less than a hemisphere |
| Parallelprojektion | the globe as seen from space |
| Hammer | equal-area oval world map |
| Mercator-Sanson | equal-area world map, pointed at the poles |
| Winkel | a balanced general world map |
| Stab-Werner | heart-shaped equal-area map, a historical design |

**Conic maps need a centre away from the equator.** A new map is centred on latitude 0, and computing a conic map then brings up "Ungültiger Hauptpunkt für konische Karten in Äquatornähe! Karte durch entsprechende Zylinderprojektion ersetzen oder abbrechen?" ("invalid principal point for conic maps near the equator: replace with the matching cylindrical projection, or cancel?"). **Ersetzen** (also the Return key) changes the map to Plattkarte, Zylinder flächentreu or Mercator; **Abbruch** (Alternate+A) leaves it conic and uncomputed. Cutting a section on a cylindrical map does not move the centre; set it with the fourth toolbar icon.

### Continents (Kontinente)

Tick boxes: **Europa**, **Afrika**, **Asien**, **USA**, **Pazif. Inseln** (Pacific islands), **Grönland** (Greenland), **Australien**, **Antarktis**. **ALLE** ticks all, **KEINE** none. For Europe only: KEINE, then Europa.

### Graticule (Gitter): "Gitterparameter"

- **Breitengrade** (parallels of latitude) and **Längengrade** (meridians), each with:
  - **zeichnen**: draw them
  - **automatische Skalierung**: spacing chosen to suit the section
  - **fest: Abstand** ° ': fixed spacing in degrees and minutes. A new world map shows 15° or 18° for latitude and 30° for longitude.
- **Längen/Breiten gleich**: same spacing for both.
- **zeichne..**: **Äquator**, **Wendekreise** (tropics), **Polarkreise** (polar circles). These are separate: with both "zeichnen" boxes off, the equator, tropics and polar circles are still drawn.

A very fine fixed spacing on a large section makes thousands of lines and takes long to compute.

### Filter

"..überspringe jeweils N Punkte": skip N points between each two drawn. 0 draws every point. This affects the screen only; the output dialogs have their own filter.

### Rotation: "Drehung"

**Drehwinkel** in degrees and minutes, anticlockwise. The picture turns about the middle of the sheet. According to the manual the turning centre is the middle of the whole underlying world map, so if you rotate a small section it can vanish from view: go back to the full map, rotate, compute, then cut the section again.

### Objects (Objekte): "Objektkonfiguration"

On the left, a list with a tick box for each kind of object; click the name to edit its looks on the right. **ALLE** and **KEINE** tick or untick all.

| Object | English | On in a new map |
|---|---|---|
| Ozean, Kontinent | ocean, continent | no |
| Staat, Bundesstaat, Bundesland, Bezirk | state, federal state, Land, district | no |
| Küste, Insel | coast, island | yes |
| Staatsgrenze, Landesgrenze | national border, state border | yes |
| Regierungsbezirk, Verwaltungsbezirk | administrative districts | yes |
| See, Fluß, Kanal, Quelle | lake, river, canal, spring | yes |
| Stadt, Hauptstadt | town, capital | yes |
| Autobahn, Bundesstraße, Hauptstraße, Nebenstraße, Weg | motorway, federal road, main road, side road, track | yes |
| Eisenbahn, Nebenstrecke | railway, branch line | yes |
| Brücke | bridge | no |
| Berg | mountain | yes |
| Höhenlinie | contour line | no |
| Kirche, Kloster, Ruine, Aussichtspunkt | church, monastery, ruin, viewpoint | yes |
| Textobjekt | text object | no |
| Benutzerobj. 1–5 | user-defined objects | no |

**Darstellung** (appearance):

| Control | Choices |
|---|---|
| Art (kind) | Linie (line), Symbol |
| Modus (drawing mode) | repl. (replace), transp., xor, invers |
| Linie | line patterns |
| Farbe (colour) | 16 colours |
| Dicke (thickness) | in millimetres, e.g. 0,1 mm |
| Umrandung ein | outline on |
| Muster | fill pattern |
| Symbol | leer (none), Kreis (circle), Dreieck (triangle), Quadrat (square), Raute (diamond), Stern (star), Ruine, Kirche |
| ab Größe | only from this size upwards |
| Größe (mm) | symbol size |
| Text ein | show names |
| Farbe, Größe (Punkt), Font | colour, point size and font of names; default 8 point `SYSTEM 6x6` |

The manual says the colour pop-ups may offer only the first 16 colours, and that criteria such as "all towns over 25,000 inhabitants" can be set with "ab Größe".

**Warning:** on a system without GDOS, clicking the **Font** field crashed the program ("Panic: Bus Error"). Save before opening this dialog and leave the font alone.

The README also mentions small redraw faults in the sliders of this dialog.

### Graticule lines (Netzlinien): "Gitterdarstellung"

Three boxes, **Netzlinien** (graticule), **Polar_/Wendekr.** (polar and tropic circles) and **Äquator**, each with **Typ** (line pattern), **Farbe** (colour) and **Dicke** (thickness in mm, default 0,1). By default the graticule is dotted and the others solid.

### Sheet size (Größe): "Entwurfblatt"

**optimal anpassen an Bildschirm** (fit the screen) or **fest** ___ × ___ **Punkte** (fixed size in pixels). With a map open, OK asks "Entwurfblatt von Fenster N neu dimensionieren?": **JA** changes that map's sheet too, **NEIN** only maps opened later. This is for the screen only; output size is set separately. A large sheet in many colours needs much memory.

### Colour (Farbdarstellung): "Bildschirmdarstellung"

**wie Bildschirm (nur mit NVDI 2.5)** (as the screen; greyed without NVDI) or **monochrom**. Monochrome also saves memory.

## Saving and loading

A `.MAP` file (always 4216 bytes) holds the description of the map, not a picture: projection, section, continents, graticule, rotation, filter and object looks. It is independent of screen resolution. Loading it opens a blank window; press Control+N. The manual advises saving every usable design this way.

Because the file holds no coordinates, you need a `.GEO` file to see anything.

## Getting pictures out

### Raster picture (.IMG)

**Datei > Rasterbild.. ..speichern als** writes a GEM `.IMG` picture at a size of your choice. The dialog has **Dateityp** (file type), **Anzahl Farben** (number of colours: 2, 4 or 16), **Bildgröße** (width × height in pixels), **Speicherbedarf** (memory needed) and its own **Filter**. With 4 MB of memory, 16 colours can be refused with `Nicht genügend Speicher für diese Operation!`. You are not limited to the screen size: a 1376×688 monochrome picture of a globe takes about 12 KB. Use filter 0 for the best result.

The README says Speedo and TrueType fonts cause problems in raster output, and that the colour XIMG format was not yet supported when it was written.

### Printing and GEM metafiles (need GDOS)

Without a GDOS both **GDOS..** entries are greyed. From the program's dialogs and manual, with a GDOS:

- Any installed GDOS device can be used, including printers; the **Metafile** device writes a `.GEM` vector file.
- Settings: **Geräteart** (device type), **GDOS-Nummer** (metafile is 21), **Grundauflösung** (dpi), **Seitengröße** (page size), **Ausdruckrichtung** (orientation: hoch = portrait), **Bildgröße** (picture size), **Ränder** (margins: links, oben), **Filter**, **horizontal zentriert**, **vertikal zentriert**, **Lage** (position), **Drucken** (print).
- You can move the picture with the mouse and size it by its lower right corner.

The program has no import. New map data comes only as `.GEO` coordinate files.

## Traps and known faults

- A blank window is normal until Control+N.
- Conic maps will not compute with the centre on the equator (see Projection).
- A scissors corner needs a press that is held for a moment; a tiny or thin section takes very long to compute.
- Control+U closes a map without asking.
- Clicking the Font field without GDOS can crash the program.
- World maps in the Hammer and Winkel projections came out with false horizontal stripes across the left half when places and graticule were drawn. Mercator-Sanson and Stab-Werner were clean.
- Names of places may be printed in a heap at one spot near the top left of a small world map or globe. Switching off that object type, or cutting a section, reduces it.
- Settings dialogs act on the top map window only.
- README: under NVDI 3.0, a font cache that is too small can crash the program when you leave a dialog with a text field.
- `GEO_FPU.PRG` will not run without a coprocessor.
- The manual's example `EUROPA1.MAP` in 16 colours, filter 0, on a 32 MHz Falcon takes 2 min 35 s without FPU and 26 s with one.

## Shareware

The author's terms: try it for at most 14 days; to go on using it, pay 45 DM to the author. Registration brought the current version, updates of the coordinate files at cost and a printed manual. The program may be passed on with all its files, including the samples; commercial sale other than by public-domain distributors is forbidden.
