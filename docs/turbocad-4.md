# Using TurboCAD 4 (Windows, 1997)

[![A bench around an old tree](pictures/turbocad-4.png)](https://youtu.be/PW2ZtOWNpQA)

TurboCAD 4 is a flat drafting program for Windows 95 by IMSI, from 1997. You pick a tool, and then
click or type the points. It's good at plans with walls, and it comes with symbol libraries. Its
drawings are `.TCW` files.

These notes are from using the trial of version 4.0, build 35.1. Things that were only read about,
and not tried, are marked *(not tried)*. Things that we did only through one of the program's own
scripts, not by hand, are marked *(by script)*.

There's a [film of drawing a bench around an old tree](https://youtu.be/PW2ZtOWNpQA) in it.

## Getting it

The trial is a folder of about 12 MB on
[DiscMaster](https://discmaster.textfiles.com/browse/26122/DPCB0298.iso/DTP/TurboCad), from a
magazine disc.

It does everything for 60 days, and the first window shows how many are left. It never asked for a
key. We found no other terms in it, except a warning in the About box against unauthorised copies.
Now and then a box says that it isn't registered. Esc closes it.

It also runs in Wine, on 64-bit Linux. With a newer `MFC42.DLL` there, it crashed right after the first
window. With the one from the `SHARE` part of its own installer, it ran. Pictures and embedded
objects didn't work in Wine.

## Starting it

Press Try First, close the tip, and choose New from Scratch. You get a page of 11 by 8.5 inches,
with 0,0 at the bottom left. The tools are at the top, and below them are the layer, colour, line
style, fill and width. The palette at the left holds symbols and blocks. The line at the bottom
says what the tool wants next.

### Millimetres and scale

Options > Units and Scale. Choose Metric, and type a scale such as `1:20`. Then draw in real sizes.

Sizes of text, arrows and gaps keep their numbers, so 0.25 inches turns into 0.25 mm. Right-click the
text and dimension buttons and set new ones. At 1 to 20, a text height of 110 and arrows of 70
look right.

## Commands

| To | Do |
|---|---|
| Give a point | click, or type it |
| Type a point | click the X field at the bottom right, then X, Tab, Y, Return |
| Finish or close a shape with many corners | right-click, then Finish or Close |
| Leave a tool | Esc |
| Take back the last step | Ctrl+Z |
| Set what a tool draws from now on | right-click its button |
| Change one thing | select it, then Format > Properties |

### Drawing

| To | Insert menu |
|---|---|
| Line, joined-up line, box, other shapes | Line |
| Two parallel lines, as for a wall | Double Line. Set the width first, with a right-click on its button |
| Circle, ellipse | Circle/Ellipse |
| Arc | Arc *(by script)* |
| Curve near its points, through them, or by hand | Curve > Spline, Bezier, Sketch |
| Text | Text |
| Guide line | Construction *(by script)* |
| Fill over some points | Path Hatching |
| Another drawing | File. It lands at its own positions |

### Changing

Select with the arrow button. Ctrl+A takes everything.

| To | Do |
|---|---|
| Stretch | select, and type XScale and YScale at the bottom left |
| Move, turn | select, then drag the thing or its handles, or type the rotation *(not tried)* |
| Copies round a centre | Edit > Copy Entities > Radial |
| Copies in a row or a grid | Edit > Copy Entities > Linear, Array *(not tried)* |
| Rounded corner | Modify > Fillet, then both lines |
| Join two walls in a corner | Modify > Meet 2 Lines |
| Run a wall into another | Modify > T-Meet 2 Double Lines. Click the one that ends first |
| Trim, split, cut a corner off | Modify *(not tried)* |
| Put in front | Format > Bring to Front |

For copies round a centre, type how many there should be in all, in Sets. Then give the centre, and
only then the angle between two of them. Giving the centre changes the angle.

### Fills and holes

Any closed shape can have a fill, from the row at the top or in its properties. There you can also
set scale, angle, crossed lines, and whether the pattern starts from the page or the shape.

For a fill with a hole, select both shapes with the arrow button and choose Format > Create Hatch.
You get a third shape, and the circles in it are made of short lines.

### Groups, blocks and symbols

Format > Create Group and Create Block *(by script)*. Both can be inside others. A block hangs from
the middle of its frame. It can be turned, mirrored and stretched, even out of square.

A symbol library is a folder of drawings. The palette at the left shows a picture of each, and you
drag one onto the page. It arrives as loose things that don't know where they came from. Options >
Symbol Libraries adds a folder *(not tried, as its window was garbled in Wine)*.

### Dimensions

Insert > Dimension has level, upright, parallel, angle, radius, diameter and more. They follow
their line when it's stretched, and the number changes. Tolerances and units are in their properties.

For an angle, click both lines and then a place **on the far side of the corner**. A click between
two lines at 60 degrees gave 300.

### Measuring

Tools > Measurement > Area. Click the corners, right-click, and choose Close. The area appears at the
left, in the real size and as it is on paper.

### Views and frames

A frame shows a part of the drawing again, larger or smaller, on the same page.

1. View > Create View. Click two corners, and give it a name.
2. Insert > Viewport. Give two corners of the frame, and choose the view.

All of the view is fitted into the frame. The program doesn't say at which scale. It's the frame's
width divided by the view's, or the same with the heights, whichever is smaller.

### Paper space

TurboCAD 4 has no paper space that you can switch to. You draw in one drawing space. The white sheet,
called the Paper, only shows how it will print, and the button where the rulers meet only changes the
units on the rulers. To show part of a drawing at another scale on the same sheet, use a frame.

A DXF file from AutoCAD can have a paper space, and TurboCAD reads it in its own way.

- Paper and model come in together, in the same drawing space. They look the same.
- TurboCAD still remembers which is which: a frame shows only the model objects. If something is on
  the sheet but missing inside a frame, this may be why. What you draw yourself is model.
- An AutoCAD viewport doesn't become a frame. The model objects are moved and shrunk to where the
  viewport showed them, and their real sizes are gone, so keep the original DXF.
- Saved as DXF again, paper text, circles, arcs and points stay in paper space, but lines and
  polylines go to the model.
- A drawing with a frame, saved as DXF and opened again, has the model only as the frame showed it, at
  the frame's scale, with no frame.

### Files

| To | Do |
|---|---|
| Save, open | File > Save, Open |
| Save as a template, a picture | Save As, `.TCT`, `.WMF` |
| Save as DXF, DWG, DWF or HP-GL | in Wine, only by script: `TCWDrawingSaveAs` with that ending |

DXF and DWG are for AutoCAD 11 and 12. Curves become short lines and hatches loose lines.
Dimensions and frames stay what they are.

## Traps

- A typed position can stay locked. The little box beside X or Y is ticked then. Click it.
- In a submenu, move straight across first and then down, or another menu opens.
- Type the corners of a named view, and the view is empty. Click them.
- Ctrl+A selects the whole drawing, even when you're typing in a field.
- Create Hatch is grey unless something is selected with the arrow button.
- **A DXF of a drawing with a frame comes back at the wrong size**, as big as the frame showed it.
- It can save `.TCX`, but it couldn't open its own.
- A picture in `.WMF` comes back with its text missing or damaged.
- File > Page Setup Wizard puts all of the maker's hatch patterns into the drawing.
- Leaving hung once, after everything was saved.

## What it's good at

Plans. Walls open into each other with two clicks, dimensions follow, and a frame enlarges a detail.
A small plan with two inner walls and a dimension took 84 seconds, and a six-sided bench round a
tree, with two dimensions and an angle, 96. Exact positions are quick to type, but there are many small fields. It's flat only.
