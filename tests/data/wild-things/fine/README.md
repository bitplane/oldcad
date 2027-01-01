# Wild Things! 1.0 test drawings, one of each

Made with Wild Things! 1.0 (Windows), by Wild Ginger Software, Inc., written by Lisa Shanley, Ph.D.
88 drawings here; the first set is in the folders beside this one and is not repeated.
The program has no Save: these are the files it writes when Print is clicked (`Patterns.las`, `StyleSheet.dxf`,
`pocket.las`), renamed. `.LAS` holds the pattern pieces, `-POCKET.LAS` the pocket pieces only, `-STYLE.DXF` the
AutoCAD R12 style sheet (settings and a sketch, no pieces). Embroidery drawings are written by the Embroidery
screen's Print Pattern and have no DXF. Everything was typed or chosen in the program by script.
Units in `.LAS` are inches, also in centimetre mode.

**Opened again:** after a restart every file was copied over the program's own, read-only, something else was
chosen, and Print showed the file. The picture is that screen (pattern, pocket and style sheet tabs side by
side). The pattern view of each matched the view at writing time (two differed by anti-aliasing only; the
style sheet tab differs by a few thousand anti-aliased pixels). All embroidery files matched to the pixel.

Check the numbers: `python3 -B -I ../../notes/tools/check_fine.py` (all agree). `settings.txt` has what was chosen.

The embroidery pictures are ours: `star.bmp`, `tall.bmp` (as in `../embroidery/pictures`), and `mono.bmp`,
`grey.jpg`, `étoile.bmp` and the long-named one in `pictures-in/`. The whole picture file and its path
(`C:\\WGWildThings\\Embroidery Images\\`) are inside the `.LAS`.

## Patterns

