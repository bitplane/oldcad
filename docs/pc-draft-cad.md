# Using PC-Draft-CAD (DOS, 1993)

[![The plan of a blacksmith's workshop](pictures/pc-draft-cad.png)](https://youtu.be/_kP7sEDUva4)

PC-Draft-CAD is a small 2D CAD program for DOS by Natural Software, from 1988 to 1993. Its
drawings are `.DWG` files, which have nothing to do with AutoCAD's.

These notes are from using version 3.06g, from March 1993. Things that were only read
about, and not tried, are marked *(not tried)*.

There's a [film of drawing a blacksmith's workshop](https://youtu.be/_kP7sEDUva4) in it.

## Getting it

It's shareware: it may be copied and tried freely, and cost $65 to keep. Version 3.06g is
on [archive.org](https://archive.org/details/PCD306G1_ZIP). It starts with a screen that
says it's unregistered, and nothing seemed to be switched off.

Paying brought more programs, which the shareware version doesn't have: a DXF reader, a
WPG reader, export to GEM Draw, and more libraries *(not tried)*.

## Starting it

Put all the files in one folder and run `BBSINST`, once. It sorts them into folders, tests
the screen and writes a `START.BAT`. After that:

```
START
```

- Press any key at the first screen.
- It needs an ordinary VGA screen, 640x480. A mouse helps a lot, but it works without one.
- F10 leaves the program.

## The screen

The panel at the right shows the current object, whether grid and snap are on, and where
the cursor is. It covers part of the drawing; Alt-P takes it away.

| Colour | Means |
|---|---|
| Yellow | the last thing drawn, or the one that was chosen |
| Black | the rest of the current object |
| Blue | other objects |

These say nothing about how it prints. A line has a style and a width, but no colour.

## Commands

Point to the start, press a letter, point to the end, press Enter. For example, `L` draws a
line.

- With a mouse, the right button is Enter, the left button opens the Draw menu, and both
  together are Esc.
- The function keys open the menus. A letter then chooses at once: `F3` `C` copies an
  object.
- Enter repeats the last command.
- Holding Shift while pulling a line keeps it level or upright.
- F1 gives help. With a menu open, it explains the line under the bar.

**Fields are typed over, not replaced.** Whenever one opens with a value in it, press Home
and Ctrl-End first. Otherwise .125 typed over 0.0625 becomes .12525.

## Positions

One unit is 1/16 inch, until F6 E changes it. X goes right and **Y goes down**.

| To | Do |
|---|---|
| Draw on a grid | F6 G and the spacing, then F6 S to snap to it |
| Type a place | `Q`, then the distance from the base point across and down |
| Set the base point | Alt-B |
| Go to an end or the middle of a line | choose it with `R`, then Alt-E or Alt-M |
| Change how far an arrow key goes | type the number |

Snap holds the points of lines and shapes. It doesn't hold the points of dimensions, or
the origins of objects. Press Alt-S first, which puts the cursor on the grid once, or type
the place with `Q`.

In `Q`, clear each field with Ctrl-End, and press Enter in each one or it doesn't count.
Decimal inches (F6 U D) are easier to type than feet and fractions.

## Drawing

| To draw | Key | Then |
|---|---|---|
| Line, box, ellipse | `L`, `B`, `E` | the other end or corner |
| Joined-up line | `M` | point after point, Esc at the end |
| Circle | `C` | from the centre, a point on it |
| Circle through three points | `I` | the other two points |
| Arc | `A`, or Alt-A for more than half a turn | from the centre, both ends |
| Bent curve | `Y` | the other end, then the point that pulls it |
| Smooth curve | Ctrl-V | four or more points, Esc at the end |
| Double line, for walls | Alt-L | the other end, then a number for each end |
| Parallel line | F2 P | nothing: it copies the last line to the cursor |
| Text | `T` | words, angle, size |
| Dimension | `D`, `H` or `V`, `C` | second place, place of the line, size |
| Pattern | Alt-F | the other corner, then a pattern |

- **Double lines** make neat corners. F6 D sets the gap. At each end, 0 stops both lines
  level, 1 runs the left one on and stops the right one short, 2 is the other way round,
  and 3 stops both short. Left is as you look along the line from its first end. For
  upright lines, 1 and 2 change places. Lines drawn from right to left are turned round.
- **Patterns** come from a library, or from any object in the drawing. Load
  `LIB\PATTERN1.LIB` for 14 of them.
- **Dimensions** write their own figure, in the units of F6 U. In metric, a scale of 1
  means 10 cm a unit.
- F6 L sets the line style, 1 to 7, and F6 W the width, for what's drawn next. Circles and
  arcs always look solid on the screen.

## Changing

These work on the yellow line. `R` chooses the nearest one in the current object, and `G`
goes to the next.

| To | Key |
|---|---|
| Delete, bring back | `U`, Alt-U |
| Move | `J` moves its nearest end to the cursor |
| Move one end | `O`, new place, Enter |
| Cut in two | `V` |
| Make two lines meet | `X`, choose the other with `G`, Enter |

## Objects

An object is a group of lines with a name. It can be placed many times, and each copy can
have its own angle and size. A change to one changes them all.

| To | Key |
|---|---|
| Start one, with the cursor at its origin | `N`, name |
| Make one from what's there | F3 G, two corners, name |
| Choose one | F3 P, or Alt-O for the next |
| Place a copy at the cursor | F3 C |
| Turn or size this copy | F3 R, F3 S |
| Move this copy | F3 M |
| Mirror or stretch all copies | F3 X, F3 Y, F3 T |
| Make a copy that's separate | F3 L, name |
| Remove this copy | F3 E |
| Save the objects as a library, load one | F4 O S, F4 O L |
| Place an object from the library | F3 A |

F3 D opens a window with every number in the drawing: names, places, angles, and the
points of each line. They can all be changed there. Tab goes to the next part, and PgUp
and PgDn go through layers, objects and lines.

## Layers and views

| To | Key |
|---|---|
| Make a layer, go to the next | Alt-N, Alt-Y |
| Hide a layer | F3 D, Tab, Enter to Status, then Up. Down shows it again |
| Zoom to a box | `W`, two corners |
| Zoom | `Z` and a number: 0.5 comes closer, 2 goes away |
| Move the view, show everything | `P`, F5 A |
| Switch between ten views | Shift-F1 to Shift-F10 |
| Redraw | F5 R |

## Files

| To | Do |
|---|---|
| Save, open | F4 D S, F4 D L |
| Save or read the drawing as text | F4 C S, F4 C L |
| Change the letters | F4 F L, such as `FON\TRIPLEX.FON`, then redraw |
| Record keys, play them | F4 M S and `%` at the end, F4 M L |
| Export HPGL | F8 O T `HPGL-DRV.EXE`, F8 O C `HPSF-A.CFG`, F8 O D file name, F8 P |
| Export WordPerfect Graphics | F8 O T `WPG--DRV.EXE`, F8 O D file name, F8 P |
| Print | F8 O T `HPLJ-DRV.EXE` or `DOT--DRV.EXE`, F8 P |
| Count the objects and add up their prices | F8 C, with the prices in `OBJCOST.DAT` |

`OBJCOST.DAT` is a text file with an object's name on one line and its price on the next.

## Traps

- **Type the ending of a file name.** `HOUSE` is saved as `HOUSE`, not `HOUSE.DWG`.
- **Export only covers what the view shows.** Zoom out first.
- **The text form loses things:** joined-up lines and smooth curves lose their points, and
  hidden layers come back shown. A semicolon in a text loses the rest of the file, and one
  drawing hung the program when it was read back. Reading it adds to the drawing that's
  open. Keep the `.DWG`.
- **A library holds only the current layer's objects.** Saving over a longer library leaves
  the end of the old one in the file, so delete it first.
- **Don't open an empty drawing and save it again.** The program hangs, and the file grows
  until you stop it. Draw something first.
- A smooth curve stops a little short of its last point. With three points it doesn't show
  at all.
- After a wrong font name some letters break, and the program can hang.
- The unit setting isn't saved in the drawing, so dimensions can come up in feet or in
  metres. Nor is the font.
- F9 clears the drawing. If it's empty already there's no question, and a Y then starts a
  curve.
- In the list of patterns, the empty first line is an object without a name.
- Alt-R sets the program's own colours, a blue sheet with a grey panel.

## What it's good at

Plans and simple diagrams with parts that repeat. Walls join cleanly, copies take two keys,
and any object can be a pattern. The cost report turns a plan into a shopping list. It isn't
for artwork, since there are no colours and no solid areas.
