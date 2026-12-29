# Test drawings: PatternMaster Boutique 2.2 Demo (Wild Ginger Software; by Lisa Shanley and Dianne Tatara)

Each `.dxf` is the program's "Print Design Sheet" file (`DesignFile.dxf`, AutoCAD R11/R12,
`AC1009`), renamed. It holds a front sketch of the garment as blocks, plus one line of text per
setting. **It holds no pattern pieces.** Format: `../notes/format.md`.

## How each was made

One fresh start of the program per file. Start screen > Next (the demo's fixed chart "Sample
Measurements"), the steps in the table, nothing else, then the blue "i" on the toolbar (Print
Design Sheet). So two files differ only by the steps listed. Every file carries the date of making,
12/28/2026. Nothing was edited afterwards.

"Base" = Blouses > Bodice as it comes up: Blouse, Jewel, Side/Waist darts, No Yoke, length 24,
Single Breasted, 5 buttons of 0.5, Fit "Close" (3 / 2 / 3), dart lengths 4 / 6, seam allowance
0.625 in, no sleeve, no collar, no pocket.

| File | Steps | Differs from | What is different in the file |
|---|---|---|---|
| `blouse-base.dxf` | none | - | blocks BLOUSE, NECKSNG1, DART1; 29 text lines |
| `blouse-neckline-vneck.dxf` | Neckline: V-Neck | base | NECKSNG2 for NECKSNG1; "Neckline = V-Neck", "Neckline Depth = 5" (the program sets the depth itself) |
| `blouse-darts-french.dxf` | Darts: French | base | DART2 for DART1; "Darts = French" |
| `blouse-yoke-square.dxf` | Yokes: Square | base | extra block YOKE1; "Yoke = Square" |
| `blouse-closure-double.dxf` | Closures: Double Breasted | base | NECKDBL1 for NECKSNG1; "Closure = Double Breasted" |
| `blouse-length-30.dxf` | CB/Neck to Hem Length: 30 | base | **only** the text "Finished Length = 30"; the sketch is the same |
| `blouse-seam-allowance-1in.dxf` | Seam Allowances: 1 in | base | **only** the text "Seam Allowance = 1" |
| `blouse-sleeve-full.dxf` | Sleeve panel: Full | base | blocks FULL4, NOCUFF4 (each inserted twice); "Sleeve Style = Full", "Sleeve Cap Height = 0", "Sleeve Length = Bracelet" |
| `blouse-sleeve-full-cuff-barrel.dxf` | Sleeve: Full, Cuffs: Barrel | sleeve-full | BARREL4 for NOCUFF4; "Sleeve Cuff = Barrel", "Finished Cuff Width = 2" |
| `blouse-collar-straight.dxf` | Collar panel: Straight | base | COLLARSNG1 for NECKSNG1; five "Collar ..." lines |
| `blouse-upper-patch-pocket.dxf` | Pocket panel: Upper Pockets > Patch | base | block POCKET1; "Upper Pocket Style = Patch", "... Height = 5", "... Width = 4" |
| `coat-base.dxf` | category Coats (Darted Classic, as it comes up) | base | blocks JACKET, SKIRT1; "Garment Type = Coat", "Style = Darted Classic", no "Yoke" line, eases 6 / 3 / 6 |
| `jacket-base.dxf` | category Jackets (Darted Classic) | coat | same geometry; "Garment Type = Jacket", eases 4 / 2.5 / 4 |

### Dresses, jumpsuits, sheaths, pants, skirts

The "base" of each is that category as it comes up on a fresh start (click the category, then the
blue "i"). There is no file for Accessories: see below.

