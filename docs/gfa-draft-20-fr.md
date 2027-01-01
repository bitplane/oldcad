# Using GFA-Draft 2.0, French version (Atari ST, 1986)

GFA-Draft is a 2D technical drawing program for the Atari ST. You draw lines, circles, arcs and text on a sheet measured in millimetres, add hatching and dimensions, keep parts as symbols, and send the result to a dot-matrix printer or a pen plotter.

The program's title box reads: **G F A - D R A F T, Version 2.0, 1986: Kress & Nagengast**, *Distribution France: Micro Application*, *Distribution mondiale: GFA-Systemtechnik*. It was compiled with ST-PASCAL plus. The disk's READ.ME is dated 3 March 1987.

The menus and messages are in French. This guide gives each one in French, as you will see it, with its meaning in English.

## Running it today

GFA-Draft runs in the Hatari emulator with a monochrome monitor (640 × 400) and the free EmuTOS 1.4 system in place of Atari's TOS. Put the files from the disk in a folder, give that folder to Hatari as hard disk C:, and start `GFADRAFT.PRG`. For example:

    hatari --tos etos512us.img --machine st --memsize 4 --monitor mono --harddrive FOLDER --auto 'C:\GFADRAFT.PRG'

No key disk or dongle is asked for.

The disk's READ.ME asks you not to use desk accessories that open windows (such as the control panel) while GFA-Draft is running, and above all not to move one.

## Starting and leaving

**Start.** A file selector appears and asks for the name of the drawing.

- Type a new name and press Return for an empty drawing.
- Type or pick the name of a saved drawing to open it.
- **Do not click Cancel.** Cancel at this first selector leaves the program and drops you on the desktop.

The program takes a while to show this selector, and again a moment to draw the screen after you press Return: wait for it.

**Leave.** Choose **Menu** > Menu 2, then **Fin** (end):

- **avec sauvegarde image** - with saving the drawing;
- **sans sauvegarde image** - without saving.

The program may still ask *Sauvegarder fichier courant* (save the current file?): **OK** saves, **Annuler** does not.

## The screen

**Menu bar.** There are two, and the last title, **Menu**, switches between them. Menus drop down when the pointer touches their title; click the item you want.

| Menu 1 | | Menu 2 | |
|---|---|---|---|
| Fichiers | files | Imprimante | printer |
| Lignes | lines | Table trac. | pen plotter |
| Fenêtre | window (a selected area) | Définitions | settings |
| Symboles | symbols | Etat | status |
| Options | circles, arcs, hatching, dimensions | Fin | end |
| Image | the whole picture, view and layers | | |

**Mode word (top right).** It says what a click will do: EDIT (nothing in progress), LIGNE (line), CERCLE, ELLIPSE, RECTANG., SEGMENT, 3-POINTS, ANGLE, SOFTLINE (corner rounding), HACHURE (hatching), MESURE (dimension), AIDE MES (dimension helper), FENETRE (window), COUPER (cut), TRONQUER (trim), LIGNE-X, LIGNE-Y. After printing or plotting it shows the name of the device, such as NEC_P6 or HP 7475.

**Status line (bottom).** The kind of coordinates (*absolue*, *relative* or *distance*), the pointer's X-POS and Y-POS, and the unit (mm or Inch/10). While you set the angle of an arc it also shows `DEG :` and the angle.

**Coordinates.** The point 0,0 is at the bottom left of the view you start with. X runs to the right, Y up. That view shows about 155 × 90 mm, and the cross-hair moves in steps of 0.25 mm. The arrows at the right and bottom edges scroll the view over the rest of the sheet. If the point under the pointer no longer reads as you expect, look at the X-POS and Y-POS figures and go by them, not by the screen position.

## The mouse

- **Left click** places a point. With nothing else chosen, it starts a line.
- **Hold the left button and drag** selects a window, or sizes a circle, ellipse or rectangle. Drag steadily: a very quick flick is ignored.
- **Right button**, held for a moment, ends the current command and returns to EDIT.
- **Typing** puts text at the cross-hair.

## Dialog boxes

