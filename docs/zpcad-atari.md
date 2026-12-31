# Using ZPCAD V1.00 (Atari ST, 1990)

[![A yoke for carrying milk pails](pictures/zpcad-atari.png)](https://youtu.be/frlETo4erTI)

ZPCAD is a 2D drawing program for the Atari ST with a high-resolution monochrome screen, written by Burkhard E. Strauß (ZP Systems, Aachen). Its own start screen calls it free software: copy the original disks and archives unchanged and free of charge; the author keeps the ownership. The screen texts, menus and documentation are in German. This guide gives every German name as the screen shows it, with the English meaning.

It draws lines, points, circles, ellipses, arcs, text and hatching on 24 layers plus sub-drawings ("Details"). You work it in two ways at once: with a panel of picture buttons on the right, and by typing commands in a C-like language (called C--) on a command line at the bottom. Extra commands (dimensioning, mirroring, rotating, text frames and more) come in loadable command sets, and you can write your own.

There's a [film of drawing a milk-pail yoke](https://youtu.be/frlETo4erTI) in it.

## Getting it running

The program is distributed as public-domain disk 398 of an Atari ST PD series. On that disk `CAD.TOS` is a self-extracting LZH archive; `DOC_1.TOS` and `DOC_2.TOS` are archives of the same kind with the documentation (as TeX DVI files).

1. Unpack `CAD.TOS` on an ST (run it) or on a PC with an LZH tool (`lha x CAD.TOS`). You get a folder `ZPCAD`.
2. Put that folder in the root of the ST's drive C:, so that the program is `C:\ZPCAD\ZPCAD.PRG`. Its configuration file names that path.
3. Start `ZPCAD.PRG` from inside the folder.

It runs in the Hatari emulator set to a plain ST with a monochrome monitor (640x400), 4 MB of memory, a folder of your PC as hard disk C:, and EmuTOS 1.4 as the operating system:

`hatari --machine st --monitor mono --memsize 4 --tos etos512us.img --harddrive YOURFOLDER --auto 'C:\ZPCAD\ZPCAD.PRG'`

At start the program loads two command sets, `BASIC.ZBS` and `TEXT.ZBS`, and shows a welcome text. The text stays until the drawing is redrawn: click the top left button of the panel (full view).

To leave the program, type `EXIT` on the command line and press Return. It must be exactly these four letters, nothing else, not even a semicolon. If something is unsaved, a box says `DATEIEN VERÄNDERT UND NICHT GESICHERT:` (files changed and not saved) and names them. **The thick button is `PROGRAMM VERLASSEN` (leave), so pressing Return throws the changes away**; click `ABBRUCH` (cancel) to go back and save.

## The screen

- **Top line (status line):** on the left the current function or `MENÜAUSWAHL` (menu choice), in the middle what the two mouse buttons do at this moment (for example `|PUNKT|ABBRUCH|`, point / cancel), on the right the pointer's coordinates.
- **Drawing area:** the large white field. The origin (0,0) is in the middle, x grows to the right, y grows upwards. A new drawing shows about x -784 to 784 and y -500 to 500.
- **Command line:** at the bottom, between `»` and `«`. Just start typing and press Return. It holds 120 characters and keeps a history of 20 lines.
- **Button panel:** at the right. The upper half is the main menu and is always there. The lower half shows one of nine sub-menus, chosen with the two rows of menu buttons in the middle.

Every button can do one thing with the **left** mouse button and often another with the **right** one. Every button function also has a command name that can be typed. A **double click** on a button opens a help form about it (`MENÜ HILFE`). The **Help key** opens `KOMMANDOHILFE` (command help): a list of names, a field `Auswahl:` (selection) and buttons for system variables (`SYSTEMVARIABLEN`), system functions (`SYSTEMFUNKTIONEN`) and the command sets; `HILFE` shows the text, `ENDE` closes.

In dialog boxes nothing else reacts until the box is closed. Return presses the button with the thick frame. In forms, a button with an underlined letter can be pressed with Alternate and that letter.

## The command line and the keyboard

- Type and press Return. The line is one line of a 20-line editor, so the last 19 commands can be fetched back, changed and run again; after a command has run, the history is kept in the order of execution. The editing keys are the same as in form fields and are tabulated in appendix A of the command language reference.
- A command with no arguments still takes brackets: `ALLDELETE()`. Many functions have several forms and pick one by the number of arguments; `MOVE_TRANSLATE()` uses two selected points, `MOVE_TRANSLATE(100,20.5)` the numbers.
- Decimals are written with a point, not a comma.
- **Help** opens the command help; if the cursor in the command line is on or just behind a name, that name is filled in, so Return shows its parameters.
- Keys used elsewhere: **Esc** clears the line or a name field; **Insert** and **Esc** / ClrHome stand in for the mouse buttons while drawing with the crosshair; **Alternate**+underlined letter presses a form button.
- Error messages come as boxes: operating errors (wrong or missing selection), command line errors, and input/output errors (wrong file, full disk). Close them with Return.

## Your first drawing

This walk-through makes a plate with a hole and a caption, saves it, and opens it again. Type each line exactly and press Return after it.

1. Start ZPCAD and wait until the welcome text is on the screen.
2. Clear the drawing area: type `ALLDELETE()`. (The welcome text disappears too.)
3. Draw the plate: `RECTANGLE(-300,-200,300,200)` (two opposite corners).
4. Draw the hole: `CIRCLE(0,0,100)` (centre x, centre y, radius).
5. Make the lettering bigger, because the standard height 5 is too small to read: `TEXTSIZE(40)`
6. Add the caption: `TEXT("PLATE 600 x 400",0,-300)`. The position is the left end of the text's base line.
7. Save: click the `I/O` button (second of the two buttons in the middle of the panel's right side). The form `EIN- / AUSGABE` (input / output) opens. The row `ZEICHNUNG` (drawing) is already marked. Click `SPEICHERN ALS` (save as).
8. In the file selector press **Esc** to empty the name field, type `PLATE`, press Return. The program adds `.ZNG`.
9. It asks `PFAD ÜBERNEHMEN?` (keep this name for the drawing?): press Return for `JA` (yes). The form closes and you are back in the drawing.
10. Leave with `EXIT`, then start ZPCAD again.
11. Open: `I/O`, row `ZEICHNUNG`, button `LADEN` (load), press Esc, type `PLATE`, press Return. The form closes and the plate, the hole and the caption are back.

If the file selector does not react to the keys and stays open, do step 11's Esc, name and Return once more.

## How to work: the ideas behind it

- **Select first, then act.** Construction, trimming, transforming, deleting, grouping, hatching and dimensioning all work on objects you have selected beforehand. Selected objects are drawn dotted.
- **The order of selection counts.** "The last selected line", "from, to" and similar mean the order in which you picked them.
- **Points are construction aids.** A point shows as a small `+`. You place points, select them, and let a function make lines or curves from them. Points are saved with the drawing but are not listed in the plain-text export, and one button removes them all.
- **Angles are in radians** (a right angle is 1.5708; you can write `PI/2`), except where noted: the angle fields of the hatch and text menus show degrees, and `COPY_ROTATE` and its relatives take degrees.
- **Attributes stay set.** Pen, line type, justification, layer, text size and font apply to everything you make from then on.
- **The command line is a program line.** Commands are C-like: a name, brackets, values separated by commas, text in double quotes. Assignments work too (`SH_DIST=40`). Command names and system variables are written in capitals.

## Entering objects by typing

| type this | you get |
|---|---|
| `POINT(x,y)` | a construction point |
| `LINE(x1,y1,x2,y2)` | a line |
| `RECTANGLE(x1,y1,x2,y2)` | four lines between two opposite corners |
| `CIRCLE(x,y,r)` | a circle |
| `CIRCLEARC(x,y,r,u,v)` | an arc from angle u counter-clockwise to angle v |
| `ELLIPSE(x,y,a,b,w)` | an ellipse with radii a and b, turned by w |
| `ELLARC(x,y,a,b,w,u,v)` | part of an ellipse, from u to v |
| `TEXT("words",x,y)` | text in the current size and font, starting at x,y (the left end of its base line) |
| `TEXTSIZE(h)` | sets character height and width |

Examples: `CIRCLEARC(0,0,250,0,1.5708)` is a quarter circle; `ELLIPSE(0,0,400,200,0.5236)` is an ellipse tilted by 30 degrees; `ELLARC(0,0,400,200,0,0,4.7124)` is three quarters of one.

## Main menu (upper half of the panel)

The buttons are listed by row from the top, left to right. Each row of the main menu has up to four buttons.

### View and sub-drawings (top row)

| button | left mouse button | right mouse button |
|---|---|---|
| 1 | `VOLLBILD ANZEIGEN` (full view), `FULL()`: the whole drawing area; forgets all zoom steps | `ALLE EBENEN ZEIGEN` (show all layers), `SHOWALL()`: full view, switches on every layer that holds objects and switches the others off |
| 2 | `ZOOM IN`, `ZOOM()` | `ZOOM OUT`, `UNZOOM()`: back to the previous view |
| 3 | `DETAIL ÖFFNEN` (open detail), `OPENDETAIL()` | `DETAIL SCHLIEßEN` (close detail), `CLOSEDETAIL()` |
| 4 | `NEU ZEICHNEN` (redraw), `REDRAW()` | `KONSTRUKTIONSPUNKTE ENTFERNEN` (remove construction points), `RMPOINTS()`: deletes all points and redraws |

**Zooming** is done with the mouse. After `ZOOM IN` click one corner (`ECKPUNKT #1`), then the other (`ECKPUNKT #2`). A frame in the shape of the screen appears with `|ZOOM|NEU|`: a further left click zooms, the right button starts the frame again. Zoom steps are stacked, so `ZOOM OUT` walks back through them.

### What gets selected (second to fourth row)

`OBJEKTSELEKTION FENSTER` (select by window) and `OBJEKTSELEKTION PEILEN` (select by aiming) are the two buttons of the first switch:

- **Aiming** (the default; status `OBJEKTSELEKTION [PEILEN]`): a small square follows the mouse. Left click selects the first object found in it, right click deselects. Shift with left or right button makes the square larger or smaller.
- **Window** (`[FENSTER]`): hold the left button, drag a rectangle and release; everything inside is selected. The right button deselects the same way.

The other switches say which kinds of object a selection may catch. On each, the left mouse button switches the kind on, the right button off: `DETAILS` (sub-drawings), `PUNKTE` (points), `LINIEN` (lines), `GRUPPEN` (groups: picking one member takes the whole group), `SCHRAFFUREN` (hatchings), `ELLARCS` (circles, ellipses and arcs), `TEXT`. Their names read `... SELEKTIEREN` (select) and `... NICHT SELEKTIEREN` (do not select). If something refuses to be picked, look here first.

`ALLES SELEKTIEREN` (select all, `ALLSELECT()`) on the left and `ALLES DESELEKTIEREN` (deselect all, `ALLDESELECT()`) on the right act on all visible objects. In full view they also catch "lost" objects that lie outside the drawing area.

### Groups, details, deleting (the row below)

| button | left | right |
|---|---|---|
| 1 | `OBJEKTGRUPPE BILDEN` (make group), `GROUP()` | `OBJEKTGRUPPE AUFLÖSEN` (dissolve group), `UNGROUP()` |
| 2 | `DETAIL ERZEUGUNG` (make detail), `DETAIL()` | no function |
| 3 | `SELEKTIERTE OBJEKTE LÖSCHEN` (delete selected), `DELETE()` | `ALLE OBJEKTE LÖSCHEN` (delete all visible), `ALLDELETE()` |
| 4 | `GELÖSCHTE OBJEKTE WIEDERHOLEN` (bring back deleted), `UNDELETE()` | `ENDLAGERUNG NORDSEE` ("final disposal in the North Sea"), `NORTHSEA()` |

- A **group** only matters for selecting: pick one member and all are selected. Points are never grouped; all members of a group are on the same layer.
- **Deleting** puts objects in a bin. `UNDELETE` undoes the last delete action, and the last five are kept. `NORTHSEA()` empties the bin for good after asking `SOLLEN ALLE IN DEN MÜLLEIMER GEWORFENEN OBJEKTE ENDGÜLTIG GELÖSCHT WERDEN?` (`JA` yes / `NEIN` no). There is no other undo.

### Details (drawings inside the drawing)

A detail is a small drawing placed in the big one, with its own contents.

1. Make at least three points where its frame should be and select them.
2. Press `DETAIL ERZEUGUNG`. The detail appears as a box crossed by its diagonals.
3. Put things in it: select objects **and** the detail, then press `TRANSFER -> DETAIL` in the transformation menu.
4. To edit it, select the detail and press `DETAIL ÖFFNEN` (or type `OPENDETAIL()`): the screen now shows only its contents, which you draw and delete as usual. `DETAIL SCHLIEßEN` or `CLOSEDETAIL()` returns to the parent drawing, which the help calls the "mother drawing". The drawing can't be saved while a detail is open (`ES SIND NICHT ALLE DETAILS GESCHLOSSEN`).

With no detail selected, `DETAIL ÖFFNEN` answers `ES KONNTE KEIN SELEKTIERTES DETAIL GEFUNDEN WERDEN.` (no selected detail found).

### Menu buttons

The two buttons in the middle of the panel are `EIN- / AUSGABE FORMULAR HOLEN` (`I/O`, the file form) and `BEDIENUNGSANLEITUNG` (`HELP`, built-in instructions). The two rows under them bring up the sub-menus in the lower half:

| upper row | `PLOTTERMENÜ` (plot) | `BILDEBENENMENÜ` (layers) | `SCHRAFFURMENÜ` (hatching) | `BEFEHLSSATZMENÜ` (`EXT CMD`, command sets) |
|---|---|---|---|---|
| lower row | `KONSTRUKTIONSMENÜ` (construction) | `LINIENATTRIBUTEMENÜ` (line attributes, `ATT`) | `TEXTMENÜ` (text) | `MENÜ AFFINE TRANSFORMATION` |

## Construction menu (KONSTRUKTIONSMENÜ)

### Drawing with the mouse (top two rows)

The status line always says what the next click will do. The right button cancels or starts a new chain; press it again to leave.

| button | function | how |
|---|---|---|
| `Punkt` | point, `FREEPOINT()` | each left click sets a point |
| `Polygon` | connected lines, `FREEPOLYGON()` | click corner after corner; right = start a new chain, right again = leave |
| `Freihand-Kurve` | freehand curve, `FREEBEND()` | hold the left button and move; the curve is stored as short lines, without grid snap. Only the right button leaves |
| `Kreis` | circle, `FREECIRCLE()` | click the centre (`MITTELPUNKT`), then a point on the rim (`RADIUS`) |
| `Geschlossenes Polygon` | closed polygon, `FREECPOLYGON()` | click the corners, right button closes it |
| `Rechteck` | rectangle, `FREERECTANGLE()` | two opposite corners |
| `Strahlen` | rays, `FREEBEAMS()` | click the common start, then each end; right = new start |
| `Ellipse` | ellipse, `FREEELLIPSE()` | centre, then one point whose x and y distances give the two radii. A point level with the centre gives a flat ellipse that looks like a line |

In these modes the pointer is a large crosshair that jumps on a grid (30 units in a new drawing). It can be driven from the keyboard: arrow keys move one step, Shift with arrows ten steps, **Insert** is the left button, **Esc** the right button (the help also gives ClrHome). **Help** draws the grid points until the next redraw. `RASTER()` sets the grid.

### Construction from selected objects: POINT

Select the input objects, then press the button.

| button | select | result |
|---|---|---|
| `MITTELPUNKT KONSTRUIEREN` `CENTERPOINT()` | a circle, ellipse or arc | its centre |
| `BRENNPUNKTE KONSTRUIEREN` `FOCUSPOINTS()` | an ellipse or arc | its two foci |
| `TANGENTIALPUNKTE KONSTRUIEREN` `TANGENTPOINTS()` | a point, then an ellipse | the points where tangents from your point touch |
| `TEILUNGSPUNKTE KONSTRUIEREN` `DIVIDE(N)` | two points | points dividing the distance into N parts. A box asks `TEILEN DURCH:` (divide by), filled with `2`; **erase the 2 before typing**, or your digit is appended to it |
| `LOTFUßPUNKT KONSTRUIEREN` `PERPPOINT()` | a point and a line | foot of the perpendicular |
| `SCHNITTPUNKT L/L KONSTRUIEREN` `LL_POINT()` | two lines | intersection of the straight lines |
| `SCHNITTPUNKT L/E KONSTRUIEREN` `LE_POINTS()` | a line and a circle/ellipse/arc | intersection point(s) |
| `SCHNITTPUNKT E/E KONSTRUIEREN` `EE_POINT()` | two arcs and a point near the wanted intersection | that intersection |

### Construction: LINE

| button | select | result |
|---|---|---|
| `PAARWEISE LINIEN ERZEUGEN` `PAIRLINES()` | points | joined in pairs |
| `POLYGON ERZEUGEN` `POLYGON()` | points | all joined in a row |
| `POLYGON (GESCHL.) ERZEUGEN` `CPOLYGON()` | points | joined in selection order and closed |
| `RECHTECK ERZEUGEN` `RECTANGLE()` | two points | rectangle parallel to the axes |
| `LOTLINIE KONSTRUIEREN` `PERPLINE()` | a point and a line | perpendicular from the point to the line |
| `TANGENTEN KONSTRUIEREN` `TANGENTLINES()` | a point and an ellipse | the two tangents |
| `PARALLELE KONSTRUIEREN` `PARALLEL()` | a line and a point | parallel of the same length through the point |
| `RECHTECK KONSTRUIEREN` `TRECTANGLE()` | a line and a point | a rectangle with one side on the line and the opposite side through the point |

### Construction: ELLARC (circles and ellipses)

| button | select, in this order | result |
|---|---|---|
| `KREIS KONSTRUIEREN M/R` `CR_CIRCLE()` | centre point, rim point | circle |
| `KREIS KONSTRUIEREN P/P/P` `PPP_CIRCLE()` | three points | circle through all three |
| `ELLIPSE KONSTRUIEREN M/C/C` `CC_ELLIPSE()` | centre, ends of two conjugate radii (for an upright ellipse: end of the horizontal and end of the vertical radius) | ellipse |
| `ELLIPSE KONSTRUIEREN B/B/P` `BBP_ELLIPSE()` | the two foci, then a point on the curve | ellipse |

### TRIM (bottom row)

Four buttons, seven functions.

| button | mouse | function | select, in this order | result |
|---|---|---|---|---|
| 1 | left | `EINZELNE LINIE TRIMMEN` `LINETRIM()` | the line to trim, then the guide line | if the lines cross on the first line, it is split there; if not, it is lengthened to the crossing |
| 1 | right | `LINIENENDPUNKT VERLEGEN` `LPOINTMOVE()` | a line, the end point to move (a point placed on it), the new point | the end moves |
| 2 | left | `ZWEI LINIEN TRIMMEN` `XLINETRIM()` | two lines | each is split at, or lengthened to, the common crossing |
| 3 | left | `ELLIPSE TRIMMEN` `ELLARCTRIM()` | a circle or ellipse and two points | the arc from the first to the second point, counter-clockwise. With only an arc selected: it becomes a full ellipse again |
| 3 | right | the same with radii, `LELLARCTRIM()` | the same | the arc plus two lines from its ends to the centre (a sector) |
| 4 | left | `ELLIPSE AUFTEILEN` `XELLARCTRIM()` | an ellipse and some points, **picked counter-clockwise** round the centre | the ellipse is cut into arcs on the rays through the points |
| 4 | right | the same with radii, `LXELLARCTRIM()` | the same | arcs plus the radius lines |

**Trap:** the radius lines made by the two "with radii" functions come out with meaningless pen, line type and justification values. They look normal on the screen. Before plotting, select them and give them proper attributes (see the attribute menu), and save first: plotting a drawing that still had such lines once crashed the program with a bus error.

## Line attribute menu (ATT)

Lines, arcs, texts, hatchings and details carry three attributes. New objects get the current settings.

- **Pen** (`STIFTINDEX`, 8 pens): which plotter pen draws it, for colours or widths. Keys 1-8; variable `LA_PEN` = 0-7.
- **Line type** (`LINIENTYP`, 8 types, for example dashed): keys 1-8; variable `LA_TYP` = 0-7. What each pen and type looks like on paper is set in the plotter format.
- **Justification** (`JUSTIERUNG`): whether a thick line is centred on the geometry, shifted right/up/outwards, or left/down/inwards. Variable `LA_JUST` = 0, 1 or -1. The help says the plotter driver of this version does not use it yet.

Note the counting: the screen says 1-8, the variables 0-7. Each attribute has a switch (left button on, right off; `LA_SWPEN`, `LA_SWTYP`, `LA_SWJUST`) that decides whether it takes part in the four functions below.

| button | left | right |
|---|---|---|
| `ATTRIBUTE ERMITTELN` `LAGET()` | take the current settings from the last selected object | |
| `ATTRIBUTE SETZEN` `LASET()` | give the selected objects the current settings | |
| `ATTRIBUTABHÄNGIG SELEKTIEREN` `LASELECT()` / `... DESELEKTIEREN` `LADESELECT()` | select all objects with these attributes | deselect them |
| `ATTRIBUTABHÄNGIG NEUZEICHNEN` `LADRAW()` / `LAUNDRAW()` | redraw showing only objects with these attributes | show only all the others |

After a filtered redraw the screen no longer shows everything: press `NEU ZEICHNEN` afterwards. Two further keys open the line-type and pen forms of the plotter format.

## Layer menu (BILDEBENENMENÜ)

There are 24 layers. The menu shows them as `01`-`20` and four extra ones `S1`-`S4`; commands number them 0-23 (screen `01` is 0, `S1` is 20). Each layer has two keys: the left one makes it the **current** layer for new objects (`ACTIVATEPLANE(n)`), the right one switches it visible (left button, `SHOWPLANE(n)`) or hidden (right button, `HIDEPLANE(n)`). The left two columns are layers 01-10, the right two 11-20.

Take care that the current layer is visible; the program does not check. `ALLE EBENEN ZEIGEN` (right button of full view) switches on exactly the layers that hold objects. If the variable `PS_REDRAW` is 0, switching a layer does not redraw. Hidden objects are not selected by `ALLSELECT()`.

To move objects to another layer, make that layer current, select them and press `EBENENTRANSFER` in the transformation menu.

## Hatch menu (SCHRAFFURMENÜ)

To hatch an area, select the lines and arcs that bound it, then press `SCHRAFFUR ERZEUGEN` or type `SHADE()`.

- Holes: select the border of the hole as well and it is left free.
- The boundary must be closed. Gaps up to `SH_EPSILON` (0.01) are accepted. Do not use lines that stick out beyond the corners.
- Line spacing `SH_DIST` and angle `SH_ANGLE` (0.785 = 45 degrees). The menu has a field for each; the angle field shows degrees.
- One hatch line passes through the origin, or through a point if one is selected.
- The hatch layer in use must be visible, or there is no hatching.
- Type `ALLSELECT()` and `SHADE()` as two separate commands.
- A hatching on `S1`-`S4` can't be grouped with lines on another layer. Switch the hatch layers off first with `SHPLANE(-1)`.
- Hatching takes time: wait for it before typing. A mouse button stops it, useful if the spacing was set to 0 by mistake.
- The keys `S1`-`S4` send new hatchings to one of these four layers, so that they can be hidden quickly; the right button switches this off and hatchings go to the current layer.

`MAKESHADE()` does something else: it turns the selected lines themselves into one hatching object.

## Text menu (TEXTMENÜ)

The menu shows the character height (`TX_HEIGHT`), width (`TX_WIDTH`) and slant (`TX_SLANT`, shown in degrees, set in radians, upright = PI/2), and five fonts:

| key | font | file | variable `TX_SET` |
|---|---|---|---|
| A | ISONORM (technical lettering) | `ISONORM.ZCS` | 0 |
| B | ROMAN | `ROMAN.ZCS` | 1 |
| C | GOTHIC | `GOTHIC.ZCS` | 2 |
| D | MATH | `MATH.ZCS` | 3 |
| E | GREEK | `GREEK.ZCS` | 4 |

Each font has a second switch for **placeholder display** (`TEXTERSATZ`): left draws texts of that font as simple boxes, which is quicker, right draws them in full. Redraw after changing it. Text lower than `TX_POINT` pixels on screen (7) is shown as a placeholder anyway, which is why a new drawing's height-5 text is unreadable.

Character height, width and slant are stored in the drawing file, so loading a drawing also brings its text settings back.

`TEXT` takes these forms: `TEXT(s)` at the last selected point, `TEXT(s,w)` at that point with the baseline turned by w, `TEXT(s,x,y)` and `TEXT(s,x,y,w)`. The slant example: `TX_SLANT=1.2` leans the letters; `TX_SLANT=1.5708` makes them upright again. (The built-in help's "90 Grad (PI / 4)" is a slip: 90 degrees is PI/2.)

## Command sets (EXT CMD)

Commands beyond the built-in ones live in command set files (`.ZBS`). Five can be loaded at once, in slots A-E (`CR_SET` 0-4). **A function is only found in the current set.** Choose it with the keys A-E of this menu or by typing `CR_SET=2`. Otherwise you get `LAUFZEIT FEHLER #074: FUNKTION <name> EXISTIERT NICHT` (function does not exist).

To load a set: `I/O`, click the row `BEFEHLSSATZ C` (or D, E), `LADEN`, choose the file. `ENTFERNEN` (remove) unloads the marked set **at once, without asking**; it sits where drawings have `SPEICHERN ALS`.

At start A holds `BASIC.ZBS` and B holds `TEXT.ZBS`. Select the objects first, then type the command.

### BASIC.ZBS

| command | does |
|---|---|
| `COPY_ROTATE(deg)` | copy turned about the selected point, in **degrees**, positive = counter-clockwise |
| `MOVE_ROTATE(deg)` | the same, moving instead of copying |
| `COPY_REFLECT()`, `MOVE_REFLECT()` | mirror (copy or move) in the line through two selected points |
| `COPY_TRANSLATE(dx,dy)`, `MOVE_TRANSLATE(dx,dy)` | shift; without numbers, by two selected points |
| `N_ECK(n)` | regular polygon: select centre, then a corner; also `N_ECK(n,r)`, `N_ECK(n,r,a0)`, `N_ECK(n,x,y,r)`, `N_ECK(n,x,y,r,a0)` |
| `LINETO(x,y,dx,dy)`, `LINETO(dx,dy)`, `LINETO()` | line by relative end; from a selected point; between two points |
| `POINTTO(dx,dy)` | point relative to another |
| `CHOPLINE(n)`, `CHOPELLARC(n)` | cut the last selected line or arc into n equal pieces |
| `ANGLE_DIVIDE(n)` | divide an angle into n parts |
| `ROUNDOFF(size)`, `CUTOFF(size)` | round or bevel a corner |
| `TANGENT()`, `CC_TANGENT()`, `KREIS_AN_KREIS()` | tangent; tangents to two circles; circle touching a circle |
| `ARROW(size)` | arrow head on a line or arc |
| `MARKER(x,y,type,size)`, `PMARKER(type,size)` | one of 10 marker symbols, at coordinates or at the selected point |
| `KURVE(xmin,xmax,ymin,ymax,d)` | plots a curve |
| `WHAT()`, `WHATPOINT`, `WHATLINE`, `WHATELLARC`, `WHATTEXT`, `WHATSHADE`, `WHATDETAIL`, `WHATATTR` | print the data of the last selected object |
| `PZOOM()`, `SYSCHARSET()`, `WHO()` | further helpers; `SYSCHARSET` prints the system character set |

### TEXT.ZBS

`CTEXT(ver_just, text)` and `PTEXT(hor_just, ver_just, text)` place justified text; `BOXTEXT(text)` text in a box; `FRAME()` draws a frame round the last selected text; `REFPOINT()` and `REFPOINTS()` make its reference point, or four points round it; `CHARSET()` generates a 16x16 table of the current font. Its combined-text function accepts switches inside the string: `%n` normal, `%t` subscript, `%h` superscript, `%s` slanted, `%A`...`%E` change font, `%%` a percent sign.

### MASS.ZBS: dimensioning

Load it into slot D, set `CR_SET=3` and a readable size such as `TEXTSIZE(30)`. Select points, then type the command with a scale factor and the number of decimals. The result is ordinary grouped lines, arcs and text; there is no dimension object, so it does not follow later changes.

| command | select, in this order | draws |
|---|---|---|
| `MASS(scale,dec)` | two points | length with arrows inside |
| `SMASS(scale,dec)` | two points close together | arrows outside |
| `RMASS(scale,dec)` | centre, rim point | radius with arrow |
| `BMASS(scale,dec)` | centre, start of the arc, a point on the second leg | angle arc. **The number written is the arc's radius, not the angle**; replace it with your own text |

Drawing a dimension takes a few seconds.

### SHADE.ZBS, KLARTEXT.ZBS, CHARSET.ZBS

- `SHADE.ZBS`: `CROSSSHADE()` cross hatching, `MAKELINES()` turns the last selected hatching into lines, `MAKEPOINTS()` puts points at the ends of its lines; also `SCHRAFFUR`.
- `KLARTEXT.ZBS`: `KL_WRITE("name.txt")` writes the drawing as readable text, `KL_READ("name.txt")` reads such a file back. See Files.
- `CHARSET.ZBS`: `PREPARE` and `WRITECHAR`, for making your own fonts.

## Transformation menu (AFFINE TRANSFORMATION)

This menu moves objects between places and reshapes them.

| button | left | right |
|---|---|---|
| `TRANSFER -> DETAIL` `TRDETAIL()` / `TRANSFER -> MUTTERZEICHNUNG` `TRMOTHER()` | selected objects into the last selected detail | back into the parent drawing |
| `EBENENTRANSFER` `TRPLANE()` | selected objects to the current layer | |
| `COPY` `COPY()` / `INVERS COPY` `ICOPY()` | duplicate, then transform the duplicate | the same with the vectors reversed |
| `MOVE` `MOVE()` / `INVERS MOVE` `IMOVE()` | transform the objects themselves | reversed |
| `FIXPUNKT A/B/C` `FIXPOINT(n)` | the last selected point is fix point A, B or C (a star) | remove it, `RMFIXPOINT` |
| `VEKTOR A/B/C` `VECTOR(n)` | vector from, to: the two last selected points (a dashed arrow) | remove it, `RMVECTOR` |

**To copy something 300 units to the right:** make two points 300 apart, select them from left to right, press vector A. Deselect all, select the object, press `COPY`. After copying or moving nothing is selected, so select again before the next one.

The transformation is defined by up to three "point and its image" pairs:

| you define | effect |
|---|---|
| one vector | shift |
| two fix points | mirror in the line through them |
| one fix point and one vector (both ends equally far from it: rotation) | rotation, scaling or both |
| fix line (two fix points) with a vector parallel to it | shear |
| three parallel vectors of equal length | pure shift |

The three original points must not lie on one line. If the images do, everything collapses onto that line and cannot be undone. Lines stay lines, ellipses stay ellipses, parallels stay parallel.

## Plotting and export

ZPCAD has no screen print. It writes plotter data to a printer, the serial port or a file, in whatever form the loaded **plotter format** describes.

1. Show in the drawing area what you want to plot (the plot takes the current view; cutting at the window edge is left to the plotter).
2. Define the plot window: select two points at opposite corners, open `PLOTTERMENÜ`, press the top button (`PLOTFENSTER DEFINIEREN`). Without two selected points you set the window with the mouse. A thin dotted frame shows the window, a thick one the paper. The window is saved with the drawing.
3. In the same menu, if wanted: the nine arrow buttons place the window on the paper (corners, sides, centred; standard is centred); `PAPIER DREHEN` turns the paper by 90 degrees (right button: back); the number is the scale `PL_SCALE`, millimetres on paper per drawing unit (1.0 at start); autoscale fits the window to the paper (right button: off); the detail switch plots details as placeholders (left) or with their contents (right). The right button of the window key shows the window again.
4. To choose another format: `I/O`, row `PLOTTER FORMAT`, `LADEN`.
5. Write: `I/O`, row `PLOTTER DATEN`, then `SPEICHERN ALS` (file), `PRN:` (parallel port) or `AUX:` (serial port).

With no window the program answers `ES IST KEIN PLOTFENSTER DEFINIERT`. Before writing it sorts the strokes to save pen travel (`OPTIMIERE REIHENFOLGE!`), which takes a while: wait for the next box.

| format file | output |
|---|---|
| `HPGL_FA3.ZPF` (standard), `HPGL_FA4`, `HPGL_TA3`, `HPGL_TA4` | HPGL for A3 or A4 plotters |
| `TEX.ZPF` | a "CS-Graphics" vector file that TeX includes with a `\special` command |
| `C_SOURCE.ZPF` | C program text: a function `plot_all()` calling `color()`, `linetype()` and `line()` |

All three write text and dimensions as short line strokes, and files use the extension `.ZPL`. To use a TeX plot, set the paper area in the format to the wanted size in mm and include it like this: `\put(0,0){\special{CS!i/tex/inputs/bild.zpl}}`.

**Writing your own format**: `EINSTELLEN` on the format row (or the format button of the plot or attribute menu) opens four forms. Sheet 1 holds `KOPF` (sent once at the start), `AUSSCHNITT` (window), `SCHWANZ` (sent at the end) and the drawing area in millimetres and in plotter units. Codes in square brackets are replaced by numbers: `[ax] [ay]` target point, `[rx] [ry]` the same relative to the pen, `[cx] [cy]` pen position, `[x1] [y1] [x2] [y2]` plot window. Write them in small letters. `\1B` is Escape, `\0D` carriage return, `\\` a backslash.

## Files

| extension | contents | usual folder |
|---|---|---|
| `.ZNG` | drawing | `zpcad.zng\` |
| `.ZBS` | command set | `zpcad.zbs\` |
| `.ZCS` | character set (font) | `zpcad.zcs\` |
| `.ZPL` | plotter data | `zpcad.zpl\` (if the folder is missing, files land in the program folder) |
| `.ZPF` | plotter format | `zpcad.zpf\` |
| `.ZCF` | configuration (`ZPCONFIG.ZCF`: paths, files loaded at start, serial settings) | program folder |
| `.TXT` | editor texts and plain-text drawings | |
| `.ZPS` | the program's own helper files | |

The sample drawings `prosit.zng`, `wuerfel.zng` and `x2y2.zng` come with the program.

### The I/O form (`EIN- / AUSGABE`)

The rows are the things that can be loaded and saved: `ZEICHNUNG` (drawing), `BEFEHLSSATZ A-E`, `ZEICHENSATZ A-E`, `PLOTTER DATEN`, `PLOTTER FORMAT`, `KONFIGURATION`. Click a row; the buttons on the right change to suit it. **The form remembers the last row**, so look which one is marked before you press a button.

For drawings: `LADEN` (load, replaces the drawing), `HINZULADEN` (load in addition), `SPEICHERN` (save under the current name), `SPEICHERN ALS` (save as), `AUSSCHNITT` (load or save a part). `RS232C PARAMETER` sets up the serial port. `ENDE` closes.

**The file selector** (`DATEIAUSWAHL`) has a path line, a name field, drive keys, filter keys (`*.ZNG` and so on) and a list. **The name field keeps the last name: press Esc before typing**, or the new text is appended. If the keys have no effect just after it opens, press Esc and type the name again.

Saving as an existing name asks `DIE DATEI ... EXISTIERT BEREITS!` (the file already exists): `UMBENENNEN` (rename the old file, the thick default: it becomes `NAME.DUP`), `ÜBERSCHREIBEN` (overwrite) or `ABBRUCH` (cancel).

### Plain text in and out

Load `KLARTEXT.ZBS` into slot C, type `CR_SET=2`, then `KL_WRITE("plate.txt")`. The file lists every object except points, with layer, pen, type, justification and coordinates (layer, pen and type counted from 1). `KL_READ("plate.txt")` builds the objects again. Both are slow: tens of seconds for a few dozen objects. Further command sets for HPGL, AutoCAD DXF and GEM metafiles are mentioned in the manual as supplied or available from the author.

In typed text, a backslash in a path must be doubled: `"c:\\zpcad\\zpcad.dxf\\lager.dxf"`.

## The command language and its editor

The command line runs C--, a small C dialect. Type a line containing only `#` to open the development environment (`ENTWICKLUNGSUMGEBUNG`): a text editor for writing your own functions, with built-in compiler. The title lines show the current set and file, the function name and the cursor position. It is worked entirely by keys:

| key | does |
|---|---|
| Alternate+H | list of all editor keys (`C&R SYSTEM HILFE`) |
| Help | help on the function or variable at the cursor |
| Control+X | leave the editor |
| Alternate+X | look at the drawing for a moment (Return or Esc returns) |
| Control+C | compile |
| Control+R | run the function named `TEST` |
| Alternate+A...E | choose set A-E |
| Alternate+L / S / N / R | load / save / save as / remove the set |
| Control+L / H | load a function's source / help text into the editor |
| Control+S / N / D | store the text / store under a new name / delete the function |
| Alternate+Z | export or import the editor text to a disk file (or `PRN:`) |
| Control+Y, Control+O, Control+I, F1, F2 | delete line, overwrite, insert, page up, page down |

Each function has a source text and a help text (lines at most 50 characters); the Help key shows the latter to users. Functions live in memory until you save the set, and the program warns before you leave with changed sets. The system functions, variables and the language itself are described in the command language reference.

## System variables most often wanted

`TX_HEIGHT TX_WIDTH TX_SLANT TX_SET TX_POINT` (text), `LA_PEN LA_TYP LA_JUST LA_SWPEN LA_SWTYP LA_SWJUST` (attributes), `SH_DIST SH_ANGLE SH_EPSILON` (hatching), `SF_POINT SF_LINE SF_ELLARC SF_TEXT SF_SHADE SF_DETAIL SF_GROUP SF_WINDOW` (selection switches), `PL_SCALE PL_ROT PL_MATCH PL_HORJUST PL_VERJUST PL_HIDEDETAIL PL_ESEGMENT` (plot; the last is the segment length used for ellipses), `CR_SET`, `PS_REDRAW`.

Two functions to know before a large drawing: `RASTER(d)` or `RASTER(dx,dy)` sets the grid of the mouse input; `SETAREA(...)` sets what part of the plane full view shows. Set the area before you start drawing, not as a way of zooming.

## Traps

- Default text height 5 is unreadable: set `TEXTSIZE` first.
- Radians in almost all places; degrees in `COPY_ROTATE` and `MOVE_ROTATE`.
- `LAUFZEIT FEHLER #074`: the command set holding that function is not the current one (`CR_SET`), or you mistyped.
- After an error the typed text stays in the command line: press Esc to clear it.
- A dialog box must be closed before anything else works.
- Copy and move leave nothing selected.
- Whole numbers above 32767 wrap round, so 100000 becomes -31072. Write large values with a decimal point: `100000.0`.
- Mirroring an arc with `COPY_REFLECT()` can give the rest of the circle. A quarter arc came out as three quarters.
- `TEXT("",x,y)` is refused, as a text needs at least one character.
- Accented letters can be typed in a string as `\8E`, with the two hex digits of the Atari character code.
- `BMASS` writes the radius, not the angle.
- The radius lines of the sector trim functions have junk attributes; reset them before plotting.
- The `DIVIDE` box already holds a 2: erase it first.
- Esc in the file selector before typing a name.
- At `EXIT`, Return means leave without saving.
- Deleted objects can be brought back only until `NORTHSEA()`.
