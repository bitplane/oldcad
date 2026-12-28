# Finer DesignCAD 3D MAX 12 drawings

These drawings were made in DesignCAD 3D MAX 12.0.024 (Upperspace, 2003) using BasicCAD, the automation interface and the application's export dialog. DesignCAD wrote the drawing and export files. Coordinates below are in drawing units as entered in DesignCAD. The native files normally store eight file units per drawing unit. In the 3D examples a negative Z entered in the command gives a positive Z in the native point record. The drawing colours are teal RGB (0,110,128), orange (195,74,15), blue (30,78,171) and black (0,0,0). Unless specified, objects use layer 1 and continuous strokes of width 0 and scale 16.

## Files and pictures

| Ending | Format |
|---|---|
| `.dcd` | DesignCAD 12 |
| `-3000.dc`, `-2000.dc`, `-97.dc` | DesignCAD 3000, 2000 and 97 |
| `.dc3`, `.dc2` | DesignCAD 3D and 2D text drawings |
| `.dwg`, `.dxf` | AutoCAD 2000 by default, with earlier versions on the asymmetric drawing |
| `.igs` | IGES |
| `.wmf` | Windows Metafile |
| `.wpg` | WordPerfect Graphics 1.0, from File > Export |
| `.wrl`, `.rib` | VRML 1 and RenderMan RIB |

Every `.dcd` has a picture, `screen/NAME.dcd.png`. DesignCAD reopened the native files and imported the DWG, DXF, WMF and nonempty IGES files. The wall IGES exports contain no directory or parameter records. DesignCAD returns an empty import for them. A fresh untitled drawing receives each import. The picture and the entity count refer to that destination drawing. The program's other three export formats have wire views made from reading their own saved geometry. Those pictures show the saved points and edges. The recorded material and light settings are detailed below. LibreOffice Draw also opened the WPG files. Its PDF output rendered the two wide-stroke drawings and gave blank pages for the zero-width strokes, so the WPG wire views draw hairlines. A labelled empty picture means the export had no supported geometry to draw. For example, the WPG wall exports contain a header and palette with zero polylines, and the 2D RIB line drawings contain zero polygons. See [roundtrip.tsv](roundtrip.tsv) for the result for every file.

The main drawing families use all the listed formats. `fixture-part.dcd` supplies the symbol. The two paper-space files save the model and layouts together in native format. The 2D and CAD exchange exports can change or flatten native objects and settings. Some output formats keep the synthetic guest filename as written by DesignCAD. The embedded symbol stores a source path of `c:\d\fixture-part.dcd` and its geometry is in the drawing.

## Wide line fill and double lines

- **wide-outline**, **wide-filled** share a teal polyline through (10,14), (33,14), (45,22), an orange circle centred at (25,37) with radius 9, and a blue spline through (49,34), (58,45), (67,37), (75,45). Width 2, line scale 16, continuous, layer 1. The Fill Wide Lines switch was applied to all three after drawing.
- **wall-outline**, **wall-filled** share one teal double line through (9,10), (33,10), (43,23), (67,23). It is 2 wide, on the left of the directed line, capped at both ends, on layer 1 and has AutoTrim off. Only Fill Double Lines changed.

The wide-line pair adds object tag `4032=1` when filled on kinds 1, 16 and 4. The double-line pair confirms the same flag on kind 92. The points, widths and colours in each native pair match. DesignCAD 3000 preserves the double line and its fill state. DesignCAD 97 and 2000 write kind 1 outlines carrying `4032=1` for both members of the double-line pair.

## Embedded symbol placement

**fixture-part** has a teal closed outline through (2,3), (8,3), (8,5), (4,8), (2,3), an orange circle at (5,4.5) with radius 0.6, and drawing handles (2,3) and (8,3). All four placement fixtures have the same black baseline from (6,5) to (38,5) and one embedded placement of this part.

| Drawing | Placement or edit | First placement point in drawing units | Native tag `2210` |
|---|---|---|---|
| **symbol-one** | First handle (20,11), second (26,11) | (20,11) | (1,1,1) |
| **symbol-quarter-turn** | Handles (20,11) and (20,17) rotate it 90° anticlockwise | (20,11) | (1,1,1) |
| **symbol-scale-uniform** | Scale the placement in `symbol-one` by (2,2,2) | (17,8.5) | (1,1,1) |
| **symbol-scale-xyz** | Scale the placement in `symbol-one` by (2,1.5,1) | (17,9.75) | (1,0.75,0.5) |

Scale used the selection's default pivot at (23,13.5). The baseline was left out of the selection. The two scaled drawings preserve the embedded symbol key from `symbol-one`. The placement points encode the size as well as orientation. In the nonuniform case, `2210` matches the scale factors divided by the X factor. These cases establish that a reader needs both the placement geometry and the relative component factors. The 97 export explodes the symbol. The 2000 export of `symbol-scale-xyz` contains both a kind-26 record and expanded geometry.

## Hatching and layers

