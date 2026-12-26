# PC-CAD 3.31 original drawings

All drawings were made and saved by the editor. Each has a native `.CAD` and the corresponding `.STR` GDSII stream. The files have a synthetic guest date of 2 January 1998. Units are drawing units, with X right and Y up. The native files retain layer numbers and settings. The streams retain base geometry and hierarchy along with numeric layers. A native rectangle becomes a GDSII boundary.

The stills show each drawing opened from disk. The stream images show a fresh import under a scratch filename. The pictures use a common view for comparison. Crosses and diamonds are editor markers. The zero-object drawings are intentionally black.

| Base name | Contents | Reopened views |
| --- | --- | --- |
| `ZERO` | Empty library with no cells. | [CAD](pictures/ZERO-cad.png) · [STR](pictures/ZERO-str.png) |
| `BLANK` | One empty cell, `TOP`. | [CAD](pictures/BLANK-cad.png) · [STR](pictures/BLANK-str.png) |
| `LNBASE` | Thin line on layer 1 from (1.125, −2.25) to (11.5, 7.75). | [CAD](pictures/LNBASE-cad.png) · [STR](pictures/LNBASE-str.png) |
| `LNX` | Same line with final X moved to 12.5. | [CAD](pictures/LNX-cad.png) · [STR](pictures/LNX-str.png) |
| `LNY` | Same line with final Y moved to 8.75. | [CAD](pictures/LNY-cad.png) · [STR](pictures/LNY-str.png) |
| `LNLAYER` | Geometry from `LNBASE` on layer 7. | [CAD](pictures/LNLAYER-cad.png) · [STR](pictures/LNLAYER-str.png) |
| `LNWIDE` | Geometry from `LNBASE` with width 2.5. | [CAD](pictures/LNWIDE-cad.png) · [STR](pictures/LNWIDE-str.png) |
| `LNEXT` | Geometry from `LNWIDE` with endpoint extension flag 1. | [CAD](pictures/LNEXT-cad.png) · [STR](pictures/LNEXT-str.png) |
| `BENT` | Layer 1 path through (1,2), (12,2), (12,9), (21,12) with width 1.5. | [CAD](pictures/BENT-cad.png) · [STR](pictures/BENT-str.png) |
| `RECT` | Layer 2 rectangle with opposite corners (2,3) and (15,8). | [CAD](pictures/RECT-cad.png) · [STR](pictures/RECT-str.png) |
| `STYLE` | Same rectangle. Layer 2 displays red with a dash pattern and left hatching. | [CAD](pictures/STYLE-cad.png) · [STR](pictures/STYLE-str.png) |
| `NAMED` | Same geometry and layer display bytes as `STYLE`, with the layer 2 name `MASK_MASK_MASK_MASK_`. | [CAD](pictures/NAMED-cad.png) · [STR](pictures/NAMED-str.png) |
| `POLY` | Layer 4 triangle through (−2,2), (11,2), (7,12), (−2,2). | [CAD](pictures/POLY-cad.png) · [STR](pictures/POLY-str.png) |
| `ARC` | Layer 5 zero-width polyline from a circular arc. Points (15,5), (13.660,10), (10,13.660), (5,15). | [CAD](pictures/ARC-cad.png) · [STR](pictures/ARC-str.png) |
| `ELLIPSE` | Layer 5 zero-width polyline from an elliptical arc. Points (15,5), (14.647,6.316), (12.894,8.069), (5,10). | [CAD](pictures/ELLIPSE-cad.png) · [STR](pictures/ELLIPSE-str.png) |
| `TEXT` | Layer 3 string `TAG` anchored at (3,4), scale 3, angle 30°. | [CAD](pictures/TEXT-cad.png) · [STR](pictures/TEXT-str.png) |
| `TXTSTR` | Same text placement and angle, with `TAB` in place of `TAG`. | [CAD](pictures/TXTSTR-cad.png) · [STR](pictures/TXTSTR-str.png) |
| `TXTANG` | Same as `TEXT`, with angle 0°. | [CAD](pictures/TXTANG-cad.png) · [STR](pictures/TXTANG-str.png) |
| `LAYERS` | One thin path per layer, 0–63. For layer N, x = 7 × (N mod 8), y = 6 × (N div 8), and the endpoints are (x,y) and (x+5,y+2). Layers 1–5 use solid, dash, dot, one-dot chain and two-dot chain. | [CAD](pictures/LAYERS-cad.png) · [STR](pictures/LAYERS-str.png) |
| `HATCHES` | Rectangles (1,2)–(10,11) on layer 11 with left hatch, (14,3)–(21,13) on layer 12 with right hatch, and (25,4)–(33,15) on layer 13 with hatching off. The three boundaries remain after stream import. | [CAD](pictures/HATCHES-cad.png) · [STR](pictures/HATCHES-str.png) |
| `REF` | `PIN` contains a triangle (0,0), (8,0), (2,4) on layer 4 and a rectangle (1,5) to (4,7) on layer 2. `TOP` places `PIN` at (5,4), with reflection, scale 1.5 and angle 90°. | [CAD](pictures/REF-cad.png) · [STR](pictures/REF-str.png) |
| `ARRAY` | Same `PIN` geometry. `TOP` has a 3 × 2 array at (1,2) with pitches 9 and 11, unreflected and unrotated at scale 1. | [CAD](pictures/ARRAY-cad.png) · [STR](pictures/ARRAY-str.png) |
| `NEST` | The `PIN` and reflected placement from `REF`, with the placement in `MID`. `TOP` places `MID` at (19,8) and (30,5), at scale 1 and angle 0°. | [CAD](pictures/NEST-cad.png) · [STR](pictures/NEST-str.png) |
| `PANEL` | Five objects in `TOP`. The layer 1 outline goes through (0,0), (32,0), (32,7), (26,7), (26,18), (0,18) and closes. Layer 4 has rectangles (3,4) to (13,13) and (18,4) to (23,13). Layer 6 has a width-2 path through (8,5), (8,10), (20,10), (20,5). Layer 3 has `IN` at (3,14), scale 1.5 and angle 0°. | [CAD](pictures/PANEL-cad.png) · [STR](pictures/PANEL-str.png) |

Single-feature cases and the panel have an empty `SIDE` cell after the working cell. It helps the stream exporter retain the working cell. See [the format notes](../notes/format.md) for the layout and [the verifier](../notes/tools/verify.py) for a full native-to-stream comparison.
