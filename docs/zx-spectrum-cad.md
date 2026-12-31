# Using Spectrum C.A.D. (G. Leusch / Profisoft, ZX Spectrum 48K, 1984)

[![A dog house](pictures/zx-spectrum-cad.png)](https://youtu.be/iXzYhsSw44g)

Spectrum C.A.D. is a small 3D wireframe drawing program on cassette, by G. Leusch, published by Profisoft in Germany. A drawing is a list of points in space and straight lines between them. You place them with a 3D cursor, look at the model in axonometric, isometric, perspective or front view, turn it, move parts of it, and save it to tape or Microdrive. There are no circles, curves, text, colours, layers or dimensions.

The program has no help screen. Its prompts are partly German.

There's a [film of drawing a dog house](https://youtu.be/iXzYhsSw44g) in it.

## Starting it

On a real 48K Spectrum, or an emulator such as Fuse set to "Spectrum 48K", insert the tape and type `LOAD ""` (on the Spectrum keyboard: J, then Symbol Shift+P twice, then ENTER). The tape holds a BASIC loader `CAD`, two code files with the graphics and the program, and a small drawing `demo`. It shows `bitte warten...` ("please wait") while loading, then opens the editor with the demo, a box.

**Keys on a PC emulator** (Fuse): Caps Shift is Shift, Symbol Shift is Ctrl. The PC arrow keys are Caps Shift with 5, 6, 7, 8, and Backspace is Caps Shift+0.

## The screen

The drawing is on the left. The column on the right shows:

- `xyz:` the cursor position, in three lines: **→** right, **↗** depth (away from you), **↑** height.
- the α line: the turning angle (see "Free turning").
- `Axon`, `Isom`, `Flpt`, `2DIM`: the views. The one you choose lights up.
- `Cursor` with the step, 5 or 1.
- `→All`, `→Sel`: lit while cursor moves drag the whole drawing or the marked points.
- `Pick`: its P lights while you are picking points.

## All keys in the editor

Letters are unshifted unless "Shift" (Caps Shift) is written.

| Key | What it does |
|---|---|
| `8` / Shift+`8` | cursor right / left |
| `7` / Shift+`7` | cursor up / down |
| `6` / Shift+`6` | cursor deeper (away) / nearer |
| `u` | cursor step 5 ↔ 1 |
| `i` | show or hide the cursor as a dot |
| `p` | put a point; with the pen down, draw a line to it |
| `o` | lift the pen (end the run of lines) |
| Shift+`0` | **erase the whole drawing, at once and without asking** |
| `k` | pick points, one after another |
| `l` | crosshair on the screen, to jump to the nearest point |
| `h` | move mode on/off (cursor keys drag the marked points) |
| `j` | in move mode: drag everything (`→All`) or only marked points |
| `w` `e` `q` | turn the whole model 90° about one of the three axes |
| `z` | centre the model |
| `1` | axonometric view |
| `2` | isometric view |
| `3` | perspective with a vanishing point (`Flpt`, German *Fluchtpunkt*) |
| `4` | front view (`2DIM`): right and height only |
| `x` / Shift+`x` | move the view point left / right |
| `c` / Shift+`c` | move the view point down / up |
| Shift+`v` | put the view point back to the middle |
| `b` | free turning on/off |
| `n` / Shift+`n` | turning angle α up / down |
| `m` | α back to 0 |
| Shift+`z` | leave to the menu: save and load |
| `9` | print the screen on a ZX Printer |
| Shift+`9`, Shift+`t` | spare exits for your own BASIC (see "Your own commands") |

## Drawing

Coordinates run from 0 to 255 in each direction and **wrap round**: one step left of 0 is 251 or 255. The middle of the model space, used for turning and centring, is (90, 90, 90). The cursor starts at right 25, depth 140, height 20.

1. Move the cursor to where a line should start and press `p`.
2. Move to its end and press `p` again. The line is drawn.
3. Keep moving and pressing `p` for a chain of lines. While the pen is down, a line stretches from the last point to the cursor as you move; only `p` keeps it.
4. Press `o` to lift the pen; the next `p` starts somewhere else.

`p` at a place where there is already a point uses that point again, so lines that meet there share it: move the point and all of them follow. `p` twice in the same place makes a line of no length, a single dot. `p` then `o` leaves a lone point, which does not show in the picture.

### A first drawing: a square

1. Shift+`0` to clear the demo.
2. `p`
3. `8` eight times (40 to the right), `p`
4. `7` eight times (40 up), `p`
5. Shift+`8` eight times, `p`
6. Shift+`7` eight times, `p`. The square is closed.
7. `o`
8. `3` to see it in perspective, `1` to come back.
9. Shift+`z`, `s`, ENTER, type a name, ENTER, `k`, ENTER, start the recorder and press a letter.

### Erasing a line

Draw it again: go to one of its ends, `p`, go to the other end, `p`. Because the line exists, the program blinks a square in the top left of the screen and waits. **Press `0`, then `0` again** to erase it. (The first key only ends the blinking; only if the second is `0` is the line removed. Any other key there keeps it.) The end points remain in the drawing, unused. There is no way to remove a single point, and no undo.

### Finding and picking points

`k` goes through the points one by one, moving the highlight on each key:

- `y`: take this point; the cursor jumps there and picking ends. With the pen down, a line now stretches to it, and `p` draws it.
- `j`: mark this point (a small dot), and go on.
- any other key: next point.

Picking ends by itself after the last point. Each new `k` starts with nothing marked.

`l` shows a crosshair over the picture. Move it with the cursor keys (`u` changes its step), then press `p`: the 3D cursor jumps to the point that looks nearest to the crosshair. Picking does not end this mode: the next key only brings the crosshair back, and `l` once more leaves it. Press `l` to leave without picking.

### Moving

- **Some points:** `k`, mark them with `j`, step through the rest. Press `h` (`→Sel` lights). Every cursor key now moves the marked points along with the cursor. Press `h` again to stop.
- **Everything:** press `h`, then `j` (`→All` lights). The cursor keys move the whole model. Press `h` to stop.

### Turning and centring

These change the coordinates in the drawing, not just the picture. With right = x, height = y, depth = d:

| Key | Turns about | New values |
|---|---|---|
| `w` | the vertical axis | x = 180 − d, d = old x |
| `e` | the depth axis | x = 180 − y, y = old x |
| `q` | the left-right axis | y = 180 − d, d = old y |

Press the same key four times to get back. `z` moves the whole model so that the middle of its extent is at (90, 90, 90).

## Views

`1` to `4` redraw in the chosen view; the model is not changed. `x`, `c` and their shifted forms shift the point the view is built round, by the cursor step each time; in perspective this is the vanishing point. Press the view's number again to redraw. Shift+`v` resets it.

### Free turning

`b` switches on a view turned by the angle α, drawn smaller; the α sign lights. `n` increases α and Shift+`n` decreases it: 11.25° a press with cursor step 5, about 5.6° with step 1. Then `1`, `2` or `3` show the turned model. `b` again switches it off. This does not change the drawing.

## Saving and loading

Press Shift+`z`. The top line shows `file: N bytes`, the size of the drawing, and the bottom asks `CAD/Save/Load`. Type one letter and ENTER:

- `c`: back to the drawing.
- `s`: save. `Name`, ENTER; then `Kassette/Microdrive?`.
- `l`: load. `Name`, ENTER; then `Kassette/Microdrive?`.

Answer the last question with a small `k` (cassette) or `m` (Microdrive) and ENTER. **Anything else, also a capital K, silently returns to the menu without saving.** A name longer than 10 characters is cut to 10; an empty name is saved as `CAD-FILE`. Loading replaces the drawing in memory.

At `Start tape, then press any key.` press a letter. **Do not press Space**: that is BREAK, which stops the program and leaves half a file on the tape.

For Microdrive (needs Interface 1), saving also asks ` ERASE ?`; `j` (*ja*, yes) deletes an older file of that name first, which the Microdrive needs before it can reuse a name. The cartridge must have been formatted before loading the program, for example with `FORMAT "m";1;"cad"`. After a Microdrive save the `CAD/Save/Load` menu stays: `c` and ENTER go back to the drawing.

In Fuse, to keep a drawing as a file: empty the tape first (Media → Tape → Clear), save in the program, then Media → Tape → Write and give a name ending in `.tzx` or `.tap`. To load it later, start the program, open that tape file (Media → Tape → Open) and use `l`.

### If you fall into BASIC

After BREAK or a tape error, the drawing is still in memory. Type `GO TO 1000` and ENTER to get the editor back. Do not reset the machine.

### The file

A drawing is an ordinary `CODE` file that starts at address 32976. All numbers are low byte first.

| Offset | Size | Content |
|---|---|---|
| 0 | 16 | eight addresses: where each section starts, and the end |
| 16 | 2 | 0 |
| 18 | 2 | number of points, P |
| 20 | 2 | number of lines, L |
| 22 | 2 | 0 |
| 24 | 1 | section 1, one byte, 0 |
| 25 | 4×L+1 | lines: two point numbers each (counted from 1), then one more byte |
| … | 3×P+1 | points: right, height, depth, one byte each, then one more byte |
| … | 4 | four more one-byte sections: 2, 0, 2, 0 in the drawings seen |

The "one more byte" after the lines and after the points was 1 and 0 respectively. The view, angle and cursor are not saved.

## Your own commands

`CAD` is an open BASIC program. Shift+`9` leaves the editor with the number 3 and Shift+`t` with 4 in `PEEK 23670`; lines 5010 and 5020 are empty places (`REM`) for your own commands. As supplied, both only show a note that these two keys are free (`>>> TASTE`: press a key). The note can vanish at once if the key is still held. `9` leaves with 2, which runs `COPY` (all from the code).
