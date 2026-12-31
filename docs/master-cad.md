# Using Master CAD 1.00 (Atari ST, 1987)

[![A shelter for a ferry landing](pictures/master-cad.png)](https://youtu.be/PBkhLtAL9qI)

Master CAD is a drafting program for the Atari ST that turns flat drawings into simple 3-D models. You draw in plan or in an elevation, and every line you draw becomes a wall standing between two "limit planes" that you choose. Spin mode turns a profile into a round solid, and the 3-D part shows the model in perspective or parallel projection.

It was made by INDI C.A. of Caracas and published in English by MichTron. Programming and concepts: Jaime Jerez. User interface and concepts: Hernan Pisani. Printing program: Luis F. Alvarez. The printed manual also credits Rafael Santana for the plotting accessory, Thomas MacFarlane for the English version, Dr. Sebastian Alvarez for the Spanish revision, and Thomas L. Logan for the manual's design.

**The printed manual** (MichTron, 1987, 292 pages) can be found scanned at <https://www.atarimania.com/st/files/master_cad_michtron_manual.pdf>. The program's page there is <https://www.atarimania.com/games/atari-st-utilities-master-cad-27279>. This page describes version 1.00, disk files dated June 1988.

There's a [film of drawing a ferry landing shelter](https://youtu.be/PBkhLtAL9qI) in it.

## What you need

- An Atari ST with 1 MB of memory or more, monochrome or colour monitor. A second disk drive is recommended.
- Printers: Epson FX-80 compatibles, and other printers that have a GDOS driver. Plotters: Hewlett-Packard ColorPro, 7550 and 7580.
- The program comes on two disks. The first holds the drafting program `DESIGN.PRG`; the second holds the printing program `OUTPUT.PRG`, with GDOS and printer drivers.

### Running it in an emulator

It runs in **Hatari 2.6.1** with the free **EmuTOS 1.3** ROM, set to an ST with 4 MB and a monochrome monitor (640 x 400). The setup that works:

1. Copy the files of the first disk into a folder, and use the folder as hard disk C: (Hatari's GEMDOS drive).
2. Add from the second disk: `AUTO\GDOS.PRG`, `OUTPUT.PRG`, `PRINT.RSC`, `PRINTCOL.RSC`, `FX80.SYS` and `LJET300.SYT`.
3. Copy `HARDDRIV.E\ASSIGN.SYS` from the first disk over the `ASSIGN.SYS` in the top folder.
4. **Take `CONTROL.ACC` out of the folder.** With it the machine stays on the hourglass under EmuTOS and Master CAD never starts.
5. Start `C:\DESIGN.PRG` (double-click it, or give it to Hatari with `--auto`). Allow some tens of seconds for the drawing screen.

The manual's own advice for a real hard disk is to copy the disk contents to it, with `AUTO` and the `.SYS` files in the top folder of C: and the `.RSC` files there too.

## The screen

The whole screen is the drawing. **The menu bar is hidden while you draw: push the pointer against the top edge and it returns.** The menus are Desk, File, Control, View, Planes, Tools, Mode, Select, Process and 3-D. Messages such as `SET BASEPOINT` appear at the top.

The status bar at the bottom shows:

| Reading | Meaning |
|---|---|
| `VIEW:Plan`, `TOOL:Line` | the view and the drawing tool in use |
| `X: Y:` (or `Z:`) | where the pointer is |
| `DX: DY:` | distance from the last point, on each axis |
| `# UP:` `# DW:` | heights of the two limit planes (`FR:` and `BK:` in front view). The mark before each shows what is made: `#` walls (CUT), `/` a flat polygon on that plane (CONTAIN) |
| `D:` `A:` | distance and angle from the last point |
| `Mm:100%` | free memory. It is **not** millimetres: it drops as you draw |
| `Zm:100` | zoom, meaning 1:100 |

The default unit is **metres**. At the default zoom of 1:100 one metre is 20 pixels, and the point 0,0 is in the middle of the screen in plan view (in front and side views, at the bottom centre). X runs right, Y up the screen in plan, Z is height.

## Mouse and keys

- **Click, move, click.** Lines and boxes are not dragged.
- **Right button:** cancels a point you have set, ends a Polyline, closes a Polygon, and finishes a selection. If one right click does nothing, hold the button a moment longer, after the screen has finished redrawing.
- **Control-click:** type coordinates instead of pointing (see below).
- **Shift:** switches grid snap off or on while you draw.
- **Right button during a redraw or a screen save** interrupts it, and during an arc it swaps clockwise and counterclockwise.
- While the program is redrawing, the status bar is blank and clicks are lost. Wait for the readings to come back.

## A first drawing

This makes two boxes and a round wall, looks at them in 3-D, and saves them.

1. Start the program. The tool is Line, the planes are at 0 and 3 metres.
2. **Control > Grid**, press **SNAP ON/OFF** so that it is highlighted, then **OK**. Points now land on whole metres.
3. **Tools > Rectangle.** Click where the status bar reads X -6, Y 3, move to X -1, Y 0, click. This is a box 5 x 3 metres and 3 metres high.
4. **Tools > Regular Polygon(circle).** Click the centre at X 4, Y 0, move until `DX` and `DY` both read 2, click. You get an 18-sided ring of walls.
5. **Select > Objects**, click on a side of the rectangle (small triangles mark its corners), then press the right button.
6. **Process > Copy.** Click a corner of the rectangle, then a point 6 metres below it. The copy is now the selected one.
7. **3-D** (at the right of the menu bar) **> OPEN**. You see the model in wire frame. In the new menu bar, choose **VIEWPOINT > Combined**: in plan (shown at half scale) click where you stand, say X 0, Y -16, then click straight above that to look north. In the front view click your eye height, about `Z:` 2, then a point level with it to the right. **VIEWMODE > Filled Planes** shades the faces. It draws slowly: wait for it to finish before using the menu.
8. **2-D > OPEN** returns to drawing.
9. **File > Save as.** Press **Esc** to empty the name box, type `C:\FIRST.OBJ`, and press **OK**.
10. To get it back after starting the program again: **File > Open**, then choose `FIRST.OBJ`.

## Tools menu

A tool stays chosen until you choose another, except where noted. All of them draw walls between the current limit planes (or, in Spin mode, round solids).

| Tool | How |
|---|---|
| **Line** | click the start, click the end. Right button drops the start point |
| **Rectangle** | click one corner, click the opposite one |
| **Regular Polygon(circle)** (`Circ.`) | click the centre, move, click. `DX` and `DY` are the two radii: equal for a circle, unequal for an oval. The number of sides is set by Control > Spin Step, 18 to begin with |
| **Polyline** (`Pline`) | click point after point; right button ends it, leaving it open |
| **Polygon** (`Pgon`) | the same, but the right button joins the last point back to the first |
| **Clockwise Arc** (`CW.A.`), **Counterclockwise Arc** (`CC.A.`) | see below |
| **Text** | see below |
| **Dim** | see below |

**Arcs.** Click the first point of the arc, then its centre. The box **Angle Selection** opens with CLOCKWISE, COUNTERCLOCKWISE, a degrees field and **GRAPHIC MODE**. Either type the angle (rub out the old figures with Backspace, then type, for example `90`, and Return), or press GRAPHIC MODE and click where the arc is to end. The arc is made of straight pieces, set by the Spin Step (20 degrees each at 18). Afterwards the tool is Polyline, attached to the end of the arc: press the right button to let go.

**Text.** Type the line (35 characters) in the `TEXT:` box at the bottom and press Return, then click at `SET BASEPOINT`. The box keeps the line you typed last: press Esc to empty it, or the new words are added to the old ones. The text **starts** at that point and runs to the right (the manual says the point is the lower right corner, which is not what version 1.00 does). The letters are stroke lettering built from walls like any other lines, and no size setting was found: at 1:100 they are small. The tool is Polyline afterwards.

**Dim.** The box **Dim Type** shows three pictures: end ticks, arrows (the default), and crosses with arrows. Choose one and OK. Click the first point, then the second at `SET SECOND DIM POINT`. With arrows you get the distance with two decimals over an arrowed line between the two points. Dim stays chosen; the right button drops a half-set dimension.

## Planes menu: the two limit planes

Everything you draw is stretched between two limit planes. To begin with they are horizontal, at 0 and 3 metres. **File > New** restores that.

- **Normal** sets two planes parallel to the screen you are working on. In plan view the screen changes to the front view with `SET CUT PLANES`: a dashed level line follows the pointer. Click the first height, then the second. Then the box **Planes Mode Selection** opens (see Mode). In a front or side view the planes are set in plan in the same way.
- **Front Angled** sets sloping planes, for a roof for example. It is available from plan, left and right views. The front view appears; define **each** plane by clicking **two** points of its line, first one plane, then the other. Walls drawn afterwards have sloping tops or bottoms, and the height readings change as the pointer moves along the slope.
- **Side Angled** is the same seen from the side; it can be used from plan, front and back views.
- **Plan Angled** sets upright planes at an angle, from the front, back, left and right views only; it is grey in plan view.

Note where your pointer is before clicking: the heights are read in the status bar (`Z:`).

## Mode menu

### Planes: which faces are made

The box **Planes Mode Selection** appears after setting planes, and when you choose **Mode > Planes**. In plan view its buttons are **CUT**, **HI-CONTAIN** and **LOW-CONTAIN**; in front view they are **CUT**, **BACK-CONTAIN** and **FRONT-CONTAIN**. CUT is on to begin with.

The buttons are switches that can be combined, so pressing HI-CONTAIN while CUT is lit gives both. With all three off, what you draw is not made at all: the line vanishes and nothing is saved. **File > New** switches back to CUT alone.

| Setting | What a drawn shape becomes |
|---|---|
| CUT | walls between the two planes, no floor or lid |
| HI-CONTAIN | a flat polygon on the nearer (upper) plane only |
| LOW-CONTAIN | a flat polygon on the farther (lower) plane only |
| HI + LOW | a polygon on both planes, no walls |
| CUT + HI-CONTAIN | walls and a lid |
| CUT + LOW-CONTAIN | walls and a floor |

In a CONTAIN setting a Polyline behaves like Polygon; use Line for single lines on a plane. Press CUT to switch it off if you want a flat polygon only.

### Spin: round objects

**Mode > Spin** opens **Spin Selection**: **360 SPIN**, **Clockwise SPIN**, **CounterCW SPIN**.

- **360 SPIN:** click the centre of revolution at `SET REVOLUTION CENTER BY CURSOR` in plan. The screen changes to the front view with a dash-dot axis. Draw a profile with any tool: a rectangle beside the axis becomes a ring. A message `CREATING SPUN OBJECT` appears while it is built. Choose View > Plan to see the circle from above.
- **Clockwise / CounterCW SPIN:** click the centre, click the starting direction at `SET INITIAL ANGULAR POSITION`, then give the angle in the **Angle Selection** box (type the degrees, or GRAPHIC MODE and click the end direction). Then draw the profile. A 90 degree spin at Spin Step 18 has five segments, and the two ends are left open.

Each tool used in Spin mode makes one separate object. Set **Control > Spin Step** before drawing to change the number of segments. To return to flat drawing choose **Mode > Planes**.

## View menu

**Plan** (from above), **Front**, **Back**, **Left**, **Right**. The same model is shown from that side, and you can draw in any of them: the limit planes then lie front and back, or left and right. In front view a box drawn in plan shows as a rectangle 3 metres high.

## Select menu

Every command in the Process menu acts **only on what is selected**. Small triangles mark selected points.

There are three kinds of thing: **points**; **elements**, which are the single lines or faces; and **objects**, which are what one tool drew, or what Group joined.

| Command | How |
|---|---|
| **Points** | click two corners of a box around the points; repeat as wanted; right button to finish |
| **Elements** | click on each line or face; right button to finish |
| **Objects** | click on any side of each object; right button to finish |
| **All** | selects everything at once |
| **Deselect Points / Elements / Objects** | the same actions, taking things out of the selection |
| **Deselect All** | nothing stays selected |
| **Reselect by Element** | the manual does not explain it, and with one side of a rectangle selected it made no visible change |

While the message `SELECT ... AND PRESS RIGHT BUTTON TO CONTINUE` is showing, the menus do not work: finish with the right button first.

Selecting only some points and moving them **stretches** the shape. Selecting one element and moving it pulls that side away from the rest.

## Process menu

| Command | What to do after choosing it |
|---|---|
| **Group** | nothing: the selected things become one object |
| **Move** | click a base point, click where it goes |
| **H-Flip**, **V-Flip** | a dashed upright or level axis follows the pointer (`SET FLIPPING AXIS`); click |
| **Copy** | base point, new point. The **copy** is left selected, not the original |
| **Rotate** | click the centre, then give the angle: CLOCKWISE or COUNTERCLOCKWISE and degrees, or GRAPHIC MODE (click a start direction and an end direction) |
| **Copy Rotate** | the same, keeping the original |
| **Proportion** | `SET PROPORTION CENTER`, `SET INITIAL PROPORTION`, `SET FINAL PROPORTION`. X and Y are scaled separately, by the ratio of the distances from the centre |
| **Copy n** | base point and new point give the step; then the box "Copy N Comand" (so spelt): click the `Number:` field, Esc, type the number (`003`), and click **OK** with the mouse. **DW** also steps each copy away from you, set with two clicks in a second view |
| **C Rotate n** | centre, angle, then the number of copies, each turned by the same angle again. DW as above |
| **Export** | box **Export Setting**: EXPORT TO CLIPBOARD or EXPORT TO DISK (see Files) |
| **Delete** | warns `This Operation Will DELETE the selected items`: CONTINUE or CANCEL. There is no undo command in any menu |
| **Show Area** | shows, for example, `AREA: 12.00 Mts2` in the status bar; left button to continue, right to leave. It works on a **polygon**, that is one drawn with a CONTAIN setting or one that shows shaded in Filled Planes. Select all its points first. On plain CUT walls nothing appears |
| **Texture** | box **Shade Selection** with eight fills from white to black and MASTER SHADE; sets how selected polygons look in Filled Planes |
| **Color** | greyed on a monochrome screen |

A thing can be rotated only if all its points are selected.

## Control menu

| Command | What it does |
|---|---|
| **Zoom** | box **Zoom Selection**: 1=5, 10, 20, 25, 50, 100, 200, 500, or press **ZOOM** and type 1 to 1000. Zoom out before drawing big things, and save first: a point thousands of metres off the screen gives `Floating point overflow`, and its only button, **Abort**, loses the drawing. At 1:100 a line from 1000 to 3000 did it. After OK, a dashed frame may ask you to `SET NEW SCREEN CENTER`: click. Zoom and Screen Center can be used in the middle of a tool |
| **Grid** | box **Grid Setting**: GRID ON/OFF, SNAP ON/OFF, and the spacing `H:` and `V:` (1.0000 both). The grid is on and snap off to begin with |
| **Units** | **METERS** (default), INCHES, cm., mm. |
| **Origin** | `SET NEW ORIGIN`: click the point that is to be 0,0 |
| **Reverse Screen** | white on black, and back |
| **Screen Center** | a dashed frame shows the new screen; click to move there |
| **Spin Step** | box **Step Selection**: `SPIN STEP:18` and `POLIGON STEP:32`, with buttons STANDARD (18), TRIANGLE, RECTANGLE, PENTAGON, HEXAGON, HEPTAGON, OCTAGON. It sets the sides of Regular Polygon, of arcs and of spun objects. The shape buttons may change only the polygon: look at `SPIN STEP` afterwards, and type the number there too if you want a spun object to match (OCTAGON leaves it at 18). A number from 3 to 99 can be typed |
| **Rulers on/off** | rulers along the top and left edges, and a dash-dot cross through the origin |
| **Keyboard Input** | makes typed coordinates the way of entering points, instead of the pointer |
| **Color** | greyed on a monochrome screen |

### Typing exact coordinates

Hold **Control** and click while a tool or command is waiting for a point. A panel opens at the bottom with `X:` `Y:` (filled in with the point you clicked), `DX:` `DY:`, `DI:` (distance), `AN:` (angle), **OK** and **GRAPHIC**. Click in a field, press Esc to empty it, type the value, and press OK. For a second point, the `DX`, `DY` fields are measured from the first one. Example: X 2, Y 3, then DX 5, DY 2 gives a line from (2,3) to (7,5).

## 3-D

Choose **3-D > OPEN**. The menu bar becomes Desk, FILE, VIEWPOINT, VIEWMODE, PROJECTION and 2-D, and the model is drawn as a wire frame. **2-D > OPEN** goes back. The FILE menu here has the same commands as in drafting.

**VIEWPOINT**

- **Horizontal:** in plan, click where you stand (`SET HORIZONTAL VIEW POINT`), then the direction you look (`SET HORIZONTAL VIEW ANGLE`).
- **Vertical:** in front view, click your eye height (`SET VERTICAL VIEW POINT`), then the angle up or down.
- **Combined:** both, one after the other.
- **Autoview:** picks a viewpoint itself. It does not always get a small model wholly on the screen.
- **Lens:** box **Lens Selection**: NORMAL (like a 55 mm camera lens), WIDE ANGLE (28 mm) and NARROW ANGLE (75 mm). Use WIDE ANGLE if part of the model is cut off.

**VIEWMODE > Filled Planes** shades the faces and hides what is behind them.

**PROJECTION:** **Perspective** (default) or **Parallel**. With Parallel you can get flat elevations: stand square to a side, with level view angles, and turn on Filled Planes. A viewpoint on a 45 degree line gives an oblique view.

## File menu

| Command | What it does |
|---|---|
| **New** | empties the drawing and restores the default settings. Warns `This Operation Will REMOVE YOUR CURRENT WORK FROM MEMORY` |
| **Open** | loads an `.OBJ` drawing, replacing the one in memory. The manual says it also restores the default settings, but in version 1.00 the limit planes and CONTAIN setting stayed as they were: use New first if that matters |
| **Append** | adds an `.OBJ` drawing to the one in memory. The added part comes in selected, ready for Move. If memory runs out, only part is loaded |
| **Import** | adds what was last exported to the clipboard. In version 1.00 it arrives at the **same coordinates** it had, and **not selected** (the manual says selected, in the middle of the screen). If nothing was ever exported you get a TOS error |
| **Save** | saves at once, without asking, under the name already used |
| **Save as** | asks `Please type the new filename.` |
| **Draft Print** | prints the screen as it is on the printer. Set up the printer with the INSTALL PRINTER desk accessory; Alt+Help stops it |
| **Save Screen** | saves the screen: **DEGAS FORMAT** or **MASTERCAD PRINT FILE** (see Printing) |
| **Quit** | gives the same warning as New; CONTINUE goes back to the GEM desktop |

**The Desk menu** holds **About MasterCAD** (version and authors) and the desk accessories.

### The name box

The name box of Save as and Save Screen is not a file list, and it keeps the **last** name you typed. Press **Esc** to empty it and type the drive and name in full, such as `C:\HOUSE.OBJ`. A name typed without the drive gave the error `Drive was not ready. I/O Failed.`

## Files

| File | What it is |
|---|---|
| `.OBJ` | a drawing: Save, Save as, Open, Append, Export to disk |
| `CLIPB.OBJ` | the clipboard written by Export and read by Import. The manual calls it `CONTAINER.OBJ`. It is an ordinary drawing and can be opened |
| `.PI3` | screen picture, standard uncompressed DEGAS monochrome, 32034 bytes (`.PI2` in colour) |
| `.PRF` | print file for `OUTPUT.PRG` |

An `.OBJ` file holds only geometry: the points in three dimensions and the faces made from them. Units, zoom, grid and view are not in it, as far as could be seen. All numbers are 32-bit big-endian signed integers: the number of points, the number of faces, then x, y, z for each point in **1/2000 of a unit**, then five numbers for each face: first point, how many points, kind (0 for a wall, 1 for flat polygons, spun faces and dimension parts), 0, and the object number. A group is simply faces with the same object number.

There is no DXF or other exchange format.

## Printing and plotting

Printing is done by a separate program.

1. In the drawing program, set the zoom you want as the scale, then **File > Save Screen > MASTERCAD PRINT FILE**, OK, type a name such as `C:\PLAN.PRF`. Then at `SELECT PRINTFILE AREA` a dashed page frame follows the pointer: place it over what you want and click. Anything outside it is left out.
2. **File > Quit** to the desktop, and start `OUTPUT.PRG`. It needs GDOS from the `AUTO` folder.
3. In **MasterCAD Hard Copy program**, buttons are pressed by clicking their **pictures**; hold the mouse button for about a second.

| Control | What it does |
|---|---|
| **Select Printfile** | choose the `.PRF`. In the file box press Esc before typing a name |
| **Preview Printfile** | shows the page; press Return to continue |
| **Begin Printing** | prints; asks `Insert New Paper` after a page (CONTINUE / CANCEL) |
| **Begin Plotting** | sends HPGL to the plotter on the serial port; asks `Insert New Page` |
| **MC Desktop** | back to the GEM desktop |
| Setup: **PLOTTER** | choose the plotter; HP ColorPro is selected to begin with |
| Setup: **PRINTER** | **80 COLUMN** (FX-80) or **SLM804** (Atari laser) |
| Setup: **PAGE SIZE** | ANSI A 8.5 x 11 in, B 11 x 17, C 17 x 22, D 22 x 34, ARCH C 18 x 24, ARCH D 24 x 36. A size the plotter cannot take is refused with a warning |
| Setup: **PEN SPEED** | 1 to 80 |
| Setup: **SCALE** | box **Set Output Scale**: type the new scale and OK. A print file made at 1:100 showed 1:100 as its default |

The left column shows the number of pages, the printer, the plotter and the scale. A large drawing at a large scale runs over several pages; follow the prompts. Printer scales are not guaranteed to be exact, so measure a test print.

**Plotter cable and settings:** connect by a null-modem cable (pins 7-7, 2-3, 3-2) at 9600 baud; the manual pictures the switch settings for the HP ColorPro and 7550A. A note added to the disk README in 1991 says a Graphtec MP3100 A3 plotter also works, at 2400 baud set from the Control Panel.

## Traps, in short

- The menu bar is at the top edge, hidden until you go there.
- `Mm:100%` is free memory. Units are metres unless you change them.
- Every line is a wall, 3 metres high unless you move the limit planes.
- Process commands need a selection first; after Copy it is the copy that is selected.
- Finish a selection with the right button before using the menus.
- Press Esc in the name box before typing, and give the drive: `C:\NAME.OBJ`.
- There is no undo. Save before Delete, Move or Group.
- Wait while the status bar is blank.
- Under EmuTOS remove `CONTROL.ACC`, or the program does not start.
