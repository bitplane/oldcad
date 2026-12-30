# A9CAD 2.2.1 (A9Tech Inc., 2004-2005): test drawings

Drawn by us in A9CAD 2.2.1. Each name is there as `.dwg` and `.dxf`, both AC1015 (AutoCAD 2000); the Save As dialog offers no other version. One drawing per object or setting, layer 0, colour BYLAYER unless said. Pictures: `pictures/`, each the DWG opened again after a restart. Coordinates are drawing units, typed at the command line.

| Name | Contents |
|---|---|
| line | LINE (0,0)-(4,3) |
| rectangle | Rectangle (0,0)-(4,3): stored as a closed LWPOLYLINE, 4 vertices |
| circle | CIRCLE centre (2,2) radius 1 |
| circle-red | the same, colour 1 |
| circle-red-solid | colour 1, Fill Mode Solid: CIRCLE plus a HATCH (SOLID); circle has VDEXTRAPARAM xdata |
| circle-red-hatch-cross | colour 1, Fill Mode Hatch Cross |
| circle-dashed | linetype Dashed |
| circle-lineweight | lineweight 0.30 mm |
| arc-0-90 | ARC centre (2,2) r 1.5, 0 to 90 degrees |
| arc-30-200 | the same, 30 to 200 degrees |
| ellipse | centre (2,2), axis end typed (4,2), other axis 1: major (2,0), ratio 0.5 |
| ellipse-tilted | centre (2,2), axis end (4,4), other axis 1: major (2,2), ratio 0.3536 |
| point | one POINT at (5.5519, 4.5971), placed by clicking |
| polyline | LWPOLYLINE (0,0) (2,3) (4,0), open |
| polyline-repeated-point | the same, then `c` typed (not a close command): a fourth vertex repeats (4,0), still open |
| text | TEXT "TEST TEXT", height 1, rotation 0, typed start (0,0); stored 10=(0,-0.3079), 11=(0,0), 73=1 |
| text-45-typed-level | 45 was typed at `Rotation angle:` but the text was stored and reopens level, the same as `text` |
| text-rotated-45 | TEXT "ANGLE TEXT", height 1, left/bottom at (0,0), rotated 45 degrees through the property panel (0.785398163397 radians; DXF 50=45). The stored 10 point is off the origin, 11 is (0,0). `.emf` is its Export to EMF |
| layer-two | layers 0 and `second` (colour 7, CONTINUOUS); LINE (0,0)-(4,3) on 0, LINE (0,3)-(4,0) on second; current layer 0. Base of the five below, each differing from it in one thing |
| layer-current | current layer (CLAYER) is `second` |
| layer-colour | layer second has colour 1 (red) |
| layer-linetype | layer second has linetype DASHED |
| layer-frozen | layer second frozen (70=1): its line is not shown |
| layer-locked | layer second locked (70=4) |
| fillet | LINEs (0,0)-(3,0) and (4,1)-(4,4) filleted with radius 1: two LINEs and an ARC |
| polyline-exploded | polyline (0,0) (2,3) (4,0) exploded: two LINEs |
| dim-exploded | aligned dimension (0,0)-(4,3), line through (1,3), exploded: 4 LINE, 1 TEXT, 2 INSERT (arrowheads) |
| image | IMAGE of check.bmp (64x64 checkerboard, ours, included) at (0,0), scale factor 2; the file refers to `C:\t\check.bmp` |
| dim-aligned | DIMENSION aligned, (0,0)-(4,3), line through (1,3): 5.0 |
| dim-horizontal | the same points, horizontal, through (2,5): 4.0 |
| dim-vertical | the same points, vertical, through (6,1): 3.0 |
| dim-angular | vertex (0,0), ends (4,0) and (4,3), position (3,1) |
| dim-diameter | circle (2,2) r 1 and a diameter dimension picked at (3,2) |
| dim-radial | circle (2,2) r 1 and a radius dimension picked at (3,2) |

The bell rope guide plate is the dimensioned drawing made for the A9CAD film. It has DWG, DXF, and EMF versions with reopened views.
