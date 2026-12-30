# Using 3D Graphics Drawing Board (Commodore 64, 1985)

[![A yard well with a roof](pictures/3d-graphics-drawing-board-c64.png)](https://youtu.be/rRUQ2U9TUpE)

3D Graphics Drawing Board is a wireframe 3D drawing program for the Commodore 64 (and the C128 in C64 mode). You build
a model out of boxes, pyramids, prisms and lines, turn it, move it, zoom it, view it in perspective, take out hidden
lines, and save it to disk, print it or plot it.

The title box reads `design 3d (c) novotrade 1985, created by hires soft, hegedus - jaszay - klement - sumegi`. The
disk is named `design 3d`. Glentop Publishers Ltd of Barnet sold it with a manual, *3D Graphics Drawing Board*
(1986, ISBN 1 85181 026 9).

Where the program behaves differently from that manual, the program's behaviour is given and the difference
noted. Words in `code type` are what the program shows or what you type.

The program has almost no words in it. You work it with picture icons and a joystick; the keyboard is for file names.

There's a [film of drawing a roofed yard well](https://youtu.be/rRUQ2U9TUpE) in it.

## Starting

You need a C64 with a 1541 disk drive (or an emulator) and a joystick. No key, password or serial number is asked for.

1. Put the program disk in drive 8.
2. Type `LOAD"*",8` and, when `READY.` appears, `RUN`. (The manual's form is `LOAD"HIRES3",8`; `hires3` is the first
   program on the disk.)
3. After a while the main menu appears: 25 picture buttons.

**If you leave the menu alone, the program starts to play a demonstration.** The manual's way to end it is CTRL (and
RUN/STOP at the menu starts it on purpose). The demonstration leaves its own settings behind: look at the number on the
perspective button (2.5), which may no longer be 0, and set it as you want.

**Joystick or keyboard:** the program takes its controls from whichever of the two it hears from first, and then
ignores the other until you load it again. So **push the joystick before you touch any control key**. CTRL is one of
the keyboard controls: ending the demonstration with CTRL before you have used the joystick leaves you on the
keyboard, and a dead joystick.

**In VICE** (`x64sc`): attach the disk image to drive 8 (or autostart it), leave true drive emulation on, and set the
device in **control port 2** to a keyset or a real game controller. Alt+W switches warp mode on for the slow loading.
Quit with Alt+Q or VICE's menu, not by killing the process, or a newly saved file may be left unclosed on the disk image.

**Switch autofire off.** With autofire on, the program stops responding properly.

## Controls

| Joystick | On the menu | Beside the tool icons | Moving the cursor |
| --- | --- | --- | --- |
| left / right | highlight left / right | **right: back to the main menu** | x minus / plus |
| up / down | highlight up / down | arrow up / down | y plus / minus |
| diagonal | jumps to the drawing screen | | **z (depth)**: upwards diagonal plus, downwards minus |
| fire | pick | pick | mark a point |

Push the stick in short, separate movements. On the drawing screen one short push moves the cursor one step; held, it
repeats and then speeds up.

