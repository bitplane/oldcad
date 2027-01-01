# Using SURFCAM 6.1 (Windows, 1996)

[![A ship's ventilator cowl](pictures/surfcam.png)](https://youtu.be/w8w-7WdeeVw)

SURFCAM is a Windows program by Surfware for drawing parts and cutting them on a milling machine or
a lathe. It's best at curved surfaces, such as handles, bowls and moulds. Its parts are `.DSN`
files.

These notes are from using the demo of version 6.1, from 1996, under Wine. Things that were
only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a ship's ventilator cowl](https://youtu.be/w8w-7WdeeVw) in it.

## Getting it

The demo was on the CD of CHIP Mart 1997,
[DiscMaster item 23262](https://discmaster.textfiles.com/browse/23262/), in the folder
`SurfCam`. It's for demonstration, evaluation and education, and not for commercial work.

The demo draws everything, but keeps most of it to itself:

- It saves only `.DEM` files, which only open in the demo and in the teaching version. They
  are scrambled, so other programs can't read them.
- It doesn't write DXF, CADL, STL or IGES, and it doesn't plot. The file that it leaves behind
  is empty.
- It doesn't keep tool paths.
- In SURFCAM Utilities, everything under DSN Translators > Write (CSF, DES, FST, IGES, VDA, old-format DSN)
  and DSN Utilities > Gear Profiles says "Software Interface Module is not responding": they want the dongle.

It opens `.DSN` and `.DEM` files, and reads DXF and CADL. Its utilities turn IGES files into
`.DSN`. That reader keeps geometry, colour and layer. It drops line style and width, hidden entities'
hidden mark, the unit, colour definitions, text, dimensions and leaders. A `.DSN` that you open shows
in the title bar with the ending `.DEM`, which is what it will be saved as.

## Starting it

There's one set of files for inches and one for millimetres. These notes used inches. Options >
Inches or Millimeter changes over, and the button shows the unit that is set now. The numbers in
a part stay as they are, and **the file doesn't say which unit it's in**.

Under Wine 11, the set-up program crashed, and the files had to be put in place by hand.

## The screen

The menu is a column of buttons on the left. The underlined letter of each works as a key. Esc
goes back. Prompts are in the line at the top.

The box at the bottom left shows the settings. Click a line to change it:

| Line | What it sets |
|---|---|
| color | 0 to 15. 9 is blue, 10 green, 11 cyan, 12 red, 13 magenta, 14 yellow, 15 white |
| view | what you look from: 1 top, 2 front, 3 back, 4 bottom, 5 right, 6 left, 7 and 8 from a corner |
| cview | the plane that you draw in, with the same numbers. 0 is the one that you look at |
| layer | the layer that you draw on |

## Positions

When it wants a place, the menu changes to ways of giving one:

| To give | Choose |
|---|---|
| Any place | Sketch, then click |
| Numbers | Keyboard, or `K`. Then x, Tab, y, Tab, z, Return. Commas don't work |
| The end or centre of something | Endpoint or Center, then click it |
| Where two lines cross | Intersect |
| A distance from another place | Relative *(not tried)* |

X goes right, Y goes up on the top view, and Z comes up out of it.

## Lines and curves

These are all under Create.

| To | Choose |
|---|---|
| Line, rectangle | Line > Endpoints, or Rectangle |
| A run of lines, or one polyline | Line > String, then choose Lines or Polyline. Points, then `D` |
| Round or bevel a corner | Create > Fillet or Chamfer, click both lines. The size is in the prompt line |
| Circle | Circle > Center/Rad, radius, centre |
| Arc | Arc > Center/Rad, radius, start and end angle, centre |
| Curve through points | Spline > Points > Points, with Option on Interpolate. Points, then Done |
| Curve that is pulled by points | the same, with Option on ControlPts |
| Ellipse, spiral or helix | Spline > Ellipse, or Sprl Helix |
| Lay a curve on a surface | Spline > Project, the surface, the curve |
| Dimension | Text/Dim > Linear, end, end, place for the figure |
| Radius, diameter or angle | Text/Dim > Radius or Diameter, click the arc, place. Angular: two lines, place |
| Text | Text/Dim > Text, up to four lines a page (Tab goes on), Height and Angle, Return, then the place |
| Note with an arrow | Text/Dim > Leader, the note, Return, the arrow's point, then click where the note goes |

The text font, romans.shx, showed accented letters, °, ± and ½ as boxes.

An upright circle needs cview 2, 3, 5 or 6.

## Surfaces

These are under Create > Surface.

| To make | Choose |
|---|---|
| A surface through two or more curves | Cross sect > Sections. Click the curves in order, Done |
| One from four curved edges | Cross sect > Grid. Pick all four, Done, method Bicubic |
| One that runs along a curve | Drive curv. The curve, then each section and its place on the curve, Done |
| One that's turned round a line | Revolution > Element. The line, the curve, the angles |
| One that's pulled straight | Extrude |
| One from a grid of heights | Points > Points |
| One between two to four edges | Blend |
| A cylinder, cone, ball, ring, wedge, box or flat piece | Primitives |
| A copy at a distance | Offset. Press Return in both boxes |
| A rounding between two surfaces | Fillet, radius, both surfaces |
| A flat piece with holes, from outlines | Trim Plane > Auto > Visible > Done |

The sections along a curve can change. Circles of 0.35, 0.5 and 0.3 on a bent line make a handle
that swells in the middle.

A surface shows as a net with a small arrow in one corner. The arrow is the side where a rounding
goes, and where the cutter runs. Edit > Surfaces > Side and a click on the surface turn it round.

### Trimming

Composite cuts a surface along a curve that lies on it:

1. Lay the curve on the surface with Spline > Project. A plain circle or line isn't taken. The
   edges of a rounding can be used as they are. The curve is pushed straight at the plane set in
   cview, so set that first.
2. Create > Surface > Composite, the surface, then the curve.
3. Click the side that you want to keep. Done.

## Changing

| To | Choose |
|---|---|
| Delete, and get back | Delete. It has undelete for the last or all |
| Copy or move | Transform > Distance, Rotate or Mirror. Pick, or Visible for all. Copies may not show until you redraw or Fit |
| Turn or mirror it in another plane | set cview first. For a mirror copy, give two points on the mirror line as seen in that plane |
| Cut or join lines | Edit > Trim/break, Join *(not tried)* |
| Measure | Analyze > Distance, or Elements for one object |

There's no other undo, so save often.

## Layers

Layers > Make gives a layer a number and a name. Layers > Set lists them: `V` and `I` are visible
and invisible, and `-` means that you see its objects but can't pick them. To hide some, choose
Invisible and type the first and last number. A click on a name renames the layer.

## Looking at it

| To | Choose |
|---|---|
| Show it all | Display > Fit |
| Zoom, pan | Display > Zoom, Pan |
| Turn it | Display > Rotate, then the arrow keys. Only the net turns, so shade it again afterwards |
| Shade it | Display > Shade > Select > Visible > Done, then Shade |
| Go back to lines | Display > Redraw |

Before shading, set Sort type to **Full** and Shade type to **Smooth** in the Options there. The
quick kind shows facets, and gets surfaces that cross wrong.

System > Clip to DIB copies the picture to the clipboard, without the menus.

## Cutting

NC > NC mode > 3 axis, then Cut and a surface. Click the number beside Tool Library to choose a
cutter, then Return twice. The cutter runs over the surface and leaves its path. Scallop value
sets how high the ridges between the passes can be, so a larger one means fewer passes. To slow
the cutter down, raise "Tool animation wait" in Options > Display. At 1, one pass over a part of
15 inches took five seconds. At 0, the whole part is done in under a second. Esc stops it.

The other kinds, such as pockets, lathes and wire, weren't tried.

## Files

| To | Choose |
|---|---|
| Open, save | Files > Get, Save |
| Start again | Files > New |
| Add another part to this one | Files > Append |
| Read DXF or CADL | Files > DXF > Read, or CADL > Read |

## Traps

- After Append, the part has the name of the file that was added. The next save can overwrite it.
- Menus and boxes remember the last choice. If a click asks for an "ending element", the menu is
  on Chain. Press `S` for Single.
- With cview at 0, changing the view also changes the plane that you draw in.
- Visible picks everything and goes straight on.
- Some number fields, such as Scallop value and the Height and Angle of text, add what you type to
  what's there. Clear them first (End, then Backspace). A double-click may select only one character.
- The cutter's path stays on the screen, even after Redraw. Opening the part again clears it.
- Clicks near a crossing often take the wrong thing. Click where only one line is.
- F1 does nothing. Help > Contents works.

## What it's good at

Shapes that are neither flat nor round: handles, scoops, seats and moulds. A few curves make a
smooth surface, and it looks good when it's shaded. It's slow for plain drawings, and the demo is
only for trying it out, as nothing gets out of it but pictures.
