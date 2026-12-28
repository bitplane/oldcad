# Original Supercharged Easy-Draw 2.26 fixtures

The drawings were made using the editor or the supplied SuperCharger in ST High. Screenshots are emulator captures after reopening or loading the corresponding asset. Coordinates here are the metafile's signed word values.

| File | Contents | Reopened in the program |
|---|---|---|
| `LINE.GEM` | One default solid line from (−2470, −3750) to (−740, −2950). Default Letter portrait. | LINE |
| `DASH.GEM` | Same line and endpoints with the first broken stroke from the Line menu. | DASH |
| `SNAP.GEM` | Same solid line with **Page → Grid → Snap** enabled. The file differs from LINE by one byte. The visible grid setting is the same. | SNAP |
| `RECT.GEM` | One unfilled-looking, dashed rectangle. Opposite corners (−2820, −3260) and (−1390, −3990). | RECT |
| `HAPES.GEM` | Five solid-outline figures: an ordinary rectangle, a zero-area rectangle from a click, a small rectangle partly behind an ellipse, the ellipse, and a rounded rectangle. The ellipse extends above the visible page edge. The zero-area shape and the clipping are retained as reader cases. | HAPES |
| `CURVES.GEM` | A solid outline circle, a 90° circular sector, and a Swiss 7-point two-line text block reading “CIRCLE” then “SECTOR 90”. | CURVES |
| `GROUPED.GEM` | The same three figures made into one group through **Arrange → Create**. The screenshot shows one selection box spanning all three after reopening. | GROUPED |
| `EGGLABEL.GEM` | One-ink label for a returnable carton of a dozen eggs. A rounded trim border about 5 × 2½ inches encloses three upright ellipses, a rounded basket using the built-in weave, and an empty rectangular packing-date stamp box. Four Swiss text blocks read “FARM EGGS” (24 pt bold), “PLEASE RETURN CARTON”, “ONE DOZEN” and “PACKED ON” (12 pt). The film shows this file being saved and reopened. | EGGLABEL |
| `DIAG.PAT` | Cleared 16 × 16 tile with eight black squares along the top-left diagonal. | DIAG loaded into User Pattern |
| `PIXEL.IMG` | 96 × 84 monochrome clip. Dotted rectangle with dotted diagonals drawn with the SuperCharger Pen on a blank monochrome DEGAS sheet. | PIXEL in SuperCharger at 4× |
| `PIXEL.GEM` | Converter-generated wrapper for PIXEL.IMG with a relative filename. | PIXEL in OUTPRINT Screen preview |
| `PLACED.GEM` | One preserved-aspect image object made with the editor's IMAGE tool. The destination box is (−1880, −3568) to (−50, −2098). | PLACED |
| `PIXEL.LIS` | A one-item OUTPRINT list with PIXEL.GEM as the only drawing. | PIXEL list reopened |
| `WAIT10.OPT` | OUTPRINT options with the screen preview wait set to 10 seconds. | WAIT10 reapplied |

The placed drawing uses `C:\PIXEL.IMG`, a generic Atari guest path. Put a copy of the bitmap in the root of C: before opening. The stipple at the right edge of the screenshot is the editor's placeholder visible where the preserved-aspect image does not occupy the full frame. The wrapper `PIXEL.GEM` itself stores `PIXEL.IMG` without a drive or directory.

LINE, DASH, RECT and HAPES were reopened after a full emulator restart. All GEM files use the same native metafile framing. The original program examples were used for reading checks and were not copied into these fixtures.
