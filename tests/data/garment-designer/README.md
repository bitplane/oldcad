# Garment Designer 2.1 test files

Made with the Garment Designer 2.1.2 demo (by Susan Lazear, Cochenille Design Studio). The
demo can't save drawings. What it does save is the list of **custom slopers** (sets of body
measurements), so that is what these are. All the measurements and names are made up by us.

**To use one:** copy it over `Cochenille Data/Custom Sizes` (the file must have exactly that
name, no extension), start the program, choose Size Group **Custom**, choose the sloper in
**Size**, then Sloper > Edit (Ctrl+E).

**Every file was opened again after the program had been restarted.** `screen/` has a
picture of each, under the same name. Decoding: `../notes/format.md`.

All lengths below are inches.

## Simple Fit

`CustomSizes-simple-a` has one sloper, **Test A**: chest 36, waist 28, hip 38, shoulder
width 15, shoulder seam 5, shoulder depth 1.5, back-waist 16, waist to hip 8, arm 23,
armhole depth 7, upper arm 11, wrist 6. These twelve are "the A values".

| file | what is in it | differs from simple-a by |
|---|---|---|
| `CustomSizes-empty` | no slopers (the maker's sample deleted); "Custom" is not offered | |
| `CustomSizes-simple-a` | Test A, the A values | |
| `CustomSizes-simple-chest40` | Test A, chest 40 | one measurement |
| `CustomSizes-simple-name` | Test B, the A values | the name |
| `CustomSizes-two-slopers` | Test A (the A values), then Test B (chest 40, else the same) | a second sloper |
| `CustomSizes-simple-mens` | Test A, the A values, made while Standard Men's 32 was the size on screen | only the three hidden values (7.75, 0.25, 8 instead of 7.125, 1.375, 8.5) |

## Refined Fit

All "Test A" with the A values unless said.

| file | what is in it | differs from refined-plain by |
|---|---|---|
| `CustomSizes-refined-plain` | Refined Fit, every box off | (from simple-a: only the fit) |
| `CustomSizes-refined-highhip` | High Hip Circumference box on, 35 | one optional measurement |
| `CustomSizes-refined-chestfb` | chest F/B box on: front 19, back 17 | one front/back pair |
| `CustomSizes-refined-boxes-off` | High Hip 35 and chest F/B 19/17 typed, then both boxes switched off | the values are kept but not used |
| `CustomSizes-refined-unused-hidden` | saved after pressing "Hide Unused Measurements" | one flag |
| `CustomSizes-refined-to-simple` | chest F/B 19/17, then "Switch To Simple Fit" | a Simple-Fit sloper that still holds the pair |

`CustomSizes-refined-full` has one sloper, **Test R**, with every box on:

| measurement | total or average | front / back or left / right |
|---|---|---|
| chest | 36 | 19 / 17 |
| waist | 29 | 14 / 15 |
| hip | 39 | 19 / 20 |
| high hip | 35 | 17 / 18 |
| shoulder width | 15 | 14.5 / 15.5 |
| upper chest width | 13 | 12.5 / 13.5 |
| shoulder seam | 5 | 4.875 / 5.125 |
| shoulder depth | 1.5 | 1.375 / 1.625 |
| high shoulder to bust | 10 | 9.75 / 10.25 |

and bust span 7, back-waist 16, waist to hip 9, waist to high hip 4.5, waist to knee 23, arm
22.5, armhole depth 6, upper arm 11.5, wrist 6.5.

`CustomSizes-refined-full-chest38` is the same with chest 38, front 20, back 18.

## Odd one

`CustomSizes-noname`: a sloper with an **empty name**. It is Standard Misses 6 with the chest
changed to 35, saved by pressing OK in "Save Sloper As:" with nothing typed. The Size list
shows a blank line.

## Reports and graphics: nothing comes out

The Generate menu makes text reports and pixel-per-stitch graphics, but the demo can send none
of them out: Edit > Copy, File > Save and File > Print are grey with each of these windows in
front, text can't be selected, and the clipboard stays empty after Ctrl+C (checked by listing
its formats). So there are **no exported files**.

`screen/pullover-*.png` are **screenshots** (not files the program wrote) of those windows for
one garment of ours, so their numbers can be checked against a drawing or a sloper later:
Standard Misses 6; Top, Basic, Average, Sloped; Neck Group V (Neck Style High); Set-In
Standard, Standard armhole, Tapered, Short sleeve; Standard Bands neck 1, hip 2, wrist 1;
header Project "Test pullover"; Yarn Data "Test wool", needle 8, tension 6, 1000 stitches =
100 yards = 2 ounces; the demo's fixed gauge 5 x 7.

| file | window |
|---|---|
| `pullover-shaping.png` | Shaping Instructions, six screenfuls (left to right, top to bottom; not every line: the Back Left heading and parts between screens overlap or fall outside) |
| `pullover-yarn-bands.png` | Yarn Calculations, the band pages |
| `pullover-summary.png` | Project Summary |
| `pullover-info.png`, `pullover-info-end.png` | Information And Recommendations |
| `pullover-chart.png` | Sloper Measurement Chart |
| `pullover-pps.png`, `pullover-band-pps.png` | Pattern and Band Pixel-Per-Stitch Graphics |
| `pullover-layout.png` | Pattern Layout |
