# Finer FastCAD 32 5.16 drawings

These fixtures were drawn and saved in Evolution Computing's 1998 FastCAD 32 demo for Windows. Coordinates are in inches and angles are degrees counterclockwise from the positive X axis unless stated otherwise. The default drawing colour is green (1), the layer is STANDARD, and line style and fill are Solid and Hollow respectively. The starting sheet was made by clearing our own drawing of one line. The saved fixtures contain no vendor sample geometry.

Every CAD file has a picture of its reopened drawing in `screen/`. For exports with a shared basename the picture adds the extension, as in `exp_r14-dwg.png`. The bitmap dependency and EMF have pictures rendered from the saved files. The print assembly and grid drawings also have close-ups of their reopened layout and settings dialogs.

## Arrowheads and dimensions

| File or series | Contents |
|---|---|
| `ar00.fcw` through `ar10.fcw` | One `LINEDA` from (2,2) to (8,3), with arrows at both ends. The numbered files select the eleven choices in Specs → Arrowhead Style, in list order. All use length 0.18 and height 0.08. |
| `arlen.fcw` | Style 0 with length 0.36. The dialog also scales the height to 0.16. |
| `arheight.fcw` | Style 0 with height 0.16 and length still 0.18. |
| `arlonly.fcw` | Style 0 with length 0.36 and height set back to 0.08. |
| `dim_00.fcw` through `dim_10.fcw` | A line (2,2) to (8,2) and a horizontal dimension between its ends, placed at Y ≈ 4.0095. Each file selects one of the eleven arrow types in the dimension's Edit dialog. The readout is 6.000. |
| `ord_x.fcw`, `ord_y.fcw` | A box from (2,2) to (7,5). `DIMO` measures from (2,2) to (7,5) and (6,4). The zero label is clicked below the origin in X and to its right in Y. The measurements are 5 and 4 in X and 3 and 2 in Y. |
| `ord_xtop.fcw`, `ord_yleft.fcw` | The same constructions with the label moved above or to the left of the origin, respectively. The stored ordinates are then −5 and −4 or −3 and −2. The displayed numbers remain positive. |

The dimension arrow index is a u16 at +26 in the kind-20 object. The line and placement are identical across the dimension series. For plain arrows, settings table 0 stores the style at offset 94 as a little-endian u16, length at 96 as f32 and height at 100 as f32. Offsets start at the length field of the containing record. The arrow styles share the same kind-2 line with object flags `03`. Style 10 draws the same shaft without a visible head.

Kind 23 stores a u16 count at +96, the plotted zero label point as two f32 values at +98 and the distance from the measured origin to the label line at +106. Pairs of f32 values from +110 store the signed ordinate and the perpendicular distance to the label line for each point. In `ord_x`, the label is at (2,1.00746) and the first pair is (5,3.99254). In `ord_y`, the label is at (8.00204,2) and the first pair is (3,1.00204). The flags at +28 are `3000` (X, labels below), `1000` (X, labels above), `0000` (Y, labels right), and `2000` (Y, labels left), in hex.

## Fills

| File or series | Contents |
|---|---|
| `pict_exp.fcw`, `pict_til.fcw` | Closed polygon through (1,1), (7,2), (6,5), (2,4) with the outlined bitmap fill **Tile probe**. The final dialog click was Expand to fill extents or Tile to fill extents, respectively. |
| `TILE24.BMP` | Original 24 × 16 indexed bitmap used by both fills. Black ground with a yellow upright, a shorter cyan horizontal bar and a red mark at lower right. The drawings store just the filename `TILE24.BMP`. Reopening was tested with the bitmap beside the drawings and in FastCAD's program directory. |
| `h133.fcw`, `h134.fcw`, `h1345.fcw`, `h1349.fcw`, `h135.fcw` | The outlined polygon (1.3,2), (4.1,1.2), (6.5,3.1), (3,4.8), using a one-set solid-line hatch **Corner test**, with spacing 1, no X or Y offset and angles 133°, 134°, 134.5°, 134.9° and 135°. |
| `h134_x.fcw`, `h134_y.fcw` | The 134° drawing with only X or Y offset set to +0.25, respectively. |

