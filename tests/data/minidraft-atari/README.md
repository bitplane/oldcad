# MiniDraft 1.10 test drawings (Atari ST, unregistered "PD" version, by J.H. Taylor)

Made in MiniDraft 1.10 (header `MiniDraft v1.10 Aug 1992 J. Taylor`). Each `NAME.dbd` was reopened with File > Load after a restart; `NAME-reopened.png` is that screen (1:1 view, Home key). Drawing units are pixels, y up; the reference marker is at (1100,1100), so screen status "X 200 Y 99" is file (1300,1199).

| File | Contents |
|---|---|
| line.dbd | one line (1200,1149)-(1400,1249), width 1, solid |
| linedash.dbd | the same line, second line style (long dashes) |
| linew5.dbd | the same line, width 5 |
| linearr.dbd | the same line, arrow head at both ends |
| guide.dbd | the same line, marked Guide. Opens as an empty screen (MiniDraft does not redraw guide lines; Mem shows the object is there) |
| snapline.dbd | a line drawn with Snap on (grid 10): (1200,1150)-(1400,1250) |
| circle.dbd | filled circle, centre (1300,1199), radius 100, brick fill |
| arc.dbd | arc, centre (1300,1199), radius 100, 300.0 to 120.0 degrees |
| ellipse.dbd | ellipse, centre (1300,1199), H-radius 120, V-radius 60, brick fill |
| ellarc.dbd | elliptical arc, same centre and radii, 300.0 to 120.0 degrees |
| box.dbd | box 120x80, lower left corner (1200,1249), brick fill |
| boxsolid.dbd | the same box, solid fill |
| polygon.dbd | filled triangle (1200,1149), (1400,1149), (1300,1279) |
| polyline.dbd | polyline of 4 points (a zigzag) |
| regpoly.dbd | Regular Polygon: radius 80, 6 sides, angle 0 (saved as a polygon) |
| regline.dbd | Regular Polyline: radius 80, 5 sides, angle 0 (saved as a closed polyline) |
| elec.dbd | the op-amp symbol of the Electrical library |
| mech.dbd | one symbol of the Mechanical library (circle and cross in a square) |
| arch.dbd | a door symbol of the Architectural library |
| text.dbd | normal (system font) text "Hello 123", smallest size |
| vtext.dbd | vector text "Hello 123", filled font, angle 0, size 100% |
| vtextang.dbd | vector text "Hello 123", line font, angle 30, size 200% |
| blocks.dbd | the door symbol pasted five times: as is, after F5 Rotate, F6 Vflip, F7 Hflip and F8 Scale 2:1 (the changes add up) |
| door.blk | block saved from the drawing above: a marked area that had been cut |
| linebox.dbd | one line and one 120x80 box (first save test; no picture here, see ../try/) |
| linebox.blk | the same line and box as a block |

## The smokehouse from the film

| File | Contents |
|---|---|
| smokehouse.dbd | a smokehouse front, one unit = one inch, zero at the wall's lower left corner (file (1268,1130)): brick box 96x84 and gable polygon, width-5 polyline roof and ground line, a 30x72 door from the Architectural library (boxes and a circle), two hinge polygons (the second a pasted copy), a hexagon vent, two 8x6 boxes, three ellipses, three lines with arrows at both ends, six vector texts: `8 FT`, `7 FT` and `10 FT` (90 degrees), `SMOKEHOUSE`, `FRONT` (filled font), `400 BRICK`. As saved in the film; `smokehouse-reopened.png` is it loaded again and shown at 2:1 |
| smokehouse.blk | the same, all marked, copied and saved with Block Save |
| smokehouse-24pin.prn | File > Hardcopy of the same, default settings (24 pin, 1:2, landscape): Epson graphics data as sent to the printer |

CADja ASCII export is disabled in the unregistered version.

## Files that oldcad wrote

The program opened all of the files in `written/`, and the pictures are of its screen.

| File | Contents |
|---|---|
| letters, words, sizes, looks, corners | put together record by record, to see all its letters, which of them are narrower, system text at sizes that the menus don't have, line and text looks, and polygons with up to 128 points |
| made | one of each kind of shape |
| upright | lines on a portrait sheet |
| wagon, shelf, checkers | `macdraft-1/parade-wagon.mdft`, `tigercad/funnel-shelf/funnel-shelf.tgc` and `multicad-atari/CHECKERS.MDF` |

The ones with `-saved` are what it saved after it opened them. Only the corner of its window, bytes 40 to 43, is different.
