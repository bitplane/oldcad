# Using 3D-Zeichnen (Atari ST, GFA BASIC, 1986), a perspective drawing program

[![A boathouse, two marks and a dock seen from a boat](pictures/3d-zeichnen-atari.png)](https://youtu.be/xCqwK09AI3s)

3D-Zeichnen (also "3 D Zeichnungs Programm") was written by Louis Vincent of Schiltigheim, France. Its manual, `ZEICHNEN.DOC`, is dated 22 November 1986. The menus and messages are in German. You enter the corners of lines as points in three dimensions, and the program shows them in three flat views and in a perspective that you look at from any position.

A drawing is made only of straight lines. There are no circles, curves, text or dimensions, no units, no undo beyond removing the last point, and no export to other programs' formats. Its files are plain text.

There's a [film of drawing the two marks a boat is rowed home by](https://youtu.be/xCqwK09AI3s) in it.

## What you need and how to start it

- An Atari ST or an emulator with the **monochrome monitor** (640 × 400). Hatari set to a mono ST with EmuTOS runs it.
- The files `ZEICHNEN.BAS` (the program), `GFABASRO.PRG` (the GFA BASIC run-only interpreter that comes with it) and, for printing, `HARDCOPY.PRG`.
- Two folders named `CRD` (drawings) and `PO` (viewing positions) **in the root of the drive**. The program looks for `\CRD\` and `\PO\`, so copy everything to the top level of a disk or of an emulated hard disk.

Start `GFABASRO.PRG`. It shows a file selector; choose `ZEICHNEN.BAS`. The drawing screen appears.

The manual says that the program should be started directly and, if the interpreter is in another folder, not by loading GFA BASIC by hand first, because the current folder is then wrong.

## The screen

A menu bar with `3D DATEIEN OPTIONS BEWEGEN DREHEN` runs along the top. Menus drop down when the pointer touches the title. Below are four areas:

| area | shows | left button sets | right button sets |
|---|---|---|---|
| top left | view from above: X to the right, Y downwards | X | Y |
| top right | Z to the right, Y downwards | Z | Y |
| bottom right | Z to the right, X downwards | Z | X |
| bottom left | the perspective | – | – |

Between the two upper windows, `x=…`, `y=…` and `z=…` show the point you have set. Each window also labels its coordinate. One screen pixel is one unit, counted from the window's left and top edges, so you can click roughly X 0–200, Y 0–199 and Z 0–318. The X axis is shorter in the bottom right window (about 180) than in the top left one.

The perspective may run over the edges of its area. Under it are the seven numbers of the viewing position: `AL`, `BE`, `GA`, `PH` and `XV`, `YV`, `ZV`.

At the start the drawing is empty, the position is `AL=90 BE=35 GA=0 PH=10 XV=-290 YV=770 ZV=130`, turning goes in steps of 30 degrees, moving in steps of 100, and the fill is black.

## Points and lines

A point is entered in two stages: set its X, Y and Z with the mouse, then press `+`. The three values stay until you change them, so for the next point you only set what is different. Each new point is joined to the one before it.

| key | effect |
|---|---|
| `+` | adds the point shown as `x y z` to the current line (*Setzen Punkt*) |
| `-` | removes the last entry (*letzter Punkt löschen*) |
| `*` | ends the line, so the next `+` starts a new one (*Ende "Polyline"*) |
| `h` | raises the last points into a solid shape (see below) |
| `F` | fills the area under the mouse pointer with the chosen pattern |
| `C` | redraws the screen, which removes fills |

**Never use the point 0,0,0.** The program uses it to mean "end of line". A line that starts or ends at the origin is broken there, and simply does not appear. Keep your drawing away from that corner, or at least give such a point a coordinate of 1.

Lines that lie exactly on a window's edge (for example at Z = 0 in the two right-hand windows) are hidden by the frame. They are still there and show in the perspective.

Press `-` once and wait for the redraw before pressing it again, or presses can be lost. There is no "new drawing" or "clear" command. To start again, remove the entries one by one, leave and restart the program, or load another drawing.

### Raising a shape (`h`)

`h` copies the last points upwards (along Z) and joins each point to its copy, which turns a floor outline into walls or a box.

1. Draw the outline. For a closed outline, finish on the starting point. **Do not press `*`.**
2. Press `h`. At `ANZAHL (LETZE) PUNKTE :` ("number of (last) points") type how many of the last points to raise, and press Return.
3. At `ERHOEHUNG :` ("raise by") type the height DZ and press Return. It can be negative, which puts the copy below the outline, or have decimals. Save first: raising 131 entries, which would have made a drawing of 656, dropped the program to the desktop. A drawing of 452 entries worked.

The program adds the raised copy of the outline and one upright line at every counted point. A rectangle entered as five points, raised by 60, becomes a box. (In a closed outline the first corner is counted twice, so its upright is drawn twice, which does no harm.) Two points raised by 40 make a single wall.

The number counts **entries in the list, and each `*` is one entry**. If you pressed `*` after the outline, type one more than the number of points (6 for the five-point rectangle). Typing 5 then would raise only four of its points.

`h` does not end its last upright with `*`. Press `*` before you go on drawing, or the next point is joined to it.

## A first drawing: a box

1. In the top right window click the left button near the left edge until `z=000`, or leave Z where it is if it already shows the floor height you want.
2. In the top left window set X = 20 with the left button and Y = 30 with the right button. Press `+`.
3. Set X = 120 (left button). Press `+`.
4. Set Y = 100 (right button). Press `+`.
5. Set X = 20. Press `+`.
6. Set Y = 30. Press `+`. You have a closed rectangle.
7. Press `h`, type `5`, Return, type `60`, Return. The box appears in all views.
8. Press `*`.
9. To see the box from above in perspective, open `DATEIEN`, choose `LP L BEOB.POS`, type `DEDESSUS.PO` and press Return. The screen changes to the perspective alone. Choose `OPTIONS` > `V0 ALLE` to get the four areas back.
10. Save it: `DATEIEN` > `S SAVE`, type `BOX.CRD` and press Return.

## Looking at the drawing: the observer

The perspective is what an observer at `XV, YV, ZV` sees. All keys act at once and redraw.

**Save before you move the observer close.** The program can drop to the desktop when part of the drawing comes level with or behind the observer's eye, for example when you walk past the drawing in steps of 100, or tilt down while the eye is lower than the drawing.

### Moving: menu `BEWEGEN` ("move")

| menu entry | key | effect |
|---|---|---|
| `X + (Beobachter)` / `x -` | `X` / `x` | XV up / down |
| `Y +` / `y -` | `Y` / `y` | YV up / down |
| `Z +` / `z -` | `Z` / `z` | ZV (height of the eye) up / down |

*Beobachter* means observer. The capital letter adds, the small letter subtracts. The step is 100 units, or 10 after pressing `d`; `D` returns to 100.

### Turning: menu `DREHEN` ("turn")

| menu entry | key | effect |
|---|---|---|
| `2 AL+(Beob.)` / `8 AL-` | `2` / `8` | tilt. `AL=90` looks level, `AL=180` looks straight down |
| `4 BE+` / `6 BE-` | `4` / `6` | compass heading |
| `7 GA+` / `9 GA-` | `7` / `9` | roll: a positive GA turns the picture clockwise |
| `1 PH+` / `3 PH-` | `1` / `3` | lens opening, called *Zoom* in the manual: a larger PH makes the drawing **smaller** (wider angle) |

The step is 30 degrees, or 5 after pressing `r`; `R` returns to 30.

The heading `BE`, with a level view (`AL=90`):

| BE | you look towards | to the right on screen |
|---|---|---|
| 0 | −Y (up the top left window) | +X |
| 90 | +X | +Y |
| 180 | +Y | −X |
| 270 or −90 | −X | −Y |

So if the drawing is not in the picture, first check that the observer stands on the right side of it. To look at something round (100, 100) from "below" in the top left window, try `AL=90 BE=0 XV=100 YV=500`. For a plan-like view from above, use `AL=180 BE=0` with XV, YV over the middle of the drawing and ZV a few hundred above it. Z points upwards in a level view.

### Saving viewing positions

`DATEIEN` > `SP S BEOB.POS` saves the position (*Beobachter-Position*) as a `.PO` file in `\PO\`; `LP L BEOB.POS` loads one. The file also records which screen layout (`V0`–`V4`) was in use, so loading it can switch the layout.

The program comes with seven positions, with French names: `DEDESSUS` (from above), `NORDEST`, `OUEST`, `SUD`, `SUDEST`, `SUDOUEST` and `STDALL` (the same numbers as the starting position).

## Menus

### `3D`

`INFO` shows the author's name and address. Close it with `return`.

### `DATEIEN` ("files")

| entry | meaning |
|---|---|
| `L LOAD` | loads a drawing. It **replaces** the drawing in memory, without asking. The old lines stay on the screen until you press `C`. If the new drawing has fewer entries, one extra line can remain even then; it isn't part of the drawing or saved, and restarting the program before you load avoids it |
| `S SAVE` | saves the drawing |
| `M MERGE` | adds a saved drawing to the one on screen |
| `Q QUIT` | asks `EXIT PROGRAMM`; `JA` (yes) leaves to the desktop, `NEIN` (no) stays. Save first |
| `LP L BEOB.POS` | loads a viewing position |
| `SP S BEOB.POS` | saves the viewing position |

Load, save and merge open the normal GEM file selector, already set to `\CRD\*.CRD` (or `\PO\*.PO`). Type the whole name **with its extension**, or click a name in the list, and press Return or `OK`. If a file cannot be found the program says `FILE NOT FOUND` with a `RETURN` button.

Merged drawings keep their coordinates; there is no way to move, copy, rotate or scale them in the program. You can, however, edit the text file.

### `OPTIONS`

| entry | meaning |
|---|---|
| `R DREHEN 30°SCHRITT` | turn in steps of 30° |
| `r DREHEN 5°SCHRITT` | turn in steps of 5° |
| `D BEWEGEN 100 SCHRITT` | move in steps of 100 |
| `d BEWEGEN 10 SCHRITT` | move in steps of 10 |
| `V0 ALLE` | all four areas |
| `V1 PERSPEKTIVE` | the perspective on the whole screen |
| `V2 OBEN` | parallel view from above on the whole screen: Y to the right, X upwards |
| `V3 SEITE` | side view: Y to the right, Z downwards |
| `V4 VORN` | front view: X to the right, Z downwards |
| `F1 FILL (HELL)` … `F8 (SCHWARZ)` | the fill pattern, from `F1` light (*hell*) to `F8` black (*schwarz*) |

In `V2`–`V4` the two directions are not drawn to the same scale, and note that the two upright views show Z pointing down. The views and fill patterns are chosen from the menu: typing `V1` moves the observer (the digits are turning keys), and the function keys on the keyboard do not change the pattern.

### `BEWEGEN` and `DREHEN`

See "Looking at the drawing" above.

## Keys and capitals

Many menu entries can also be typed; the manual says "some" can. **Capitals matter.**

| key | action |
|---|---|
| `L` `S` `M` `Q` (with Shift) | load, save, merge, quit. The small letters do nothing |
| `R` `r` `D` `d` | step sizes |
| `X` `x` `Y` `y` `Z` `z` | move the observer |
| `1` `2` `3` `4` `6` `7` `8` `9` | turn and zoom |
| `+` `-` `*` | points and lines |
| `h` | raise |
| `F` (with Shift), `C` | fill, redraw |
| `P` | hard copy (see below) |

`LP` and `SP` have no key.

## Shading a picture

To shade by hand (*manuelle Schattierung*): set up the view you want, choose a pattern `F1`–`F8` in `OPTIONS`, put the pointer inside a closed outline and press `F`. Choose another pattern for the next face. If the outline is not closed, or the pointer is outside every outline, the fill floods the screen; press `C`.

Fills are only paint on the screen. They are not saved, and any redraw, including moving the observer, removes them.

## Printing

According to the manual, `P` loads `HARDCOPY.PRG` and prints the screen true to scale (*massgerecht*). The author adds that for them this worked only with the full GFA BASIC, **not** with the run-only `GFABASRO` that comes with the program. `HARDCOPY.PRG` must be in the same folder as the drawing program. Otherwise, use the ST's screen dump (Alternate+Help) or your emulator's screenshot.

## File formats

Both kinds are plain ASCII with CR LF line ends, and the manual points out that drawings can be changed with a text editor.

### Drawing (`.CRD`, folder `\CRD\`)

The first line is the number of entries that follow. Each entry is `x,y,z`. The entry `0,0,0` ends a line. For example, two separate lines:

```
6
20,30,0
120,30,0
0,0,0
20,80,0
120,80,0
0,0,0
```

The last line of a drawing need not end with `0,0,0`. Two `0,0,0` in a row do no harm; `MERGE` puts an extra one between the old and the added data. Only points are stored: no fills, view, units or names. If you edit a file, correct the count in the first line.

### Viewing position (`.PO`, folder `\PO\`)

Eight numbers, one per line: AL, BE, GA, PH, XV, YV, ZV, and the screen layout (0 for `V0`, 1 for `V1`).

## Sample files

The `CRD` folder holds nine drawings of a house: files beginning `CAVE` (cellar), `RDC` (ground floor) and `ETAGE` (upper floor), in three parts each, ending `_BE`, `_I` and `_VE`. Load one and `MERGE` the others to build up the house.

## Support and source

The manual offers the commented source program from the author for a blank disk and 30 DM.
