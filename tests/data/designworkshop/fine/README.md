# More test drawings from DesignWorkshop Lite 1.8 (Windows, by Artifice)

Drawn from scratch in the program. Positions are **east, south, up** (y grows to the south). Feet unless said otherwise.

"The block" is one block 10 x 6 x 8 at 0,0,0 in the phase Sketch 1, with no name and no material. It's pale
(65535 64000 56000) in `base` and `name`, and **pure red** (65535 0 0) in the rest. So compare `colour` and `name` with
`base`, and the other blocks with `colour`. Line 2 of each file is its own path, `C:\dw\NAME.dw`.

Every `NAME.dw` has `screen/NAME.png`: it opened again after the program was restarted. A reopened window fills only
the upper left of the screen. That's the program.

| File (`.dw`) | What's in it | Other files |
|---|---|---|
| `base` | the block, pale | `-3d.dxf`, `-2d.dxf`, `.pict`, `.3dmf` |
| `name` | `base`, named `Café_ü_°_½` | `-3d.dxf` |
| `colour` | `base` in pure red | `-3d.dxf` |
| `phase` | `colour`, moved to the phase Roofs (15) | |
| `mat` | `colour`, with the material Brick-Norman-Brown (1) | |
| `newphase` | `colour`, plus a 23rd phase, left with its name `Untitled`. Nothing is in it | |
| `rot-s` | `colour`, turned by a typed 30 degrees in the plane facing south | `-3d.dxf`, `.pict`, `.3dmf` |
| `rot-e` | the same in the plane facing east | |
| `open-e` | `colour` with a window through it from the east face to the west: y 3 to 5, z 4 to 6 | `-3d.dxf`, `.pict`, `.3dmf` |
| `section` | `colour` with the point where the cut planes cross dragged to 5,-13,4 | |
| `views` | `section` with two saved views: `Cut` (perspective, saved with the cut switched on) and `Axo` (axonometric) | |
| `vrect` | a flat rectangle standing upright at x 0: y 0 to 6, z 0 to 4. Red | `-3d.dxf` |
| `vpull` | `vrect` pulled 10 to the east | `-3d.dxf` |
| `corner` | the block cut by an upright plane from 5,0 to 10,5: a five-sided piece and a three-sided one | `-3d.dxf` |
| `poly` | `corner`, then a sloping cut z = 1.5 + 0.5x. It went through the five-sided piece only | `-3d.dxf`, `-2d.dxf`, `.pict`, `.3dmf` |
| `trim2` | the block cut by the slope z = 1 + y, then the upper piece cut by the upright plane y = 1/7 + 4x/7. Three pieces | `-3d.dxf` |
| `circle16` | a flat circle in the square 0,0 to 10,10, with 16 sides (the usual). Red | `-3d.dxf` |
| `facet8` | the same with Circle Faceting set to 8 first | |
| `ftin` | `colour`, then the units changed to Feet & Inches | |
| `ftfr` | to Feet & Fractional Inches | |
| `inch` | to Inches | |
| `frin` | to Fractional Inches | |
| `mile` | to Miles | |
| `km` | to Kilometers | |
| `cm` | to Centimeters | `-3d.dxf` |
| `mm` | to Millimeters | |

Meters is in the earlier drawing `12-metres`. The 3D DXF files are in inches with north up, whatever the units.
