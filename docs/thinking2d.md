# Using Thinking2D 3.0 (32-bit Windows, 2000)

[![A pierced tin panel for a pie safe](pictures/thinking2d.png)](https://youtu.be/pawX_s_XZ5s)

Thinking2D is a mouse-driven 2D drafting program by Mayank Malik of Delhi College of Engineering. Gaurav Khandpur wrote the 3.0 help, and the package credits Vishal Khatter for input on planned engineering-design modules. Drawings are stored as a sequence of operations that you can replay. Opening a drawing usually shows the first step, an empty sheet. Click **Last Step** on the lower toolbar to see the finished drawing.

There's a [film of drawing a pierced tin panel for a pie safe](https://youtu.be/pawX_s_XZ5s) in it.

## Start Thinking2D

The 3.0 package is `thk2d301.zip`. Its manual lists Windows 95, 98 and NT and describes running `SETUP.EXE` for installation and Start menu shortcuts. The executable also ran directly from the extracted folder under Wine. If starting it directly, start `2DCad.exe` with its folder as the working directory so it can find `tips.txt`. Keep the `help` and `samples` folders with the program. Open `help/Contents.html.htm` in a browser for the original illustrated manual. The executable's **Help** menu has **Tip of the Day** and **About Thinkin...**. The Tips dialog's **Next Tip** advances to another tip. Clear **Show Tips on StartUp** to go straight to the drawing next time. To add tips, edit the plain-text `tips.txt` with one tip per line.

The 3.0 About box identifies the program as shareware. The manual describes a 30-day trial. The workflows in this guide were exercised during ordinary startup with no registration prompt. The companion `think2d.zip` is the 2.0 freeware edition and also starts at `2DCad.exe`. Check **About** when both are installed. The 3.0 help and its copyright notice give 2000, while the ZIP's timestamps read 1998. [Original distribution on Simtel](https://discmaster.textfiles.com/browse/10267)

## Draw, save and reopen a first sheet

1. Choose **Tools → Line** or click **Straight Lines** at the left of the lower toolbar. Press the left mouse button at the start, drag to the end, then release. The status bar displays `x` and `y` at the pointer. While you drag, it also shows `dx`, `dy`, distance `dr`, and angle in degrees.
2. Choose **Tools → Rectangle**. Drag from one corner to the opposite corner. With **View → Centre** on, the rectangle has a small cross in the middle.
3. Choose **File → Save** or press **Ctrl+S**. Give the drawing a name such as `first.2d`. You can use **Save As** to give the active drawing a second filename.
4. Choose **File → Close**, then **File → Open** or **Ctrl+O**. Open the file you saved and click **Last Step** to show both operations.

**File → New** (**Ctrl+N**) makes another sheet. Thinking2D keeps sheets in separate child windows within the main window. Double-click the sheet's inner title bar or use its maximise button for more drawing room. Restore the child window to switch among overlapping sheets. **File → Close** closes the active sheet. The numbered recent files in **File** provide shortcuts to previously opened documents. **File → Exit** closes Thinking2D and offers to save changed drawings. With every sheet closed, the menu shortens to **File**, **View** and **Help**. Make or open a sheet to get the drafting menus back.

Each saved sheet contains the ordered drawing actions. Use these controls to inspect or edit the sequence.

| Control | Effect |
| --- | --- |
| **First Step** | Show the state before the first action. Its toolbar icon is the left arrow with an end stop. |
| **Edit → Move Forward** and **Go Backward** | Step through the action list one entry at a time. Use the curved arrow buttons on the lower toolbar as shortcuts. |
| **Last Step** | Show all the saved actions. Its toolbar icon is the right arrow with an end stop. |
| **Play Animation** | Play the construction from the start through the last step. The supplied tips advise waiting for playback to finish before attempting another action. |
| **Edit → Undo**, **Ctrl+Z**, or the red **X** | Remove the last operation from the history. For a compound drawing command, such as Parallel Line, one visible result can contain more than one action. |
| **Edit → Delete All** | Clear the active drawing's operations. |

Keep a copy before editing a saved drawing's history. **Go Backward** is the control for inspecting an earlier stage, and **Last Step** is the quickest way back to the completed view. If saving is disabled for a fresh sheet, place a mark and undo it to make a saveable empty sheet.

## Grid, units and the view

In the upper row, the four consecutive grid icons are **Small Grid**, **Medium Grid**, **Large Grid** and **Extra Large Grid**. Choose a smaller grid for finer positioning. **Grid Mode** (the boxed G) toggles the grid. With the grid hidden in the tested build, a drag gave unsnapped endpoints. **View → Free Motion Grid** lets the pointer move between the visible grid points. The toolbar button **Synchronize Mouse with Grid** switches snapping while the grid is on. Check the position readout when lining a new endpoint up with an existing mark. Right-drag in the drawing area or use the scrollbars to move around the sheet. Saving a copy after right-dragging produced the same coordinates as before the pan. Release the right button before drawing with the left button. The readme mentions stopping MouseLmp on systems where it intercepts right-button scrolling.

**Options → Units** chooses the coordinate mapping. The manual gives the following sizes. Status and default measured-line labels use the logical numbers in the chosen mode. In a save comparison, merely switching from High Metric to Low Metric preserved the file bytes. A High Metric reading of 5250 represents 52.50 mm.

| Units | One logical unit |
| --- | --- |
| **High Metric** | 0.01 mm. This was the startup mode. |
| **Low Metric** | 0.1 mm |
| **High English** | 0.001 in |
| **Low English** | 0.01 in |
| **Twips** | 1/1440 in |

The original manual also lists a one-pixel mapping called **Screen Pixels**. The running 3.0 Units submenu ended at **Twips**.

**View → Toolbar** and **Status Bar** show or hide the respective controls. **View → Refresh Screen** or the two green arrows redraws the active sheet and clears stray preview marks. **View → Centre** sets whether new eligible marks carry a centre cross. The two magnifiers are **Zoom In** and **Zoom Out**. In the saved test, one Zoom In multiplied the coordinates by 1.25 with integer rounding. **InvertX** mirrors a drawing left to right, and **InvertY** mirrors it top to bottom. The menu commands and their ABCD buttons operate on the drawing's coordinates, with the mirror position depending on the visible area. Both reflections persisted when saved and reopened. Save the original before using the magnifiers or reflections on a dimensioned drawing. The supplied tips warn that excessive Zoom Out can leave a blank view.

## Shapes in the Tools menu

Set colour, centre marks, pen or fill before drawing. The lower toolbar repeats the shape commands in outline and filled pairs.

| Command | Mouse operation |
| --- | --- |
| **Line** | Drag between endpoints. Use **Lines → Single** or reselect **Line** for an ordinary independent straight segment. |
| **Rectangle**, **Rect Fill** | Drag between opposite corners. Rect Fill uses the current fill pattern. |
| **Rect Round**, **Rect Round Fill** | Drag between opposite corners for an outline or a filled box with rounded corners. |
| **Ellipse**, **Ellipse Fill** | Drag the opposite corners of the axis-aligned box around the ellipse. |
| **Radial Circle**, **Radial Circle Fill** | Drag from the centre to a point on the circumference. The distance from centre to release sets the radius, so a diagonal drag works. |
| **Arc** | Draw the ellipse box and pick two directions as described below. This gives just the curved edge. |
| **Chord** | Make the same picks to draw the arc with a straight edge between its endpoints. |
| **Pie** | Draw the arc and two sides from its endpoints to the centre. |
| **Filled Chord**, **Filled Pie** | Make the same picks for a filled sector. Both entries gave a sector closed at the centre in 3.0. |

For an arc, chord or pie, first drag from one corner of the containing ellipse to the other. Release. Click and release outside the ellipse on the starting side, then press again near that point and drag to the ending side. Release to finish. The picks are directions from the centre, so you can pick beyond the rim. For a quarter of an ellipse, try the right side and then the top. The tips describe the default sweep as counterclockwise. If you get the longer complementary sweep, undo and reverse the picks. Refresh the screen if the construction outline remains.

**Bezier Curve** is the wavy button beside Straight Lines on the lower toolbar. Drag from start to end to establish the span. Drag the two control handles into place, one at a time. The two controls pull the curve towards them, so move one above and one below the initial span for an S. The straight span and handles are construction aids. Use **Refresh Screen** after the last drag if ghost geometry remains.

## Lines menu and dimensions

- **Single** makes a free-standing straight segment. **Double** and **Triple** were disabled in the tested 3.0 menu. Use **Modify Options** for a thicker stroke or **Parallel Line** for two distinct strokes.
- **Centric Lines** draws a fan. Click and release at the common origin. Click each endpoint individually. **Options → Refresh Centric Line** lets the next click define a new origin, for example to make a second fan. The lower toolbar button resembles several rays meeting at a point.
- **End Connected Line** draws a chain. Click the start, then click each vertex. Each segment ends at the next vertex. **Options → Refresh End Line** starts a separate chain on the next click. This is a convenient way to outline a piece with corners. The lower toolbar button looks like a bent line. A starting click can add a zero-length step to the saved sequence.
- **Parallel Line** draws a base line and an offset line in one drag. Set the gap with **Options → Modify Options → Parallel Line Distance**. The tips describe the default offset as to the right relative to the line's direction. Reverse the drag to try the other side. Both strokes have independent native line records. The toolbar shortcut is the pair of vertical lines.
- **Measured Line** or **Measure** draws a labelled dimension. Drag between the two points to measure. The dialog **Add Measured Distance ...** proposes the length in the current logical units. Replace the text to supply a custom label, or accept it with **OK**. Choose **Don't Ask me again** to use the calculated label automatically on subsequent drags. Set the colour before drawing. The manual describes the measurement line's thickness as fixed. The measurement is its own operation. If you redraw the underlying shape, draw a new measurement as well.

## Colour, pen and fill

**View → Color** or the multicoloured palette icon sets the colour for new strokes or fills. Choose a basic swatch or expand the dialog with **Define Custom Colors** and set your own colour. Select the tool and draw after choosing the colour.

**PenStyles** offers **Solid Pen**, **Dash**, **Dotted Pen**, **DashDotted Pen** and **Double Dotted**. Use the minimum **Line Thickness** in **Options → Modify Options** for dash and dot patterns. Set a wider pen there for a heavy solid stroke. Outline tools use the pen, while the filled counterparts use the fill menu.

| Fill Styles entry | Pattern |
| --- | --- |
| **Solid Fill** | Uniform colour |
| **Diagonal Down** | Diagonal hatch in one direction |
| **Cross Fill** | Horizontal and vertical hatch |
| **Diagonal Cross** | Crosshatched diagonals |
| **Diagonal Up** | Diagonal hatch in the other direction |
| **Horizontal Fill**, **Vertical Fill** | Hatch along the named direction |
| **Bit Arrow**, **Bit Big Cross**, **Bit Circle** | Repeated bitmap motifs |
| **Bit Horizontal Sine**, **Bit Vertical Sine** | Repeated wave motifs |
| **Bit Small Cross**, **Bit Diamond** | Repeated small crosses or diamonds |

Choose a pattern, then draw with **Rect Fill**, **Rect Round Fill**, **Ellipse Fill**, **Radial Circle Fill**, **Filled Chord** or **Filled Pie**. Draw a separate outline if you need a conspicuous border around a hatch. The original manual's fill page illustrates the first seven patterns. The seven bitmap choices appear in the running program.

## Radial, concentric, thread and freehand tools

- **Radial Tool** is the small red diagonal-arrow button midway along the lower row. It is a modifier for the shape you choose. With it on, drag a Rectangle or Rect Round from its centre outwards to make a square or rounded square. For a circular Arc, Chord or Pie, use the radial drag for the first stage, then make the usual two directional picks. The Ellipse button keeps its ordinary two-corner behaviour. For a full circle, use the separate **Radial Circle** or **Radial Circle Fill**. Turn Radial Tool off when you go back to ordinary box-based rectangles.
- **Options → Concentric Mode**, also the blue target icon, adds a second outline around eligible shapes. Change the gap with **Concentric Distance** in **Modify Options**. Draw a Radial Circle, Rectangle or Ellipse and release. The base shape and the offset are separate drawing operations. In the tested concentric pairs, the outer bounding box extended 250 logical units on each side. Turn off Concentric Mode for single outlines.
- **Threads** is the sine-wave button to the right of Radial Tool. Drag the two corners of the area for a wave. The long dimension gives room for repetitions and the short dimension gives the amplitude. Change the interval with **Thread Distance** in **Modify Options**. Check **Flip to Vertical Axis** there to draw a vertical wave. In that mode drag a tall, narrow box. Use **Refresh Screen** to clear the temporary guides.
- **Polygon** is the last button at the right end of the lower toolbar. It has no name in the menus. Drag a base line, release, then click a third point. The drawing keeps all three points, but redrawing and reopening show only the base line, so draw triangles with **End Connected Line** instead.
- **Free Drawing Tool** is in the upper row, next to **Text**. Hold the left button and sketch the stroke with several movements. The drawing stores many short straight sections, so small motions give a smoother result. The tooltip advises using the tool with Free Motion Grid off.
- **Fill Brush** is next to Free Drawing Tool. Choose a colour and **Fill Styles** entry, then click inside a closed region. Prefer a view with the grid hidden, as the tooltip suggests. Use **View → Refresh Screen** and replay the result after reopening to check the region. A native brush operation stores its click point, fill choice and brush colour. Both black and red Solid Fill Brush clicks were stored, but the interior stayed unfilled in the Wine test. For a rectangle, ellipse or sector, use the corresponding filled shape to get a directly filled object.
- **Rubber** is the eraser icon on the lower row. Drag it over the marks to cover. This tool adds a wide white stroke. The earlier shapes remain in the history, so step back or undo to inspect them. Recheck the colour and pen after using Rubber, especially before making a new sheet, as these drawing settings can carry over.

The **Change Options** dialog labels the four sliders **Line Thinkness** (stroke width), **Concentric Distance**, **Parallel Line Distance**, and **Thread Distance**. Its **Flip to Vertical Axis** check box sets thread orientation. The sliders affect subsequent marks. Watch the result on a small trial shape or line before making a full drawing.

## Text and copying

Choose **Options → Set Font ...** to open the Windows font dialog. Pick a face, style and size, and check the sample. Select **Text** (the upper-row lettering icon), click where the label should go, then type in **Add Your Text ...** and confirm. Use **View → Color** for the drawing colour. Check ordinary lettering after a refresh and reopen. A `.2d` text operation keeps its location, colour and characters. It did not store the selected face or size in the tested files. On a fresh Wine launch a short label in an older drawing rendered at a very large size and ran past the visible sheet. Choosing a different face after opening did not resize that existing label. Check lettering as soon as you place it, and keep a copy before experimenting with the drawing magnifiers. Measured labels are a separate operation with their own text placement.

The upper toolbar has two kinds of copying controls.

- **Copy to Clipboard** (two pages, also **Ctrl+C**) is described in the readme as a bitmap copy of the visible client area. Go to Last Step and set zoom and grid visibility before copying. On Windows, open a bitmap editor, paste and save from that editor. Wine advertised bitmap formats in the clipboard test, but the receiving program could not read valid bitmap data. The native **Save As** dialog offers **Thinking2D Files (*.2d)** and **All Files (*.*)**.
- **Start Capture**, **End Capture** and the hand-shaped **Select Tool to Drag and Paste** are drawing tools. The tips describe capture as a way to reuse marks. For a capture trial, click **Start Capture**, place the marks, then click **End Capture**. Click the hand to show small handles and drag from one of the shape's handles to the new position. In the 3.0 test, dragging the upper-left handle of an outlined rectangle left the original and made a copy. Nearby and overlapping objects can share handles, so check the result and its replay. The scissors **Cut Selected Object** and clipboard **Paste Selected Object** are separate buttons. They become available with the hand mode in the tested build. In the Wine checks, clicking a handle could change the mark's place in the history. The subsequent Cut and Paste clicks did not produce a dependable removal and repositioning.

## Knuckle Joint

In 3.0, start a blank sheet and choose **Options → Knuckle Joint**. The dialog asks for **Load F (kN)**, **Ft (N/m2)**, **Fs (N/m2)** and **Fc (N/m2)**. The last three labels correspond to the tension, shear and compression inputs. For a demonstration, enter `10`, `50`, `30` and `80` in that order, then click **OK**. The program builds a side view with black outlines, red axes and blue pin detail. Save it like any other drawing and choose Last Step after reopening. This is the demonstration module described by the tips. The geometry was exercised as a drawing tool. The calculation and the units on the dialog were not independently validated.

## Printing and exchanging drawings

- **File → Print Setup** selects the Windows printer, paper and orientation. Set up a printer in Windows before using **Print Preview** or **Print**. In the test prefix with no printer, Print Preview displayed a message requesting one.
- **File → Print Preview** shows the active drawing on the printed page. Use preview to check the view and page before committing to paper. Its toolbar has **Print**, **Next Page**, **Prev Page**, **Zoom In**, **Zoom Out** and **Close**. Close preview to return to drafting.
- **File → Print** (**Ctrl+P**) or the printer icon opens the print dialog. Go to Last Step first if you want the finished drawing. Printer options and output to a file depend on the installed Windows driver.
- `.2d` is the native drawing type. The 2.0 and 3.0 copies tested both read schema-3 drawings. 3.0 opened both its shipped samples and a simple drawing saved by 2.0, and 2.0 opened and saved the 3.0 line-and-box test with identical bytes. This checks a basic interchange case. Start with a copy when opening a drawing made by another release. In 2.0, **Options → Fill Tool Styles** appears in the spot used by **Knuckle Joint** in 3.0. It was disabled in the checked state. Stick to the **Fill Styles** menu for filled shapes. The 2.0 upper toolbar puts Cut, Copy and Paste together before Print and omits the hand button.
- The original HTML introduces BMP alongside `.2d`. In 3.0, the documented bitmap route is **Copy to Clipboard** followed by saving in an image editor. Choosing **All Files** in Save As just changes the filename filter. The program's readme and 2.0 document discuss DXF as a development goal.

## Draw a small drilling template

1. Use High Metric with the dotted grid. Confirm the toolbar's snap setting, and choose a thin solid pen and **Rect Round**.
2. Draw an outline around the area you want to drill. Use the status coordinates to start and end on known grid intersections. Leave room below it for a dimension.
3. Use **Radial Circle** for each hole. Set the centre by the first click and release at the desired radius. For equal holes, drag the same distance along one grid row each time. Use **View → Centre** before drawing if you want visible centres.
4. With **Measured Line**, drag below the part between the X positions of its left and right edges. Keep both endpoints at the same Y for a width measurement. Enter a label with its units if you want it to read in actual millimetres. For example, a default numeric reading of 8750 in High Metric corresponds to 87.50 mm.
5. Save and reopen the file. Step forward through the outline and holes, then choose Last Step to check the dimension and finished template.

## Quick toolbar reference

Read left to right. Some buttons become active only when a document is open, the current history position allows the action, or the relevant tool is active. Pause over a button for its name.

| Row | Buttons, in order |
| --- | --- |
| Upper, file and grid | **New**, **Open**, **Save**, **Copy to Clipboard**, **Print**, **About**, **Small Grid**, **Medium Grid**, **Large Grid**, **Extra Large Grid**, **Synchronize Mouse with Grid**, **Grid Mode** |
| Upper, tools and view | **Text**, **Free Drawing Tool**, **Fill Brush**, **Start Capture**, **End Capture**, **Play Animation**, **InvertY**, **InvertX**, **Zoom In**, **Zoom Out**, **Select Tool to Drag and Paste**, **Cut Selected Object**, **Paste Selected Object** |
| Lower, shapes | **Straight Lines**, **Bezier Curve**, **Rectangle**, **Filled Rectangle**, **Ellipse**, **Filled Ellipse**, **Round Rectangle**, **Filled Round Rectangle**, **Circle**, **Filled Circles**, **Arc**, **Chord**, **Filled Chord**, **Pie**, **Filled Pie**, **Radial Tool**, **Threads** |
| Lower, history and line modes | **First Step**, **Go Back**, **Go Forward**, **Last Step**, **Undo**, **Refresh**, **Rubber**, **Concentric**, **Color**, **Centric Lines**, **Parallel Lines**, **End Lines**, **Measure** |

The original documentation for 3.0 is split across **Getting started**, **File Handling**, **Editing and Viewing**, **Tools**, **Options and Lines**, **Additional Tools**, and **Fill Styles and Pen Styles** in `help/Contents.html.htm`. The exact menu and toolbar entries here were checked in the 3.0 executable. The geometry, file replay and view examples use runs under Wine. Printer setup and bitmap handling can differ on a Windows installation.
