# Using bCAD 1.00 (DOS, 1993)

[![A bracket to hang a ladder on](pictures/bcad.png)](https://youtu.be/jcC37YW7pcA)

bCAD is a small flat (2D) drafting program for DOS by the ProPro Group of Novosibirsk. This
page is about version 1.00, from early 1993. It works with windows and icons that it draws
itself. Later versions ran on Windows. They use the same `.bdf` name for their drawings, but
the files are different inside.

These notes are from running it. Things that were only read about, and not tried, are
marked *(not tried)*.

There's a [film of drawing a bracket to hang a ladder on](https://youtu.be/jcC37YW7pcA) in it.

## Getting it

It's `cad_gen/bcad100.zip` on the CD-ROM
[ASME Mechanical Engineering Toolkit 1997 December](https://discmaster.textfiles.com/browse/5610).

It's shareware. Its text allows a trial of 30 days, and registering cost $69. There's no key,
and we never saw a reminder. The text also names a limit of 300 objects for a demo, but
this copy saved 450 without a word.

## Starting it

It needs a 286, 2 MB, VGA and a mouse. Give it a folder of its own, since its drawings and settings
go there too.

```
CD \BCAD
BCAD
```

We ran it in DOSBox-X. bCAD sees only the movements of the mouse, so the emulator has to
catch the mouse first.

The main menu has twelve icons and no words:

| | | |
|---|---|---|
| stop | open a drawing | save all, or only the changed ones *(we only saw the question)* |
| new drawing | stack the windows | ANSI or GOST, the Russian standard. It shows the one that you'd switch to |
| help | printer | screen |
| English or American *(not tried)* | about | free memory |

Pick `NEW`, and then click where the window should go. The dot at its upper right corner makes it
as large as the screen.

Closing a window always asks "Remove draft?", whether anything changed or not. Stopping the program
names each changed drawing and offers to save it.

## The window

The six icons at the left edge open the tools:

| Icon | What it has |
|---|---|
| pencil | drawing |
| hammer | marking and changing |
| monitor | zoom, colour, line type, layers, grid, snap, units |
| disk | save, throw away, macros, DXF, PCX |
| calliper | dimensions and arrows |
| printer | print |

**The help is good.** Press F1 in any tool, and it tells you what that tool wants.

These keys work only while a tool is on:

| Key | |
|---|---|
| F10, or the middle button | the ways that this tool can work, as a row of icons |
| F2, F3, F4 | colour, line type, layer |
| F5, F7, F8 | step, grid, snap |
| Esc | leave the tool. It also ends a polyline or an outline |

F9 should be a calculator, but nothing happened.

## Positions

Click, or type `120 45` and Return: x, y, a space between them. The unit is the millimetre, at full size.
There's no sheet and no scale until you print.

- Typing always means from the zero point, not from the last point.
- A length can be typed where one is asked for, such as a radius.
- Lines can't go very far out. 10000 is taken, 16383 and more aren't, and nothing says so.
- Typing also picks: `100 140` marks the line that runs through there.
- **The answer that's already in the box stays.** Type 97 behind 100, and you get 10097. Use
  Backspace first.

On the monitor's menu, "units" switches to inches, and angles to radians. The file holds millimetres
either way, and angle dimensions stay in degrees.

## Drawing

| Pencil | F10 offers |
|---|---|
| line | two points, parallel to another, at a right angle, a cross through a circle |
| circle | centre and radius, centre and point, across, three points |
| arc | three points in two orders, or centre, start and angle |
| polyline | |
| box, hexagon | |
| text | height, font, angle, slant |
| hatching | angle, spacing, and patterns for metal, plastic, stone, concrete, glass, liquid, earth and solid |
| cut | pick a line, then the points to cut it at. It does nothing to a circle |

- **Lines aren't a chain.** Each one needs two points. For a chain, use the polyline.
- **Hatching a box, a circle or a closed polyline takes one click** anywhere on its outline, then
  Esc, and then `Y` to fill it. For any other shape, click its corners one by one, and Esc closes it.
  The corners don't become lines. A hole can't be left out, so divide the part first.
- **Text:** click for the place, which is the top left corner of the letters, type, Return, and the
  next row goes below. The size is width and height, such as `4 6`. "Italic" 15 leans to the left,
  345 to the right.
- Russian letters work. The drawing file keeps them as KOI8-R, not as DOS code page 866.
- There's no rounding of corners and no trimming. Cut the lines and draw an arc.
- A **smooth curve** is a polyline that was changed with the hammer's polyline editor.

## Changing

First **mark** what you want to change, and then pick what to do with it. Marked things turn dark grey, and stay
marked until you unmark them.

| Hammer | |
|---|---|
| mark | one, everything in a box, or take a mark away |
| unmark all, delete | |
| move, copy | from a point to a point |
| copy from another window | mark things there first. Then pick this tool in the window that you copy to, click on the other window, and give the two points |
| mirror, turn, resize | asks at the end if the old ones should go |
| polyline editor | move, add or delete a corner, smooth curve and back |
| group, split a group | |
| colour, line type, layer | |

- Most of these ask "Yes" or "No" at the end, and **No is the default**. Press `Y`.
- Resize wants two points, and then the factor: `1.5 1.5`, or two different numbers to stretch.
- In the polyline editor, Space or the middle button goes to the next corner, and the left button takes it.
- There's no undo.

## Layers

`>` is the layer that you draw on, and `+` is one that you can see. Pick a layer, and then its second
line, to make it invisible, visible or the working one. The last row makes a new layer.

**Keep names to 15 letters.** A longer one filled the list with garbage and threw us back to DOS.

The file remembers the layers, but not which one you were on, nor which were hidden.

## Dimensions

Pick the kind, then two points or a point on the circle. bCAD shows the number, and you can change it. Then it
asks for two tolerances, which can stay empty, and for the place.

Kinds: level, upright, along a slope, diameter, two looks of radius, the angle at a corner, the
angle between two lines, and three sorts of arrows. The last icon sets the size and colour of the letters
and arrows.

- Lengths come out in whole millimetres. 123.69 became 124. Type the right number if you need it.
- Letters are 5 mm high. Zoom in to read them.
- A dimension is only a group of lines. It doesn't follow when the part changes.

## Files

| Name | What it is |
|---|---|
| `.bdf` | the drawing |
| `.mcr` | a macro: marked objects, saved with a base point, to be put into other drawings |
| `.dxf` | written and read |
| `.pcx` | a picture of the window with its grid, in colour or black and white |

**To give a name:** the list of files has an empty line at the bottom. Pick it, and `new name:`
comes up. `C:\W\GATE` works too. Typing a name straight into the list does nothing.

**Printing.** The printer icon of the main menu sets up the printer: `HPLaserJet` (also for a
DeskJet) or `EPSON` (9-pin), to a port or to a file, with the resolution and the paper size. There's
also `SCREEN`. In a drawing, the first print icon makes the drawing fit the page. The second prints
it at full size, or at a scale that you type *(another scale not tried)*, on as many pages as it
needs. Both may ask for a file name, and then for each page: at `Insert page`, press `P` to print
it. The other two print a part of the drawing *(not tried)*.

### What gets lost in DXF

- The words of a text. Each letter becomes loose lines.
- Smooth curves. They become straight lines from corner to corner.
- The size of a circle that was resized: the DXF has the old radius.
- Some numbers are wrong by nearly 1. If one ends in `.10000`, with five places, bCAD meant the next whole
  number: `192.10000` is 193.
- Texts next to dimensions. bCAD gives several blocks the same name, so another program may show
  one text in place of another.

bCAD doesn't read its own dimensions back from DXF. That drawing came up empty.

## Traps

- **Don't add corners to an outline that you picked for hatching.** The first click took all of it already. The
  next one gives "Contour can not cross itself!", and so does Esc, again and again. We found no way out except
  to stop the program from outside. Save before you hatch.
- **After a resize, a circle looks right but its radius is still the old one** in the file and in the DXF.
  Delete it and draw it again at the right size.
- **A turned or mirrored text** looks right too, but in the file it's still a level text. A mirrored one is
  mirror writing.
- In a list of files, Return on `..` goes up a folder. At the very top there's no line for a new name, and nothing can be
  saved until you've gone back down through `C:`.
- After a drawing was opened and saved again, its texts are stored backwards: `Gate` is `etaG` in the file. The
  screen shows them right, and the next time it's the other way round again. It only matters if something else reads the file.
- A group can't go into another group. It's left as it is.
- Colours and line types stay as you last set them, also for the next tool.

## What it's good at

Small flat drawings of parts, with hatched sections and neat dimensions. Everything can be reached
by mouse, and typed positions are quick and exact. The help explains every tool, and drawings can
go out to print, PCX and DXF.

It has no undo, no rounding of corners, no trimming and no relative positions. Texts in the menus have
spelling mistakes, such as "Cahnge layer?", but it's clear what they mean.