The two bitmap fills both tile when reopened. The two radio controls appeared unselected in this build. The fill record stores type 2, a u16 of 1 at its data start and the NUL-terminated BMP path. The two files have identical fill records. Only padding at offset 37 in the polygon differs. These fixtures establish what this build writes for the two UI attempts. They leave the encoding of a working Expand mode unresolved.

The hatch phase measured from the reopened screens puts a line through the bounding box's upper-left corner at 133°, 134°, 134.5° and 134.9°. At 135° it goes through the lower-right corner. The error at each reported corner was under one pixel at about 98 pixels per drawing unit. A +0.25 offset in X or Y at 134° moves the pattern by 17.6 or 17.3 pixels perpendicular to the lines, in the same direction for both probes.

## Drawing tables and text

| File or series | Contents |
|---|---|
| `tables.fcw` | One line from (2,2) to (8,2), with the default tables. |
| `lyr_def.fcw`, `lyr_sel.fcw` | The same line with a new empty GUIDE layer, still on STANDARD. The active layer is STANDARD or GUIDE, respectively. |
| `lyr_two.fcw`, `lyr_hide.fcw`, `lyr_freeze.fcw` | The same line plus a GUIDE line from (2,4) to (8,4). Current layer is STANDARD. GUIDE is normal, hidden or frozen. Its line remains visible when frozen and disappears when hidden. |
| `grid_x.fcw`, `grid_xy.fcw` | The line from `tables` and an edited Standard Rectangular grid at (0,0) with four snap divisions. X spacing is 0.5 in both. Y spacing is 1 or 1.25. |
| `lst_def.fcw`, `lst_use.fcw` | The line from `tables` plus a style **Equal dash** with length 0.75 in paper units, equal 0.5 dash and gap fractions, drawn section first and fit to ends. In `lst_use`, a second line from (2,4) to (8,4) uses the style. |
| `dst_def.fcw` | The line from `tables` with a second named dimension style, **Probe**, which copies Standard with the decimal places set to 2. |
| `view_def.fcw` | The line from `tables` and a second view set, **Reference**, made without changing the zoom. |
| `fontbase.fcw`, `fontcou.fcw` | Text **Ink** at (2,3), height 0.35, in Arial or Courier New. |
| `just09.fcw` | At each anchor, a point and text `J0` to `J8` of height 0.25 showing justification codes 0–8. Anchor X values are 2.5, 5, 7.5, and row Y values are 5.5, 3.9, 2.3, in reading order. |

| Record | Observed header fields |
|---|---|
| Table 0 | The active layer changes at +20 as u16, from 1 to 256. |
| Table 2 | +8 repeats the outer record length as u16 in these files. +14 is the u16 count, from one to two in `view_def`. +16 is 0 with one set and 1 with the second set selected. |
| Table 3 | +14 changes from 256 to 257 upon adding GUIDE with ID 256, consistent with the next layer ID. +8 changes from zero to the record length when that layer is added. GUIDE's own flag byte is 1 hidden and 2 frozen. |
| Table 4 | The grid record appears after editing the grid definition. +8 matches the u32 outer length, +14 is 2 entries, and +22 contains the first entry offset, 26. The two 80-byte entries describe the default rectangular and circular grids. In the rectangular entry, +52 and +56 are f32 X and Y spacings, +64 is the snap division count and +68 and +72 store the X and Y spacing divided by that count. |
| Table 6 | +14 goes from 257 to 258 after adding line style 257. +16 goes from one entry to two. The u32 at +8 changes to 274 while the outer length is 278. |
| Table 7 | +14 changes from 256 to 257 with the addition of fill 256. The u32 at +8 stays 93 even as the outer length moves from 67 to 110, so it cannot be used as the saved length here. |
| Table 16 | Appending **Probe** adds a second 104-byte entry to the 14-byte header. Within each entry, decimal places are at +38 and the name starts at +72. |
| Table 17 | +8 matches outer length as u32, and +12 is the u16 font count (1 or 2). Text uses font index 0 for Arial and 1 for Courier New in this pair. |

## Geometry and editing

