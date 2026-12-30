# Using TurboDraw (EZCAD Rev 2.0) by Daytron Electronics (DOS, 1988-1990), shareware

[![One side of a hand sled](pictures/turbodraw.png)](https://youtu.be/1vijqAEjnTg)

TurboDraw is a small mouse-driven 2D drawing program for DOS: shapes, lines, curves, text, dimensions, symbol
libraries. It came from Daytron Electronics Inc., Richardson, Texas. The drawing program calls itself "EZCAD Rev2.0
(C)Copyright 1988,1989,1990" inside, and the manual uses both names. No version number appears on screen. The manual
(`TBDRAW.DOC`) is dated 09/09/89; `READ.ME` is newer and adds to it.

This guide is about the **unregistered shareware copy** (registration was $69).

There's a [film of drawing a hand sled side](https://youtu.be/1vijqAEjnTg) in it.

## What this shareware copy does not do

Several commands are in the menus but belong to the registered version. They do nothing, with no message:

| In the menu or help | What happens | Do this instead |
|---|---|---|
| the 23 fill patterns in Draw (right-hand columns) | nothing is drawn or saved | no fill; draw hatching by hand with lines |
| Config > **Grid** | no dots appear | read the X / Y figures at bottom left |
| Config > **Snap to grid**, key `G` | points are not snapped | the same; join lines by eye |
| Edit > **Trim** | nothing | delete the piece and redraw it |
| key `O` (relative coordinates) | display does not change | subtract coordinates yourself, or place a dimension |

The opening screen lists what registration added: "Grid, Snap to grid, Drag, Pattern fill, Stretch, Relative
coordinate, Angle, Trim, Partslist, AutoCAD drawing file read/write utilities". The programs for AutoCAD DXF
conversion (`DRWDXF`, `DXFDRW`) and parts lists (`DRWPAR`) described in `READ.ME` are not on the shareware disk.

## Running it today

It runs in **DOSBox-X** with `machine=ega`. Copy all the files into one folder, mount that folder as `C:`, and type
`DRAW`. DOSBox-X supplies the mouse driver. CGA and Hercules drivers are also on the disk. The manual asks for DOS
2.0 or later and at least 256K (640K recommended). On real hardware, load your mouse driver first; `EZMOUSE.COM` is a
substitute for Mouse Systems mice and for keyboard-only use. TurboDraw uses interrupts 60h-67h, which
can clash with other resident programs.

`DRAW` shows a DOS menu:

    1) Start drawing
    2) Run TBSYMB
    3) Configure
    4) Run Demonstration
    5) Print READ.ME file

Press `1`. A registration screen appears; press **Enter**. Its text stays in the drawing area until the screen is
repainted: choose Edit > Redraw, or type `c r y` (Config, cleaR, Yes).

## The screen and the mouse

The main menu is down the left: **Draw, Edit, Config, File, Style, Help, Library** (the last is cut to "Librar").
Under it is the sheet size, such as `11x8.5`, and while you point at the drawing, **X** and **Y** in inches. X is
measured from the left and Y from the bottom of the printable area.

| Action | Mouse | Keyboard |
|---|---|---|
| Select (choose, set a point) | left button | Enter or F1 |
| Cancel (leave a tool or menu) | right button | Esc or F2 |

Keys **D E C F S H L** open the seven menus. Inside a text menu, the capital letter in an item's name chooses it:
`c r y` clears the drawing, `f s` opens Save. **Keys act as commands whenever no prompt box is open.** Make sure the
box is there before typing a file name, or the letters will run menu commands, including clearing.

The cursor shows where you are: arrow = a menu; cross = marking a point; `[` = typing text; `?` = confirm.

**Keypad cursor keys** move the pointer 8 pixels, or 128 with Shift; Ctrl-E, S, D, X move it one pixel up, left,
right, down; Home, End, PgUp, PgDn jump.

**Pan:** push the pointer against a side of the drawing area (with a tool active) to see more of the sheet in that
direction.

## A first drawing

