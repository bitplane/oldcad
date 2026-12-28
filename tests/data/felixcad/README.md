# FelixCAD 5 LT Second Edition drawings

The 15 format fixtures below were drawn in the English Second Edition's 30-day evaluation in Wine 11.0. They were saved as native files with the `00 09 FCAD 2000` signature, then opened from byte-for-byte copies after exiting and restarting the editor. Coordinates are drawing units. Geometry is on layer `0` in the XY plane at Z=0 unless specified. The files contain FelixCAD's default Windows application and resource paths and the fixture filenames.

| Drawing | Contents | Reopened |
| --- | --- | --- |
| blank.flx | Empty drawing with default layer `0`, continuous linetype and standard text style. Created with **Load Template** cleared. | PNG |
| line_xy.flx | One line, `(5,10)` to `(45,30)`. | PNG |
| line_x2.flx | Same line with the endpoint X increased to 65. Both line files were saved with the same zoom window. | PNG |
| circle.flx | One circle at `(40,25)`, radius 15. | PNG |
| arc.flx | Same center and radius as the circle. Upper semicircle from `(55,25)` through `(40,40)` to `(25,25)`. | PNG |
| polyline.flx | Closed, zero-width 2D polyline through `(10,8)`, `(55,8)`, `(45,40)`, `(10,35)`. | PNG |
| primitives.flx | Point `(14,39)`. Filled triangular 2D face at `(30,10)`, `(55,10)`, `(40,31)`. Ellipse centered at `(10,14)` with horizontal radius 14 and vertical radius 5, written as a 255-vertex closed polyline. The point uses the default one-pixel marker. | PNG |
| layers.flx | Line `(10,10)`–`(70,10)` on layer `0`. Parallel line `(10,22)`–`(70,22)` on current layer `AUX`, color index 4 (cyan). Both lines inherit their layer properties. | PNG |
| annotated.flx | Rectangle corners `(10,10)` and `(70,40)`, radius-6 circles at `(23,25)` and `(57,25)`, and text `TWIN HOLE` at `(12,45)`, height 4, angle 0°, style STANDARD. Horizontal dimension from `(10,10)` to `(70,10)` at Y=3, with computed label `60.00`. | PNG |
| layoutprobe.flx | Text `ANGLE` at `(10,30)`, height 3, angle 35°, style STANDARD. Open 2D polyline through `(10,10)`, `(25,10)`, `(25,20)`. | PNG |
| hatch.flx | Rectangle corners `(15,12)` and `(65,42)` and its associative ANSI31 hatch from the stock FCAD.PAT, angle 0°, factor 6. | PNG |
| parts.flx | Internal part `TRIANGLE` with three lines through `(0,0)`, `(12,0)`, `(6,8)` and back to `(0,0)`. Two 1:1 instances at `(20,18)` and `(54,32)`. | PNG |
| triangle_pair.flx | **Write Part File** output from `parts.flx`. Contains the one exported triangle definition as three model-space lines at the part origin. Zoom Fit was applied after reopen for the picture. | PNG |
| spatial.flx | Open 3D polyline through `(8,10,0)`, `(35,13,14)`, `(53,33,27)`, `(77,44,5)`, and a separate 3D line from `(12,34,3)` to `(25,48,9)`. | Plan, oblique |
| sheet.flx | Model-space circle at `(25,22)`, radius 10. Paper-space rectangle corners `(8,5)` and `(68,45)`, and text `SHEET` at `(12,9)`, height 3, angle 0°, style STANDARD. The file also contains a viewport record the editor created on entering paper space. | Model, paper |

The oblique picture uses `SETVIEWDIR 2,3,5` and Zoom Fit after reopening. The rotated text picture also uses Zoom Fit. The sheet reopened in paper space, and `TLMODE` switched to the model for the other picture. These view changes were made on the verification copies. The font, hatch definitions and application defaults came from the normal installation. All drawn geometry and lettering were entered for this set.

## Trough cover tutorial

These two files were saved during the FelixCAD film. Both reopened in the English FelixCAD 5 LT Second Edition after a restart. In the export session, reopening the cover hid the part instances and dimensions. Restarting restored their display in the same saved file. The cover picture shows the saved view. The handhold picture uses a closer view of the reopened part.

| Drawing | Contents | Reopened |
| --- | --- | --- |
| TROUGHCOVER.flx | A 600 × 360 mm plan for a wooden trough cover. Layer `0` contains two closed, mirrored panel polylines, each 300 mm wide, and two 1:1 instances of the `HANDHOLD` part. Two R40 half-round notches meet at (300,180) to make an 80 mm opening for a 75 mm pipe. The handhold centers are (150,180) and (450,180). The cyan `ANNOTATION` layer contains five dimensions and five labels. FelixCAD also adds its `DEFPOINTS` layer. The file saves the panels together. | PNG |
| HANDHOLD.flx | The part definition exported with **Write Part File**. One closed 100 × 32 mm polyline centered at (0,0), with two 68 mm straight sides and two R16 semicircular ends. | PNG |

Both are native FLX version 9. This edition's AutoCAD export requires the full product. The current workshop reader stops at the compact polyline record used by these arcs. FelixCAD was used to verify the drawings.
