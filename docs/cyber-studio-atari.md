# Using Cyber Studio CAD-3D 2.02 (Stereo CAD-3D, Atari ST, 1987)

[![A three-legged milking stool](pictures/cyber-studio-atari.png)](https://youtu.be/cFfheUNaIVo)

CAD-3D 2.0 is a solid modeller for the Atari ST. You spin or extrude an outline into a solid, place solids in a
scene, join or cut them, light them and view them shaded, in stereo or as recorded animations. It calls itself
`Stereo CAD-3D 2.0 Solid Modeling System`, `VERSION 2.02`, "Copyright 1986, 1987 by Tom Hudson", "Produced for
Exclusive Distribution by Antic Publishing" (Desk > About CAD-3D). It is part of the Cyber Studio family.
It saves `.3D2` files.

There's a [film of drawing a three-legged milking stool](https://youtu.be/cFfheUNaIVo) in it.

## What you need and how to start

- `CAD3D2.PRG` and `CAD3D2.RSC` in one folder. Open `CAD3D2.PRG`.
- A monochrome monitor (high resolution), or a colour monitor in **medium resolution**. In low resolution the
  program's message is `Wrong resolution mode! Please reload CAD-3D in medium or high resolution mode.`
- Folders that may come with it: `FONT_1` and `FONT_2` (letters as objects), `PRIMITIV` (cones, cylinders,
  polygons, rings), `3D_HINTS/CADTIPS.TXT` (Tom Hudson's hints, written for CAD-3D 1) and `EXTRUDER` (a bonus
  extrusion program, described in `EXTDOCS.TXT`). To use a font letter or primitive, File > Merge it.

**In an emulator** it runs in Hatari with the free EmuTOS, as an ST with 4 MB:

    hatari --machine st --memsize 4 --monitor mono --tos etos512us.img --harddrive FOLDER

For colour use `--monitor rgb --tos-res med`. In colour, menus and dialogs can be drawn garbled after a Super view until you restart the program (seen with EmuTOS 1.4 and 1.3), so save first, and set colours before the first Super view.

At the desktop, double-click the **DISK C** icon, then `CAD3D2.PRG`.

At the start a warning may say `Cybermate buffers allocated but no CYBSMASH.ACC present!` Click **Continue**.
CYBSMASH is an accessory for the CyberMate animation system; you only need it for CyberMate recording.

## A first drawing: a vase

1. Press **S** (or click the Spin icon, two facing curves). The Spin screen opens. The thick upright line is the
   axis.
2. Press **Alt+R** to clear any old outline.
3. Click the points of one half of the vase, starting **on the axis at the top**, going down the right side and
   ending on the axis at the bottom: clockwise. Six points are enough. The outline closes itself back to the first
   point, and the other half appears as a mirror image. `Points Used` at the top counts your clicks.
4. Choose **Options > Do spin**. Click a shade, type a name of up to 8 characters, click **OK**. Wait while it
   computes.
5. The vase appears in the Camera window. Click the title of the Top, Right or Front window to see it from that
   side.
6. **File > Save all**. In the file box the `Selection:` line is empty: type `VASE.3D2` (with the extension) and
   press Return.
7. **File > Quit**. At `Be sure you have saved your 3D object before quitting!` click **OK**; you are back at the
   desktop. Next time, open `CAD3D2.PRG`, choose **File > Load**, click `VASE.3D2` in the list and click **OK**.

A six point outline with the standard 32 segments makes 130 vertices and 256 faces.

## The screen

Menus **Desk, File, Colors, Views, Objects** drop when the pointer touches them. At the left is a panel of icons.
The rest is four windows: **Camera** (perspective), **Top**, **Right** and **Front**.

A window is grey until you click its title. An active window has four buttons down its left side:

| Button | Shows |
|---|---|
| all edges of a cube | wireframe |
| cube with hidden edges gone | hidden lines removed |
| shaded | solid |
| shaded with lines | outlined |

`AUTO` is below them. The box at the right of a title, or **Backspace**, makes the window fill the drawing area;
again makes it small. Keys **1 to 4** choose the window.

**Views** menu: Top, Bottom, Right, Left, Front, Back. Keys **T, B, R, L, F, K** do the same (K is Back). Ticks in the menu mark the views now in the side windows.

### The sliders at the top of the panel

**Esc** switches between their two uses.

- Camera window active: **Z/P** (zoom and perspective, shown as `Z: 200  P: 350`) or **ROTATE** (walk the camera
  round and up, `H V`). The bottom of the Camera window also shows the bank angle `B`. The arrow keys change the
  values by 1 (left and right: Z; up and down: P), and by more with Shift.
- Another window active: **SCALE** (`H: 100%  V: 100%`, the scale of the view) or **ROTATE**.

### The icon panel, row by row

| Icon | Does | Key |
|---|---|---|
| arrows | drag direction: any, horizontal only, vertical only. Click to step through | |
| two squares | dotted and solid: dragging moves one object. Both solid: moves the whole group | |
| centre mark | what turning and scaling go round: cross = middle of the space, squares = middle of the group, `?` = a point you set | |
| **A B C D** | the four object groups | |
| square with arrow to the middle | Home: move to the middle of the space | |
| nested squares | Object Group Size | C |
| circling arrows | Object Group Rotation | |
| square, circle, triangle | ready-made solids | P |
| two curves | Spin | S |
| cone-like block | Extrude | |
| `#` | object information | I |
| SUPERVIEW | click: render the camera view full screen. Double-click: Super view settings | |
| eye | show the last Super view again | |
| cube | edges only, on or off | E |
| light bulb | lights | G |
| ruler and `=` | establish scale | W |
| ruler and cube | measure an object | M |
| tape | tape measure | |
| film strip | start or stop recording an animation | |
| RECORD | record one frame | |
| I + II = III | join two objects | J |

**U** also starts a measuring tool.

## Making solids

### Ready-made solids

**Sphere 1, Sphere 2, Sphere 3, Torus, Cube, Wedge.** Then give a shade and a name. The cube is 12 units a side.
Sphere 1 has 26 points and 48 faces, the torus 512 points and 1024 faces. The outline used to make the solid stays
in Spin or Extrude, where you can change it into something else.

### The name and shade box

`Object Name & Shade` (in colour, `Object Name & Color`): click a row, type up to 8 characters, **OK**. Rows run
from light at the top to dark. In colour there is white, then 7 shades of one colour and 7 of another, or with
14 shades one long ramp. Names must be unique.

### Spin

Draw the right half of a round thing next to the axis, clockwise, as above. Lines must not cross. The top of the
screen shows `Number of segments`, `Points Used` and `Available` (99 points at most). The bottom slider sets the
segments (3 at least; holding the left arrow lowers them). The right slider steps back and forth through the
points.

| Menu | Items |
|---|---|
| File | Load Template (Alt+L), Save Template (`*.SPN`) |
| Options | Grid (dots), Snap (keep points on the dots), Measure (needs a scale), Do spin (Alt+D), Partial spin, Abort (Alt+A) |
| Edit | Clear (Alt+R), Remove (take out a point), Connect (close the outline), Rubberband (a line follows the pointer) |

**Partial spin** asks `From __ to __`, in Degrees or Percent, to make only part of a turn.

### Extrude

The screen is like Spin's but has no axis: draw the whole outline, clockwise. It starts with the last outline used,
so choose **Edit > Clear** first. The bottom slider sets the number of segments (slices). **Options > Do Extrude**,
then shade and name. The solid is 12 units thick. Templates are `*.XTR`. Options also has Grid, Snap, Measure and Abort.

An outline that crosses itself or runs anticlockwise is refused: `CAD-3D can not create this object because it
self-intersects or is drawn counter-clockwise.`

## Changing and arranging

- **Move:** drag in the Top, Right or Front window. Hold the button still until the pointer becomes a hand and the window's title shows the object's name, then move.
  This can take a few seconds. The drag direction
  icon limits it: a drag across the allowed direction does nothing.
- **Copy:** hold **Shift** and drag, with the two-squares icon on "one object". Let go, type a name for the copy in the `Object name:` box, OK. In group dragging the program says
  `You cannot copy objects when they are dragged as a group!`
- **Size:** Object Group Size (C): slider in percent, 50 to 200, OK. For more, do it again.
- **Turn:** first make active the window that looks along the axis you want to turn about (in Top, the turn is
  about the upright axis). Object Group Rotation: dial or slider in degrees, OK. The slider opens at the angle used last time.
- **Turn or scale round your own point:** set the centre icon to `?`. It needs four-window mode with a side view
  on.
- **Which objects:** **Objects > Select** lists the names in the current group. Click names, or All or None, then
  OK. Groups A to D let you keep sets apart; size, turning and group dragging act on the group.
- **Delete:** **Objects > Delete**. The warning says a deleted object is gone forever; click OK.
- **Shade:** **Colors > Recolor** shows the shade rows and the object's name (in monochrome the box is `Reshade Object`). Pick a row; **Next** goes to the next
  object, **Done** ends. Reshading an object with several shades makes it one shade, after a warning.
- There is no undo for joins and deletes. Save first.

### Join

Join makes one object from two. Click two names, choose the operation, type the new name, OK.

| Operation | Result |
|---|---|
| Add | both as one |
| Subtract | the first with the second cut out of it |
| And | only the part they share |
| Stamp | the first, marked with the second's shade where they meet |

The two originals are replaced by the result. The objects must overlap; for Add, the program offers to make a
mere group of them if they don't. Joins of spheres and rings take from tens of seconds to minutes. If it says
`This join is too complex`, move or rescale one solid a little. Let a cutting solid stick out on both sides.

### Information

`#` (I) shows each object's number, name, vertices and faces, and how much room is used: with 4 MB, 15000
vertices and 30000 faces. **Next** goes to the next object, **Done** closes. The program takes up to 80 objects.

## Lights

The lights box (G) has **SOURCE A, B, C** and **AMBIENT**.

- The button beside each source switches it **ON** or **OFF**.
- Click a source's **name** to choose it. The strength row **0 to 7** and the light bulbs then belong to it.
- Drag the bulb in the **TOP**, **FRONT** and **RIGHT SIDE** boxes to place it.

At the start only A is on, at 7. The lights are saved in the drawing. File > New does not reset them: a new scene keeps
the lights you last used, and loading a drawing brings its own.

## Colours

| Colors menu | Does |
|---|---|
| Set colors | with 7 shades: choose `Color #1` and `Color #2` from Red, Green, Blue, Yellow, Violet, Cyan, White. With Customized: the palette editor |
| 7 shades | two colours of 7 shades each |
| 14 shades | one colour of 14 shades |
| Customized | your own palette |
| White Bk. / Black Bk. | background of the windows |
| Recolor | change objects' shades |

The colour items need a colour monitor. Changing the shade sets warns `You are about to alter the Super View
palette!`

The palette editor, `Object Rendering Color Palette`, lists the colours with sliders **R, G, B** (0 to 7).
**Set colors**: click a colour, then use the arrows. **Color sets** divides the list into ramps, **Wire color**
and **Edge color** choose the line colours, **Look** previews, then **OK** or **Cancel**. The palette is saved in
the drawing.

## Super view

Make the Camera view what you want, then click **SUPERVIEW** once. The picture fills the screen, drawn in the
style of the Camera window: a wireframe window gives a wireframe picture, so choose the shaded button first for a
shaded one. It has 16 colours on a colour monitor and dot patterns in monochrome. **Hold the right mouse button for
about a second** to return; a short click may be missed. The **eye** shows the picture again.

**Double-click SUPERVIEW** for the `Super view mode settings` box:

| Setting | Choices (first one is how the program starts) |
|---|---|
| Drawing style | **Use Camera**, or one of the four style icons under it |
| Picture | **Mono** or **Stereo** |
| Quality | **Draft** or **Final** |
| Stereo separation | a slider in percent, starting at 50 |
| Stereo effect | **Ctr**, **In** or **Out** |
| Background | **Off** or **On**; **Erase Background**, **View --> Backgnd**, **Load**, **Save** |

**OK** keeps the settings, **Cancel** drops them. The names of the choices are the box's own.

## Scale and measuring

1. **Establish scale** (W): pick the **Master Object** (Next object steps through), type a value in Ft and In, or
   choose Meters, say whether it is the object's LENGTH, WIDTH or HEIGHT, OK.
2. **Object measurement** (M): shows Length, Width and Height of an object. **Next object**, **Resize it**,
   **Exit**.
3. **Tape measure:** click or drag in a view; the window's title shows the distance, such as `0 Ft 11.64 In`.
   **The right button ends it**; until then clicks only measure.

Without a scale the measuring tools say `Before taking a measurement, you must set the scale with a master
object!`

## Animation

1. Click the film strip. Choose **Sequential Image**, **CYBERMATE Mono** or **CYBERMATE Stereo**, then a file name.
2. The strip shows **ON**, and the menu bar `Last:` and `Free:`.
3. Change the view or move objects, then click **RECORD** to add a frame. The counter goes up.
4. Click the strip again and confirm `Are you sure you want to stop recording?` (some versions of the question
   also offer Chain).

Playing a recording needs a separate player program. CyberMate recording needs `CYBSMASH.ACC`; without it those
two choices are grey. Stereo CyberMate file names may have 6 characters at most.

## Files

| File menu | Does |
|---|---|
| New | erases all objects, after a warning |
| Load... | opens a drawing |
| Save all | saves every object |
| Save group | saves the current group |
| Merge... | adds a file's objects to the scene |
| Object list | every point and face of the current group as text, to Printer or Disk |
| Set drive | choose drive A to P |
| Delete file | deletes a file from disk |
| Save config | keeps your settings in `CAD3D2.CNF` |
| Print type | loads a printer driver |
| Print pic | prints a picture (grey until there is something to print with) |
| Save pic | saves the last Super view (grey until you have made one) |
| DEGAS, C.O.L.R., Neo | the picture format for Save pic. Monochrome allows only DEGAS |
| Quit | leaves, after a reminder to save |

- Type **`.3D2`** yourself. The program asks for that extension.
- Save all, Save group, Merge and Object list are grey while there are no objects, so an empty scene can't be saved.
- Load with objects in memory first warns `A NEW operation will be performed!`; OK erases them.
- If a merged object has the name of one already there, `Object Name Conflict!` asks for a new name.
- The scale from Establish scale is not saved in the drawing: set it again after loading.
- Version 1 `.3D` files load too. CAD-3D 1 can't be expected to read `.3D2`.
- A `.3D2` holds the objects with names and shades, the lights and the colour palette.
- Object list > Disk is the way to get exact coordinates out. There is no export to other 3D formats in the
  menus.
- Pictures: DEGAS `.PI3` in monochrome, `.PI1` in colour.

## Keys

| Key | Does |
|---|---|
| 1 to 4 | choose window |
| Backspace | window full size and back |
| T B R L F K | Top, Bottom, Right, Left, Front, Back |
| Esc | sliders: zoom/scale or rotate |
| arrows, Shift+arrows | camera zoom and perspective |
| S | Spin |
| P | ready-made solids |
| C | group size |
| J | join |
| I | information |
| E | edges only |
| G | lights |
| W | establish scale |
| M, U | measuring |
| in Spin: Alt+R, Alt+L, Alt+D, Alt+A | clear, load template, do spin, abort |

Hudson's hint for fast close work: with one window full, press Backspace, another window's number, Backspace.

## Traps

- Every icon click and key pressed while the program computes is kept and carried out afterwards. Wait.
- Outlines go **clockwise**.
- A grey window isn't broken. Click its title.
- If a drag does nothing, look at the drag direction icon.
- The tape measure holds the mouse until you press the right button.
- Super view needs a long press of the right button to leave. Its settings are on a double-click of SUPERVIEW.
- Turning or scaling that would push objects out of the space is refused.
- To work faster, stay in wireframe with edges only, use few segments, and select no objects while making new
  ones.

## Coming from CAD-3D 1

- The drawing commands moved from menus to the icon panel. The menus are now File, Colors, Views and Objects.
- Four windows with their own wireframe, hidden, solid and outlined buttons.
- Four object groups, Shift-drag copies, a centre of your own for turning and scaling.
- A scale in feet and inches or metres, measuring tools and a tape.
- 99 outline points instead of 50; 80 objects instead of 20; partial spins.
- 14-shade and custom palettes, stereo, background pictures, CyberMate recording.
- New `.3D2` format; old `.3D` files still load. Object lists can go to disk.
- Spin, Extrude and the four join operations work as before.
