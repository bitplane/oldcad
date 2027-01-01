# Using CadStd Lite 3.6.4 (Windows, 2005)

[![A bicycle](pictures/cadstd-lite.png)](https://youtu.be/dpI_GclaTEE)

CadStd Lite is the free edition of CadStd, a small CAD program for Windows that draws flat plans on
a sheet of paper. Its copyright goes back to 1985, and its maker still gives it away. Its drawings
are `.cad` files.

These notes are from using version 3.7.9, from 2023, and drawing a bicycle in 3.6.4, from 2005. Things that were only read about, and
not tried, are marked *(not tried)*.

There's a [film of drawing a bicycle](https://youtu.be/dpI_GclaTEE) in it.

## Getting it

- The newest version is on the maker's site, [cadstd.com](http://www.cadstd.com).
- An older one, 3.6.4 from 2005, is on a
  [magazine CD-ROM](https://discmaster.textfiles.com/browse/38854) as `cslte364.exe`. It has 8
  layers instead of 16, exports only DXF and HPGL, and can't open drawings from the new one. The
  new one opens its drawings.

The maker allows free use of the unmodified program, with no key and no time limit. In 3.7.9,
commercial use is limited to 30 days from when it's first installed. The licence of 3.6.4 has no
such limit. CadStd Pro costs money and has more tools.

Some tools are only in Pro, and Lite shows them in grey: trim, fillet, chamfer, offset, gap,
intercept, project, replace text, and dimensions for angles and radii.

## Starting it

Run the installer, then CadStd from the Start menu. It also runs in Wine, but the help pages
didn't open there.

A Startup Wizard asks what to make:

- **Blank Drawing** uses the paper, units and grid that were saved last.
- **Drawing Scale Expert** asks for the units, the paper and the size of the real thing, then
  picks a scale.
- **Gedcom Import Helper** makes a family tree from a family history file *(not tried)*.

The sheet is the dashed line on the black background, and the arrows show 0,0. The icons on
the right do what the menus do. The line of words below the drawing says what the program is
waiting for, like "Circle : Radius?".

## Commands

1. Pick a tool, from a menu, an icon, or with Alt and letters. Alt+D then L is a line.
2. Give the points that it asks for.
3. Right click to finish.

- With lines, polylines, curves and arrows, the first right click ends the row of points, and
  the next one puts the tool away.
- A right click with no tool in hand picks up the last tool again.
- Escape cancels. Alt+U undoes and Alt+R brings back, up to four steps.
- Most changes ask you to select objects first. Click each one, then right click to go on.
- Drag a box to the right to select what's inside. Drag to the left to unselect it.

## Positions

| To give | Do |
|---|---|
| Any place | click. It jumps to the grid if Snap is on Grid |
| A place on the sheet | tick Abs, then type X, Enter, Y, Enter in the boxes below the drawing |
| Distance from the last point | the same without the tick |
| Length and direction | type in the Dist and Ang boxes, Enter after each. 0 is right and 90 is up |
| Where two objects cross | the first snap button, then click both |
| The centre, end or middle of an object | the third, fourth or fifth snap button, then click near it |
| Touching a circle, or square to a line | the sixth or seventh snap button, then click it. Only for a line's second point |
| A line that touches two circles | start a line, press the second snap button, then click both circles |

The snap buttons are at the right end of the row above the drawing. Each one works once.

## Drawing

| To | Tool in the Draw menu |
|---|---|
| Separate lines, joined-up line | Line (Alt+D, L), Poly Line (P) |
| Rectangle | Rectangle (R): two corners |
| Circle | Circle (C): centre, a point on the edge |
| Arc | 1: centre, start, end. 2: start, end, middle. 3: start, middle, end |
| Ellipse | Ellipse (E): centre, one radius, the other radius |
| Smooth curve | B-Spline (B). It starts and ends at the outer points, and the others pull it |
| Arrow for a label | Arrow (A): the head first, then the corners |
| Text | Text (T): words and size, then place and angle |
| Dimension | Dimension (D), then H, V or D: two points, then a place for the figure |
| Another drawing | Include File (I): file, place, angle |

The line type is at the top left. There are thick, thin, hidden and center lines, six more
patterns, and one with a width of your own. Thick and thin look the same until you zoom in.

Text has five sizes. They, the slant and the look of dimensions are in the Settings menu.
Slant and dimensions go for the whole drawing.

There's no hatching, no solid shapes and no library of symbols. Instead, save a part as a
drawing, and put it down with Include File as many times as you like.

## Changing

| To | Tool in the Edit menu |
|---|---|
| Copy or move | Copy, Move: objects, right click, from, to |
| Turn | Rotate: objects, right click, centre, angle |
| Flip | Mirror X for left and right, Mirror Y for top and bottom. It asks whether to keep a copy |
| Scale | Scale: number, objects, right click, the point that stays |
| Copy round a centre | Array 1 (Polar): number of extra copies, angle between them, objects, right click, centre |
| Copy in rows | Array 2 (Rect): columns and rows, objects, right click, two corners that give the spacing |
| Move one corner, or change a circle's size | Change > Entity: the object, its corner, the new place |
| Stretch | Select > Vertex Win, a box round some corners, then Move |
| Change words, text size, line type or layer | Change > Text, Text Type, Line Type, Layer |
| Turn curves, dashes and dimensions into plain lines | Simplify |
| Make one line of two that meet | Join Lines |
| Delete | Delete: objects, right click |

## Layers and views

There are 16 layers, and each has its own colour that can't be changed. Click a colour square
to draw on that layer. Right click one to hide or show its layer.

| To | Do |
|---|---|
| See the whole sheet | Home |
| Zoom in or out | the mouse wheel, or Page Up and Page Down |
| White background, or no icons | Settings > Display |
| Zoom to a place | Window > Zoom Window, two corners |
| Measure | Window > Query Element, then click. It gives places, lengths and the total |
| Set the sheet, units and scale | Settings > Paper. Always draw in real sizes |

## Files

| To | Do |
|---|---|
| Save or open | File > Save, File > Open |
| Keep the paper, units and grid for next time | File > Save Settings |
| Save as DXF, HPGL or DAE | File > Export |
| Save as PDF, PostScript or SVG | the same. In Lite these have a line of small grey text at the bottom |
| Read a DXF | File > Import, or File > Open |
| Print | File > Print *(not tried)* |

DXF loses some things. Dimensions and arrows come back as lines and words, and smooth curves
and ellipses as short lines. The Simplify tick in the export window also breaks up the words, so
take it off to keep them. In 3.6.4, circles and arcs lose their width and words shrink to dashes.

DAE is meant for 3D programs, but the drawing in it is flat, and has no layers or words.

## Traps

- Objects stay selected after a change, and the next tool changes them too. Use
  Unselect > All first.
- The two Array windows keep the last numbers. Double-click in a box before typing a new one, and
  click OK, as Enter doesn't press it.
- The first click on a colour square is sometimes lost. The number above the drawing shows which
  layer is really in use.
- New keeps the last layer, line type and hidden layers.
- Opening a DXF gives it the name of a `.cad` file, so Save can write over the real drawing. Use
  Save As.
- A drawing remembers what was selected when it was saved.
- Zoom Window goes on until a right click. Without one, the next clicks zoom again.
- The snap buttons stay grey until the pointer has been over the drawing.
- A right click between two lines that touch circles keeps them apart. Without it they're joined.
- With an arc from its centre, the end click sets the size, and the start click only the angle.
- In Settings > Paper, fill in both sides of the scale. An empty one gives a very wrong scale.
- The layer in use can't be hidden. Change to another one first.
- Undo is grey after saving.
- Exporting marks the drawing as changed, so the program asks about saving it again.
- In 3.7.9, a DXF exported while objects are selected can be an empty file, with no message. Use
  Unselect > All first, and look at the file's size.
- Text with a typed angle can stay out of sight until the next zoom.
- An ellipse is really a polyline with many corners, so its size can't be changed later like a
  circle's.

In 3.6.4, Alt+F then E leaves the program. Export is Alt+F then X. Picking the B-Spline tool there
also changes the line type to User Defined Width and puts the cursor in the width box.

## What it's good at

Dimensioned drawings of simple things: plates, brackets, furniture, room plans, gardens and
signs. It's quick to learn, as the prompt line always says what comes next. Copying round a
centre, mirroring, stretching, and lines that touch circles all work well. Without trimming
or rounded corners, shapes that join lines to arcs take planning. It's no use for shading or
anything solid.
