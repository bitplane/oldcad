# Using CAD 3D (DIMensionNEW / Idealogic, Amstrad CPC, 1986)

[![A chapel with its steeple](pictures/cpc-cad-3d.png)](https://youtu.be/cootFMaUyJ4)

CAD 3D ("CAD-3D, diseño gráfico asistido por ordenador") is a Spanish wire-frame 3D design program for the Amstrad CPC. You draw flat outlines ("planos", planes), give each one a size, turn and position in space, and the program joins the matching points of neighbouring planes into a solid ("cuerpo", body) made of up to 20 objects ("objetos"). The body can be turned on screen, shown as plan, elevation and side views with dimensions ("cotas"), measured, magnified, saved and printed. It was designed and produced by DIMensionNEW (San Adrián de Besós) and marketed under licence by Idealogic S.A. (Barcelona).

The program is in Spanish. Names below are as shown, with the English meaning. "Manual" means the program's printed Spanish manual (a scan is on CPCWiki, page "CAD 3D").

There's a [film of drawing a chapel steeple](https://youtu.be/cootFMaUyJ4) in it.

## Starting it

On a CPC 6128, 664 or 464 with a disk drive, type:

    run"dim

In an emulator (Caprice32, for instance) set up a CPC 6128, put the disk image in drive A and type the same line. Use a **complete disk image of the original disk**: the loader reads a sector on track 39 that is not part of any file, so copying just the files to another disk will not give a working program. The manual also covers cassette and MSX editions; this page is about the Amstrad disk.

1. A title screen, `Pulse una tecla` (press a key).
2. A first menu:
   - `1.MODIFICAR CODIGOS DE IMPRESORA` (change the printer codes)
   - `2.CARGAR PROGRAMA` (load the program; takes about half a minute)
3. The design screen with `CREACION` / `CARGA` in the top bar:
   - **C** (`Creación`, create): start drawing a new body.
   - **L** (`Carga`, load): load a saved body.

Menus are worked by single key presses. Letters typed into the program come out as capitals.

## The screen

- **Top bar:** the keys available now. The highlighted letter is the key.
- **Left, `PROYECCION`:** an oblique 3D view of the body as built so far.
- **Middle column, `X Y`:** coordinates of the points of the current plane.
- **Top right:** the drawing window with dashed X and Y axes, 0,0 in the middle, roughly -120 to 124 each way, ticks every 10.
- **Bottom right:** `PLANO` (plane number, from 0), `PUNTO` (point number), `COORDENADAS X Y` (cursor position), `OBJETO` (object number, from 0), and the current mode: `NORMAL`, `ARCO`, `RECTIFICAR` or `LISTADO`.

## A first body: a box

1. At the first design screen press **C**. The drawing window turns white and a small cross appears at 0,0.
2. Move the cross with the cursor keys up and to the left. A held key keeps moving; `COORDENADAS X Y` shows where the cross is, so tap for the last few units.
3. Press **F** to fix the first corner. Its coordinates are listed in the `X Y` column.
4. Move right and press **U**; move down, **U**; move left until `X` is the same as in the first corner, **U**.
5. Press **E**. The outline is closed back to the first point, and the bar reads `Rectificar  Tratamiento plano`.
6. Press **T**. Type `0` and Enter for each of `FACTOR`, `ALFA`, `BETA`, `GAMMA`, `INCX` and `INCY`, then `100` and Enter for `INCZ`. The outline appears in the left view.
7. Press **N** (`New pl.`). The same outline is offered for changes (bar: `End Camb Ret`). Press **E** to keep it.
8. Press **T** again and give the same answers but `INCZ` -100. The two outlines are joined into a box, and the general menu appears in the top bar.
9. Press **P** for the projection screen. The body is seen head-on at first, so the box still looks like its outline. Press **P** again, turn it with the f keys (below), press **COPY** to stop turning, then **E**. The general menu appears along the bottom of the screen, under the picture.
10. Press **S**, and answer name, date, time and password, each with Enter. The general menu comes back when the disk has stopped.

To get the box back later: start the program, press **L** at the first design screen, type the name and Enter, then press **P**.

## Drawing a plane

| Key | Bar text | Does |
|---|---|---|
| cursor keys | `incy decy decx incx` | move the cross up, down, left, right |
| **F** | `fija` (fix) | sets the first point. Press again to move it, until the first U |
| **U** | `une` (join) | draws a line from the last point to the cross and makes that a point |
| **E** | `end` | closes the figure (last point joined to the first) and ends the plane |
| **A** | `ARCO` | an arc from the last point to the cross |
| **L** | `LISTADO` | lists all points of the plane in the middle column; Space for the next page |

- A plane needs at least two points (F, one move, U); **E** does nothing before that. A single straight line is a valid plane.
- **U** with the cross still on the last point adds nothing, and **E** adds no closing point if you are already back on the first.
- The cross is not stopped at the edge of the drawing window: it goes out of sight while `COORDENADAS` goes on counting. Move back until it shows again.
- **Arcs:** fix or join the start, move the cross to the end, press **A** and type the height of the arc, then Enter. A positive height bulges upwards, a negative one downwards. The arc is stored as 21 or 22 points and drawn as a half ellipse on the line between the two ends; after it you carry on with U or E. Up and down do not depend on the direction you draw in: for a whole circle, draw an arc left to right with a positive height, then back with the same height negative.
- **A pointed tip** (a pyramid): all planes of an object are joined point to point, so make the tip plane with the same number of points, all in the same place: F, then move and U as often as the base has corners (manual: move the cursor a little and back each time).
- Give every plane of one object the same number of points. A new plane starts as a copy of the last one, so this happens by itself.

### After E: rectify or place the plane

The bar shows `Rectificar` and `Tratamiento plano`.

**R, rectify** (bar: `incy decy decx incx End Camb Ret`): change the points of the plane just drawn. The cursor keys move the current point, **Return** steps to the next one, **C** takes the change and steps on, **E** leaves. Hold a key down briefly if it seems to be ignored. The first press of Return leaves `PUNTO` at 1, and a held Return runs through several points, so tap it and watch `PUNTO`. The last point of a closed outline is the first corner: moving it moves both.

**T, treatment.** Seven questions; type digits, `-` and `.`, at most five characters, **DEL** to correct, Enter to accept. An empty answer is 0. The fifth character is taken **at once**: don't press Enter after it, or that Enter answers the next question with 0. Keep every coordinate inside -3276.8 to 3276.7: with `INCZ` 4000 the program did not finish the plane.

| Question | Meaning |
|---|---|
| `FACTOR` | size change: every coordinate becomes x + x × factor. 0 keeps it, -0.5 halves it, 1 doubles it |
| `ALFA` | turn in the X-Y plane (the drawing itself), degrees. Positive is clockwise |
| `BETA` | tilt in the Y-Z plane |
| `GAMMA` | turn in the X-Z plane |
| `INCX`, `INCY` | shift right, shift up |
| `INCZ` | depth: where along Z this plane stands |

The program applies factor, ALFA, BETA, then GAMMA, then the shifts. **Write down what you answer for every plane**: you need the numbers again if you later rectify it.

## General menu

After the second plane the bar reads `New pl. Proyec Objet Amplia Dist Cota Borra L/S`. Until an object has two planes, only new plane and erase work.

### N, New pl. (new plane)
Adds the next plane to the current object, starting from the previous outline in rectify mode: change points or just press **E**, then **R** or **T**. Add as many planes as you like, but **do it before using Proyec, Cota, Dist, Amplia or save**: after those the bar offers `Rectif` in place of `New pl.` and no more planes can be added to that body's object. New objects can still be added.

### O, Objet (new object)
Starts another object, up to 20 in all (numbered 0 to 19). If you have used other options, it asks `INICIALIZO (S/N)?` (reset?): **S** puts the body back in its original position before the new object joins it; **N** adds it to the body as it stands now. Then draw a plane as before (no F/C menu this time) and give it at least a second plane.

### P, Proyec (projection)
A full view of the body, with a panel `POSICION ESPACIAL DEL CUERPO EN COORDENADAS CILINDRICAS`. The body is first centred and seen head-on. The bottom of the panel shows `Text END Guarda Desp Impres Proy <Copy>`:

| Key | Does |
|---|---|
| **P** | `Proy`: turning mode. **f7 / f4** turn ALFA by +10 / -10 degrees, **f8 / f5** BETA, **f9 / f6** GAMMA; the panel shows the totals. **COPY** ends it. The f keys are those of the numeric keypad |
| **D** | `Desp`: move the body with the cursor keys; `INCX`, `INCY` in the panel show where its centre now is on the screen (409, 200 at first). **COPY** ends |
| **T** | `Text`: write on the picture. Typing starts at its top left corner and comes out in capitals. **Return** goes to the next line, **TAB** sets the left margin that later lines start from, **DEL** rubs out, **SHIFT** + cursor keys move the text cursor, **COPY** ends. The manual says text wipes any drawing under it (move the body with D to redraw it) |
| **G** | `Guarda`: save the picture as a screen file; type a name (`NOMBRE`) |
| **I** | `Impres`: print the whole screen, panel and notes included. Printing is slow and keys pressed before it has finished are lost |
| **E** | `END`: the general menu appears along the bottom of the screen |

To undo turns exactly, press the opposite keys in the reverse order. Cota and save reset the body themselves; after turning, the reset can leave a coordinate 0.1 off in the saved file.

### A, Amplia (magnify a part): `ESTUDIO SECCIONAL`
The body is shown with a grid over it: columns **A** to **U**, rows **9** down to **-9**. **K** and **0** are the middle of the screen. Type the column letter at `1.ZONA` and Enter, then the row number at `2.SECTOR` and Enter. A box marks the place. Then:

- **>** (full stop key) enlarges by one step about that place, on a white screen with a square frame. Three steps are 3 times; there are at most 8, about 6 times. A key held down takes several steps.
- **<** (comma key) reduces again.
- **I** prints.
- **F** finishes and returns to the general menu.

### D, Dist (distances): `CALCULO DISTANCIAS ENTRE ARISTAS Y VECTOR`
A small cube marks a corner point. The distance and vector refer to the body as it is turned at that moment.

| Key | Bar | Does |
|---|---|---|
| **<** (the comma key) | `< PUNTO` | next point in the plane |
| **>** (the full stop key) | `> PLANO` | next plane |
| **O** | `O OBJETO` | next object |
| **Z** | `Z FIJA` | take this point. After the second Z the line is drawn and `DISTANCIA` and `VECTOR` (the difference in X, Y, Z) are shown |
| **I** | `I INICIALIZA` | start another measurement |
| **E** | `E END` | back to the menu |

### C, Cota (views and dimensions): `PROYECCION PLANT-ALZ-PERFIL`
Shows plan (`planta`), elevation (`alzado`) and side view (`perfil`) together, scaled to fit. It first resets the body (`REINICIALIZANDO`), so it is quicker to use it before turning things in Proyec. Keys, listed down the right side:

- **C** (`COTAS`), first press: dotted lines linking the three views. Second: dimensions of the elevation, listed in the column at the right. Third: dimensions of the plan. If there are too many to fit, press Space for the rest. Another C starts over.
- **I** (`IMPRESORA`): print the screen.
- **E** (`END`): back.

`ESCH 1:` and `ESCV 1:` at the bottom are the horizontal and vertical print scales: one unit measured on paper equals that many units of your drawing.

### B, Borra (erase)
Asks `Seguro (S/N):` (sure?). **S** then Enter throws the whole body away and starts again at `CREACION` / `CARGA`.

### R, Rectif (rectify an earlier plane)
Appears in place of `New pl.` after other options. Procedure:
1. The body is reset.
2. Answer `OBJETO` (object number) and `PLANO` (plane number), both counted from 0.
3. The seven treatment questions appear: type the values you gave that plane **with their signs reversed**.
4. The plane's outline is shown in rectify mode: change its points, then **E**.
5. Press **T** and give the plane its treatment values again.

### S and L, save and load (`L/S`)
**S** asks, after `REINICIALIZANDO`:

| Prompt | |
|---|---|
| `NOMBRE DEL CUERPO` | name of the body; the first 7 characters are the file name |
| `DD/MM/AA` | date (free text, up to 12 characters) |
| `HORA DE TERMINO` | time finished (free text) |
| `PASSWORD` | a note identifying your work; it is shown on loading and is not asked for |

**L** shows `NOMBRE DEL CUERPO` and `<RETURN> PARA VOLVER A MENU` (Return goes back to the menu). Loading **throws away the body in memory**. After loading, the four entries are shown with the general menu underneath; press **P** to see the body. A name that is not on the disk gives `ESTA FIGURA NO EXISTE,PULSE UNA TECLA`.

The manual's disk holds two ready examples, `AVION` (an aeroplane) and `MESA` (a table).

## Printer setup (option 1 of the first menu)

`CODIGOS IMPRESORA`. Press an item's number. As the disk comes: density 0, automatic line feed `NO`, code 27/76, scale 34 / 26.

1. `DENSIDAD GRAFICA`: switches between graphics density 0 and 1. With 1 the program sends the next code up (ESC and 77 when the code is 76).
2. `SALTO AUTOMATICO`: `NO` / `SI`, whether the printer feeds lines by itself.
3. `CODIGO DE CONTROL 27/75 (EPSON)` and 4. `CODIGO DE CONTROL 27/76 (RITEMAN)`: choosing one switches the other off.
5. `OTROS CODIGOS DE CONTROL`: type your printer's graphics code after ESC as a decimal number, and Enter. It is shown as `27/nn`, and 3 and 4 show `NO`.
6. `ESCALA`: type two numbers, horizontal then vertical, each with Enter, to make prints true to scale. The line stays blank afterwards.
7. `PRUEBA`: shows `CONECTE LA IMPRESORA Y PULSE RETURN` (connect the printer, press Return), then prints this menu with a frame round it. Wait until it has finished before pressing another key.
8. `RETORNA`: saves the settings to the program disk (file `MPRINT`) and returns. The disk must be writable.

The printout is bit-image graphics of the screen: with the disk's settings, `ESC A 6` sets the line spacing and every line is `ESC L` followed by 831 columns. An emulator that captures the printer port gets it as a file (Caprice32: set `system.printer=1`, read `printer.dat`).

To find the scale numbers: make two identical planes with INCZ 100 and -100, go to Cota, print, measure a horizontal and a vertical side in millimetres; each number is dimension shown ÷ length measured.

## Files

Saving a body writes two binary files to the current disk:

| File | Contents |
|---|---|
| `NAME.BIN` | the points: 6 bytes each, three signed 16-bit numbers, ten times Y, X and Z |
| `NAME1.BIN` | 697 bytes: a record for each object, and name, date, time, password |

Keep the two together. `Guarda` in Proyec writes one `NAME.BIN` of 16K, a picture of the screen (load it from BASIC with `MODE 2: LOAD"name",&C000`, then change colours as you like); it is not a body and cannot be loaded with L. Do not give a picture the same name as a body, or it will replace the body's points.

To keep your work off the program disk, change to a formatted data disk before saving, once the program is loaded.

## Traps

- **F only works before the first U.** Until then each F moves the start.
- Add all planes of an object **before** looking at it with Proyec, Cota, Dist or Amplia.
- Factor adds: **-0.5** halves, 0 (not 1) keeps the size.
- Check each number on screen as you type it; a lost key changes the value or shifts the later answers.
- The treatment answers are not kept anywhere you can read them later. Write them down.
- Loading or `Borra` discards the unsaved body.
- Saving over an existing name replaces it (the disk keeps the old file as `.BAK`).
