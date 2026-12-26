# Using FloorPlan 3D 7 (Windows, 2002)

[![The plan of a bathroom for a wheelchair](pictures/floorplan-3d.png)](https://youtu.be/aNSv1XYG7Ik)

FloorPlan 3D is a Windows program for designing houses, by IMSI. You draw a plan, choose doors,
stairs and roofs from a list, and walk through the house in 3D. Its plans are `.bmf` files.

These notes are from using version 7.0.289 from 2002, as a trial, under Wine. Things that were
only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a bathroom that a wheelchair can turn in](https://youtu.be/aNSv1XYG7Ik) in it.

## Getting it

There's a trial from the maker that runs for 15 days and saves. A notice at each start shows the
days left. It can't be unlocked, so after that only the full version works. The licence is for
one computer, and doesn't allow taking the program apart. It says nothing about the drawings
that you make.

It's on a magazine's DVD, [DiscMaster item 42121](https://discmaster.textfiles.com/browse/42121),
as `Full/FPlan3D/Trial/FloorPlan3Dv7.exe`.

## Starting it

Start it and press Try on the notice. You get an empty plan with two storeys.

Set the units and the grid first, in Tools > Options > Environment. "Save As Default" keeps
them for new plans.

Under Wine 11 the plan goes black and clicks miss, because the program mixes two ways of
drawing in one picture. It needed a small `opengl32.dll` of our own to work. On Windows
*(not tried)* that shouldn't be needed.

## Drawing

The tools are the row of icons at the top. The list at the left shows the types for the tool,
and the box above it has more groups. Sizes in the names are in inches, so a `30x80 Door` is
762 by 2032 mm.

| To draw | Do |
|---|---|
| Walls in a row | click the corners, then the first one again, then right click > Finish |
| Door, window | click on a wall |
| Roof | click the green arrow under the list. It covers the storey's walls |
| Dormer, skylight | choose the group in the roof tool, then click on one face of the roof |
| Stairs | start, corners if any, end, then Return |
| Round stairs | middle, then the direction, then Return |
| Cabinets | start and end of the row, then right click > Finish |
| Slab, balcony, deck | the corners, then the first one again |
| Fence, balustrade, driveway | start, end, then right click > Finish |
| Gate | click on a fence |
| Furniture, bath, lamp, column | one click |
| Text | the letter icon, type the words, OK, then click |

Press Escape twice to put a tool away.

When walls close, the program makes a room, with its name and area. Click in the room and press
Ctrl+F to change the name.

### Changing things

Click a thing with the Select tool and press Ctrl+F. The name and the main sizes of doors,
windows and furniture are grey. Choose another type from the list to get another size. You can
change these:

| Thing | What you can change |
|---|---|
| Wall | height, base level, baseboard |
| Door | how far it's open, in percent |
| Window | height above the floor |
| Lamp | watts, colour, height above the floor |
| Furniture | angle, in the bar at the bottom |

Drag a door across its wall to make it open to the other side.

### Sizes that aren't in the list

The folder with a plus under the list, Add New, copies the type and lets you change its name, sizes
and materials. Click the new type in the list before you draw with it.

Custom Furniture reads a shape of your own from a `.3ds` file and asks for its unit. Tools > Style
Manager deletes types, for all plans.

### Roofs

Each edge of a roof has its own slope and overhang. Click an edge and press Ctrl+F, then look at
the Size page.

| Column | What it is |
|---|---|
| Angle | the slope, as x in 12 |
| Overhang | how far it goes past the wall |
| Height | where this slope ends. "Auto" is up to the ridge |
| Type | hip or gable |

Click a cell once, type, and press Return. For a roof with a break, type a height in the first
row, then an angle in the second.

### Storeys

Choose the storey in the box at the top left. The first time, the program asks whether to copy
the floor below, trace it, or start from scratch.

Tools > Locations has the name, floor level and heights of each storey, and adds more. A new
one starts at level 0, so type its level. Moving one storey doesn't move the ones above.

After "start from scratch" the other storey is hidden. View > Display Filter > Show All
brings it back in grey.

## Positions

- Clicks snap to the grid, and angles to steps of 15 degrees.
- For exact walls, click the start, type the length at the bottom, press Tab, type the angle,
  press Return.
- A wall's line is in its middle, and dimensions and areas are measured at its faces.
- A typed length runs from the middle of the first wall to the outside of the next one. For an
  inside size with 4 inch walls, type 152.4 mm more.
- Tools > Dimensions switches dimensions on for walls that close.
- Tools > Measure shows the distance between two points.

## The house in 3D

Click the 3D View tab. The big button at the top left changes what the arrows do:

| Button shows | The arrows |
|---|---|
| Binoculars | show the house from eight sides and from above |
| Feet | walk and turn |

To stand somewhere, press the mouse there in the small plan, drag to where you look, and let go.
Three buttons set the height: bird's eye, standing, ground. You can also type the height, the
tilt and the angle of the lens.

The house can be plain colours, textures, or wire frame. View > Save View keeps a camera in the
plan by name.

## Files

| To | Do |
|---|---|
| Save | File > Save As, as `.bmf` |
| Save a picture of the 3D view | View > Save View As, BMP or JPG |
| Save a list of materials | Tools > Material List > Save As, as CSV |
| Trace a DXF | File > Import, then choose inches or millimetres |
| Save as DXF or VRML | File > Export. It failed here, see below |

The material list has every storey and room, with the area of the walls and roofs, and the
number of doors, windows and furniture. All prices are 0.

A `.bmf` holds everything, with the shapes of furniture and entry doors inside. Sizes are in
millimetres, whatever unit you choose.

## Traps

- DXF export only worked for an empty plan. With anything in the plan, the file was empty.
  VRML made no file. File > Radiosity VRML and View > Photorealistic Image ended the program.
  This was under Wine, and may be different on Windows.
- Leave the wall tool with right click > Finish. Escape after typed lengths made the last wall
  a little short.
- Undo doesn't take back changes in a properties window. It took away the last object.
- A dormer that doesn't fit on one face of the roof isn't placed, and there's no message.
- The same goes for furniture that would overlap another thing or the swing of a door. A click then
  puts it at the last place where it was free.
- Stairs only know where to stop if the storey above has walls.
- The first door of the list goes into every plan with a door, with its whole shape, even when you
  choose another one. Looking at furniture in the list does the same.
- Each layer of an imported DXF becomes a storey, and the plan keeps the path of the file.
- The 3D view starts in the state that you left it in, so look at the button before you use the
  arrows.
- You walk through walls.

## What it's good at

A house from stock parts in a few minutes, with stairs, a roof and furniture, and a camera
that you can put anywhere in it. A workshop with a gable roof took under two minutes.

It's poor at parts with odd sizes, since they come from a list, and at giving the house to
another program. [ArCon+](arcon.md) takes any size for doors, windows and stairs, and its exports
work. FloorPlan 3D makes a list of materials for each room, and has a quicker way to place the camera.
[Home Plan Pro](home-plan-pro.md) only draws the plan from above.
