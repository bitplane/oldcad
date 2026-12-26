# PC-CAD 3.31 original drawings

Each drawing has a native `.CAD` and a corresponding `.STR` GDSII stream written by PC-CAD. The geometry was drawn in the editor or, in the `R12` import case, made as an original DXF input and then opened and saved by the editor. The original fixture set uses a synthetic guest date of 2 January 1998. Units are drawing units, with X right and Y up. The native files retain layer numbers and settings. The streams retain live geometry and hierarchy along with numeric layers. A native rectangle becomes a GDSII boundary.

The stills show each drawing opened from disk. The stream images show a fresh import under a scratch filename. The pictures use a common view for comparison. Crosses and diamonds are editor markers. The zero-object drawings are intentionally black.

| Base name | Contents | Reopened views |
| --- | --- | --- |
| `ZERO` | Empty library with no cells. | CAD · STR |
| `BLANK` | One empty cell, `TOP`. | CAD · STR |
| `LNBASE` | Thin line on layer 1 from (1.125, −2.25) to (11.5, 7.75). | CAD · STR |
| `LNX` | Same line with final X moved to 12.5. | CAD · STR |
| `LNY` | Same line with final Y moved to 8.75. | CAD · STR |
| `LNLAYER` | Geometry from `LNBASE` on layer 7. | CAD · STR |
| `LNWIDE` | Geometry from `LNBASE` with width 2.5. | CAD · STR |
| `LNEXT` | Geometry from `LNWIDE` with endpoint extension flag 1. | CAD · STR |
| `BENT` | Layer 1 path through (1,2), (12,2), (12,9), (21,12) with width 1.5. | CAD · STR |
| `RECT` | Layer 2 rectangle with opposite corners (2,3) and (15,8). | CAD · STR |
| `STYLE` | Same rectangle. Layer 2 displays red with a dash pattern and left hatching. | CAD · STR |
| `NAMED` | Same geometry and layer display bytes as `STYLE`, with the layer 2 name `MASK_MASK_MASK_MASK_`. | CAD · STR |
| `POLY` | Layer 4 triangle through (−2,2), (11,2), (7,12), (−2,2). | CAD · STR |
| `ARC` | Layer 5 zero-width polyline from a circular arc. Points (15,5), (13.660,10), (10,13.660), (5,15). | CAD · STR |
| `ELLIPSE` | Layer 5 zero-width polyline from an elliptical arc. Points (15,5), (14.647,6.316), (12.894,8.069), (5,10). | CAD · STR |
| `TEXT` | Layer 3 string `TAG` anchored at (3,4), scale 3, angle 30°. | CAD · STR |
| `TXTSTR` | Same text placement and angle, with `TAB` in place of `TAG`. | CAD · STR |
| `TXTANG` | Same as `TEXT`, with angle 0°. | CAD · STR |
| `LAYERS` | One thin path per layer, 0–63. For layer N, x = 7 × (N mod 8), y = 6 × (N div 8), and the endpoints are (x,y) and (x+5,y+2). Layers 1–5 use solid, dash, dot, one-dot chain and two-dot chain. | CAD · STR |
| `HATCHES` | Rectangles (1,2)–(10,11) on layer 11 with left hatch, (14,3)–(21,13) on layer 12 with right hatch, and (25,4)–(33,15) on layer 13 with hatching off. The three boundaries remain after stream import. | CAD · STR |
| `REF` | `PIN` contains a triangle (0,0), (8,0), (2,4) on layer 4 and a rectangle (1,5) to (4,7) on layer 2. `TOP` places `PIN` at (5,4), with reflection, scale 1.5 and angle 90°. | CAD · STR |
| `ARRAY` | Same `PIN` geometry. `TOP` has a 3 × 2 array at (1,2) with pitches 9 and 11, unreflected and unrotated at scale 1. | CAD · STR |
| `NEST` | The `PIN` and reflected placement from `REF`, with the placement in `MID`. `TOP` places `MID` at (19,8) and (30,5), at scale 1 and angle 0°. | CAD · STR |
| `PANEL` | Five objects in `TOP`. The layer 1 outline goes through (0,0), (32,0), (32,7), (26,7), (26,18), (0,18) and closes. Layer 4 has rectangles (3,4) to (13,13) and (18,4) to (23,13). Layer 6 has a width-2 path through (8,5), (8,10), (20,10), (20,5). Layer 3 has `IN` at (3,14), scale 1.5 and angle 0°. | CAD · STR |

Most single-feature cases and the panel have an empty `SIDE` cell after the working cell. It helps the stream exporter retain the working cell.

## Editing and DXF import

`JBASE` provides the original geometry for the four Boolean results. The first area, on layer 2, spans (2,2)–(16,12). The second, on layer 4, spans (11,8)–(23,18). The intersection spans (11,8)–(16,12). Every Boolean result is on layer 2. Its original layer 2 area is retained as an inactive record in the native file.

