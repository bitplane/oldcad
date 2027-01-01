# Using Quilt-Pro 1.0 (Windows 3.1, 1994)

[![A pinwheel lap quilt](pictures/quilt-pro.png)](https://youtu.be/G0dsXNnV9A4)

Quilt-Pro is a program for designing quilts, from Quilt-Pro Systems. You draw the patches of a
quilt block, save the block, lay copies of it out as a quilt with sashing and borders, try
colours and fabrics, work out the yardage, and print the quilt and the templates for cutting.
The program calls itself version 1.1, dated July 16, 1994.

Its files are `.PRJ` (project),
`.BLK` (block), `.BOR` (border), `.SAS` (sash), `.PAL` (palette) and fabric `.BMP`s. It has
no export to other drawing formats.

The screen measurements here are for Windows 3.1 at 800 x 600 with 16 colours.

There's a [film of drawing a pinwheel lap quilt](https://youtu.be/G0dsXNnV9A4) in it.

## Read this first

- **Save with File > Save Project before you leave.** In a drawing you started since the program
  opened or since New, the question you get on leaving is about a **block** called
  `<untitled>`, even after you've saved it as a named project. Yes opens Save Block, which
  writes a `.BLK` and does not update the project. In a project opened from disk the question
  names the project, as you'd expect.
- **A plain project doesn't remember its fabrics**, only which of the 16 places each patch
  used. See [Fabrics](#fabrics).
- **Color Edit writes over the fabric file as soon as you press OK.** Copy the file first.
- **Don't use Redo.** It confuses Undo, and can bring up error boxes.
- **In a quilt layout, painting after swapping blocks loses paint** on the swapped blocks when
  you save. See [Changing blocks in the quilt](#changing-blocks-in-the-quilt).
- **A half-drawn shape holds the mouse** inside the drawing area until you finish or cancel it.
  Press both mouse buttons to cancel.
- **Opening a file zooms to fit it.** Use Zoom > Actual Size to get back to 100%.
- **The screen often isn't redrawn properly** after a change. Options > Refresh redraws it.

## Getting it

A 1.44 MB install disk and scans of it are
[at the Internet Archive](https://archive.org/details/quilt-pro-systems-quilt-pro-1.0-1.0-1994-07-english-3.5-1.44-mb).
It's the whole program, with its libraries. It asked for no key, serial number or dongle.

Quilt-Pro Systems went on to make later versions. This page is only about the first one.

## Installing and starting

You need Windows 3.1. The help says Windows 3.0 works too, but may need a newer Windows Help
program.

1. Put the disk (or its image) in drive A.
2. In Program Manager choose File > Run, and type `A:\INSTALL.EXE`.
3. A Read Me opens in Write. Close it with its File > Exit to carry on.
4. Choose Full or Custom. It goes to `C:\QUILTPRO` and takes about 5 MB. Custom installs can
   leave out the block library, the borders and sashes, or the fabrics.

You get a group called **Quilt-Pro** with three icons: the program, its help and its Read Me.
Double-click the Quilt-Pro icon.

It takes a while to start. The Read Me says that this is from loading the fabrics, and that
File > Save Settings, done once, makes it faster.

## The screen

From the top:

- the title bar, with the file name and the zoom, such as `Quilt-Pro - <untitled> 100%`
- the menus: File, Edit, Block, Border, Sash, Layout, Select, Options, `<<`, Zoom, `>>`, Help
- the status bar. On the left is the mode: **Draw Block**, **Draw Border**, **Draw Sash** or
  **Layout Quilt** (with *Affect All* or *Affect Individual*). In the middle is how many
  patches are selected. On the right is the **current colour or fabric**.
- rulers in inches, and the drawing area with a grid. The grid squares are half an inch.
- the colour palette along the bottom, with its scroll bar

Three small windows float over the drawing: **Tools**, **Patches** and **Fabrics**. Drag them
by their title bars. Double-clicking a title bar hides one, and the Options menu shows it
again. The help says you can also resize them by dragging an edge.

**Patches**, the shapes, in two columns:

| Left | Right |
|---|---|
| rectangle | circle |
| square | right triangle |
| equilateral triangle | hexagon |
| pie | polygon |
| long diamond | short diamond |
| line | oval |
| arc | Bezier curve |

**Tools**: Copy, Move, Size / Rotate, Flip Horiz, Flip Vert / Mult, Single, Unsel / Point,
Paint, Snap.

## Drawing patches

Quilt-Pro isn't a drafting program. You don't draw lines and then fill in the spaces: every
patch is a closed piece of "fabric", and you butt them together like real ones. The help says
not to overlap them (except for appliqué), that patches under 1/8 inch are ignored, and that
blocks under 1 inch shouldn't be drawn.

Press a button on the Patches bar, then click in the drawing area. Don't hold the button down:
click, move, click. (You can change this to press-and-drag in
[Preferences](#preferences).) A new patch gets the current colour, pen and brush.

| Shape | Clicks |
|---|---|
| Rectangle, square | one corner, the opposite corner |
| Circle | centre, a point on the circle |
| Oval | **centre**, then a point that sets half the width and half the height |
| Right triangle | the square corner, then the end of one side. The other side is drawn at 90 degrees to it, anticlockwise |
| Equilateral triangle | one end of the base, the other end. Drawn left to right, the third corner goes above |
| Hexagon | the left corner, the right corner |
| Long diamond, short diamond | one tip, the other tip. The long one has 45 degree tips, the short one 60 |
| Pie, arc | centre, a point that sets the radius and the start, then the end. It runs **anticlockwise** from start to end |
| Line | one end, the other end. It is mostly for quilting stencils |
| Polygon | each corner in turn, and **double-click** the last. Up to 50 corners |
| Bezier curve | four clicks: start, two control points, end. **It finishes by itself on the fourth.** The help says to double-click, but a double-click starts a second curve |

To cancel a shape you've started, press both buttons. With press-and-drag, hold the left and
click the right. Escape doesn't cancel. While a shape is unfinished you can't reach
the menus.

Clicking on the edge of an existing patch while a shape button is pressed starts a new shape
there. It doesn't select the old one.

### Placing them exactly

- **Snap to a corner:** click the **right** button to place a point, and it jumps to a corner
  of a patch that's close by. How close it must be is the
  "Point Snap Distance", 1/8 inch to start with.
- **Snap to the grid:** press the Snap button on the Tools bar, or tick Grid Snap in Options >
  Snap. Every click then lands on a grid crossing.
- **Show Mouse Position** in Preferences puts the pointer's position, in inches, in the status
  bar.
- **Patch guidelines** (Options > Patch Guidelines) draw a set of boxes to build a block in.
  Set Patch Width, Patch Height, Patches Across and Down, tick "Show patch guidelines", and
  pick a colour with Line Colors. They start 1 inch in from the top left.

**Options > Snap** has these. Only one of Rotation Increments, Size Increments and Grid Snap can be on, and
clicking the one that's on turns it off:

| Setting | What it does |
|---|---|
| Rotation Increments | rotating moves in steps of this angle. 5 to 355 degrees. With 45 it turns exactly 45 and with 15 exactly 15 |
| Size Increments | patches grow in steps of this size while you draw |
| Grid Snap | as the Snap button |
| Point Snap Distance | how near a corner a right click must be |

**Small circles** are saved in the wrong place. A circle with a radius under about 7/8 inch at 100% zoom comes
back round the top left corner when the file is opened again. Zoom in with `>>` before you draw one, so that its
radius on the screen is an inch or more. Don't try to repair one with Move or Flip, which scatter it further:
delete it and draw it again.

## Selecting

| To | Do |
|---|---|
| select one patch | press **Single**, click inside the patch, or hold the button and drag a box round it |
| select several | press **Mult**, then click each patch, or hold the button and drag a box round them. Only patches wholly inside the box are taken |
| select all | Select > All |
| unselect | **Unsel**, or Select > UnSelect All, or click on empty space |
| group | select them, Select > Group Patches. Selecting one then selects all of them |
| ungroup | Select > Ungroup Patches |

A selected patch has a dashed box round it. Select > Single and Select > Multiple are the same
as the two buttons. After Unsel the last shape button may still be active, so the next click
starts a new shape.

The help says patches in a group are all painted the same.

## Changing patches

Select first. The tools are also in the Edit menu.

**Clicking a colour or fabric while patches are selected paints them.** Unselect before you
pick the colour for your next patch.

| To | Do |
|---|---|
| move | **Move**, click on the selection, move the dashed box, click |
| copy | **Copy**, click on the selection, move, click. The original stays |
| resize | **Size**, click the top left corner of the dashed box, move, click. It keeps its proportions and the bottom right corner stays put. Then press Unsel |
| rotate | **Rotate**, click, move the pointer round, click |
| mirror | **Flip Horiz** or **Flip Vert**. It happens at once |
| delete | the Delete key, or Edit > Delete |
| drag one corner | **Point**, click a corner, move it, click. The file still calls a pulled square a square |
| reshape a curve | **Point**, click the **right** button on one end of a Bezier curve, choose **Controls**. Click a control point, move it, click. The help warns that moving a point *on* the curve turns that part into a straight line |
| paint | **Paint**, click a colour or fabric, click patches |
| put in front or behind | Edit > Priority > Front or Back |
| make lines and curves into one patch | select them, **Edit > Join Lines** |
| copy as a picture | Edit > Copy to Clipboard |

**Size** and **Point** are greyed out in a quilt layout.

**Join Lines** works only on lines, arcs and Bezier curves, and turns them into one closed
patch that can be painted. It says nothing when it does it. If the ends don't touch, the help
says it joins them with straight lines, and that the curves can't be edited afterwards.

**Copy to Clipboard** puts a bitmap of the selected patches on the Windows clipboard. With
nothing selected it says "Nothing selected for copy". The help adds: a floating window lying
over the selection is copied too; grid lines between separate patches are copied; save the
picture from Paintbrush as `.BMP`, because `.PCX` turns it black; and if it pastes all black,
switch to a dithered palette.

### Undo

Edit > Undo, or the **Escape** key, takes back the last step. It goes back **5** steps, though
the help says 10. The settings file has a line `UndoCount=5`.

**Redo (Edit > Redo) doesn't work properly.** It mostly brings nothing back, and
the next Undo then does strange things: it brings the undone patch back, and the one after
removes a different patch. After deleting a patch, Undo, then Redo, three error boxes can come up
one after another, headed "Dequeue" ("Object not in proper queue" and two more). OK gets past
them. If that happens, save under a new name and restart.

In a quilt layout Undo only takes back painting.

## Colours and the palette

- **Click** a colour along the bottom to make it the current colour.
- **Right-click** a colour to change it: sliders for Red, Green and Blue, with Prev Color,
  Next Color and Reset. Patches already painted with that palette entry change at once.

**Pen and brush.** Options > Pen/Brush Settings sets the outline (pen) and the fill (brush).

| Setting | Choices |
|---|---|
| Pen Type | Solid, Dash, Dot, Null (no outline) |
| Width | 1 to 5. Set it with the small arrows, as a typed number may not take. A dashed or dotted line wider than 2 comes out solid |
| Brush Type | Solid, Fabric, Null (see-through) |
| Pen Color >>, Brush Color >> | a grid of 256 colours |
| Change selected only | tick to change the selected patches |
| Only Change Pen, Only Change Brush | leave the other alone |

The box always shows the current defaults, not the selected patch's settings. **"Change
selected only" isn't ticked when it opens**, so OK changes what new patches will get, and not
the patch you selected. Refresh afterwards.

**Palette files.** In Options > Screen: **Save Palette** writes the 16 colours to a `.PAL`
file in `C:\QUILTPRO\PALETTES`, **Open Palette** loads one, and **Default Palette** goes back.
The help says only `COLOR.PAL` can be the palette at start.

A project stores each plain colour as red, green and blue, so it keeps its colours whatever
palette is loaded.

**Dithered or solid.** "Dither Palette" in Preferences gives a wider range of colours made of
dots. Without it the colours are flat.

## Fabrics

The Fabrics bar holds 16 fabrics, in 16 numbered places. Click one to make it current, then
draw or paint with it.

**To put another fabric in a place**, right-click it. **Open Fabric** shows a preview, with
**Info...** (the picture's size and colours) and **Color Edit**. Every patch that uses that
place changes to the new fabric.

The library has 250 patterns in three colourings each (`FAB001A`, `B`, `C`), 2 or 16 colours, in `C:\QUILTPRO\FABRICS`:

| Folder | What's in it |
|---|---|
| `FLORAL` | flowers and plants |
| `GEOMET1`, `GEOMET2`, `GEOMET3` | geometric and abstract |
| `NOVELTY` | animals and "conversational" designs |
| `STRPLADS` | stripes, plaids and argyles |
| `TEXTURES` | small textures |

Change folders with the Directories list in the box. Typing a path in Filename doesn't work:
it says "Can't Save: Illegal file name".

**Color Edit** (Fabric Palette Editor) recolours a fabric. Click a colour in the Bitmap
Palette, then one in the Color Palette, and watch the Sample. Reset starts again. **OK writes
the `.BMP` file straight away**, even if you then press Cancel in Open Fabric. To see 256
colours here the palette must be solid, not dithered.

**Your own fabric:** make a small picture in Paintbrush (under 1 inch) and save it as a `.BMP`
in the fabric folder. Don't use the names `FAB001` to `FAB750`. A 32 x 32 one-bit
bitmap made elsewhere loads fine. PCX can't be read, and the help says no 256-colour ones.

**The trap.** A project that isn't a quilt layout stores only the **place number** of each
fabric, 1 to 16. Open it later with other fabrics in the places and it looks different. A
quilt layout project also stores the 16 fabric file names, and puts them back when it opens.
To keep the places as they are for next time, use File > Save Settings.

The program doesn't print fabrics by themselves. The help says to copy to the clipboard and
print from Paintbrush.

## The screen, grid and zoom

**Options > Screen** (Screen Settings):

| Setting | Choices |
|---|---|
| Grid Type | Dots, Dotted, Solid, Isometric, None |
| Grid Size | 1/8 to 10 inches; 1/2 at first |
| Grid Angle | for the isometric grid; 60 at first |
| Grid Color, Screen Color | grids of 256 colours |
| Open Palette, Save Palette, Default Palette | see above |

The help says that with None, snapping to the grid still works, and that the grid is hidden
when you zoom out so far that the lines would be under 2 dots apart.

**The rest of the Options menu:** Show or Hide Fabrics, Tools, Patches and Ruler; Patch
Guidelines; Pen/Brush Settings; **Refresh** (redraw); Snap.

**Zoom**

| To | Do |
|---|---|
| zoom in, out | `>>` doubles, `<<` halves (also Zoom > In, Out). From 3% to 1600% |
| 100% | Zoom > Actual Size. An inch on the screen is 96 dots here |
| see everything | Zoom > Fit to Screen |
| zoom in on a part | Zoom > Magnify, click, stretch a box, click |

## Blocks

A **block** is what you repeat to make a quilt. Draw it at any size; you give its finished
size when you lay it out.

| Block menu | What it does |
|---|---|
| New | clear the drawing area |
| Open | open a block. The box shows a preview and the title. The block is **added to** what's already drawn, zoomed to fit, with the new patches selected. Choose Block > New first unless you want both |
| Save, Save As | write a `.BLK`, with a title of up to 29 characters |
| Template | print cutting templates. See [Printing](#printing) |
| Delete | pick a block, press Delete, answer Yes to "Are you sure?" It can't be undone |

The library has more than 250 blocks, in folders under `C:\QUILTPRO\BLOCKS`:

| Folder | Files |
|---|---|
| `FOUR` (four patch) | `BLOCK400` to `448` |
| `FIVE` | `500` to `544` |
| `SEVEN` | `700` to `713` |
| `NINE` | `900` to `967` |
| `HEXAGON` | `100` to `114` |
| `CURVED` | `200` to `206` |
| `APPLIQUE` | `300` to `306` |
| `MISC` | `600` to `607` |
| `STENCIL` | `800` to `837` |

Previews are in full colour, which the Read Me says is slow for curves. Untick "Color
Samples" in Preferences to get outlines instead.

In a quilt layout, Block > Save saves one block of the quilt. Tick "Selected Only" with that
block selected.

## Borders and sashes

A **sash** is the strip between blocks, with a small square (the corner) where strips cross. A
**border** goes round the outside, with its own corners. A pieced one is designed once and the
program repeats and turns it.

1. **Border > Design** (or **Sash > Design**). Give the Design Length and Width of one unit
   (4 and 1 at first).
2. You see three red outlines: an upright strip on the right, a lying strip along the bottom,
   and the corner square at bottom right.
3. Draw patches in them, as for a block.
4. **Border > Save** writes a `.BOR` (**Sash > Save** a `.SAS`).

**Fill the outlines.** When the quilt is laid out, the program takes the box round your
patches, not the red outline, and stretches that to the strip's size. A small patch in the
middle of the strip comes out filling it. The corner is turned to suit each corner of the
quilt.

Open, Save As, Template and Delete work as for blocks. There are 100 borders
(`BORD001` to `100`) and 5 sashes (`SASH01` to `05`). The help says `.BOR` and `.SAS` files
are alike apart from the extension.

The Read Me says that in a layout you can save just one section of a border (the lower right
corner section) or sash (the upper left one).

## Laying out a quilt

1. Draw or open a block, and **save it**.
2. Choose **Layout > Quilt Layout**.
3. Set Block Width and Height (in 1/4 inch steps), Blocks Across and Down (1 to 10),
   and tick Border and Sashing with their widths. The box says how big the quilt will be.
4. Press OK. The status bar now says **Layout Quilt**.
5. **Right-click the border** to choose a border, and then how to fit it. **Right-click the
   sash** to choose a sash.

With an unsaved block you get "Block Not Saved ... Click YES to go ahead and layout block.
Click NO to return to work area to save block."

If you give different widths and heights, a square block is stretched. All blocks are
the same size.

With nothing drawn, Quilt Layout gives empty frames. Right-click a frame to put a block in it.
A border or sash with no design is left as empty frames filled with the current colour.

### Which blocks go where

**Block Settings** (a button in Quilt Layout, or Layout > Block Settings):

| Choice | What it does |
|---|---|
| Single Block | the block you put in one frame goes in all |
| Repeating Sequence | with 2, the blocks alternate: one put in the first frame also appears in the third. Up to 9, and no more than the blocks across |
| Individual Blocks | only the frame you right-clicked is filled |

The help's advice for Repeating Sequence: a sequence as long as the number of blocks across
gives upright rows; with one more block across than the sequence you get diagonals; to
alternate two blocks, use odd numbers across and down.

**Border Fitting**, separately for Vertical and Horizontal sides:

| Choice | What it does |
|---|---|
| One per block | one border unit beside each block |
| As many as fit | as many units as fit at the design length |
| Specific Count | the number you give. Use the small arrows, as a typed number may not take |

**Set the fitting from the right-click on the border.** Changing it with the Border Fitting
button under Block Settings changes nothing, on screen or in the saved file. Right-click
the border, choose the border file again, and the fitting box follows. The help says that
reopening a border this way loses changes you painted on it.

Sashes are always one unit per block.

### Changing blocks in the quilt

Choose **Layout > Affect All Blocks** or **Affect Individual Blocks**. The status bar shows
which. A reopened project may come up as Individual.

Click a patch with **Single** to select its whole block. Clicking an empty part of a block
does nothing.

| To | Do |
|---|---|
| flip | select the block **first**, then press Flip Horiz or Flip Vert. In Affect All, every block flips |
| rotate | select, press Rotate, click the block, turn the dashed outline, click. It goes by quarter turns |
| swap two blocks | select one, press Move, click the block, move to the other, click |
| copy a block over another | select one, press **Copy**, **click the selected block again** to pick it up, move, click the destination |
| paint | Paint, pick a colour, click a patch. In Affect All, the same patch is painted in every block |

Refresh after these: the screen is often left with remains of the old picture.

**After swapping blocks, save, restart and reopen the quilt before you paint.** After swapping two,
painting in Affect All gives "Update QuiltBlockInfo: Nothing Found", twice over. Every block
looks painted, but the two that were moved are not painted in the saved project. Restarting,
reopening and painting again works.

**Check a copy of a block, too.** After several half-done copies, the status bar
can say "8 Selected", and the saved project then loses the patches of both blocks. On reopening,
other blocks fill the gaps. Save under a new name and reopen to check.

"Patch Paint: Nothing Found" also comes up if you paint empty space. The Read Me says that if
you can't paint patches in a layout, save and restart Windows.

The help says that with Affect All, each block flips and turns from its own current direction.
To line them all up again, right-click and reopen the block (you lose its painting).

### On Point

Tick **On Point** in Quilt Layout to set the blocks as diamonds, with triangles filling in
round them. Two by two blocks of 4 inches make an 11 1/4 inch quilt.

**The block must fill its square right into the corners.** The program turns your patches 45
degrees and stretches the box round the turned patches into the space. A block with empty
corners comes out as tall or flat diamonds. A library block that fills its square looks right.

The help, written earlier, says this version has no diagonal layout, and that blocks which
aren't square, or are on an isometric grid, must be laid out by hand: copy the block in Draw
Block mode as many times as you need. The help also warns that saving a large hand-made layout
as a block may run out of memory, and that a block saved as a project won't lay out properly.

While a quilt is drawing, a **Cancel Drawing** menu replaces the menu bar.

## Yardage

In a layout, choose **Layout > Calc Yardage** and then:

| Choice | Covers |
|---|---|
| All Except Backing | blocks, sashes and borders |
| Backing | the back of the quilt |
| Borders only, Blocks only, Sash only | that part |

A box asks for Seam Allowance (0.25) and Fabric Width (44 inches). The result lists, for each
colour or fabric, the number of patches and the yards, with the quilt's size, and has a
**Print** button. Backing says how much you need with vertical seams and with horizontal
seams.

The figures are tight. The help says to buy at least 1/4 yard more. They aren't saved in the
file.

## Printing

**File > Print** prints the drawing.

| Choice | What you get |
|---|---|
| Fit to Page (the default) | the whole drawing on one sheet |
| Actual Size | true size: a 1 inch square prints 1 inch. What doesn't fit is cut off |
| Multi-Page, with Actual Size | true size over several sheets |
| Scaled Print | the percentage you give |
| Selected Objects Only | just the selection |

**Setup >>>**, or File > Print Setup, opens the Windows printer's own box (paper, portrait or
landscape, copies). The drawing is moved to the top left of the page.

### Templates

A template is the shape you cut from cloth, with its seam allowance.

1. Open the block, border or sash.
2. Choose **Template** from its menu.
3. Give the finished size (Height and Width, and for a border or sash the Length), and the
   Seam Allowance (0.25).
4. To print only some patches, select them first and leave "Selected Patches Only" ticked.
5. Press OK. It prints.

You get a picture of the block with a letter on each patch, its name and size, and then each
patch at full size: a solid line at the finished size, which you sew on, and a dotted line the
seam allowance outside it, which you cut on. With an empty drawing it says "No patches
found".

**From a quilt layout** the sizes are already known. Turn on **Select > Patch Template**, click
a patch, choose Block (or Border, or Sash) > Template, and choose it again to turn it off.
The help says you may pick patches from only one block, border or sash at a time.

For appliqué, smooth out bumps in your curves first, or the cutting line comes out ragged. The help credits the quilting stencils to The Stencil Company.

## Appliqué and stencils

Draw the background square and the shapes on top of it, and use Edit > Priority to put the
background behind. The help says to untick **Fast Repaints** in Preferences for this, or the
background gets painted over the appliqué. Refresh puts the order right on screen too.

## Files

| File | Holds | Folder in `C:\QUILTPRO` |
|---|---|---|
| `.PRJ` | the whole project: a drawing or a quilt layout | `PROJECTS` |
| `.BLK` | a block | `BLOCKS` |
| `.BOR` | a border | `BORDERS` |
| `.SAS` | a sash | `SASHES` |
| `.PAL` | 16 colours | `PALETTES` |
| `.BMP` | a fabric | `FABRICS` |
| `QUILTPRO.INI` | your settings | `C:\QUILTPRO` itself |

A drawing with nothing in it can't be saved ("Can't Save: No patches to save").

**File menu:** New Project, Open Project, Save Project, Save Project As, Delete Project, Save
Settings, Preferences, Print, Print Setup, Exit.

The Open and Save boxes have Filename, Filter and Directory, a list of files and a list of
folders and drives. Save boxes also ask for a Title, and Open boxes show a preview and the
title. Type only a name in Filename, not a path. Names are DOS names of 8 letters or digits. Saving over
a file asks "File already exists: Do you want to overwrite ?". Delete Project asks "Are you
sure?" and can't be undone.

**Which files it opens.** The files of this version start with the letters `QULTVER5TY` and
the version number 3. A file with another start, or another version
number, gives **no error message**: you get an empty drawing or nothing happens, under that
file's name. Don't save over it. A `.BLK` renamed to `.PRJ` opens.

A quilt layout project holds its own copy of every patch, so it opens without the block,
border or sash files. It needs the fabric files for its fabrics.

## Preferences

**File > Preferences.**

| Setting | What it does |
|---|---|
| Color Samples | full-colour previews in Open boxes; off, outlines |
| Show Mouse Position | the pointer's position in the status bar |
| Dither Palette | dotted or flat colours |
| Draw Click/Move or Press/Drag | how you draw. In Press/Drag you hold the button from the first point to the second |
| Fast Repaints | off for appliqué |
| ATI Ultra Pro Painting | for that graphics card |

**Ok** keeps the changes for now. **Save** also writes them to `QUILTPRO.INI` for next time.

**File > Save Settings** writes everything as it is now: grid, colours, pen and brush, snap,
drawing mode, the 16 fabrics, the palette, the folders, and where the floating windows are.
Without it you get the defaults again next time:

| | Default |
|---|---|
| grid | 1/2 inch, solid, light grey, on a white screen |
| pen and brush | solid black outline, solid white fill |
| palette | `COLOR.PAL` |
| fabrics | the first 16 |
| drawing | click and move; fast repaint |
| mouse position | off |

To go back to the defaults after saving, delete or rename `C:\QUILTPRO\QUILTPRO.INI`.

## Keyboard and mouse

| Key | Does |
|---|---|
| arrow keys | move the pointer, a dot or so at a time |
| Return | left button |
| Home | right button, according to the help, but it doesn't act as one |
| Escape | Undo (the help doesn't mention it) |
| Delete | delete the selected patches |
| Alt | open the menus |

Keys may not reach the program while a floating window is the active one; click in the drawing
area first. You can draw with the keyboard alone, using the arrows and Return.

The **right button** also: changes a palette colour, opens the fabric box, chooses a block,
border or sash in a layout, snaps a point to a corner, and shows the Bezier "Controls" menu.

Exit with File > Exit, or by double-clicking the box in the top left corner. If it asks
about unsaved work, see [Read this first](#read-this-first) for what it then saves. Straight
after a save, New Project asked nothing.

## Help in the program

**Help > Contents** opens "Quilt-Pro Help", with Product Support, Tips and Hints, Manual
Update, Menu Commands, Keyboard Commands and Mouse Commands. Help on Help and About are the
other two entries. A printed User's Manual and an Addendum came with the program.

## What it's good at

Quick pieced blocks from ready-made shapes, a large library of blocks, borders and fabrics to
try together, and templates and yardage from the finished design. It is weak for exact
drafting: there's no typing of positions or sizes of patches, so you rely on the grid, the two
snaps and the guidelines. Curves and shapes that aren't square are harder to lay out.

The program is by Quilt-Pro Systems of The Colony, Texas, which the help calls a small family
business.