Value boxes have **OK** and **Annuler** (cancel). Press Esc to empty the field, type the new value, then press Return or click OK. Boxes that offer several choices, and the *Feuille suivante* and *Démarrer imprimante* boxes, have to be clicked: Return does nothing.

## Your first drawing

This makes a framed rectangle with a circle and a label, saves it and opens it again.

1. Start the program. At the file selector type `PREMIER` and press Return.
2. Wait for the white drawing area with its cross-hair. The mode word reads EDIT.
3. **A frame by lines.** Watch X-POS and Y-POS at the bottom. Move to 20, 20 and click the left button. Move to 100, 20 and click; to 100, 70 and click; to 20, 70 and click; back to 20, 20 and click. Hold the right button to end.
4. **A circle.** Menu **Options > Tracer cercle** (draw circle). The mode word changes to CERCLE. Move to 45, 45, *hold* the left button and drag slowly **to the right and downward**. A circle in a dotted box grows round your starting point; release when it is the size you want. Click the left button to fix the circle, then hold the right button to leave.
5. **A label.** Move to 68, 45 *without clicking* and type `PIECE 1`. Then hold the right button.
6. **Save.** Menu **Fichiers > Sauvegarder image**. The selector offers the current name, PREMIER; press Return.
7. **Leave.** **Menu > Menu 2**, then **Fin > sans sauvegarde image**. The program still asks *Sauvegarder fichier courant* (save the current file?): you have just saved, so click **Annuler**.
8. **Open it again.** Start the program, type `PREMIER` at the first selector and press Return.

## Lines (menu Lignes)

There is no "draw line" command: in EDIT mode, a left click starts a line. Each further click adds a segment from the last point. Hold the right button to end.

| French | Meaning | What it does |
|---|---|---|
| Type ligne | line type | box *Définir type ligne*: solid, dashes, widely spaced dashes, dash-dot |
| Largeur ligne | line width | 0.3 to 4.5 mm, used in steps of 0.3 mm |
| Sélectionner ligne | select line | opens the box *Propriétés ligne* (line properties): click *sans* (none), *électr.* (electrical) or *autres* (other). Lines drawn from then on carry that mark in the file; they look the same |
| Ajuster extrémités | fit ends | on/off: a new point clicked close to the end of an existing line jumps to that end |
| Montrer épaisseur ligne | show line width | on/off: draws wide lines wide on screen. When off, every line looks thin |
| Repères X, Repères Y | X and Y marks | reference lines along X or Y (mode words LIGNE-X and LIGNE-Y) |
| Direction préférent. | preferred direction | on/off: lines are held horizontal or vertical |
| Couper ligne | cut line | click a line (it turns dotted), then click it again: **the whole line is deleted**. In two later tries the line left the screen but was still in the saved drawing: check after reopening |
| Tronquer ligne | trim lines | two clicks, see below |

The type and width stay as set for everything you draw next.

**Trimming two crossing lines to a corner.** Choose *Tronquer ligne*. Click the first line **on the piece you want to lose**, then the second line, again on the piece you want to lose. Both lines are cut back to the point where they cross. For example, with a line from 20,40 to 80,40 and one from 50,20 to 50,60, clicking at 70,40 and then at 50,55 leaves the lines 20,40-50,40 and 50,20-50,40. Use it on lines that really cross.

## Circles, rectangles and arcs (menu Options)

**Tracer cercle** (circle). Move to the centre, hold the left button and drag right and down. A circle in a dotted box grows round the centre; watch it and release at the size you want (a purely sideways drag gives nothing). The radius comes out at about half the distance dragged to the right. Left click to fix it, right button to leave.

**Tracer ellipse.** The same: hold at the centre, drag right and down. The distance dragged in X and in Y gives the two half axes.

**Tracer rectangle.** Hold at the upper left corner, drag to the lower right corner, release, left click, right button.

**Segment de cercle** (part of a circle). First size a circle as above and click. Then hold the left button at the point where the arc starts (a line runs from the centre to the pointer) and drag to where it ends. The status line shows the angle after `DEG :`. Release and left click. The arc runs clockwise.

