# Clay pit survey and terrain in QuikGrid 5.4

The film uses a fictional clay pit in a local coordinate system, in feet. There are 99 measured-point records, with nine points on each of eleven east–west traverses. The site spans 0–160 feet east and 0–100 feet north. Point 50 is X 80, Y 50, Z 104.00. The grid has 33 × 21 nodes at five-foot spacing, with all 693 elevations defined from 98.63 to 130.69 feet.

At or below 103 feet the interpolated grid has two separate groups of nodes by four-neighbor adjacency. At or below 105 feet it has one. The contours bracket the joining level. The 104-foot value is the survey reading at the low crossing.

| File | Contents | Opened again |
| --- | --- | --- |
| pit.xyz | The 99 original XYZ input readings. | QuikGrid survey view, decoded source |
| pit-points.xyz | QuikGrid's **Save data points** export. All 99 triples match the supplied survey at its two-decimal precision. | Decoded points |
| pit.qg | Native grid saved on camera. Its axes and heights match the rehearsal grid byte for byte. | Fresh QuikGrid session, restored levels |
| levels.qcf | The command file used in the film to display only the blue 103-foot and brown 105-foot contours on the loaded grid. | Comparison map |
| pit-nodes.xyz | The 693 interpolated XYZ triples in X-major order. | Decoded nodes |
| levels.dxf | 162 lines and 9 labels in `CONTOUR103`, plus 190 lines and 12 labels in `CONTOUR105`. The DXF leaves gaps for labels. The preview uses color to distinguish the two layers. | Decoded contour geometry |
| pit.grd | Surfer ASCII DSAA grid. The axes and heights agree with the native grid to export precision. | Decoded DSAA grid |
| pit.ers + pit | ER Mapper LOCAL/EN header and 2,772-byte single-band float raster. This export wrote the exact minimum node as zero. The other 692 elevations match the native grid to export precision. | QuikGrid ER Mapper import, decoded raster with the changed cell marked |
| pit.3df | 1,280 DXF 3DFACE triangles with the original elevations. | Decoded faces |
| pit.wrl | VRML 1.0 with 1,280 colored triangles. Its Z heights are relative to the minimum. | Decoded VRML mesh |

Use **File → Input a grid** to open `pit.qg`, then **File → Process command file** to run `levels.qcf` once. Keep the ER Mapper raster beside its header under the same basename. The saddle reading and 3D working view are additional QuikGrid captures from the tutorial.
