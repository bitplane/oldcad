# Using DesignWorkshop Lite 1.8 (Windows, 2000)

[![A bird-watching hide on stilts](pictures/designworkshop.png)](https://youtu.be/V8dBmPLzXt4)

DesignWorkshop is a 3D modeller for architects, by Artifice, for Windows and the Macintosh. You
build with blocks, straight into a perspective view. Its models are `.dw` files.

These notes are from using DesignWorkshop Lite 1.8 for Windows, from 2000, under Wine. Things
that were only read about, and not tried, are marked *(not tried)*.

There's a [film of building a bird blind](https://youtu.be/V8dBmPLzXt4) in it.

## Getting it

The Lite version is freeware, and may be passed on whole, but not sold. It was on magazine
discs, such as PC Format 112,
[DiscMaster item 16142](https://discmaster.textfiles.com/browse/16142), as
`DESIGNWORKSHOP_LITE-WIN.EXE`. There are versions for the Macintosh too, such as
[item 21422](https://discmaster.textfiles.com/browse/21422) *(not tried)*.

It has one limit. It doesn't save a model of more than 100 solids. The licence also says about
1000 surfaces *(not tried)*.

## Starting it

The set-up asks for US, metric or Japanese units. These notes used US, which is feet.

Under Wine 11, it needs a printer to be set up, and it crashes at the start if there are very
many fonts. If the Object Info window is blank, close the program and start it again while
Wine is still running. That worked for us once. The help doesn't open under Wine.

## The pointer in space

The pointer is a crosshair that moves over the floor. Hold Alt to move it up and down. It
moves in steps of half a foot. Layout > Preferences > Dimensions changes the steps. The big
arrow on the floor points north.

- X goes east, **Y goes south** and Z goes up. The start is in the middle of the floor.
- The bar at the bottom shows X, Y and Z, and how far you have gone east, south and up since
  the last click.
- Space jumps to the nearest handle of what is selected.

To type a place, press `x`, type the three numbers with Tab between them, and press Return. To
type a size, start to drag, move a little, press `e`, and type the size east, south and up in
the same way. Then let go. Typing doesn't work while you drag a handle.

## Drawing

| To draw | Do |
|---|---|
| Block | drag from corner to corner, with Alt for the height |
| Row of walls | Poly-wall tool: drag the first like a block, click the far top corner of the others, double-click the last |
| Rectangle, circle, arc | drag from corner to corner |
| Line | drag |
| Polyline | click the points, then the first one again, or double-click to leave it open |
| Solid from a flat shape | hold Alt, then drag one of its corners up |
| Window, door | select the block, take the Opening tool, and drag on its face |
| Opening of any shape | Poly-opening tool: click its corners, then the first one again |

A circle has 16 sides. Layout > Preferences > Circle Faceting changes that *(not tried)*.

## Changing

Click something to select it. Its corners have filled squares, and the middles of its edges
have open ones.

| To | Do |
|---|---|
| Move | drag it, or press the arrow keys |
| Stretch | drag a corner |
| Move one corner alone | hold Ctrl and drag it |
| Make a gable | drag the middle of a top edge to the centre, and then the other one |
| Tilt a roof | hold Alt and drag the middle of its bottom edge up, then of its top edge by as much |
| Turn | type an angle in Object Info, or use the Rotate tool. Drag sideways on the piece: each pixel is half a degree |
| Slope the top of a wall | point at the middle of the short top edge, press Space, hold Alt and drag up |
| Cut in two | Trim tool: drag a line across a face |
| Make four walls of a block | Edit > Wallify |
| Stretch up to what is above | Arrange > Fit Object > Upward |
| Copy in a row | Edit > Duplicate Linear |
| Copy round a point | Edit > Duplicate Circular, then click the centre |
| Make a ring or a dome | Edit > Duplicate Mitered, then click the centre. We made a ring |
| Group, ungroup | Ctrl+G, Shift+Ctrl+G |
| Change the colour | double-click the colour square |
| Change the material, phase, size or name | the Object Info window |

Phases are its layers. In the list of phases, the first column is the tick for new things, the
second locks and the third hides. Click Apply after a change.

There are 157 materials, such as brick, glass and paint. Some are lamps.

## Looking at it

| Keys | View |
|---|---|
| Ctrl+J, Ctrl+K, Ctrl+Alt+K | plan, perspective, axonometric |
| Ctrl+Y | wire frame |
| Shift+Ctrl+R | hidden lines |
| Ctrl+R | shading |
| Ctrl+Alt+R | shading with shadows |
| Ctrl+= | Lights & Textures, the only view that shows materials |
| Ctrl+T | save the view, with a name |

- Drag with the Eye tool to go round the model. Double-click the tool to fit everything in.
- To stand in front of the model, take the Eye tool and type a place with `x`. A Z of 6 feet is
  the eye of a tall person.
- In Lights & Textures, the arrow keys walk and turn from the start. Don't click the walk tool,
  as that leaves it, and then the arrow keys move the model.
- Arrange > Sun & Shading Settings has the hour, the date and the latitude for the shadows.

## Files

| To | Do |
|---|---|
| Save | File > Save As, as `.dw` |
| Save the model as DXF | File > Export 3D > DXF Model |
| Save a plan as DXF | File > Export 2D > DXF Drawing |
| Save the view as lines | File > Export 2D > PICT Drawing. The grid is in it too |
| Save the model with materials | in Lights & Textures, File > Save As, as 3DMF |
| Save a picture | in Lights & Textures, File > Export 2D > Pixel Image. BMP worked. JPEG, GIF, PCX, PNG, TIFF and PICT are in the list too *(not tried)* |

A `.dw` is text. It has the solids, openings, colours, phases, groups and saved views, and the
names of the textures.

The DXF is always in inches, with north up and a layer for each phase. Things on hidden
phases aren't in it. The 3DMF has the names of all the materials, and the pixels of the textures
that are used, and those belong to the maker.

## Traps

- Notes and pencil lines aren't saved in the `.dw`.
- Under Wine, the box for a note can open behind the main window, and the program seems stuck.
- Press Alt before the mouse button. Otherwise the thing moves sideways first.
- An opening starts a little after the place where you pressed. Look at the bar.
- A line for Trim has to start and end inside the face.
- The centre for circular copies is taken at the height of the crosshair. Type a Z of 0 first.
- The centre for mitred copies has to be straight east, west, north or south of the block.
- After typing a name in Object Info, click the arrow tool. Otherwise the next thing you type
  goes into the name.
- Importing the program's own DXF brought in layers and no objects. Importing its own PICT
  brought in nothing.
- A model that's opened while the window is maximised may fill only a part of it. Restore the
  window and maximise it again.
- Changing the units changes the numbers in the file, and not the size of the model.
- Read the length of a turned piece before you close the file. When it's opened again, Object
  Info gives only the outer size, with an angle of 0. The 8'4" brace of our bird blind says
  7'11" by 3'8". The file still has the true corners and the turn.
- Object Info gives one size for a whole group. Read the pieces before you group them.
- An opening doesn't take a typed height. Drag it.
- Choosing a material with several pieces selected shows its name, but doesn't change the
  pieces. Set it on the first piece. New pieces take the last one you chose.
- Space can jump to a corner when you want the middle of a thin edge, and a corner lifts the
  whole top. For lumber 2 inches thick, a snap of 1 inch lets the pointer reach the middle.
  Look at the bar, and look at the model from behind too.

## What it's good at

Quick buildings, shelters, furniture and anything else made of straight pieces. You can walk
round it a few minutes after starting. It's poor at curves, which are always made of flat
sides, and it has no dimensions, so it isn't for working drawings. The limit of 100 solids is
soon reached with frames, fences and steps.
