# Using PC-CAD 3.31 (PC-98 DOS, 1998)

PC-CAD is a 2D layout program for the NEC PC-98. The prompts are mostly short English labels, with Japanese dialogs. It works well for exact coordinates, separate layers and repeated parts. A drawing file contains named cells. A cell can hold shapes or place copies of other cells, including copies in a row or grid.

Its drawings are `.CAD` files, and it exports GDSII `.STR` files. oldcad doesn't read them yet.

## Get started

Use the PC-98 shareware archive `pccad331.lzh`. Start the mouse driver with `MOUSE`, then run `PC-CAD` from the same DOS directory. The shareware session can end while you are working, so close and save the drawing at intervals. [Archived release listing](https://discmaster.textfiles.com/browse/28642)

Type a command at the green `?` prompt and press Enter. Type points as two numbers with a space between them. Negative and decimal coordinates work. Positive X goes right and positive Y goes up. You can also click a point when the program asks for one.

## Make a drawing

Type the following, one line per Enter. Here `TOP` is the cell that holds the drawing. The rectangle takes two opposite corners. `TEMPORARY` shows a red preview, and `PUT` stores it in the current cell and layer.

```text
NEWFILE
PLATE
NCELL
TOP
GOFF
SETWINDOW
-5 -5
30 20
LAYER 2
ELEMENT 3
TEMPORARY 2 3 15 8
PUT
CLOSEFILE
```

Use `OPENFILE` and enter `PLATE`, then use `OCELL` and enter `TOP`. The editor fits the cell when it opens. `DISALL` also fits its contents. Use `SETWINDOW` with two opposite corners to frame a specific area. `GOFF` hides the dots. `REDISPLAY` repaints the current view.

## Shapes and layers

| Command | Use |
| --- | --- |
| `ELEMENT 5` | One or more connected straight segments. Set `WIDTH 0` for a thin line. Set a positive width and `LTYPE 1` to extend the ends. |
| `ELEMENT 4` | A boundary. Enter the first point again at the end to close it. |
| `ELEMENT 3` | A rectangle from opposite corners. |
| `ELEMENT 2` | Text. Use `TEXTSTRING`, enter the words at `Strings:`, set `MAGNIFY` and `ANGLE`, then enter one position with `TEMPORARY` and use `PUT`. |
| `SETARC 0 0 12`, then `ARC` | A counterclockwise circular arc with 12 segments per full circle. Enter the start, centre and end. It becomes a path when you use `PUT` with `ELEMENT 5`. Use `SETARC 1 0 12` for an elliptical arc. |
| `LAYER 0` through `LAYER 63` | Set the layer for the next shape. `VLAYER 2` shows layer 2 and `VLAYER` shows all layers again. |
| `DASH 2`, `LFILL 2`, `RED 2` | Change the display of a layer. Colour, line style and hatching apply across that layer. |

A long sequence of points can be entered one pair at a time after `TEMPORARY`. Press Enter on an empty point prompt to finish it, then use `PUT`. If the preview is wrong, use `CLEAR` before trying again. The program expects objects on normal layers to be committed with `PUT`.

## Place another cell

Make a cell called `PART` with `NCELL`, then draw its shapes relative to its own origin. Open or create the cell that will contain its copies. Use `ELEMENT 1`, `BASENAME PART`, and set `ANGLE 0`, `MAGNIFY 1` and `REFLECTION 0` as a starting point. Enter one placement point with `TEMPORARY` and use `PUT`. For a grid use `ELEMENT 0` and add, for example, `APARAM 3 2 9 11` for three columns, two rows and pitches of 9 and 11. Reopen `PART` to edit the shared shapes.

## Files and traps

- `CLOSEFILE` saves to `.CAD`. `CLOSEFILE 0` closes and discards changes. `EXIT` opens a confirmation dialog.
- To export, save first, reopen the `.CAD`, open the cell, then run `STROUT PLATE`. It writes `PLATE.STR` and a report. Import with `STRIN PLATE` in a location where that base name has no `.CAD` file. The import can create a CAD drawing of its own. The exporter sometimes reported success with an empty stream. Reopen the stream and check the shapes. Creating a second, empty cell before saving and exporting after reopening helped in the tests.
- The command list documents `DXFIN` for import. A DXF write command was absent from the supplied command list. A DXF import was outside the verified workflow.
- The program guide describes a unitless coordinate system with 0.001-unit steps and an 11-level display limit for nested references. Use one unit consistently throughout a drawing.
