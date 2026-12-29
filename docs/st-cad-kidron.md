# Using ST CAD 1.2 by Yaron Kidron (Atari ST, 1980s)

This ST CAD is a very small drawing program for the Atari ST, from the 1980s and in English. It
isn't [ST-CAD](st-cad.md), a German program for the same computer from the 1990s, up to 2000. They
have nothing in common but the name. This one's drawings are `.CAD` files, which are plain text.

These notes are from using version 1.2. We ran it with the free EmuTOS in place of Atari's own
system. Things that were only read about, and not tried, are marked *(not tried)*.

**Read this first:** the program has faults that lose work. Circles, ovals and arcs come out in the
wrong size when it draws them again or opens the file, and that can crash it. Lines, frames and
text are safe.

## Getting it

It's on a [CD-ROM of Atari programs](https://discmaster.textfiles.com/browse/10760/Atari%20Forever%201/Atari%20Forever%201.iso/serie_xe/xe_157),
as `st_cad.prg` with its manual `st_cad.doc`. It's shareware. The manual says "you are welcome to
make copies of it", and asks for money of no stated amount if you like it. It has no key and no limits.

It works in high resolution (black and white, 640 x 400) and medium (640 x 200). The manual says it
runs on every ST and in low resolution too.

## Starting it

1. Open `ST_CAD.PRG` and click OK.
2. Click High or Medium, whichever your screen has. The answer only decides whether circles are round.

The screen is then empty, apart from a line at the top. You type commands there, after `CAD >`. At the
right are the position of the mouse, and a small ring that fills in while Paint is on.

## Commands

Type a command and press Return. Capitals or small letters are the same. A command that it doesn't know is
ignored without a message.

| Command | Then | Draws |
|---|---|---|
| `LINE` | left click, right click | a line |
| `KLINE` | left click | a line on from the end of the last one |
| `FRAME` | left click, right click | a rectangle by two corners |
| `CIRCLE` | left click for the middle, right click | a circle. Only the distance sideways counts |
| `OVAL` | left click for the middle, right click | an ellipse, as wide and high as the second point is away |
| `ARC` | the same as `OVAL` | half an ellipse, or what `SET ARC` says |
| `POINT` | left click | one dot |
| `TEXT` | type up to 10 characters, Return, left click | text. The click is at its bottom left |
| `FREE` | drag with the left button, right click to stop | freehand, only on the screen |
| `ERASE` | the same | rubs out, only on the screen |

**The first point is always the left button and the second the right one.** Nothing is shown while you
move, only the numbers at the top right.

These set how things look:

| Command | Values |
|---|---|
| `SET ARC` | first and last angle, in tenths of a degree. 0 is to the right, and they go anticlockwise. A quarter circle is 0 and 900 |
| `LINE STYLE` | 1 solid, 2 long dashes, 3 dots, 4 dash and dot, 5 dashes, 6 dash and two dots |
| `PAINT ON`, `PAINT OFF` | fills frames, circles, ovals and arcs, or not |
| `PAINT STYLE` | 0 empty, 1 solid, 2 to 25 patterns, 26 to 37 hatchings |
| `TEXT STYLE` | 1 plain, 2 bold, 3 light, 4 italic, 5 underlined, 6 outline, 7 shadow. Shadow looked plain with EmuTOS |
| `MODE` | 1 replace, 2 transparent, 3 reverses what's there, 4 reverse transparent |
| `BRUSH`, `EBRASH` | width in dots for `FREE` and for `ERASE`. It's really spelled so |

And the rest:

| Command | Does |
|---|---|
| `GRID`, `SET GRID` | draws a grid of dots, sets its step. It starts at 40. Points don't snap to it |
| `LOOK` | a thin cross to read positions with. Right click to stop |
| `REDRAW` | draws everything again, without the grid |
| `CLEAR` or `NEW` | clears the screen, but not the drawing |
| `UNDO` | takes back the last object, again and again |
| `RESET` | empties the drawing, without asking |
| `MEMORY` | how much is used. Return goes on |
| `\` or `!` | the last command once more |
| `CREDITS` | who wrote it |
| `QUIT` or `EXIT` | leaves, without asking |

There are no colours, dimensions, symbols, zoom, or ways to move or change an object. There's
nothing to print with.

The manual's layers are only this: type `CLEAR`, draw something else on the empty screen, and then
`REDRAW` shows it all together. The file doesn't know about them.

## Positions

One step is one dot of the screen. 0,0 is the top left corner, X goes right and Y goes **down**. The line
at the top covers the first 16 dots. Units have no size, so choose your own scale, such as 4 dots for a
centimetre.

You can't type a position. Turn the grid on, and watch the numbers.

## Files

`SAVE` and `LOAD` ask for a name. Leave out the ending, as `.CAD` is always added. A folder in front
of it works. `SAVE` writes over an old file without asking, and `LOAD` puts away what you were
drawing.

A drawing holds only the kind of each object, its points and its text. **Styles, fillings, angles
and freehand lines aren't saved.** Everything is shown in the styles that are set at the moment.
A dashed line turns solid at the next `REDRAW`, and all arcs get the same angles.

A drawing from the medium screen looks squashed into the upper half of the high one.

## Traps

- **Round shapes change size.** A new circle looks right. After `REDRAW`, `UNDO` or `LOAD` its radius is
  wrong: it's the difference between the right radius and the X of its middle. A circle of 30 at X 400 comes
  back with 370. Ovals and arcs do the same, up and down as well. The right numbers are still in
  the file.
- **Then it may crash.** Those huge circles run over the edge of the screen and into the
  program's memory. Drawings with round shapes near the right or the bottom may not open again.
- **Shapes with no size**, such as a line that ends where it starts or a circle of radius 0, can make
  the saved file end the program at `LOAD` (`Value out of range`). Delete them before `SAVE`.
- **A name that doesn't exist** at `LOAD` ends the program, and what you were drawing is lost.
- **800 objects are the most** for a file, though the manual says 5000 points. You can draw more, but `SAVE` then
  ends the program, with half a file.
- `UNDO` leaves the object on the screen, and in the file, until you draw the next one. So
  the first `UNDO` seems to do nothing.
- After `RESET`, `REDRAW` still shows the first object of the old drawing.
- Points disappear at the next `REDRAW`, though they're in the file.
- The first `KLINE` of a session starts at 0,0 if there was no line before it.
- Several texts in a row: every third or so landed at the place of the one before, though we clicked
  elsewhere. Any command in between, such as `TEXT STYLE`, helped. It may be EmuTOS.
- `TSTYLE`, the manual's short name for `TEXT STYLE`, does nothing.
- The message boxes want a mouse click. Return doesn't work there.

## What it's good at

Small plans of straight lines, such as the cuts on a board, with a few short words. That takes a minute or
two and can be learned at once. Files are easy to read and to write with a text editor: six lines for each object, with
Atari line ends. It's no use for anything round that you want to keep, and there's nothing for exact
sizes.
