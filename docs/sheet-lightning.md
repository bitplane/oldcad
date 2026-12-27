# Using Sheet Lightning 3.60 (DOS, 2000)

[![A watering can for seedlings](pictures/sheet-lightning.png)](https://youtu.be/8z6gSWg9zPo)

Sheet Lightning is a DOS program for sheet metal, by RevCAD of Nottinghamshire. You place
pipes, cones, ducts and adapters in a room in 3D and join them. It works out how they cut
each other, and unfolds each one into a flat pattern that you can cut out and roll up.

These notes are from using version 3.60, from 2000. Things that were only read about are
marked *(not tried)*.

There's a [film of drawing a watering can for seedlings](https://youtu.be/8z6gSWg9zPo) in it.

## Getting it

It's on the CICA 32 CD-ROM of August 2000, disc 4, as
[sheet360.zip](https://discmaster.textfiles.com/browse/10267/CICA%2032%20For%20Windows%20CD-ROM%20%28Walnut%20Creek%29%20%28August%202000%29%20%28Disc%204%29.iso/disc4/cad/sheet360.zip).

It's shareware, free to try and for work without profit. There's no time limit. Without a
key it has one limit: **patterns and 3D models can only be exported for designs with at most
two pieces, and none of them oblique.** You can still draw, cut, look at, save and reopen
bigger ones.

## Starting it

Go to its folder and type `SHEET`. It needs a VGA screen and a mouse, and it ran in DOSBox-X.
A title page comes up, and then a question whether you want the Design System or the
Parametric System. Choose the first to draw.

## The screen

You look into the corner of a room with a tiled floor. x goes to the lower left, y to the
lower right and z up. The menus are at the top, and open with Alt and the letter that has
another colour. The commands on the left come in three pages, which `next..` and
`previous..` turn.

A box from the corner of the room to the cross shows where the cross is in space. `X`, `Y`
and `Z` on the left say which ways the mouse can move it. Switch one off to hold it still.

The room has a size, 1000 by 1400 by 500 at first. Nothing stops you from drawing outside.
Change it with `Scene`, `Room Size`. For small things, do that first.

## Drawing a pipe

1. Switch on `ORTHOG`, on the second page. Pieces then run along x, y or z.
2. Press F5 and type where the pipe begins, such as `600,700,100`.
3. Move the mouse the way it should go.
4. Press F5 and type its length. Click.

It gets the normal diameter, which is 150 at first. `Compute`, `GRID`, `Default` changes that.

**F5 is the key to remember.** Whenever the cross is on the screen, F5 opens a box for a
number. It takes a position, a length, an angle or a diameter, whatever the command is
waiting for.

## Changing its shape

Pick `SECTION`, choose a shape from the list and click on the piece. Then slide along it to
one end, or type the distance after F5, and click. The distance counts from the end that's nearer
to your first click. Now give the sizes. Doing this at one end only makes a cone or an adapter.

| Command | What it gives |
|---|---|
| `CIRC` | a round end |
| `REG` | a regular one. It asks for the number of sides first. The number in the list that's lit up counts, not what you type |
| `RECT` | a rectangle |
| `ADAPT`, `ADAPTEND` | a rectangle with round corners, or an end that goes from square to round |
| `OVAL` | an oval |
| `ROOT` | a radius for the folds of a rectangle |
| `PROPORT` | changes the size in proportion |

`SEAM` turns the seam to where you want it. It starts at the top of a lying pipe.

## Joining pieces

| To get | Do this |
|---|---|
| a branch at right angles | `SLIDE`, click on the main pipe, F5 and the distance along it, click, move away, F5 and the length, click |
| a branch at an angle | the same with `ORTHOG` off, and `ANGLE` after the distance |
| a bend | `SLIDE` to the very end of a pipe and carry on from there |
| a bend in segments | make a bend of two pieces, then `LOBSTER` |
| an oblique piece | `OBLIQUE`, then move the end sideways |

It then asks **Match Up Element**. Yes makes the end of the new piece fit the one it stands on.
At the end of a cone it also asks for the `Match Dimension`. `Taper` changes the end that
touches, `Grow` the whole piece.

**For a thinner branch**, first switch `Match`, `Copy Face` to Off. As long as it's On, the
branch gets the diameter of the main pipe, whatever you set before and also when you answer No.

## Cutting and unfolding

Pieces run through each other until you cut them.

- `Compute`, `Cut_Wire_Model` cuts the wires.
- `Compute`, `Cut_3D_Model` cuts the skin, so that you can see it with hidden lines.
- `FLAT` on the third page shows a piece and its flat pattern side by side. `SOLID` shows the
  piece alone, with its hole.

A curve is made of straight pieces, one for every 15 degrees. `Compute`, `Increment` changes
that, down to 5 in our try.

**The sheet.** `Arrange`, `Pattern` puts patterns on a sheet of paper. Choose the piece, move it to
its place, press F5 to type an angle, and click. `Wire Frame` adds a view of the design. The
size of the sheet is in the `Sheet` menu.

The pattern is seen from the outside of the pipe. `Compute`, `DATA`, `In/OutSide` turns it into
the mirror image. It has no thickness, no overlap for the seam and no flange, so add those
yourself.

## Parameters

`File`, `PARAMETRIC` opens the other half of the program. `ANALYSE` or `CREATE` finds all sizes
of a design: diameters, lengths, distances, offsets. Click a number, type another and the
design changes with it. `MARK-MODE` and `RETAIN` keep only the sizes that matter, and
`SAVE AS` asks for a name and a title.

It's a list of sizes with no formulas between them.

## Files

| File | Holds |
|---|---|
| `.GRD` | the design, as plain text. The cuts and patterns aren't in it, and get worked out again |
| `.GRP` | the same for the parametric half. The designer opens it too |
| `.PAR` | a title, and which sizes to show |

`Output`, `FILES OUTPUT` writes these:

| Choice | What you get |
|---|---|
| DXF 3D-Design | lines after `Cut_Wire_Model`, faces after `Cut_3D_Model` |
| DXF Pattern | outlines, holes and fold lines on three layers, one pattern below the other |
| HPGL Pattern | the same for a plotter. One unit is 1 mm |
| DXF Sheet, HPGL Sheet | the sheet as you arranged it |
| XY-Coords Sheet | a list of points, rounded to whole numbers |

There are no units in a design. If you draw in millimetres, the HP-GL is full size, and a
program that reads HP-GL prints it so.

## Traps

- **Cut before you export.** Without a cut, the hole for a thin branch comes out with its
  sides chopped off, and is almost 10 too short for the branch in one of ours.
- With more than two pieces, or an oblique one, the export is refused, and may leave an empty file.
- `New` keeps the size of the room from the last design, and the switches on the left stay as
  they were.
- `SECTION` can grab the wrong piece where two are close together. Click where only one is.
- If a file with that name exists, it asks before it overwrites.
- A bend in segments turns into separate pipes for good. To change its radius, make it again.

## What it's good at

Two pipes that meet at an odd angle, or a square duct that has to become round, take a
minute, and the patterns are right. We printed out the numbers and checked: the edge of a
branch and the edge of its hole are equally long, and the points agree with the formulas to
five decimals.

It isn't a drafting program. There are no dimensions on the pattern, no text and no plain
lines.
