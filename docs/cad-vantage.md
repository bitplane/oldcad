# Using CAD Vantage 1.00 (Windows, 1992)

[![A pocket compass](pictures/cad-vantage.png)](https://youtu.be/XdqcH1w8A2Q)

CAD Vantage is a small flat drawing program for Windows 3.1, from 1992, by Gamma Software. It draws
lines, arcs, circles, points and text. Its drawings are `.dwg` files, which have nothing to do with
AutoCAD's.

These notes are from using version 1.00, the unregistered shareware one, in Wine. Things that
were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a pocket compass](https://youtu.be/XdqcH1w8A2Q) in it.

## Getting it

It's shareware. You can try it for free and pass on complete, unchanged copies. If you kept
using it, you were meant to pay $25, and businesses had 30 days to decide. It has no time limit.
The only difference in the paid version is that the shareware messages are gone *(not tried)*.

Copies are on [archive.org](https://archive.org/details/CADV100_ZIP) and on many shareware
CDs of the time. All the ones that were checked have the same 1.00 in them.

## Starting it

Unpack everything into one folder and run `CADV.EXE`. There's no installer. It needs
Windows 3.1 or later, or Wine.

A shareware notice comes first. Type the capital letter that it asks for in the small box.
It's a different letter each time.

In Wine 11.0, Edit > Select crashed it, as Wine handles one kind of maths fault differently from
Windows 3.1. That needed a change to one of Wine's own files. The file window also failed to
appear now and then, and the program hung. A 32-bit Wine 9.0, with the same change, had no
trouble.

## The window

The white part is the drawing, with 0,0 at the bottom left. The panel on the right shows where
the pointer is, the snap that's on, and how many fonts the drawing uses. **The strip along the
bottom says what the program wants next.**

A new drawing shows 100 units from bottom to top. A unit is whatever you like, such as a
millimetre or a mile. The plot scale says how many go to an inch of paper, or to a centimetre if
Windows is set to metric.

## Positions

| To give | Do |
|---|---|
| Any place | click |
| An exact place | right click, type X, Tab, Y, Return. Clear the old number first if it isn't highlighted |
| By keyboard | move with the arrow keys, then Return |
| The end of a line or arc | Options > Element Snap > End, then click near it |
| The centre of an arc or circle | snap to Center, then click on its line |
| A point | snap to Point, then click on it |

A snap stays on until you change it, so set it back to None. While one is on, the pointer is a
small box, and the shape has to pass through the box. There's no grid, and no way to give a
distance from the last position.

To leave a command, right click and press End, or pick another command. The Options menu doesn't
end a command, so you can change the colour halfway through a run of lines.

## Drawing

| To draw | Do |
|---|---|
| Line, or a run of lines | Ctrl+L, then each corner |
| Arc | Ctrl+A, then the start, **the centre**, and the end, going anticlockwise |
| Circle | Ctrl+I, then the centre and a place on the circle |
| Point | Ctrl+P, then the place |
| Text | Ctrl+T, then the place, then type the words |

There are no rectangles, ellipses, curves, fills, hatching, dimensions, layers or symbols.
Dimensions have to be drawn from lines and text, as they are in the sample drawing.

If an arc's start and end are at the same angle, you get a full circle.

### How things look

These are in the Options menu. They apply to whatever you draw next.

| To set | Choices |
|---|---|
| Line Color, Point Color | 48 colours. It warns you about white, as the sheet is white too |
| Line Type | solid, dash, dot, dash-dot, dash-dot-dot |
| Line Width | in drawing units. 0 is the thinnest. Only solid lines can be wide |
| Text Font | font, style, size in points, underline, strikeout and colour |
| Text Angle | degrees, anticlockwise |
| Text Justification | which part of the text goes on the position: left, center or right, and top, baseline or bottom |
| Point Type, Point Size | plus, x, circle or box |

Text sizes are for the paper, so the plot scale changes how big text looks beside the drawing.
At first, an inch is 100 units, and even 12 point text is huge. Set Options > Plot Scale to
something like 10 or 25 before you write any.

Take the tick off True Type Fonts Only to choose from the older Windows fonts too. Those come in
one size here and don't turn. Text Orientation is for the letters of Windows' Modern, Roman and
Script fonts *(not tried)*, and did nothing to others.

## Changing

First pick what to change with Ctrl+E and two corners of a box. **Anything that crosses the box
is picked**, as well as what's inside it. What's picked turns grey, and stays picked until you
pick something else or use Clear Selection.

| To | Do |
|---|---|
| Move | Edit > Cut and a place to hold it by, then Ctrl+V and where that place goes |
| Copy | Ctrl+C and a place, then Ctrl+V and as many places as you like |
| Turn | Edit > Rotate, the centre, then the angle, anticlockwise |
| Make bigger or smaller | Edit > Scale, the place that stays put, then a number such as 1.5 |
| Change colour, width, font and so on | Edit > Change, one property at a time |
| Delete | Edit > Delete |
| See the numbers | Edit > List. Return goes to the next shape |
| Take back | Ctrl+Z, as often as you need, but only back to the last save |

It can't mirror, trim, stretch or round corners.

### Repeating round a centre

Pick the shape. Then do this for each copy, with the same centre every time:

1. Ctrl+C, and the centre.
2. Edit > Rotate, the centre, and the angle.
3. Ctrl+V, and the centre.

The picked shape moves on, and a copy stays in its old place. Eleven times with 30 degrees gives
the hour marks of a clock.

## Looking at it

| To | Do |
|---|---|
| Zoom in | View > Zoom Window, then two corners |
| Fit everything in | View > Zoom Extents |
| Zoom by a number | View > Zoom Factor. **2 zooms out**, and 0.5 zooms in |
| Go back | View > Zoom Previous |
| Slide the view | View > Pan, then from and to |
| Clean up | View > Redraw |

Drawing and deleting leave dots, gaps and ghosts of old lines behind. Redraw clears them.

## Files

File > Save As and Ctrl+S write a `.dwg`, and that's the only kind there is. There's no DXF.
The drawing keeps its plot scale and its view.

The first time, use Save As, and type the whole name, such as `boat.dwg`. Save and Ctrl+S do
nothing until the drawing has a name.

File > Plot prints at the plot scale, or fits the view to the page. The view's bottom left corner
goes in the page's corner *(not tried, as no printer was set up)*.

## Traps

- **Saving makes it forget the font.** New text then comes out in a plain fixed one, whatever
  size you set, so choose the font again after each save. A new drawing starts that way too.
- Save As doesn't add `.dwg` to the name, and the Open box looks for `*.DWG`. Type the ending yourself.
- Ctrl+S on a drawing without a name does nothing, and doesn't say so.
- The snap box stays the same size on the screen. When you're zoomed in, click closer to the point,
  or the snap misses it.
- Tab starts a circle, as it's the same as Ctrl+I to the program.
- An arc drawn clockwise goes the long way round.
- Lines carry on from the last end. Press Ctrl+L again to start somewhere else.
- The text window still has the last words in it. Select them before you type.
- Plot Scale also changes the size of the text that's already there.
- F2 is meant to open the coordinate window, and F1 the help. Neither key worked in Wine, but
  a right click and the Help menu did.
- A scale of -1 doesn't mirror. It did nothing.

## What it's good at

Simple, exact pictures made of straight lines and circles: signs, dials, plans, plates and plain
diagrams. Wide solid lines with round ends and good Windows fonts make them look clean. With only 5
kinds of shape and 46 menu entries, there isn't much to learn. It's poor at anything with fills,
free curves, symmetry or a lot of dimensions.
