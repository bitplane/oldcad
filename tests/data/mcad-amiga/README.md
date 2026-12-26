# mCAD 1.2.5 test drawings

These drawings were made with mCAD on an emulated Amiga. The small fixtures
use simple new geometry and three letters drawn with the supplied stroke font.
Native files are byte-for-byte copies of the program’s saves. The native
PNG images show the files opened again in mCAD, or placed through Part Open
for the part. Opening a drawing fits the view to its extents.

| File | Contents | Reopened in mCAD |
| --- | --- | --- |
| line.cad | One solid, horizontal pen-4 line from (203.44289, 503.33332) to (416.27543, 503.33332). Reopened after shutting down and relaunching FS-UAE. | Line |
| line-dashed.cad | The same endpoints and pen, changed via SetLType to style 2. The only added line is `*L 2`. | Dashed line |
| box.cad | One solid pen-4 box spanning X 150.23475–366.19718 and Y 408.72181–588.48372. Saved before adding anything else. | Box |
| primitives.cad | That box at left, a circle in the middle, and a separate counterclockwise arc at right. All are solid pen 4. There are 5, 37 and 11 stored points in their respective paths. | Three primitives |
| grouped.cad | The same three paths. The box and circle are grouped. The only added line is the box’s `*>` trailer. | Two groups |
| box-and-circle | Part Save As of the box and circle group after reopening `grouped.cad`. It has 42 points on two pen-4 paths. Three box X coordinates round up by one unit in the fifth decimal place on the second save. | Part placed into a blank drawing |
| lettering.cad | Uppercase CAD drawn with TextSize and Cursor. One solid pen-4 stroke per character, with 8, 5 and 7 vertices. | Lettering |

## Device output from the single solid line

| File | Contents | Preview decoded from the file |
| --- | --- | --- |
| line.plt | Whole-drawing HP-GL. Pen 4 draws from plot coordinates (2233, 6665) to (4218, 6666). | HP-GL path |
| line.plt0 through line.pltF | All 16 files from **..1 Pen**. File 0 carries initialization. Only file 4 draws, selecting pen 1 and using the same coordinates as the combined plot. | All 16 plot files |
| line.prn | Rotated Epson-style bytes from **PrtScrn** when the saved line was still in its original view. The printer definition was changed to point at a file. 960 dot columns and 98 eight-dot bands. | Printer raster |

The raw export files are intended for the plotter or printer. These previews
decode their pen-down segments or raster bands. See the
format notes for the stream layout and
reader for native CAD and part files.

## Filmed drawing

The windmill tail vane includes the filmed native drawing,
its reusable strap-hole part, the full plot, all sixteen one-pen streams,
and the Epson printer stream, with pictures of each.