**Segment d'ellipse** (part of an ellipse). The same, starting from an ellipse.

**Arc de cercle 3 points** (arc through 3 points). Left click at the start, at a point on the arc and at the end, then the right button.

**Arrondir angle** (round a corner). Enter the radius in the box *Rayon pour arrondi angle* (5 mm at first), click OK, then click one line of the corner and then the other. Both lines are shortened to meet the arc.

Circles, ellipses and arcs are made of many short straight lines. Once drawn they are lines like any other: you cannot later pick up a circle as one object with a new radius.

## Hatching (Options > Hachurer)

1. The first box, *Espacement et angle hachures* (hatch spacing and angle), takes an angle from -90 to +90 degrees and a spacing from 0.3 to 4.5 mm; it starts at 45 and 3.0. Click OK.
2. A second box, *Angle et espacement grille* (angle and spacing of the grid), starts at -45 and 3.0. It is the second direction for cross hatching. Click OK, or click **Annuler** to hatch in one direction only.
3. Click a line of the outline. The outline turns dotted and the box *Polygone* asks **OK** or **cont** (continue). Click OK.
4. Click a line of the outline again. The hatching is drawn.

*cont* doesn't make a shape with a hole: clicking an inner rectangle after it brings the message below. If the program cannot follow a closed outline it reports *Polygone incréable* (polygon cannot be made).

## Dimensions (Options > Mesures)

1. In the box *limitation ligne de cote* choose the ends of the dimension line: **Flèche** (arrow), **Tiret** (stroke) or **Aucune** (none).
2. In the box *Chiffres après virgule* choose the number of decimals, 0 to 3. The button *2*, which is highlighted at first, doesn't close the box, and Return then gives a figure with no decimals. 0, 1 and 3 work.
3. Click the first of the two lines to be measured (it turns dotted), then the second. The dimension line appears at the height where you clicked the second.
4. The figure now follows the cross-hair. Click where it is to stand, and only then press the right button.

For example, on a rectangle 20 mm wide, clicking the left side and then the right side gives the figure 20.

With a scale other than 1:1 (Image > Echelle) the status line counts in **m**, and so does the figure: a 40 mm line at 1:10 reads 0.400. With the unit set to Inch/10 the same 40 mm line read 20.000.

The dimension is ordinary lines and lettering. It does not change if you later move or stretch the part.

## Other line constructions (menu Options)

**Ligne de cote** (dimension line helper; mode word AIDE MES). Use it to draw the short lines that stand out from a part before you dimension it: point at a line, hold the left button, move away, release, then left click. A short line at right angles to the first line is drawn. Right button to leave.

**Perpendiculaire/droite** (perpendicular to a straight line) is for a line at right angles to an existing one. **Angle/droites** (angle to a straight line) is for a line at a chosen angle to an existing one; it first asks for the angle in degrees (box *Angle/droites*, *Entrer valeur en degrés*, 45 at first). Both show the mode word ANGLE.

## Windows: moving, copying and changing parts (menu Fenêtre)

**Select first.** In EDIT mode, move to the upper left of the part, hold the left button, drag down and to the right and release. A dotted box surrounds the part and the mode word is FENETRE. Then choose from the menu.

| French | Meaning | How it works |
|---|---|---|
| Effacer contenu | erase contents | erases **at once**, without asking |
| Zoom contenu | scale contents | box *Facteur d'agrandissement fen.*, 0.01 to 9.99 (2.00 at first) |
| Rotation 90 degrés | turn by 90° | the turned part may appear near the top of the view, partly out of sight: drag it back |
| Rotation (en degrés) | turn by any angle | box *Rotation fenêtre, symbole*, value in degrees (45 at first); placed as above |
| Etirer/comprimer | stretch / squeeze | hold on the side of the box, drag, release |
| Distorsion | distort | hold on a corner of the box and drag: the shape leans |
| Symétrie/verticale | mirror about the vertical | flips left to right |
| Symétrie/horizontale | mirror about the horizontal | flips top to bottom |
| Copier | copy (ticked at first) | hold inside the box and drag: a copy follows, the original stays |
| Déplacer | move | with this ticked, dragging moves the part instead of copying it |

