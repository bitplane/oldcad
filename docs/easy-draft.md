# Using Easy Draft (DOS, 1993)

[![A small stage in frames](pictures/easy-draft.png)](https://youtu.be/wxTufrDfVWg)

Easy Draft is a small flat drawing program for DOS, for decks, framing and house plans. It works in
feet and inches with the mouse, and has 22 commands. Its drawings are files called `DW1`, `DW2` and
so on.

These notes are from using the freeware version. Its manual says 2.6, its title screen 2.8. The
program file is from November 1993. Things that were only read about, and not tried, are marked
*(not tried)*.

There's a [film of drawing a small stage in frames](https://youtu.be/wxTufrDfVWg) in it.

## Getting it

It's `programs/cad109.zip` on the disc "CAD Tools", on
[DiscMaster](https://discmaster.textfiles.com/browse/6432/). The manual says "You may copy and
distribute the Freeware version of this program", and the title screen invites you to post it on
bulletin boards.

The paid version cost $10 by post, and came with more ready-made objects. The freeware refuses to
save an object as a file of its own and to print in high resolution. Everything else works, with no
time limit.

## Starting it

Unzip everything into one folder, go there, and type `EDRAFT`. It needs a mouse and a VGA card.
After the title comes an empty sheet, 40 feet across. Choose New Drawing before you begin, or the
first drawing jumps a foot to the right.

The manual describes questions about the width and the background colour. This version doesn't ask
them. For another width, open one of the samples and then choose New Drawing. The new sheet is as wide
as the sample. FRAMING DEMO is 20 feet wide, and 1ST FLOOR PLAN is 100. Save under a new name right
away, or you'll write over the sample.

## Commands

| Button | What it does |
|---|---|
| Left | marks a point: the start of a line, then its end |
| Right | opens the list of commands, at the top right. Move the mouse up or down until you see the one you want, then click |

**Hold the button for a moment.** Quick clicks get lost.

The top of the screen shows the distance across and down from the last point in feet, inches and
eighths. Below it are the names of the drawing and of the object you're in. PEN ON means that a line
has been started.

In the brown menus, **both buttons choose the marked line, and Escape does nothing**. There's no way
to cancel. If you open one by accident, take something harmless, such as Original Settings or Single
Lines.

## Positions

You can't type a position or a length. Watch the numbers at the top while you move. With 40 feet
across, each dot is 3/4 of an inch. Zoom in for finer steps.

| To | Choose |
|---|---|
| Keep lines level or upright | STRAIGHT |
| Start each line where the last one ended | CONNECTED |
| See the length and angle of a sloping line | DISTANCE |
| Line things up | the dotted lines through the points you clicked. They go at the next redraw |

STRAIGHT, CONNECTED and DISTANCE stay on until you choose them again. Click the first point *before*
you switch on CONNECTED, or the line starts at the last point you marked.

**Lengths on a slope are a little wrong.** A line 4 feet across and 3 feet down is 5 feet long, and
the program says 4 feet 10 3/4 inches. Level and upright ones are right.

## Drawing

| To | Do |
|---|---|
| Line | two clicks |
| Wall or board | WALLS / BOARDS, then a width: 4 1/2, 6 1/2, 1 1/2 or 3 1/2 inches. Lines are double until you choose SINGLE LINES. The second line is on the right as you go |
| Circle | CIRCLE FUNCTIONS, key 1: the centre, then the edge |
| Arc | key 2: the centre, the start, the end. It runs counter-clockwise |
| Marks at the centres of circles | key 3 |
| Text | click twice on the place where it starts, then TEXT: height in inches, angle in degrees, the words, Enter |
| Fill an area | PAINT: a colour, then a point inside. The outline must be closed and of one solid colour |
| Colour | CHANGE COLOR: 1 to 15 are solid, 16 to 30 the same ones dotted |

Text is in capitals, and an angle of 90 runs downwards. Type slowly. There are no dimensions,
hatches, layers or line widths. For a dimension, draw the line and its ticks, then write the size.

## Changing

| To | Do |
|---|---|
| Take back the last line | UNDO LAST STEP |
| Erase | ERASE: two corners. Lines wholly inside go. The manual says that objects stay *(not tried)* |
| Start again | NEW DRAWING. It doesn't ask |

Lines can't be moved or changed. Only objects can.

**Objects** are parts with a name, such as a door. Click the first point, choose OBJECT FUNCTIONS >
START NEW OBJECT, type a name and draw. STOP EDITING CURRENT OBJECT goes back to the drawing. After
that you can move, turn, hide, copy, recolour or remove it. The package has 41 of them, doors, windows
and kitchen and bathroom fittings among them, under DISK FUNCTIONS > LOAD OBJECT. They land where the
program likes, so move them afterwards.

## Seeing

| To | Choose |
|---|---|
| Look closer | ZOOM IN: two corners |
| Look from further away | ZOOM OUT, a step each time |
| Move the view | PAN, then one arrow key |
| Turn the view | ROTATE: the up and down arrows, then Enter |
| Go back to the start | SETTINGS > ORIGINAL SETTINGS |
| See it at a scale for paper | SETTINGS > 1/8 IN. = 1 FT. or 1/4 IN. = 1 FT. |
| Hide the fills | NO PAINT |

## Files

| To | Do |
|---|---|
| Save | DISK FUNCTIONS > SAVE DRAWING. The first time it asks for a name, later whether you want a new one |
| Open | DISK FUNCTIONS > LOAD DRAWING, then the name |
| Print | PRINT > LOW RES. It shows the drawing in one colour. The DOS command `GRAPHICS`, run beforehand, then prints it with Print Screen *(not tried)*. A key goes back |
| Leave | QUIT. It doesn't ask whether to save |

The names are in `DRAW.DAT`, each followed by the number of its `DW` file. There's no export of any
kind.

## Traps

- **The list holds 20 drawings, and the 8 samples count.** From the 21st on, every drawing is saved
  to the same file, `DW`, over the one before, and it isn't in the list. There's no message. Use a
  second copy of the folder.
- **Never take lines out of `DRAW.DAT`.** The number of a new file is the length of the list plus
  one, so the next save can land on a drawing you still have. That happened to us.
- **Don't delete or empty `DRAW.DAT` either.** The program stops with an error when you save, and
  the drawing is lost.
- Help reads the manual, `EDRAFT.DOC`. Without that file it stops the program, and the drawing is
  gone.
- With PEN ON, TEXT and ERASE do nothing. Click once more first.
- After PAINT the pen is on and the colour has changed. Click once on the same place, and choose your
  colour again.
- **Paint only in the first drawing after starting the program.** After another drawing, a fill can
  vanish and push everything after it out of place, in the file too.
- **Drawings creep.** Each menu redraws the picture and rounds every step to whole dots, and new
  lines are measured from there. After 30 lines ours was 16 dots out on the screen. Moves on a slope
  cause it, also with the pen off. Go from line to line only level or upright, and it hardly moves.
- COPY OBJECT also copies lines of the main drawing that you drew after the object. Copy first, then
  go on.
- On our 20-foot sheet, copies landed two dots left of the click. Click two dots further right, and
  they fit side by side.
- The first line of an object is never a wall or board. It loses its second edge at the next redraw.
  Click twice in the same place first, so that this line is only a dot.
- Zooming in on an empty sheet put our drawing far to the right and down. Draw something first.
- Turned objects grow by up to 2 %.
- Circles in dotted colours come out solid and white.

## What it's good at

A quick framing or deck plan: walls and boards at real widths, joists, a beam, two sizes, all in
three minutes. The samples show that whole floor plans can be done. It's poor at anything that has to
be exact, at sloping parts, and at drawings that need changing later.
