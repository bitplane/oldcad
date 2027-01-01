# Using Free_Dee (Atari ST, 1989): Matthew Carey's 3D wire-frame drawing program

[![A winding stair for a choir loft, from the side](pictures/free-dee-atari.png)](https://youtu.be/HfGtz-zzwpw)

Free_Dee draws three-dimensional wire-frame models: straight lines between points in space. You draw on one flat plane at a time (from above, from the front or from the side), move to another depth or height, and draw on. A perspective view shows the result. It was written by Matthew Carey (Space Studios, Norfolk House, Deptford, London SE8). Its About box grants anybody a free licence to copy and use it; it may be given away but not sold for profit.

There's a [film of drawing a winding stair for a choir loft](https://youtu.be/HfGtz-zzwpw) in it.

## Running it

The program is `FREEDEE.PRG`. Keep `FREEDEE.RSC` and the `.HLP` files in the same folder. It is a GEM program for high resolution (monochrome); its own message says it "doesn't work well in low resolution as the menus get messed up".

To run it today, use the Hatari emulator with a monochrome monitor. The free EmuTOS 1.4 system works as the ROM. Put the files in a folder and give it to Hatari as a hard disk:

    hatari --machine st --memsize 4 --monitor mono --tos etos512us.img --harddrive FOLDER --auto 'C:\FREEDEE.PRG'

No key, password or installation is needed.

## The screen

The menu bar has the Atari fan symbol as desk menu (**About FREE_DEE**), then **File, View, Move, Draw, DefBlock, MovBlock, Cursor, Varia, Help**. Menus drop as soon as the pointer touches their title. The window is called "3D Drawing program". The line under its title names the view, or shows a message or the next step of a command. The small dashed cross is the **key cursor**, which you move with the keyboard. It is not the mouse pointer.

Keys are shown in the menus in square brackets. All commands below can be given from the keyboard.

## Coordinates and views

Every point has three coordinates, as named in the Cursor position box:

- **X** runs from left to right.
- **Y** is height, upwards.
- **Z** is depth: small values are at the front, large values at the back.

A new session starts with the key cursor and the rotation centre at X 180, Y 112, Z 112. At the starting zoom one unit is a little under two screen pixels.

| View | Key | Across | Up the screen | Left/Right arrows change | Up/Down arrows change | Not shown |
|---|---|---|---|---|---|---|
| Plan (from above), the start view | P | X | Z | X | Z | Y (height) |
| Frontal Elevation | E | X | Y | X | Y | Z (depth) |
| Lateral Elevation (from the right) | L | Z (front on the left) | Y | Z | Y | X |

**What you draw goes into the plane where the key cursor is.** In Plan you draw at the cursor's height; in Elevation at its depth. To draw on another plane, switch view, move the cursor, and switch back.

**Perspective (V)** is an on/off switch that shows the current view in perspective, so that far things are smaller. You cannot draw while it is on (from the program's help). The status line then reads, for example, "Perspective Elevation".

## Your first model: a wire-frame cube

1. Press **E** for the front view.
2. Press **G**. In the Cursor position box press **Esc** to empty a field, type a number, and press **Tab** for the next field. Enter X **120**, Y **60**, Z **40** and click **Set**.
3. Press **@**. Set **Cursor jump** to **20** and click **OK**.
4. Press **Clr Home** to start a point here without drawing.
5. Press **Right** four times, then **Insert**. Press **Up** four times, **Insert**. **Left** four times, **Insert**. **Down** four times, **Insert**. That is the front face.
6. Press **P** (from above). Press **f10**, then **Up** four times, then **f10**, then **f10** again. A copy of the face now stands 80 units further back, and the cursor is at its lower left corner.
7. Join the corners. Lower left: **Down** ×4, **Clr Home**, **Up** ×4, **Insert**.
8. Lower right: **Right** ×4, **Clr Home**, **Down** ×4, **Insert**.
9. Upper right: press **E**, **Up** ×4, press **P**, **Clr Home**, **Up** ×4, **Insert**.
10. Upper left: **Left** ×4, **Clr Home**, **Down** ×4, **Insert**.
11. Press **E** and then **V** to see the cube in perspective. Press **V** again to go back.
12. Press **S**, type `CUBE.ASC` (**with the extension**) and press **Return**.
13. Quit with **Control+C** and click **OK**. After restarting, press **N** and choose `CUBE.ASC`.

## Placing the key cursor

- **Arrow keys** move it one *cursor jump* (4 units at the start). The **Cursor** menu has Cursor Up, Down, Left and Right.
- **Cursor Position... (G)** shows and edits it. **Set** applies your numbers. **Continue** (the default, so **Return**) closes the box without applying them. Each field takes up to four digits before the decimal point and eight after. **For a number with a fraction type all four places before the point** (`0050.5`, not `50.5`): typing `50.5` gave 5000.5. Whole numbers can be typed as they are. Each has **+** and **-** boxes for the sign. **The sign box keeps the sign of the old value**: if the cursor was at X -20 and you type 180, you get -180 unless you click **+**.
- **Find Nearest Point (f1)** jumps to the nearest point of the model ("Point found").
- **Centre Cursor (f9)** jumps to the rotation centre.

## Drawing

The model is one list of points in the order you made them. Each point is either joined to the one before by a line, or starts afresh.

| Draw menu | Key | What it does |
|---|---|---|
| Visible Line to Cursor | Insert | draws a line from the last point to the key cursor |
| Invisible Line to Cursor | Clr Home | adds a point at the cursor without drawing |
| Full circle | O | draws a circle round the key cursor, starting at the last point |
| One arc sector | A | draws one straight piece of such a circle |

**Circles and arcs.** Put a point where the circle should start (Clr Home), move the key cursor to the centre, and press **O**. The radius is the distance between them. The circle lies in the plane of the current view, so keep the start point in that plane. It is made of straight lines, each spanning the *arc sector angle*: 4° gives 90 lines, 30° gives a twelve-sided figure. If the angle does not divide 360 the number of lines is rounded up and the circle runs past its start (7° gives 52 lines, ending at 364°; 100° gives 4, ending at 400°). If the start point is not in the key cursor's plane, the new points are in the cursor's plane all the same, and the first line slopes from the start to them. Press **A** repeatedly for part of a circle. A positive angle runs clockwise as you look at the view.

## Drawing with the mouse

These three items at the bottom of the **Cursor** menu are on/off switches. Choose an item again to switch it off.

- **Draw with Mouse**: the pointer becomes a cross. Click to draw a line from the last point. **Shift+click** puts a point there without drawing. The point takes its hidden coordinate from the key cursor.
- **Elastic Band Mouse**: hold the **left** button where the line starts and move; a line follows the pointer. Click the **right** button to mark a point and carry on. Release the left button to mark the last point.
- **Zoom with Mouse**: the pointer becomes a hand. Drag a box over the area to enlarge it. **Shift**+drag zooms out.

The window's scroll bars and arrows move about an enlarged drawing. After zooming or resizing there may be large blank areas and the model can be hard to find: **Varia > Reset Sliders (f2)** trims them.

## The centre, and changing the whole model (Move menu)

Rotation, reflection and expansion work about the **centre**.

| Item | Key | What it does |
|---|---|---|
| Define Centre (cursor pos) | C | makes the key cursor's position the centre |
| Centre position... | Alt+C | shows and edits the centre (same kind of box as the cursor's) |
| Yaw | Y | turns about the upright axis, clockwise as seen in Plan |
| Roll | R | turns in the front plane, clockwise as seen in Elevation |
| Pitch | T | turns in the side plane, clockwise as seen in Lateral Elevation |
| Reflect thro Plan | f5 | swaps front and back |
| Reflect thro Elevation | f4 | turns upside down |
| Reflect thro Lat Elevation | f3 | swaps left and right |
| Move the model | M | see below |
| Expand the model | X | multiplies every distance from the centre by the expansion factor |

Each turn is by the *rotation angle*. A negative angle turns the other way. **The expansion factor starts at 0.9, so X makes the model smaller** until you change it.

**To move the model:** press **M** (the status line says "MOVE MODEL: Move cursor to the next position and press [M]"), move the key cursor, and press **M** again. The model moves by as much as the cursor did.

## Copying the model

**Draw > Copy the Model (f10)** takes three presses:

1. **f10** notes where the cursor is.
2. Move the cursor by the offset you want and press **f10**. The message is "COPY MODEL: Now manipulate model then press [f10]".
3. You may now turn, reflect or expand the model. The third **f10** adds the stored copy, as it was, displaced by the offset.

For a plain copy press the second and third f10 one after the other.

**Zap the Model (Z)** erases everything after asking "Zap this drawing". The default button is **CANCEL**. There is no undo command.

## Blocks

A block is an unbroken run of the point list. Its lines are drawn dotted. The other DefBlock and MovBlock items are greyed until there is a block.

**DefBlock menu**

| Item | Key | What it does |
|---|---|---|
| Begin block | f6 | starts the block at the point nearest the key cursor; it runs to the end unless you end it |
| End block | Shift+f6 | ends the block at the point nearest the cursor |
| Unmark block | f7 | forgets the block; the model is unchanged |
| Delete block | f8 | removes the block's lines |
| Grow block down | 1 | moves the block's start one line earlier |
| Shrink block up | 2 | moves the start one line later |
| Grow block up | 3 | moves the end one line later |
| Shrink block down | 4 | moves the end one line earlier |

**MovBlock menu** works on the block alone, like the Move and Draw commands:

| Item | Key |
|---|---|
| Move block (press, move cursor, press) | Alt+M |
| Copy block (three presses, as for the model) | Shift+f10 |
| Yaw, Roll, Pitch block | Alt+Y, Alt+R, Alt+T |
| Reflect block through plan / elevation / lateral elevation | Shift+f5 / Shift+f4 / Shift+f3 |
| Expand block | Alt+X |

The menu prints Shift+f4 beside both of the last two reflections; the left-right one is **Shift+f3**.

When a block is turned, reflected, expanded or moved, **it comes away from the rest**: the block gets points of its own, and the lines outside the block stay where they were, ending on copies of its old end points (a block in the middle of the model adds two points). No line joins the two any more.

**The block reflections are the other way round from the model's:** Shift+f5 turns the block upside down, and Shift+f4 swaps its front and back. A copied block is added at the end of the point list.

## Variables, paper and the Varia menu

**Set variables... (@)** opens "Set the values of these variables":

| Variable | At start | Used by |
|---|---|---|
| Cursor jump | 4 | arrow keys |
| Angle of Rotation (with +/-) | 4 | Yaw, Roll, Pitch |
| Angle of Arc Sector (with +/-) | 4 | circle and arc |
| Expansion factor | 0.9 | Expand |

Click **OK** to keep your values. The keys below change a value by one at a time and report it in the status line. **The menu's labels for the rotation and arc keys are the wrong way round**; this is what the keys do:

| Key | Effect | Menu label beside that key |
|---|---|---|
| ' | cursor jump +1 | Bigger Cursor jump |
| ; | cursor jump -1 | Lesser Cursor jump |
| . | rotation angle +1 | Increase Arc |
| , | rotation angle -1 | Decrease Arc |
| ] | arc sector angle +1 | Increase Rotation |
| [ | arc sector angle -1 | Decrease Rotation |

**Set Paper Size... (J)**: "Enter the dimensions of the paper". Height (295 mm at start), Width (210 mm), **Normal** or **Sideways**, OK or Cancel. The dialog says the printed width is limited by the printer and its driver, and the height can be as long as the paper allows.

**Window to Paper (W)** gives the window the shape of the paper, as a preview of the printout. Click the box at the top right of the window to make it full size again.

## Command lists (repeating keystrokes)

**Draw > Command list... (I)** records keyboard commands and replays them. It offers **BUILD**, **LOAD** and **Cancel**.

**Build:** click BUILD (or press Return), give your commands from the keyboard (they act as you type), and press **I** again. "How many times do you wish to repeat the Command list you have made?" Enter a number of up to three digits and click OK. The repeats are **in addition** to what you did while recording: with 2, a recorded step appears three times in all. Hold **Alternate** to abort. The box also has a **Hide mouse** button. At the end "Command list finished" offers **OK** or **Save list**. Type a name ending in `.CML`.

**Load:** choose a `.CML` file. The repeat box comes up filled in from the file; the list is then run that many times. A list saved after asking for 2 repeats offers 3, so that loading it gives the same result as building it did.

A staircase: in Plan press Clr Home, then **I**, BUILD, Right ×5, Insert, Up ×5, Insert, **I**, and ask for 2 repeats.

Do not type or click until the list has finished: a long one takes a while. The program comes with `upanddn.cml`, which offers 13 repeats and draws a long zig-zag.

## Files

| File menu | Key | |
|---|---|---|
| Load | N | replaces the drawing with a file |
| Save | S | |
| Append | + | adds a file's points to the drawing ("Select insert file") |
| Editable files | B | ticked: `.ASC` text files; not ticked: `.DEE` binary files |
| Print | H | needs GDOS |
| Metafile | D | needs GDOS |
| Quit | Control+C | asks "Exit this program"; the default is CANCEL |

The window's close box does the same as Quit. **Type the extension yourself** in the file selector; the program adds none. Set **Editable files** before loading or saving, since it decides which kind of file is read and written. It is ticked when the program starts. The cursor jump, angles and expansion factor are not saved either: each session starts with the values above. Load and Quit do not offer to save your work first. If a file cannot be opened you see "\*\*\*cannot open load file\*\*\*".

### .ASC (text)

One point per line, four numbers separated by spaces, lines ending CR LF:

    X  Z  Y  flag

**The second number is the depth Z and the third is the height Y**, not the order of the Cursor position box. Flag 0 starts a new point without a line; 1 (or any other number but 0, which is kept when you save again) draws a line from the previous point. Numbers such as `1.5e2` are read, but **do not write a `+` in front of a number**: reading stops there and the rest of the file is lost. You can write models in a text editor. The supplied `eg.asc` describes a cube and explains the format in words after the numbers. A front face 80 wide and 80 high:

    120 40 60 0
    200 40 60 1
    200 40 140 1
    120 40 140 1
    120 40 60 1

### .DEE (binary)

No header. Each point is 26 bytes: three 8-byte IEEE floating-point numbers, high byte first, in the same order as above (X, depth, height), then a 2-byte signed flag (0 or 1 as the program writes it). The help calls this form more accurate and quicker to load.

### .CML (command list)

Binary 2-byte words: first the repeat count, then one GEM key code per keystroke (scan code in the high byte, character in the low byte), up to the closing I, and then one spare word of no meaning.

## Printing and GEM metafiles (from the program's texts)

Print and Metafile are greyed unless **GDOS** is loaded when the computer starts. The program runs fully without it otherwise. The `read.me` and help say:

- `ASSIGN.SYS` must give the number **21** to the printer driver and **31** to the metafile driver. The supplied `ASSIGN.SYS` shows a possible setup. It names `screen.sys`, `printer.sys` and `meta.sys` in `A:\gemsys`; the drivers are not part of the program.
- Setups from Easydraw 2, Timeworks DTP, Fontz and MS Write are named as working. The author had found metafile drivers only on the MS Write and Easydraw disks.
- **Print** prints the contents of the drawing window at the paper size set with J.
- **Metafile** offers a **Large** "very editable" file in which each line is a separate object, or a **Small** one for desktop publishing programs.
- At least 70K is left free for drivers. If a driver will not load, mark it resident (`21r`) in `ASSIGN.SYS` and restart.

The supplied `bed.gem` is an example of the output, and `bed.asc` a larger example model.

Metafile works when `GDOS1_1.PRG` is in `C:\AUTO`, `ASSIGN.SYS` in the root of C: has a `path =` line naming the folder of the drivers and a line `31 meta.sys`, and `META.SYS` is in that folder. Press **D**, type a name ending in `.GEM`, then choose **Large** or **Small**. The file holds the window as flat lines in the current view (a perspective view too): Large has a separate object for each line, Small joins connected lines. The driver also leaves a small `GEMFILE.GEM` behind. The copy of `META.SYS` supplied with BeckerCAD ST wrote nothing until the stray `/0` after the text `GEMFILE.GEM` inside it (two bytes, at 0x14C9 in that copy) was replaced by zero bytes.

## Help

The **Help** menu has General, File, View, Move, Draw, Command list, Def Block, Move Block, Cursor, Variables, Paper and Sliders. Each shows one page; click **Continue**. The pages are the `.HLP` text files beside the program.

## Traps

- Type `.ASC` or `.DEE` when saving.
- In a text file the columns are X, depth, height.
- The sign boxes in the position dialogs keep the old sign.
- The default expansion factor shrinks.
- The rotation and arc keys do not match their menu labels.
- A transformed block is detached from its neighbours.
- There is no undo. Save before block or whole-model changes.
- Saving onto an existing name replaces the file without asking.
- An empty model saves as a file of no bytes. **Loading an empty `.DEE` file crashes the program** (an empty `.ASC` file loads as an empty drawing).