Letters are mirrored with their part, but turn only in steps of 90 degrees: after a turn of 30 degrees they move and stay upright.

**Finish every change the same way:** while the dotted box is shown you can still drag it to its place; then **left click to fix it, and only then press the right button**. If you press the right button before the left click, the changed part is thrown away: mirror a part, press the right button at once, and it is gone from the drawing.

Which things a window picks up is set in **Définitions** (menu 2), under *Les manip. de fenêtres n'agissent que sur* (window operations act only on): *Texte* and *Lignes*, both ticked at first. Below them are *Couper* (cut) and *Extrait* (extract, ticked at first).

## Symbols (menu Symboles)

A symbol is a part saved in its own file with the extension `.SYM`.

**Sauvegarder symbole** (save symbol). Select a window round the part, choose the command and give a name in the file selector.

**Charger symbole** (load symbol). In the selector open the folder you want and give the file name **with its extension**, for example `CHAISE.SYM`. Without the extension nothing appears. The symbol comes in a dotted box near the lower left of the view, at the place it had relative to 0,0 when it was saved. Hold inside the box and drag it to its place, release, left click, then right button. When you drag, the lower left corner of the window that was saved goes to where the pointer is. A symbol can be saved with other symbols inside it.

**Effacer symbole** (delete symbol) and **Renommer symbole** (rename symbol) work on symbol files.

Function keys f1 to f5 can hold symbols (*Touches de fonctions pour symboles*). **Etat > Touches de fonction** shows what is on them.

The disk holds these symbol libraries:

| Folder | Contents (file names) |
|---|---|
| ARCHITEC.SYM | furniture, doors, sanitary ware: BAIGNOIR (bath), CHAISE (chair), DOUCHE (shower), ESCALIER (stairs), FOUR (oven), LAVABO (basin), LIT (bed), PORTE_80, PORTEDBL, TABLE, TABOURET (stool), WC, ARM_200 (cupboard) |
| ELECTRIC.SYM | electrical: meters, fuse, switches, lamp, inductor |
| ELECTRON.SYM | electronics: AND, OR, NAND, NOR, INVERTER, AMP_OP, NPN, PNP, NFET, capacitor, battery, potentiometer and more |
| FLUSSDIA.SYM | flow chart shapes (German names) |
| ORGANIGR.SYM | flow chart shapes (*organigramme*) |
| TRACE.SYM | printed circuit layout: DIP_8 to DIP_40, TROU_10 (hole) |

The folder DEMOS holds the sample drawings CHIMIE.000, COTE.000, PLAN.000 and SPACE.000.

## Text

In EDIT mode, move the cross-hair to where the text is to start and type, **without clicking first**. At the normal size the letters are 3 mm apart (the size, 1/4 to 4, multiplies this). Text does not wrap: at the right edge of the view every further character lands on the same spot. Press the right button when you have finished. Return does not end the text; it draws a character. After a left click you are drawing a line, and typing then shows nothing.

Set how new text is written in **Définitions** (menu 2) before you type:

| French | Meaning | Choices |
|---|---|---|
| Rotation jeu de caract. | turn the character set | 0, 90, 180, 270 degrees |
| Symétrie jeu de caract. | mirror the character set | |
| Zoom jeu de caractères | character size | 1/4, 1/3, 1/2, 1, 2, 3, 4 |
| 2ième jeu de caractères | second character set | |

At 90 degrees the text runs upward.

Extra characters: **Control-A to Control-N** type the characters with codes 224 to 239 (Control-A to F give 224-229 and Control-I to N 232-237; Control-G and H give nothing). **Control-Q** puts two arrows on the last line.

**Etat > Jeu de caractères** shows the character set.

## Layers (plans)

GFA-Draft has 10 layers, *Plan 1* to *Plan 10*. Each layer is a drawing file of its own.

