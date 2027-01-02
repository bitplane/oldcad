# Using 3D Editor 2.16 (Acorn RISC OS, 1994)

[![A lampshade over a kitchen table](pictures/3d-editor.png)](https://youtu.be/KJ1dDoxlnv4)

3D Editor makes 3D scenes on Acorn's RISC OS computers. It's from 1994. You build things out of
four-cornered faces, turned shapes and extruded shapes, give them colours and lamps, and hand the
scene to a ray tracer or renderer. Its scenes have the file type 050 and no ending.

These notes are from using version 2.16 on RISC OS 5.30, in the RPCEmu emulator. Things that were
only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a lampshade over a kitchen table](https://youtu.be/KJ1dDoxlnv4) in it.

## Getting it

It's `3deditor`, 1,287,517 bytes, on
[PD CD 5](https://discmaster.textfiles.com/browse/6363/DATAFILE_PDCD5.iso/utilities/_/3deditor).
That's an ArcFS archive with the program, a manual and eight example scenes.

This version may be passed on free, whole and unaltered, with all of its documents. There's no limit
and no key. It isn't to go with commercial packages or magazines without permission.

RISC OS itself is free from [RISC OS Open](https://www.riscosopen.org/content/downloads/common).

## Starting it

1. Double-click `!3DEditor`. No window opens. A small cube comes onto the icon bar.
2. Click the cube to begin a new scene, or drop a scene onto it.

It holds one scene at a time. Double-clicking a second one starts a second copy of the program, with
another cube on the bar.

## Words

| Word | What it means |
|---|---|
| plane | a face with four corners. It can be bent, or have two corners in one place |
| matrix | a grid of faces that share their corners |
| mesh | several planes joined into one item |
| item | anything in the scene: a plane, matrix, mesh, sweep, extrusion, lamp or placed object |
| object | a scene with a name, which can be placed in others. The main one is Root |
| current colour | the colour of what's selected. Every item has one, or none |

## How it works

- **Select** is the left mouse button, **Menu** the middle one, **Adjust** the right one.
- Pick a tool at the left. The box under the drawing changes to fit it.
- Picking a tool with nothing selected makes something new. With an item selected, the tool edits it.
- **A raised button with numbers can be clicked**, and opens a box for typing them. Return goes to
  the next field, and in the last one it's OK.
- The compass at the right moves things by the step size, which is the button beside it.
- Between them are the grid, its lock, and a clipboard for one position.
- There's no undo.

## Tools

| Tool | What it does |
|---|---|
| Select | picks and moves. The arrows in its box go from item to item, which is easier than clicking |
| Rotate | whole degrees. **X means sideways, so about the y axis, and Y means up and down** |
| Scale | a factor for x, y and z |
| Fit to a box | stretches an item to a size. It changes the item as soon as the tool is picked |
| Twist | turns it by so many degrees for every 100 units along an axis. Can't be taken back |
| Taper | makes it so many percent smaller for every 100 units along an axis. Can't be taken back |
| Object | makes, edits and places objects |
| Viewer | from where perspective looks: sideways, up and down, distance |
| Zoom | 25 to 400 % by button, or type another number. A click zooms in, Adjust zooms out |
| Colour | gives a colour to what's selected, and makes and edits colours |
| Light | a lamp |
| Matrix | asks for the number of faces, 10 by 10 at first. Each is 100 wide |
| Plane | a face of 100 by 100, with a button for each corner |
| Mesh | moves the points of a mesh, adds and removes planes, snaps points together |
| Extrude | an outline, seen from above, made into a solid with a height |
| Sweep | an outline turned round the y axis |

## Extruding and sweeping

- Click the points of the outline. A click on a line adds a point there.
- In Sweep, stay to the left of the line down the middle.
- The lock keeps points to a grid of 50.
- **An outline can't be closed by clicking its first point**, as that only picks it. Click one point
  too many and press the circle button, or drag the last point onto the first *(not tried)*. The
  circle button moves all points into a closed circle, so seven clicks make a hexagon.
- Top and Bottom put lids on an extrusion. They meet in the middle point, so they only fit simple
  outlines.
- An angle makes the bottom wider than the top.
- Sweep turns through 360 degrees with 10 faces unless you say otherwise. With a y shift it makes a
  spiral. The shift is for each face, not for each turn.
- The third button in Sweep lets the right side be different from the left.
- To change one later, select it and pick the tool again. The outline is still there, but in Sweep
  the degrees, faces and y shift are back at 360, 10 and 0, so type them again. The scale is back at
  1, too. The scene only has the finished faces.
- **Look at the first point of each new outline in Sweep.** If it's in the same place as the first
  point of the last outline, it gets lost. Start somewhere else.
- End an outline at the middle line, don't begin there. If it begins there, the first ring of faces is
  black in Preview.

## Objects

Make something once and place it many times. Change it, and all of its copies change.

1. Pick the Object tool with nothing selected, type a name and press Return. You're now inside the
   new object, and the title shows its name.
2. Build it around 0,0,0.
3. Pick Object again, choose Root from the arrow, and click Edit.
4. Choose the object from the arrow and click Place. Type where it goes.

An item with the colour None takes the colour of its placed object. So one chair can stand there in
three colours.

**Turning a placed object doesn't turn it as a whole.** Every item in it turns about its own middle
and stays where it was. The same goes for scaling, which makes the items bigger but doesn't move
them apart. An object with one item at 0,0,0 is fine. For anything else, draw it in the right
direction, or join its planes into one mesh first.

Don't place two objects inside each other. The program doesn't stop you *(not tried)*. When we placed
one inside itself, nothing showed up.

## Colours and lamps

A colour has a name and percentages for diffuse, mirror, specular and transmitted light. It can be
faceted or smooth. Change a colour, and everything painted with it changes. A colour's name can be longer
than an object's: 19 letters worked.

- To change another colour, close the box and open it again. **The arrow inside the box loses the
  faceted or smooth setting**, so click one of the two before OK.
- **Opening a shiny colour and pressing OK also makes it see-through.** The box shows the specular
  values under Transmission too, and saves them there. Set the transmission back to 0 each time.

Lamps are parallel, point or spotlight, with a colour, a distance, a radius and an aim. "Barndoors"
let a lamp light only what's inside a box. Its corners can't be below 0, as the box doesn't take a
minus sign.

## Views

| View | Key | Looks |
|---|---|---|
| Perspective | Shift-F1 | from the viewer's place |
| XY | Shift-F2 | from the front |
| YZ | Shift-F3 | from the side |
| XZ | Shift-F4 | from above |
| Isometric | Shift-F5 | from a corner |

F4 opens another window on the same scene. F5 shows all points and F6 the colours. View, Preview
paints filled faces on a screen of its own, in the view that the active window has. Any key goes back.
It uses only the first lamp *(not tried)*, and the picture can't be saved. Without a lamp the colours
are flat. A lamp at 0,0,0 doesn't work, as only its direction from there counts. Preview's colours may not
be true to the percentages in every screen mode.

In perspective, a small distance for the viewer, such as -300, puts you inside the scene. Take out
whatever is behind you first, or Preview may fill the screen with it.

x goes right, y goes up and z goes away from you. The numbers are whole and have no unit. At 100 %,
two units are one dot.

## Keys

| Key | Does |
|---|---|
| F3 | save |
| Ctrl-A | select all |
| Ctrl-C, Ctrl-X, Ctrl-V | copy, cut, paste. What's pasted lands 100 units on along each axis. **See the traps** |
| Ctrl-Z | empty the clipboard. It isn't undo |
| Ctrl-I, Ctrl-L | join planes into a mesh, split it again |
| Ctrl-N | change a sweep or extrusion into a matrix, so that every point can be moved |
| Delete | delete |

## Files

**Saving:** F3, type a name, and drag the icon from the box into a folder. Or type the whole path,
such as `HostFS::HostFS.$.Drawings.chair`, and press Return.

**Export** is in the File menu:

| Format | What you get |
|---|---|
| Draw | the view as you see it, as flat lines. **The first face is missing when Acorn's Draw opens it**, so begin the scene with a face that you can spare. Lamps are left out, and meshes come out 128 units too high |
| QRT | text for the QRT ray tracer. Lamps keep their place and distance, and lose their colour, kind and aim |
| QRT directory | the same as one file, without a type. No folder |
| BAU directories | four folders, `v`, `s`, `d` and `t`, with one file in `s` |
| BAU | text for a renderer from a magazine disk. Colours are cut to steps of 10 % and lamps are lost |

It reads only its own scenes. Dropping one onto an open window adds its objects and colours to the
lists, with a second Root. **But it couldn't be saved after that, and closing it hung the program**, three
times out of three, and with it the whole desktop.

## Traps

- **Cut, or Copy and Paste, make the program hang when you close the scene**, and the whole desktop with it. That
  was so each time, also after saving and after emptying the clipboard. Saving works, so save, and
  restart the Acorn afterwards. Placed objects do the same job without this.
- **Deleting an object quits the program without a word**, and what isn't saved is gone.
- **The first face that you draw with the Plane tool inside an object looks wrong**, about five times
  too big and turned round. The numbers and the file are right. Leave the object and come back, and
  it's drawn as it should be. It doesn't happen if you drew a face in Root before.
  A saved object can look the same when you open the scene again and Edit it, or after Make root. Its numbers
  are still right.
- "Convert to mesh" is in the menu and the manual, but it's always grey in this version.
- Joining planes into a mesh can lower a position by one: 50 becomes 49. Splitting the mesh again lowers it
  once more, to 48.
- Top and Bottom stay on for the next extrusion.
- In a screen mode of 16 million colours, F6 draws the lines in wrong colours. In 256 they're right.
- Deleting a colour doesn't unpaint things. They keep the deleted colour.
- The fit tool changes the item before you've typed anything.
- Object, Make root shows a box with just "1" in it. Press OK. It worked: the object that you're in
  is the main one now.
- After a two-sided sweep, the fields for degrees and y shift stay grey for the next sweep too.
  Press the third button twice to get them back.
- Turns are kept from 0 to 359 degrees: -35 becomes 325, and 400 becomes 40. Scales keep three decimals:
  1.2345 becomes 1.234.
- A corner very far away, such as x 100000, is drawn in the wrong place on the screen. The number in the
  file is right.
- Numbers are whole. Joining, sweeping, twisting and tapering cut off the rest, so points move by 1
  to 4 units. Do the exact work last, or move the points back by typing.
- An object can hold 255 items, and names have at most 10 letters.
- Apply writes the turns and scale into the points for good.

## What it's good at

Furniture, stairs, bowls and other things that are put together from the same few parts. Placed
objects and turned shapes are quick to make. Exact work is slower, since every corner has to be
typed.

It has no dimensions, text, curves, hatching or layers.
