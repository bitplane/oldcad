# Using PrintCADD 3-D (DOS, 1992)

[![A brick bread oven, from four sides](pictures/printcadd-3d.png)](https://youtu.be/0ivcfxF6r3s)

PrintCADD 3-D is a 3D drawing program for MS-DOS. It builds things from flat faces and lines in
space, fills the faces, and hides what's behind them. It shows up to four views at once, in
perspective if you like. Its drawings are `.GVF` files, with a `.LYR` file for the layers.

These notes are from using version 1.09, from July 1992, in DOSBox-X. Things that were only read
about, and not tried, are marked *(not tried)*.

**If you turn on `Optimise`, give it a folder of its own.** With the folder it suggests, the program
deletes your drawing when you quit, even if you tell it to save. As it comes, `Optimise` is off, and
nothing gets lost.

There's a [film of drawing a round brick oven](https://youtu.be/0ivcfxF6r3s) in it.

## Getting it

It's `h110.zip`, 676,407 bytes, on
[Libris Britannia](https://discmaster.textfiles.com/browse/10594/LibrisBritannia.cdr/graphics/cad_draw/h110.zip).
The program, the manual and the sample drawings are three self-extracting files inside it.

It's shareware: "not a free product nor is it in the public domain". You may try it, and after a
reasonable time you were to register for $75. Nothing is locked or limited. A reminder comes up at
the start, and any key closes it. Copies may be passed on unchanged.

## Installing and starting

1. Unpack `PRCSHARE.EXE` and `HELP.EXE` into a folder such as `C:\PC3D`. We used 7-Zip. They should also
   unpack themselves when they're run *(not tried)*.
2. Type `PRCAD`. The first time, it asks for the screen. Choose `Vga 640x480`. Press a key at the
   title pages.
3. As it comes, the program writes every line straight into your drawing, and there's no undo. If you
   want to be able to quit without keeping your changes, make a folder such as `C:\COPY`. Then choose
   `System`, `Directry`, `Optimise`, and type `C:\COPY`. Typing a folder there turns it on, and so does
   Return on the folder it suggests. Deleting `PRCAD.DEF` turns it off again, and loses the other
   settings too.
4. Leave `Drawing` where it is, or the names of your layers get lost, see below.

The settings are kept in `PRCAD.DEF`.

## How commands work

- Alt and a letter opens a menu at the top: `File`, `Edit`, `Output`, `System` or `Help`.
- `Edit`, `Cad/cam` opens the drawing menu, with its 16 groups. All drawing is done from there.
- Press the capital letter of a command, which isn't always the first: `pLot`, `Mdfy`, `cOlr`.
  Return takes the highlighted one, and Escape goes back.
- While a command waits for a place, there's an `@` at the end of the top line. Escape or the right
  mouse button then opens the Draw menu. **`Exit` in that menu ends the command.**
- `Line` goes on asking for points until you do that.

F1 is help. F3 records keys as a macro, and F4 plays one.

## Positions

x goes right, y goes up the screen in the plan, and z comes towards you. So z is height.

| To | Do |
|---|---|
| Move the cursor | the arrow keys, one grid step each, or the mouse. Return or the left button takes the place |
| Type a place | Escape, `cOords`, `Absucs`, then x, y and z |
| Type it from the last place | Escape, `cOords`, `Relucs` |
| Go to a corner, a middle or a centre that's there | Escape, `Near`, `Midpt snap` or `Center` *(not tried)* |
| Keep to one axis | Escape, `Locks` *(not tried)* |
| Draw on a face | `Ucs`, `ucstoSurf`, and pick one of its edges. x runs along that edge |

A place outside the window is refused with "Point off screen!", even if you type it. Zoom out first.

After `ucstoSurf`, look which way y goes. On the front of a box, picked by its top edge, it went down.

## Drawing

A new drawing asks for a name, the units, the longest side, two corners of the window, and the grid
step for x, y and z. There are 43 kinds of units. The file is always in inches.

| To | Do |
|---|---|
| Lines | `Line`, `Line`. They belong to nothing yet, so end them with the next row |
| Turn those lines into a face, or keep them as lines | `Mdfy`, `surf Last`, then `Closed` or `Open`, then a place for the centre |
| Triangle, rectangle, slanted rectangle | `Line`, and its name. These are faces at once |
| Circle, arc, ellipse, smooth curve | `Curv`. It asks for the number of sides first |
| Give a face thickness | `Surf`, `Thickness`, pick an edge, type the height |
| Push it along a line | `Surf`, `Extrude`, then two points |
| Cut the end off at a slant | `Surf`, `Cutatplane`, a height, then three points of the plane |
| Join two outlines | `Surf`, `Join` |
| Turn an outline into a round shape | `Surf`, `Revolve`, then two points of the axis |
| Copies round an axis | `Surf`, `radArray` |
| Letters | `Text`, `Fontselect`, then `Textscale`, then a way to place them. A new drawing has a tiny scale |
| Dimensions | `Dims`. Set the letter scale and `arrowScale` first. `Horizontal` asks for the place of the line and then the two points. `Aligned` asks for the two points and then the place |
| Colours, dashes, patterns | `cOlr`. They count for what you draw next, also in the next drawing |
| Layers | `lAyr`, `Create` and `Select`. `Lock` turns one off |

With `Aligned`, the place can become the new end of the line by the second point, so its side lines
slant if the place isn't square to the points.

**Arcs.** `sTart` and `End` are degrees, and the arc always runs counter-clockwise from Start. It
covers the difference between the two numbers, whichever is larger: Start 300, End 60 gives 240
degrees, from 300 to 180. To cross 0, type an End above 360, such as 420. An End typed as 0 is taken
as 360. The settings stay for the next curve, so look at them before a full circle. An arc isn't
ended as a surface. Use `Mdfy`, `surf Last` if you want that.

**The centre of a face matters.** Filling starts there and spreads to the lines. Put it inside the
shape. Escape puts it on the first corner, and the fill goes wrong.

**A face with a hole** is two outlines, drawn one after the other, before `surf Last`. Put the centre
between them. `Thickness` works on it too, and makes a proper hole.

## Changing

| To | Do |
|---|---|
| Move, copy, turn, scale, recolour or delete | `Grup`, the command, `New group`, then `Add` or `Boxadd`, then `Finish` |
| Move one corner | `Mdfy`, `Move point`. A closed rectangle has its first corner twice |
| Stretch | `Mdfy`, `Stretch`, a box round the points, and two places |
| Take back the last line, row or surface | `Mdfy`, `Deletelast` |
| Get rid of deleted things in the file | `File`, `Purge` |

`cHangecolr` asks nothing: it gives the group the line colour that's chosen now. `Scale` has one
factor for all directions.

There's no undo but `Deletelast`. A turn of 90 goes counter-clockwise, seen from the second point of
the axis.

**Check what you picked.** The program offers the first surface it finds under the cursor, and in the
plan a whole pile of edges can be in one place. The one that's offered turns dotted. `Next` goes to
the next one. It's easier to thicken things in a turned view, at an edge that stands alone.

## Looking at it

`vIew` has the plan, front, back, left, right and bottom, and `Rotatexyz` for any other. Type these
turns to look from the front, a bit from above, with the uprights upright:

| From | x | y | z |
|---|---|---|---|
| the right, 30 round and 30 up | 303.69 | 334.341 | 16.102 |
| the left, 30 round and 30 up | 303.69 | 25.659 | 343.898 |
| the right, 45 round and 30 up | 309.232 | 322.239 | 26.565 |
| the left, 45 round and 30 up | 309.232 | 37.761 | 333.435 |

Turns about z go clockwise, and the other two counter-clockwise.

| To | Do |
|---|---|
| Hide and fill | `Rdrw`, `Quickhide`, `Newsort`, `Truesort` |
| Hide, lines only | `Rdrw`, `Hiddenline`, then the same |
| Zoom | `Zoom`, `Level zoom`, a number, then the middle |
| Perspective | `Wndw`, `Projection`, `Perspective`. A vanishing point, the distance of the eye, and how near things are cut off |
| More windows | `Wndw`, `Create`, and two corners. `Select` changes between them |
| See behind the menu | `vIew`, `lOok` |

`Centresort` is the first choice, but it made mistakes with a hole and with long boards. `Truesort`
got the same pictures right. The hidden picture isn't saved. It's gone at the next redraw.

## Files

**Saving.** There's no save command. Every line is written to the drawing at once, and `File`, `Quit`
asks nothing about saving. With `Optimise` on, the program works on a copy in that folder, and
`Quit` asks "Save Current Edits?". Yes puts the copy in place of your drawing. No leaves your drawing
as it was.

**Layers get lost** if `Drawing` is set to another folder. The `.LYR` is written beside the drawing,
but `File`, `Load` looks for it in the program's own folder. Without it, all layers are shown and
there's one name, "No name". Copy the `.LYR` from your drawing folder to `C:\PC3D` before you load.
That brought back the names and the hidden layer.

**Parts.** A part is a font of two characters:

1. `File`, `Create`, `Font`. Keep it to a square inch about 0,0. Take 110 or more words of storage,
   and 2 characters. The first one is the space. Draw a rectangle for its width.
2. Quit, load the font again, press `!`, and draw the part.
3. In DOS, copy `NAME.FNT` to `NAME.SRF` in the program's folder.
4. `Surf`, `Surf part` places it.

A part comes in as lines, not faces. Repeat its first point at the end, or the last line is missing.

After `Surf part`, choose how to place it. `Box` takes three points, and giving the two lower corners
the other way round mirrors the part. `bEtween` takes two points, and first offers `X scale` and
`Y scale`, then `Cont`: the part is stretched to the distance, at that angle.

**Printing.** `Output`, `Print`, `printFile` writes a `.PFL` for a dot matrix or laser printer, with
hidden lines removed if you ask. Take `Continuous`. After `Touchup` it finished the file and then
answered no more keys. Output on a real printer: *(not tried)*.

**Plotting.** `Output`, `plOt`. Press `Port` until it says `File`. It writes HP-GL as `.HPG`. All
lines are plotted, also the hidden ones.

## Traps

- **With `Optimise` on, and in the same folder as the drawing, both answers to "Save Current Edits?"
  delete the drawing.** That goes for drawings you had saved before, too.
- `3ptArc` through three points that stand upright, with the same x, went wrong: the file had dots of
  the screen in it. Draw it with `ptRadcirc` in a front or side view, with the axes set to the view.
- `Thickness` goes along your own axes, not the drawing's. After you set the axes to the front view, a
  flat rectangle gets thicker towards you, not up.
- `Truesort` can draw a hidden face over one in front of it, when there are many. We saw the edges of a
  slab's bottom through its top.
- `File`, `Create` with the name of an old drawing replaces it without asking. It keeps the layers of
  the old `.LYR`, though, even if you threw the old drawing away with No. Delete the `.LYR` first.
- Letters and dimensions are only lines afterwards. A dimension doesn't change with the shape.
- User patterns are in `PRCAD.DEF`, not in the drawing. Another copy of the program shows its own.
- `Edit`, `Touchup` lets you improve a picture for printing. It warns that nothing is saved.
- In feet and inches, 40 means 40 inches. In metres, a bare number is centimetres: 6 is saved as
  6 cm.

## What it's good at

Solid things made of boards, blocks and turned shapes: a few faces, some thickness, one `Revolve`,
and there's a filled picture in perspective. A turned post with 112 faces took a minute. It's poor at flat
drawings with many dimensions, and at anything that you want to change later.
