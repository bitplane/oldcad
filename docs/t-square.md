# Using T-Square 2.3 SS (DOS, 1990)

[![A belt drive for a saw](pictures/t-square.png)](https://youtu.be/bOV2iTuy2Nc)

T-Square is a drafting program for MS-DOS from HIT Systems in England. It was first sold in 1984,
with two screens. Its own notes say that supermarkets planned their shops with it. The version here
needs one screen and draws flat only. Its drawings are `.DRW` files with a number for a name, and
its symbols are `.SEG` files.

These notes are from using the shareware version 2.3 SS, of December 1990, in DOSBox-X. Things that
were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a belt drive for a saw](https://youtu.be/bOV2iTuy2Nc) in it.

## Getting it

The shareware version is on the [Libris Britannia CD-ROM](https://discmaster.textfiles.com/browse/10594/LibrisBritannia.cdr/graphics/cad_draw),
as `2562a.zip` to `2562d.zip`, one for each disc.

The discs may be copied and passed on. Registering cost £25, for a printed manual and help by
phone. The full version cost £99 and needs a dongle, a plug that unlocks it. Without one:

- a drawing has room for 3445 lines instead of 6945
- a notice comes up at the start and about every ten minutes. Any key puts it away
- there's no trimming, dragging, thick lines, area sums, fonts of your own or stored windows
- symbols can't be kept in memory or put into lines

Saving, DXF and HPGL work. It needs a mouse, and CGA, EGA or VGA. We only tried VGA.

## Starting it

1. Put the files of each zip on a disc of its own. With the first in A:, type `A:INSTALL` on the
   hard drive. In DOSBox-X, mount the drive with `-freesize 20`, or the installer finds no room.
2. Type `TSQUARE`. The user number is 1 and the password is TSQUARE.
3. Press a key for the notice.
4. FILE > Change Dir makes a folder for your own drawings. It asks for a user and a project.

The bar at the top has three pages of menus. Click MORE for the next one. The last line on the
screen says what the program is waiting for. Right click a menu item to read its help, and press
End to close it.

## Commands

1. Set the pen, sizes and so on with the Options item in the same menu. Return keeps a value.
2. Click the command.
3. Give the points it asks for. Then it starts again.
4. Right click to leave it.

To zoom or change something while a command waits, move the cross off the top of the screen. The
menu comes down, and the command goes on afterwards.

There's no undo. F6 takes back the last line while drawing lines.

## Positions

The top line shows where the cross is (Xd, Yd), and how far from the last point (Xr, Yr, L, A).

| To give | Do |
|---|---|
| Any place | click |
| A place on the sheet | X, the number, Return, Y, the number, Return, then D to set the point |
| A distance from the last point | the same with a + or - before the number. So a minus number never means a place left of or below the origin |
| Length and angle | L and the length, A and the angle, then D. 0 is right and 90 is up |
| The place where the cross is | D, or a click |
| One step | an arrow key |
| Where two objects cross | NODES > Node Lin-Lin or the others, then F4 until it says snap to nodes |

F4 changes between steps, nodes and the grid. C sets the step. F1, F2 and F3 set the line type, pen
and level without leaving the command.

## Drawing

| To | Command |
|---|---|
| Separate or joined-up lines | LINES > 2 points. Right click starts another line |
| Rectangle | LINES > Rectangle: two corners |
| Line that touches circles | LINES > Tan to 1 Arc, Tan to 2 Arc: click each circle near the place |
| Parallel lines | LINES > Parallel: click the line. A copy appears on each side. F8 keeps them, F9 deletes them, F7 changes the gap *(not tried)*. Then click the next line, or press F10 to leave. The gap is in Options |
| Curve | LINES > CURVE: points, then right click |
| Circle | CIRCLES > Circle: centre, a point on it |
| Part of a circle | CIRCLES > Part Circ: centre, start, end. Anticlockwise |
| Arc | ARCS > Arcs: both ends, then a point between |
| Text | TEXT > Input: the words, then where they start |
| Text from a file | TEXT > Import: the place, then the file name |
| Note with an arrow | TEXT > Label: where the arrow points, where the words go, the words |
| Number in a ring | TEXT > Balloon, in the same way |
| Dimension | DIMS > Line Dims: two points, then a place for the figure |
| Many from one line | DIMS > Datum Dims: the line, then an end and a height for each |
| Many in a row | DIMS > Chain Dims: the points, and one height |
| Hatching | AREAS > Hatch Area: click a line of the outline, or press F8 first and click a circle. F9 and a click for each hole in it, then F8 |

Text > Import keeps accented letters in the drawing, but the screen shows only a small block for them.

There are 8 pens, 8 line types and 3 fonts. Dimensions have 9 kinds of arrow, and 0 draws none.

**A dimension's direction** depends on the third point. Put it straight above or below the second
point for a level dimension, and straight to the side for an upright one. In between, it slants.

**Symbols** are parts to use again. To make one, draw it, choose SYM's > Save, click two
corners round it, and give its origin. Answer N when it asks about snapping points, unless you want
them. Then type a name of up to four characters. To use one, set its scale and angle in
SYM's > Options, choose Draw, type the name, and click each place. A symbol can hold others.

## Changing

| To | Do |
|---|---|
| Move a line's end | LINES > Move a Line |
| Shift a line | LINES > Shift a Line: the line, from, to |
| Cut a line in half or in parts | LINES > Bisect, Disect |
| Round a corner | ARCS > Lin to Lin: both lines, then T to cut them, B to break them or L to leave them |
| Join circles with an arc | ARCS > Lin to Arc, Arc to Arc. F9 sets the radius |
| Move, copy, delete an area | BOX_EDIT > Box Move, Box Copy, Box Erase: two corners round it, from, to |
| Turn, scale | set BOX_EDIT > Options, then move or copy |
| Flip | the same, with a scale of -1 |
| Copies in a row | set BOX_EDIT > Lin Repeat, then Box Copy |
| Copies round a centre | set BOX_EDIT > Rad Repeat, then Box Copy |
| Change pen, type or level | set Options, choose Change in the same menu, then click the object |
| The same for an area | BOX_CHANGE > Set Options, then Change |
| Break up a symbol | SYM's > Explode |
| Delete | Erase in the menu for that kind of object |

BOX_EDIT keeps its settings. Put the scale back to 1 and the repeats to 0 afterwards.

## Levels and views

There are 15 levels, which are its layers. They have numbers but no names. Each kind of object has
its own level in its Options.

| To | Do |
|---|---|
| Switch levels on or off | LEVELS > Set Levels, click ON or OFF. The drawing's file doesn't keep this |
| Erase everything on a level | LEVELS > Clear Any |
| Zoom to a place | DISPLAY > Window 1:N, click two corners |
| See everything drawn | DISPLAY > Window All |
| See the whole sheet | DISPLAY > Sheet View |
| Draw the screen again | DISPLAY > Redraw Sheet |
| Set the sheet, A0 to A4 | OPTIONS > Sheet Size |
| Set the scale | OPTIONS > Ruler Scale, 50 for 1:50. Then type real sizes |
| Move the origin | OPTIONS > Datum Origin |

Text height, hatch spacing and dimension text are always mm on the paper.

## Files

| To | Do |
|---|---|
| Save | FILE > Save Drawing. It asks for a title and a reference |
| Open | FILE > Get Drawing, click the title in the list |
| Write a DXF | OUTPUT > Make DXF |
| Write HPGL for a plotter | OUTPUT > Make HPGL |
| Read a DXF | FILE > Get DXF. Type the whole path, and 1 for the scale |
| Print | PRINT. It gave an error in DOSBox-X |
| Plot | OUTPUT > Plot Drawing *(not tried with a plotter)* |

The DXF has only lines, circles, arcs and text. Its layers are the line types. Pens, levels and
the scale are lost, and symbols, hatching and dimensions become lines. HPGL keeps the pens.

A `.DRW` file has no title in it. The titles are in `DIRECT.DAT` in the same folder, so keep them
together. Symbols are only named in a drawing, so keep the `.SEG` files too.

## Traps

- Menus share the pen and line type. A pen set for dimensions is also the pen of the next line.
- SYM's > Options starts with a scale of 15 by 10. Set both to 1.
- LEVELS > Reset ALL also resets the other settings and the drawing folder.
- Set the scale of the drawing first. It changes the symbol scale and the parallel gap.
- Set the cursor step to 0.25 or so. With a big step, or with snap to grid, slow movements of the
  mouse are lost.
- A circle that a tangent touches is cut into arcs, and a curve is made of short lines.
- Erasing leaves gaps and marks on the screen. Redraw Sheet clears them.
- Reading a DXF moves everything 30 mm right and up, and puts it all in pen 1.
- The arrows of dimensions can change colour when the drawing is opened again.
- If a dimension reads 0.00, its third point was in the wrong direction.
- Dimension text of 5 mm is hard to read on a whole A3 sheet. Zoom in, or make it bigger.
- Leave with FILE > QUIT to DOS. Otherwise it complains at the next start, though nothing was lost.

## What it's good at

Dimensioned drawings of parts, and layouts made of symbols. The prompts are clear, positions are
quick to type, and tangents, fillets, repeats and hatching all work well. The labels with arrows
look good. It has no undo, ellipses or 3D, no dimensions for angles or radii, and in the shareware
version no way to trim a line. The space is enough for most drawings on one sheet.
