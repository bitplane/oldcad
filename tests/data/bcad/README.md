# bCAD test drawings

We drew all of these for this purpose, in the shareware edition of bCAD 1.00 for DOS, from January 1993. There are no names in them.

- `NAME.BDF` is the program's own drawing.
- `NAME.DXF` is the DXF that the program wrote of it.
- `NAME.PCX` is the picture that the program wrote of it, with its grid. Except for PLATE, one dot is 1 mm, and 0,0 is 7 dots from the lower left corner. Only a few of them are here, enough to check a reader dot by dot. Objects that were still marked are dark grey in them, whatever their color. `PARTBW.PCX` is PART in black and white.
- `PART2.PRN` is PART printed at full size for an HP LaserJet, at 300 dots per inch.
- `screen/NAME.png` is the screen after the program was started again and the drawing was opened. The view and the size are the program's own choice, so nothing there can be measured. For HOOK2 it's the macro after it was put into an empty drawing.
- `HOOK.MCR` and `HOOK2.MCR` are macros.

Positions are x,y in mm, y up. Everything is on the layer `default`, in the usual light grey (7) and continuous, except where it says so. None of these was reopened before saving, except TWICE, which has no picture of its own. DXFIN2 has none either, since it's empty. PERP was only saved as a drawing.

| File | What is in it |
|---|---|
| EMPTY | Nothing |
| LINE | A line from 100,100 to 250,160 |
| LINEREV | The same, drawn from the other end |
| LINERED | LINE in red |
| LINEDASH | LINE dashed |
| DASH12 | LINEDASH with dashes of 12 and gaps of 2 instead of 5 and 3 |
| LINEWALL | LINE on a layer `walls`, and `default` is empty |
| FRAC | A line from 0.123456,-7.5 to 345.678,300.015625 |
| INCHES | A line from 4,4 to 10,6.5 inches. Stored as 101.6,101.6 to 254,165.1 |
| COLORS | 14 lines in the 14 colors, from x 50, the first at y 60 and each 20 higher. Colors 1 to 7 and 9 to 15 from below |
| LTYPES | Lines from x 50: continuous at y 60, dashed 80, center 100, phantom 120, thick 140. A circle with a center line, centre 150,280 radius 60 |
| LAYERS | Three layers. `default`: the line of LINE. `walls`: a circle, centre 300,200 radius 40, and a box 400,100 to 460,180. `roof and gutter`: nothing |
| LAYOFF | The line on `default`, and that circle on `walls`, which was made invisible. It's in the drawing and the DXF, not in the picture |
| CIRCLE1 to CIRCLE5 | The same circle, centre 200,150 radius 50, made in the five ways: radius, point on it, point first, across, three points |
| ARC1, ARC2 | The upper half of that circle, by three points given in two orders |
| ARC3 | The same circle from 0 to 75 degrees |
| POLY | A polyline 100,100 150,160 220,120 300,200 380,90 |
| POLYSHUT | 100,100 150,160 220,120 and back to 100,100 |
| SPLINE | POLY made into a smooth curve |
| UNSPLINE | SPLINE made straight again |
| BOX, BOXREV | A box 100,100 to 190,160, drawn from either corner |
| HEX | A hexagon, centre 250,200, 80 to a corner |
| CROSSMID | CIRCLE1 in green with the program's cross through it, 10 longer than the circle at each end |
| PARALLEL | LINE and a parallel to it, 175,200 to 300,250 |
| PERP | LINE and a line at a right angle to it, 120,220 to 108,250 |
| TEXT | "Gate 12", lower left corner at 120,120, letters 10 wide and 10 high |
| TEXTBIG | The same 16 by 24 |
| TEXTANG | TEXT at 30 degrees |
| TEXTSLAN | TEXT slanted to the left, by typing 15 |
| TEXTRED | TEXT in red |
| TEXTLINE | TEXT and "shut at 7 pm" below it, two texts |
| HATCH | Lines at 45 degrees and 4 apart in the outline 100,100 200,110 210,160 110,170. The outline isn't drawn |
| HATCHANG | HATCH at 60 degrees |
| HATCHSTP | HATCH with lines 9 apart |
| HATCHMOV | HATCHSTP, moved by 150,30 |
| HATCHES1 | Five patterns: metal and plastic, stone, ceramics, concrete. The outlines are like that of HATCH, their first corners at 60,60 230,60 400,60 60,170 230,170 |
| HATCHES2 | Glass, liquids, soil, the one after it, and solid, in the same places |
| DIMHOR | A level length between 100,150 and 220,180, the text at 150,110 |
| DIMTOL | The same with the tolerances +0.3 and -0.1 |
| DIMEDIT | The same with the text "about 12" |
| DIMBIG | DIMHOR with letters 6 by 9 in yellow, arrows of 8 in green |
| DIMVER | The upright length between those points |
| DIMSLOPE | The length along the slope. The program made 124 of 123.69 |
| DIMANSI | The three of these with the setting ANSI instead of GOST. They came out the same |
| DIMDIA | A circle, centre 200,200 radius 50, with its diameter |
| DIMRAD, DIMRAD9 | The same with its radius, in the two styles |
| DIMANG | Lines from 100,100 to 250,120 and 200,220, with their angle |
| DIMANGL | Lines 100,100 to 250,120 and 130,150 to 200,220, with their angle |
| ARROWS | Arrows from x 100 to 200: at the first end at y 100 to 120, at the second end 150 to 170, at both 200 to 220 |
| PART | The base for the next ones. A closed polyline 100,100 100,180 130,180 130,120 170,110 and a circle, centre 150,150 radius 15 |
| MOVED | PART moved by 150,30 |
| COPIED | PART and a copy, 150,30 further |
| MIRROR | PART and its mirror image, about the line through 200,90 and 210,200 |
| MIRRDEL | Only the image |
| TURNED | PART turned by 30 degrees about 100,100 |
| LARGER | PART 1.5 times as large, from 100,100. **The circle still says radius 15 in the drawing and in the DXF, and is drawn with 22.5** |
| WIDER | PART 1.5 times as wide and 0.75 times as high. The circle is an ellipse, only in its pieces |
| ERASED | PART without the circle |
| RECOLOR | PART in cyan |
| RELINE | PART dashed |
| RELAYER | PART on the layer `walls` |
| PTMOVE | PART with the corner 170,110 moved to 200,90 |
| PTADD | PART with a new corner at 80,140, after 170,110 |
| PTGONE | PART with its last point deleted, so the outline is open |
| GROUP | PART as a group |
| GRPRED | GROUP in red |
| UNGROUP | GROUP split again. The same bytes as PART |
| GRPGRP | GROUP, and a line 200,100 to 260,130, marked together and grouped. The result is two groups |
| CUT | A line 100,100 to 300,180, cut at 150,120 and 200,140 |
| TEXTTURN | TEXT turned by 30 degrees about 120,130. The drawing still says angle 0 |
| TEXTMIRR | TEXT as a mirror image, about the line of MIRROR. Mirror writing, angle 0 |
| TEXTWIDE | TEXT twice as wide and half as high, from 120,130. The size in the drawing is still 10 by 10 |
| ARCWIDE | ARC1 twice as wide and half as high, from 200,150 |
| HOOK.MCR | PART as a macro with the base point 100,100 |
| HOOK2.MCR | LINE, a green circle, centre 150,200 radius 40, from a layer `walls`, and an arrow 100,80 to 180,90, with the base point 120,110 |
| MACROIN | HOOK put into an empty drawing at 300,200 |
| DXFIN1 to DXFIN6 | What came back after loading these DXF files into an empty drawing: PART, DIMTOL (nothing), TEXT (38 loose lines), LAYERS, LTYPES, SPLINE |
| TWICE | TEXTLINE, opened after a restart and saved. The letters are backwards in the file |
| PLATE | A back plate, 60 by 120 by 8 with two holes of 8, in two views, with hatching, five dimensions and two texts. A drawing as somebody would make it |
