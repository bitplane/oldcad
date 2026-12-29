# myHouse 9.0 demo (designed by DesignSoft): test data

The demo cannot save projects or export ("Version démo!"). The one file of ours that it writes is the bill of materials.

## Written by the program: Fichier > Nomenclature... (Excel XLS, OLE2/BIFF)
| file | plan when written | picture |
|---|---|---|
| bill-1.xls | four walls drawn with Mur > Rectangle (about 16.1 x 10.3 m, t = 0.115 m, h = 2.8 m), one default door 1.5 x 3.0 m in the bottom wall | bill-1-plan.png |
| bill-2.xls | the same plus one default window (0.6 x 0.6 m) in the top wall | bill-2-plan.png |

The pair differs in that window only. The pictures show the plan, not the workbook. The author names inside ("a", "adrian") come from the program, not from us.

## Made by us, to test Fichier > Importer... (../notes/tools/mkdxf.py)
ASCII R12 DXF, one layer "0". "z" = the entity has a code 30 (0.0).

| file | contents | what the demo did | picture |
|---|---|---|---|
| test2.dxf | LINE (0,0)-(400,0); POLYLINE (no header point); LWPOLYLINE | only the line was seen | test2-imported.png |
| test3.dxf | the LINE | imports, "4.00 x 0.02 [m]" | test3-imported.png |
| test4.dxf | LINE; CIRCLE (100,200) r 80; ARC (300,200) r 80, 0-90 deg; no z | line and a three-quarter arc below the line | test4-imported.png |
| test5.dxf | LINE; TEXT, no STYLE table | crash (Access violation) | test5-crash.png |
| test6.dxf | CIRCLE alone, no z | "Dimension importée: 0.02 x 0.02 [m]" (nothing) | test6-dialog.png |
| test7.dxf | POLYLINE alone, no header point | warning "DXF-version non supporté!" | test7-warning.png |
| test8.dxf | LINE; TEXT with STYLE table STANDARD | the same crash | test8-crash.png |
| test9.dxf | LINE; CIRCLE with z | "4.00 x 2.02 [m]"; no circle seen | test9-dialog.png |
| test10.dxf | LINE; closed POLYLINE with header point and z | "4.00 x 0.02 [m]", no warning, no polyline | test10-dialog.png |
| test11.dxf | LINE; CIRCLE, ARC, POLYLINE, all with z; imported with scale 1 | line 4 m long; arc BELOW it (mirrored), 270 deg instead of 90; no circle, no polyline | test11-imported.png |

Pictures test2 to test10 were taken at the preset scale 0.1.
