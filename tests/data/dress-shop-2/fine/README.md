# Dress Shop 2.0: the fine set

Test files made in Dress Shop 2.0 (LivingSoft, DOS, 1994) in DOSBox-X, all from one invented person, TEST. 71 garments, 159 pieces. Inches. The program has no drawing of its own: what it keeps is `USER.DBF` (the measurements) and one HPGL file for each drafted piece.

## The files
- `USER-TEST.DBF`: dBASE III, one record, TEST, as the program wrote it (typed on its screens; the maker's three SAMPLE people were deleted with its Delete command afterwards).
- `USER-TEST-hem24.DBF`: the same, then floor to hem 20 > 24 on the User Setup screen. One field differs (`FDRSHEM`).
- `USER-TEST-cupD.DBF`: the same, then cup size C > D on the Bodice screen. One field differs (`FME09CP`).
- `*.plt`: one piece each, as saved with "Y" when the program had drawn it (never printed, so no page-join marks). HPGL, 1016 units to the inch, true size. The program's own names are `NNNNN_PP.PLT` (garment number, piece number); they are renamed here, contents untouched.
- `pictures/NAME.png`: all pieces of a garment drawn from the files by `../../notes/tools/draw.py` on a grid of inches (heavier every 5): black is the default line type (outline, some fold and guide lines), grey has an HPGL line type, blue is the file's lettering.
- `pictures/NAME-screen.png` (a dozen or so): the program's own drawing of one piece, on the screen after a restart. It shows skirts, pants and bodices turned against the file.

## The person
Body side R, regular fit, seam allowance 0.625, floor to hem 20, date 01/01/27. F front, B back, T total:
1: 5 | 2: F18 B18 | 3: F15 B16 | 4: F19 B17 T36 | 5: F14 B12 T26 | 6: F17 B17 | 7: 10 | 8: 3, cup C | 9: 8 | 10: 9 | 11: 7,7 | 12: 7,7 | 13: 6 | 14: 13 | 15: 23 | 16: 11 | 17: 10 | 18: 11 | 19: 6 | 20: 8 | 21: 4 | 22: F18 B16 T34 | 23: F20 B20 T40 | 24: 8,8 | 25: 8 | 26: 3 | 27: 19 | 28: 32 | 29A: 40,40 | 29: 40 | 30: F13 B15 T28 | 31: 29 | 32: 22 | 33: 20 | 34: 14 | 35: 15 | 36: 13 | 37: 9 | 38: 12 | 39: 55 | 40: 64 | 41: 20.
Round numbers, not a likely body. The old files in `testdata/` used almost the same person with cap height 5.

## How each was drafted
Select Garment > group > style letter > Enter at the welcome box > Enter on every designer menu (the highlighted default) > Enter or PgDn on every question, so seam 0.625, the program's wear ease and its recommendations. Only the change named in a row differs. A symmetrical person: the program offers one side's pieces.

"Opened again": the program was restarted, TEST chosen again, the same garment drafted again, and each new file compared with the first one byte for byte (71 of 71 garments the same). The program has no viewer for a `.plt`, so this is how a saved person is opened again.

The program was made by LivingSoft, Inc.

## Every style once (34), all defaults

| files | what | length x width, in | picture | opened again |
|---|---|---|---|---|
| `blouse-basic-bodice-*.plt`: front, back | Blouses A: bodice (1 dart) Jewel No clos Sleeveless Sq fi; hem 1.000 | 20.02x13.86, 20.25x11.90 | `pictures/blouse-basic-bodice.png` and `-screen.png` | yes, same bytes |
| `blouse-unfitted-shirt-*.plt`: front, back | Blouses B: Blouse Unfitted shirt Jewel No clos Sleev; hem 1.000 | 27.83x14.06, 28.57x13.56 | `pictures/blouse-unfitted-shirt.png` | yes, same bytes |
| `blouse-fitted-shirt-*.plt`: front, back | Blouses C: Blouse Fitted shirt Jewel No clos Sleevel; hem 1.000 | 27.83x13.57, 27.74x12.98 | `pictures/blouse-fitted-shirt.png` | yes, same bytes |
| `blouse-shell-*.plt`: front, back | Blouses D: Blouse Shell Jewel No clos Sleeveless Sq; hem 1.000 | 27.83x13.67, 27.74x12.98 | `pictures/blouse-shell.png` | yes, same bytes |
| `blouse-oversized-*.plt`: front, back | Blouses E: Blouse Oversized Jewel No clos Sleeveless; hem 1.000 | 27.77x15.26, 28.56x14.76 | `pictures/blouse-oversized.png` | yes, same bytes |
| `blouse-princess-bodice-*.plt`: front, back | Blouses F: Prin bod Jewel No clos Sleeveless Sq fin; hem 1.000 | 20.31x15.23, 20.19x13.90 | `pictures/blouse-princess-bodice.png` and `-screen.png` | yes, same bytes |
| `skirt-basic-straight-*.plt`: front, back | Skirts A: Skirt Straight No WB Buttn Front SqHem; hem 2.000, button overlap 2.500, front dart depth 4.000, back dart depth 4.800 | 22.46x15.38, 22.45x12.25 | `pictures/skirt-basic-straight.png` and `-screen.png` | yes, same bytes |
| `skirt-a-line-*.plt`: front, back | Skirts B: Skirt A Line No WB Buttn Front SqHem; hem 2.000, button overlap 2.500 | 22.82x19.57, 22.96x16.26 | `pictures/skirt-a-line.png` | yes, same bytes |
| `skirt-three-tiered-*.plt`: front, waistband | Skirts C: Skirt 3 Tier Fit W Buttn Front SqHem; hem 2.000, waistband width 1.250, button overlap 2.500 | 78.25x26.13, 30.25x3.75 | `pictures/skirt-three-tiered.png` | yes, same bytes |
| `skirt-circle-*.plt`: front | Skirts D: Skirt Circle No WB Zippr Front SqHem; hem 2.000 | 25.48x25.48 | `pictures/skirt-circle.png` and `-screen.png` | yes, same bytes |
| `skirt-box-pleat-*.plt`: front, back, waistband | Skirts E: Skirt Box Plt Fit W Zippr Front SqHem; hem 2.000, waistband width 1.250, front dart depth 4.000, back dart depth 4.800 | 25.35x26.54, 25.47x27.26, 28.06x3.75 | `pictures/skirt-box-pleat.png` and `-screen.png` | yes, same bytes |
| `skirt-knife-pleat-*.plt`: front, waistband | Skirts F: Skirt Knf PltL Knplt Fit W Zippr Front SqHem; hem 2.000, waistband width 1.250 | 20.50x22.63, 28.25x3.75 | `pictures/skirt-knife-pleat.png` and `-screen.png` | yes, same bytes |
| `skirt-wrap-*.plt`: front, back | Skirts G: Skirt Wrap No WB No Cl None SqHem; hem 2.000, front dart depth 4.000, back dart depth 4.800 | 22.46x18.13, 22.45x11.82 | `pictures/skirt-wrap.png` | yes, same bytes |
| `skirt-flared-*.plt`: front, back | Skirts H: Skirt Flared No WB Buttn Front SqHem; hem 2.000, button overlap 2.500 | 23.50x21.97, 24.32x22.72 | `pictures/skirt-flared.png` and `-screen.png` | yes, same bytes |
| `pants-basic-trouser-*.plt`: front, back | Pants A: Pants Bas Trouser No WB Fly Front Ankle N; hem 1.000, front dart depth 4.000, back dart depth 4.923 | 43.42x15.38, 41.18x15.75 | `pictures/pants-basic-trouser.png` and `-screen.png` | yes, same bytes |
| `pants-tapered-jean-*.plt`: front, back | Pants B: Pants Tapered No WB Fly Front Ankle None; hem 1.000, front dart depth 4.000, back dart depth 4.757 | 44.05x14.88, 42.01x14.91 | `pictures/pants-tapered-jean.png` | yes, same bytes |
| `pants-warm-up-*.plt`: front, back | Pants C: Pants WarmUp ElasW No Cl None Ankle None; hem 1.000 | 42.24x14.66, 42.64x16.29 | `pictures/pants-warm-up.png` | yes, same bytes |
| `pants-leggings-*.plt`: front, back | Pants D: Pants Legging ElasW No Cl None Ankle None; hem 1.000 | 41.01x13.58, 41.64x15.19 | `pictures/pants-leggings.png` | yes, same bytes |
| `pants-slack-*.plt`: front, back | Pants E: Pants Slack No WB Fly Front Ankle None; hem 1.000, front dart depth 4.000, back dart depth 4.786 | 43.89x15.13, 41.84x14.81 | `pictures/pants-slack.png` | yes, same bytes |
| `pants-culottes-*.plt`: front, back | Pants F: Pants Culotte No WB Fly Front Ankle None; hem 1.000, front dart depth 4.000, back dart depth 4.923 | 43.41x15.50, 41.18x17.00 | `pictures/pants-culottes.png` | yes, same bytes |
| `dress-basic-sheath-*.plt`: front, back | Dresses A: Dress Sheath Jewel F bttn Sleeveless Sq fi; hem 1.000, button overlap 1.500 | 39.83x31.13, 39.74x13.47 | `pictures/dress-basic-sheath.png` and `-screen.png` | yes, same bytes |
| `dress-basic-shift-*.plt`: front, back | Dresses B: Dress Shift Jewel F bttn Sleeveless Sq fin; hem 1.000, button overlap 1.500 | 39.83x31.13, 39.74x13.47 | `pictures/dress-basic-shift.png` | yes, same bytes |
| `dress-shirt-dress-*.plt`: front, back | Dresses C: Dress Shirt dress Jewel No clos Sleeveless; hem 1.000 | 39.83x13.56, 40.57x13.02 | `pictures/dress-shirt-dress.png` | yes, same bytes |
| `dress-wrap-around-*.plt`: front, back | Dresses D: Dress Wrap around Vee No clos Sleeveless S; hem 1.000 | 39.76x21.50, 39.74x12.97 | `pictures/dress-wrap-around.png` and `-screen.png` | yes, same bytes |
| `dress-a-line-*.plt`: front, back | Dresses E: Dress A Line Jewel F bttn Sleeveless Sq fi; hem 1.000, button overlap 1.500 | 39.83x32.68, 39.74x15.00 | `pictures/dress-a-line.png` | yes, same bytes |
| `dress-shirtwaist-*.plt`: front, back | Dresses F: Dress Shirt waist Jewel No clos Sleeveless | 19.45x13.13, 38.74x12.22 | `pictures/dress-shirtwaist.png` | yes, same bytes |
| `dress-blouson-*.plt`: front, back | Dresses G: Dress Blouson Jewel No clos Sleeveless Sq; hem 1.000 | 43.43x13.59, 43.34x12.96 | `pictures/dress-blouson.png` | yes, same bytes |
| `dress-princess-*.plt`: front, back | Dresses H: Dress Princess Jewel No clos Sleeveless Sq; hem 1.000 | 39.83x15.57, 39.74x14.97 | `pictures/dress-princess.png` | yes, same bytes |
| `outerwear-blazer-fitted-*.plt`: sleeve, front, back | Outerwear A: Outrwr Blzr fitted R Back Jewel None Open 1-Piece; hem 1.000 | 28.80x19.85, 28.21x13.07, 27.76x12.76 | `pictures/outerwear-blazer-fitted.png` | yes, same bytes |
| `outerwear-blazer-unfitted-*.plt`: sleeve, front, back | Outerwear B: Outrwr Blzr unfitted R Back Jewel None Open 1-Pie; hem 1.000 | 28.80x19.85, 28.21x13.06, 28.15x12.82 | `pictures/outerwear-blazer-unfitted.png` | yes, same bytes |
| `outerwear-double-breasted-*.plt`: sleeve, front, back | Outerwear C: Outrwr Blzr Dbl Brst R Back Jewel None F bttn 1-P; hem 1.000, button overlap 4.000 | 28.80x19.85, 60.33x16.51, 27.76x12.75 | `pictures/outerwear-double-breasted.png` | yes, same bytes |
| `outerwear-cape-*.plt`: front, back | Outerwear D: Outrwr Cape Jewel None Open None Sq fin; hem 1.000 | 27.81x18.31, 27.37x18.46 | `pictures/outerwear-cape.png` and `-screen.png` | yes, same bytes |
| `outerwear-vest-fitted-*.plt`: front, back | Outerwear E: Outrwr Vst Fitted Scoop None Open None Sq; hem 1.000 | 21.21x11.84, 20.12x11.72 | `pictures/outerwear-vest-fitted.png` and `-screen.png` | yes, same bytes |
| `outerwear-vest-unfitted-*.plt`: front, back | Outerwear F: Outrwr Vst Unfit Scoop None Open None Sq; hem 1.000 | 21.21x11.84, 20.12x11.72 | `pictures/outerwear-vest-unfitted.png` | yes, same bytes |

## Pairs: one option differs

The bold part is the one change, then the garment to compare with.

| files | what | length x width, in | picture | opened again |
|---|---|---|---|---|
| `blouse-bodice-neck-scoop-*.plt`: front, back | **Necks 2 Scoop instead of 1 Jewel** / blouse-basic-bodice | 19.47x12.55, 20.08x11.11 | `pictures/blouse-bodice-neck-scoop.png` | yes, same bytes |
| `blouse-bodice-neck-vee-*.plt`: front, back | **Necks 4 Vee (depth as recommended, 3 in below jewel); the back is the same as the base** / blouse-basic-bodice | 20.07x14.05, 20.25x11.90 | `pictures/blouse-bodice-neck-vee.png` | yes, same bytes |
| `blouse-bodice-neck-square-*.plt`: front, back | **Necks 5 Square** / blouse-basic-bodice | 20.02x13.86, 20.25x11.90 | `pictures/blouse-bodice-neck-square.png` | yes, same bytes |
| `blouse-bodice-neck-sweetheart-*.plt`: front, back | **Necks 6 Sweetheart** / blouse-basic-bodice | 20.02x13.86, 20.25x11.90 | `pictures/blouse-bodice-neck-sweetheart.png` | yes, same bytes |
| `blouse-bodice-collar-standard-*.plt`: front, back, collar | **Collars 2 Standard: adds a collar piece; front and back the same** / blouse-basic-bodice | 20.02x13.86, 20.25x11.90, 11.30x3.75 | `pictures/blouse-bodice-collar-standard.png` | yes, same bytes |
| `blouse-bodice-collar-mandarin-*.plt`: front, back, collar | **Collars 4 Mandarin: adds a collar piece; front and back the same** / blouse-basic-bodice | 20.02x13.86, 20.25x11.90, 7.69x3.98 | `pictures/blouse-bodice-collar-mandarin.png` | yes, same bytes |
| `blouse-bodice-closure-fbutton-*.plt`: front, back | **Closures 2 Front Button (front is wider)** / blouse-basic-bodice | 20.02x14.43, 20.25x11.90 | `pictures/blouse-bodice-closure-fbutton.png` | yes, same bytes |
| `blouse-bodice-sleeve-dart-*.plt`: sleeve, front, back | **Sleeves 2 Strt wDart: adds a sleeve; the back changes too** / blouse-basic-bodice | 27.86x20.33, 20.02x13.86, 20.25x11.60 | `pictures/blouse-bodice-sleeve-dart.png` | yes, same bytes |
| `blouse-bodice-sleeve-nodart-*.plt`: sleeve, front, back | **Sleeves 3 Strt noDrt: adds a sleeve; the back changes too** / blouse-basic-bodice | 27.15x20.33, 20.02x13.86, 20.25x11.60 | `pictures/blouse-bodice-sleeve-nodart.png` and `-screen.png` | yes, same bytes |
| `blouse-bodice-sleeve-gathered-*.plt`: sleeve, front, back | **Sleeves 5 Gathered: adds a sleeve; the back changes too** / blouse-basic-bodice | 28.28x25.74, 20.02x13.86, 20.25x11.60 | `pictures/blouse-bodice-sleeve-gathered.png` | yes, same bytes |
| `blouse-bodice-sleeve-short-*.plt`: sleeve, front, back | **sleeve length 2 Short instead of 5 Normal Wrist** / blouse-bodice-sleeve-nodart | 14.28x21.15, 20.02x13.86, 20.25x11.60 | `pictures/blouse-bodice-sleeve-short.png` | yes, same bytes |
| `blouse-bodice-sleeve-cuff-elastic-*.plt`: sleeve, front, back | **cuff B Elastic instead of the recommended one** / blouse-bodice-sleeve-nodart | 27.28x20.33, 20.02x13.86, 20.25x11.60 | `pictures/blouse-bodice-sleeve-cuff-elastic.png` | yes, same bytes |
| `skirt-straight-waistband-fitted-*.plt`: front, back, waistband | **Waistbands 2 Fitted: adds the waistband; front and back the same** / skirt-basic-straight | 22.46x15.38, 22.45x12.25, 33.28x3.75 | `pictures/skirt-straight-waistband-fitted.png` | yes, same bytes |
| `skirt-straight-waistband-elastic-*.plt`: front, back | **Waistbands 3 Elastic** / skirt-basic-straight | 24.30x11.75, 24.45x11.75 | `pictures/skirt-straight-waistband-elastic.png` | yes, same bytes |
| `skirt-straight-kickpleat-*.plt`: front, back | **Finishes 2 Kick Pleat (8 x 3): the back file also holds the pleat; front the same** / skirt-basic-straight | 22.46x15.38, 33.58x12.25 | `pictures/skirt-straight-kickpleat.png` | yes, same bytes |
| `skirt-straight-1dart-*.plt`: front, back | **1 dart skirt instead of 2** / skirt-basic-straight | 22.41x15.38, 22.45x12.25 | `pictures/skirt-straight-1dart.png` | yes, same bytes |
| `pants-trouser-waistband-elastic-*.plt`: front, back | **Waistbands 3 Elastic (no closure)** / pants-basic-trouser | 42.25x14.07, 42.69x15.75 | `pictures/pants-trouser-waistband-elastic.png` | yes, same bytes |
| `pants-trouser-capri-*.plt`: front, back | **Length 2 Capri. The program drew the SAME lines as for Ankle/Full for this person: only the lettering differs** / pants-basic-trouser | 43.42x15.38, 41.18x15.75 | `pictures/pants-trouser-capri.png` | yes, same bytes |
| `pants-trouser-knee-*.plt`: front, back | **Length 5 Knee** / pants-basic-trouser | 25.48x15.38, 23.24x15.75 | `pictures/pants-trouser-knee.png` | yes, same bytes |
| `pants-trouser-cuff-*.plt`: front, back | **Finishes: Cuff** / pants-basic-trouser | 45.42x15.38, 43.18x15.75 | `pictures/pants-trouser-cuff.png` | yes, same bytes |
| `outerwear-blazer-neck-vee-*.plt`: sleeve, front, back | **Necks Vee; sleeve and back the same** / outerwear-blazer-fitted | 28.80x19.85, 28.24x13.14, 27.76x12.76 | `pictures/outerwear-blazer-neck-vee.png` | yes, same bytes |
| `outerwear-blazer-vee-notch-*.plt`: sleeve, front, back | **Lapels Notch (on the Vee neck); sleeve and back the same** / outerwear-blazer-neck-vee | 28.80x19.85, 33.00x17.58, 27.76x12.76 | `pictures/outerwear-blazer-vee-notch.png` and `-screen.png` | yes, same bytes |
| `outerwear-blazer-2piece-*.plt`: sleeve, front, back | **Sleeves 2-Piece** / outerwear-blazer-fitted | 25.73x27.22, 28.21x13.07, 27.76x12.76 | `pictures/outerwear-blazer-2piece.png` | yes, same bytes |
| `outerwear-blazer-curve-*.plt`: sleeve, front, back | **Finish Curve; sleeve and back the same** / outerwear-blazer-fitted | 28.80x19.85, 28.21x13.07, 27.76x12.76 | `pictures/outerwear-blazer-curve.png` | yes, same bytes |
| `blouse-bodice-seam0-*.plt`: front, back | **seam allowance 0.000 instead of 0.625: no seam lines outside the sewing line** / blouse-basic-bodice | 19.19x12.63, 19.48x10.54 | `pictures/blouse-bodice-seam0.png` | yes, same bytes |
| `blouse-bodice-ease-bust4-*.plt`: front, back | **wear ease Bust (total) 4.000 instead of 2.500** / blouse-basic-bodice | 20.02x13.95, 20.25x12.44 | `pictures/blouse-bodice-ease-bust4.png` | yes, same bytes |
| `blouse-bodice-left-*.plt`: front, back | **User Setup body side L: pieces lettered L and TEST,Left** / blouse-basic-bodice | 20.02x13.86, 20.25x11.90 | `pictures/blouse-bodice-left.png` | yes, same bytes |
| `blouse-unfitted-shirt-shirttail-*.plt`: front, back | **Finish 2 Shirttail (the Basic Bodice greys it out, so on the Unfitted Shirt)** / blouse-unfitted-shirt | 28.83x13.79, 29.57x13.14 | `pictures/blouse-unfitted-shirt-shirttail.png` | yes, same bytes |
| `pants-trouser-floor6-*.plt`: front, back | **"Enter inches from floor" 6 instead of 1** / pants-basic-trouser | 38.43x15.38, 36.20x15.75 | `pictures/pants-trouser-floor6.png` | yes, same bytes |

## Pairs: one measurement differs

Screen number and name, old > new. Everything else as the base. These were made by changing the number in `USER.DBF` (adding it to every stored copy of it), not by typing it on the screen.

| files | what | length x width, in | picture | opened again |
|---|---|---|---|---|
| `m-bust-plus2-*.plt`: front, back | **4 Bust: front 19 > 20, back 17 > 18, total 36 > 38** / blouse-basic-bodice | 20.02x14.05, 20.25x12.44 | `pictures/m-bust-plus2.png` | yes, same bytes |
| `m-backlength-plus1-*.plt`: front, back | **3 Center Length, back: 16 > 17** / blouse-basic-bodice | 20.02x13.86, 20.21x11.92 | `pictures/m-backlength-plus1.png` | yes, same bytes |
| `m-waist-plus2-*.plt`: front, back | **5 Waist: front 14 > 15, back 12 > 13, total 26 > 28** / skirt-basic-straight | 22.53x15.38, 22.51x12.25 | `pictures/m-waist-plus2.png` | yes, same bytes |
| `m-hip-plus2-*.plt`: front, back | **23 Low Hip: front 20 > 21, back 20 > 21, total 40 > 42** / skirt-basic-straight | 22.40x15.88, 22.32x12.75 | `pictures/m-hip-plus2.png` | yes, same bytes |
| `m-floortohem-plus4-*.plt`: front, back | **41 Floor to hem: 20 > 24 (the measurements of USER-TEST-hem24.DBF)** / skirt-basic-straight | 18.46x15.38, 18.45x12.25 | `pictures/m-floortohem-plus4.png` | yes, same bytes |
| `m-arm-plus2-*.plt`: sleeve, front, back | **15 Overarm Length: 23 > 25** / blouse-bodice-sleeve-nodart | 29.15x20.30, 20.02x13.86, 20.25x11.60 | `pictures/m-arm-plus2.png` | yes, same bytes |
| `m-bicep-plus2-*.plt`: sleeve, front, back | **16 Bicep: 11 > 13** / blouse-bodice-sleeve-nodart | 26.42x20.95, 20.02x13.86, 20.25x11.70 | `pictures/m-bicep-plus2.png` | yes, same bytes |
| `m-inseam-plus2-*.plt`: front, back | **31 Inseam-Floor: 29 > 31** / pants-basic-trouser | 43.75x15.38, 41.43x16.01 | `pictures/m-inseam-plus2.png` | yes, same bytes |

## Things that look odd and are the program's own
- "Unusual bust depth and cap heights" is written on the pieces of most garments with a top: this person's bust depth is large for the cap height. With cap height 5 (the old set) it warned about the sleeve and changed the side seams instead.
- The sheath and shift dresses (default closure Front Button) draw a long thin triangle up from the neck of the front, on the screen too.
- The circle, knife pleat and three-tiered skirts are lettered "TEST,Left" or "L" although the body side is R.
- Default waistband of skirts and pants is None; with a fitted one there is a separate waistband piece.

## Files that are byte for byte the same
A change that does not touch a piece leaves its file identical (the lettering names only the garment and its menu choices):
- the front of `blouse-basic-bodice` and of `m-backlength-plus1` (only the back length changed);
- front and back of `blouse-bodice-sleeve-nodart`, `-sleeve-short`, `-sleeve-cuff-elastic` and `m-arm-plus2` (only the sleeve changes);
- sleeve and back of `outerwear-blazer-fitted` and `outerwear-blazer-curve` (only the front finish changes).

## Reading the files
`python3 ../../notes/tools/ds2read.py FILE.plt` or `USER.DBF`. Checked by script over all of them: every piece's pen-down extent equals the "PIECE LENGTH x WIDTH" in it (0.02 in), seam allowance and bust ease are what was typed, and 52 typed measurements are in all three `USER.DBF`. The reader does not decode the block codes or tell outline from guide line (both are `LT`). See `../../notes/format.md`.

To load a `USER.DBF`: copy it over the program's and use System Menu > Reindex. It shows and drafts, but changes to it may not be saved without the maker's SAMPLE people (`format.md`).

## Not here
- Metric, SuperFit (quarters), character-mode `.PRN` and printer output: character mode and the printers are in `testdata/` one level up.
- Not every option of every style: Boat neck, Straight collar, zippers, Back closures, Shirtmaker sleeve, 3/4 and elbow sleeves, the other cuffs, Clover lapel, Points finish, left/right/back placement and the other pants lengths have no file of their own.
- No screen picture for most garments.