| File or series | Contents |
|---|---|
| `dbl025.fcw`, `dbl050.fcw` | `DBLN` along (2,2), (7,2), (7,5), with separation 0.25 or 0.50. Each saves four kind-2 lines with the bend mitered. |
| `reg5.fcw`, `reg6.fcw` | `RPOLY` pentagon or hexagon with centre (4,3) and first corner (6,3). These are closed straight paths. |
| `wedge090.fcw`, `wedge135.fcw` | Solid `ARCW` with centre (4,3), radius 2 and start angle 0°. The sector ends at 90° or 135°. Each is a kind-17 multipoly holding a kind-7 arc and a three-point path from the arc start through the centre to the arc end. |
| `nodebase.fcw`, `node_add.fcw`, `node_del.fcw` | Open straight path (2,2), (5,4), (8,2). `INSNODE` adds (3.5,4.5) on the first segment. `DELNODE` instead deletes (5,4). |
| `bezpair.fcw` | Two touching `BEZ` pieces. From (2,2) via controls (2,4), (3,4) to (5,4), then via (7,4), (8,4) to (8,2). They save as separate kind-3/type-3 paths with four nodes each. FastCAD help also specifies four nodes per Bézier. |

## Print assembly

`paper1.fcw` and `paper2.fcw` have the same drawing geometry as `export.fcw` and a portrait Letter print assembly named **Sheet**. The first view has extents left 20.130, bottom 117.130, right 181.196, top 230.913 in paper mm. It shows everything in `export.fcw`, fitted and framed. `paper2` adds a second view at left 22.817, bottom 15.394, right 165.761, top 105.082. This one shows the active window, fitted, with framing and Print all black selected. Keep `export.fcw` beside the pair. The relative reference in both views is `$EXPORT.FCW`.

The assembly is a kind-128 record beginning with a 129-byte header, then 362 bytes per view. The pair is 491 and 853 bytes respectively. The name **Sheet** starts at +26 and the u16 view count is at +127. A view starts with its u32 record length, followed by four f32 coordinates in left, bottom, right, top order. In these two views, +20 selects all contents (0) or the active window (2), and +36 changes from 1 (frame) to 3 (frame and print all black). The source name starts at +70 within each view. The layout pictures came from Assembly → Edit, with Show Contents enabled, using a local virtual printer named CADProof. The printer provides the paper geometry for the reopened layout.

## Save and export formats

`export.fcw` has a line (1,1) to (8,2), a circle centred at (3,4) of radius 1.25, a tilted ellipse centred at (6,5) with major-axis endpoint (8,5.5) and axis ratio 0.3764706, a hollow triangle (6,2.5), (8,3), (7,3.8), and Arial text **Export probe** at (1,6) of height 0.35. `export.fct` and `export.fsc` are FastCAD's template and symbol catalog saves of this same drawing and match the FCW byte for byte. `export.emf` is the Windows Enhanced Metafile exported from it.

| Files (DXF and DWG) | FastCAD version choice | On-disk version | Ellipse |
|---|---|---|---|
| `exp_r25` | 2.5 | `AC1002` | Omitted |
| `exp_r26` | 2.6 | `AC1003` | Omitted |
| `exp_r09` | Release 9 | `AC1004` | Omitted |
| `exp_r10` | Release 10 | `AC1006` | Omitted |
| `exp_r12` | Release 11, 12 or LT | `AC1009` | Omitted |
| `exp_r13` | Release 13 | `AC1012` | Preserved |
| `exp_r14` | Release 14 | `AC1014` | Preserved |

Exports were made from the same native drawing in every version. In DXF the triangle is one closed `POLYLINE` with three vertices, the text a single `TEXT`, and the line and circle are retained. `catalog.fcw` and `catalog.fsc` save the same small symbol catalog. Only the cached extents in settings table 0 differ. **FIN** contains an open path through (0,0), (0,1.5), (1,1), (0.3,0.6) and a circle of radius 0.2 centred at (0.35,0.25), with the handle at (0,0). There is one placement at (4,3), unrotated and at unit scale.

The release-14 `dim_expl.dxf` and `dim_expl.dwg` export `dim_00.fcw` with **Explode dimensions** checked. `dim_keep.dxf` and `dim_keep.dwg` clear just that setting. In the exploded DXF there are five `LINE` entities including the original line, two `SOLID` arrowheads and one `TEXT`. The other DXF has one `LINE` and one `DIMENSION`.

The BMP filter and `SAVEASM` both returned without creating an export. The included BMP is the dependency for the fill probes. FastCAD 5.16's Save As list has no EC or FCD writer, and no compression setting was exposed for FCW.
