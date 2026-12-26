# Using Cascade DRAW (DOS, 1990)

Cascade DRAW is a 2D DOS drafting program from Cascade Graphics Systems. The copy tested shows a 1990 copyright. It can save and reopen its own drawings. The program calls these files `.DWG`. They use Cascade's own format.

Its drawings are `.DWG` files, which have nothing to do with AutoCAD. oldcad doesn't read them yet.

## Start and make a sheet

Run `DRAW.BAT` in the program directory. On first use, choose `VGA PS/2 8 Color` and `Keyboard` in the configuration screen. Space changes an option and the arrows move between them. Highlight `Configure System` and press Enter. Start DRAW again. At `Logon`, a blank Enter is enough.

Choose `11 CREATE Drawing`. Type a name of up to eight letters or digits, with no extension. In the tested setup, press Enter and then Ctrl+J to finish the name. The sheet starts at 17 by 11 inches and 1:1. Choose the units, scale and size if needed, then enter `42` to start. The drawing origin is at the centre of a new sheet.

## Draw and edit

Enter two digits to choose a numbered command. Read the prompt at the top of the menu for the next point or value. Esc switches between the menu and graphics. You can enter coordinates on either screen. The matching closing bracket completes each of these entries.

| Entry | Meaning |
| --- | --- |
| `(2,3)` | Absolute point, two units right and three up from the origin |
| `[2,3]` | Move two units right and three up from the last point |
| `<2,30>` | Move two units at 30 degrees counterclockwise from right |

To draw a line, enter `27`, then `(2,3)` and `(8,5)`. Add more points for a polyline. Enter `27` again to start a separate line. When a point is expected, bare Enter rejects the last step of the active command. Selecting a different command ends that chance to reject it.

Use `28 Rectangle` and pick opposite corners. For a filled rectangle, switch `20` to `+Solid` before giving the corners. Use `29 Arc` for arcs, `30 Circle` for circles, `31 Ellipse` for ellipses and `33 Points` for marks. `30`, then `15`, takes a centre and a point on the circle.

`51 Text` takes a line of text followed by Enter and then a placement point. When DRAW expects text or a value, append a caret to a two-digit command. For example, `27^` returns from Text to Line. Add a colour with `/CR` (red), a level with `/L7`, a pen with `/P4`, or an intensity with `/I2`. End each slash entry with Enter.

The Master Menu also offers Move, Copy, Delete, Rotate, Scale, Mirror, Group, Unnest and two editing menus. Use `90 FullWindow` to show the whole sheet and `99 Redraw` to refresh it.

## Save and reopen

Enter `94 Save/Exit`, then `15 Save Drawing`. Enter `16 Exit` to return to the opening menu. The default drive is A:. Use the number beside a drawing in the opening menu to reopen it, or use `10 EDIT Drawing` and type its base name. Finish a typed file name with Enter and Ctrl+J in the tested setup.

When the menu changes to `16 Confirm Exit`, enter `16` again to leave without saving.

`97 PrintPlot` offers printer output. The tested build showed no drawing exchange or 3D commands. The separately sold CasCAD products had other features, according to the supplied manual.

The [archived disc](https://discmaster.textfiles.com/browse/10958) contains the tested copy under `programs/cad_gen/cascade.zip`.
