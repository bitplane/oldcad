# Using Autodesk Landscape 2 (DOS, 1993)

[![A house with a sun deck, a fence and the road, from above and from the side](pictures/autodesk-landscape.png)](https://youtu.be/qzcozW8sXKI)

Autodesk Landscape, Release 2, is one of the Autodesk Home Series programs from Autodesk Retail
Products of Bothell, Washington. It draws a plot, a house and a garden to real size, places doors,
windows, trees, sheds, pools and sprinklers from menus, fills areas with grass, brick or decking,
and prints the result. Inside it is Generic CADD: the title bar says GCADD, and its drawings are
Generic CADD 6.1 `.GCD` files. It also writes AutoCAD DXF and DWG.

Things that were only read about, and not tried, are marked *(not tried)*.

## What you need

- A PC with DOS and a hard disk. The installer asks for 9,000,000 bytes free; the program then
  takes about 6 MB.
- A mouse with its DOS driver loaded. The installer stops without one.
- CGA, MCGA, EGA, VGA or Hercules graphics. These notes are from VGA.
- The three installation disks, Disk 1 to Disk 3.

In DOSBox-X or DOSBox no mouse driver is needed: the emulator supplies one.

## Installing

1. Put Disk 1 in drive A:, type `A:` and then `INSTALL`.
2. Pick the drive.
3. Keep the folder `\LANDSCAP` or type another.
4. Pick your graphics card.
5. With VGA, pick a Black or Gray background.
6. Pick the units: **English (inches)** or **Metric (mm)**. This decides which symbols are
   installed and how you type lengths. These notes are from an English installation.
7. Change disks when asked, and press a key.
8. It ends with "Landscape is now installed!".

If the disks are folders in an emulator, mount one folder as a floppy
(`mount a FOLDER -t floppy`) that holds the files of all three disks. The installer knows the disks
apart by the small file `DISK.ID`: at "Disk 2", copy the `DISK.ID` of disk 2 into the folder, then
press a key, and the same at "Disk 3".

## Starting and leaving

    C:
    CD \LANDSCAP
    LANDSCAP

To leave: **FILE > QUIT**. It asks "Save current drawing? (Y/N)", then shows "Quit Continue >>":
press Q.

In DOSBox-X, click in the window so the mouse is captured, or set `autolock=false` in the `[sdl]`
section of the settings so the pointer moves freely.

## The screen

- **Top line:** "LANDSCAPE R2", then where the cursor is (HORIZONTAL, VERTICAL). While you draw it
  also shows the length of the line so far.
- **Middle:** the drawing. At the start it is about 63 feet wide, and 0,0 is at the lower left.
- **Right:** the menu. DRAW, CHANGE, TEXT, DIMENSION, FILE and ASSIST; SURFACES, SIDING and CHNG
  STYLE; SYMBOLS. Click a word to open its menu. **LANDSCAPE** on a menu goes back.
- **Bottom two lines:** what the program is asking for. Watch them.

If the side menu disappears, press Shift-F1 and pick your graphics name. *(not tried)*

## Giving points

| To | Do |
|---|---|
| Pick a place | click the left button |
| Snap to the nearest end of a line | click the **right** button near it (F10 does the same *(not tried)*) |
| Give a distance from the last point | type it and press Enter: `30',0` is 30 ft to the right, `0,-20'` is 20 ft down |
| Give length and angle | `10',<45` is 10 ft at 45 degrees, anticlockwise from the right *(not tried)* |

`'` means feet. A number without it is inches. `12'6` is 12 ft 6 in. Across comes first, then up.
Negative numbers go left or down. This works wherever a point is asked for, and it is the way to
draw exact sizes.

**Angle draw** is on when the program starts: lines, leaders and dimension lines can only go level
or upright. **F8** turns it off and on. Holding Ctrl turns it over for a moment. *(not tried)* With it on,
a typed or clicked slanting line is flattened to level or upright.

Angle draw also holds moves and copies to straight across or straight up.

A click on the drawing with no command chosen **starts drawing lines**. Each further click adds
one. Press **Esc** to stop.

## Keys

| Key | Does |
|---|---|
| F1 | help (F10 leaves it) |
| F2, F3 | undo, redo |
| F4 | zoom to a box you draw |
| F5 | see everything |
| F6 | zoom out to half size |
| F7 | redraw the screen |
| F8 | angle draw on or off |
| F9 | clean up where lines cross *(not tried)* |
| F10 | snap to the nearest point |
| F11, F12 | load, save |
| Shift-F1 | bring back the side menu |
| Esc | end a command |

The two-letter commands of Generic CADD do not work here: use the menus and the keys.

## A first garden plan

A plot 56 by 40 feet, with a house 30 by 20 feet. The word at the foot of a menu takes you back:
**SYMBOLS** from a group of symbols, **LANDSCAPE** (spelled LANDSCAP on the FILE menu) to the start.

1. Start the program.
2. **DRAW**, then **Rectangle** under SOLID. Click near the lower left corner of the drawing, then
   type `56',40'` and press Enter. That is the plot.
3. **Rectangle** again. Both corners are typed, each measured from the point before. Type
   `-43',-30'` and Enter (the house corner, 13 ft in and 10 ft up from the corner of the plot), then
   `30',20'` and Enter.
4. **LANDSCAPE**, **SYMBOLS**, **SWING DOOR**, **36"** under PLAN VIEW. Click the lower wall of the
   house, then click the same wall where the door is to go. The door opens the wall just to the left
   of that click. Press F7 if the wall looks ragged.
5. **SYMBOLS**, **WINDOWS**, **48" Plan**. Click the upper wall, then the place.
6. **SYMBOLS**, **DECIDUOUS**, **Style A** under PLAN VIEWS. Click **15'** on the size menu, then
   click in the garden. Do it again for a second tree.
7. **SYMBOLS**, **LANDSCAPE**, **SURFACES**, **Grass**. Click the four corners of a lawn clear of
   the house, click the first corner again, then click **Finish**.
8. **LANDSCAPE**, **TEXT**, **Medium**, then **Start Text**. Click where it begins, type
   `MY GARDEN`, press Enter.
9. **LANDSCAPE**, **FILE**, **Save**. Type `GARDEN` and press Enter. This makes `GARDEN.GCD`.
10. **QUIT**, answer N (it is saved), press Q. Start again, **FILE**, **Load**, type `GARDEN`,
    Enter, and Enter again.
11. To print: **Cntrl Prnt**, press 5 (Page setup), F (fit), Enter, then 1. See Printing, below.

Made a mistake? F2, or **ASSIST > Oops**.

## DRAW

| Command | What you give |
|---|---|
| SOLID Line | start, end. One line, then the command ends |
| SOLID Rectangle | two opposite corners |
| SOLID Circle | centre, a point on it |
| SOLID Arc | one end, a point on the arc, the other end |
| DASHED Line, Rectangle, Circle, Arc | the same, dashed |
| DASHED Contour | point after point, Esc to end. A green dash-dot-dot line for ground height. Turn F8 off first |
| Mark Crnrs | places a mark measured from a corner of the plot (see below) |
| Align Home | turns a house to lie along a line you pick (see below) |
| X Marker | places a mark at a distance from a point (see below) |
| Remove X's | removes all such marks |

**Mark Crnrs**, to put the house where you measured it:

1. "Click on property line": click the boundary you measured along.
2. "Snap to property corner": right click near the corner you measured from.
3. Move the mouse the way you measured along that line, type the distance (`13'`), Enter.
4. Move the mouse away from the line, into the plot, type the second distance (`10'`), Enter.

An X appears. Do it again for the other corner, then draw the house from the marks (right click
snaps to them).

**X Marker:** right click (or click) the point to measure from, move the mouse towards where the
mark should be, type the distance, Enter.

**Align Home:** click the line the house should follow, click two corners of a box round the house,
then click about its middle. It turns to the angle of the line. If it faces the wrong way, Oops and
click nearer the other end of the line, or turn it with Area Rot. *(not tried)* Symbols placed next may
come in turned by the same angle; put them right with HELP ALIGN.

After a dashed or contour line, lines drawn by plain clicking stay dashed until you use SOLID
**Line** again. *(not tried)*

## CHANGE

Text, symbols and dimensions are held by one point each. **Locators** shows these points as `*`
(they don't print). Pick such a thing by its point.

| Command | What you give |
|---|---|
| Locators | shows or hides the points |
| Erase Objt | the object. A rectangle is four lines, so one side goes |
| Area Erase | two corners of a box. Only what is wholly inside goes |
| Move Objct | object, from point, to point |
| Area Move | box, from point, to point |
| Copy Objct | object, from, to, number of copies (1 to 99), which are spaced evenly |
| Area Copy | box, from, to, number of copies |
| Area Rot | box, point to turn about, angle in degrees, anticlockwise |
| Stretch | a box round one end of some lines, from, to |
| Break | the line, where the gap starts, where it ends |
| Trim/Extnd | two lines: the first is cut or lengthened to meet the second. Repeat the other way round for a clean corner |
| Chnge Size | the object, then a number to multiply its size by: 2 doubles, .5 halves |

## TEXT

| Command | Does |
|---|---|
| Small, Medium, Large | height 12", 24" or 48", measured in the garden, not on paper |
| U-Pick | type any height |
| Start Text | click the start, type, Enter. One line each time |
| Edit Text | click the start point of a text, then type more at its end or rub out |
| Hand Write, Profesionl, Bold | lettering for new text and dimensions. Hand Write is the usual one |
| U-Show | show the angle of new text with two clicks |
| U-Pick (TEXT ROT) | type the angle, 0 to the right, 90 up |

Changes apply only to text placed afterwards. Small text can't be read with the whole plot on
screen: zoom in with F4.

## DIMENSION

Small, Medium, Large and U-Pick set the height of dimension lettering (and of text).

- **Horizontal, Vertical, Aligned:** first point, second point (snap with the right button). The
  program shows the length after `# =`; press Enter to take it, or type other words. Click where
  the dimension line goes, then press Enter again.
- **Area:** click the corners, press **Esc**, click where the figure goes, press Enter. It writes,
  for example, "340 sq ft". Curves must be followed with short straight steps, with F8 off. *(not tried)*
- **Point/Note:** type the note, Enter, click the thing, click where the note goes.
- **MEASURE Length, Angle, Area:** the answer is shown at the bottom; nothing is drawn.

A dimension that is stretched changes its number. An area figure does not: measure it again. *(not tried)*

## SURFACES

These fill an area that you click round. Click the corners, click the first one again, then click
**Finish** on the menu.

| Surface | Notes |
|---|---|
| Earth, Grass, Concrete | random pattern |
| Bricks, 2 X 4 Deck, 2 X 6 Deck | first asks "Pick Line": click a line that the pattern should run along |
| Preview | shows pictures of all the surfaces; click one. To leave, click the blank part at the right (Esc does not work) |

Boundaries are straight lines only. To give up, press Esc and then still click **Finish**, or some
settings stay changed. *(not tried)* A fill is one object. Large ones take a while to draw.

## SIDING

Patterns for the walls and roofs of a house seen from the side: **Wood 1, Wood 2, Brick, Cinder
Blk, Rock 1, Rock 2**, and under ROOFS **Wood Shake** and **Composite**.

1. Click the pattern.
2. All but the two Rocks ask "Pick Line": click a line the pattern should run along, such as the
   floor or the roof edge.
3. Click the corners of the area, then the first corner again.
4. Click **Finish**.

**Preview** shows pictures of the patterns to choose from.

## CHNG STYLE

Changes **every** door, garage door or window symbol of that kind in the drawing at once. Side
views change shape and colour; plan views only change colour *(not tried)*. It can take some seconds.

| Menu | Styles (press the capital letter) |
|---|---|
| Door | Wood, Plain, pAnel, Lite, Glass |
| Garage | Plain, Plain Windows, Short Box, Long Box, Cross |
| Window | Sliding, Plain, Double Hung, Double Hung Divided, Picture, pIcture Divided |

## SYMBOLS

Pick a symbol, then click to place it. **PLAN VIEW** is seen from above, **ELEV VIEW** from the
side (an elevation, a picture of a house front or back).

**Doors and windows** first ask "Pick Wall" (plan) or "Pick Floor" (elevation): click that line.
Then "Pick Location". The click is one end of the opening, not its middle. A plan door breaks the
wall line. If you don't pick a line, the symbol jumps to the last point entered. *(not tried)*

Which end of the line you click matters. **For elevation doors and windows, click a floor line
drawn from left to right near its right end.** Click near its left end and they hang upside down
below the floor.

While a symbol follows the cursor, the menu changes to **HELP ALIGN**. Use it as often as you like,
then click the place:

| Item | Does |
|---|---|
| Flip 180° | turns it round |
| <--Swap--> | mirrors it |
| Change Align | asks "Like what object": click a line, and the symbol takes its angle |
| 45° per Click | turns it 45 degrees anticlockwise |
| View Area, View Full, x 1/2 | change the view without losing the symbol |
| LAST MENU | goes back, after Esc |

| Group | Symbols |
|---|---|
| SWING DOOR | 30", 36", 42" doors; plan and elevation |
| SLIDING | 36", 48", 60", 72" sliding glass doors; plan and elevation |
| GARAGE | 8', 10', 16' garage doors; plan and elevation |
| WINDOWS | 24", 36", 48", 60", 72", 84" windows; plan and elevation |
| DECIDUOUS (leaf-shedding) | trees in styles A, B, C, D, plan and elevation; Dec Hedge; Grnd Cover |
| EVERGREEN | trees in styles A, B, C, D and a Palm, plan and elevation; Evg Hedge |
| SHRUBS | Dec a, b, c and Evg a, b, c; plan and elevation |
| IRRIGATE | sprinkler patterns: Full, 3/4, 2/3, 1/2, 1/3, 1/4 circle; Square; Cntr Strip, End Strip, Side Strip |
| YARD | Lawn Chair, Lounge, Picnic Tbl, Umbrella, Spa, Gazebo, Grill, Grnd Light (ground light), Car, Rect Pool, Oval Pool, Kidny Pool (kidney-shaped) |
| GAMES | Badminton court, Basketball key, Hoop, Deck Tennis, Horseshoes, Shuffleboard, Swing Set, Tennis singles and doubles, Tetherball, Volleyball |
| SHEDS | Flat, Gable and Gambrel (barn) roofs, each Plan, Front and Side |
| MISC | 1' and 9' Fence, 1' and 8' RR-Tie (railway sleeper), Brick Row, Rnd Stone, Hex Stone, Flagstone, Hose Bib (outside tap; click a wall), North Arow, Wind, Sunrise, Sunset |

**Sizes.** Trees, shrubs and sprinklers open a size menu first. Click a size, then the place, or
click the place at once for the usual size. The tree and shrub menu also has **Chng Align** and
**90°/Click**, for turning side views. A plan tree has its style letter in the middle.

| Kind | Usual | Choices |
|---|---|---|
| Trees | 5 ft across | 10, 15, 20, 25, 30, 35, 40 ft |
| Shrubs | 1 ft | 2 to 10 ft |
| Sprinklers (radius) | 10 ft | 5, 15, 20, 25, 30, 35, 40 ft |

For other sizes use CHANGE > Chnge Size. For a swapped sprinkler, choose Swap before the size.
*(not tried)* **Sym Prev** on each symbol menu shows pictures of that group.

## Units, scale, layers and colours

You draw at full size: a 30 ft wall is 30 ft in the drawing. Paper scale is chosen when printing.
Units are chosen at installation. The menus have no commands for units, layers or colours; the
program sets colours and line types itself.

## FILE

| Command | Does |
|---|---|
| Save | asks a name, writes `NAME.GCD` in the program folder. If it exists, it asks: O to overwrite, R to keep the old one as `.BAK` |
| Load | type the name, then Enter again for the insert point 0,0. It **adds** to what is on screen: Wipe Out first |
| Re-Name | changes the drawing's name in memory only *(not tried)* |
| Shop List | lists the plants and other marked symbols, to the screen or to a file |
| 3D Plan | opens the 3D viewer |
| DXF Save | writes an AutoCAD DXF |
| ACAD Save | writes an AutoCAD DWG |
| Quick Prnt | prints the whole drawing at once |
| Cntrl Prnt | the print menu |
| WIPE OUT | clears the drawing, after Y/N |
| QUIT | leaves the program |

**Shop List:** choose Screen, then click where the list goes. It becomes text in the drawing, at
the current text size, and is also written to `INVOUT.DOC`. Prices are left blank. Doors and windows
alone give an empty list. It is slow: wait, and don't type or click meanwhile.

## Files

| File | What it is |
|---|---|
| `.GCD` | the drawing (Generic CADD 6.1). Keep this one. Generic CADD 6 opens it |
| `.DXF` | AutoCAD R11/R12 DXF, which most CAD programs read. Symbols are blocks, sizes are in inches |
| `.DWG` | AutoCAD R11/R12 DWG |
| `.BAK` | the older drawing, if you chose R when saving |
| `LANDSAMP.GCD`, `LANDTUT.GCD` and others | drawings that come with the program |

A saved drawing keeps the name UNTITLED as far as DXF Save and ACAD Save are concerned: type the
name again. A DXF or DWG written by the program does not load back properly. *(not tried)* The program
`HOMECVT`, run from DOS as `HOMECVT -Iinput -Ooutput`, converts files, and `HOMECVT -C` sets how.
*(not tried)*

## Printing

**FILE > Cntrl Prnt** shows an output menu:

| Item | Does |
|---|---|
| 1) Start Printing | sends the page to the printer |
| 2) Port | COM1, COM2, LPT1 (the usual one), LPT2 or LPT3 |
| 3) Page size | length and width in inches, at first 10 by 8 |
| 4) Options | 1) Configure printer, 2) Number of copies |
| 5) Page setup | shows the sheet and the drawing on it |
| Esc | back to the drawing |