- **Image > Sélectionner plan** (select layer) opens *Choix des plans*. Each box shows the file name of that layer; the drawing you opened at the start is in Plan 1. Click an empty box, give a file name in the selector, then click OK.
- **Image > Montrer plans** (show layers) displays the layers. A layer whose file has not been saved yet gives the message *File not found*, so save each layer first.
- **Image > Couleurs des plans** (layer colours) gives each layer a number, 1 at first, which the plotter uses as its pen.

## The whole picture and the view (menu Image)

| French | Meaning | Notes |
|---|---|---|
| Zoom extrait | zoom the view | box *Extrait image, agrandir / réduire* (enlarge / reduce): 4, 3, 2, 1, 1/2, 1/3, 1/4. Choose 1 to return |
| Déplacer | move the picture | under the heading *Modification de l'image entière* (change the whole picture). A box *Déplacer image* asks *Valeur X* and *Valeur Y* in mm (10 and 10 at first); negative values work |
| Effacer image | erase the picture | asks *Effacer image complète*, OK / Annuler |
| Zoom image complète | scale the whole drawing | changes the drawing itself, not just the view. Box *Facteur d'agrandissement image*, 0.01 to 9.99; it scales from the point 0,0 |
| Rotation 90 degrés | turn the whole drawing | it turns about the whole sheet (a point x,y goes to 660-y, x), so a drawing near 0,0 ends up far to the right of the view |
| Quadrillage | grid | *Echelle du quadrillage*: 2, 4, 5, 8, 10, 16, or Annuler |
| Sélectionner plan / Montrer plans / Couleurs des plans | layers | see above |
| Coordonnées | coordinates | *Type de la position*: absolue, relative or distance. Click a choice |
| Inverser | invert the screen | |
| Echelle | scale | *Définir échelle*, 1:1 to 1:1000 |
| Dimensions : pouces/mm | inches or millimetres | switches the status line between mm and Inch/10 |

## Printing (menu 2: Imprimante)

| French | Meaning | Notes |
|---|---|---|
| Taille feuille | sheet size | box *Taille feuille*, *Valeur X* and *Valeur Y*, 10 to 658 mm; 401.0 × 274.0 at first |
| Rotation 90 degrés | print turned by 90° | on/off, ticked when on |
| Offset XY | shift on the paper | -99 to 99 mm |
| Début impression | start printing | box *Démarrer imprimante*, *Arrêt avec touche* (press a key to stop): click OK |
| Densité | print density | box *Densité impression* |
| Montrer épaisseur ligne | print line widths | on/off |
| Couleurs des plans | layer colours | |
| Zoom contenu | print size | enlargement from 0.25 to 9.99 |

Printing goes to the printer port with the printer description held in `GFADRAFT.INS`; the copy described here is set for a **NEC P6** (24-pin) printer, and the mode word shows NEC_P6. If the drawing is too dense for the program's buffer it says *Buffer plein, réduire densité ou couleur* (buffer full, reduce density or colour).

In Hatari, add `--printer FILE` to catch what is sent to the printer in a file.

## Plotting (menu 2: Table trac.)

The items are those of the printer menu without *Densité*. The installed plotter is an **HP 7475** (HP-GL).

1. **Début impression**, then OK in *Démarrer table trac.*
2. Box *Interface*: click **Centronics** (parallel port) or **RS 232** (serial port).
3. After a sheet, the box *Feuille suivante* (next sheet) offers **OK** or **Annuler**. Click one; Return does nothing.

For a serial plotter set the Atari's RS 232 port to **XON/XOFF** handshaking first (READ.ME). The program's message *Objet hors limites* means that something lies outside the limits of the sheet.

## Settings (menu 2: Définitions)

A tick shows that an item is on.

| French | Meaning |
|---|---|
| Supprimer symboles (ticked) | delete symbols |
| Texte, Lignes (ticked) | what window operations act on |
| Couper / Extrait (ticked) | cut / extract, for window operations |
| Offset curseur | cursor offset, 0.25 at first |
| Curseur | cursor |
| Repères | marks |
| Rotation, Symétrie, Zoom jeu de caractères, 2ième jeu | see Text |

