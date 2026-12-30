# Using PCQuilt for Windows 1.0, demo version (Windows 3.1 and 95, 1997)

[![A wall quilt with nine apples](pictures/pc-quilt.png)](https://youtu.be/CunadqPTWTs)

PCQuilt for Windows is a quilt design program by Nina Antze (PCQuilt, Sebastopol, California).
You draw a square quilt block on a grid, or take one from the supplied collection, and the
program shows at once what a quilt made of it looks like. You can set two blocks alternately,
build a sampler or a medallion, add sashing and borders, try colours and fabric patterns, and
resize the quilt.

This page is about the **demo**, a single file called `pcqwin.exe` (about 2 MB). Its start screen
says "updated July 1997", the About box says version 1.0, copyright 1987-1996.

There's a [film of drawing a wall quilt with nine apples](https://youtu.be/CunadqPTWTs) in it.

## Read this first

- **The demo cannot save anything.** All the Save commands are grey. Whatever you design is gone
  when you close it, and it closes **without asking**.
- **It cannot print** a quilt, block or template. It can't copy to other programs either.
- **Undo goes back one step only.** A second Ctrl+Z does nothing.
- **The Grid Tool throws away the block** you have if you answer No to "Block Exists", and
  **pressing Cancel in its number box gives you a 3 grid**, not the grid you had.
- **Flip Block and Rotate Block put a copy of the old block into Block #2** if Block #2 is empty.
- **Redrawing the quilt loses some changes**, for example a mirrored border.
- **Opening a quilt file doesn't load its blocks for reworking.** A quilt button or F2, F3, F4
  refills it with whatever is in Block #1 and Block #2.
- **You need one file the installer doesn't bring**, `THREED.VBX`. See below.
- **There is no help.** The demo's help file is not in the package.

## Running it today

### What it needs

It is a **16-bit Windows program** written in Visual Basic 3. It runs on Windows 3.1; the maker
also lists Windows 95, a 386 or better and 8 MB of memory. 64-bit versions of Windows
can't run 16-bit programs, so on a modern computer use an emulator or virtual machine with
Windows 3.1 in it, such as DOSBox-X. The installer does not work under Wine 11: it exits without
showing a window.

Screen: it works in 800 x 600 with 16 colours, where many of its 64 colours are shown as dot
mixtures. The window doesn't start maximised; maximise it for a bigger work area.

### Installing

1. Run `pcqwin.exe` in Windows.
2. Answer **Yes**, then press **Next** through the pages: the read-me, the folder, the program
   group and the start of copying. Setup closes without a final message.
3. It installs to a folder `PCQuilt\PCQuiltD` and makes a Program Manager group **PCQuilt Demo**.
4. **Add `THREED.VBX`** to `C:\WINDOWS\SYSTEM`. Without it the program stops with *File not
   found: 'THREED.VBX'*. It is Visual Basic 3's set of 3-D controls, and many Windows programs
   of the time installed a copy. A copy of 64,432 bytes works. On an old program's disk it may
   be in packed form as `THREED.VB_`, which 7-Zip can unpack.

The maker's manual describes a floppy disk with `a:setup` and a folder `c:\pcqdemo`. The single
downloadable installer behaves as above.

The group has four icons: the program (**pcqwdemo**), the manual (**Pcqdemo**, a Microsoft Word
file, `PCQDEMO.DOC`), **ReadMe** and **Uninstall**. The manual needs Word or a program that reads
old Word files.

### The 30-day limit

The start screen says you can use the program for 30 days, "after which the program will no
longer open", and the program holds a message *"The time limit on this Demo version of PCQuilt
for Windows has expired."*. An installed copy has nevertheless been seen to
start with the computer's date moved on by seven weeks, and by fifteen months. How it counts the
days is not known.

### The help file is missing

Only the help index `pcqhelp.GID` is supplied, not `pcqhelp.hlp`.

- **F1** and **Help > Contents..** give *"Cannot open Help file."*
- The **Help** buttons on the toolbar and in dialogs open a box asking *"Where is the help file
  for PCQHELP?"*. Press Cancel, then OK on *"Unable to find the specified help file."*

## The start screen

It states the demo's limits and the maker's address. Press **Start Program**.

## The screen

From top to bottom:

- **Menu bar:** File, Edit, Blocks, Borders, Color, Quilts, Window, Help.
- **Toolbar:** 18 tool buttons (below), the **Help** button, and a box that reads **Border Cycle F5**
  or the name of the current border.
- **Colour bar**, with two arrows to scroll it, and the **palette list** (PALETTE).
- **Pattern bar:** 18 fabric patterns. To its right, a small square showing the **current colour
  or pattern**, and the **block name** box (Block #1).

Below:

- **Block #1**, the large square at the left, with its grid. This is where you draw.
- **Block #2**, the small square under it, for a second block. It can be painted but not drawn in.
- **The quilt**, at the right: the blocks, and round them the **border area**.

The block name box is an edit box: double-click a word in it and type. It names the block for
this session only; it doesn't rename a file.

### Toolbar, left to right

| # | Button | What it does |
|---|---|---|
| 1 | Pointer (arrow) | select, move and reshape shapes |
| 2 | Grid | choose the grid and start a block |
| 3 | Line | draw a shape point by point |
| 4 | Drunkard's Path | place a quarter-circle unit |
| 5 | Paint Can | colour a shape |
| 6 | Mirror | mirror the upper left quarter of Block #1 |
| 7 | Magenta squares | quilt of Block #1 |
| 8 | Magenta and green squares | quilt of Blocks #1 and #2 |
| 9 | Green squares | quilt of Block #2 |
| 10 | Border | draw your own border |
| 11 | Hand | go to the Block Window and pick up a block |
| 12 | Flower | Pattern Fills (edit fabric patterns) |
| 13 | Dotted box | Selection (copy part of the quilt): **not in the demo** |
| 14 | Printer | print the quilt: **preview only** |
| 15 | Triangle | place a right triangle |
| 16 | Square | place a square |
| 17 | Ruler | Estimate Yardage |
| 18 | Eyedropper | take a colour from a shape |

(Plus the **Help** button.)

## A quilt in a few minutes

1. **File > Open..** (Ctrl+O). Click a block in the list to preview it. Ctrl+click a second one.
   Press **OK**. Both appear in the **Block Window**.
2. Click the first block. You return to the main screen, the block is in Block #1 and a quilt of
   it is drawn.
3. Press the **Hand** button, click the second block, then click in **Block #2**.
4. Press the **magenta and green** button: the two blocks alternate.
5. Press **F3**, **F4** or **F2** for a 4 x 6, 6 x 4 or 5 x 5 quilt.
6. Press **F5** a few times to try borders.
7. Choose another palette from the list, or press **F6**.
8. Click a colour in the colour bar, press the **Paint Can**, and **Shift-click** a shape in
   Block #1 to change every shape of that colour. Press a quilt button to see the whole quilt
   redrawn.

## Blocks and the Block Window

### Opening blocks

**File > Open..** shows a file name box, a list, folders, drives and a preview with the block's
grid ("3 patch").

- **List Files of Type:** *Blocks (\*.pc\*)*, *Quilts (\*.qlt)* or *Borders (\*.bdr)*. Choose the
  type **before** typing a name; typing a quilt's name while the list is set to Blocks only
  brings up an empty Block Window.
- The second list, **all** or a number, shows only blocks of one grid.
- The arrow keys move down the list and preview each file. Enter opens.
- **Ctrl+click** picks several blocks; **Shift+click** picks a range. They are added to the
  blocks already in the Block Window.

The supplied blocks have short file names such as `aircastl`, `arrowhea`, `aunteliz`,
`churndas`, `crosses`, `diamond`, `doublex`, `drnkpath`, `jacoblad` and `rockstr`. The type after
the dot is the grid: `.PC3` is a 3 x 3 block, `.PC4` a 4 x 4.

### The Block Window

It opens when you open blocks, press the **Hand** button, choose **Window > Block Window** or
**Blocks > Get Block from Block Window**. It shows up to **24** blocks, six to a row, with their
names. The pointer is a hand.

| Menu | Command | |
|---|---|---|
| File | Open... (Ctrl+O) | add blocks from files |
| | Open Library | add all the blocks of a library |
| | Save Block Window | grey in the demo |
| | Print Block Window | grey in the demo |
| | Exit Window | back to the design window |
| Edit | Delete a Block | then click the block; answer Yes |
| | Clear Block Window | removes all, after a question |
| Window | Design Window | back to the design window |

- **Open Library** lists `.LBR` files. The supplied `34mix.lbr` adds 22 blocks. If they would
  take the window past 24, it says *"Library is full"* and keeps 24.
- To rename a block for the session, double-click the name under it and type.

### Putting a block to work

Click a block in the Block Window. You return to the design window with the hand holding it. **If
Block #1 is empty it goes straight in** and a quilt is drawn. Otherwise click where it should go:

| Click | Result |
|---|---|
| Block #1 | replaces the block there; asks first (below) |
| Block #2 | becomes the second block |
| a place in the quilt | puts that one block there (see [Sampler quilts](#sampler-quilts)) |
| the border area | puts the block in the border. In a corner, it appears in **all four corners** at the next redraw with a quilt button: these are corner blocks |

When Block #1 is occupied the question is *"Do you wish to move the current block to the Block
Window?"* **Yes** keeps the old block in the window, **No** discards it. The box **Do not show
this message next time** makes later replacements discard the old block without asking, so
tick it with care.

## Drawing your own block

### The grid

Press the **Grid** button (or File > New..). The box asks *"Grid type? Please enter a number from
1 to 9:"* and shows the current grid, already selected, so just type the new number.
**Numbers 1 to 12 work**, whatever the prompt says (the manual says 2 to 12). 13 gives *"Grid
limit is 12"*. 0 or letters do nothing. The grid starts as 3.

- With a block in Block #1 you are first asked whether to move it to the Block Window. **Yes**
  keeps it there, **No** throws it away, **Cancel** leaves everything as it is.
- **Cancel** or Escape in the number box gives a **3** grid.
- The button stays pressed. To use it again, press another tool first, then Grid.
- After a refused number the block may show no grid lines until you draw something.
- **Blocks > Toggle Grid Lines (F8)** hides and shows the lines.

**File > New..** does the same: it asks about the current block, then for the grid. It doesn't
clear the quilt or the name box.

### Snapping

Points jump to the grid. On grids 1 to 7 and 9 they go to line crossings and to points half way
between lines (so a 3 grid gives sixths). On grids 8, 10, 11 and 12 they go to crossings only.
The point chosen is not always the nearest one, so click close to where you want it, and use
Ctrl+Z if it lands wrong.

### Line tool: any shape

1. Choose a colour or fabric.
2. Press **Line**. Click each corner; a dotted line follows the pointer.
3. Close the shape by clicking the **first point** again, or click the **right button** after the
   last point (you need at least three points).

**Escape** abandons the unfinished shape. The tool stays selected for the next one. A shape can
have up to 10 points, and there is a limit to the shapes in a block (*"Maximum number of points
is 10"*, *"Too Many Objects in Block"*, both in the program).

### Triangle and square

One click places a ready-made shape in the current colour. It is pushed inwards if it would
leave the block.

- **Triangle:** a right triangle. The point you click becomes its **right angle**. The toolbar
  button gives the right angle at the bottom right. The other three are in Quick Tools.
- **Square:** the point you click becomes its **top left** corner.

Their size follows the grid:

| Grid | Triangle | Square |
|---|---|---|
| 1 to 4 | one grid square | half a grid square |
| 5 to 7 | one grid square | one grid square |
| 8 to 12 | two grid squares | one grid square |

### Drunkard's Path

One click places a unit one grid square in size: a quarter circle in the current colour, the rest
of the square white. It is one object, and its two parts can be painted separately from each
other. The toolbar button gives a curve centred on the bottom right corner, and you click where
that corner goes. Quick Tools has the other three:

| Curve centred on | Click where you want |
|---|---|
| bottom right | the unit's bottom right corner |
| bottom left | the **middle of its left side** |
| top right | the **middle of its top side** |
| top left | the unit's top left corner |

### Quick Tools (right button)

With nothing selected, click the **right mouse button** for a small palette at the pointer:

- row 1: Pointer, Line, Paint Can, Mirror, Square
- row 2: the four triangles, Eyedropper
- row 3: the four Drunkard's Paths, Help

Picking a tool closes it. Double-click its corner box to close it without picking. The toolbar's
Triangle and Drunkard's Path buttons always give the first of each row again.

### Mirror tool

Draw in the **upper left quarter**, then press **Mirror**. Shapes lying wholly in that quarter
are reflected into the other three.

**Shapes lying wholly in the other three quarters are deleted.** A shape that crosses a middle
line stays as it is and is not copied. Ctrl+Z undoes.

## Changing shapes

### Selecting, moving, reshaping

With the **Pointer**:

- **Click** a shape: black nodes appear on its corners. If none appear, the click only cleared an
  earlier selection; click again.
- **Shift+click** adds more shapes (their nodes are magenta).
- **Click the background** to deselect.
- **Drag inside** a shape to move it, in grid steps.
- **Drag a node** to move that corner only.
- **Delete** key removes the selected shapes.

### The shape menu (right button on a selected shape)

| Command | What it does |
|---|---|
| Quick Tools | opens Quick Tools |
| Cut, Copy, Paste | as in the Edit menu |
| Delete | removes the shape |
| Flip > Horizontal Flip, Vertical Flip | turns the shape over, left to right or top to bottom |
| Mirror Object > Horizontal mirror, Vertical Mirror | adds a mirrored **copy** on the other side of the block's middle line; the original stays |
| Rotate Object | a quarter turn clockwise, in place |
| Enlarge Square | makes the shape bigger, keeping its top left corner (on a 3 grid, by half a grid square each time). Works on other shapes too |

Use flip and rotate on one shape at a time: with two selected they did nothing.

### Edit menu

| Command | Key | |
|---|---|---|
| Undo | Ctrl+Z | one step back |
| Cut | Ctrl+X | removes the selected shape and keeps it for pasting |
| Copy | Ctrl+C | the pointer turns into a hand at once; **each click places a copy** (top left corner at the click) until you choose another tool |
| Paste | Ctrl+V | hand; click to place, as often as you like. Grey until you cut or copy |
| Clear All | Ctrl+A | empties Block #1 and the quilt, border included, after a question. **No** is the button that Enter presses |

Copy works on a single selected shape. With several selected, or none, the demo says *"You cannot
copy the block to the clipboard in the demo version of PCQuilt"*.

## Whole-block commands (Blocks menu)

| Command | What it does |
|---|---|
| Flip Block > Horizontal Flip, Vertical Flip | turns Block #1 over |
| Rotate Block | turns Block #1 a quarter turn clockwise |
| Rotate Corner | takes the upper left quarter, turns it into the other three (90, 180, 270 degrees) and **deletes everything outside that quarter**. Draw one corner, get a whole block |
| View Block on Point | grey in the demo |
| Move Block to Block Window | puts Block #1 at the end of the Block Window and empties Block #1 |
| Get Block from Block Window | opens the Block Window |
| Grab Quilt Block | the pointer becomes a hand: click a block in the quilt, then click Block #1 to copy it there |
| Clear Block #1, Clear Block #2 | empties it at once, without asking. Ctrl+Z brings Block #1 back |
| Toggle Grid Lines (F8) | grid lines of Block #1 off and on |

Flip and Rotate Block also copy the block as it was into Block #2, if Block #2 is empty. The
small picture in Block #2 may not show exactly the same shades as Block #1.

## Colour

### Painting

Click a colour in the colour bar (or a pattern in the pattern bar), then press the **Paint Can**.
The arrows scroll the colour bar one place at a time; a palette has 64 places.

| Paint Can on | Result |
|---|---|
| a shape in Block #1 or #2 | that shape changes |
| **Shift**+click a shape in a block | every shape of that colour in the block changes |
| the block's empty background | nothing |
| one piece in the quilt | only that piece; the block is not changed |
| **Shift**+click a piece in the quilt | that colour changes **throughout the quilt** |
| the sashing strips or their corner squares | all strips, or all corner squares |
| the empty border area | the whole border area |

New shapes are drawn in the current colour or pattern. If the quilt doesn't follow a change you
made to a block, press its quilt button again. A quilt button also throws away paint put on
single pieces in the quilt.

**Eyedropper:** click a shape to make its colour current; the tool turns into the Paint Can.

### Backgrounds

| Color menu | Key | |
|---|---|---|
| Change Block Background | grey **+** and **-** on the number pad | steps the background of the blocks and quilt forward or back through the palette |
| Change Quilt Background | F9 | steps only the quilt's background |
| White Background | Ctrl+W | all backgrounds white |
| Default Background | Ctrl+D | back to pale grey |

### Palettes

A palette is 64 colours. Choose one from the list by the colour bar: **PALETTE** (the default),
**BLUES**, **FALL**, **GRAYRED**, **PASTEL**. Everything already drawn takes the colour in the
same place of the new palette, so one click shows the quilt in a new colourway.

- **Change Palette (F6)** steps to the next palette. PASTEL does not come up this way; pick it from the
  list. The name in the list may lag behind after the first press.
- **Default Palette** goes back to PALETTE.
- **Save Custom Palette** is grey.

**Edit Color Palette** opens the **Color Palette** box: Red, Green and Blue sliders with number
boxes, a sample square and the 64 places.

1. Click a place to load its colour.
2. Set the colour: arrow buttons step by 1, a click in the slider track by 10, or drag the thumb.
   Numbers typed into the boxes can drift by a few, so look before going on.
3. **Replace Color** puts the mix into the chosen place; **Add Color** puts it into the first
   empty one.
4. **Save Edit** applies the changes (shapes using them change too). **Cancel Edit** drops them.

In the demo, "Save Edit" lasts only until you choose a palette again or close the program.

## Fabric patterns

Click a pattern in the bar to draw or paint with it.

The **flower** button opens **Pattern Fills**: the 18 patterns, an 8 x 8 grid, two sample
squares (the pattern, and the paint colour) and the colour bar.

| To | Do |
|---|---|
| edit a pattern | press **Edit Pattern**, click a pattern in the bar, choose a colour, click squares |
| change one colour everywhere in the grid | **right-click** a square of that colour (with a mixed colour on a 16-colour screen only every other square changes) |
| start blank | **Clear Grid** |
| undo your edits | **Restore Pattern** |
| put the grid into the bar | **Replace Pattern**, then click a place in the bar |
| load a fabric file | **File > Open..** (`*.fbq`), then click a place in the bar |
| leave | **Close** |

A replaced pattern shows on shapes already using that place when they are next redrawn. Nothing
is saved (File > Save is grey), so the original patterns return next time.

## Quilts

### The three quilt buttons

| Button | Quilt made of |
|---|---|
| magenta | Block #1 repeated |
| magenta and green | Blocks #1 and #2 alternating, #1 at the top left. With no Block #2 the other squares are blank |
| green | Block #2 repeated |

Press one again at any time to redraw from the blocks. That replaces a sampler, mirrored blocks,
and paint on single pieces. After opening a quilt file, see the trap under [Files](#files).

### Size and layout (Quilts menu)

| Command | Key |
|---|---|
| 5 X 5 | F2 |
| 4 X 6 (4 across, 6 down) | F3 |
| 6 X 4 | F4 |
| Customize... | |

**Customize...** opens **Quilt Layout**:

| Field | Starts as |
|---|---|
| Number of blocks across | 5 |
| Number of blocks down | 5 |
| Size of block, in inches or centimeters | 12 |
| Size of stripping in between | 0 |
| Size of border | 12 |
| Size of Quilt (calculated) | 84 X 84 |

A line picture follows what you type. **Size of Quilt** = blocks across x block size + (across -
1) x stripping + 2 x border, and the same downwards.

- **At most 42 blocks** (7 x 6 is accepted, 7 x 7 gives *"Block limit is 42. Please adjust
  entries"*).
- **Trap:** typing is inserted into the old number and the boxes show only about two digits.
  Double-click a number to select it before typing, and check Size of Quilt.
- The border size goes into the calculation but is not kept: it is 12 again next time.
- Choosing centimeters relabels without converting the numbers.

### Sashing (stripping, lattice)

Set **Size of stripping in between** above 0 and press OK: strips appear between the blocks, with
small squares where they cross. Paint them with the Paint Can; all strips take one colour, and
all the crossing squares take one colour.

### Sampler quilts

1. Put the blocks you want in the Block Window.
2. **Quilts > Clear Quilt**.
3. Press **Hand**, click a block, click a place in the quilt. The hand keeps the block, so you
   can put it in more places.
4. Press **Hand** again for the next block.

The Square tool can also place a shape directly in the quilt, and according to the manual so can
the Triangle and Drunkard's Path tools.

### Other commands

| Command | |
|---|---|
| Mirror Quilt Blocks (Ctrl+F) | reflects the upper left quarter of the whole quilt into the other three. An odd middle row or column is half reflected, and colour painted on the border area goes white. Ctrl+F again does not undo it; a quilt button draws the plain quilt again |
| Clear Quilt | empties the quilt at once, without asking. Borders and the blocks above stay |
| Toggle Quilt Grid | shows or hides the grid of a medallion quilt. No visible effect on an ordinary quilt |

### Medallion quilts

A medallion quilt is one large design drawn over the whole quilt.

1. **Quilts > Draw Medallion Quilt**. Answer **Yes** to *"Do you wish to erase the current
   quilt?"* and give a grid number. Borders stay.
2. The quilt area becomes a fine grid with a horizontal and a vertical centre line.
3. Draw in the upper left quarter with Triangle, Square and Drunkard's Path.
4. Press **Ctrl+F**: the quarter is reflected into all four.

The Pointer selects shapes here, Delete removes them and Ctrl+Z brings them back. The toolbar's
**Mirror** button works on Block #1, not on the medallion. Pressing a quilt button asks *"Do you
wish to erase your medallion quilt?"* first. The message says to press No to save it to disk,
which the demo can't do.

While a medallion is on screen the menu command reads **Erase Medallion Quilt**. It asks *"Do
you wish to draw another medallion quilt?"*; **No** takes you back to an ordinary quilt of your
block.

## Borders

The border area is the margin round the quilt.

### Ready-made borders

**Borders** menu: **Wild Goose Chase Border**, **Sawtooth Border**, **Crows Foot Border**,
**Sample Border #1**, **Sample Border #2**. Each replaces the border at once. The pieces are
unfilled, ready for painting.

**Cycle Through Borders (F5)** shows each border file in turn: DIAMOND, FLYG4, FLYINGG, SAMPLE1,
SAMPLE2, SAW4, SAWTOOTH, CROW4, CROWFEET. The name shows in the box beside the Help button.
**File > Open..** with type *Borders (\*.bdr)* lets you choose one with a preview.

Borders adjust themselves when you change the number of blocks.

**Painting:** click a piece with the Paint Can to colour it; Shift+click colours all border
pieces of that colour. When a quilt button redraws the quilt, the border repeats its unit, so
paint on one piece reappears at intervals along the sides.

### Drawing your own

1. **Borders > Clear Borders** if a border is showing (with a ready-made border, the Border
   button does nothing).
2. Press the **Border** button. Enter a border grid from 1 to **6** (7 gives *"Border grid limit
   is 6"*). Cancel still shows a grid, of 3.
3. A grid appears over the top left corner of the border area, two border widths square. Draw in
   it with Triangle, Square or Line:

 | Part of the grid | Becomes |
   |---|---|
 | top left square | all four **corners** |
 | the square to its right | the unit repeated along the **top**; flipped, along the bottom |
 | the square below it | the unit repeated down the **left**; flipped, down the right |

4. Press the **Border** button **again**: the border is drawn all round. Draw more and press it
   again.

The Pointer selects border pieces, the right button gives the shape menu (Mirror Object is grey
there), and Ctrl+Z works. Clicking near a corner of a small piece may drag that corner instead of
selecting; all the repeats change with it at the next redraw.

### The rest of the Borders menu

| Command | |
|---|---|
| Expand Border Grid / Reduce Border Grid | grid lines over the whole border area, or only the corner |
| Flip Border > Top, Side | draws the top unit flipped along the bottom, or the left unit flipped down the right. Pressing the Border button does this anyway, so on a finished border nothing changes |
| Mirror Border (Ctrl+B) | replaces the second half of each side by a mirror image of the first half, so the pattern turns round at the middle. Check all four sides: on some hand-drawn borders only some sides change at a press. A quilt button redraw undoes it |
| Erase Border Line | nothing visible happens; it leaves the Line tool selected. To remove a piece, select it and press Delete |
| Clear Borders | removes the border and its colour at once |
| Toggle Border Grid (F7) | the corner grid off and on |
| Change Sample Border | grey in the demo |

## Yardage

The **ruler** button opens **Estimated Yardage**: a row for each colour, a picture, a Quilt Name
box, the block size and the quilt size. Print is grey; **Done** leaves.

The demo says *"The demo version of PCQuilt for Windows does not show yardage estimations."* and
in **yards** shows no amounts. With **estimate in meters** chosen in Preferences it does fill in
amounts after that message. Don't buy fabric by them without checking them yourself. The program
does not estimate yardage for on-point quilts. Set the block, sashing and border
sizes in Quilts > Customize first.

## Preferences

**File > Preferences..**

| Setting | Choices | Default |
|---|---|---|
| Fabric Estimation | estimate in yards / in meters | yards |
| Print Block in Color | on / off | off |
| Print Quilt in Color | on / off | on |
| Seam Allowance | 1/8, 1/4, 3/8, 1/2 inch, or a number of mm | 1/4 inch |

The demo **forgets these** when closed.

## Printing

**File > Print Quilt > Draft Mode** shows a full-screen preview with the message *"This is a
preview of the printed quilt. The demo version of PCQuilt will not print the quilt"*. Press
**Close**. The toolbar's printer button shows the same. Fine Line Mode, Print Setup, Print Block
and Print Template are grey.

## Menus at a glance

| Menu | Commands (grey = not available in the demo) |
|---|---|
| File | New.., Open.. (Ctrl+O), *Save Block* (Ctrl+S), *Save Quilt*, *Save Border*, *Print Setup...*, *Print Block*, Print Quilt > Draft Mode, *Fine Line Mode*, *Print Template...*, Preferences.., Exit |
| Edit | Undo (Ctrl+Z), Cut (Ctrl+X), Copy (Ctrl+C), Paste (Ctrl+V), Clear All (Ctrl+A) |
| Blocks | Flip Block >, Rotate Block, Rotate Corner, *View Block on Point*, Move Block to Block Window, Get Block from Block Window, Grab Quilt Block, Clear Block #1, Clear Block #2, Toggle Grid Lines (F8) |
| Borders | Expand Border Grid, Flip Border >, Mirror Border (Ctrl+B), Erase Border Line, Clear Borders, Toggle Border Grid (F7), five ready-made borders, *Change Sample Border*, Cycle Through Borders (F5) |
| Color | Edit Color Palette, Default Palette, Change Palette (F6), *Save Custom Palette*, Change Block Background (+/-), Change Quilt Background (F9), White Background (Ctrl+W), Default Background (Ctrl+D) |
| Quilts | 4 X 6 (F3), 6 X 4 (F4), 5 X 5 (F2), Customize..., Draw Medallion Quilt, Mirror Quilt Blocks (Ctrl+F), Clear Quilt, Toggle Quilt Grid |
| Window | Block Window |
| Help | Contents.., *Search for Help On..*, About.. |

## Keys and mouse

| Key | |
|---|---|
| F1 | Help (file missing) |
| F2, F3, F4 | 5 x 5, 4 x 6, 6 x 4 quilt |
| F5 | next border |
| F6 | next palette |
| F7 | border grid on/off |
| F8 | block grid on/off |
| F9 | quilt background colour |
| grey +, grey - | block and quilt background colour |
| Ctrl+A | clear all |
| Ctrl+B | mirror border |
| Ctrl+C, Ctrl+X, Ctrl+V | copy, cut, paste |
| Ctrl+D, Ctrl+W | default or white background |
| Ctrl+F | mirror quilt blocks |
| Ctrl+O | open |
| Ctrl+Z | undo one step |
| Delete | delete selected shapes |
| Escape | abandon the shape being drawn |

| Mouse | |
|---|---|
| Right button while drawing a line shape | close the shape |
| Right button, nothing selected | Quick Tools |
| Right button, shape selected | shape menu |
| Shift+click with Pointer | select more shapes |
| Shift+click with Paint Can | change every shape of that colour |

## Files

The demo writes no files. It reads these, all supplied in its folder:

| Type | What | Opened with |
|---|---|---|
| `.PC1` to `.PC12` | one block; the number is the grid (supplied: `.PC3`, `.PC4`) | File > Open |
| `.QLT` | a quilt: `1test`, `4test`, `cactusfl`, `trisqr`, `twister` | File > Open, type Quilts |
| `.BDR` | a border | File > Open, type Borders |
| `.LBR` | a library of blocks (`34mix.lbr`) | Block Window > File > Open Library |
| `.PAL` | a palette | the palette list |
| `.FBQ` | a fabric pattern: an 8 x 8 Windows bitmap | Pattern Fills > File > Open |

A new block or palette file copied into the program's folder appears in the lists like the
supplied ones.

**Opening a quilt** replaces the quilt picture, with its border. Block #2 is left alone, and so is
a block in Block #1; if Block #1 is empty, one of the quilt's blocks is put into it.

**Trap:** F2, F3, F4 and the quilt buttons don't rearrange the blocks of the quilt you opened.
They fill it with the blocks now in Block #1 and Block #2, keeping the quilt's border. Open the
file again to get the original back.

**A damaged or unexpected file can close the program**, with a Visual Basic message such as
*"Illegal function call"* or *"Subscript out of range"*.

### Inside the files

For anyone reading the files without the program. This was worked out from the supplied files and
is incomplete. Numbers are 16-bit, little-endian; y points down.

- **Block:** a word (usually 0), the number of shapes, the grid, then 82 bytes for each shape,
  drawn back to front. A block is 192 units square, from (14, 14) to (206, 206).
- **Shape:** 10 words of x, 10 words of y, the bounding box (left, right, top, bottom), 4 bytes
  (in a Drunkard's Path the corner, 1 bottom right, 2 bottom left, 3 top right, 4 top left), the
  number of points at byte 52, the kind at byte 76 (10 and 11 are the curve and the rest of a
  Drunkard's Path; others are polygons), and the colour number at byte 80. Colours 0 to 63 are
  places in the palette; 65 to 82 are the 18 patterns.
- **Library:** a word with the number of blocks, then each block followed by a 13-byte name.
- **Border:** three blocks: left side unit, top unit, corner. Anything after them is unused.
- **Quilt:** a 16-byte header (the number of blocks at byte 2, across at 4, down at 6, the number
  of colour records at 14), the colour records (6 bytes each: flag, colour, 0), 38 border blocks,
  then the quilt's blocks row by row.
- **Palette:** text. A line `[ARTAPI]`, then `Colors Row1=` to `Colors Row4=`, each with 16
  numbers, each red + 256 x green + 65536 x blue. The supplied `PALETTE.PAL` is not in this form.

## Problems

| Symptom | Cause and cure |
|---|---|
| *File not found: 'THREED.VBX'* | add the file, see [Installing](#installing) |
| *Cannot open Help file*, *Unable to find the specified help file* | the help file isn't supplied |
| Save and Print are grey | a demo limit |
| *The copy tool is not available in the demo version* | the Selection button; a demo limit. It repeats at each click until you choose another tool |
| *Block Exists* | the program is offering to keep the block you are about to replace |
| Grid button does nothing | press another tool first |
| Border button does nothing | a ready-made border is showing; Clear Borders first |
| The quilt still shows old shapes or colours | press a quilt button to redraw it |
| An opened quilt turned into your own blocks | F2, F3, F4 and the quilt buttons use Block #1 and #2; open the file again |
| The Block Window is empty after opening a quilt | the list's type was set to Blocks |

## The full version

The demo's start screen offers the full version for $85 plus $4 shipping. The maker's manual says
it saves blocks and quilts, prints blocks, quilts, templates and yardage, estimates yardage,
copies and exports pictures to other programs, has a library of over 400 blocks, borders, quilts,
palettes and fabrics, and comes with a printed manual. (The program's own order text says "over
500".) The demo has none of that. A later demo called PCQuilt Ver.2 also existed; it
is not covered here.
