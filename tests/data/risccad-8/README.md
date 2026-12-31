# RiscCAD 8.01 test drawings
Positions in mm from the bottom left of an A3 sheet. Made in RiscCAD 8.01 on RISC OS 4.02 (program by David K Buck).

- `poly,020`: hexagon alone (Polygon tool, saved as a group), centre 100,225 mm, corner 120 mm side. Opened after a restart: opened/poly.png
- `plate,020`: the demo guide first drawing: rectangle 40,200-120,250 (4 loose lines), circle r15 moved to 100,225, horizontal dimension 80, text PLATE, two points on the same spot at 140,205. Opened after a restart: opened/plate.png
- `tplain,020`: text "Sample text" at 80,225, default 2 mm. Opened after a restart: opened/tplain.png
- `textital,020`: as tplain, italic. Opened after a restart: opened/textital.png
- `textunder,020`: as tplain, underlined. Opened after a restart: opened/textunder.png
- `textboxed,020`: as tplain, boxed. Opened after a restart: opened/textboxed.png
- `textsize,020`: as tplain, size 5 mm. Opened after a restart: opened/textsize.png
- `textangle,020`: as textsize, angle 30 degrees. Opened after a restart: opened/textangle.png
- `sline,020`: one line 40,245-120,245, solid. Opened after a restart: opened/sline.png
- `slinedash,020`: as sline, layer line style dashed. Opened after a restart: opened/slinedash.png
- `ell,020`: two lines in an L, corner 80,205. Opened after a restart: opened/ell.png
- `ellmirror,020`: as ell after Ctrl-F10: looks the same, the horizontal line has its ends swapped. Opened after a restart: opened/ellmirror.png
- `slant,020`: one line 100,225-60,245. Opened after a restart: opened/slant.png
- `slantmirror,020`: as slant after Ctrl-F10 (mirrored left-right about itself). Opened after a restart: opened/slantmirror.png
- `onecircle,020`: circle centre 50,205 r5. Opened after a restart: opened/onecircle.png
- `array,020`: onecircle after Rectangular array 3 rows, 4 columns, offsets 20 mm (12 circles). Opened after a restart: opened/array.png
- `symuse,020`: the library symbol hexref inserted at 100,225: one group of six lines, a hexagon with its centre there. Opened after a restart: opened/symuse.png
- `hexref,020`: Save symbol of the copied hexagon with the reference point at its centre (pair with hexsym, saved without one). A short `QCAD` file with no drawing header. Previewed in the Library with the red + at the centre, and inserted to make symuse.
- `hexsym,020`: the hexagon saved with Save symbol without a reference point (its insertion point is 0,0). Previewed in the Library.
- `hextemp,020`: the hexagon saved with Save template. Opened after a restart: opened/hextemp.png
- `hexdxf,dea`: Plot of the hexagon, DXF driver.
- `hexdxfe,dea`: Plot of the hexagon, exploded DXF driver (DXF_E).
- `hexlist`: Plot of the hexagon, Lister driver (text).
- `conv_dxf,dea`: the hexagon drawing converted by !RiscDXF.
- `fromdxf,020`: hexdxf converted back by !RiscDXF. Opened after a restart: opened/fromdxf.png
- `drawsrc,aff`: NOT made by RiscCAD: a Draw file written by us in Python (rectangle and "DRAW TEXT"), input for !RiscDRAW.
- `fromdraw,020`: drawsrc converted by !RiscDRAW. Opened after a restart: opened/fromdraw.png

- `hatch,020`: the plate drawing without its top line; the four rectangle lines grouped and filled with the hatch Standard > Double rule, scale 5, 45 degrees (the circle is not in the group, so the hatch runs over it). Opened after a restart: opened/hatch.png
- `slinethick,020`: as sline, Light_outlines thickness 2.0 mm (was 0.3). Opened after a restart: opened/slinethick.png
- `slinecolour,020`: as slinethick, Light_outlines colour desktop 8, dark blue (was 5, dark grey). Opened after a restart: opened/slinecolour.png
- `rect,020`, `rectgrp,020` (table below): opened after a restart: opened/rect.png, opened/rectgrp.png

## Single objects

A3 drawings (420 x 297 mm), filetype &020 (&021 for the plot file). Objects are on layer Light_outlines (9) unless said. Coordinates of any file: `the reader `riscad.py``.
`opened/` holds a picture of a drawing opened again after a restart, each looked at. Where the last column says no, the file has been checked with the reader only.

| file | contents (as the reader finds them) | seen reopened |
|---|---|---|
| lb,020 | one line and a box of four lines | yes |
| line,020 | one horizontal line, 50 mm | yes |
| circle,020 | one circle, radius 20 mm | yes |
| arc,020 | one quarter arc | yes |
| points,020 | two points, 20 mm apart | yes |
| dim,020 | one external linear dimension reading 40 | yes |
| text,020 | the text "Test 123", plain (flags 0000) | yes |
| textbox,020 | the same text, boxed (flags 0c01; pair with text) | yes |
| all,020 | point, line, circle, arc, boxed italic text, dimension | yes |
| rect,020 | four separate lines from the Rectangle tool, 40 x 30 mm | yes |
| rectgrp,020 | the same four lines as one group (pair with rect) | yes |
| layers,020 | a hexagon (group) on Light_outlines, a 45 mm line on Heavy_outlines (layer 10) and a 50 mm line on Hidden_lines (layer 4) over it. `opened/layers-before-saving.png` is the screen just before saving | no |
| allhpgl,021 | all,020 plotted to a file with the default driver: HPGL | - |

Program by David K Buck; produced by APDL and ProAction.

## coach,020 (picture: coach.png, taken after quitting RiscCAD and opening the file again)
Side view of a toy passenger coach, A3, drawn in 8.01 for the film. Layer 7 (Hatching, red): roof group of 4 lines and 2 arcs
(R14, x 68-292, y 244-264) with a solid fill (0.5mm) group. Layer 10 (Heavy_outlines, dark green, 1.5mm): body, 4 lines,
x 76-285, y 178-244. Layer 9 (Light_outlines, dark blue): five inserts of one symbol (groups, 28 x 36, left edges x 86, 126, 166,
206, 246, y 196). Layer 11 (black, 1mm): four wheel groups (rim R13, hub R4, 6 spokes; centres x 92, 124, 236, 268, y 163) and the
track line y 150. Dimensions and notes layer (red): text "PRAIRIE LINE" 10mm; dimensions 209, 114 and 40.

## coachwin,020
The window symbol saved with Shift-F3 from the clipboard: a group of two rectangles (8 lines) and a sash bar, reference point bottom left.

## plots.json

What the program drew for our own files, from its DXF drivers. All in millimetres.
- `dimensions`: 210 dimensions, pointers and bubbles. Each has the object as it's stored, in hex, and then its lines (two points), circles (centre and radius) and texts (place, height, letters, angle), from the DXF driver.
- `letters`: some texts with every letter from 32 to 255, as they're stored, and their lines from the "Exploded DXF" driver.
- `symbols`: the lines and circles of two drawings in `fine/`, from the "Exploded DXF" driver, which leaves out the filled boxes.
