# Using MacDraft 1.2b (Macintosh, 1987)

[![A covered wagon for a parade](pictures/macdraft-1.png)](https://youtu.be/qDjBoF5uTb4)

MacDraft is a two-dimensional drafting program for the Macintosh by Innovative Data Design, Inc.
("Version 1.2b", "© Copyright 1986,1987 by I.D.D."). It draws to scale, in feet and inches or
metric, puts lengths on dimension lines, and has rotation, grouping, locking, alignment and several
drawing windows.

There's a [film of drawing a parade covered wagon](https://youtu.be/qDjBoF5uTb4) in it.

## Starting it

- One application file, "MacDraft" (type APPL, creator MDFT), about 200 KB. No installer, extra
  files, serial number or key disk.
- It runs under System 7.5.3 on a 68040 Macintosh or an emulator of one (Basilisk II as a Quadra
  650, 8 MB of memory, 256 colours).
- Double-click the icon. An empty drawing "untitled-1" opens, in feet and inches at 1 to 1 (full
  size).

## A first drawing: a plate with a hole, a dimension and a name

The grid has a dotted line every inch and a dot every quarter inch; "a square" below is one inch.

1. Click the **rectangle** tool (the sixth box down on the left, under the slanted line). Press on a
   crossing of two grid lines, drag 3 squares right and 2 down, release.
2. Click the **circle** tool; the letter beside it should be **D**. Press on the crossing one square
   right of and one square below the rectangle's top left corner, drag one square to the right,
   release. You have a 1-inch circle.
3. **Double-click an empty place** so that nothing is selected.
4. In the **Line** menu choose the last item, the arrow with **XX** in the middle. This makes new
   lines dimension lines.
5. Click the **+** tool. Press half a square below the rectangle's lower left corner, drag 3 squares
   right, release. The line has two arrowheads and reads **3"**.
6. Double-click an empty place. In the Line menu choose the plain line (the first item of the lowest
   group). Without step 6's double-click, this would take the arrows and the length off your
   dimension line.
7. Click the **A** tool, click below the dimension line, type `Plate`, then click the **arrow** tool.
8. File > Save (Cmd-S), type `plate`, leave **MacDraft format** checked, click **Save**. Quit with
   Cmd-Q. To get the drawing back, start MacDraft, choose File > Open (Cmd-O), pick `plate`, click
   Open. It opens in its own window in front of "untitled-1", as you left it.

## The screen

The drawing window has the tool palette down its left side, the drawing area with its grid, and
scroll bars. A dotted heavy border marks the edge of the drawing (and of printed pages). With the
**Cross Cursor** (the default) dotted guide lines run through the pointer while you draw. New points
snap to 1/16 inch unless you change the grid.

Menus: File, Edit, Style, Font, Line, Fill, View, Arrange, Layout. With every window closed only a
few commands remain (New, Open, Close, Show Clipboard, Quit).

## Tools (top to bottom)

| Tool | What it does |
|---|---|
| Box at the top | Not a drawing tool: shows the current line and fill settings. |
| Arrow | Selects and moves objects. A selected object shows small black handles; drag a handle to resize. |
| **A** | Text. Click in the drawing, type, then click the arrow. The A is drawn in the current text style. |
| **+** | Line that stays horizontal or vertical. |
| Slanted line | Straight line: press at one end, drag to the other. |
| Rectangle | Press at one corner, drag to the opposite one. A drag with no height or width makes a flat rectangle that looks like a line. |
| Rounded rectangle | As the rectangle, with round corners. Letter **P** or **C** (below). A handle inside the shape sets the corner radius. |
| Circle | Letter **D**: drag across the circle, edge to edge. Letter **R**: drag from the centre out. |
| Arc | Letter **R**: drag from the centre to where the arc starts, release, move round to where it ends, click. Letter **3**: an arc through three points (below). |
| Oval | Drag the box that holds it. |
| Polygon | **Drag** the first side, then click each further corner and **double-click** the last one. |
| Loop (freehand) | Press and draw; the path becomes a chain of short sides. The program calls it "Free Entry". |
| Square, arrow, two squares | **Duplicate button**: one click copies what is selected (like Cmd-D). It acts at once; the drawing tool in use stays in use. |
| Square with four arrows | **Stretch** (below). |

The tool you pick **stays picked** after you draw, so you can draw several of the same thing. The
new object is selected. Click the arrow to select and move other things.

### The letters beside three tools

Click the **letter**, not the picture, to switch it. Each window keeps its own letters.

- **Rounded rectangle, P:** the corner radius grows with the shape (about a quarter of its height:
  1/8" on a 1" by 1/2" box, 1/4" on 2" by 1", 1/2" on 4" by 2").
- **Rounded rectangle, C:** the same radius, about 1/4", whatever the size. A shape 1/2" high gets
  fully round ends.
- **Circle, D / R:** by diameter or from the centre.
- **Arc, R / 3:** from the centre, or through three points. For **3**: press at one end of the arc,
  drag to a point the arc must pass through, release, move to the other end and click.

### Stretch

Stretch moves some points of a shape and leaves the rest where they are.

1. Click the stretch tool (bottom box). The pointer becomes a cross.
2. Drag a box round the points that should move, for example the right-hand side of a rectangle.
3. Drag from one of those points to its new place.

Dragging the right side of a 1" square one inch to the right makes a 2" by 1" rectangle. A rotated
group must be turned back first ("Please rotate to zero before stretching this group.").

## Selecting

- Click an object's line with the arrow to select it. **Shift-click** also selects. Cmd-A selects
  everything.
- **A single click on empty paper does not deselect.** Double-click an empty place.
- Picking a tool does not deselect either: the handles may be hidden, but Line, Fill and Style
  commands still change the object.
- A saved drawing remembers which objects were selected.

## Lines

The **Line** menu draws its choices as pictures:

- **Line Inside, Line Centered** (default), **Line Outside:** where a thick line sits against the
  shape.
- A dashed thin line, a thin solid line (default), then seven heavier weights (the program names the
  first three Medium, Thick and Extra Thick).
- **Line ends:** plain (default); arrowhead at one end; at the other end; at both ends; and
  **XX**, the dimension line.

A menu choice changes the selected object **and stays as the setting for what you draw next**.

### Dimension lines

Draw a line with the **XX** ending set, or select a line and choose it. The line gets arrowheads at
both ends and shows its own length in a gap: `3"` at full size, `12' 0"` for a 3-inch line at
1/4" = 1'. When the line is selected, small handles also surround the number. Choosing another line
ending removes the number (Cmd-Z brings it back). The double arrow without XX shows no length.

## Fills

The **Fill** menu is a palette of patterns in four columns; **No** at the top left is no fill, so the
grid shows through. Its other entries include white, several grays and black.
Like line settings, a fill applies to the selection and to what you draw next. At the foot of the
palette are "Opt. key = INK" and "Edit Pattern" (greyed until it applies).

## Text

- **Style menu:** Plain Text (default), Bold, Italic, Underline, Hollow, Shadowed; Left (default),
  Center, Right; Single Space (default), 1-1/2 Space, Double Space; as EnTeRed (default),
  UPPERCASE, lowercase, Title Text.
- **Font menu:** sizes 9, 10, 12 (default), 14, 18, 24, 36, 48, 72, then the fonts installed in the
  System (Geneva is the default).
- To restyle text, **select it with the arrow first** (handles round it), then choose. With no text
  selected, the choice applies to the text you type next.
- If you are zoomed out too far to type: "Text size is too small at this view. Please change text
  size, zoom in or return to home view before entering text."
- Edit > Unscale Text (Cmd-T) and Scale Text control whether text follows the drawing's scale
.

## Editing (Edit menu)

| Command | Key | Effect |
|---|---|---|
| Undo | Cmd-Z | Takes back the last change. |
| Cut, Copy, Paste | Cmd-X, C, V | The usual clipboard commands. File > Show Clipboard shows it. |
| Clear | Cmd-E | Deletes the selection. Cmd-A then Cmd-E empties a drawing. |
| Duplicate | Cmd-D | Copies the selection, a little down and to the right (see below). |
| Select All | Cmd-A | |
| Reshape... | | A dialog of conversions (below). |
| Split Poly Handle | | Splits a handle: "You can only split the LARGE handles of Polygons, Smoothed Polygons (Splines), and Free Entry." |
| Unscale Text, Scale Text | Cmd-T | See Text. |
| Convert Units | Cmd-K | Rewrites the selected dimension in the current units. |

**Evenly spaced copies:** select an object, press Cmd-D, **drag the copy** to where the second one
should be, then press Cmd-D again and again. Each new copy repeats the same step.

**Reshape...** offers: Reshape Rectangles (Round Corners, Square Corners); Arcs & Circles (Arc to
Circle, Circle to Arc); Polygon and Free Entry (Smooth, Unsmooth). Check one and click OK.
**Smooth** turns a polygon into a curve drawn inside its own outline; the outline stays as dashed
lines with the handles at the old corners while the shape is selected.

## Arranging (Arrange menu)

| Command | Key | Effect |
|---|---|---|
| Bring to Front, Send to Back | Cmd-F, Cmd-B | Stacking order. |
| Group, Ungroup | Cmd-G, Cmd-U | Grouped objects share one set of handles. A single group cannot be grouped again, and locked objects are left out. |
| Rotate | Cmd-R | The pointer changes; drag a handle round. |
| Rotate to Zero | | Undoes the rotation. |
| Flip Horizontal, Flip Vertical | | Mirrors the selection in place. |
| Lock, Unlock | Cmd-L, Cmd-J | A locked object's handles turn into small crosses and it cannot be dragged. The lock is saved with the drawing. |
| Align Objects... | | Select two or more, check **Left Sides, L/R Centers, Right Sides, Tops, T/B Middles** or **Bottoms** (and, if you like, **Align to GRID**), click OK. OK stays grey until something is checked. |
| Distribute on Line | | Not tried. |

## Scale and units (Layout menu)

**Set Scale...** (feet and inches): 10X, 4X, 2X magnification, 1 to 1 (full size, default), 1 to 2,
3" = 1', 1 1/2" = 1', 1" = 1', 3/4" = 1', 1/2" = 1', 1/4" = 1', 1/8" = 1', 1" = 10', 20', 30', 40',
50', 100'. Check one and click **OK**.

- Set the scale **before you draw**. Objects keep their **real** size when you change it: an 8' by
  4' rectangle is 2" by 1" on the page at 1/4" = 1' and 1" by 1/2" at 1/8" = 1'.
- Going to a larger scale can fail: "The existing drawing will not fit on the largest possible
  drawing at this scale. You could move or resize objects or use a different scale." Click OK,
  then CANCEL.
- After scaling up the real sizes, an object drawn at full size becomes too small to see at an
  architect's scale.

**Metric** changes the units and the scale list: 10:1, 4:1, 2:1, 1:1, 1:2, 1:5, 1:10, 1:20, 1:50,
1:100, 1:200, 1:500, 1:1000, 1:2000. Dimensions already drawn keep their old text until you select
them and choose Edit > **Convert Units** (a `12' 0"` became `3650mm`, a rounded figure).
**Feet & Inches** goes back.

**View > Set Size Units...:** 1 to 4 decimal places (default 3); decimal Inches, Feet & Inches or
Feet, or fractional Inches or Feet & Inches (the default). In metric: Millimeters, Centimeters,
Decimeters or Meters. If a size is too long to show: "The area is too big to show in current units.
Please select a larger unit of measure using 'Set Size Units'."

## Grid, rulers and page (Layout menu)

- **Set Grid...:** Snap to Grid and Show Grid boxes, and a spacing of 1/128", 1/64", 1/32", 1/16"
  (default), 1/8" or 1/4".
- **Grid Snap Off / On** and **Hide / Show Grid Lines** switch them directly.
- **Show Rulers / Hide Rulers:** rulers along the top and left, in real units (feet at 1/4" = 1').
  **Scale Rulers** and **Standard Rulers** are two kinds of ruler.
- **Hide / Show Page Breaks**, and **Drawing Size...:** click in a grid of page boxes to set how many
  pages the drawing covers; one page is 8.0 x 10.4 in.

## Looking around (View menu)

| Command | Key | Effect |
|---|---|---|
| Zoom In 4X, Zoom In 2X | Cmd-1, Cmd-2 | |
| Zoom Out 2X, Zoom Out 4X | Cmd-3, Cmd-4 | The drawing shrinks; the area beyond it is gray. |
| Restore Prev. Zoom | | |
| Home View | Cmd-H | Back to the normal view. |
| Show Size / Hide Size | | While you drag out an object, a box beside the pointer reads its width and height (`X=8' 0"`, `Y=4' 0"`). |
| Set Size Units... | | See Scale and units. |
| Cross Cursor, Small Cursor | | Guide lines through the pointer, or a small cross. |
| Show Area, Hide Area | Cmd-W | Turns the area display on and off. Not tried. |
| Show Cursor Position / Hide | | `X=` and `Y=` boxes in the window's title bar give the pointer's position. |

## Files

- **File menu:** New (Cmd-N), Open (Cmd-O), Close, Save (Cmd-S), Save As, Page Setup, Print
  (Cmd-P), Show Clipboard, Quit (Cmd-Q).
- The save box has two choices: **MacDraft format** (file type DRWG, creator MDFT) and **PICT
  format**, Apple's picture format, for other programs.
- **Printing** needs a printer driver. Without one, Page Setup and Print answer "That can't be done
  without a printer file on the disk."
- At most four drawings load at once ("Macdraft will not load more than four of the drawings.").
- A drawing from an older MacDraft opens with a warning: "This document was created by an earlier
  version of MacDraft. If you save it, the document will be converted to 1.2 and will not open with
  prior versions". A file from a newer one is refused.
- Closing or quitting with a changed drawing asks "Do you want to save changes made to '...'?" with
  Yes, No and Cancel.

## Things that catch people

- **Line and fill settings stick.** After one thick gray rectangle, everything is thick and gray.
- **A menu choice changes whatever is still selected.** Double-click empty paper before changing
  settings for the next object.
- A single click on empty paper does not deselect.
- **Cmd-W is not Close**; it is Show Area.
- A polygon started with a click instead of a drag draws nothing.
- Click the **letter**, not the picture, to switch the circle, arc or rounded rectangle.
- A new tool does not come back to the arrow by itself: a drag meant to move something draws a new
  object instead.
- Set the scale first; objects do not grow or shrink on paper the way you might expect when you
  change it later.
