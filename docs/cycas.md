# Using CYCAS 2.08 (Linux, 2000)

[![A small roof over a side door](pictures/cycas.png)](https://youtu.be/iB2jnxDNlAU)

CYCAS is a program for house plans, by Verlag Frese. It started on the Amiga in 1997, and this
version for Linux is from August 2000. You draw walls, doors and rooms in the plan, and the same
drawing is the house in 3D.

These notes are from using the public version, 2.08, in English. Things that were only read
about, and not tried, are marked *(not tried)*.

There's a [film of drawing a lean-to roof over a side door](https://youtu.be/iB2jnxDNlAU) in it.

## Getting it

It's on [DiscMaster](https://discmaster.textfiles.com/browse/21649), as
`cycas2_en-2.08-1.i386.tgz`. An older one for the Amiga is on another disc *(not tried)*.

The public version is free for non-commercial use. It has one layer, prints up to A4, and
exports EPS and POV-Ray. DXF, plotters and more layers were in the versions that were sold.

## Starting it

It's a 32-bit program that still runs on a Linux of today. It needs the 32-bit X11 libraries
and a window manager. Unpack it, start `cycas2`, and close the About box. The first start
makes a folder `.cycas2` in your home folder, with samples and symbols.

## Finding your way

The sheet is on the left. The twelve buttons at the top right choose a group of functions,
and the list below them has the functions of that group. The line at the bottom says what the
program wants next, and has a box for typing.

- `?` beside a list opens a box with settings, such as the thickness of new walls.
- Escape ends a function.
- Circles are shown solid on the screen, even with a broken line type.
- A right click on something shows its sizes.
- Pen and line type are at the bottom of the list. F1 to F8 choose a pen, and with Shift a
  line type.

### Positions

| To give | Do |
|---|---|
| Any place | click. It jumps to an end, a crossing or a middle nearby |
| Metres | type x, Return, y, Return, then Return again to take it |
| Distance from the last point | `r`, `l`, `u` or `d`, then the number |
| Height | the z box, or `z` and the number |

### Looking

| To | Command |
|---|---|
| Zoom out, zoom in | `+`, `-`. The manual has them the other way round |
| Zoom to a box | Zoom, two corners |
| See everything | `A` |
| Remember a view, go back to it | `M`, `R` |
| Measure | Gauge, two points |
| Draw the screen again | the button with the page |

Texts and dimensions keep their size on paper, so they grow as you zoom out.

Text starts in the font `RundProp`, 2.5 mm high, with a line spacing of 1.4. The line spacing goes up to 2:
type more and you get 2. The screen font shows only some accented letters. An empty text isn't kept.

## Drawing a house

### Walls

| To | Command |
|---|---|
| Set thickness, base and height | Wall, `?` |
| Wall along its middle | Wall, Axis, two points |
| Wall along one face | Wall, Side, two points, then the side for the body |
| Wall by its two opposite corners | Wall, Wall |
| Gable wall | Unit, Gable Wall, two opposite corners, base, wall height, gable height |
| Mitred corner | Wall, Join, both walls |
| Run up to another line | Wall, Attach |
| Take out the lines between walls | Wall, Connect, All |
| Cut a piece out | Wall, Erase, wall, two points |
| Other height | Wall, Alter height |

### Doors and windows

| To | Command |
|---|---|
| Set base, height, stop and sign | Opening, `?` |
| Set the width | the number on the list |
| Window | Opening, Window: wall, start, direction, outer side |
| Door | Opening, Door: the same, then the side of the hinge |
| Move it along the wall | Edit, Move, Opening |
| Change it | Opening, Alter |
| Take it out | Opening, Remove |
| Frame and panes | Unit, Profile |

### Rooms, dimensions, text and patterns

| To | Command |
|---|---|
| Room with its area | Room, Area, click inside |
| Room by corners | Room, Polygon |
| Choose what it shows | Room, `?`: name, number, area, volume |
| Chain of dimensions | Dim, `-0 degree`: place of the line, Return, then the points |
| Everything along a line | Dim, Auto |
| Radius, diameter, angle, heights | Dim |
| Text | Text, `-0 degree`: place, lines, and an empty one to end |
| Hatching or a colour | Pattern, Area. Set it with `?` |
| Hole in a hatching | Pattern, Add |

### Changing

| To | Command |
|---|---|
| Move, copy, turn, mirror, stretch | Edit. Choose, OK, then the points |
| Copies in a row, or round a centre | Edit, Series, or Polar |
| Move only some corners | Edit, Move, Point, a box round them, OK |
| Make an oval | Stretch a circle or an arc by different amounts in x and y |
| Delete | Delete in any list |
| Undo | Undo. A second click brings it back |

## 3D

| To | Command |
|---|---|
| Look from a side or a corner | the small arrows. The square is the plan |
| Prism, cuboid, tube, flat shape | 3D. A tube has at most 120 sides |
| Ceiling, beam, pillar, stairs | Unit |
| Camera | 3D, Camera: eye, target, angle |
| Look through it | 3D, Perspective |
| Take away hidden lines | 3D, Hidden. It offers to store the picture as lines |
| Lamp or spotlight | 3D, Light |
| Material of new solids | the list at Material |
| Ray-traced picture | 3D, Render. It needs POV-Ray *(not tried)* |

**A sloping roof.** Solids always start out flat. Draw half of the roof as a flat prism at the
height of the eaves. Go to the side view, choose Edit, Move, Point, put a box round the points
at the ridge, and move them up. A gable of any shape can be made the same way.

## Files

| To | Command |
|---|---|
| Save or open | Project, Save or Load. The files have no ending |
| EPS, or a scene for POV-Ray | Project, Export |
| Print to a printer or a file | Project, Print, then place the page |
| Save or place a symbol | Symbol, Save or Load. A placed one is a copy |
| Copy to another drawing | Symbol, Copy, then Paste |

## Traps

- Doors and windows go along when a wall is moved, turned or made longer. If you make the
  wall thinner by moving its corners, they're all dropped. If you shorten it, those that don't
  fit are dropped.
- Altering a wall's height leaves its doors and windows where they were.
- A room isn't tied to its walls. Move its corners too, with Point.
- A dimension follows a corner that you move with Point. It stays behind when you move the
  whole wall.
- Adding to a room takes away from it unless the small `+` is pressed.
- "Wallthickness is not defined" for a gable wall means that your two points were on one
  line.
- Letters typed while it isn't asking for a position change the view.
- Click the second point of a stairway. Typing it gave crooked steps.
- "Figure input" on "Metric mm", under Settings, Input, doesn't change typed positions. They're still
  metres.
- Changing the pen of a coloured area draws it on top, but only until you load the drawing again.
- An EPS has the whole path of its file inside. It's cut off at 8 inches, which is 20 m at
  1:100.
- Dimension figures are yellow, which is hard to see on white paper.

## What it's good at

Small houses, sheds, rooms and roofs, with sizes in metres. A plan with four walls, doors,
windows, rooms and dimensions takes a few minutes, and the 3D view needs no extra work. It
has no storeys, so an upper floor is drawn on top of the lower one with a higher base. It
has no round walls, no point object and no freehand drawing, and it's poor at anything that isn't a building.
