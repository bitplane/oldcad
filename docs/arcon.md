# Using ArCon+ 5.0 (Windows, 2004)

[![A bakery with a flat above it](pictures/arcon.png)](https://youtu.be/wrbU9-x54cY)

ArCon+ is a Windows program for designing houses, by mb Software and Eleco Software. You draw a
plan, and it builds the house in 3D. Its projects are `.acp` files.

These notes are from using version 5.04 in English from 2004, as a trial, under Wine.
Things that were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a bakery with a flat above](https://youtu.be/wrbU9-x54cY) in it.

## Getting it

There's a trial from the maker that does everything for 30 days, saving included. The full
version cost £150. The trial's licence is for one user on one computer. It doesn't allow
passing the program on.

It's on a magazine's disc from 2004, "Homebuilding & Renovating - Design Your Dream Home",
[DiscMaster item 13390](https://discmaster.textfiles.com/browse/13390), as `ArCon.exe`. The
same disc has a demo that can't save.

## Starting it

Start it and click Continue on the notice about the trial. File > New asks for the height of
the first storey, then shows an empty plan.

It runs under Wine 11. Don't use Wine's virtual desktop, because the panels of tools don't
show in it. The F keys did nothing there, so use the icons.

## Drawing

The plan is in centimetres. The tools are at the left. Click one to use it, hold it down to
choose another kind, or right-click it for its settings. Move the mouse away after clicking,
or the panel opens over the plan.

| To draw | Clicks |
|---|---|
| Walls in a row | the corners, then the first one again |
| One wall | start, end |
| Round wall | start, end, a point that it goes through |
| Circle of walls | middle, radius |
| Door, window, wall cutout | one, on a wall, for the left end |
| Stairs | start, end, the side for the width |
| Roof | one, on an outer wall, for a roof over the whole house |
| Roof on part of it | two corners |
| Dormer | the two ends of its front, on a roof |
| Pillar, chimney | its lower left corner |
| Block | its middle, two corners, or any outline |
| Section, dimension | two ends |

Roofs, stairs, dormers, beams and blocks open a window for their sizes. Escape closes it and
keeps the tool. Double-click anything in the plan to change it later.

### Storeys

| To | Do |
|---|---|
| Add one | Floor > New top floor, New floor above current, or New bottom floor |
| Copy the walls to it | choose "Floor plan only" in the same window |
| Change its height or name | Floor > Edit current floor |
| Go to another | the list in the bar at the top |

A wall is always as high as its storey.

### Doors and windows

Right-click the tool and type the width, the height, and the height above the floor. Then
click along the walls.

The height above the floor counts from under the floor covering. Type 91 for a sill at 90 on
the ground floor. The plan shows the real one, such as "SH 90".

### Stairs

There are straight, L, U, winding, curved and spiral stairs, and a ramp. The clicks set the
length of the run. Then type the number of steps and leave the tread alone. If you type both,
the stairs change their length.

### Roofs and dormers

| Roofs | Dormers |
|---|---|
| free, pent, gable, hipped, part-hipped, mansard gable, mansard hipped, barrel | flat, pitched, triangular, trapezium, hipped, barrel, bat, terrace |

Each side of a roof has an overhang, a pitch, and a height at the wall. For a house 6 metres
deep with a pitch of 45 degrees, an attic storey of 450 was high enough. If it's too low, the
program warns that the gables may be missing.

Keep the front of a dormer off the line of the outer wall. Otherwise the wall blocks its window.

### Rooms

Closed walls make a room. Double-click its name to rename it, add a note, or see its area and
volume. The Apartment menu puts rooms together.

### More buildings, and the ground

Building > New adds a house with storeys of its own. The terrain tool draws the plot, other
areas and high points.

## Positions

- Clicks snap to a grid of 50 cm and to other walls. The position is shown at the bottom.
- Use the button for numbers at the lower left to type exact lengths while drawing.
- In the windows for sizes, Tab doesn't pick out the old number. Press Home, then Shift+End,
  then type.
- Doors in thin walls need an exact click. Zoom in first.

## The house in 3D

The two icons with the plan and the house change between the plan and the 3D view.

| To | Do |
|---|---|
| Walk | switch on Walkthrough, hold the left button and move |
| Change the look | hold the icon with the cube: wire frame, plain colours, textures, hidden lines |
| See shadows | the lightning icon, for a few seconds of raytracing |
| Colour a wall | drag a colour from the catalogue onto it |
| Add furniture | drag it from the catalogue |
| Change its size | double-click it. Tick "allow distortion" to change one side alone |

Drag slowly from the catalogue, and wait a moment before letting go.

## Files

| To | Do |
|---|---|
| Save | File > Save As, as `.acp` |
| Save the 3D model | File > Export as > VRML |
| Save the plan | File > Export as > DXF, HPGL, EMF or MB Exchange |
| Save the walls and openings as 3D sizes | File > Export as > PCF, and choose a folder |
| Save a picture of the 3D view | File > Save as picture *(not tried)* |

The DXF is a flat plan of all storeys on top of each other, with a layer for each, and without
the roof and the stairs. The HPGL has only the storeys that Floor > Visible floors shows. The MB
Exchange file is text, and its plan has the roof, its timbers and the stairs too. The PCF is
also text, one file for each storey, with every wall and opening. The VRML has all
storeys and buildings. The three boxes in its window leave out textures, objects and lights.
"Without objects" leaves out the furniture and the ground.

An `.acp` has the names of furniture, doors, windows and textures, and not the things
themselves. They're in the program's folders.

## Traps

- Close every message before you go on. Clicks elsewhere are lost.
- After typing the height of a high point, answer the question about it. Nothing else works
  until then.
- A round wall is saved as a row of straight ones.
- A chimney needs a piece on every storey.
- Furniture can sink through an upper floor. Double-click it, take the tick off "Adjust height
  ('after free fall')" and type 0 as its height above the floor.
- A roof can be higher than its storey, and then there's a hole in the end walls. Make the storey
  as high as the top of the roof.
- In the window for a beam, the second Tab lands on a button and not on the height.
- File > Send starts an assistant for sending mail.
- An export counts as a change, so the program asks to save again.
- The plan has a box with the project's name and the date. Leave the owner and architect
  empty in the project details if you'll give the project away.

## What it's good at

Houses with several storeys, stairs, dormers and nearly any roof, seen in 3D a few seconds
after drawing the plan. A small cottage takes a few minutes. It's poor at anything that isn't
a building, and at giving the roof and stairs to another CAD program, since its DXF leaves
them out.
