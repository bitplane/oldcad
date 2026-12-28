# CADintosh 6.1.1 Classic test files

These drawings were authored in the unregistered English PowerPC release of CADintosh 6.1.1 on Mac OS 9.0.4. Coordinates and lengths below are in millimeters, with a 1:1 drawing scale. Every picture shows a saved file opened again in CADintosh or, for text reports, in SimpleText. CADintosh was quit and relaunched before the first set of reopen checks.

## Native drawings and Macintosh files

| File | Contents | Reopened |
| --- | --- | --- |
| blank.cad | Empty default drawing, ready for comparison with the first line. | Screen |
| line-a.cad | One finite solid line, layer 1, pen 1, (0,0) to (80,0). | Screen |
| line-b.cad | Same setup as line A, with only the geometric endpoint changed to (100,0). The file also changes two saved view bytes. | Screen |
| line-circle.cad | Line B and one full circle centered at (35,30), radius 10, also on layer 1 with pen 1. | Screen |
| arc.cad | Single arc at (25,25), radius 15, from 20° to 130° on layer 1. Drawing number `plate-a`. | Screen |
| annotation.cad | The arc plus a (0,0)–(60,0) line on layer 1 and a horizontal dimension of 60.0 with its text position at (30,−10). Horizontal text `scale ^07` at (10,48), 3.5 mm high on layer 7, displays literally. Drawing number `plate-a`. | Screen |
| line-circle.stationery | Stationary Pad export of line-circle. The Finder stationery flag produces an untitled new drawing. The guest name was `line-circle`. | Screen |
| symbol.cad | The line and circle of line-circle converted into one named symbol definition and one placed instance, `pin-profile`, with the grab point at (0,0). | Screen |
| fields.cad | The symbol drawing plus separate text objects `^07` at (10,55) and `^52` at (40,55), both 3.5 mm high. CADintosh displays `1:1` and the current filename. | Screen |
| areas.cad | The fields drawing with separate PICT and HPGL rectangles, and a named print area and matching view `sheet-crop`. PICT bounds (−4,−3)–(104,62), HPGL bounds (−6,−5)–(106,64), print/view bounds (−8,−7)–(108,66). | Screen |
| areas.cad.BAK | CADintosh's automatic pre-save copy of areas.cad, with the PICT and HPGL bounds and before creation of `sheet-crop`. | Screen |
| pin-profile.bib | One external symbol library entry containing the same line and circle as the native symbol, with point (0,0) as the grab point. | Screen |
| plate-vars | Separate Variables file containing `WIDTH=100` and `HEIGHT=50`. | Screen |

## Exchange and report files

The four drawing exports came from the same line and circle in line-circle.cad.

| File | Contents | Reopened |
| --- | --- | --- |
| line-circle.dxf | ASCII AutoCAD R12-compatible DXF, default DOS code page, zero Z fields omitted. One LINE and one CIRCLE. | Screen |
| line-circle.igs | IGES view, 100 mm type-110 line and type-100 circular arc with equal start and end points for the full circle. | Screen |
| picture.pict | QuickDraw PICT v2 at 72 dpi, 302×133 QuickDraw units, with the line and circle inside the chosen area. Automatic open shows an imported picture. | Screen |
| plot.hpgl | HPGL with a pen-1 line and a `360.000`° circular arc. Its origin is shifted to the chosen plot area. The distance between line endpoints is still 100 mm. | Screen |
| plot-info.txt | Save Info as text after measuring the HPGL reimport. Line from (3.25,2.325) to (103.25,2.325), circle center (38.25,32.325), radius 10. The report rounds coordinates to two decimal places. | Screen |
| construction-info.txt | An empty Save Info as report from the initial exchange drawing while the Information window was closed. | Screen |
| symbol-list.txt | Tab-separated Export Used report with the symbol name `pin-profile` and count 1. | Screen |

The files here are the original, unmodified data forks. The corresponding files in appledouble preserve the Finder type and creator, flags, and any resource fork. To reassemble on a host, pair a data file named `name` with the corresponding `._name` AppleDouble sidecar, or import both forks and the Finder info into an HFS image. The embedded stationery and preview behavior depend on that metadata. The report files use Macintosh CR endings and MacRoman text.

## Filmed scorekeeper

The horseshoe scorekeeper includes the drawing saved in the film, the exchange copies, their reopen pictures and a Macintosh archive with Finder metadata.