1. Start the program, press Enter, then type `c r y` to have an empty screen.
2. **Draw** > the top left icon (rectangle). Click one corner, move, click the opposite corner. Press the right button
   once.
3. **Draw** > the top icon of the second column (plain line). Click the start, click the end. Press the right button
   **twice**: once ends the line, once puts the tool away.
4. **Draw** > circle (first column, fifth icon). Click the centre, then a point on the radius. Right button once. A
   `+` marks the centre; it is part of the drawing.
5. **Draw** > **TEXT**. Click where the text starts, type `HELLO`, press **Ctrl-Z**, then the right button.
6. **File > Save**. At "Save file name:" type `first` and press Enter. You now have `FIRST.DRW`.
7. **File > Quit**, answer `y`. You are back at the DOS menu. Press `1`, Enter, then **File > Load**, type `first`,
   Enter. The drawing is back.

## Traps

1. **A right click on the main menu after drawing picks up what you just drew** as a dotted box. Click to drop it in a
   new place (as many copies as you like), or right click again and it is deleted. The manual calls this auto-delete or
   reposition. It works when the last menu used was Draw, Edit or Library; with something selected it only deselects.
2. **Line tools need two right clicks to leave, shape tools one.** One too many brings on trap 1.
3. **Colours add up instead of replacing** (see [Colours](#colours)).
4. **Changing the sheet size empties the drawing.** It asks "Drawing will be cleared, (Y/N)?" first. Choose the size
   before drawing.
5. **Exit with an unnamed drawing, then Esc, leaves without saving** (see [Quit and Exit](#quit-and-exit)).
6. **After Print or write Tif file the registration screen comes back.** Press Enter; your drawing is still there, and
   the output is finished.
7. **Load asks "Clear current drawing (Y/N)?"** when there is something on screen. `y` replaces it with the file; `n`
   **merges** the file into it, and the drawing then carries that file's name, so Exit would write the merged result
   over it. Save under a new name after merging.
8. Arrows, dimensions and circle centre marks are loose lines. Selecting one line of an arrow takes only that line;
   use select Object or select Section for the whole thing.

A click in the drawing area with no tool active reopens the last submenu (auto select).

## Draw

Draw shows a grid of 49 pictures, seven rows and seven columns, with no names. After placing a shape the tool stays
active, so you can place another. "Two corners" means click, move, click.

| Row | Column 1 (shapes) | Column 2 (lines) | Column 3 (curves) | Column 4 |
|---|---|---|---|---|
| 1 | rectangle: two corners | plain line: two ends | curve: start, control point, end | long wavy line |
| 2 | rounded rectangle: two corners | arrow at the end | half circle: start, end | wavy line |
| 3 | diamond: two corners | arrows at both ends | quarter circle: start, end | perpendicular |
| 4 | triangle: two corners | dot at the end | arc: centre, start, end | dimension |
| 5 | circle: centre, radius point | dots at both ends | curve with two tangents: four points | TEXT |
| 6 | ellipse: two corners of its box | open circle at the end | curve with arrow head: three points | horizontal-line fill |
| 7 | line of several segments | "hop": a line jumping over another | rounded corner (elbow): three points | vertical-line fill |

Columns 5 to 7 are 21 more fill patterns. All fills (and the two in column 4) are for registered copies.

- **Line of several segments:** each click adds a corner; right click ends it, a second right click leaves.
- **Hop** has a fixed size: one click places it.
- **Curve:** three clicks: start, a point on the curve, end. The curve passes through the middle point.
- **Half circle, quarter circle, arc** are drawn **clockwise** from start to end. For the arc, the second point sets
  the radius; a dotted full circle then appears as a guide and stays until the screen is redrawn.
- **Curve with two tangents:** four clicks: start, a point giving the direction at the start, a point giving the
  direction at the end, end. Nothing is drawn until the fourth.
- **Long wavy line** and **wavy line:** click any number of points, then right click twice. The long one is smoother
  and stays further inside your points.
- **Perpendicular:** click on a line, then click to set the length. The new line is at right angles to the first.
- **Dimension:** click the two ends. It draws `|<-- 1.94 -->|` with the measured length in inches. While you place it
  the angle and the X, Y distances are shown at bottom left. The number is ordinary text: it does not follow later
  changes, and you can change it with Edit text.
- **Fill**, in a registered copy, takes a click inside a closed area. "Leak detected, pattern fill
  aborted!" is its error message.

Circles can look slightly oval on an EGA screen shown without aspect correction; exported pictures have them round.

### Text

Click the start point and type. Enter starts a new line under the first. **Ctrl-Z** ends the block; then click for
another block or right click to leave. Backspace or Delete removes characters; typing always inserts; Ctrl-C abandons
the text; a block holds 256 characters including line breaks. The font size (small, regular, large) is
set in Style. Fonts are bitmaps and cannot be scaled; only characters 20h to AFh exist. The character
cells are .07 x .15, .12 x .25 and .2 x .3 inch.

## Edit

### Selecting

- **select elemeNt** (one line, curve, circle or text): click within half an inch of one of its points.
  A dotted box appears and the cursor becomes `?`. Click to accept, or right click to refuse. If another element
  shares the point it is offered next.
- **select Object** (a whole shape as it was drawn, such as all four sides of a rectangle): the same way.
- **select Section:** click two corners around the area. You return to the main menu with a dotted box.

A right click on the main menu deselects. While something is selected the program holds it outside the drawing; it is
put back when you use Deselect, another Select, or open Config or File. Dotted boxes vanish on a redraw.

### Commands

| Item | What it does |
|---|---|
| Edit text | Click near the start of a text block. The cursor appears at the start (the manual says end); arrow keys move it, typing inserts, Ctrl-Z finishes. |
| reduce: 70.7% / 84.7%, enlarge: 118.0% / 141.4% | Scales the selection about its centre. It stays selected, so repeat as needed. 70.7% twice is half size; 141.4% twice is double. |
| rotate X | Tilts about a horizontal axis: the selection's height shrinks. A dotted cross with two rays appears; move to set the angle and click. |
| rotate Y | The same about the upright axis: the width changes. For X and Y an angle under 180 degrees shrinks, over 180 expands. |
| rotate Z | Turns the selection flat on the page. |
| cHange style | Gives the selection the current line type. With nothing selected, first mark two corners. |
| Trim | Registered version only. It would move shared control points. |
| Cut | Removes the selection into the cut buffer. With nothing selected, asks for two corners first. |
| Paste | A dotted box follows the pointer; click to put a copy at its top left corner. Repeat; right click ends. |
| Move | Select, then click the new place. |
| delete Last obj | Removes the last shape drawn. Use it again for the one before. |
| Deselect | Puts the selection back into the drawing. |
| Redraw | Repaints the screen. Do this after deleting over other lines, or to remove guide circles. |
| edIt obj name | Gives the selection a name of up to 12 characters at "Object name:", and makes it one object. Select first. Enter keeps the offered name; Esc removes a name. |

The cut buffer is lost after another Cut or after a File or Config operation, and Reduce, Enlarge, Edit text and Move
also overwrite it.

**Dragging and stretching** (registered features by the opening screen): the help page says Ctrl shows the contents of
the dotted box and Alt stretches it.

## Config

Three columns: two of sheet sizes and one of tools.

**Sheet sizes** (inches, width x height). Choosing one clears the drawing (it asks first if there is anything to lose)
and shows the opening screen again.

| Landscape | | Portrait | |
|---|---|---|---|
| A | 11 x 8.5 (default) | A' | 8.5 x 11 |
| B | 17 x 11 | B' | 11 x 17 |
| C | 22 x 17 | C' | 17 x 22 |
| D | 34 x 22 | D' | 22 x 34 |
| E | 44 x 34 | E' | 34 x 44 |
| W | 14 x 11 (wide printer paper) | W' | 11 x 14 |
| W2, W3, W4 | 22, 33, 44 x 14 (long paper) | W2', W3', W4' | 14 x 22, 33, 44 |

The printable area is smaller than the sheet: A 10.5 x 8, B 16 x 10.5, C 21 x 16, D 32 x 21, E 42 x 32 inches. The E sheet is shown reduced on screen (the manual says to 70.7%; on EGA it looks half size) but prints
full size.

| Tool | What it does |
|---|---|
| Full view | A small reverse-video picture of the whole sheet at top left. Pan to remove it. |
| cleaR | Empties the drawing after "Drawing will be cleared, (Y/N)?". The cut buffer is kept. |
| border Lines | Draws a triple frame 0.8 inch in from the paper edge. |
| iNfo box | Draws a title block at bottom right with the sheet letter. Fill it in with TEXT. The manual's layout: company, project, size and drawing name, scale, date, sheet. |
| Grid, Snap to grid | Registered version only. Grid is a dot every 16 pixels, Snap works in 1/8 inch steps. |
| View = 1:1, vIew = 1/2, view = X 2 | Zoom. Halving and doubling add up, so two of 1/2 give a quarter. |

Border and title block are ordinary lines and text in the drawing. Draw them before anything else.

## Style

Items: **Small font, Regular font, Large font; sIngle, Double, Triple, dOtted, dasHed line; White, Blue, Green, Cyan,
rEd, Magenta, Amber.** A choice applies to what you draw from then on. The manual says an asterisk marks the current
choice; none is shown, so keep track yourself.

Number keys set line type and font together, at any time outside a menu:

| Key | Line | Text |
|---|---|---|
| 1 | single solid | regular |
| 2 | double solid | small |
| 3 | triple solid | large |
| 4 | dotted | |
| 5 | dashed | |

Plotters draw double and triple lines as single ones.

### Colours

Colours are **only for plotting**; the screen stays white. In this copy a colour choice does not replace the previous
one: it is combined with it (a binary "exclusive or"). The numbers are White 0, Blue 1, Green 2, Cyan 3, Red 4,
Magenta 5, Amber 6.

- Starting from white, you get the colour you pick.
- Picking the **same colour again** returns to white.
- Picking **White does nothing**.
- Blue, then Green, gives cyan (1 and 2 make 3). Magenta, then Green, gives number 7, which is not in the menu.

**The rule: go back to white before every new colour, by picking the current one again.** For a red line followed by a
blue one:

1. Style > **rEd**. Draw: red.
2. Style > **rEd** again. You are back to white.
3. Style > **Blue**. Draw: blue.

If you have lost track, leave the program and start it again: it starts in white.

**Pens:** with the plotter set up as an HP 7475A, white plots with pen 1, blue with pen 2, cyan with pen 4 and red with
pen 5: the pen is the colour number plus one. Set up as a 7510A, everything went to pen 1.

## Library

Library shows a grid of small symbols. Click one, then click where its top left corner goes. Symbols have a fixed
size; click again for more copies, right click once to leave. Once placed, a symbol can be selected as an object.

At start the grid holds `DRAW0.LBR`: electronic parts, logic gates, flowchart shapes and mechanical parts such as
screws. The manual mentions its organisation-chart box, floppy disk, queue and stack symbols. **File > load liBrary**
replaces the grid with another library; type the name without `.LBR`. On the disk:

- `ELEC.LBR`: electrical and logic symbols
- `FLOW.LBR`: ten flowchart symbols
- `MECH.LBR`: nine mechanical parts (screws, nuts, washers)

### Making your own library (TBSYMB)

1. Draw each symbol on its own, save it as its own drawing (for example `SYM1`, `SYM2`), and clear before the next.
2. Leave TurboDraw, and choose **2** (TBSYMB) from the DOS menu.
3. Press Enter at the opening screen. A box "Cannot load default library" may show; carry on.
4. `I)con or T)ext menu?` Type `i` for a grid of pictures or `t` for a list of names.
5. `Input file names..` Type a name or a pattern such as `sym*.drw`, Enter. Each symbol is drawn as it is read. It
   asks again; press Enter alone when done.
6. `Output file name..` Type, for example, `mylib.lbr`.
7. It reports `2 symbols found` and asks `How many icons per row(max.=16)?` Type a number and Enter. (For a text menu it
   asks for characters per field, fields per row and symbol names instead.)
8. In TurboDraw, **File > load liBrary**, `mylib`, then open Library.

A library is in fact a small program of drawing commands; it can also be written by hand in assembler.

## File

A name box already holds the drawing's current file name: press Enter to use it, or just start typing to replace it.
The current name is the one last loaded or saved.

Names are DOS names and may include drive and path. `.DRW` is added to drawing names and `.LBR` to library names if
you give no extension; end the name with a period for none.

| Item | Prompt and effect |
|---|---|
| Read into cut | "Load file name:". Reads a drawing into the cut buffer; a box appears, click to place it. |
| Write from sel | "Save file name:". Saves only the selected part. |
| write pcX file | Name; writes a `.PCX` picture, 1 bit, 768 x 448 pixels on EGA. |
| write Tif file | "Image file name:". See below. |
| load liBrary | Loads a symbol library. |
| Load | With a drawing on screen, first "Clear current drawing (Y/N)?": `y` replaces, `n` merges. Then "Load file name:". A merge keeps the current sheet size. |
| Save | "Save file name:". An existing file is renamed to `.BAK` first. |
| dIr | Lists file names and sizes over the drawing. |
| Del | "File to be deleted:". |
| Copy | "Source file name:", then "Destination file name:". |
| Print | See [Printing](#printing). |
| plOt | See [Plotting](#plotting). |
| Quit, Exit | See below. |

TurboDraw cannot read PCX or TIF files back.

### TIF pictures

Choose **write Tif file**, type a name, Enter. **The registration screen appears: press Enter**, and the file is
written. The result is a 1-bit TIFF of 1664 x 1272 pixels at 150 dpi, at most 14 x 11 inches of drawing.
It is sharper than the PCX, and circles are round.

### Quit and Exit

- **Quit** asks "Abandon drawing (Y/N)?". `y` returns to the DOS menu **without saving**.
- **Exit** saves and leaves. If the drawing has a file name (the one you last loaded or saved), it is written there
  without asking, and the old file becomes `.BAK`. If it has no name, "Save file name:" appears. **Pressing Esc there does not
  cancel the Exit: the program closes and the drawing is lost.**

## Printing

As shipped, only the screen driver is loaded and Print does nothing. Set up a printer first: choose **3 Configure** in
the DOS menu (see [Settings](#settings)). Then:

1. File > Print. The box reads "Device name: PRN".
2. Press Enter for the printer on the first parallel port, or delete `PRN` with Backspace and type a file name to
   print to a file.
3. When the registration screen appears, press Enter.

Esc or Ctrl-C aborts printing. A printed file is raw printer data: send it later with
`EZPRINT file LPT1`, not with DOS `PRINT`. A large drawing may give several files with rising extensions,
such as `SPOOL.0`, `SPOOL.1`. The last drawing printed is also kept in `EZCAD.TMP`. A serial printer
needs its speed set with `MODE` before starting. The 300 dpi LaserJet driver prints at half scale.

## Plotting

Set up the plotter in **3 Configure**: item 3 (plotter type), item 6 (model) and item 5 (port). All three matter:
with a plotter driver loaded but no model and port, Plot says "Device offline or not supported" and leaves an empty
file.

File > plOt shows "Device name: SPOOL.0". Press Enter to write the plot to the file `SPOOL.0`, or delete that and type
another file name (such as `drawing.plt`) or a port such as `COM1`. With an HP plotter the file is plain HP-GL text,
so this is also the way to get vector output into other programs, with no plotter at all. Send a saved plot later with
`COPY SPOOL.0 COM2` or `EZPRINT SPOOL.0 COM2`. Reset the plotter before plotting.

## Settings

Choose **3** in the DOS menu (it runs `INSTALL`):

    1) Video Display: EGA, CGA, MGC (Hercules), special
    2) Printer: Epson/IBM (9 pin, 24 pin, draft), Okidata, NEC, HP PCL 150 or 300 dpi,
                       Toshiba, generic 24 pin, QuietWriter, Tally, special, none
    3) Plotter: HP/GL, DM/PL, Sweet P / ComScriber I, special, none
    4) Mouse: Mouse Systems on COM1 or COM2, no mouse (cursor keys), installed by user
    5) Plotter port: COM1 to COM4, none of these
    6) Plotter model: (for HP) 7090A 7440A 7470A 7475A 7510A 7550A 7570A 7580A 7585A
                       7580B 7585B 7586B 7595A 7596A 7600E

Type an item number, choose, and press Enter alone to finish. It rewrites `DRAW.BAT` and `LOAD.BAT`. The new `DRAW`
menu also lists DXF conversion, text conversion and parts list items; their programs come only with the registered
version. PS/2 users choose CGA for MCGA and EGA for VGA.

To run from another folder: delete the `TBDRAW` line from `DRAW.BAT`, run `DRAW` in the program folder, change to your
working folder and start `TBDRAW` with its path.

## Command scripts (.CFG)

A plain text file of commands is run at start. It can set the sheet, load libraries or drawings, or run a
demonstration. Put one command per line:

    PSIZE=1
    LDLBR MYLIB.LBR
    END

From the DOS prompt in the program folder, `load draw tbdraw my.cfg` starts TurboDraw with `MY.CFG`.

| Command | Meaning |
|---|---|
| `\|text\|` | show a line of text in a dialogue box |
| `;` | comment |
| `@ x,y` | move the pointer (screen pixels, origin bottom left) |
| `PSIZE=n` | sheet: 0 A, 1 B, 2 C, 3 D, 4 E, 5 W, 6 A', 7 B', 8 C', 9 D', 10 E', 11 W', 12-14 W x2-x4, 15-17 W' x2-x4 |
| `LDLBR file`, `ADDLBR file` | load a library, or add one to the main menu (up to 11); give the extension |
| `LDFILE file` | load a drawing; give the extension |
| `MENU=n`, `SETMENU=n` | choose item n of the current menu (first is 0); preset the next choice |
| `SELECT`, `CANCEL`, `PAN` | press the buttons, or pan |
| `WAIT=n` | wait n tenths of a second or until a button |
| `WAIT SELECT`, `WAIT CANCEL` | wait for that button |
| `CLEAR`, `REFRESH`, `RESET` | clear the screen, repaint the drawing area, clear the drawing |
| `RETURN` | give control back to the screen before going on |
| `END` | end of the script |

The supplied `DEMODRAW.CFG` (DOS menu item 4) is a long example: a guided tour that you step through with Enter and
leave with Esc.

## Help

Help shows one page of single keys: 1 to 5 (line and font), `G` snap, `O` relative coordinates, Ctrl and Alt for the
dotted box, and "Type upper case letter" for menu items. `G`, `O` and Alt belong to the registered features.

## Files

| File | What it is |
|---|---|
| `*.DRW` | drawing: a 16-byte header and 16-byte records, one for each line, curve or text piece |
| `*.BAK` | the previous version of a drawing |
| `*.LBR` | symbol library |
| `*.CFG` | command script |
| `*.PCX`, `*.TIF` | exported pictures |
| `SPOOL.0` | default plot file |
| `EZCAD.TMP` | copy of the last printed drawing |
| `EZCAD.COM`, `TBDRAW.COM` | the program and its starter |
| `TBSYMB.COM`, `INSTALL.COM` | library builder, settings |
| `EGA.FNT`, `CGA.FNT`, `EPSON.FNT` | screen and printer fonts |
| `EGA.COM`, `HPGL.COM`, `EPSON.COM` and others | resident screen, plotter and printer drivers |

Utilities: `CVTOLD file.DRW` converts drawings and libraries from releases 1.0 and 1.1 to A1.0;
`FNTTXT EGA.FNT` turns a font into a text picture you can edit (useful for non-US characters) and `TXTFNT EGA.TXT`
turns it back; `EZPRINT` sends a print file to a port.

**Non-US keyboards:** TurboDraw assumes the US layout, so some keys give a different character.
