# Using DANCAD3D 2.5G (DOS, 1991)

[![A field gate on a slope](pictures/dancad3d.png)](https://youtu.be/C0xJafnhpQM)

DANCAD3D is a 3D drawing and animation program for MS-DOS. It draws wire shapes: everything is
straight lines in space, and nothing hides what is behind it. It can turn, move and copy the parts
of a drawing, show it in perspective, print and plot it, and play a series of pictures as an
animation. A macro language can do all of it too. Its drawings are `.3D`, `.3DE`, `.2D` and `.ASC`
files.

These notes are from using version 2.5G, for release in February 1991, in DOSBox-X. Things that were
only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a field gate on a slope](https://youtu.be/C0xJafnhpQM) in it.

## Getting it

It's `dancad.zip`, 737,507 bytes, on
[Shareware Universe: The Gold Collection](https://discmaster.textfiles.com/browse/16624/Shareware%20Universe%20The%20Gold%20Collection.iso/graphics/dancad/dancad.zip).
The manual, 90 pages, is in it as `DANCAD3D.DOC`.

The start screen says "You may share DANCAD3D.COM, Please write for permission to sell it." There's
no limit and no key. A larger outfit was sold, with more fonts, symbols and a printed manual, and
that isn't to be copied. DANCAM and DANPLOT, in the same archive, drive motors of milling machines
and plotters *(not tried)*. DANPLOT asks people to write before they copy it.

## Installing and starting

1. Unpack it onto a floppy disk, or into a folder that's drive A:.
2. Type `A:`, then `INSTALL A C`. It makes `C:\DC25` with the folders `2D`, `3D`, `ASCII`, `PIX`,
   `MAC`, `ALIAS`, `FONTS` and `DRIVERS`.
3. Type `C:`, `CD \DC25` and `DANCAD3D`. Press Return at the start screens.

It comes set to EGA, 640 by 350. CGA and Hercules are there too *(not tried)*.

## How commands work

Every command is a letter. The menus show it at the start of the word, or in brackets. Return takes
the highlighted one. Escape goes back.

- At a question, Return keeps the value that's shown. Typing goes on behind it, so press **Escape
  first to clear it**, above all for file names.
- "Press [Return], put cursor ..., press [Escape]" means just that: Return, move, Escape.
- Escape in the Draw Menu doesn't leave it, but starts Draw lines. Q leaves.
- It remembers the last answers, even after a restart: the turns, the scale and the shift of
  Preview, the letter size, and so on.

## Positions

x goes right, **y goes down**, and z comes towards you. A height above the ground is a minus number.

| To | Do |
|---|---|
| Move the cursor | the arrow keys for x and y, Home and PgDn for z, or the mouse |
| Set the step | M, then a number |
| Go to a place | G, then x, y and z |
| Keep a place, and go back to it | R, J *(not tried)* |
| Measure from here | D *(not tried)* |
| Zoom | S and a scale, or + and -. Then press `*` to draw the picture again, or the zoom is lost |

A scale of 240 is an inch to the inch. For a gate in feet, 36 fits. The picture is centred on the
cursor when it's drawn again.

V chooses the view: Front, Side (from the right), Top, Drop, Oblique or Isometric. Drawing works in
all of them.

## Drawing

These are in Draw, from the main menu.

| To | Do |
|---|---|
| Draw lines | D. Go to the start, press Del. Go to the next point, press Ins. More points and Ins go on from there. With a mouse, the right button starts and the left one draws |
| Begin a new part | B in Draw lines. The program calls a part an element |
| Take back a line | U *(not tried)* |
| Polygon, circle, arc | 2, P. Sides for the whole circle, sides to draw, radius. 24 sides look round. 24 and 5 make an arc |
| Rectangle | 2, R. Choose the side it faces, then two corners |
| Box | 3, C. Two opposite corners |
| Thicken an outline | 3, T |
| Turn a profile into a round shape | 3, L. Draw it to the right of x 0. It goes round the y axis |
| Slope a shape | 3, S |
| Smooth a rough line | 3, F. Two rounds make four lines from each |
| Letters | C, L. Return, place, Escape, then the words, size, turn and slant |
| Dimension | C, D. Two points, then the axis. It writes the distance between two arrows |
| Colour, width, dashes | L, L, then N for the next lines. L, D and W are for lines that are there *(not tried)* |

A curve isn't kept as a curve. It's short lines, and so are letters.

## Changing

A drawing can have 255 elements, and most commands ask for the number of one. 0 means all. Find
picks one with the cursor *(not tried)*.

| To | Do |
|---|---|
| Set the point that an element turns about | E, S |
| Move, copy, turn, scale, flip | E, then O, C, R, M or F |
| Turn it on the screen | O, R. Give the steps in degrees, then press + and - |
| Drag it | E, D *(not tried)* |
| Erase or join elements | E, E and E, J |
| Pull a corner | L, P. All lines that end there come along |
| Delete a line | L, D, and both of its ends |
| Keep what's in a box, or cut a hole | 2, W and 2, H. Both make a new element and ask whether to erase the old one |
| Place a part from a file | F, L, then the place and the file |
| Hide elements | U. Del takes one off the list, Ins puts it back. There are no layers |
| Show a grid | S, G |

## Looking at it

Preview, in the main menu, shows the drawing turned, in perspective and in colour. It asks for the
turns about x, y and z, the distance, the scale and a shift. Then + and - turn it by steps, so
the drawing seems to turn.

- A minus turn about x looks from above. -25 and -35 make a good start.
- 1E18 is no perspective. A distance of a few times the size of the drawing gives a strong one.
- Colour 1 is a dark blue, hard to see on black. 9 to 15 are bright: 10 green, 12 red, 14 yellow,
  15 white. Colour 0 doesn't show at all.
- The Space bar opens its menu.

## Animation

**Turning the whole drawing.** In Preview, press Space and A. Give a name such as `PIX\TURN`, the
number of frames, and 1 for the first one. Choose black and white before: from a picture in colour,
the frames lose some colours, such as green and red.

**Moving a part.** This needs a macro. This one opens a gate, element 4, about its hinge:

```
NAME 1 = PIX\GATE 0
LET |COUNT = 0
:LOOP_1
INITIALIZE
LOAD ELEMENTS 3D\GATE1.3DE
LET |A = [ |COUNT * 10 ]
# 4 ROTATE C 0 |A 0
GRAPHMODE B&W
# 0 DISPLAY -25 -35 0 1E18 45 1 -4 2
SAVE PIXEL NAME 1 NEXT
LET |COUNT = [ |COUNT + 1 ]
LOOP :LOOP_1 9
GRAPH B&W
ANIMATE PIX\GATE 100
TEXTMODE
```

Files, Animate plays the frames. B goes back and forth, P stops, N goes to a frame. To leave, press
Return and then Q.

## Macros

The easiest way to learn them is to let the program write one. Press A, N in the Draw Menu and give a
name such as `MAC\GATE.MAC`. All that you draw from then on is written there, and Run, in the main
menu, draws it again. Write is the editor for them. `DANCAD3D MAC\GATE.MAC` runs one from DOS.

`APPEND 0 0 0  2 0 0  1 1 0 0` draws a line: start, end, colour, width, end shape and style.

## Files

Save and Load are under Files in the main menu.

| Kind | For |
|---|---|
| Elements | a drawing that you go on with. It keeps the elements apart and their centres. Use five letters at most: the program adds numbers and `SET` |
| 3D-Quick | one part, or the whole drawing as one element |
| ASCII | text, for other programs |
| 2D-Real | the drawing flattened, as Preview shows it. At a scale of 240 it comes back 240 times as large |
| Real-3D | older versions of the program |
| Pixel | the picture on the screen |

B, Back up, in the Draw Menu saves the elements without leaving the drawing. Press Escape to clear the
name, and give all of it, with folder and ending: `3D\GATE.3DE`. Just `GATE` makes files without an
ending in `C:\DC25`. If the files are there already, it asks. Escape at that question means that
**nothing is saved**.

### Printing, plotting and DXF

Hardcopy, Plot asks for a driver from `DRIVERS`. Two of them go to a file at once: `DXF.PLT` writes
`OUTPUT.DXF`, and `BASIC.PLT` writes `PLOTTER.BAS`. For HP-GL (`HPGL.PLT`), PostScript
(`ADOBE_PS.LZR`) and the LaserJet (`HPLJPLUS.JET`, under Jet), change the port to a file name first,
with Install in the same menu.

After the driver, it asks for the element, then for the same values as Preview, and shows the picture. **The Space bar starts
the plot.** Return goes back, and no file is written.

- The DXF is flat, in 1/240 inch, all on one layer and without colours.
- Lines beyond the edge of its sheet are cut off, without a warning. The sheet is 1920 units wide.
  Our gate, with 22 feet of ground, lost its ends at a scale of 120. At 60 all of it was there.
- Every plot replaces the last file.
- Dashes and thick lines are plotted as very many short ones. Eleven lines, some of them thick and
  dotted, made a DXF of 2 MB.

## Traps

- **A line of the style Combo with a spacing of 0 stops the program for good** as soon as it's
  drawn. Give a spacing of 1 or more. A dotted line with a spacing of 0 (style 1 in a macro) is no
  better: it shows one dot and never finishes.
- The standard font, `DANCAD3D.FON`, has no accented letters: Å, é, ñ and ü draw nothing.
- In a macro, `# 1 WINDOW_ELEMENT 240 x1 y1 z1 x2 y2 z2` keeps the old element and adds the part
  inside as a new one. There's no such command for a hole: with `HOLE_ELEMENT` a macro ended with
  the program back at DOS.
- After loading a drawing, the drawing editor may open with a list of element numbers. Numbers
  without an arrow aren't shown. Press C, I and Return to show them all.
- Write empties the drawing. Choose Save when it asks, and the drawing comes back.
- A key pressed while it draws stops the drawing, and a menu asks whether to stop, go on or show
  fewer lines.
- Animate starts counting frames where the last set ended. Type 1, or it won't find the first one.
- A few things that the program records don't run again. A negative colour is written as 250
  instead of -6, which the program then refuses. A dot printout of 11 strips is refused too. 10 work.
- A dot printout to a file keeps only one strip of an inch.
- Slanted, thick and dotted lines draw slowly.

## What it's good at

- Things that turn or swing: a gate, a crane, a crank. One element, one centre, and + turns it.
- Exact places in space, and the same drawing from six sides at a key press.
- Repeating something by macro.

It's poor at anything that needs hidden lines, filled shapes, true curves or many dimensions.
