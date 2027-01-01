# Using Fast Plans 6.1 (Windows house plan design, 1999-2000)

[![The plan of a bunkhouse for sheep shearers](pictures/fast-plans.png)](https://youtu.be/feBHD5Kt68Y)

Fast Plans is a shareware program for drawing house floor plans, by Black Mountain Software P/L of Kuranda, Queensland, Australia. It is a 32-bit Windows program. You type wall lengths, drop in windows, doors and stairs, and it adds the dimensions itself. It also has "design rooms": rectangles that you push around the screen until the layout suits you.


There's a [film of drawing a bunkhouse for sheep shearers](https://youtu.be/feBHD5Kt68Y) in it.

This page covers the whole program as version 6.1. Everything about the unregistered **demo** applies to the demo only. The author's price for the full program was US$63 (A$89).

## The demo: what is limited and refused

At **File > New** a box headed "DEMO" says: "This programme is for DEMONSTRATION ONLY / Some functions are disabled, others have limits on usage". Where the registered program shows the buyer's name, the demo shows "DEMONSTRATION ONLY". No time limit or run counter showed up, and no key is asked for.

Limits:

| What | Limit | Message title and wording |
|---|---|---|
| External walls | 6 while drawing a base. The 7th is refused. | "DEMONSTRATION ONLY": "this DEMO restricts you a base with up to 6 external walls only - Restart with FILE/NEW" |
| Windows and doors | an allowance of 6 per drawing | "DEMONSTRATION ONLY": "This is an evaluation programme. You have already drawn some windows/external doors" |
| Design rooms and fixed rooms together | 4 per drawing, deleted ones included | "DEMO LIMIT": "This demo allow a maximum of 4 rooms - including any deleted" |

Refused altogether:

| Command | Title and wording |
|---|---|
| File > Rotate/Mirror Drawings | "ROTATE/MIRROR": "This function is not available on the demo - it will rotate the entire drawing 90, 180 or 270 degrees or mirror reverse it" |
| File > Save as a bitmap .BMP | "SAVE AS .BMP": "This function is not available on the demo - it saves your drawing as a bitmap file, for use in other programmes" |
| Views > Site Plan | "SITE PLAN": "This function is not available on the demo - the site plan shows the floorplan base scaled down, you can move and rotate it, add lines, text etc.," |

Saving and opening work in the demo, so its drawings can be kept.

How the allowance of 6 windows and doors is used up, per insertion:

| Inserted | Uses |
|---|---|
| Window, wall opening, garage door, wardrobe sliders, pair of hinged doors | 1 |
| Folding doors, sliding doors that go into the wall | 2 |
| Single hinged door, entry frame door, sliding door with side frames | 0 |

The count is stored in the drawing file. Deleting a window or door gives nothing back, and reopening the file does not reset it. Once the 6 are used, the whole **Doors/Openings** command is refused, for internal walls too, and for types that cost nothing. The room count is kept in the file in the same way. The wall limit applies while the base is being drawn.

## Installing and running it today

The demo is an InstallShield installer: run `SETUP.EXE`, accept the pages (if "Exit Setup" appears, choose Resume) and finish. It installs to `C:\Fast Plans61`; the program is `fp61.exe`. It runs under Wine 11 on Linux with no extra components. A help window opens along with the program; close it.

The program folder holds:

- `dwgs\`: your drawings (`.DB0`).
- `libs\`: the library symbols.
- `cfg\`: many small `.cfg` files with your settings and last-used values.
- `fphelp.chm` and `FPWHLP.HLP`: the help. There is no printed manual.
- `readme.txt`, and `order.txt`, the order form.

## The screen

- **Menu bar:** File, Views, Zoom, Edit, Tools, Walls & Base, Design Rooms, Other, Customise, Libraries, Help.
- **Icon bar**, with the **cursor position box** in the middle. It shows the distance and angle of the cursor. Zero degrees is up and angles increase clockwise. On a plan it measures from the top left corner of the external walls, unless you set a datum.
- **Guide line** at the bottom: it says what the current command expects next. Read it all the time. The small box at its right end names the tool in use.
- **Title:** the drawing name with `.PLN` (ground floor plan), `.PL1` (first floor), `.PL2` (second floor) or `.LYT` (room layout). These are views, not separate files.

Toolbar icons from left to right, as their tooltips name them:

1. Undo Last Object (not external walls)
2. Set Datum Reference Point
3. Find Centre of Line
4. Find Centre of Rectangle
5. Erase/Delete
6. Display Mode
7. Show Overlays
8. Text
9. Draw Multilines
10. (the cursor position box)
11. Windows
12. Doors/Openings
13. Draw Internal Wall
14. New DESIGN Room
15. FINISH Design Rooms
16. Alter Finished Room
17. Max DESIGN Room Size
18. Mark External Walls on LAYOUT
19. Toggle Layout Grid

The three measuring aids have no menu entry:

- **Datum:** click a point; the position box then gives distances from it. Click the icon again to switch it off.
- **Centre of line:** first choose the tool you want to use, then the icon, then click both ends. The cursor goes to the middle, which is handy for centring a window in a wall.
- **Centre of rectangle:** click three corners clockwise. Handy for placing text.

## How input works

- **Enter places points.** Where accuracy matters, put the mouse on the spot and press Enter. A left click is used where a little wobble does not matter.
- **Arrow keys** do two jobs: while marking a point they nudge the cursor; after a start point is set, an arrow key draws in that direction and opens a box for the length.
- In dialog boxes, Enter presses the outlined button and Tab moves between fields. The first field is already selected, so just type over it.
- A warning bell means a number is out of range.
- With Num Lock off, type numbers on the main keys and use the keypad as arrows.
- After a dialog closes, move the mouse before pressing Enter so that the program takes the new position.
- Hold the left button and move to the edge of the screen to scroll.

All sizes are in millimetres in a metric drawing. In a feet and inches drawing, length boxes have separate fields for feet, inches and a fraction.

## A first plan, start to finish

This draws an 8000 x 5000 mm house with a window, a door and an inside wall.

1. **File > New.** Click OK on the DEMO notice. Type a name, up to 24 letters, without an extension. Choose "drawing external walls" and "metric dimensions", then OK.
2. In the "external wall" box pick **solid brick - 230 m.m** and press Enter.
3. In the "multi line drawing" box leave **BELOW main line** and press Enter. This puts the inner face below the first wall you draw, which is right if you start along the top and go clockwise. Do not choose ABOVE for this: the first wall is then recorded from right to left, the second wall starts from the wrong end of it, and the box doesn't close.
4. Put the mouse towards the top left of the screen and press **Enter**. This is the start of the outside face.
5. Press **Right arrow**, type `8000`, press Enter.
6. Press **Down arrow**, type `5000`, Enter.
7. Press **Left arrow**, type `8000`, Enter.
8. Press **Up arrow**. The box already holds the distance back to the start; press Enter.
9. A box "External Area" says "Area and Dimensions should be checked manually" and gives the building area. Click OK. The plan is now centred, with dimensions and the title "ground floor".
10. **Other > Windows.** Keep 1728 wide and 1152 high and press Enter. Put the dotted cursor between the two lines of the bottom wall and press Enter.
11. **Walls & Base > Draw Internal Wall.** Keep the thickness (110), choose which side the second line goes, and press Enter. Point at the inner line of the top wall and press Enter, press **Down arrow**, and press Enter in the "WALL TO" box to accept the distance to the opposite wall.
12. **Walls & Base > Doors/Openings.** Choose "hinged doors", width 870, 1 door, and press Enter. Pick a swing picture that suits the direction of the wall, then put the cursor between the two lines of the internal wall and press Enter.
13. **File > Exit.** An ordering notice appears; press Enter. Auto Save was on, so the drawing is already on disk. Reopen it with **File > Open**, choosing `name.DB0`.

## File menu

**New.** "title of drawing" (up to 24 letters, no extension); "start with..." **layout design rooms** or **drawing external walls**; "drawing measurements" **metric** or **feet & inches**. The box remembers your last choices. Using an existing name starts that drawing over.

**Open.** A Windows file box listing `.DB0` files. The ground floor is shown first; use Views for the others. A drawing whose layout was never turned into a plan opens in layout view.

**Save.** Greyed while Auto Save is on, or when nothing has changed.

**Save As.** Writes a copy under a new name. The message is that the original is still in use: you go on working on the old name. The help suggests it for keeping variations of a layout.

**Rotate/Mirror Drawings.** Turns the whole drawing 90, 180 or 270 degrees or mirrors it, optionally as a new file. Refused in the demo. The help advises using it only on finished drawings.

**Save as a bitmap .BMP.** Writes a picture into `dwgs\`, with the floor in the name. Refused in the demo.

**Auto Save (toggle on/off).** On at first. File > New creates the file at once and every change is written to it. You never need to save, but you cannot go back to an earlier state. Turn it off to work with File > Save.

**Print, Printer Setup.** Without a Windows printer you get: "Before you can perform printer-related tasks such as page setup or printing a document, you need to install a printer. Please install one and retry." With one, Print first lists the drawings, then shows the printer's setup box, then a "print plan views" box. There you give the **number of copies and the scale (n:1) for each of ground, first and second floor and site plan**; line weight light, medium or heavy; text small, medium or large; walls normal, cross hatched or solid; and may leave off external dimensions or the printed scale. At least one copy count must be changed from 0 or nothing prints. The copy number in the printer's own box is ignored. Usual scales are 100:1 (metric) or 96:1.

**Exit.** Shows the ordering notice, then closes.

## Views menu

**Display Mode.** Walls shown **normal**, **cross hatched** or **solid (for advertising)**, and "show all dimensions" on or off. Draw in normal mode.

**Show Overlays.** Tick ground, first and/or second floor to see them together; the highest one ticked is the floor you work on. "show dimensions on working floor" is a separate tick.

**Ground Floor, First Floor, Second Floor.** Switches floor. The first time you go to an upper floor you are asked "Will the outside dimensions be the same as the ground floor?" (or "first floor"). Yes: choose the wall type and the base is drawn for you. No: the floor below shows in the overlay colour and you draw the walls as on the ground floor. For a floor that exists you can view or redraw it. Draw floors in order, ground first.

**Site Plan.** The house scaled down, to move and turn on the block, with boundaries drawn with the line tools and manual dimensions. Refused in the demo.

**Room Layout.** Returns to the layout of a drawing started with "layout design rooms". For other drawings it says: "There was no layout view for this drawing, use FILE/NEW and select 'layout design rooms'".

**Floor Area.** A box with the TOTAL floor area and the ground, first and second floor areas in square metres (or feet), measured over the walls. Check the result yourself; with more than 8 wall faces on one side it may be erratic.

## Zoom menu

- **Zoom UP:** drag a box over the part to enlarge. Not in layout views.
- **Fit on Screen:** shows the whole drawing. Switching off external dimensions in Display Mode first gives a bigger picture.
- **Back to Normal:** the original size.
- **Shrink by Half.**

## External walls

### Wall types

Metric: custom wall; cavity brick 275 (4 lines); solid brick 230 (2 lines); brick veneer 240 (4 lines); 200, 150, 100 and 75 walling (2 lines).

Feet and inches: custom; cavity brick 11 inch (4 lines); solid brick 9 inches; brick veneer 9 1/2 inches (4 lines); 8, 6, 4 and 3 inch walling.

A **custom wall** asks for 2 or 4 lines, the total width (25 to 900 mm; 1 to 30 inches) and, for 4 lines, the space from the outside line to the second (0 to 800 mm; 0 to 25 inches) and from the second to the third, the cavity (0 to 700 mm; 0 to 20 inches). The offered values are 4 lines, width 270, spaces 110 and 50.

### Drawing the base

Draw the **outside face**, clockwise, and finish exactly on the start point; otherwise the program does not know you have finished. Do this before anything else on that floor. The guide line shows the distance still to go back to the start.

For **angled walls and bay windows**: move the cursor roughly to the far end of the angled wall and press **a**. The arrow keys now nudge the cursor; press Enter when the position box shows the angle and length you want. Press **a** again to return to typing lengths. If the last wall is angled, bring the cursor back until the guide line shows 0 and 0 and press Enter.

### Changing the base

**Split External Wall.** Point between the two lines of a wall where it should be divided and press Enter. The dimension line is redone to show both parts.

**Change External wall type.** Click a wall, choose the new type, OK. Only that wall changes. You can only make a wall thinner; to use it on part of a wall, split the wall first.

**DELETE External Wall.** Click a line of the wall. It goes at once, without a question; the dimensions stay. It is the only way to remove an external wall: Undo and Erase leave them alone.

**EXPAND / SHRINK Floorplan Base.** Choose the command and press the arrow key for the direction of the change. A line appears with the message "move cursor, press ENTER when line is at position to expand from": put it where the plan should be stretched or cut and press Enter. Type the distance in the "EXPAND BASE BY" box (or its shrink equivalent). Walls and dimensions are redone, and internal measurements are adjusted to suit. Check windows and doors near the stretched part afterwards: a window can be left with a stray line.

## Internal walls

**Draw Internal Wall.** The box asks the width (110 offered) and on which side of your line the second one goes: LEFT, RIGHT, ABOVE or BELOW. Put the cursor on the start, preferably the inner line of an existing wall, and press Enter. Press an arrow key; the box offers the distance to the next wall that way. Accept or change it.

 After a length, another arrow key carries on from the end. The command ends when the wall meets another wall; to end a wall that stops in mid air press **+**. For an angled partition press Enter on both end points.

**EXTEND / SHORTEN Internal Wall.** Lengthens or shortens a wall and tidies the corners of walls that join it. Follow the guide line.

## Doors and wall openings

**Walls & Base > Doors/Openings** (also **Other > Doors, Wall Openings**). The box asks "width of each door (or of a wall opening)" (870 offered), "number of doors" and the type. It remembers the last type and number.

| Type | Doors | What follows |
|---|---|---|
| hinged doors | 1-2 | a box of eight swing pictures, then point and Enter |
| entry frame with hinged door(s) | 1-2 | point and Enter; total frame width, door(s) left, right or central in the frame |
| sliding door(s) with side frame(s) | 1-2 | as for the entry frame |
| sliding door(s) that can slide into the wall | 1-2 | tick "check ONLY if door slides INTO wall" if wanted |
| wardrobe type passing sliders | 2, 4, 6, 8 or 10 | opening width |
| folding doors | up to 10 | hand: open from left, right or centre |
| garage door | 1 | point and Enter |
| wall opening | - | point and Enter |

Doors go in external and internal walls. Every type except the hinged door and the plain opening works in **two steps**: first press Enter with the round cursor on the wall, then the guide line asks "press enter when cursor is nearer the face wall line". Move towards the wall face the door belongs to and press Enter again. Dialog boxes for frame or hand follow. If you stop after the first step you may be left with just an opening.

For a hinged door the swing picture must suit the direction of the wall. If it does not, you get "No wall marked". The same message comes if the cursor was not on a wall.

If the opening width is larger than the doors can cover (for example one wardrobe slider) you get "You cannot have an opening bigger than the sum of the door widths - reselect door icon".

The starting width, opening angle and door thickness are set under **Customise > Default Doors**.

## Windows

**Other > Windows.** Window width and height (1728 x 1152 offered), text size 7 or 9 pt, "show sizes on plan" and "show cill on plan". Then put the dotted cursor between the lines of an external wall and press Enter ("press enter when cursor is between wall lines"). With sizes shown, the label reads like "1728 w x 1152 h". The height is only used for the label.

## Stairs

**Other > Stairs.** First show the floor where the foot of the stairs is. There must be a floor above, or you get "You only have one floor".

| Field | Offered | Range |
|---|---|---|
| width of stairs | 900 | 800-2000 mm |
| stairwell length (straight flights, if less than full run) | 2000 | 600-7500 mm |
| storey height | 2550 | 2000-5000 mm |

Choose **halfway return landing** or **straight flight**, and whether the TOP tread is at the top, right, bottom or left of the screen. Then position the stairs and press Enter. They are drawn on both floors. In feet and inches the ranges are: width 32-240 inches, stairwell 2-25 feet, storey 7-15 feet.

## Design rooms

A design room is a loose rectangle with a name and two sizes. Move rooms until the layout is right, then turn them into walls. There are two ways to use them.

### New DESIGN Room

The first time on a floor you are asked for the internal wall thickness, used for all rooms on that floor. The "new design room" box holds:

- room name, up to 15 characters ("room" offered);
- horizontal and vertical size (3000 x 3000; 10' x 10' in feet);
- colour: none, wet area, bedroom or other rooms;
- dimensions on the plan: none, both with arrows, horizontal only or vertical only.

The room appears in the bottom left corner. Drag it with the mouse:

- **Left button, held away from the room's text:** on release the room aligns itself with any wall or room within the merging distance, leaving one wall thickness between them.
- **Left button on the text:** moves without aligning.
- **Right button:** aligns with the boundary rectangle around all rooms.

Once two rooms are placed in a layout, a grid appears and the guide line shows the overall width, length and internal area.

Name a room `SPACE` to use it as a spacer, for passages: it is left empty in the plan.

### Layout first: "layout design rooms"

1. File > New, choose "layout design rooms". Give the wall thickness and the first room.
2. Add more with the New DESIGN Room icon and drag them together.
3. Click **Mark External Walls on LAYOUT** and choose the external wall type. Colours go away and large cross-hairs appear.
4. This time you mark the **inside** face. Press Enter on each inside corner of the house, going clockwise, and press Enter on the first point again. Use the arrow keys to get each point exact; a square corner shows 0 for one distance.
5. The program draws the plan, centres it, adds dimensions and reports "Total Building Area this floor".

**Views > Room Layout** brings the layout back. Marking the walls again **overwrites the earlier plan view**, including anything you added to it.

### Rooms inside a plan

On a plan that already has external walls, add design rooms, drag them into place and choose **FINISH Design Rooms**. They become fixed rooms with double-line walls and dimensions. FINISH is not used in layout view.

### The other room commands

| Command | How |
|---|---|
| Max DESIGN Room Size | Click in an empty part of the plan. The new room box opens with the largest size that fits there (wall thickness already taken off); OK makes the room. Outside the walls: "NO SELECTION / the click was probably outside the external walls". |
| Delete Room | Click a design room. |
| Expand Room, Shrink Room | Click the room, press the arrow key for the side to move, type the distance in the "ADJUST ROOM" box. |
| Move Room | Left-click the room, press an arrow key, type the distance. Or right-click the room and nudge it with the arrows. |
| Rotate Room | Click the room: it turns 90 degrees. A square room looks the same. |
| FINISH Design Rooms | Draws the design rooms as walls. |
| ALTER Finished Room (also in Edit) | Click a finished or fixed room: it becomes a design room again. Change it, then FINISH. |
| Toggle Layout Grid | Layout view only. On a plan: "You must be in a LAYOUT VIEW to use this function". |
| Mark External Walls on LAYOUT | See above. |

Clicking where there is no design room gives "no room selected". In the demo, every room you create counts towards the 4, even if deleted.

Before using ALTER, finish all other design rooms; only one room can be altered at a time; delete doors on its walls first and redraw them afterwards. A neighbouring room may need the same treatment to redraw the shared wall. With no fixed rooms you get "There are no fixed rooms".

## New Room (fixed)

**Other > New Room (fixed)** draws a finished room in one go. Click near the corner the room should grow from. The box offers the largest width and height available there; keep them or type your own, give a name of up to 15 characters and choose which dimensions show. Do not click in line with a doorway. Near angled walls it works badly: click next to a horizontal or vertical wall.

## Manual dimensions

**Other > Manual Dimension.** Press Enter on the first point, then on the second. A "measurement" box shows the distance; accept it or type another number (words typed here came out as 0; to show words, use Change text/number afterwards). Dimensions are horizontal or vertical only, and the first point also sets how far the dimension line stands off.

## Tools menu

Lines, curves and text drawn with these are plain objects, not walls.

- **Line.** Three ways: Enter on the start, arrow key, type the length (another arrow continues from the end); or drag with the left button; or Enter on both ends.
- **Line + Text.** Draw a line, then type up to 20 characters and choose LEFT/ABOVE or RIGHT/BELOW. It uses the dimension text size.
- **Arc.** Press Enter on both ends, which must be exactly level or exactly upright, then type the "ARC HEIGHT". A minus puts the arc below (level ends) or to the right (upright ends).
- **Circle.** Drag from the centre, or press Enter on the centre and type the radius in the "RADIUS" box.
- **Ellipse.** Hold the left button at one end and drag.
- **Draw Multilines.** Type the number of lines over the words "Number of Lines". Draw the first line (Enter, arrow key, length), then put the cursor where the last line should be and press Enter. The others are spaced evenly between. 50 and 99 lines work; with 200 typed only 2 were drawn.
- **Rectangle.** Enter on a corner, then an arrow key and length for one side, and again for the other.
- **RoundRect.** First a "RADIUS" box asks the corner radius in millimetres; then draw it as a Rectangle.
- **Text.** In "text details" choose whether the cursor is the centre of the text or its left end, and horizontal or vertical; the box shows the current font (Arial, weight 700, 12 point at first). Click the point, type (up to 79 characters: at the limit of 80 the program damages the text, and after reopening its start is lost and stray boxes appear), press Enter. Enter on an empty box writes the word "text". Italic chosen in the font box is not saved. With text to the right of the cursor, Enter starts a new line below and Enter twice ends.
- **Change text/number.** As in the Edit menu.
- **Change Colour.** Colour for objects drawn from now on.
- **Tool Line Style.** Solid thin, solid thick, dashed thin, dotted thin or dot dash thin. Some tools draw only solid at thickness 2: a rectangle stays solid with dashed chosen. Thick lines can look thin on screen.
- **Textsize.** A Windows font box: font, weight and point size. 6 to 12 points are usual on plans. Some fonts stretch when vertical or rotated.

## Edit menu

These work on drawn objects, not external walls. A selecting box must **completely** enclose an item. Do not start the box inside a design room, or you will drag the room instead.

- **Copy.** Drag a box round the items.
- **Paste.** The copy appears towards the bottom left. Click a reference point on it, click where that point should go (arrow keys fine tune), press Enter.
- **Move or Rotate.** Drag a box, click a reference point. Then left-click the new place to move, or right-click to rotate: a "ROTATE" box asks degrees clockwise (90 offered), and + and - then fine tune. Press Enter to lock. Rectangles and rounded rectangles refuse other angles: "RECT and RNDRECT objects only rotate in 90, 180 and 270 degree increments".
- **Change text/number.** Click the middle (or try the start) of a text or dimension and type the new wording, up to 24 characters. A dimension can be replaced by a word; it is then only text and no longer tells the measurement.
- **Alter Finished Room.** See Design rooms.
- **Erase/Delete.** Drag right over the items. "WALLS will not be deleted with this function", says the guide line, meaning external walls.

The **Undo** icon removes the last object drawn, one at a time, but not external walls.

## Libraries

Symbols supplied:

| Menu entry | Symbols |
|---|---|
| Electrical | computer, hotplate |
| Furniture | dining table, double bed, round table, single bed |
| Plumbing | kitch sink and disposer, kitchen sink, laundry tub, shower tray, standard bath, vanity bowl, wc |
| Miscellaneous | floor tile corner |

To place one: choose the menu entry and **click a name** in the "library files" box; the symbol is previewed at the bottom left of the screen. Press OK (or double-click the name). Click a reference point on the symbol, click where it goes, and press Enter. You are in Move or Rotate, so it can be turned first. If you press Enter without clicking a name, nothing is placed.

**ADD to a library**: draw the item with the Tools on a plan, choose the command, drag a box completely around it, give it a name of up to 24 characters and pick Plumbing, Electrical, Furniture or Miscellaneous.

## Customise menu

These set the values the program starts with.

| Command | Settings |
|---|---|
| Floor Plan Titles | The titles under the ground, first, second floor and site plans, up to 24 characters, in any language |
| Default Layout Grid | Grid spacing in millimetres (1000), then grid colour |
| DESIGN Room Merge | Distance within which rooms snap together, in millimetres (1000). Too large and rooms align to the wrong wall |
| DESIGN Room Colours | Wet area, bedroom and other rooms colour, one after another |
| Default Colours | Background, drawing and overlay colours, one after another |
| Default Dimensions | How far dimension lines stand from walls (internal, external, overall), text horizontal or parallel to walls, 9 or 10 point for dimensions, room sizes and room names |
| Default Doors | Single door width (820 mm, 30 inches), opening angle 30, 60 or 90, door thickness 1 (thin) or 2 |
| Default Font | Windows font box |
| Calibrate Printer | Print a horizontal line 15000 mm (or 52 feet) long at 100:1 (or 96:1), measure it, and type what it measured |

The colour commands show a message naming the colour before each Windows colour box.

## Help menu

Introduction, Contents, Search for, Context help, Examples, Hints,reminders, How to....., Quick start, About. **F1** opens help on the command in use. The Examples topic is a set of three worked tutorials.

## The file format

One `.DB0` file in `dwgs\` holds the whole drawing, all floors. There is no export in the demo (bitmap export is refused) and no import. It is plain text with CR LF line ends, and coordinates in millimetres (metric drawings) or in 1/24 inch (feet and inches drawings) from the centre of the plan, x to the right and y **up**.

The first line is six integers: number of records, rooms created so far, windows and doors counted so far, a 2, the units (1 metric, 0 feet and inches, 2 in a library symbol) and the last id number given out. Library symbols (`libs\`) use the same text format. Each record is a line with its type number followed by one or more lines that start with the same number, then the floor (50 ground, 51 first, 52 second, 53 site) and the data. A record with floor 0 draws nothing but is included in the count.

| Type | Record |
|---|---|
| 1 | line |
| 3 | arc |
| 5, 6, 7, 8 | ellipse, circle, rectangle, rounded rectangle (bounding box) |
| 4, 24 | text centred on the click, text starting at the click |
| 35, 36, 34 | label, room name, wall dimension text |
| 37 | floor title |
| 1000 | external wall |
| 1500 | internal or finished-room wall |
| 100, 11 | cut in a wall; door leaf or window |
| 25000, 26100 | arrow heads and dimension arrows |
| 29000, 29500 | design room, finished room |
| 32000-32003 | settings for each floor |

## Traps

- **Auto Save overwrites as you go.** Use Save As before trying something, and remember that you stay in the old name.
- **File > New with an existing name replaces that drawing.**
- Finish the external walls exactly on the start point before doing anything else.
- The demo's allowance of windows, doors and rooms is not given back by deleting.
- Most door types need two Enters on the wall.
- Deleting an external wall asks no question, and Undo does not bring it back.
- Marking the walls of a layout again replaces the plan view.
- Changed dimension text no longer follows the drawing.
