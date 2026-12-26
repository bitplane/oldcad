# Using DESI-III 6.03 (DOS, 2011)

[![A stained glass window](pictures/desi-iii.png)](https://youtu.be/Qlv81hBB9Co)

DESI-III is a flat CAD program for DOS, written in Belgium between 1982 and 2011. Drawings are kept
in its own database and exported to `.DIN` files.

These notes are from using version 6.03, from January 2011, in English. Things that were
only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a round stained glass window](https://youtu.be/Qlv81hBB9Co) in it.

## Getting it

It's freeware. Version 6.03 is the package `desi3` of
[FreeDOS 1.1](https://sunsite2.icm.edu.pl/packages/freedos/distributions/1.1/repos/pkg-info/desi3.txt).
Version 5.72 from 2004 was on
[its home page](https://web.archive.org/web/20060117025912/http://users.pandora.be/desi-iii/index.html).
Its terms are that it may be passed on whole, and may not be changed or taken apart.
Older ones, such as 2.11 from 1996, are shareware.

## Starting it

It needs a 486 or better, a mouse, expanded memory (EMS) and about 540 kB of free DOS
memory. It runs in DOSBox-X.

1. Run `DESINT.EXE` once. Choose the picture size, look at the test picture and say
   whether it was good. It then makes an empty database.
2. From then on, run `DESI3.EXE` in its own folder.
3. Click away the title picture. Choose Edit drawing, a project and a name. A new name
   makes a new drawing.

Long ortho is on at every start, so lines only go level or upright. Click it off, the
fourth button of the left column, for slanted lines.

Everything that you draw is stored at once. There's no Save.

## Finding your way round

- The row at the top has the drawing's name, sheet, unit, scale, grid, text style, pen and
  layer. Click one to change it. The snap buttons are next to them.
- The left column switches aids on and off, and has zoom and undo.
- The right column has the commands.
- The line at the bottom says what the program wants next.

Hold the pointer over a button to see its name. The left button chooses, places, and means
yes. The right button goes back a step, and means no. A command goes on until you
right-click or choose another.

When the pointer is a pointing hand, click near an object. It lights up, and the program
asks "Is it the indicated LINE ?". Left is yes, and right looks for the next one.

### Pens and layers

The pen's width sets the colour on the screen.

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.25 | 0.35 | 0.5 | 0.7 | 1 | 1.4 | 2 | 2.5 | 3 mm |
| brown | red | orange | yellow | green | cyan | blue | pink | salmon | white |

There are 32 layers, which can have names. New things go on the active one. The others are
detectable, not detectable (seen, but can't be picked) or invisible.

## Positions

| To give | Type or do |
|---|---|
| Any place | click |
| A place from the origin | `100\50`, Return |
| A distance from the last point | `n` Return, then `xr50yr20` Return |
| A length and an angle | `n` Return, then `d80<45` Return |
| Back to the mouse | `m` Return |
| End, middle, centre | `P`, `M` or `C`, then click near it |
| Crossing, nearest place on an object | `I` or `S`, then click |
| Quadrant, handle of a symbol | `K` or `H`, then click |
| Square to, touching | `L` or `T`, then click |

- `n` turns numerical mode on. Without it, distances from the last point are ignored, and
  the pointer's place is used.
- The pointer must be over the sheet when you type. Otherwise what you type is lost.
- Esc clears what you've typed.

## Drawing

| To | Command |
|---|---|
| Line | Lines: both ends. The next click begins a new line |
| Several parallel lines at once | Special lines, Multiple lines. Type the distances, such as `-5\5` |
| Rectangle | Parametric items, Rectangles |
| Regular polygon | Parametric items, Regular polygons: corners, centre, first corner |
| Circle | Parametric items, Circle arcs, Centre + Point: two places, then Circle |
| Arc, sector, segment | the same, then Arc, Sector or Segment, begin, end and direction |
| Ellipse | Parametric items, Elliptical arcs |
| Smooth curve | Parametric items, Curves: open or closed, steps between points, then the points. Click the last one again to end, or the first one to close it |
| Rounded corner | Parametric items, Fillets: Single, radius, then both lines |
| Hatching | Parametric items, Cross hatchings, Closed: click the shape, then set the pattern |
| Solid fill | the same, with the distance "Full". With the pens 5 and 7 it leaves stripes on the screen, and 0.5 doesn't |
| Hatch between lines | Cross hatchings, Definition of areas: click the lines in order, then the first one again |
| Text | Texts: place, a click on a part of the target that appears, then the words |
| Dimension | Parametric items, Dimensions: rounding `XXXXX`, a point to count from, both ends, place of the text, level, extension lines, Return |

The target asks which side of the place the words go. Up and to the right, they start there. In
the middle, they're centred on it. Up and to the left, they end there. `_` in the text
underlines it.

### Symbols

Any drawing can be placed in another one. Its 0,0 is where you hold it. Click Symbols, pick
"Drawing projects", the project and the drawing, set the scale and the turn, then click the
places. To mirror it, leave the turn at 0.

## Changing

| To | Command |
|---|---|
| Move | Move: item, new place |
| Copy, or a row of copies | Copy: item, new place, number of copies. Click the place: with a typed one, a second copy came up elsewhere |
| One copy at a typed place | Group, One item: click it, tick Translate and Copy, 1 copy, then type the place. It goes on the active layer |
| Mirror | Mirror: Around a line, Ok, a line that's there, items |
| Trim | Trim: To an item, or To each other |
| Parallel line | Parallels: distance, line, side, both ends |
| Cut a gap | Split / explode |
| Delete | Delete: one item, or an area |
| Another layer or pen | Change |
| See an object's numbers | Define |
| Undo | the undo button, one step for each click |

For an area, click both corners with the mouse. With a typed second corner, only some of the
objects were picked.

### Copying round a centre

For a wheel with twelve spokes:

1. Draw one spoke.
2. Click Group, One area, and click two corners round it. Choose "No modification".
3. Type the centre, such as `300\210`.
4. Tick Translate, Copy, Rotate and Repeated. Set 11 copies (under Other) and an angle of 30.
   Click Ok.
5. Type a place a hair beside the centre, such as `300.001\210`. With the same place, or
   without Translate, nothing is copied.

Draw the rim and the hub afterwards. Otherwise they're caught in the area and copied too.

## Files

Tasks, the button at the bottom right, has these:

| To | Command |
|---|---|
| Open or make a drawing | Edit drawing |
| Save as a file | Export to files, DESI-III binary. It makes a `.DIN` in the folder `FILES` |
| Bring one in | Import from files, DESI-III binary |
| Make a plot file | Plot/print drawings. It makes HPGL |
| Change the language or the starting values | DESI-III parameters |
| Rename drawings, tidy the database | Rename drawings, Optimize database *(not tried)* |

- Say yes to "with all symbols", or the drawings that are used as symbols are missing.
- Export doesn't write over a file that's there.
- The text form, `.ASC`, has the wrong layers, and importing one failed every time.
- The plot windows have a bar that follows the mouse, and no pointer. Move it to
  "OK, no modifications any more" and click. Only the active layer is plotted, unless you
  move the bar to LAYERS, click, and click the others to turn their `I` into a `P`.
- A plot has the pens and widths of the table in the first plot window, and not those on the
  screen. As it comes, several widths share a pen.
- The plot left out the solid fills of closed curves. Those of circles were there.
- There's a small macro language *(not tried)*.

## Traps

- Chamfers, bevels and irregular polygons end the program with an error. The drawing
  survives, but the states of the layers don't.
- Line pattern 9, "2d+a", hangs the program, and again when the drawing is opened.
- The list of line patterns is off by one below the dashed ones. Look at the pen in the top
  row to see what you got.
- Dimensions hung it a few times. Use the rounding `XXXXX`, and keep the pointer on the sheet
  while it asks for the place of the text.
- If a button does nothing useful after you break off a command, an invisible window may be
  waiting. Click where its Cancel was.
- Leave a half-picked hatch area with the right button. Another command ends the program.
- A drawing with nothing in it isn't stored.
- Don't let a box run off the sheet while you stretch it. It stopped taking clicks, and the
  program had to be started again.

## Version 5.72

It's much the same, without projects and with fewer constructions. The right button doesn't
close its menus, so choose Cancel. Its files are of an older kind.

## What it's good at

Workshop drawings, wheels, plans and signs: straight lines, circles, hatching and parts that
repeat. The colours, solid fills and symbols make lively pictures, and it has real smooth
curves. It's fussy to work, as each hatching or dimension
goes through several windows, and it has no 3D.
