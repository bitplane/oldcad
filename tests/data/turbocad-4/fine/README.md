# TurboCAD 4 test drawings, the finer set

Made for this purpose in the trial edition of TurboCAD v4 for Windows 95, version 4.0 build 35.1 (IMSI, 1997), most of them by the program's own Basic (Tools > Run Scripts), the layer and drawing settings by its windows. No names or paths of ours; nothing of the maker's but what a new drawing holds (line styles, settings, font and tool names, with its hatch patterns replaced by ours).

`.tcw` is the program's own format. The program was closed, started again, and each file opened; `screen/` has the pictures from then (page 11 by 8.5 in, 53.7 pixels to an inch, 0,0 at pixel 11,462). Exports are pictured as `screen/NAME-ext.png`, as the program read them back.

Positions are x,y in the drawing's unit (inches unless said), y up. Unless said, an object is black, layer 0, no width, no fill, solid. Angles in the text are degrees counterclockwise.

**"The line"** is 1,1 to 4,3. **"The box"** is a rectangle 1,1 to 4,3. Each name in "against" is the file that differs in that one thing.

## One property (against `ln`, the line)

| File | What is different |
|---|---|
| ln | Nothing: the line |
| lnred | Pen colour red |
| lnwid | Width 1 (the default width space, stored as 2) |
| lnwidw | Width 1 in the world (space 0) |
| lnwidp | Width 1, script's `ScaleSystem` 1 |
| lnalign1, lnalign2 | Width 1, pen alignment 1 or 2 (against `lnwid`; they look the same) |
| lnsty | Line style number 2 of the script (BORDER) |
| lnstysc | The same with dash scale 2 (against `lnsty`) |
| lninfo | Carries the text "oak" |
| lnlimit | Vertices locked (`LimitVertices` 1) |
| lnsel | Saved while selected (drawn magenta before the restart) |
| lnref | A reference point at 2,2 |
| lnz | Ends at 1,1,0 and 4,3,2 |
| lnzz | Ends at 1,1,5 and 4,3,5 |
| lnneg | -4,-3 to -1,-1, so it's off the page |
| lnzoom | Saved after Zoom In |

## Layers: the line on a layer PART

The line keeps its own black pen and continuous style (the script's "by layer" didn't take), so the layer's colour and style don't show on it.

| File | Against `lay` |
|---|---|
| lay | Plain layer PART |
| laycol | Layer colour tan (set in Options > Layers) |
| laysty | Layer line style BORDER |
| layorder | Layer "Order" 5 (Options > Layers) |
| layoff | Layer hidden: the line isn't drawn |
| layfroz | Layer frozen: the line isn't drawn |
| laylock | Layer read only |
| layname | Layer named `ABCDEFGH IJKLMNOP QRSTUVWX 0123456789` |
| layempty | A layer PART with nothing on it; the line is black on layer 0 |

## Line styles and fills

| File | What is in it |
|---|---|
| styles | 20 lines, style numbers 0 to 19 from the bottom (y = 0.5 + 0.35 n), each labelled. 0, 1 and 10 up draw solid |
| box | The box |
| boxsol | Solid fill (against `box`) |
| boxcol | Solid, red fill (against `boxsol`) |
| boxby | Solid, fill colour by layer (against `boxsol`) |
| boxpenf | Solid, red pen, fill colour from the pen |
| boxhat | Our slanted hatch (against `box`) |
| boxhang, boxhscl, boxhcr, boxhmod, boxhcol | `boxhat` with: angle 0.5 rad; scale 2; crossed; draw mode 1; red hatch |
| two | The box, solid red, and a box 3,2 6,4, solid black, on top |
| twoback | The same after Send to Back on the black one |

`boxhang` looks like `boxhat` on screen.

## Text, at 1,1, height 0.5

