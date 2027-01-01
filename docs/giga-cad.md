# Using Giga-CAD 1.0 (Commodore 64, 64'er Sonderheft 6/86, 1986)

[![The funnel of a rain gauge](pictures/giga-cad.png)](https://youtu.be/glrmtEqBr3U)

Giga-CAD is a German 3D modelling and rendering program for the Commodore 64 by **Stefan Vilsmeier and Stefan Lippstreu**. You build solids from flat polygons or bodies of revolution with a joystick, look at them as wire frame, with hidden lines removed or shaded, save pictures, compute 24-frame films and print at up to 1000 × 640 dots. It was published as type-in listings in the magazine 64'er, Sonderheft (special issue) 6/86. Its successor, GIGA-CAD Plus, is a different program with different files; this page is about version 1.0.

There's a [film of drawing a rain-gauge funnel](https://youtu.be/glrmtEqBr3U) in it.

The magazine article "Auf zu neuen Grafikdimensionen mit Giga-CAD" in 64'er explains the program in German: https://www.64er-magazin.de/SH8606/gigacad.html

## What you need and how to start it

- A C64 with a 1541 disk drive, a **joystick in port 2**, and the program disk. A spare formatted disk for films.
- On the C64: `LOAD"LOADER",8` then `RUN`. The screen says `Giga-CAD V1.0 loading...`, several parts load, and the **main menu** appears, with `GIGA-CAD SYSTEM` at the bottom right. Loading takes some minutes.
- In the VICE emulator: use `x64sc`, true drive emulation on, a key set or a real stick as joystick in port 2, and autostart the program `loader` from the disk image. Warp mode shortens loading and rendering. After saving, **leave VICE with its Quit command** (or detach the disk); if the emulator is killed, the new file stays unclosed (shown as `*SEQ` with 0 blocks).

**Make a working copy of the disk first.** The program writes working files to its own disk while it renders, and wants **at least 25 free blocks** there. A disk image of the program may be completely full. In that case delete, on the copy only, files the program does not need: the four uncompiled BASIC listings named `listing 2`, `listing 3`, `listing 4` and `listing 6`, if present. The sample object and picture (`ob.bohrinsel`, an oil rig, and `pi.bohrinsel`) can go too.

## Controls

| Control | What it does |
|---|---|
| Joystick | moves the cross-shaped pointer or drawing cursor. A short tap moves it **one unit** (the fine step). Held down it speeds up: about 10 units in a quarter of a second, 25 in half a second, 90 in one second |
| Fire | chooses a word in the top bar; sets a corner. Press it firmly, for about half a second: a very short press can be missed |
| `←` (the left-arrow key, top left of the C64 keyboard) | **back**: leaves menus, pictures and modes, ends an outline, keeps a new shape. In VICE it is often the `End` key or `_`, depending on the keyboard mapping |
| `A`, `B`, `C` … | choose an entry in a full-screen menu |
| `RETURN` | accepts a typed value |
| `J` | yes (ja) to questions |
| `↑` (up-arrow key) | sets a corner in **Zeichnen** only |

Words in the top bar are chosen with the joystick: move the pointer onto the word and press fire. There are no key shortcuts for them.

**"Systemdiskette einlegen !"** (insert the system disk) appears whenever another part of the program must be loaded. Make sure the program disk is in the drive and **press a key**. It waits for ever until you do. At the prompt shown before the editor, `←` cancels.

**Typed values replace a default that is already on the screen.** A prompt such as `Verschiebungssummand ? 50` puts the cursor on the first digit of `50`. What you type overwrites it character by character, and `RETURN` reads **the whole line**. So typing `5` over `50` gives **50**, and typing `2` over `1.5` gives **2.5**. If your number is shorter than the default, blank the rest with spaces before `RETURN`.

## Worked example: build a cube, shade it, save it, load it again

Everything starts from an empty program. Distances are counted in the dots of the drawing grid, which are 10 units apart.

**1. Open the editor.** In the main menu move the pointer to **Erstellen** (create) and press fire. At `Systemdiskette einlegen !` press a key. After loading, the editor shows four panels: three empty views and, bottom left, nine little axis symbols.

**2. Draw a square.** Choose **Fläche** (surface). A drawing screen appears with a grid of dots and a small cross in the middle.
- Move the cursor **3 dots left and 3 dots up** from the cross: hold the stick to get close, then tap until the cursor sits on the dot. Press fire: first corner. The small cursor cross gives way to a line that runs from the corner to where you steer.
- Move **6 dots right**, fire. Move **6 dots down**, fire. Move **6 dots left**, fire. From the second corner on a second line runs from the cursor back to the first corner: the outline as it would close.
- Press `←`. The outline closes and you are back in the editor. The square blinks in the views and the symbol panel has a double frame: the program is waiting for keys. Look at the front view (top right): if it shows a triangle, one press of fire was missed. Press `L` to delete it and choose **Fläche** again.

**3. Turn it into a cube.**
- Press `+`. This makes a copy of the square, and the copy is now the active one.
- Press `4` (move in depth). At `Verschiebungssummand ? 50` type `60` and `RETURN`.
- Wait for the double frame to come back, then press `*`. Four side faces join the copy to the original: a cube with edges of 60.
- Press `←` to keep it.

**4. Return to the main menu.** Choose **Exit**, and press a key at `Systemdiskette einlegen !`. The main menu shows the cube from the front, so it looks like a square.

**5. Tilt it so that three faces show.** Choose **Form**. The nine symbols appear over the picture.
- Press `2`, type `30` at `Drehwinkel ? 90` (angle of turn), `RETURN`. Wait for the redraw.
- Press `1`, type `25`, `RETURN`.
- Press `3`, type `30`, `RETURN`.
- Press `←` to leave Form.

**6. Save the object.** Choose **Disk**, press `B` (Objekt speichern, save object), type `wuerfel` at `Objekt - Name` and press `RETURN`. The Disk menu comes back with no message: that means it worked. Press `←`.

**7. Look at the wire frame.** Choose **Darstellen** (render). The cube is drawn alone on the screen with all twelve edges, at once. Press `←`.

**8. Shade it.** Choose **Modi**, press `D` (Schattierungs-Modus). `D` changes to `an` (on), and so does `C` (hidden lines). Press `←`. Choose **Darstellen**, and press a key at `Systemdiskette einlegen !`. The renderer loads and draws. **This takes several minutes** (6 to 10 for this cube on a PAL C64 with a 1541; a cube one and a half times as large takes 8 to 14). The disk drive runs during the work; leave the disk in. When `Systemdiskette einlegen !` appears again, press a key: the main part reloads and then shows the finished picture, a cube with three faces in three different grey patterns.

**9. Save the picture.** While the picture is on the screen, press `S`, type `bild1` at `Grafik - Name`, `RETURN`. (Keep picture names to 10 characters; the printing program takes no longer ones.) Then press `←` to get back to the main menu, which keeps showing the finished picture until something is redrawn.

**10. Load both again**, also after switching off and starting afresh: **Disk**, `A`, `wuerfel`, `RETURN` brings back the object; **Disk**, `E`, `bild1`, `RETURN` shows the saved picture (leave with `←`).

### A second shape: a pyramid as a body of revolution

In the editor choose **Rotation**. The drawing screen has a scale near its bottom edge: that line is the axis. Set a point **3 dots left of the cross, at the height of the cross**, then a second point **3 dots right of the cross and 8 dots lower**, on the axis. Press `←`. Under `Rotationskoerper erstellen` type `4` and `RETURN` at `Anzahl der Facetten ?` (number of facets; this one has no default, and an empty `RETURN` just asks again). Press `RETURN` to keep `Rotationswinkel ? 360`, again to keep `Verbindungsvorschrift ? 0`, and give a `Makro - Name`, say `pyr`. A square pyramid appears; press `←` to keep it. The left end of your line is the top of the body and the right end the bottom, so this pyramid stands on its point.

## The main menu

Top bar: **Erstellen, Form, Disk, Zoom, Darstellen, Zusätze, Modi**. The rest of the screen shows the whole object from the front. While nothing is in memory, Form, Darstellen, Zusätze and saving do nothing, and in Zoom only `D` works.

### Erstellen (create)

Loads the editor, described below, after `Systemdiskette einlegen !`.

### Form

Turns, moves or stretches the **whole object**. The nine symbols appear over the lower left of the picture; keys `1`–`9` and `0` work as described under "The nine symbols". `←` leaves.

### Disk ("Disk - Menue")

| Key | Entry | Notes |
|---|---|---|
| A | Objekt laden (load object) | `Objekt - Name`: type the name **without** `ob.`. It **replaces** what is in memory without asking. |
| B | Objekt speichern (save object) | Saves everything, macros included, as `ob.NAME`. No message on success. An existing name is not overwritten: `Diskettenfehler : 63 ,file exists`; press a key, then delete the old file (C) or use a new name. |
| C | Diskettenkommando senden (send a disk command) | A quotation mark is already typed at `Kommando`, so commas and colons are accepted. `S:OB.NAME` deletes a saved object. |
| D | Directory anzeigen (show directory) | A key returns to the menu. |
| E | Grafik laden (load picture) | `Grafik - Name`: without `pi.`. Opens the picture viewer. |
| F | Grafik speichern (save picture) | Asks `Grafik - Name` and then `Grafik - Bildschirm #`, the number of the graphics screen (1 or 2). |

`←` leaves the menu; a name consisting of `←` only cancels a name prompt. Disk errors are shown under `Diskettenfehler :` with the drive's own message, sometimes followed by `Noch ein Versuch (j/n) ?` (try again?).

### The picture viewer

You are in it after Darstellen, Disk `E`, and Zoom `D`.

| Key | Effect |
|---|---|
| `1`, `2` | show graphics screen 1 or 2 |
| `S` | save the screen shown as `pi.NAME` |
| `R` | draw a thin frame round the picture |
| `M` | switch between multicolour and hi-res |
| `F1` / `F2` | next / previous line colour |
| `F7` / `F8` | next / previous background colour |
| `F3` `F4`, `F5` `F6` | second and third multicolour colour, forward and back |
| `←` | back to the main menu |

### Zoom ("Zoom - Menue")

- **A. Zoomen des Objekts** (zoom in): move to the top left of the wanted part and press fire; a blinking frame of fixed proportions follows the cursor; press fire at the bottom right. `L` chooses the first corner again, `←` gives up. Can be repeated.
- **B. Orginalgroesse** (original size; the program spells it so): undo zooming.
- **C. Optimaler Ausschnitt** (best fit): redraws the object as large as the screen allows.
- **D. Betrachten der Grafik** (view the graphics screens): opens the picture viewer.
- **E. Zentrieren** (centre): moves the object to the middle and returns to original size. The article advises it before making a film, so that a turning object stays on screen. It moves the object itself, not only the view.

### Darstellen (render)

Draws the object alone on the screen, without bar or border, according to the settings in **Modi**.

- **Wire frame** (all modes `aus`): at once.
- **Hidden lines or shading:** `Systemdiskette einlegen !`, a key, then a separate renderer is loaded and draws surface by surface. When it has finished, `Systemdiskette einlegen !` appears again; a key brings back the main part and the viewer with the finished picture. The time grows with the size of the object on the screen and the number of faces: a plain cube takes 6 to 10 minutes shaded, one half as large again 8 to 14 minutes shaded and about 12 with hidden lines. Complex objects take far longer. It is not hung.
- The renderer keeps its data on the disk (`cad.paint.datas`). If that file cannot be read back, the object in memory is lost too. **Save the object before rendering.**

The picture is kept only if you press `S` in the viewer. That works for wire-frame pictures too.

### Modi ("Darstellungs - Modi", rendering modes)

Press a letter to switch an entry between `aus` (off) and `an` (on). `←` leaves. Settings take effect at the next Darstellen; perspective also applies in Form and Zoom. They are not saved with the object.

| Key | Entry | Meaning |
|---|---|---|
| A | Fluchtpunktdarstellung | Perspective. When switched on, asks `Fluchtpunkt-Koordinaten:` `X,Y,Z ? 50, 300, 30`. Y is the distance, the most important value. Type all three numbers, with commas. |
| B | Zeichnen der Schnittlinien | Draw the lines where faces cut through each other. Only for pure hidden-line pictures, not shaded ones. |
| C | Hidden-Line Modus | Hide edges that lie behind faces. Switching it off also switches off shading and the modes that need it. |
| D | Schattierungs-Modus | Shading by light direction, in 64 grey patterns (192 in multicolour). Switches C on. |
| E | Lichtquellen-Koordinaten | Position of the light: `Koordinaten der Lichtquelle:` `X,Y,Z ? 0, 500,-200`. Type over the whole default, for example `500,200,300`: the faces of the next shaded picture get different grey patterns. All three zero is refused and asked again. |
| F | Multicolour-Modus | Multicolour picture with more shades, coarser across, on a grey background. Turns D on; excludes G and H. |
| G | Doppelmodus Hires & Multi | One picture in hi-res on one graphics screen and one in multicolour on the other. Excludes F and H. Ignored for the large sizes. |
| H | Hidden-L. & Schattierung | A line picture on one screen and a shaded one on the other; switch with `1`/`2`. Excludes F and G. |
| I | Schnittebene | Cut the object open with a plane parallel to the screen. Asks `Tiefe der Schnittebene:` `Y ? 0` (depth; `0` goes through the origin, so `RETURN` cuts a cube built round the cross through its middle and shows its inside). Negative cuts nearer the viewer, positive further back; one grid dot is 10. |

**Axes.** In perspective, light, cut plane and films, **X runs left to right, Y into depth and Z up and down**.

### Zusätze (extras, headed "Zusaetze")

| Key | Entry | |
|---|---|---|
| A | 4-fache Aufloesung | a 640 × 400 picture in 4 pieces |
| B | 10-fache Aufloesung | a 1000 × 640 picture in 10 pieces, turned 90 degrees |
| C | Film erstellen | make a film |
| D | Film ergaenzen | compute one single film frame |
| E | Rahmen zeichen an/aus | thin frame round the large pictures, on or off |

**Large pictures (A, B).** Confirm `Sind Sie sicher ?` with `J`, give a `File - Name` (at most 10 characters), and do not change the disk while it works. The screen then shows each piece as it is drawn. They take long: a shaded cube in 4-fold size took about 45 minutes on a PAL C64 with a 1541, the first two pieces being saved after about 15. In 4-fold size piece 1 is the top left, 2 the top right, 3 the bottom left and 4 the bottom right; each is 33 blocks. The pieces are computed two at a time and saved as `hv.NAME 1` … `hv.NAME 4` or `hz.NAME 1` … `hz.NAME 10`. The current Modi settings apply. Print them with the hardcopy program. A tenfold print is about A3 size.

**Film erstellen.** A second menu:

| Key | Entry | Question asked |
|---|---|---|
| A | Drehung des Koerpers (turn the object; the light stays) | `Drehung um X,Y, oder Z-Achse?` (about which axis) |
| B | Drehung um den Koerper (go round it; the light moves with you) | axis; switches A off |
| C | Drehung der Lichtquelle (turn the light) | axis |
| D | Verschieben des Fluchtpunktes (move the viewpoint) | `Summanden des Fluchtpunktes 5,15,5`: the step in X, Y, Z |
| E | Verschieben der Schnittebene (move the cut plane) | `Verschiebungsfaktor 5.5`; needs Modi I switched on first |
| F | Kippen der Z-Achse (tilt the axis) | `Neigung der Z-Achse -30`, degrees, for Z-axis turns |
| G | Aendern der Groesse (change size) | `Vergroesserungsfaktor 3` |
| H | Berechnung (compute) | `Sind Sie sicher ?`, then `File - Name` |
| I | Neue Parameter | forget all choices |

A, B and C show `an` or `aus`; press the letter again to cancel. Several can be combined. A full film is **24 frames**; a turn goes once round (15 degrees per frame).

To compute, press `H`, `J`, and at `File - Name` **you may first put in a film disk**, then type the name and `RETURN`. The disk must have **192 free blocks** (384 for the two-screen modes) plus a few for working data, and must stay in the drive. The files are `fi.NAME 1` … `fi.NAME 24`, 8 blocks each, and `cad.main.datas`. A bar at the right edge shows progress. A wire-frame film is quick; with hidden lines or shading every frame takes as long as a picture, so expect hours. For these, the renderer is loaded from the program disk before the name is asked, so swap disks only at the name prompt. **Put the program disk back afterwards**, or the next part fails with `Diskettenfehler : 62 ,file not found`.

**Film ergaenzen** computes one frame from the object as it is now, ignoring the film settings. Type the name **with the frame number after a space**, for instance `dreh 7`. Use it to repair a lost frame or to string your own movements together.

## The editor (Erstellen)

The screen has four panels:

- **top left:** the object seen from the side (depth runs horizontally),
- **top right:** from the front,
- **bottom right:** from above,
- **bottom left:** the nine transformation symbols.

The top bar has **Fläche, Rotation, Form, Makro, Zeichnen, Löschen, Exit**. The views show everything at half size. The surface or body being worked on **blinks** in the views, so at some moments the views look empty.

A **double frame round the symbols means the editor is ready for keys**. It disappears while the program calculates or redraws; keys pressed then are of no use and may be taken as the next command.

**Coordinates.** One unit is one dot of the drawing screen (320 × 200); the grid dots are 10 units apart; the cross in the middle is the origin. About −160 to +160 is visible. Coordinates may run from −3276.8 to 3276.7 and parts outside the screen are kept, but wildly large values can crash the program. Moving a square right by 3300 ended the program with `?illegal quantity error in 8621`: the screen still shows the editor, nothing works, and the object is lost. A move by 3000 was fine. Capacity is **421 surfaces and 1322 points**; anything beyond is silently ignored. A body of revolution that would not fit is refused: after its prompts the program asks `Anzahl der Facetten ?` again (tried with 384 surfaces; 288 surfaces with 1152 points worked).

Stored coordinates are **cut down to tenths**, not rounded: moving -30 by 12.36 gives -17.7.

### Fläche (surface)

Draws one flat polygon seen from the front.

- Fire sets a corner; a rubber-band line follows the cursor.
- `←` closes the outline and returns to the views. You need not click on the first corner again.
- `L` removes the last corner.
- `C` draws a dashed help circle: fire at the centre, then at a point of the circle; `C` again removes it.
- `CLR` (Shift + CLR/HOME) clears the screen to start over.
- `←` with fewer than three corners leaves without a surface.
- At most 30 corners per surface.
- Lines that cross each other leave holes when shaded.

The new surface blinks and can be changed with the symbols until you press `←`.

### The nine symbols

They lie in three rows and are chosen with keys `1`–`9` in the same order, or with the joystick.

| Keys | Row | Columns, left to right | Prompt |
|---|---|---|---|
| `1` `2` `3` | turn | about the depth axis (within the front view); about the vertical axis; about the left-right axis | `Drehwinkel ? 90` (angle in degrees) |
| `4` `5` `6` | move | in depth; up; right | `Verschiebungssummand ? 50` (distance) |
| `7` `8` `9` | stretch | in depth; in height; in width | `Verzerrungsfaktor ? 1.5` (factor; also spelled `Verzerrrungsfaktor`) |
| `0` | stretch | all three directions by one factor | `Verzerrungsfaktor ? 1.5` |

- Negative numbers go the other way; a factor of **−1 mirrors**.
- **Turning and stretching are centred on the origin** (the cross), not on the object's own middle. An object away from the cross therefore travels when turned or enlarged.
- A move of 10 is the distance between two grid dots.
- **With the joystick**: point at a symbol and press fire; the symbol is inverted. Then push **up/down** for a big step (turn 15°, move 20, stretch by 1.2) and **right/left** for a fine step (1.5°, 2, 1.02); up and right go one way, down and left the other. Press fire to finish. The keys below work only when no symbol is inverted.

Further keys on the active (blinking) part:

| Key | Effect |
|---|---|
| `+` | duplicate; the copy becomes active and can be moved away |
| `*` | after `+`: join original and copy with side faces (surfaces only, not rotation bodies) |
| `L` | delete the active part |
| `F1` | collect several changes without redrawing; the frame turns dark blue. `F1` again redraws once. Saves much time on large objects |
| `←` | fix it where it is and finish |

`+`, move, `*` is the usual way to make prisms: any outline becomes a solid of that cross-section. It is easiest to draw ground plans straight and to tilt the finished building with Form afterwards.

### Rotation (body of revolution)

You draw one open line, the profile, and the program turns it round an axis.

- On the drawing screen the **axis is the scale near the bottom**, a horizontal line 20 dots above the lower edge. In the finished body that axis stands **upright**: the left end of the drawing becomes the top, the right end the bottom. The cross marks the origin.
- Draw as in Fläche (`L`, `C`, `CLR` work) and end with `←`.
- Then, under `Rotationskoerper erstellen`:
  - `Anzahl der Facetten ?` (no default, type a number): the number of corners of each circle, for every segment of your line. `4` gives a square section, `5` a five-sided one. Very large numbers exhaust the 421 surfaces.
  - `Rotationswinkel ? 360`: less than 360 gives part of a body, `180` a half.
  - `Verbindungsvorschrift ? 0`: the shading rule, see below.
  - `Makro - Name ?`: a name under which the body is kept as a macro.
- Start or end the line **on** the axis to close that end. A line that crosses below the axis produces a second, mirrored part.
- On the finished body `+`, `L`, `0`, `F1` and the symbols work as above; `*` does not. `←`, or choosing Rotation again, finishes.

### Form

The same nine symbols and `0`, applied to **everything** in memory.

### Verbindungsvorschrift (connection rule, for shading)

Every surface carries a rule 0, 1 or 2 which controls how the shading runs across neighbouring faces: **0** keeps every face flat (buildings, boxes); **1** often suits bodies of revolution; **2** is meant for spheres. It is set in the Rotation prompts and, for existing surfaces, with `V` while leafing through them (Löschen `A`). The menu entry Löschen `E` is meant for new single surfaces but had no effect when tried. The Rotation prompt also takes `3`; what 3 does to shading is not known.

### Zeichnen (draw directly in 3D)

A cross cursor blinks in all three views over dot grids:

- The joystick moves it in the front view; **holding fire while moving it moves it in depth**.
- `↑` sets a corner (fire is not used for that here).
- `L` removes the last corner; `CLR` restarts the current surface.
- `+` finishes this surface and starts the next.
- `C` draws a help circle.
- `F` switches to Fläche mode: the surface is taken out of its place, blinks, and can be positioned with the symbols.
- `←` keeps the surface (64'er: at least three corners) and leaves. With only two corners it is kept too and saved as a single line (tried twice).

The surface is already in its place; nothing has to be moved afterwards. The dot grid of the top view is also a handy ruler for choosing a cut-plane depth: count dots from the cross, 10 units each.

### Makro (named parts, "MAKRO -Hauptmenue")

A macro is a group of surfaces with a name, which can be placed again and again and kept on disk as `ma.NAME`. At most 63 names.

| Key | Entry | |
|---|---|---|
| A | Makro laden | load `ma.NAME` from disk into the object; type the name without `ma.`. If a macro of that name is already in memory you are asked for another. |
| B | Makro speichern | `Makro - Name`: the macro's name; then `File - Name`, which already shows that name. Type over it and **blank out any letters left over**: typing `teil` over `wuerfel` saves `ma.teilfel`. |
| C | Diskettenkommando senden | e.g. `S:MA.STUHL` deletes the macro file |
| D | Makros auf Diskette | list the `ma.` files on the disk, and the free blocks |
| E | Makros im Speicher | list the macros in memory, and how many points are still free (`1302 Eckpunkte frei`) |
| F | Makro erstellen | give a name; you get an empty workspace to build the macro, the rest of your object is kept. The word `Makro` stays inverted while you are in this mode; Fläche, Rotation, Form, Zeichnen and Makro `A`/`G` work. |
| G | Makro einfuegen | place a macro, by name; it blinks and can be moved, copied with `+`, removed with `L`, fixed with `←`. A further copy of a macro already placed needs a new name. |
| H | Alles Erstellte als Makro | turns everything built so far into one macro. **This cannot be undone**. |

`←` leaves the menu.

### Löschen (delete and correct, "Hauptmenue 'Loeschen'")

| Key | Entry | |
|---|---|---|
| A | Flaechen durchblaettern | leaf through the surfaces; the current one blinks |
| B | Makros durchblaettern | the same, macro by macro |
| C | Bekanntes Makro loeschen | give the name; the macro blinks; `L` deletes it |
| D | Alles loeschen | `Sind Sie sicher ?` – `J` erases the whole object, without undo |
| E | Verbindungsvorschrift | set the rule, 0–2, for surfaces drawn from now on (not rotation bodies) (listing, menu text). **It had no effect when tried:** surfaces drawn afterwards with Fläche or Zeichnen were saved with rule 0. Use `V` while leafing (`A`) instead; that works. |

While leafing: `+` next surface and `-` previous, in the order of construction, round and round; `L` delete the blinking one; `V` change its rule (type 0, 1 or 2 at `Verbindungsvorschrift ?` and `RETURN`; no other key works until you do). From the article: `↑` take the surface back into Fläche mode to move it; `F1` delete several and redraw once; `←` leave.

### Exit

`Systemdiskette einlegen !`, a key, and you are back in the main menu with your object. `←` at the prompt returns to the editor. If the wrong disk is in the drive, the editor comes back.

## Watching a film: CAD.MOVIE

The player is a separate program. **Reset or switch off the computer first**, then `LOAD"CAD.MOVIE",8` and `RUN` from the program disk.

| Key | "Movie - Hauptmenue" |
|---|---|
| A | Film laden: the name without `fi.` and without number; it shows which of the 24 frames it is loading |
| B | Einzelnes Bild laden: name **with** number, and the position 1–24 to put it in |
| C | Diskettenkommando senden |
| D | Directory anzeigen |
| E | Ablauf: zyklisch (round and round, for full turns) or vor-/rueckwaerts (to and fro, e.g. for a moving cut plane) |
| F | Hires / Multicolor |
| G | Farben aendern (change colours); for multicolour films `6,14,0,15,15` is advised |
| H | Film ansehen (play). Joystick left = slower, right = faster, up to 24 frames a second |

The menu starts with `Ablauf : zyklisch` and `Modus : Hires`. Frames are a quarter of the screen's area (160 × 96 dots), shown in the middle.

## Printing: CAD.HARDCOPY

A second separate program: `LOAD"CAD.HARDCOPY",8`, `RUN` (reset first). Its menu shows the printer it is set up for (`Druckertyp : Epson fX 80`). To print a picture: `A`, type the name, `RETURN`, then `B`; printing starts at once. **Names longer than 10 characters are not accepted**: the `Name ?` prompt just comes back. With the Epson set-up the printer gets `ESC A 8` and then, row by row, 320 bytes of single-density graphics (`ESC K`). In VICE, enable printer device 4 with the `raw` driver and text output to catch this in a file. It drives printers with 8-pin bit-image graphics, set up for Epson and compatibles. For Commodore MPS 801 and MPS 802 the disk has the drivers `cad.hard.mps801` and `cad.hard.mps802`. "Hardcopy - Hauptmenue":

| Key | Entry |
|---|---|
| A | Einzelne Grafik laden: a `pi.` picture (name without `pi.`). Pictures from other programs can be used after renaming them with `R:PI.NAME=NAME` |
| B | Hardcopy 1-fach: print the loaded picture |
| C | Hardcopy 4-fach: loads and prints the `hv.` pieces |
| D | Hardcopy 10-fach: loads and prints the `hz.` pieces |
| E | Einfache / Doppelte Dichte: single or double density |
| F | Druckeranpassung: printer set-up. For each control sequence give the number of codes and then the codes (`ESC E` is 2 codes: 27, 69), and the secondary address. Saved in `cad.printer.data` |
| G | Diskettenkommando senden |
| H | Directory anzeigen |
| I | Druckerkommando senden: send any code sequence to the printer |
| J | Druckerparameter pruefen: show the settings |

Interface notes: Data Becker and Wiesemann interfaces need secondary address 1, Görlitz needs 4; otherwise use the linear channel and, if need be, set the interface to transparent. For a Star SG-10 set the line spacing with 27,51,1. The correction notice says that the printed MPS 802 driver cannot do the single hardcopy.

## Files

| Name on disk | Type | Content |
|---|---|---|
| `ob.NAME` | SEQ | object with its macros |
| `ma.NAME` | SEQ | one macro |
| `pi.NAME` | PRG | a screen picture (33 blocks) |
| `hv.NAME 1`–`4`, `hz.NAME 1`–`10` | PRG | pieces of the large pictures |
| `fi.NAME 1`–`24` | PRG | film frames (8 blocks each) |
| `cad.main.datas`, `cad.paint.datas` | SEQ | working files |
| `cad.printer.data` | SEQ | printer set-up |

The program disk comes with sample files: an oil drilling rig (`ob.bohrinsel`, `pi.bohrinsel`) and possibly a wing (`ob.fluegel`).

**Object format**, for anyone converting old files: three decimal numbers as text, each ending in a carriage return (surface entries + 1, points, macro names); then 3 bytes per surface entry (first point as 16-bit little-endian, then a byte with the connection rule in bits 6–7 and the macro number in bits 0–5); then 6 bytes per point, three 16-bit little-endian values in the order depth, right, down, each `value = (number − 32768) / 10`; point 0 and surface entry 0 are dummies; then the macro names, each ending in a carriage return (a file without macros carries one unused name here, filler bytes and a carriage return). A macro file `ma.NAME` is: a number and CR, the name and CR, then for each surface one byte with the rule, one byte with the number of points and the points (6 bytes each, as above), and a final byte 255. GIGA-CAD Plus uses another number format; its `giga.converter` reads these files.

## Traps

- **Save before rendering**, and save often: there is no undo.
- Loading an object, `Alles loeschen` and `Alles Erstellte als Makro` replace or destroy without a second chance.
- A typed number shorter than the default keeps the rest of the default (`5` over `50` is 50).
- Wait for the double frame, the prompt or the finished redraw before pressing keys.
- A very short press of fire can be missed, which leaves a corner out.
- `Systemdiskette einlegen !` waits for a key; a long rendering ends with this prompt too, so a computer left alone stops there.
- After using another disk (film disk, data disk), put the program disk back before choosing Erstellen, Exit or Darstellen.
- The program disk needs free blocks (at least 25) or rendering fails.
- Turning and enlarging work about the origin, not about the object.

## Word list

| German | English | German | English |
|---|---|---|---|
| Erstellen | create | Löschen | delete |
| Fläche | surface | Darstellen | render |
| Rotation | revolve | Zusätze | extras |
| Zeichnen | draw | Modi | modes |
| laden / speichern | load / save | an / aus | on / off |
| Diskette | disk | Grafik | picture |
| Lichtquelle | light source | Fluchtpunkt | vanishing point |
| Schnittebene | cut plane | Körper | body, solid |
| Verschieben | move | Drehung | rotation |
| Berechnung | computation | einlegen | insert |
| sicher | sure | Koordinaten | coordinates |
