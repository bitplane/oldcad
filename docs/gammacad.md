# Using GammaCAD PRO (Windows, 1996)

[![A steam engine](pictures/gammacad.png)](https://youtu.be/6FanjAWBDG0)

GammaCAD is a flat CAD program for Windows, by Gamma Software. Version 1.10 (1994) and
GammaCAD PRO 2.02 (1996) are for Windows 3.1, and GammaCAD PRO 3.00 (1996) has a build for
Windows 95. Its drawings are `.gc1` files, and its symbols are `.sym` files.

These notes are from using 3.00 for Windows 95. Things that were only read about, and not
tried, are marked *(not tried)*.

There's a [film of drawing a steam engine](https://youtu.be/6FanjAWBDG0) in it.

## Getting it

It was shareware, and it's on many CDs of the time. DiscMaster has `gc95p300.zip` (3.00),
`gcadp202.zip` (2.02) and `gcad110.zip` (1.10).

- You may evaluate 3.00 for 40 uses or 60 days, whichever comes first. After that it was $40.
- Starting it uses them up, and shows how many are left. Starts through its automation
  took off two.
- Until then everything works. At 0, only Open and DXF export do *(not tried)*.
- 1.10 is a 60-day trial, and has no dimensions, DXF or symbols of your own *(not tried)*.

## Starting it

Run its installer, then GammaCAD PRO. Click Evaluate in the first window.

It needs a printer to be set up, or it won't show the page. In Wine 11, saving fails, because
Wine treats one of its file options differently from Windows 95. The font box is empty there
too, and a font name typed in it is dropped.

## The window

- The green outline is the page, and the dashed one is the part that prints.
- The column of buttons at the left is the snaps.
- The panel at the right has the pointer's position, the length and angle from the last
  point, the layer, and what's set for new objects.
- The line at the bottom says what the program wants next.

## Commands

Pick a command, give the points that the bottom line asks for, and it starts again by itself.
Esc leaves it, and so does picking another command.

### Positions

| To give | Do |
|---|---|
| Any place | click |
| Exact x and y | right-click, type them, Return |
| A distance and angle, or an offset | right-click, and choose Polar or XY Offset *(not tried)* |
| An exact angle, scale or distance | right-click at the prompt for it |
| The nearest grid point | Snaps > Grid. Set the step with Options > Drawing properties > Grid snap parameters |
| End or centre of an object | Snaps > End or Center, then click near it |
| Midpoint, crossing, tangent and others | the other Snaps *(not tried)* |

A snap stays on until you choose None or another one.

### Drawing

All of these are in the Draw menu.

| To draw | Give |
|---|---|
| Line (Ctrl+L) | start, end, and more ends. Esc ends the chain |
| Arc (Ctrl+A) | start, centre, end. It goes anticlockwise |
| Circle (Ctrl+I) | centre, a point on it |
| Ellipse | centre, end of one axis, length of the other |
| Rectangle | two corners |
| Polyline > Open or Closed | points, then Esc |
| Point (Ctrl+P) | place |
| Text (Ctrl+T) | the words first, then the place |
| Fill / Hatch | the edge of a polyline or rectangle |
| Dimension > Horizontal, Vertical, Parallel | two ends, a place, then OK or other words |
| Dimension > Radial | the circle or arc, a place |
| Dimension > Leader | arrow head, other end, words |
| Bitmap > Scaled 2 point | a BMP file, two corners |

Set the colour, line type, width, font, text height, hatch and arrow size in Options > Layer
properties. They count for what's drawn next, and each layer has its own.

There are five line types, but only lines of width 0 show them *(not tried)*. The fills are solid, and lines that are level, upright, sloping either way, crossed
or crossed on the slope.

### Changing

Select first, by dragging a box over the objects. Anything that it touches is selected. The +
and - buttons make the next box add or take away. Then, in the Edit menu:

| To | Give |
|---|---|
| Move, Copy | a point to hold, a point to drop it |
| Rotate | the centre, then a point, or right-click for the angle |
| Scale | the fixed point, then a point, or right-click for the factors |
| Mirror | two points on the mirror line, then whether the old one goes |
| Delete | nothing |
| Change | what to change, then its new value. It can also move things to another layer *(not tried)* |
| List | nothing. It shows the numbers |
| Undo | nothing. It goes back several steps |

You can also click the middle green box, and click where to move to.

The Modify menu needs no selection:

| To | Give |
|---|---|
| Break end | the end, the place |
| Break middle | the object, two places |
| Extend | the boundary, then the line |
| Offset | the object, on the side for the copy, then the distance |
| Fillet | the radius, then two lines |
| Explode a polyline | the polyline |
| Change text | the text |

### Layers and symbols

| To | Do |
|---|---|
| Add, name, lock, hide a layer | Options > Layer properties > Layers (Ctrl+Y) |
| Draw on a layer | choose it there, then Current |
| Make a symbol | Options > Drawing properties > Set base point, then File > Save As, as a symbol |
| Place a symbol | Draw > Insert symbol, then place, scale and angle |
| Use a set of symbols | File > Load symbol lib. It adds a column of buttons |

I made layers and a symbol through the program's automation, and only looked at the boxes for
them.

There are 136 symbols in 16 sets, for wiring, floor plans, furniture, gardens, maps and
networks.

### The page

| To | Do |
|---|---|
| See it all, or the page | View > Zoom extents, Zoom page |
| Look closer | View > Zoom window (Ctrl+W), two corners |
| Fit the drawing on the paper | File > Page setup > Fit drawing to page |
| Set the scale | File > Page setup > Print/plot scale |
| Change the paper | File > Print/plot setup |

### Files

| To | Do |
|---|---|
| Save or open | File > Save, Save As, Open |
| Save as DXF | File > Dxf export |
| Read a DXF | File > Dxf import. It adds to the open drawing |

3.00 opens 1.10's drawings, and saves only in its own version.

## Traps

- A click doesn't select anything. Drag a box.
- For an arch, start the arc at its right end.
- The fill starts as solid black. Change the type first, or afterwards with Edit > Change.
- Only polylines and rectangles can be filled. A circle can't.
- Text in the font that it starts with, System, ignores the height. Pick another font.
- Click or Return at a symbol's scale prompt uses the pointer's place as its size. Right-click
  and type 1 and 1.
- A click near a filled shape can pick that shape instead of what's drawn on it. Put the
  fills on a layer of their own and lock it, in Options > Layer properties > Layers.
- In the Insert symbol box, click the file in the list or type its whole name with `.sym`.
- After only opening and zooming a drawing, it may ask whether to save the changes. Return
  means Yes, so press N.
- Extend refuses if the line wouldn't really meet the boundary.
- Dimensions are plain lines and text. They don't change when the object does.
- Fills and bitmaps are left out of DXF files, and so is the width of lines, arcs and circles.
  Closed polylines come back open.
- Saving clears Undo.
- When a box opens with its number selected, just type. Ctrl+A first can spoil it.
- Ctrl+Z, Ctrl+R and Delete often did nothing in Wine. The menus always worked.

## What it's good at

Small, tidy drawings from straight lines, circles and hatching: floor plans, wiring diagrams,
brackets, furniture and garden plans. The prompts make it easy to learn, and the symbol sets
save a lot of drawing. It's poor at curves, as it has nothing smoother than an ellipse, and it has no 3D.
