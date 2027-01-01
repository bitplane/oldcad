# Using Design Your Own Home: Interiors (Apple IIGS, 1989)

[![A parlor with a grand piano](pictures/design-your-own-home-interiors.png)](https://youtu.be/Kwhx_ZEHl7o)

Interiors furnishes one room at a time. You set the room's size (or draw its outline), drop ready-made furniture into it from above, look at it from each of the four sides, and then add your own colour and drawing with the "finishing tools". It is by Rodger Smith, published by Abracadata, Ltd.; the About box says Version 1.2, copyright 1988, and the program file is dated February 1989. Its sister programs are Design Your Own Home: Architecture and Landscape.

There's a [film of drawing a parlor for a grand piano](https://youtu.be/Kwhx_ZEHl7o) in it.

## What you need
- An Apple IIGS with at least 1 MB of memory ("A 1mb+ system is needed", says the program), and a mouse.
- Two 800K disks: `DYOH.INTERIORS` (the program, GS/OS and the furniture) and `INTERIORS.DATA` (ready-made rooms). The program disk boots by itself.
- Today: MAME's `apple2gs` driver with the disks in the two 3.5-inch drives (`-flop3 disk1.2mg -flop4 disk2.2mg`, `-mouse`, `-ramsize 4M`) runs it. Use copies: the program writes to its disks.

## Starting
Boot disk 1. You get the GS/OS Finder. Double-click the `DYOH.INTERIORS` disk, then the `INTERIORS` icon (a small picture of a room). No password or disk question. The screen says `Launching:  INTERIORS` for up to a minute at the machine's real speed; that is normal. The program opens a new window, "Untitled", with a ready-made rectangular room seen from above.

## The screen
- **Menu bar**: Apple, File, Edit, Adjust, Text, Objects, Options.
- **Drawing window**: the room. In the plan (top view) the walls are a heavy black line.
- **Hgt** (left edge): the height of the selected object above the floor, a slider for it (floor at the bottom, the room's height at the top), and the **view buttons** underneath.
- **View buttons**: the centre square is the plan. The four triangles give side views. The bottom triangle looks from the bottom edge of the plan towards the top wall; the top, left and right triangles look from those edges.

## Your first room, step by step
A living room 14 ft wide, 12 ft deep and 8 ft high.

1. **File > New** (Open-Apple-N). If it asks "Save Changes to Untitled before erasing for a new drawing?", click **No**. In **Room Size** type `14`, press Tab twice, type `12`, press Tab twice, type `8`, press Return. (The Tabs step over the inch boxes.)
2. Press **S**: a sofa appears, selected, in the middle of the room. Press on the middle of it and drag it up against the top wall. It faces down into the room.
3. Press **P** (a framed picture, hung 4'6" up) and drag it to the top wall behind the sofa.
4. Press **A** (armchair) and drag it to the left. Press **E** (end table) and drag it into the top right corner, then **L** (table lamp) and drag it onto that table: the lamp hangs 1'6" up, so without a table under it it floats in the side view.
5. Press **W** (window), choose **Adjust > Rotate Right**, and drag it onto the right-hand wall.
6. Press **D** (door) and drag it onto the bottom wall. Press **E** again and drag this table in front of the sofa.
7. Click the triangle **under** the square at the bottom left to look at the sofa wall. Click the square to go back to the plan.
8. **File > Save As**. Click **Disk** until the header names your data disk, wait until the list shows that disk's files, type `living`, press Return. The window's title changes to "living".
9. To see it again another day: start the program, **File > Open**, click **Disk**, wait for the list, click `Living` (or go to it with the arrow keys) and press Return.

Wait for each step to finish before typing: the program is slow, and keys typed while a dialog is still drawing are lost.

## Rooms
**File > New** and **File > Close** (or the window's close box) lead to a new room. **Room Size** takes width, depth and height in feet and inches, from 4' x 4' x 4' to 32' x 22' x 10'. Anything outside that, or a letter in a box, gives "Size out of range - error 8". The boxes start with the present room's figures.

**Draw Custom Room** (a button in that dialog) makes any outline: choose the line tool (the arrow is the other tool) and drag one wall after another, ending where you began. **Length** and **Angle** show above the ruler as you drag. Click **Ok**, then give the **Height** (4 to 10 ft). **Edit > Change Room** opens Room Size again for the room you have, furniture and all, with **Edit Custom Room** in place of Draw Custom Room. While editing an outline most menus are off ("You cannot use this item while editing a room outline.").

## Furniture
Two ways to get a piece: **press its letter**, or choose a room type in the **Objects** menu (Living Open-Apple-1, Dining -2, Bath -3, Kitchen -4, Bedroom -5, Other -6), which shows pages of pictures under "Get which object?". Click one; **More** turns the page, **Cancel** leaves. Most pieces come both straight and at 45 degrees. Either way the piece lands in the middle of the room, selected.

| key | piece | key | piece |
|---|---|---|---|
| A | armchair | N | low open table, white top |
| B | double bed | O | footstool (ottoman) |
| C | dining chair | P | framed picture (4'6" up) |
| D | door | Q | long panel or partition |
| E | end table | R | leather-brown armchair |
| F | fireplace | S | sofa |
| G | small table | T | dining table |
| H | small square cabinet | U | chest of drawers |
| I | hanging lamp (5'5" up) | V | dressing table with mirror and drawers |
| J | two-basin sink in a cabinet | W | window (3'6" up) |
| K | drawer unit | X | curtain (2'8" up) |
| L | table lamp (1'6" up) | Y | bathtub |
| M | wall mirror (5' up) | Z | washbasin in a cabinet |

The names are descriptions of what each piece looks like; the program does not name them. It says to see your command card for the keys.

**The pages**: Living has sofas, chairs, tables, shelves, lamps, pianos, and on page 2 the fireplace side of the set (televisions or stereo units, seats). Dining has sideboards, tables (square, round, oval), chairs, flowers. Bath has tubs, showers, basins, vanities, toilets, towel rails. Kitchen has base and wall units, appliances, sinks, hobs, counters. Bedroom has beds, dressers, night tables, closets. Other has four pages: desks and tables, lamps, shelves, mirrors, pictures, windows, doors, plants and rugs-sized panels.

**Moving and changing**: click a piece to select it (black corner handles) and drag it. In the room itself the handles only mark the piece; with the finishing tools on, dragging a corner handle of a shape resizes it. Open-Apple-click selects several.

- **Adjust**: Move To Top (Open-Apple-T), Move To Bottom (-B), Rotate Left, Rotate Right, Flip Horizontal, Flip Vertical; Align items are there for the finishing tools.
- **Edit**: Undo (-Z), Cut (-X), Copy (-C), Paste (-V), Clear, Select All (-A), Lock (-L), Unlock (-U), Group (-G), UnGroup (-H), Change Room. Select All then Clear removes all the furniture and keeps the walls. A locked piece shows a small padlock at its top left corner and does not move until unlocked.
- **Height**: the **Hgt** column shows how far the selected piece is off the floor. Each click of its arrows moves it 1 inch; or drag the slider.

If you choose a greyed item, a message says what you must do first.

## The five views
The square is the plan; each triangle shows the walls, floor and furniture from one edge. You can add pieces with the letter keys while in a side view. A new piece hangs in the middle of the room, so in a side view it seems to float: drag it upwards and it goes back to the far wall (up and down in a side view means farther and nearer; the height above the floor changes only with the **Hgt** column). If the drawing has unsaved changes and you go from a side view to the finishing tools, the program asks "Save changes to this view?"; **Yes** opens the ordinary Save dialog, so save the room first.

## Finishing tools
**Options > Use Finishing Tools** turns the view on screen into a drawing you can paint. The furniture stays where it is, and these appear:

- **Tools** (left): selector arrow, line, wall (double line), rectangle, rounded rectangle, oval, arc, polygon (click each corner and double-click the last one, or press the last corner on the first; the program draws the closing side itself), freehand shape (hold the button and draw; it closes itself when you let go), text (click, type, then pick the arrow).
- **Line widths** (bottom left): five.
- **Colours and patterns** (bottom): 16 colours above, 16 patterns below. A click puts one into the indicator box at the left of them; shapes you draw next are filled with it, and new **text** takes it as its colour. If something is still selected, the click recolours that too: click an empty spot with the arrow first. With white chosen, new text is invisible: pick a colour first.
- **Swap**, **Blend** and **Dupe** say what happens when you **drag one colour of the palette onto another**; the one in force has dark letters, and it is Swap at the start. Swap exchanges the two. Blend fills all the colours between them with even steps from one to the other. Dupe copies the first over the second. Everything drawn in those colours, and the patterns made of them, changes too. The two colours at each end of the palette (black and dark grey, light grey and white) cannot be changed: "The two colors on each end of the palette are reserved for the screen display and cannot be changed."
- **Mix** opens **Change Mix**, with a Red, a Green and a Blue slider for the colour in the indicator box; the close box shuts it. It is grey while the selector arrow is the tool: pick any other tool first.
- **Trn** makes the fill transparent: the indicator box goes empty and new shapes are outlines only.
- **Undo** takes back the last step.
- A new text stands on a white strip until the window is redrawn (See Full View, or scrolling).
- **Options > Patterns...** edits the 8 x 8 patterns: pick a pattern in the lower row, pick a colour in the upper one, click squares in the big grid, and the result shows beside it. **Save** and **Load** keep sets on disk. **Default Patterns** and **Default Colors** put everything back.
- **Show Measurements** (-M) works only here: a grey bar shows **Width** and **Depth** in feet and inches while you draw or resize, and **Length** and **Angle** for a line. To check a distance, draw a line across it, read the bar, and take the line back with Undo. Pressing it in the plain room view is refused.
- **Text > Choose Font...** (-F): Courier, Geneva, Helvetica, Shaston, Times, Venice; Plain, Bold, Italic, Underline, Outline, Shadow; sizes from the list or typed. It acts on the selected text. **Arrange...** is for the selected text too.

The view buttons still work, so each side can be painted.

## Options menu
See Full View (-W; click to return), Use Finishing Tools, Show/Hide Rulers (-R; rulers are in feet), Show Measurements (-M), Scale... (1/8" = 1' or 1/4" = 1', the size of the drawing that goes with it, 32 x 22 ft at 1/4", and a box Rescale Objects), Auto Scroll (on at the start; the window follows a drag), Patterns..., Default Patterns, Default Colors, Memory (free memory, largest block, drawing size).

## Your own furniture
Draw it with the finishing tools, select the parts, **Edit > Group**, then **Objects > Save To** (Open-Apple-=). The program answers "Your custom object is saved. Select CUSTOM to see it." It now stands in **Objects > Custom...** (-0), and a click there puts a copy in the drawing. **Save To Disk...** keeps the custom set for good, since it is otherwise gone when you quit; **Load From Disk...** adds to or replaces it; **Clear Some...** and **Clear All** remove pieces. (Save To Disk, Load, Clear: from the program's own messages.) Only ready-made objects can be pasted from one view into another, from a side view to a side view or a top view to a top view.

## Files, saving and printing
- **Open** (-O), **Save** (-S), **Save As**, **Close**, **Revert** (back to the last saved version), **Delete...**. In the file dialogs **Disk** changes disk. The program disk has almost no free space: save on a data disk.
- A room is saved as one file of ProDOS type $C5, auxiliary type $C004, whether plain or painted. Saving while the finishing tools are on offers **Save Finished File As:** with `.Fin` added to the name, so the unpainted room is not overwritten.
- **Save Paint File...** writes the screen as a standard IIGS 32K picture (type $C1), readable by paint programs.
- **Scan...** reads from a scanner ("Open any file to begin").
- **Printing**: File > Choose Printer..., Page Setup..., then Print... (-P). Page Setup is the ImageWriter's: paper (US Letter, US Legal, A4 Letter, International Fanfold), vertical sizing, 50% Reduction, No Gaps Between Pages, upright or sideways. Print asks for quality (Better Text, Better Color, Draft), pages, copies, paper feed and Color. If no printer answers, "Printing in progress ..." stays on the screen; Open-Apple-period is given there as the way to cancel. For a picture of the screen without a printer, use Save Paint File.
- **Quit** (-Q) asks "Are you sure you want to quit?", and according to its texts whether to save changes, including custom objects.

## Ready-made rooms
The `INTERIORS.DATA` disk has bedrooms, kitchens, baths, dining, living, office and work rooms, small to large. Open one to see what the program can do. Do not save over them.

## Getting help
The Apple menu has **About** and **Getting Started**, which says: the program starts with a default room; make your own with New, Close or the close box; put furniture in with a letter key or the Objects menu; change views with the icons at the bottom of the Hgt column; use the finishing tools to change colours, patterns and draw.

## Traps
- Keys typed too soon are lost, especially file names.
- Text in white does not show.
- The program disk is full.
- Never judge that the program has hung before a minute has passed: it reads the disk often.
- Pieces always appear in the middle of the room; several in a row pile up.
- A disk's top folder takes 51 files; after that saving gives "Directory full - error 73". Use another disk or a folder.
- After **Adjust > Move To Top** and saving, all the furniture can come back a little up and left of where it had stood, the walls not. Open the saved file again to check before relying on it.
