# Valentina 0.3.3 test drawings

The seven `.val` files were drawn and saved in Valentina 0.3.3, then reopened after closing the application. The workstation path in each pattern was replaced with the companion basename. If Valentina asks where to find the measurements, choose the named companion from `patterns/`. The two `.vit` files were saved by Valentina. The default example email in both is the application template's placeholder. `grade.vst` is a synthetic companion entered from the schema and opened by Valentina's standard-table chooser.

## Patterns and measurements

| File | Contents | Picture after reopening |
| --- | --- | --- |
| pocket.val | 12 × 8 cm rectangle A→A1→A2→A3, black construction lines on three edges, detail named Pocket. Closed 1 cm allowance on all four sides. A3's length is driven by `Line_A_A1`. Uses `measure.vit` with no body measurement referenced. | Details |
| pocket-wide.val | Same as `pocket.val`, with 2 cm allowance. | Details |
| pocket-fold.val | Same as `pocket.val`, with **Closed** cleared. The left A3→A edge has no offset. The other three still have a 1 cm allowance. | Details |
| pocket-fit.val | Same as the base pocket, except A→A1 uses `waist_girth/4`. The linked value of 48 cm makes the seam rectangle 12 × 8 cm. | Details |
| pocket-fit-large.val | Same construction as `pocket-fit.val`. Links to `measure-large.vit`, making the rectangle 14 × 8 cm. | Details |
| pocket-curve.val | Based on `pocket-fit.val`. The right edge of detail Curved follows a cubic bowed to the right from A1 to A2 with a 1 cm closed allowance. Draw also shows an independent 2 cm quarter-circle centred at A3, from 0° to 90°. The unused modeled nodes of the replaced rectangular detail remain in the file. | Draw · Details |
| grade.val | In mm. A1 is directly right of A at distance `waist_girth/4` from `grade.vst`. The length is 120 mm at 500 mm size and 1760 mm height, and 132 mm at 520 mm size and 1820 mm height. This drafting fixture has no cut detail. | Base dimensions · One grade step on each axis |
| measure.vit | Individual table in cm. Waist girth is 48 cm. Other body fields are 0. | Measurements |
| measure-large.vit | Same table, with waist girth changed to 56 cm. | Measurements |
| grade.vst | Standard table in mm, with base size 500 and base height 1760. Waist girth has base 480, size step 40 and height step 8. Other body values and steps are 0. This is an input format. | Measurements |

## Layout exports

Each file is a Valentina-generated layout of `pocket.val` on one A4 portrait page. Rotation was off. The flat page exports show both contours and no drafting labels. The OBJ is the exporter's normalized, planar mesh. The preview images are from opening the actual files.

| File | Preview method | Picture |
| --- | --- | --- |
| pocket_1.svg | SVG rendering in ImageMagick | SVG |
| pocket_1.png | PNG decoded and composited on white | PNG |
| pocket_1.pdf | Poppler PDF rendering | PDF |
| pocket_1.ps | Ghostscript PS rendering | PS |
| pocket_1.eps | Ghostscript EPS rendering | EPS |
| pocket_1.obj | XY preview of exported mesh faces | OBJ |
