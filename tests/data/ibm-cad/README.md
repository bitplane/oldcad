# IBM CAD/3SX test drawings

These are original drawings made in IBM CAD/3SX 3.0.1 for DOS. Coordinates are in inches. The DWG files are native IBM CAD version 3.0. Select a drawing name in the table to see it reopened in the editor from a fresh working database.

| Drawing | Contents |
| --- | --- |
| EMPTY.DWG | Blank drawing with the initial view and layer. |
| LINEA.DWG | White line from (1.25, 0.75) to (3.25, 2.25). |
| LINEB.DWG | Same line with the final X changed to 3.75. |
| RED.DWG | Same geometry as LINEA, in red. |
| GREEN.DWG | Same geometry as LINEA, in green. |
| DASH.DWG | Same geometry as LINEA, using short dashes. |
| BOX.DWG | Closed rectangular path from (0.75, 0.5) to (3.25, 2). |
| CIRCLE.DWG | Center (2.25, 2), radius 0.625. |
| CIRC2.DWG | Same center, radius 0.875. |
| POINT.DWG | Point at (1.375, 2.125). |
| WORD.DWG | Text SLOT at (1.125, 1.75). |
| VIEWS.DWG | LINEA in VIEW 1. A line from (1, 2.5) to (3, 1.5) in SIDE. |
| HATCH.DWG | BOX boundary and crosshatch at 45 degrees with 0.25 spacing. |
| POLY.DWG | Five-sided polygon, center (2.25, 2), radius to flats 0.75, with the defining point to the right. |
| PLATE.DWG | Outline from (0.75, 0.5) to (4.75, 3). Holes at (1.375, 1.125) and (3.875, 2.375), with radii 0.25 and 0.375. Witness line from (2.375, 2.875) to (4.125, 2.875). |
| BASEBOX.DWG | Rectangle from (1, 1) to (4, 3). Baseline for the solid fill, offset, double box, corner edits and linear dimension. |
| FILL.DWG | BASEBOX with the default solid magenta fill. |
| OFFSET.DWG | BASEBOX plus a separate 0.25 outward offset, from (0.75, 0.75) to (4.25, 3.25). |
| DBOX.DWG | Nested boxes with the same two outlines as OFFSET, made as one shape with Box → Double and spacing 0.25. |
| ROUNDED.DWG | BASEBOX with a 0.25 radius fillet at its lower-left corner. |
| BEVELED.DWG | BASEBOX with a 45-degree chamfer at the lower-left corner, from (1.25, 1) to (1, 1.25). |
| UNION.DWG | Union of BASEBOX and an overlapping rectangle from (3, 2) to (5, 4). One closed stepped outline. |
| LINEDIM.DWG | BASEBOX with an associated horizontal dimension of 3.000 between its two lower corners. The dimension line is below the box at about Y = 0.701. |
| RADDIM.DWG | Circle centered at (2.5, 2.5) with radius 0.75, and an associated outside radius dimension labeled R0.750. The arrow touches the upper-right quadrant. |
| BASELINE.DWG | White line from (1, 1) to (4, 2). Baseline for the width, name, move, point and hierarchy fixtures. |
| WIDTH.DWG | BASELINE with line width 0.04. |
| NAMED.DWG | BASELINE named BASE through Draw → Name. |
| MOVED.DWG | BASELINE moved by (1, 0.75), ending at (5, 2.75). |
| MULTIPT.DWG | BASELINE with five equally spaced points, including the two endpoints. Interior points at (1.75, 1.25), (2.5, 1.5) and (3.25, 1.75). |
| PATTERN.DWG | BASELINE and a point at (2.5, 2.25) in separate patterns of VIEW 1. Both are on LAYER 1. |
| LAYER.DWG | BASELINE on LAYER 1 and a rectangle from (2, 2) to (4, 3) on LAYER 2. Both are in VIEW 1. |
| ARC90.DWG | Circular arc from 0 to 90 degrees, center (2.5, 2.5), radius 0.75. |
| CROSS.DWG | Circle at (2.5, 2.5) with radius 0.75 and a center mark made using the stock Center-Axis settings. |
| ELLIPSE.DWG | Full ellipse centered at (2.5, 2.5), horizontal semi-axis 1.25 and vertical semi-axis 0.625. |
| ELLIPARC.DWG | Left half of ELLIPSE made with Partial Ellipse, with angles 0 and 180 measured from its vertical defining axis. |
| SPLINE.DWG | Interpolating spline through (1, 1), (2, 2.5), (3, 1.5) and (4, 2.25). |
| LEADER.DWG | Unassociated leader with arrow at (1, 1), bend at (2, 1.75), line end at (3.5, 1.75) and label EDGE. |
| TEXTFMT.DWG | The WORD inscription with height 0.35 and rotation 30 degrees. It uses the default DRAFTING font. |
| SYMBOL.DWG | Source line from (1, 1) to (3, 2), stored in PARTS.SYM as RAMP. Second instance inserted at (4, 1.5), rotated 90 degrees at unit scale. |
| SYMRAW.DWG | The same drawing from Save Drawing, the ordinary native save. SYMBOL uses Compress+Save. |
| IMAGE.DWG | Placed PROFILE.TIF with lower-left corner (1, 1) and width 5, fitted to its original aspect ratio. Put PROFILE.TIF in the configured images directory when opening it. |
| IMPTEXT.DWG | The label SLOT read from LABEL.TXT, placed at (1.125, 1.75). Compare with the manually entered WORD. |

## Other outputs

| File | Contents and verification |
| --- | --- |
| PARTS.SYM | User-made symbol library with one symbol, RAMP. Its only geometry is the source line in SYMBOL, referenced to (1, 1). The picture shows the library's RAMP entry in the DOS editor. |
| PROFILE.TIF | Uncompressed 527 × 426 palette TIFF written by Save Raster Image from SYMBOL at magnification 1.0. It shows just the drawing area with two line strokes. The TIFF also reopens through Draw → Image as shown in IMAGE. |
| LABEL.TXT | Text File export of the four ASCII letters SLOT followed by DOS CRLF. The picture shows the resulting drawing from importing this file. |
| PLT previews | Corresponding PLT files are direct HP-GL output at reference scale, with setup and teardown commands and approximately 1,016 device units per inch. Each preview is a rendering of its actual output file in HP2xx. Black pens are used for legibility. EMPTY and POINT contain no marks under the factory plot settings. MULTIPT and PATTERN plot their lines while omitting standalone points. |

Native files retain factory IBM CAD identification and settings. The symbol fixtures can refer to the example library under the stock DOS symbol directory, and the ordinary-save fixture retains the preceding DOS drawing filename. The placed image references its TIFF by filename. These are application paths and fixture names. The files contain no workshop account or host path.
