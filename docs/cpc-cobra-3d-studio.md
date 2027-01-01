# Using 3D Studio (Cobra Soft, Amstrad CPC, 1987)

[![A two-step plant stand](pictures/cpc-cobra-3d-studio.png)](https://youtu.be/KpHG_vpgrKU)


There's a [film of drawing a two-step plant stand](https://youtu.be/KpHG_vpgrKU) in it.
3D Studio is a French wire-frame 3D object editor for the Amstrad CPC, by Jean Biron, published by Cobra Soft. You build an object from **points**, **edges** and **faces** by typing coordinates and point letters (there is no drawing cursor), then view it in perspective or projection, transform it, print it, or compute a rotating animation. Screen texts below are in French exactly as shown, with English meanings. "Program text" marks facts taken from the program's own messages or BASIC listing.

## Starting

**Keep the disk image untouched and work on a copy, because computing an animation destroys part of the program disk** (see "Animation"). The image "Cobra Soft-3D Studio (FRENCH).dsk" with SHA-256 `e502ba4abc2e9176918c565e9be4aff64135a5be95d4b310762d6820f6025db7` is complete.

Put the disk in drive A of a CPC 6128 (in the Caprice32 emulator: load the `.dsk` as drive A) and type:

    run"3d

A title screen (*Cobra Soft*, "Chargement" = loading) is followed by the first menu after about 45 seconds. Do not write-protect the disk: the program writes to it (saves, and a working file `P6.$$$`). Work on a copy.

## Keys

| Key | Use |
|---|---|
| ↑ ↓ ← → | move the highlight |
| ENTER | choose, confirm |
| ESC | back one level |
| COPY | printer copy of a drawing or animation |

The bar at the foot of the screen shows which keys work at that moment. Joystick directions act as the arrow keys and the fire buttons as ENTER. The program reads keys slowly: wait for a screen to finish before pressing the next key, or the press may be lost or land on the next screen. "Un instant..." means "one moment" (a part is loading from disk; this can take a minute).

## First menu

| On screen | Meaning |
|---|---|
| Création d'un nouvel objet | create a new object |
| Chargement du fichier d'un objet | load an object file |
| Calculs pour une animation | compute an animation |
| Exécution d'une animation | play an animation |
| Démonstration | demonstration: built-in animations (the letters "3D", a dodecahedron, a shuttle...) one after another; ENTER returns to this menu |

## A first object: a square

1. Choose **Création d'un nouvel objet**. A box "Nombre maximum de" (maximum number of) shows *faces* 20, *arêtes* (edges) 40, *points* 30, *points/face* 8. To change one, go to its row with ↑ ↓, step it with ← → (one at a time) and press ENTER. Press ENTER on **VALIDATION**.
2. The editor bar appears: **Faces  Arêtes  Points  Déc  Dim**. Move to **Points**, press ENTER, choose **Coordonnées**.
3. At "Point :" type `a` ENTER, then give x, y, z, each with ENTER: `0 0 0`. Then b = `1 0 0`, c = `1 1 0`, d = `0 1 0`.
4. ESC (to the Points menu), ESC (to the bar). Move to **Faces**, ENTER, **Création d'une face**, type `abcd` ENTER. The four edges ab, bc, cd, da are made for you.
5. ESC, ESC, ESC. This reaches the object menu. Choose **Sauvegarde**, press ENTER on **Nom du fichier :**, type a name (it shows in capitals), ENTER, then ENTER again on **Sauvegarde de NAME.OBJ**. The object menu comes back with the highlight on **Dessin en perspective**.
6. Choose **Dessin en perspective**, ENTER on **VALIDATION** (already highlighted). ENTER leaves the drawing and returns to the object menu.
7. To get the object back another day: start the program, choose **Chargement du fichier d'un objet**, ENTER on **Nom du fichier :**, type the name, ENTER, ENTER on **Chargement de NAME.OBJ**. The object menu opens.

To leave the program, press ESC on the first menu: "Arrêt du programme ?" (stop the program?) **Non / Oui**, chosen with ← →. **Autre objet** in the object menu also returns to the first menu (save first); that menu then has no **Démonstration** line.

## The editor

The top line of the bar shows used/maximum numbers of faces, edges and points, and the number of decimals. Axes: **x** comes toward you (drawn down and left), **y** goes right, **z** goes up.

### Points
A point's name is one character (a letter or a digit). Capitals and small letters are different points (`a` and `A`). The cursor keys also type characters into a name field, so do not press them there.

| Menu line | Meaning and use |
|---|---|
| Liste  Suppression | list, and delete: "Point à supprimer:" (point to delete). A point that edges use is refused: **impossible** |
| Coordonnées | make a point from coordinates: "x =" (*abscisse*), y, z |
| Milieu d'un segment | midpoint: "Point _ milieu du segment .." Type the new name, ENTER, then the two end names together (`ab`), ENTER |
| Point image d'un autre par une **translation** | new point = an old one moved. Enter the vector (*1ère, 2ème, 3ème composante*: 1st to 3rd component), ENTER at "validation:", then "Point _ image du point ." (new point _ is the image of point .): new name, then source. It asks again for the next pair, so a whole face can be copied quickly |
| … **homothétie** | image by scaling about a centre ("Homothétie de centre") |
| … **rotation** | image by rotation about Ox, Oy or Oz, angle in degrees |
| … **affinité** | image by stretching in one direction ("Affinité de direction") |

The menu's highlight does not always start on the same line: read it before pressing ENTER.

If an image or midpoint falls exactly on an existing point, the program asks which name to keep ("t ou m ?"). If a homothétie centre or a face corner names a point that does not exist, it asks for its coordinates and makes the point. ENTER on an empty name leaves an image prompt.

### Arêtes (edges)
**Création d'une arête**: type two point names, such as `ab`, then ENTER. It asks again; ESC stops. **Liste  Suppression**: "Arête à supprimer:" (edge to delete), type its two letters.

### Faces
**Création d'une face**: "Face 1 :", type the corner points in order round the face (`abfe`), ENTER. Missing edges are added automatically, including the one that closes the outline: a mistyped corner list leaves extra edges behind. **Liste  Suppression**: "Face à supprimer:", type the face number. The faces are renumbered, but **their edges stay**; delete unwanted ones under Arêtes.

Messages: **non plane** (the corners are not in one plane), **points alignés** (points in a line), **au moins trois points...** (at least three points), **Correction pour le point** (correction for point), **Complet** (full: a maximum is reached).

### Déc
Number of decimals shown, 0 to 9. ↑ and ↓ change it (it wraps round), ENTER confirms. It changes the screen only: the saved numbers keep all their digits.

### Dim
"Redimensionnement" (change the maximum numbers). The program first saves the object (ENTER on **Sauvegarde de**), then ENTER on **Redimensionnement de NAME.OBJ** reloads it and shows the "Nombre maximum de" box again.

## The object menu

ESC on the editor bar opens it. Loading an object also opens it.

| On screen | Meaning |
|---|---|
| Impression des données | print the object's data |
| Faces Arêtes Points | back to the editor |
| Sauvegarde | save |
| Dessin en perspective | perspective drawing |
| Dessin en projection | flat views |
| Rotation | turn the whole object |
| Affinité | stretch the whole object in one direction |
| Translation | move the whole object |
| Animation | compute an animation of this object |
| Autre objet | another object |

**Rotation, Affinité, Translation** change the coordinates of every point, then return to the object menu. Save afterwards to keep the result.

An object with no points cannot be saved (**Sauvegarde** just moves to **Faces Arêtes Points**), and one with no edges cannot be drawn in perspective.

- **Translation**: type the three components of the vector, each with ENTER, then ENTER at "validation:". Translating by 0.5, 0.5, 0 moves the point −0.5, −0.5, 0 to 0, 0, 0.
- **Rotation**: choose the axis **Ox Oy Oz** with ← → , ENTER, type the angle "en degrés" (in degrees), ENTER, then ENTER at "validation:". The turn is about the axis through the origin; the diagram shows the positive direction. 90° about Oz takes 1, 1, 0 to −1, 1, 0.
- **Affinité**: choose the direction **Ox Oy Oz**, ENTER, type the "rapport" (ratio), ENTER, ENTER at "validation:". That one coordinate of every point is multiplied by the ratio: direction Oy, ratio 2 takes −1, 1, 0 to −1, 2, 0. A negative ratio mirrors; a ratio of 0 is not accepted. ESC at "rapport :" goes back to the direction.

## Dessin en perspective

| Setting | Choices (first values) |
|---|---|
| Origine | **centrée** (centred), **fixe** (fixed) |
| Perspective | **cavalière** (oblique, 45° and 0.5), **conique** (central, numbers 8 and 2) |
| Arêtes cachées (hidden edges) | **visibles**, **invisibles** (not drawn), **en pointillés** (dotted) |
| paramètres | change the perspective numbers |
| VALIDATION | draw |

↑ ↓ moves between the settings, ← → chooses. VALIDATION is highlighted when the box opens; three presses of ↑ reach **Origine**. A choice stays set for later drawings. Each drawing is scaled to fit the screen. With many edges and dotted hidden edges it takes a few minutes. While it draws, a counter such as `4 / 12` shows the edges done. At the end, **COPY** prints the screen, typing a point's letter shows where that point is (a small coloured mark), and **ENTER** goes back.

**Trap:** drawing with **Origine: centrée** (the setting at the start) *moves the object*: its coordinates are rewritten so that it is centred on the origin (a square from 0 to 1 becomes −0.5 to 0.5), and a later save stores the new values. Save before drawing if the original numbers matter (a save under the same name made after drawing keeps the earlier file as `.BAK`), or choose **Origine: fixe**, which leaves the coordinates alone.

## Dessin en projection

"Projection sur:" offers **xOy vue de dessus** (top view), **yOz vue de face** (front view), **xOz vue de droite** (right view) and **les trois vues** (all three, highlighted at first). The three views share one scale: the front view (yOz) is upper right, the top view (xOy) below it, and the view from the right (xOz) to the left of the front view; the lower left holds the key reminders (layout from the program's listing). Then choose **visibles / invisibles / en pointillés** (↑ ↓, ENTER) for hidden edges, and the drawing starts. COPY, point letter and ENTER work as in perspective.

## Animation

**Animation** (object menu) or **Calculs pour une animation** (first menu) computes a series of pictures of the object turning.

**Trap: it damages the program disk.** After **Animation** is chosen in the object menu and the calculation starts, the disk in drive A has lost `P2.BIN`, `P3.BIN`, `P4.BIN` and `P5.BIN` and gained `0.BIN`, `1.BIN` and `2.BIN` (16K copies of the "Un instant..." screen). This happens on a fresh copy with 27K free, without printing or resetting; the program's own doing, for a reason not known. Object and animation files stay. The damaged disk can no longer start the program or play an animation ("P4 . not found"). So:

1. Before each animation, make a fresh copy of the program disk and save your object. Have a formatted data disk ready.
2. Start from the copy, load the object and compute. **Leave the program disk in the drive** until the file box appears: the program reads and writes it while it starts the calculation, so putting the data disk in earlier does not work as protection.
3. At the file box, put the data disk in, then save.
4. Throw that copy away. Start again from a fresh copy to play the animation.

### Computing

1. **Rotations d'axes : Ox Oy Oz**. At first Oz is highlighted and has a **+** under it. ← → moves between the axes; ↑ ↓ sets the highlighted one to **+**, **−** or nothing. For a turn about x only: remove the + under Oz, move to Ox, set +. ENTER accepts. The diagram shows the positive directions.
2. **Angle total** (starts at 360°): ↑ ↓ changes it (360, 180, 120, 90, 72, 60 or 45); typed digits are ignored. ENTER accepts.
3. **Nombre d'images** (number of pictures, starts at 15): ↓ lowers it, ↑ raises it (3 to 60). ENTER accepts. Each picture turns by the total angle divided by this number.
4. A box with **Origine**, **Perspective**, **Arêtes cachées** (only **visibles** or **invisibles**; starts at invisibles), **paramètres** and **VALIDATION** (highlighted). ENTER starts. ESC in this box abandons the animation and goes to the first menu.
5. While it calculates, two counters show the edge (left, such as `2 / 12`) and the picture (right, `3 / 6`). Six pictures of a cube take a few minutes.
6. The file box appears with **Sauvegarde de** *name*`.ANI` highlighted, the name being that of the loaded object. Change disks, then press ENTER (or first choose **Nom du fichier :** to rename). The file goes to user area 2.
7. It then asks "Exécution de cette animation ?" (play it now?) **Non / Oui**. Playing loads another part of the program from drive A, which the damaged disk no longer has: restart from a fresh copy instead.

### Playing an animation

1. Start from a fresh copy and choose **Exécution d'une animation** on the first menu. Right after starting, a panel of playing keys appears under a box named `3D .ANI`: an animation already in memory. Press ENTER to play it, ENTER again to stop it.
2. **Même séquence animée ?** (same sequence again?) **Non / Oui** (← →): **Oui** is highlighted; choose **Non**, ENTER. The first menu comes back without the **Démonstration** line.
3. Choose **Exécution d'une animation** again. A file box appears: **Catalogue Disquette**, **Chargement de** `.ANI`, **Nom du fichier :**. Press ENTER on **Nom du fichier :**, type the name, ENTER.
4. Put the data disk in, then press ENTER on **Chargement de** *name*`.ANI`.
5. After loading, the wire-frame moves on the screen. ENTER ends it.

The playing keys, as the panel lists them: ↑ *Changement de sens* (reverse), ← → *Changement de vitesse* (speed), ESPACE *Arrêt sur image* (freeze), COPY *Copie imprimante* (print), ENTER *Fin* (end).

## Saving, loading, files

The file box has **Catalogue Disquette** (list the disk), **Sauvegarde de** / **Chargement de** *name* (do it) and **Nom du fichier :** (enter a name of up to 8 characters; while typing, the bar shows SHIFT, arrows, COPY, ENTER for line editing). Saving over an existing name keeps the old file as `.BAK`.

Objects (`.OBJ`) are in AMSDOS **user area 1**, animations (`.ANI`) in **user area 2**, so from BASIC type `|user,1` before `cat` to see objects (`|user,0` to return).

Supplied objects: `2PLANS` (two planes), `6PLANS` (six planes), `A`, `BOITE` (box), `C`, `CASSTETE` (brain-teaser), `CHAMBRE` (room), `CROIX` (cross), `CUBETRON`, `DODECA` (dodecahedron), `MAISON` (house), `NAVETTE` (shuttle), `OCTACUBE`, `TETRAS` (tetrahedra), `TUYAU` (pipe), `VILLE` (town). Supplied animations: `A`, `BOITE`, `C`, `CHAMBRE`, `COBRA`, `CROIX`, `CUBETRON`, `ICOSA`, `NAVETTE`, `OCTACUBE`, `TETRAS`.

### The .OBJ format
Plain text, lines ending CR LF:

1. Eight numbers: maximum points, edges, faces, points per face; then number of points, edges, faces, and the number of entries stored for each face (the size of the largest face).
2. For each point: a line with its name, a line with x y z.
3. For each edge: a line with two point numbers (counting from 1).
4. For each face: that many point numbers, one per line; shorter faces are filled with 0.

Anything after the last face in the last disk record is left-over data: ignore it.

### The .ANI format
Binary, loaded at &8000, with the usual 128-byte AMSDOS header. Then a 2-byte count (the data length less 3), the byte FE, and one block per picture, each ended by FE. A block is a list of polylines separated by FF; a polyline is pairs of bytes x, y (y upwards, in a square of about 0 to 200). It holds the finished flat pictures, not the object.

## Printing

**COPY** at the end of a drawing sends a copy of the drawing to the printer and leaves the drawing on screen; it asked nothing with the settings stored on the supplied disk. The stream is Epson-style: `ESC @`, `ESC 3 21`, then for each strip `CR LF ESC K` and 320 columns of 7 dots. In Caprice32 add `-O system.printer=1` and the bytes go to `printer.dat`.

**Impression des données** prints the data. The printer set-up is in a separate BASIC part, `IMPRIM.BAS` (the rest of this section is from its listing). "Choix de l'imprimante utilisée" (choose your printer): **Amstrad DMP 2000**, **EPSON et compatible**, or **Autre** (other), where you type the control codes, decimal or hexadecimal with `&`, separated by spaces, for: text initialisation and line spacing; screen-copy initialisation and line spacing; carriage return plus sending 320 columns of 7 dots. Then it offers a text trial ("Un essai pour le texte ?"), a graphics trial ("Un essai pour le graphique ?", ESC interrupts printing) and "Sauvegarde ?", which stores the printer settings on the disk (`P5.BIN`). "Arrêt du programme ?" (stop the program?) Non / Oui.

Built-in codes: DMP 2000: text `27 64 27 51 40`, graphics `27 64 27 51 21`, graphic line `13 10 27 75 64 1`. Epson: `27 64 27 51 21` for both, graphic line `13 27 75 64 1`.
