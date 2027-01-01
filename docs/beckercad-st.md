# Using BeckerCAD ST US-1.29 and 1.2 (Atari ST, 1989)

[![A butter print](pictures/beckercad-st.png)](https://youtu.be/2RXwYY3KIHI)

BeckerCAD ST is a 2D drafting program by Jürgen Meyer, published by Data Becker and Abacus. It draws on a sheet of paper with numbered layers. Both English releases save editable `.CAD` drawings. They reopened each other's files in tests, and both write the internal format label `BCAD V1.2`. The **BECKERcad Info…** item under the Atari logo gives the running program's version.

The commands below use the English US-1.29 labels. The startup, native file and plot sections give the tested differences between releases. Behaviors attributed to the Abacus manual come from its printed reference.

There's a [film of drawing a butter print](https://youtu.be/2RXwYY3KIHI) in it.

## Start BeckerCAD

Use ST High monochrome (640 × 400), a mouse and at least 1 MB of RAM. Both releases ran on a 4 MB ST in Hatari with EmuTOS 1.4. US-1.29 also opened a drawing in ST Medium (640 × 200, color). The program rejects ST Low. The disk readmes describe numeric keypad Enter as the 50/60 Hz toggle.

The first disk has `BCAD.PRG`, its `B_CAD.RSC` resource directory, `CADFONTS`, sample `DRAWINGS`, `MACROS` and `PLOTTER`. The library disk supplies the `.LIB` directories of symbols. The auxiliary disk has `BC_OUT.PRG`, the GDOS printing files and `VF_EDIT.PRG`. In emulator distributions the 1.2 set may be supplied as three `.MSA` images and US-1.29 as three `.ST` images. Hatari can mount either.

1. Start the ST in high resolution. On the GEM desktop open the program disk and double-click `BCAD.PRG`. Keep the program's resources and fonts with it.
2. For a hard-drive installation, copy the system files and directories with their names intact. Copy the symbol libraries there too if you want them available without changing disks. Start `BCAD.PRG` from its directory. Keep GDOS and the printer utility for the separate printer setup below.
3. Keep a writable, formatted ST disk available for drawings. With Hatari, an ordinary 720 KB disk image on B: worked for both releases. In one US-1.29 setup the GEMDOS mapped C: drive opened drawings but reported insufficient disk memory when saving native CAD. The same drawing saved on B:.

A fresh session shows `NEW.CAD`, Layer 1 and Pen 0.35 mm. The default sheet is A4 landscape, in millimeters at 1:1 drawing scale. The whole-page display fits the sheet into the window.

## The drawing screen

The menu bar holds the Atari desk menu, **File**, **Layers**, **Range**, **Measure**, **Work** and **Parameters**. The sheet title gives the name, current layer and pen. During drawing the arrow becomes a crosshair and the readout gives the coordinates, dimensions, angles or current prompt.

At the lower left, click **1** for drawing or **2** for construction and editing. Each bar has two rows of ten central icons. The controls at the left and right stay the same. The selected icon is shown in reverse video. Move out through the gray surround before changing tools or using the menu. Once a GEM menu opens, move straight down to the desired item and click when it highlights. If a tool is still waiting for more points, right-click to end a chain or series. The manual lists Atari **Clr/Home** for canceling a function.

| Shared control | What it does |
| --- | --- |
| Single left/right arrows, lower row | Step backward or forward one operation. These stepped through individual segments of a freehand trace. |
| Double left/right arrows, upper row | Step backward or forward repeatedly while held. |
| Narrow blank fields beside the arrows | Hide the entire sheet's objects with the left field and restore them with the right. Use the trash can for permanent removal of a marked range. |
| **TEXT** | Place and type vector lettering. See [Text and fonts](#text-and-fonts). |
| Trash can | Delete the marked range after confirmation. The restore strip did not recover a range deleted this way. |
| Arrow | Pick one object and expose handles and values. |
| Dotted rectangle at upper right | Mark a range on the active layer, across layers, or by group. |
| Dot grid | Switch the construction grid on or off. The manual says input snaps to the grid when enabled, even if a dense grid becomes invisible. Set the step under **Parameters → Utilities**. |
| **1:1** | Open the actual-size scrollable view. It changes the view, leaving the drawing-scale setting alone. |
| **ZOOM** | Click two corners of a region to magnify it. Use the resulting scroll bars to pan. |
| Outlined rectangle at lower right | Return to the preceding zoom. The zoom window's upper-left close box returns to the page view. |

Press **F7** for **System-Information**. It gives paper dimensions, used and free object counts, clipboard capacity, units, drawing scale, the loaded fonts and the zoom factor. The tested 1.2 and US-1.29 sessions each allowed 32,500 drawing objects and showed a 5,000-object copy capacity. The file stores a shape such as a rectangle as multiple objects, so count edges as well as outlines.

## Place points accurately

- Click to give a point at the crosshair. The default paper origin is the upper left, with X increasing right and Y increasing down.
- For an exact point, select the tool, move onto the sheet and press **Tab**. Enter the X value and press Return. Enter Y at the next prompt and press Return. The tool takes the resulting point immediately. Use the current measurement unit for input.
- With the first point of a line already placed in US-1.29, **Shift+Tab** asks for the line length and angle. Enter 50 and then 0, pressing Return after each value, to draw a 50-unit line to the right at 1:1. Angle 90° points up in this construction control.
- Use the arrow keys to move the crosshair. The manual lists Shift with an arrow for a larger step. **F5** sets the direction used by cursor-key movement. Space and Shift+Space move to nearby geometry. The manual identifies them as the next point and the next endpoint.
- In US-1.29, Escape changed the current coordinate readout to zero in a drawing-mode test. Shift+Escape restored the paper-relative readout. The disk readme describes these as returning to the original position and choosing the upper-left reference. Check the X/Y readout before entering another exact point.
- **F6** redraws. Use it after a display change or font load if the screen has yet to refresh.

### Draw and save a measured plate

1. Choose **Parameters → Page format**, leave A4 Landscape selected, and close the small top-left box. Open **Measure → Parameters**, choose Millimeter and 1:1, and close the box.
2. Select **1** and the upper-row **Rectangle**, fifth central icon. Move onto the sheet. Give (40, 40) and (150, 105) with Tab and the separate X and Y prompts.
3. Select **Circle**, first icon on the same row. Give center (95, 73) and a point on the circle at (110, 73). This makes a 15 mm radius on the default sheet.
4. Choose **Measure → Auto** and click a long edge. Use a left click to label one side of the edge and a right click for the other. Choose **Measure → Diameter** and click the circle to add its diameter.
5. Choose **File → Save as…**, select the writable disk, and type `PLATE.CAD` including the extension. Use **File → Open** after restarting to read the drawing back.

## Icon bar 1

The tables read left to right through the ten central icons in each row. The common buttons at either end stay in place when you switch bars.

| Upper row | Points and actions |
| --- | --- |
| Circle | Center, then any point on the circumference. |
| Ellipse | Center, then a corner of the imaginary bounding box to give both radii. |
| Circular Arc | Center and radius point. Move the mouse horizontally to set **Starting Pos**, click, then move it horizontally to set **Ending Pos** and click. Watch the arc preview. |
| Elliptical Arc | As for Circular Arc, using the second point to size both radii. |
| Rectangle | Two opposite corners. |
| Square | Center and a sizing point. |
| Vertical Parallel Lines | Opposite corners of the area, then the number of lines. Four gives two boundary lines and two equally spaced interior lines. |
| Horizontal Parallel Lines | Opposite corners and a count, with horizontal lines. |
| Line | Two endpoints. Use Shift+Tab after the first point in US-1.29 for length and angle. |
| Line Drawing | Start and successive vertices. Right-click to finish the connected chain. Each leg remains a straight line. |

| Lower row | Points and actions |
| --- | --- |
| Concentric Circles | Center, then one click per circumference. Right-click to finish. |
| Concentric Ellipses | Center, then one sizing click per ellipse. Each click supplies both radii. Right-click to finish. |
| Circle Segment | Center, radius, and two angles as for Circular Arc. The program adds two straight edges to the center. |
| Ellipse Segment | Center, two radii, and two angles as for Elliptical Arc. The program adds the two radial edges. |
| Triangle | Click three corners. US-1.29 previews the third corner and all three lengths after the second click. |
| Horizontal Parallelogram | Two ends of the horizontal base, then the offset corner. |
| Vertical Parallelogram | Two ends of the vertical base, then the offset corner. |
| Polygon | Center and size of the enclosing ellipse, then choose rotation by moving the mouse horizontally. Click and enter the number of corners. It draws separate sides. |
| Rays | Common center and a point sizing the enclosing ellipse. Enter the number of rays. |
| Freehand Lines | Hold the left button and move. Release to stop. The trace consists of short connected strokes. |

## Icon bar 2

Start with the required objects on the current layer. Pick a straight line on the side you want a trim to keep. Where a tool asks for a point afterwards, move until the preview is right and click.

| Upper row | What to pick |
| --- | --- |
| Plumb Line | Click the existing line then the point the perpendicular should pass through. The manual says it can meet an extension of the line. |
| Trim First Line | Click the portion of the first line to keep, then click the second line that supplies the cut. The second line keeps its full length. |
| Trim Both Lines | Pick each line on the side to keep. They meet at their intersection. The manual also describes extending disjoint lines to meet. |
| Break Line | Pick the line anywhere to split it at the midpoint. It looks unchanged until one half is selected or moved. |
| Rounding Corners | Click the two legs on their retained sides. **Parameters → Utilities → Curve** sets the corner radius. It can join two legs that stop short of each other. |
| Create Chamfer | Pick two segments near their desired ends. The tested operation joined the nearest ends with a new straight segment. |
| Pull Lines | Pick a single segment, move to the new joint and click. The two original endpoints stay in place while the joint follows the pointer. |
| Pull Corners | Pick the existing meeting point of two lines, move it and click. The remote ends stay put. |
| Change Line Length | Pick near the end to change. Slide it along the original line and click to set the length. |
| Angle | Pick a line near the endpoint to start from, enter the requested angle in degrees (0–360), then set the length by click. |

| Lower row | What to pick |
| --- | --- |
| Three-Point Circle | Three distinct points on the circumference. Points nearly on one line can produce a large circle. |
| Three-Point Arc | Three points the arc should pass through, in order. In US-1.29 the second click lies on the curve. |
| Concentric Circle/Arc | Pick the existing curve, then size the new circumference. The common center is retained. This was checked for circles. |
| Tangent between Point and Circle | Pick the circle and the point the tangent should pass through. Use the preview or a different pick on the curve for the required side. |
| Tangents between Two Circles | Pick both circles. The two outside tangents are added and the original circles split into arcs at contact. |
| Break Open Circle/Arc | Pick the two break positions on the curve. On a circle, both arcs can remain visible until selected separately. The manual describes an additional removal prompt for arcs. |
| Trim Line at Circle | Pick the circle, then click the side of the line to keep. In tests, this cut a diagonal that crossed the circumference once and worked for either side. A horizontal line crossing twice stayed intact. |
| Draw Ellipse from Rectangle | Give opposite corners of an imaginary bounding rectangle. The result is the ellipse. |
| Ellipse Within a Rectangle | Give opposite corners. The tool draws the ellipse and its tangent-sided box. |
| Crosshatch | Mark a closed outline as a range, then click the hatch icon. Set the pattern and spacing first under **Parameters → Crosshatch**. |

To hatch a closed area, enclose its boundary in the range. A single rectangle marked with the upper-right dotted rectangle in **Active** mode and hatched with factory settings filled with 5 mm-spaced vertical lines. The hatch geometry stayed on the drawing after a restart. **Parameters → Screen setup → Hatching** controls hatch visibility.

## Edit one object or mark a range

Click the shared arrow, then click a stroke. A line shows endpoint handles and a middle handle, with length and angle in the readout. A conic shows a nine-handle frame. The manual describes dragging a middle handle to move an object, dragging end or side handles to reshape it, and using the right mouse button at the middle handle to duplicate. Use **Backspace** to remove a selected line or arc. To restyle a line, set the desired **Parameters → Lines** defaults, select the line with the arrow, press **L**, then click away.

The manual describes special selections for freehand strokes, hatching and dimensions. Picking a freehand stroke smooths it slightly. Picking part of a hatch offers a choice of one stroke or the whole hatch, with whole-hatch commands to remove it or change its line style. Picking a dimension offers move and delete, with two arrows in the dialog to start a move.

For an operation on several objects, click the upper-right dotted rectangle. Choose **Active** to work within the current layer, **Visible** for the across-layer range mode, or **Group** to select an existing group by clicking one member. With Active or Visible, click opposite corners to surround the objects. The title gives the selection count. Use Active when you must restrict the edit to one layer. The Abacus manual's description of Visible allows objects on switched-off layers in at least the deletion example, so check the count before a destructive operation.

| Range command | Action |
| --- | --- |
| Load symbol, Ctrl+F1 | Load a `.SYM` and place the floating preview with a click. |
| Save symbol, Ctrl+F2 | Save the marked geometry to a `.SYM` file. |
| Cut, Ctrl+F3 | Copy the range to a selected F1–F10 clipboard slot. In US-1.29 this left the source in place. |
| Paste, Ctrl+F4 | Choose the same slot and click the destination of the floating range. |
| Copy | Pick a destination for a new copy. The source stays visible. |
| Move | Pick the destination for a range taken from its previous position. |
| Shape | Move horizontally to scale the marked range proportionally using the dotted preview, then click. |
| Turn, Ctrl+D | Enter an angle. The range turns about its center. |
| Rotate, Ctrl+R | Pick a pivot, the number of copies and the angle step. The selected original remains alongside the rotated copies. |
| Mirror (X-axis), Ctrl+V | Move the horizontal mirror guide and click to add the reflected copy. |
| Mirror (Y-axis), Ctrl+H | Move the vertical mirror guide and click to add the reflected copy. |
| Fix, Ctrl+F | Protect the marked objects. Range transformations become unavailable for those objects. |
| Delete fix | Confirm to release the protection and restore access to the range operations. |
| Change lines | Set the new **Parameters → Lines** defaults, mark the range, choose this command and confirm. |

Use the trash can to delete the whole marked range. In the **Work** menu, **Group** (Ctrl+G) associates the marked objects. It leaves the geometry where it is. Use **Ungroup element** and pick one member to detach that element. The other members remain a group. The group survives reopening a CAD drawing.

## Layers

The printed manual specifies up to 300 numbered layers. New objects go on the layer shown in the title bar.

| Layers command | Effect |
| --- | --- |
| Overview, Ctrl+[ | Show the layer grid. US-1.29 marks the current layer with dots, other visible layers in reverse video and uninstalled numbers in gray. Use the close box to return to the sheet. |
| Add | Install the next numbered layer and make it current. |
| On | Enter the number to make current. The former current layer can stay visible. |
| Remove | Enter the number and confirm. This clears its objects. The tested empty layer number was still selectable with On. |
| Activate | Show the specified layer and keep the current layer. |
| Deactivate | Hide the specified layer. Deactivating the current layer raises an alert. |
| All off | Hide all layers other than the current one. |
| All on | Show every installed layer. This can reveal a drawing that opens blank. |

The layer numbers on objects survive saving. The visible/hidden switch did not survive the tested save and reopen. For example, use one layer for outlines and another for dimensions, then use All off to inspect the outlines. Use All on after reopening if a supplied drawing comes up blank, as happened with the bundled `COLUMBA.CAD`.

## Dimensions and measurement settings

| Measure command | Operation |
| --- | --- |
| Manual | Click two arbitrary points. This adds a dimension directly between them. |
| Auto, Ctrl+X | Click an existing line. Left and right clicks place the measurement on opposite sides, with extension lines. |
| Diameter, Ctrl+O | Click the circle at the desired direction. It adds a diameter line and value. The manual specifies rounding to 15° directions. |
| Radius, Ctrl+Q | Pick the circle where the radius should point. The manual also describes using it with circular arcs. |
| Special | Pick the object, move the bent leader out and click its end point. This was checked with a circle radius. The manual also describes short lines. |
| Angle, Ctrl+W | Pick the two joined legs, counterclockwise according to the manual. An angle arc and label appear at the common endpoint. |
| Parameters, Ctrl+M | Set the drawing scale, unit suffix, display precision, unit, and dimension end mark. |

**Measurement parameters** starts at 1:1 with the unit suffix off, precision 1.0 and Arrow selected. Choose precision **1**, **1.0**, **1.00** or **1.000**, and **Arrow**, **Line** or **Point** for the end marks. Available units are Millimeter, Centimeter, Decimeter, Meter, Inches, Feet, Yard and Fathom. The US-1.29 dialog offers decimal or fractional presentation of inches and feet. To change the drawing scale, click the denominator, clear it with Escape, type the value and press Return. Going from 1:1 to 1:2 left existing shapes in the same position on paper. The measurement scale survived reopening. Set paper size under **Parameters → Page format**. Use **ZOOM** for a different screen magnification.

## Parameters menu

The small close box at the upper left returns from most dialogs after the settings are chosen. For editable numbers, click the value, clear it with Escape, type the new value and press Return.

| Parameters command | Settings |
| --- | --- |
| Page format | Choose a size from **Metric (DIN)**, **Metric Oversize**, **Engineering** or **Architectural**, and choose Landscape or Portrait. A3 Portrait reports 297 × 420 mm. In the test the objects stayed in the same paper coordinates. |
| Utilities, Ctrl+A | **Coordinates**, **Size**, **Ruler**, **Invert** and **Crosshair** switches. Coordinates and Size control the drawing readouts, Ruler shows scales along the page, and Invert reverses the display. **Grid** sets the grid spacing and **Curve** the fillet radius. Both start at 10 mm. |
| Screen setup | Show or hide **Measurement**, **Freehand**, **Hatching**, **Text** and **Line size**. US-1.29's readme describes Line size as drawing with pen widths while zoomed. Press F6 after closing if needed. Turning annotation display off leaves the annotations in the drawing. |
| Lines, Ctrl+L | Select one of eight pattern samples and a width of Hairline, 0.25, 0.35, 0.50 or 0.70 mm. Default is solid 0.35 mm. A wide patterned line can look solid on screen according to the manual. |
| Crosshatch | Choose vertical, horizontal, rectangular grid, descending diagonal, ascending diagonal or diagonal grid. **Space** sets spacing. The factory setting is vertical at 5 mm. |
| Text, Ctrl+T | Set the lettering defaults described below. |
| Load | Read `BCAD.PAR` directly from the program directory. In a test it reset rulers and inversion while leaving the open drawing's paper size alone. |
| Save | Confirm **Save parameters!** to write `BCAD.PAR` beside the program. It is read again on launch. Use a writable program disk or directory. |

The main keyboard digits **0–4** in US-1.29 select Hairline, 0.25, 0.35, 0.50 and 0.70 mm in that order when drawing. The system README assigns keypad digits to the line patterns. The pattern shortcut did not change the sample with the tested emulator key mapping. Use **Parameters → Lines** when the keypad mapping is uncertain.

## Text and fonts

Open **Parameters → Text** (Ctrl+T) before inserting lettering. Select **Bold**, **Italic**, **Underline**, **Mirrored** or **Proportional** as needed, and set the **Angle**, width and font. The width buttons are **Cond.**, **Normal**, **1 1/2**, **Exp.** and **2 1/2**. Choose **Font 1** or **Font 2** and a height of 1.5, 2.5, 3.5, 5.0, 7.0 or 10.0 mm. **Choice** accepts a custom height. The printed reference gives its range as 0.5–100 mm. The defaults on a fresh sheet are Font 1, Normal width, 3.5 mm and angle zero.

1. Click **TEXT**, then click the location of the first character on the sheet.
2. Type the label. Return starts another line and Backspace removes a character during entry.
3. Press Escape to end entry. The manual lists Ctrl+U for underline, Ctrl+P for proportional spacing, Ctrl+N for normal, Ctrl+Z for the next font, Ctrl+K for italic and Ctrl+S for reversing direction during text entry. These assignments apply in the lettering tool.
4. For existing text, the manual describes clicking a character with the arrow tool to delete that character or the entire line.

**Work → Load fonts** (Ctrl+Z) opens the `.FNT` selector, usually in `CADFONTS`. To check a newly loaded font, use **Work → Display fonts** (Ctrl+Y) for the character grid or F7 for the font slots. In one test F6 was needed to repaint the drawing after loading. If Y and Z are swapped by an emulator's keyboard layout, use the menu. The installed set includes STANDARD, ANTIQUA, DRAFT, GREEK and SCRIPT. Keep the font files accessible when moving drawings between machines.

### Make a vector glyph

Use the auxiliary disk's **VF_EDIT.PRG**, identified as *VF_EDIT Fonteditor* 1.3 by Carsten Peters. Its large editing field is on the left, with a small actual-size preview beneath. The information panel and character grid show the selected key and character slot. Scroll and guides are described in the manual's font editor appendix.

| Left column, top to bottom | Right column, top to bottom |
| --- | --- |
| Grid | Assign the edited glyph to the selected slot |
| Draw Line | Mirror vertically |
| Connected Lines | Mirror horizontally |
| Edit Line | Load a font, disk icon **L** |
| Clear | Save the font, disk icon **S** |
| Assign to a typed key | Quit |

The separate **UNDO** control is below the information panel. Load an existing font as a starting point or start with the blank font. Pick a letter in the character grid, click **Clear** to start that glyph afresh, and use **Draw Line** with two points per stroke. **Connected Lines** follows a sequence of strokes. **Edit Line** exposes the stored line for changes. The manual describes up to 20 strokes per glyph. Click the upper-right assign control to put the edited strokes back in the selected slot. Save as a new `.FNT` with **S** and use Work → Load fonts in BeckerCAD. Quit asks whether to save before leaving.

## Symbols, libraries and parts lists

The symbol disks offer sets for architecture (`ARCHITEC.LIB`), electronic components (`DIN40700.LIB`), electrical technology (`DIN40712.LIB`), electrical installation (`DIN40717.LIB`) and fluid power (`ISO_1219.LIB`). These directories contain standalone `.SYM` files. Appendix A of the manual matches the artwork to the filenames. **Work → New library** (Ctrl+B) creates a new directory on the current drive. Enter a short name without the automatic `.LIB` extension.

To make a reusable symbol, draw its component lines and curves, mark a range around them and choose **Range → Save symbol**. Supply the full filename including `.SYM`. It asks for the filename and uses the range's bounding rectangle. To place it, choose **Range → Load symbol**, open the file and move the floating preview to the target. A triangle tested at 1:1 hung from the upper-left corner of its box. Click to commit. The placement becomes ordinary, grouped drawing geometry. Saving a symbol flattened the original group identity in the tested files.

**Work → Parts list** counts placed symbols. Pick **Save** to write the separate `.PRT` report, **Delete** to clear the internal list, or **Cancel** to return. A single placement of `BRACKET.SYM` would give a line such as `BRACKET.SYM 1`. The printed manual also describes tracking copies made immediately after loading a symbol. Open the saved report in a text editor. The drawing and any report already on disk survive clearing the internal list.

## Draw with the macro interpreter

**Work → Interpreter** (Ctrl+I) opens a text editor for BeckerCAD's stack-based drawing language. Numbers go before the command and positions are in the selected measurement unit. Y increases down the paper. A macro writes drawing entities into the current sheet. Save the source separately as `.MAC`.

On a fresh 1:1 millimeter sheet, enter these four lines for a small open tray profile.

```text
35 45 moveto
50 75 lineto
105 75 lineto
120 45 lineto
```

Press **F2** to save the text and **F4** to run it. The editor stays open at the end of the run. **F10** returns to the drawing, where the strokes appear. If you make another run, it adds another set of objects.

| In the interpreter | Action |
| --- | --- |
| F1 Load | Replace the buffer with a macro from disk. |
| F2 Save | Write the buffer to a `.MAC` file. |
| F3 New | Confirm to clear the buffer. |
| F4 Run | Execute the buffer on the current drawing. |
| F5 Link | Append a file to the buffer. |
| F6 List | Send the listing to the printer, as described in the manual. |
| F7 Find | Find a string in the source. |
| F8 Free | Show used and free lines. |
| F9 Help | Open **Command overview**, a scrollable list of operations and arguments. |
| F10 Exit | Leave after confirmation. Save the macro first if you want to keep the source. |

On the CAD screen, **F9** followed by a function key assigns a file to that key. **F8** displays the macro layout and **F10** followed by the assigned key runs the macro directly. Ordinary and shifted F1–F10 give separate slots. The assignments belong to the CAD screen. Inside the editor F8–F10 operate on the buffer and help.

**Command overview** is the in-program reference. The Abacus manual calls the language PS and gives a limit of 77 characters per editor line. Insert toggles overtype, Ctrl+Insert creates a line, Ctrl+Delete removes a line, and Ctrl+F continues a search. Variables are case-sensitive, with up to 100 names according to the printed reference. Operators can be written in either case. Use parentheses for a text string and a percent sign to start a comment.

| Group | Main operations |
| --- | --- |
| Movement and geometry | `x y moveto`, `x y lineto`, relative `rmoveto` and `rlineto`, `x y box` for an absolute opposite corner and `x y rbox` for a relative one. Use `r circle`, `rx ry ellipse`, `x y r from to arc` or `arcn`, and `closepath` to return to the last start point. |
| Arithmetic | `add`, `sub`, `mul`, `div`, `idiv`, `mod`, `neg`, `sqr` (square root), `sin`, `cos`, `tan`, `atn`, `log` and `log10`. `dup` copies the top stack item. |
| Values and loops | `/name value def` assigns a variable. `pi`, `e`, `workb` and `workh` are preassigned. A count followed by a body inside braces repeats the body. The manual lists up to ten nested loops. |
| Label and style | `(label) show`, `n setpen` (0–4), `n setdash`, `n scalefont`. |
| User input | `input` requests a value. `getcursor` takes a clicked point and sets `cursorx` and `cursory`. |

Things found by running macros in US-1.29:

- **Arcs do not wrap through 0°.** `80 60 30 315 45 arc` drew the long 270° arc, open to the right, not the 90° arc across zero. `80 60 30 315 405 arc` drew only a dot.
- **A second piece of text can crash.** A macro that showed `ABC` and then `DEF` at another place sent the program back to the desktop in all three tries, one of them split into two macros. Type several lines with the **TEXT** tool instead. Save before running such a macro.
- `setpen` does not change lettering, and an empty string `()` adds nothing.
- Lettering from `show` takes the attributes set under **Parameters → Text** (bold, italic, underline, mirrored, angle, width) and the loaded font.

If you see **Not Enough Parameters**, check the operands before the command and separate them with spaces. **Structural Error** calls for checking balanced loop braces. The manual gives limits of 100 items on the stack and ten nested loops. Reduce unused values or nesting for **Stack Full** or **Too Many Loops**. Check the command against F9 Help for an unrecognized instruction. Test a changed macro on a disposable drawing, since commands before an error may already have drawn objects.

## Files and the GEM Item Selector

| File command | Use |
| --- | --- |
| New drawing, Ctrl+N | Clear the sheet after confirmation. The prompt defaults to No. |
| Open, Ctrl+; | Open a `.CAD` drawing. On an occupied sheet, confirm the discard prompt after saving the current drawing. |
| Save, Ctrl+S | Save to the current name and keep the old named file as `.BAK`. For a new sheet it asks whether to use `NEW.CAD`. Choose No for the selector and a different name. |
| Save as… | Write the drawing using a new name or location. Give the extension explicitly. |
| Save picture | Select two corners and write a raster image of the region to `.PIC`. |
| Plot, Ctrl+P | Load a driver and send the current drawing to a plotter, printer interface or file. |
| Delete file | Pick a file in the selector. Confirming the selector immediately deleted it in US-1.29. |
| Rename file | Pick a file and give the new full name at the filename prompt. |
| Quit | Confirm to return to the desktop. Save before quitting. |

In **ITEM SELECTOR**, drive buttons change the selected drive. Wait for the list to populate and the hourglass to clear. **Directory** contains the path and file filter, such as `C:\PLOTTER\*.PLT` or a path relative to the current drive. Edit it and use Return to refresh the list. **Selection** is the current name. Double-click a listed file to open it, or click once and use OK or Return. To save, focus Selection, press Escape to clear it, and enter a name such as `PLATE.CAD`. The 1.2 selector saved an extensionless filename when given one. A native drawing saved successfully to B: can be kept there or copied to a hard drive for later reading. In Hatari, quit the emulator normally to flush the writable floppy image before copying it from the host.

| File | Contents |
| --- | --- |
| `.CAD`, `.BAK` | Editable drawing and preceding save. Both releases use the same V1.2 drawing label. |
| `.SYM`, `.LIB` | Reusable symbol file and symbol library directory. |
| `.MAC`, `.PRT` | Macro source and parts-count report. |
| `.FNT`, `BCAD.PAR` | Vector font and the CAD program's saved defaults. |
| `.PIC` | Screen bitmap from Save picture. |
| `.PLT`, `.PLF` | Plot driver and plotted device stream. |
| `GEMFILE.GEM`, `B_OUTPUT.PAR` | GDOS metafile export and the printer program's form length. |

## Pictures, plotters and printing

### Save a bitmap

Choose **File → Save picture**, click opposite corners of the region, and give a `.PIC` filename. The result briefly fills the screen before returning to the drawing. The Abacus manual describes this with reference to PaintPro and DEGAS. The US-1.29 monochrome result tested here is a raw 640 × 400 bitmap, with 80 bytes per row, high bit first and set pixels black. For a modern reader, write the ASCII header `P4\n640 400\n` before the raw bytes to make a PBM picture. The backslash-n notation represents newline bytes.

### Plot directly from the editor

1. Save the drawing to a writable drive with a name. Open **File → Plot**.
2. Choose **Load driver** and select a `.PLT` under `PLOTTER`.
3. Choose **Parallel**, **Serial** or **File** under Interface. Under Plot mode choose **Reduced**, **Trimmed** or **Divided**. The names refer to fitting the page, taking a region at full size or outputting a large page in sections.
4. In version 1.2, **File** and **Trimmed** followed by **Plot** saved the device stream beside the source CAD, using the source basename and `.PLF`.

The bundled `HPGL.PLT` and `EPSON.PLT` produced HP-GL and Epson HI-80 plotter data in 1.2, even though the tested dialog showed zero for X-size, Y-size and Pens. The Epson plotter stream uses vector **MA** and **DA** instructions. Use the separate GDOS program for an Epson dot-matrix printer. The bundled `PS.PLT` returned **Plotting error!** under both tested releases, and one 1.2 run returned to the desktop with a processor error. US-1.29 also returned **Plotting error!** with the other two supplied drivers and left an empty `.PLF`. Use 1.2 to produce a file with the tested HP-GL or Epson plotter driver.

### Run the GDOS printer program

The auxiliary disk includes **BC_OUT.PRG** (BeckerCAD ST Printer Program V 1.4), `AUTO\GDOS1_1.PRG`, `ASSIGN.SYS`, and the device drivers `PRINTER.SYS` and `META.SYS`. GDOS must be resident before running BC_OUT. The default `ASSIGN.SYS` uses device 21 for the printer and device 31 for the metafile. The auxiliary readme describes copying the driver that matches the printer from `PRINTER` into the disk root as `PRINTER.SYS`. The US-1.29 disk's supplied driver is for the Epson FX-80.

1. Use a writable copy of the auxiliary disk as A: with its AUTO folder and driver files. Include `B_OUTPUT.PAR`, the fonts in `CADFONTS` and the drawing you plan to print. Boot in ST High and launch `BC_OUT.PRG`. In Hatari you can auto-launch `A:\BC_OUT.PRG` and use its parallel printer capture to retain the spool as a host file.
2. Choose **File → Open** to load the drawing. **Layers → Overview** shows the available print layers. Click a number to show or hide its objects in the output view.
3. Under **Parameters → Form length** enter the page length in inches. The manual gives 2–12 inches and a default of 11. The dialog saved a changed value in `B_OUTPUT.PAR` and read it after restart.
4. **Print → Reduced** fits the whole drawing. **Trimmed** outputs the part that fits at full scale. **Divided** starts with the first page of a full-scale, multi-page output. On a single-drive setup, the utility asks for the driver disk and a formatted writable disk. In the tested setup the writable auxiliary copy covered both prompts and the FX-80 driver printed a complete raster spool.
5. **File → Exit** returns to GEM. The leftmost menu's **Information** command identifies the utility.

### Write a GEM metafile

The auxiliary readme documents **Print → Metafile** producing `GEMFILE.GEM`. In Hatari the supplied device 31 driver tried to use the literal name `GEMFILE.GEM/0`. On a working copy of the bundled `META.SYS`, inspect offset `0x14C9` for bytes `2F 30`, preceded by ASCII `GEMFILE.GEM`. For this binary, replace those two bytes with `00 00` to terminate the filename. Keep the unmodified copy separately.

Use a writable mapped C: with the adjusted driver, `AUTO\GDOS1_1.PRG`, `ASSIGN.SYS` with its `31 META.SYS` entry, `BC_OUT.PRG`, `PRINTER.SYS`, `B_OUTPUT.PAR` and `CADFONTS`. Start BC_OUT in ST High, open a drawing from C: and select **Print → Metafile**. This wrote `GEMFILE.GEM` on both EmuTOS 1.3 and 1.4. The same adjustment on a floppy-only boot did not produce the file. The metafile is editable vector output for software that reads GEM VDI metafiles.

## References

- Jürgen Meyer, *BeckerCAD ST*, English Abacus manual. Chapter 1 covers installation, chapter 3 contains tutorials and chapter 4 is the system reference. Appendix B is the font editor, C and D cover output, and E lists keyboard assignments. [Original Abacus manual scan](https://www.atarimania.com/st/files/beckercad_us_1_29_abacus_software_manual.pdf)
- The system disk `README` describes edition-specific keyboard and display changes. The auxiliary disk `README2.DOC` describes GDOS, printer driver naming and Metafile.