| Base name | Contents | Reopened views |
| --- | --- | --- |
| `JBASE` | Both source areas committed, before a Boolean edit. | CAD · STR |
| `JUNION` | One area covering both sources, made with `JOINT +`. | CAD · STR |
| `JCUT` | The first area with the overlap removed, made with `JOINT -`. | CAD · STR |
| `JAND` | Only the intersection area, made with `JOINT *`. | CAD · STR |
| `JXOR` | Two areas keeping each source’s non-overlapping part, made with `JOINT #`. | CAD · STR |
| `EDIT` | One layer 1 path through (1,2), (12,2) and (16,11). `MOVE 3` moved the last point from (12,9). The earlier path remains inactive in the CAD file. | CAD · STR |
| `PATHTEST` | Layer 3 paths through (1,5), (13,5), (16,11) and (1,13), (13,13), (16,19). The first is a stretched version of (1,3), (12,3), (16,11). `TCOPY` and `MOVE 1` place the second eight units higher. The source path remains inactive in the CAD file. | CAD · STR |
| `TESTINS` | Layer 3 path through (10,9), (7,7), (2,4), (20,4), from `INSERT`. Its source segment from (2,4) to (20,4) remains inactive in the CAD file. | CAD · STR |
| `PATHAREA` | Layer 5 polygonal outline of a width-2, extended-end path through (2,3), (10,3), (16,12), made with `CHANGE`. | CAD · STR |
| `ARRFLAT` | `PIN` is a layer 2 rectangle from (0,0) to (4,2). `TOP` has six single references to `PIN` at x = 3, 11 and y = 4, 10, 16. Made by converting a 2 × 3 array with `CHANGE`. | CAD · STR |
| `VARY` | Four areas and one path. Layer 2 has a triangle at (2,2), (10,2), (4,6). Layer 3 mirrors it about y = 0 and moves it by (15,9). Layer 4 rotates it 90°, scales it by 2 about the origin, moves it by (31,1) and reverses its vertices. Layer 5 offsets it outward by 1 and moves it by (1,13). The layer 6 right-angle path goes through (22,20), (32,20), (32,25), (34,25), (34,28), from `TLOCK 3` and a displacement of (20,18). | CAD · STR |
| `TOCOPY` | Identical layer 3 paths through (3,4), (7,3), (6,−2) in `TOP` and `SIDE`. `TOCELL SIDE` writes the preview into `SIDE`, and `PUT` commits it in `TOP`. `TAIL` is empty. | CAD TOP · CAD SIDE · STR TOP · STR SIDE |
| `GLYPHS` | Positive polygonal letter `A` at (4,17) on layer 3 and negative `L` at (4,3) on layer 4. Both use `MOJI` height 8 and pitch 10. Each uses two areas. | CAD · STR |
| `JPNTXT` | Cell 文字 holds editable text `図面 A` at (2,4), layer 3, angle 0°, scale 3. `TOP` references 文字 at (5,6), angle 0°, scale 1. | CAD · STR |
| `R12` | Cell `ENTITIES` from an original R12 DXF. It contains a line (−2.125,3) to (16,8.5), a 32-sided area from a circle centered at (8,13) with radius 3, an eight-segment path from a 0–90° arc centered at (18,13) with radius 3, and text `DXF` at (2,17), height/scale 2. All four import to layer 0. The source text angle of 15° imports as 0°. An empty `SIDE` was added before saving the native version and exporting. | CAD · STR · DXF imported again |

See the format notes for the layout and the verifier for a full native-to-stream comparison.

## Darkroom mask from the film

STEPTEST.CAD and STEPTEST.STR were saved in the film take in M. Shirata’s PC-CAD 3.31. The take uses the normal guest clock. The dimensions below are in millimeters for laying out the mask.

- The top cell `MASK` has a layer 1 outline through (0,0), (110,0), (110,48), (6,48), (0,42) and back to (0,0). The 6 mm clip identifies the left end by feel.
- `MASK` places a 5 × 1 array of `WINDOW` at (10,12). The X pitch is 19 mm and the stored Y pitch is 1 mm. The five openings start at x = 10, 29, 48, 67 and 86. Each is 14 × 24 mm, with 5 mm between neighbors and 10 mm at both ends of the blank.
- Layer 3 in `MASK` has the labels `2`, `4`, `6`, `8`, `10` at y = 4, the heading `EXPOSURE MASK` at y = 53, and `WINDOWS 14 X 24 MM` and `LABELS IN SECONDS` at y = −8. Three zero-width paths above the first two openings and the label `19` mark the left-edge pitch.
- `WINDOW` has one active layer 2 area spanning (0,0)–(14,24). The native save also retains the original 16 × 24 rectangle as an inactive type 103 record. The GDSII stream carries the active boundary, both cells, the single array, paths, labels and numeric layers.

Reopened native view · Reopened GDSII stream

The stream view was imported in a fresh PC-CAD session under a scratch filename. GDSII has no PC-CAD palette settings. The stream declares 0.001 drawing units per database unit and a physical database unit of 1 nm. At that exchange scale, a viewer will report the 110-unit outline as 110 µm. Apply the intended millimeter scale in any downstream tool that honors the physical stream units.