Without a joystick you can use the keyboard (see above; the key list is from the manual): **1** = up, **←** (the left-arrow key) = down, **CTRL** = left,
**2** = right, **space** = fire. (In VICE the C64's CTRL key is normally Tab on a PC keyboard.) Press two together for a diagonal.

The program beeps as you move, with a different tone for x, y and z, and pings on fire.

## The two screens

**The main menu** is a board of 5 rows by 5 buttons with a message panel under it. The panel shows `points :`,
`lines :` and `subparts :`, and also every question the program asks and the file names you type. The selected button
is white. Commands here act on the **whole model**.

**The drawing screen** (the manual calls it the blackboard) is a black area with a column of 12 tool buttons on the
right and a status line below:

    x: 00000  y: 00000  z: 00000  s: 1

These are the cursor position and the number of the current **subpart**. A minus sign appears before the digits
(`x:-00020`). The origin 0,0,0 is the middle of the screen; x runs to the right, y up, and z is depth. Tools here
act on the **current subpart** only.

The border colour is a traffic light: **green** = waiting for a command; **amber** = waiting for you to move or mark
something; **red** = working, wait.

To get about:

- From the menu, choosing most commands takes you to the drawing screen. So does a diagonal push.
- On the drawing screen, when the white arrow is beside the tool buttons, **push right** to get the main menu.
- While the cursor (a small circle with a cross) is showing, the stick only moves the cursor. Finish what you are
  doing to get the arrow back.

## Worked example: a cube of side 40

You will draw a cube from -20,-20,-20 to 20,20,20, turn it, save it and load it again.

### Build it

1. At the main menu, push the stick right and back left once. With the highlight on the first button, a small solid
   cube (top left), press **fire**. The drawing screen appears, with the white arrow beside the pencil.
2. Press **fire** to pick up the pencil. The cursor appears, at 0, 0, 0.
3. Move to the first corner, watching the status line: **left** until `x:-00020`, **down** until `y:-00020`, then
   **down-right** until `z:-00020`.
4. Press **fire**. The border turns amber.
5. Move to the opposite corner: **right** to `x: 00020`, **up** to `y: 00020`, **up-right** to `z: 00020`. The box
   stretches after the cursor as you go. Do not press fire at the corners on the way.
6. Press **fire**. The cube is drawn, the border goes green and the arrow returns.

Seen straight from the front, without perspective, the cube is just a square. If you make a mistake, push right,
choose the red button with the white hand (bottom row, fourth), and answer `sure?` with fire to start again.

### Turn it

7. Push **right** for the main menu. It shows `points: 8`, `lines: 12` and `subparts: 0` (none fixed yet).
8. Choose the first button of the second row (yellow curved arrow with a number) and press **fire**. The number, 5,
   lights up: it is the turning step in degrees. Press **fire** again to accept it.
9. The status line now reads `beta:` and `gamma:`. Push **right** six times (`beta: 00030`), then **up** five times
   (`gamma: 00025`). The cube turns as you push.
10. Press **fire** to fix it. You are back at the menu.

If you like, take out the hidden lines now: choose the last button (the wire cube, bottom right), press **fire** for
`auto`, wait for the three back edges to vanish, and press **fire** to return to the menu.

### Save it

11. Choose the first button of the fourth row (`xyz` with an arrow pointing to a disk)
    and press **fire**.
12. The panel asks `all  subpart`, with `all` selected. Press **fire**.
13. At `save:` type `CUBE40` and press **RETURN**. Wait for the drive; the panel shows `ok`, and `subparts: 1`: saving
    fixes what you drew. Take care over the name: there is no delete key.

### Load it

14. To prove it is on the disk, switch the C64 off and on (or reset the emulator) and load the program again.
15. Push the stick once. At the menu choose the second button of the fourth row (the arrow comes *out* of the disk). Press **fire**, press
    **fire** again for `all`, type `CUBE40` at `load:` and press **RETURN**.
16. The menu shows `points: 8`, `lines: 12` and `ok`. Push a diagonal to look at your turned cube.

## How things work

### Points, lines and subparts

A model is a list of points and lines joining them. It is wireframe only: there are no surfaces.

A **subpart** is a group of points and lines that you can handle alone. Everything you draw goes into the same subpart
until you **fix** it with the `!` tool. **Fix each thing before you draw the next one** if you might want to change it
alone later: two drawings in one subpart cannot be separated.

`s:` on the status line is the number of the subpart you are working on. `subparts :` on the menu counts **fixed**
subparts only, so a first drawing that you have not fixed reads `subparts: 0`. Saving the data also fixes it.

There is room for 256 points. The manual's way round this is to build pieces, save them as subpart files and
save finished views as pictures.

### Placing points

The cursor's position is on the status line, so you can draw to exact numbers. It stays where you left it. The
perspective setting affects what you see, not the numbers.

When a command needs a point that **already exists** (stretch, erase line, join, move point, reset horizontal, list
coordinates, manual line removal, choose by point), the cursor cannot move freely: it jumps from point to point in the
order they were made. **Down** goes to the earlier point, **up** to the later one; it starts on the last point.

### Choosing a subpart

When a command asks for a subpart, one subpart flashes: the current one first. Push left or right to step through the
others and press fire.

### Icons with a number

Pyramid, prism, rotate, zoom, perspective and scale show a number. Press fire once: the number lights up. Push up to
raise it or down to lower it (held, it runs faster). Press fire again to accept it and start the command. Press
briefly, and watch the screen.

### Shapes

Choose the shape on the menu (its button turns brown and stays chosen), then pick up the pencil. The pencil keeps
drawing that shape until you choose another.

- **Box or rectangle:** fire at one corner, move to the opposite corner, fire. A move in x and y gives a flat
  rectangle; add z (diagonals) for a box. Either is stored as 8 points and 12 lines.
- **Pyramid:** fire at the **centre** of the base; push sideways to set the radius and fire; the cursor jumps back to
  the centre; move to the apex and fire. The radius moves only sideways. The apex can go anywhere, so the pyramid can
  lean. The base is always level (the x-z plane), so seen from the front it looks like a line.
- **Prism** (a many-sided cylinder): the same, but the third point is the centre of the other end. It too can be off to
  one side.
- **Line:** fire at the start, move, fire at the end of each piece. Fire twice on the same spot to finish.

A shape of no size is not accepted: move before the next fire.

## The main menu

Rows are counted from the top and buttons from the left: 2.4 is the second row, fourth button. These commands work on
the whole model, except where a subpart is named. None of the changing commands does anything useful on an empty screen.

### Row 1: shapes

| # | The button shows | Command |
| --- | --- | --- |
| 1.1 | a small solid cube | **Box / rectangle.** |
| 1.2 | a number and a pyramid | **Pyramid.** The number of sides, 3 to 50; starts at 5. |
| 1.3 | a number and an upright cylinder | **Prism.** Sides, 3 to 50; starts at 5. |
| 1.4 | two strokes meeting at an angle | **Line.** |
| 1.5 | a cyan 0 in cross hairs | **Temporary origin**, on or off. While on, `r` shows on the button and the status line reads 0,0,0 at the place where each new drawing starts. It changes the read-out only: the model and its files keep positions measured from the middle. |

### Row 2: turning, moving, viewing

| # | The button shows | Command |
| --- | --- | --- |
| 2.1 | a number and a curved yellow arrow | **Rotate everything.** The number is the step in degrees, 1 to 90, starting at 5. The status line shows `beta:` and `gamma:`. Left/right changes beta (turning about the upright axis), up/down changes gamma (tipping). Fire fixes. The turn is about the origin and changes the coordinates of the points. (The manual names the two the other way round.) |
| 2.2 | `xz` and a yellow U-turn arrow | **Reset horizontal.** Pick three points. The whole model is turned so that the plane through them lies level; the first point stays put. |
| 2.3 | four yellow diamonds | **Move everything.** The model follows the cursor, in all three directions; fire fixes it. |
| 2.4 | a number and a large and small squares | **Zoom everything.** The number is the percentage per step, 1 to 50, starting at 10. Up enlarges, down shrinks, about the origin; fire fixes. It changes the coordinates. Do not shrink a part below about half a centimetre on screen or enlarge it hugely: you can lose the drawing. |
| 2.5 | a number and a wedge like an eye seen from the side | **Perspective** (viewing angle), 0 to 30; 0, no perspective, at the start. A bigger number gives stronger depth (and a smaller picture). It affects what is there and what you draw afterwards, not the model. |

To roll the model like a wheel facing you (about the z axis, which has no control of its own): rotate with gamma 90 and
fix; choose rotate again, which starts the angles at 0; now left/right rolls it; fix; rotate a third time and take gamma
back by 90.

### Row 3: subparts, scale, stretch

| # | The button shows | Command |
| --- | --- | --- |
| 3.1 | a group of small blue cubes | **Copy a subpart.** Choose the flashing one and fire. The arrow is then on the move tool: press fire, move the copy away, press fire. |
| 3.2 | a red hand over a square | **Erase a subpart.** Choose it, fire; at `sure?` fire again to erase, or move the stick to keep it. |
| 3.3 | small squares with an arrow to another square | **Combine two subparts.** Choose the first (the current one flashes) and fire; a second then flashes: choose it and fire. With only two subparts, one fire joins them. The joined subpart becomes the last one and is open again, so `subparts :` goes down (from 3 fixed to 1 when you combine two of three). **This cannot be undone.** |
| 3.4 | a number and a pair of axes | **Scale of the read-out**, 1 to 50, starting at 1. At 3, the status line shows three times the real coordinates and one push counts 3. The model, the view and saved files do not change. |
| 3.5 | a slanted cyan box | **Stretch.** Move to any point (of any subpart), fire, move it, fire. Only that point moves; its lines follow. |

### Row 4: disk

| # | The button shows | Command |
| --- | --- | --- |
| 4.1 | `xyz` and an arrow into a disk | **Save data**, `all` or `subpart`. |
| 4.2 | `xyz` and an arrow out of a disk | **Load data**, `all` or `subpart`. |
| 4.3 | a koala's face | **Save Koala**: the drawing screen as a Koala Painter picture. |
| 4.4 | a film frame and an arrow into a disk | **Save picture**: the drawing screen as a fixed picture. |
| 4.5 | a film frame and an arrow out of a disk | **Load picture.** |

### Row 5: output and housekeeping

| # | The button shows | Command |
| --- | --- | --- |
| 5.1 | a disk beside lines of text | **Directory.** |
| 5.2 | a cyan sheet with a printer mark | **Print or plot.** |
| 5.3 | `xy` and lines of text | **List coordinates.** Move from point to point; the status line shows `x:` `y:` `p:` `s:`. Here x and y are **positions on the screen**, in pixels from the top left of the 320 x 200 screen (after perspective), not model coordinates; `p` is the point's number, counted from 0, and `s` its subpart. Fire returns to the menu. |
| 5.4 | a white hand on red | **Erase everything.** At `sure?`, with the border flashing, fire erases; moving the stick keeps the drawing. |
| 5.5 | a wire cube | **Remove lines**, `auto` or `manual`. |

## Removing hidden lines

Choose 5.5. The panel asks `auto  manual`.

**auto** (press fire) works out which lines are behind and takes them off the screen. The border is red while it works; the
result stays on the drawing screen until you press fire, which returns to the menu. A cube takes a few seconds, a complicated model can take minutes. It is only right for convex shapes such as one
box or one prism.

**manual** (push right, then fire) lets you erase or draw parts of lines yourself:

1. Move to one end of a line and press fire; move to the other end and press fire. The cursor jumps back to the first
   end.
2. The panel line reads `draw`. Moving now draws the line in along its length. To erase, press fire without moving: it
   reads `remove`; move along and the line is taken out as far as you go.
3. Press fire. One press lets you pick another pair of points; a double press ends.

Only the picture changes: all the points and lines stay in the model, and the removed lines **come back as soon as you
change the drawing**. If you want to keep the result, **save it at once as a picture** (4.4).

## The tool column (drawing screen)

These work on the **current subpart**. Move the arrow up or down and press fire. From top to bottom:

| # | The button shows | Tool |
| --- | --- | --- |
| 1 | a pencil | **Draw** the shape chosen on the menu. |
| 2 | a curved yellow arrow | **Rotate** the subpart, as 2.1 does, about the origin (not about the part's own centre). |
| 3 | four yellow diamonds | **Move** the subpart. |
| 4 | small, middle and large yellow squares | **Zoom** the subpart, about the origin. |
| 5 | a red hand over a dotted square | **Temporary hide**, on or off (the button turns pink). While on, earlier work disappears while you draw and returns when you finish. Nothing is deleted. |
| 6 | a square and `!` | **Fix the subpart.** Green when there is something to fix, red otherwise. The next drawing starts a new subpart. |
| 7 | a dot and `?` | **Choose by point:** pick a point and its subpart becomes current. |
| 8 | a red hand and a line | **Erase a line:** pick one end, fire, pick the other, fire. The points stay. |
| 9 | a square and `?` | **Choose the current subpart:** left/right flashes each in turn, fire. |
| 10 | a cyan line with a dot at each end | **Join two points** with a new line: pick one, then the other. |
| 11 | a green arrow between two dots | **Move point to point:** pick a point, then a second one. The **whole subpart** of the first moves so that the first point lands on the second. Use it to fit pieces together; they stay separate subparts. |
| 12 | `xz` and a curved arrow | **Reset horizontal** for this subpart only: pick three points. |

## Disk and files

The panel shows every question. Type names on the keyboard and end with RETURN. A name can have up to 15 characters,
spaces included. **The name prompts have no delete key.** To back out of a `save:` prompt, press
RETURN without typing anything. Once a save or load has started it cannot be stopped. Files go to drive 8, and
the program disk itself has free space for them. `ok` in the panel means done.

**Saving over a name that exists** brings up `destroy old file (y/n)?`, with `n` as the answer offered. Type `y` and
press RETURN to replace the file, or just RETURN to keep the old one.

### The kinds of file

| Made by | In a directory | What it holds |
| --- | --- | --- |
| Save data, `all` | SEQ, a filled ball before the name (`Qname` in many PC tools) | The whole model: points, lines, subparts. Can be changed after loading. |
| Save data, `subpart` | SEQ, an open circle before the name (`Wname`) | One subpart: its points and lines. |
| Save picture | SEQ, `<` before the name | The drawing screen as a bitmap, about 31 blocks. It can never be changed. |
| Save Koala | PRG, `PIC B name` | A Koala Painter picture (loads at $6000, 10003 bytes), readable by Koala Painter and by converters on other computers. The manual calls it useful to owners of a Koala tablet. |

Type only the name itself when loading, without the symbol.

A subpart loaded from its own file arrives **not yet fixed**: press `!` before you draw, or the new drawing joins it.

**Saving one subpart:** choose 4.1, push right to `subpart`, press fire, choose the flashing subpart with left/right,
press fire, and type the name at `save:` (which shows the open circle).

**Loading:** choose 4.2, pick `all` or `subpart`, and type the name. For a picture use 4.5. If you press RETURN
without a name at `load:`, the program shows the first suitable file on the disk with `f7=load  f1=quit`; RETURN steps
to the next.

### What loading does to the screen

| On the screen now | Load a data file (all) | Load a subpart file | Load a picture |
| --- | --- | --- | --- |
| A data model | replaced | kept; the new part is added. You can load as many as you like and combine them, but only the subparts stay active | kept on screen; if you then move it, you lose the picture |
| Subpart files | replaced | kept; the same file can be loaded again and each copy can be handled | kept, but cannot be combined or changed any more; can be saved as a picture |
| A picture | replaced | replaced | replaced |

A loaded picture brings back no points or lines: the menu still shows `points: 0` if the screen was empty before.

### Directory, and deleting files

5.1 shows one name at a time: `return=continue  f1=quit`. The symbol before a name tells the kind of file.

The program cannot delete files. Leave it and use BASIC, with a `?` for the symbol at the start of the name,
for example `OPEN15,8,15,"S0:?CUBE40 *":CLOSE15`, or overwrite the file by saving under the same name.

## Printing and plotting

Choose 5.2. The panel asks `printer  plotter`.

- **printer**, then `mps-801  mps-802`, then `normal  enlarge` (push right to move the choice, fire to accept). The
  program prints the drawing as dot graphics, to device 4. The MPS-801 normal print is a
  picture about 288 dots wide.
- **plotter**, then `normal  enlarge`. The program sends the model's lines as drawing commands to device 6, in the
  language of the Commodore 1520 plotter.

Have the printer or plotter connected and switched on first. In VICE, enable the serial-bus printer device (4 for
the printer, 6 for the plotter) before you choose the command.

## Settings

There is no settings screen or file. The numbers on the buttons (sides, rotation step, zoom step, perspective, scale)
and the two switches (temporary origin, temporary hide) are set where you use them and start afresh each time the
program is loaded.

## Traps

- **Diagonals mean depth.** A sloppy push changes z without your seeing it, because from the front depth is invisible.
  Read the status line before you press fire, or set some perspective.
- A diagonal on the **menu** throws you to the drawing screen. Push in one direction only.
- A "box" drawn without diagonals is a flat rectangle, and shows it as soon as you turn it.
- Fix each subpart before drawing the next; combining and unfixed drawings cannot be separated.
- After using the `!` tool the arrow stays on it: move up to the pencil before pressing fire again.
- While the cursor is showing, you cannot reach the tools or menu until the object is finished.
- Main-menu rotate, zoom and move change the stored coordinates; perspective and scale do not.
- Hidden-line removal is lost with the next change: save it as a picture.
- A second fire on `sure?` erases without any way back.
- Autofire stops the program working.
- The first control you use, joystick or keyboard, is the only one heard until the next load.
- Keys pressed while the drive is busy are lost: wait for the prompt before typing.
