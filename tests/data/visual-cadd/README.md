# Original Visual CADD 2.04 fixtures

All fixtures were drawn or exported by the IMSI Visual CADD 2.04 evaluation. Coordinates below are the entered model coordinates. All ten VCDs were reopened in Visual CADD. The initial line was also opened after restarting Visual CADD before the Wine file-dialog fix. No bundled or downloaded drawings are included.

| File | Contents | Verification picture |
| --- | --- | --- |
| empty.vcd | Empty drawing, 22,068 bytes, with the default settings and no entities. | Reopened VCD |
| line.vcd | One line from (1,2) to (7,5). | Reopened VCD |
| line-y6.vcd | Same line with just the second Y changed from 5 to 6. Saved view/settings bytes also vary. | Reopened VCD |
| circle.vcd | One circle centered at (3,4) with radius 1, entered using (4,4) as the second point. | Reopened VCD |
| shapes.vcd | Rectangle (0,0) to (12,8), circle as above, arc through (7,3), (8,4), (9,3), standalone point (10,6) and line (2,2) to (6,2). The point exists in the file even when its marker is hidden. | Reopened VCD |
| symbol.vcd | One BRACKET placement at (0,0). Its embedded definition has the lines (0,0) to (4,0) and (4,0) to (4,2). | Reopened VCD |
| bezier.vcd | One cubic Bézier from (0,0) to (8,2), controls (1,5) and (6,-3). | Reopened VCD |
| text.vcd | One native text object containing SPAN at (1,1), with the supplied HELVET font and 1.2 height. | Reopened VCD |
| dimension.vcd | The line (1,2) to (7,2) and a linear dimension placed at (4,4). The default dimension style gives a large, overlapping `0.5000'` label for a six-inch span. | Reopened VCD |
| areas.vcd | Rectangle (0,0) to (5,3) with the default ZIGZAG seed hatch at (2,1), and rectangle (7,0) to (12,3) with a solid seed fill at (9,1). | Reopened VCD |
| line.gcd | Save As Generic CADD 6.0 of the original line. | Reopened GCD |
| line.dwg | Save As AutoCAD DWG R11/R12, AC1009, of the original line. | Reopened DWG |
| line.dxf | Save As AutoCAD ASCII DXF R11/R12, AC1009, of the original line. | Reopened DXF |
| line.wmf | Save As placeable Windows Metafile of the original line. | Rendered by ImageMagick |
| line.plt | Plot to File, default HP-GL plotter, Fit to Paper, file/date stamp off. | Rendered by HP2xx |
| bracket.vcs | Standalone BRACKET definition from the same pair of lines as `symbol.vcd`. | Loaded and placed |
| part.vca | Standalone PART attribute with the field ID and default value BRACKET. | Loaded attribute in Create Attribute |
| text-style.sty | Text-only style, with the HELVET font and a 1.2 model-unit height. | Text settings after loading the style |

GCD and DXF produce the same screen rendering for this line. WMF and PLT are output formats and have separate readers for the replay pictures. The PNGs for resources show the corresponding Visual CADD placement or settings UI.

Grain-mill dial plate has the filmed VCD, five exports and their readback pictures.
