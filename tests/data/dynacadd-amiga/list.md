# Original DynaCADD test drawings

All geometry was made in DynaCADD 2.04.04. The native drawing names, extensions and part directories are significant. Keep each `.PRT` next to its matching directory. Place a `.FIG` in the application's figure folder when using the subfigure command. Lengths below are in centimetres unless stated otherwise. The DEF exports give coordinates to eight decimal places.

| Directory | Expected drawing |
| --- | --- |
| `empty` | Empty A4 landscape sheet. Scale 1:1, drawing units cm. No 2D or 3D entities. Both native geometry streams are 38 bytes. |
| `marks` | Two layer-0 lines meeting at a corner, with a separate circle. Vertices approximately (4.995, 5.233), (16.412, 8.087), (13.439, 13.379). Circle centre (9.633, 10.703) and radius 1.793. |
| `views` | The same 2D entities as Marks, plus a 3D triangle and a line with one raised end. Triangle vertices approximately (1.838, 3.557, 0), (6.225, 4.802, 0), (5.217, 7.944, 0). Line from (2.431, 2.193, 0) to (8.240, 2.608, 3). Native part is `Views.PRT` with four view slots populated. |
| `plate` | Five-segment clipped-corner outline, two offset holes of unequal size, a `PLATE` label on layer 2 `NOTES` and a width dimension. The dimension consists of four lines, two filled arrowheads and text. The exported value is `16,293`. DEF and DXF are included. The native text fields kept nonzero bytes after the font name terminator even in a newly imported and resaved copy, so the native Plate stays in the work folder. |
| `curves` | One point, a circular arc, a rotated ellipse, a four-control-point Bézier, a four-control-point B-spline, four rectangle edges, four hatch strokes, two lines forming the source chevron and two more as a subfigure. The spline, hatch rectangle and figure use colour 3, width 2 and line style 1. |

The Plate outline starts near (6.838, 6.660), runs to (23.190, 6.660), (23.190, 12.011), (17.601, 16.293), (6.898, 16.352) and back to the start. The hole centres are (10.525, 12.428) and (18.790, 9.752), with radii 1.428 and 1.013 respectively.

In Curves, the point is (4.935, 16.947). The arc is centred at (5.173, 11.060), radius 3.580, with start and end angles about 57.894° and 382.865°. The ellipse is centred at (18.552, 12.784), radii 3.509 and 1.961, rotated by about −0.971°. `Notch.FIG` holds the two original chevron lines, with a reference point near their joint. The native hatch and placed figure use separate groups.

`Views.DEF` has all four projections. `Metric.DEF` changes the same drawing to mm and scale 2:1. The physical geometry is the same. `Mixed2.DXF` and `Mixed3.DXF` were exported from a one-view save of the same geometry. The 2D DXF has the same entities as `Marks2.DXF` and larger header extents. The DXF3 file contains a 3DFACE and a LINE. Three-dimensional DXFs from 2D-only drawings have no model entities.

The five mesh files in `views` are export-only in DynaCADD. They were made from the same mixed drawing. The triangle is the polygonal geometry in those files. Native files were reopened after a fresh Amiga boot, including loading and placing the figure. DEF and DXF imports were checked in DynaCADD. The curve DXF exports the ellipse and two splines as polylines, while DEF keeps the original curve types.

## Filled geometry, a hole and device output

Open `surfaces/Surfaces.PRT` and its `Surfaces/Sheet.DWG`. The 3D part is empty. The A4 centimetre sheet uses a 1:1 drawing scale.

- A filled triangle with vertices (3,15), (5,18) and (8,15), produced by `INSERT SOLID`.
- A 12 × 6 rectangle from (12,12) to (24,18), made of four lines. The hole is a circle centered at (18,15), radius 1. The line hatch was created from both boundaries. There are ten horizontal hatch rows, three split by the hole, for 13 grouped strokes. The area tool reported 72 square units for the rectangle boundary alone.
- Three point entities at (3,7), (7,5) and (10,8).

The native sheet as reopened shows all three features. The following files were written from the same sheet.

| File | Contents and check |
| --- | --- |
| `Surfaces.PTF` | Coordinate list from selecting the three point objects in order. Three LF-terminated X,Y rows in the drawing’s units. |
| `Surfaces.PS` and `Surfaces.EPS` | PostScript disk output and encapsulated output. Ghostscript rendered matching geometry. The EPS title comment was reduced to a filename-free label to remove the application’s source path. |
| `Surfaces.IFF` and `Surfaces.IMG` | Raster printer output from the ILBM072 and IMG072 drivers. Both are 512 × 723, one plane, and decode to the same image once polarity is matched. They show the printer orientation. |
| `Surfaces.PFL` and `SurfacesDMPL.PFL` | HP-GL from HP-7580 and DMPL from DMPL42. Each has 22 pen-down paths. The plotter’s strokes emulate the filled triangle. |
| `SurfacesCalcomp.PFL` | Calcomp plotter output from 907_1023. The spool has 437 records framed by STX and CR. |
| `SurfacesGEM.GEM` | GEM metafile version 101 from GEM.PLT. It contains a filled polygon and vector strokes for the point marks, hatch and outline. |
| `SurfacesPCL.PFL` and `SurfacesEpson.PFL` | Raster spool streams from LASRJETF and LQ-500, respectively. The PCL file contains 3,008 raster rows and the Epson file contains 46 bands of 24-pin graphics. |

The output renderings show the decoded files. PS/EPS were rendered in Ghostscript and the other previews were decoded from raster rows or plot instructions. Calcomp was checked at the record level.

## Projected faces

Open `extrusion/Extrusion.PRT` and `Extrusion/Sheet.DWG`. The sheet has two reference lines through (1,1), (5,1) and (5,4). The model starts with the same L at Z=0 and uses **PROJECT** with **PROJFACES** to raise a copy to Z=2. Its four model lines are the two profile lines at each height. Its two quadrilateral faces connect corresponding edges across the 2 cm depth. No caps enclose the corner.

See the native sheet as reopened. The hidden-line display shows the face projections. The default hidden-line display suppressed the separate sheet L temporarily. `Extrusion.DEF` includes the two sheet lines, four model lines, two faces and native view layout. `Extrusion3.DXF` carries only the model, as four LINEs and two 3DFACEs. Both were opened through **Datei-Transfer**. See the DEF import and DXF 3D import.

## One offset, with native lettering

Open `edits/Edits.PRT` and either `Edits/Before.DWG` or `Edits/Sheet.DWG`. Both are centimetre sheets at 1:1 with an empty 3D part. The Before sheet has a circle centered at (10,9) with radius 2 and the unrotated `DATUM` label at (9,13) in LEROY_R. The Sheet drawing adds one concentric circle of radius 3 from **Offset mit Entfernung**, with a distance of 1 to the outside. The two settings files are identical. Before’s complete geometry records are the prefix of Sheet’s geometry records, followed by a single new circle record.
