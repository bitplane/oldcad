# QuikGrid test surfaces

Every output below was written by QuikGrid from original test measurements.
The shared test has corners `(10,20,-2)`, `(30,20,0)`, `(10,35,3)`
and `(30,35,5)`, and an interior high point `(20,27.5,9)`.
XY and Z are in arbitrary units. A blank area in the gridded drawing represents
missing nodes. The raw ER Mapper payload in each pair has no filename extension.

## QuikGrid 3.1

Open the supplied input RISE.XYZ using **File → Input metric
data points**. This version used its default 10 × 10 grid with extent X 10–30 and
Y 20–35 and left four nodes undefined.

| Output | Contents | Opened again |
| --- | --- | --- |
| RISE31.QG | Native 10 × 10 grid, 96 defined heights. Minimum −2, maximum 9. | 3.1 after restart, 5.4 |
| NODES31.XYZ | 96 computed node triples in X-major order. | Decoded nodes, gridded as points in 3.1 |
| RISE31.ERS + RISE31 | RAW ER Mapper header and 400-byte raster. Southwest node is 0, with the other 95 defined values agreeing with QG to output precision. | Decoded raster |
| RISE31.DXF | 170 grid edges and 345 contour segments as 3D LINEs, on separate layers. | Decoded plan |

## QuikGrid 5.4

This version used a 5 × 5 template, X 10 to 30 in steps of 5, and Y 20
to 35 in steps of 3.75. Distance cutoff 900 and edge sensitivity 5 produced
19 defined nodes. The second cutoff file changes only the distance cutoff to
12 and has no complete cells. Top-down contours used a bold interval of 2
with one thin contour between bold ones. The vertical scale factor was 0.

The metric source consisted of the same five points with the comments
`southwest`, `southeast`, `northwest`, `northeast` and `crest`, in that order.
points.xyz is the program's saved copy of those measurements.
The optional source rim.out is an L-shaped path with nodes
`(12,22,0)`, `(27,22,1)`, `(27,31,3)`, followed by a separate stroke from
`(14,26,2)` to `(18,31,3)`. The third vertex has comment `corner`.
It was loaded for the DXF and VRML outputs. Both strokes on the display

| Output | Contents | Opened again |
| --- | --- | --- |
| rise.qg | Native 25-node array with 19 heights and six missing nodes. | 5.4 after restart, 3.1 |
| cutoff.qg | Same point input, axes and other settings. Only five exact measured nodes survive distance cutoff 12. | 5.4 after restart, decoded points |
| nodes.xyz | 19 defined grid samples in X-major order, without comments. | Gridded as points in 5.4 |
| points.xyz | Five original measurements and comments from **Save data points to a file**. | 5.4 with point marks |
| rise.ers + rise | LOCAL/EN ER Mapper header and 100-byte float raster. As in 3.1, the exact minimum node became 0. | 5.4 ER Mapper import |
| rise.grd | Surfer ASCII DSAA 5 × 5 with −99999 at six undefined nodes. | Decoded grid |
| rise.dxf | 67 contour LINEs, 11 contour TEXT labels and the outline's three LINEs. | Decoded plan |
| risepoly.dxf | Same surface and outline exported with the polyline option. 28 POLYLINEs, 103 VERTEX records and 11 TEXT labels. | Decoded plan |
| rise.3df | DXF 3DFACE, two triangles in each of nine complete cells, with original height coordinates. | Decoded mesh |
| rise.wrl | VRML 1.0 with 18 coloured triangles, three axis lines and two outline strokes. | Decoded mesh |
| risequad.wrl | Same export with Triangulate VRML output unchecked. Nine coloured quads, same axes and outline. | Decoded mesh |
| site.qg and sitegeo.qg | Identical heights and axes. Only the latter has `LatLonData` on the first line. X is −73.50 to −73.30 longitude, Y 45.20 to 45.35 latitude. The five-point LL source has the same elevations and descriptions as the metric source. | Decoded numeric grid, 5.4 geographic display |

Pictures marked “decoded” come from opening the shipped file with the
reader and plotting its data. DXF preview colours
distinguish layers. VRML preview colours come from its materials. The other
pictures are QuikGrid screens after reopening the indicated file, except the
outline picture which shows the source assembled before export. XYZ inputs
are gridded anew by QuikGrid. The direct node plot preserves the coordinates
of the exported triples.
