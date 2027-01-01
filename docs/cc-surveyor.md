# Using CC-SURVeyor 4 (DOS, 1990)

[![A field divided by a fence](pictures/cc-surveyor.png)](https://youtu.be/FXMhRgqF9Wo)

CC-SURVeyor is a program for land surveyors and road designers, for MS-DOS, from CIVILcomp in the
United States. You type bearings and distances, and it works out where the points are, how big the
land is, and what the plan looks like. It has two parts: CC-COGO does the sums, and CC-PLOT the
plots. A survey is a `.CCC` file with a `.LAY` file beside it. Both are text.

These notes are from using the shareware copy of version 4, of December 1990, in DOSBox-X. Things
that were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a field shared in two halves](https://youtu.be/FXMhRgqF9Wo) in it.

## Getting it

It's `cad063.zip` on the [CAD Tools CD-ROM](https://discmaster.textfiles.com/browse/6432/), and disk
926 of the [PC-SIG Library, ninth edition](https://discmaster.textfiles.com/browse/10621/).

It may be used, copied and passed on, as long as all the files stay together and nobody charges more
than $20 for the disc. There's no time limit, and nothing asks for a key. Registering cost $200 for
CC-COGO, $100 for each other part and $400 for all four. The shareware copy

- holds 99 points in a file instead of 4000
- lacks the parts that balance a traverse (CC-BALance) and work out contours (CC-CONTour). Their
  menu items are grey.

It needs EGA or VGA. A mouse is optional.

## Starting it

1. `CC.EXE` unpacks itself. In DOSBox-X that crashed, so unpack it with 7-Zip instead. It's an ARJ
   archive.
2. Type `COGO` for the sums or `PLOT` for the plots, in the folder with the files.
3. Settings > ccc Path sets the folder for your surveys, and Settings > View/save keeps the
   settings.
4. In COGO, choose Settings > Toggles and switch on Description, Lines and, if you want everything
   on paper, Printer.

Press the first letter of a menu to open it. Then the capital letter of an item moves the bar to it,
and Return starts it. A mouse works too. Under the box, the program asks for one thing at a time.
Return goes on, and Escape goes back or leaves. The bar at the bottom shows the toggles, the
command, the current point and the layer.

F10 shows the plot at any time, F4 the area, and F1 help with angle codes and searches.

## Positions

Everything is a numbered point. **North comes first, then east.** Edit > edit/enter Points sets one
by its coordinates, with a height and a description of up to 12 characters. Point 0,0 isn't allowed.

A direction is an angle code, and then an angle:

| Code | The angle is |
|---|---|
| 1, 2, 3, 4 | a bearing in the north-east, south-east, south-west or north-west quarter |
| 5 | the bearing from one point to another. It asks which |
| 6, 7 | turned left or right from the last line *(only right tried)* |
| 8, 9 | turned left or right from straight on *(not tried)* |
| 0 | the same as the last one |
| - | not a line but a curve |

**Angles are degrees, a point, then minutes and seconds.** 12.3045 is 12 degrees 30 minutes 45
seconds, not twelve and a third. So 12.5 is 12 degrees 50 minutes. With the Azimuth toggle, code 1
takes any angle clockwise from north.

Distances are in feet, and areas in square feet and acres. The sums are the same for metres, but
the acres are wrong then.

## Commands

| To | Command |
|---|---|
| Walk round a boundary | Cogo > Traverse: start point, its north and east, then angle, distance, description and number for each new point |
| Go round points that exist | Cogo > Inverse: the point numbers. It gives bearings and distances |
| Find the area | the same, back to the first point, then F4 |
| Add points beside the line | Cogo > Sideshot |
| Find where two bearings, or two distances, meet | Cogo > Brg-brg, brG-dist, Dist-dist |
| Measure from a line to points | Cogo > 90 offsets |
| Round a corner | Cogo > inscribe Curve: the lines and the radius |
| Circle through three points | Cogo > 3 pt circle. It gives the centre |
| Cut off a set area | Road/lot > area/Rotate turns a side round a point, area/Slide moves a side |
| Street corners, bends, turning circles | Road/lot > Tee inter, Cross inter, Knuckle, cul De sac |
| Edges of a road | Road/lot > right of Way |
| Describe a lot | Road/lot > Lot summary: a name and the points |
| Heights from a rod or stadia | Topo > Radial topo, Stadia, Traverse/elev |
| Points every so often on a line or curve | Utility > Station line, Station curve |
| Angles and distances to set out | Utility > Radial stakeout, Curve stakeout |
| Solve a triangle or a curve | Utility > Triangles, Curve solution |
| Grades and hills of a road | Utility > Grades, tangent Inters, Vertical curve |

**In a traverse, a curve** is `-`, then its angle, radius, a number for the centre, and a
description and number for its end. A minus before the angle turns left. Afterwards, code 0 goes
straight on. In an inverse or an area, type a minus before the number of the centre: 3, -4, 5 is
the curve from 3 to 5 round 4.

**Closing error.** Walk back to the start with a new number at the end, such as 6. Then
Inverse from 6 to 1 shows by how much it misses. It doesn't give the ratio, and it can't spread the
error over the lines.

## Changing

| To | Do |
|---|---|
| Draw or erase lines | Edit > Draw lines, Erase lines: the numbers in order |
| Change a point | Edit > edit/enter Points, with its number |
| Copy or renumber points | Edit > reNumber points. Lines aren't copied |
| Move, turn or scale | Edit > Rotate/translate: two points, and where they should go |
| Delete points | Edit > Delete points: first and last |
| List them | Edit > list Used points. It can search for a description |

Give the new end of a line the number of a point that exists, and it asks before it overwrites it.

## Layers

There are seven, each with a colour, a name and a line type. Points are on a layer, and a line is
on the layer of its first point.

| To | Do |
|---|---|
| Put points on a layer | Settings > Change layer |
| Choose the layer for new points | Settings > Set cur layer |
| Rename, change line type | Settings > reName layers, linetYpes |
| Switch parts off | Settings > Layer display. What's off in CC-PLOT is left out of the DXF too |

## Plots

In CC-PLOT:

1. Plot > Scale: feet to an inch.
2. Plot > Config plotter: Hewlett Packard (HPGL) or Houston Instruments (DM/PL).
3. Plot > Origin/plot size: choose A to E, move the frame with the arrow keys, and accept it with
   the space bar. Until then the next two are grey.
4. Plot > Pen plot sends it to the serial port. plot to File writes a `.PLF` file in the program's
   folder.

Plot > Rotate view turns the plan, and an arrow at the top left shows north. Plot > Dot plot prints
the points on a dot matrix printer, but no lines.

In the plot view, Page Up and Page Down zoom, the arrow keys move, and Home shows everything. F10
keeps the last view, so press Home when new points are outside it.
Heights and descriptions aren't on the screen. They're only on paper and in the DXF.

## Files

| To | Do |
|---|---|
| Save, open | File > Save ccc file, Open ccc file |
| Add another survey to this one | File > Merge ccc file |
| Write points for another program | File > Export file: `.CCX`, with number, north, east, height and description |
| Read them | File > Import file |
| Write a DXF | in CC-PLOT, File > Save dxf file |
| Go to the other part | Modules > Plot. It takes the survey along |

The DXF has points, lines, arcs and text, on layers such as `BOUNDARY-LINE` and `BOUNDARY-PTNO`.
"Layer" leaves colours and line types out, and "Object" writes them with each thing.

## Traps

- There's no undo. Deleting points doesn't ask.
- Merge replaces points that have the same numbers, without asking. Renumber them first.
- The program takes minutes and seconds over 59 without a warning. 12.7590 became 13.1630.
- F4 and Cogo > Area also set the area back to zero. Choose Cogo > Area first, go round the figure
  and back to the start, and press F4 once.
- A curve of more than 180 degrees has the right points, but the file doesn't keep which way it
  goes. It's then drawn and measured the short way, on the wrong side. Split it in two. Do the same
  with a half circle.
- A height of 0 counts as no height.
- Spaces and commas in a description are left out.
- A description holds 12 characters and a layer name 9. Type more and the last place is
  overwritten, without a warning. Coordinates are cut the same way.
- Very large numbers, such as a northing of 9999999 feet, are saved right in the `.CCC` but spoiled
  in the exported `.CCX` (`C%` in place of the first two figures) and in DXF labels.
- Don't draw too many lines. With 99 points, 178 lines all showed on the screen, but the saved file
  had scrambled lines and spoiled descriptions, and opened with no lines at all. 90 lines were
  saved right. The limit isn't known.
- With 99 points and 90 lines, CC-PLOT showed and exported only 86 of the points and 79 of the
  lines. CC-COGO had them all. Check a large plot against the point list.
- The box for the area to cut off holds only seven characters. 18631.59 becomes 18631.9 without a
  warning. Round it yourself.
- area/Rotate and the street commands draw no lines, only curves. Add them with Draw lines, or
  walk round with the Lines toggle on.
- Reset program keeps the layer names and line types of the last survey. Leave and start again for
  a fresh one.
- In PLOT, Modules > Cogo asks for a name to save under. When we pressed Escape there, it left us at
  the DOS prompt and not in COGO. Save first, then type `COGO` and open the survey.
- On the screen, layer 1 is dark blue on black. Use another layer for what matters.

## Are its sums right?

Yes, as far as we checked: 17 surveys, with traverses, curves, crossings, areas, street corners,
heights and stakeouts, against sums of our own. Points agreed to 0.0000002 ft and areas to the last
printed digit. The exceptions are curves of 180 degrees and more, as above.

## What it's good at

Small land surveys: a boundary with its area, a lot cut to size, a curve or a turning circle to set
out. It asks clear questions, types quickly and prints each step, so a mistake is easy to find. It
isn't for drawing. A plan has points, lines, arcs and short codes, with no title, dimensions or free
text. Export a DXF and finish the sheet in another program.