| Files (`NAME.LAS` and others) | What is in it | Compare with | Picture | Opened again |
|---|---|---|---|---|
| `SUNHAT-MIN`, `-STYLE.DXF` | SUNHAT: Around Head 7, Brim Depth 1, Band Height 1 (in) | `SUNHAT-MAX`: all three sizes | png | yes |
| `SUNHAT-MAX`, `-STYLE.DXF` | SUNHAT: Around Head 30, Brim Depth 20, Band Height 20 (in) | `SUNHAT-MIN` | png | yes |
| `SUNHAT-HEAD22H`, `-STYLE.DXF` | SUNHAT: Around Head 22.5, Brim Depth 4, Band Height 4 (in) | `../styles/SUNHAT`: head 22 to 22.5 | png | yes |
| `EARMUFFS-MIN`, `-STYLE.DXF` | EARMUFFS: Around Head 7, Diameter 1 (in) | `EARMUFFS-MAX` | png | yes |
| `EARMUFFS-MAX`, `-STYLE.DXF` | EARMUFFS: Around Head 30, Diameter 20 (in) |  | png | yes |
| `SKIHAT-HEAD7`, `-STYLE.DXF` | SKIHAT: Around Head 7 (in) | `../styles/SKIHAT` | png | yes |
| `TOTE-MIN`, `-STYLE.DXF` | TOTE: Height 1, Width 1, Depth 1 (in) | `TOTE-MAX` | png | yes |
| `TOTE-MAX`, `-STYLE.DXF` | TOTE: Height 40, Width 30, Depth 20 (in) |  | png | yes |
| `YOGAMAT-MAX`, `-STYLE.DXF` | YOGAMAT: Height 40, Diameter 20 (in) |  | png | yes |
| `SHAWL-MIN`, `-STYLE.DXF` | SHAWL: Finished Length 10, Width 5 (in) |  | png | yes |
| `PONCHO-MAX`, `-STYLE.DXF` | PONCHO: Finished Length 50, Width 75 (in) |  | png | yes |
| `SLIPPERS-MIN`, `-STYLE.DXF` | SLIPPERS: Finished Length 5, Width 3 (in); sheet shows the last wrap's numbers (program bug) | `SLIPPERS-MAX` | png | yes |
| `SLIPPERS-MAX`, `-STYLE.DXF` | SLIPPERS: Finished Length 15, Width 7 (in); sheet shows the last wrap's numbers |  | png | yes |
| `BERET-BAND6`, `-STYLE.DXF` | BERET: Around Head 22, Band Height 6 (in) | `../styles/BERET` | png | yes |
| `BASEBALL-BRIM6`, `-STYLE.DXF` | BASEBALL: Around Head 22, Brim Depth 6, Band Height 4 (in) | `../styles/BASEBALL` | png | yes |
| `VISOR-HEAD24`, `-STYLE.DXF` | VISOR: Around Head 24, Brim Depth 4, Band Height 4 (in) | `../styles/VISOR` | png | yes |
| `EARWARMERS-BAND6`, `-STYLE.DXF` | EARWARMERS: Around Head 22, Band Height 6 (in) | `../styles/EARWARMERS` | png | yes |
| `NEWSBOY-BAND6`, `-STYLE.DXF` | NEWSBOY: Around Head 22, Brim Depth 4, Band Height 6 (in) | `../styles/NEWSBOY` | png | yes |
| `EVENINGWRAP-LEN40`, `-STYLE.DXF` | EVENINGWRAP: Finished Length 40 (in) | `../styles/EVENINGWRAP` | png | yes |
| `TUNIC-WID18`, `-STYLE.DXF` | TUNIC: Width 18 (in) | `../styles/TUNIC` | png | yes |
| `APRON-LEN40`, `-STYLE.DXF` | APRON: Finished Length 40 (in) | `../styles/APRON` | png | yes |
| `CAPE-WID70`, `-STYLE.DXF` | CAPE: Width 70 (in) | `../styles/CAPE` | png | yes |
| `GYM-DEPTH5`, `-STYLE.DXF` | GYM: Depth 5 (in) | `../styles/GYM` | png | yes |
| `YOGAMAT-DIAM8`, `-STYLE.DXF` | YOGAMAT: Diameter 8 (in) | `../styles/YOGAMAT` | png | yes |
| `BACKPACK-DEPTH5`, `-STYLE.DXF` | BACKPACK: Depth 5 (in) | `../styles/BACKPACK` | png | yes |
| `ERGO-DEPTH5`, `-STYLE.DXF` | ERGO: Depth 5 (in) | `../styles/ERGO` | png | yes |
| `CLUTCH-HT9`, `-STYLE.DXF` | CLUTCH: Height 9 (in) | `../styles/CLUTCH` | png | yes |
| `TIEBAG-WID12`, `-STYLE.DXF` | TIEBAG: Width 12 (in) | `../styles/TIEBAG` | png | yes |
| `WAISTWALLET-HT8`, `-STYLE.DXF` | WAISTWALLET: Height 8 (in) | `../styles/WAISTWALLET` | png | yes |
| `DRAWSTRING-HT14`, `-STYLE.DXF` | DRAWSTRING: Height 14 (in) | `../styles/DRAWSTRING` | png | yes |
| `EVENINGBAG-WID12`, `-STYLE.DXF` | EVENINGBAG: Width 12 (in) | `../styles/EVENINGBAG` | png | yes |
| `SHOULDERBAG-HT14`, `-STYLE.DXF` | SHOULDERBAG: Height 14 (in) | `../styles/SHOULDERBAG` | png | yes |
| `TRAVELTOTE-DEPTH6`, `-STYLE.DXF` | TRAVELTOTE: Depth 6 (in) | `../styles/TRAVELTOTE` | png | yes |
| `THONGS-LEN11`, `-STYLE.DXF` | THONGS: Finished Length 11, Width 5 (in); sheet shows the last wrap's numbers | `../styles/THONGS` | png | yes |
| `POCKET-PATCH-2X2`, `-STYLE.DXF` and `-POCKET.LAS` | SUNHAT + Patch pocket: Around Head 22, Brim Depth 4, Band Height 4, Pocket Height 2, Pocket Width 2 (in) | `../pockets/POCKET-PATCH` | png | yes |
| `POCKET-PATCH-15X15`, `-STYLE.DXF` and `-POCKET.LAS` | SUNHAT + Patch pocket: Around Head 22, Brim Depth 4, Band Height 4, Pocket Height 15, Pocket Width 15 (in) | `../pockets/POCKET-PATCH` | png | yes |
| `POCKET-PATCH-4H5X3H5`, `-STYLE.DXF` and `-POCKET.LAS` | SUNHAT + Patch pocket: Around Head 22, Brim Depth 4, Band Height 4, Pocket Height 4.5, Pocket Width 3.5 (in); **drafted 4 x 4** (halves round to even) | `../pockets/POCKET-PATCH`: gives a 4 x 4 pocket | png | yes |
| `POCKET-PATCH-WID5-FLAP`, `-STYLE.DXF` and `-POCKET.LAS` | SUNHAT + Patch pocket with Flap: Around Head 22, Brim Depth 4, Band Height 4, Pocket Height 4, Pocket Width 5 (in) | `../pockets/POCKET-PATCH-FLAP`: width | png | yes |
| `CM-SUNHAT`, `-STYLE.DXF` | SUNHAT: Around Head 60.28, Brim Depth 10, Band Height 10 (cm); band and brim drafted as 4 in | `CM-SUNHAT-BAND14` | png | yes |
| `CM-TOTE`, `-STYLE.DXF` | TOTE: Height 30, Width 40, Depth 5 (cm); drafted 12 x 16 x 2 in, sheet says width 41 |  | png | yes |
| `CM-SHAWL`, `-STYLE.DXF` | SHAWL: Finished Length 100, Width 30 (cm); drafted 39 x 12 in, sheet says length 99 |  | png | yes |
| `CM-SLIPPERS`, `-STYLE.DXF` | SLIPPERS: Finished Length 25, Width 10 (cm); drafted 10 x 4 in, sheet shows the last wrap's numbers |  | png | yes |
| `CM-POCKET-PATCH`, `-STYLE.DXF` and `-POCKET.LAS` | SUNHAT + Patch pocket: Around Head 55.78, Brim Depth 10, Band Height 10, Pocket Height 10, Pocket Width 8 (cm); pocket drafted 4 x 3 in |  | png | yes |
| `CM-SUNHAT-BAND14`, `-STYLE.DXF` | SUNHAT: Around Head 60.28, Brim Depth 10, Band Height 14 (cm); band drafted as 6 in, sheet says 15 | `CM-SUNHAT`: band | png | yes |
| `POCKET-PATCH-6H5X5H5-FLAP`, `-STYLE.DXF` and `-POCKET.LAS` | SUNHAT + Patch pocket with Flap: Around Head 22, Brim Depth 4, Band Height 4, Pocket Height 6.5, Pocket Width 5.5 (in); **drafted 6 x 6** (halves round to even) |  | png | yes |

