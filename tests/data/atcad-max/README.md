# ATcad Max 3.35 test drawings

The editor drawings were made from a blank document in ATcad Max. The converters and
printer output use those drawings and the two-line text input listed below. Coordinates
in the table use native millimetres, with positive Y down. All drawing data is preserved
as written by the Amiga programs. Screenshots were taken after the drawings were opened
again, with the grid hidden where helpful. Converter views were fitted with Auto Zoom.

| File | What it contains | Reopened view |
| --- | --- | --- |
| line.atc | One solid layer-0 line from (95, 80) to (210, 125). | Editor |
| line-layer5.atc | The same coordinates and view as `line.atc`. Only the layer field changes to 5, which displays as a blue dash pattern. | Editor |
| line-precise.atc | One layer-0 line from (120.25, 92.75) to (−15.25, 145.5). The first point was entered as absolute coordinates and the second via incremental offsets. | Editor |
| circle.atc | One layer-4 circle at (170, 130), radius 30. Its unused fourth geometry value is 125 from a previously occupied slot. | Editor |
| polyline.atc | One open chain on layer 3 from (115, 85) through (220, 85), (250, 160) and (175, 200). It saves as three line records. | Editor |
| plate-outline.atc | One layer-0 rectangle with opposite corners (120, 80) and (350, 200). Opened after a fresh emulator boot. | Editor |
| plate-hole.atc | The same rectangle and a layer-4 circle at (170, 130) with radius 30. The circle's unused geometry value is 0. | Editor |
| plate-labelled.atc | The plate with the layer-0 label `PLATE 1` and red layer-7 dimensions of 230 and 120. The label and dimensions add 270 line records. | Editor |
| plate-hole.ats | Symbol cut around the rectangle and circle, with the upper-left plate corner as insertion origin. The rectangle spans (0, 0) to (230, 120) and the circle has centre (50, 50) with radius 30. | Inserted into an empty drawing |
| plate-hole.dxf | DXF_Out export with four LINE entities on Ebene0 and a radius-30 CIRCLE on Ebene4. DXF Y is negated. | Through DXF_in |
| plate-from-dxf.atc | The native result of feeding that DXF directly into DXF_in. Four lines and one circle, all on layer 0. | Editor |
| plate-hole.plt | The same plate exported by Plotter as HPGL. Four rectangle edges and a polygonal circle, with initialization and printer-control bytes preserved. | Through HPGL_In |
| plate-from-hpgl.atc | The native result of feeding the unchanged PLT into HPGL_In. Four edges, one zero-length start segment and 36 chords, all on layer 1. | Editor |
| plate-hole.iff | The plate printed using the PAL Printer screen and Garrick Meeker's IFF_Printer. 1920 × 2400 three-plane ILBM. The page footer contains the test date/time and the drawing basename. | Decoded print file |
| label-from-text.atc | TXT_in converted label-input.txt, containing `TEST 12` and `PLATE 1`, to 50 layer-3 strokes and an unused record. | Editor |

The `.info` and `.uaem` sidecars can be omitted when opening files from the editor. Use
**Zeichnung laden** for ATC and **Symbol einfügen** for ATS. The two stand-alone exchange
converters first write native ATC, which is the drawing shown in the editor for each
exchange preview. The IFF preview was decoded directly from the raw print file using
FFmpeg. The original ATcad program and its examples are outside this fixture set.

The filmed cart wheel adds a six-spoke drawing, its insertion symbol,
and matching DXF, HPGL and IFF files with reopened views.