| File | What is in it |
|---|---|
| txt | "Gate" |
| txtlat | "Tür 5° ±2 Ø €" |
| txtlong | `abcdefghij` 30 times |
| txttwo | "Gate", CR LF, "Post" |
| txtquote | `a "b" {c} %d \e` |
| txthide | "Gate", hidden |
| txtsize | "Gate", then height set to 1 by script. It showed tall until the restart, and 0.5 high after it (see the format notes) |
| txtempty | A text of nothing, and the line |
| txtexpl | "Gate" exploded into outlines |

## Circles, ellipses, arcs

| File | What is in it |
|---|---|
| cir | Centre 4,3, radius 2 |
| cirsqsh | `cir`, then twice as wide about its centre |
| cir2pt | Circle on the diameter 2,3 6,3 (centre 4,3) |
| cir3pt | Circle through 2,3 4,5 6,3 (centre 4,3) |
| ell | Centre 4,3, half axes 2 across and 1 up |
| ellrot | `ell` turned by 30 about its centre |
| ellshear | `ellrot`, then twice as wide about the centre |
| ellmirr | `ellrot`, mirrored at x = 4 |
| ellfix | Fixed ratio 2, centre 4,3, point 4,4: the same shape as `ell` |
| arc | Centre 4,3, radius 2, from 0 to 90 |
| arcshear | `arc` turned by 30, then twice as wide about the centre |
| arc2pt | Arc on the diameter 2,3 6,3, from 0 to 90 |
| arcfix | Quarter of `ellfix` |

## Lines and double lines (0.25 apart)

| File | What is in it |
|---|---|
| linpar | The line, and a parallel one through 2,4 |
| linperp | The line, and a perpendicular to it from 2,4 |
| dblpoly | Double-line triangle 1,1 5,2 4,4, and a hexagon, centre 8,4, a corner at 9.5,4 |
| dbl | Double line 1,1 6,1 |
| dblpar | `dbl`, and the program's parallel to it through 2,3, which came out from 1,3 to 2,3 |
| dblperp | `dbl`, and the program's perpendicular at 3,1, which came out with no length |

## Dimensions, blocks, groups

| File | What is in it |
|---|---|
| dimh | The line, and a level dimension on no object, number line at y = 4 |
| dimhe | The same, but the dimension belongs to the line (against `dimh`) |
| dimv, dimp | An upright and a parallel dimension on no object |
| dimexpl | A level dimension 1,1 4,3 exploded |
| dimarch | `dimhe` with the unit format set to Architectural |
| blk | A line 1,1 4,3 and a circle, centre 3,1, radius 0.5, as block LATCH, placed at 7,5, and also loose |
| blkexpl | The same, with the placed block exploded |
| blkunused | The block defined but not placed |
| grpexpl | The line and circle grouped, then exploded |

## Drawing settings, each with the line

| File | Set in the program |
|---|---|
| unft | World units ft (against `ln`) |
| unm | Metric, mm (against `ln`) |
| unmetre | World units m (against `unm`) |
| unarch | Format Architectural |
| unprec | Precision 4 |
| angdms | Angles in degrees, minutes, seconds |
| angcw | Angles clockwise |
| angbase | Angle base 90 |
| gridshow | Show Grid ticked |
| gridiso | Isometric grid |
| gridsp | Grid spacing 1 across, 0.5 up |
| gridorig | Grid origin 1,2 |

The line's stored numbers are 1,1 4,3 in all of them, so in `unft` they are feet and in `unm` millimetres.

## Other formats

Written by the program from the `.tcw` of the same name:

- DXF: txtlat, arcshear, ellshear, styles, lnz, lnwid, laycol, dimarch
- DWG: arcshear
- WMF: lnwid, twoback
- TCX (the same content as text; the program can't read it back): txtlat, lnz, layorder
- DWF and PLT (HP-GL/2): styles; PLT: lnwid

TCX, DWF and PLT have no pictures. The DWG may hold a scrap of the folder it was saved to (`K\arcshear.dwg`).
