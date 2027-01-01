# Using PD CADD 2.1A demo (DOS, 1992)

[![A board to carry four nursery pots](pictures/pd-cadd.png)](https://youtu.be/ZA2RA0zuupg)

PD CADD is a 2D DOS drafting program by Sundtec Software Systems. This guide covers the 1992 2.1A demo. It saves native drawings and reusable blocks. The demo keeps the menu entries for Plot, DXF Out, Read DXF and Save TXT, but selecting any of them displays “Removed for demo”.

- [Start and draw a part](#start-and-draw-a-part)
- [Points, units and the screen](#points-units-and-the-screen)
- [File](#file)
- [Snaps](#snaps)
- [Text](#text)
- [Dimension](#dimension)
- [Window](#window)
- [Zoom](#zoom)
- [Edits](#edits)
- [Draw](#draw)
- [Configuration](#configuration)
- [Data In and scripts](#data-in-and-scripts)
- [Recovery and file compatibility](#recovery-and-file-compatibility)

There's a [film of drawing a carrier for nursery pots](https://youtu.be/ZA2RA0zuupg) in it.

## Start and draw a part

The 2.1A demo is archived as `pdc21a.zip` in `programs/cad_gen` on the *Explore the World of Software Engineering and Science* disc. Extract the archive to a writable DOS directory and run `PDC21A.EXE` from there. The manual's startup command omits the final A. Keep `CONFIG.FIL`, `TEXT.FNT` and `MENU1.CME` through `MENU8.CME` beside the executable. Sundtec specifies DOS 3.0 or later, VGA, a Microsoft-compatible mouse or trackball, and 480 KB free conventional memory on a 640 KB machine. A hard disk, coprocessor and expanded memory were optional. In DOSBox-X, mount a writable C: drive and run the executable from its own subdirectory. VGA at 640 × 480 and the emulated mouse worked. [Source disc](https://discmaster.textfiles.com/browse/10958)

1. Move into the black drawing area. Click once to start a line, then again to set its end. The endpoint becomes the start of the next leg. Escape ends the chain.
2. Type `DU`, enter `mm`, and press Enter. Type `RE`, click the first corner, then type `100,60` and press Enter. This draws a 100 × 60 rectangle in model units. Choose a point with room above and to the right for it.
3. Type `CI`, click a centre inside the plate and type `8` followed by Enter. Type `ZA` to fit the drawing.
4. Type `DS` and enter `PLATE`. The program writes `PLATE.DWG`. Use `DL` and the basename `PLATE` to check it. For a more reproducible plate with exact hole positions, use the [Data In example](#data-in-and-scripts).
5. To add a width dimension, set `TZ` to a size that fits the model. Enter `DX`, right-click close to the two bottom corners and left-click where the dimension line should go. Check the value before saving. Right-click can choose an unintended point if another endpoint is nearby.

All eight menus below were compared with the live demo and its `MENU*.CME` files. The archive's `MANUAL.DOC` supplies the original procedures, hardware options and full-version descriptions. The demo was also checked by saving drawings and reopening them from a fresh start. You can try `BASE.DWG`, a single line, and `ENDX.DWG`, which moves its endpoint horizontally.

## Points, units and the screen

- Choose a command from the top menus or type its two keys in the drawing area. The second key normally starts the command immediately. Open a menu by clicking its name, then select a row. Move back into the canvas after menu actions. `MF` toggles the right-side menu, which highlights shortcut letters. Space repeats the last command. Escape cancels a prompt or ends a repeating tool. The maker also documents the middle button as Escape for many commands.
- Left-click places a free point or selects the nearest eligible line when the tool asks for an object. Right-click snaps to a nearby point. The partial shape that follows the cursor is the preview. Move before confirming a pick.
- For a precise point relative to the last one, type `X,Y` and press Enter. Right and up are positive. For example, `24,-12` goes right 24 and down 12. In a feet-and-inches mode, `2',-1'` gives the same move. Bare numbers are inches in the architectural modes. The manual also documents `144,4/12` for a 4-in-12 rise with a 144-unit horizontal run, and `144,30d` for a 30° rise with the same horizontal run. Hold Ctrl while moving the mouse to constrain a line horizontally or vertically.
- `DU` changes the label and the numerical display. The four format names are `FIF` (feet, inches and fractions), `FID` (feet, inches and decimal inches), `FIS` (feet, inches and sixteenths), and `IF` (inches and fractions, as listed in the manual's update). The manual also lists the double quote as an inches-in-decimal label. Enter a custom label such as `mm` for decimal work. `DP` sets the displayed decimal places from 0 to 6. Changing the label leaves stored magnitudes alone. For a physical conversion, set the label, scale with `DZ`, then check the text size and double-line offsets.
- The lower left is the prompt and coordinate display. The centre shows current layer, line type, double-line offsets, line and text memory usage, dimension-text mode, text settings and the drawing name. The lower right is a clickable calculator. The top-right strip selects line colour. `CD` toggles coordinates and `CZ` or F10 toggles crosshair size.
- The maker documents a screen blanker after about 15 idle minutes in the drawing area. Move the mouse to resume. In DOSBox-X, move twice inside the canvas at startup if keyboard shortcuts appear unresponsive. With automated clicks, hold the button briefly and read the **CAD** crosshair. The host and guest pointers can differ vertically.

## File

| Menu item | Keys | Procedure |
| --- | --- | --- |
| Dwg Load | `DL` | Click a drawing in the list or type its basename and press Enter. A DOS drive and path can precede the name. To browse another directory, type its path with a final backslash. Save the current drawing first. |
| Dwg Save | `DS` | Enter up to eight DOS basename characters. Use letters, digits, hyphen or underscore. The program supplies `.DWG`. Enter accepts the displayed name. For an existing file, use Y or O to confirm overwrite. |
| Plot | `PL` | Removed in the demo. In the full product this opens plotting options for the device or a plot file. |
| DXF Out | `DF` | Removed in the demo. In the full product supply a basename to write `.DXF`. |
| Read DXF | `RX` | Removed in the demo. The manual lists LINE, POLYLINE, CIRCLE, TEXT and limited block input for the full product. |
| Save TXT | `ST` | Removed in the demo. The manual describes a `.TXT` export in the full product. |
| Load Plot | `LP` | Pick an HP-GL `.PLT` or type its basename. Use a path ending in a backslash to browse. Check the imported scale against a known length and use `DZ` to correct it. |
| Data In | `DI` | Type the full input filename including the extension. See [syntax below](#data-in-and-scripts). |
| Data Out | `DO` | Enter a basename, right-click a reference origin and right-click each point to record offsets from it. Move the mouse visibly between snaps. Escape closes `SCRIPT\basename.DO`. `RG` clears any leftover display marks. |
| Run Script | `RS` | The picker lists `.SCR` files in `SCRIPT`. Save the drawing first. See [syntax and demo results](#data-in-and-scripts). |
| Run Program | `RP` | Choose an executable listed from the script directory or type the DOS path and filename including `.EXE`, `.COM` or `.BAT`. The manual says PD CADD resumes when the program exits. |
| Blk Save | `BS` | Enter the name of an in-memory block to write it as `.BLK`. Confirm overwrite with Y or O when prompted. |
| Blk Load | `BL` | Choose or type a block name without `.BLK`. The program's default block directory is `BLK`. The manual also allows a DOS drive and path. Loading adds to memory. Use `BP` to place it. |
| Shell | `SH` | Opens a DOS prompt. Return to the PD CADD directory and type `EXIT` to resume. |
| Calculator | `CA` | Use numeric keys and `+ - * / =`, or click the calculator buttons. Enter evaluates and Delete clears per the manual. Escape exits. |
| Config Save | `CS` | Saves the current defaults to `CONFIG.FIL`. |
| Config Load | `CL` | Reloads settings from `CONFIG.FIL`. See [Configuration](#configuration) for changes that require restarting. |
| Quit | `QU` | At the save prompt, Y saves and N declines. If asked whether to Quit or Continue, Q exits and C returns to the drawing. Save with `DS` first if you want to verify the filename. |

The on-screen calculator has memory buttons and functions such as reciprocal, square root, square, sine, cosine, tangent and pi. The maker's 2.1 notes say `CNV` formats a result in the current drawing units and pressing `=` at a distance prompt uses the calculator result.

For a minimal plot import, write absolute `PA` positions explicitly and use `PU` and `PD` to raise and lower the pen. This encoding imported a complete stepped outline. In the test, coordinate lists inside `PD` dropped points, and repeated `PDx,y` commands lost or misplaced some segments. A 4,000-unit horizontal span in the plot became 200 internal units. Fit it with `ZA`, then use `DZ` on the known span if you need a different scale. Import `HPGLB.PLT` for the tested encoding. The resulting drawing is `PLTB.DWG`.

Data Out writes an `OR` row with the snapped origin in internal coordinates (Y down), followed by space-separated offsets (Y up in the checked export). View the output with `SH` and `TYPE SCRIPT\basename.DO`, then `EXIT`. Prepare a separate `DI` file if you want to draw geometry from those coordinates.

## Snaps

| Menu item | Keys | Pick order and result |
| --- | --- | --- |
| Snap=Parallel | `S=` | Start a line. Invoke the snap, select a reference line, and move and click to set the constrained second point. |
| Snap+Perp | `S+` | Start a line and select the reference line, then set a second point perpendicular to it. |
| Snap Mid | `SM` | Click an existing line for its midpoint. Use it as the first or second point of a line. |
| Snap Inters | `SI` | Click near the desired intersection of two lines. Use it as the first or second point. |
| Snap Center | `SC` | Click near a circle's centre. The resulting point can start or finish a line. |
| Fillet | `FL` | Click the first line, then the second. With the corner offsets at zero the manual describes joining the two lines at their intersection. See `FR` and `CH` for right-angle corners. |
| Xtend | `XT` | Select the line to change first, then its target. The first line can shorten or lengthen to meet the target. |
| Trim | `TR` | Select the boundary first, then click each line to change. Escape ends the operation. |
| Nearest Point | `NP` | The manual documents this keyboard shortcut in addition to the ordinary right-button snap. |

Use zoom to separate close targets. For exact construction, start with a snapped point, then enter a relative move. A circle centre has its own `SC` tool.

## Text

Set size, width, spacing and angle before placing text. The demo draws letters as grey strokes on the active layer. The font covers plain ASCII up to `z`: accented letters, other high characters and `{ | } ~` from a Data In file drew nothing. When a drawing is saved and reopened, the letters are still visible, but the original string and insertion point are absent from the saved file. Replace an incorrect label by erasing its strokes with a window and placing it again.

| Menu item | Keys | Procedure |
| --- | --- | --- |
| Text Place | `TP` | Pick the text anchor, type the first line and press Enter. Continue typing and use Escape to finish. |
| Text Size | `TZ` | Enter the size in drawing units. Default 9 also sets the size of dimension lettering. |
| Text Width | `TW` | Enter a multiplier, such as `0.5` for half width or `2` for twice the width. |
| Text Line | `TL` | Enter the line-spacing multiplier. `2` doubles the distance to the next line. |
| Text Angle | `TA` | Enter degrees. Positive is counter-clockwise and negative clockwise. `0` restores horizontal lettering. |
| Text Erase | `TE` | Window the lettering using two corners. Enclose whole characters to avoid leaving partial strokes. Lines and circles survive. `UE` does not restore deleted lettering. |
| Read Text | `RT` | Type the name of an ASCII file, including its extension, then click the text anchor. Size, angle and line spacing apply to the imported lines. |
| Text Date | `TD` | Click where the DOS clock date should appear. The demo placed `DATE: MM-DD-YYYY` under DOSBox-X. |
| Text Time | `TT` | Click where the DOS clock time should appear. The demo placed `TIME: HH:MM` in 24-hour time. |

## Dimension

Use right-click for the measured points and check each snap. For linear dimensions, use a free click or a snap to place the dimension line. Change the text size or units **before** dimensioning. Existing dimension strokes and arrows are saved as geometry and do not track edited parts.

| Menu item | Keys | Procedure |
| --- | --- | --- |
| X-direct | `DX` | Snap to two reference points, then place a horizontal dimension. |
| Y-direct | `DY` | The same three picks give a vertical dimension. |
| Aligned | `DA` | The dimension line is parallel to the segment joining the references and gives their straight-line separation. |
| Angle | `AD` | Snap to the vertex and the two ray points in counter-clockwise order. Pick the arc radius, then click a position for the horizontal angle label. |
| Arrow ptr | `AP` | Draw a leader from the arrow tip to the tail. Add its label with `TP`. |
| Dim text | `DT` | Toggle automatic measurement lettering. The status box says On for the normal calculated text. Off asks for a manual label during placement. |
| Text size | `TZ` | Set the shared text size. |
| Place text | `PT` | Set L, C or R for left, centre or right on the dimension line. |
| Cumulative | `CU` | Toggle CUMUL in the status box. Start a dimension and place it normally. In the checked `DX` workflow the tool then asked for another second point with the original first point retained. Pick the next point, click the placement, and continue or press Escape. Stagger the placement clicks to keep the labels legible. Toggle `CU` off when done. |
| Dim extend | `DE` | Select 1 for Away, 2 for Toward or 3 for Stretch. These control how far the witness lines extend from the dimension line. Stretch makes the line reach the measured point with the chosen Toward extension. With Stretch off, Toward is measured from the dimension line. Use `DE` as shown in the heading and the menu file. The manual's procedure prints `DW`. |
| Y-rotate | `YR` | Press Y for 90° lettering on vertical dimensions, or N for horizontal lettering, without Enter. |
| Arrow type | `AT` | `0` none, `1` arrow, `2` slash, `3` circle. Press the digit alone, without Enter. These settings apply to `DX`, `DY` and `DA`, and the drawing file keeps the current one. |
| Msure dist | `MD` | Snap to two points and read their distance in the lower-right area. |
| Msure X | `MX` | Snap to two points for their horizontal separation. |
| Msure Y | `MY` | Snap to two points for their vertical separation. |
| Msure angle | `MA` | Snap to vertex, first ray and second ray. Read the counter-clockwise angle. |

## Window

A window starts with one corner and ends with the opposite corner. Leave a little room around the desired objects. Most window transforms take lines whose **two endpoints** are inside. Where a tool acts on circles, the centre is the important pick. A circle can therefore be affected even when part of its circumference lies outside. Refit with `ZA` or redraw with `RD` if a result is hard to see.

| Menu item | Keys | After opening the command |
| --- | --- | --- |
| Zoom Window | `ZW` | Enclose the area to magnify. Also in Zoom. |
| Win Erase | `WE` | Enclose lines and circle centres to erase. Lettering survives. `UE` recovers lines individually. |
| Win Copy | `WC` | Window the source, pick a from point and a to point, then enter the copy count. Successive copies use the same displacement. |
| Win Mirror | `WR` | Window the source and pick matching from and to points. The mirror axis bisects their connecting segment. A mirrored copy is added. |
| Win Resize | `WZ` | Window the source, pick the reference point to hold fixed, then enter X and Y scale factors. Enter at the Y prompt repeats X. The manual specifies the X factor for circle radii. |
| Win Move | `WM` | Window the objects and pick from and to points. This translates the selection. |
| Win Rotate | `WO` | Window the objects, pick a pivot and enter degrees. Positive is counter-clockwise. |
| Win Stretch | `WS` | Window the endpoints to move, then pick from and to points. With only one endpoint inside, the other remains fixed. |
| Win Extend | `WX` | Like Window Copy, with connecting lines between corresponding endpoints. This produces flat linework. |
| Win Change | `WG` | Enclose lines, enter 1 for colour or 2 for line type and press Enter. Then choose the new value. For a dashed line, enter `2` and then `1`, pressing Enter after each. |

## Zoom

| Menu item | Keys | Use |
| --- | --- | --- |
| Zoom All | `ZA` | Fits the visible drawing. Use `LH` with `500` to show hidden layers before fitting everything. |
| Zoom Window | `ZW` | Pick opposite corners around the area to magnify. |
| Zoom Out | `ZO` | Pick the new centre in the canvas. The manual describes a 20% reduction per step. |
| Zoom In | `ZI` | Pick the new centre. The manual describes a 20% increase per step. |
| Pan | `PA` | Click the point you want at the centre of the view. |
| Zoom Last | `ZL` | Switch between the current and preceding views. |

## Edits

| Menu item | Keys | Use |
| --- | --- | --- |
| Redraw | `RD` | Repaints the drawing at the current view. Useful after erasing or moving geometry. |
| Regen | `RG` | Repaints the drawing and interface at the current view. |
| Obj Erase | `OE` | Click near the line to erase. Zoom in first when lines are close. |
| Obj Copy | `OC` | Click a line, choose the copy-from and copy-to points, then specify the count. The 2.1 update allows the offset to be picked with the mouse. |
| Obj Move | `OM` | Click the object, pick a from point, and then pick a destination or type `X,Y` for the offset. |
| Obj Change | `OG` | Click the line, enter 1 for colour or 2 for line type and press Enter, then choose the new value. The shipped `MENU7.CME` assigns `OC` to the side-menu row, so use `OG` directly. |
| Segm Line | `SL` | Click a line and enter how many equal segments it should become. |
| Erase Last | `ER` | Removes the most recent ordinary line. Use again to remove further lines. |
| Text Erase | `TE` | Window letter strokes only. Also in Text. |
| Win Erase | `WE` | Window lines and circle centres to erase while retaining lettering. Also in Window. |
| Erase Dwg | `ED` | Answer Y to clear the entire canvas. Save first if you need to keep it. |
| Unerase | `UE` | The manual describes it as recovery of the last erased ordinary line. Try it before saving. The demo did not reliably restore erased lines in the checked workflows, so keep the previous saved drawing if you need to recover an edit. |
| Dwg Resize | `DZ` | Snap to two points of known separation and enter their desired distance. Rescales the whole drawing. Use this to calibrate a plot import or convert its physical units. |
| Dwg Units | `DU` | Enter a built-in format or a custom unit label. See [Points, units and the screen](#points-units-and-the-screen). |
| Menu Flip | `MF` | Toggle the right-side toolbar. The drawing area grows when it is hidden. |
| Erse Window | `EW` | Window lines, circle centres and lettering to erase together. |
| Decimal Places | `DP` | Enter a precision from 0 through 6. The usual default is 3. |
| Coord Display | `CD` | Toggle the pointer coordinate readout. |

## Draw

| Menu item | Keys | Use |
| --- | --- | --- |
| Rectangle | `RE` | Choose a first corner and the opposite corner. The second can be a typed relative `X,Y` offset. A rectangle is four lines. |
| Circle | `CI` | Choose a centre and pick a radius point or type a radius. Circles are grey and have their own radius in the saved file. The manual gives a 300-circle limit, but the demo saved and reopened a drawing with 301. |
| Polygon | `PO` | Choose centre, enter the number of sides (at least 3), then choose a radius point or type a radius. Use `PO` even though the manual heading prints `PG`. Many sides and unequal X/Y scaling with `WZ` approximate an ellipse. |
| Arc | `AR` | Choose centre, start direction, end direction and radius, in that order. Swap the two directions to draw the complementary arc. The direction is counter-clockwise and the result is saved as line segments. |
| Curve 3 | `C3` | Pick start, end, then a shaping point. |
| Curve 4 | `C4` | Pick start, first control, second control, end. The controls pull the curve toward them. Both curve tools save segments. |
| Draw Dbl | `DD` | Start a line chain in double-line mode. Escape ends the chain. The manual also documents `DD` as a toggle. |
| Thickness | `TH` | Enter the first and second offsets. For a 4-unit band around the picked path, set both to 2. For a one-sided 3.5-unit band, use 0 and 3.5 and choose the direction of the chain accordingly. |
| Line Type | `LT` | `0` solid, `1` dashed. Choose `L` and pick an existing line to match its type. |
| Line Color | `LC` | Choose the ink from the list or use the top palette. Choose `L` and pick a line to match. This applies to subsequent lines. Circles and lettering use grey. |
| Cursor Color | `CC` | Choose the crosshair colour. |
| Radial Copy | `RC` | Window the source, choose a pivot, enter count and total sweep. Enter accepts a full circle at the sweep prompt. Positive sweep is counter-clockwise. |
| Block Create | `BC` | Window source linework, pick the insertion reference point, then name the block. Keep the name within eight DOS basename characters. At most 20 blocks can be resident per the manual. |
| Block Place | `BP` | Choose an in-memory block, then click or snap its reference point into the drawing. Escape finishes placing copies. |
| Block Angle | `BA` | Set the angle for subsequent placements, with positive values counter-clockwise. Typing `-30` left the angle at 0 in the demo: enter `330`. |
| Block Unld | `BU` | Select a block to remove from memory. Save the block first if you need to load it again. Existing placed linework remains in the drawing. |
| Layer Select | `LS` | Enter an active visible layer from 1 through 499. Subsequent objects use it. |
| Layer Hide | `LH` | Enter a layer to toggle visibility. Switch away from the active layer before hiding it. `500` makes all layers visible. |
| Fillet Radius | `FR` | Enter the radius before using `FL` on perpendicular horizontal and vertical lines. |
| Chamfer | `CH` | Set `FR` to 0 and enter the setback before using `FL` on an axis-aligned right-angle corner. Set `CH` back to 0 for a square corner. |

To reuse a detail, draw it in lines, create it with `BC` and save it with `BS`. `BS` writes the block to the current DOS directory. Put the resulting file in `C:\PDC\BLK` before a new launch, load it with `BL` and position it with `BP`. Use `BA 0` to clear a previous placement angle. A saved drawing holds the placed lines independently of the library. A circle-only block produced a bad save in the demo, and a block made from a line and a circle was saved with the line alone. For a circle-like block outline, use a many-sided polygon. Lettering inside the window goes into the `.BLK` as ordinary lines. `ED` (Erase Dwg) also dropped the blocks in memory: load them again with `BL`. A right-click placement puts one copy and returns to `Enter Command`.

## Configuration

The live File → Config submenu contains Memory Method, Line Color (`LC`), Cursor Color (`CC`), Cursor Size (`CZ`), Text Size (`TZ`), Text Width (`TW`), Text Line (`TL`), Drawing Units (`DU`), Decimal Places (`DP`), Dim Extend (`DE`), Y Rotate (`YR`), Coordinate Display (`CD`), Config Save (`CS`), Config Load (`CL`) and Exit. Choose Memory Method through this submenu. The tested `MM` keyboard guess did not open it. The shipped `MENU1.CME` describes Config Save and Config Load as direct sidebar entries. Both `CS` and `CL` ask for Y to accept or Escape to leave.

The distributed `CONFIG.FIL` is a sequence of text lines. Keep a copy before editing. Preserve empty lines, DOS line endings and the final DOS end-of-file marker when editing by hand. Leave the load paths blank to keep drawings and plot inputs in the current directory.

| Lines | Settings and defaults |
| --- | --- |
| 1–4 | Video mode and adapter flag, then width and height. Shipped `0, 0, 640, 480`. |
| 5 | Storage method. `0` RAM, `1` EMS, `2` disk. |
| 6–8 | Line colour 5, cursor colour 15, cursor size `0` small or `-1` full-screen. |
| 9–13 | Text size 9, width and line-spacing factors 1, `FIF` units, 3 decimal places. |
| 14–17 | Output-device index, paper width and length in inches, number of plotter pens. Shipped `26, 7.8, 10, 6`. |
| 18–21 | Dimension extension Away, Toward and Stretch, then Y rotation. Shipped `12, 3, -1, -1`. `-1` is enabled for the two switches. |
| 22–25 | Plot rotation, then default drawing, plot and DXF input directories. |
| 26–28 | Disk-backed line and text overflow files, then plotter port. Shipped `linearay.tmp`, `textaray.tmp` and `LPT1:`. |
| 29–38 | F1 through F10 assignments. Shipped `DD, TH, RD, RG, TZ, TP, OE, ZW, ZL, CZ`. |

RAM is a good default for small drawings. The maker specifies at least 560 KB of LIM 4.0 EMS for method 1. Method 2 places temporary arrays on disk and can use a DOS RAM drive. The maker says the latter two methods approximately double line and text capacity. Save the configuration and exit and restart after changing the memory method. Check the memory percentages in the status box. The maker's workaround for a full text table is to block the lettering, erase its text strokes and place the block as ordinary lines.

The full version's documented output choices include Epson and NEC dot-matrix printers, Okidata Microline, HP LaserJet/DeskJet and PaintJet, HP-GL/2, PostScript, HP-GL and Houston Instruments DM/PL. The demo's Plot action is removed, so those printer and plotter settings are historical.

## Data In and scripts

Make an ASCII text file with DOS CRLF endings. For example save the following as `PLATE.DI` in the DOS working directory, then start `DI` and enter `PLATE.DI`. Draw on a blank canvas first if you want exactly the example. Commands act on the current drawing.

```text
OR;0,0
DU;mm
LC;7
LT;0
RE;0,0,100,60
CI;20,30,8
CI;80,30,8
TZ;5
TP;34,44,1
TOP FACE
ZA;
```

| Input record | Meaning |
| --- | --- |
| `OR;x,y` | Set the origin for subsequent geometry. If omitted, the manual says the program prompts for a point. In the demo the x value had no effect and y moved the drawing **down**: after `OR;500,300` the point `10,10` was saved at X 10, Y −290 (X was also unchanged with `OR;500,0`). Use `OR;0,0` and write the coordinates you want. |
| `LI;x1,y1,x2,y2` | Draw a line between two points relative to the chosen origin. A line given right to left is saved left to right. |
| `LC;n`, `LT;n` | Set line colour 1–15 and line type 0 or 1. |
| `DU;label` | Set drawing units or label. |
| `TA;angle`, `TZ;size` | Set angle in degrees and size in model units for text. |
| `TP;x,y,count` | Place text at a point relative to the origin. The next `count` rows are literal text. Several rows were spaced for `TL 1` even with `TL 2` set. Type the text with `TP` if you need another spacing. |
| `RE;x,y,dx,dy` | Start the rectangle at an origin-relative point. The last pair is an offset from the first corner. |
| `CI;x,y,radius` | Draw a circle about the supplied centre. |
| `PO;x,y,radius,sides` | Draw a regular polygon. The radius precedes the side count in this file syntax. |
| `ZA;`, `RD;`, `RG;` | Fit or repaint the view. |

Use decimal coordinates in Data In inputs. The interactive relative-point notation is a separate interface. In DOSBox-X, place input files into the mounted folder before launch, or restart if a host-side addition is missing from a file list.

The maker documents `RS` as a questionnaire format. A file begins with `SCRIPT QUESTIONS?`, then plain lines prompt for answers, labels start with `:`, and commands start with `*`. `*OPEN :name` opens an output file for the answers. `*POINT n` consumes the following n prompt lines to record picked points. The first point sets the origin for later picks. `*LINE` records line endpoints, using the first endpoint as origin if a point has yet to set one. `*IF value GOTO :label` tests the preceding answer, `*GOTO :label` branches, and `*EXIT` ends the sequence. The vendor also lists `*VAR` as an operand for `*IF` without a complete example. `*RP filename` runs an external DOS program and `*DI filename` reads its output as drawing commands. Escape aborts a running script.

The demo listed local scripts from `SCRIPT`. Running the test questionnaire from the list or typing its full DOS path resulted in error 64. Typing a bare basename entered a point-output prompt and wrote a separate file with that literal name. The questionnaire procedure above is from Sundtec's manual. For repeatable geometry in the tested demo, start with the working `DI` route.

## Recovery and file compatibility

- Open with `DL` in PD CADD first. The native `.DWG` has a floating-point layout specific to PD CADD and is unrelated to AutoCAD DWG. The four vendor drawings in the demo archive and new drawings saved by the demo use the same observed layout. Compatibility with other PD CADD releases is unverified.
- Keep at least one ordinary line in every saved drawing. An empty drawing, or one containing only circles or only lettering, failed at `DS` with error 83 and left an incomplete header. Add a short registration line to a circle or lettering example and save under a fresh name.
- If an opened drawing seems blank, try `LH` with `500`, `ZA` and `RG`, in that order. Hidden layers can be restored after reopening. If only fragments remain after an edit, redraw before deciding whether the operation changed the geometry.
- The geometry outputs are native `.DWG` and `.BLK`. `DO` writes a coordinate list.
- The demo archive identifies Sundtec Software Systems of Commerce, Georgia, as the original source for the retail program and printed manual. No surviving retail copy was located. The demo was exercised without a key or expiry prompt.

