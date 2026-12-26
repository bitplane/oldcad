# Using NorthCAD-3D (DOS, 1991)

[![A sailing boat](pictures/northcad-3d.png)](https://youtu.be/gBHtIS_sZrs)

NorthCAD-3D is a 3D drawing program for DOS, from The Quest Company in 1991. It makes wire models
out of straight lines, and that's all it draws. Its drawings are `.N3D` files.

These notes are from using version 4.2, the shareware one. Things that were only read
about, and not tried, are marked *(not tried)*.

There's a [film of drawing a sailing boat](https://youtu.be/gBHtIS_sZrs) in it.

## Getting it

It's on many shareware discs, such as
[Best of PC Windows Shareware 1.0](https://discmaster.textfiles.com/browse/6087), as
`ncad3d42.zip` in `pc/zipped/dos/cad_cam`. The program says that you may copy it and hand
it out freely. There's no time limit, and nothing asks you to pay.

Paying brought version 8, a much larger program with circles, surfaces, hidden lines,
perspective, text, copying, printing and DXF files *(not tried)*. The manual talks about
it a lot, but it wasn't shareware, and none of that is in 4.2.

## Starting it

It needs a CGA, EGA or VGA screen. There's no installer:

1. Put the files in a folder, and make another one for drawings.
2. Copy the `.N3D` files to the drawings folder. `NORTHCAD.N3D` has to be there.
3. Run `NORTHCAD` from its own folder.
4. Give the drawings folder under File Directory Configuration, such as `C:\NC\DRAWINGS`.
5. Choose VGA under Graphics Mode Configuration.
6. Use Save Current Configuration, or it asks for all this again next time.

3D Modeling lists your drawings. Pick one with Up, Down and Return, or press F1 and type
a name. A new name starts a new drawing.

## Commands

It's worked by keyboard only. The menu is at the right. Up and Down choose, Return does it,
and Escape leaves a command.

| Menu line | Does |
|---|---|
| `XYZ VP` | turns the view |
| `LINES` | draws |
| `SNAP-PT` | takes the cursor to the nearest end of a line |
| `PICK LN`, then `COLORS`, `CHG LINE` | changes the colour of a line |
| `ERASE LN`, `ERASE ALL` | erases one line, or everything |
| `MOVE`, `SCALE` | moves or scales the whole drawing |
| `COLORS` | colours, see below |
| `VIEW MENU` | full screen views, see below |
| `SAVE FILE` | saves |
| `MAIN MENU` | leaves the drawing |

There's no undo and no copying, and one line can't be moved. Erase it and draw it again.

These keys work nearly everywhere, even in the middle of a line:

| Key | Does |
|---|---|
| F1 | help |
| F3, F4, F5, F6 | view from the left, right, top or front |
| F2 | back to your own view, and to the Front-Back plane |
| F8 | shows the axes |
| F10 | draws the screen again |
| P or Z | pan and zoom |

And these work while you draw:

| Key | Does |
|---|---|
| Cursor keys | move by one unit. Home, PgUp, End and PgDn go slantwise |
| F9 | sets the unit, from 1 to 500 |
| D | goes to the next drawing plane |
| `.` | snaps to the nearest end of a line |
| O | shows the distance from the last point, or the position |
| T | small cursor, or lines right across |

## Positions

X goes right, Y goes away from you and Z goes up, with 0,0,0 in the middle. Everything has
to fit between -7000 and 7000, and the screen shows about -3000 to 3000. Units have no real
size.

You can't type a position. Set the unit with F9 and count the steps, or watch X, Y and Z at
the right.

The cursor moves on one of three planes:

| Plane | Left and Right | Up and Down |
|---|---|---|
| Front-Back | X | Z |
| Top-Bottom | X | Y |
| Left-Right | Y | Z |

The keys follow the view, so Right can mean less X if you're looking from behind. That's
easiest to keep track of with the view turned between 0 and 90 degrees.

## Drawing

1. Use `XYZ VP` to look from a corner: Right three times, Up twice, then Return. That's 30
   degrees round and 20 up.
2. Choose `LINES`, press F9 and type a unit, such as `500`.
3. Move to the first corner and press Return.
4. Move to the next one and press Return. That's a line. The next one starts from there.
5. Press D whenever the next corner is off the plane that you're on.
6. Escape ends the row of lines. Choose `LINES` again to start somewhere else.

A shed with a door and a window takes 26 lines and about two minutes.

## Colours

There are 16, from 0 to 15, and 0 is always black.

| `COLORS` menu | Does |
|---|---|
| `NEW COLOR` | the colour for the next lines |
| `CHG LINE` | the colour of the line that you last picked |
| `COLR-BACK` | the background |
| `COLR-FORE` | swaps a colour for any of 64. Left and Right go through them, and the drawing changes as you go |
| `COLR BARS` | shows them all |

The program's own frame, headings and menus use 13, 14 and 15.

## Looking at it

| To | Do |
|---|---|
| Turn the view | `XYZ VP`, cursor keys, Return. F9 sets the degrees for each step |
| Zoom | Z, then 1 to 8. The cursor keys pan, and R goes back to normal |
| Fill the screen | `VIEW MENU`, `FULL SCRN` |
| See the top, front, right and 3D views together | `VIEW MENU`, `PLAN VIEW` |
| See black lines on light grey | `VIEW MENU`, `DP B&W` |

While you turn the view, only three axes show: F is the front, T the top and R the right.
The drawing comes back when you press Return.

There's no perspective, and no hidden lines. You see through everything.

## Files

- `SAVE FILE` uses the name that you opened. To keep an older version, copy it in DOS.
- The view, zoom, colours, unit and cursor are saved with the drawing.
- There's no printing, importing or exporting.
- New drawings start as a copy of `NORTHCAD.N3D`. Open that, change the settings and save it
  to change what you start with.

## Traps

- `MAIN MENU` doesn't warn you if you haven't saved.
- A bad name, such as `A*B`, is only refused when you save. By then it's too late to change.
- Names are cut to 8 letters.
- Anything that's moved or scaled past 7000 is flattened against the edge for good. Use the
  zoom to see things larger.
- `LARGER` doesn't undo `SMALLER`. At .50, one halves the drawing, and the other makes it
  one and a half times as big.
- The snap picks the end that looks nearest on the screen, and it may be much deeper than
  you think. Check X, Y and Z.
- Without `NORTHCAD.N3D` in the drawings folder, a new drawing says "Incompatible File".
- In years after 1999, the dates in the list are wrong. It does no harm.

## What it's good at

Small things with straight edges and a clear shape: sheds, towers, frames, bridges, boats
and simple rooms. It's quick to learn, and it's easy to look at the work from any side while
you draw. With no curves and no copying, anything round or with many equal parts is slow.
Past about 60 lines, it gets hard to see what's in front.
