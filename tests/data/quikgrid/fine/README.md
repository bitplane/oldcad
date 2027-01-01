# QuikGrid 5.4: one of each

Small surfaces made in John Coulthard's QuikGrid 5.4 (the English `quikgrid.exe` of the 2009 freeware release), run in Wine 11. Each was built from points that we typed, through a command file (`inputs/NAME.qcf` and `inputs/NAME.xyz`), with menus for the outputs that have no command. A fresh process then opened every `.qg` again.

**Common to all unless the table says otherwise.** "base" is 5 x 4 nodes, X 0, 10, 20, 30, 40 and Y 0, 10, 20, 30, height z = 10*ix + iy at node (ix, iy), counted from 0. The points sit exactly on the nodes, so the heights are exact. Distance cutoff 900 and edge sensitivity 5; 12 and 5 for drawings with missing nodes. Bold contours every 10 with one thin line between, label precision 3. Vertical scale factor 0. Coloured grid with contours, seen from above. Default output options: `-99999` for undefined, DXF as LINEs with high precision, triangulated VRML.

**Formats.** For each NAME: `NAME.qg` (native), `NAME.xyz` (grid triplets), `NAME.ers` with its raster `NAME` (no extension), `NAME.grd` (Surfer DSAA), `NAME.dxf` (contours, and whatever else is displayed), `NAME.3df` (DXF 3DFACE) and `NAME.wrl` (VRML 1.0).

**Pictures.** `pictures/NAME.png` is the `.qg` opened again. A `.qg` holds only axes, heights, undefined nodes, the offset and the latitude/longitude flag, so on reopening, colours, contour settings, outlines and titles are gone and many of these look alike. `pictures/NAME-made.png` is the screen in the session that made it, and shows the setting that the drawing is about.

