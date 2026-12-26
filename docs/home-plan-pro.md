# Using Home Plan Pro 5.2.19 (Windows, 2010)

[![The plan of a small cabin, and its front](pictures/home-plan-pro.png)](https://youtu.be/2ZYfomkj8w0)

Home Plan Pro is a Windows program for drawing house plans from above, by Home Plan Software. Its
drawings are `.pln` files.

These notes are from using version 5.2.19 from February 2010, unregistered, under Wine.
Things that were only read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a small cabin](https://youtu.be/2ZYfomkj8w0) in it.

## Getting it

It's shareware. You may try it for 30 days, and then it costs $39. The unregistered copy
does everything, and it may be copied and passed on free of charge if it isn't changed.

It's on the cover disc of a Polish magazine from April 2010,
[DiscMaster item 23608](https://discmaster.textfiles.com/browse/23608/), as
`PCWorld0410.iso/redakcyjne/programy/Home Plan Pro 5.2.19.13/hppro.exe`.

## Starting it

Run `hppro.exe` to install it, then start it from the menu. Click the button to run
without registering, and close the tip of the day.

It runs under Wine 11 without changes. There, switch the full-screen cross hairs off in
Preferences, because they leave marks. Use Arial for text, as the standard font looks bad
when it's big.

## Drawing

The tools are at the left, and the yellow line at the top says what to click next.

Click a tool, then click each point. Don't drag. The tool stays on for another go, and
Escape puts it away.

| To draw | Clicks |
|---|---|
| Line, wall, window, dimension | start, end |
| Rectangle | two corners |
| Circle or ellipse | middle, then a corner of its box |
| Arc | start, end, a place on it |
| Polygon | the corners, then the last one again after a short pause |
| Bezier curve | start, end, then two handles |
| Door | hinge, latch, then the side that it opens to |
| Text | place. A window opens for the words, font, size, colour and direction |
| Fast text | place, then type on the plan and press Return |
| The last object again | the Clone tool, then a place |

Keys while drawing:

| Key | What it does |
|---|---|
| Space | next line style, of seven. For a wall, the other side of the line |
| Full stop | jump to a point nearby |
| `u` | undo |
| Home | back to the top left of the plan |

Lines are kept level or upright at first. Shift lets one slant *(not tried)*, or switch it
off in Preferences, Drawing.

The Color button at the bottom sets the colour for what comes next.

### Walls

A wall is 6 inches thick and lies to one side of the line that you click. Drawn from left
to right, that's below it. Press `Ctrl+W` with nothing selected to change the thickness,
the filling and the colours.

If the wall lands on the wrong side, press `U` to take it back, then the space bar to flip it.
It stays flipped for the next wall. A door opens the wall if its swing passes over it: click
hinge and latch on the outer line, and let the door open across the wall.

For a whole house, use Auto Draw > Walled Rectangular Area from Cursor Position. Click the
top left corner and type the width and height.

### Patterns

| Tool | What it gives |
|---|---|
| Scaled pattern, next to the wall | framing, siding, blocks, bricks, tile and shingles with real sizes, in a rectangle or a polygon |
| Fill | plain colours, 78 hatchings and 39 small patterns, in a polygon. These are made of screen dots, and don't grow with the plan |

### Figures

The Figs tool has more than 200 ready-made figures: furniture, kitchen, bath, office and
garden, symbols for plumbing and electricity, and windows and doors seen from the front.
Click one and it hangs on the mouse. A right click turns it by 45 degrees, `+` makes it
bigger, and a click puts it down.

## Positions

Each click lands on a screen dot, so zoom in for small steps. At the closest zoom, a dot is
1/32 inch. The dots along the bottom set the zoom.

To put something exactly:

- Right-click its edge and pick Properties. Type its place and size in feet, inches and
  1/32 inch.
- Or use Auto Draw > Line from Cursor Position. Click the start and type the length and
  angle. There are others for dimensions, circles, ellipses, rectangles and walls
  *(not tried)*.
- Or switch the snap grid on with Snap Settings at the bottom. At 3 inches, a window can sit
  in the middle of a 6 inch wall. Switching it on also shows its dots, which can be switched
  off again.

Options > Metric Drawing Mode is for metric plans. Choose it before you draw, and also before
you open a metric plan.

## Changing

Click the arrow tool, then the **edge** of an object. Clicking its middle does nothing.

| To | Do |
|---|---|
| Turn it | right-click the edge |
| Move it | right-click the edge, Move, double-click the new place |
| Resize or delete it | right-click the edge *(not tried)* |
| Change its colour, line style or filling | right-click the edge |
| Flip everything that's picked | the two arrow buttons in the bar at the top |
| Pick several | the second arrow tool and a box, or `Ctrl+A` for all |
| Copy what's picked | Edit > Make a Copy, move, double-click to put it down |
| Change the size of everything | Edit > Change Size of Entire Plan. It saves first |
| Cut a line in two | Tools > Divide a Line Into Two Lines |
| Cover something up | the Hide tool, two corners |
| Measure a room | Tools > Calculate Area, its corners, the last one twice |

## Auto Draw

| Command | What it does |
|---|---|
| Stairs | asks for height and width, suggests the steps, and draws them from above, the side or the front |
| Draw French Doors | two doors from the clicks for one |
| Put an Arrow in This Plan | six kinds of arrow |
| Plot by Metes & Bounds | draws a piece of land from directions and distances |

## Layers

| To | Do |
|---|---|
| Add a layer | `F11`, then a name of up to 10 letters |
| Choose a layer, or hide one | `F12`, which opens a small window |
| Show only the current one | Layers > Make All Non-Active Layers Invisible |
| Show them all again | Layers > Make All Layers Visible |

After the name, the program asks "Make new layer the active layer?". Until you answer, clicks
on the plan do nothing. When the main window is maximised, `F12` opens its small window behind
it, so use the Layers menu.

A layer with nothing on it isn't saved. Hidden layers show again after opening the plan.

## Files

| To | Do |
|---|---|
| Save | File > Save As, as `.pln` |
| Save a part for other plans | pick it, then File > Save Selected to Clip File. File > Load Clip File brings it in |
| Save as DXF | File > Export > Export to DXF File, for AutoCAD 2000 or 14 |
| Save a metafile or picture | File > Export, as EMF, BMP, GIF or JPG |
| Save as PDF | File > Save as PDF File. Windows needs a default printer for this |

It can't open DXF files.

A DXF counts in screen dots and not in inches. Its size depends on the zoom when you export
it. Set the zoom to 1 inch for each dot first, and a unit in the DXF is an inch. Every wall,
door and figure becomes loose lines, and the small fill patterns are left out.

## Traps

- **`Ctrl+S` doesn't save.** It fits the whole drawing on the screen, and moves it to the top
  left of the plan. Save from the File menu.
- With Fast text, stay with one word at a time. When we typed "Main room", the R after the
  space opened the colour window.
- What you draw last lies on top. Draw a floor of tiles before the doors, or it covers them.
- The program doesn't know a metric plan from one in feet. Opened in the wrong mode, a plan
  shows wrong sizes, and there's no warning.
- The text window offers a line with "Plan by:" and your Windows user name. Leave it out if
  you'll give the plan away.
- A plan with a picture has the picture's whole path in it, and not the picture. The path
  can hold your user name.
- Close every small message before you go on. Clicks elsewhere are lost.
- The number fields start with a 0. Clear it, or 10 becomes 100.
- In the text window, type the words before you choose a direction. Otherwise letters work
  as shortcuts.
- Colours and settings stay for the next object, even in another plan. "Hide Fill Outline"
  is the one that's easily forgotten.
- A picture or copy hangs on the mouse until you double-click. Menus don't work until then.
- After drawing, the Color button can need a second click.
- The colour of windows belongs to the program and not to the plan. Changing it in
  Preferences changes the windows that are already there.

## What it's good at

Floor plans of houses and flats, gardens and plots, and views of a wall with bricks,
siding, windows and doors. A small flat with furniture and dimensions takes a few minutes.
It's poor at free shapes, at shading, and at anything that needs trimming, rounding or
copies round a centre, which it doesn't have.