| File | Steps | Differs from | What is different in the file |
|---|---|---|---|
| `dress-base.dxf` | category Dresses (Bodice, Jewel, Side/Waist, Waist Length, straight darted skirt) | - | blocks BODICE, SKIRT1, WAISTLINE, WAISTDARTS, WAISTDART1, SNGNECK1; "Garment Type = Dress"; "Skirt Style =" left empty |
| `dress-skirt-circle.dxf` | Dresses > Skirt part: Silhouette Circle | dress-base | CIRCLE for SKIRT1, no WAISTDARTS; "Skirt Style = Circle" |
| `dress-dropwaist-skirt-flared.dxf` | Dresses > Bodice: Drop Waist, then Skirt part: Flared | dress-base | blocks BODICE, SNGNECK1, DROPSKIRT2, DROPDART1, DROPWAISTLINE; "Length = Drop Waist", "Skirt Style = Flared", "Flare = 5"; no "Skirt Hemline Sweep" line |
| `jumpsuit-base.dxf` | category Jumpsuits (Bodice, Slacks) | - | BODICE, SLACKS, ...; "Garment Type = Jumpsuit"; "Pant Style =", "Pant Darts =", "Pant Length =" empty |
| `jumpsuit-pants-trousers-capri.dxf` | Jumpsuits > Pants part: Trousers, then length Capri | jumpsuit-base | TROUSERS for SLACKS; "Pant Style = Trousers", "Pant Length = Capri" |
| `sheath-base.dxf` | category Sheaths (Sheath) | - | STYLE1, SWEEP1, DART1, SNGNECK1; "Garment Type = Sheath" |
| `sheath-flare-10.dxf` | Flare: 10 | sheath-base | SWEEP2 for SWEEP1; extra line "Flare = 10" |
| `pants-base.dxf` | category Pants (Slacks, Waistband, 2 front / 2 back darts) | - | WAIST1, DART1, PANT1; "Garment Type = Pants". Says "Length = Ankle" although the screen has "Pants" selected |
| `pants-length-capri.dxf` | Lengths: Capri | pants-base | **only** the text "Length = Capri" (the sketch is the same) |
| `pants-waist-elastic.dxf` | Waistline: Elastic | pants-base | WAIST3 for WAIST1; "Waistline = Elastic", "Elastic Width = 1" for "Waistband Width = 1.5" |
| `skirt-base.dxf` | category Skirts (Darts, Button Front, Waistband) | - | SKIRT, SWEEP1, DART1, BUTTON1; "Garment Type = Skirt" |
| `skirt-closure-wrap.dxf` | silhouette Darts clicked, then Closures: Wrap Front | skirt-base | WRAPSWEEP1, WRAPDART1, WRAPWAIST1; "Closure = Wrap Front", button lines gone |

Accessories have no design sheet: on that screen the "Print Design Sheet" button closes the
program (error 438 in its `Error.txt`) and writes nothing.

## The pictures

The demo cannot open any file, so **none of these pictures is the program reading its file back.**

- `NAME.png`: drawn from the DXF by our own script (`../notes/tools/dxfpng.py`), one per file.
- `NAME.cadstd.png` (`blouse-base`, `blouse-sleeve-full-cuff-barrel`, `coat-base`): the DXF
  opened in another program, CadStd Lite 3.7.9 (1 DXF unit = 1 inch), as a check by an
  independent reader. Its own lettering font; the grid and the small axis mark are CadStd's.

## Printed output

PostScript written by the program's "Print Design Sheet" window through wine's PostScript driver
to a file (US Letter), from the same settings as `blouse-base`. These are the program's own
printout of the sheet. The demo prints no pattern pieces.

| File | Print settings |
|---|---|
| `blouse-base.print-full-scale.ps` | Full Scale (1 DXF unit = 1 inch), portrait, Normal lines, colour as drawn (blue) |
| `blouse-base.print-fit-landscape-black-bold.ps` | Fit to Paper, landscape, "All to Black", line weight Bold |

`*.ps.png` beside each is Ghostscript's picture of that PostScript file (75 dpi).

## Hooded rain cape

These files were made during the filmed take.
Start with the demo's fixed **Sample Measurements**. Under **Coats > Torso**, choose
**Cape**, leave the **Jewel** neckline, set the back neck-to-hem length to **38 in**,
choose **Front Zipper**, and set **Fit Options** to **Loose** with chest, waist, and
hip ease of **12 / 9 / 12 in**. Under **Collar**, choose **Hood**. Set the global
seam allowance to **0.75 in**. The sheet reports a **2 in** hem allowance. The
other settings stayed at their defaults.

| File | Contents | Reopened picture |
|---|---|---|
| rain-cape.dxf | AutoCAD R11/R12 (`AC1009`) file written by **Print Design Sheet** as `DesignFile.dxf`. The `COLLARZIP6` and `CAPE` blocks draw the hood, front opening, and two marks at the hand openings. There are 26 text records. | DXF rendered with the workshop viewer |
| rain-cape.ps | The same sheet printed as `CAPE.PS` through **PSFile**, **Fit to Paper**, portrait US Letter, normal line weight, in blue. One page. | PostScript reopened in Ghostscript |

The program's heading overlaps the hood in both files and uses the older **2.0**
label. The demo window identifies itself as **2.2**. The demo displays the cutting
pieces in its design window. The cape front and back panels,
hood, and hood dart and seam allowance
are frames from the take. The final Torso view shows the
complete sketch without the overlapping heading.
