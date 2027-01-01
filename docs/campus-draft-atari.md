# Using Campus Draft and ZZ-Draft 1.0 (Atari ST, 1988)

[![A hand wheel for a head gate](pictures/campus-draft-atari.png)](https://youtu.be/3TcLZ8g6ku4)

Campus Draft is a 2D technical drawing program for the Atari ST from Technobox Software GmbH
(also "Technobox GmbH") of Bochum, April 1988. ZZ-Draft 1.0 is its French edition, published by
Human Technologies of Paris. A separate program, `OUTPUT.PRG` (**Campus Output**, in French
**Output Version 1.2**), previews and plots what the editor writes.

You draw lines, circles, arcs, text, dimensions and hatching on an A5 to A2 sheet, on up to nine
layers, and keep symbols in libraries. **It saves**, and a saved drawing opens again. The two
editions read each other's drawings.

| File | What it is |
|---|---|
| `.DRA` | a drawing, with all its layers |
| `.PLT` | the visible part of a drawing, for the Output program |
| `.SYM` | a symbol library |
| `.LST` | a list of up to 20 `.PLT` files, made by Output |
| `.PLO` | plotter commands, written by Output |

German names are given first, then French: **Sichern als** / **Sauve .DRA** (save). No printed manual
is known. [ST-Computer reviewed the program in July 1988](https://stcarchiv.de/st-computer/1988/07/campus-draft).

There's a [film of drawing a head gate hand wheel](https://youtu.be/3TcLZ8g6ku4) in it.

## Read this first

- **The Undo key takes back everything the current tool has done**, not one step. Draw ten lines
  with the line tool, press Undo, and all ten are gone. Pick another tool to keep your work.
- **Closing does not save.** German asks only whether to close the drawing (**JA** throws the
  changes away). French asks "Sauvegarde du dessin ?" but offers only **ANNULE** (cancel) and
  **NON** (go on without saving). Save first.
- **Type points as `x=20,y=30`.** A bare `20,30` gives no point.
- **Text looks like a little bow tie** when it is too small to draw at the current zoom. Zoom in.
- **Monochrome only.** The program stops on a colour screen.
- **Activating a symbol library removes its deleted symbols from the file for good.** Keep a copy.
- **The French Output program cannot preview or make plotter files** with what is on its disk.
  See [The French Output program](#the-french-output-program).

## Getting it and running it

- German: two disks in the Super GAU collection,
  [USER_029.LZH](https://archive.org/download/atarist-super-gau/SuperGAU.iso/ST_USER1%2FUSER_029.LZH) and
  [USER_030.LZH](https://archive.org/download/atarist-super-gau/SuperGAU.iso/ST_USER1%2FUSER_030.LZH).
- French: "ZZ-Draft v1.0 (1988-04)(Human Technologies)(fr)" in the
  [TOSEC Atari ST set](https://archive.org/details/Atari_ST_TOSEC_2012_04_23).

| | German | French |
|---|---|---|
| Editor | `DRAFT.PRG` + `DRAFT.RSC` | `ZZ_DRAFT.PRG` + `ZZ_DRAFT.RSC` |
| Output program | `OUTPUT.PRG` + `OUTPUT.RSC` | `OUTPUT.PRG` + `OUTPUT.RSC` |
| Sample drawings | folder `ZEICHNUN.GEN`: ATOM, AUDIDRAF, LOKDRAFT, MOTOR, PEGASUS, PLATINE, SCHILDKR, TELESKOP | folder `DRA`: ATARI, ELEC, MECA, MOTEUR, TELESCOP |
| Sample symbols | `DEMO.SYM` | `SYM\EXEMPLE.SYM` |
| Output drivers | folders `PRINTER`, `PLOTTER`, `LASER`; `SCREEN.SYS` | `SLM804.SYS`, `TRACE.SYS` |

**In the Hatari emulator** it runs with the free EmuTOS 1.4 ROM: machine ST, 4 MB, monochrome
monitor, and a folder on your computer mounted as hard disk C:. For German, unpack both archives
into that folder. For French, copy the files from the floppy image into it, but **leave out
`CONTROL.ACC` and `DESKTOP.INF`**: with them EmuTOS stopped with a bus error before the program
started. Then run the `.PRG`.

The review gives the original needs as 512 KB with TOS in ROM, or 1 MB, and a monochrome monitor;
its price was 149 DM. The French disk's `LISEZ.MOI` says that printing plot files on a dot-matrix
printer needs at least 1 MB, and that symbol libraries for electricity and electronics, logic,
hydropneumatics, mechanics and building were sold separately.

The program holds a demo-version message ("Diese Funktion kann in der Demoversion nicht
ausgeführt werden!", "Dans la version de démo cette fonction n'est pas implémentée"). In the
copies named above, drawing, saving and writing plot files work.

## The screen

- **Menu bar:** Atari menu (program information, and up to six desk accessories), then
  **Datei, Global, Linie, Text, Schraffur** / **Fichier, Général, Ligne, Texte, Hachure**.
  The pointer's x and y position shows at the right.
- **Status line** under the menu bar: what the current tool wants next, and number fields. When
  idle it can show the layers: `Aktiv:1  Aus:  An:` / `Actif:1  Caché:  Affiché:`.
- **Toolbar** on the left, in five boxes, with the maker's logo underneath.
- **The sheet** fills the rest. (0,0) is its lower left corner, x to the right, y up, in mm.

The buttons, by box and row, left to right. Click one and the status line names it.

| Box, row | German | French |
|---|---|---|
| View, 1 | zoom window · full sheet · redraw · drawing information | the same |
| View, 2 | grid · origin · snap to line ends · (empty) | the same |
| Draw, 1 | Strecke · Polygonzug · Rechteck · Trimmen | Segment · Segments Chaînés · Rectangle · Raccord |
| Draw, 2 | Vollkreis · Kreis gegen Uhrz. · Kreis d. 3 Punkte · Abrunden | Cercle · Arc Sens Trigo. · Arc par 3 Points · Arrondi |
| Draw, 3 | Parallele · Lot · Tangente · Normale | Segment Parallèle · Perpendiculaire · Tangente · Segment par Centre |
| Change, 1 | Spiegeln · Rotieren · Bewegen · Kopieren | Symétrie · Rotation · Déplacement · Copie |
| Change, 2 | SYM (place a symbol) · TEXT | the same |
| Dimension, 1 | Streckenbemaßung · Winkelbemaßung · Vollkreisbemaßung · Durchmesserbemaßung | Cote Segment · Cotation d'angle · Cote de Diamètre · Cote de Diamètre |
| Dimension, 2 | Radienbemaßung | Cote de Rayon |
| Erase, 1 | Bereich löschen · Strecke löschen · Kreis löschen · Text löschen | Effacement (area) · Efface Segment · Efface Cercle · Efface Texte |
| Erase, 2 | Schraffur löschen · Strecke zwischen zwei Punkten · Kreis zwischen zwei Punkten · Bemaßung löschen | Efface Hachure · Efface Segment Entre 2 Points · Efface Arc Entre 2 Points · Efface Cote |

## A first drawing

A hatched plate with a hole, a label and a dimension.

1. **Datei > Neu** / **Fichier > Nouveau**. Type a name (up to eight letters), click **A5**
   (A3 is preselected) and **OK**.
2. Click the **rectangle** button. Type `x=30,y=20` and press Return, then `x=110,y=90` and
   Return. The second entry is measured from the first corner: the rectangle is 110 by 90 mm.
3. Click the **full circle** button. Type `x=85,y=65`, Return (centre), then `x=25,y=0`,
   Return (radius 25).
4. **Schraffur > Winkel** / **Hachure > Angle**: press Esc to empty the field, type `45`, Return.
   **Abstand** / **Espacement**: `5`.
5. **Schraffur > Kopieren** (under Schraffurkontur) / **Hachure > Copie** (under Calque Hachure).
   Click outside one corner of the plate, then outside the opposite corner. The outlines turn
   dashed.
6. **Schraffur > Ausführen** / **Hachure > Exécute**. The plate is hatched and the hole stays
   empty.
7. **Text > Texthöhe** / **Texte > Taille du Texte**: `5`. Click the **TEXT** button, click below
   the plate, type `PLATE`, Return.
8. Click the **snap** button (third in the second row of the top box) so that it is highlighted.
   Click the **first dimension** button, then the plate's top left corner, its top right corner,
   and a point above. The field offers `110.0`: press Return.
9. **Datei > Sichern als** / **Fichier > Sauve .DRA**, then **OK**. To plot it later, also choose
   **Plotdatei** / **Sauve .PLT**, **OK**.
10. **Datei > Ende** / **Fichier > Quitte**, and answer **JA** / **NON**. To open the drawing again: **Datei > Laden** /
    **Fichier > Charge**, double-click the name.

## Giving points and using tools

- Click a tool, then follow the status line. Most tools stay chosen and start again when done.
- A **right click** on the sheet goes back to the tool's first prompt.
- **Typed points:** just start typing `x=..,y=..` while a tool waits for a point. A field
  `Kommando :` / `Commande :` opens; Return sets the point.
- In a prompt, **(a)** marks an absolute point (measured from the sheet's corner, or from the
  origin you set) and **(r)** a relative one (`x`, `y` measured from the previous point).
- **Number fields** (radius, angle, pen and so on) open in the status line with the old value in
  them. Press **Esc** to empty the field, type, press Return.
- The **Undo** key takes back what the current tool has drawn or erased since you chose it, all at
  once, and lets go of the tool. Choosing the same tool again, or redrawing the screen, does not
  make the earlier work safe; choosing a different tool does. This works for drawing lines and
  rectangles and for erasing lines and circles; whether it covers every tool is not known.
  On a PC keyboard in Hatari, Undo is normally the Scroll Lock key.
- The **Help** key, F1 or an arrow key opens the `Kommando :` field too. The only known commands
  for it are points. Unknown input is answered with "Was soll das ?!".

## Menus

A tick shows the current choice.

### Datei / Fichier

| German | French | What it does |
|---|---|---|
| **Neu** | **Nouveau** | New drawing: name, folder (Pfadname / Dossier), sheet A5, A4, A3 or A2 |
| **Laden** | **Charge** | Open a `.DRA` |
| **Zuladen** | **Charge sur** | Add another `.DRA` on top of the open one, at its own coordinates; no placing |
| **Sichern als** | **Sauve .DRA** | Save the drawing; asks before replacing a file |
| **Plotdatei** | **Sauve .PLT** | Write a plot file for Output |
| Ebenen: **Aktivieren** | Calque: **Activer** | Make a layer the one you draw on |
| Ebenen: **Einblenden** | Calque: **Afficher** | Show a layer |
| Ebenen: **Ausblenden** | Calque: **Cacher** | Hide a layer |
| Bibliothek: **Erstellen** | Bib.Symb.: **Créer** | New symbol library |
| Bibliothek: **Aktivieren** | Bib.Symb.: **Activer** | Choose the library in use |
| **Ende** | **Quitte** | Leave the program |

With no drawing open the menu offers only new, load and quit, and clicking a tool gives "Bitte
erst eine Zeichnung laden oder neu erstellen !" / "Charger un dessin ou Commencer un Dessin !".

### Global / Général

| German | French | What it does |
|---|---|---|
| **keine / erste / beide** (under Trimmen/Abrunden) | **Aucun / Le 1er / Les 2** (under Raccord - Arrondi) | Which lines trim and fillet cut. Default both |
| **Abrundungsradius** | **Rayon Arrondi** | Fillet radius, default 10 mm, more than 0.1 mm |
| Liniendarstellung: **unsichbar / sichtbar** | Epaisseur Plume: **Invisible / Visible** | Show pen widths on screen. Default off (the German menu really spells it "unsichbar") |
| Symbole: **definieren / löschen** | Symboles: **Définition / Détruit** | Make or delete a symbol |
| Koordinaten: **keine / eine / zwei** | Point Décimal: **0. / 0.0 / 0.00** | Decimals in the x/y display. Default one |
| Einheiten: **Millimeter / Zentimeter / Meter** | Unités: **Millimètre / Centimètre / Pouces** | Unit of the x/y display (French offers inches, German metres) |

### Linie / Ligne

- **Art** / **Type:** six line types, shown as samples: solid (default), long dashes, dash-dot,
  dash-dot-dot, short dashes, dots.
- **Stiftnummer** / **Plumes** (under Numéro des): the pen for new lines, default 3. The review
  names four pen widths, 0.25, 0.35, 0.5 and 0.7 mm, and notes that the current width is not
  shown on screen. Which number gives which width is not known.

### Text / Texte

| German | French | What it does |
|---|---|---|
| **Texthöhe** | **Taille du Texte** | Height in mm, default 2, more than 1 |
| **Textwinkel** | **Angle du Texte** | Degrees counterclockwise, default 0, up to 360 |
| Unterstreichen: **aus / ein** | Souligné: **Non / Oui** | Underline |
| Textstyle: **normal / kursiv** | Style: **Normal / Italiq.** | Upright or slanted |
| Textsatz: **einzeiliger / mehrzeiliger** | Saisie: **Ligne Simple / Lignes Multiples** | One line or several |

### Schraffur / Hachure

| German | French | What it does |
|---|---|---|
| **Winkel** | **Angle** | Hatch angle, default 135°, 0 to below 360 |
| **Abstand** | **Espacement** | Line spacing, default 10 mm, at least 0.1 |
| Schraffurkontur: **Kopieren** | Calque Hachure: **Copie** | Frame the outlines to be hatched |
| Schraffurkontur: **Bearbeiten** | Calque Hachure: **Traitement** | Work on the copied outlines alone |
| Schraffurkontur: **Löschen** | Calque Hachure: **Détruit** | Throw the copied outlines away |
| Schraffur: **Ausführen** | Hachurage: **Exécute** | Hatch them |
| Schraffur: **Abbrechen** | Hachurage: **Abandon** | Leave the outline layer and go back to your layer |

## Looking around

- **Zoom window:** click two opposite corners (two clicks, not a drag). The tool stays on, so two
  more clicks zoom further in. Undo ends it.
- **Full sheet** (second button) shows the whole page. The review says this is the only way out of
  a zoom: zoom back to it and zoom in again elsewhere. There are texts for "Vorheriges Fenster"
  (previous view) and "Fenster verschieben" (pan), "Cadrage Précédent" and "Déplacez le Cadrage",
  but no way to call them is known.
- **Redraw** (third button) repaints. Big drawings repaint bit by bit: wait.
- **Information** (fourth button): file name, active layer, sheet size, drawing size in bytes,
  free memory.
- **Grid:** click the grid button and the field `Raster>1.65 mm:` / `Grille >1.65 mm:` asks for the
  spacing. The number after `>` is the smallest spacing that can be shown at this zoom (it was
  1.65 on a full A5 sheet, 3.31 on A3). The crosshair then moves from dot to dot. Click the button
  again to turn it off. If the dots would get too close, the grid switches itself off
.
- **Origin:** click the button, then a point ("Ursprung setzen (r)" / "Donnez le Point d'Origine
  (r)"). A small cross marks it and coordinates count from there.
- **Snap** (crosshair button): highlighted means a click near the end of a line or corner lands
  exactly on it. The review says the catch radius can be set; no way to set it was found.

## Drawing

| Tool | Clicks, in order |
|---|---|
| **Strecke** / **Segment** | start, end |
| **Polygonzug** / **Segments Chaînés** | start, then one point after another. Click the button again to start a new chain |
| **Rechteck** / **Rectangle** | one corner, the opposite corner. Makes four separate lines |
| **Vollkreis** / **Cercle** | centre, a point on the circle |
| **Kreis gegen Uhrz.** / **Arc Sens Trigo.** | centre, start, end; runs counterclockwise |
| **Kreis d. 3 Punkte** / **Arc par 3 Points** | start, a point on the arc, end |
| **Parallele** / **Segment Parallèle** | the line to copy, where the parallel starts, a point towards where it ends |
| **Lot** / **Perpendiculaire** | the reference line, start, a point towards the end |
| **Tangente** | the circle or arc, start, a point towards the end. The result touches the circle only if your points reach it |
| **Normale** / **Segment par Centre** | a point on the circle, start, a point towards the end; the line runs along the radius |

There are also texts for chained arcs ("Verkettete Kreisbögen" / "Arcs Multiples"), but no way to
start them is known: right clicks and Shift, Control and Alt clicks on the arc buttons do nothing
new.

### Trim and fillet

**Trimmen** / **Raccord:** click the first line on the side you want to **keep**, then the second
line on the side you want to keep. **Abrunden** / **Arrondi** does the same and joins them with an
arc of the set radius.

| Mode | Trim | Fillet |
|---|---|---|
| **beide** / **Les 2** (default) | both lines are cut at the crossing | both cut, arc added |
| **erste** / **Le 1er** | only the first is cut | only the first cut, arc added |
| **keine** / **Aucun** | **the first is still cut**, like "erste" | arc added, both lines left whole |

Messages: only two different lines can be trimmed; parallel lines and lines on
other than the active layer cannot be filleted; the radius must fit the distance between the lines.

## Changing what is there

All four start with two clicks that frame the objects.

- **Spiegeln** / **Symétrie** (mirror): frame, then click an existing straight line as the axis. A
  mirrored copy is added; the original stays.
- **Rotieren** / **Rotation:** frame, click the centre, type the number of copies, type the angle
  step. 2 copies at 45 gives copies at 45° and 90° counterclockwise; the original stays.
- **Kopieren** / **Copie** and **Bewegen** / **Déplacement:** frame, then four points: first
  reference point, where it goes, second reference point, where it goes (German "1.Punkt
  definieren / plazieren, 2.Punkt definieren / plazieren"; French "Point de Ref. / Position").
  The same distance and direction between each pair gives a plain copy or move. A different
  second vector **scales and turns** the result. Copy keeps the original; move removes it.

Changing the line type or pen of lines already drawn is mentioned by the program ("Linientyp und
Linienart ändern", "Ändern von Liniengruppen"; the current settings are applied) but no way to
call it is known.

## Text

Set height, angle, underline and slant in the Text menu first: they apply to new text. Click
**TEXT**, click the insertion point ("Einzeiligen Text positionieren" / "Placez le Texte Simple"),
type, press Return. With **mehrzeiliger** / **Lignes Multiples** each Return starts the next line;
Return on an empty field ends. Each line is a separate object. The field holds 40 characters: further typing only replaces the last one. There is a "modifiziere Text" /
"Modification Texte" command in the program, but no way to call it is known.

## Dimensions

Only existing geometry can be dimensioned ("Es können nur Körperkanten bemaßt werden!" *(program
text)*, "On ne pent coter que des éléments existans !", spelled so). Turn snap on. After the last click a field (`Maßeingabe:` / `Cotation Manuelle:`) offers the measured
value: press Return, or Esc and type your own text.

| Button | Clicks |
|---|---|
| Distance (**Streckenbemaßung** / **Cote Segment**) | first point, second point, position of the dimension line. The French prompt calls the first click "Donnez le Segment" |
| Angle (**Winkelbemaßung** / **Cotation d'angle**) | first line, second line, position. Under 180° only |
| Circle (**Vollkreisbemaßung** / **Cote de Diamètre**) | a full circle, then a place **outside** it |
| Diameter (**Durchmesserbemaßung** / **Cote de Diamètre**) | a point on the circle, in the direction the diameter line should run |
| Radius (**Radienbemaßung** / **Cote de Rayon**) | a point on the circle or arc, where the leader should be; the value reads like `R7.8` |

The program also has prompts for circle and radius dimensions "innen" and "außen" (inside and
outside), a dimension angle, a new value for an existing dimension ("Neues Maß") and, in French, a
leader arrow ("Flèche Indicative"); how to reach these is not known. The review
notes that there is no chain dimensioning, and that arrows can overlap on short distances.

## Hatching

The program hatches a **copy** of your outlines, held on a special layer called **S**.

1. Set **Winkel** and **Abstand** / **Angle** and **Espacement**.
2. **Schraffurkontur Kopieren** / **Calque Hachure Copie**: frame the outlines with two clicks.
   They turn dashed. A closed shape inside another becomes an empty island.
3. **Schraffur Ausführen** / **Hachurage Exécute**. The hatch lines are drawn on your active layer.

Layer S stays in the drawing, hidden (`Aus:S`). **Bearbeiten** / **Traitement** shows it alone so
you can change the outlines; **Abbrechen** / **Abandon** takes you back. **Löschen** / **Détruit**
removes it (with a confirming question) and leaves the hatch. The striped eraser removes a whole
hatch area when you click one of its lines; the outlines stay. The review says outlines need not
be perfectly closed, and that areas can be nested.

## Erasing

Choose an eraser and click; it stays on until you choose something else. Right click returns to
its first prompt.

| Eraser | How |
|---|---|
| Area | two corners of a box; what is inside goes |
| Line, circle | click the object |
| Text | click the text |
| Hatch | click one hatch line; the whole area goes |
| Line between two points | click both points; snap helps |
| Arc between two points | click both ends; the order decides which part of the circle goes |
| Dimension | click its value; arrows and extension lines go with it, the geometry stays |

Erasing a circle leaves its dimensions behind. **Undo**, pressed while the eraser is still chosen,
brings back what you erased with it. The program also has a symbol eraser ("Symbol löschen" /
"Efface Symbole"), for which no button is known.

## Layers

Nine numbered layers; a new drawing is on layer 1. Choose **Aktivieren**, **Einblenden** or
**Ausblenden** / **Activer**, **Afficher** or **Cacher**, type the number in the status line, press
Return.

- A layer that doesn't exist yet: "Diese Ebene ist nicht vorhanden. Ebene erstellen?" / "Ce calque
  n'existe pas ! Voulez-vous créer un nouveau calque ?" Yes creates it and makes it active.
- The active layer cannot be hidden.
- `.DRA` files keep hidden layers. `.PLT` files hold only visible ones.
- An empty drawing cannot be saved as `.DRA` (**Sichern als** does nothing); **Plotdatei** still writes a
  `.PLT` that holds only the header.
- Deleting a layer is in the program's prompts ("Ebene löschen:" / "Détruit Calque:"), but the
  menus have no entry for it.

## Symbols

1. **Library:** **Datei > Bibliothek Erstellen** / **Fichier > Bib.Symb. Créer** makes a `.SYM` and
   selects it; **Aktivieren** / **Activer** selects an existing one.
2. **Define:** draw the object, then **Global > Symbole definieren** / **Général > Symboles
   Définition**. Click two corners of a box round it, then two reference points, then type a name.
   It is written to the library at once.
3. **Place:** click **SYM**, click the name in the list (**Symbolbibliothek** / **Bibliothèque de
   Symboles**), then click where the two reference points should go. The same spacing and
   direction keeps size and angle; anything else scales and turns the symbol. The placed copy is
   ordinary lines, so the drawing doesn't need the library.
   A typed second point counts from the first one, although the prompt says **(a)**. After
   **Datei > Neu**, **SYM** does nothing until the library is activated again.
4. **Delete:** **Global > Symbole löschen** / **Général > Symboles Détruit**, click the name,
   confirm. Copies already placed stay.

A deleted symbol is only marked in the file until the library is next activated; then the file is
rewritten without it. (The French sample library shrinks from 23,282 to 10,610 bytes the first time.)
The program distinguishes "normal" or "commercial" symbols from variable ones; a message says a
commercial symbol cannot be transformed. It also has a library sort and a way to clear a symbol's
status; how to reach these is not known.

## Campus Output

`OUTPUT.PRG` works on `.PLT` files. Its window has 20 numbered rows; on the left are five
buttons: **printer, plotter, laser, screen, waste bin**.

**The queue.** Click a row: a file selector opens, and the file you pick goes in that row. To
empty a row, click it, press Esc to clear the name, press Return. Gaps are allowed. (No use was
found for the waste bin.) Then click a device button; every queued file is output in turn.

| Menu (German) | Entries | French |
|---|---|---|
| Campus | **Output Info ...** | **Output Info ...** |
| **File**, Ausgabeliste | **Neuanlegen** (empty all rows), **Laden**, **Speichern** (`.LST`) | **Fichier**: **Nouveau**, **Charger .LST**, **Sauver .LST** |
| File, Programm | **Ende** | **Quitte** |
| **Schnittstelle**, Ausgabekanal | **RS 232 C**, **Centronics** (default), **Datei** (file), **Midi** | **Options**, Sortie: **Modem**, **Imprimante**, **Fichier**, **Midi** |
| Schnittstelle, Treiber | **Plotter**, **Laser**, **Drucker** (choose a `.SYS` driver) | Driver: **Table Traçante**, **Laser ATARI**, **Imprimante** |
| **Parameter**, Allgemein | **alle Stifte** (all pens), **nur Stift 1** (pen 1 only), **Offset** | **Paramètres**: **Toutes les Plumes**, **Une seule Plume**, **Origine du Tracé** |
| Parameter, Plotter | **Stiftgeschw.** (pen speed) | **Vitesse du Tracé** (mm/sec) |
| Parameter, Laser | **Manuell** (sheet by sheet) | **Feuille à Feuille** |

**Ende**, **Quitte** and the window's close box leave at once, without asking.

### Preview

Click the screen button. The first time, pick `SCREEN.SYS` and click the button again. Each file
is drawn with the sheet's outline; press Return for the next.

### Plotter, to a file

Choose **Schnittstelle > Datei**, then **Treiber > Plotter** and `PLOTTER\HPGL.SYS` or
`PLOTTER\MP3200.SYS`, then the plotter button. Each queued file gives a `.PLO` with the same name
in the same folder; an old one is replaced without asking.

- HPGL: 40 units per mm, origin at the sheet's lower left corner.
- MP3200: its own command language, 10 units per mm.
- **Offset:** x and y in mm (Esc empties a field, Tab moves to the next) shift the plot.
- **Stiftgeschw.:** default 120. With `HPGL.SYS` the file gets `VS` = 400 divided by your number,
  whole part, so **a larger number gives a smaller VS**: 40 gives `VS10`, 120 `VS3`, 400 `VS1`,
  1000 `VS0`.
- **Manuell** stops between files with "Bitte neues Papier einlegen !" (insert new paper).

The review lists RS 232, Centronics, MIDI and file as output routes.

### Printer and laser

Printer drivers are `FX80.SYS`, `FX100.SYS`, `LQ850.SYS`, `LQ2500.SYS`, `NECP6.SYS` and
`NECP7.SYS` in `PRINTER`. **Set the channel to Centronics**: with **Datei** you get "Der
Ausgabekanal ist am ATARI nicht vorhanden!". The box "BITTE WARTEN!" (please wait) stays up while
printing, and keeps waiting if no printer is ready. With `FX80.SYS` the drawing prints at full
size, turned a quarter turn, as 240 dpi Epson graphics.

The laser driver is `LASER\SLM804.SYS`, for Atari's SLM804.
The review reports small faults in printed output: overshooting lines, faint lines and lettering
on the laser, a few millimetres missing at the top, and dash-dot lines partly solid on the NEC.

### OUTPUT.SET

Output saves its settings on leaving, in `OUTPUT.SET` beside the program: NUL-terminated strings
for the list file, channel (`0` parallel, `6` file), printer, plotter, laser and screen drivers,
one-pen flag, x offset, y offset, speed and manual flag. **Offsets are kept in whole mm, rounded
down**: 10.5 comes back as 10, and -2.5 as -3. The queue itself is not kept; save it as a list.

### The French Output program

It queues `.PLT` files and saves lists, but:

- its disk has no `SCREEN.SYS`, so there is no preview;
- the only plotter driver on the disk, `TRACE.SYS`, shows a German notice and writes nothing (it
  says it is for HPGL compatibles, MP3200, HI80, HP7580 and HP7475, for example `HPGL.SYS`);
- the German `SCREEN.SYS` and `HPGL.SYS` give **System Error!** in it.

So it could not be made to write a `.PLO` file. To preview or plot a French drawing, copy its
`.PLT` to the German program and use Campus Output: the plot files of the two editions are the
same. The French disk's `OUTPUT.SET` points to the laser driver as `A:\SLM804.SYS`.

## Messages

| Message | Meaning |
|---|---|
| "Die Auflösung entspricht nicht dem ATARI Monochrommodus !" | Switch to the monochrome monitor |
| "Die ausgewählte Zeichnung entspricht nicht dem CAMPUS Draft-Format!" / "... n'est pas au format ZZ-DRAFT !" | Not a drawing of this program |
| "Eine Datei mit gleichem Namen existiert bereits. Überschreiben?" / "Remplacement ?" | Replace the file? |
| "Die Tangente konnte nicht angelegt werden" / "Impossible de construire la Tangente" | Pick the points again |
| "Die Auswahlbox ist ohne Inhalt!" | Nothing inside your frame |
| "Der Kopier- bzw. Bewegungsmaßstab ist zu klein!" | The two target points are too close together |
| "Zoomgrenze erreicht !" | No further zoom |
| "Die Symbolbibliothek ist nicht vorhanden!" | Activate a library first |
| "Es steht für diesen Befehl zu wenig Speicherplatz zur Verfügung!" | Out of memory |
| "Dies ist keine CAMPUS.PLT Datei !" | Output was given something else |

## Files and other programs

- A drawing is one `.DRA`; there is no export to other drawing formats besides the `.PLT`.
- The review says Campus CAD 1.3, Technobox's larger program, reads Campus Draft's drawings and
  libraries, and that the two are operated almost alike.
- Sheet sizes: A5 210 × 148 mm; A4, A3 and A2 are the usual larger sizes.

### Inside the files

For anyone reading them without the program. Numbers are big-endian; coordinates and other real
values are 4-byte Motorola Fast Floating Point (24-bit mantissa, then a byte with sign in bit 7
and exponent, biased by 64, in bits 0 to 6).

- `.DRA` and `.PLT` start with 24 bytes: 4 zero, 4 bytes holding 16, a word 101 (`.DRA`) or 99
  (`.PLT`), 2 zero, the number 1.0, sheet width, sheet height.
- A `.DRA` then has one block per layer: a 40-byte header (byte 0 = 30; byte 1 = 0 hidden, 1
  visible, 2 active; byte 2 = 40; bytes 4 to 7 = length of the data; bytes 8 to 11 = layer
  number, 0 for S), followed by the objects. A `.PLT` has the objects only.
- Every object starts with type, subtype, total length, attribute byte. The attribute is
  pen × 8 + line type; the menu's six types, top to bottom, are 1, 2, 4, 6, 5, 3.
- Types: 2 line (x1, y1, x2, y2); 3 circle or arc (centre, start point, two zeros, sweep in
  degrees, 360 for a full circle); 10 hatch group header (`.DRA`); 12 text (position, angle,
  height, slant, underline, then the text ending in a zero byte); 13, 14, 16, 17 dimensions.
