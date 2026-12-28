# Wild Things! test files

Made with Wild Things! 1.0 by Wild Ginger Software, Inc. (written by Lisa Shanley, Ph.D.), from
the maker's setup of 2003. The program draws its patterns itself from the chosen style and
sizes; these are the files it writes when Print is clicked. It has no Save command.

- `NAME.LAS`: in `styles/`, `pairs/` and `embroidery/` the program's `Patterns.las` (the pattern pieces); for
  names starting `POCKET-` and `FLAP-` its `pocket.las` (the pocket pieces only).
- `NAME-STYLE.DXF`: its `StyleSheet.dxf` (AutoCAD R12) written at the same moment: maker's name,
  date, settings as text, a sketch. It does not contain the pattern pieces.

All sizes in inches (the coordinates in the files are inches even in centimetre mode), seam allowance 0.375 (the program's only one; it is added outside the
seam line, so a piece measures finished size plus 0.75).

## styles/ : every style at its default settings, no pocket

| Name | Settings | Pieces in the .LAS |
|---|---|---|
| SUNHAT | head 22, brim 4, band 4 | Sun Hat brim, crown, band |
| BERET | head 22, band 4 | Beret band, crown, lower band |
| BASEBALL | head 22, brim 4, band 4 | crown front, side, back; brim; tie |
| VISOR | head 22, brim 4, band 4 | brim, band |
| EARMUFFS | head 22, diameter 5 | ear muff, front and back headband |
| EARWARMERS | head 22, band 4 | one piece |
| SKIHAT | head 22 | one piece with hem |
| RAINHAT | (no settings) | hat, drawstring |
| NEWSBOY | head 22, brim 4, band 4 | crown gore, brim, band |
| EVENINGWRAP | length 50, width 15 | wrap |
| TUNIC | length 25, width 12 | front, back |
| PONCHO | length 35, width 60 | poncho, collar |
| APRON | length 35, width 20 | apron, ties and neck strap |
| SHAWL | length 30, width 15 | shawl |
| CAPE | length 35, width 60 | cape |
| TOTE | H 12, W 15, D 3 | side, bottom and side panel, straps |
| GYM | H 10, W 25, D 3 | side, bottom, top and side panel, straps |
| YOGAMAT | H 20, diameter 4 | bag, bottom, straps |
| WAISTWALLET | H 4, W 7 | wallet, welt opening, straps |
| BACKPACK | H 14, W 16, D 3 | body, flap, bottom and side panel |
| EVENINGBAG | H 6, W 9 | bag, ruffle, strap |
| SHOULDERBAG | H 10, W 12 | body, flap, two straps |
| TRAVELTOTE | H 15, W 25, D 3 | one piece with fold lines |
| DRAWSTRING | H 10, W 7 | bag, lining, drawstring |
| CARRYCASE | H 7, W 3 | case, tab |
| ERGO | H 20, W 10, D 3 | body, panel, front pocket, side pocket, welt, straps |
| CLUTCH | H 6, W 9, D 2 | purse, bottom, strap |
| TIEBAG | H 6, W 9, D 2 | body, bottom panel |
| SLIPPERS | length 9, width 5 | top, bottom |
| BOOTIES | (no settings) | the fixed bootie and sole, sizes S, M, L nested |
| THONGS | length 9, width 5 | bottom, top, loop |

The `-STYLE.DXF` of SLIPPERS and THONGS shows "Finished Length = 35, Finished Width = 60": the
program writes the wrap settings there by mistake (Cape had been used last). The pieces are at
9 x 5.

## pairs/ : one or two settings changed; compare with the named file

