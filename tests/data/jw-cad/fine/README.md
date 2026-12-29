# Jw_cad 2.22B for DOS: small pairs

Made by us in Jw_cad 2.22B (jw_software club, 1991-1998). Positions are mm on paper, from the bottom left. `screen/NAME.png` is each drawing opened again after a restart of the program, at 640x480. No names or paths of ours in the files.

Unless said otherwise: A3, 1:100, group 0 layer 0, pen 2, line type 1, and **one line 100,100 to 200,100**. Field numbers are `line.field` of the three settings lines at 200, 400 and 600, field counted from 0. Field 1.18 (drawing time, s) differs in all of them.

## Sheet (partner: BASE.JWC, A3)

SHA0, SHA1, SHA2, SHA4: A0, A1, A2, A4. SH2A, SH3A, SH4A, SH5A: the codes typed as 20, 30, 40, 50. SH10M, SH50M, SH100M: typed as 100, 500, 1000. The sheet was changed after drawing, so the line stays at 100..200 mm. On the largest sheets it's too small to see in the picture.

## Scale (partner: SC100.JWC)

Each is a new drawing with the scale typed, then the line. A new drawing gives all 16 groups the scale that was current, so groups 1 to 15 hold the scale of the file made just before. That's how it is, not a fault.

| File | Typed | Group 0 stored | Groups 1-15 | Floats (`f`) |
|---|---|---|---|---|
| SC100 | - | 100 | 100 | no |
| SC1, SC3, SC4, SC5 | 1, 3, 4, 5 | 1, 3, 4, 5 | 100, 1, 3, 4 | yes |
| SC6 | 6 | 6 | 5 | no |
| SC7_5, SC12_5 | 7.5, 12.5 | 8, 13 | 6, 8 | no |
| SC30000 | 30000 | 30000 | 13 | no |
| SCBACK | 2, then 100 | 100 | 30000 | no |
| SC2TO1 | 2 as numerator (2:1) | 0.5 | 100 | yes |
| FL5ALL | 5, new drawing | 5 | 5 | no |
| FL7_5 | 7.5 | 8 | 100 | no |
| FL2AND75 | 2, new drawing, 7.5 | 8 | 2 | yes |
| FL4_99, FL4_75 | 4.99, 4.75 | 5, 5 | 100 | no |
| FL4_4 | 4.4 | 4.5 | 100 | yes |
| FL1_234 | 1.234 | 1 | 100 | yes |

## Settings (partner: BASE2.JWC)

| File | The one change | Differs in |
|---|---|---|
| PEN3 | current pen 3 | 1.12 |
| LTYPE5 | current line type 5 | 1.13 |
| CURLAY3 | current layer 3 | 1.10, byte 2373 |
| CURGRP2 | current group 2 | 1.10 = 32 |
| GRIDOFF, GRID1_1, GRIDHALF, GRID1_3, GRID1_4 | grid dots off, 1/1, 1/2, 1/3, 1/4 clicked | 1.29 = -1, -2, -3, -4, -5 (BASE2 has 1) |
| GRID5_20 | grid spacing 5 across, 20 up | 1.25, 1.26 (and 1.29 = -2) |

## Dimension settings and things not saved (partner: GRID1_1.JWC, which has 1.29 = -2 like these)

No dimension is drawn; only the setting changed.

| File | Setting | Differs in |
|---|---|---|
| DIMLPEN3, DIMPPEN4 | pen of dimension lines 3, of points 4 | 1.7, 1.8 |
| DIMGAP2 | value's gap from the line 2 mm (was 0.5) | 2.0 |
| DIMEXT5 | extension past the line 5 mm (was 0) | 2.1 |
| DIMARW6 | arrow length 6 mm (was 3) | 2.2 |
| DIMANG25 | arrow angle 25 (was 15) | 2.3 |
| DIMRPOS | R and diameter mark after the value (was before) | 2.4 = 2 |
| DIMZERO1 | trailing zeros "yes 1" (was none) | 2.6 = 1 |
| DIMDEC2 | 2 decimals (was 1) | 2.9 = 2 |
| DIMCOMMA | no thousands comma. **The file also has R mark "none"** | 2.5 = 0, 2.4 = 0 |
| DIMDOT | dots instead of arrows. **Also R mark none, zeros "yes 2"** | 2.7 = 0, 2.4 = 0, 2.6 = 2 |
| DIMUNITM | unit m. **Also R mark none, zeros "yes 2"** | 2.8 = 1, 2.4 = 0, 2.6 = 2 |
| AXIS30ON | axis turned 30 degrees, on | nothing: not saved |
| CHARBOX | texts shown as frames | nothing: not saved |

## Objects, figure and DXF

- FIGSRC.JWC: line 50,50-150,50; circles radius 10 at 70,100 and 120,100; texts `ab cd ef gh` at x 50, 90, 130, 170, y 200; real points at 50,150 60,150 70,150. Different numbers of each: 1 line, 2 arcs, 3 points, 4 texts.
- FIG50.JWC: the same after changing the scale to 1:50. Positions double about the sheet's bottom left, so the texts lie above the sheet and don't show.
- FIGSRC.DXF, FIG50.DXF: exported from them (FIG50 first, then the scale was put back to 100 for FIGSRC.DXF, so it comes from the program's memory, not from a reload).
- FIG1243.JWK: FIGSRC selected and saved as a figure, base point 50,50. `screen/fig1243-jwk-placing.png` shows it loaded and being placed on an empty A4 sheet; only its circles and line are previewed.

No new plot (.plt) files. The DXF files weren't read back.
