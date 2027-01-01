# Using LayOut 4.0 (DOS area planning and inventory, 1993)

[![The plan of a farm shop](pictures/layout-dos.png)](https://youtu.be/qeUZEzKBDf8)

LayOut draws plans of any space whose measurements you know (rooms, floor plans, plots of land, quilts, printed pages, circuit boards) and keeps an inventory of what is in them. Everything is a rectangle: the area with its walls, doors and windows, and up to 26 named **content blocks** on each sheet. It was written by Martin L. Waldman of San Antonio, Texas, and distributed as shareware by Software Co-op of Indianapolis. Its copyright line reads 1991, 1992, 1993.

There's a [film of drawing a farm shop plan and inventory](https://youtu.be/qeUZEzKBDf8) in it.

This guide covers version 4.0 and says at the end how [3.0 differs](#version-30).

## Contents

- [Starting it](#starting-it)
- [The screen and the keys](#the-screen-and-the-keys)
- [A worked example](#a-worked-example-a-small-study)
- [Files and sheets](#files-and-sheets)
- [Function Menu](#function-menu)
- [Framework of Sheet](#framework-of-sheet-f)
- [Contents of Area](#contents-of-area-c)
- [Drawing the sheet](#drawing-the-sheet-d)
- [Placing blocks with the mouse](#placing-blocks-with-the-mouse-m)
- [Titles, printer, video and inventory columns](#titlesprintervideo-t)
- [Printing](#printing)
- [The .CSV file](#make-a-csv-file-m)
- [Traps](#traps)
- [Version 3.0](#version-30)

## Starting it

The program is one file, `LAYOUT.COM`. Version 4.0 comes with three sample plans (`CA01SAMP.LY4` to `CA03SAMP.LY4`), a manual and a licence. It needs DOS 2 or later, 256 KB and a colour display.

It runs in DOSBox-X. Put the files in a folder, mount it, and start the program from the folder that holds your plans:

    mount c /path/to/layout
    c:
    layout

`layout /b` makes it beep whenever it wants input.

The program reads and writes plan files in the **current** DOS folder, so keep one folder for each set of plans.

## The screen and the keys

Menus are text screens. The two lines at the top (the *banner*) show the version, the plan title, time and date, and the sheet number, sheet name and area size. The bottom two lines (the *dialog box*) say which keys are accepted. Error messages appear there on a red ground, such as **Key pressed not valid** and **Number entered not valid**.

- **"Press"** a letter or number: one key, no Return.
- **Numbers**: type them and press Return. Return alone keeps the old value. Entering 0 stores zero, which shows as blank. **Sizes are whole numbers, and you must not type a decimal point**: it is not refused, but the result is wrong (`3.5` is stored as 305, `12.5` as 1205).
- **"Edit"** fields (names, titles, units, text items) are edited in place and **typing overwrites**. If the new text is shorter than the old, the tail of the old text stays: press Del until it has gone, or type spaces over it. Ins inserts a space, Del deletes at the cursor, Backspace deletes to the left, the arrows, Home and End move. Return keeps the change, Esc abandons it.
- **Esc** backs out of a prompt, and Return usually leaves a menu.

After an error message, wait for it before typing on, or keys can be lost.

## A worked example: a small study

This makes a room 144 × 120 inches with a door, a window and three pieces of furniture, with their cost.

1. Start `layout`. In a folder with no plans yet it makes a new one and goes straight to **Select starting Sheet**. (If a list of plans appears, type `+` and Return, then Return again to copy none.) Type `1` and Return. You are at the Function Menu.
2. Press `T`, then `T` again, and type `Study Plan` over the title, followed by enough spaces to cover the old text. Return. Press `S`, type `Study` and spaces, Return.
3. Still on that screen press `1`: size `12` Return, `C` for character, type `Make`, Return. Press `2`: size `10` Return, `N` for number, type `Cost`, Return. Press Esc.
4. Press `F`. Press `H`, type `144`, Return. Press `V`, type `120`, Return.
5. Press `D`, `1`, `B` (bottom wall), then `20` Return (distance from the left corner) and `32` Return (width of the door). Press `W`, `1`, `T` (top wall), `48` Return, `48` Return. Press Return to leave the Framework menu.
6. Press `C`, then `A`. Press `N`, type `Desk`, Return. Press `S`, `60` Return, `30` Return. Press `P`, `6` Return, `6` Return. Press `1`, type `Oak`, Return. Press `2`, type `120`, Return. Press Return to close the block.
7. Press `B`: `N` name `Chair`; `S` `20`, `20`; `P` `80`, `50`; `R` then `2` Return for 45 degrees. Return.
8. Press `C` (block C): `N` name `Bookcase`; `S` `36`, `12`; `P` `100`, `100`. Press `2`, `45`, Return. Return to close the block, and Return again to leave the Contents menu.
9. Press `D`. The room appears with the letters A, B and C in the blocks. Press Esc.
10. Press `M` and Return to write the inventory as a `.CSV` file.
11. Press Esc, then `Y`. The plan is written to disk as you leave.
12. Start `layout` again. **Study Plan** is in the list. Type its number and Return, `1` Return, then `D`.

## Files and sheets

A **file** is one plan, with a title. It holds 1 to 26 **sheets**, each a separate drawing. A folder can hold up to 30 plan files.

**There is no Save command.** Changes are written when you leave the program (Esc, Y) or choose another file. Leave properly, without just closing the emulator.

**A deletion on its own is not saved.** Clearing a block, a door or a window does not mark the plan as changed. If you clear something and then leave without changing anything else, it is back the next time. Make one more change before leaving, for example type a size or the index interval again with the same value.

**Layout File selection** (at the start, or `L`) lists the titles of the plans in the folder.

- A number and Return opens that plan.
- In a folder with no plan files there is no list: a new plan is made at once.
- `+` makes a new one. It then asks **To copy a current file, enter it's number or Return**: Return gives an empty plan titled *New File - no title entered*, a number gives a copy titled *COPY of* that plan.
- Return alone goes back with the current file. At the first screen, Return without a number ends the program.

You don't choose file names. The program makes one from the date and time, such as `EL292105.LY4` for a file begun on 29 December at 21:05 (the second letter stands for the month, then day, hour and minute). To delete or rename a plan file, use DOS.

**Sheet selection** (after a file is chosen, or `S`) works the same way. A number opens a sheet. `+` adds one, and asks **To copy a sheet, enter it's number or Return**. A blank sheet is called *New sheet added*; a copy of sheet 1 is called *COPY of Sheet # 1*. There is no command to delete or reorder sheets.

A new sheet starts with units *inches*, Full size, tick marks every 12, Walls, and a size of 0 × 0. A new file has six character columns of 11, dot-matrix printer and 640 × 200 video.

## Function Menu

| Key | Menu item |
|---|---|
| S | Sheet selection |
| F | Framework of Sheet |
| C | Contents of Area |
| D | Draw this Sheet |
| P | Print this Sheet |
| L | Layout File selection |
| T | Titles/Printer/Video |
| I | Inventory Print |
| M | Make a .CSV file |
| Esc | leave: **Exit LAYOUT (Y/N) ?** |

Return here also brings up the Exit question. Any key but Y goes back.

## Framework of Sheet (F)

This screen holds the area itself. The prompt is **To make a change press U, R, T, I, B, H, V, D, W**.

| Key | Setting | Choices |
|---|---|---|
| U | Units | a word of up to 8 characters: inches, cm, feet, ... It is only a label |
| R | Ratio (drawing scale) | 0 Full size, 1 Double, 2 Quad, 3 Half, 4 Quarter |
| T | Type Index | 1 Tick marks, 2 Grid lines, 3 not drawn |
| I | Interval between ticks or grid lines | in units; up to 120 at Full size |
| B | Borders of Area | 1 Walls (double lines), 2 Edges (single), 3 none |
| H | Horizontal size (length) | the prompt shows the maximum |
| V | Vertical size (width) | likewise |
| D | Doors 1–6 | see below |
| W | Windows 1–6 | see below |

**Size limits.** Measurements are limited by what fits on the screen, so large areas need a smaller ratio and small ones can use a larger one. The manual gives:

| Ratio | 640 × 200 | 640 × 480 |
|---|---|---|
| Full | 240 × 192 | 264 × 228 |
| Double | 120 × 96 | 132 × 114 |
| Quad | 60 × 48 | 66 × 57 |
| Half | 480 × 384 | 528 × 456 |
| Quarter | 960 × 768 | 1056 × 912 |

The ratio changes only the drawing, never the numbers you entered. **Choose the ratio (and video mode) before typing sizes**, because it sets the maximum the prompts accept. Changing the ratio afterwards is not checked: a 200 × 150 area can be switched to Double, and the drawing then runs off the screen.

**Doors and windows.** Press `D` or `W`, then the number 1–6, then the wall: `T` top, `B` bottom, `L` left, `R` right, or `C` to clear that entry. Then give the position (distance right of the top left corner for top and bottom walls, distance down for left and right walls) and the size. A door is drawn as a gap in the wall with its ends framed. A window is a gap with a dashed line. They are drawn only when the border is **Walls**; with Edges or none they stay in the file but don't show.

**Clearing a door or window damages the sheet name** in 4.0: its first letter disappears (*Base* shows as *ase*). Put it right with `T`, `S`, typing the whole name again.

A position or size that runs past the corner is accepted as typed.

To take out a whole wall, put a door the full length of it. Don't overlap a door and a window: the door's frame shows inside the window.

The **base point**, from which all positions are measured, is the top left corner of the area. Small filled squares mark the four corners.

## Contents of Area (C)

The list shows blocks A to M and N to Z with **Name**, **Size** (Len, Wid), **Position** (Rt, Dn) and **Rot Ang**. Press a letter to open that block's window, where the prompt is **press N, S, P, R, I, 1 - 6 or Clear entry**.

| Key | Does |
|---|---|
| N | edit the name, up to 14 characters |
| S | size: Len (left to right), then Wid (top to bottom) |
| P | position of the top left corner: Rt, then Dn |
| R | rotation: 0 = 0°, 1 = 30°, 2 = 45°, 3 = 60°, about the position |
| 1–6 | edit that inventory item |
| I | edit all six inventory items in turn |
| C | clear the whole block |

Return closes the window, and Return again leaves the list.

**Minus signs are dropped** from sizes and positions: a position typed as -10, -5 becomes 10, 5. A position beyond the area is accepted, and the block is drawn outside it.

What a block produces depends on what you fill in:

- **Size and position**: a box, with its letter on the screen and its name near the middle on paper.
- **Position but no size**: no box, only a label: the name is printed at that point. This is how to put text on a plan.
- **Size but no position**: nothing is drawn.
- **A name starting with `*`**: the box is drawn but the name is not printed. Use it for inner walls and other structure (`*hidden wall` at 100 × 4 makes a partition).

Inner walls, fixtures and furniture are all blocks; there are no lines, circles or arcs.

A **[C]** item is edited in place. A **[N]** item asks **Enter the Inventory Item numeric value**: digits, an optional sign and decimal point. Numbers are shown right-aligned.

Blocks whose name starts with `*`, blocks with no size, and empty blocks are left out of the inventory print and the .CSV file. A block with a size but no position is left out of the .CSV file too.

## Drawing the sheet (D)

The graphic screen shows the sheet to scale with a sidebar giving the plan title, sheet number and name, length, width, units, index interval and ratio. Each block that has a position shows its **letter**, not its name. Index marks run across the whole screen, beyond the area.

| Key | Does |
|---|---|
| C | Contents menu, then back to the drawing |
| F | Framework menu, then back to the drawing |
| T | step through tick marks, grid lines and none |
| M | mouse mode, for placing blocks |
| P | print this sheet |
| Esc | back to the Function Menu |

In 640 × 200 mode rotated boxes are drawn dotted; in 640 × 480 they are solid.

## Placing blocks with the mouse (M)

`M` works with a mouse or with the keyboard. On the drawing press `M`, then the block's letter. The sidebar shows the block's name, size, position and rotation and the cursor position in units. The arrow pointer appears at the block's position, or mid-screen if it has none.

| Mouse | Key | Does |
|---|---|---|
| move | arrows | move the cursor; an arrow press moves one screen dot, which need not be one unit |
| left click | Ins | put the block's position at the cursor |
| right click | Del | set the size from the position to the cursor |
| middle click | Tab | next angle: 0, 30, 45, 60 |
| | PgUp, PgDn | cursor to the top left, or bottom right, of the area |
| | Home, End | cursor to the block's position, or its far corner |

**Return keeps** the changes, **Esc throws them away**. Either way you can then press another letter, or Esc to leave mouse mode. Stray or broken lines while you work are normal; the drawing is redrawn afterwards.

Del and right click do nothing while the cursor is not to the right of and below the position.

To draw a new block: `M`, an unused letter, move to its top left corner, Ins, move right and down, Del, Return. Give it a name later on the Contents menu. Set the position before the size, and size it with rotation at 0.

## Titles/Printer/Video (T)

| Key | Does |
|---|---|
| T | Title of Plan, up to 30 characters: the name in the file list |
| S | Sheet Name of the current sheet, up to 20 characters (the manual says P; the program uses S) |
| P | Printer Type: 1 Dot Matrix (Epson FX / IBM graphics), 2 Laser (HP LaserJet) |
| V | Video mode: 1 640 × 200, 2 640 × 480 (only shown where both are available; see below) |
| 1–6 | Inventory column |
| Esc | back |

The video mode and printer type are stored in the plan file.

**No V on a new plan.** For a plan that has just been created, the `V` line can be missing from this screen. Leave the program and open the plan again (or choose another plan and come back) and it is there.

**Inventory columns.** The six items every block can hold are shared by all sheets of a file. For each column you give a size (maximum 30), press `C` (character) or `N` (number, spelled "Nuumber" on screen), then edit its title. The six sizes can total 66. If you make one larger, the program takes the room from the highest-numbered columns.

**Set up the columns before entering data.** A block's items are stored as one 66-character line cut at the column widths, so changing a width later shifts what is in the columns after it.

## Printing

The program prints to the DOS `PRN` device.

**Print this Sheet (P)**, from the Function Menu or the drawing, shows the sheet without block letters and says **Set the Dot Matrix Printer on line. Press (P)rint or (Esc)**. Press `P` again. One page holds the plan title and date, sheet number and name, size and index interval, the drawing with block names, the door and window table and the table of all 26 blocks.

**Inventory Print (I)** asks **Set Dot Matrix printer on line - press Print or Esc**: press `P` (the manual says any key). It covers every sheet of the file: a heading line per sheet, then a line per block with sheet number, letter, name and the six items, separated by `|`.

**Printing to a file in DOSBox-X**: add to the configuration

    [parallel]
    parallel1=file file:print.prn timeout:4000

and collect `print.prn` after each job (a later job can overwrite it). Dot-matrix output is Epson ESC/P: bit images (`ESC * 4`) with condensed text. Laser output is HP PCL with 75 dpi raster graphics. A sheet is roughly 40 to 55 KB and takes a few seconds in an emulator; the manual quotes up to 3 minutes on a real dot-matrix printer.

On the dot-matrix page block names are printed as lines of text across the drawing, so another block on the same line, even an unnamed one, can blank part of a neighbour's name (*Desk* can come out as just *k*). Move one of them a little, give unused blocks no size, or use the laser setting.

## Make a .CSV file (M)

Press `M`, then Return at **To make a .CSV file press Return to execute or Esc to abort**. It writes all sheets of the current file to a file of the same name with the ending `.CSV`, for a spreadsheet:

    "Test Plan One                   "," - Content Inventory as of 12/29/26"
    ,"Material    ","Cost      ","           ", ...
    "Sheet  1/7   Base                   "
    "            1A. Desk          ","Oak         ",    125.50,"           ", ...

Text is quoted and padded with spaces, numbers are not quoted, and a blank line follows each sheet. When importing, the manual suggests a first column 32 wide and the others two wider than the inventory columns.

## Traps

- **No Save command.** Leave with Esc, Y.
- **A clear by itself is not saved.** Change something else too.
- **Clearing a door or window** (4.0), or adding one (3.0), removes the first letter of the sheet name. Type the name again.
- **Minus signs are dropped** from sizes and positions.
- **Typing overwrites** and does not clear the rest of the field.
- **Return at the Function Menu asks to exit.**
- **Sizes are limited** by ratio and video mode. Set those first.
- **No decimal points in sizes**: `3.5` becomes 305.
- **Doors and windows vanish** unless Borders is Walls.
- **A block needs size and position** to be drawn; a position alone makes a label.
- **`*` hides a name**, and drops the block from the inventory.
- **Column widths** should be fixed before data goes in.
- **No delete** for sheets. To reuse a block, press `C` in its window.
- Only four angles.

## Version 3.0

Version 3.0 (1991) has the same plans, menus and keys in most respects. Its differences:

- Plans are `.LY3` files. **The layout inside is the same as `.LY4`.** The first time 4.0 is run in a folder that holds `.LY3` files it turns them into `.LY4` files, and the `.LY3` files are gone. Keep a copy if you still use 3.0.
- You leave with `X`, not Esc: **or eXit to quit LAYOUT**. On the drawing, `X` returns to the menu.
- Menu wording is longer: *Select a different Sheet*, *Revise the Sheet Framework*, *Change the Area Contents*, *Set Titles/Printer Type*, *Print Inventory*, *Select a Layout File*. The keys are the same.
- On **Set Titles/Printer Type** the keys are `P` Plan Title, `S` Sheet Name, `T` Printer Type, `1`–`6` columns.
- There is no choice of video mode. The drawing is in colour (blue on yellow as DOSBox-X shows it).
- Menus say *Return (no change)* where 4.0 says Esc.
- **Make a .CSV file** (`M`) writes the file at once, without asking you to press Return. An extra Return brings up the Exit question.
- **Adding a door or window removes the first letter of the sheet name.** Enter the doors and windows first, then the name (`T`, `S`).
- It beeps for input unless started with `layout /q`; 4.0 is quiet unless started with `/b`.
- According to its manual, `.LY2` files from version 2 need a converter, `LY2CONV.COM`, which was sent to registered users.

The 3.0 archive also holds four other small programs (names ending in `@.COM`) and a leaflet, `FREEDISK.DOC`; LayOut does not need them.