| Name | Differs from | In |
|---|---|---|
| SUNHAT-HEAD24 | styles/SUNHAT | Around Head 24 (all three pieces) |
| SUNHAT-BRIM6 | styles/SUNHAT | Brim Depth 6 (brim only) |
| SUNHAT-BAND6 | styles/SUNHAT | Band Height 6 (band only) |
| EARMUFFS-DIAM7 | styles/EARMUFFS | Diameter 7 (muff bigger, headbands shorter) |
| SHAWL-LEN40 | styles/SHAWL | Finished Length 40 |
| SHAWL-LEN40-WID20 | pairs/SHAWL-LEN40 | Finished Width 20 |
| TOTE-HT14 | styles/TOTE | Height 14 |
| TOTE-HT14-WID18 | pairs/TOTE-HT14 | Width 18 |
| CARRYCASE-HT9 | styles/CARRYCASE | Height 9 (tab unchanged) |
| SUNHAT-CM | styles/SUNHAT | Units set to Centimeters: pieces identical (still inches in the file), sheet in cm |
| SLIPPERS-LEN11 | styles/SLIPPERS | Finished Length 11 |
| SLIPPERS-WID6 | styles/SLIPPERS | Finished Width 6 |
| POCKET-PATCH-HT6 | pockets/POCKET-PATCH | pocket Height 6 |
| POCKET-PATCH-WID5 | pockets/POCKET-PATCH | pocket Width 5 |

(The slippers pairs have no DXF: the style sheet does not record footwear sizes.)

## pockets/ : every pocket at Height 4, Width 3 (chosen with the Sun Hat)

`POCKET-X.LAS` without and `POCKET-X-FLAP.LAS` with the Flap box ticked, for PATCH, PLEATED,
CHEVRON, BELLOWS, POUCH, TULIP, ROUND, SLANT, TUCKED, ACCORDIAN, SQUARECARGO.
`POCKET-X-STYLE.DXF` is the sheet written without flap (the sheet never mentions the flap).
The piece in POCKET-PLEATED is labelled "Tucked Pocket" by the program itself.
`FLAP-ONLY.LAS`: the Flap box ticked with No Pocket (left over from a pocket of width 5).

## embroidery/ : the Embroidery Planning screen, with our own pictures

All are the Sun Hat at 22, 4, 4 with a picture of ours, written by the screen's Print Pattern
(`Patterns.las`; no style sheet). The `.LAS` holds the whole picture file and its path in the
program's own folder (`C:\WGWildThings\Embroidery Images\`). The pictures, in `pictures/`:
`star.bmp` (100 x 100, red star outline, blue square at the top left), `block.jpg` (120 x 60),
`tall.bmp` (40 x 120). A new picture is 10 in on its longest side with its corner at (10, 10).

| Name | What is in it |
|---|---|
| EMB-STAR | star.bmp just opened, 10 x 10 |
| EMB-STAR-SCALE50 | the same scaled to 50 %: 5 x 5 at (12.5, 12.5) |
| EMB-STAR-ROT90 | rotated 90 degrees counterclockwise: corner at (20, 10) |
| EMB-STAR-FLIPH | "Flip Horz.": upside down (height -10) |
| EMB-STAR-FLIPV | "Flip Vertical": left to right (width -10) |
| EMB-BLOCK-JPG | block.jpg just opened, 10 x 5 |
| EMB-TALL | tall.bmp just opened, 3.33 x 10 |
| EMB-GROUP | star at 50 % dragged into the crown, grouped with it, group dragged up (nested blocks) |
| EMB-PIECE-MOVED | no picture; crown dragged up (only its insert point differs from styles/SUNHAT) |
| EMB-POCKET | no picture; with a 4 x 3 Patch pocket (all pieces in one file) |

Each was opened again by the program (copied over `Patterns.las`, read-only, Print) and shows
as arranged; the pictures are in `embroidery/screen/`.

## The pictures (`screen/`)

Each file in `styles/`, `pairs/` and `pockets/` was shown again by the program itself after a restart: it was copied over the
program's own `Patterns.las` / `pocket.las` (and `StyleSheet.dxf`), made read-only, something
**else** was chosen on the main screen (Rain Hat, or Sun Hat for RAINHAT; for pockets Sun Hat
with another pocket), and the Print screen was opened, which then shows the file it could not
overwrite. All files were swapped in one after another in one run of the program. The picture is
the PATTERNS (or POCKET) tab and, where there is a DXF, the STYLESHEET tab beside it, reduced
to 60 percent. For `styles/` the pattern tab was also compared pixel by pixel with the screen
at the time of writing.

## printed/

`printed/SUNHAT22.ps` is the program's full-scale print of the Sun Hat at 22 (the same as
`styles/SUNHAT`) on US Letter, portrait, 8 pages (PostScript from the wine printer driver, not
from the program itself), and `printed/SUNHAT22.png` shows the 8 pages.

`python3 -I ../notes/tools/las_read.py */*.LAS` lists every piece with its size and labels.
