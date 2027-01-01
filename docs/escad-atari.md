# Using ESCAD A.63 (Atari ST, 1994), German CAD shareware

[![A flat key for a pump house](pictures/escad-atari.png)](https://youtu.be/PRAgdPq0jJ0)

ESCAD is a small 2D drawing program for the Atari ST with a link to wire-EDM machining (it writes APT paths for a Makino EE3). It was written in GFA BASIC by Andreas Wilcek of Elmstreet Soft, Petershagen, Germany, and released as shareware; the supplied files were packed in January 1994. The program speaks German. It draws lines, circles, arcs, points, text and ordinate dimensions in millimetres, saves them as `.MOD` text files, and converts to and from DXF with a separate program.

It ships without a manual. The author's command list is in `ESCAD.TXT\BEFEHLE.DOC`, introduced with "Anstelle eines Handbuches ( Sorry !)" ("instead of a manual").

There's a [film of drawing a flat key for a pump house](https://youtu.be/PRAgdPq0jJ0) in it.

## Running it

According to `READ_ME.ES` it runs on ST, STE, TT and Falcon, in monochrome or up to 16 colours (`FALCON.TXT`: on a Falcon switch the cache off and use a 16-colour screen).

Today it runs well in the **Hatari** emulator with **EmuTOS 1.4** (US image, 512 KB), as an ST with 4 MB and a monochrome monitor:

1. Copy the whole `ESCAD` folder from the floppy to a folder on your computer that Hatari will use as hard disk C:. (The program also circulated on a Floppyshop disk, "Art 4427". Some PC disk tools refuse that image because of its unusual boot sector.)
2. Start: `hatari --tos etos512us.img --machine st --memsize 4 --monitor mono --harddrive /path/to/disk --auto 'C:\ESCAD\ESCAD.PRG'`
3. Wait for the opening box ("Unregistrierte Version: A.63", registration fee 50 DM) and click **Alles klar** ("all clear").

The unregistered version now and then shows **"Nicht registrierte Version ! 5 Sekunden Warteschleife."** ("Unregistered version! 5-second wait loop."). Keys pressed during the wait are lost, so wait and type again.

## The screen and the basic idea

At the top is a GEM menu bar. Move the pointer onto a title and the menu drops down; it stays open until you click. Below is the drawing window with a status line showing **X** and **Y** of the last point in millimetres (Y counts upwards), and **MASK** while elements are masked.

Everything works on **points** ("Pics"):

- **Left click** sets a point (a small cross). A click near the end of an element or the anchor of a text jumps onto it.
- **Right click** removes the last point.
- The points are joined by a dash-dot **construction line** (Konstruktionslinie); several points make a chain.
- You set the points **first**, then give the command. A command uses the points that are there.

A command can be given in four ways: from the menus, with a single key, with a function key, or by typing it. Press **;** to open the box **"Befehl eingeben"** ("enter command"), type the command and press Return.

In boxes with number fields, **Esc** empties the field, **Tab** goes to the next field and **Return** presses the default button. **ABBRUCH** is Cancel.

## Your first drawing

A square with a circle and a label.

1. Start ESCAD and click **Alles klar**.
2. Set five points by left-clicking the four corners of a square and then the first corner again.
3. Press **L** (command LINE). The chain of points becomes four lines.
4. Click once inside the square, open **ELEMENTE**, choose **KREIS**. In "Durchmesser eingeben :" ("enter diameter") type `10` and press Return.
5. Click once below the square, open **ELEMENTE**, choose **TEXT**, type `MY PART` in the box "Text eingeben" and press Return.
6. Press **F4** (SPEICHERN). In the file selector press **Esc**, type `FIRST` and press Return. The file is saved as `ESCAD.MOD\FIRST.MOD`.
7. Press **F10** (quit). The program asks, teasing you about the registration fee: **Genau** ("exactly") quits, **ne-ne** ("no no") stays.
8. Start ESCAD again, press **F3** (LADEN), press **Esc**, type `FIRST.MOD` and press Return. Your drawing is back, fitted to the window.

## The menus

There are four menu bars, stored as text files in `ESCAD.SYS`. **ESCAD** is the one at start; the others are CHANGE1, CHANGE2 and MINI. Swap with the MENU entries, **F5**, or `MLOA-CHANGE1` and so on. The command each entry runs is given in `code`. You can edit the `.MNU` files to make your own menus, with at most 90 entries.

### Main bar: ESCAD menu

| Entry | Meaning | Command |
|---|---|---|
| LADEN | load a drawing, replacing the current one | `LODB` (F3) |
| HINZULADEN | add a drawing to the current one | `LODB-PLUS` |
| HINZULADEN HOT | add it and select what was added (drawn thick) | `LODB-PLUS-HOT` |
| SPEICHERN | save | `SADB` (F4) |
| MENU ◇ CHANGE1 / CHANGE2 / MINI | switch menu bar | `MLOA-...` |
| DATABASE -RUNDEN | round the stored numbers to 6 decimals and drop elements that are too small; answers e.g. "7 Datensätze gerundet. 0 Deletet" | `RDAT` |
| ALLES ENTFERNEN | delete everything. Asks "DATA-BASE wirklich löschen ? UNDO nicht möglich !" (no undo): **JADOCH** = yes, **NÖ** = no | `DELE-ALL` |
| ◇ EDITOR | leave for a text editor (F1); registered version only | `LTEX` |
| ◇ PROGRAMM2 | leave for a second program (F2); registered only | `LDAT` |
| QUIT | end (F10) | `QUIT` |

In the unregistered version F1 and F2 do nothing. For EDITOR and PROGRAMM2 the program paths come from `ESCAD.INF`; the drawing is kept as `ESCAD.SIC` and reloaded when the other program ends.

### ELEMENTE (elements)

The menu has two headings, HILFSLINIEN (help lines) before HORIZONTAL and SPRINGE ZUM (jump to) before ZUM LETZTEN PIC.

| Entry | What it does | Command |
|---|---|---|
| LINIE | lines through the chain of points (at least 2) | `LINE` |
| KREIS | full circle at the point; asks for the **diameter** | `CIRCLE`, `CIRC 20` |
| PUNKTE | a point mark (*) at each point set | `POIN` |
| TEXT | text at the point; box "Text eingeben" | `TEXT` |
| HORIZONTAL | horizontal help line through the point | `wink 180` |
| VERTICAL | vertical help line | `wink 90` |
| WINKEL | draws a horizontal help line without asking for an angle; for a chosen angle type `WINK 30` | `wink` |
| PARALELL ZUM ELEM. | parallel help line: pick a line, then a point on the wanted side; asks "Offsetlänge eingeben :" (distance) | `OFFS` |
| ZUM LETZTEN PIC | add a point at the end of the newest element | `lapi` |
| LÖSCHE LETZTEN PIC | remove the last point (same as right click) | `dlpi` |
| LÖSCHE ERSTEN PIC | remove the first point | `dfpi` |
| UNDO DELETE | bring back deleted elements (the last 50) | `undd` (F9) |
| STARTPUNKT / MITTELPUNKT / ENDPUNKT | move the point to the start / middle / end of the picked line or arc | `gets` / `getm` / `gete` |
| KREISMITTELPUNKT | move the point to the centre of the picked circle or arc | `getc` |

Help lines are dotted and reach the **construction line length** (SETA LEN) each way. PARALELL makes a line twice that long, not as long as the original. Arcs get a parallel arc.

### CHANGE

VERSCHIEBEN, ROTIEREN, SCALIEREN and SPIEGELN first open a small list asking what to act on: **1 PIC** (the picked element), **2 HOT** (the selection), **3 ALL**, and **4 PIC-Kopie**, **5 HOT-Kopie**, **6 ALL-Kopie** (the same, keeping the original). Click one (typing `SCAL` or `MIRR` opens the same list, and Esc or Return do not close it); the boxes described under "How to do things" follow. Set your points before choosing the menu entry.

| Entry | What it does | Command |
|---|---|---|
| NEUE LÄNGE | shows the construction line's length ("Neue Länge eingeben :") and sets a new one, same angle; `LINE` then draws it | `lenl` |
| AUSRICHTEN | make the construction line exactly horizontal or vertical | `orth` |
| VERSCHIEBEN | move | `MOVE` |
| ROTIEREN | rotate | `ROTA` |
| SCALIEREN | scale | `SCAL` |
| SPIEGELN | mirror | `MIRR` |
| DELETE GEPICT / HOT / ALLE | delete the picked element / the selected ones / everything | `dele-pic` / `dele-hot` / `dele-all` |
| MASKIERE GEPICT / HOT / ALL / LETZTE | protect the picked / selected / all / last element from picking and deleting | `mask-pic` / `mask-hot` / `mask-all` / `mask-las` |
| UNMASK ALLE | lift all masks | `unma` (F6) |
| APT-DATEN | write an APT path (see below) | `dat/` |

### SCR/TEXT (screen and text)

| Entry | What it does | Command |
|---|---|---|
| REDRAW | redraw the window | `REDR` |
| ZOOM IN / ZOOM Out | enlarge / shrink | `ZOMI` / `ZOMO` |
| FIT(Optimal Zoom) | fit the drawing into the window | `ZOMF` |
| ZOOM Geboxt | zoom to a box: press at one corner, then click the opposite one | `ZOMB` |
| 1:1 DARSTELLUNG | true size | `ZOMS` |
| MOVE SCREEN | shift the view by the construction line (two points: from, to) | `MOVS` |
| TEXT 1mm / Set-Größe | set the height of new text: 1 mm / ask | `SETA SIZE 1` / `SETA SIZE` |
| TEXT Größe ändern | change the size of a picked text (box "Textgröße ändern") | `CHTE SIZE` |
| TEXT Eintrag änd. | edit a picked text; click the start of the text first | `CHTE TEX` (`CHTEX`) |
| TEXT Hor. / Ver. | text runs horizontally / vertically | `TEXT HOR` / `TEXT VER` |
| BEMASSUNG Hor. / Ver. | ordinate dimension from 3 points | `DIMH` / `DIMV` |

For a dimension set three points: **first the zero point** to measure from, **second the point to be dimensioned**, **third where the line with the number ends**; then choose BEMASSUNG Hor. or Ver. It shows the X (Hor.) or Y (Ver.) distance from the first point. It is stored as an ordinary line and text, so it does not follow later changes.

### CHANGE1 bar

**CHANGE 1** menu: LADEN, HINZULADEN, HINZULADEN HOT, SPEICHERN, MENU ◇ ESCAD.MNU / CHANGE 2, QUIT.

**HOT** menu. "Hot" elements are the selection; they are drawn thick.

| Entry | What it does | Command |
|---|---|---|
| HOT+ BOXED | select what lies wholly inside a box (click two opposite corners) | `hot-plus-box` |
| HOT+ GEPICT / ALLE | select the picked element / everything, texts and points included | `hot-plus-pic` / `hot-plus-all` |
| HOT- BOXED / GEPICT / ALLE | deselect the same way | `hot-min-box` / `-pic` / `-all` |
| STYLE | line style of the selection; without a number the box "Wähle Linienart:" appears: click a style | `chdb-hot-sty` |
| COLOR | colour of the selection (colour list) | `chdb-hot-col` |
| DELETE | delete the selection | `DELE-HOT` |
| MASKIERE | mask the selection | `MASK-HOT` |
| VERSCHIEBE | move; box "Heiße Elemente verschieben" | `MOVE-HOT` |
| ROTIERE | rotate; box "Rotationswinkel:" | `ROTA-HOT` |
| SCALIERE | scale | `SCAL-HOT` |
| COPY | copy to an offset; the original stays selected | `MOVE-HOT-COPY` |

**CHANGE I** menu. The SETA entries set what new elements get:

| Entry | Meaning | Command and box |
|---|---|---|
| Linienstyle | line style | `SETA-STY`: "Wähle Linienart:" Solid, Dashed, Pointed (dotted), Centerline |
| Linienfarbe | line colour | `SETA-LINECO`: colour list |
| Konst.-Länge | construction line length | `SETA-LEN`: "Konstruktionslinienlänge:" |
| Konst.-Farbe | construction line colour | `SETA-CONCOL` |
| Hintergrundfarbe | background colour | `SETA-BACKCO` |
| Hotlistenfarbe | colour of selected elements | `SETA-HOTCOL` |
| Bemassungsfarbe | dimension colour | `SETA-DIMCO` |
| Füllfarbe | fill colour | `SETA-FILLCO` |
| Textgröße | text height in mm | `SETA-SIZE`: "Textgröße:" |

The colour list reads Weiss, Schwarz, Rot, Grün, Blau, Cyan, Gelb, Magenta, Hellweiss, Grau, Hellrot, Hellgrün, Hellblau, Hellcyan, Hellgelb, Hellmagenta (white, black, red, green, blue, cyan, yellow, magenta, then their light forms and grey). It must be answered with a click; Return does not close it. In monochrome only black on white is useful.

Below: **GEPICT Solid / Dashed / Pointed / Centerl.** give the picked element that style (`chdb-pic-sty 01` to `04`); **ALLE STYLE Solid** and **ALLE COLOR 01** set all elements to solid and to black (`CHDB ALL STY 01`, `CHDB ALL COL 01`; help).

**SWITCH/DIM** menu (the title is cut to "SWITCH/DI"): FILL On / Off (the command list says the switch answers only in the registered version; the `FILL` command itself works without), AXIS On / Off (show or hide a star at the zero point), BEEPER On / Off, BEMASSUNG Vert. / Hori. (the same dimensions as on SCR/TEXT).

### CHANGE2 bar

**CHANGE 2** menu: LADEN, HINZULADEN, HINZULADEN HOT, SPEICHERN, MENU ◇ ESCAD.MNU / CHANGE 1, EDITOR, PROGRAMM2, QUIT.

**MOV/ROT** menu: VERSCHIEBE (move) and ROTIEREN (rotate), each for GEPICT (picked), HOT (selected) or ALL, and each again as **+COPY**, which leaves the original. Commands: `move-pic`, `move-hot`, `move-all`, `move-pic-copy`, `move-hot-copy`, `move-all-copy`, `ROTA-PIC`, `ROTA-HOT`, `ROTA-ALL`, `ROTA-PIC-COPY`, `ROTA-HOT-COPY`, `ROTA-ALL-COPY`.

**MIRR** menu: SPIEGELN (mirror) for GEPICT, HOT or ALL, plain or +COPY (`MIRR-PIC` ... `MIRR-ALL-COPY`). **Befehl testen** ("test a command", `TAST`) opens the command box.

**BATCHES** menu runs the supplied batch files: AUTOEXEC (usual settings), AXIS (help lines through zero), FILL, LINEART1, LOTFAELL (drop a perpendicular), START (a cross through zero), TEST1, TEST2 (test figures), WINKEL (angle demonstration) and **--?--**, which lets you choose a batch file (descriptions from the files' own contents).

**USER 4** menu: **INF LADEN** reloads `ESCAD.INF` (`iloa`).

### MINI bar (MINI-MNU)

LADEN, SPEICHERN, ESCAD.MNU laden (back to the main bar), **Datei löschen** (delete a file, `TOS KILL`), **Ordner anlegen** (make a folder, `TOS MDIR`), EDITOR, PROGRAMM2, QUIT - ENDE.

## How to do things

### Drawing exact figures
There is no box for typing coordinates. For exact work write a **batch file**, a text file `ESCAD.BAT\NAME.BAT`:

```
escad-batch
;a 40 mm line and a 20 mm circle
SETA-STY-01
SETA-LINECO-01
_xy,0,0
_xy,40,0
LINE
_xy,0,0
CIRC 20
~
```

`_xy,x,y` sets a point in millimetres. **Here Y counts downwards**, the opposite of the status line. `_xy` works in batch files only, not in the command box. Lines starting with `;` are comments, `WAIT` pauses half a second. Run the file by typing `\NAME` or `/NAME` in the command box; Esc stops it. Allow a few seconds before typing again.

### Picking
Commands marked GEPICT ("picked") act on the element under a point. Click on or near the element, then give the command. Text is picked at its anchor, the start of its baseline.

### Move
Pick the element, give VERSCHIEBE GEPICT (`move-pic`). The box "Gepicte Elemente verschieben" asks **X-Koor.** and **Y-Koor.**: the distance in millimetres, **Y upwards**. The box keeps the last values: press Esc in a field before typing.

### Rotate and scale
These need two points in this order: **first the centre, then the element**. With only one point nothing happens; with the wrong number of points SCAL answers "Abbruch zu viel/wenig Pic's" ("aborted, too many or too few points"; **Aha** closes it). Then:
- `rota-pic` / `ROTA-HOT` asks "Rotationswinkel:"; positive angles turn anticlockwise.
- Text does not turn: rotating moves its anchor and the writing stays as it was. At 90 degrees the anchor landed correctly; at 45 degrees it was put on the zero point (0,0) each time it was tried.
- `scal-pic` / `SCAL-HOT` asks "Scalierungsfactor".

Put the centre on **empty paper**: if the first click lands on an element, SCAL-PIC can change that element too.

### Mirror
`MIRR-PIC` (or **1 PIC** in the SPIEGELN list) asks nothing and mirrors about the **X axis** (the horizontal line through zero), not about the construction line. **4 PIC-Kopie** keeps the original. The mirrored element often lands outside the view: zoom out.

Pick **twice** before it: a point on empty paper, then the element. With only the one pick on the element, `mirr-pic` changed nothing. Typing `mirr` (key **)**) opens the SPIEGELN list.

### Break, offset, adjust
- **BRAK** (key **6**): click a line or circle and give BRAK. A line becomes two lines, a circle two arcs. Points and text cannot be broken. Use a clicked point; a point set by `_xy` may not break anything.
- **OFFS**: pick the element, click the side you want, give OFFS, type the distance.
  For a circle or arc the program adds **half** of the typed distance to the radius (typed 3, radius 5 became 6.5) and draws a full dotted circle. In one test with a line the parallel came out on the side away from the click: check it.
- **ORTH** and **LENL** straighten the construction line or set its length; follow with **LINE** for an exact horizontal, vertical or given-length line.
- **INFO** (key **e**): click an element; a box shows its database number, angle or radius, and the zoom factor.
- **INTS** (key **i**): click two elements that cross, then INTS. The two points are replaced by one at the crossing.
- **TRIM** (key **t** or **_**): click the first element **on the part you want to keep**, then the element to cut it at, then TRIM. To make a clean corner, do it twice, the second time with the elements the other way round. The command list calls TRIM registered-only and says it also lengthens; the unregistered program does shorten, but did not lengthen a line that stopped short.
- **FLOT** (key **#** or **F**): click a point on a line, then FLOT: a dotted help line at right angles to the line appears through that point, and the point moves to one end of it. The line style stays **dotted** afterwards: type `SETA-STY-01`.
- **TG1K** (key **K**): click a point on empty paper, then a circle. The construction line runs from your point to the tangent point and on to the centre; `LINE` draws both pieces.
- **TG2K**: click two circles; the construction line becomes a common tangent, and `LINE` draws it. If it lands on the wrong side, pick the circles in the other order.
- **SWAP** (key **<**): click an element, then SWAP: its start and end change places, which matters for APT paths.
- **AGAIN** (keys **A**, **N**): repeats the last command on the current points.

### Fill
Put the mouse pointer inside a closed shape (click there), then type `FILL` (key **Q**). The area turns black (the fill colour) at once. The fill is saved with the drawing as a seed point and is painted again on loading. This works in the unregistered version.

### Delete and undo
Right click removes points, not elements. To delete an element, click it and choose DELETE GEPICT. **UNDD** (F9) brings deleted elements back. ALLES ENTFERNEN (also F8) cannot be undone. If F8 seems to do nothing, type `DELE-ALL`.

## Keys

| Key | Does |
|---|---|
| F1 / F2 | editor / second program (registered; otherwise nothing happens) |
| F3 / F4 | load / save |
| F5 | load a menu file |
| F6 | unmask all |
| F7 | print the key assignment on the printer (headed "TASTATURBELEGUNG") |
| F8 / F9 | delete everything / undelete |
| F10 | quit |
| Help | change the key assignment: it waits for the key to assign, and refuses some with "Nicht erlaubte Taste !" (key not allowed; button **SHIT**) |

Single keys, from `ESCAD.SYS\ESCAD.KEY` (the supplied assignment; capitals and small letters differ; keys not listed do nothing useful):

| Key | Command | Key | Command |
|---|---|---|---|
| ! | main menu bar | " | CHANGE1 bar |
| # | FLOT | $ | DAT/TEST04 (APT file TEST04) |
| % | set construction length | ' | LOTFAELL batch |
| ) | mirr | * | select picked |
| + | select in box | - | deselect all |
|. | point | 0 | AXIS batch |
| 1 / 2 / 3 | jump to start / end / middle | 4 | jump to centre |
| 5 | line colour | 6 | BRAK |
| 7 | select all | 8 | line style |
| 9 | help line at angle |: | move all with copy |
|; | command box | < | SWAP |
| = | editor | > | delete a file |
| ? | free memory | A, N | repeat last command |
| C | circle 11.5 | F | FLOT |
| H | horizontal help line | K | TG1K |
| L, l | line | M | move |
| P | deselect picked | Q | FILL |
| R | rota | S | SCAL |
| T | text | U, u | unmask |
| V, W | vertical help line | Y | all to colour 1 |
| Z | zoom in | z | zoom out |
| f | fit | b | zoom box |
| \ | run a batch | ^ | select all |
| _, t | TRIM | a | set length |
| c | jump to centre | d | delete picked |
| g / x | remove first / last point | i | intersection |
| j | move picked | k | circle |
| m | mask picked | n | mask last |
| o | offset | p | select picked |
| q | straighten and set length | r | redraw |
| s | straighten (ORTH) | v | vertical dimension |
| w | help line, asks angle | e | info |

## Typed commands

The command list adds what has no menu entry. The supplied batch files join parts with hyphens (`SETA-STY-01`), but put a **space** before an angle: `WINK 90` works, `wink-90` draws at the wrong angle.

| Command | Meaning |
|---|---|
| `AGAIN` | repeat the last command |
| `APT/name` | "universal" file `ESCAD.APT\name.ESU` of the picked elements: type, colour, style, start, end, centre, radius; without a name it is numbered from the date |
| `DAT/name` | APT file `ESCAD.APT\name.APT` |
| `BEEP 1`, `2`, `3`, `ON`, `OFF` | sound a tone; switch sounds |
| `BYE` | quit |
| `CHDB ...` | change stored elements: `CHDB` + COL or STY + ALL, PIC or LAS (last) + two-digit value |
| `CIRC n` | circle of **diameter** n mm. The command list says radius, but the program's box asks for the diameter and draws accordingly |
| `FILL` | fill the area under the pointer |
| `FREE` | free space, e.g. "749 Database / 118492 Bytes frei"; close with **aha** |
| `GETS GETE GETM GETC` | jump to start, end, middle, centre |
| `ILOA` | load the INF file |
| `LODB`, `LODB-PLUS`, `LODB-PLUS-HOT`, `SADB` | load, add, add as selection, save |
| `MESS` | print a letterhead with program versions, for writing to the author |
| `MLOA name` | load a menu file |
| `MOVE/ROTA/SCAL` + `-ALL/-PIC/-HOT` + `-COPY` | edit, optionally keeping the original |
| `PRINT` | print the screen |
| `RDAT` | round and tidy the database |
| `SETA SCR 600` | screen blanker after 600 seconds |
| `SETA STEP 1.5` | the cursor keys move the last point by 1.5 mm |
| `SETA LEN 40` | construction line length 40 mm |
| `TOS KILL`, `TOS MDIR` | delete a file, make a folder |
| `WINK n` | help line at n degrees; `WINK -1` asks |
| `ZOMI ZOMO ZOMF ZOMB ZOMS MOVS` | zoom in, out, fit, box, true size, shift |

## Files

```
ESCAD.PRG          the program
ESCAD.INF          editor path, second program path, name, street, town, registration code, database size
ESCAD.MOD\         drawings
ESCAD.BAT\         batch files (AUTOEXEC.BAT holds the usual settings)
ESCAD.APT\         APT and .ESU files
ESCAD.SYS\         menus (*.MNU), keys (ESCAD.KEY), screen boxes (ESCAD.RSC)
ESCAD.TXT\         command list and notes
DXF\DXF2MOD.PRG    DXF converter
```

### The .MOD drawing format
Plain text in the Atari character set, lines ending CR LF:

```
USERDEF  A.63
DATE dd.mm.yyyy, TIME hh:mm:ss
1,1,12,1,900,2,2.5,0,1,1,1
ENDDEF
0,3,0,0,40,0,1,1,0,0,0
```

The third line holds settings that load with the drawing: 1 line colour, 2 line style, 3 construction length, 5 blanker seconds, 7 text size. Each further line is one element: a flag (0), the type, then its numbers. Units are millimetres and **Y counts downwards**.

| Type | Element | Numbers after the type |
|---|---|---|
| 1 | slanted line, or help line (also a line turned by ROTA) | x1,y1,x2,y2,colour,style,0,0,0 |
| 2 | circle or arc | start x,y, end x,y, colour, style, centre x,y, radius |
| 3 | horizontal or vertical line | x1,y1,x2,y2,colour,style, three unused |
| 4 | point | 0,0,0,0,colour,style,x,y, unused |
| 8 | fill | seed point x,y, 0,0, colour, style, three unused |
| 9 | text | x,y, angle (0 or 90), size, colour, style, two or three further values, the text last |

Arcs run anticlockwise on screen from start to end; a full circle has start = end. Styles: 1 Solid, 2 Dashed, 3 Pointed, 4 Centerline. Colour 1 is black.

## DXF conversion

Run `DXF\DXF2MOD.PRG` from the desktop (in Hatari: `--auto 'C:\ESCAD\DXF\DXF2MOD.PRG'`). The window is headed "DXF <> MOD * Translator für ESCAD V.63". It converts both ways.

1. Click **Quelle:** (source) and pick a `.DXF` or `.MOD` file in the `DXF` folder.
2. **Ziel:** (target) is filled in with the other extension.
3. **Scal.-factor:** is 1 as supplied; the program also provides 25.4 and 0.03937 for inches.
4. Click **KONVERTIEREN** (convert), then **ENDE** (quit). A `.LOG` file beside the output counts the elements.

Copy a converted `.MOD` into `ESCAD.MOD\` and load it.

**DXF to MOD** (from an R12 file): LINE, CIRCLE, ARC and TEXT arrive with correct place and size. Layers and their colours are lost: everything becomes colour 1, solid. The log counts only ARC, CIRCLE, TEXT, POINT and LINE, so other entities (polylines, blocks) are probably left out: explode them first.

**MOD to DXF**: writes AC1006 (R10), all on layer 0 with colour 0, line types CONTINUOUS, DASHED, DOT, CENTER. Full circles come out as ARC from 0 to 360. **Vertical text comes out horizontal** (rotation 0). The log may count one text more than the file holds.

## APT paths for wire EDM

1. Draw the outline from lines and arcs that meet end to end. **SWAP** turns an element round.
2. Click each element once, near its middle, **in the order the wire is to travel**. Wait for each click to register.
3. Choose APT-DATEN, or type `DAT/NAME` (up to 8 letters).
4. Answer by clicking (the number keys do nothing):
   - "Anfahrbedingungen ?" (approach moves?) **1-Ja** / **2-Nein**
   - "Kreisbogenrichtung:" (which way the arc goes), asked for a picked arc: **1-CW** writes `G2` (clockwise), **2-CCW** writes `G3`. Answer for the way the wire travels
   - "HEADER ?" (asked in some runs)
   - "Abfahrbedingungen ? (ESO-Programm-Ende ?)" (exit moves?)
   - "DATEI-ENDE ?" (end of file?)

For a plain closed contour answer **2-Nein** to the approach. Each picked element then gives one move to its end point. A 20 mm square picked top, right, bottom, left gives:

```
G1X20.000Y0.000;
G1X20.000Y-20.000;
G1X0.000Y-20.000;
G1X0.000Y0.000D0T0;
G40G43G50;
M2;
%;
;
```

In the APT file Y counts upwards. With **1-Ja** some of the picked elements are used up by the approach, and moves are missing if you picked only the outline; the file then starts with `G0G90X0.000Y0.000M6;`, `M17;`, `G90G42G44G50D0T0;` and its moves carry `D#1T0`. If the picked elements do not join, the program says **"Kontur nicht geschlossen !"** (contour not closed) but still writes a file. Check the file before it goes near a machine.

## Printing
`PRINT` asks "Bildschirm drucken ?" (print the screen?) with **HARDCOPY** and **ABBRUCH**. HARDCOPY is the default, so Return prints. It uses the Atari's own screen dump: load a printer driver for your printer first, or use a screenshot program. Under Hatari with EmuTOS 1.4 HARDCOPY sends nothing to the emulated printer, although F7's key list does arrive there; take a screenshot with the emulator instead. There is no plotter output.

## Traps
- **Loading a flat drawing hangs the program.** If a drawing has no width or no height (one horizontal or vertical line, a single circle, point or text, a single ordinate dimension), **LADEN** never returns: the busy pointer stays and only a restart helps. Open another drawing first, then use **HINZULADEN**. Before saving, make sure the drawing extends both ways.
- After HINZULADEN the view does not change; use ZOOM Out or FIT to see what arrived.
- **Saving after a delete:** when DELE-PIC has left only one element, save answers "KEINE ELEMENTE !" (no elements) and writes nothing. Draw a second element before saving. An empty drawing cannot be saved either.
- A text holds at most 37 characters; further typing overwrites the last one.
- **No commas in a text** (the program's key file says "Komma bitte nicht im Text!"): a drawing with the text `A,B;C "D" 1,5` saved, but opening it stopped the program with "Panic: Address Error", each of three times.
- `TEXT VER` is not a setting: it enters a vertical text at the picked point, as `TEXT HOR` enters a level one.
- TG2K with a pick that was not on a circle once closed the program to the desktop.
- The file selector keeps the last name. Press **Esc** before typing, or the old file is loaded again. Type the name with `.MOD` when loading.
- Nothing appears when you draw: line colour or style is 0. Type `SETA-STY-01` and `SETA-LINECO-01`.
- A black screen with no drawing can follow setting the background colour to Schwarz (it does not always). Set SETA-BACKCO to Weiss, or load a drawing.
- A colour list that offers Weiss: lines drawn in white are invisible.
- `circ` takes a diameter.
- ROTA and SCAL: centre first, element second.
- Mirroring is always about the X axis.
- **TRIM and INTS remember the last crossing they found.** If your two elements do not cross, TRIM can cut the first one at that old place, even one from another drawing. With no earlier crossing it usually does nothing, but has also moved the end of a line to the zero point. Check the result.
- Save often. Pressing **f** (fit) straight after running a batch file once crashed the program ("Panic: Address Error"), and unsaved work was lost.
- Keys are lost during the five-second unregistered wait and while a menu is still dropped down.
