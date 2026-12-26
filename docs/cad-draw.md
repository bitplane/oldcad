# Using CAD/DRAW 1.11a (Windows 3.1, 1993)

[![A dripping faucet, cut open](pictures/cad-draw.png)](https://youtu.be/NH4j5HUI-KE)

CAD/DRAW is a drawing program for Windows 3.1 by TommySoftware in Berlin. It works to exact
millimetres like a CAD program, and it fills shapes with colour like a picture program. Its drawings
are `.mpg` files, which have nothing to do with video.

These notes are from using the English shareware version 1.11a, of October 1993. Things that were
only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a dripping faucet, cut open to find the washer](https://youtu.be/NH4j5HUI-KE) in it.

## Getting it

The four parts of the package are on
[DiscMaster](https://discmaster.textfiles.com/browse/2695/SOFM_Apr1995.bin/pc/sri/windows/grfxpub/caddraw),
from a shareware CD of April 1995. Start `tscd_a.exe`.

It's shareware. You may test it for 30 days, and then you have to register or erase it. The price
was $49.95 in the USA. The installer asks for your country, and the program may only be used there.
You may pass the whole unchanged package on. The test version saves, and
its title bar says "UNREGISTERED VERSION". It comes with only one converter.

It shows the terms at every start, without a count of the days that are left.

It also runs in Wine, on 64-bit Linux. There it often hung in the windows for files, until we
gave Wine's `winevdm.exe` a bigger stack.

## Starting it

Start `TSCADRAW.EXE` and press OK. A drawing's name after it opens that drawing. You get an empty
A4 sheet with a dashed edge, rulers, and three lines of status at the top. They show the command and
which point it wants next, the layer, the line, the fill, and where the pointer is.

## Commands

Choose a command from the 11 menus, or right-click for a window with 125 small pictures in five
pages. A right-click inside it closes it again. Every command stays on until you choose another, so
three circles need the menu once.

| To | Do |
|---|---|
| Take back the last point | Esc |
| End a line of many points | right-click, then Yes |
| Take back a command, or repeat it | Alt+Backspace, Ctrl+Backspace |
| Redraw | Space |
| Get help on everything | the Help menu. Menus has a page for every command |

The fields in the status lines are buttons too. Click the layer, the line width, the units, the
mode or the grid to change them.

## Positions

Zero is at the top left corner of the sheet, and y goes **down below zero**. The middle of an A4
sheet is 105,-148.5.

| To | Do |
|---|---|
| Land on the grid | it's on, at 1 mm. View > Adjust grid changes it. It can also be isometric |
| Type a position | F8, then x and y. Choose Absolute, Relative or Polar |
| Type a radius or an angle | F8 at that point of the command. The window opens for it |
| Land on a corner of a shape | F6 *(not tried)* |
| Keep x or y | F2, F3 *(not tried)* |
| Move zero | View > Set origin |

F8 only works while the pointer is over the drawing.

## Scale and units

View > Scale takes any scale. At 1:50 you type real sizes, and the rulers and dimensions show them.
Line widths, text and hatching stay in millimetres on the paper. Changing the scale brings up a
warning about the grid. Choose Edit and give it a step that suits the new sizes.

View > Sheet format has A and US sizes, or your own. View > Units has 13 units.

**Tick MPI when you save, and again when you load.** The drawing file has no layer names or colours,
no sheet size and no units, and the program ignores the scale and the origin in it. They're in a second
file, `.mpi`. Without it, after the program has been started again, a drawing at 1:50 opens at 1:1, and a dimension of 4609.77 turns into 92.2.

## Drawing

| Menu | Shapes |
|---|---|
| Draw | line, polyline, triangle, quadrangle, rectangle, trapezium, parallelogram, regular polygon, circle, arc, sector, ring, ellipse in all the same kinds, parabola, zigzag, chain of arcs, Bézier chain, spline |
| Design | outline, freehand line, text |
| Construction | marks, crossing points, upright and parallel lines, tangents, circles in and round a triangle |

An **outline** is the best tool for a filled shape. It's made of straight lines and Bézier curves,
and it can have holes. Click the first point, choose Polyline or Bézier chain, and click on. A
right-click asks what comes next: another kind of line, a new contour for a hole, or Accept. A
contour in a contour is a hole, and one inside that is filled again.

A polyline can't be filled, so use an outline.

### Colours, fills and lines

Click the word after "Mode". Everything you draw from then on gets these settings.

- Choose Both for a filled shape with an edge.
- **A solid fill has the background colour.** The foreground colour is for the lines of a pattern.
- Colours are red, green and blue **from 0 to 100**, not to 255. There are also ready ones by name.
- There are six patterns. With Transparent, what's behind shows between their lines.
- Lines have 11 styles and any width. The screen shows them all thin until you choose Line width:
  Original in View > Display modes.

Later shapes cover earlier ones. Shape > Foreground and Background change that.

### Text

Design > Line editor places one line, with a height, an angle, slanted or narrow. Text editor
places several in a frame *(only opened)*. The letters become lines at once, so text can't be edited later.
Undo it and place it again.

### Hatching

Select the shapes, then Special > Hatch objects. Parameters sets the distance and angle of one or
two sets of lines.

To leave a hole, there are **two kinds of selection**, the buttons PS and SS at the left. Select the
shape with PS and the hole with SS, then choose Difference. Intersection hatches where they overlap.
Hatching doesn't follow when you change the shape. The box gives the
distance in the drawing's own millimetres: the standard 2 mm on the paper shows as 1 at a scale of 2:1.

### Dimensions

Special > Dimension has distance, radius, diameter, angle and length of an arc. Click what to
measure, then the place for the line and the one for the number. Additional texts adds words or
tolerances to a selected one. A dimension that's scaled with the drawing gets the right new number, but
it isn't tied to a shape, so move both.

## Changing

Choose Selection > Select object and click a shape, anywhere inside the frame that would just hold it.
Where frames overlap you can get the wrong one, so click where the shape is by itself. Click others to add them. Area
and Conditional select more at once, for example all triangles, or all of one colour.

| To | Command |
|---|---|
| Move, copy | Shape menu |
| Delete | Shape > Delete, or Del *(not tried)* |
| Turn, mirror, scale, shear | Shape menu |
| Do any of these with a copy | press F7 first, and again afterwards |
| Change colour, line or layer | Shape > Object info |
| Copy round a centre, along a line, in rows | Construction > Multiple copy. Six segments make seven copies, with one at each end |
| Round or bevel a corner, trim a line | Construction. Two single lines, so use Resolve on a rectangle first |
| Pull a corner | Selection > Move point |
| Keep things together | Selection > Build group. There are no groups in groups |

Rounding, trimming and tangents have several answers, and show them all. **Backspace goes to the
next one, Return picks it, and a click on the sheet does it.**

Circles stay round when you stretch or shear them. Draw an ellipse if it has to change.

## Layers and symbols

There are 256 layers. Click the number in the status line to choose one, name it, hide it, give
it one colour or freeze it *(freezing not tried)*. The buttons 1 to 12 at the left change sets of drawing settings *(not tried)*.

Symbols are in libraries. Library > Read symbol makes one from the selected shapes, and Insert
symbol places it, with a size in percent and an angle. What it places are plain copies. Two fonts and a
library of symbols come with the program.

## Files

| To | Do |
|---|---|
| Save, open | File menu. Names have up to 8 letters, and one click on a folder opens it |
| Save only the selected shapes | File > Save objects as |
| Put another drawing into this one | File > Merge |
| Bring in a DXF | File > Convert drawing. In Wine it couldn't open the file |
| Print | File > Print drawing *(not tried, we had no printer)* |

It saves no other format. The package has no converter to DXF.

## Traps

- An empty drawing can't be saved.
- Space also presses the marked button of an open window. Close the window before you redraw.
- Two shapes hatched together get one hatch. Hatch them one at a time if one of them is to move.
- White gaps stay behind when a selection goes away. Press Space.
- After mirroring with F7, only the new copy is selected.
- With "No font", text places nothing and dimensions show a crossed box.
- Your settings aren't saved with the drawing. Edit > Settings keeps them *(not tried)*.

## What it's good at

Flat things in exact shapes and real colours: signs, tiles, sections through machine parts, cutting
plans and diagrams. Outlines with holes, stacking and hatching in colour are its strong side. It's weak
at text, and at anything that has to change a lot after it's drawn, since hatching, symbols and
letters all turn into loose lines.
