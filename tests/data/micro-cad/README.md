# Test drawings made in MicroCAD 2.0 (David R. Allaway, 1992)

`DIAGRAM#.nnn` is the program's own file, `Dnnn.DXF` its automatic DXF export of the same diagram.
`pictures/DIAGRAM-nnn.png` shows each file opened again after the program was restarted; `-windows` with the four
view windows on. Positions are screen pixels (640x480, Y down). 013 does not exist (that number was deleted).
The DXF of 015-018 was exported with the view windows on (3-D export); the DIAGRAM files 015-018 here have them off.
The header dates are the emulated clock (29 December 2026).

| n | contents | pairs with |
|---|----------|-----------|
|001| one solid line (200,200)-(400,300), colour 1 (green) | |
|002| the same line, dashed | 001: line type |
|003| the same line, colour 2 (red) | 001: colour |
|004| horizontal line; vertical line with one arrowhead | |
|005| rectangle 150x100; square 90x90 (right button) | |
|006| circle radius 60; ellipse (right button) | |
|007| text "MicroCAD 5x7" in the 5x7 font; "Font 8x14" in the 8x14 font | |
|008| solid rectangle; pattern rectangle (pattern 0x08); outlined pattern rectangle (0x10); solid circle | |
|009| four arcs: top half, right half, upper-right quarter, upper-left quarter | |
|010| two rectangles 100x69 in one group (moved together after grouping) | |
|011| two lines, the lower one erased (still in the file) | |
|012| a rectangle and a clone of it, the clone then resized | |
|014| line, rectangle with dimensions shown in inches and 16ths | |
|015| four lines in colours 0, 1, 2, 3 from top to bottom | |
|016| one 3-D box, 140 x 140 x 140 | |
|017| the same box spun (object spin -987 degrees) | 016: spin |
|018| two 3-D boxes and a circle after two 90-degree diagram rotations, a grid-snapped line, one edited fill pattern and one redefined colour, black background | |

The DXF of 010 puts the group in a BLOCK with an INSERT. 011's DXF leaves the erased line out.

`stove-wood-rack/`: the drawing made in the film (diagram, flat and 3-D DXF, Epson print, reopened picture).
