# Using GFA-DRAFT plus 1.5E (Atari ST, 1987)

[![A wheelbarrow from the side](pictures/gfa-draft-plus-15e.png)](https://youtu.be/p_Rjgxcd7NA)

GFA-DRAFT plus is a 2D drafting program for the Atari ST: lines, circles, arcs, text, symbols, hatching, dimensions, ten drawing levels, and output to plotters and printers. The version box reads **Copyright © 1987: Kress & Nagengast, Version 1.5E**, "Worldwide distribution: GFA-Systemtechnik", "U.K. distribution: Glentop Press Ltd.", "compiled by ST-PASCAL plus". The disk's `VERSION` file calls it 1.5, dated 26/2/88.


There's a [film of drawing a wheelbarrow](https://youtu.be/p_Rjgxcd7NA) in it.

This guide describes 1.5E. The disk holds a short `README.DOC` but no full manual.

## Start the program

The disk (360 KB, single-sided) holds:

| File | What it is |
| --- | --- |
| `DRAFTPLS.PRG` | the program |
| `DRAFTPLS.INS` | plotter/printer command strings (set up for an HP 7475) |
| `CONFIG.PRG` | set-up utility for printer and plotter |
| `USRCHR.ASC` (folder) | the loadable third character set, one symbol file per character |
| `ASCII` | character data |
| `SPACE.000`, `SPACE.INF` | sample drawing (a space shuttle) |
| `README.DOC` | release notes |

Run `DRAFTPLS.PRG` on an ST with the high-resolution monochrome monitor (640×400). A 260ST needs TOS in ROM or a memory expansion. No key disk, password or serial number is asked for.

**Today:** Hatari with the free EmuTOS ROM works. Put the disk's files in a folder and use it as drive C:

```sh
hatari --machine st --memsize 4 --monitor mono --tos etos1024k.img \
  --harddrive /path/to/draftplus --auto 'C:\DRAFTPLS.PRG'
```

To capture plotter output from the serial port, add `--rs232-out plot.hpgl`; for the printer port, add `--printer print.out`. The README suggests mouse speed 2, set with the Control Panel accessory.

### The first file selector

The program opens with the GEM file selector, filtered to `*.0*`.

- Pick `SPACE.000` to see the sample.
- To **start an empty drawing**, clear the name (Esc), type a name that doesn't exist yet, such as `NEW.000`, and press Return. You get a blank sheet.
- **Cancel** here leaves the program.

Type the dot in every file name. `LINE.000` is right; typing `LINE000` makes a file with no extension.

## The screen

- **Menu bar:** Desk, Preset, Lines, Window, Symbols, Options, Image, File. A menu drops down when the pointer touches its title.
- **Top right:** the mode, for example `EDIT`, `LINE`, `WINDOW`, `COMMAND`, `HATCH`, `CIRCLE`. Watch it: it tells you what a click will do.
- **Cross-hair:** the drawing position.
- **Bottom line:** the coordinate mode and position, for example `Absolute X-POS: 79.50 Y-POS: 44.25 mm`. X grows to the right, Y upwards.
- **Scroll bars** move the view; each click on an arrow shifts it one step. The symbol in the bottom right corner reduces the picture by 3 for a quick look while the pointer is back on the drawing; click it again to restore.

There are no icon bars. Everything is in the menus or typed.

## Mouse and keyboard

| Action | Effect |
| --- | --- |
| Left click in `EDIT` | first point of a line (mode becomes `LINE`); each further click adds a segment |
| Hold the right button about a second | end the line, or leave a drawing tool (circle, rectangle, hatch and so on); a quick click often does neither |
| Hold left button and drag **from upper left to lower right** | select a window (mode `WINDOW`) |
| Typing in `EDIT` mode | puts the characters in the drawing at the cross-hair |
| Ctrl-A to Ctrl-N | characters 224–239 |
| Ctrl-Q | arrowheads on the line under the cross-hair |

Because typing in `EDIT` mode writes text into the drawing, don't type commands until the mode shows `COMMAND`.

## First drawing: a rectangle

1. Start the program and name a new file `NEW.000` in the selector.
2. Choose **Options > Commands**. The mode shows `COMMAND`. Move the pointer onto the drawing.
3. Type `M`, wait for the box `COMMAND : M` to appear, then type the rest and press Return:

   ```text
   MA 20,20;DA 80,20;DA 80,50;DA 20,50;DA 20,20
   ```

   A 60 × 30 mm rectangle appears.
4. Choose **File > Save image as** and enter `RECT.000`.
5. Choose **File > Quit**. The program asks **Save file** OK / Cancel; choose Cancel, since you have just saved (see the warning under **Files**).
6. Start again and pick `RECT.000` in the first selector. The rectangle is there.

To draw by hand instead: in `EDIT` mode click each corner in turn, click the first corner again, then hold the right button about a second (the mode returns to `EDIT`).

## Drag direction

For the circle, ellipse, ellipse segment, rectangle and window, hold the left button and move **right and down** from the start point (a circle can also be dragged level to the right). A drag upwards draws nothing and the mode drops back to `EDIT`.

## Typed commands

**Options > Commands** switches to command mode. The first key you type opens the command box; type the first letter, wait a moment for the box, then carry on, or a letter can be lost. Press Return to run it. Several commands go on one line, separated by `;`, but keep the line under about 45 characters: a longer one is cut off, which can end in the box `Object would leave drawing area` and a stray line. Coordinates are in millimetres at the normal scale, with `.` for decimals and `,` between the values. Choosing any menu item leaves command mode.

| Command | Meaning |
| --- | --- |
| `MA x,y` / `DA x,y` | move / draw to an absolute point |
| `MR dx,dy` / `DR dx,dy` | move / draw relative |
| `MP` / `DP` | move / draw by polar coordinates |
| `FD` / `BK` | forward / back (turtle style) |
| `TT` | set the angle |
| `LT` / `RT` | turn left / right |
| `PU` / `PD` | pen up / pen down |
| `TH t` | line thickness in mm, for example `TH 0.60` |
| `CI x,y,r` | circle with centre x,y and radius r. All three values are needed. |
| `CP text` | write text at the current position |

The program's help list also gives **Undo** to edit a command, **Ctrl-S** to save the command as a macro (`.MAC` file), **Ctrl-L** to load and run a macro, and variables `?0` to `?9`.

Negative coordinates are refused: `MA -20,-10` gives the box `Object would leave drawing area`. Negative relative steps such as `DR -40,-20` work. A circle reaching below or left of zero (`CI 0,0,20`) showed a quarter circle while it was typed, but the saved file held it far off the sheet, so it was gone after reopening (one try). Points beyond about 658 mm, as in `DA 1000,700`, are written wrapped round in the file, although the plot still ran toward them.

Units follow **Preset > Image**. At input scale 1:10 the bottom line shows `m` and typed values are metres (`MA 0.2,0.2` is 200 mm, 20 mm on paper). In inch mode it shows `Inch/10`, and a typed `10` came out as 20 mm on the plot.

Error boxes: `Write error` means a number in the command couldn't be read (check for a lost letter or a missing value). `Number of parameters passed` means a command got too few or too many values, for example `CI 20`.

## Drawing tools (Options menu)

| Item | How to use it |
| --- | --- |
| **Draw circle** | Hold the left button at the centre, drag right (or right and down) to the radius and release. Left-click to fix the circle, hold the right button to leave. The circle is stored as short straight lines (36 by default) with a centre mark. |
| **Draw ellipse** | Hold the left button at the **centre**, drag right and down: the distance across gives one half-axis, the distance down the other. Release (the ellipse shows in a dotted box) and left-click to fix it. |
| **Draw rectangle** | Hold the left button at the upper left corner, drag to the lower right corner, release, left-click to fix, hold the right button to leave. |
| **Draw circle segment** | 1. Hold left at the centre, drag to the radius, release. 2. Left-click to fix the circle. 3. Move to where the arc should start, hold left and drag to where it should end; the bottom line shows the angle, such as `270°`. 4. Release and left-click. |
| **Draw ellipse segment** | 1. Hold left at the centre, drag right and down (the two half-axes) and release. 2. Left-click to fix the ellipse. 3. Move to where the arc should start (a line follows from the centre), hold left and drag to where it should end; the bottom line shows the angle, such as `270°`. 4. Release and left-click; hold right to leave (mode `SEGMENT`). The arc runs clockwise from start to end. It is stored as short straight lines with a centre mark. |
| **Arc 3 points** | Left-click three points: start, a point on the arc, end (mode `3-POINT`). The arc runs from the first to the third through the second. |
| **Round corners** | 1. Choose the item: box `Radius of rounding` (0.1 to 99.0 mm, starts at 5.0); `OK`. 2. Click one line of the corner, then the other (mode `SOFTLINE`). The lines are shortened and an arc of short straight pieces joins them. |
| **Perpendicular** | A line at right angles to another. **Hold the left button on the reference line**, move to where the new line should end, release, then **left-click to fix it**; hold right to leave (mode `ANGLE`). The new line runs from the reference line to the pointer. Plain clicks draw nothing, and without the fixing click the line vanishes when you leave. |
| **Angle to a line** | A line at a set angle to another: box `Angle to line` (-90 to 90 degrees, starts at 90); type the value (Esc clears the old one), `OK`, then exactly as for Perpendicular. With `30` on a level line the new line rises at about 30° to the pointer. The value is kept for next time. |
| **Hatch** | Set the style first in **Preset > Hatching**. 1. Left-click **on a line** of the outline. 2. The program finds the closed shape, shows it dotted and asks **Polygon** `OK` / `cont`; choose `OK` (`cont` looks for another). 3. Left-click **on a line of the outline again**: the hatch is drawn. A box `Polygon formation not possible` may follow; press `OK`. A shape inside the outline is not left blank: the hatch runs straight across it. Hold the right button to leave. Any key stops a long search. |
| **Construction lines** | Thin reference strokes off a line: the same gesture (**hold on the line**, move, release, left-click; mode `DIM-HELP`). On a level line, the stroke runs straight down to a pointer below it. It is saved with the drawing, with width zero. Plain clicks draw nothing. |
| **Dimension** | Measures between **two lines** (mode `DIMENSI.`). 1. Left-click the first line; it turns dotted. 2. Left-click the second line: a dimension line with arrows is drawn between the two, through the spot you clicked. 3. Left-click where the figure should go. For a 60 mm wide rectangle, click the left side, the right side, then below: the figure reads 60. Picking the same line twice gives `0`. Set ends and decimals first in **Preset > Dimensions**. With **Manual entry** on, no figure appeared in one try. |
| **Commands** | Command mode, above. |
| **Entries** | Places labels, and can number them. Box `ENTRY`: two lines of text (Arrow Down moves between fields), a choice of **increment** or **constant**, and an `invisible:` field. `OK`, then each left click puts the text at the pointer (mode `ENTRY`); hold right to leave. With **increment**, `P1` gives `P1`, `P2`, `P3`; opening the box again then shows `P` without the number. With **constant** every click gives the same text. Text in `invisible:` does not show on the screen, and in one check it was not in the saved file either. |
| **Status** | Click a line (mode `STATUS`): a box gives `LINE: -1-`, its angle, its length x width, and its start point, for example `0.00°`, `40.00x0.3 mm²`, `20.00, 15.00`. Press `OK`, then hold the right button to leave. |

## Text

In `EDIT` mode, move the cross-hair to where the text starts and type. Or use `CP text` in command mode, which also keeps the spaces.

**Preset > Character set** sets:

- size: 1.25, 1.75 (normal), 2.50, 3.50, 5.00, 7.00, 10.00 or 14.00
- **Reflect character set**: On / Off
- **Rotate character set**: 0, 90, 180, 270
- **Character set** 1, 2 or 3, and the **Path 3.Character set** (normally `\USRCHR.ASC\`)

Set 3 is loaded from a folder with one `.SYM` file per character, so you can draw your own letters. Punctuation has fixed file names such as `EXCLAMAT`, `QUOTAT`, `PERIOD`, `COMMA`, `PLUS`, `MINUS`, `SLANT`, `COLON`, `OPENPARA`, `CLOSEPAR`, `QUESTION` and `MONKEY` (for `@`). Folder names for your own sets must not contain an underscore.

In `EDIT` mode, Return does not start a new line: it puts a character (code 236) into the drawing.

## Preset menu

| Item | Settings |
| --- | --- |
| **Image** | **Input scale** 1: (1 to 1000); **Catchment radius** in mm (0.5 to 99.0, normally 4.0), how close you must be to pick something; Show image **inv / norm**; **mm / ins.**; **Grid** On / Off; **Grid separation** 1, 2, 4, 5, 8, 10, 16, 20; **Level colours** for the ten levels |
| **Cursor** | cross-hair form `+` or `++`; co-ordinate display **Absolute / Relative / Polar**; **Step size** 0.25, 0.5, 1.0, 1.25, 2.0, 2.5, 4.0, 5.0 |
| **Dimensions** | **Dimension-end** arrow, cross or none; **Manual entry** On / Off (type the value yourself); **Decimal places** 0 to 3 |
| **Hatching** | two **spacings** (0.2 to 5.0, normally 3.0); two **angles** (−90 to 90, normally 45 and −45); **Single** `///` or **Double** `XXX` |
| **Sides to a circle** | **Corner points**, 3 to 180 (normally 36); `3` gives triangles, `6` hexagons |
| **Lines** | line style (solid, short dashes, long dashes, dash-dot); thickness 0.3 to 4.5 mm; **Help line** On / Off; **Width shown** On / Off; **Linecode** 1 to 8 |
| **Locking** | line locking, a check mark in the menu (no box), off at start. When it is on, a point clicked within a few millimetres of the **end** of a line jumps onto that end. A point near the middle of a line stays where you clicked it. |
| **Character set** | see Text |
| **Plotting**, **Printing** | see Output |

Thickness, style and other settings stay in force after **Delete image**, so check them before starting a new drawing. Thick lines look thin on screen unless **Width shown** is on.

## Lines menu

These work on lines already drawn. Choose the item, then click near the line or end you mean; the catchment radius decides what is picked. A picked line turns dotted, and the mode word shows which tool is active. Hold the right button to leave. Save first: there is no undo for these.

| Item | How to use it, and what it does |
| --- | --- |
| **Guide lines x** | Click: a reference line parallel to the x-axis appears right across the sheet at that height (mode `X-LINE`). Guide lines are saved in the drawing file. |
| **Guide lines y** | The same for the other direction. |
| **Break lines** | Click one line, then a line that crosses it. **Both** lines are split in two where they cross. |
| **Trim lines** | For two crossing lines: click the first on the part you want to **lose**, then the second on the part you want to lose. Both are cut back to the crossing, leaving a clean corner. |
| **Join lines** | **Avoid it, or save first.** In every try here (ends that stop short of a corner, two pieces in one straight line, two crossing lines) it removed both lines instead of joining them (seen in Hatari with EmuTOS). In a saved file, joining two pieces in one straight line had left one line with meaningless coordinates far off the sheet. |
| **Lengthen** | Click the line near the end you want to move, then click where that end should go. The line keeps its direction. If you pick it nearer the other end, that end moves instead. |
| **Parallel** | Click a line, then click where the copy should run. The original stays. |
| **Tangent** | Click a circle, then click a point outside it: a line is drawn from that point to touch the circle. |
| **Select** | Click a line (it turns dotted), then click somewhere else: a box is put round the line (mode `WINDOW`). Delete contents did nothing to a level line picked this way; drag a window round it instead. |

## Windows: working on part of a drawing

Leave command mode first (a drag does not select while the mode shows `COMMAND`). Hold the left button above and left of the objects, drag down and to the right until the dotted box surrounds them, and release. The mode shows `WINDOW` and the box stays. Now choose from the **Window** menu:

- **Delete contents**: erase what the window has taken.
- **Zoom contents**: despite the name, this **resizes the objects**, not the view. Box `Enter a value`, the window zoom factor (starts at 2.00, range 0.01 to 10.00); choose `OK`, then left-click to fix the result.
- **Rotate 90 degrees**, **Rotation in degrees**: turn anticlockwise. The second opens `Enter a value` (range -360 to 360) with `OK` and `Cancel`. Left-click to fix.
- **Stretch/compress**, **Skew**: the box closes up round the objects and shows a preview. Hold the left button at a corner of the box, drag, release, then left-click to fix. To stretch, drag the lower right corner (to the right makes the objects wider). To skew, drag the upper right corner sideways: the top slides across while the bottom stays.
- **Reflect in y-axis** (left and right swap), **Reflect in x-axis** (top and bottom swap): choose the item and left-click to fix.

**Where the result lands**

- After Zoom contents, Stretch, Skew and Reflect it has its lower left corner at the **lower left corner of the window**. Fit the box closely there, or the objects shift.
- After a rotation it has its lower left corner where the **pointer** was when you chose the item (for Rotation in degrees, when you clicked `OK`), so it can land far away or partly off the sheet. Select it again and drag it back.

These commands replaced the originals in every try, with the settings as they are at start.

**Moving and copying by hand:** hold the left button inside the box, drag it to the new place, release, then left-click to fix. With **Copy** checked the originals stay; with **Move** they go. Fix with the left click before anything else: holding the right button instead threw the moved objects away.

The lower part of the menu holds settings, shown by check marks:

- **Copy** (checked at start) or **Move**: for dragging the box, above.
- **Extract** (checked at start): the window takes only objects that lie wholly inside it; a line that crosses the edge is left alone. **Cut**: lines are cut at the edge of the box, and the part inside is taken.
- **Delete objects** (checked at start): unchecking it made no visible difference to Delete contents, Zoom contents, Rotate 90, Reflect or dragging with Move.
- Under the grey heading **Window manipulation**: **Text** and **Lines**, which kinds of thing the window acts on.

## Symbols

A symbol is a piece of drawing kept in its own `.SYM` file.

- **Store symbol:** select a window around the objects first, then choose the item and give a name such as `BOX.SYM`. Without a window nothing happens. The points are stored relative to the window's lower left corner.
- **Load symbol:** choose a `.SYM` file. The symbol appears inside a dotted box (mode `WINDOW`) and moves with the pointer; left-click to place it. Its stored lower left corner lands at the pointer. If a plain click leaves it in the bottom left corner of the sheet, hold the left button inside the box, drag it to the place, release and left-click.
- A placed symbol keeps its group through window Rotate, Reflect and Zoom contents. Stretch on one gave `Object would leave drawing area` (two tries). A symbol stored from a window that holds another symbol keeps it as a group inside its own.
- **Delete symbol:** pick a `.SYM` file, then confirm the box `Delete file`.
- **Rename symbol:** pick a file, then type the new name in the box `New file name`.
- **Function keys:** box "Symbols assigned to function keys", F1 to F10, to give them symbol files.

## Image menu

| Item | Effect |
| --- | --- |
| **Zoom work-window** | changes the view: box `Part image` with 8:1, 4:1, 2:1, 1:1, 1:2, 1:4, 1:8 |
| *Alterations to all of the image:* **Move image** | move everything: box `Enter a value` with `X-value` and `Y-value` in mm (-658 to 658, both start at 10); `OK` moves at once, up and right for positive values |
| **Delete image** | erase everything, after `Delete all the image` OK / Cancel |
| **Free image memory** | despite the name it only reports: box `Free memory` with a percentage, such as `100 %`; `OK` |
| **Zoom image** | resize the drawing itself: box `Zoom factor` (0.01 to 10.00, starts at 1.00). Press Esc to clear the value, type the factor, for example `2.00`, and choose `OK`. All coordinates are multiplied from the zero point, so a line from 20,15 now starts at 40,30 |
| **Rotate 90 degrees** | turn the whole drawing anticlockwise, at once. It can end up entirely off the sheet (a shape at 20 to 60 mm landed at x = -131 to -106), so save first; **Move image** brings it back |
| **Select level** | box `Selection of levels` with slots 1 to 10. Slot 1 is the open drawing. Click another slot to choose a file for it in the selector, then `OK` |
| **Show levels** | displays the chosen levels together, and they stay on the screen |

**Levels** are separate files, and the extension is the level: `HOUSE.000` is the first, `HOUSE.001` the second. To build a drawing on two levels:

1. Draw the second level on an empty sheet and **Save image as** `HOUSE.001`.
2. Open the first level, `HOUSE.000`, with the first selector or Read image.
3. **Image > Select level**, click slot 2, choose `HOUSE.001`, `OK`.
4. **File > Save image**, so that the choice is kept in `HOUSE.INF`.
5. Open `HOUSE.000` again and choose **Image > Show levels**. (Straight after step 3, Show levels still showed only level 1.)

What you draw while both are shown goes into level 1; `HOUSE.001` is not changed. Clicking a filled slot only opens the file selector again. If loading levels is slow, a RAM disk helps.

## Files

**Warning: Save image as does not change the name the program is working on.** Save image goes on writing to the file you opened (in the first selector, or with Read image). If you open `PLAN.000`, save as `COPY.000`, draw some more and choose **Save image**, the new lines go into `PLAN.000` and `COPY.000` stays as it was. To carry on in the copy, open it with **Read image**, or save each time with Save image as.

| Item | Effect |
| --- | --- |
| **Save image** | save under the name the drawing was opened with |
| **Save image as** | write the drawing under another name |
| **Read image** | first asks **Save file** OK / Cancel (OK saves the current drawing), then shows the file selector |
| **Delete file** | pick a drawing, then confirm the box `Delete file` with OK. Its `.INF` file stays |
| **Rename file** | pick a drawing, then type the new name in the box `New file name`. Only that file is renamed, not its `.INF` |
| **Print**, **Plot** | output, below |
| **Quit** | asks **Save file** OK / Cancel; Cancel leaves without saving |

Each save writes two files:

- `NAME.000`: the drawing, in blocks of 512 bytes
- `NAME.INF`: settings and file paths, as text. Keep it in the drive's **root directory** if you use a RAM disk; the README says it should not be in a folder.

Saving over an existing drawing keeps the old one as `NAME.BAK`. To recover it, rename it back to `NAME.000`.

Pictures from the older **GDA-DRAFT** are converted when loaded. There is no DXF, GEM or other exchange format in the menus; the way to get vector data out is the plotter output, which is HPGL.

The program keeps a work file, `GFADRAFT.$$$`, so the disk must not be write-protected.

## Output

### Plotter

**Preset > Plotting**:

- **Paper size** X and Y (10 to 1299), normally 401 × 274
- **Offset** X and Y
- **Zoom factor** 0.01 to 10.00
- **Image**: portrait or landscape
- **Width shown**: On / Off
- **Output to**: `RS232`, `Centro` (printer port) or `Disc` (a file)
- **Speed** 1 to 999
- **Level colours** 1 to 10: the pen for each level

Then **File > Plot**. The mode shows `HP 7475`. The program asks **Start plotter with or without paper change** (`with` / `without` / `Cancel`; any key breaks off). With RS232 or Centro, a **Next sheet** OK / Cancel box follows. With **Disc** there is no question about a name and no Next sheet: the file is written with the drawing's opened name and the extension `.PLT`. Serial plotters need XON/XOFF handshaking on.

The output is HP-GL for an HP 7475, with `Esc .` device control sequences in front and 40 units per millimetre. Disc and the printer port receive the same commands. Other devices are set up with `CONFIG.PRG`.

### Printer

**Preset > Printing**: paper size (normally 294 × 203.2), offset, **Printout from / to**, zoom, image orientation (two icons, upright or sideways; sideways is selected at start), width shown, **Output to** `RS232` or `Centron` (printer port, selected at start), print density (60, 120 or 240 across by 72 or 216 down) and a pen number for each level. Then **File > Print**: the mode shows `EPSON`, the box **Start printer with or without paper change** appears, and after the sheet **Next sheet**. The output is Epson-style bit graphics; with the settings at start the page comes out turned a quarter turn. The README says the routine for IBM-compatible printers was improved in this release.

## Traps

- Typing in `EDIT` mode adds text to the drawing.
- **Save image** after **Save image as** writes to the old file, not the new one.
- Perpendicular, Angle to a line and Construction lines need a hold on the line, not a click, and a left click to fix the result.
- **Join lines** removed both picked lines. **Image > Rotate 90 degrees** can throw the drawing off the sheet. Save first.
- After dragging a window to a new place, left-click before doing anything else.
- A window is only kept if dragged from upper left to lower right.
- Right-click does not leave command mode; choose a menu item.
- Settings survive **Delete image**.
- `CI` needs centre and radius: `CI 50,40,20`.
- File names need the dot.
- Cancel in the first file selector quits.
- Keep `.INF` files with their drawings.

## Differences from 3.13

If you find instructions for GFA-DRAFT plus 3.13, note that they don't fully apply here:

- 1.5E has **no tool icons** down the sides of the screen. Line style, thickness, character set, levels and grid are all set through menus.
- **File > Print** and **Plot** are built in, with their settings in **Preset > Plotting** and **Printing**. 3.13 runs separate printer and plotter programs.
- The **Preset** menu has Plotting and Printing and no Spline or Select levels entries; levels are under **Image**. There is no spline tool.
- **File** has no Save settings.
- **Options > Status** and **Entries** and the **Lines** menu are present in both.
- The drawing files differ: 1.5E files begin with the word `0040` hex, 3.13 files with `0060`, and the coordinates have a different zero point.

## The drawing file format

A `.000` file is a list of 6-byte records, three big-endian 16-bit words, padded to a multiple of 512 bytes. The first record is `0040`, then the number of records in use (header included), then usually the same number again. Bytes after the last record in use are leftovers.

**Points.** The first word is odd: bit 1 is move (0) or draw (1); bits 2-3 the line style (solid, short dashes, long dashes, dash-dot); bits 4-7 the width in steps of 0.3 mm (0 for construction and dimension lines); bits 12-14 the Linecode less one; bit 15 marks a guide line. The next two words are X and Y, 48 units per millimetre with zero at `8440` hex, on paper (the input scale is only in the `.INF` file).

**Text.** One record per character, first word even: bits 0-8 twice the character code, bit 12 reflected, bits 9-11 character set and rotation (0 set 1; 1 set 2; 2 set 3 or turned 270; 4 turned 180; 6 turned 90), bits 13-15 the size (0 = 1.25 up to 7 = 14.00 mm). Text entered with `CP` is followed by a record with code 20.

**Groups** open with `0004` and four bytes and close with `0000` and four bytes, and can be inside each other. The first byte is 2 for a circle (the second is its number of sides), 4 for a dimension figure, 5 for an Entries label; for a symbol the eight bytes are its file name.

Circles hold a centre mark (`0038`) and straight sides. Arcs, ellipses, rounded corners and hatching are only straight lines. A `.SYM` file starts with `0004`, has no `0040` header, and its points are measured from the stored window's corner, without the `8440` offset.
