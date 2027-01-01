# Using X-CAD Designer 1.0 (Amiga, 1989)

[![The bottom board of a stove bellows, with dimensions](pictures/x-cad-designer.png)](https://youtu.be/Q6SiQJpAi5E)

X-CAD Designer is a two-dimensional drafting program for the Amiga. Its title line reads
"X-CAD Designer Release 1.0 Copyright (C) 1989 Cadvision International." You draw in real
units on a sheet of a standard size, by typing commands, by picking them from menus, or both.
Drawings are `.xdr` files. It plots to HPGL, Epson and IFF files. It has no DXF.

The disk has no help files and the program has no help command. The command and option words
here are the program's own, from its option boxes. The program was sold with a dongle.

There's a [film of drawing the bottom board of a stove bellows](https://youtu.be/Q6SiQJpAi5E) in it.

## Starting it

- From Workbench, double-click **MedRes** (640 pixels wide, no interlace) or **HiRes**
  (interlaced).
- From a Shell, the disk's `s/startup-sequence` shows what's needed: assigns for `XSLOVLY:`,
  `XSPOVLY:`, `XSMODS:`, `XSFONTS:`, `XSDATA:`, `DRAWINGS:`, `SYMBOLS:` and `MENUS:` to the
  drawers of those names, `T:` to `RAM:`, then `stack 10000` and `XCadDesigner`
  (`XCadDesigner interlace` for the tall screen).
- The file `S:XcadDesigner-startup` holds commands that are run at the start. As supplied it
  puts up the button strip and makes an ISO A3 sheet.
- Use a PAL screen. On an NTSC screen the command line is cut off at the bottom.

## The screen

- **Title bar**: the drawing's name, or "No drawing active." for a new one.
- **Drawing area**: the white sheet, with a red cross for a pointer.
- **Console**: the window below, where commands are typed (`command:`) and answers printed.
  It can be moved and resized like any window. Make it bigger to read long listings.
- **Status bar**: Layer, Viewport, Height, Width, Units and free memory.
- **Button strip** on the right: SHEET, GRID, LINE, RECT, PARA, CIRCLE, HATCH, TRIM, STRETCH,
  MOVE, MO-COPY, MIRROR, MI-COPY, ROTATE, RO-COPY, ZOOM, ZO-ALL, SCROLL, REDRAW, DELETE. Each
  types the start of a command for you.

## How a command works

```
VERB NOUN options : positions   Return
```

For example, `draw circle radius 20:x 150 60 ` and Return draws a circle.

- Words complete themselves. Type the start of a word and press the space bar, and the rest is
  filled in. The console shows the shortest accepted form in capitals: `DRaw CIrcle`.
- A letter that fits no word is refused. Watch the console, because a short word can turn into
  another one: `draw line string:` becomes `DRaw LIne T:`, a tangential line.
- A space also ends a number.
- `:` ends the options and starts the positions. The **Action** button is the same as `:`.
- After picking objects to move, copy, mirror, turn or scale, type another `:`.
- In the console, `x` means that a position or object was taken. `\` means that nothing was
  found there, or the place is off the sheet.
- After some spaces a panel opens or part of the program loads from disk. **Wait for it before
  typing on**, or letters are lost.

### The option box

While a command is typed or picked, a box at the top left has **Return**, **Action**, **Rub
Last** and **Quit** buttons, beside a panel of the options that the command takes (greyed ones
aren't allowed at that moment). Click options instead of typing them. A number option opens a
keypad, "Enter a real value": end the number with its `space` button.

While positions are being given, the buttons are **Return** (finish), **Next** (end this chain
and start another), **Rub Last** (take back the last point) and **Quit**. Ctrl-Q is the same as
Quit.

### Menus

Hold the right mouse button on the menu bar. Choosing a command types it and opens its option
box. To draw a circle of radius 20 by mouse: Draw, DRAW CIRCLE, RADIUS, `2` `0` `space` on the
keypad, the Action button, click the centre, Return.

## Positions

At the "Location" prompt, click, or type a position word, a space and any numbers. Lengths are
in the sheet's units, or the view's. X runs right and Y up, from the bottom left corner.

| Word | Meaning | Example |
|---|---|---|
| `x 100 50 ` | that place. Give X, then Y | |
| `ix 40 0 ` | distance across and up from the last point | `x 20 150 ix 40 0 ` ends at 60,150 |
| `iy 30 ` | distance up from the last point | |
| `end ` | the end of a line near the click | |
| `mid ` | the middle of a line near the click | |
| `org ` | the centre of a circle or arc | |
| `intof ` | where two objects cross: click one (`.` appears), then the other | |
| `generate ` | both ends of the clicked line | |
| `chainloc ` | the ends of a chain of lines | |
| `loc ` | back to free points | |
| `lorg ` + point | set a local origin (a red corner mark) | `lorg x 100 100 ix 7 7 ` gives 107,107 |
| `ia 90 ` | the last point turned 90 degrees about the local origin (0,0 if none) | 150,100 about 100,100 gives 100,150 |
| `ref ` + point | the point that the next `ix` is measured from | `ref x 200 150 ix 5 5 ` gives 205,155 |
| `xlock `, `ylock ` + point | later clicks take that X, or that Y | |
| `nolock ` | end the locks | |
| `gridon `, `gridoff ` | snapping for clicks, see Grid | |
| `scr ` | scroll in the middle of a command: click from, click to | |

**A position word stays in force.** After `end `, every later point, clicked or typed, is read
as "the end of what is here", and gets `\` in empty space. Type `loc ` or press Next to draw
freely again.

Locks don't change typed coordinates.

### Picking objects

At an "Entity" prompt, click an object, or type:

| Words | Picks |
|---|---|
| `window x 0 0 x 50 210 ` | what lies wholly inside the box (two corners, typed or clicked) |
| `window outside ` | what lies wholly outside it |
| `window cross ` | what crosses its edge |
| `window include line ` | only lines in it |
| `chainent ` | a whole joined outline |

The console says how many were found.

## A first drawing, from empty sheet to file and plot

Type each line, wait where a panel opens, and press Return where it says so. Spaces matter,
including the one after the last number.

1. `define sheet iso a4` Return. The sheet is now 297 by 210 mm.
2. `draw line rectangle:x 40 40 x 200 140 ` Return.
3. `draw circle radius 20:x 120 90 ` Return.
4. `draw line font style 7:x 30 90 x 210 90 ` Return: a dash-dot centre line.
5. `draw text text "PLATE" parameters height 10:x 40 150 ` Return.
6. `draw dimension type horizontal:x 40 40 x 200 40 x 120 25 ` Return: the two ends, then
   the place of the figure.
7. `save drawing` Return. A panel lists `DRAWINGS:`. Click in **Filename**, type `first`,
   press Return, click **OK**.
8. `plot hpgl to drawings:first.hpgl` Return. A box says "Maximum required plotting area is:
   297 x 210 MM." Click **OK**.
9. `close drawing quit` Return, and **OK** in the box.
10. `open drawing` Return, click `first.xdr` in the list, click **OK**. The title bar now
    reads `DRAWINGS:first`.

## File menu

| Command | Syntax and notes |
|---|---|
| Save | `save drawing` Return opens the file panel. `save drawing name drawings:first` names the file in the command. Give the drawer: without `drawings:` the file goes into the program's own drawer. `.xdr` is added. `nographics` is another option. |
| Open | `open drawing` Return, or `open drawing name drawings:first`. Over a drawing that's in memory it asks "The current drawing will not be saved." |
| Close | `close drawing` asks for a name to save under. `close drawing quit` throws the drawing away, after asking. Also `name`, `nographics`. |
| Button strip | `close menustrip` removes it, `open menustrip name menus:tutorial` puts it back |
| Leave | `exit xcad`. It warns that the current drawing will not be saved, then asks "OK to save window the current window configuration?" (the windows' places). **CANCEL** leaves without saving them. |

## Sheet

`define sheet` takes `iso` (A0 to A4), `bs`, `ansi` or `custom`, then `vertical` for portrait.
`custom` takes `width`, `height` and `units` (`millimetres`, `centimetres`, `metres`,
`kilometres`, `inches`, `feet`, `miles`), as in
`define sheet custom width 500 height 300 units millimetres`. Define the sheet before drawing.

## Draw menu

Most of these take `layer N` and `font ...` (see Line styles).

| To draw | Syntax | Then give |
|---|---|---|
| Line | `draw line:` | start, end; more pairs, Return |
| Rectangle (four lines) | `draw line rectangle:` | two corners |
| Parallel line | `draw line parallel 10:` | the line, the side, start, end |
| Line at an angle | `draw line angle 30 length 60:` | the line to measure from, the start |
| Perpendicular | `draw line perpendicular:` | the line, start, end |
| Line touching two circles or arcs | `draw line tangential:` | click the outline of each, Return |
| Joined line, one object | `draw string:` | points, Return |
| Closed outline | `draw string closed:` | corners, Return. The first is joined to the last |
| Rectangle, one object | `draw string rectangle:` | two corners |
| Solid polygon | `draw polygon:` | corners, Return. It is filled |
| Smooth curve | `draw spline:` or `draw spline closed:` | points to pass through, Return |
| Circle | `draw circle radius 20:` or `diameter 40:` | centre |
| Circle touching two lines | `draw circle radius 15 tangential:` | the two lines |
| Concentric circle | `draw circle parallel 5:` | click on the circle's outline, then the side |
| Arc | `draw arc radius 20 startang 0 endang 90:` | centre. Angles are degrees anticlockwise from the right |
| Concentric arc | `draw arc parallel 5:` | click the arc, then the side, Return |
| Ellipse | `draw ellipse majordiam 50 minordiam 24:` | centre. `startang 0 endang 180` draws part of it; `rotate 30` turns it anticlockwise |
| Fillet | `draw fillet radius 10:` | two lines, which are trimmed to it. `draw fillet radius 10 notrim:` leaves them |
| Point | `draw cpoint:` | places; each gets a small cross |
| Arrowhead | `draw arrow:` | the tip, then a point for its direction. `arrowhead open` (or `closed`, `filled`), `length 10`, `ratio 2` shape it; `extension` adds a tail from the tip to the second point (a number after it made no difference) |
| Hatching | `draw xhatch distance 5 angle 45:chainent ` | click the outline, then `chainent ` and click each hole, Return |

### Line styles

After `font`, in draw commands and in `change font`:

- `style N`: 1 fine dots, 2 dots, 3 short dashes, 4 long dashes, 7 dash-dot.
- `weight N`: thicker lines (3, 5).
- `width N`: a hollow band N wide; add `filled` to make it solid.
- `spacing N`.

`arrowhead` opens a small box of choices: wait for it, then type the choice or click it.

## Text menu

| To | Syntax |
|---|---|
| Write text | `draw text text "HELLO" parameters height 10:` then the place |
| Label with an arrow | `draw label arrowhead filled text "Hole" parameters height 6:` arrow tip, bend, end of tail, Return |
| Edit the words | `edit text:` pick, Return; change them in the TEXT EDITOR box, **OK** |
| Change its shape | `change text height 14:` pick, Return, Return |
| Set the defaults | `select text parameters height 12` (any of the words below), or copy them from some text: `select text entity:` pick, Return |
| Read the settings | `list text` |

Text parameters are `height`, `width`, `angle`, `slant`, `spacing` (`proportional`,
`uniform`), `linespacing`, `justify` (`left`, `centre`, `right`) and `font` (`style`,
`weight`). With `justify centre` or `right`, the point you give is the middle or the right
end of the line of text. The one typeface is STANDARD. Out of the box, text is 6 high and
4 wide, left justified.

Of the accented letters and signs tried, the typeface draws Å £ ° ± and leaves out é è ü ñ ß (they
are still in the file). Don't give an empty text: after `text ""` the program goes on asking "Enter
a text value" and takes what you type next as part of it.

`draw text text "BOXED" rectangle:` takes two corners, and sizes the text to fill the box.

## Dimension menu

`draw dimension type T:` then the positions:

| Type | Give |
|---|---|
| `horizontal`, `vertical` | first end, second end, place of the figure |
| `linear` | the same; measured along the line |
| `angular` | the corner, the end of one leg, the end of the other, place of the figure |
| `diametric`, `radial` | click the circle or arc, then the place of the figure |

The type is horizontal if none is given. Use `end ` before the clicks to catch line ends, and
`loc ` before the place of the figure.

### Dimension settings

The same words go in three places: `draw dimension dimparams SETTING type horizontal:` (this
dimension only), `select dimension parameters SETTING` (the default from now on) and
`change dimension SETTING:` (click the dimension, Return, Return).

| Setting | Values | As supplied |
|---|---|---|
| `suppresslead` | `first`, `second`, `both`, `none` | none |
| `leadgap`, `leadext` | gap from the object, extension past the arrow | 2, 4 |
| `arrowhead` | `closed`, `filled`, `open`, `dash`, `none`; then `length N ratio R` | closed, length 5, ratio 2.5 |
| `text position` | `horizontal`, `align`, `manual` | align |
| `text precision` | decimal places: `text precision 1` shows 50.5 | 3 |
| `text trailzero` | `on`, `off` | on |
| `text format` | `decimal`, `imperial`; `fractions 16` | decimal |
| `font` | `style`, `weight` | |

`textparams` sets the figure's `height`, `width` and other text parameters. `explode` draws the
dimension as loose lines and text. `explode dimension:` does the same to one already drawn.
`list dimension` prints the settings.

## Edit menu

Pick, then `:` where a second step follows.

| To | Command and prompts |
|---|---|
| Delete | `delete entity:` pick, Return |
| Undo the last edit | `undo last` |
| Move | `move entity:` pick `:` from, to |
| Copy | `move entity copy:` pick `:` from, to |
| Mirror | `mirror entity copy:` pick `:` two points on the mirror line. `notextmirror` keeps text readable |
| Rotate | `rotate entity copy angle 30 ntimes 3:` pick `:` centre. `notextrotate` |
| Scale | `scale entity scale 2:` pick `:` origin. `notextscale`, `nodimscale`, `nofontscale` |
| Stretch | `stretch window:` two corners, then from, to |
| Trim to a cutting line | `trim entity against:` the cutter, then the other line **on the part to throw away** |
| Trim two lines at their crossing | `trim entity intersection:` click each **on the part to throw away** |
| Give a line a length | `trim entity length 20:` click the line near the end that is to move, Return |
| Break a line in two | `break entity:` click the line, give the "Break point", Return |
| Change line style | `change font style 3 weight 3:` pick, Return, Return |
| Change hatching | `change xhatch distance 10 angle 135:` pick, Return, Return |

`move`, `mirror`, `rotate` and `scale` also take `activelayer`.

## Symbol menu

| To | Command |
|---|---|
| Make a symbol | `define symbol name symbols:peg :window x 180 40 x 220 80 :` then its handle point, Return |
| Place it | `draw symbol name symbols:peg :` places |
| Place it turned or scaled | `draw symbol name symbols:peg parameters mirrorx scale 1.5 angle 30 :` |
| Change one placed | `change symbol scale 0.5:` pick its handle, Return, Return (also `angle`, `mirrorx`, `mirrory`, `nomirror`) |
| Break it into plain objects | `explode symbol:` pick, Return |
| Redraw one from its file | `update symbol :` pick its handle, Return |

Symbols are `.sym` files in `SYMBOLS:`. A placed symbol shows a small mark at its handle: pick
it there. `mirrory` flips a symbol left to right. `draw symbol` parameters also include
`abslayer` and `explode`.

When one `draw symbol` command places a symbol more than once, only the first goes on the active
layer. The later ones go on layer 1. Give one command for each to keep them on your layer
(`verify entity headeronly:` shows an object's layer).

To change a symbol, draw the new shape and define it again under the same name (it asks "OK to
overwrite?"), then `update symbol` each placed one. Scale and angle are kept.

## Layers

Layers are numbered 0 to 255. Layer 0 is active at the start.

| To | Command |
|---|---|
| Draw on a layer | `select layer layer 1`, or `select layer name pipes` |
| Name the active layer | `define layer name pipes active` |
| Colour a layer | `select laycolour colour 2 layer 1` |
| Move objects to a layer | `change layer layer 2:` pick, Return, Return |
| Show some layers only | `echo layer colour 2`, `echo layer excluding layer 1`, `echo layer none` |
| Show everything | `echo layer all` |
| See the state | `list layer`; `list layer used` adds the layers that hold something; `list layer colour` lists the layers of each colour |

If the screen doesn't change after `echo layer`, give `redraw display`. Which layers were hidden
is not brought back by opening: a drawing saved with layers hidden opens with all of them shown. `echo layer` also takes `including`,
`name` and `layer`; `define layer` takes `echoed`.

The colours are 0 black, 1 white, 2 red, 3 blue, 4 grey, 5 magenta, 6 pink and 7 green.

## View menu: views with their own scale

A drawing is a sheet, which can carry views (viewports), each with its own scale and units.

- `define viewport name plan scale 50 units metres :` then two corners on the sheet and the
  view's origin, Return. A dashed frame shows it.
- `select viewport viewport plan :` draws in the view; `select viewport sheet` goes back to
  the paper. Coordinates typed in the view are in its units, and the status bar shows its size.
- `move viewport:` click inside it, then from and to, Return. There is no second colon.
- `delete viewport viewport plan :` removes the view **and what is in it**.
- `list viewport` prints size, units, scale and origins.

## Display menu

| To | Command |
|---|---|
| Zoom | `zoom window:` two corners; `zoom up`, `zoom down`, `zoom all` |
| Scroll | `scroll window right` (or `left`, `up`, `down`); the picture moves that way |
| Redraw | `redraw display` |
| Colours | `change colours` Return: a box with RED, GREEN and BLUE sliders for the eight colours, **OK** or **CANCEL** |
| Settings | `select environment` |

`select environment` has `undo` (`undo list` prints the size of the undo buffer, 64K as
supplied; `undo buffersize` sets it), `autoreturn on` or `off`, and `borders on` or `off`.

### Grid

- `select grid size 10` sets it and draws its dots. `xpitch` and `ypitch` set the two
  spacings separately.
- `select grid size 10 iso xaxis 30` makes an isometric grid. Give `size` first.
- `echo grid on` and `echo grid off` show and hide it. `list grid` prints the pitch.
- **Clicks snap to the grid while it is shown.** Typed coordinates never snap. `gridoff `
  before a click gives a free point.

## Verify menu

| To | Command |
|---|---|
| Distance | `measure distance:` two points. Prints the distance, delta x and delta y |
| Angle | `measure angle:` two points. Prints the angle of that direction |
| Area | `measure area:` the corners of the shape, Return; or `measure area entity:` click a circle, Return. Prints "This area = ... square millimetres." |
| Look inside an object | `verify entity:` pick, Return. Prints type, viewport, layer and all its numbers. `verify entity headeronly:` prints the heading only |

## Plot menu

Give the file after `to`, for example `plot hpgl to drawings:p1.hpgl`, and Return.

| Command | Options | What you get |
|---|---|---|
| `plot hpgl` | `to`, `penspeed N`, `scale N`, `origin`, `rotate`, `shadepitch`, `nofill`, `mono` | 40 plotter units per mm, full size |
| `plot epson` | `to`, `density` (`high` or `low`), `scale N`, `rotate` | low: 8-pin graphics, 72 dots per inch, full size. high: 24-pin, 180 dots per inch |
| `plot iff` | `to` | a picture of the screen as it is, console and buttons included, not to scale |
| `plot preferences` | `source screen` or `drawing` | a printout through the Amiga's Preferences printer |

- `rotate` takes no number: it turns the plot a quarter turn anticlockwise.
- `origin` asks LOWER_LEFT or CENTRE.
- A large Epson plot can fail with "Failed on creating plot file." Use `scale 0.5`.

## Settings

The startup file (`S:XcadDesigner-startup`) is a list of commands. Change its
`define sheet iso A3` to `define sheet iso A4` to start with that sheet, or add `select`
commands of your own.

A button strip is a text file in `MENUS:`. Each button is a line with a colon and the label,
followed by the text to type in quotes. A line added to `menus/tutorial` adds a button:

```
:CPOINT"draw cpoint:"
```

The text between the quotes can run over several lines; each line end is a Return, so one button
can run several commands. The startup file works the same way and can make a whole drawing:
one command to a line, positions and all, an empty line for a further Return, and
`close drawing name drawings:first` to save and close without a question.

## Files

| File | What it is |
|---|---|
| `name.xdr` | a drawing, in `DRAWINGS:` |
| `name.sym` | a symbol, in `SYMBOLS:` |
| `menus/tutorial` | the button strip |
| `xsfonts/STANDARD` | the typeface |

### Inside a drawing file

- Big-endian. The file starts with `ACDR` and the version 100 as a 16-bit word. The number of
  records is at byte 6, and the file's length less 16 at byte 10.
- A layer's colour is the byte at 52 plus the layer number (`0x82` red, `0x83` blue). A palette
  of nine `0RGB` words starts at byte 318.
- Each object's kind is byte 7 of its header: `0x43` joined line, `0x44` circle or arc, `0x45`
  ellipse, `0x46` point, `0x47` polygon, `0x48` line, `0x49` spline, `0x4a` hatching, `0x4b`
  text, `0x4d` dimension, `0x4e` symbol.
- A rectangle is four lines. A label is a polygon, a joined line and a text.
- Hatching stores its boundary rings, spacing and angle. A dimension stores its type, the
  picked points and its settings, but not the figure.
- A symbol file starts with `ACSY`.

The younger program X-CAD 2000 uses the same kind of file. This program opened a drawing made
by X-CAD 2000 3.1.

## Traps

- One `draw symbol` command with several places puts all but the first on layer 1.
- Letters typed while a panel opens are lost. A lost letter can change the command.
- A position word stays in force until `loc ` or Next.
- `scr ` is scroll, not screen. If the drawing area is black, the sheet has been scrolled out
  of sight: `zoom all`.
- `close drawing quit` and `open drawing` wait in an OK/CANCEL box and take no typing until it
  is answered.
- "X-CAD DATABASE ERROR 1000: Attempt to move or create an entity outside of its viewport
  extents." means something would reach off the sheet or view, such as a scaled symbol or a
  dimension's figure near the edge. Click CONTINUE.
- "Insufficient locations entered" after `stretch window` is harmless.
- The title bar can show odd characters after hatching, dimensions or plotting. The drawing
  isn't harmed.