## Status (menu 2: Etat, *Visualise* = show)

| French | Shows |
|---|---|
| Touches de fonction | the symbols on the function keys |
| Mémoire restante | free memory |
| Echelle | the scale |
| Jeu de caractères | the character set |

## Setting up printer and plotter: CONFIG.PRG

`CONFIG.PRG` (*G F A - D R A F T Configuration*, version 1.02) writes the choice of printer and plotter into `GFADRAFT.INS`. Its menu bar has **TABLE TR.** (pen plotter), **IMPRIMANTE** (printer) and **FIN** (end). Choose *Instal. Table Tr.* or *Instal. Imprimante* and pick a description file.

The plotter menu opens a selector on the folder `TABLETR`, but on this disk the plotter files are in `PLOTTER`, so GEM first reports that it cannot find the folder. Click OK and go to the `PLOTTER` folder in the selector, or copy it to a folder named `TABLETR`.

- **Plotters supplied** (folder PLOTTER): APPLE_CP, B_1500, CX_6000, C_1603, C_1604, DMP_3, DMP_40, HI_80, HPX_84, HP_7475, KYOCERA, MP_1000, NPR_5000, PIXY_3, PL_1000, PL_22_B, SE_281, SPL_410, VP_6801.
- **Printers supplied** (folder PRINTER): 5520_E, 5520_I, CP_80X, DP_510, EPSON, EPSON_A3, HP_LASER, IBM, IBM_A3, LQ2500, LQ800, ML_182, ML_92, NEC_CP6, NEC_CP7, NEC_P2, NEC_P2C, NEC_P3, NEC_P3C, NEC_P6, NEC_P7, OKI292, OKI293, OKI293_C.

For a device that is not listed, copy the file `EXEMPLE` in the same folder and edit it with any text editor (READ.ME).

## CONVERT.PRG

`CONVERT.PRG` is a separate program on the disk. It shows the title *CONVERT.PRG* and a file selector listing all files. Its own texts mention symbols (*symbole*), but neither it nor the READ.ME says what it converts. Work on a copy of your files if you try it: it can stop with *File not found*.

## Files

| File | What it is |
|---|---|
| name without extension | a drawing, or one layer of a drawing |
| NAME.BAK | the previous version, kept when you save over a drawing |
| NAME.SYM | a symbol |
| GFADRAFT.INS | printer and plotter descriptions, a text file |
| ASCII, ASCII_2 | the two character sets |

**Fichiers** menu:

- **Sauvegarder image** (save drawing): the selector offers the last name used.
- **Charger image** (load drawing): first asks *Sauvegarder fichier courant* (save the current file?), **OK** or **Annuler** (go on without saving).
- **Supprimer fichier** (delete file) and **Renommer fichier** (rename file, box *Nouveau nom de fichier*). Saving or renaming onto an existing name may bring *Ce fichier existe déjà* (this file already exists).

The file selector lists names matching `*.0*`, so drawings you saved without an extension do not show in the list: type their names. To type a new name, first press Esc to empty the field. The sample drawings in DEMOS end in `.000` and do show.

Drawings are compact binary files (the small ones are 512 bytes): the drawing is stored as lines and characters in units of 1/48 mm.

## Things that catch people out

- **Cancel in the first file selector** quits to the desktop.
- **Right button before left click** after a window operation throws the changed part away. Left click first.
- **No circle appears:** drag to the right *and* downward, not straight sideways, and wait for the mode word CERCLE before you start.
- **Couper ligne deletes** the line you click twice. It does not split it.
- **Effacer contenu** asks nothing.
- **Return in a text** draws a character; end text with the right button.
- **Nothing appears when you type:** you clicked first and are drawing a line. Press the right button and type again.
- **A symbol does not load:** type `.SYM` with its name.
- **Boxes that ignore Return** have to be clicked.
- **The view has moved:** read X-POS and Y-POS, or scroll back with the arrows at the right and bottom.
- Line type, line width and text settings stay until you change them.
- Do not use desk accessories with windows while the program runs (READ.ME).
