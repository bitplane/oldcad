# CYCAS 1.78 (Amiga): small drawings and pairs

Made in the English CYCAS 1.78 FFP build (Wolfgang Weidner, Verlag Anja C. Frese), FS-UAE, Kickstart 3.1. Each file was opened again after a restart, with its name checked in the title bar; the picture is `pictures/NAME.CYC.png` (the view is fitted to the drawing, so TEXT1 is cut off, and circles look tall because of the PAL pixels). Units are metres at the default 1:100. Points were clicked on exact pixel positions: stored coordinates are round to within 1e-12 m, not always bit-exact. Only native `.CYC` files are here; exports of other drawings are one folder up.

"Line" below is (0,0)-(6,0), pen 1 (black), solid, layer 0.

| File | Contents | Compare with |
|---|---|---|
| LINE.CYC | The line | |
| PEN2.CYC, PEN3.CYC, PEN4.CYC | The line in pen 2 (yellow), 3 (red), 4 (blue) | LINE |
| LTYPE2.CYC, LTYPE3.CYC, LTYPE4.CYC | The line in the 2nd, 3rd, 4th line type button | LINE |
| LAYER1.CYC | The line on layer 1 (active layer 1) | LINE |
| SCALE50.CYC | The line at project scale 1:50. Its settings also keep the text size 5 mm and hatch preset left from earlier in the session | LINE |
| CIRC4.CYC, CIRC5.CYC | Circle at (0,0), radius 4 / 5 | each other |
| ARC1.CYC | Arc centre (0,0), radius 4, from (4,0) anticlockwise to (0,4) | CIRC4 |
| ARC2.CYC | Same, from (0,4) to (-4,0) | ARC1 |
| ARC3.CYC | Same, from (4,0) to (-4,0) (half circle) | ARC1 |
| ELL1.CYC | Ellipse by Frame, corners (-6,-3), (6,3) | |
| ELL2.CYC | Ellipse by Frame, corners (-3,-6), (3,6) | ELL1 |
| TEXT1.CYC | `TEST` at (0,0), 0 degrees, 2 mm | |
| TEXT90.CYC | Same, 90 degrees | TEXT1 |
| TEXT5.CYC | Same, 0 degrees, 5 mm | TEXT1 |
| HATCH1.CYC | Rectangle (0,0)-(8,4), preset "shadow": 45 degrees, spacing 0.05 | |
| HATCH30.CYC | Same rectangle, angle typed as 30 | HATCHSP (also differs from HATCH1 in byte +12) |
| HATCHSP.CYC | Same rectangle, angle typed as 45, spacing 0.5 | HATCH30 |
| WALL8.CYC, WALL12.CYC | Wall tool (diagonal corners), (0,0)-(8,1) / (0,0)-(12,1), default height 2.5, material Wall | each other |
| DIM8.CYC | Horizontal chain at Y -4, points (0,0), (8,0): one segment, 8.00 | |
| DIM3P.CYC | Same with a middle point (4,0): 4.00 + 4.00 | DIM8 |
| DIM90.CYC | Vertical chain at X -4, points (0,0), (0,4) | |

## Second round: 3D tools, openings, spline, guide line

Same program and set-up, each file opened again after a restart with its name in the title bar (`pictures/NAME.CYC.png`, plan view fitted to the drawing). "Footprint" is the triangle clicked as (0,0), (6,0), (6,4), closed on (0,0). "Wall" is the Wall (diagonal corners) tool from (0,0) to (8,1), default height and material. Materials of the 3D objects are `Default`.

| File | Contents | Compare with |
|---|---|---|
| 3DLINE1.CYC, 3DLINE2.CYC | 3D-Line (0,0) to (6,0), Base 1, Height 3 / 5: ends at Z 1 and 4 / 1 and 6 | each other |
| POLYG1.CYC, POLYG2.CYC | Polygon on the footprint, Base 1 / 2 | each other |
| PRISM1.CYC, PRISM2.CYC | Prism on the footprint, Base 1, Height 3 / 5 | each other |
| TUBE1.CYC, TUBE2.CYC | Tube, centre (0,0), radius 4, Base 1, Height 3 / 5, 8 segments | each other |
| SPLINE1.CYC | Spline: start (0,0), end (12,0), 1st point (12,0), 2nd point (2,4) | |
| ELL3.CYC | Two records of the Ellipse (centre, corner) tool: one with zero radii at (0,0), one with centre (4,4), radii 6 and 2 | |
| GUIDE1.CYC | Line (0,0)-(6,0) drawn with +GL on | ../fine/LINE.CYC |
| DOOR1.CYC | Wall with door `standard`, 1.01 wide from X 2, outer side below, leaf above; base 0, height 2.01 | WALL8, WIN1 |
| WIN1.CYC | Wall with window `Standard BR`, 1.01 wide from X 2, outer side below; base 1, height 1.26 | WALL8, DOOR1 |
| OPEN2.CYC | DOOR1's door and a second opening, a window like WIN1's from X 5.505 (the click at 5 snapped to the middle of that wall edge) | DOOR1 |

### DXF (2D export, All selected; not loaded back)

| File | Entities |
|---|---|
| DOOR1.DXF | 9 LINE, 1 ARC |
| WIN1.DXF | 15 LINE |
| OPEN2.DXF | 20 LINE, 1 ARC |
| SPLINE1.DXF | 42 LINE |
| ELL3.DXF | 1 ARC, 66 LINE |

## Still without a drawing

Wall by Axis/Side/Angle; the plain Opening tool; room options; rotated ellipse; groups; hatch with a second line family, dots or holes; text alignment and fonts; other numeric formats. No EPS, HP-GL, LWOB, RPL, 3D DXF, symbol, part or preference exports of these drawings.
