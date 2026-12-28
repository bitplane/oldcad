# Drafix Windows CAD 1.00 test drawings

All geometry and data here were made in the October 1989 Foresight Resources editor. The native format revision is 100 and the listed coordinates are in model inches. CAD, POR and DXF images show the files opened after leaving and restarting Windows. The SLB image shows its symbol preview after reopening the library. The CSV and SDF images show the reopened text, and the XLS image shows the cells read by LibreOffice Calc.

| File | Contents | Reopened |
|---|---|---|
| EMPTY.CAD | Blank new drawing. Default layer 1, no entities. | Image |
| ONE.CAD | Line from (2, 1.5) to (6.5, 4). The only geometric change from EMPTY. | Image |
| ARC.CAD | Upper half circle, center (4, 4.5), radius 1.5, mathematical start 0° and sweep 180°. | Image |
| ARCCIRC.CAD | ARC plus a circle at (8, 4.5), radius 1. | Image |
| RECT.CAD | Unfilled rectangle with bounds (1.5, 1) to (5.5, 2.5). | Image |
| HATCH.CAD | Same rectangle with the default diagonal hatch applied via Change Fill. | Image |
| CURVE.CAD | RECT plus a fitted open curve through (6, 3), (7.5, 4.5), (9, 3.5) and (10.5, 5.5). | Image |
| SPLINE.CAD | One open spline with controls (2.5, 3), (4, 4.5), (5.5, 3.5) and (8, 6). | Image |
| ELLIPSE.CAD | One Ellipse - Normal, stored as a closed polygon of 24 vertices with bounds (3, 3) to (9.5, 4). | Image |
| LABEL.CAD | CURVE plus Block text TEST A at (6.5, 2), height 0.3, aspect 0.5, angle zero. | Image |
| DIM.CAD | CURVE plus a horizontal dimension of 4 inches on the bottom edge of the rectangle. Its dimension line is at y = 0.5. | Image |
| LAYER.CAD | DIM with an empty current layer named DETAIL and description Detail geometry. The original layer remains active. DETAIL defaults to cyan, short dash, width 3. | Image |
| LAYERLN.CAD | LAYER plus a cyan short-dashed line at y = 1.5 from x = 6.5 to x = 9.5, on DETAIL. | Image |
| PLATE.SLB | One library symbol PLATE, made from RECT with its lower left corner as the base. Relative bounds (0, 0) to (4, 1.5). | Preview |
| PLACED.CAD | Two independent PLATE instances from the library, at (2.5, 1.5) and (8, 3.5), full scale and zero rotation. | Image |
| XFORM.CAD | PLACED plus a third PLATE at (7, 2), half size in both directions, rotated 45° counterclockwise. | Image |
| TAGGED.CAD | ONE with a Character field CODE, width 8, value A12. Attribute visibility off. | Image |
| TAGVIS.CAD | Same bytes as TAGGED except for the attribute visibility byte. A12 is shown. | Image |
| MACLINE.CAD | Line from (1.25, 2.5) to (9.75, 6), made with the DGL AddLine example in the guide. | Image |
| ONE.DXF | DXF export of ONE. A LINE with the same endpoints. | Image |
| ONE.POR | Portable text export of ONE. The editor writes the export path in its header. The supplied file shortens that line to ONE.POR. Its contents and line geometry were checked after that change. | Image |
| TAGGED.CSV | Database export from TAGGED with the CODE field descriptor and value A12. | Image |
| TAGGED.SDF | SDF export of the same selection. For this one Character field, the bytes match the CSV result. | Image |
| TAGGED.XLS | Excel BIFF2 export, with CODE in A1 and A12 in A2. | Image |

## Lift-out mud scraper

These files come from the filmed take. The yellow dashed recess measures 25 × 15 inches from (0, 0) to (25, 15). The grate fits within a 24 × 14 inch envelope with a half-inch clearance along every edge. The white rails span x = 0.5 to 24.5, at y = 0.5 to 1.5 and y = 13.5 to 14.5. Six cyan hatched bars, one inch wide by twelve inches long, start at x = 2, 6, 10, 14, 18 and 22 along y = 1.5. The inside gaps measure three inches.

| File | Contents | Reopened |
|---|---|---|
| SCRAPER.CAD | Native revision 100. Three closed rectangles, two labels, one bar definition, six symbol placements, and three live dimensions for 24.00″, 14.00″, and 3.00″. | Native drawing, opened in a fresh Windows session |
| SCRAPER.SLB | One hatched symbol named SCRAPERBAR, with its base point at the lower left and relative bounds (0, 0) to (1, 12). | Library preview |
| SCRAPER.DXF | Export from the take with the dimensions converted to graphics. The bars reopen as blue outlines and the dashed recess appears green. | DXF drawing |
| SCRAPER.POR | Portable export of the same converted drawing. The header stores SCRAPER.POR as a basename. The bars reopen in solid cyan. | POR drawing |

The editor’s About box credits Chuck Atwood, Neil Burnstein, Randy Arms, and Don Durham.
