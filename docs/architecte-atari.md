# Using L'Architecte (ARCOS) (Atari ST, 1987)

[![The plan of a voting booth](pictures/architecte-atari.png)](https://youtu.be/Ec6TPkCTHRY)

L'Architecte, whose files and manual call it **ARCOS**, is an architectural CAD program for the Atari ST with a monochrome
screen. **It is in French**: menus, questions, messages and its manual. This guide gives each word as the program shows it,
with an English translation. You draw floor plans in millimetres; each element also has a bottom and a top height, so the
same plan gives perspective and axonometric views.

There's a [film of drawing a voting booth](https://youtu.be/Ec6TPkCTHRY) in it.

## What it is, and who made it

- No version number, copyright line or author's name is shown by the program. The year in the title is the date of the files
  on the disk (most are dated April 1987).
- A few Dutch words remain in its French texts ("NIEUW", "niet toegestaan", "1, 2, 3, 4 of 5"), so it appears to have been
  translated from Dutch.
- The title blocks in the sample drawings on the disk read "ARKEY CAD programma" and "ARCADE O.HARRIS". That is what the
  samples show; the program itself does not say who wrote it.
- The sample drawings are credited to Reijenga Postma B.V., architects (Voorburg), Hans van Melick, Ledderhof & Enthoven B.V.
  and Brink Air Heating BV (Staphorst).

## What you need, and starting it

- An Atari ST (or an emulator) with a **monochrome** 640 × 400 screen.
- The program's files, all in one folder: `ARCOS.PRG`, `ARCOS.RSC`, `ARCOS.MSG`, `ARCOS.TAB`, `ARCOS.CHR`, and the component
  library `COMPLIB.DIR` + `COMPLIB.ELM`. Start `ARCOS.PRG` by double-clicking it.
- **The desk accessory `DESK1.ACC` on the program disk hangs the start** under EmuTOS: the screen is garbled and the
  program never runs. Work on a copy of the disk and delete `DESK1.ACC`, or rename it (for example to `DESK1.ACX`), before
  starting the machine.

Today it runs in the Hatari emulator with the free EmuTOS 1.4 system: set up a mono ST with 4 MB, copy the disk's files
(without `DESK1.ACC`) into a folder, use that folder as hard disk C:, and start `C:\ARCOS.PRG`. From a command line:

    hatari --machine st --memsize 4 --monitor mono --tos etos512us.img --harddrive FOLDER --auto 'C:\ARCOS.PRG'

## The screen and the mouse

- A menu bar, and under it one framed drawing area. There is no toolbar, no coordinate display and no status line.
- Menus: **Acc** (accessories), **Plan**, **Elem** (elements), **Comp** (components), **Acte** (actions), **Vue** (view),
  **Prsp** (perspective), **Parm** (parameters), **Impr** (print), **Mode**. A menu drops down when the pointer touches its
  title; click an entry. A menu title can stay black after use; this means nothing.
- Points are given by clicking with the left button. Which point the program expects is not written anywhere: follow the
  order given in this guide.
- Questions appear in a one-line box with two buttons, **Oui** (yes, also the Return key) and **Non** (no). Type the answer
  and press Return. Many show the current value as "(RETURN pour 50)" (Return for 50) or "(Soit 0)" (now 0). Yes-or-no
  questions want **J** (Dutch/German-style "yes") or **N**. While a box is open the menus do not respond.
- Distances are millimetres; +X is right, +Y is up. A fresh screen is about 11.5 m wide (about 18 mm per screen dot).
- Clicked points snap to the **precision**, 100 mm at the start (Parm > Precision).
- Small crosses mark reference points (of texts and components).

## A first plan, and its perspective

A room of 5000 × 4000 mm with a 1000 mm door opening, a dimension and a text. Start the program fresh. Positions are screen
dots of the 640 × 400 screen; they only need to be roughly right.

1. **Parm > Haut. elem** (element heights). "Hauteur face inférieure ?" (height of the lower face): `0`.
   "Hauteur face supérieure ?" (height of the upper face): `2500`.
2. **Elem > Ligne/Surf** (line / surface). "Type de trait ?" (line type): `1`. Click at about (347,340), near the bottom,
   a little right of the middle. This is the right side of the door.
3. **Mode > Dépl. clav** (move by keyboard). It asks "Distance en X- direction ? (mm)" and then "Distance en Y- direction ?".
   Answer these five pairs, X then Y, pressing Return after each number:
   `2000` `0`, then `0` `4000`, then `-5000` `0`, then `0` `-4000`, then `2000` `0`.
   To end, press Return on the empty X box and again on the empty Y box.
4. **Elem > Fin Elem.** (end of element). The gap left in the bottom wall is the door.
5. **Parm > Haut. elem**: `0` and `0`, so that what follows is flat.
6. **Elem > Cotations** (dimensions). Click below the left corner, at about (180,370). **Mode > Dépl. clav**: `5000`, `0`,
   then Return on the empty X and Y. **Elem > Fin Elem.** The dimension reads 5000.
7. **Elem > Texte**. Click at (230,230) for the start of the text, then at (400,230) to give its direction.
   "Votre texte ?" (your text?): `SEJOUR 20 m2`. **Elem > Fin Elem.**
8. **Vue > Redessine** (redraw).
9. **Plan > Sauver** (save). In the file selector click drive **C**, press **Esc** to clear the offered name, type `SEJOUR`
   and press Return.
10. **Vue > Diminuer** (shrink) twice, to get room around the plan.
11. **Prsp > Pt. Obs.** (viewpoint): click below the room, at about (320,380). "Hauteur point de vue ? (mm)": `5000`.
12. **Prsp > Pt. Vise** (target point): click in the middle of the room, about (320,214). "hauteur point visé ?": `1000`.
13. **Prsp > Perspect.** The walls appear in perspective with the door gap.
14. **Prsp > Vue plan** (plan view) returns to the drawing.
15. **Plan > Quitter** (quit), answer `j`. The program saves the plan once more, as `SURE`, and returns to the desktop.
16. To get the drawing back, start the program again, **Plan > Ouvrir** (open), click drive **C**, click `SEJOUR.DES` and
    press Return. Steps 10 to 13 give the same perspective again.

## Drawing

### Ending an element

**Every line, surface, volume, circle, dimension and text ends with Elem > Fin Elem.** The manual warns that an element not
ended this way stays on the screen but is not stored in the file. **Mode > Arret oper** (stop the operation) abandons what
is in progress.

### Heights, line types, layers

Set these before drawing; an element takes the values current when it is drawn.

- **Parm > Haut. elem**: bottom and top height in mm.
- **Line type**, asked as "Type de trait ? (1-4 / 5-20)" when you start an element. There are 20 types. The number
  chooses both the style of a line and the hatching of a surface.

| French | English | line types (Ligne/Surf) |
|---|---|---|
| Trait plein | solid | 1 5 9 11 15 19 20 |
| Pointillé | dotted | 2 6 10 12 16 |
| Tiret | dashed | 3 7 13 17 |
| Trait d'axe | centre line (dash-dot) | 4 8 14 18 |

  The manual's list differs: it puts 19 under dashed, and lists 7 also as "invisible". On screen 19 is solid and 7 dashed.

  A **Surf/Vol.** polygon has a solid outline, except with types **5, 14, 15 and 17**, which have **no outline**: they are
  hatching only, and vanish from the plan when hatching is off. With **Parm > Hachures** on (then Vue > Redessine):

| type | hatching | type | hatching |
|---|---|---|---|
| 1 | none | 11 | none |
| 2 | solid black | 12 | solid black |
| 3 | vertical, close | 13 | horizontal, close |
| 4 | vertical, medium | 14 | horizontal, medium (no outline) |
| 5 | vertical, wide (no outline) | 15 | horizontal, wide (no outline) |
| 6 | diagonal `/`, close | 16 | diagonal `\`, close |
| 7 | diagonal `/`, wide | 17 | diagonal `\`, wide (no outline) |
| 8 | diagonal `/`, medium | 18 | diagonal `\`, medium |
| 9 | paired vertical lines, far apart | 19 | paired horizontal lines, far apart |
| 10 | paired vertical lines, close | 20 | paired horizontal lines, close |

- **Parm > Niv. act.** (active layer): the layer new elements go to (118 layers). New elements are on layer 1 at
  the start.

### Lines, walls, surfaces and volumes

| Menu | With top = bottom (flat) | With different heights |
|---|---|---|
| Elem > **Ligne/Surf** | an open broken line | one vertical face per segment: walls |
| Elem > **Surf/Vol.** | a polygon | a solid with that outline and flat bottom and top |

Choose the entry, give the line type, then click the points in turn. For Surf/Vol., click the first point again to close the
outline. Finish with Elem > Fin Elem.

A wall with thickness is drawn as a Surf/Vol. of its footprint, or as two lines. There is no separate wall tool.

### Exact lengths: Mode > Dépl. clav (keyboard moves)

After the first point, choose **Mode > Dépl. clav** and type the distance in X, then in Y, from the last point. It asks again
after every point. Press Return on an empty X box and then on an empty Y box to stop. +Y is up. Type whole millimetres:
fractions are dropped (1234.5 gives 1234).

### Circles and arcs: Elem > Cercle Arc

Circles are made inside a line:

1. **Elem > Ligne/Surf**, line type.
2. Click the first point: the start of the circle or arc.
3. **Elem > Cercle Arc**.
4. Click the centre.
5. For a full circle, click the first point again. For an arc, click its end point, or any point on the line from the centre
   through the end.
6. **Elem > Fin Elem.**

### Text: Elem > Texte

Click where the text starts, click a second point for its direction (to the right for level text), answer "Votre texte ?",
then **Elem > Fin Elem.** Text is in millimetres on the plan, so it shrinks and grows with the view.

A text holds at most 39 characters; typing more keeps overwriting the last one. Accented letters are stored, but the
program's own lettering does not draw them properly, so write without accents.

- **Parm > Taille txt** (text size), before drawing the text: "Taille du texte? (1 - 20, RETURN pour 4)". The number is not
  a smooth scale. Capital letters are about 0.1 m high on the plan with 1 (and 12), 0.2 m with 4 (the setting at the start),
  0.7 m with 8 and 1.4 m with 10 or 20.
- **Parm > Haut. Txt.**: "Hauteur de référence ? (RETURN pour 50)". The manual calls it the height of texts and dimensions,
  but changing it does not change the size of letters on the plan; use Taille txt for that.

### Dimensions: Elem > Cotations

Click the two ends (or click one and give the other with Mode > Dépl. clav), then **Elem > Fin Elem.** A line with arrow
heads is drawn between them with the length in mm.

## Components and libraries

A **component** is a ready-made group (window, door, furniture) kept in a **library**: two files `NAME.DIR` (index) and
`NAME.ELM`. A plan stores only which component is placed where, so **keep the library with the plan**.

### Loading a library: Plan > Bibl. Comp

The selector shows `*.DIR` and offers `COMPLIB`, which is the library in use at the start. Choose a `.DIR` file; a large one
takes several seconds. **Load a project's library before opening its plan**. If a placed component's number is
unknown, load its library.

### Placing a component: Elem > Composants

1. "Numéro du composant ?" (component number?): type it. A number not in the library gives "Le composant n'existe pas !"
   (the component does not exist).
2. Click the position (where the component's origin goes).
3. For types 2 to 5, click a second point: it gives the direction, and for types 3 and 4 also the size (see below).

If "[Cliquer et attendre S.V.P]" (please click and wait) appears, do so.

### Making your own: the Comp menu

1. Load the library that is to receive it.
2. **Comp > Debuter** (begin). "Type de composant (1, 2, 3, 4 of 5) ?" ("of" is Dutch for "or").

| Type | How it is placed |
|---|---|
| 1 | one click: always the same way round and size |
| 2 | two clicks: position, then direction |
| 3 | two clicks: turned, and **stretched along its X** so that its reference length equals the distance between the clicks; Y unchanged |
| 4 | two clicks: turned and enlarged in X **and Y** by the same factor |
| 5 | two clicks: turned, not stretched. You draw it flat; placed, it **stands upright** along the line you give: in the plan it is a line, in perspective the shape. For gables, sloping tops and the like |

3. Click the component's **origin**, the point you will place it by.
4. **For types 2 to 5, click a second point**, the reference point: the direction from the origin to it is the component's
   X axis, and for types 3 and 4 its distance is the reference length (make it, say, the width of the window). If you miss
   this step your next click is taken for it, and the drawing comes out wrong or empty.
5. Draw with the Elem menu, with any heights, line types and layers, ending each element with Fin Elem. You can draw at once;
   choosing **Comp > Dessiner** (draw) here answers "Il y a un composant actif!" (a component is already active). For type 5,
   draw the upright face as you would see it: X along the wall, Y upwards.
6. **Comp > Finir** (finish). "Numéro du composant ?": give a free number. At "Cliquer et attendre S.V.P" press Return, click
   in the drawing and wait. The library files are written at once and the screen is cleared.

**Parm > Comp 5 Hor** (type 5 horizontal), then a redraw, shows placed type 5 components lying flat, as drawn; switch it off
to see them upright again.

*Example* (type 2): a window: heights 0 0, a Surf/Vol. 3000 × 400 as the outline; heights 900 and 2100, a second Surf/Vol. inside it.

If a number exists, the program asks "Existe déjà,écraser (J/N)?" (exists, overwrite?).

## Selecting and changing: the Acte menu

First say what a click selects:

- **Points**: one vertex (in a volume, the two points above each other move together).
- **Elements**: the whole element or component (the setting at the start).
- **Ensemble** (group): everything whose points are in a window given by two points. Crosshair lines and a
  rubber window appear, but Supprimer or Deplacer after marking a window changes nothing: **do not rely on it** and work on
  one element at a time.

Then choose the action, and click a point of the element; an **X** marks it.

| Entry | English | Steps |
|---|---|---|
| Deplacer | move | the point; the new place |
| Rotation | rotate | the point; the centre; a point on the new axis. The picked point turns onto the line from the centre to the last point |
| Miroir | mirror | the point; two points of the mirror line. A line is moved to its mirror image (the original goes). A placed component instead flips across its own direction line, whatever two points are given, and does not move. A question "Combinaison Copie/miroir? (J/N)" (copy and mirror?) exists |
| Copier | copy | the point; the destination |
| Repeter | repeat | the point, click it again; then the questions below |
| Supprimer | delete | the point, click it again to confirm |
| Haut.Type. | height and type | the point, click again; line type, bottom height, top height, layer ("Numéro du niveau"). Return keeps each value. For a component also its number |
| Brise Comp | break up a component | the component's point, click again. Its reference mark goes, and its parts are now separate elements that can be changed or deleted one by one |

**Repeter** asks: "Déplacement en X-direction ? (mm)", then Y and Z, "Angle de rotation ? (degrés)", "Facteur de répétition
(nombre)?" (number of repeats), "Exécution de la commande (J ou N)?" (carry out?). Example: 0, 1500, 0, 0, 2, J makes two
more copies, each 1500 mm further up.

There is no undo.

## View, grid, precision

| Entry | English | What it does |
|---|---|---|
| Vue > Redessine | redraw | draws the same view again; needed after many changes, and it removes remains of boxes |
| Vue > Vue totale | whole view | fits the whole plan on the screen |
| Vue > Diminuer | shrink | zooms out to half the scale |
| Vue > Aggrandir | enlarge | click two opposite corners (crosshair lines follow the pointer): that window fills the screen |
| Vue > Echelle | scale | "Echelle 1:? (RETURN pour 1: 37)" shows the current scale; type another (for example `50`) and the plan is redrawn at it. The manual says it sets the plotter's scale |
| Parm > Dim.Grille | grid size | "Intervalle ? (X, ...)", then Y |
| Parm > Grille o/n | grid on/off | shows the grid as dots |
| Parm > Precision | precision | "Précision ? (X, RETURN pour 100)", then Y: points snap to these steps |

## Layers and the Parm menu

| Entry | English | What it does |
|---|---|---|
| Voir niv | show layer | "Numéro du niveau ?": shows that layer again (then redraw) |
| Cacher niv | hide layer | "Numéro du niveau ?": hides it. The active layer cannot be hidden: "Ce niveau est actif !" |
| Niv. act. | active layer | "Numéro du niveau actif ? (RETURN pour 1)": new elements go there |
| Dim.Grille | grid size | see above |
| Precision | precision | see above |
| Taille txt | text size | 1 to 20, see Text |
| Haut. Txt. | text height | see Text |
| Haut. elem | element heights | bottom, then top |
| Grille o/n | grid on/off | |
| Hachures | hatching | hatches Surf/Vol. polygons according to their type (table above) |
| Point auto | automatic points | ticked at the start; drawing by clicks looks the same with it off |
| Comp 5 Hor | type 5 components horizontal | shows type 5 components flat |
| Texte o/n | texts shown | ticked at the start; off hides all texts |
| Cotes o/n | dimensions shown | ticked at the start; off hides all dimensions |
| Pt ref o/n | reference points shown | ticked at the start; off hides the small crosses. Switch off before opening very large plans |
| Librairie | library | |
| Plan direc | "direct plan" | |
| Voir comp | show component | ticked at the start |

The changes to what is shown take effect at the next **Vue > Redessine**. Librairie, Plan direc and Voir comp change nothing
visible on a small plan. For the disk's layered sample plans, its help file says to switch "Voir comp" off, "Plan direc" and
"Hachures" on, open the plan, and then show and hide layers 21, 100, 101 and 118 (118 holds the component numbers).

## Perspective and axonometry: the Prsp menu

Draw and edit only in the plan view. Choose where you look from and at, then a view.

| Entry | English | Use |
|---|---|---|
| Pt. Obs. | viewpoint | click the observer's position in the plan, give "Hauteur point de vue ? (mm)" |
| Pt. Vise | target | click the point looked at, give "hauteur point visé ?" |
| Centre | centre | click a point and give "Hauteur du centre ? (mm?)": it moves the picture on the screen (clicking to the right of the room moves the picture left) |
| Angle vue | angle of view | "Angle de vision ? (degrés)", like a camera lens: `30` gives a close, large picture, `90` a small wide one. **Always type a number** (see below) |
| Vue plan | plan view | back to drawing, fitted to the screen. A scale set with Vue > Echelle is lost, so set it again |
| Perspect. | perspective | lines run to vanishing points |
| Axono. | axonometry | parallel lines, seen in the same direction |
| Origine | origin | click a point in the plan (a cross marks it); the manual does not explain it |
| Sauver vue | save view | "Nom de la vue ?": saves the perspective on screen as **a new flat plan**, `NAME.des` + `NAME.elm`, made of lines. Open it with Plan > Ouvrir to add dimensions or details, or to plot it |

Vertical walls appear only for elements that were given two different heights.

**The hang:** if "Angle de vision ?" is answered with an empty Return and Perspect. is chosen next, the screen goes blank, the
menus stop answering and the machine must be restarted; unsaved work is lost. If you have pressed Return on the empty box,
choose Angle vue again **and type a number** (for example `60`) before any view; then Perspect. works normally.

## All the menus

| Menu | Entries (French: English) |
|---|---|
| Acc | L'Architecte: the desk-accessory and "about" menu; choosing it shows nothing |
| Plan | Sauver: save · Ouvrir: open · Nouv. Plan: new plan · Bibl. Comp: component library · Metrer: quantities · Quitter: quit |
| Elem | Surf/Vol.: surface or volume · Ligne/Surf: line or vertical surfaces · Cotations: dimensions · Texte: text · Cercle Arc: circle, arc · Composants: place a component · Fin Elem.: end the element |
| Comp | Debuter: begin · Dessiner: draw · Finir: finish |
| Acte | Points · Elements · Ensemble: group · Deplacer: move · Rotation: rotate · Miroir: mirror · Copier: copy · Repeter: repeat · Supprimer: delete · Haut.Type.: height and type · Brise Comp: break up component |
| Vue | Redessine: redraw · Vue totale: whole view · Diminuer: shrink · Aggrandir: enlarge · Echelle: scale |
| Prsp | Pt. Obs.: viewpoint · Pt. Vise: target · Centre · Angle vue: view angle · Vue plan: plan view · Perspect.: perspective · Axono.: axonometry · Origine: origin · Sauver vue: save view |
| Parm | see "Layers and the Parm menu" |
| Impr | Imprimante: printer · Plotter |
| Mode | Dépl. clav: move by keyboard · Arret oper: stop the operation |

## Files

| File | Content |
|---|---|
| `NAME.des` + `NAME.elm` | a plan: `.des` (480 bytes) holds only the layer table (which layers are hidden), `.elm` the elements (mm, with heights) |
| `NAME.DIR` + `NAME.ELM` | a component library |
| `NAME.plt` | plotter file, HP-GL text |
| `SURE.des` + `SURE.elm` | safety copy ("sûreté") of the last plan |

- **Plan > Sauver**: the selector shows `*.DES` with the name `NIEUW` (Dutch: "new") offered. Press **Esc** to clear it, or
  the plan is saved as NIEUW. An existing name asks "Le fichier existe déjà,écrasement ?(J ou N)?" (overwrite?).
- The selector may show drive **A:** the first time: click the drive you want before typing the name.
- **Plan > Ouvrir** opens a plan fitted to its points, so an arc, a component or large text can be cut off; **Vue > Diminuer**
  (once or twice) shows it all. The scale, zoom, grid, precision, text size, heights, hatching and
  perspective settings are **not saved** with it; set them again.
- **Plan > Nouv. Plan** saves the plan on screen as `SURE` and clears the screen, **without asking**.
- **Plan > Quitter** asks "Voulez-vous arreter ? (J ou N)" (do you want to stop?). The manual says the plan is saved as
  `SURE` first.
- **Plan > Metrer** (quantities) asks "Nom du fichier de produit ?" (the materials file) and then "Nom de la vue
  d'ensemble ?" (name of a saved overall view). Without such a file it says "Pas de fichier de produit avec ce nom !". The
  manual says the project's `.DIR` is wanted.
- There is no import or export of other drawing formats; the only other output is the plotter file.

### The other programs on the disk

- `ARCOSBIB.TOS`: makes a new, empty component library ("Donnez un nom pour la bibliotheque ?").
- `ARCOSMAT.TOS`: the materials price list for quantities (load, add or change, delete, list, save; codes, descriptions,
  unit prices and VAT). The file `PRT:` on the disk is such a listing, headed "ARCMETRE: Liste des materiaux".
- `ARCOSUTI.TOS`: a utility for the components in a library.

### Sample drawings on the disk

`RPDEMO` (library `RPLIB`; plans `REZ` ground floor, `ETAGES` upper floors, `FACADE`, `PERSP` a site in 3D) and `FACADES`
(library `FACADBIB`, plan `FACADES`). Load the folder's library first, then the plan. For FACADES, the disk's help says to
set the text height to 300 mm, choose the layers of the façade you want and hide layer 2 (the site plan) before a
perspective. The help also describes folders `H.V.A.C.`, `ELECTRON` and `PLOT` that are not on this disk.

## Plotting and printing

- The plot is of the view on screen: what is outside it is cut, and hidden layers are left out. Zoom out first.
- **Impr > Plotter** asks "Nom du fichier à plotter ?" (name of the plot file) and writes `NAME.plt` in HP-GL (commands SP,
  PU, PA, PD, AA, SI, LB; pens differ between walls and dimensions, texts are plotter lettering). Heights do not go into it:
  it is the drawing as flat lines.
- To plot on a real HP A3 plotter, first send it `ARCOSPEN` (felt-tip pens) or `ARCOSPLU` (ink pens, at a lower speed), then
  the `.plt` file; connect the plotter to the modem port.
- **Impr > Imprimante** sends the view on screen to a dot-matrix printer. **Alternate + Help** prints a copy of the
  screen at any time.

## Keys

| Key | Use |
|---|---|
| Return | answers a box (Oui), or takes the chosen file in the selector |
| Esc | clears the line you are typing in (file name) |
| J / N | yes / no |
| Alternate + Help | screen copy to the printer |

Everything else is done with the mouse and menus.

## Messages

Questions and alerts.

| French | English |
|---|---|
| Intervalle ? (X, RETURN pour …) / (Y, …) | grid spacing in X / Y? |
| Précision ? (X, RETURN pour …) / (Y, …) | snap step in X / Y? |
| Hauteur de référence ? (RETURN pour …) | reference (text) height? |
| Hauteur face inférieure ? / supérieure ? | height of the lower / upper face? |
| Hauteur face de référence ? | height of the reference face? |
| Taille du texte? (1 - 20 …) | text size? |
| Type de trait ? (1-4 / 5-20) | line type? |
| Distance en X- direction ? / Y- (mm) | distance in X / Y? |
| Déplacement en X-direction ? / Y / Z (mm) | offset in X / Y / Z? |
| Angle de rotation ? (degrés) | rotation angle? |
| Facteur de répétition (nombre)? | number of repeats? |
| Exécution de la commande (J ou N)? | carry out the command? |
| Combinaison Copie/miroir? (J/N) | copy and mirror together? |
| Déplacement de niveau ? (No du niveau) | move to which layer? |
| Numéro du niveau: / ? | layer number? |
| Numéro du niveau actif ? | active layer number? |
| Ce niveau est actif ! | that layer is the active one |
| Nom du dessin ? | name of the drawing? |
| Pas de dessin à ce nom ! | no drawing of that name |
| Mauvais nom de dessin ! | bad drawing name |
| Le fichier existe déjà,écrasement ?(J ou N)? | the file exists, overwrite? |
| Numéro du composant ? | component number? |
| Type de composant (1, 2, 3, 4 of 5) ? | component type? |
| Le composant n'existe pas ! | no such component |
| Il y a un composant actif! | a component is being made |
| Pas de composant actif! | no component is being made |
| Existe déjà,écraser (J/N)? | exists, overwrite? |
| Nom bibliothèque de composants ? | name of the component library? |
| Pas de bibliothèque à ce nom ! | no library of that name |
| Buffer composants rempli ! | the component memory is full |
| Mémoire remplie,réduire le dessin ! | memory full, make the drawing smaller |
| Effacer les points de références niet toegestaan! | erasing reference points is not allowed |
| Cliquer et attendre S.V.P | click and wait, please |
| X - Point de vue ? / Y - / Hauteur point de vue ? | viewpoint X / Y / height |
| X - Point visé ? / Y - / hauteur point visé ? | target X / Y / height |
| X - Centre ? / Y - / Hauteur du centre ? | centre X / Y / height |
| Angle de vision ? (degrés) | angle of view? |
| X - Origine ? / Y - Origine ? | origin X / Y |
| Nom de la vue ? | name of the view? |
| Nom de la vue d'ensemble ? | name of the overall view? |
| Echelle 1:? (RETURN pour 1:…) | scale 1: ? |
| Nom du fichier de produit ? | name of the product (materials) file? |
| Pas de fichier de produit avec ce nom ! | no product file of that name |
| Nom du fichier à plotter ? | name of the plot file? |
| Voulez-vous arreter ? (J ou N) | do you want to quit? |

## Traps

- `DESK1.ACC` from the program disk hangs the start: remove or rename it.
- An element not ended with **Elem > Fin Elem.** is not kept.
- Points snap to 100 mm until you change Parm > Precision. For exact sizes use Mode > Dépl. clav.
- In the save selector, clear `NIEUW` with Esc and check the drive.
- **Plan > Nouv. Plan** clears without asking (the old plan is in `SURE`, until the next one replaces it).
- A plan that uses components needs its library.
- A component of type 2 to 5 needs two clicks (origin and reference point) before you draw it.
- If an error makes a question box come back again and again, click **Non**.
- Never leave "Angle de vision ?" empty: the next perspective hangs the program.
- Surfaces of types 5, 14, 15 and 17 are invisible unless Parm > Hachures is on.
- Ensemble (window selection) does not move or delete anything.
- There is no undo; save often.
