# Using Sétra Piste 5 (Windows road design program, 2004)

[![The long profile of a farm road over a hill](pictures/setra-piste.png)](https://youtu.be/0frcDKs0r1U)

Piste 5 is a French road design program made by the Sétra (Service d'études techniques des routes et autoroutes, CITS/EPI, Bagneux). You give it terrain, a horizontal alignment (*axe en plan*), a longitudinal profile (*profil en long*) and typical cross-sections (*profils type*); it builds a cross-section (*profil en travers*) every so many metres, with superelevation, earthwork quantities, setting-out tables, drawings and exports. The interface, the help and the manual are all in French. This page describes version 5.05 of 01/09/2004 (build 23), demo ("Licence limitée").

There's a [film of drawing a farm road with a blind hilltop cut off](https://youtu.be/0frcDKs0r1U) in it.

## Read this first

- **Most work is typed.** In the plan and longitudinal modules you build named objects with short commands such as `POI P1 0 0` (point) or `DRO D1 P1 P2` (line). Menus and the right-hand buttons only help to write the command.
- **A project is several files.** Copy, move or send all files with the same base name together. A `.PIS` opened without its `.APL` stops the program with a Fortran run-time error, `severe (36): attempt to access non-existent record`, and leaves an empty `.APL` behind. Restore the real one before trying again.
- **There is no Save command** for the plan (`.dap`) and longitudinal profile (`.dpl`): they are written as you work. Closing asks nothing. Copy the files first if you want to be able to go back. A new file closed before any command is typed is not kept at all. Merely opening and closing a design also empties its command history (`.Hap`, `.Hpl`).
- **Re-creating the tabulation erases the project.** `TAB A1 PIS` (and *Importer > Tabulations*) re-initialise the `.pis`, including its terrain.
- **Printing can crash it.** *Imprimer* in the typical-section editor, and *Aperçu* and *Exporter* for the cross-section tables (*Sorties > Edition*), ended the program with a page fault under Wine with no printer installed. Close your files, or be ready to reopen them, before you print.
- **Ground from a terrain model can crash it.** *Calcul > Terrain > Outils > Interpoler > Semis TPL* ended the program when it came to show its report. Use a point file instead: *Fichier > Importer > Semis de points*, then *Calcul > Terrain > Outils > Interpoler > Semis Piste*.
- **Demo files and full-version files are not compatible**. The demo limits are listed [below](#demo-limits).
- Object names are 1 to 6 characters. Decimal numbers use a point, not a comma.

## Running it today

It is a 32-bit Windows program, written for Windows 98, 2000 and XP. It runs under **Wine 11**. The InstallShield setup crashes there; unpack the installer instead (7-Zip for the outer self-extractor, `unshield` for the InstallShield cabinets), put the files in `C:\Piste` and run `Piste.exe`. The full version asks for a licence number and activation key at installation; without them you get the demo.

On the first start a settings box (*Paramètres généraux*) asks for two things that you must choose before *Ok* works:

| Box | Choices |
|---|---|
| Définition des valeurs angulaires (angle convention) | *Gisement géomètre* (bearings, from North towards East) or *Angle trigonométrique* (from East towards North) |
| Définition de l'unité angulaire (angle unit) | *Grade* (400 to the circle) or *Degré décimal* |

The examples here use *Gisement* and *Grade*. The same box, later at *Outils > Options*, also sets: the language of listings and drawings; *Travailler en version limitée* (work as the demo does; ticked and greyed in the demo); *Présélectionner les fichiers à ouvrir* (ask for the file type when opening); *Informations à l'ouverture du projet PIS* (show the information box on opening a project); and which view a project opens in (plan, long profile or cross-section). Settings are kept in `Pistew.ini`, `Pistdev.dat` (superelevation tables) and `Pistedit.dat` in the user's application data folder, `Piste 5`.

## How a project fits together

1. **Plan axis** (module *Conception plane*, file `.dap`): points, lines, curves, then the axis.
2. **Tabulation** from the plan module: creates the project file `.pis` with one cross-section at each chosen station (*abscisse*).
3. **Terrain** (from the cross-section module): filled into each section from a cloud of XYZ points, from a triangulated model or from surveyed sections.
4. **Longitudinal profile** (module *Conception longitudinale*, file `.dpl`): the road levels, then written into the `.pis`.
5. **Typical sections** (file `.typ`).
6. **Superelevation** (*dévers*), then **project sections** (*profils projet*), in the cross-section module.
7. **Outputs**: tables, setting out, drawings, DXF and other exports.

### Files

| Extension | What it holds | Kind |
|---|---|---|
| `.dap` / `.dpl` | plan / long-profile design data | binary |
| `.Hap` / `.Hpl` | history: the successful commands, with date. **Only those of the last session: opening the file again starts the history afresh**, so copy it first if you need it | text |
| `.Eap` / `.Epl` | chain of commands used for automatic recalculation | 60-byte fixed records |
| `.PIS` | the project: cross-sections (position, terrain, project lines, superelevation) | binary |
| `.APL`, `.PEL` | plan axis and long-profile elements of the project | binary, same base name as the `.PIS` |
| `.PTG`, `.PLG`, `.PER` | geological sections, geological long profile, sight distances | |
| `.DVT` | superelevation change points: station, left %, right % | text |
| `.PRO` | construction zones for the project sections | text |
| `.IMP`, `.DES` | setting-out options; drawing options | binary |
| `.TYP` | typical sections; several projects can share one | binary |
| `.SEM` | terrain points | binary |
| `.BTN` | backup of terrain by sections | |
| `.SEG` | terrain model of the TPL module, also used as a background plan | |
| `.TRF` | transfer file of project results | text |

 Files of version 4.10 open directly; older `.DAP`, `.DPL`, `.PIS` and `.TYP` files are converted after you confirm and can then no longer be used by the old version.

## The screen

The start window has only *Fichier*, *Affichage*, *Outils* and *?*. Opening a file starts the matching module with its own menus.

- **Plan and longitudinal modules:** menu bar, toolbar, the graphic window, a text window with messages, and a **command line** at the bottom. On the right are four buttons: *Eléments* (create), *Modification*, *Calcul*, *Outils*. Click in the command line before typing. The status bar shows the current folder and background plan; the longitudinal module also shows *Fonctionnement en MODE AUTOMATIQUE*, the scale ratio (*Es/Ez*) and the pointer's station and level (*S=*, *Z=*).
- **Cross-section module:** one section at a time; right-hand buttons *Profil*, *Interroger*, *Editer*; the status bar gives the section number, station (*S*), left and right superelevation, reference level (*ZC*), the active line (*Ligne active*) and scale ratio.
- **Result windows** (tables) have *Copier*, *Imprimer*, *Aperçu*, *Sauvegarder* and *Ok*. *Sauvegarder* writes the table to a file: `.txt` (tab-separated), `.csv`, `.prn` (figures only) or `.html`.

**Keys and mouse.** F1 help; F2 (plan and long profile) switches between graphics, text window or both; Enter = *Ok*, Esc = *Annuler*; Tab and arrows move between fields; F3 to F10 press particular dialog buttons. Right-click in the graphics for the context menu: *Interroger*, *Panoramique* (pan), *Précédent* (previous view), *Avant*/*Arrière* (zoom in/out), *Fenêtre* (window), *Limites* (extents), *Tout* (all), *Etirer/Allonger* (stretch the scales), *Calques* (layers).

## A first project, from terrain points to a cross-section

A short road with one left-hand bend. Choose *Gisement* and *Grade* on first start, and put all files in one folder of your own.

### 1. Make a terrain file

In a text editor, make `terrain.xyz`: one point per line, **X Y Z** separated by spaces. Every value needs a decimal point; whole numbers (such as point numbers) and words on the line are ignored. These 24 points describe a plane sloping gently up to the north-east:

```
-50. -80. 97.9
-50. 40. 100.3
-50. 160. 102.7
-50. 240. 104.3
50. -80. 98.9
50. 40. 101.3
50. 160. 103.7
50. 240. 105.3
150. -80. 99.9
150. 40. 102.3
150. 160. 104.7
150. 240. 106.3
250. -80. 100.9
250. 40. 103.3
250. 160. 105.7
250. 240. 107.3
350. -80. 101.9
350. 40. 104.3
350. 160. 106.7
350. 240. 108.3
420. -80. 102.6
420. 40. 105.0
420. 160. 107.4
420. 240. 109.0
```

### 2. The plan axis

*Fichier > Nouveau* (Ctrl-N) *> Conception Plane*, name it `road`, confirm. Click in the command line and type, pressing Enter after each line:

```
POI P1 0 0
POI P2 200 0
POI P3 350 150
DRO D1 P1 P2
DRO D2 P2 P3
DIS R1 100
DIS L1 40
LIA C1 D1 D2 LONG L1 R1 LONG L1
AXE A1 P1 D1 C1 D2 P3 FIN
```

This makes three points, two straights (*droites*), a radius and a length, then a link (*liaison*) of a 40 m clothoid, a 100 m arc and a 40 m clothoid, and finally the axis. A positive radius turns anticlockwise (a left bend here), a negative one clockwise. A table of the axis appears with stations, coordinates and the total length (*Longueur de l'axe*, 407.331 here).

### 3. Create the project (tabulation)

```
ZON A1 0 50
TAB A1 PIS
```

`ZON` sets a section every 50 m from station 0. `TAB ... PIS` opens a file box: type `road` and confirm that it should be created. Keep 1 as the number of the first section and type a title (*Titre de l'étude*; it is filled in with the file's full path), then answer *Oui* to *Voulez-vous un profil à chaque point de tangence* (a section at each tangent point too). You get 14 sections. Close the plan with *Fichier > Fermer*.

### 4. Put the terrain into the sections

1. *Fichier > Importer > Semis de points*. Choose `terrain.xyz`, then name the new terrain file `terrain` (`.SEM`). A report says how many points were stored.
2. *Fichier > Ouvrir* (Ctrl-O) *> Conception Transversale*, open `road.PIS`, and press *Ok* on the information box.
3. *Calcul > Terrain*. In the window *Edition des profils terrain*, choose *Outils > Interpoler > Semis Piste* and pick `terrain.SEM`.
4. In the options box leave the stations as offered, set *Distance de recherche* (search distance; it is proposed from your data) to 200, keep 50 m left and right and 40 points per section, and confirm. The report lists every section, here with 3 to 6 ground points each, and ends *Interpolation terminée*. Close the terrain window.

### 5. The longitudinal profile

*Fichier > Nouveau > Conception Longitudinale*, name it `road`. Points are now **station and level**:

```
POI P1 0 102
POI P2 200 106
POI P3 420 105
DRO D1 P1 P2
DRO D2 P2 P3
DIS R1 -3000
PAR PA1 D1 D2 R1
AXE P1 D1 PA1 D2 P3 FIN
TAB
```

`PAR` rounds the change of slope with a vertical curve (negative radius = crest, positive = sag). The profile must start no later than the first section and end beyond the last. `TAB` alone writes the levels into an existing project: pick `road.PIS`. Close the module.

### 6. A typical cross-section

*Fichier > Nouveau > Profils Type*, name the file `types`. In *Gestion du fichier* type the name `T1`, press *Créer* and choose *Nouveau*. A typical section describes **one half** of the road, from the axis outwards. Fill in:

| Button | Enter |
|---|---|
| *Plate-forme* (formation) | *Chaussée* (carriageway) L = 3.5; first *Accotement* (shoulder) row L = 1.5, P = -4 (% slope) |
| *Déblai* (cut) | first row L = 10, P = 66 |
| *Remblai* (fill) | first row L = 10, P = -66 |
| *Assise* (subgrade line) | E = 0.5 (depth) under the carriageway |

The drawing updates after each *Ok*; Enter switches it between cut and fill. Press *Fermer*, answer *Oui* to *Voulez-vous sauvegarder les modifications?*, then close *Gestion du fichier* with *Fermer* too.

### 7. Superelevation

Open `road.PIS` again, then *Calcul > Dévers*. In the window that opens: *Calculer > Recherche auto.*, pick the table for *R80*, two lanes (*2 voies*), If asked, choose *Longueur de clothoïde* (spread the change over the whole clothoid). Eight change points appear: 2.5 % on the straights, 7 % on the 100 m curve. Save them with the disk button (a `.DVT` file), then run *Calculer > Calculer* to store a value for every section, and close.

### 8. Build the sections

*Calcul > Projet*, choose `types.typ`. In *Construction des profils*, leave *Lignes à construire* at 4 and type one zone:

```
0. T1 420.
```

meaning "from station 0 to station 420, use T1 on both sides". Leave the line with Tab, not Enter (Enter presses *Ok* and closes the box). Press *Calculer tout*. The zone should report *0 erreur(s)*. A note *calculé avec solution de secours* (fallback used), for example *Talus tronqué* (side slope cut short), appears on every section here; the slopes still meet the ground, well before the 10 m you typed. Press *Ok* in the report and in the box.

You now see the road in cross-section: terrain, finished surface and subgrade. Page Up and Page Down move between sections. *Affichage > Tracé en plan* and *Profil en long* show the same project from above and from the side. At station 200 the status bar shows 7.00 % on both sides: the road is banked into the bend. Everything is already in the files; quit with *Fichier > Quitter* and answer *Oui*.

To check it again later: open `road.PIS`; the information box should show 5 plan elements, 3 long-profile elements, 14 sections each for tabulation, terrain and project, and 7 superelevation zones. *Analyse* lists each section with a cross under *Terr.*, *Proj.*, *Ass.*

## Plan module (Conception plane, `.dap`)

### Commands

Type `OPERATOR name operands`. Names have 1 to 6 characters; an element name must not start with a digit, `=`, `.` or `,` nor contain `? + - * / ^ ( ) @ "`. Lines take at most 80 characters. A numeric value can be a formula beginning with `=`, with `+ - * / ^`, `SIN ASIN COS ACOS TAN ATAN SQRT`, and `X(P1)`, `Y(P1)`, for example `POI P2 123.7 =Y(P1)+.2`.

| Operator | Makes or does | Examples |
|---|---|---|
| `POI` | point | `POI P1 100 200`; `POI P1 D1 D2` (intersection of two lines); also from an intersection or distance result, a circle's centre, distance and angle from a point, station and offset on a link or axis, midpoint of two points |
| `GIS` | bearing or angle | `GIS G1 23.333`; from lines, three points, or a deviation |
| `DIS` | distance, radius or length (signed) | `DIS R1 250`; `DIS PAR1 R1 RACA PARA` (clothoid parameter from a transition table); from points and elements. A distance `NUL` = 0 always exists |
| `RAC` | transition table (clothoid length against radius), taken from a superelevation table | `RAC RACA` |
| `DRO` | straight line, oriented | `DRO D1 P1 P2`; `DRO D1 P1 G1` (point and bearing); tangent to circles, parallel, perpendicular |
| `CER` | circle; positive radius anticlockwise, negative clockwise | `CER C1 PC1 R1` (centre, radius); `CER C1 D1 P2 R1` (tangent to line, through point); tangent to two or three elements, parallel |
| `LIA` | link with clothoids | `LIA L1 D1 D2 LONG L60 R1 LONG L60` (clothoid, circle, clothoid between lines); `LIA CL C2 D1` (clothoid circle to line); `LIA OVE1 C1 C2 COVE` (egg curve); `LIA CC C1 C2 A1 R12 A2` (C curve); `LIA S C1 C2 SSYM` (symmetrical S curve) |
| `AXE` | axis: the chain of tangent elements | `AXE A1 P1 D1 L1 D2 P3 FIN`. `AXE A1` alone opens a dialog; `AUTO` instead of `FIN` follows tangent elements by itself; a long definition goes on several `AXE` lines; points can form cubic sections; `AXE AXEP PIS` recovers a project's axis |
| `ZON` | tabulation zone: from station, every so far | `ZON A1 0 50` (up to 32 zones per axis) |
| `PRO` | sections at given stations or opposite points | `PRO A1 58.36 P2 128.475` |
| `TAB` | tabulate | `TAB A1 LOC` (listing only); `TAB A1 PIS` (create or re-initialise a project); `TAB A1` (update the positions in an existing project and keep its contents) |
| `ORI` | station of the axis origin | `ORI A1 -5682.25` |
| `INT` | table of intersections of two elements | `INT D1 D2`; get one as a point with `POI` |
| `DPA` | offset between this axis and each project section; with `PIS`, stored in the project | `DPA AXED PIS` |
| `SOM` | setting-out table of a circle from its two tangents | `SOM D1 C12 D2` |
| `EFE` | erase | `EFE P1`; `EFE ZON A1`; `EFE PRO A1 500 582.6`. In automatic mode only an element nothing depends on |
| `INV` | reverse direction (or sign) | `INV NEW OLD` |
| `REN` | rename | `REN P10 P100` |
| `IMP` | list elements in a result window | `IMP DRO`, `IMP P*1?`, `IMP PIS` |
| `LIR` | run a command file (`.CAP`, plain text; a renamed `.Hap` works); `LIR POI PA1 text` lines in it ask the user for a value | `LIR AXERN89.CAP` |
| `LIS` | list past commands | `LIS`, `LIS 15`, `LIS TOT` |
| `HIS` | pick and re-run a past command | |
| `DEP` | show what depends on an element | `DEP P1` |
| `REM` | comment in the history | |
| `MAN`, `FIN`, `?` | manual recalculation; leave the module; file information | |

Adding `PRN` or `FIC` after `IMP`, `DEP`, `DPA`, `TAB`, `LIS` or `SOM` sends the result to a result window. A wrong name gives messages such as *E004 : Un des labels objets n'existe pas ou nom invalide*.

### Menus

| Menu | Items |
|---|---|
| *Fichier* (file) | *Nouveau*, *Ouvrir*, *Fermer*, *Fond de plan* (background plan), *Propriétés*, recent files, *Quitter* |
| *Edition* | (nothing drops down in the demo's plan module) |
| *Affichage* (view) | *Barres d'outils* (toolbars), *Graduer*, *Panoramique*, *Zoom*, *Calques* (layers), *RAZ Console* (clear the text window) |
| *Eléments* | *Point*, *Gisement*, *Distance*, *Table de raccordement*, *Droite*, *Cercle*, *Liaison*, *Axe* (greyed until the needed points exist) |
| *Modification* | *Effacer* (erase), *Inverser* (reverse), *Renommer*, *Modifier origine d'un axe* |
| *Interrogation* (query) | *Point*, *Gisement*, *Distance*, *Table de raccordement*, *Droite*, *Cercle*, *Liaison*, *Axe*, *Intersection*, *Point terrain*, *Cote terrain* (ground level), *Courbe de niveau* (contour), *Distance Point Elément* |
| *Calcul* | *Recalcul Auto* (ticked: changing an element recalculates what depends on it), *Intersection*, *Profils*, *Tabulation*, *Déport d'axe*, *Implantation d'un cercle* |
| *Outils* (tools) | *Historique des commandes*, *Liste des commandes*, *Lire un fichier de commandes*, *Commentaires*, *Dépendances*, *Impression d'éléments*, *Configuration des Editions / Traceurs / plumes*, *Options* |

**Demo limits**<a id="demo-limits"></a>, demo / full:

| Plan module | | Elsewhere | |
|---|---|---|---|
| points | 64 / 512 | long-profile points | 64 / 512 |
| distances, bearings | 32 / 256 | long-profile axis elements | 34 / 273 |
| transition tables | 4 / 32 | sections in a project | 50 / 9999 |
| lines, circles, links | 32 / 256 | TPL terrain points | 1000 / 65000 |
| axes (elements each) | 4 (15) / 32 (122) | | |

## Longitudinal profile module (`.dpl`)

Positions are station (*S*) and level (*Z*). Slopes are percentages, positive going up.

| Command | Makes | Forms |
|---|---|---|
| `POI` | point | `POI P1 0 104`; intersection of two lines, a parabola's summit, station on an element; names starting `$` are drawn differently |
| `DIS` | value, used for radii | `DIS R1 -3000` |
| `PEN` | slope | a value, or a line's slope |
| `DRO` | line | `DRO D1 P1 P2`; through a point or tangent to a parabola with a given slope |
| `PAR` | parabola (vertical curve); positive radius sag, negative crest | `PAR PA1 D1 D2 R1`; `PAR PA1 P1 R1` (summit and radius) |
| `AXE` | the profile | `AXE P1 D1 PA1 D2 P3 FIN`. `AXE` alone edits the stored main axis in a dialog; an `AXE` typed with its elements is a provisional one, for trying a variant |
| `TAB` | levels into a project | `TAB` updates levels only; `TAB PIS` creates or re-initialises a project from the profile; `TAB LOC` lists only |
| `DPA` | vertical offset between this profile and a project's levels (`DPA PIS` stores it) | |
| `CUB` | radius and tolerance limits for cubic fitting | `CUB -5000 5000 -1 1` |
| `ABS` | stations where the profile reaches a level | `ABS 110`, `ABS 110 2345 5457.41` |

The `TAB` entry in the menu puts `TAB` on the command line and offers buttons *<RC> Compléter*, *Création PIS* and *Locale*.

Menus: *Affichage* (*Barres d'outils*, *Graduer*, *Plan comparaison* = datum level, *Panoramique*, *Zoom*, *Calques*, *RAZ Console*); *Eléments* (*Point*, *Distance*, *Pente %*, *Droite*, *Parabole*, *Axe*); *Modification* (*Effacer*, *Inverser*, *Renommer*, *Modifier origine*); *Interrogation* (the same elements, *Profil Terrain*, *Dist. 2 Points*); *Calcul* (*Recalcul Auto*, *Profils*, *Tabulation*: *Locale*, *Avec création de profils*, *Avec mise à jour*; *Déport d'axe*, *Param. cubique*, *Volumes*, *Abscisses à une cote donnée*); *Outils* as in the plan module.

 *Calcul > Volumes* gives a quick estimate of cut, fill and topsoil while you design the profile: first describe a schematic section (*Profil type*: structure depth, left and right width, fill and cut slopes, stripping depth), then *Calcul*. If superelevation is already in the project, stretches where the real slope of the carriageway is under 5 ‰ are marked red along the bottom of the graphics.

## Terrain (*Calcul > Terrain* in the cross-section module)

*Edition des profils terrain* shows one section as a table: offset (*ST*, negative to the left), level (*ZT*) and *C* (existing carriageway), with a command line. Buttons *Valider*, *Annuler*, *Fermer*. A section has at most 40 points. The editor can open on the last section, not the one on screen, so check *Profil N°* before typing. A single typed point (`-10 100`) is saved as three, extended at the same level to -50 and +50. Type `st zt` or `st zt C` to add or change a point; double-click enters a value, Ctrl+Del erases a point, Ctrl+Space marks existing carriageway.

| Menu | Items |
|---|---|
| *Fichier* | *Nouveau*, *Ouvrir*, *Fermer*, *Enregistrer*, *Sauver* (back up the terrain), *Restaurer*, *Importer*, recent files, *Quitter* |
| *Affichage* | *Barres d'outils*, *Graduer*, *Plan comparaison*, *Panoramique*, *Zoom*, *Mode graphique* (F5) |
| *Modification* | *Point*, *Segment*, *Supprimer le point*, *RAZ du profil* (clear the section), *Dupliquer*, *Chaussée existante* |
| *Interrogation* | *Point*, *Distance*, *Surface* |
| *Outils* | *Interpoler* (*Semis Piste*, *Entre profils*, *Semis TPL*), *Prolonger* (extend), *Terre végétale* (topsoil), *Digitaliser*, configurations, *Options* |

 Because the terrain lives in the `.pis`, a new tabulation loses it. After hand editing, back it up with *Sauver*: *en XYZ* (a `.SEM` point file) or *par profils* (`.BTN`, which also keeps existing-carriageway segments). *Restaurer* rebuilds sections from either, or from a TPL file.

**Terrain import formats.**
- *Semis XYZ*: `X Y Z` per line, as in the walkthrough.
- *Profils*: a block per section, first line `n`, `n s.`, `n x. y.`, `n x. y. zp.`, `n s. x. y. zp.` or `n s. x. y. g. zp.` (number, station, coordinates, bearing, project level), then pairs `offset level`, offsets negative to the left, with a `C` between two pairs for existing carriageway:

```
1 0.
-100. 234.23 -50. 233.00 -10. 232.56 C
0. 232.23 50. 233.45
```

- Also a geological profile file and IGN point data (*Semis IGN*).

## Typical cross-sections (`.typ`)

*Gestion du fichier* lists the sections in the file: *Créer*, *Modifier*, *Effacer* (delete), *Fermer*. A new one can be *Nouveau* (empty), *Copié* (a copy) or *Interpolé* (between two others at a given station). Names are 1 to 6 characters, not starting with a digit.

| Editor button | Contents |
|---|---|
| *Plate-forme* | Superelevation rotation point *S*, *H*, and *IJ* (how the two halves meet: *Jointif* or *Disjoint*); *Chaussée* width *L* and position *D*; central reservation (*Terre-plein central*); four shoulder (*Accotement*) rows. Each row: *H* (vertical step before it), *L* width, *P* slope %, *E* minimum depth of the structure line, *IP* slope rule (*Constante*, *Dévers* = same as the superelevation, *Diff.* rules) |
| *Déblai* | cut: 12 rows *H L P E* |
| *Remblai* | fill: 8 rows, plus the ditch at the foot (*Fossé de pied de remblai*) |
| *Assise* | subgrade: depth *E* under the carriageway, and segments under the shoulder and central reservation |
| *Forme*, *Base* | two further structure layers; *Forme* becomes available once *Assise* is defined |
| *Récup. Chaussée* | reuse of an existing pavement: overlay thickness, planing depth and width limits |
| *Dévers* | the superelevation used to draw the section here |
| *Imprimer* | list the section's values (crashed the program here; see [Read this first](#read-this-first)) |
| *Dessiner* | draw the section: sheet size, margins, which slopes and lines, pens |
| *Fermer* | close; asks whether to save |

## Superelevation (*Calcul > Dévers*)

The window lists change points (*points de changement de dévers*): station, left and right cross slope. On a straight with a crowned road they read 2.50 and -2.50; in a fully banked curve both sides have the same sign and value. Type `s dg [dd]` to add one, for example `120. 2.5 -2.5` (leave out `dd` if equal); Ctrl+Del erases.

Menus: *Fichier* (*Sauver*, *Restaurer* the `.DVT` file), *Modification* (*Supprimer*, *RAZ* = clear all, *Dévers unique* = one value everywhere), *Calculer*:

- *Recherche semi-automatique*: you give the slope on straights and the smallest radius that stays unbanked.
- *Recherche auto.*: from a table. Tables offered: *ICTAAL L1, L2, L2RD, BRD, CLOLON* (motorways; *CLOLON* is only for clothoid lengths), *R60* and *R80* with 2, 3 or 2x2 lanes, *T80*, *T100*, *Relief difficile* (hilly terrain). If the clothoids are longer than needed it asks *Longueur de clothoïde* or *Longueur minimum*.
- *Calculer*: store a value for each section from the change points.
- *Vérifier*: find transitions that are too short; *Ajuster*: lengthen them. These need left and right equal in size.

## Project cross-sections (*Calcul > Projet*)

*Construction des profils* holds up to 400 zones, saved in the `.PRO` file. *Lignes à construire*: 1 *Projet* only, 2 plus *Assise*, 3 plus *Forme*, 4 plus *Base*.

Zone syntax: `n PG [PD]` builds one section (`s. PG [PD]` the one nearest station `s`); `nd PDG [PDD] nf [PFG [PFD]]`, or with stations `sd. ... sf. ...`, builds a range. Give a different right-hand type after the left one, and end types if they differ from the start: values are then interpolated along the zone. Prefer stations, since section numbers change when you re-tabulate.

Buttons: *Calculer la zone* (F2), *Calculer tout* (F3), *Optimisation* (F4: adjust the longitudinal profile to spare an existing pavement), *Visu. interactive* (F5), *Profils type* (F6), *Sauver* (F8), *Imprimer* (F9), *Insérer*, *Effacer*, *Ok* (F10, keep and close), *Annuler*.

Messages: *calculé avec solution de secours* with *Segment vertical*, *Pente ajustée*, *Longueur ajustée* or *Talus tronqué* (vertical segment, slope adjusted, length adjusted, slope cut short). *Talus tronqué* also appears in the walkthrough above although the slopes meet the ground properly, well before the 10 m typed. Errors leave a section out of the quantities: *Profils type incompatibles*, *Terrain naturel insuffisant* (ground data not wide enough), *Plus de 40 points*, *Demi-profils sécants*, *Construction impossible*.

## Cross-section module: looking, editing, other calculations

| Menu | Items |
|---|---|
| *Fichier* | *Nouveau*, *Ouvrir*, *Fermer*, *Fond de plan*, *Propriétés*, *Exporter*, recent files, *Quitter* |
| *Edition* | *Couper*, *Copier*, *Coller*, *Supprimer*, *Sélectionner tout*, *Précédent* (Page Up), *Suivant* (Page Down), *Défilement* (scroll through), *Aller à* (go to) |
| *Affichage* | *Tracé en plan* (plan view), *Profil en long*, *Profils en travers*, *Perspectives*, *Barres d'outils*, *Graduer*, *Plan comparaison*, *Début*, *Panoramique*, *Zoom*, *Disposition des perspectives*, *Calques* |
| *Modification* | *Point*, *Segment*, *Fossé Gauche*, *Fossé Droit*, *Ligne active*, *Groupe actif*, *Profils* |
| *Interrogation* | *Graphique*, *Point*, *Point Terrain*, *Cote Terrain*, *Distance*, *Distance Point Axe*, *Surface* (area), *Renf. min/max* (overlay thickness), *Profil*, *Courbe de niveau*, *Couche géologique*, *Fossé Gauche*, *Fossé Droit* |
| *Calcul* | *Terrain*, *Dévers*, *Projet*, *Perspectives* |
| *Sorties* (outputs) | *Edition*, *Implantation*, *Dessin* |
| *Outils* | configuration of listings, plotters and pens; *Options* |

**Editing a section.** *Modification* works on the active line (or, with *Groupe actif*, that line and all below it): create, move or erase points; change or shift segments by typing a length or picking a line to meet; add or change ditches. A valid section has all project lines ending together on the ground and not crossing. A section edited by hand and saved is marked protected and is not recalculated without your permission. *Modification > Profils* changes, over a range: neutralise (leave out of quantities), protect, left and right superelevation, ground and project level, plan and level offsets.

**Perspectives and sight distance.** *Calcul > Perspectives*: start and end station (reverse them for the other direction), interval, distance of the driver from the central edge, eye height, obstacle height (0 road marking, 0.15 or 0.35 obstacle, 1 vehicle), depth, side of the road driven on. Up to 999 views, kept in `.PER`.

**Other project tools,** in the start window's *Outils* menu: *Gestion profils* inserts or deletes a section (never the first or last); *Inverser* reverses the direction of a project (axis and profile must then be redefined); *Projet > Terrain* turns a project line into the ground line, destroying the old ground, so work on a copy; *Table de dévers* (*Nouvelle*, *Copier*, *Modifier*, *Effacer*) manages superelevation tables; *Digitalisation* records points, an axis by sections or a geological profile from a digitising tablet; *Configuration des éditions / traceurs / plumes* and *Options*.

## Outputs

### Tables (*Sorties > Edition*)

*Imprimer* lists the tables: *Axe en plan*, *Profil en long*, *Profils terrain naturel*, *Profils projet*, *Perspectives*, *Ligne déportée* (offset line), *Tabulation*, *Volumes terrassement* (earthwork), *Volumes chaussée* (pavement), *Surfaces*, *Sections*, *Cubatures géologiques*, *Sections géologiques*, *Emprises* (land take). Buttons *Tout*, *Par défaut*, *Désélectionner*. *Editer* opens *Options d'impression*: station range, extra widths for pavement and land take, angle convention, quantity method (*GULDEN*, which allows for curvature, or linear), and the offset line's definition; then *Aperçu*, *Imprimer* or *Exporter* (one table at a time, as `.txt`, `.csv`, `.prn` or `.html`). Under Wine without a printer, *Aperçu* and *Exporter* crashed the program.

*Composer* edits your own quantity tables, up to 20 quantities each.

### Setting out (*Sorties > Implantation*)

All three show a listing that *Sauvegarder* writes to a file. Options common to them: first and last section, *Point d'axe décalé* (use the offset axis), and *Points sur le profil*: *Aucun* (axis only), *Emprise* (toe or top of slopes, plus an extra width) or a fixed distance.

- *Polygonale* (from a traverse): press *Pôles* to enter stations with *Créer*, or *Lire* a text file with one station per line, such as `B1 200.0 250.0` (name optional). *Ok* stays grey until there are stations. Gives distance and bearing from each pair; *Référence des gisements*: *Second pôle* or north.
- *Points en Avant* (from points already set out on the axis): also *Distance de visibilité* (200) and *Pas d'avancement* (sections between set-ups). Gives distance and bearing from each pair of axis points.
- *Tangentes*: for each tangent of the axis, distances along it and offsets (*DISTANCE, DX, DY*); needs only an optical square and chain. *Distance maximale à l'axe* defaults to 10.

The options are remembered in a `.IMP` file.

### Drawings (*Sorties > Dessin*)

*Tracé en Plan*, *Profil en Long*, *Profils en Travers*, *Perspectives* (greyed until calculated) and *Tracé combiné* (combined). Each has a box of options that are saved in `.DES`. Scales are given as denominators (1000 means 1:1000).

For the long profile: choose sections, horizontal and level scales, sheet size and plotter; *Dessiner* stays grey until you press *Pag. auto* (lay out the sheets automatically; it shows the datum levels for you to accept). The preview shows one sheet at a time, footed *LICENCE LIMITEE* in the demo. Frame and title sheet, grid and ticks, pens per line, comments and limit arrows can be set.

The plotters present at first are `dxf_ascii` and `dxf_binaire`. With `dxf_ascii` the demo showed only a preview, with its print button greyed, and left no DXF file; to get geometry out use *Exporter > Fichier DXF* instead. *Configuration des Traceurs > Ajouter* can add PostScript file, HP-GL/2 or PostScript port, and Windows printer drivers.

## Importing and exporting

**Import** (start window, *Fichier > Importer*): *Semis de points* (XYZ into `.SEM`, works as in the walkthrough), and,, *Fichier TRF* (results only, into a new or empty project), *Tabulations* (creates or overwrites a project from a text file laid out like the terrain *Profils* format above, sections in increasing order) and *Semis IGN*.

**Export** (*Fichier > Exporter*, from the start window or the cross-section module):

| Item | Result |
|---|---|
| *Fichier DXF* | A box: first and last section, line resolution, spacing of slope symbols, text height, line type, ASCII or binary, 2D or 3D (3D greyed in the demo), layers by entity. Needs project sections. The ASCII file holds only `POLYLINE` and `TEXT` entities, on layers such as `AXE_EN_PLAN`, `PROFILS`, `CHAUSSEE_INT`, `CHAUSSEE_EXT`, `PLATE-FORME`, `ASSIETTE`, `FOSSES`, `FONDS_DE_FOSSE`, `TALUS` |
| *Fichier TRF* | fixed-column text of the whole result; choose *Version 3* or *Version 4* (record layouts are in the help) |
| *Profils Terrain* | per section a header `n X Y ZP`, then `offset level` pairs, three to a line |
| *Points Terrain* | `id X Y Z`, where id = section × 100 + rank, and `A` marks the axis point |

## TPL: terrain model and background plan (`.seg`)

*Fichier > Nouveau* or *Ouvrir* a TPL file from the start window. Read a point cloud, triangulate it, then use it.

- *Fichier*: *Nouveau*, *Ouvrir*, *Fermer*, *Lire* (`.XYZ`, `.DXF`, `.PIS`, `.SEM`, with filters on area and level and a choice for double points; up to 65000 points), *Ecrire* (`.DXF` with points, lines, triangles and contours, or `.XYZ`), *Projet Piste*, *Propriétés* (limits, area, volume, level histogram), *Quitter*.
- *Affichage*: toolbar, *Graduer*, pan, zooms, *Calques*.
- *Modification*: before triangulating, add or erase break lines (Esc ends a line) and change a point's level; afterwards, turn segments into break lines or back, edit triangles, assign surface types.
- *Interrogation*: point, level anywhere, contour, distance, triangle, segment, project section.
- *Calcul*: *Trianguler* (break lines are respected; Esc interrupts and it can resume), *Interpoler* (fill a project's ground sections), *Courbes de niveau* (contours at a given interval; 0 removes them), *Points haut et bas* (high and low points), *RAZ Triangles*.

An open `.seg` can be shown behind the plan design and project plan (*Fichier > Fond de plan > Ouvrir, Fermer, Info*).

## Help in the program

F1 or *? > Aide* opens `Piste.chm`; *? > A propos* gives the version. The install folder also holds the reference manual `Piste5.pdf` and an example project, `Exemple\DemoLim.*`.
