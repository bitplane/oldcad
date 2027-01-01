# Using Cascade DRAW (DOS, 1990)

[![A sliding shutter for a cellar vent](pictures/cascade-draw.png)](https://youtu.be/qA-jIjPx1nI)
Cascade DRAW is a 2D drafting program for DOS from Cascade Graphics Systems, Inc., of Irvine, California. The title screen shows copyright 1990. The archived `CASSTART.EXE` is dated 9 April 1990 and the operations manual is marked 4 April 1990. The program displays no separate release number. J. Matthew Fabris is credited for the manual.

The [archived disc](https://discmaster.textfiles.com/browse/10958) holds the working distribution at `programs/cad_gen/cascade.zip`, including its manual, command card, font, drivers and seven example drawings. It is the complete working DRAW distribution located for this guide. DRAW can create, revise, save and reopen its own sheets. The manual advertises the separate CasCAD, Phoenix and Atlas products for larger drawings and features such as automatic dimensions, hatch patterns, symbol libraries, DXF and plotters. DRAW itself provides solid fill, text, groups, a screen print and its native drawing format.

The command numbers and prompts below were verified in the April 1990 build under DOSBox-X with VGA and the Keyboard driver. The supplied `README.DOC` and `COMMANDS.TXT` explain the physical peripherals and input shortcuts. Where those disagree with the running program, use the tested menu numbers below. Physical mouse, tablet and printer instructions are identified separately.

There's a [film of drawing a sliding shutter for a cellar vent](https://youtu.be/qA-jIjPx1nI) in it.

## Start DRAW

1. On DOS, copy the supplied files to a writable program directory or a working program floppy. Start in that directory with `DRAW` (`DRAW.BAT`), which loads the input, video, pixel and drawing-buffer drivers before running `CASSTART`. Use a separate formatted work disk or create a DOS data directory. The manual recommends `BUFFERS=20` and `FILES=15` in a real DOS installation's `CONFIG.SYS`.
2. On first start, the hardware screen may open directly. Otherwise press Down at `Logon` to highlight **Change Hardware Configuration** and press Enter. Use Up and Down to choose a field and Space to cycle its settings. Esc leaves the screen. Highlight **Configure System** and press Enter to write the hardware selection. DRAW writes `BOOTBLOC` and updates `DRAW.BAT`. Restart DOS so the newly selected resident drivers load into a fresh session.
3. Choose **VGA PS/2 8 Color**, **Keyboard**, and leave **COM1:** and **LPT1:** unless you need different ports. In an emulator, a plain mounted host directory can leave Active Drawings empty even when files are present. Use a FAT disk image for A: instead.
4. At **Logon** press Enter with the field blank. The manual says a typed name or initials go into the drawing's metadata. Esc at Logon exits to DOS.

The hardware screen provides video, input driver, input port, printer port and Configure System. The supplied video drivers cover two CGA modes (320 × 200 colour and 640 × 200 monochrome), two EGA choices (640 × 350 and AutoSwitch 480), VGA at 640 × 480, and Hercules. The manual describes a Microsoft-compatible serial mouse using the maker's DOS mouse driver, and a SummaGraphics BIT Pad I-compatible tablet. The input port connects a serial device, typically COM1. The printer port chooses LPT1, LPT2 or LPT3. With a tablet, the manual says to pick lower-left and upper-right corners in sequence for the drawing area, the Group area and the Command area when prompted. The Command area can select menu numbers. DRAW has no Group-area symbol library. Keyboard input requires no tablet setup. A host mouse click in Keyboard mode had no drawing effect.

## Open, create and lay out a sheet

The Opening Menu uses two-digit commands. Type the two digits to select an item immediately. A directory can occupy multiple pages.

| Opening Menu | Use |
| --- | --- |
| `10 EDIT Drawing` | Type the base name of an existing Cascade DWG, or choose its number under **Active Drawings**. |
| `11 CREATE Drawing` | Type a new base name, then choose units, scale and sheet size. |
| `12 DELETE Drawing` | Choose `12`, then the drawing’s two-digit Active Drawings number. Choose `31 Verify Delete` to remove the file, or press Enter to cancel at the verification prompt. To erase objects from an open sheet use `36 Delete`. |
| `16 LogOff` | Returns to Logon. Esc there exits to DOS. |
| `33 Next Page` | When shown, advances through the Active Drawings list. The manual describes 16 entries per page. |
| `50 Drive` | Type the DOS drive letter by itself. In the tested build it takes effect immediately. A: is the initial choice. |
| `51 Path` | Set a DOS directory on that drive, for example `\DRAWINGS`. Create it from DOS first. Finish this path with Enter then Ctrl+J in the tested setup. Enter `\` for the root. |

The chosen drive and path can carry over to the next session. If Active Drawings is empty or DRAW reports the drawing volume is offline, reselect the mounted drive with `50` and its directory with `51`.

Use a name of at most eight letters or digits, with an underscore if needed, and omit the extension. In DOSBox-X, Enter then Ctrl+J completed the typed names in Create and Edit. Enter supplies Return and Ctrl+J supplies the following line feed. Ordinary drafting values need only Enter.

| New sheet | Use |
| --- | --- |
| `11 mm`, `12 cm`, `13 m`, `14 km` | Metric drawing units. |
| `17 IN`, `18 FT`, `19 YD`, `20 MI` | Imperial drawing units. |
| `27 Scale` | Type a ratio as a number. `1` is full scale, `.5` is half scale and `2` is double scale. |
| `29 Width`, `30 Height` | Enter paper width and height in the units shown alongside the fields. Default imperial sheet is 17 × 11 in. The default metric sheet is 42 × 29.7 cm. Model inputs use the selected drawing units and are drawn at the chosen scale. |
| `26 Abort Setup` | Return to the Opening Menu. |
| `42 Setup OK` | Starts the drawing. Its coordinate origin is at the centre, with X right and Y up. |

The unit choice converts nothing except millimetres. At scale 1 one typed unit is one inch of paper on an in, ft, yd or mi sheet, and one centimetre of paper on a cm, m or km sheet; on a mm sheet 10 units make a centimetre. So for a plan at 1:100 typed in metres, where 1 m is 1 cm on paper, leave the scale at 1. The setup screen did not take very small scales such as `.00001`. A pick or typed point outside the sheet is refused.

## Work between the menu and the drawing

Esc flips the two screens while a sheet is open. The left half of the text screen is the **Auxiliary Menu** for the current tool. The **Master Menu** lists the tools. The status line shows pick and axis mode, current level, pen, intensity, colour and percent full. The prompt underneath the typing cursor tells you the next pick or value and displays any error. The bottom shows the drawing name. The graphics screen shows the sheet border and an X-shaped cursor. Exact coordinates and command numbers work on both screens. Use the menu when learning a command so you can see its prompt before each pick.

- A two-digit menu number executes on its second digit. While DRAW is waiting for text or a numeric value, append a caret to the number, for example `27^`. The manual also lists keypad Plus as the command terminator in that context.
- Finish a value, text line or slash setting with Enter. Use Backspace to correct the current input.
- With a point or operation prompt active, blank Enter rejects the most recent eligible step. A line lets you step back through its vertices. Select a new command to finish the current operation. Read any warning about operations that cannot be rejected, particularly Unnest.
- `45` toggles the beep, according to the command card. If a beep or unexpected result occurs, switch to the text screen and read the prompt and error together.

### Pick points and objects

An object pick is a point on or close to the entity you want. Pick a line along a visible segment, or a circle on its rim. If the wrong object is selected, use Zoom and reduce the hit window in DrawDefs. For exact geometry you can type a point on either screen. Close the matching bracket to submit it.

| Entry | Action |
| --- | --- |
| `(2,3)` | Absolute point, two drawing units right and three up from the sheet origin. |
| `[2,3]` | Offset of two right and three up from the previous pick. Use a minus sign to move left or down. |
| `<2,30>` | Two units at 30° counterclockwise from positive X, measured from the previous pick. |

The manual describes polar angles with `D`, `M` and `S` suffixes, such as `<2,35D22M30S>`, or `R` for radians. It also describes keeping four reference picks for relative or polar input. After a pick, press Alt+F5 through Alt+F8 to store it. Press the corresponding F5 through F8 to recall the reference, then type the offset.

With the Keyboard driver, the numeric keypad moves the graphics cursor. Use 4/6 left/right, 8/2 up/down and 7/9/1/3 diagonally. Keypad Plus picks at the cursor. The manual gives keypad Minus to toggle coarse/fine movement and Insert/Delete to increase/decrease the fine step. Use the main keyboard for typed coordinates and two-digit commands. On physical input hardware, a stylus tap or mouse button makes a pick.

### Grid, snap and axis lock

| Input | Effect |
| --- | --- |
| `00` Grid | Cursor picks go to the nearest grid point. The mode initially reads Grid. |
| `01` Free | Cursor picks use their unrounded positions. |
| `02` Snap | According to the manual, the hit window searches for an intersection first, then an endpoint or circle quadrant, then the closest point on a single object. Falls back to a free pick. |
| `03` Non-Axis, `04` Axis | Release or apply horizontal/vertical alignment of cursor picks to the previous point. |
| `22 MoveToPnt` | The common auxiliary item under **Snap Modes**. In Line it makes the next span a move without a visible stroke, then clears after one pick. |
| `/G` | Toggle the visible drawing grid. |
| `/X` | Switch between rectangular and isometric grid. |
| `/N.25` | Set both grid spacings to 0.25. Use DrawDefs for separate axes. |

You can enter exact points with the grid hidden. Use `98 DrawDefs` to set its look, colours and spacing.

### Drawing attributes and levels

Choose attributes before picking a new object. A level is a numbered overlay. Use one for geometry and another for labels or construction marks, then hide or show each as needed. The initial settings are white, intensity 3, level 1 and pen 1.

| Input | Effect |
| --- | --- |
| `/CW`, `/CA`, `/CB`, `/CG`, `/CM`, `/CR`, `/CY` | White, aqua, blue, green, magenta, red or yellow. |
| `/I1` through `/I3` | Set intensity from dimmest to brightest. |
| `/P0` through `/P15` | Assign a pen number. Changing it from 1 to 4 kept the same stroke width on the tested VGA display. |
| `/L0` through `/L255` | Set the active drawing level. |
| `/L7-`, `/L7+` | Hide or show level 7. |
| `/L*-`, `/L*+` | Hide or show all levels. |

End the slash input with Enter, except `/G` and `/X`: those act as soon as the letter is typed, and an Enter after them rejects your last pick (a line just drawn disappears). After changing visibility, use `99 Redraw` to refresh. A hidden level can make a drawing appear empty. Visibility is saved with the file. To change an existing object's attributes, use `64 ATTR Edit`.

## Draw geometry

### 27 Line and 28 Rectangle

For a line, type `27`, then `(2,3)` and `(8,5)`. More points extend the same polyline. Type `27` again to end it and start a separate object, or select another tool. While extending the line, `19 Close` draws back to the beginning, and `22 MoveToPnt` skips the stroke to the next vertex. Follow a skipped span with a normal point to continue from the hidden vertex. To restore a span later, use Line Edit.

For a rectangle, type `28`, then two opposite corners. `16 Ang` sets the angle in degrees before the picks. Positive turns counterclockwise. Bare Enter once after placement removes the rectangle and leaves the first corner picked, so you can try another opposite corner. A second Enter rejects the first corner.

For either tool, choose `11 Solid`, `12 Dash`, `13 Center` or `14 Phantom`. With `20 +Solid` enabled, a rectangle fills automatically and a polyline fills when you invoke `19 Close`. For a filled outline, use a simple closed polygon with at most 50 sides, as specified by the manual. Toggle `20` back to **+NO Fill** for outlines. Choosing `28` again also turns the fill off, so type `20` again for the next filled shape. A filled line that jumps with `22 MoveToPnt` to a second outline and back leaves a hole. Overlapping fills mix their colours (red over aqua shows white), whichever was drawn first.

### 29 Arc, 30 Circle and 31 Ellipse

| Tool and auxiliary option | Picks in order |
| --- | --- |
| `29` then `16 ARC – 3 Point` | Start, a point along the arc, end. Use three noncollinear points. |
| `29` then `17 Arc – S/C/End` | Start, centre, and an end point at the same distance from the centre as the start. |
| `29` then `18 Arc – S/E/Rad` | Start, end, then type the radius and press Enter. Radius must be at least half the chord length. |
| `30` then `15 Circle – Pick` | Centre and a point on the rim. To type an exact radius of 2, pick the centre and type `<2,0>`. |
| `30` then `16 Circle – 3 Pnt` | Three noncollinear points on the circle. |
| `30` then `17 Concentric` | Centre, then a radius point for each circle. Use absolute radius points when typing successive picks because relative and polar input advances from the latest pick. Press `17` again for a new centre. |
| `31 Ellipse`, `13 Pick Maj/Min` | Both ends of the major axis and then one end of the minor axis. |

Arc and Circle also offer styles `11`–`14`. Arc `15 +DIR` toggles CCW/CW. For the start-centre-end construction, that chooses which way to sweep between the same endpoints. Ellipse offers `11 Solid` and `12 Dash`, `19` for Full/Half and `20` for No Fill/Solid. Use the live Arc and Circle numbers. The manual's three-point circle example refers to a different number. Ellipses are stored as segmented polylines, 60 segments for a full ellipse and 30 for a half ellipse in the tested files.

### 32 Arrows and 33 Points

With `32 Arrows`, set the following options and then pick a line or free position according to the placement mode.

| Arrows option | Action |
| --- | --- |
| `11 +Flow` | Cycle Flow, Vee, Arch, Direction, Stylized, Slash and Dot. |
| `12 Reverse Dir.` | Meant to reverse the latest placement immediately after making it. On an arrow placed at the end of a line it changes nothing. |
| `13 +Solid / +Open` | Toggle filled or open arrowhead. |
| `16 +Place At End / +Both Ends / +Free` | Place at the selected end of a line, at both ends, or at an arbitrary point. For a single end, pick near the desired endpoint. |
| `18 Angle` | Set degrees for a free arrow, counterclockwise for positive values. |
| `19 ArwLEN` | Set the length. Default 0.200 and documented range 0.05–3.00. |
| `20 ArwLTW` | Set the length-to-width ratio. Default 1.800 and documented range 0.25–10. Larger numbers give narrower heads. |

With `33 Points`, choose `11 +`, `12 X`, `13 *` or `14 .`, then pick each location. The marks are small at full-sheet zoom. Bare Enter removes the last point while that command is active.

## Place text

Invoke `51 Text`, type one line, press Enter and pick its anchor. Type a new string for different wording. As long as the prompt expects text, add `^` to any menu number, for example `12^` to set height and `27^` to switch back to Line. Each placed string is a drawing object that you can move, copy, rotate, group or delete. To change its wording, place a replacement string and delete the old one.

| Text option | Setting |
| --- | --- |
| `11 XSize`, `12 YSize` | Character width and height. Initial values are 0.125 in on an inch sheet and 0.300 cm on a metric sheet. Setting YSize also sets XSize and XStep to the same value, so set YSize first and then the other two. |
| `13 XStep`, `14 YStep` | Character-to-character offsets. XStep controls horizontal spacing. Nonzero YStep makes the letters climb or descend. The initial YStep is zero. |
| `15 Ang` | Angle of the whole text line in degrees. |
| `16 Slnt` | Slant of individual glyphs, documented from −60° to 60°. Positive leans right; 25 and 60 worked. A typed negative value was refused and the old one stayed. |
| `17 Font` | Font number. The archive includes `STANDARD.FN0`. The menu accepts 0 and 2 as documented. At the same size and placement, `Jig` produced identical VGA pixels in both tested fonts. |

Read the Slnt value on the menu after typing it: a refused value leaves the earlier slant in force. A line of text holds 79 characters: an 80th is dropped, and when 84 were typed only the last four were placed. Braces show as round brackets in the standard font.

For legible text in a full-sheet view, try `11^.6` Enter, `12^.6` Enter, `13^.6` Enter, then type `Jig` and press Enter. Pick `(-4,2)`. Width and step are separate, so increasing only glyph width can make letters overlap.

## Move, copy and transform objects

Most tools use the object's **origin** as the reference point. For a line this starts at its first vertex, for a circle at its centre, and for a group at its reference point. Pick the object's visible geometry to select it, then use the marked origin to place or transform it. Zoom in if crowded geometry interferes.

| Master command | Auxiliary commands and workflow |
| --- | --- |
| `34 Move` | `11 Origin` selects one object. Pick it, then pick the new location for its origin. `12 Rectangle` uses a selection box and a new lower-left point. |
| `35 Copy` | `11 By Origin` or `12 By Rectangle`. The original stays on the sheet. Depending on the selection, DRAW can enter a confirmation or drag stage. |
| `36 Delete` | `11 Object` deletes an object on picking it. With `12 Rectangle`, pick lower left and upper right, then follow the prompt to confirm with `42`. |
| `37 Rotate` | `11 Ang` sets the angle in degrees, initially 90. `12 Repeat` sets the number of copies, initially 0. Then pick an object. With zero repeats it turns about its origin. A positive angle turns counterclockwise. With repeats the original stays, and the copies are spaced by the given angle. |
| `38 Scale` | `11 Xscale` sets both factors. `12 Yscale` changes Y independently. The initial factors are 0.5. Pick an object to apply them about its origin. With `15 Calc. SCALE`, pick a line and type its desired length. DRAW calculates scale factors from the measured line. Pick the object to apply the resulting factors. Unequal factors turn a circle or arc into a many-sided polyline for good. |
| `39 Mirror` | `11` toggles Mirror X (flips top/bottom) and Mirror Y (flips left/right), each through the object's origin. `12` toggles Copy Off/On. Pick the object. Copy On keeps both versions. Text is not drawn back to front: Mirror X turns it half round, reading from the other end. |

For rectangle selection, pick the lower-left then upper-right corner. The rectangle selects by object origin. A stroke can cross an edge of the box while its object remains eligible or ineligible according to the origin. For Move and Copy by rectangle, the destination is the **new lower-left corner of the box**, so its displacement sets the displacement of the selection. If DRAW prompts **Touch Stylus or Enter 42 to Accept**, type `42`.

Move and Copy offer `16 Drag Object`. When enabled, the operation can remain active after a destination pick so you can adjust it. Follow the live prompt to accept the final position. The manual describes Enter to lock an active drag and a second Enter to reject. For one exact origin move, turn Drag off before selecting and type the destination coordinate. A blank Enter then can reject the operation, so check the prompt before pressing it. Switch tools to commit a completed operation.

### 41 Group, 42 Unnest and 43 MoveOrigin

- **41 Group** makes one selectable object out of multiple objects, including other groups. In `11 Pick Objects` mode, pick the members. They disappear from the screen as you select them. Type `41` to create the group and show it again. Alternatively choose `12 Rectangle`, draw a box around the members' origins and type `41` to confirm. The first picked object's origin becomes the origin of a picked group.
- **42 Unnest** breaks a group apart. Toggle `11 Unnest TOP` to release the outer group and keep its subgroups, or **Unnest ALL** to release its primitives at every depth. Pick the group. This operation cannot be rejected once applied.
- **43 MoveOrigin** changes a group's reference point with its geometry in place. Pick the group, look for the mark at the old origin and pick the new position. Switch tools to accept, or use bare Enter to reject. Subsequent Rotate, Mirror, Scale, Move or Copy uses the new reference point.

## Edit attributes and line segments

### 64 ATTR Edit

Choose `11 +Display` and pick an object to inspect its attributes on the menu screen. Choose **+Edit** and use `12` to cycle the scope (+Member, then +ALL, then +Group). +Group alone changes the group's own settings and nothing you can see; use +ALL to recolour what is in a group. **+Member** applies to a primitive. **+Group** applies to the top group. **+All** also edits the contents of nested groups. Return to Display and pick again to check the results.

| Edit menu | Procedure |
| --- | --- |
| `14 All Defaults` | Set the wanted current drawing attributes, then pick to apply them together. Line style uses its own command. |
| `15 Edit KIND` | Edit a numeric object flag. A value of `131` fills a closed outline, verified on a rectangle. Type the value, press Enter, then pick the outline. This prompt keeps accepting values afterwards. Use a caret to switch commands, for example `19^` to go to Edit COLOR. |
| `16 Edit PEN` | Enter the new `/P` setting and pick the object. |
| `17 Edit LEVEL` | Enter the new `/L` setting and pick the object. |
| `18 Edit INTENSITY` | Enter the new `/I` setting and pick the object. |
| `19 Edit COLOR` | Enter the new `/C` setting and pick the object. |
| `20 Edit STYLE` | Choose one of the four displayed line styles and pick the object. |

Changes made to the current defaults with slash settings also apply to subsequent new objects. Reset those defaults before drawing further if needed. Use `99` if the screen still shows an old stroke or colour.

### 65 LINE Edit

Use these tools on individual lines and polylines. Release a grouped line with Unnest before editing its vertices. Use a pick close to the intended segment or vertex.

| Line Edit option | Procedure |
| --- | --- |
| `12 Gap Segment` | Pick the line and then two points on it marking the ends of the gap. |
| `13 Trim/Extend` | Pick the line near the end to change and pick the new endpoint on its line. |
| `14 Erase Segment` | Pick the span to hide. The other spans of the polyline stay visible. |
| `15 UnErase Seg.` | Pick the line near the missing span. This can also restore a MoveToPnt gap. For the line in the example below, pick the end of the visible span at `(-2,1)`. |
| `16 Move Vertex` | Pick a segment near the vertex you want to change, then pick the vertex's new location. |

To practise, draw a polyline through `(-5,-2)` and `(-2,1)`, type `22`, pick `(1,-1)`, then pick `(4,2)`. The middle span is hidden. Choose `65`, `15`, then pick `(-2,1)`. The restored span connects the two visible strokes.

## View and drawing defaults

| Command | Effect |
| --- | --- |
| `88 Zoom` | Pick the lower-left and upper-right corners of the desired view. |
| `89 Pan` | Pick the point you want at the centre of the view. |
| `90 FullWindow` | Fit the whole sheet and return to the active drawing tool. |
| `99 Redraw` | Refresh the visible geometry. Use after edits, a level change, or a corrupted transition from text mode. |

The manual lists F9/F10 for zoom in/out and Alt+F1 through Alt+F4 to store a view made with `88`. It describes F1–F4 as recall or quadrant keys, with a different quadrant order from the command card. The Keyboard/VGA test reliably changed the view through `88`, `89` and `90`. Function-key zoom did not reproduce the documented behaviour. The manual describes panning with the arrows on the unlocked numeric keypad for physical pointing-device configurations. With the Keyboard driver those keys move the drawing cursor. Use `89` for an exact pan. View changes leave the geometry in place.

### 98 DrawDefs

| Auxiliary command | Effect |
| --- | --- |
| `11 Ref Grid` | Sets the interval between reference lines on a line grid, initially every tenth line. |
| `12 DOT Grids / LINE Grids` | Switch between dots and lines. Use `/G` to show the grid. |
| `13 Ref Color` | Choose the reference line colour by its first letter, initially blue. |
| `14 Wrk Color` | Choose the work grid colour by its first letter, initially aqua. |
| `16 Set Range On` | Type the lowest level then the highest, pressing Enter after each, to show the range. |
| `17 Set Range Off` | Same input to hide the range. Use `99` to apply the change to the screen. |
| `18 Hitwin` | Change the cursor's hit window. The documented range is 0.015–1.00, with a 0.150 in or 0.300 cm default. |
| `19 X-Grid` | Set the X spacing. This also resets Y, so set X first. |
| `20 Y-Grid` | Set Y spacing independently. Isometric grids tie their displayed X spacing to Y. Switch to the rectangular grid for independent adjustment. |

The manual lists X-Grid and Y-Grid as 28 and 29. Use 19 and 20 in the tested build. If the grid becomes too fine at the current zoom, increase the spacing or zoom in. Grid settings persist in the drawing. Use `/G` to see them after opening. The Rotate and Scale factors and the arrow angle are not saved with it.

## Save, pack, recover and print

### 94 Save/Exit

| Auxiliary command | Effect |
| --- | --- |
| `10 PACK DRAWING` | Reclaims the drawing buffer occupied by deleted records. Wait for **DRAWING PACK COMPLETED**. It can leave old bytes beyond the logical end of the drawing file. |
| `11 Name` | Type the base name for the next save and press Enter. This allows saving to a new file. |
| `12 Path` | Type the DOS destination drive and directory and press Enter, for example `B:` or `C:\DRAWINGS`. The directory must already exist. Writing to a second mounted floppy at B: was verified. |
| `15 Save Drawing` | Write the drawing to disk under the current Name and Path. The sheet stays open. |
| `16 Exit` | Returns to the Opening Menu. When **16 Confirm Exit** appears, press 16 again to discard, or press Enter to reject the exit and use `15` to save. DRAW can ask for confirmation even after opening a drawing only to look. |
| `17 Exit to DOS` | Leaves DRAW for DOS. Save first if keeping the sheet. |
| `19 Delay Factor` | Sets the screen-flipping delay factor. The tested setup starts at 60. |

Save before major edits. The percentage in the status line measures the use of the drawing buffer, so a mostly blank sheet can still be full. The manual advises packing near 95%. For a safe copy, use a different DOS base name with `11`, then save, or copy the file from DOS after closing DRAW. DRAW created a `.BDG` backup when saving an edited drawing after reopening the original. To recover, copy the backup to a new name such as `RECOVER.DWG`, then open that copy.

### File identity and compatibility

DRAW writes a binary Cascade `.DWG`. The extension is shared with other CAD programs. Try files known to be from this Cascade distribution and keep the original before editing. The files checked use 512-byte blocks and have the bytes `02 00 60 00` at offset `0x1000`. The archive's `BENCH`, `FRAME`, `HOMEWORK`, `MV-ROOM`, `ORGCHART`, `SALES` and `U2CNDRAW` drawings all opened in the tested build. If switching to graphics briefly leaves text fragments above the sheet, let the file load and press `90` then `99`. Compatibility with other Cascade product releases has not been established.

Early saves could contain leftover bytes from the resident `RAMBUFF` drawing buffer after the logical end of the object data. Packing the drawing did not clear them. Clearing the buffer before starting `CASSTART` eliminated those bytes in controlled saves. Starting fresh before each example also avoided carrying over previous drawing names or coordinates.

### 97 PrintPlot

Choose a printer under **Printers**. The menu lists `15 Epson (FX,LX,RX)`, `16 Epson MX`, `17 IBM Graphics` and `18 Gemini/Radix`. Select `10 Standard` or `11 Rotated` to send a raster dump of the graphics screen to the chosen LPT port. Esc can interrupt the operation according to the manual. Use FullWindow first for the full sheet or zoom and pan to print a detail. The result is a printer raster at the current view. In the VGA DOSBox-X test, both orientations on the Epson setting sent printer bytes to an LPT1 file capture using `parallel1=file file:SCREEN.PRN timeout:800`. Enable the emulated parallel port when capturing printer output. Physical printer output and the other printer models were not tested.

## Practice drawing

Make the drill plate `JIG.DWG` on the default inch sheet. Enter `27` and pick `(-6,-3)`, `[11,0]`, `[0,4]`, `[-3,2]` and `[-8,0]`. Type `19` to close the outline. Use `30` and `15` to pick the centre and radius point of each hole. For the hole at `(-4,-1)`, follow the centre with `<.65,0>`. At `(2,-1)` use `<.5,0>`, and at `(-1,1.5)` use `<.4,0>`. Type `51`, enter `Jig`, press Enter and place it at `(-5,2)`. Leave the text input with `94^`, then `15` to save. Exit and reopen the sheet by its Active Drawings number to check all three holes and the clipped corner.
