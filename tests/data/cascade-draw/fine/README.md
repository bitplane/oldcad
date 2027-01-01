# Cascade DRAW: one of each, and pairs that differ in one thing

Made in Cascade DRAW (Cascade Graphics Systems, Irvine, California; copyright 1990, no version number shown), in DOSBox-X with the VGA and keyboard drivers, on 1 January 2027. They add to the drawings in testdata.

Each file was drawn with typed coordinates in its own cold start, on a blank work floppy, with a blank logon, a cleared drawing buffer and the guest date set to 1 January 1990. The .DWG was copied off the floppy unchanged. Then each was put alone on a fresh floppy, opened by name in a new session (the name on the menu screen was checked) and photographed. All 79 opened again. PNG pictures are in pictures.

Units are the drawing's own. Positions are from the centre of the sheet, X right, Y up. The sheet is 17 x 11 in at scale 1 unless stated. **LINE** and **LABEL**, named as pairs, are in the folder above, as are GROUP, ARC, CIRC, POLY, RECT and the others without a row here. **LINE** is (2,3)-(8,5), white, solid, level 1, pen 1, intensity 3. **GROUP** is line (-5,-2)-(-1,1) and circle at (3,1) radius 1, group origin at (-5,-2).

| File | Contents | Pair of | Picture | Opened again; note |
| --- | --- | --- | --- | --- |
| UCM.DWG | Centimetre sheet at scale 1, default size. Line (2,3)-(8,5) cm | LINE | png | yes. Same picture as UM and UKM: the unit is only a label. |
| UM.DWG | Metres at scale 1, default metric sheet. Line (2,3)-(8,5) m | LINE | png | yes.  |
| UKM.DWG | Kilometres at scale 1. Line (2,3)-(8,5) km | LINE | png | yes.  |
| UFT.DWG | Feet at scale 1, default inch sheet. Line (2,3)-(8,5) ft | LINE | png | yes. Same picture as UYD and UMI. |
| UYD.DWG | Yards at scale 1. Line (2,3)-(8,5) yd | LINE | png | yes.  |
| UMI.DWG | Miles at scale 1. Line (2,3)-(8,5) mi | LINE | png | yes.  |
| SCALE12.DWG | Feet at scale .0833333. Line (2,3)-(8,5) ft | UFT | png | yes.  |
| SCALE2.DWG | Inch sheet at scale 2. Line (1,1)-(4,2) | SCALE | png | yes.  |
| SHEET.DWG | Inch sheet set to width 11, height 8.5. Line (2,2)-(4,3) |  | png | yes.  |
| NEGNUM.DWG | Line (-8,-5)-(-0.25,-0.125), all negative | LINE | png | yes.  |
| FRACTION.DWG | Line (1.2345,-2.3456)-(-3.4567,4.5678) | LINE | png | yes.  |
| TINY.DWG | Line (1,1)-(1.001,1.0005), 0.0011 in long | LINE | png | yes. The line is too short to see: the picture shows only the sheet. |
| BIGSHEET.DWG | Inch sheet 1000 x 800. Line (-499,-399)-(499,399) | SHEET | png | yes.  |
| FAN.DWG | Line (0,0)-(5,0) rotated by 5 degrees with Repeat 71: 72 lines | TURNREP | png | yes.  |
| ZIGZAG.DWG | One polyline of 260 spans from (-7,-1), offsets alternately [0.05,2] and [0.05,-2] | POLY | png | yes.  |
| LVL255.DWG | Line (2,3)-(8,5) on level 255 | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| LVL0.DWG | Line (2,3)-(8,5) on level 0 | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| PEN15.DWG | Line (2,3)-(8,5) with pen 15 | LINE, PEN | png | yes. Looks like LINE: only stored settings or attributes differ. |
| INT1.DWG | Line (2,3)-(8,5) with intensity 1 | LINE, INTENS | png | yes.  |
| HIDEALL.DWG | Line (2,3)-(8,5) drawn, then all levels hidden with /L*- | LINE, HIDELVL | png | yes. The picture is black: everything is hidden, the sheet edge too. |
| CIRCDASH.DWG | CIRC with Dash: centre (-3,1), radius 2 | CIRC | png | yes.  |
| ARCDASH.DWG | ARC with Dash | ARC | png | yes.  |
| POLYCLOS.DWG | POLY closed with 19 Close | POLY | png | yes.  |
| POLYFILL.DWG | POLY closed with 19 Close and +Solid fill on | POLYCLOS | png | yes.  |
| HOLE.DWG | Filled polyline: outer rectangle (-5,-3)-(5,3), MoveToPnt to (-2,-1), inner rectangle to (2,1), MoveToPnt back, Close | FILLRECT | png | yes.  |
| ORDERAB.DWG | Filled red rectangle (-4,-2)-(1,2), then filled aqua (-1,-1)-(4,3) over it | ORDERBA | png | yes. Same picture as ORDERBA: the screen ORs the colours, so the overlap is white either way. The record order differs. |
| ORDERBA.DWG | The same two rectangles drawn aqua first, red second | ORDERAB | png | yes.  |
| TXTBASE.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, everything else default (same as LABEL; base for the text pairs) | LABEL | png | yes.  |
| TXSLANTP.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, Slnt +25 | TXTBASE | png | yes. A typed negative slant is refused by the menu (the old value stays), so there is no negative one. |
| TXSLNT60.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, Slnt +60 | TXSLANTP | png | yes.  |
| TXYSTEP.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, then YStep -0.3 | TXTBASE | png | yes.  |
| TXXSIZE.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, then XSize 0.9 | TXTBASE | png | yes.  |
| TXYSIZE.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, then YSize 0.9 | TXTBASE | png | yes.  |
| TXXSTEP.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, then XStep 1.5 | TXTBASE | png | yes.  |
| TXANG90.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, Ang 90 | TXTBASE | png | yes.  |
| TXCHARS.DWG | Four text objects, size 0.4: capitals at (-7,3); small letters at (-7,1); '0123456789 !@#$%&*-+=' at (-7,-1); 'x()[]{}<>?.,;:'"_\|\/`' at (-7,-3) |  | png | yes.  |
| TXLONG.DWG | One text at (-7.5,0), size 0.18: 80 characters typed, 79 stored (the last, e, was dropped) | TXTBASE | png | yes.  |
| GRPROT.DWG | GROUP, then the group rotated 90 degrees about its origin | GROUP | png | yes.  |
| GRPSCALE.DWG | GROUP, then the group scaled 0.5 x 0.5 | GROUP | png | yes.  |
| GRPSCXY.DWG | GROUP, then the group scaled X 0.5, Y 0.8 | GRPSCALE | png | yes.  |
| GRPMIRR.DWG | GROUP, then the group mirrored (Mirror X) | GROUP | png | yes.  |
| GRPMOVE.DWG | GROUP, then the group moved so that its origin is at (-4,-3) | GROUP | png | yes.  |
| GRPCOPY.DWG | GROUP, then the group copied, the copy origin at (-4,0) | GROUP | png | yes.  |
| ARCROT.DWG | ARC rotated 90 degrees about its origin | ARC | png | yes.  |
| ARCMIRR.DWG | ARC mirrored (Mirror X) | ARC | png | yes.  |
| ARCSCXY.DWG | ARC scaled X 1, Y 2 | ARC | png | yes.  |
| CIRCSCXY.DWG | CIRC scaled X 1, Y 0.5 | CIRC | png | yes.  |
| RECTROT.DWG | RECT rotated 30 degrees about its first corner | RECT, RTRECT | png | yes.  |
| TXROT.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, then turned 30 degrees with 37 Rotate | TXTBASE, LABELROT | png | yes.  |
| TXSCALE.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, then scaled X 2, Y 1 | TXTBASE | png | yes.  |
| TXMIRR.DWG | Text Jig at (-4,2), XSize=YSize=XStep 0.6, then mirrored (Mirror X) | TXTBASE | png | yes.  |
| ATLEVEL.DWG | Line (2,3)-(8,5), then level changed to 7 with Edit LEVEL | LINE, LEVEL | png | yes. Looks like LINE: only stored settings or attributes differ. |
| ATPEN.DWG | Line (2,3)-(8,5), then pen changed to 4 with Edit PEN | LINE, PEN | png | yes. Looks like LINE: only stored settings or attributes differ. |
| ATGROUP.DWG | GROUP, then Edit COLOR red with scope +Group (12 pressed twice): only the group record turns red, the members stay white | GROUP | png | yes. Looks unchanged on screen. |
| ATALL.DWG | GROUP, then Edit COLOR red with scope +ALL (12 pressed once) | ATGROUP | png | yes.  |
| LTRIM.DWG | Line (2,3)-(8,5), then Trim/Extend: the far end moved to (5,4) | LINE | png | yes.  |
| LGAP.DWG | Line (2,3)-(8,5), then Gap Segment from X=4 to X=6 | LINE | png | yes.  |
| LERASE.DWG | POLY, then Erase Segment on the second span | POLY | png | yes.  |
| LMOVEV.DWG | POLY, then Move Vertex: the vertex (4,1) to (2,-1) (a pick at (3,-1) on the span between (2,-3) and (4,1) took the latter) | POLY | png | yes.  |
| ARWANG.DWG | One free arrowhead at (-4,-1), angle 90, default length and ratio | ARROW | png | yes.  |
| ARWEND.DWG | Line (2,3)-(8,5) with one arrowhead at the (8,5) end | LINE | png | yes. 12 Reverse Dir. pressed after it changed nothing, so there is no reversed partner. |
| SGRID.DWG | Line (2,3)-(8,5) saved after /G (grid shown) | LINE | png | yes. A reopened sheet does not show the grid until /G. |
| SSPACING.DWG | Line (2,3)-(8,5) saved after /N.25 (grid spacing 0.25) | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SISO.DWG | Line (2,3)-(8,5) saved after /X (isometric grid) | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SREFINT.DWG | Line (2,3)-(8,5) saved after DrawDefs Ref Grid = 5 | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SDOTS.DWG | Line (2,3)-(8,5) saved after DrawDefs DOT/LINE Grids toggled once | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SREFCOL.DWG | Line (2,3)-(8,5) saved after DrawDefs Ref Color red | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SWRKCOL.DWG | Line (2,3)-(8,5) saved after DrawDefs Wrk Color green | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SHITWIN.DWG | Line (2,3)-(8,5) saved after DrawDefs Hitwin 0.3 | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SCURCOL.DWG | Line (2,3)-(8,5) saved after /CG (current colour green) | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SCURLVL.DWG | Line (2,3)-(8,5) saved after /L9 (current level 9) | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SCURPEN.DWG | Line (2,3)-(8,5) saved after /P7 (current pen 7) | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SCURINT.DWG | Line (2,3)-(8,5) saved after /I1 (current intensity 1) | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| STEXTDEF.DWG | Line (2,3)-(8,5) saved after setting Text to XSize .5, YSize .7, XStep .9, YStep .1, Ang 15, Slnt 10, Font 2 (no text placed) | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| SARRDEF.DWG | Line (2,3)-(8,5) saved after setting Arrows to length 1.5, ratio 3, angle 45 (no arrow placed) | LINE | png | yes. The angle was not found in the file. |
| SXFORM.DWG | Line (2,3)-(8,5) saved after setting Rotate to 33 degrees, Repeat 4, and Scale to X 1.75, Y .25 (nothing picked) | LINE | png | yes. The rotate and scale settings are not in the file. |
| SZOOM.DWG | Line (2,3)-(8,5) saved after 88 Zoom to (0,0)-(8.5,5.5) | LINE | png | yes. The reopened picture shows the whole sheet. |
| SMODES.DWG | Line (2,3)-(8,5) saved after choosing 01 Free and 04 Axis | LINE | png | yes. Looks like LINE: only stored settings or attributes differ. |
| EVERY.DWG | One of each: polyline, red rectangle, filled aqua rectangle, yellow circle, green arc, magenta ellipse, four blue point marks, an arrowhead, dash line, centre line on level 7, phantom line, text |  | png | yes.  |

