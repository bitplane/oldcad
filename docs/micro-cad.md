# Using MicroCAD 2.0 (DOS, 1992)

[![A rack for stove wood](pictures/micro-cad.png)](https://youtu.be/ALeB7EV9_BI)

MicroCAD is a small drawing and simple CAD program for DOS by David R. Allaway of Readington,
New Jersey, dated June 1992 and sold as shareware (30 days' trial, then $35). The whole program
is 29 KB. It draws lines, rectangles, circles, ellipses, arcs, text and 3-D boxes, lets you
pick them up, move, resize, group and rotate them, shows front, side, top and perspective views,
measures what you draw, prints, and writes a DXF copy of your drawing.

It has no menus and needs no keyboard except for typing text: everything is done with 32 icons
and the two mouse buttons.

**It saves by itself.** There is no Save command and no file name to type. Drawings are called
`DIAGRAM#.001`, `DIAGRAM#.002` and so on.

There's a [film of drawing a rack for stove wood](https://youtu.be/ALeB7EV9_BI) in it.

## Read this first

- **Both buttons matter.** Most icons do one thing on a left click and another on a right click.
  Point at an icon and the line at the top left tells you both, for example
  `Fill-Unfill / Outline`.
- **A colour icon recolours the current object**, as well as setting the colour for new ones.
  If you draw a line and then click red, that line turns red. To draw a red object after a green
  one without changing the green one, draw the new object first and then click red.
- **Saving happens when you leave a diagram**: when you erase the screen, open another diagram,
  or exit. Until then nothing is on disk. There is no "discard changes": to keep the old version,
  make a copy first (right click on Clone).
- **A click in the drawing area repeats whatever is selected**, including "Video Test" or
  "Print".
- **`MICROCAD.DXF` is overwritten** every time. Rename it if you want to keep it.
- **`MICROCAD.DOC` must be in the same folder** as the program.

## Getting it running

The files are `MICROCAD.EXE`, `MICROCAD.DOC`, `MICROCAD.INF` (one-page summary),
`MICROCAD.ICO` and `MICROCAD.OS2` (icons for Windows and OS/2) and the `BULLETIN` notes on
changes. There is no installer: put them in a folder and run `MICROCAD`.

It needs VGA and a mouse driver. In DOSBox-X both are there already. These settings
work: `machine=svga_s3`, `memsize=16`, `cycles=fixed 20000`, and `autolock=false` with
`mouse_emulation=always` so that the pointer follows the desktop's pointer. For rotating things
by small angles, lower the cycles (see [3-D](#3-d)).

Messages that stop it:

| Message | Meaning |
|---|---|
| `VGA Required.` | no VGA adapter |
| `Download incomplete.` | `MICROCAD.DOC` for this release is missing |
| `Mouse driver not installed.` | load a mouse driver |
| `Insufficient disk space for conversion.` | not enough room to convert diagrams of an older version |

Other errors are only a beep.

On starting, an animated logo plays. Click to jump to the finished logo, and click again to go to
the drawing screen.

## A first drawing

1. Click on the dotted icon, `Grid On-Off`, in the left column. Dots appear 10 units apart and
   new objects snap to them.
2. Click the rectangle icon (`Draw Rectangles / Squares`). Hold the left button where one corner
   of a house wall should be, drag to the opposite corner, and let go.
3. Click the line icon (top left, `Draw Lines`). Drag from the top left corner of the wall up to
   the point of a roof, then from that point down to the top right corner.
4. Draw a door with the rectangle icon, and a window with the circle icon (drag outwards from the
   centre).
5. Click `abc`, click where the label should start, type `MY HOUSE` and press Enter.
6. Click the red colour square. The text, being the current object, turns red.
7. Click `?` (`Find-Grab`), then click on the door's outline. It blinks: it is now the current
   object. Click the hatched icon (`Pattern Fill`) to fill it.
8. Right click on the `Axis Windows` icon (the one with a small "1"). Lines and rectangles are
   labelled with their sizes. Further right clicks change the units and finally remove the labels.
9. Click `C:>`. The drawing is saved and the licence text appears; click again to reach DOS.
10. Start `MICROCAD` again and click the `Review Portfolio` icon (stacked squares, bottom of the
    right column). Your drawing comes back, with its date, time and number at the top right.

## The screen

- **Icons**: two columns down the left side. The selected one is highlighted.
- **Help line**, top left: what the icon under the pointer does; over the drawing, what is
  selected.
- **Date, time and number**, top right: only for a diagram you have opened from disk. New
  drawings show nothing.
- **"Allaway"**, bottom right: the author's signature. It is not printed.
- **Pointer**: an arrow over the icons, a cross in the drawing.

The screen is 640 x 480 and one unit is one pixel at normal zoom. The centre of the screen is the
origin of the coordinates shown in the status panel: X to the right, Y up.

The program starts with a dark teal background and four colours that show as cyan, green, red
and orange. New objects are green.

## All the icons

Rows from the top. "Right" means a right click on the icon, or for drawing tools a right drag.

| Row | Icon help line | Left | Right |
|---|---|---|---|
| 1 left | `Draw Lines` | line | |
| 1 right | `Draw Verticals & Horizontals` | line held level or upright | |
| 2 left | `Draw Circles / Ellipses` | drag: circle | drag: ellipse |
| 2 right | `Draw Rectangles / Squares` | drag: rectangle | drag: square |
| 3 left | `Draw 3D Boxes` | drag: box | |
| 3 right | `Enter Text / Change Font` | text | font 5x7 / 8x14 |
| 4 left | `Fill-Unfill / Outline` | solid fill on/off | outline round a pattern |
| 4 right | `Pattern Fill / Pattern Gallery` | fill, next pattern | gallery and editor |
| 5 left | `Line Types / Arrows` | next line type | arrow heads |
| 5 right | `Semi-Circle` | next part of a circle | |
| 6 left | `Clone Object / Diagram` | copy the object | copy the diagram |
| 6 right | `Move/Resize Object / Move Diagram` | drag: move (right drag: resize) | move everything |
| 7 left | `Erase-UnErase Object / Erase Screen (diagram will be saved)` | erase, bring back | save and clear |
| 7 right | `Find-Grab / Group-Ungroup` | find, grab | find erased; group |
| 8 and 9 | `Color Object / Redefine` (four) | use this colour | change this colour |
| 10 left | `Grid On-Off / Redefine Background` | grid | background colour |
| 10 right | `Overlay-Mix / Reset Colors` | overlay or mixed colours | next colour scheme |
| 11 left | `Spin Left-Right (Object/View)` | spin the object | spin the view |
| 11 right | `Tilt Up-Down (Object/View)` | tilt the object | tilt the view |
| 12 left | `Roll CW-CCW (Object/View)` | roll the object | roll the view |
| 12 right | `Normal (Object/View)` | object back to unrotated | view and zoom back to normal |
| 13 left | `Perspective Min-Max / Cursor Speed` | less/more perspective | mouse speed |
| 13 right | `Zoom In/Out` | zoom in | zoom out |
| 14 left | `Axis Windows On-Off / Dimensions-Units` | four views and status panel | dimensions and units |
| 14 right | `Axis Lines On-Off / Orthographic-Isometric` | axes | projection |
| 15 left | `Print (IBM/Epson 8-pin single-density) / Setup` | print | choose printer |
| 15 right | `Review Portfolio / Diagram Gallery` | next saved diagram | 64 thumbnails |
| 16 left | `Product Info / Video Test` | read the manual | test patterns |
| 16 right | `Return to DOS / File Data` | save and exit | hold: list the objects |

## Drawing

Select an icon, then hold a button in the drawing, drag, and let go. The object grows as you
drag, and the last one drawn is the **current object**: the one that colour, fill, erase, move,
clone and the rest act on. The selected tool stays selected, so just drag again for the next.

- **Line**: drag from one end to the other.
- **Level or upright line**: drag from either end; the line follows whichever direction you move
  furthest.
- **Rectangle**: drag between opposite corners with the left button. The right button keeps it
  square.
- **Circle**: left button, start at the centre and drag outwards. A box round it shows while you
  drag.
- **Ellipse**: right button, start at one side and drag across.
- **3-D box**: drag between opposite corners of the front view. The box always gets a square base:
  its depth equals its width, half in front of the screen plane and half behind. For a box that
  is not as deep as it is wide, draw it with the depth you want and then resize the width.

A diagram holds about 1,500 objects. There are no point, polygon or freehand tools.

### Text

Click `abc`, click at the **bottom left** of where the text should go, type, and press Enter or
click. A solid bar marks the space while you type. Backspace deletes. To put text exactly,
type it anywhere and move it afterwards.

Right click the `abc` icon to change between the 5x7 and 8x14 fonts. This changes the current
text too. Text cannot be edited once entered: erase it and type it again.

## Choosing an object

- **Click `?`** again and again: each click makes another object current and blinks it. Hold the
  button to keep it flashing. A group blinks as one.
- **Click `?`, then click on the object** in the drawing. It blinks. Be exact: the middle of the
  cross must be on a line. Hold for a second in a crowded drawing. While it blinks you can drag
  it somewhere else.

## Moving, resizing and copying

- **Move**: click the four-arrow icon, then hold the left button anywhere and drag. The current
  object follows.
- **Resize**: same icon, but drag with the **right** button. The object's second end (where you
  let go when you drew it) follows the mouse, so this changes length, angle and shape. A circle
  or ellipse keeps its centre while its width and height change, so resizing a circle sideways
  turns it into an ellipse.
- **In depth**: while holding the left button, press the right as well. Pull the mouse towards
  you to bring the object out of the screen, push it away to send it in. This works for copying
  too.
- **Copy**: click `Clone`, hold the left button anywhere and drag; the copy follows and the
  original stays. The copy becomes current. A click without moving puts the copy exactly on top;
  in mixed-colour mode the two then cancel out and disappear until you recolour one.
- **Move the whole diagram**: right click the four-arrow icon, then drag. Right click `Normal` to
  put it back.

## Erasing and bringing back

Click the crossed-out square to erase the current object. Click it again to bring it back.

For something erased earlier, **right click `?`**: each click blinks another erased object. Then
left click the erase icon to restore it. Erased objects are kept in the file, even after you
leave the program, until the diagram is so full that the oldest are dropped.

If dimensions are showing, the first click on erase removes that object's dimensions and the
second removes the object; a third brings both back.

## Groups

1. Click `?`, then **right click** (hold until it blinks) on the first object.
2. Right click and hold on each further object. All members blink together.

The group then moves, copies, recolours, fills, rotates and erases as one. To add a member later,
click the group with the left button, then right click the new object.
To start a second group, first left-click an object outside the first group; otherwise the objects you
hold with the right button join the first one, even after choosing Find again. To **remove** one, click
it with the left button (the group blinks), then right click and hold on it.

You cannot add or remove members while the object or the group is rotated: put them back to
normal first.

## Colour, fills and line styles

**Colours.** Four at a time. A left click on a colour square sets the colour for new objects and
recolours the current object or group.

**Changing a colour.** Right click its square: 64 colours appear. Left click one. For finer
choice, *right* click a colour to see 64 variations of it (4,096 colours in all); left click one,
or right click to go back. Everything drawn in that colour changes. Right click the grid icon to
choose the background the same way.

**Colour schemes.** Each right click on the `Overlay-Mix` icon gives the next of four: bright on
dark grey, dark on light grey, dark on white, bright on black. They replace your own colours. The
colours are saved with each diagram.

**Mixed or overlaid colours.** Normally colours mix where objects cross. A left click on
`Overlay-Mix` makes them cover one another in a fixed order instead (a red fill then hides a
green one where they overlap, instead of showing yellow); click again to mix.

**Solid fill.** The black-rectangle icon fills the current rectangle, square or circle; click
again to empty it. Filled circles need a 386 or later. A fill is not shown while the
object is rotated.

**Pattern fill.** The hatched icon fills with a pattern; click again for the next. Right click it
for the **pattern gallery**, 64 squares: the patterns and their reverses, blank and solid. Left
click one to apply it. The solid-fill icon reverses the pattern of a filled object; a right click
on the solid-fill icon draws or removes an outline round a patterned rectangle.

**Pattern editor.** In the gallery, **right click** a pattern (not blank or solid). You get its
8 x 8 dots with the pattern and its reverse beside them. Left click dots to switch them; right
click to finish. The changed pattern is stored in the diagram.

**Line types.** Each left click on the dashed-arrow icon gives the current line, rectangle or box
the next style: dashed, hidden, center, phantom, dot, dash-dot, border, divide, then solid again
(names from the manual).

**Arrows.** Right click the same icon with a level or upright line current: an arrow at the
right or top end, then at the other end, then both, then none. Slanted lines take none.

**Arcs.** With a circle or ellipse current, each click of the half-circle icon steps through:
full, top half, bottom half, right half, left half, upper right quarter, lower right, lower left,
upper left, full.

## The grid, zoom and perspective

- **Grid**: dots 10 units apart, centred on the screen's centre. New objects snap to them.
  Turning the grid on turns the four view windows off, and turning the windows on turns the grid
  off. The grid is not saved with the diagram: turn it on again after starting.
- **Zoom**: left click doubles the size, up to 8X; right click on the zoom icon halves it, down to
  1/8. It zooms about the centre of the screen, so move the diagram first to look at another part.
  Zooming also changes the strength of the perspective.
- **Perspective**: the icon switches between full perspective and a much flatter, "telephoto"
  view.

## Measuring

**Axis Windows** (left click) divides the screen into front, side and top views at 1/4 scale
and the large 3-D view, with a status panel below: cursor X and Y, scale, the current object's
X, Y, Z, height, width, depth, length, slope, area, roll, tilt, spin, and the projection
(`PERSP`, `ORTHO`, `ISO`). The figures follow as you draw or drag, so this is how to make things
an exact size. Text is not shown in the small views.

A line's position is its left end, a rectangle's its upper left corner, a circle's its centre.

**Dimensions** (right click the same icon) write sizes on lines, rectangles and boxes, and step
through:

| Right click | Units | A 199-unit line reads |
|---|---|---|
| 1 | whole units | `199` |
| 2 | tenths | `19.9` |
| 3 | feet and inches (1 unit = 1 inch) | `16'7"` |
| 4 | inches and sixteenths (1 unit = 1/16") | `12 7/16` |
| 5 | off | |

Zooming changes how big things look but not their dimensions, so use it to set the scale of a
drawing. The range for one object is 1 to 432 units at normal zoom, 8 to 3,456 at 1/8 and 1 to
54 at 8X.

## 3-D

Objects are flat shapes on the screen plane, except boxes; any of them can be moved in depth and
rotated.

**Rotating an object.** A click on Spin, Tilt or Roll turns the current object or group about
its centre, one degree at a time, and keeps going as long as the button is down. On
a fast machine even a short click is many degrees: in DOSBox-X at 20,000 cycles a quick click
turned an object about 20 degrees, at 1,000 cycles 2 or 3. Press the right button while holding
the left to reverse. A left click on `Normal` puts the object back. The angles are
not reduced to 0-359: after several turns the panel can show a figure such as 987. Turn the
view windows on to watch the angle.

**Turning the view.** The same three icons with the **right** button turn the viewpoint round
the X, Y and Z axes without changing the objects. Right click `Normal` to return to the front,
normal zoom and position.

**Projections.** Right click the axis lines icon to step through perspective, orthographic and
isometric. "Orthographic" draws depth slantwise at 45 degrees. In orthographic and isometric,
view rotations and perspective are ignored.

**Turning the whole drawing by 90 degrees.** With the view windows on, click **in the side
view**: the drawing turns to show its left side, then back, right side, front. Click **in the top
view** for top, back (upside down), bottom, front. The right button goes the other way. Unlike
turning the view, this changes the objects' coordinates, so you can then draw on that face.

## Saving, opening and copying diagrams

- A diagram is written when you **right click the erase icon** (which gives you a clean screen),
  when you open another, and when you exit. A change of view, windows, units or colours is saved
  with it.
- A new diagram takes the number after the highest one in the folder.
- **Review Portfolio**, left click: the next diagram in order. Both buttons together run through
  them quickly.
- **Diagram Gallery**, right click: up to 64 small pictures on black, without text. Click one to
  open it, or right click for the next 64.
- **Copy a diagram** (or keep the version before a change): open it and **right click Clone**.
  The original is saved, the date and number vanish, and what you do next goes into a new file.
- To delete or rename a diagram, use DOS.

Diagrams made by versions 1.x are converted when 2.0 first runs.

## Files and settings

| File | What it is |
|---|---|
| `DIAGRAM#.nnn` | one diagram, in the current folder (usually a few hundred bytes) |
| `MICROCAD.DXF` | DXF copy of the last diagram shown |
| the print file you named | printer data, added to at each print |

There is no settings file. Units, projection, view angles, zoom, axis lines, view windows,
colour mode and the palette are part of each diagram, so they come back when you open it.

## Printing

Right click the printer icon until the help line shows your printer:

| Help line | Output |
|---|---|
| `IBM/Epson 8-pin single-density` | landscape, 60 dpi |
| `Epson LQ 24-pin double-density` | landscape, 120 dpi |
| `HP LaserJet - Portrait` | 75 dpi |
| `HP LaserJet - Landscape` | 75 dpi |
| `HP PaintJet 16-color encoded` | portrait, 16 colours, 90 dpi |

Then left click it to print. Output goes to `LPT1`, or to whatever you name on the command line.
A file is added to each time you print, so delete it between jobs. The program cannot
tell whether the printer type is right.

## DXF export

`MICROCAD.DXF`, in AutoCAD Release 11 form, holds the diagram you last had on screen; it is
written when you leave. What it contains depends on the view windows:

- **Windows on**: true 3-D. View rotations and projection are ignored, and dimensions are left
  out.
- **Windows off**: a flat picture of the diagram as you see it, with dimensions written as text.

Coordinates have the origin at the centre of the screen, Y up. The four colours become layers
`COLOR1` to `COLOR4`; line types keep their names; each group becomes a block (`GROUP1`, ...).
Erased objects are left out.

| Object | Flat export | 3-D export |
|---|---|---|
| line | LINE | LINE |
| rectangle | 4 LINEs | POLYLINE |
| filled or patterned rectangle | SOLID | 3DFACE |
| circle | CIRCLE | CIRCLE |
| rotated circle, any ellipse | POLYLINE | POLYLINE |
| arc | ARC | ARC |
| box | 12 LINEs | 6 3DFACEs |
| text | TEXT | TEXT |

Arrow heads come out as extra lines. Patterns themselves are not exported. In isometric mode,
circles are polylines in a flat export. MicroCAD cannot read DXF back.

## Command line

    MICROCAD [/printer] [=export]

`/` names the printer device or print file (for example `/LPT2` or `/PLOT.PRT`); `=` names the
DXF file (for example `=HOUSE.DXF`). Either may include a path, up to 33 characters.

## Other things

- **Manual on screen**: left click the lines icon (`Product Info`) for `MICROCAD.DOC`, one page
  per click; right click in that mode to page back.
- **Video test**: right click the same icon for a black and white resolution pattern, again for
  a colour saturation chart, again for grey and colour ramps, again to return.
- **File data**: **hold** the right button on `C:>` to see every object in hexadecimal
  (type, coordinates, mode, rotations; `=` marks the current one) and the diagram's settings.
  Release to close.
- **Mouse speed**: right click the perspective icon for half speed, again for double, again for
  normal.

## File format

Section 8 of `MICROCAD.DOC` describes it. In short, all numbers are little-endian 16-bit words,
in three parts:

1. **Settings**, 46 bytes, starting with the word 46: current object, diagram shift, units and
   projection, year, day and month, minute and hour, colour mode and file type (2), view tilt,
   spin and roll, perspective and zoom, axis lines and windows, and the palette.
2. **Objects**: a length word, then 22 bytes per object, then the byte `FF`. Each record holds
   group and type, the two corner or end points (in the order Y, X, Z; screen units, Y down,
   from the top left), a word of line type, fill, arrows, arc part and colour, and tilt, roll and
   spin. Types: 2 line, 3 circle/ellipse, 4 rectangle, 6 text, 8 box, `1C` redefined colour,
   `1F` edited pattern; bit 7 marks an erased object. For text the last coordinate is the offset
   of the string.
3. **Text**: a length word, then the strings, each ending in a zero byte.

Note the order of the rotations: the settings part has tilt, spin, roll, but an object record
has tilt, roll, spin. The manual also lists type 1, a point, which no icon draws.