- **hatch-closed**, **hatch-open** start with a black boundary through (9,12), (32,12), (38,27), (14,29). The closed boundary repeats its first point. Hatch Line picks the edge at (20,12) and produces teal ANSI31, scale 1.5, angle 15°. It writes the same six-point kind-17 hatch in both cases, including a closed boundary inside the hatch record.
- The five **layer-** drawings contain a black line from (9,12) to (35,12) on layer 4, named `Trace`, and a blue line from (9,22) to (35,27) on layer 1. The entity records match across the five native files.

| Drawing | Change from `layer-visible` | Layer 4 observation |
|---|---|---|
| **layer-visible** | Baseline, visible and editable, both layer defaults disabled | `6026=15`, `4034=0`. Stored defaults include colour 170, linetype 1 and scale 10 |
| **layer-hidden** | Hide layer 4 | `6026=9` |
| **layer-locked** | Lock layer 4 | `6026=11` |
| **layer-colour** | Enable the configured layer default colour (RGB 170,0,0) | `4034=1`, and the layer entry drops `7013` |
| **layer-linetype** | Enable the configured layer default linetype (dashed, scale 10, width 0, fill off) | `4034=2`, and the layer entry drops `4035`, `1086`, `1087` and `4036` |

## Solids, planes and working planes

- **box-general**, **box-brick**, **box-light** share one teal solid box from (10,10,0) to (23,18,-6). The box is two kind-31 faces and one kind-32 mesh with two rows. In `box-brick` the faces and mesh use Brick (material 4) in place of General (10). The colours and coordinates match. `box-light` keeps General and turns on a second, fixed light with intensity 85, horizontal angle 45° and vertical angle 30°. Its native file differs from `box-general` in the `Light Source` stream. The added light record contains the angles in radians, intensity 0.85 and `6093=0`.
- **plane-before-cut** contains a teal rectangle from (8,8,0) to (38,31,0) as one closed flat face, and an orange cutting line from (21,4,0) to (28,35,0). **plane-after-cut** contains two teal flat faces. Their shared edge meets Y=8 at X≈21.903225806 and Y=31 at X≈27.096774194. Cut Plane consumes the cutting line.
- **mesh-before-hammer** contains two black straight lines, (5,5,0)–(29,5,0) and (5,19,-12)–(29,19,-12), and a teal Surface Connect mesh with six rows of five points. **mesh-after-hammer** applies the rounded Hammer, radius 6, fixed edges, from (17,12,-6) to (17,20,-6). Four interior Y values in the middle column change from 7.8, 10.6, 13.4 and 16.2 to approximately 7.918949875, 16.873810513, 19.678442238 and 16.320317113. Both source lines and the mesh boundaries match.
- **workplane-default**, **workplane-named** share a teal line through (5,5,0), (34,5,0), (34,23,0) in the original drawing coordinates. The latter adds an active workplane named `Incline`, defined by origin (5,5,0), X point (15,5,0) and Y point (5,13,6). The `Working Plane` stream describes local axes (1,0,0) and (0,0.8,-0.6). The object's stored points become (0,0,0), (232,0,0), (232,115.2,86.4) in file units. Both the coordinate change and the plane definition matter when recovering world geometry.

## Model and paper space

**asymmetric** has a closed teal polyline through (4,7), (35,7), (40,13), (16,20), (4,7), an orange circle centred at (28,28) with radius 6, and a blue 0°–90° counterclockwise arc centred at (17,33) with radius 4. Its second export series has one DWG and one ASCII DXF per version, plus one binary DXF for AutoCAD 2000.

| File suffix | `-v0` | `-v1` | `-v2` | `-v3` | `-v4` | `-v5` | `-v6` | `-v7` and default |
|---|---|---|---|---|---|---|---|---|
| AutoCAD version | 2.5 | 2.6 | 9 | 10 | 11/12 | 13 | 14 | 2000 |
| File identifier | AC1002 | AC1003 | AC1004 | AC1006 | AC1009 | AC1012 | AC1014 | AC1015 |

In `-v0` through `-v2`, the two round entities come back on the opposite side of the Y axis in DesignCAD. Their DXF centres have X −28 and −17, the arc has angles 90°–180°, and neither has an extrusion direction. The polyline stays on its original side. The later exports reopen in their original positions.

**two-view-layout** and **two-view-model** contain the same three model objects as `asymmetric`, with the same paper layouts in both files. One is saved in Paper Space and the other from the model window. The active layout, `Two views`, uses an 11 × 8.5 inch landscape sheet with 0.5-inch margins. It holds rectangular frames with corners (0.8,0.9)–(5,7.2) and (5.5,0.9)–(10.1,7.2) in paper-space units. The spare layout, `Layout1`, keeps the automatic frame (0.5,0.5)–(10.5,8). Both layout streams store view frames as kind 91, with five boundary points and a sixth point at the centre. The WPG version of `two-view-model` is a model export. Wine displays one outline in the reopened Paper Space screenshot. The [frame readback](screen/two-view-layout.frames.png) shows both saved outlines within the page margins.
