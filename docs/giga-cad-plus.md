# Using GIGA-CAD Plus (Commodore 64 / C128, 1986)

[![A water stand for an old dog](pictures/giga-cad-plus.png)](https://youtu.be/h5veHHZed-E)

GIGA-CAD Plus is a German 3D design program for the Commodore 64 by Stefan Vilsmeier and Stefan Lippstreu, published by Markt & Technik in 1986 as a book with disks. Its Info screen calls it version 2.0. It is the enlarged successor of Vilsmeier's Giga-CAD. You build objects out of flat polygons, turn and move them, and have them drawn as wire frames, with hidden lines removed, or shaded with a light source. It can also draw pictures at 640 × 400 and 1000 × 640 points across several files, and calculate short animations ("films").


There's a [film of drawing a water stand for an old dog](https://youtu.be/h5veHHZed-E) in it.

The full manual is Stefan Vilsmeier, *GIGA-CAD Plus auf dem C64/C128*, Markt & Technik 1986 (scan: <https://archive.org/details/giga-cad-plus-auf-dem-c-64-c-128>).

## What you need

- A C64, or a C128 in C64 mode (see the `leser-info` file on the disk).
- A 1541 disk drive. The system disk is double-sided. Floppy speeders may have to be switched off.
- A joystick in **port 2**. The joystick is the mouse of this program.
- A second, empty formatted disk for your own work. The system disk has almost no free space.

### Running it in an emulator today

In VICE (`x64sc`), attach side 1 of the system disk to drive 8, keep **true drive emulation** on, set up a joystick (for instance the numeric keypad) in **control port 2**, and type the load command or use *Autostart*. **Warp mode** (Alt+W) makes loading and calculating bearable; switch it off before moving the cursor, or the cursor jumps across the screen. With VICE's default keyboard layout the C64 keys that this program uses most are:

| C64 key | what it is for | VICE |
|---|---|---|
| **←** (arrow left, top left of the keyboard) | finish, confirm, go back | `End` |
| **↑** (arrow up) | fix a corner in the 3D editor, lift a selected surface | `^` |
| **CLR/HOME** | clear the drawing | `Home` |

Quit VICE from its menu after saving, rather than killing it, so that the disk image is written completely.

## Starting

    LOAD"GIGA-CAD PLUS",8,1          or   LOAD"*",8,1
    RUN

A title picture appears while the rest loads. Press the fire button to go on. You are now in the start menu with an empty (or the last) object. At real speed the whole start takes some minutes on a 1541.

## How you operate it

- **Menu bar.** The top line holds the menus. Move the blinking cross onto a word with the joystick and press fire. Keep the middle of the cross *inside* the bar; a cross just below the word does nothing.
- **Menus that fill the screen** list entries as `A.`, `B.` … or `a.`, `b.` …: press that letter. Press **←** (often fire also works) to leave.
- **Yes/no questions** are answered with **J** (*ja*, yes) or **N** (*nein*, no).
- **Text and number prompts** end with `?` and often already contain a proposal. Press **RETURN** to accept it, or type over it. **Typing only replaces as many characters as you type.** If `Endbild ? 24` is proposed and you type `3`, the entry reads `34`. Type a space over the left-over characters (`3`, space).
- **←** typed in place of a name usually cancels and returns to the previous menu.
- **Wait for the screen.** While the program loads or recalculates, keys and joystick are ignored without any sign. Wait until the drawing blinks or the cross is back.
- The joystick cursor speeds up the longer you hold one direction. Move in short pushes for exact placing.
- **`Systemdiskette einlegen !`** (insert the system disk) appears whenever another part of the program has to be loaded. Put the system disk in and press a key or fire.

The program does not fit into memory in one piece. It consists of an *object handling part* (the start menu) and an *input part* (the **Editor**), which are loaded from disk as you change between them.

### Border colours

| border | meaning |
|---|---|
| light blue | normal |
| light grey | calculating a picture |
| red | calculating a transformation |
| dark blue | recording a transformation matrix (after f3) |
| green | previewing the matrix (after f1) |
| blue, in *Korrektur* | redrawing switched off with f3 |

## Coordinates and units

One unit is one pixel of the 2D editor; grid dots there are 10 units apart. The small cross in the middle is the origin, where the axes of rotation meet. The program calls the axes **X** (depth, towards you), **Y** (across, positive to the right) and **Z** (height, shown upwards). (Inside object files Z is stored positive downwards.) Coordinates may run from -2048 to 2047; about -160 to 160 fits on the screen, and lines that stick out are clipped but kept.

An object may have up to about 421 surfaces, a surface up to 50 corners, and up to 32 named parts (*Makros*).

## The start menu

    Editor  Form  Disk  Zoom  Info  Display  Spezial  Modi

The screen under it shows the whole object from the front.

| menu | what it does |
|---|---|
| **Editor** | build and correct objects (loads the input part) |
| **Form** | turn, move, stretch the whole object |
| **Disk** | load, save, directory, disk commands |
| **Zoom** | choose the part of the drawing that is shown |
| **Info** | version and copyright screen |
| **Display** | calculate the picture full screen, in the chosen mode |
| **Spezial** | high-resolution pictures and films |
| **Modi** | how pictures are drawn: perspective, hidden lines, shading, light, cut plane |

A menu that is switched on is shown inverted in the bar.

## The Editor

The Editor's bar reads

    Flächen  3D-Editor  Korrektur  Form  Makro  Disk  Exit

(*surfaces, 3D editor, correction, shape, macro, disk, exit*). The screen is split in four: **top left** the view from the side, **top right** from the front, **bottom right** from above, and **bottom left** twelve icons for transformations. **Exit** goes back to the start menu (this loads for a while). The other way round, **Editor** in the start menu may ask for the system disk.

## Flächen: drawing a surface (2D editor)

A grid appears with a cross at the origin.

1. Move the cross to the first corner and press **fire**. A "rubber band" line now follows the cross.
2. Press fire at each further corner. The band runs from the cross to both the first and the last corner. The last corner too needs a fire press.
3. Press **←** to finish. The outline is closed by itself. (Firing on the first corner again does not end the surface.)

With fewer than three corners the surface is dropped. Do not let edges cross each other; the enclosed part comes out wrong in shading.

| key | effect |
|---|---|
| fire | set a corner |
| **L** | delete the last corner and put the cross back there |
| **SHIFT + CLR/HOME** | clear the whole drawing |
| **C** | arc or circle (below) |
| **@** | start a hole (below) |
| **R** | switch to rotation-body input and back |
| **←** | finish |

**Circles and arcs.** Set one corner: it is a point on the circle. Move the cross to where the centre shall be, do *not* press fire, press **C**. Answer `Anzahl der Eckpunkte ?` (number of corners) and `Winkel ?` (angle, 360 proposed). The arc is computed clockwise from your point; the cross is left at its end and you may go on drawing. Because arcs run clockwise, enter the other corners clockwise too. A full circle needs nothing more than **←**. Total corners per surface: 50.

**Holes.** When the outer outline is complete, press **@** *instead of* ←. A new cross appears; draw the hole like a surface. Press @ again for each further hole, and ← at the very end; the whole surface then blinks for placing (a second ← fixes it). This is how windows in walls or the letter A are made.

## Placing a surface in space

After ← the four-way view returns and the new surface **blinks** in all three views. It is not yet fixed: everything you do now applies to it. **←** fixes it where it is.

### The twelve icons

The columns stand for the axes **X**, **Z** (vertical), **Y**, and a freely placed *variable axis*. The rows are **turn**, **move**, **stretch**. Each icon also has a key:

| row | X | Z (up) | Y | variable axis |
|---|---|---|---|---|
| turn | **1** | **2** | **3** | **A** |
| move | **4** | **5** | **6** | **B** |
| stretch | **7** | **8** | **9** | **C** |

**0** stretches along all three axes at once.

There are three ways to use them.

1. **Typing (most exact).** Press the key, answer the prompt and press RETURN: `Drehwinkel ?` (angle of turn, 90 proposed), `Verschiebungssummand ?` (distance, 50 proposed), or a stretch factor. A factor of **-1 mirrors**; factors are limited to 32. Remember to blank out left-over digits of the proposal. With **4** a positive distance moves *away* from you; **5** positive moves up; **6** positive moves right.
2. **Joystick.** Point at an icon and press fire; it turns dark. Push **up/down** for a big step along/against the arrow, **right/left** for a small one. Press fire again to release it. Steps: turn 15° / 1.5°, move 20 / 2 units, stretch by 1.2 / 1.02.
3. **SHIFT or C= plus the key.** SHIFT gives the big step along the arrow, C= the big step against it; holding the keys repeats.

### Transformation matrix: f3, f1, f2

Several turns, moves and stretches can be recorded as one step.

- **f3** starts recording; the border turns dark blue. What you now enter changes nothing on screen, it is only stored. **f3** again ends recording and the border turns light blue.
- **f1** applies the stored step to the blinking surface. (During recording it previews it with a green border until you press a key.)
- **f2** puts the blinking surface back to where it was before.
- Pressing f3 twice in a row empties the matrix.
- **f5** selects one of three matrices, 1 to 3. Films use them.

### Variable axis

Choosing an icon of the fourth column shows the axis. To place it, make sure no icon is selected and press **P**; the axis blinks and can be moved and turned with the first three columns. Press **P** again when it is right. It can be saved and loaded (*Disk*).

### Duplicate, connect, repeat

These keys work while a surface blinks.

| key | effect |
|---|---|
| **+** | fix the blinking surface where it is and continue with a copy of it (the copy lies on top; move it away to see both) |
| **\*** | after **+**: join the original and the moved copy with side surfaces, making a solid. Use it only after duplicating |
| **SHIFT + \*** | the same, but throw the original away; use it when that face would end up inside the solid |
| **L** | delete the blinking surface |
| **W** | repeat: asks `Funktion ?` (**+** duplicate only, **\*** duplicate and join, **SHIFT + \*** join and drop the inner face), then how often, then a macro name. The stored matrix is applied each time. A spiral stair is one step, a matrix "turn and raise", and W |
| **.** (full stop) | pull a point out of the surface: a 3D cursor appears; move it, press **.** again, and triangles join the point to the surface. SHIFT + . drops the base. Repeated on the new triangles it makes rough, "fractal" landscapes |
| **M** / **SHIFT + M** | add the surface to a named part / choose which part |
| **V** / **SHIFT + V** | apply / choose whether this surface's edge lines are drawn in shaded pictures |
| **←** | fix and finish |

## 3D-Editor: drawing straight into space

The three views get a dot grid (two dots apart = 10 units) and each shows a cross: it is one cursor seen from three sides.

- Joystick: the cursor moves in the plane of the front view (top right).
- **Fire held** + joystick up/down: the cursor moves in depth.
- **↑** fixes a corner. (Fire cannot do it here.)
- **←** fixes the surface and leaves. To enter several surfaces without leaving, there is a second key, shown in the book, that fixes the surface and resets the cursor; **F** instead turns the finished surface into a blinking one that can be moved, turned and duplicated.
- **L** deletes the last corner, **CLR/HOME** the whole surface.

The cursor speeds up while you push. Four or more corners that are not in one plane give a twisted surface, which shading may draw wrongly.

## Rotation bodies (in Flächen)

Press **R** in the 2D editor. A vertical axis appears in the middle; the cross stays on the right half and the left half shows the mirror image. Enter the profile, from top to bottom for example, with fire; the outline need not be closed, and points on the axis close the body. **C** draws arcs (a half circle from above the centre gives a sphere). **L** deletes the last point, **R** switches back to surfaces. Press **←** and answer:

| prompt | meaning |
|---|---|
| `Anzahl der Facetten ?` | number of facets for each segment of the profile |
| `Rotationswinkel ?` | angle turned through, 360 proposed. The facets are spread over this angle: 6 facets over 180° is half a 12-sided body |
| `Randlinien sichtbar ?` | draw the facet edges in shaded pictures? `nein` (no) is proposed; `ja` is yes |
| `Makro-Name ?` | a name for the body |

The body then blinks and is placed like a surface; **←** fixes it. It is stored as a named part (*Makro*). If it needs too much memory the program says `Zu wenig Speicherplatz!` (not enough memory) and asks for fewer facets. A sphere of 12 profile points and 24 facets nearly fills the memory. With fewer than two points ← just returns.

## Korrektur: changing what is there

In the Editor. A menu `Korrektur-Optionen`:

| entry | meaning |
|---|---|
| `A. Flaeche selektieren` | pick a surface |
| `B. Makro selektieren` | pick a named part |
| `C. Bekanntes Makro anwaehlen` | pick a part by typing its name |
| `D. Alles loeschen` | delete everything; asks for confirmation, **J** = yes. The variable axis and matrix are reset too. Save first |

After A, B or C the chosen surface or part blinks:

| key | effect |
|---|---|
| **+** / **-** | next / previous surface (or part), in order of creation |
| **SHIFT +** / **SHIFT -** | ten forward / back |
| **L** | delete it. There is no undo. The redraw takes a while |
| **f3**, then **f1** | (surfaces) stop redrawing while you delete many, then redraw once |
| **↑** | lift it out of its place; it can now be moved, turned, stretched and duplicated like a new surface. **←** fixes it |
| **M**, **SHIFT + M**, **V**, **SHIFT + V** | change its named part and its edge lines (surfaces) |
| **←** | leave |

## Makro: named parts

A *Makro* is a group of surfaces with a name. Up to 32; defining more quietly turns the oldest back into loose surfaces. Menu `Makro-Operationen`:

| entry | meaning |
|---|---|
| `A. Makro einfuegen` | copy a part: give `Makro-Name ?` then `Neuer Makro-Name ?` (a name not yet used). The copy lies exactly on the original and blinks; move it, then ← |
| `B. Makro loeschen` | delete the named part with its surfaces, without asking |
| `C. Alles als Makro` | make the whole object one part |
| `D. Makro-Archiv` | list the names and show how many corners are still free |

Names are stored in capitals.

## Form: the whole object

**Form** (in the start menu or the Editor) puts the twelve icons over the drawing. The same keys, joystick steps and matrix keys as above apply, but to the **whole object**, and the change is permanent. The drawing is redrawn after each step, so group several steps with **f3**. Leave with **←** or by choosing Form again.

## Zoom

Changes only the view.

| entry | meaning |
|---|---|
| `A. Manuelles Zoomen` | frame by hand. Fire sets the centre, moving the joystick sizes a blinking frame of fixed proportions, fire zooms. ↑ moves the frame, L sets the centre again, ← leaves |
| `B. Optimaler Ausschnitt` | fill the screen with the object |
| `C. Originalgroesse` | back to original size |
| `D. Zentrieren` | centre the object, in depth too; advised before making films |

## Modi: how pictures are drawn

Menu `Display - Modi`. A letter switches `an` (on) and `aus` (off). All are off after a start. They take effect when you choose **Display** (perspective also in Form and Zoom).

| key | entry | meaning |
|---|---|---|
| A | `Fluchtpunktdarstellung` | perspective. Asks `Fluchtpunkt-Koordinaten:` `X,Y,Z ? 300, 50, 30`; RETURN accepts. X is the viewing distance, 150-500 advised; Y and Z shift the vanishing point, about -50 to 50. A again turns it off |
| B | `Zeichnen der Schnittlinien` | draw lines where surfaces cut through each other; only in pure hidden-line pictures |
| C | `Hidden-Line Modus` | remove hidden lines |
| D | `Schattierungs-Modus` | shade surfaces with dot patterns (64 grades). Switches C on as well |
| E | `Lichtquellen-Koordinaten` | position of the light: `X,Y,Z ? 500, 0,-200` proposed (in front and above; here negative Z is up). The place of the light makes or breaks a shaded picture |
| F | `Multicolour-Modus` | colour, 192 grades, but only 160 × 200 points; not for high resolution |
| G | `Doppelmodus Hires & Multi` | two pictures, one each; keys 1 and 2 switch |
| H | `Hidden-L. & Schattierung` | a hidden-line and a shaded picture in one run, on screens 1 and 2; takes no longer than one |
| I | `Schnittebene` | cut the object open. Asks `Tiefe der Schnittebene:` `Y ? 0`: the depth (X value) of a plane parallel to the screen; everything in front of it is left out. 0 cuts through the middle, negative further forward. Needs hidden-line or shading |

## Display: the finished picture

**Display** draws the picture on the whole screen, without the menu bar. A wire frame starts at once. With hidden-line or shading it first says `Systemdiskette einlegen !`: leave the system disk in until the picture is done. It writes temporary data to disk, up to 36 blocks, which must be free; do not take the disk out, or the object is lost. The picture appears line by line. **←** at the disk prompt cancels. When finished, fire returns to the start menu.

In the picture screen: **1** / **2** switch between the two picture screens, **M** switches multicolour, the function keys set colours, **R** draws a frame, **S** saves. See *Saving a picture* below before pressing S.

## Spezial: high resolution and films

| entry | meaning |
|---|---|
| `A. 4-fache Aufloesung` | 640 × 400 points |
| `B. 10-fache Aufloesung` | 1000 × 640 points, turned sideways |
| `C. Film berechnen` | calculate an animation |
| `D. Rahmen zeichnen aus` | draw a thin frame around special pictures: off/on |

Put the cross well inside the word *Spezial* and press fire briefly.

### High-resolution pictures

After **A** (or B) the program asks `Sind Sie sicher ?` (are you sure): **J**. Then `File - Name ?`: put in the disk to receive the picture, type the name, RETURN. The picture is calculated in parts in the mode set under Modi and each part is saved as it is finished. A 4× picture makes four files `hv.NAME 1` … `hv.NAME 4` of 33 blocks each, **132 blocks** together, plus room for temporary data with hidden lines. The 10× files are named `hz.`. They are meant for printing.

### Films

A film is up to **24 frames** calculated one after the other and played back by a separate program.

1. Record the movement of one frame in matrix 1: choose **Form**, press **f3**, enter the step (for a full turn in 24 frames: **2**, `15`, RETURN), press **f3**, leave with ←. The object does not move yet.
2. **Spezial**, **C**. The menu `Film berechnen` reads `a. Gesamtobjekt transformieren` (move the whole object), `b. Teilobjekte transformieren` (move parts separately), `c. Schnittebene verschieben` (move the cut plane), `d. Lichtquelle drehen aus` (turn the light), `e. Berechnung` (calculate).
3. Choose **a**, then **e**.
4. `File - Name ?`, then `Anfangsbild ? 1` (first frame) and `Endbild ? 24` (last frame). To get fewer than ten, type the digit **and a space**: a lone `3` turns 24 into 34.

Each frame is one file `fi.NAME 1`, `fi.NAME 2` … of 8 blocks; a full film is 192 blocks (twice that in double modes), so use an empty disk. When the disk is full you get `Diskettenfehler :` … `Noch ein Versuch (j/n) ?` (try again?): **N** gives up.

The other film choices: *b* asks `Restobjekt ?` and then for each part which matrix (1, 2, 3, or 0 for none) moves it, so parts can move against each other. *c* asks for the step by which the cut plane moves (2 to 8 is sensible); the plane must be on in Modi, which gives its start. *d* lets a matrix (1-3) or a full turn about X, Y or Z move the light. Each frame is moved *before* it is drawn, and the object stays in its last position afterwards. In hidden-line films the matrices are erased afterwards.

**Watching a film.** Reset the computer and `LOAD"GIGA.MOVIE",8` from the system disk, then RUN. Its menu: A load film (name without `fi.` and number), B load a background picture (the film occupies 160 × 96 points in the middle), C disk command, D directory, E run round or to-and-fro, F hi-res/multicolour, G colours (function keys), H play. While playing, joystick left/right changes the speed (up to 24 frames a second); fire stops.

## Saving and loading

Use your own disk. Format it with **Disk**, **C**, `n:meine objekte,01` before you start work (this erases it; never do it to a program disk).

**Disk** (in the start menu or the Editor):

| entry | meaning |
|---|---|
| `A. Daten laden` | load: `a. Objekt`, `b. Variable Achse`, `c. Transformations-Matrize`, `d. Grafik` |
| `B. Daten speichern` | save: `a. Objekt`, `b. Transformations-Matrize`, `c. Grafik` |
| `C. Diskettenkommando senden` | send a command to the drive |
| `D. Directory anzeigen` | list the disk; CTRL slows it; Space returns |

In the **Editor**, *Disk* works on single named parts instead of the whole object. Its lists read `a. Makro`, `b. Variable Achse`, `c. Transformations-Matrize`. For a part it asks `Makro-Name ?` and then `File -Name ?` (RETURN keeps the same name); files get the prefix `ma.`. Loading a part whose name already exists asks for a new one.

Saving a **matrix** (here or in the start menu) asks one thing more after the file name: `Matrize # ?`, the matrix 1 to 3 to be saved. Without an answer nothing is written. **An empty object cannot be saved:** `a. Objekt` then returns to the menu without asking for a name.

**Save an object:** Disk, **B**, **a**, `Objekt : File -Name ?`, type the name, RETURN, then **←**. **Load:** Disk, **A**, **a**, name, RETURN, ←. Loading replaces what you have.

### File names

Type names **without** the prefix; the program adds and expects it.

| prefix | contents |
|---|---|
| `ob.` | whole object (sequential file) |
| `ma.` | one named part |
| `va.` | variable axis |
| `tm.` | transformation matrix |
| `pi.` | screen picture (33 blocks) |
| `hv.` / `hz.` | 4× / 10× picture, several files |
| `fi.` | film frame (8 blocks each) |

### Disk commands

At `Kommando ? "` type a command of the drive; the answer is shown under `Diskettenstatus :`. Space goes back to the Disk menu, ← to the start menu. Examples: `n:name,id` format; `v` rebuild the free-block map; `r:new=old` rename; `c0:new=old` copy; `s:ob.name` delete. Give the prefix here. A message `0 ,ok` or `1 ,files scratched` means success, `31 ,syntax error` a mistyped command. A wrong file name on loading gives `Diskettenfehler :` `62 ,file not found`.

### Saving a picture

1. First calculate it with **Display**, then fire to return.
2. **Disk**, **B**, **c** (`c. Grafik`). The picture is shown.
3. Press **1** (or **2**) to choose the screen. **Do not skip this:** pressing S without it can end the program with `?illegal quantity error` and your object is gone.
4. Press **S**, answer `Grafik - Name ?`, RETURN.
5. ← returns.

Save the object first. To load a picture: **Disk**, **A**, **d**, name; keys 1 and 2 switch screens, ← leaves. The file `pi.NAME` is a plain 8,000-byte C64 hi-res bitmap (load address $2000, 8,194 bytes of data in all, no colours), so other tools can convert it.

### Object files

`ob.NAME` starts with three numbers as text (surface entries, points, named parts), then 3 bytes per surface (first point, flags: low bits the number of the named part, bit 6 set if its edge lines are drawn in shaded pictures, bit 7 set for a hole in the surface before it), then 6 bytes per point (X, Y, Z as signed 16-bit little-endian, in **1/16 units**, Z positive downwards), then the part names, each ending in a carriage return. Entry 0 and point 0 are dummies.

Objects of the older Giga-CAD (64'er-Sonderheft 6/86) have a different format and show as a tangle of lines. Convert them with `GIGA.CONVERTER`: it asks for the old object name, then the new one; keep old and new on separate disks. Very large old objects need shrinking first (Form, key 0).

## Printing

Printing is done by separate programs on the system disk, not from the editor.

1. `LOAD"GIGA.ANPASSUNG",8` once, to set up your printer: menu choices for Epson and compatibles, MPS 801, MPS 802, Citizen MSP 10/20, Star SG 10/15, Fujitsu DX 2100, *manual set-up* and a printer test. For non-Commodore printers it asks for the interface's secondary address (try 1; a Görlitz interface needs 4) and `CR mit LF ?`. The settings are saved to disk. Without set-up the print program assumes an Epson FX-80.
2. `LOAD"GIGA.HARDCOPY",8`, RUN. The menu `Giga-CAD Plus Hardcopy` shows the printer type in use at the bottom (`Druckertyp:`). With a Commodore printer set (here MPS 802/1526) it reads `A. Grafik laden` (load picture), `B. Grafik ansehen` (view it), `C. Diskettenkommando senden`, `D. Directory anzeigen`, `E. Hardcopy 1-fach`, `F. Hardcopy 4-fach`, `G. Hardcopy 10-fach` (turned sideways), `H. Einfache Dichte` (single / double density). For other printers there is one more entry, to send a printer command as decimal codes (e.g. 27, 108, 10 moves an Epson's left margin), and the letters after it move down by one.
3. To print a screen picture: **A**, type the name without `pi.`, RETURN; then **E**. It asks `Drucker eingeschaltet (j/n) ?` (printer switched on?): **J**. The 4× and 10× entries ask for a `File - Name ?` themselves.

An MPS 801 cannot print double density or the large formats directly; rename `hv.`/`hz.` parts to `pi.`, print them singly and tape them together. To print a picture from another program, rename it to `pi.name`.

## Other programs on the disks

| program | what it does |
|---|---|
| `GIGA-CAD PLUS` | the program |
| `GIGA.MOVIE` | plays films (see above) |
| `GIGA.HARDCOPY`, `GIGA.ANPASSUNG` | printing and printer set-up |
| `GIGA.CONVERTER` | converts old Giga-CAD objects |
| `GIGA.DIA` | slide show of pictures (copy `GIGA.DIA` and `DEMO.A` to the picture disk, then edit and run `DEMO.B`, giving `DATA` lines with the number of pictures and each name and time in seconds) |
| `GIGA.FILM` | runs films by itself for displays |

Disk side 1 carries sample files `ob.test`, `ob.space shuttle`, `ob.concorde`, `ob.haus` and `ma.stuhl`; the other sides carry more objects, pictures and films.

## Worked example: a solid box, drawn, shaded, saved and loaded

Start the program, press fire at the title picture. Have a formatted empty disk ready. After every step wait until the screen is still.

**Build it**

1. Point at **Editor**, press fire. Wait until the four views and the icons appear.
2. Point at **Flächen**, fire. You get the dot grid with a cross at the origin. Dots are 10 units apart.
3. Draw a rectangle 100 wide and 60 high around the origin. Go 5 dots right and 3 up, **fire**. Go 6 dots down, **fire**. Go 10 dots left, **fire**. Go 6 dots up, **fire**.
4. Press **←**. The rectangle now blinks in the three views. In the view from the side and from above it is only a line: it is flat.
5. Press **+**. The rectangle stays where it is and a copy of it now blinks on top.
6. Press **4**. At `Verschiebungssummand ? 50` type `80` and RETURN. The copy moves 80 units away from you; the view from above shows the two lines.
7. Press **\***. Four side faces join the two: you have a solid box of six surfaces.
8. Press **←** to fix it, then choose **Exit**. Back in the start menu you see only a rectangle, because you look straight at the front.

**Turn it so that three faces show**

9. Choose **Form**. The icons appear.
10. Press **2**, type `30`, RETURN: the box turns about the upright axis. Press **3**, type `20`, RETURN: it tips forward or back.
11. Press **←**. All twelve edges of the box show as a wire frame.

**Hidden lines**

12. Choose **Modi**, press **C** (`Hidden-Line Modus an`), press **←**.
13. Choose **Display**. At `Systemdiskette einlegen !` make sure the system disk is in and press fire. Wait while the picture builds up: only the three faces towards you remain.
14. Press fire to return. The start menu keeps showing the finished picture.

**Shaded**

15. **Modi**, **D** (`Schattierungs-Modus an`; C stays on), **←**.
16. **Display**, fire at the disk prompt, wait. Each face gets its own dot pattern according to how it faces the light. Press fire.

**Save**

17. Put your own disk in the drive.
18. **Disk**, **B**, **a**. Type `kiste`, RETURN, then **←**.
19. Put the system disk back in.

**Load**

20. Start the program again (or delete the object with Editor, Korrektur, **D**, **J**).
21. Put your disk in: **Disk**, **A**, **a**, `kiste`, RETURN, **←**. The turned box is back as a wire frame; the display modes are off again after a restart. The file `ob.kiste` takes one block.

## How long the C64 takes

Measured with true drive emulation at real speed, on the six-surface box of the example: a hidden-line picture took about three minutes and a shaded one about five, loading of the drawing routine included. The first minute of that the screen is simply empty. Wire frames take seconds. Loading the program takes some minutes, and changing between the start menu and the Editor loads for a while each time. An object with hundreds of facets will take much longer. A shaded picture may end by asking `Systemdiskette einlegen !` again so that the program can load itself back: press fire.

With the original system disk left in the drive, hidden-line and shaded pictures keep their temporary data in a file `giga.datas` on that disk, so it must not be write-protected. **Work with a copy of the system disk.**

## Traps

- **S in the picture screen without choosing 1 or 2 first** can throw you out to BASIC with `?illegal quantity error`; everything unsaved is lost. Save the object before anything else.
- **Numbers typed over a proposal** keep the proposal's left-over digits: `3` over `24` gives `34`. Add a space.
- **Keys typed while the program is busy are lost** without a sign.
- **← ends a surface.** Firing on the first corner again does not.
- **\*** joins only after **+** has made a copy; without it you just keep one surface.
- A picture that looks like it is shown from the wrong side is the old ambiguity of wire frames: draw it with hidden lines to see which side is near, or turn on perspective.
- Turning, moving and stretching with **Form** changes the object itself, not just the view. **Zoom** changes only the view.
- **Korrektur, D** deletes everything; it asks once.
- The object is only in memory. Save often, especially before pictures, films and anything that loads from disk.
- Film frames and high-resolution pictures need a lot of room: use an empty disk for each.

## In short: keys

| where | keys |
|---|---|
| anywhere | ← back / finish; letters choose menu entries; J/N answer questions |
| Flächen (2D) | fire corner, L delete corner, SHIFT+CLR/HOME clear, C arc, @ hole, R rotation, ← finish |
| blinking surface or part | 1-9, A-C, 0 transform; + copy; \* join; SHIFT+\* join and drop; W repeat; . pull point; L delete; M, SHIFT+M, V, SHIFT+V; P place axis; f1 apply, f2 undo, f3 record, f5 choose matrix; ← fix |
| Korrektur | + - step, SHIFT +/- ten, L delete, ↑ lift, f3/f1 redraw off/on, ← leave |
| 3D-Editor | joystick move, fire+joystick depth, ↑ corner, L delete corner, CLR/HOME clear, F make movable, ← finish |
| picture screen | 1/2 screens, M multicolour, f-keys colours, R frame, S save, ← leave |
