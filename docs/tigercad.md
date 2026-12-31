# Using TigerCad 1.004 (Windows 2D CAD, 2003)

[![A slotted shelf for canning funnels](pictures/tigercad.png)](https://youtu.be/oRbTUoxDZaY)

TigerCad is a small 2D drafting program for Windows, made and sold by TigerCad.com (copyright 2003), aimed at mechanical drawings and diagrams. It draws lines, arcs, text, dimensions and hatched areas, saves its own `.tgc` files and writes a simple DXF. It has no layers and no colour choice.

There's a [film of drawing a canning funnel shelf](https://youtu.be/oRbTUoxDZaY) in it.

## Running it today

- A 32-bit Windows program; it also runs under Wine.
- The installer is `TigerCadInstaller.exe` (`/S` installs silently). The default folder is `C:\Program Files (x86)\TigerCad`, or `C:\Program Files\TigerCad` on a 32-bit system.
- It needs `MFC42.DLL`, the Visual C++ 6 runtime library. Windows usually has it; Wine does not. In a 64-bit Wine prefix put a copy in `C:\windows\syswow64`.
- Every start shows a notice with the licence state, such as **30 Days remaining** / **Temporary Licence**, with **Continue** and **Extend / Upgrade**. Press **Continue**.
- After the notice it opens the makers' example drawing (Headphone Winder) and the help window. Close the help window and press Ctrl+N for an empty drawing. **Help > About TigerCad** shows the version.

### The licence

- A new installation can draw for one month. Keys were sold at tigercad.com, permanent or for one month, and are tied to the computer: **Extend / Upgrade** shows an ID, and takes a 16-character key of digits and letters A to F.
- After the month, TigerCad still opens your drawings and can save them as DXF, but not create or edit them. **Make DXF copies of anything you need while it still runs.**
- A drawing made during one free trial is refused by another: "Sorry you can't open this drawing because it was created during a TigerCad free trial different from the one you are enjoying now." The program's advice is to upgrade, or to ask the author to upgrade and save again.

## The screen

A menu bar, one row of toolbar buttons, the drawing area (black on white) and a status bar. The status bar shows, for the cursor **measured from the origin**: `(X: …) (Y: …) (Len: …) (Angle: …)`. Angles are in degrees, 0 to the east, anticlockwise. Y grows upwards.

The toolbar, left to right: **previous zoom**, **zoom out**, **zoom to fit**; **construction mode**, **erase construction**; line, circle, three arc buttons, rectangle, text; **x,y** coordinate, midpoint; **undo**, **redo**, **copy settings**, **help mode** (?); **set origin**. Pointing at most buttons shows the name in the status bar.

## The one idea to learn: origin, reference point, highlight

Nothing in TigerCad asks "first point, second point". You set up **cues**, then give a command that uses them.

- **Origin**: your base point. A line always runs from it to the cursor on screen. There is always one.
- **Reference point**: a short-lived second point, shown as a small square. You set it by clicking or by typing coordinates. A command uses it up.
- **Highlighted elements**: what a command acts on. Click a line or arc to highlight it (it turns blue); click again to drop it; Esc clears all. Commands un-highlight what they used.

So a line is: set the origin, set the reference point, press **l**.

- To set the origin: set the reference point there, then press **o**.
- **After a line or a rectangle the origin moves to the end point** (the far corner of a rectangle), so lines chain: type the next point and press **l** again. Circles, arcs and semicircles leave the origin where it was. The manual does not mention this.

## Setting points

### By clicking

A click snaps, in this order, to: an existing point (ends, centres and other defining points, the north/south/east/west points of arcs, crossings); a line or arc part way along; a grid point; a special angle from the origin; otherwise exactly where you clicked. Things light up as you get near enough. Snap distance depends on zoom, so zoom in if the wrong point catches.

A click on a line or arc also highlights it. If a command needs a highlighted element **and** a separate point, pick the element first, then the point. A click that lands on an end, a compass point or another existing point sets the point but does not highlight anything, so click a line or circle away from those.

### By typing (the exact way)

Press **x** (Points > X/Y Coordinate). In **Co-Ordinate Input** type two numbers separated by a space and press Enter. Both are measured from the origin.

- `100 30` is 100 right and 30 up.
- `p100 30` is polar: 100 long at 30 degrees.

A whole drawing can be typed this way.

### Other point tools

- **m** (Points > Midpoint): moves the reference point halfway between the origin and itself. With the origin at (0,0), `x 200 0`, then **m**, then **l** draws a line to (100,0).
- **Points > Grid On/Off**: set the origin at a grid crossing and a reference point for the cell size, then choose it. A reference point level with or above the origin gives square cells; otherwise the two are opposite corners of one cell. Clicks then snap to crossings.
- **Special angles: the origin line snaps to horizontal and vertical, and, when it starts on a line or arc, to parallel, perpendicular, radial and tangential. Press **s** while it is snapped to lock the angle; then click any other point to project it onto that angle. **s** or Esc unlocks. Without a snapped angle **s** says "The origin line has to be snapped before you can lock it".

## A first drawing, step by step

A 200 × 100 plate with a hole, a centre line, a width dimension, a label and hatching is within reach of the keyboard. This example draws all but the hatching. Start TigerCad, press **Continue**, close the help window.

1. **Ctrl+N**.
2. **Settings > Current Text Height**, type `10`, Enter.
3. **x**, `200 100`, Enter, then **r**. A rectangle appears from (0,0) to (200,100). The origin is now at its far corner.
4. **x**, `-100 -50`, Enter, then **o**. The origin is at the centre of the plate.
5. **c**. In **Diameter / Radius** type `40` as the diameter, Enter.
6. **Settings > Line Styles > Details**: choose **Thin** and **Chain**, OK.
7. **x**, `-120 0`, Enter, **o**. Then **x**, `240 0`, Enter, **l**: the centre line.
8. **Settings > Line Styles > Details**: **Standard** and **Continuous**, OK.
9. **z** (zoom to fit). The origin is now at the right-hand end of the centre line, (220,50). **x**, `-220 -50`, Enter, **o**: the origin is at the bottom left corner.
10. Click the bottom edge of the plate about a quarter of the way along, so that it highlights. Then **x**, `200 0`, Enter.
11. **Draw > Dimension > Linear**, press Enter in the **Dimension** box. The dimension is now on the clipboard: **x**, `100 -30`, Enter, then **Ctrl+V**. It reads 200.
12. **Draw > Text**, type `PLATE 1`, Enter. **x**, `70 120`, Enter, **Ctrl+V**, then Esc twice.
13. **z**, then **Ctrl+S**. Select the whole of the offered name, type `plate.tgc` and save.
14. **File > Save as DXF**, name it `plate.dxf`.
15. **File > Exit**, start TigerCad again, **Ctrl+O** and open `plate.tgc`.

The DXF of this drawing holds the rectangle, the circle and the centre line (as a plain line). The dimension and the label are **not** in it.

## Drawing commands

| Command | Key | Set up first | Result |
|---|---|---|---|
| Draw > Line | l | origin, reference point | line from origin to point; origin moves to the point |
| Draw > Rectangle | r | origin and reference point as opposite corners | four separate lines; origin moves to the point |
| Draw > Circle | c | origin as centre | asks **Diameter** or **Radius** (each updates the other; it remembers the last) |
| Draw > Arc | a | origin = centre; a reference point at the start, then another at the end | anticlockwise arc. The end click only fixes the angle. Twice on the same point gives a full circle |
| Draw > Arc thru 3 points | | origin = one end; a point to pass through; then the other end | the arc through all three |
| Draw > Semicircle | | origin and reference point = the two ends | runs anticlockwise from the origin to the point: with the point to the east it bulges downwards |
| Draw > Polygon | | (optional) reference point, whose distance fills in the size | asks **Number of sides**, size, **Centre to Vertex** or **Centre to flat**. The result is on the clipboard: set a point (the centre) and Ctrl+V. It is separate lines; a hexagon has its first corner to the east |
| Draw > Text | | current text height | asks **Text Input** (one line); the text is on the clipboard: set a point (its bottom left) and Ctrl+V |
| Draw > Parallel | p | highlight one line or arc; reference point on the side you want | **Offset** (filled in from the point) and **Multiple**: offset 60, multiple 3 gives copies at 60, 120 and 180 |
| Draw > Line Tangent | | highlight one or two circles or arcs; reference point near where the line should pass | tangent to both, or, with one, from the origin |
| Draw > Arc Tangent | | set Settings > Current Radius; highlight a line or arc and then an arc; reference point near the wanted arc | arc of that radius touching both. With only one highlighted it starts at the origin |
| Draw > Curve Fit | | connected lines; highlight one | a smooth curve made of many short lines, which stays beside your zigzag (delete that afterwards) |
| Draw > Ellipse | | highlight two lines that meet end to end, as two sides of the box round the ellipse | many short lines |

### Dimensions

**Draw > Dimension** has **Linear**, **Radial** and **Angular**. Each opens a box for **Additional Text** (leave it empty or type something such as `TYP`), then puts the dimension on the clipboard: set the place for the label and press Ctrl+V. The extension lines stay fixed to your geometry. You cannot turn or scale a dimension.

- **Linear**: origin at one end, highlight any line that has the direction to measure in (only its angle counts), reference point at the other end.
- **Radial**: highlight one circle or arc, clicking it away from its compass points; choose **Radius** or **Diameter** in the box.
- **Angular**: highlight two lines. No extension lines are made.

The text height of all dimensions in a drawing follows the arrow head length: change it at **Settings > Line Styles > Parameters**.

## Line styles and construction lines

**Settings > Line Styles > Details** sets what new lines and arcs get:

- **Thickness**: Thin, Standard, Thick
- **Broken Lines**: Continuous, Dashed, Chain
- **Start** and **End**: Plain, Bullet, Arrow

The box always opens with Standard, Continuous, Plain and Plain, whatever is in force, so set all four groups each time. The style holds for the drawing you are in; a new drawing starts plain. Clicking **End > Plain** also opens a **Region Construction To Normal** box on top: cancel that. The same happens with **Auto rotate each copy** in Paste Around an Arc, and an error box opens for **Split at Boundary** in the region boxes.

**Settings > Line Styles > Parameters** sets **Arrow Length** and **Bullet Diameter** for the whole drawing.

**Settings > Copy Settings** takes the style, construction mode, radius and text height from the highlighted element.

**Settings > Construction mode** switches construction drawing on and off. Construction lines are very pale and are not printed. **Edit > Erase Construction** deletes all of them at once. They do go into a DXF, as ordinary lines.

## Changing what is drawn

**Right-click** with something highlighted for **Edit Highlighted Drawing Elements**:

- **Delete** (or the Delete key)
- **Copy**, **Cut**: to the clipboard
- **Move**: by the distance from the origin to the reference point. So set the point first: with the origin at (0,0), `x 0 100` then Move shifts everything highlighted 100 up.
- **Line Style**: the style box again, with a **Use** tick under each group; only ticked groups are changed
- **Text Height**
- **Edit text**: change the wording of highlighted text (the last one you picked). Text is picked by clicking its bottom left corner.
- **Convert construction to normal**, **Convert normal to construction**

**Edit > Undo** (Ctrl+Z) and **Redo** step through changes.

### Extend, join and fillet (Edit menu)

Highlight two lines, then:

- **Join** (j): both are lengthened or cut so that they meet in a sharp corner.
- **Fillet** (f): the same, with an arc of the current radius (Settings > Current Radius) in the corner.
- **Extend** (e): only the line you picked **last** is changed, to meet the first.

Click each line on the side you want to keep. These work on lines only.

## Regions

### Rectangular: drag with the right button

A menu headed **RECTANGLE …** appears: **Delete**, **Trim**, **Copy**, **Cut**, **Move (Stretch)**, **Line Style**, **Text Height**, **Convert construction to normal**, **Convert normal to construction**, **Highlight**. **Delete** opens **Region Delete**: **Inside** or **Outside**, and under **Boundary Treatment** the ticks **Include Overlappers** and **Split at Boundary**. The other commands offer the same kind of choice; for Move you can stretch the caught end of lines.

### Irregular: Region > Create, and hatching

1. Highlight **one** line or arc of a closed outline whose pieces join exactly end to end. Dashed and chain lines are ignored.
2. **Region > Create**. The area gets a faint fill and a small diamond appears on the line you picked: that line now "owns" the region.
3. To use the region, highlight that line again (the area turns solid colour). If it was still highlighted, press Esc first, then click it.
4. **Region > Hatch**: **None**, **Left** or **Right** (the two diagonals). There is one pattern and one spacing.

The other Region commands (**Delete**, **Trim**, **Copy**, **Cut**, **Move (Stretch)**, **Line Styles**, **Text Height**, the two conversions and **Highlight**) work on the highlighted region. Delete the owning line to delete the region.

If the outline cannot be traced you get "Cannot trace region - failed trace has been loaded to clipboard": paste it to see where it stopped.

## Clipboard (Cut/Paste menu)

- **Copy** (Ctrl+C), **Cut** (Ctrl+X): highlighted elements, held by the reference point. **Set the reference point after highlighting**, or there is no grip point.
- **Paste** (Ctrl+V): one copy at the reference point. What is on the clipboard follows the cursor, also into other drawings.
- **Paste Multiple > Row**: origin = place of the first copy, reference point = place of the second; asks **Number in Row**.
- **Paste Multiple > Arc**: origin = centre, reference point = first copy. For example 4 copies, 90 degrees between each copy, spaces four round a full circle, each turned to suit. **Paste Around an Arc** asks **Number Of Copies** (2 to 100), a **Control Angle** in degrees, whether it is the angle between **Each copy** or between **First and last copy**, and **Auto rotate each copy**. An angle for "evenly round the circle" is described in the manual.
- **Clipboard Transform > Rotate**, **Scale**: exact angle (anticlockwise) or factor, measured from what was copied. **Mirror > Horizontal**, **Vertical**, **Angled** (at the angle of the highlighted line). Horizontal mirrors in a horizontal mirror: up becomes down. Text and dimensions cannot be mirrored.
- Keys while something is on the clipboard: **Up**/**Down** turn it by one step (10 degrees), **+**/**−** resize it by one step (5 per cent on a new installation). Steps are set at **Settings > Clipboard > Rotate Increment / Scale Increment**.
- **Clipboard Clear**, or Esc (twice if something is highlighted).

A drawing of standard parts, open beside your work, serves as a symbol library.

## Looking around

- Drag with the **left** button: zoom into that box.
- Hold **Shift** and move the mouse up or down: zoom in or out.
- **View > Zoom > To Fit** (z), **Out**, **Previous**. To Fit can cut off the end of a line of text at the edge of the drawing; use Out. "You cannot zoom in that far" is the limit.
- **View > Toolbar**, **Status Bar** show or hide them.
- **Window > New Window** gives a second view of the same drawing; **Cascade**, **Tile**, **Arrange Icons**.

## Files

- **File > New, Open, Close, Save, Save As** (Ctrl+N, Ctrl+O, Ctrl+S). Drawings are `.tgc`. Each opens in its own window. A list of recent files is at the foot of the menu.
- When saving, look at the name box: it starts as `drawing1.tgc`, and typing can add to it instead of replacing it. Select it all first. `.tgc` is added if you leave it off.
- **File > Save as DXF** writes only an ENTITIES section with `LINE`, `ARC` and `CIRCLE`, on layers named `line-layer`, `arc-layer`, `circle-layer`. **Lost: all text, all dimensions, hatching, thickness, dashes, arrows and bullets.** Curves and ellipses are many short lines. TigerCad cannot read DXF.
- **File > Print** asks **Print at exact scale …** or **Print current zoomed view**. For exact scale: choose paper in the Windows print box, say what units you drew in, then accept or nudge the suggested scale and preview it. Dialog titles: Exact Scale Printing, Drawing Units, Print Size And Scale, Adjust Scale. It adds construction lines showing the printable area. There is no other picture export.

## Help

**Help > User Manual**, **Jump to a command's help…** (or the **?** button, then the command you want to know about), **Key Press Shortcuts**, **About TigerCad**. Error boxes have **Help on this command …**.

## Keys

| Key | Does |
|---|---|
| a, c, l, r | arc, circle, line, rectangle |
| e, f, j | extend, fillet, join |
| p | parallel |
| o | set origin to the reference point |
| x | type coordinates |
| m | midpoint |
| s | lock or unlock a snapped angle |
| z | zoom to fit |
| Delete | delete highlighted |
| Esc | cancel, clear highlight; again, clear clipboard |
| Ctrl+N, O, S, P | new, open, save, print |
| Ctrl+Z, Alt+Backspace | undo |
| Ctrl+C, X, V | copy, cut, paste |
| Up, Down, +, − | turn or resize the clipboard |

## Messages

| Message | Cause |
|---|---|
| You must set the reference point before using this command | click or type a point first |
| You must set the reference point some distance from the origin | the two coincide |
| There is no previous reference point | an arc needs two points |
| You have not highlighted any drawing elements / You have to select a line (or a line or an arc, two lines, some text) | highlight first |
| Please select one arc | radial dimension: the click did not highlight the circle |
| Lines are not precisely connected at their ends, or they are parallel | ellipse: join them first |
| Cannot evaluate join / extend / fillet | no usable corner |
| You can only stretch lines | region stretch on an arc |
| Please enter an integer between 2 and 100 | number of copies |
| Nothing available to undo / redo | |
| Sorry, this command is not available because your temporary … | licence expired |

## Traps

- The origin jumps after a line or rectangle, not after a circle or arc. Watch the origin line.
- A dimension or text is not in the drawing until you paste it.
- Highlight first, then set the point: a later highlight click overwrites the point.
- DXF drops text and dimensions.
- A drawing from a free trial may not open elsewhere.
