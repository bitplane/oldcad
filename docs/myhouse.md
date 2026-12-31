# Using myHouse 9 (Windows, 2008), French demo

[![A house for a teacher](pictures/myhouse.png)](https://youtu.be/sJTnGFYGoWw)

myHouse is a home-design program by DesignSoft S.A.R.L. (Copyright 1994-2008): you draw a floor plan with walls, doors and windows, add storeys, roofs, stairs, terrain and furniture, and look at the house in 3D. This guide is about the French demo, `mHFrDemo-11.exe` (version 9.0, despite the "11" in the file name). Menus are in French, with a few items left in English. Names are given here exactly as the screen shows them, spelling slips included, with the English meaning.

There's a [film of drawing a house for a teacher](https://youtu.be/sJTnGFYGoWw) in it.

## What the demo refuses

| you try | what happens |
|---|---|
| Fichier > Enregistrer (Save) | greyed on a new project |
| Fichier > Enregistrer sous... (Save as) | box "Avertissement": **"Version démo!"**; no file is written |
| Fichier > Exporter... (Export) | the same **"Version démo!"** |
| 3D > Créer film..., button "Démarrer" (make a film) | box "Information": **"La sauvegarde des fichiers n'est pas possible dans ce version."** (sic) |
| Fichier > Imprimer..., Paramètres imprimante..., Aperçu d'impression... (print, printer setup, preview) | greyed (seen under Wine with no printer set up) |

So **you cannot keep a plan**: **Fichier > Quitter** and Alt+F4 close the program at once, without asking whether to save. The one file of your own work that the demo does write is the bill of materials, an Excel table (see [Files](#files)). It can open `.myh` projects and import drawings. It is also time-limited: at start it says "Welcome to this trialware edition of myHouse. This version is timed to run for 30 days, after which time it will expire." No key is asked for.

## Running it today (Wine)

The demo installs with its InstallShield setup and runs in Wine (Wine 11 on Linux). Use a 32-bit-capable prefix of its own. The program is `C:\Program Files (x86)\DesignSoft\myHouse v9 Demo\myhouse.exe`.

**For the 3D view** (without this it stays black or white) set the registry string `UseEGL` = `N` under `HKEY_CURRENT_USER\Software\Wine\X11 Driver`, on a display with OpenGL (GLX), and restart the program:

    wine reg add "HKCU\Software\Wine\X11 Driver" /v UseEGL /d N /f

If clicks or drags are ignored, set the registry string `GrabPointer` = `N` under `HKEY_CURRENT_USER\Software\Wine\X11 Driver`.

## First start

1. The trial notice (in English) shows "30 days left" and two buttons, **Buy now** and **Continue**. Click **Continue**.
2. The first time only, two questions about the data folder follow: answer **OK** and **Yes**.
3. A start box offers **Nouveau projet.** (new project), **Ouvrir le projet dernier.** (open a recent project, with a list and the tick "Montrer le chemin complet", show the full path), **Ouvrir projet.** (open a project), **Quitter** (quit) and **?**.

The program keeps your working folder under `Documents\DesignSoft\myHouse Demo\9.00\`; its `PROJECT` folder holds sample houses (`HOUSE1.MYH` to `HOUSE7.MYH`, `INSIDE.MYH`, `LAMP.MYH`, `STAIR1.MYH` to `STAIR3.MYH`). `HOUSE1.MYH` (two floors and a garden) is a good one to look around in.

## The screen

- **Title:** `Projet: <file> - [<storey>]`.
- **Menu bar:** Fichier (File), Edition (Edit), Conception (Design: everything you can put in a plan), Affichage (View), Options, 3D, Outils (Tools), Fenêtre (Window), Aide.
- **First tool bar:** new, open, save, print, preview, undo, redo, cut, copy, paste, mirror, rotate, resize, storeys, layers, storey layers, the zoom buttons, and the three companion programs (modeller, terrain, stairs).
- **Second tool bar (the drawing tools):** select, wall, column, window, door, slab, roof, stairs, symbols, railing, dimension, pencil (drawing primitives).
- **Third tool bar:** outside 3D view, inside 3D view, film. Below it, **?** is help.
- **Left edge:** a second tool bar that changes with the current tool. With something selected it shows the select arrow and a four-arrow button, **Mode de clavier** (keyboard mode).
- **Bottom:** one tab per storey (`NIVEAU-0` at first) with **+** beside them; a box with the storey height (300.00); the coordinate line `dx: dy: a: d:` (offsets, angle, distance) with `[cm] [45.00°]` (units and rotation step); and the **prompt line**, which says what the program is waiting for. Read it.
- A small yellow tip follows the cursor with dx, dy, a and d.
- A floating palette **Bibliothèque de symboles** (symbol library) stands at the right.

Lengths are in centimetres; dimensions and areas are written in m and m².

## How to work

- **Pick a tool, then click.** Most things take two clicks (start and end, or two opposite corners); you do not need to hold the button. The tool stays active for the next one. **Esc**, or right-click > **Annuler** (cancel), ends it.
- **Typing exact values:** while placing, press **x** or **y**: a box opens for the coordinates; type them and press Enter. The prompts also list **a** (angle) and **d** (distance). The arrow keys move the point in steps (Shift for larger steps); **F3** changes the step (for rotation, between 45° and 5°); numeric **+** and **-** turn a symbol or column; **F4** puts the coordinate origin at the cursor; **F5** switches between an absolute origin (lower left of the drawing area) and a relative one (the first point of each new element).
- **Select:** the arrow button, then click an object; it turns cyan. **Ctrl+A** selects all. **Del** deletes **without asking**. **Alt+Backspace** undoes, **Shift+Alt+Backspace** redoes.
- **Right-click menu** on a selection: Annuler (cancel), Sélectionner suivant (select next), Éléments éligibles ▸ (which kinds can be selected), Désélectionner (deselect), Mettre à l'avant (bring to front), Mettre à l'arriere (send to back), Copier, Couper (cut), Coller (paste), Supprimer (delete), Propriétés... (properties).
- **Properties:** right-click > Propriétés..., or double-click the object. For a wall the box **Réglages de mur** has tabs Géométrie and Visualisation; Géométrie has Epaisseur (thickness, 11.50), Hauteur 1 (height, 299.00), Translation verticale 1 (raise, 0.00), Hauteur 2 and Translation verticale 2 (greyed for an ordinary wall), three pictured wall kinds, and OK, Annuler, Aide, Par défaut (back to the default).
- **Copy and paste:** select, **Ctrl+C**, **Ctrl+V**, then click where the copy should go.

## A first house

1. Start the program, click **Continue**, then **Nouveau projet.**
2. **Walls:** Conception > Mur > Rectangle. Click in the upper left part of the plan, move to the lower right, click. Four joined walls appear. Press **Esc**.
3. **Door:** Conception > Porte. Click the bottom wall (prompt "Sélectionnez un mur"), move along it to where the door should be, click again. Press **Esc**.
4. **Window:** Conception > Fenêtre. Click the top wall, move to the place, click again. Press **Esc**.
5. **Floor area:** Conception > Lignes de cotation > Mesure de surface > Dalle automatique. Click inside the room. In the box "Paramètres des terrains mesurés" click **OK**. The room is tinted and labelled with its area. Press **Esc**.
6. **A dimension:** Conception > Lignes de cotation > Manuelle > Horizontale. Click the top left corner, click the top right corner, move upwards, click. Press **Esc**.
7. **Roof:** Conception > Toit > Toit. A palette **Roof** opens and a roof outline follows the cursor at once, sized after the house (an L-shaped roof unless you click another picture in the palette; for a plain rectangular house choose a rectangular one). Move to the middle of the house and click. **Esc**. (Dim-x and Dim-y in the palette are the roof's size; Tr.vert., its raise, is 300, the top of the walls.)
8. **Look at it:** 3D > Vue externe. Wait for the window "3D Vue (1)". Drag in it with the left button to turn the house; drag upwards or downwards to tip it. Close the window.

The demo cannot keep the house: see [What the demo refuses](#what-the-demo-refuses).

## Drawing tools

All are in the **Conception** menu; the second tool bar has the same groups, and the left bar then shows the choices. Menu: **Sélectionner** (select); **Mode de clavier** (keyboard mode, greyed until something is active or selected).

### Walls: Conception > Mur
- **Rectangle:** click one corner, click the opposite corner. Four joined walls.
- **Simple:** click the start, click the end.
- **Polygone**: click each corner in turn; each segment starts where the last ended.
- **Courbé** (curved): click the start, the end, then move to set the bulge and click; right-click offers to set the radius.

From the help: Space, before the last click, puts the wall's thickness on the other side of the guide line; the current-wall settings button (left bar) sets thickness, height, raise, the options Match and Confondre (snap and join to existing walls) before drawing. On a finished wall: drag its middle to move it, drag an end or a shared corner to reshape; in a rectangle the neighbours follow. Visualisation (in the properties) picks a surface texture or colour for each side; it shows in 3D only.

**Edition > Mur**: **Confondre les murs intersécants** (merge walls that cross: then click the crossing), **Désunir les murs** (separate joined walls), **Couper** (cut a gap: click where it begins, then where it ends; keep it at least 6 inches from a joint), **Créer depuis ligne ou courbe** (turn a selected line or curve into walls). **Options > Générer des murs par des lignes > Dessiner murs et garder lignes** makes walls from lines and keeps the lines.

### Columns: Conception > Colonne
**Rectangle**, **Cercle**, **Polygone**. For a rectangle or circle, an outline follows the cursor ("Positionnez la colonne"): click to set it; **+** and **-** turn it. For a polygon column click the corners and click the first one again. Columns also serve as beams, posts and footings. Properties: shape, radius or x and y sizes, height and vertical offset, colour or texture.

### Windows: Conception > Fenêtre
Click a wall ("Sélectionnez un mur [Enter, Esc]"), then move along it and click ("Positionnez la fenêtre [Enter, Esc, x, y]"); the yellow tip gives d1 and d2, the distances to the wall's ends. The palette **Window1** has Largeur (width, 60.00), Hauteur (height, 60.00), Hauteur d'appui (sill height, 90.00), Échanger des rebords (swap the sills), Rebord A, Rebord B, Par défaut, Aide. Other window types are chosen from the window library by its picture.

**Edition > Fenêtre:** Baie sur le coté droit (opens to the right), Set frame position: cava left, Coté droite de mur / Coté gauche de mur / Axe de mur (frame on the right face, left face or axis of the wall), Jour (bare opening), Miroiter par l'axe de cotation(3D) and Miroiter par l'axe de mur(3D) (mirror).

### Doors: Conception > Porte
Click a wall, then click the position. The palette **Door** has Largeur (width, 150.00), Hauteur (height, 300.00), Tr.vert. (raise, 0.00), Seuil (threshold), Par défaut, Aide; each door type has its own sizes (another gives 100 x 210). The left bar sets the swing and side.

**Edition > Porte:** Porte à battant unique (single swing), Porte à double battant à sens unique (double, one way), Porte à double battant bidirectionnelle (double, both ways), Porte en accordéon (folding), Porte coulissante (sliding), Porte à double battant (double), Baie sur le coté droit / gauche (opening right / left), Coté droite de mur, Coté gauche de mur, Axe de mur, Jour (bare opening), and mirroring Miroiter par l'axe de cotation(2D), par l'axe de mur(2D), par l'axe de cotation(3D), par l'axe de mur(3D).

### Slabs (floors and ceilings): Conception > Dalle
Groups **Supérieur** (ceiling side), **Arbitraire** and **Antérieur**, each with **Polygonal**, **Rectangulaire**, **Polygon regulaire dans un cercle** (regular polygon in a circle) and **Dalle automatique** (which asks "Click in an area bounded by walls"; a new slab hardly shows in the plan). From the help: a slab is the floor of one storey and the ceiling of the one below; without one the room below is open to the roof. Polygonal: click the corners, then the first again (or double-click). Rectangulaire: two opposite corners. Dalle automatique: click inside a room closed by walls. Properties: shape, thickness, x and y sizes, vertical offset (positive raises it).

**Percée de dalle** (hole in a slab, for a stairwell): Polygonal, Rectangulaire (Arbitraire or Orthogonal), Polygon regulaire dans un cercle (Origine et rayon = centre and radius, or 3 points), Dalle automatique.

### Symbols: Conception > Symbole
**Salle de bain** (bathroom), **Meuble** (furniture), **Cuisine** (kitchen), **Jardin** (garden), **Standard**, **Electronic**, and a last entry with only a red icon. A palette opens (for example **Furniture**): click a picture; it shows Dim-x, Dim-y, Dim-z and Tr.vert. (size and raise; a bed is 146 x 207 x 73) and the tick Proportional. Move to the place and click; **+** / **-** turn it, **F3** changes the step between 45° and 5°. To stand one thing on another, give it the lower one's height as Tr.vert..

**Bibliothèque de photos > Photo library**: flat photo cut-outs standing in the 3D scene; a black background in the picture is transparent. **Bitmap object** places a picture.

### Stairs: Conception > Escalier
**Check the height first:** a flight comes with a height of 2.00 m, while a storey is 3.00 m high at the start, so it ends a metre short of the floor above. Set the height of the flight to the storey height.

**Marches** (a flight): click to place; then the program asks for the handrail ("Positionnez la main courante"): click again, or right-click / **Esc** to do without. **Palier** (landing) and **Garde-corps** (railing) are in the same submenu. From the help: draw stairs on the storey where they start; the second stair button on the left bar opens the stair designer (see [Companion programs](#companion-programs-outils)) for turning and curved stairs; a placed stair has handles for width and length.

### Railings: Conception > Garde-corps
From the help: pick a rail in the library (left bar), set width and height, click one end and then the other. Use it on stairs, balconies and porches. Drag an end to lengthen it.

### Roofs: Conception > Toit
- **Toit:** the palette **Roof**: pick a shape, set Dim-x (2031.75), Dim-y (1531.75), Dim-z (height, 250.00) and Tr.vert. (raise, 300.00), then click to place. Raise a roof on two storeys by their total height.
- **Cheminée** (chimney), **Lucarne** (dormer), **Superstructure:** place the roof first, pick one from its library, give it a Tr.vert. greater than the roof's, and click to set it.
- The left bar also has the automatic roof. See **Outils > Modeleur de toit automatique**.

### Drawing primitives: Conception > Primitives
Flat drawing lines, not shown in 3D.
- **Ligne:** click start, click end.
- **Rectangle:** two opposite corners.
- **Polyligne:** click each point ("Choisir le point suivant"); **Esc** or right-click > Annuler ends; the segments stay.
- **Cercle > Origine et rayon:** click the centre ("Enter center point"), then a point on the circle. **3 points:** click three points of it.
- **Arc > Origine et rayon:** centre, start, end. **3 points** likewise.
- **Main levée** (freehand).

### Text: Conception > Texte
Click the place. The window **Editeur de texte** has Hauteur (height, 30.00), line spacing (30.00), cut, copy, paste, font, four writing directions, three alignments and colour, with OK, Annuler, Aide, Par défaut. Type and click **OK**. If nothing seems to happen, the editor may be hidden behind the main window.

### Filled areas: Conception > Terrain rempli
**Polygonal**, **Rectangulaire** (two corners, gives a blue hatched patch), **Cercle** (Origine et rayon, or 3 points), **Dalle automatique** (inside a closed room).

### Dimensions and areas: Conception > Lignes de cotation
- **Manuelle > Horizontale / Verticale / Arbitraire** (horizontal, vertical, slanted): click the first point, click the second ("Second point"), move the line away and click ("Enter position"). It asks for the next one until **Esc**. The value is in metres, for example 8.18.
- **Automatique > Partout** (overall), **Détaillée** (split at ends, windows and doors), **Bords d'aperture** (opening edges), **Axe d'aperture** (opening centres), **Intérieur**. For Partout the prompt is "Select the wall(s) or enter the start pont in an empty area" (sic), then, after Enter, "Sélectionnez le(s) mur(s)". From the help: click the wall or walls, click to fix one end of the line, move the line off and click. Automatic dimensions follow later changes to the walls; manual ones do not. Inside: click the two ends across the space.
- **Mesure de surface** (area): **Polygonal**, **Rectangulaire**, **Polygon regulaire dans un cercle**, **Dalle automatique** (click in a room closed by walls: "Click in an area bounded by walls"). The box **Paramètres des terrains mesurés**, tabs Texte and Aire, has the fields Texte (your label), Aire (the area, filled in, for example 160.52 m²), Surépaisseur and Commentaire, their letter sizes (45, 30, 30, 30), Nouvelle ligne, "Afficher le commentaire au point de référence", Ordre, Angle; OK, Annuler, Aide, Par défaut.

Dimension style (arrow ends, text place, height, distance, font) is set under **Options > Valeurs par défaut > Parametres de cotation**; changes apply to new dimensions only.

## Selecting and editing
- From the help: drag a box to select everything wholly inside it; Shift adds to the selection; **Tab** steps through overlapping objects (also **Edition > Sélectionner suivant**, Ctrl+N).
- **Edition:** Récupérer (undo, Alt+BkSp; no limit), Regroduire (redo, Shift+Alt+BkSp), Couper (Ctrl+X), Copier (Ctrl+C), Coller (Ctrl+V), Supprimer (Del), Sélectionner tout (Ctrl+A), Sélectionner suivant (Ctrl+N), Désélectionner tout (Ctrl+S), then Mur, Fenêtre, Porte (above) and **Refresh room shaped object areas** (recomputes areas and fills that follow rooms).
- **Move**: select, then drag the object; a window or door slides along its wall; dimensions of the automatic kind move by dragging the line.
- **Keyboard mode** (the four-arrow button on the left, or Conception > Mode de clavier): the menus and tool bars turn grey and the program takes key presses for the selection. **Esc does not end it**: click the four-arrow button again.
- The first tool bar has mirror, rotate and resize buttons, lit when something is selected. Turning steps are set in **Options > Paramètres de rotation** (big step 45.00°, small 5.00°).

## Storeys and layers
**Affichage > Niveau...** (also the storey button) opens **Gestionnaire de niveau**: a preview, the storey tabs, **Ajouter** (add), **Supprimer** (delete), Aide, **Fermer** (close), and for the current storey Nom (name, NIVEAU-0), Hauteur (height, 300.00), Hauteur sous plafond (ceiling height, 299.00), Épaisseur de dalle (slab thickness, 1.00). **Ajouter** opens **Nouveau niveau**: Contenu = Vide (empty) or Copie du niveau courant (copy of this one); Position = Niveau suivant (next), Inférieur (below), Supérieur (above, the default), Définir (choose). Click the tabs under the plan to change storey; **+** adds one. Fichier > Nouveau... also offers **Niveau** (a new storey) or **Maison** (a new house).

**Affichage > Folia...** (layers, Ctrl+F): **Réglage des folias** lists Murs (walls), No. de mur (wall numbers), Colonnes, Fenêtres, Portes, Rebord (sills), Planchers (floors), Toits, Escaliers, Symboles, Terrains, Garde-corps, Cotes (dimensions), Aires mesurées, Primitives de dessin, Textes, Hachurage des structures (hatching of structures), Terrains remplis, Coloration des terrains mesurés, each with an eye (shown) and a lock; buttons Afficher tous (show all), Cacher tous (hide all), Rouvrir tous (unlock all), Fermer tous (lock all), OK, Aide, Par défaut.

**Affichage > Folias des étages...** (Shift+F) ticks other storeys to show under the one you draw, for lining up floors.

## The view
**Affichage:** Grille (grid, Ctrl+G), Coordonnées de souris (the yellow tip), Systeme de coordonnées (the x-y mark), Barre d'outils (which tool bars show: Fichier, Edition, Conception, Affichage, 3D, Outils, Aide; Personnaliser...), Zoomer aprés chargement (zoom after opening), Zoom + (Ctrl+keypad +), Zoom - (Ctrl+keypad -), Zoom de fenêtre (draw a box, Ctrl+W), Zoom complet (everything, Ctrl+E), Zoom précédent (previous, Ctrl+L), Zoom par défaut (first view, Ctrl+D), Définir zoom de fenêtre... (store a view), Vue complète (whole view, Ctrl+Z), Réafficher (redraw, F6). **Ctrl+Z is not undo.**

**Fenêtre:** Cascade (Shift+F5), Vis-à-vis (side by side, Shift+F4), Maximiser, Fermer, and the list of open storeys.

## Options
| item | what it opens |
|---|---|
| Valeurs par défaut | what new objects get: Mur..., Toit..., Colonne, Dalle, Rafrachir le terrain de forme d'une piece..., Escalier, Symbole photo..., Parametres de cotation, Caméra, Dessin de lignes... (line style), Paramètres de remplissage... (fill), Enregistrer les valeurs de défaut (save the defaults), Charger des valeur de défaut (load), Restaurer les parametres par défaut. (factory), Restaurer la position des dialogues flottants (reset palette places) |
| Générer des murs par des lignes | walls from lines |
| Ortho | (from the name) keep to right angles |
| Extension de frontière | (boundary extension) |
| Raccord... | **Réglages de raccord** (snap): Distance in pixels; ticks Raccord, Raccord sur points de grille (to grid points), Raccord sur points d'objet (to object points) |
| Changer la grille... | **Choix de grille**: Points or Lignes, spacing X and Y (100.00), Style de ligne..., Impression avec grille, Tous les étages |
| Changer les unités... | **Unité de mesure**: Pouce (inch), Millimètre, Centimètre (default), Mètre |
| Changer couleur de sélection... | a colour box (selection colour) |
| Choix de texture... | **Paramètre de texture**: Type de texture (Brick and others), pictures, Ajouter, Rechercher..., Supprimer, Fermer |
| Paramètres de rotation... | **Paramètres de rotation**: Grande unité (45.00°), Petite unité (5.00°) |
| Fichiers derniers... | how many recent files to remember |


## 3D views
**3D** menu: Vue externe (outside view), Vue interne (inside view), Voir film (watch a film), Placer caméra, Placer caméra QT, Placer passage QT, Créer film..., Paramètres 3D.... The third tool bar has outside view, inside view and film.

### Paramètres 3D
Niveau and Niveau inférieur (highest and lowest storey shown); OpenGL Matériel / Logiciel (hardware / software); Eclairage Aucun / Juste dans le lancé de rayon / Partout (no light, only when ray tracing, everywhere); Lancer Fil de fer / Dessin peint / Lignes cachées (start as wireframe, painted, hidden lines removed). The help also describes transparency of glass and three models (surface, solid, presentation).

### The outside view
**Vue externe** opens the window "3D Vue (1)" after a progress bar "Progres 3D". It can take many seconds.
- **Drag with the left button** to turn the house (sideways) and tip it (up or down, as far as a view from straight above).
- The arrow keys move it; **A** down, **Z** up, **X** right, **C** left.

Its tool bar, left to right (icons have no captions; the uses below are what they do):
1. outside view; inside view; move (arrows);
2. two turning-step buttons;
3. perspective view (the default) and a second projection that shows the house smaller; then two buttons that redraw it as a **wireframe** (all edges);
4. two brush buttons with drop-down arrows and between them a button that redraws with **hidden lines removed**; the painted drawing is the default (in Wine the first brush button can turn the view black);
5. two buttons that both open **Raytracing - Options**: Travailler par résolution actuelle, or Largeur and Hauteur in pixels, Conserver le rapport, Résolution DPI 72, Créer une image panoramique, Toujours afficher ce dialogue, Options, OK, Annuler;
6. **background picture** (opens a file box for jpg, bmp, emf, wmf; sample skies are in PROJECT); **background colour** (colour box);
7. **camera settings** (Parametres de caméra: Mode de camera Camera, Vue Perspective, Angle horizontal, Angle vertical, Distance focale, Position X, Y, Z, Appliquer, OK, Annuler, Aide); **lighting and other options**;
8. print, a drawing button, **?** help, then play, step, pause, rewind and stop for films.

**Options** (the sheet or lamp button) has tabs Général, Parametres de l'éclairage, OpenGL mode teint, Ligne de contour (OpenGL), DirectX teint, DirectX Lignes de contour, Lignes de contour, Élimination des lignes cachées, Raytracing; buttons Appliquer, OK, Annuler, Aide, Ouvrir, Enregistrez sous.. (keep a set of settings). Useful entries: Général: Nombre max. des fenetres 2, Largeur X / Hauteur Y, Incrément 100.00, Incrément de rotation 3.0°, mouse speeds 100%, Transparence des surfaces, Ombrage lisse (smooth shading), Taille maximale de texture 1024. Lighting: sun angles 15.0° and 45.0°, Couleur de soleil, ambient 70%, diffuse 60%, Le soleil se tourne avec le caméra Non. Raytracing: Ombrer l'image, Degré de lissage 2, ambient light 100%, fog (brouillard) and sun-ray effects, clouds (Nuages), reflections.

### Inside view and cameras
**Vue interne**: a camera appears in the plan with its field of view; turn it with keypad **+** / **-** (F3 for 5° steps) and click to set it; a box asks for the direction, vertical angle (negative looks down), opening angle and height above the floor; OK draws the view. In the plan the program prompts "Enter position [Shift/Ctrl, Space, Shift+Space, Enter, Esc, x, y, a, d, +, -]".

**Placer caméra** puts camera positions in the plan one after another (click for each, Esc to end); they are the path of a film. From the help: double-click a camera for its direction, angle, opening, height, the number of in-between pictures ("steps from the previous camera") and its Index (1, 11, 21, ...), which sets the order. Placer caméra QT and Placer passage QT do the same for QuickTime panoramas.

### Films
**Créer film...** asks **Paramètres pour la création de film**: Image = Fil de fer, Lignes cachées, Peint, Lancé de rayon or QuickTime; Nom de fichier (House); Camera routes (Chemin de caméra1); OK. A window **Créer un film** then shows the first picture ("Image. 1 / 60") with Options, Ajouter une image de fond, Réglage de couleur de fond, Démarrer, Annuler. In the demo **Démarrer** answers "La sauvegarde des fichiers n'est pas possible dans ce version." **Voir film** plays a film.

## Files
| kind | what the program does with it |
|---|---|
| `.myh` | its own project format: **Fichier > Ouvrir...** (Ctrl+F3); saving refused |
| `.prj` | "myHouse 2.0 ou précédent", offered in the Open box |
| `.dxf` | **Fichier > Importer...** ("AutoCAD file") |
| `.g2d` | "DOS file", also under Importer (preselected) |
| `.xls` | written by **Fichier > Nomenclature...** |
| `.dxf`, `.bmp`, `.jpg`, `.wrl`, `.wrz` | export (refused in the demo) |
| `.jpg`, `.bmp`, `.emf`, `.wmf` | background pictures for 3D |

**Fichier** menu: Nouveau..., Ouvrir..., Fermer (close the project), Enregistrer... (Ctrl+F2), Enregistrer sous... (Shift+Ctrl+F2), Imprimer..., Paramètres imprimante..., Aperçu d'impression... (Ctrl+P), Exporter..., Importer..., Nomenclature..., Fichiers derniers (recent files), Quitter (Alt+F4).

**Opening:** choose **Fichier > Ouvrir...**, pick or type the file, Enter. A project brings all its storeys as tabs.

**Printing:** printer, whole plan or current window, copies, scale (fit to page, a standard scale or your own), layout marks, scale and page number.

### Importing a DXF
1. **Fichier > Importer...**; the box opens on "DOS file (*.g2d)", but typing the full name of a `.dxf` works (or change the file type).
2. **Paramètres d'échelle DXF** appears greyed; press Enter or click it once and wait for "Dimension importée: W x H [m]". Options: **Délaisser les couleurs** (ignore colours) and **Echelle**, the factor for all coordinates, preset to **0.1**. **For a drawing in centimetres type 1**: with 0.1 it arrives ten times too small.
3. **OK**, then **click in the plan to place** the drawing. Pressing Esc before that click throws the import away.
4. Press **Ctrl+D** (default view) or **Ctrl+E** to find it.

The reader is very limited. With R12 ASCII files:
- **LINE** comes in correctly.
- **The picture is mirrored top to bottom**: what was above arrives below.
- **ARC** arrives wrong: an arc from 0° to 90° came in as the other three quarters of its circle.
- **CIRCLE** did not appear.
- **POLYLINE** did not appear. A POLYLINE whose header has no 10/20/30 point brings the warning "DXF-version non supporté! Actuel: AC1009 Attendu: AC1009 Enregistrer le fichier en DXF version R12!" (even though the file is R12).
- **TEXT crashes the import**: "Access violation at address 008B81D4 in module 'myhouse.exe'. Read of address 0000004B.", with or without a STYLE table. Remove text before importing.

### Bill of materials (Fichier > Nomenclature...)
It opens a save box at once, type "Excel XLS files (*.xls)", named after the project (`Untitled.xls`), in the PROJECT folder. The demo does write this file. It is a real Excel workbook with the columns Element name, Element ID, Taille (size), Pieces, Longueur (length), Aire (area), Volume, Unit price, Price, and Subtotal and Total; walls are listed as "Mur (0/0)" and so on with length l, height h and thickness t in metres, doors and windows by library name and size. Fill in the unit prices in a spreadsheet. (From the help: a full version also shows the table on screen, where rows can be edited and the data exported as .wks, .dbf or text.)

## Companion programs (Outils)
The **Outils** menu and the three last buttons of the first tool bar start separate editors.

### Modeler (Outils > Modeler): make your own 3D objects
"Modeler pour Windows", with menus Fichier, Editer, Dessiner, Options, Vue, 3D, Fenêtre, Aide, and windows **Vue X-Y**, **Vue Y-Z**, **Vue X-Z** beside the 3D view. From its help (`modeler.chm`, `Modeler.pdf`): draw line, polyline, polygon, triangle, rectangle, circle, box, pyramid, cone, cylinder, sphere, hemisphere, solid of revolution, prism and light sources; transform, cut and copy, lock; unite, intersect and subtract solids; surface properties; snap, grid, ortho; save objects in symbol libraries; import and export.

### Stair modeller (Outils > Modeleur d'escalier)
"Concepteur d'escalier" opens with **Créer un escalier...**: tabs Géométrie, Paliers (landings), Marches et garde-corps (treads and rails), Garde-corps. Géométrie: Largeur de la rampe (flight width 100.00), Largeur de marche (tread 32.00), Hauteur de marche (rise 15.00), Largeur de jour (well 30.00), ticks Efface la ligne courante incorrecte, Créer la dernière marche à hauteur de palier, Calculer automatiquement la longueur; the check "2*Hauteur+Largeur= 62.00 cm"; a table of flights (Volées d'escalier) each with a Type; **Prévisualisation** with an error list; Propriétés de surface..., Précédent, Suivant, **Créer**, Annuler, Aide. `Stairs.pdf` is its manual.

### Terrain modeller (Outils > Modeleur de terrain)
From the help (`terrain.chm`): a 2D top view and a 3D view of the ground; draw its contour, add inner points (Insert, or "New dot here..." on the right-click menu), select points and type a **Point height**; holes; grid sizes (smaller is smoother and slower); **Generate** computes the surface, **Clear Grid** removes it; surface colour, texture (BMP files in LIB), its width, length and rotation; return to the plan saving or discarding.

### Automatic roof (Outils > Modeleur de toit automatique: Polygonal or Dalle automatique)
You give a roof outline by clicking corners, or a room for Dalle automatique. From its help (`aticad.chm`, `Roof.pdf`): the designer (cm or inch) takes for each side of the outline a type, normal roof, raised roof or gable end; a profile of up to three slopes (overhang X, rise Y, angle, dx, dy); a raise for the whole edge and an overhang width; you save the roof back into the plan or discard it.

## Fenêtre and Aide
**Aide:** Index d'aide (the help, mostly French; F1), ORDER... (buying), A propos... (About: "myHouse Version 9.0, Version démo (9.00.108), Copyright (c) 1994-2008 DesignSoft S.A.R.L.").

## Traps
- No saving, and no "save changes?" question on quitting.
- **Del** deletes at once. **Ctrl+Z** is the whole view, not undo (Alt+Backspace). **Ctrl+S** deselects, it does not save.
- Keyboard mode greys everything; leave it by its button, not Esc.
- A menu left open swallows the next click; press Esc.
- DXF: scale preset 0.1, mirrored drawing, no circles or polylines, crash on text.
