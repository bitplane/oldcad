# Using ARCADE 1.2 (Atari ST, 1992), the German CAD program

[![The wiring plan of a workshop](pictures/arcade-atari.png)](https://youtu.be/WUtwMtxlCmM)

ARCADE is a small two-dimensional CAD program for the Atari ST, aimed at architectural plans and circuit diagrams.
It was written by M. Kemmer and F. Walter; IDL Software GmbH, Darmstadt, held the rights of use. It circulated on
PD-Pool disk 2366. Its screens are in German. A paid "Profiversion" called BRCADE was offered with it, with built-in
help and faster memory handling.

There's a [film of drawing a shop wiring plan](https://youtu.be/WUtwMtxlCmM) in it.

## Running it

- It needs the high resolution (640 × 400, monochrome); the program refuses other modes.
- It runs in the Hatari emulator set to a plain ST with a monochrome monitor and 1, 2 or 4 MB, with the free EmuTOS
  ROM: 1.3 (the 1024 KB image) or 1.4 (the 512 KB US image). The menus behave the same with both.
- Copy the `ARCADE` folder to a hard disk folder (Hatari: a GEMDOS drive C:) and start `ARCADE.PRG`. The floppy
  works too but its file selector is slow: wait until the list appears.
- The default folders point to drive `A:` (`A:\ARCADE\DEMO\...`). On a hard disk, choose your own folder in the file
  selector. The folders are kept in `ARCADE.PFD`.

### Using the menus: be quick

The menus work, and several commands can only be given through them. A menu drops down when the pointer touches its
title on the top line. **Go from the title straight to the entry and click, without pausing.**

If you linger below the top line, ARCADE brings back its own status line and crosshair while the menu stays painted on
the screen. That painted menu is dead: a click on it goes into the drawing, where it drops your selection or starts a
shape. Click in the drawing area, select again and reopen the menu from the top line; it can take a few tries. Don't
hold the button down and drag to the entry. **Don't load or save while a dead menu is on screen:** once, the file
selector then took no click or key, and only a reset helped. (Seen under EmuTOS; not compared with Atari's TOS.)

After a successful choice the menu bar stays on the top line until you move the pointer. Entries in grey can't be
chosen at that moment: *Zeichnung .. laden*, for one, while a layer is in use. After *Bildebene / Symboldatei ..
laden* or *.. speichern* the tools are crossed out until you click the layer or symbol button.

## Starting

The program opens with a file selector for a drawing (`.ZNG`). Choose **Cancel** to start empty. Then click once in the
middle of the screen to clear the title picture.

## The screen

- **Top line:** the menu bar when the pointer is at the top; otherwise the status line: the layers in use (`B2 B1`),
  the pointer position (`X ▷ 10.00  X ▷ 2.00 / cm`: first across, second down), and at the right the size of the piece
  you are drawing or of the selection (`6.00 X 0.00`) or the angles (`AW 000°  DW 000°`).
- **Rulers** along the top and left, in cm from the top left corner.
- **Bottom row:** layer buttons **B1–B6**, symbol file buttons **S1–S3**, then the tools.
- While you draw, the pointer is a full-screen crosshair.

## Layers (Bildebenen)

A drawing has six layers. Nothing can be drawn until a layer is active.

- Click a layer button **once** to show the layer, **again** to make it the active one (the button turns black).
- The digit keys `1`–`6` work like the layer buttons.
- A crossed-out button cannot be chosen at that moment.
- **Show / edit** a layer: key `+` (menu *Auswahl > Bildebenen .. anzeigen / bearbeiten*). **Hide / delete**: key `-`
  (*.. verbergen / löschen*). After `-`, clicking the layer's button hides it at once, without a question; with no
  other layer shown, the title picture comes back. According to the program's messages, deleting a layer asks first:
  "Wollen Sie die Bildebene wirklich löschen ?" The program stays in this mode: clicking the button of the hidden layer
  again asks to delete it. Click once in the drawing area first.

## First drawing

1. Start, choose **Cancel**, click the middle of the screen.
2. Click **B1** twice. The tools become usable.
3. Click the **rectangle** tool (the hatched rectangle). Click one corner, move, click the opposite corner.
4. Click the **first line** tool. Click the start, click the end (more clicks add segments), then click the right button.
5. Press `j`, then click **B1**. In the file selector press `Esc` to clear the name field, type a name, `Return`. This
   saves the layer (`.BID`).
6. **Click once in the drawing area.** Until you do, the program stays in saving mode: the tools are crossed out, and a
   click on a layer button opens the save selector again. That click may start a new line; drop it with the right button.
7. Press `s`, press `Esc`, type a name, `Return`. This saves the drawing (`.ZNG`).
8. Press `q`; at "ARCADE verlassen ?" (leave ARCADE?) press `Return` or click **OK**. You are back on the desktop.
9. Start ARCADE again and pick your `.ZNG` in the first file selector. The drawing appears with its layer shown and
   active.

**Save every layer as well as the drawing.** The `.ZNG` file holds only the names of the layer files, not the shapes.
If a layer has not been saved yet when you press `s`, the program asks for its `.BID` name first.

## The tools

In order, from the one after S3. **Finish a shape before doing anything else:** while one is in progress, a click on a
tool button counts as its next point, and key commands do nothing.

| # | Icon | What it does |
|---|---|---|
| 1 | crossing lines | **Lines** in any direction. Click point after point; the right button ends. Each segment becomes an object of its own. |
| 2 | right-angled lines | A second line tool. It works like the first, also for slanted lines, and stores the same kind of line. |
| 3 | hatched L shape | **Polygon** with corners anywhere (see below). |
| 4 | hatched irregular shape | A second polygon tool. It works like tool 3 and stores the same kind of polygon. |
| 5 | hatched rectangle | **Rectangle:** two opposite corners. |
| 6 | hatched circle | **Circle or sector:** click the centre; move and click the radius; click the start angle (`AW`); click the second angle (`DW`). Clicking the same place for both angles gives a full circle. |
| 7 | hatched quarter | **Quarter ellipse:** click where the arc starts, then where it ends. These are opposite corners of the box around the quarter. |
| 8 | hatched ellipse | **Ellipse or elliptical sector:** centre, size (both radii at once), then the two angles as for the circle. |
| 9 | **A** | **Text:** see below. |
| 10 | box with handles | **Select** objects: see below. |
| 11 | crossed-out shape; two squares when something is selected | **Copy** the selection. |
| 12 | crossed-out shape; waste bin when something is selected | **Delete** the selection. |
| 13 | **A?** | Text attributes (same as key `t`). |
| 14 | hatched box with ? | Object attributes (same as key `o`). |
| 15 | box with arrows | **Sheet format and visible part:** see below. |
| 16, 17 | corner with `EIN` or `AUS` | Two switches. Each click changes the label between `EIN` (on) and `AUS` (off). Their icons, an arrow into a corner of solid or of dotted lines, suggest pointer snapping. |

**Closing a polygon:** click the corners, then click exactly on the first corner again (the size in the status line
reads `0.00 X 0.00`), and click once more. The **right button throws an unfinished polygon away**.

## Selecting, moving, copying and deleting

1. Choose tool 10.
2. Click on the **outline** of an object, or press on an empty spot and drag a box round several objects. Black handles
   appear round the selection, the status line shows its size, and the drawing tools are crossed out.

Then:

- **Move:** press the **right** button on the selection. A dotted outline now follows the mouse; let go of the button,
  move, and **click the right button** to put it down. If that does nothing, try the left button.
- **Copy:** press `Insert` or click tool 11. A copy appears at once, 1 cm to the right and 1 cm down with the standard
  settings, and the copy is now the selection. Move it as above.
  If *Objekte kopieren* is set to more than 01, it first asks how often: the set number, 1 x, or **Abbruch** (cancel).
- **Delete:** press `Delete` or click tool 12. The program does **not** ask first.
- **Deselect:** click on an empty spot.

Dragging with the left button does not move anything: it draws a selection box.

## Turning, mirroring and grouping

Select the objects, then choose from the menu *Objekte* (quickly, as described above). The menu prints keys beside
these commands, but `*`, `(`, `)` and `+` did nothing under EmuTOS, with a US or a German ROM. Use the menu.

| Entry | What it does |
|---|---|
| **.. drehen** | turns the selection 90° counter-clockwise at once, with no window; the top left corner of its frame stayed in place |
| **.. horizontal spiegeln** | swaps top and bottom |
| **.. vertikal spiegeln** | swaps left and right |
| **.. verbinden** | makes one group: a click on any member's outline then selects them all |
| **.. auseinanderbrechen** | breaks a group up |
| **.. nach hinten** | sends to the back |
| **.. verändern** | "change". With the standard attributes, choosing it opened no window and changed nothing visible |

## Text

Choose the **A** tool, move the pointer into the drawing area, type the text, press `Return`, move the text into place
and click. While the text tool is chosen, letter keys go into the text; choose another tool before using key commands.
Type slowly: the whole line is redrawn after every key, and keys typed meanwhile are lost, more of them the longer the
line is. The font draws nothing for ä ö ü Ä Ö Ü, though the file keeps them.

**Textattribute** (`t`): **Höhe** (height, mm; starts at 2.0), **Neigung** (slant, degrees), **Winkel** (angle of the
line of text, degrees), **Stärke** (stroke thickness, pixels). **Winkel** is chosen when the window opens, so click the box
beside the one you want first, then change it with the arrow buttons `<<<  <<  <  >  >>  >>>` (`>>>` adds 1 mm of height). The window shows a sample. **Textspeicher 0–9** holds ten
text settings. **OK** closes.

## Line and fill attributes

**Objektattribute** (`o`) sets how the next shapes are drawn:

- 36 **fill patterns** (four columns of nine; the chosen one is shown inverted);
- six **line styles** (solid, dashed, dotted and dash-dot kinds);
- five **line widths**;
- drawing mode **Normal**, **Transparent**, **XOR** or **Revers**;
- **Umrandung** (draw the outline) and **Füllen** (fill);
- ten stored sets, numbered **0–9**.

## Files

| Key | Menu (*Datei*) | Does |
|---|---|---|
| `z` | Zeichnung .. laden | load a drawing (under a US EmuTOS press `y`) |
| `s` | Zeichnung .. speichern | save the drawing |
| `g` | Bildebene / Symboldatei .. laden | load a layer or symbol file: then click the button it goes into |
| `j` | .. speichern | save a layer or symbol file: then click its button |
| `a` | .. alle speichern | save all |
| | Dateien löschen: Zeichnungen (ZNG), Bildebenen (BID), Symboldateien (SMD) | delete files from disk |
| `q` | Arcade beenden | quit |

- The file selector keeps the last name in the field. Press `Esc` before typing a new one.
- After `j` and a layer button, click in the drawing area to leave saving mode.
- Saving over an existing file asks "... soll sie überschrieben werden ?" (overwrite?).
- After loading a layer or symbol file, click once in the drawing area, then click its button to show it.
- **Keep your own files out of the `DEMO` folders.** The program treats files there as examples: a single layer from
  there will not load ("Beispieldateien können nur im Zusammenhang mit einer Zeichnung geladen werden !", example files
  can only be loaded as part of a drawing). According to its messages, an example drawing also cannot be saved, and no
  further layers or symbol files can be loaded while one is in memory.
- There is no import or export of other formats.

## Zoom and view

Menu *Zoom*:

- `x` **gesamte Zeichnung:** the whole sheet, with its border.
- `c` **effektive Größe:** back to the normal size, the one you start with.
- **Ausschnitt verkleinern / vergrößern** (smaller / larger detail): the **up arrow** goes closer (from the normal size,
  2½ times larger); the **down arrow** shows more (half the size). The left and right arrows changed nothing at the
  starting view.
- **Ausschnitt verschieben** (move the visible part): key `Clr Home` (it looks like `Cir` in the menu). It opens the
  same window as tool 15.

**Tool 15** (box with arrows) opens a window that shows the sheet in white and the part now on the screen in grey.

- Drag the grey area (the pointer becomes a hand) to choose which part you see.
- The two buttons with arrows pointing together and apart stand at the top; according to their symbols they change the
  size of the visible part.
- **A4, A3, A2** and **U** (user's own), each **hoch** (portrait) or **quer** (landscape), choose the sheet format. A new
  drawing is A3 quer. The program's "DIN" sheets are inch sizes (see *Zeichnungsformate* below): **A4 hoch** is
  20.32 cm wide, not 21.
- **0–9** are numbered slots.
- **Ok** returns to the drawing. `Esc` does not close the window.

## Menu commands and their keys (as printed in the menus)

*Auswahl* (selection):

| Key | Entry | Meaning |
|---|---|---|
| `d` | Zeichnung .. ausgeben | print the drawing |
| | .. löschen | clear the drawing from memory (asks first) |
| `?` | .. Informationen | a window with file name, bytes and number of objects or symbols for B1–B6 and S1–S3, and free and used memory (use the menu: typing `?` showed nothing) |
| `+` | Bildebenen .. anzeigen / bearbeiten | show / edit layers |
| `-` | .. verbergen / löschen | hide / delete layers |

*Objekte* (act on selected objects):

| Key | Entry | Meaning |
|---|---|---|
| `+` | .. verbinden | join into a group |
| `-` | .. auseinanderbrechen | break a group up |
| `.` | .. nach hinten | send to the back |
| `*` | .. drehen | rotate |
| `(` | .. horizontal spiegeln | mirror horizontally |
| `)` | .. vertikal spiegeln | mirror vertically |
| `Ä` | .. verändern | change |
| `Insert` | .. kopieren | copy |
| `Delete` | .. löschen | delete |

*Einstellungen* (settings):

- **Bildschirm normal / revers**: black on white or white on black.
- **Fadenkreuzcursor / Kreuzcursor / Pfeilcursor**: crosshair, small cross or arrow pointer.
- **Maßleiste ein / aus**: rulers on or off.
- **Bearbeitungsmenü unten / links** (`<`): the tool row at the bottom or at the left.
- **Zeichnungsformate**: a window with the sheet sizes, each **hoch** (portrait) or **quer** (landscape): **DIN A4**
  20.32 × 27.94 cm (8 × 11 inch), **DIN A3** 27.94 × 40.64 cm (11 × 16 inch), **DIN A2** 40.64 × 55.88 cm
  (16 × 22 inch) and **User** (your own, starting at 20.00 × 29.00 cm). Rulers in **CM** (standard) or **ZOLL**
  (inch). **OK** closes. A new drawing is A3 landscape.
- **Objekte kopieren**: a window for what *copy* does: number of copies (starts at 01), **X-Verschiebung** and
  **Y-Verschiebung** (offset, 01.0 cm each) with arrow buttons for the direction, **OK**.
- **Text anzeigen / Textbox anzeigen** (`u`): show texts in full or as boxes.
- **Textattribute**, **Objektattribute**: see above.

## Symbols

Three symbol files (`.SMD`) can be in memory, on **S1–S3**. The disk has ready-made ones: `HAUS.SMD` (switches,
sockets, lamps and so on for house wiring plans) and `ELEKTRO.SMD` in the folder `SYMBOLE.DAT`, more in
`DEMO\SYMBOLE`.

**Placing a symbol:**

1. Press `g`, then click **S1**. A file selector for `.SMD` files opens. (To leave the current folder, click the close
   box at the top left of the list, then open `SYMBOLE.DAT`.) Pick `HAUS.SMD`.
2. Click once in the drawing area, then click **S1**. The symbol screen shows every symbol with its name.
3. Click a symbol. You are back in the drawing, and the symbol lies near the top left, selected.
4. Right-click to pick it up, move it where you want it, and right-click again to put it down. (A left click leaves a
   copy there and keeps the symbol on the pointer.)

 According to the program's texts, selected objects can be taken into a symbol
file as a new symbol ("Sollen die selektierten Objekte als Symbol in die Symboldatei übernommen werden ?"), and each
symbol gets a name of up to 16 characters.

The symbol screen has its own menus:

| Key | Entry | Meaning |
|---|---|---|
| `F1` | Symbole übernehmen | take symbols into the drawing |
| `F2` | Symbole verschieben | move symbols |
| `F3` | Symbole verändern | change symbols |
| `F4` | Symbole löschen | delete symbols |
| `Esc` | Zurück | back to the drawing |
| `Delete` | Symboldatei löschen | delete the symbol file |
| arrows | Eine / benutzte Seite vor, zurück | next / previous page, or next / previous used page |
| `Return` | Zu Seite ... | go to a page number |
| `F5` | Symbol vollständig anzeigen | show the whole symbol |
| `F6` | Symbolumrandung darstellen | show symbol frames |
| `?` | Info über Symboldatei | information |
| `F7` / `F8` | Nach Namen / Seiten sortieren | sort by name / by page |
| `F9` | Symbolliste ausgeben | print or save a symbol list (in mm or inch) |

## Printing

Press `d`. In the output window:

- **Druckerauswahl:** load a printer driver (`.DRU`, in the `DRUCKER` folder: Epson FX and LQ, NEC P6, Panasonic,
  HP LaserJet) with **Laden**.
- **Trennung** and **Umrandung** (frame): on (**Ein**) or off (**Aus**).
- **Ausrichtung:** **Quer** (landscape) or **Hoch** (portrait).
- **Seitenauswahl:** **Keine** (none) or **Alle** (all pages). Choose pages before printing, or the program says to
  select at least one page.
- **Drucken** prints, **Datei** writes the printer data to a file (one file per page, such as `PRINT.000`,
  `PRINT.001`), **Abbruch** cancels.

Printing to a file and a matching Epson LQ printer emulation is the way to get a picture out today.

## Help

*Hilfe > Anleitung* (key `Help`). In this free edition it shows an offer for BRCADE rather than a manual.

## Program files

| File | Use |
|---|---|
| `ARCADE.PRG`, `ARCADE.RSC` | program and its screen texts |
| `ARCADE.CHR` | text font |
| `ARCADE.FMD` | fill patterns |
| `ARCADE.ESD` | settings |
| `ARCADE.PFD` | default folders |
| `ARCADE.IND`, `ARCADE.SMB` | information pages and other program data |
| `DRUCKER\` | printer drivers |
| `DEMO\` | sample drawings (`ZEICH\HAUS.ZNG`, `ZEICH\SCHALT.ZNG`), their layers (`EBENEN\`) and symbols (`SYMBOLE\`) |

## Messages you may meet

| Message | Meaning |
|---|---|
| Eine Datei mit diesem Namen ist nicht vorhanden ! | no such file: check the folder, and clear the name field with `Esc`. A drawing shows this when one of its layer or symbol files is missing |
| Beim Laden der Zeichnung ist ein Fehler aufgetreten ! | the drawing could not be loaded |
| Sie müssen vorher einen Druckertreiber laden ! | load a printer driver first |
| Leider ist der Arbeitsbuffer voll ! | out of working memory |
| Diese Funktion ist leider noch nicht Verfügbar ! | this function is not available |