## Printer captures

PrintPlot is the only other output. These are EVERY.DWG sent to `15 Epson (FX,LX,RX)`, captured from LPT1: `ESC *` mode 4 bit images of the 640 x 480 screen, rows ended by LF alone. They are raster dumps, not a second reading of the numbers.

| File | What | Rendered from the bytes |
| --- | --- | --- |
| EVERY.PRN | 10 Standard | png |
| EVERYROT.PRN | 11 Rotated | png |

## What is not here, and why

- DXF or other vector export, dimensions, hatch patterns, symbols and libraries, splines, freehand, 3D, level names and locks: this program's menus have none.
- Accented text: the keyboard setup offers no way to type it that was tested.
- A point off the sheet: a pick outside it is refused (a line to (100,-50) on the default sheet saved nothing), so BIGSHEET tests large numbers instead.
- Scales .00001 and .0000157828 were not taken by the setup screen.
- The drawing buffer here is 6000 bytes. Larger RAMBUFF sizes, and a full buffer, were not tried.

## Reading them

`python3 notes/tools/cascade_draw.py --strict *.DWG` reads all of them; FAN.DWG warns about nonzero bytes after the last object (program memory past the 6000-byte buffer, saved by DRAW itself). `python3 notes/tools/fine_compare.py testdata/fine` (paths from `new/`) compares the stored values with the typed ones: 138 checks, none differ. Files that differ only in a header setting are checked for that setting. See the format notes.
