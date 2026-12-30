# Using geoPaint 2.0 (GEOS 64, Commodore 64, 1988)

[![A wanted poster for a raccoon](pictures/geopaint-c64.png)](https://youtu.be/zz6crEnTOzs)

geoPaint is the drawing program of GEOS, the windows-and-icons system for the Commodore 64. It paints pixels on a page of 640 x 720: there are no objects to select afterwards, only the picture. Its own information box says: designed by Jim DeFrisco and Doug Fults, upgraded to V2.0 by Gia Ferry and Cheng-Yew Tan, copyright 1985, 1988 Berkeley Softworks. It needs a GEOS Kernal of version 2.0 or higher.

There's a [film of drawing a wanted poster for a raccoon](https://youtu.be/zz6crEnTOzs) in it.

## What you need and how to start

- A GEOS 64 2.0 boot (System) disk and a disk with geoPaint (usually the Applications disk).
- A joystick in **control port 1**. The joystick moves the arrow, the fire button clicks. (The boot disk also carries "comm 1351" drivers for the Commodore 1351 mouse.)
- Two disk drives make life much easier.

In the VICE emulator (x64sc): attach the System disk to drive 8 and a second disk to drive 9, both as 1541 drives with true drive emulation, set the joystick (for example the numeric keypad) on control port 1, then `LOAD"GEOS",8,1`. Loading is slow; warp mode (Alt+W) helps. **Leave VICE with Alt+Q or the Quit menu**, so that the disk images are written and closed.

GEOS basics: click a menu name to open it, then move down onto the item and click. A menu closes if the arrow leaves it. An icon is selected with one click and opened with a quick double-click. If a double-click is too slow, the icon's outline sticks to the arrow; click on empty space to let go.

## Make a drawing disk first

The supplied Applications disk is nearly full (about 5 Kbytes free), and geoPaint stops with "WARNING! Disk near full. Please move/delete files from disk to continue." Make your own disk:

1. Start GEOS with the System disk in drive A. Put a blank disk in drive B and click the B disk icon. GEOS says "This is a NON-GEOS disk / Convert it?"; click **YES**. (For a disk that was never formatted, the **disk** menu has **format**.)
2. Copy the printer driver: click the A icon to show the System disk, click the **MPS-803** icon in its window (it is selected), click it again (its outline follows the arrow), move onto the **B** disk icon and click.
3. Copy from the Applications disk. Put the blank disk (now converted) in drive A and the Applications disk in drive B, choose **disk > open** to make GEOS read the changed disk, and click the B icon. In the same way drag these onto the **A** icon:
   - **GEOPAINT** (required)
   - the fonts you want: California, Cory, Dwinelle, Roma, University, Commodore
   - **photo manager**, if you want photo albums
   - calculator and note pad, if you want them in geoPaint's geos menu

   California and Cory are on the first page of the file window; Dwinelle, Roma, University and Commodore are on the second (click the folded corner at its lower left). Copying takes a while. If a file is already there, GEOS asks "OK to overwrite?".
4. Put the System disk back in drive A and your new disk in drive B, then click the **A** icon and afterwards the **B** icon, so that GEOS reads both. If you skip this it still believes your disk is in A and asks "Please insert disk: ... In drive: A" (click **Cancel**).

With GEOPAINT, the driver, the photo manager and all six fonts the disk still has 80 Kbytes free. geoPaint and its documents are kept on the same disk; with one drive they must be (the program says "Both geoPaint and data file must be on the same disk in a one drive system").

## A first drawing

1. Open your disk and double-click **GEOPAINT**.
2. Click **Create**, type a name, press Return. (**Open** loads an existing document, **Quit** returns to the deskTop. In the name box, **Drive** switches to the other drive.) A name already in use gives "File exists, choose another."
3. Click the **rectangle** tool (left column, sixth button), click once in the drawing window for one corner, move, click for the opposite corner.
4. Click the **line** tool, click the start point, move, click the end.
5. Choose **file > update** to save.
6. Choose **file > quit**. The drawing is now a document on the disk; to open it again, double-click **GEOPAINT**, click **Open**, click the name in the list and click the **Open** button.

## The screen

- Menu bar: **geos, file, edit, options, fonts**, and the document's name at the right.
- Toolbox at the left: 14 tools, then **color** and **Undo**.
- Drawing window: a view of about 264 x 144 pixels of the 640 x 720 page.
- Below the toolbox: the current **pattern**.
- Panel at the bottom: options of the current tool, or a small map of the page showing where the window is. Click in the map and a small rectangle follows the arrow.

A newly opened document has the pencil selected.

## The tools

Two columns, top to bottom. For shapes you click twice; do not hold the button.

| Row | Left | Right |
|---|---|---|
| 1 | move window | box (select) |
| 2 | fill | spray can |
| 3 | ruler | line |
| 4 | brush | pencil |
| 5 | eraser | text |
| 6 | rectangle | filled rectangle |
| 7 | ellipse | filled ellipse |

- **Move window**: a four-arrow pointer appears in the drawing window. Push towards the part of the page you want to see, then click. The previous tool comes back.
- **Box**: click two opposite corners. See "Working on a selected area".
- **Fill**: click inside a closed area to fill it with the current pattern.
- **Spray can**: click to start spraying, move, click to stop.
- **Ruler**: click a start point and move. The panel shows X, Y and distance. Nothing is drawn; the next click ends the measurement. See "Measuring" below.
- **Line**: the same readout as the ruler while you stretch the line. See "Measuring". Lines come out in the current pattern, so choose solid black first; with a light or brick pattern a line can be almost invisible.
- **Brush**: click to put the brush down, move, click to lift it. It paints with the current pattern. Panel: **Mode** normal, black only, white only; **Pattern** normal or inverted. A fast move leaves separate stamps instead of a solid stroke.
- **Pencil**: the same, one pixel wide.
- **Eraser**: the same, a square that rubs out.
- **Rectangle, filled rectangle**: two opposite corners. The filled one uses the current pattern.
- **Ellipse, filled ellipse**: two opposite corners of the box around the ellipse.
- **Undo**: takes back the last operation (one step). Clicking it again does not bring it back.

While a line or box is waiting for its second point, or the pencil or brush is down, the pointer is kept inside the drawing window: finish with a click before you go to a menu or another tool. Otherwise your menu clicks draw on the page.

## Measuring

With the ruler or line tool the panel reads **Measure units:** **inches** or **pixels**, a **constrain** box, and X, Y and distance. An inch is 80 pixels (X 40 reads 0.5). The distance is not the true length: it is the longer of X and Y plus half the shorter (X 40, Y 38 reads 59, where the true length is 55).

## Patterns and brushes

Click the pattern box under the toolbox: 32 patterns appear in the bottom panel, two rows of 16 (the first two are white and black). Click one. It is used by fill, brush, line, filled rectangle and filled ellipse.

**options > change brush** shows 32 brush shapes: squares and round dots in four sizes, slanted, upright and flat strokes, dotted lines and a spray shape. Click one.

## Working on a selected area

Draw a box with the box tool. The panel reads **Edit mode:** move, copy, mirror x, mirror y, invert, rotate, clear.

- **mirror x, mirror y, invert, rotate, clear** act at once on the area inside the box.
- **move** and **copy** are for shifting or duplicating the area within the page; **move** is already marked when the box appears. The usual method is to click the mode, click inside the box to pick the area up, move, and click again to drop it. With a joystick in VICE the area was not picked up and a click outside only dropped the selection. **edit > cut** (or **copy**) and then **paste** does the same job.
- A click elsewhere in the drawing drops the selection.

## Cut, copy, paste, scaling and stretching

**edit > copy** (or **cut**) puts the selected area into a file named **Photo Scrap** on the disk; each new one replaces the last. To paste, draw a box with the box tool where the picture should go, then choose **edit > paste**. A dialog offers:

- **Stretched & Scaled to fit**: fills the box, changing the proportions if need be.
- **Centered in region**, **Scaled to fit**: going by their names, the scrap at its own size in the middle of the box, or resized to it with its proportions kept.
- **Pattern** (with arrows), **Smoothed**, **Transparent**.
- **OK** or **Cancel**.

This is how you resize or stretch part of a drawing. Messages from the program: "No scrap file on disk.", "Scrap is beyond V1.1".

## Text

1. Click the **T** tool.
2. Click two corners of a box that will hold the text.
3. Type. Return starts a new line.
4. Click outside the box to fix the text into the picture. After that it is only pixels.

While the box is open, the panel offers **plain text, bold, italics, underline, outline, reverse**, and the **fonts** menu offers the typefaces. **Style, font and size apply to the whole box**, not to single words; for a mix, make several boxes. Styles can be combined; plain text clears them. If a bigger size no longer fits the box, the lines that do not fit are not shown.

**fonts** lists BSW (the built-in font, marked * when current) and every font file on the disk. A font opens a list of its point sizes (California: 10, 12, 14, 18). "Sorry, font too large." means geoPaint cannot use that size.

## Colour

Choose **options > color on** (the item then reads **color off**), then click **color** in the toolbox. The panel shows two rows of 16 colours, labelled **paint** (the ink) and **canvas** (the paper), with a marker over the current one. Click a colour in each, then draw. With other tools, and when you open a coloured document, a single row of colours stays in the bottom panel. The C64's display gives each square of 8 x 8 pixels only one paint and one canvas colour, so new paint recolours what already lies in the same square.

## Pixel edit and grid lines

- **options > pixel edit**: a frame appears; move it over the part to magnify and click. The window shows the pixels enlarged, with a life-size view below. Draw with the pencil. **options > normal edit** goes back.
- **options > draw grid lines** puts a grid over the page. **options > erase grid lines** removes it, after "Warning: Data underneath grid line locations will be erased." Where your drawing crossed a grid line, a gap is left. Draw with the grid only if you can accept that.

## The menus

**geos**
- **geoPaint info**: version and makers.
- **photo manager, calculator, note pad**: the desk accessories that are on the disk. Each opens on top of your drawing.

**file**
- **close**: closes the document and returns to Create / Open / Quit.
- **update**: saves the document. Do this often.
- **preview**: shows the whole page in miniature; click **OK**.
- **recover**: throws away what was done since the last save.
- **rename**: for changing the document's name.
- **print**: prints the page.
- **quit**: closes the document and returns to the deskTop.

**edit**: cut, copy, paste (above).

**options**: pixel edit, normal edit, change brush, color on/off, draw grid lines, erase grid lines.

**fonts**: see "Text".

## Photo albums

The **photo manager** keeps many scraps in an album file. Choose it from the geos menu, then **Create** or **Open** an album. Its own **edit** menu has **cut, copy, paste, search, rename**: paste adds the current Photo Scrap as a picture ("photo #1", "1 of 1"), going by their names, copy takes the shown picture back into the scrap and the folded corner turns pages. Its **file** menu has **close** and **quit**; quit returns to your drawing.

## Printing

The printer driver selected on the deskTop is used (**geos > select printer**; its icon sits at the lower left, "MPS-803" at first). The driver file must be on a disk in a drive, or geoPaint says "Can't find printer driver." Then **file > print**; "Printing..." has a **Cancel** button. "Printer is inaccessable." (the program's spelling) means nothing answers.

**To a picture file with VICE**: turn on printer emulation for device 4 (IEC device, type "file system"), driver **mps803**, output **graphics**. On the command line: `-iecdevice4 -device4 1 -pr4drv mps803 -pr4output graphics`. VICE writes `print.dump000.bmp` in its current folder, 480 x 700, one pixel per drawing pixel, black and white. VICE needs its MPS-803 ROM file for this (some Linux packages leave it out; it is in the `data/PRINTER` folder of the VICE source). The MPS-803 is 480 dots wide, narrower than the 640-pixel page, so keep what you want printed in the left three quarters.

## Files

- A document is a GEOS file of class "Paint Image V1.1" (a VLIR file), on the GEOS disk. It holds only pixels and colours: compressed strips of 640 x 16 pixels, 45 of them for the page.
- **Photo Scrap** holds the last copied area; an album holds many.
- To move documents to another computer, use the disk image, or convert them with the GEOS "convert" program on the boot disk.
- Do not run `validate` from non-GEOS tools (for example `c1541 -validate`) on a GEOS disk: it damages GEOS files.

## Traps

- Nothing is safe until **file > update** (or close or quit).
- A full disk stops you from opening documents. Keep well over 15 blocks free: use your own disk.
- Erasing grid lines erases drawing under them.
- A style or font change restyles the whole open text box.
- Finish a pending line or box before going to the menus.