| Drawing | Contents | Pair of | Pictures | Opened again |
| --- | --- | --- | --- | --- |
| min-3x3 | Smallest grid the program will generate: 3 x 3 nodes, X 0,5,10, Y 0,5,10, z = 10*ix + iy (0..22). QuikGrid drew only the axes for it, as made, reopened and in 3D, although the files hold all 9 heights and contours. |  | reopened, made | yes |
| min-4x4 | 4 x 4 nodes, X 0,5,10,15, Y 0,5,10,15, z = 10*ix + iy (0..33). | min-3x3 | reopened, made | yes |
| base | Base: 5 x 4 nodes, X 0..40 step 10, Y 0..30 step 10, z = 10*ix + iy (0..43). Also `base-points.xyz`, written by **Save data points to a file**. |  | reopened, made | yes |
| z-one-changed | As base, but node ix=2 iy=1 (X 20, Y 10) is 99 not 21. | base | reopened, made | yes |
| z-negative | z = base - 25 (-25..18), so the file needs a Z offset. QG offset 25. VRML heights are shifted to start at 0. ERS holds 0 at node (0,0), not -25. | base | reopened, made | yes |
| z-all-negative | z = base - 100 (-100..-57), every height below zero. QG offset 100. ERS holds 0 at node (0,0), not -100. | base | reopened, made | yes |
| z-decimals | z = base + 0.125, except node ix=4 iy=3 = 1234.56789. QG offset -0.125 (negative). ERS holds 0 at node (0,0), not 0.125. Contour interval 100. | base | reopened, made | yes |
| z-large | z = base * 100000 (0..4300000). Contour interval 1000000. | base | reopened, made | yes |
| z-tiny | z = base / 100000 (0..0.00043). Contour interval 0.0001. | base | reopened, made | yes |
| z-flat | All 20 heights are 7 (no contour can be drawn). Set up with no grid and contours off. QG offset -7, every stored value 0. **3D Face and VRML export crash the program**: `z-flat.3df` is the truncated 75 bytes it left, and there is no `.wrl`. ERS and XYZ were saved after reopening the `.qg`. The ERS raster is all 0, not 7. | base | reopened | yes |
| xy-negative | Heights as base, X -40..0 step 10, Y -30..0 step 10. | base | reopened, made | yes |
| xy-utm | Heights as base, X 500000..500400 step 100, Y 5000000..5000300 step 100. | base | reopened, made | yes |
| xy-decimals | Heights as base, X 0..0.4 step 0.1, Y 0..0.03 step 0.01. | base | reopened, made | yes |
| axes-uneven | Uneven axes X 0,1,3,7,15 and Y 0,10,15,30, z = 10*ix+iy. Typed by us as a .qg, loaded and saved again by the program. GRD keeps only the X and Y extents, and ERS takes the first spacing as the cell size, so both place the nodes wrongly. XYZ and QG are right. | base | reopened, made | yes |
| hole-one | Base without the point at ix=2 iy=1; distance cutoff 12, so that node is undefined. XYZ was written with **Output undefined grid z values** ticked (-99999). | base | reopened, made | yes |
| hole-corner | Base without the point at ix=4 iy=3; that node is undefined. | hole-one | reopened, made | yes |
| hole-column | Base without the whole column ix=2 (X 20): two separate patches. | base | reopened, made | yes |
| hole-checker | Points only where ix+iy is even: 10 defined nodes and no complete cell. No contour and no complete cell: DXF and 3DF have no entities, VRML has the axes only, and the screen shows only axes. | hole-column | reopened, made | yes |
| lonlat-numeric | Heights as base, X -73.5..-73.1 step 0.1, Y 45.0..45.3 step 0.1, not flagged as latitude/longitude. | base | reopened, made | yes |
| latlon-west | As lonlat-numeric, with "View as LatLon on". The `.qg` differs from its pair by `LatLonData`. The XYZ is written as `N450 W7330 z` (see below). | lonlat-numeric | reopened, made | yes |
| latlon-southeast | Longitude 151.0..151.4, latitude -34.2..-33.9, flagged as latitude/longitude. XYZ tokens like `S346 E1510`; -34.0 is written `S3360`. | latlon-west | reopened, made | yes |
| contour-interval | Base with contours every 5 and no thin lines (base: bold every 10, one thin between). | base | reopened, made | yes |
| contour-custom | Base with two individual contours: 17 bold "seventeen" red, 33 thin blue. Custom levels replace the interval contours. DXF label text keeps its quotes: `"seventeen"`. No colour in the DXF. | base | reopened, made | yes |
| contour-nolabels | Base with contour labels switched off. | base | reopened, made | yes |
| view-gridlines | Base shown with the transparent grid instead of the coloured one, so the DXF also gets grid lines. DXF gets layer `GRID`, 31 LINEs. VRML is grey, not coloured. | base | reopened, made | yes |
| view-no-contours | As view-gridlines with contours off: DXF holds grid lines only. DXF has only the 31 `GRID` LINEs. | view-gridlines | reopened, made | yes |
| outline-2d | Base with an outline loaded: stroke (5,5)-(35,5)-(35,25), then stroke (10,15)-(20,22), no Z given. DXF layer `OUTLINE`. | base | reopened, made | yes |
| outline-3d | As outline-2d with Z 50,60,70 / -5,0.5 and titles "corner" and "Peg" on two vertices. Vertex titles appear on screen only, in no export. | outline-2d | reopened, made | yes |
| scale-60 | Base with vertical scale factor 60 (% of X range) in place of 0. VRML heights are scaled (43 becomes 24). The `.3df` came out unscaled, the same as base. | base | reopened, made | yes |
| colour-mono | Base with the monochrome colour map. Only the VRML materials differ from base. | base | reopened, made | yes |
| colour-reverse | Base with the colour map reversed. Only the VRML materials differ from base. | base | reopened, made | yes |
| colour-layer | Heights of base, coloured by a second grid (z = 10*iy + ix) on the colour layer. Loaded the colour grid, **Function Copy Grid Colour**, then the base points. Only VRML keeps the colours. | base | reopened, made | yes |
| points-shown | Base with "with data points" on: DXF gets the 20 source points. DXF has 20 `POINT`s on layer `SCATDATA`. | base | reopened, made | yes |
| dxf-polyline | Base with "Use polylines for DXF output". `POLYLINE`/`VERTEX`/`SEQEND` and 12 contour `TEXT`s. Bold contours carry groups 39, 40, 41. | base | reopened, made | yes |
| dxf-polyline-nolabel | Polyline DXF with "Never label DXF contour polylines": no gaps, no text. | dxf-polyline | reopened, made | yes |
| vrml-quads | Base with "Triangulate VRML output" unticked. 12 four-sided faces instead of 24 triangles. | base | reopened, made | yes |
| xyz-tab-null | hole-one with "Use tab for xyz output", undefined nodes written, undefined value -1. | hole-one | reopened, made | yes |
| many-nodes | 320 scattered points (hills, formula in the README) on a 41 x 31 grid, X 0..400, Y 0..300 step 10: 1271 nodes. 1001 of 1271 nodes are defined. Point k = 1..320: x = frac(k*0.6180339887)*400 and y = frac(k*0.4142135624)*300, both to 2 places, z = 100 + 60 sin(x/70) cos(y/55) to 3 places. Also `many-nodes-points.xyz`. |  | reopened, made | yes |
| everything | Heights base-25, node (2,1) undefined, outline with Z and titles, custom contour 0, title "Test surface: all kinds", reversed colours, data points shown, polyline DXF, scale factor 60. Only the custom contour 0 is drawn (label `"zero"`). DXF has 19 `POINT`s, polylines and `OUTLINE`. The title is in no file. ERS holds 0 at node (0,0), not -25. |  | reopened, made | yes |

## What the set shows

- **ER Mapper loses the lowest height.** A node stored as 0 in the `.qg` (a height equal to the lowest input height) is written as 0.0 in the raster instead of that height: `z-negative`, `z-all-negative`, `z-decimals`, `z-flat`, `everything`. Where the lowest height is 0 it makes no difference.
- **Latitude/longitude XYZ is not padded.** Minutes below 10 and longitude degrees below 100 lose their zeros (`N456` is 45 degrees 6 minutes), so the text is ambiguous. QuikGrid's own Lat/Lon import stopped at `W7330` in `latlon-west.xyz`, while the padded `N4506.00 W07330.00` loads.
- GRD and ERS assume evenly spaced axes (`axes-uneven`).
- A flat surface crashes the 3D Face and VRML exports (seen in Wine).

## Not here

- QuikGrid 3.1: its first set is in ../3.1. Its native format is the same text layout.
- Polylines, text, symbols, layers and the like: the program only makes surfaces. Contours, grid lines, points and the outline are all it draws.
- A 2 x 2 grid: the command file needs at least 3 lines on each axis.
- Speed and direction layers, Surfer binary, DEM (import only), Submetrix and survey imports (they are inputs), pictures by clipboard or printer, six-digit DXF, unscaled-switch 3DFACE/VRML.
- `inputs/irr.qg` was typed by us; `axes-uneven.qg` is the program's own save of it.

Reader and format notes. The reader reads every file here except the truncated `z-flat.3df`.
