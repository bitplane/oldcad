# Using X-CAD 2000 (Amiga, 1995)

[![A wind pump from the front and the side, with dimensions](windpump.png)](https://youtu.be/cnmJWEe4sgk)

X-CAD 2000 is a CAD program for the Amiga, from 1995. It's two programs: `Xcad2000`
draws flat, on a sheet of paper, and `xcad20003D` makes wire models. Its drawings are
`.xdr` files and its models are `.x3d` files.

These notes are from using release 3.1, as it came with the magazine. Things that were
only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a wind pump](https://youtu.be/cnmJWEe4sgk) in it.

## Getting it

CU Amiga gave away both parts on cover disk 144, in November 1996, and again on its
[Super CD-ROM 6](https://discmaster.textfiles.com/browse/1105/CU%20Amiga%20Magazine%27s%20Super%20CD-ROM%2006%20(1996)(EMAP%20Images)(GB)(Track%201%20of%204)%5B!%5D%5Bissue).
An older version with only the flat part, X-CAD Designer, was on cover disk 96.

## Starting it

From an Amiga shell, in the drawer that it's installed in:

```
stack 60000
run >NIL: <NIL: Xcad2000 INTERLACE
run >NIL: <NIL: xcad20003D colours 16
```

- With `INTERLACE` the flat part is 640x512. Without it, it's 640x256 with tall pixels.
- The flat part always has 8 colours.
- The 3D part takes `LORES`, `MEDRES`, `NTSC`, `PAL` and `CUSTOM w h` too *(not tried)*.
- The 3D part says "NO DONGLE found !" when it starts, and carries on. Its plotter output
  does need one.

## The flat part

There's a white sheet with a red cross for the pointer, a console for commands below it,
and a status bar with the layer, sheet size and units. The small gadget at the right of
the console's title bar puts the console behind the drawing, so that the whole sheet
shows.

### Commands

```
VERB NOUN options : positions   Return
```

For example, `draw circle radius 25:`, then a click for the centre, then Return.

- Type as much of a word as makes it clear, then a space. X-CAD fills in the rest.
- `:` ends the options and starts the positions. On the screen, it's called Action.
- After picking shapes to move, copy, mirror or turn, type another `:` to go on.
- In the console, `x` means that a position or shape was taken. `\` means that nothing
  was found there.
- Ctrl-Q, or the Quit button, leaves a command. Rub Last takes back the last position.
- `undo last` takes back the last edit. It doesn't take back drawing, so delete the
  shape instead.

It all works by mouse too. Hold the right button for the menus. Picking something opens a
panel with its options, a small keypad for numbers (press its `space` to finish one), and
the Return, Action, Rub Last and Quit buttons.
`open menustrip name menus:tutorial` puts the 23 commonest commands on buttons down the
right side.

### Positions

| To give | Type or do |
|---|---|
| Any place | click |
| Millimetres from the bottom left | `x 100 50 ` |
| Distance from the last one | `ix 0 270 ` |
| The nearest grid point | `gridon `, then click. Set the grid with `select grid size 10` |
| End, middle or centre of a shape | `end `, `mid ` or `org `, then click near it |
| Where two shapes cross | `intof `, then click both |
| A whole outline | `chainent `, then click it |
| Everything in a box | `window `, then two corners |

### Drawing

| To | Command |
|---|---|
| Set the sheet's size | `define sheet iso a3` |
| Line, joined-up line | `draw line:`, `draw string:` |
| Rectangle | `draw line rect:` two corners |
| Parallel line | `draw line parallel 10:` line, side |
| Solid shape with straight sides | `draw polygon:` |
| Smooth curve | `draw spline:` |
| Circle | `draw circle radius 25:` centre |
| Circle that touches two lines | `draw circle radius 20 tangential:` both lines |
| Arc | `draw arc radius 20 startang 0 endang 90:` centre |
| Ellipse | `draw ellipse major 40 minor 20:` centre |
| Rounded corner | `draw fillet radius 15:` two separate lines |
| Line style, weight, width | `draw line font style 7:`, `font weight 3:`, `font width 5 filled:` |
| Hatching | `draw xhatch dist 4: chainent ` outline, `chainent ` hole |
| Text | `draw text text "WORDS" param height 12:` place |
| Label with an arrow | `draw label arrow filled text Hole:` point, corner, end |
| Dimension | `draw dimension type horizontal:` end, end, place for the figure |

Dimensions can also be `vertical`, `linear`, `angular`, `diametric` or `radial`. Type
these in full.

### Changing

| To | Command |
|---|---|
| Move or copy | `move entity:`, `move entity copy:` shapes `:` from, to |
| Copy round a centre | `rotate entity copy angle 30 ntimes 11:` shapes `:` centre |
| Mirror | `mirror entity copy:` shapes `:` two points on the mirror line |
| Scale | `scale entity 1.6:` |
| Stretch | `stretch window:` |
| Trim | `trim entity intersection:`, `trim entity against:` |
| Delete | `delete entity:` shape |
| Edit text | `edit text:` words, which opens a box at the bottom |
| Change the line style or layer | `change font style 3 weight 3:`, `change layer layer 3:` |

### Layers, symbols and views

| To | Command |
|---|---|
| Draw on a layer | `select layer layer 1` |
| Colour a layer | `select laycolour colour 2 layer 1` |
| Show one layer, or all | `echo layer layer 0`, `echo layer all` |
| Make a symbol | `define symbol name symbols:house : window` two corners `:` handle |
| Place a symbol | `draw symbol name symbols:house param scale 0.5 angle 30 :` places |
| Make a view with its own scale | `define viewport name plan scale 50 units metres :` two corners, origin |
| Draw in a view, or on the sheet | `select viewport viewport plan`, `select viewport sheet` |
| Zoom | `zoom window:`, `zoom all`, `zoom up`, `zoom down` |
| Measure | `measure distance`, `measure area`, `measure angle` |

Colours are 0 black, 2 red, 3 blue, 4 grey, 5 magenta, 6 pink and 7 green. 1 is white,
which doesn't show on the sheet.

### Files

| To | Command |
|---|---|
| Save or open | `save drawing name drawings:test`, `open drawing name drawings:test` |
| Save as DXF | `output dxf name file.dxf` |
| Read a DXF | `input dxf name file.dxf` |
| Save a picture, or plotter output | `plot iff to file`, `plot hpgl to file` |
| Leave | `close drawing quit`, then `exit xcad` |

### Traps

- After a word and a space, a panel opens, and letters typed right then are lost.
- Leave a space before the colon after a file name, or the colon becomes part of it.
- A rounded corner or a touching circle needs two separate lines, and not two sides of
  one joined-up line.
- "Insufficient locations entered" after a rectangle or a stretch is harmless.
- `input dxf` needs the whole file name. Symbols that come back from a DXF have their
  outline twice.
- The first click can be lost if another window was in front.

## The 3D part

It's black, with a red arrow. The window at the bottom shows how far the view is turned
round X, Y and Z, and where the pointer is, with two lines for commands below. It has wire
models only, so you see through everything.

### Commands

```
VERB NOUN options Return positions Return
```

- There's no colon here. The first Return ends the options and the last one runs the
  command. A name needs a Return of its own.
- Letters that don't fit a word are ignored. A space completes the word, and ends a
  number.
- Ctrl-C leaves a command.
- Commands with a name open a file window. Put `norequesters` first to type it instead.
- `undelete all` brings back what was deleted. There's no other undo.

The right button gives the menus. After `select automenu all`, the Help key opens a window
with all the words, and commands can be built by clicking them.

### Positions

`xyz 0 0 60 ` is a place, and `ixyz 0 0 110 ` is a distance from the last one. X goes right,
Y goes up and Z comes towards you. The middle of the window is 0,0,0. `end ` before a click
finds a corner.

### Drawing and changing

| To | Command |
|---|---|
| Show the axes, or a grid | `echo cpl on`, `select grid on` |
| Line, closed outline | `draw line colour 5`, `draw string closed colour 7` |
| Circle, arc | `draw circle radius 50 colour 3`, `draw circle radius 50 start 0 end 120` |
| Make circles smoother | `select arc`, then `60` |
| Pull a flat shape into a solid frame | `project entity`, Return, shapes, Return, from, to |
| Copy round a line | `rotate copy copies 7`, Return, angle, two points on the line, shapes |
| Move or scale a copy | `move copy`, `scale copy` |
| Mirror a copy | `mirror copy`, Return, two points, shapes |
| Change the colour | `change colour`, Return, number, shapes |
| Delete | `delete entity` |
| Draw on another plane | `select cpl name front` |
| Save or open | `save drawing norequesters name`, `open drawing norequesters name` |
| Save the picture | `save iff norequesters nowindows` |

`all` picks every shape. Shapes pulled out with `project entity` are white unless they're
given a colour.

### Looking at it

| To | Command |
|---|---|
| Turn the view | `rotate display x 65 z 25 ` |
| Look from one side | `restore view name front`, or `plan`, `left`, `right`, `back`, `bottom` |
| Perspective | `set perspective on`, and `set perspective pdepth -300` to make it stronger |
| Zoom | `zoom all`, `zoom window`, `zoom scale absolute 1.35` |

To turn the model smoothly, put the commands in a text file and run it with
`execute file norequesters`. Repeat the last four lines for each degree:

```
select display immediate

rotate display x -15 y 30

delay execute seconds
0.1
```

Without the first line, only the last view is drawn. The empty lines are the Returns, and
each word and number needs a space after it. The screen flashes red while it redraws.

### Bringing in a flat drawing

Save it in the flat part. In the 3D part, use `add xcad norequesters`, then its whole name
with `.xdr`, then a position for the sheet's bottom left corner. Give the Y of that
position with its sign turned round. To put a shape that's at 90,215 on the sheet at 0,75
in the model, use `xyz -90 140 0 `, as 75 is 140 less than 215.

Y is up in both parts, so drawings arrive upright. Layers come across. Hatching, dimensions
and text didn't, and nor did placed symbols.

### Traps

- Placed symbols vanish when perspective is on. `explode symbol` turns them into ordinary
  shapes.
- `verify entity` and `measure distance` show Y with the wrong sign.
- A circle that's pulled out has only one upright line.
- The view isn't saved with the model.
- `plot hpgl` asks its questions, then makes no file. It wants a dongle.
- `save turbo` says that it's finished, but the file has no wire shapes in it.
- Saving over a file asks first.

## What it's good at

Anything made of straight lines, circles and repeats: machine parts, plates, wheels, plans,
towers, bridges and furniture. Draw one part, and copy it round a centre or mirror it. It's
poor at free shapes and shading. The only solid fills have straight sides.
