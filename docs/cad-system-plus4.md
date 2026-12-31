# Using CAD System C+4 (Commodore Plus/4, Hungarian, 1980s)

[![A picnic table as a wire frame](pictures/cad-system-plus4.png)](https://youtu.be/841pknyvLiY)

CAD System C+4 draws a three-dimensional wire model in perspective on the Commodore Plus/4. You give it points (x, y, z), say which points are joined by edges, choose where you look from and what you look at, and it draws the view on the high-resolution screen. It can save the model to disk and load it again. It is one BASIC program of about 7 KB (file name `Cad System C+4 (19xx)(-)(HU).prg` in the TOSEC collection). The program names no author and no year, and no manual is known.

There's a [film of drawing a picnic table](https://youtu.be/841pknyvLiY) in it.

## The one thing to know first

**There is no screen for typing in points or edges.** They are BASIC `DATA` lines inside the program. The menu items for points and edges only read those lines into memory. To draw your own object you leave the program, type new `DATA` lines, and `RUN` it again. A saved object file can be loaded without touching the program.

## Starting

Load it like any BASIC program and type `RUN`. In VICE, `xplus4 -autostart cadsystem.prg` does both (the way used here). Attach a disk image to drive 8 before you save anything (`-8 data.d64`).

The screen shows the title `CAD SYSTEM C+4` and the menu. Move the reversed bar with **cursor down / cursor up** and press **RETURN**. The bar starts on the heading `MENU`, which does nothing.

| On screen | Meaning | What it does |
|---|---|---|
| `ALAPADATOK` | basic data | the viewer and the point looked at |
| `PONTOK KOORDINATAI` | point coordinates | reads the points from the `DATA` lines |
| `ELEK BEIRASA` | entering the edges | reads the edges from the `DATA` lines |
| `RAJZOLAS` | drawing | calculates the view and draws it |
| `ADATOK TAROLASA` | storing data | load, save, directory |
| `KILEPES A PROGRAMBOL` | leave the program | clears the screen, prints `VEGE` (end) |

The points and edges items flash the screen and return to the menu at once. Nothing is shown: that is normal. The program comes with a sample house in its `DATA` lines, so those two items followed by `RAJZOLAS` give a picture straight away.

## ALAPADATOK: where you look from

Six numbers, all 0 when the program starts:

| Line | Meaning |
|---|---|
| `NEZO KOORDINATAI---X(N)`, `Y(N)`, `Z(N)` | coordinates of the viewer (your eye) |
| `FOPONT KOORDINATAI-X(O)`, `Y(O)`, `Z(O)` | coordinates of the main point (what you look at) |

- Move between the lines with cursor down and up.
- Start typing a number on the reversed line: the old value is replaced. **RETURN** takes it and moves to the next line.
- Only the characters from `-` to `9` are taken (minus, point, slash, digits), at most 9 of them. **DEL does not work**: press RETURN and type the number again.
- **SPACE** goes back to the menu. The values are kept until you `RUN` again.

**Choosing a view.** z is up. Put the viewer at a smaller y than the object and the main point in the middle of the object: then x runs to the right and y runs away from you. A good start for an object of size *s* is viewer (2s, −2s, 1.2s), main point at the object's centre.

The picture is always scaled to fill the screen (320 × 200) and centred, so the viewer's distance changes only the strength of the perspective, never the size on screen. There is no zoom, pan or window.

**Keep the viewer's y well away from the main point's y** (lines 5130–5160 of the program). The program works out both viewing angles by dividing by the difference in y only. If the two y values are equal it adds a millionth to the main point's y, and any difference in height then tips the view by almost 90 degrees. To look along the x axis, use a viewer y a little different from the main point's, and expect the tilt to be only approximate. The tilt is also not exact whenever the viewer is off to one side.

## Entering your own object

### Points: `DATA` from line 8020

Choose `KILEPES A PROGRAMBOL`, then type lines. Each point is three numbers x,y,z. Points are numbered 1, 2, 3 … in the order you write them. Several points can share a line. End the list with `999`.

    8020 data 0,0,0, 8,0,0, 8,6,0, 0,6,0

Rules (lines 3000–3070 of the program):

- `999` as **any** coordinate ends the list, so no point can use the value 999.
- At most 300 points.
- **Number your lines one by one: 8020, 8021, 8022 …** The sample house uses lines 8020, 8030, 8040 and upward. Your lines with `999` on the last one must come before the first old line that is left. Old lines after your `999` are never read, so you need not delete them.

### Edges: `DATA` from line 9020

A list of point numbers. The program joins each number to the next. **`0` lifts the pen** and starts a new chain. End with `999`.

    9020 data 1,2,3,4,1,0

draws a closed rectangle through points 1 to 4. A final `0` before `999` is not needed. At most 300 entries, counting the zeros. Number these lines 9020, 9021, 9022 …: the sample uses 9030, 9035 and upward, and a sample line left between two of yours would be read as yours.

A number larger than the number of points is not checked.

## RAJZOLAS: drawing

Choose `RAJZOLAS`. A menu appears:

    1 -- MONITOR VAGY TV        (monitor or TV)
    2 -- PRINTER (MPS-801)
    3 -- PLOTTER (1520)
    TURELEM                     (patience)

and then the picture, white on black. **Press any key to go back to the main menu.** The sample house takes some seconds to calculate and draw on a real-speed machine.

**You cannot choose 2 or 3.** In the known copy, line 5050 sets the choice to `1` and no line ever reads a key, so the program draws on the screen at once.

If you want to try them, leave the program, type `5050 getkey fl$` and `RUN`. `RAJZOLAS` then waits for 1, 2 or 3:

- **2, printer:** after a screen drawing it does nothing. The program has no printer code (line 5700 only draws on the screen).
- **3, plotter (Commodore 1520, device 6):** draw with 1 first. Then 3 sends the lines to the plotter and the program stops with `?SYNTAX ERROR IN 5820`, a second damaged line. In VICE's 1520 the drawing came out partly off the page, so expect to work on lines 5740-5830 before it is useful.

`HIBAS ADATBEIRAS  RETURN` ("faulty data entry") means that every point landed on one screen column or one screen row: the points were not read, the object is a single straight line seen level and head-on, or a similar case. Press RETURN. With a view set but no points, or only one point, there is no message and the screen is just black.

The view is calculated once and then reused. It is calculated again after you have visited `ALAPADATOK` or `PONTOK KOORDINATAI`, but **not after loading a file** (see below).

## ADATOK TAROLASA: saving and loading

    1 -- TARGY TOLTES      (load object)
    2 -- TARGY MENTES      (save object)
    3 -- DIRECTORY

Press the digit; `NEV?` asks for the name (without quotes). **SPACE** returns to the main menu. A file holds the points and the edges. It does not hold the viewer and main point.

**Saving:** read points and edges first (both menu items), then `2`, then the name. The file is a sequential (`SEQ`) file on drive 8. Disk errors are not reported: check the directory afterwards.

**Loading:** `1`, the name, SPACE. A name that is not on the disk gives no message and leaves the old object in memory. Then **go to `ALAPADATOK`, set the view if you need to, press SPACE**, and only then `RAJZOLAS`. Without that visit the program may draw the previous object's calculated picture (loading does not ask for a new calculation). Do not choose `PONTOK KOORDINATAI` or `ELEK BEIRASA` after loading: they overwrite the loaded object with the `DATA` lines.

**Do not press 3.** It stops the program with `?SYNTAX ERROR IN 6300`: that line is damaged in the known copy. To see the directory, leave the program and type `DIRECTORY`.

**A file with points but no edges** can be saved (make the edge list just `999`). Loaded after another object has been in memory, drawing it stops with `?BAD SUBSCRIPT ERROR IN 5640`.

## Getting back after an error or a quit

`RUN` starts afresh and forgets the loaded points and the view. To keep them, type

    close15:goto1010

which closes the disk channel and returns to the menu. Plain `goto1010` also shows the menu, but the next visit to `ADATOK TAROLASA` then stops with `?FILE OPEN ERROR IN 6015`.

## Worked example: a small house

A house 8 wide (x), 6 deep (y), walls 4 high, ridge at 7, with a door in the front wall.

**1.** Start the program, choose `KILEPES A PROGRAMBOL`, and type:

    8020 data 0,0,0, 8,0,0, 8,6,0, 0,6,0
    8021 data 0,0,4, 8,0,4, 8,6,4, 0,6,4
    8022 data 4,0,7, 4,6,7
    8023 data 3,0,0, 3,0,2.5, 4.5,0,2.5, 4.5,0,0
    8024 data 999
    9020 data 1,2,3,4,1,0
    9021 data 5,6,7,8,5,0
    9022 data 1,5,9,6,2,0
    9023 data 4,8,10,7,3,0
    9024 data 9,10,0
    9025 data 11,12,13,14,0
    9026 data 999
    run

Points 1–4 are the floor, 5–8 the tops of the walls, 9 and 10 the ridge, 11–14 the door. The edge lines draw, in order: floor, wall tops, front gable with its two corners, back gable with its two corners, ridge, door.

**2.** `ALAPADATOK`: type 20, −18, 10 for the viewer and 4, 3, 3 for the main point (RETURN after each), then SPACE.

**3.** `PONTOK KOORDINATAI`, then `ELEK BEIRASA`.

**4.** `RAJZOLAS`. The house appears, seen from the front right. Press a key.

**5.** `ADATOK TAROLASA`, `2`, type `myhouse`, RETURN, wait for the drive, SPACE.

**6.** To load it another day: run the program, `ADATOK TAROLASA`, `1`, `myhouse`, SPACE, `ALAPADATOK`, the six numbers again, SPACE, `RAJZOLAS`.

## File format

A `SEQ` file of plain text, one number per line, each line ended by a carriage return (13). The numbers are written as BASIC 3.5 prints them: a space or a minus sign, the digits, a space. Fractions have no leading zero (`.5`, `-.25`), and values below .01 and from 1000000000 up use `E` notation (`9.999E-03`, `1E+09`). At most 9 significant digits are kept.

    N                    number of points
    x, y, z              N times, one number per line
    M                    number of edge entries
    e                    M times: a point number from 1, or 0 to lift the pen

When M is 0 the file still has one entry after it (the program's loop runs once): `999` if the edge lines were read and held only `999`, or `0` if they were never read. When N is 0, one stray point of three numbers still follows it.

Example: a single line from (0,0,0) to (10,0,0), with `⏎` for carriage return:

    " 2 "⏎ " 0 "⏎ " 0 "⏎ " 0 "⏎ " 10 "⏎ " 0 "⏎ " 0 "⏎ " 3 "⏎ " 1 "⏎ " 2 "⏎ " 0 "⏎

A reader of a few lines of Python is enough: split on byte 13, turn each piece into a number, and take them in the order above.

## Other traps

- The edge list and the points are not checked against each other.
- A view from exactly the side (viewer y equal to main point y) comes out as if seen from above, when the heights differ.
- Saving over an existing name does not replace the file, and no message appears. Use a new name.
- Lines 10000–10030 of the program would print the disk's error message but are never used.
