# Using DesignCAD 3D MAX (Windows, 2003)

[![A lighthouse](pictures/designcad.png)](https://youtu.be/VlkwYFlq0cM)

DesignCAD 3D MAX is a 2D and 3D CAD program for Windows, by Upperspace. Its drawings are
`.dcd` files. Older versions used `.dc`, and `.dc2` and `.dc3` are its text files, for 2D
and 3D.

These notes are from using version 12.0 (2003). Things that were only read about, and not
tried, are marked *(not tried)*. Those marked *(macro)* were done with a macro of the same
commands, and not by hand.

There's a [film of drawing a light tower](https://youtu.be/VlkwYFlq0cM) in it.

## Getting it

The trial of version 12 is on archive.org as `tucows_313244_DesignCAD_3D_Max`, 12.5 MB.

- It works for 30 days after you install it. Nothing seems to be held back until then.
- The licence is for one copy on one computer.

## Starting it

Run its installer, then DesignCAD 3D Max. Click Try It in the first window, and close the
tip.

Print and Print Preview need a printer to be set up.

In Wine 11, the box with a command's settings can hide behind the main window. Shading
gives a black window until you untick Enable graphics acceleration in its box. If moving
things leaves black patches, turn off Options > Options > General > Enable off-screen
bitmap.

## The window

- The line at the bottom says which points the command wants next.
- A command with settings opens a small box at the top left. Fill it in before you give the
  points.
- The tools are at the left, and the snaps are next to them. The colour square is the
  colour of what you draw next.
- View > Show/Hide has more bars. The Coordinate Bar shows the position, and the Double
  Line Bar is for walls. Click a name to mark it, then click its square.
- The 2D button changes between a flat drawing and four views: front, top, side and main.

## Commands

Pick a command from a menu or press its key, and give the points that the bottom line asks
for. Commands that take any number of points end with Return. Esc leaves any of them.

### Positions

| To give | Do |
|---|---|
| Any place | click |
| The nearest point of an object | right-click, or press `.` |
| Exact x, y and z | press `:`, type them with Tab between, Return |
| An offset from the last point | press `'` *(not tried)* |
| A distance and angle | press `;` *(not tried)* |
| A place on a line, its middle, a crossing | K, Ctrl+K, F4 *(not tried)* |
| The nearest grid point | G turns it on and off. Ctrl+G sets the step |

### Drawing

| To draw | Give |
|---|---|
| Line (V) | points, then Return. End on the first one to close it |
| Curve (C) | points that it goes through, then Return *(macro)* |
| Bezier curve | a point, its control point, the next point, and so on *(macro)* |
| Circle (O) | centre, a point on it |
| Arc (A) | centre, start, end. Draw > Arcs has other ways |
| Ellipse | centre, the end of each axis *(macro)* |
| Box, polygon, flat face | corners *(macro)* |
| Text (T) | the words in the box, the place, then Return |
| Text Arc | start, a point on the arc, end *(macro)* |
| Hatch (#) | the pattern, the outline, then Return |
| Dimension (@) | two ends, then the place for the number |
| Other dimensions, Balloon, Pullout | the points in the prompt *(macro)* |

There are 13 line types, 48 hatches and 12 arrow heads.

### Walls

| To | Do |
|---|---|
| Draw walls | turn on Options > Double Line Mode, then draw lines |
| Set their width, side and ends | the Double Line Bar |
| Join them where they meet | tick AutoTrim there first |
| Add a window | Draw > Window: its size, the middle, then the place of its note |
| Add a door | Draw > Door: its size, the middle, then the way it opens |

Doors and windows cut the wall by themselves. Pick Custom from the list for a size of your
own, and tick Center Align.

### Changing

Click an object to select it. Ctrl+A selects everything, and a click on nothing lets go.
Then:

| To | Do |
|---|---|
| Copy (N) | a point to hold, the new place, then Return |
| Rotate (R) | type the angle, then press Return twice. It turns about the point where you clicked the object |
| Scale (S), Mirror (/), Move (M) | *(not tried)* |
| Repeat it round a point | Draw > Circular Array: the number in all, the angle they spread over (minus goes clockwise), then the middle |
| Repeat it in rows | Draw > Array: the number, then the points *(not tried)* |
| See or change its settings (Ctrl+I) | the Info Box has its layer, colour, points, length and material |
| Delete | Del *(not tried)* |
| Undo (Ctrl+Z) | nothing. It goes back several steps |

These need no selection:

| To | Give |
|---|---|
| Fillet (F) | the radius, then two lines |
| Trim (E) | the line, then the one to cut it at. It cuts the shorter end |
| Section Delete (D) | two corners. Everything between them goes |

### 3D

| To make | Do |
|---|---|
| A box (`]`) | two opposite corners |
| A cylinder or cone | the Solids menu: middle of the foot, a point on its edge, the top |
| A sphere | the Solids menu: middle, a point on it |
| A ring | Solids > Torus: middle, a point on the ring, then one farther out by half its thickness |
| Other solids | the Solids menu *(macro)* |
| One solid from two | Solids > Solid Add, Subtract or Solid Intersect *(macro)* |
| A turned shape (W) | draw half its outline, select it, change to four views, choose the axis, right-click a point on the axis |
| A pulled shape (X) | select the outline, two points that far apart, then Return |
| A surface | Draw > Surface Connect or Surface Patch *(macro)* |

| To | Do |
|---|---|
| Turn the view (Y) | drag, then Return |
| Shade it | Tools > Shading. Phong is the best |
| Hide what's behind | Tools > Hidden Line Removal |
| Set a material | select one object, Ctrl+I, and choose from the list at the bottom |

### Layers and symbols

| To | Do |
|---|---|
| Name, hide, lock or colour a layer (L) | the Layer page. It has 1000 layers |
| Draw on a layer | choose it there, then Make Current |
| Make a symbol | save it as a drawing |
| Place a symbol (Ctrl+F9) | choose its file, then the place *(macro)* |

The trial comes without any symbols.

### The page

| To | Do |
|---|---|
| See it all (Ctrl+W) | nothing. Ctrl+Shift+W does all four views |
| Look closer (Z) | two corners |
| Clean up the screen (Ctrl+R) | nothing |

### Files

| To | Do |
|---|---|
| Save or open | File > Save, Save As, Open |
| Save for older versions | File > Save As, and choose DesignCAD 3000, 2000 or 97 |
| Save as text | File > Save As, and choose DC2 or DC3 |
| Save the view as a flat drawing | File > Save As > Save 2-D Projection |
| Save as DXF, DWG, IGES, WMF, RIB or VRML | File > Export |
| Read a DWG or DXF | File > Import. It adds to the open drawing |

## Traps

- The Text box keeps the last words, and Ctrl+A doesn't select them. Double-click a single
  word, or drag over all of them, before you type new ones.
- Text starts out 2 units high, which is 2 feet in a plan. Set it in Options > Options >
  Text. Capitals come out as tall as the size, so keep the lines further apart than that.
- After typing a wall's width, start the line with its button. If you press V, it goes into
  the width box and makes it 0.
- A right-click on a wall finds its middle line, not its edge.
- The sizes in the door and window lists are feet, and one unit is a foot.
- Doors and windows only cut straight walls. A round double wall stays whole. Draw an arc
  instead, leave the gap yourself, and put doors in straight walls that join it.
- Four views or one carries over to the next new drawing, and to the next start of the
  program. So do the names of layers, but the grid snap doesn't. Press G again.
- Sweep and Extrude are grey in a flat drawing. Press the 2D button first.
- Circular Array keeps its last axis, number and angle, even in another drawing.
- Its number counts the object that you start with: 12 gives twelve in all. Over 360
  degrees they're spaced evenly. Over less, the first and the last are at the two ends.
- Solid Subtract by clicking can take the wrong solid where several overlap.
- What you draw in black comes out light grey when shaded.
- Dimensions keep their settings from the last one, whatever kind it was.
- Options > Material only counts for what you draw next.
- In the Info Box's list of materials, each letter that you type starts again. B goes to
  Black, and B again to Brass.
- Attributes don't show unless Options > Options > Text > Show attribute is ticked.
- DXF files for AutoCAD 2.5, 2.6 and 9 have their circles and arcs mirrored to the wrong
  side. Export for version 10 or later.
- Double lines become plain lines in everything but `.dcd` and DesignCAD 3000 files.
- An empty drawing can't be exported.
- Hatch Fill always failed in Wine, and Hatch turned the drawing black until I pressed
  Ctrl+R.

## What it's good at

Floor plans, as walls join by themselves and doors cut their own holes. It's also good at
simple solid things, such as turned and pulled shapes, holes and brackets, with shaded
pictures of them. The keys and prompts make it fast once you know them. It has so many
commands and boxes that it takes a while to find things, and its small settings are easy to
miss.
