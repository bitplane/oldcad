# Using CADKEY Light 7 (DOS, 1995)

[![A bearing stand](pictures/cadkey.png)](https://youtu.be/Iavknt5-ZH4)

CADKEY Light 7 is a CAD program for DOS, from 1995. It's a smaller edition of CADKEY, which was made
for machine parts. It draws flat and in space, with wires only. Its drawings are called parts,
`.prt`, and pieces to place in others are patterns, `.ptn`.

These notes are from using version 7.0.2. Things that were only read about, and not tried, are
marked *(not tried)*.

There's a [film of drawing a bearing stand](https://youtu.be/Iavknt5-ZH4) in it.

## Getting it

It's on a [CD-ROM image](https://discmaster.textfiles.com/browse/43408/Applications/CADKey%207.0%20Lite.zip)
at DiscMaster. The dealer's `readme.txt` says in German that this is a full version, not a demo or
shareware, and that it may be copied freely in the German-speaking area. It asks for no key.

Compared with the full CADKEY, it has no plotter output, no CADL text files, no macros, no sheets
and fewer kinds of curves and dimensions. It does save.

## Starting it

Unpack it and run `config`, for the screen size and the unit. Millimetres are set. Then run
`cadkey`, press a key, and type a name. A new name starts a new part.

It starts in German. To get English:

1. The `english` folder lacks files that are the same in `german`, as `eric-inf.txt` says. Copy
   `break.txt`, `intro.dat`, `paper.dat`, `monitor.dat`, `mousecap` and `grdev.dat` across.
2. For one session, use CONTROL OPTIONS LANGUAGES. To keep it, make the `lngcode` line in
   `config.dat` say `lngcode 1  (null) (english)`.

## The screen

The menu is at the top left. Below it, the status window shows the view, level, colour, line type
and text size, and a click on a line there changes it. The line at the top says which command
you're in. The line at the bottom asks for the next thing, so watch that one.

White crosses mark the points that you gave. Ctrl-R clears them.

## Commands

F1 to F9 pick a line of the menu, and clicking works too. So commands are written as numbers here,
and 1 3 1 means F1, F3, F1: CREATE, CIRCLE, CTR+RAD.

- F10 goes back a step. Esc goes to the main menu.
- Return takes the value that's shown in brackets.
- A command starts over when it's done.
- Alt-I undoes the last thing, but only until you leave the command.

### Positions

When it wants a position, the menu has nine ways to give it:

| To give | Key |
|---|---|
| Any place, by clicking | F1 CURSOR |
| A point, an end, a centre or a crossing | F2 to F5 *(not tried)* |
| Along a line, or by angle or distance from another place | F6 to F8 *(not tried)* |
| Typed X, Y and depth, each with Return | F9 KEY-IN |

It keeps the last way that you used. Typed positions count in the view that you're looking at.

### Selecting

| To select | Do |
|---|---|
| Some objects | F1 SINGLE, click each, Return |
| A box | F3 WINDOW, two corners. Only what's all inside counts |
| Everything on the screen | F7 ALL DSP, F1 ALL |

### Drawing

| To draw | Command | Then |
|---|---|---|
| Line, joined-up lines | 1 1 1, 1 1 2 | points |
| Rectangle | 1 1 7 2 | width, height, corner |
| Line that touches a circle | 1 1 4 1 | click the circle near the place, then the other end |
| Circle | 1 3 1 | radius, centre |
| Arc | 1 2 1 | radius, start and end angle, centre |
| Rounded corner | 1 6 1 1 | radius, two lines |
| Chamfer | 1 6 2 | two distances, two lines |
| Ellipse, or part of one | 1 7 1 | half axes, turn, start and end angle, centre |
| Filled shape | 1 8 4 2 | colour, corners, Return |
| Smooth curve | 1 9 1 flat, 1 9 2 in space | points, Return, F1 for natural ends |
| Text | 3 2 1 | lines, F6, place |
| Text with an arrow | 3 3 | text, F6, place, side, tip |
| Dimension | 3 1 1 level, 3 1 2 upright, 3 1 3 parallel | two points, place for the figure |
| Radius, diameter | 3 1 4, 3 1 6 | circle, place |
| Angle | 3 1 5 | two lines, place, F1 for the inside, place for the figure |
| Hatching | 3 5 1 | material, angle and spacing, OK, outline and holes, Return |

3 9 opens a box for text size, fonts, units, decimals, tolerances and arrows. For a bore, set the
tolerance to Limit. The dimension then shows the biggest and the smallest size, one above the other.
There's no setting for a radius or diameter sign, so say it in a note.

| Key | Sets |
|---|---|
| Alt-T | line type: 1 solid, 2 dashed, 3 centre, 4 phantom |
| Alt-X | colour |
| Alt-Y | line width, 1 to 15 in odd numbers |
| Alt-Z | pen, 1 to 8 |
| Ctrl-L | level, 1 to 255 |

### Changing

| To | Command | Then |
|---|---|---|
| Trim | 2 1 1 | the part to keep, then what cuts it |
| Copy round a centre | 4 3 2 | objects, number, centre, angle |
| Mirror a copy | 4 5 2 | objects, F1 level or F2 upright, a place on the mirror line |
| Move | 4 1 1 | objects, dX, dY, dZ |
| Pull up into a wire body | 4 1 3 | objects, number, dX, dY, dZ |
| Make a group | 2 5 1 | name, objects |
| Delete | 8 1 | objects |

There are also scaling, stretching with BX MOVE, and RECALL for deleted things
*(not tried)*.

### In space

Lines can go anywhere, as each position has a depth. Circles, arcs, text and flat curves lie in the
view that you draw them in, so change the view first.

| To | Do |
|---|---|
| Change the view | Alt-V, then 1 top, 2 front, 3 back, 4 bottom, 5 right, 6 left, 7 isometric, 8 axonometric |
| Look straight at a slope | 6 4 3 2, two points along it and one to the side, then 6 4 4 to save the view |
| See four views at once | 6 5 1, click the four windows at the top left, then the one to work in |
| Zoom to everything | Alt-A |

To make a body, draw its outline from above, press Alt-V 7, and use 4 1 3 with the height as dZ. A
circle that's pulled up has only one upright line, so add two more where it looks widest.

View 8, axonometric, shows the part upside down. For a picture in space, use 7.

## Files

| To | Do |
|---|---|
| Save, open | 5 1 1, 5 1 2 |
| Save objects as a pattern | 5 2 1, objects, a base point, a name |
| Place a pattern | 5 2 2, name, group, level, size, angle, place |
| Write DXF or DWG | 5 8, F2 DXF or F1 DWG, F2 |
| Read DXF | 5 8, F2, F1 |
| Leave | Alt-E |

DXF is for AutoCAD R12. Circles in slanted views come out right. Curves and ellipses turn into many
short lines, and hatching, dimensions and labels into blocks.

## Traps

- A click takes the oldest object near the crosshair, not the nearest one. Copy holes before you
  draw centre lines through them.
- A mirrored copy goes on the level that's set at the moment, not on the level of the original. It
  keeps its colour and line type. Draw and mirror one level, then change to the next.
- Don't use level 256. What's on it disappears from the screen and from DXF files.
- Hatching starts with a spacing of 0.125, which looks solid in millimetres.
- When you hatch with a window, only closed outlines may be inside it. One loose line gives
  "Incomplete island in hatch". So hatch before you draw lines nearby.
- Hatching asks if the selection is complete. Other commands don't, and an extra Return answers
  their next question.
- After "Entity not found", press Return. Until then it ignores what you type.
- 5 1 2 can't start a new part. Save an empty one and open that.
- Don't write DXF or DWG from a part that has a tolerance on an angle dimension. The program stops
  with "Caught signal: page fault", every time we tried. The same part without the tolerance is fine.
  Save the part first.
- For a line that touches a circle, type the other end at the circle's own depth, or nothing comes.
  It may also take the wrong side. Then draw the other side and mirror it.
- Four views aren't kept with the part.
- It once dropped back to DOS after many exports in a row. The files were fine. Save first.

## What it's good at

Machine parts. Plates, flanges, brackets and shafts go fast, with typed sizes, copies round a centre,
hatching and proper dimensions. The step from a flat outline to a wire body is short, and circles on
any side are easy. It has no surfaces and doesn't hide the lines at the back, and it's no use for free
drawing.
