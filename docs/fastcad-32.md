# Using FastCAD 32 5.16 (Windows, 1998)

[![An orchard for a school](pictures/fastcad-32.png)](https://youtu.be/7Ca58qGflzM)

FastCAD 32 is a flat drafting program for Windows 95 by Evolution Computing. You type a command or
pick it from a menu, and then click or type the points. Its drawings are `.fcw` files.

These notes are from using the demo of version 5.16, of April 1998. Things that were only read
about, and not tried, are marked *(not tried)*.

There's a [film of drawing a small orchard for a school](https://youtu.be/7Ca58qGflzM) in it.

## Getting it

The demo is one file, `FC32DEMO.EXE`, of 2.5 MB. It's on
[DiscMaster](https://discmaster.textfiles.com/browse/14394/Freesoft_1998-03_cd.bin/Recenzovane/grafika/FastCAD),
from a magazine disc of March 1998. The installer asks for your name and company.

It does everything for 31 days. After that it says that it can't save, convert, cut or copy any
more. Help > About shows how many days are left. We found no other terms in it.

It also runs in Wine, on 64-bit Linux. After an hour and about 200 drawings, it hung there while
opening the window for fills. Save now and then.

## Starting it

Start `FCW32.EXE` and press OK. The first time, you get an empty black window, 10 by 7.5 inches, with 0,0 at the
bottom left. The colours are on the left. Next to them are buttons for drawing and a catalogue of
symbols. The top line shows the position, width, layer, line style and fill. The bottom line is
where commands go, and it also says what the program wants next. Later, it opens the last drawing
again.

## Commands

Type a command and press Return, or choose it from a menu.

| To | Do |
|---|---|
| Give a point | click, or type it |
| Finish a command | right-click, or Return |
| Repeat the last command | Return |
| Leave a command | Esc |
| Take back the last command | `UNDO`, or Ctrl+Z |
| Run a list of commands | `SCRIPTM`, then the name of a text file |

In a text file, a space or a new line goes between the words, and `;` stands for Return. A `;`
after a command that has already ended starts it again.

### Positions

| To give | Type or do |
|---|---|
| Any place | `4,2.5` |
| Distance from the last point | `@3,.5` |
| Direction and distance from the last point | `<90,2` |
| The same, counted from the last line's direction | `~90,1` |
| The end of something | `EPT`, then click near that end |
| The middle, or the centre | `MID` or `CEN`, then click it |
| The nearest point on it, or a crossing | `ON` or `INT`, then click it |
| Only points of the grid | the Grid and Snap buttons, at the bottom right |

The F3 to F12 keys do the same as those words *(not tried, except that F5 missed the end
where `EPT` found it)*. A new grid is 1 unit, with snaps at every quarter.

### Drawing

| To | Command |
|---|---|
| Line, joined-up line, closed shape | `LINE`, `PATH`, `POLY` |
| Rectangle | `BOX`, two corners |
| Regular shape | `RPOLY` |
| Two parallel lines, as for a wall | `DBLN`, the distance between them, then the points |
| Line that touches two circles | `TANGENT`, then click both near where it should touch |
| Circle | `CIRR` radius, then the centre. `CIRP` centre and a point, `CIR3` three points |
| Arc | `ARCS` centre, start, end. `ARC3` start, middle, end |
| Ellipse | `ELIPP`, centre and the ends of both axes |
| Curve near its points, or through them | `SPLINE`, `PSPLINE`. Closed ones are `SPOLY` and `PSPOLY` |
| Bézier curve | `BEZ`: start, **end**, then the two control points |
| Line with an arrow, or two | `LINEA`, `LINEDA` |
| Ring | `DONUT` |
| Rounded corner | `TFIL`, both lines, radius. `FIL` leaves the lines as they were |
| Cut corner | `TCHAM`, both lines, distance |
| Text | `TEXT` opens a window, for several lines too. `TEXTM` takes one line at the bottom |
| Dimension | `DIMH` across, `DIMV` up, `DIMP` along a line, `DIMA` angle, `DIMR` radius, `DIMD` diameter |
| Several dimensions from one edge | `DIMB` |

Colour, layer, width, line style and fill go to whatever you draw next. Click a colour, or a
field in the top line. Or type `COLOR 4`, `SETLAYER Walls`, `LWIDTH .1`, `LSTYLE Dash` and
`FSTYLE Solid`. For text, there's `TSPECH` for the height and `TSPECA` for the angle.

A line with a width shows as an empty outline, until its fill is Solid.

### Changing

Most of these open a small window first, to say what to work on: each thing you click, a window,
a layer, a colour, a kind, or everything. Then comes OK - Do it.

| To | Command |
|---|---|
| Move, copy | `MOVE`, `COPY` |
| Turn, scale, mirror | `ROTATE`, `SCALE`, `MIRROR` |
| Scale more one way | `SCALEXY` |
| Rows and columns of copies | `REPEAT`: columns, rows, a point, and the same point on the next one across and up |
| Copies round a centre | `CARY`: number, rings, centre, a point |
| Move some corners only | `STRETCH`: a window round the corners, from, to |
| Cut a piece out | `BREAK`: the thing, and both ends of the gap |
| Shorten or lengthen | `TRIM` |
| Draw a parallel copy | `OFFSET` |
| Put in front or behind | `FRONT`, `BACK` |
| See and change its numbers | `EDIT`, then click it |
| Delete | `ERASE` |

To skip that small window, type `SELBYA` for everything or `SELBYE` for clicking. `SELBYD` brings
it back.

### Fills and holes

`FSTYLE Solid`, or the fill field, fills closed shapes as you draw them. To fill a shape made of
loose lines and arcs, use `MPOLY2` and pick all its pieces. Anything inside becomes a hole. Every
end has to meet the next one exactly, or the fill runs out across the drawing. `EPT` makes them
meet.

New fills can be dots, up to four sets of hatching, a BMP picture, or a symbol in rows. A new one
starts with odd numbers in its fields, so set every one of them.

### Groups, symbols and parts

| To | Command |
|---|---|
| Keep things together | `GROUP`, and `UNGROUP` |
| Make a symbol | `DEFSYM`, its name, and the point to hold it by |
| Place one | `SYMBOL`, its name, scale across, scale up, angle, then points |
| Give it a blank to fill in | `ATTRIBM`, a tag, a question, a value and a place, before `DEFSYM` |
| List what was filled in | `EXTRACT` |
| Put another drawing into this one | `PARTM`, its file, scale, angle, place |

With a blank, every symbol you place asks its question. `EXTRACT` then
lists the answers, one a line. It doesn't add them up.

For a scale below zero, type `0-1`.

### Dimensions

They measure by themselves. If a `STRETCH` window has the end of a line and the end of its
dimension in it, both follow. In `EDIT`, Fixed value keeps a number whatever happens to the
drawing, and there are fields for a tolerance, decimal places, and text before and after.

### Files

| To | Do |
|---|---|
| Save, open | `SAVE`, `OPEN`. `SAVEASM` and `LOADM` take the name at the bottom |
| Save as DXF or DWG | give the name `.DXF` or `.DWG` |
| Choose the AutoCAD version | `ACADOPT`: 2.5, 2.6, 9, 10, 11 and 12, 13 or 14 |
| Save a picture | `.EMF` |

DXF and DWG lose hatches, pictures and widths. Before release 13 they lose ellipses too.

### Traps

- A new drawing brings 23 line styles and 52 fills of the maker's with it.
- Click on the drawing window before you type, or the letters go nowhere.
- `LIST` and `EXTRACT` open a text window over the drawing. Close it with its own cross.
- Colour numbers aren't AutoCAD's. 1 is green, 2 red, 3 blue and 4 yellow.
- `TANGENT` and most circles repeat until you press Return or Esc.
- Positions have about seven digits. A million units from 0,0, a tenth of a unit is gone.
- A picture used as a fill isn't in the drawing. Only its path is.
- Leaving with `EXIT` crashed once, after everything was saved.
- Hatching doesn't turn with its shape, or scale with it.
- Keep hatch angles under 180. Past that, the program draws them mirrored: 200 comes out as 160.
- The 3D menu's lines were stored and listed, but never appeared, not even in a turned view.

## What it's good at

Quick, exact, flat drawings: plates, gaskets, plans, diagrams, anything with holes, repeats and a
parts list. If you know the short commands, you hardly need the mouse. A gasket with two tangents
a side, three holes, a solid fill and a dimension took 58 seconds. It's poor at solids and at
anything softer than a spline.
