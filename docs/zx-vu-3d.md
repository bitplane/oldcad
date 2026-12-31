# Using VU-3D (Psion, ZX Spectrum 48K, 1982)

[![A dinner bell](pictures/zx-vu-3d.png)](https://youtu.be/zDIdUSKSZuA)

VU-3D is a small 3-D modelling program. You draw flat cross-sections ("figures") one plane after another, the program joins them into solids, and you then turn the model round and look at it as a wire frame, a hidden-line drawing or a shaded picture, all in perspective.

It was published by Psion Software Ltd and Sinclair Research in 1982; a Timex edition for the T/S 2068 followed in 1983. Wikipedia credits it to Jonathon, Chris Jacob and Martin Stamp, supervised by Charles Davies.

Psion's instructions for the Spectrum release and the Timex T/S 2068 booklet of 1983, which describes the same program, are both worth reading if you can find them.

There's a [film of drawing a porch dinner bell](https://youtu.be/zDIdUSKSZuA) in it.

## Starting it

- You need a 48K ZX Spectrum or an emulator of one.
- Side A of the cassette: `LOAD "vu3d"` (lower case) or `LOAD ""`.
- Side B: `LOAD "example"`. This is the same program with a ready-made model (a goblet and a small cube) that opens straight in the Display screen.

In the Fuse emulator: choose the 48K machine, open the tape image (`.tzx`), then type `LOAD ""`: press J, then Symbol Shift+P twice, then ENTER.

## How keys work

- At the two menus, type a number and press ENTER.
- In the working screens (Create, Open, Modify, Display, Picture) the banner at the top lists the commands. Press the first letter of a command. No ENTER.
- Movement uses the Spectrum cursor keys **5** (left), **6** (down), **7** (up) and **8** (right). Press the digit alone to move fast. Hold **Caps Shift** as well to move slowly, one step at a time (about five steps a second), for exact placing.
- In emulators the PC arrow keys usually send Caps Shift + 5, 6, 7 or 8, so they give the slow movement. Press the digits for fast movement.
- The movement keys, and Magnify in Display, repeat while held. **N** (Next z) does not: press it once for each plane.

## A first model: a box

1. At the first screen type `1` and ENTER. The empty drawing board appears.
2. Press **O** (Open). A cross-shaped cursor appears at X=120 Y=072.
3. Press **S** (Start). Move right to about X=160 (key 8). Press **L** (Line).
4. Move up to about Y=112 (key 7). Press **L**.
5. Move left to X=120 (key 5). Press **L**.
6. Press **E** (End). The last side is drawn back to the start, and you are in Create again.
7. Press **N** 40 times, until the bottom line reads `Z=040`. This gives the box its depth: one Z step is the same size as one X or Y step, and holding N moves only one plane.
8. Press **C** (Close). At `DO YOU WANT THE TOP OPEN? Y OR N` press **N**.
9. Press **Q** to reach the main menu.
10. Type `6` and ENTER (Display). Turn the box by holding **8** and then **7**. Press **M** to make it bigger.
11. Press **P** (Picture), then **S** (Shade), then **A** (light above) and **L** (light from the left). Wait while it draws.
12. Press **Q** to leave Picture and **Q** again to leave Display.
13. To keep the model, type `5` and ENTER, give a name such as `box`, start the recorder, and press a letter key. **Do not press Space** (see Traps).

## The first screen

```
1) Create a new figure
2) Load a data file
```

`1` goes to Create. `2` asks `File name?` and loads a saved model, then shows the main menu.

Typing `x` and ENTER here (not listed on screen; it is in the BASIC listing) goes straight to the main menu. The program as shipped already holds the goblet and cube in memory, so `x` then `6` displays them without side B.

## Main menu

| Key | Entry | What it does |
|-----|-------|--------------|
| 1 | Modify a figure | Go through the planes of the model and resize or move its figures |
| 2 | Abandon | Give up the current model so that another can be made or loaded |
| 3 | Load a data file | Load a model from tape |
| 4 | Create a new figure | Start a new model |
| 5 | Save a data file | Save the model to tape |
| 6 | Display | View the model in 3-D and make pictures |
| 7 | Change colours | Set the screen colours |

While a model is in memory, 3 and 4 answer `File already in existence` / `Use Abandon to delete it`. Choose 2 first.

## Create

The model is built plane by plane. Each plane has a Z number, starting at `Z=000`. On each plane you have figures: closed outlines. Decide first which direction through your object is Z. Psion suggests the axis of greatest symmetry: for a cup, looking down into it.

The drawing board runs from X=000 to 240 and Y=000 to 144. The bottom line shows `MAG` (size of the chosen figure compared with how it was), `CENTRE` (its centre) and `Z` (the plane).

| Key | Command | What it does |
|-----|---------|--------------|
| O | Open | Draw a new figure on this plane |
| F | Figure | Choose the next figure. The chosen one is drawn dotted |
| M | Magnify | Make the chosen figure bigger (one press shows `MAG= 1.20`; each press adds 0.2) |
| R | Reduce | Make the chosen figure smaller (0.2 off `MAG` each press; at `MAG= .00` the figure is a point, the tip of a cone or pyramid) |
| 5 6 7 8 | arrows | Move the chosen figure |
| N | Next z | Go to the next plane. The figures are repeated on it |
| C | Close | End the chosen figure's solid on this plane. Asks `DO YOU WANT THE TOP OPEN? Y OR N` |
| Q | Quit | Close everything still open and return to the main menu |

**Close and the top.** Answer N for a solid object. Answer Y to leave the last face off, as for an empty box or a cup; in Display you can then see inside. A closed figure is not repeated on later planes, while the others carry on. You can't close a figure on the plane where it was first drawn: go at least one plane further.

**Quit is final.** Once you press Q you cannot come back to add figures or planes; only Modify is left.

### Open: drawing a figure

The cursor starts at X=120 Y=072 each time, and the bottom line reads `CURSOR AT X=... Y=... Z=...`.

| Key | Command | What it does |
|-----|---------|--------------|
| 5 6 7 8 | arrows | Move the cursor (with Caps Shift: slowly) |
| S | Start | Set the first point of the outline |
| L | Line | Draw a line from the last point to the cursor |
| D | Delete | Remove the last line drawn. Press again for the one before |
| E | End | Draw the closing line back to the start and return to Create |

- Lines may not cross, and figures may not cut through one another. A line that would do so is simply not drawn: move the cursor and try again. The closing line made by E must obey this too.
- A figure can't be edited after E. To change its shape, start the model again (Abandon).
- A curve is made from many short lines. Plan exact shapes on squared paper and note the coordinates.

### Making shapes

- **Taper** (cone, ball, glass): change size with M or R, then N, and repeat. For a ball, start very small, magnify plane by plane to the middle, then reduce.
- **Lean**: move the figure with the arrows between planes.
- **Several objects**: press O again, on the same plane or a later one. Use F to choose which one M, R, arrows and C act on.
- **Holes and hollows**: draw one figure completely inside another. For a mug, draw the outside, go on a plane with N, press O and draw the smaller inside outline, then carry on and close with the top open.
- **A handle**: two objects very close together.

## Modify

Modify steps through the planes of the finished model. Its commands are **M** (Magnify), **R** (Reduce), **5 6 7 8** (move), **F** (choose figure), **N** (Next z) and **Q** (Quit). They work as in Create. You cannot add or remove lines, figures or planes.

N moves to the next plane at which something happened in Create (a shape changed, or a figure was closed), so runs of identical planes are skipped. It keeps what you did on the plane you are leaving. N on the last plane keeps it and returns to the main menu.

**Finish with N, not Q.** Q throws away the change on the plane you are looking at, and after you have moved past the first plane it can also alter the depth of the first one. To leave with everything intact, press N until the main menu appears.

For large changes, Abandon the model and make it again.

## Abandon

Prints `File Abandoned`. Create and Load then work again. The old model is not wiped at once: until you create or load another, Display still shows it.

## Display

The model first appears as a wire frame. The bottom line reads like this:

```
MAG=001.00 ROT 000,000 Z=+00150
```

`MAG` is the magnification, `ROT` the two viewing angles in degrees, `Z` your distance from the model. A newly made model starts at the values above. One step of 5 to 8 turns 7 degrees, and one step of N or F changes `Z` by 20.

| Key | Command | What it does |
|-----|---------|--------------|
| 5, 8 | turn left, right | Changes the first ROT angle |
| 6, 7 | down, up | Changes the second ROT angle |
| M | Magnify | Bigger picture, same perspective |
| R | Reduce | Smaller picture, same perspective |
| N | Near | Move closer: stronger perspective. You can go inside the object |
| F | Far | Move away |
| P | Picture | Open the Picture commands |
| Q | Quit | Back to the main menu |

Caps Shift makes turning, Near and Far slow and fine. You can think of yourself as walking over a sphere with the model at its centre.

Get the view you want here first: hidden-line and shaded pictures take much longer to draw.

## Picture

| Key | Command | What it does |
|-----|---------|--------------|
| H | Hidden line | Redraw showing only the edges you could see |
| S | Shade | Shade the faces you can see, lit from one lamp |
| C | Colour | Choose colours |
| P | Print | Copy the screen to a ZX Printer. Hold the key for a moment |
| K | Keep | Save the picture on tape as a screen |
| Q | Quit | Back to Display |

**Shade** asks `Light source?` twice. First press **A** (above), **C** (centre) or **B** (below); then **L** (left), **C** (centre) or **R** (right). Until you choose otherwise the light is centre, left.

**Colour** asks five questions in turn: `Border colour?`, `Banner paper?`, `Banner ink?`, `Screen paper?`, `Screen ink?`. Answer each with 0 to 7: 0 black, 1 blue, 2 red, 3 magenta, 4 green, 5 cyan, 6 yellow, 7 white.

**Print** uses the lower-case `p` held down: a very short tap may do nothing.

**Keep** asks `Title`. Up to 10 characters are used; an empty title is saved as `s`. It then says `Start tape, then press any key.` The file is an ordinary screen: load it in BASIC with `LOAD "" SCREEN$`, without VU-3D. It is a picture only and cannot be turned or changed.

## Change colours (main menu 7)

Asks `Border colour`, `Banner paper colour`, `Banner ink colour`, `Screen paper colour` and `Screen ink colour`; type 0 to 7 and ENTER for each. Colours are not stored in data files.

## Saving and loading

**Save** (main menu 5): `File name?` takes up to 10 characters (longer names are cut). Start the recorder and press a key other than Space.

**Load** (first screen 2, or main menu 3): type the name exactly, with the same capitals, and play the tape. ENTER on an empty name loads the next data file on the tape.

A data file is a Spectrum `CODE` block of **12,330 bytes at address 32812**, whatever the size of the model. It holds the model, the viewing angles, magnification, distance and light position. On a real tape it takes over a minute to save or load.

Because the block has a fixed size, it also carries whatever else lies in that stretch of memory, including remains of the goblet that came with the program. Only the current model is used.

In Fuse: to save, first clear the tape (Media, Tape, Clear), save from VU-3D, then write the tape to a file (F6). To load, open that file (F7) and then use VU-3D's Load.

## Messages

Wording from the program's listing and screens.

| Message | Meaning |
|---------|---------|
| `File already in existence` | Abandon the current model first |
| `No data present` | Display found nothing to show |
| `OUT OF MEMORY Use 'D'(delete) to remove points` | While drawing: too many points. Press D |
| `Out of memory` / `1) to try again` / `2) to return to main menu` | While displaying. Choose 1 or 2 |
| `MEMORY FULL` | The model has reached the space available. Press any key: you are at the main menu and can save. But such a model may be too big to view: with a 16-sided figure changed on every plane for 13 planes, Display answered `Out of memory`, also after `1) to try again` |

## Traps

- **Space is BREAK** on the Spectrum. Pressing it at `Start tape, then press any key` stops the save, leaves a header with no data on the tape, and loading that later gives `R Tape loading error`. Press a letter.
- A shallow model looks flat: press N many times, not once or twice. Holding it down moves one plane only.
- Q in Create ends the model for good.
- Leave Modify with N, not Q.
- Arrow keys on a PC keyboard give only slow movement in most emulators.
- Save before trying anything doubtful. There is no undo apart from D while drawing a figure.
