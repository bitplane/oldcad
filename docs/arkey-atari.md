# Using ARKEY CAD 1.30 demo (Atari ST, 1987)

[![A mounting block with three steps](pictures/arkey-atari.png)](https://youtu.be/wtEilvh5CJo)

ARKEY CAD is a CAD program for buildings and interiors on the Atari ST. You draw a plan in
millimetres, give each element a lower and an upper height, and look at the result as a plan, a
perspective view or a parallel view. It has layers, libraries of components (the disk carries
kitchen units) and priced part lists. Its About box says: `Arkey Cad 1.3`,
`DEMO version 01nov87`, `(c)1986,1987 Arcade Research Groep`, `A product of Arcade O.Harris
Woerden NL`. The demo was also circulated on the Floppyshop library disk "Product Demo 0155".

This guide is about the **demo** version.
The disk has no manual.

There's a [film of drawing a three-step mounting block](https://youtu.be/wtEilvh5CJo) in it.

## What the demo refuses, and what it writes

**The demo cannot save a drawing.** Plan on losing your drawing when you quit.

| what you try | what happens |
|---|---|
| File > Save Draw, Plotter, Screendump, Save View | greyed |
| Prsp > Reserve | greyed |
| Util > Change CNr, Change CNa, Del Comp, Init Lib, Del Draw, Del Plot | greyed |
| Prsp > Save View | asks for a name, then writes nothing, with no message |
| Comp > Save Comp | asks number, name and layer, then writes no file (the component stays usable until you quit) |
| New Draw, Load Draw, Quit after changes | `Drawing has been changed! Changes will not be saved!` |

What it **does** write:

| command | file | contents |
|---|---|---|
| File > Save Hidd (also Prsp > Save Hidd) | `NAME.lin` and `NAME.pln` | the lines and faces of the present 3D view |
| File > Save Degas | `NAME.PI3` | a 640 x 400 picture of the screen (Degas high resolution) |
| Util > Part List | `NAME.LST` | a priced list of the components in the drawing, plain text |

It opens existing drawings (`.LYR` with `.ELM`), such as `MODEL\MODEL.LYR` on the disk. No
command in its menus reads or writes DXF or IGES.

## Running it today

In the Hatari emulator: a **monochrome** monitor (640 x 400), a plain ST, TOS or EmuTOS
(EmuTOS 1.4 US works), 4 MB of memory (the program's source page asks for 1 MB). Copy the files
and folders of the disk into a folder, mount that folder as a GEMDOS hard disk (`C:`) and run
`ARKEYD.PRG`. Some PC disk tools refuse the floppy image, because its boot sector gives the
number of reserved sectors as 0.

The program is slow to respond. After a menu command, wait until the screen has stopped changing
before you click or type: input given during a redraw can be lost.

## The screen, the mouse and the boxes

- The menu bar is `Desk File Draw Comp Edit View Prsp Par1 Par2 Util Opt.` Menus drop when the
  pointer touches their title. The name of the running command is shown at the right of the bar.
- The drawing area has grid dots, a large **X** at the origin and a crosshair.
- **X** and **Y** of the pointer, in mm, are at the bottom right. After you have placed a point
  they count from that point (Opt. > Relative).
- **Left click** places a point. **Right click** ends the running command.
- The program starts at a scale of about 1:50.
- In a box with a text field, `Esc` empties the field and `Return` accepts it.
- **`Select Index !`** appears when you start Polygon, Rectangle, Circle or 3D Line. Click a number
  from 1 to 40 and press **Return**. (Clicking `OK` with the mouse also places your first point.)
  The number chooses the element's hatching from the table `ARKEY.TAB`. Choose one before
  your first element.

## Your first drawing: a box, a cylinder and a 3D view

Start the program and wait for the dotted grid.

1. **Heights.** Choose **Par1 > Height u**. At `Height of lower surface? (mm)` type
   `0` and press `Return`. At `Height of upper surface? (mm)` type `2500`, `Return`. A box can take
   many seconds to appear: wait for it before typing.
2. **Rectangle.** Choose **Draw > Rectangle**. Click `1` in `Select Index !` and press `Return`.
3. **First corner, typed.** Choose **Opt. > Numeric**. At `Distance X-direction? (mm)`
   type `0`, `Return`; at `Distance Y-direction? (mm)` type `0`, `Return`.
4. **Opposite corner.** Choose **Opt. > Numeric** again and enter `3000` and `2000` the same way.
   Right click to end the command. You have a rectangle 3000 x 2000 mm, above and to the right
   of the X.
5. **Circle.** Choose **Draw > Circle**, press `Return` at `Select Index !`. Opt. > Numeric,
   `1500` and `1000` (the centre). Opt. > Numeric again, `500` and `0` (a point on the circle,
   counted from the centre). Right click.
6. **Check the size.** Choose **Util > Elem Info**. Click the rectangle's first corner (at the X):
   the rectangle turns dotted. Click there again. A box says `Surface: 6.000 m2`; press `Return`.
   Next `Volume element: 15.000 m3`, `Return`; next `Perimeter/Length: 10.000 m`, `Return`.
7. **3D view.** Choose **Prsp > Perspect**. The box and the cylinder appear as a wire frame.
8. **Keep the result.** Choose **File > Save Hidd**. In the file selector type `FIRST` and press
   `Return`. You now have `FIRST.lin` and `FIRST.pln`. The screen now shows only the faces turned
   towards you, which is what was written.
9. **Back to the plan.** Choose **Prsp > Plan**.

## Draw menu

Elements take the lower and upper heights that are set in Par1 when you draw them, so set the
heights first (or change them later with Edit > Chnge Prop).

| entry | order of clicks |
|---|---|
| Component | type a component number or name at `Component number or name?`; click where its reference point goes (some, like the kitchen sink, then need a second click for their direction); click again for more copies; right click ends. An unknown one gives `Component does not exist!` and asks again. See Components |
| Insert Cmp | asks for a component in the same way |
| Polygon | index, `Return`; click the corners one by one; right click closes the shape back to the first corner |
| Rectangle | index, `Return`; one corner; the opposite corner; right click |
| Circle | index, `Return`; the centre; a point on the circle; right click |
| 3D Line | index, `Return`; start; end (the ends are marked with small crosses) |
| Cont. Line | click a chain of points; right click ends |
| Arc | each click leaves a small diamond. The disk does not say which points it wants; a few clicks followed by a right click draw nothing |
| Dim Line | two points give a horizontal dimension with arrows and the length in mm |
| Text | click the start; click a second point for the direction; type at `Edit Text:`; `Return`. The text is drawn in the program's own line lettering |

The reference point, by which you pick an element later, is the first corner of a rectangle or
polygon and the centre of a circle.

## Opt. menu: exact points and aids

Choose the upper entries **while a command is waiting for a point**.

| entry | what it does |
|---|---|
| Numeric | type the point: `Distance X-direction? (mm)`, then `Distance Y-direction? (mm)`. The first point is counted from the origin, the following one from the point before. Up and right are positive |
| Horizontal | the next point keeps the Y of the point before: click anywhere and the line comes out horizontal |
| Vertical | the next point keeps the X of the point before |
| Intersect, Tangent Pt, Perpendic., Parallel, Relatif Pt, Mid-point | by their names, find a point from existing geometry: a crossing, a tangent, a perpendicular or parallel direction, a point measured from another, the middle |
| Interrupt | drops the running command |

The lower four are switches with a check mark.

| switch | at start | effect |
|---|---|---|
| Grid Lock | on | clicked points are rounded to multiples of Accur. x, y (100 mm) |
| Clockwise | on | angles run clockwise (seen in Edit > Rotate) |
| Relative | on | X/Y at the bottom right count from the last point; off, from the origin |
| Polar | off | by its name, distance-and-angle instead of X and Y |

## Edit menu

### Picking an element

Every edit command (and Elem Info) picks an element the same way:

1. Click its **reference point** (first corner of a rectangle or polygon, centre of a circle).
   The element turns dotted.
2. Click the same place again to accept it. A small diamond shows that it is selected.
   A right click instead keeps the element out of it.

Clicking on a line or on the rim of a circle does not pick it.

### The commands

The upper three entries, **Point**, **Element** (checked at start) and **Group**, say what the
commands work on. The clicks below are with Element.

| command | after the two clicks that pick the element |
|---|---|
| Translate | click the point to move **from**, then the point to move **to** |
| Copy | the same two points; the original stays and a copy appears |
| Rotate | **one** click. The element turns about its reference point. The angle is the direction of your click seen from that point, clockwise from straight up: to the right is 90 degrees, below is 180 |
| Mirror | **one** click. The element is mirrored about the straight line from its reference point through your click. The original is not kept (Copy it first if you want both) |
| Repeat | five boxes, below |
| Chnge Prop | four boxes: `Index:`, `Height of lower surface in mm:`, `Height of upper surface in mm:`, `Change layer to ?`. Each shows the present value; `Return` keeps it |
| Delete | nothing more: the second click deletes |

**Repeat** makes a row of copies and asks, in order: `Translation X-direction? (mm)`,
`Translation Y-direction? (mm)`, `Translation Z-direction? (mm)` (height),
`Rotation during repetition? (degrees)` and `Repeat factor?`. The factor is the number of copies
added: with X `2500`, Y `0`, Z `0`, rotation `0` and factor `2` you get the original and two
copies 2500 mm apart.

The lower four entries, **Component**, **Insert**, **Undo Ins.** and **Split Comp**, deal with
components; by their names they edit a whole component, merge one into the drawing, undo that,
and break a component into its parts.

The program's message file also holds `Combined copying and mirroring?` `[Yes] [No]`,
`Execute command?` and `Deleting of comp. reference points is not allowed!`.

## View menu

| entry | what it does |
|---|---|
| Redraw | draws the screen again |
| Total View | fits all elements to the screen. Use it whenever you have lost the drawing |
| Reduce | zooms out to half (1:50 to 1:100). In a parallel view it can leave the screen blank |
| Window | click two corners; that part fills the screen |
| Shift/Pan | a `Select Direction:` box with arrows, `C`, `OK` and `Cancel`. Click an arrow, then `OK`. A step is large, about a screen |
| New Centre | click a point; it becomes the middle of the screen |
| Scale (shown as `1:` and the present scale) | `Scale 1: ?`: type a number, for example `100`, and `Return` |
| << | back to the previous view |

## Par1 menu: heights, layers, spacing

The menu shows the present values beside the entries.

| entry | at start | what it does or asks |
|---|---|---|
| Layers on / Layers off | | `Layers on?` / `Layers off?`: type a layer number. Its elements appear or vanish. The active layer cannot be switched off (`This layer is active!`) |
| Act.Layer | 1 | `Number of active layer?`: the layer you are working in |
| Survey Layers | | `SURVEY OF LAYERS`: a box for each of the layers 1 to 118 (100 and up shown as `[00]` to `[18]`); inverse means on, `A` marks the active one |
| Grid x, y | 300.0 | spacing of the grid dots: `Gridsize in X- direction? (mm)` |
| Accur x, y | 100.0 | the step that points snap to with Grid Lock: `Accuracy X- direction? (mm)` |
| SnapAcc | 200.0 | `Snap accuracy? (mm)`: by its name, how near a click must be to catch a point |
| Textind | 4 | `Textindex? (1 - 40)`: the index of new text |
| RefTHght | 50.0 | by its name, the reference height of text |
| Height l, Height u | 0, 0 | both ask `Height of lower surface? (mm)` and then `Height of upper surface? (mm)` for elements drawn **from now on** |
| New Origin | | click a point: the origin and its X move there |
| Prot. Layers On / Off | | `Protection On for layers:` / `Protection Off for layers:`. Elements on a protected layer cannot be picked for Delete. The active layer cannot be protected |

## Par2 menu: display switches

A check mark means on. Switching the grid off makes redrawing much faster.

| entry | at start | by its name |
|---|---|---|
| Grid | on | grid dots |
| Hatching | on | hatch elements according to their index |
| Elevation | off | elevation display (nothing changes in a flat drawing) |
| Display XY | on | the X/Y read-out |
| Texts, Dim Lines, Ref. Pnts | on | show texts, dimension lines, reference points |
| MainLib | off | take components from the main library |
| Immed.Redr | off | redraw at once after a change |
| Total Comp | on | treat or show a component as a whole |
| Add Layers, Add Param. | on | what File > Add Draw takes over from the added drawing: its layers and settings |

## Prsp menu: 3D views

| entry | what it does |
|---|---|
| Eye point | shows the plan. Click where the viewer stands (marked `+`), then answer `Height of eye-point? (mm)` (offered: `1700.0`) |
| View point | the same for the point looked at: `Height of point of vision? (mm)` |
| Mid point | by the program's texts, asks `X-coord. mid-point? (mm)`, `Y-coord.` and `Height of mid-point? (mm)` |
| View angle | `View angle? (degrees)`, at start `53.1`. Choose the view again to see the change |
| Semi Hidd | a switch with a check mark. It goes with the prompt `Store Semi-Hiddenfile as:` in the program's texts |
| Reserve | greyed |
| Plan | back to the drawing from above |
| Perspect | perspective view from the eye point towards the view point |
| Parallel | parallel (not converging) view in the same direction |
| Save View | asks for a `.LYR` name; the demo writes nothing |
| Save Hidd | as File > Save Hidd |

The 3D views are wire frames: every edge is drawn, also those at the back. You switch straight
between Plan, Perspect and Parallel.

## Components, libraries and part lists

A **component** is a group of elements with one reference point, a number and a name: a sink, a
window, a chair. Libraries of them are `.DIR` files (each with an `.ELM` file). A **product file**
(`.PRD`) gives codes, descriptions and prices. The disk carries, for example,
`KITCHEN\MONZA.DIR` with `KITCHEN\MONZA.PRD`, a kitchen range (the descriptions are Dutch).

### Using a library

1. **File > Proj. Lib**. In the file selector open the folder `KITCHEN`, choose `MONZA.DIR`, `OK`.
   (**Main Lib** loads a second, general library; Par2 > MainLib chooses it.)
2. **Draw > Component** (the same entry is in the Comp menu). At `Component number or name?` type
   `2010` (a sink), `Return`.
3. Click where the component's reference point should go. A small mark appears. For the sink
   `2010`, **click a second point to give its direction**: only then is it drawn, turned
   according to that point. Components you made as `Type 1` need the first click only. Click
   again for further copies; right click ends. The drawing of a component can take a while.

If you get `Component does not exist!` `[RETURN]`, the number is not in the loaded library. The
program then asks again; click `Cancel` to give up.

**Util > Summ. Lib** opens `SUMMARY LIBRARY`: `Componentnumber:` and `Componentname :`, with up
and down arrows to step through, and `OK`.

### Making your own

1. **Comp > Start Comp**. At `Select Componenttype !` click one of `Type 0` to `Type 5` (for
   example `Type 1`) and press `Return`. The disk does not say what the types stand for.
2. Click the **reference point** (it is drawn as a star).
3. Draw the parts with the Draw commands.
4. **Comp > Save Comp**. Answer `Number to store Component?` (press `Esc`, type `7`, `Return`),
   `Component Name?` (`BOX1`) and `Place Component in layer?` (offered: `0`; `1` is the layer you
   start in). The parts vanish from the screen.
5. **Draw > Component**, `7`, `Return`, click where you want it, right click.

**The demo writes no library file.** Your component lasts until you quit. `Comp > Chnge Comp`, by
its name, reopens a component to alter it. The program's texts hold the refusals
`Another component is still active!`, `A Component can't be placed in itself!`,
`Component buffer is full!` and `Different Componenttypes!`.

### Part lists

**Util > Part List** prices the components that are in the drawing.

1. Place some components (above).
2. Check that each component is drawn on the screen and end the command with a right click,
   then choose **Util > Part List**.
3. In the first file selector choose the product file, `MONZA.PRD`.
4. In the second (`*.LST`) type a name for the list, for example `PARTS`, and press `Return`.

A drawing with one sink `2010` gives this `.LST` file:

```
  1.00 2010   Spoelbak  1 bak  1 afloop                        140.00    140.00
                                                                         140.00
```

Each line is: quantity, code, description, unit price, amount; the last line is the total. The
file is plain text (CR LF line ends, ending with a Ctrl-Z byte). Components with no entry in the
chosen product file, such as ones of your own, have no price to take from it.

**Util > Summ. Prod** asks for a `.PRD` file and opens `SUMMARY PRODUCT FILE`: `Comp.No:`,
`Code :`, `Price:`, `Descr. :`, with arrows. It starts empty; click the down arrow to step to the
first product. Product files are edited with the separate program `QUANT\ARQUANT.PRG`.

## Util menu

| entry | what it does |
|---|---|
| Elem Info | pick an element (two clicks). Boxes, each closed with `Return`: `Surface: ... m2`, `Volume element: ... m3` (surface times the height between lower and upper), `Perimeter/Length: ... m`. The program's texts add `This element has no surface!` and `This element does not have a perimeter!` |
| Angle | three clicks: first the **corner**, then a point on each leg. `Angle: 90.000 degrees` |
| Summ. Lib | the components of the library (above) |
| Change CNr, Change CNa, Del Comp, Init Lib | renumber, rename, delete a component, start a library. Greyed |
| Part List | priced list (above) |
| Summ. Prod | the products of a product file (above) |
| Del Draw, Del Plot | delete a drawing or plot file. Greyed |

## Comp menu

| entry | what it does |
|---|---|
| Component | place a component (as in Draw) |
| Insert Cmp | asks for a component like Component does; by its name it inserts it into the drawing |
| Start Comp | begin a component: type, reference point, parts |
| Chnge Comp | change a component (by its name) |
| Save Comp | finish it: number, name, layer |

## Desk and File menus

**Desk > Arkey 1.30 Demo..** shows the version and the makers.

| File entry | what it does |
|---|---|
| Save Draw | greyed |
| New Draw | empties the screen, after the warning. Click `OK`: the button marked as default is `Cancel`. The grid comes back on and heights and other settings return to the drawing's defaults |
| Load Draw | the same warning, then a file selector on `*.LYR` |
| Add Draw | adds another drawing to the present one (see Par2 > Add Layers and Add Param.) |
| Proj. Lib, Main Lib | load a component library (`.DIR`) |
| Plotter, Screendump | greyed |
| Save View | greyed |
| Save Hidd | writes `.lin` and `.pln` of the present 3D view |
| Save Degas | writes the screen as a `.PI3` picture. If the name exists: `Degas-file allready exists! Overwrite?`. Pieces of the file selector's frame can remain in the picture |
| Load Tab | loads another hatching table (`.TAB`). Message when there is none: `No existing .TAB file with that name!` |
| Quit | asks `Do you really want to QUIT?` and warns that changes will not be saved |

**The file selector:** click a folder to open it, click a file, click `OK`; or just type a name and
press `Return`. It remembers the folder used last.

**Opening drawings:** `MODEL\MODEL.LYR` is a good first one. A drawing made of components, such
as `KITCHEN\KITCHEN.LYR`, shows only point markers when its library is not loaded: load the
library first with File > Proj. Lib.

## Files

| file | contents |
|---|---|
| `NAME.LYR` + `NAME.ELM` | a drawing: layer table and elements (binary) |
| `NAME.DIR` + `NAME.ELM` | a component library |
| `NAME.PRD` | a product file: codes, descriptions, prices |
| `NAME.LST` | a part list (text) |
| `NAME.PI3` | Degas high-resolution picture, 32034 bytes |
| `NAME.lin` + `NAME.pln` | lines and faces of a 3D view |
| `ARKEY.TAB`, `ARKVIEW.TAB` | for each index 1 to 40 the hatching (arc and pen) on screen and plotter, for polygons, rectangles and circles; the second is for perspective |
| `ARKEY.RSC`, `ARKEY.MSG`, `ARKEY.CHR` | the program's menus, messages and lettering |
| `*.PLT` (in `PLOT`) | plot files for `PLOT.PRG` |

### Save Hidd: what is in `.lin` and `.pln`

These two files are the only line output of the demo. They hold the view **already projected**,
not the model in millimetres, and are meant as input for hidden-line removal (`HIDDEN.TTP`).
(Layout worked out from the files; the disk does not describe it.) Numbers are big-endian, the
decimal ones IEEE single precision.

- `.lin`, 36 bytes a line: the word `1`; then x, y, dx, dy, z, dz (start point and the step to the
  end point); then five words that refer to faces and neighbouring lines. x runs from -1 to 1
  across the window, y is upwards from eye level, z is a depth.
- `.pln`, 44 bytes a face: the word `1`; a, b, c, d of the face's plane; its bounds (x, y and z,
  least and greatest); the face number.

The **last record of each file is left-over memory**: ignore it. Only faces turned towards the
viewer are written, clipped to the window. Saving from **Plan** gives an empty export (the one
left-over record), so choose Perspect or Parallel first.

## Other programs on the disk

- `HIDDEN.TTP`: by its name and the files above, removes hidden lines from a Save Hidd export. As
  a `.TTP` it takes its file name as a parameter.
- `QUANT\ARQUANT.PRG`: the editor for product files (its texts are partly Dutch).
- `PLOT\PLOT.PRG`: plots the `.PLT` files, of which the disk has samples.
- Folders `KITCHEN`, `MODEL`, `INSERT`, `RPDEMO`: sample drawings and libraries.

## Messages and what they mean

Seen in use:

| message | meaning |
|---|---|
| `Drawing has been changed! Changes will not be saved!` | the demo is about to discard your drawing. `OK` goes on, `Cancel` stays |
| `This layer is active!` | you tried to switch off or protect the active layer |

From the program's message file, self-explanatory: `Drawing buffer is full! Store drawing!`,
`Componentbuffer is full!`, `No existing drawing with that name!`, `Library does not exist!`,
`Product file does not exist!`, `Component does not exist!`, `This element is no component!`,
`There is no component active!`, `Component Library is empty!`,
`Activate at least 3 points or Cancel`, `One moment please!`.

## Traps

- **Nothing keeps your drawing.** Make a part list, a Degas picture or a Save Hidd export before
  you leave, if you want something to show.
- **Wait after menu commands.** Clicks made while the screen is redrawing are lost.
- **Set heights before drawing.** At start both are 0 and everything is flat in 3D views.
- **Close `Select Index !` with `Return`**, not by clicking `OK`.
- **`Cancel` is the default** on the unsaved-changes warning, so `Return` does not clear the
  drawing.
- **Nothing on screen?** View > Total View.
- **Elements are picked at their reference point only**, with two clicks.
- **Mirror and Rotate move the element**; Copy it first to keep the original.
- **Save Hidd from the plan** writes nothing useful.
