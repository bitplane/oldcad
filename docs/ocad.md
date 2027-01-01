# Using OCAD 6.10 (Windows, 2002)

[![A map of the water pipes on a farm](pictures/ocad.png)](https://youtu.be/tWQOlhhyFpw)

OCAD is a Windows program for drawing maps, from Switzerland. Orienteering clubs use it, and it does
town maps and hiking maps as well. Its maps are `.ocd` files.

These notes are from using version 6.10, the free English one, under Wine. Things that were only
read about, and not tried, are marked *(not tried)*.

There's a [film of drawing the water pipes of a farm](https://youtu.be/tWQOlhhyFpw) in it.

## Getting it

The maker gave version 6 away. The program calls itself "Free Full Version", and nothing in it is
switched off. It's on the maker's old site, in the
[Internet Archive](https://web.archive.org/web/20031204070506/http://www.ocad.com:80/bin/ocad6en.exe).
The licence text lets you install it on one computer.

## Starting it

Run `ocad6en.exe`, which installs it, and then `ocad.exe`. File > New asks for a set of symbols:

| Set | For |
|---|---|
| City Map, Tourist Map, Geological Map | maps with ready-made symbols |
| Orienteering Map 10 000 and 15 000 | orienteering |
| Empty Symbol Set | symbols of your own |

A map that you put in the `symbol` folder shows up there too. That's how to use your own set again.

It runs under Wine 11, but see Traps.

## How it works

You don't pick a colour or a line width. You pick a **symbol**, such as "road" or "wood", and
draw. The symbol says how it looks. Change the symbol, and everything drawn with it changes.
But don't give a used symbol a new number. Its objects keep the old one, and show as thin grey lines.

The boxes at the right are the symbols. The buttons at the top are the tools.

## Drawing

1. Click a drawing tool.
2. Click a symbol.
3. Draw. For most tools you **drag**, and don't click.
4. Click an empty place to finish the line or area.

| Tool | How |
|---|---|
| Straight | drag each piece, from one corner to the next. The next one starts where the last one ended |
| Curve | drag from a point in the direction that the curve takes there. Do that at each point, and the curve runs through them |
| Freehand | click, move **without** holding the button, click |
| Rectangular | drag the first side, then go on dragging. All corners are square |
| Circle | drag from one side to the other. With Shift, from the middle outwards |
| Ellipse | drag one axis, then the other |

| Symbol | How |
|---|---|
| Point | click. To turn it, drag: the top of the symbol goes the way that you drag. So an arrow drawn pointing right isn't turned when you drag up, and points up when you drag left. A drawing tool must be on |
| Line | with any drawing tool |
| Area | the same. It closes by itself |
| Text | click, and type in the box. Or drag a box first, and the text stays inside it |
| Text along a line | draw the line, then type the words in the window that opens |
| Rectangle | drag from one corner to the opposite one |

Shift continues a line from its end *(not tried)*. Ctrl follows a line that's already there
*(not tried)*.

The three buttons 0, 1 and 2 smooth what you draw freehand. 2 leaves the fewest points.

## Colours and the order of drawing

Symbol > Colors lists the colours. **The list is the order of drawing.** The first one is on top,
and the last one at the bottom. It doesn't matter what you drew first.

To put something on top, pick its colour and click Move up.

Streets join in the same way. A road has black edges and a yellow fill. Give the two their own
colours, with the fill above the edges, and the fill of one road covers the edges of the other.
The other way round, the edges run across the crossing.

You can have two blacks in the list, one for road edges far down and one for text at the top.

## Making a symbol

1. Symbol > Colors, and add the colours. They're set in percent of cyan, magenta, yellow and black.
2. Symbol > New, and pick the kind.
3. Give it a number such as 205.0, and a name.
4. Fill in the pages, and press OK.
5. Symbol > Icon paints the small picture for the symbol box.

| Kind | What it can have |
|---|---|
| Point | a small drawing of lines, areas, circles and dots |
| Line | a width, dashes with several gaps, round or pointed ends, small drawings along it, at corners and at the ends, and a double line with a fill |
| Area | a colour, one or two hatchings, or a small drawing in rows |
| Text | font, size, spacing, alignment, tabs, a line below, and a second font behind it |
| Line text | font, size, spacing, alignment |
| Rectangle | a width, round corners, and a grid with numbers |

The small drawings are made in the symbol editor, with the same tools as the map. Sizes are in mm
on the printed map.

## Positions

The numbers at the bottom show where the mouse is, in mm on paper. 0,0 is the middle.

You can't type a position, and nothing snaps to the grid. Each click lands on a screen dot. At 4X
that's 0.08 mm on the paper. Zoom in for smaller steps.
When you pick a closer zoom in the View menu, a box follows the mouse. Click to say where to look.

For real places, set the scale, the offset and the angle in Options > Scales. Then tick "Real
world coordinates" in Options > Preferences. The numbers at the bottom are then metres. The grid
button shows a grid.

To draw over a scan, load it with Options > Open template. It has to be a BMP.

## Changing

The black arrow picks a whole object, and the white arrow picks points. Click the edge of an area.

| To | Do |
|---|---|
| Move it | black arrow, drag one of its points. Dragging the middle of a straight line did nothing |
| Move a point | white arrow, drag the point |
| Give it another symbol | click the symbol, then the Change symbol button |
| Copy it | the Duplicate button. The copy is a bit up and to the right |
| Put a border round an area | click a line symbol, then Fill or make border. If the area was drawn with the Straight tool, its last side gets no border |
| Cut a hole in an area | pick the area and a drawing tool, click Cut hole, draw the hole |
| Cut a line in two | pick it, click the scissors, click the place |
| Cut a gap | the same, but drag along the piece |
| Open the edge of a road | the same, but drag **along that edge**. The fill and the other edge stay |
| Make a corner, or take it away | the point buttons, then the point |
| Turn it | Rotate object, click the middle, drag |
| Turn its hatching | Direction of area patterns, drag |
| Make one line of two | pick both with Shift, Edit > Merge |
| Make a freehand line smooth | Edit > Smooth, or Edit > To curve |
| Swap one symbol for another in the whole map | Extras > Change symbols *(not tried)* |
| Measure | pick it, Edit > Measure |

A dashed line starts afresh at every corner, with a dash on each side. If the dashes look
wrong at a bend, make the point a corner.

Symbol > Normal, Protect and Hide (F2 to F4) make the picked symbol normal, protected or hidden. Nothing with a hidden symbol is
shown or printed.

## Files

| To | Do |
|---|---|
| Save | File > Save, as `.ocd` |
| Save a part | Extras > Partial map, and type its edges in mm. Lines are cut there, and texts stay whole |
| Save one symbol's objects | Extras > Export by symbol |
| Add another map, or a DXF | File > Import |
| Save as DXF | File > Export, in mm on paper or in metres |
| Save as BMP | File > Export |
| Save as EPS | File > Print, and pick EPS file. It needs no printer |

**The EPS is the best way out.** It has everything, as exact shapes. The BMP is good for the
screen.

The DXF is thin. It leaves out holes, frames, text in boxes, words along a line, and all but the
first line of a text. A road is only its middle line. It ignores the angle of the map.

Reading a DXF gives grey lines without symbols. Arcs, circles, ellipses and the newer light
polylines are left out, without a message. A closed polyline loses its last side. Then
give the lines a symbol with the Change symbol button *(not tried)*.

## Traps

- **What you just drew looks wrong at first.** It's painted over everything else. Choose View >
  Redraw, and the colours come in the right order.
- After Extras > Change scale, everything is smaller or bigger on paper, symbols too. To set the
  scale of a new map, use Options > Scales.
- The print scale doesn't follow the map scale. A map at 1:5000 comes out at half its size until
  you type 5000 in the Print window.
- Printing marks the map as changed. The question whether to save then comes, although you drew
  nothing.
- `Alt+F`, `X` is Exit and not Export.
- A point symbol does nothing while an arrow tool is on.
- Each font is in the list several times, once for each alphabet. Under Wine the plain Arial was
  the seventh one.
- Holding the button with the freehand tool draws a straight line. With smoothing on, that can
  end in "Range check error".
- The map keeps the whole path of a template. It can hold your user name.
- Deleted objects stay in the file until you run Extras > Optimize/repair.
- Under Wine, a menu often doesn't open with the mouse after you've drawn something. `Alt` and its
  letter always works, such as `Alt+V`, then `R`. Changing the size of the window brings the mouse
  back until the next click on the map. The F keys did nothing for us.

## What it's good at

Maps, plans of a site or a garden, and any drawing where the same kinds of line and area come again
and again. Roads that join by themselves, dashed paths, hatched and dotted areas, and text along a
curve take one drag each. Printed or as EPS, they look clean.

It's poor at exact sizes. There are no typed lengths, no snapping, no dimensions and no layers in
the usual sense, though symbols do much of that work.