In **Page setup** press a letter, then Enter to accept:

- **O**rigin moves the drawing on the sheet.
- **S**cale asks "new scale 1:", the number of real inches to one inch of paper. `96` is 1/8 inch
  to a foot, `48` is 1/4 inch to a foot.
- **R**otate90 turns it.
- **F**it makes it fill the sheet. C**e**nter centres it.

**Quick Prnt** fits the whole drawing to the page and prints at once. *(not tried)* The printer drivers
include 9-pin, 24-pin, colour dot matrix, inkjet and laser types. As installed here it sent Epson
dot matrix graphics.

There is no "print to a file" item. In DOSBox-X you can catch what goes to the printer port with
these lines in its settings, which gives a file of printer codes, not a picture:

    [parallel]
    parallel1=file append:print.prn

## 3D Plan

**FILE > 3D Plan** saves the drawing as `3DTEMP.GCD` and starts the viewer.

1. "Identify Walls": click the lines that are walls, then Enter. Landscape draws walls as single
   white lines, so you choose them here.
2. The menu has FILE, VIEW (Floorplan, Overview, Eye-Level, and zooms), DISPLAY, ACTION (Look, Move,
   Circle, each left or right), COLOR and Quit.
3. **Quit**, then Q, returns to your drawing.

A window needs its wall to be one unbroken line, and must not stick out past its end. *(not tried)* If
the computer stops while 3D Plan is open, the next start asks "Restore session (Y/N)?".

## Settings and other files

- `CONFIG.EXE` changes the graphics card, printer and similar settings; `PLANSET.EXE` sets up 3D
  Plan, including wall height. *(not tried)*
- A gray background: `SET CADD_COLORS= 25h 25h 25h` in AUTOEXEC.BAT. *(not tried)*
- Remove any `CADD_INIT` or `CADD_FONT` setting left by Generic CADD.
- Windows 3.1: the makers advise against it; `.PIF` files are supplied. *(not tried)*

## Traps

- Clicking on an empty drawing draws lines. Esc stops.
- Slanting lines come out level: press F8.
- DRAW > Line with a typed first point: move the arrow over the drawing first. With the arrow left on the menu, the
  line started at 0,0 instead of the typed place (Rectangle didn't do this).
- Load adds to the drawing. Wipe Out first.
- Doors and windows without a wall jump to the last point.
- Elevation doors and windows upside down: click the floor line nearer its other end.
- After Align Home, new symbols may come in turned.
- Esc during a surface or siding still needs **Finish**.
- If you can't select a line for 3D Plan, two lines lie on top of each other: erase one. *(not tried)*
- Large fills and many plants make saving DXF take up to a minute.