## Embroidery Planning (all on the Sun Hat at 22, 4, 4)

| Files (`NAME.LAS` and others) | What is in it | Compare with | Picture | Opened again |
|---|---|---|---|---|
| `EMB-BASE` | No picture: the Sun Hat as Embroidery Planning writes it | `../styles/SUNHAT` | png | yes |
| `EMB-DELETED` | star.bmp opened, then removed with the Delete key: nothing of it is left | `EMB-BASE` | png | yes |
| `EMB-STAR-ROT30` | star.bmp (10 x 10 in), Rotate: typed 30 | `../embroidery/EMB-STAR` | png | yes |
| `EMB-STAR-ROT45` | Rotate 45 | `EMB-STAR-ROT30` | png | yes |
| `EMB-STAR-ROT30-ROT30` | Rotate 30 twice: stored as 60 | `EMB-STAR-ROT30` | png | yes |
| `EMB-STAR-ROT315` | Rotate 315 | `EMB-STAR-ROT45` | png | yes |
| `EMB-STAR-ROT100` | Rotate typed 100: **only turns 180** (stored angle 0, width and height -10) | `EMB-STAR-ROT180` | png | yes |
| `EMB-STAR-ROT135` | Rotate 135 button: only turns 180 | `EMB-STAR-ROT180` | png | yes |
| `EMB-STAR-ROT180` | Rotate 180: angle 0, width -10, height -10 | `../embroidery/EMB-STAR` | png | yes |
| `EMB-STAR-ROT225` | Rotate 225 button: only turns 180 | `EMB-STAR-ROT180` | png | yes |
| `EMB-STAR-ROT270` | Rotate 270 button: only turns 180 | `EMB-STAR-ROT180` | png | yes |
| `EMB-STAR-ROT270-TYPED` | Rotate typed 270: only turns 180 | `EMB-STAR-ROT270` | png | yes |
| `EMB-STAR-ROT90-ROT45` | Rotate 90 then 45: a real 135 | `EMB-STAR-ROT135` | png | yes |
| `EMB-STAR-ROT90-ROT90` | Rotate 90 twice: angle 180 with width and height positive; looks the same as `ROT180`, stored differently | `EMB-STAR-ROT180` | png | yes |
| `EMB-STAR-ROT90-ROT90-ROT90` | Rotate 90 three times: a real 270 | `EMB-STAR-ROT270` | png | yes |
| `EMB-STAR-FLIPBOTH` | Flip Horz. then Flip Vertical: width -10, height -10 (same numbers as `ROT180`) | `EMB-STAR-ROT180` | png | yes |
| `EMB-STAR-STRETCH` | Scale horizontal 150 %, vertical 50 %, Proportional off: 15 x 5 at (7.5, 12.5) | `../embroidery/EMB-STAR` | png | yes |
| `EMB-STAR-SCALE200` | Scale 200 %: 20 x 20 at (5, 5) | `../embroidery/EMB-STAR-SCALE50` | png | yes |
| `EMB-STAR-SCALE5` | Scale 5 %: 0.5 x 0.5 at (14.75, 14.75), a dot in the picture | `EMB-STAR-SCALE200` | png | yes |
| `EMB-STAR-COPY` | Copy Image once: two 10 x 10 stars, 5 in apart, file holds the bitmap twice | `../embroidery/EMB-STAR` | png | yes |
| `EMB-COPY-TWICE` | étoile.bmp at 20 % (2 x 2), copied, the copy copied: at x = 14, 19, 24 | `EMB-STAR-COPY` | png | yes |
| `EMB-STAR-NEGATIVE` | star dragged below and left of the origin: corner near (-9.42, -7.04) | `../embroidery/EMB-STAR` | png | yes |
| `EMB-TWO-STAR-TALL` | star.bmp, then tall.bmp on top (both at (10, 10)) | `EMB-TWO-TALL-STAR`: order only | png | yes |
| `EMB-TWO-TALL-STAR` | tall.bmp, then star.bmp on top | `EMB-TWO-STAR-TALL` | png | yes |
| `EMB-ACCENT` | étoile.bmp, 40 x 40 pixels, 24-bit: a non-ASCII file name in the stored path | `EMB-ACCENT-ROT90` | png | yes |
| `EMB-ACCENT-ROT90` | étoile turned 90: angle 90, corner (20, 10) | `EMB-ACCENT` | png | yes |
| `EMB-ACCENT-ROT90-FLIPV` | turned 90, then Flip Vertical: width negative, angle stays 90 | `EMB-ACCENT-ROT90` | png | yes |
| `EMB-ACCENT-ROT90-FLIPH` | turned 90, then Flip Horz.: height negative | `EMB-ACCENT-ROT90` | png | yes |
| `EMB-ACCENT-FLIPV-ROT90` | Flip Vertical, then 90: same numbers as `ROT90-FLIPV` (a flip is in the picture's own frame) | `EMB-ACCENT-ROT90-FLIPV` | png | yes |
| `EMB-LONGNAME` | a picture with a 56-character name, 30 x 20 pixels: 10 x 6.667 | `EMB-ACCENT` | png | yes |
| `EMB-MONO` | mono.bmp, 16 x 24, 1 bit per pixel: 6.667 x 10 | `EMB-ACCENT` | png | yes |
| `EMB-MONO-ROT90` | mono.bmp turned 90. **It shows blank** on screen and on the Print screen under Wine; the file holds it with angle 90 | `EMB-MONO` | png | yes |
| `EMB-GREY` | grey.jpg, greyscale, 90 x 60: 10 x 6.667 | `../embroidery/EMB-BLOCK-JPG` | png | yes |
| `EMB-GROUP-PICTURES` | star (50 %, moved left) and tall (50 %) grouped: a new block with two pictures, inserted once | `EMB-GROUP-UNGROUPED` | png | yes |
| `EMB-GROUP-PICTURES-MOVED` | the same group dragged right: only the insert point differs (the block is unchanged) | `EMB-GROUP-PICTURES` | png | yes |
| `EMB-GROUP-UNGROUPED` | grouped then ungrouped: pictures loose again, **the group's block stays in the file, not inserted** | `EMB-GROUP-PICTURES` | png | yes |
| `EMB-GROUP-NESTED` | that group and étoile (30 %) grouped again: a block holding a picture and an insert of a block | `EMB-GROUP-PICTURES` | png | yes |
| `EMB-UNGROUP-CROWN` | the Sun Hat crown ungrouped: 2 circles, 6 lines, 1 text loose in the drawing; its block stays | `EMB-BASE` | png | yes |
| `EMB-UNGROUP-CROWN-MOVED` | the loose crown parts box-selected and dragged down: their points change (centre (0, -2.16)) | `EMB-UNGROUP-CROWN` | png | yes |
| `EMB-TWO-PIECES-GROUP` | crown and brim grouped: a block of two inserts (nested blocks, no picture) | `EMB-BASE` | png | yes |
| `EMB-TWO-PIECES-GROUP-MOVED` | that group dragged up: only the insert point differs from its base point | `EMB-TWO-PIECES-GROUP` | png | yes |
| `EMB-ALL` | grey.jpg turned 45, tall.bmp 50 %, étoile 20 % on the brim, star 30 % in the crown |  | png | yes |

## Empty drawing

| File | What is in it | Picture | Opened again |
|---|---|---|---|
| `EMPTY.LAS` | 16 bytes: the `pocket.las` written when the first pocket is chosen, before any pocket was shown | png (a blank page) | yes, as `Patterns.las` |

## What the program has that is not here

- The drawing tools: there are none. No way to draw a line, circle, text, dimension, hatch or symbol, and no
  choice of colour, line style, layer, font or text size. Pieces come only from the styles.
- Booties has no settings (`../styles/BOOTIES` covers it). Rain Hat likewise.
- Rotating, flipping and moving pieces on the Print screen is never written to a file.
- A single loose line of an ungrouped piece can be selected but not deleted ("Please select an image."),
  and dragging it alone did nothing.
- A drawing with hundreds of objects made by hand: not attempted; `ERGO-DEPTH5` is among the larger ones.
- DXF, DWG or plot files of the pieces: the program has no command. PostScript prints are in `../printed/`
  and `../clothesline-apron/`; none were added.
- Seam allowance is fixed at 3/8 in.
