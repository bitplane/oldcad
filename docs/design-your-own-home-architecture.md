# Using Design Your Own Home: Architecture 2.5 (Apple IIGS, 1989)

[![The plan of a room for a hired man](pictures/design-your-own-home-architecture.png)](https://youtu.be/ecroBs09xxA)

Design Your Own Home: Architecture is a floor-plan and house-design drawing program for the Apple IIGS, written by
Rodger Smith and published by Abracadata, Ltd. (Eugene, Oregon); the program gives its version as 2.5, (C) 1989.
It draws to scale in feet and inches or in metric units, has ready-made symbols for doors, windows, stairs, bathroom
fittings and electrics, and comes with libraries of house plans. Its sister programs are Design Your Own Home:
Interiors and Landscape.

There's a [film of drawing a room for a hired man](https://youtu.be/ecroBs09xxA) in it.

## What you need and how to start

- An Apple IIGS with at least 768K and a mouse.
- Six 3.5-inch 800K disks. Disk 1 (volume `DYOH.ARCHITECT`) holds the program, `ARCHITECTURE`. Disks 2 to 6 hold
  the house libraries.
- **Disk 1 does not boot.** Start GS/OS from another disk (disk 1 of Design Your Own Home: Interiors boots to the
  Finder; any GS/OS startup disk should serve), put Architecture's disk 1 in the second drive, open the disk and
  double-click `ARCHITECTURE`. A title screen with a watch pointer stays up while it loads.
- Saved drawings go wherever you choose in the Save box. Work on copies of the disks: disk 1 has only about 76K free.

**In an emulator:** MAME's `apple2gs` driver runs it. Give it the startup disk and disk 1 as the two 3.5-inch drives,
for example `mame apple2gs -ramsize 4M -mouse -flop3 gsos.2mg -flop4 arch1.2mg`. MAME writes a changed disk image
back when it exits, so use copies. MAME needs a current `apple2gs` ROM set.

## The screen

- **Menu bar:** Apple, File, Edit, Adjust, Text, Objects, Options. Press on a title, drag to the item, release.
- **Drawing window:** titled `Untitled` until saved, with rulers along the top and left (the corner shows `ft` or
  `cm`) and scroll bars.
- **Tool column (left):** twelve tools, and under them the line widths (a tick marks the current one).
- **Bottom bar:** the Undo, Blend, Dupe and Swap buttons; the indicator box showing the current colour or pattern;
  a row of 16 colours and a row of patterns; the Trn and Mix buttons.

In this guide **Apple** means the Open-Apple (Command) key. In MAME it is the left Alt key.

## A first drawing: a 10 ft by 8 ft shed

Start the program (above). You have an empty window titled `Untitled` with rulers in feet. Positions below are read on
the rulers: "4, 2" means 4 ft across and 2 ft down. A menu is used by pressing on its title, moving to the item and
releasing.

1. **Scale.** Choose Options > Scale... . `Feet-Inches` and `1/4" = 1'` should be marked, as they are in a new drawing.
   Click `Ok`.
2. **Grid.** Options > Grid... : click `1'`, tick `Show Grid` and `Snap To Grid`, click `Ok`. Dots appear 1 ft apart.
3. **Readout.** Options > Show Measurements puts a `Length:` and `Angle:` bar under the window title, which follows
   what you draw.
4. **Walls.** Click the wall tool (third from the top, a double slanting line). In the line widths under the tools
   click the fourth from the top, so that the walls come out as two lines. Drag from 4, 2 to 14, 2 (the bar reads
   `10'`). Drag from 14, 2 to 14, 10 (`8'`), from 14, 10 to 4, 10, and from 4, 10 back to 4, 2.
5. **Door.** Choose Objects > Doors and click the quarter circle, the first symbol of the third row. The door
   **appears at once in the middle of the window**, selected. Press on it and drag it down until its open lower edge
   lies along the bottom wall, then release. Its white background cuts the gap in the wall. Click empty paper to
   deselect it.
6. **Dimension.** Click the dimension tool (the double-headed arrow, above the `T`). Drag from 4 to 14 along a line
   about 1 ft or more below the bottom wall. It reads `10'0"`. If it is crooked, press Apple-Z and drag again.
7. **Text.** First click the **black** swatch, at the left end of the top row of colours: a new drawing's colour is
   white, and white text cannot be seen. Click the `T` tool, click inside the room, type `SHED`, then click the arrow
   tool. Now click the white swatch (right end) if you will draw more shapes, or they will be filled black. Click empty
   paper first, so that the text itself does not turn white.
8. **Save.** Press Apple-S. In the box, under `Save File As:`, type `SHED` over `Untitled` and press Return. The window
   is now titled `SHED`.
9. **Quit.** Press Apple-Q and click `OK` at `Are you sure you want to quit?`. You are back in the Finder.
10. **Open it again.** Double-click `ARCHITECTURE`, press Apple-O, click `Shed` in the list and click `Open`. The
    walls, door, dimension, text and grid dots come back. `Snap To Grid` and `Show Measurements` are not part of the
    drawing: switch them on again under Options.

If clicking a colour brings up `You cannot place a color on itself.`, click `Ok`; the button was held long enough to
count as a drag. The colour you clicked is chosen all the same.

## Scale and units

A new drawing is at 1/4" = 1', in feet and inches, one page wide and one page high: **32 ft across by 44 ft down**.

**Options > Scale...** opens a box with:

- **Units:** Feet-Inches or Metric.
- In feet-inches: 1/32", 1/16", 1/8", 1/4" (the start), 1/2" or 1" = 1'.
- In metric: 1:200, 1:100, 1:50, 1:10, 1:5 or 1:1 cm.
- The resulting **Drawing width** and **Height** (32.00 ft by 44 ft at 1/4"; in metric 203.00 cm by 279 cm at 1:10).
- **Rescale Objects**, a check box.

The rulers change to match: at 1/8" = 1' they run to 48 ft across the window, and in metric they read centimetres.

**Trap: Rescale Objects.** With it off, a change of scale leaves everything the same size on the screen, so every
object's real size changes: a 6 ft rectangle becomes 12 ft when you go from 1/4" to 1/8". With it on, objects keep
their real size and are redrawn larger or smaller. The box stays ticked or unticked as you last left it, so look at it
every time. Choose the scale before you start drawing.

A saved drawing remembers its scale and units.

## Tools

Click a tool, then draw in the window. Unless said otherwise you draw by pressing at one corner or end and dragging to
the other. A new object takes the current line width, colour and pattern.

| tool (top to bottom) | what it makes | how |
|---|---|---|
| Arrow (Selector) | nothing: selects and moves | click an object; small square handles appear |
| Line | a straight line | drag |
| Wall | a double ("hollow") line, for walls; its width follows the line width, and at the thinnest it looks solid | drag |
| Rectangle | a rectangle | drag corner to corner |
| Rounded rectangle | a rectangle with round corners | drag corner to corner |
| Oval | an oval or circle | drag corner to corner of its box |
| Arc | a quarter arc | drag between the two ends of its box |
| Polygon | a many-sided closed shape | click each corner, double-click the last |
| Freehand (the loop-shaped icon, ninth) | a free-hand closed shape | press, move along the outline, release; the shape is closed back to where you started |
| Stud (drawn as `000`) | a row of wall studs or beams, seen end on | drag |
| Dimension | a dimension arrow labelled with its length, such as `8'0"` | drag along the thing to measure |
| Text | a line of text | click where it starts, type, then pick the arrow tool. Return starts a second line, which is a separate object |

Traps:

- **The `000` tool is studs, not stairs.** Stairs are under Objects > Stairs.
- **The colour in the indicator box is the fill of new shapes and the colour of new text.** A new drawing starts with
  white. Choosing the text tool while white is current brings up `Click on a color other than white or your typing may
  not appear.`
- A quick click chooses a swatch. Holding the button on it can bring up `You cannot place a color on itself.`

### Selecting, moving, colouring

With the arrow, click an object to select it. Drag it to move it. Hold Apple and click to add more unlocked objects to
the selection **; Edit > Select All (Apple-A) takes everything. With a selection, clicking a colour
or pattern gives it to the selected objects. **Trn** makes the selected object's fill transparent, so that only its
outline is drawn and what lies under it shows.

### Stud tool settings

**Options > Stud Tool...** opens **Stud Tool Parameters**: `Spacing, O.C.` (on centre: 12" at the start, 16", 24", 48" or an
`Other:` number), `Board Size` (`2` inch side x `4` inch top x `8.00` ft length) and eight `Orientation` pictures.
Set it before drawing. Selecting a run of studs and choosing Edit > Info
reports it; the program has wording for Coverage Area, Linear Feet, On Center Spacing, Board Size, Number of Boards
and the view (End, Side or Top) **.

## Colours, patterns and blends

The top row holds 16 colours, black at one end and white at the other; the second row holds patterns (brick, tile,
hatching and so on). Clicking the indicator box switches to a second page of patterns.

The four buttons beside the colours change the **palette**, not single objects: every object drawn in a changed colour
changes with it.

- **Dupe:** click Dupe, then drag from one swatch to another. The second becomes a copy of the first.
- **Swap:** click Swap, then drag from one swatch to another. The two change places.
- **Blend:** click Blend, then drag from one colour to another. The swatches between them become a gradient from the
  first to the second.
- **Mix:** first choose any tool other than the arrow, then click Mix. A **Change Mix** window gives Red, Green and
  Blue sliders for the current colour; the box at its top left closes it.

Black and white, at the two ends, are reserved for the screen and cannot be changed. You cannot place a colour on
itself or blend two neighbours, and these buttons work with colours only, not patterns **.

The changed palette **stays after File > New**. **Options > Default Colors** restores it, and **Default Patterns**
does the same for patterns **. A saved drawing carries its palette, so opening a
file can change the colours on the screen.

**Options > Patterns...** opens a pattern editor: an 8 x 8 grid that you paint with the colours, with Ok, Cancel,
Save and Load. Pattern sets are files of their own; disk 1 has a `PATTERNS` folder with `ARCH.PATS`, `CUSTOM.PATS`,
`INTERIORS.PATS` and `LANDSCAPE.PATS`.

## File menu

| item | key | what it does |
|---|---|---|
| New | Apple-N | an empty drawing. A changed drawing is asked about first: `Save changes to "name" before ...?` Yes, No, Cancel |
| Open... | Apple-O | the `Open which file?` box; see Files and disks |
| Close | Apple-K | closes the drawing, asking about unsaved changes ** |
| Save | Apple-S | saves; a new drawing gets the Save box |
| Save As... | | saves under another name |
| Revert | | asks `Revert to the last version of "Shed" saved?` with OK and Cancel, and brings back the saved drawing. Dim until a saved or opened drawing has changes |
| Scan... | | wants a drawing open first: `Scan: Open any file to begin.` ** |
| Overlay... | | asks `Overlay which file?`, to lay another file into this drawing ** |
| Save Paint Files... | | saves the drawing for a paint program: a Save box, then a 32K super hi-res picture (ProDOS type $C1), named with `.1` added (`Paint.Rect.1`) |
| Delete... | | deletes a file from disk ** |
| Choose Printer... | | the system's printer choice |
| Page Setup..., Print... | Apple-P | see Printing |
| Quit | Apple-Q | asks `Are you sure you want to quit?` |

**Save, Save As, Close, Print and Save Paint Files are dim while the drawing has no object**, even after you have
cleared everything from a saved drawing: an empty drawing cannot be saved.

## Edit menu

| item | key | what it does |
|---|---|---|
| Undo | Apple-Z | takes back the latest change; same as the Undo button. Dim after a save |
| Cut | Apple-X | removes the selection to the clipboard |
| Copy | Apple-C | copies the selection |
| Paste | Apple-V | puts the clipboard back, selected, on top, in the middle of the window (not where you copied it from) |
| Clear | | removes the selection without the clipboard |
| Select All | Apple-A | selects every object |
| Lock | Apple-L | protects an object: it cannot be dragged, its handle shows a small ring, Info adds `Locked` |
| Unlock | Apple-U | releases it |
| Group | Apple-G | joins the selected objects into one |
| UnGroup | Apple-H | splits a group again |
| Info | Apple-I | the selected object's kind and measurements, for example `Rectangle / Width: 5'0" / Height: 4'6" / Area: 17.50` |

Info is dim while two separate objects are selected; Group them first. A dim menu item can be chosen all the same: the
program answers with a box saying why it is not available.

## Adjust menu

Dim until something is selected.

| item | key | what it does |
|---|---|---|
| Move To Top | Apple-T | draws the selection over everything else |
| Move To Bottom | Apple-B | draws it under everything else |
| Align With Grid | Apple-hyphen | moves it onto the grid. Dim unless Snap To Grid is on: `With grid snap on, click the Selector and an unlocked object.` |
| Rotate Left, Rotate Right | | turns it a quarter turn anticlockwise or clockwise |
| Flip Horizontal, Flip Vertical | | mirrors it left to right, or top to bottom |

To hang a door the other way, select it, then Flip Horizontal and, for a wall running up and down, Rotate.

## Text menu

Dim until text is selected.

- **Choose Font...** (Apple-F): fonts Courier, Geneva, Helvetica, Shaston (the start), Times and Venice (those on the
  startup disk); styles Plain, Bold, Italic, Underline, Outline, Shadow; a list of sizes and a `Size:` box, 8 at the
  start. Select the text with the arrow first.
- **Arrange...**: a box **Arrange Text** with Horizontal (As Is, Left, Center, Right) and Vertical (As Is, Top, Center,
  Bottom). It lines the selected texts up **against the drawing**, not against each other: Left sends them all to the
  left edge of the page.

## Objects menu: ready-made symbols

Each of these opens a sheet headed **Get which object?** with a Cancel button. Click a symbol and it **appears in the
middle of the window, selected**; drag it to its place. A placed symbol is a grouped object: you can move, flip,
rotate and recolour it, and UnGroup splits it into its lines and shapes.

| item | key | symbols |
|---|---|---|
| Bath | Apple-1 | 13: tubs, showers, toilets, basins |
| Doors | Apple-2 | 12 |
| Windows | Apple-3 | 14 |
| Stairs | Apple-4 | 12 |
| Electrical | Apple-5 | 7 |
| Other | Apple-6 | 16: 15 on the first sheet, a **More** button, 1 on the second |

As an example of the sizes, the plan swing door at the start of the third row of Doors is 3'1" wide and 3'2" high.

### Letter keys place pieces

With no text being typed, pressing a letter puts a ready-made piece in the middle of the window, selected. It is quick,
but it also means that a name typed when the Save box is not open fills the drawing with pieces (Apple-Z takes back
the last one).

| key | piece | key | piece |
|---|---|---|---|
| A | long bathtub | N | circle with cross-hairs, half filled |
| B | square fitting with a rounded inner outline | O | small socket symbol |
| C | oval bath | P | circle with a filled triangle |
| D | swing door, in plan | Q | line with a zigzag break |
| E | panelled door, seen from the front | R | diamond with a cross |
| F | small socket symbol | S | rectangle with an X |
| G | narrow two-panel door, seen from the front | T | toilet |
| H | wide box with two slots along its back | U | toilet at an angle |
| I | quarter-circle winding stair | V | line with a half-round bump |
| J | fan-shaped winding stair | W | wash basin |
| K | short straight stair | X | wash basin at an angle |
| L | straight stair with more treads | Y | heavy double line |
| M | short line with tick marks | Z | window of two by two lights |

### Your own symbols (Custom)

| item | what it does |
|---|---|
| Custom... (Apple-0) | the sheet of your own symbols |
| Save To | adds the selected **grouped** object to them |
| Clear Some... | removes single ones ** |
| Clear All | asks `Are you sure you want to delete all custom objects?` |
| Load From Disk... | a box headed `Load Custom Objects:`. If you already have some it asks `Clear current custom objects or append to them?` ** |
| Save To Disk... | a box with `Save Custom As:` |

To make one: draw it, select its parts, Edit > Group, keep the group selected and choose Objects > Save To. The program
answers `Your custom object is saved. Select CUSTOM to see it.` and reminds you to use **Save To Disk before you quit**
or switch off: until then the symbols are only in memory. With none, the items are dim and say why when chosen. Disk 1
has a file of them, `CUSTOM.OBJS`.

## Options menu

| item | key | what it does |
|---|---|---|
| See Full View | Apple-W | shows the whole page with no menus or tools; Apple-W again returns |
| Hide Rulers / Show Rulers | Apple-R | |
| Show Measurements | Apple-M | a bar under the title, `Length: 0  Angle: 0`, that follows what you draw |
| Measure In ft-dec / ft-in | | feet with decimals, or feet and inches, in that bar; needs Show Measurements first |
| Snap To Grid | Apple-Y | makes points fall on the grid; ticked when on. Not kept with the drawing |
| Auto Scroll | | ticked at the start; scrolls the window as you drag past its edge ** |
| Scale... | | see Scale and units |
| Grid... | | spacing 6", 1', 1'6", 2', 2'6" or 3' (look which one is marked: a new drawing has come up with 6" and with 1'); with snap on, sizes are rounded to it, so a 4'6" bed on a 1' grid comes out 4'; check boxes Show Grid and Snap To Grid |
| Drawing Size... | | a box **Set Drawing Size**: `Pages Wide (1-8)`, `Pages High (1-8)` (type a number; Tab goes to the other) and `Pages Used`. At 1/4" = 1', 3 by 2 pages gives a sheet three times as wide and twice as high |
| Stud Tool... | | see Tools |
| Patterns..., Default Patterns, Default Colors | | see Colours |

A drawing remembers its grid: one saved with a shown 1' grid opens with it.

## Apple menu

**About**; **Status** (Apple-?); and the desk accessories of the startup disk (**Disk Cache**, **Clock**). Desk
accessories must be closed, or the drawing window clicked, before the program's menus act.

**Status** shows the drawing's name, `Pages Wide`, `Pages High`, `Pages Used`, `Scale: 1/4 in = 1 ft`,
`Drawing Width: 32.0 ft`, `Drawing Height: 44.0 ft`, `Free Memory`, `Largest Memory Block` and
`Memory Used By Drawing`.

## Files and disks

- A drawing is one ProDOS file, type $C5, auxiliary type $C000. The house plans in the libraries are the same type.
  Custom symbols are $C002, the clipboard $C003, pattern sets $C005.
- Disk 1 also holds `ARCH.DATA` (the program's symbols and patterns), `PATTERNS`, `CUSTOM.OBJS`, `ARCH.CLIPBOARD`, a
  folder `SAMPLE.CLIPART` and a program `PAINT.HOME`.
- The Open and Save boxes have **Disk** (look at the next disk), **Open** and **Close** (go into or out of a folder)
  and **Cancel**; the Save box also has **New Folder** and shows the free space, such as `Free: 76k out of 800k.`
  In the Open box, typing a letter jumps to a name beginning with it, and the arrow keys move the selection.

### The house libraries (disks 2 to 6)

120 ready-drawn plans, named by style and number (`Aframe1`, `Ranch12`):

| disk | volume name | plans |
|---|---|---|
| 2 | ARCH.LIB.1A | Aframe 1-6, Country 1-12, Solar 1-5 |
| 3 | ARCH.LIB.1B | Solar 6-10, Vacation 1-20 |
| 4 | ARCH.LIB.2A | Ranch 1-22, Traditional 1-4 and 15 |
| 5 | ARCH.LIB.2B | Colonial 1-10, Traditional 5-14 and 16 |
| 6 | ARCH.LIB.3B | Capecod 1, French 1, Modern 23, Spanish 1-10, Tudor 1-10, Victorian 1 |

To open one:

1. Press Apple-O.
2. Change disks: eject a disk and put the library disk in its drive. With two drives, the startup disk's drive can be
   used.
3. Click `Disk` until the box shows the library, such as `/Arch.Lib.1a/`.
4. Click a plan, for example `Aframe1`, and click `Open`. It takes a while.
5. If you took out the startup disk, the system asks for it by name (`Please insert the "..." disk.`). Put it back and
   click `Ok`.

A house is larger than the window: use the scroll bars, or Options > See Full View. It opens under its own name; use
Save As to keep your changes on your own disk rather than on the library.

## Printing

Page Setup and Print show the boxes of the printer driver on the startup disk. With the ImageWriter driver:

- **Page Setup:** Paper (US Letter, US Legal, A4 Letter, International Fanfold), Vertical Sizing (Normal, Condensed),
  Printer Effects (50% Reduction, No Gaps Between Pages), Orientation (two pictures).
- **Print:** Quality (Better Text, Better Color, Draft), Page range (All, or From and To), Copies, Paper Feed
  (Automatic, Manual), a `Color` box.

With nothing drawn: `There is nothing to print.` **

## Traps

- Disk 1 does not boot.
- Disk 1's top folder has room for only a few dozen new files: after that a save says `Directory full - error 73`. Save
  to another disk, or make a folder with **New Folder** in the Save box.
- Pressing a letter while you are not typing text places a ready-made piece (see the Objects menu).
- The colour box starts at white: text typed then is invisible.
- After black text, shapes are filled black until you choose another colour.
- A symbol from the Objects menu appears in the middle of the window, not where you click next.
- `000` is studs, not stairs.
- Rescale Objects stays as you left it, and decides whether a change of scale changes real sizes.
- Snap To Grid is not saved with a drawing, although the grid dots are.
- Dupe, Swap, Blend and Mix change the palette, and so every object in that colour.
- Custom symbols are lost unless you use Save To Disk.
- Dim menu items can still be chosen; the box that appears says what is missing.
- `You are running out of free memory!` asks you to save and to reduce your RAM disk **.
