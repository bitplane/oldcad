# Using INPUT-CAD V4 (Commodore 64, INPUT 64 magazine, 1986/87)

[![A coffee line from a house to its barn](pictures/input-cad-c64.png)](https://youtu.be/j62tr91a3MA)

INPUT-CAD is a German drawing program for technical drawings on the Commodore 64: lines in
several line types, rectangles, circles and arcs, reusable objects (symbols) and texts, on a
drawing sheet much larger than the screen. It was written by M. Gebhardt, M. Niemeyer and
F. Rosenschein and published by the disk magazine INPUT 64, "(C) INPUT 64/Verlag H. Heise
GmbH 1986". It was delivered in four parts, in the issues 11/86, 12/86, 1/87 and 2/87, and
you put the program together yourself. A patch followed in issue 5/87.

The sheet is 1024 x 1024 pixels; the screen shows 320 x 192 of it.

**It saves**, in its own format (files ending `.g`, `.l` and so on on a C64 disk). It has no
import from or export to other programs' formats.

Everything on screen is in German. This page gives the screen texts as they are, with
English meanings.

There's a [film of drawing a coffee line from house to barn](https://youtu.be/j62tr91a3MA) in it.

## Read this first

- **There is no finished program on any magazine disk.** See [Building V4](#building-v4-from-the-four-issues).
- **You can't type coordinates.** You move the cursor, and the status line shows where it is.
  For exact and repeatable points, store positions on the number keys.
- **The C64's ← key switches the cursor step** between 1 pixel and 8 pixels.
- **The cursor keeps moving as long as you hold a key.** Tap for one step. In an emulator,
  turn warp mode off.
- **STOP** (RUN/STOP, the PC's Esc in VICE) goes back one level. There is no undo.
- **Loading adds to what is in memory.** Clear the memory first (main menu `L`, then `G`).
- **A file name field keeps the old name's length.** What you type overwrites it letter by
  letter. See [Save and load](#save-and-load).

## Building V4 from the four issues

You need the disks of INPUT 64 11/86, 12/86, 1/87 and 2/87 (and 5/87 for the patch) and an
empty formatted disk of your own. Disk images and scans of the booklets are at
pagetable.com, under `docs/input64/`.

### 1. Save the four parts from the magazine

For each issue: start the magazine (`LOAD"*",8,1`), page through the contents with SPACE
(*Leertaste*) until **I N P U T - C A D** is shown, and press RETURN. It is programme 01 in
11/86, 05 in 12/86, 02 in 1/87 and 05 in 2/87. On the program's title screen, put your own
disk in the drive, press **CTRL+S**, then **D**, then RETURN.

| Issue | File written to your disk |
|---|---|
| 11/86 | `cad v1` |
| 12/86 | `cad v2 erzeugen` |
| 1/87 | `cad v3 erzeugen` |
| 2/87 | `cad v4 erzeugen` |

In 1/87 a printer set-up form, **DRUCKER ANPASSEN FUER INPUT-CAD**, comes first. This is the
place to choose your printer ([Printing](#printing)). Leave it with STOP to keep the preset
for the Commodore MPS-801/803.

Don't rename the files: the next steps look for these names.

### 2. Join them

Switch the C64 off and on. Then, with your disk in the drive:

```
LOAD"CAD V2 E*",8
RUN
```

It asks **BITTE DISKETTE/CASSETTE MIT CAD V1 EINLEGEN** (insert the disk with `cad v1`):
press **D**. It then asks whether SuperTape (a fast tape system) is to be built in: **N** if
you use disks, which leaves 1792 bytes more memory. Then it asks for the disk to write to
(**... GESICHERT WERDEN SOLL**): press **D**. At the end it says **ALLES O.K.** and has
written `cad v2`. A key press resets the computer.

Do the same with `LOAD"CAD V3 E*",8` (needs `cad v2`, writes `cad v3`) and then
`LOAD"CAD V4 E*",8` (needs `cad v3`, writes `cad v4`, 148 blocks). Never skip a part.

### 3. The patch from issue 5/87

The patch corrects what the magazine reported in 4/87 and 5/87:

- circles sometimes moved to other positions;
- the program could crash when the last object was deleted;
- printing always left out the last column.

(The third fault listed in 4/87, a false error message after saving with SuperTape, can be
ignored according to the magazine.)

In issue 5/87 open **I D - W e r k s t a t t** (programme 04), press RETURN on
**CAD.Patch**, wait for it to load, press **CTRL+S**, then **D**, and type a name, for
example `cad patch`. Then, outside the magazine:

```
LOAD"CAD PATCH",8
RUN
```

Load it with `,8`, **not** `,8,1`: with `,8,1`, `RUN` just answers `READY.`. It asks for the
disk with `cad v4` (press **D**), then for the disk to write to (press **D**), and writes
**`cad v4/1`**. Its main menu says **INPUT-CAD V4 1**. This page describes that version;
the drawing files are those of V4.

## Starting it

```
LOAD"CAD V4/*",8
RUN
```

The name on the disk is padded with spaces to 16 characters, so use the `*`. Loading from an
emulated 1541 takes about two minutes. It needs no key, dongle or serial number.

In the emulator VICE (`x64sc`), attach your disk image with Alt+8, or give it on the command
line. Keys, with VICE's default (symbolic) keyboard map:

| C64 key | PC key |
|---|---|
| RUN/STOP (**STOP** here) | Esc |
| ← (cursor step) | End |
| HOME | Home |
| CTRL | left Ctrl |
| cursor keys | cursor keys |
| F1, F3, F5, F7 | F1, F3, F5, F7 |
| F2, F4, F6 (C64: SHIFT + F1, F3, F5) | F2, F4, F6 |
| DEL | Backspace |

Alt+W switches warp mode, which is useful for loading and must be off while you draw.

## Main menu (HAUPTMENUE)

| Key | Entry | Meaning |
|---|---|---|
| `Z` | ZEICHNEN | draw |
| `S` | SPEICHERN | save and load |
| `D` | DRUCKEN | print |
| `L` | LOESCHEN | delete parts of the memory |

## A first drawing

A rectangle with a line under it, saved as `PLAN 1`. Watch the numbers in the status line: a cursor key or
the space bar held a moment too long repeats.

1. At the main menu press `Z`. The screen **\*\*\* ZEICHNEN \*\*\*** appears.
2. Press RETURN. The drawing screen appears, with
   `F1:LINIE F3:OBJEKT F5:TEXT F7:KOPIEREN` below it.
3. Press F1. The status line says **LINIE SETZEN:** (place a line) and shows the cursor
   position.
4. Press HOME (`0; 0`), then ← once for 8-pixel steps.
5. Tap cursor right 5 times and cursor down 5 times: `40; 40`. Press SHIFT+1 to remember it.
6. Tap right 20 times: `200; 40`. SHIFT+2. Tap down 10 times: `200; 120`. SHIFT+3.
7. Now draw the rectangle: press `R`, then `1`, RETURN, `3`, RETURN. A sample of the line
   appears after **LINIENTYP (CRSR,<,>)?**; press RETURN to accept it.
8. STOP goes back to the drawing screen. Press F1 again, then `1`, tap down 15 times
   (`40; 160`), RETURN, tap right 20 times (`200; 160`), RETURN. The line type is asked for; press RETURN.
9. Press STOP three times (leaving line drawing, the drawing screen and the ZEICHNEN
   menu). You are at the main menu.
10. Press `S`, then `N`. The field shows the old name, `GRAPHIK 1`. Type `plan 1` (it appears as
    capitals), then three spaces to cover the rest. Check that the line reads `NAME: PLAN 1`, press
    RETURN, then `S`.
11. STOP returns to the main menu.

To open it again after a restart: `S`, `N`, type `plan 1` and three spaces, RETURN,
`L`, wait for the disk, STOP, `Z`, RETURN. The rectangle, the line and positions 1 to 3 are back.

## The cursor and coordinates

The same keys work when you place lines, rectangles, circles, objects, texts and when you
delete :

| Key | Does |
|---|---|
| cursor keys | move one step, and go on moving while held |
| ← | switch between 1-pixel and 8-pixel steps |
| HOME | jump to the top left |
| SHIFT + 1 to 9 | store the current position |
| 1 to 9 | jump to a stored position |
| `-` | jump to the middle between the cursor and position 9 |
| `+` | jump on, from position 9 through the cursor, by the same distance again |

`x` counts to the right and `y` downwards, in pixels, from `0; 0` at the top left of the
sheet. The cursor may leave the screen: lines can run far beyond the visible part.

To find the middle of a line: go to one end, press SHIFT+9, go to the other end,
press `-`. To double a line: store the end that stays with SHIFT+9, go to the other end and
press `+`.

For example, with `40; 40` in position 9 and the cursor at `120; 120`, `-` goes to `80; 80`; `+` from
there goes back to `120; 120`, and `+` again to `200; 200`.

There is one cursor for everything: a new line, object or text starts where the last one left it,
which may be off the screen. Storing over a used position gives no warning.

The nine positions are listed under **POSITIONEN** on the ZEICHNEN screen. They are saved
with *Gesamtdaten*.

## The ZEICHNEN menu

The screen shows:

- **DARSTELLUNG** (what is displayed): `LINIEN`, `OBJEKTE`, `TEXTE`, `LOESCHEN`, each `JA`
  (yes) or `NEIN` (no).
- **FREIER SPEICHER**: free memory, as a percentage of 14080 bytes.
- **BILDSCHIRMPOS.**: which part of the sheet the drawing screen shows (`LINKS` left,
  `OBEN` top, `RECHTS` right, `UNTEN` bottom), pictured by a small frame in the big one.
- **POSITIONEN**: the stored positions 1 to 9.

| Key | Goes to |
|---|---|
| RETURN | **GRAPHIK**, the drawing screen |
| `O` | **OBJEKTE**, the object editor |
| `L` | **LIN.TYPEN**, the line type editor |
| `V` | move the whole drawing |
| cursor keys, ← | move the screen window over the sheet (the small frame) |
| F1 / F2 | show lines: `LINIEN : JA` / `NEIN` |
| F3 / F4 | show objects: `OBJEKTE : JA` / `NEIN` |
| F5 / F6 | show texts: `TEXTE : JA` / `NEIN` |
| F7 / F8 | rebuild the screen: `LOESCHEN: JA` / `NEIN`. With `NEIN`, things you delete stay visible until the screen is next rebuilt (press F7) |
| STOP | main menu |

## Drawing

On the drawing screen:

| Key | Does |
|---|---|
| F1 | **LINIE**: lines, and from there rectangles and circles |
| F3 | **OBJEKT**: place an object |
| F5 | **TEXT**: write a text |
| F7 | **KOPIEREN**: make an object from part of the screen |
| DEL | delete any single part |
| F2, F4, F6 | delete the last line, last object, last text at once |
| SHIFT + H | print the screen (hardcopy) |
| STOP | back to the ZEICHNEN menu |

F2, F4 and F6 ask nothing.

### Lines

Press F1. Move to the start and press RETURN, move to the end and press RETURN. The status
line then shows **LINIENTYP (CRSR,<,>)?** with a sample:

| Key | Does |
|---|---|
| cursor up / down | thin / thick |
| `.` / `,` | next / previous line type |
| RETURN | draw |

The chosen type and thickness stay for the next line. After drawing, you are asked for the
next line, and the end of the last one is offered as a position, which makes chains of lines
quick. STOP leaves line drawing.

### Rectangles

In line drawing press `R`. Give two opposite corners with RETURN each, choose the line type
as above, RETURN. A rectangle is stored as four lines. STOP goes back to the drawing
screen (the booklet says to line drawing): press F1 for the next line.

### Circles and arcs

In line drawing press `K`. A preview circle appears and the status line shows
`KREIS x; y R: radius SW: start EW: end`. All can be changed at once:

| Key | Does |
|---|---|
| cursor keys, ←, 1 to 9, HOME | move the centre |
| `+` / `-` | larger / smaller radius, up to 127; it starts at 42 |
| `S` / SHIFT+S | raise / lower the start angle `SW` |
| `E` / SHIFT+E | raise / lower the end angle `EW` |
| ↑ | back to the last position |
| RETURN | accept |

**Angles.** A full turn is 1024 units. **0 is at the bottom of the circle** (6 o'clock), and the
numbers run anticlockwise: 256 (90 degrees) is at the right, 512 at the top, 768 at the left. The
arc is drawn from `SW` anticlockwise to `EW`. `SW: 0 EW: 1023` is a whole circle, and so is any
`EW` equal to `SW`.

| Arc | SW | EW |
|---|---|---|
| quarter from the bottom to the right | 0 | 255 |
| upper half | 256 | 767 |

With ← set to 8, radius and angles change in steps of 8. The angles wrap round: one `E` at
`EW: 1023` gives `EW: 7`, so 32 presses give 255. A short arc may lie outside the screen, leaving
only the centre to be seen.

After RETURN the status line says **KREISTYP (CRSR,<,>,M)**: choose thickness and line type as for
a line, press `M` to switch the centre mark on or off (an `M` appears after the prompt), then RETURN.
The status line then shows **KREIS** again for the next circle; STOP leaves.

The centre mark is off when the program starts. The circle keeps **its own** centre, radius, angles
and mark setting from one circle to the next: it does not start at the drawing cursor, and the first
one appears at `80; 80`. Move it with the cursor keys.

### Texts

Press F5. At **TEXT:** type the text and press RETURN. Besides capital letters you can use the
C64's graphic characters (SHIFT or C= with a letter), and CTRL+9 / CTRL+0 switch reverse letters on
and off. Then:

1. Move to the place of the text's top left corner and press RETURN.
2. Set size and direction: cursor right wider, left narrower, up smaller, down larger;
   `.` and `,` turn the text in steps of 90 degrees.
3. RETURN writes it.

Size and direction stay as set for the next text, so set them back after a large or turned one.
A text holds at most 34 characters; further typing overwrites the last one.

The status line for step 2 is `TEXTART (CRSR,<,>):` with a size sample and the angle
(`0 GRAD`). An empty RETURN at the text prompt brings back what was typed last, which may
be a file name typed since; press RETURN again to use it. After a text is written, **TEXT:** asks for
the next one. STOP leaves.

### Objects

Objects are small pictures you define once and place as often as you like, up to 254 if
memory allows. There are two shapes of object: a wide one and a tall one.

**The object editor** (`O` in the ZEICHNEN menu): **ZU EDITIERENDES OBJEKT WAEHLEN** (choose the
object), **WAEHLEN MIT CRSR UP/DOWN, RETURN**. The object stored under the shown **NUMMER** is
pictured. Cursor up/down only steps through the numbers that exist: with one object defined it stays
at `1`. **To make a second object use F7 (copy) on the drawing screen**, which proposes the next number
(copy an empty part of the drawing to start with an empty field). The editing field is made of three squares of 48 × 42 points: use either the two side by
side (96 × 42; `SPALTE` 0 to 95, `ZEILE` 0 to 41) or the two above each other; which it is depends on
where you set points.

The screen is headed **OBJEKT EDITIEREN**, shows **NUMMER** (number), **SPALTE** and **ZEILE**
(column, row) and a key list (**FUNKTIONEN**):

| Key | Screen text | Does |
|---|---|---|
| `+` | SETZEN | mode: set points |
| `-` | LOESCHEN | mode: erase points |
| `*` | INVERTIEREN | mode: invert points. **The editor starts in this mode** |
| cursor keys | | move the point cursor, one point a tap (← does nothing here) |
| RETURN | | set, erase or invert the point |
| `D` | DAUERFUNKTION | keep the mode on, so that moving draws; `D` again stops |
| `F` | FUELLEN | fill from the cursor |
| `I` / `L` | TEIL INVERT. / TEIL LOESCHEN | invert / clear the whole square the cursor is in |
| `X` | SPIEGELN | mirror left to right |
| `Y` | SPIEGELN | mirror top to bottom |
| CLR | | empty the field |
| SPACE | VERLASSEN | finish |
| STOP | | give up without saving |

The `+ - *` and `D` in the bottom line light up to show the mode. `D` can still be on the next time you
open the editor: look before you press it.

- **Draw outlines with `+`.** In invert mode a point passed twice goes out again, for example the
  corner where a square closes.
- **FUELLEN only works to the right and downwards from the cursor.** Put the cursor just inside the
  top left corner of the area; a rectangle then fills with one press. Started in the middle, `F`
  fills only part, and pressing it again there does not finish the job.

SPACE asks **ALTE DEFINITION LOESCHEN? (RETURN/SPACE)** (delete the old definition?): RETURN yes,
SPACE no. After RETURN you are back at the ZEICHNEN menu.

**Copying from the drawing** (F7): a frame of object size appears, with
**AUSSCHNITT WAEHLEN (CRSR,SPACE,RETURN)** (choose the section). SPACE switches between the wide and
the tall shape, cursor keys and ← move the frame, STOP gives up. RETURN takes what is
inside and asks for the object number, as above, proposing one; RETURN again opens the copy in the
object editor. After SPACE and RETURN there you are at the ZEICHNEN menu: press RETURN to get back
to the drawing. The original stays on the drawing. This is the easy way to make an object out of a
circle or a few letters.

**Placing** (F3): the status line shows **OBJEKTPOSITION : x; y NR. n** and the object is pictured at
the cursor. Move to the place, choose the object with `.` and `,`, press RETURN. STOP leaves.

### Deleting single parts

DEL on the drawing screen shows **WAS LOESCHEN ?** (delete what?) with the cursor position at the
right: move to the spot and press RETURN. What is found there blinks and the program asks
**DIESE LINIE LOESCHEN?**, **DIESES OBJEKT LOESCHEN?** or **DIESEN TEXT LOESCHEN? (RETURN/SPACE)**:
RETURN deletes it, SPACE keeps it. Every line, then object, then text at the spot is offered in turn
. Then **WAS LOESCHEN ?** comes back for the next one; STOP leaves. Circles and rectangles
count as lines.

### Moving the whole drawing

`V` in the ZEICHNEN menu shows **VERSCHIEBEN** with `RECHTS` and `UNTEN` (right, down)
at 0 and `LINKS` and `OBEN` (left, up) at 1024, the size of the sheet. The pairs are one shift seen from
both sides: 4 to the right shows as `RECHTS 4`, `LINKS 1020`. Set the shift with
the cursor keys (← for the step, HOME sets it back to 0), then RETURN. Everything on the
sheet moves, and what leaves one side comes in at the other; STOP cancels.

**Don't move lines across an edge of the sheet.** Each end wraps round on its own, so a line with
one end over the edge is left with ends at both sides of the sheet, and is no longer drawn on the
screen. Undo it by moving back by the same amount.

## The line type editor

`L` in the ZEICHNEN menu opens **LINIENTYP - EDITOR**. It shows the line types as rows of
points that you can redraw.

| Key | Does |
|---|---|
| `+`, `-`, `*` | mode **SETZEN** (set), **LOESCHEN** (erase), **INVERTIEREN** (invert) |
| cursor keys | **CURSOR BEWEGEN**, move |
| RETURN | **PUNKT INVERTIEREN**, change the point and step one to the right |
| HOME | **AUSGANGSPOSITION**, start position |
| DEL | **LINIE LOESCHEN**, clear the row |
| SPACE | leave **MIT UEBERNAHME** (keep the changes) |
| STOP | leave **OHNE UEBERNAHME** (discard them) |

Lines, rectangles and circles store only the number of their line type. Changing a pattern
changes every line drawn with it. Type 0, the solid one, can't be changed. `N` in the delete
menu brings back the standard types.

## Save and load

Main menu `S` opens **\*\*\* SPEICHERN \*\*\***, showing **DATENART** (kind of data),
**NAME** and **GERAET** (device).

| Key | Entry | Meaning |
|---|---|---|
| `L` | LADEN | load |
| `S` | SPEICHERN | save |
| `D` | DISKBEFEHLE/-INHALT | disk commands and directory |
| `N` | NAMEN AENDERN | change the name |
| `G` | GERAET WAEHLEN | choose the device (8 or 9; 7 is SuperTape) |
| `A` | ART DER DATEN WAEHLEN | choose the kind of data |

**The name.** The field starts as `GRAPHIK 1`. After `N`, what you type overwrites the old
name from the left; RETURN accepts. To replace a longer name by a shorter one, type spaces
over the rest.

**The kinds of data**, stepped through with `A`:

| DATENART | Saved or loaded |
|---|---|
| Gesamtdaten | everything (all data) (`.g`) |
| Linien | the lines, with rectangles and circles, and the line type patterns (`.l`) |
| Objekte | the object pictures and their places (`.o`) |
| Texte | the texts and their places (`.t`) |
| Objektdefinitionen | the object pictures only (`.i`) |
| Linientypen | the line type patterns (`.k`) |
| Parameter | the stored positions, the last cursor position and the screen window (`.p`) |

The disk file name is your name, filled up with spaces to 14 characters, followed by a dot
and a letter for the kind of data, for example `PLAN 1        .g` for *Gesamtdaten*.
Keep a note of name and kind: both are needed to load. You type only the name; the program adds
the spaces, the dot and the letter.

A *Gesamtdaten* file also brings back the screen window it was saved with. If a loaded drawing seems to be
cut off or missing, move the window with the cursor keys on the ZEICHNEN screen.

Loading **adds** to what is already there. Lines only drawings can be combined this way.
Use a new name for each save: saving under a name that is already on the disk ends in
**- FEHLER -** (error).

**Disk commands.** `D` opens **DISKETTENKOMMANDO/INHALT**:

| Key | Screen text | Does |
|---|---|---|
| `D` | DISKETTENINHALT, GESAMTES VERZEICHNIS | show the whole directory |
| `A` | ART DER DATEN WAEHLEN | choose which kinds the directory lists |
| `K` | KOMMANDO SENDEN | send a command to the drive, without quotation marks, for example `N:CAD,IN` to format a disk |
| `S` | STATUS AUSLESEN | read the drive's error message, e.g. `STATUS: 00, OK,00,00` |

The directory shows each file's name, its ending, its size in blocks and its kind (`GESAMT` for a
*Gesamtdaten* file, `FREMDDAT` for a file that is not a drawing), and **FREIE BLOECKE** (free
blocks). Move the `>` `<` marks with cursor up/down and press RETURN: you are back at
**SPEICHERN** with that file's name filled in.

If a disk access fails, confirm the message with RETURN and then read the error channel with `S`
here.

With tape (SuperTape) the program always reports an error after saving; ignore it
. The C64's normal tape format can't be used.

## Delete (LOESCHEN)

Main menu `L`:

| Key | Entry | Removes | Then says |
|---|---|---|---|
| `G` | GESAMTEN SPEICHER LOESCHEN | everything. It asks **ACHTUNG: SPEICHER WIRKLICH LOESCHEN ?**: `J` for yes | |
| `L` | LINIEN | all lines | |
| `O` | OBJEKTPOSITIONEN | the placed objects; the object pictures stay in the editor | OBJEKTE SIND GELOESCHT ! |
| `D` | DEFINITIONEN & OBJEKTE | object pictures and places | DEFINITIONEN & OBJEKTE SIND GELOESCHT ! |
| `T` | TEXTE | all texts | TEXTE SIND GELOESCHT ! |
| `N` | NORMALE LINIENTYPEN | your line types: the standard ones come back | STANDARDLINIENTYPEN DEFINIERT ! |

Only `G` asks before it deletes. STOP returns to the main menu. (The booklet describes `O` the other
way round, as removing the pictures and keeping the places; the program does as the table says.)

## Printing

Main menu `D` opens **\*\*\* DRUCKEN \*\*\***. The part of the sheet to be printed is marked
by two corner angles; at the start it is `LINKS 0, OBEN 0, RECHTS 319, UNTEN 1023`.

| Key | Does |
|---|---|
| SPACE | choose which corner to move (**UMSCHALTEN**) |
| cursor keys, ←, 1 to 9 | move the corner |
| F1 / F2 | print lines: yes / no |
| F3 / F4 | print objects: yes / no |
| F5 / F6 | print texts: yes / no |
| RETURN | print (**DRUCKEN**) |
| STOP | main menu |

The screen also lists **DARSTELLUNG** (lines, objects, texts: `JA` / `NEIN`) and **AUSSCHNITT**
(the four edges). While it works, the program shows **BERECHNUNG** (calculating), then returns to
this screen.

The width can't exceed the printer width set up for the program.

### The printer set-up

The form is shown when you open INPUT-CAD in issue 1/87, before you save `cad v3 erzeugen`,
so the choice is built into the program you then join. To change printers, save that part
again and repeat the joining from `cad v3` on. Its fields are device and secondary address,
up to eight codes before and after the number of data bytes to switch on graphics, the line
feed code, number of pins (7 or 8), the value of the top bit, whether the bit order is
reversed compared with the MPS-801, and the maximum print width in dots (`01E0` = 480,
`03C0` = 960). Keys: cursor keys, SPACE, CLR (empties a field), STOP ends.

| Key | Preset |
|---|---|
| `M` | MPS-801 / MPS 803 (the default) |
| `S` | Star NL-10 with Star interface, 960 dots |
| `A` | the same, 480 dots |
| `E` | Epson FX-80 / Data Becker interface, 960 dots |
| `W` | the same, 480 dots |

With the Data Becker interface, DIP switch 2-4 must be on, or there is no line feed
. Settings for further printers were printed in the 4/87 booklet.

## Files

A drawing saved as *Gesamtdaten* (`.g`) is one small program file (PRG) on the disk, holding the last cursor position, the
nine stored positions, the lines, objects, texts and the eight line type patterns. Its contents end in
the characters `FROSCH@@@`, which you will see in every file; they don't come from your
drawing and are not part of the file name; you never type them. A small drawing takes 1 block. *Linien* files end in `.l`
and load on their own, bringing back lines, rectangles, circles and arcs.

## Known faults and odd behaviour

- V4 without the patch: see [the patch](#3-the-patch-from-issue-587).
- Memory is 14080 bytes for the whole drawing.

## Other colours

The magazine gave a way to change the colours (4/87): load V4, and before `RUN`
`POKE` the background and border colour (0 to 15) into address 6577, and the drawing colour,
the same value each time, into 7667, 11211, 11570, 13026, 13580 and 28410. Save the program
again to keep it. The addresses were published for `cad v4`; check them before using them on
a patched copy.
