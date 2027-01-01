# More drawings from Varkon 1.15B for Linux

Small drawings with one thing in each, mostly in pairs that differ in one step, made with Microform AB's Varkon (Örebro, Sweden, 1997, the evaluation edition). They add to the set in `testdata/`. The window calls the program 1.15A.

## How they were made

- All but the drafting ones were typed as programs in MBS (`NAME.MBS`, Latin-1), compiled with the program's `mbsc`, run by Varkon and saved with "Save all". **The `.MBS` is the exact list of what's in a drawing.**
- The `draft_` drawings were drawn and changed from the menus in drafting mode (`-r`).
- `.DXF` (2D export) and `.PLT` (plot file, entire model) were written from Varkon's menus, both with the origin left at 0,0.
- Job names can have 10 characters at most, and no hyphens, so the names have underscores.
- The files hold the time they were made, 1 January 2027, and "Linux 2.0.33 #1", which isn't the real machine.

Each job was opened again in a fresh start of Varkon and left without saving, which changed none of its files. `pictures/NAME.png` is the program's window then. Varkon fits the view to the drawing, so `line_base`, `line_lev5`, `num_neg`, `num_large`, `num_small` and `two_hidden` give the same picture, and so do `order_a` and `order_b`. Positions in drafting mode are comparable, as the view doesn't change.

No unit is set. Angles are in degrees, counterclockwise. Unless it says otherwise: pen 1, level 0, solid.

## Lines and points

| Name | What's in it | Pair of | Differs in | Also | Opened again |
|---|---|---|---|---|---|
| `line_base` | one line 10,10 to 90,40; pen 1, level 0, solid |  |  | DXF, PLT | yes |
| `line_pen2` | the same, `PEN=2` | `line_base` | pen | DXF, PLT | yes |
| `line_dash` | `LFONT=1` (dashed, length 3) | `line_base` | line style |  | yes |
| `line_ddot` | `LFONT=2` (dash-dot) | `line_base` | line style | DXF, PLT | yes |
| `line_dl12` | `LFONT=1,LDASHL=12` | `line_dash` | dash length |  | yes |
| `line_lev5` | `LEVEL=5` | `line_base` | level |  | yes |
| `two_lines` | 10,10-90,40 and 10,40-90,10 |  |  |  | yes |
| `two_hidden` | the same, second line `BLANK=1` | `two_lines` | one line hidden |  | yes |
| `order_a` | those two lines, first in pen 2, then in pen 3 |  |  |  | yes |
| `order_b` | the same lines in the other order: #1 is the falling one in pen 3 | `order_a` | order |  | yes |
| `num_neg` | line -90,-40 to -10,-10 |  |  |  | yes |
| `num_large` | line 1000000,2000000 to 1000800,2000300 |  |  |  | yes |
| `num_small` | line 0.001,0.001 to 0.009,0.004 |  |  |  | yes |
| `num_frac` | line 10.125,10.3333333 to 90.000001,40.7071068 |  |  |  | yes |
| `point_one` | one point at 40,30 |  |  |  | yes |

## Arcs and curves

| Name | What's in it | Pair of | Differs in | Also | Opened again |
|---|---|---|---|---|---|
| `circle` | centre 50,50, radius 20 |  |  | DXF, PLT | yes |
| `arc_30_120` | same centre and radius, from 30 to 120 | `circle` | angles |  | yes |
| `arc_120_30` | typed from 120 to 30. Stored as -240 to 30 | `arc_30_120` | angles swapped |  | yes |
| `arc_300_60` | typed from 300 to 60, across zero. Stored as -60 to 60 | `circle` | angles | DXF, PLT | yes |
| `ellipse` | one conic curve of four pieces: centre 50,50, half axes 40 and 20 |  |  | DXF, PLT | yes |
| `comp_tri` | the sides of `tri_base` joined into one curve in pen 2, the three lines hidden (`blank`) | `tri_base` | joined |  | yes |

## Text. "Gate 12" at 10,10, height 5, width 60, slant 15, font 0, unless it says otherwise

| Name | What's in it | Pair of | Differs in | Also | Opened again |
|---|---|---|---|---|---|
| `text_base` | the text, and a line from 10,5 to 110,5 to give the pictures one size. The same line is in the six below |  |  | DXF, PLT | yes |
| `text_tall` | `TSIZE=12` | `text_base` | height |  | yes |
| `text_wide` | `TWIDTH=100` | `text_base` | width |  | yes |
| `text_up` | `TSLANT=0` | `text_base` | slant |  | yes |
| `text_45deg` | angle 45 | `text_base` | angle |  | yes |
| `text_font1` | `TFONT=1` | `text_base` | font |  | yes |
| `text_pen2` | `PEN=2` | `text_base` | pen |  | yes |
| `text_acc` | `åäö ÅÄÖ é ü`, bytes of Latin-1. é and ü are in the file but aren't drawn |  |  | DXF, PLT | yes |
| `text_empty` | an empty text, and a line from 10,8 to 50,8 |  |  |  | yes |
| `text_long` | 90 characters, `abcdefghij` nine times |  |  |  | yes |
| `text_high` | six texts of 16 characters with the codes 160 to 255, made with `chr`. Only Ä Å Ö ä å ö show |  |  |  | yes |

## Hatches and dimensions

| Name | What's in it | Pair of | Differs in | Also | Opened again |
|---|---|---|---|---|---|
| `hatch_base` | rectangle 10,10 to 70,50 from four lines, hatched at 45 degrees, 5 apart |  |  | DXF, PLT | yes |
| `hatch_0deg` | at 0 degrees | `hatch_base` | angle |  | yes |
| `hatch_gap2` | 2 apart | `hatch_base` | spacing |  | yes |
| `dim_linear` | horizontal dimension from 10,10 to 90,10, text at 45,25 |  |  |  | yes |
| `dim_plain` | the same with `DNDIG=2,DTSIZ=6,DASIZ=4` | `dim_linear` | decimals, text and arrow size |  | yes |
| `dim_diam` | circle at 50,30, radius 20, its diameter with the text at 45,60, and a line from 20,75 to 80,75 |  |  |  | yes |
| `dim_radius` | arc at 50,30, radius 20, 0 to 90, its radius with the bend at 70,52 and the end at 82,52, and a line from 30,65 to 95,65 |  |  | DXF, PLT | yes |
| `dim_angle` | lines from 10,10 to 70,10 and to 55,50, and the angle between them: `adim` at 48,24, alternative 1. The file has 180 to 221.63 degrees, see below |  |  | DXF, PLT | yes |

## Copies and everything

| Name | What's in it | Pair of | Differs in | Also | Opened again |
|---|---|---|---|---|---|
| `tri_base` | a triangle 10,10 40,10 25,35 from three lines (3D job, like the next three) |  |  |  | yes |
| `tri_move` | and a copy moved by 50,10 (`tform_move`, `tcopy`) | `tri_base` | moved copy |  | yes |
| `tri_rot` | and a copy turned 90 degrees about 10,10 | `tri_base` | turned copy |  | yes |
| `tri_mirr` | and a copy mirrored at x = 45 | `tri_base` | mirrored copy |  | yes |
| `many` | 200 lines 6 long, 3 up, from 10i,10j for i 0-19 and j 0-9, pen 1 + j, and 200 circles of radius 2 at 10i+3,10j+6 |  |  | DXF, PLT | yes |
| `all_flat` | point, four lines (pen 2, dashed, dash-dot on level 2), circle in pen 3, arc 30 to 200, hatch with a hole, spline, text of height 6, length and radius dimension, a group `Frame` |  |  | DXF, PLT | yes |

## 3D

| Name | What's in it | Pair of | Differs in | Also | Opened again |
|---|---|---|---|---|---|
| `arc_3d` | 3D job: `arc_3pos` through 20,0,0 - 0,20,10 - -20,0,0. Only x and y count, so it comes out flat with radius 20 |  |  |  | yes |
| `arc_tilt` | a system `TILT` turned 30 degrees about X, and in it a half circle of radius 20 | `arc_3d` | tilted plane |  | yes |

## Drafting mode (`.RIT`, drawn from the menus, no program)

| Name | What's in it | Pair of | Differs in | Also | Opened again |
|---|---|---|---|---|---|
| `draft_line` | one line 10,10 to 90,40 |  |  |  | yes |
| `draft_move` | moved from 0,0 to 20,30 | `draft_line` | move |  | yes |
| `draft_rot` | turned 30 degrees about 10,10 | `draft_line` | rotate |  | yes |
| `draft_copy` | two copies, each 20,30 further. They are a part `COPY` | `draft_line` | copy |  | yes |
| `draft_mirr` | mirrored at x = 100, the first line kept. The new one is in a part `MIRROR` | `draft_line` | mirror |  | yes |
| `draft_del` | the line deleted. Its number is marked as erased | `draft_line` | delete |  | yes |

## Things to know

- **Angle dimension.** With two lines that start at the corner, `dim_angle` holds 180 and 221.63 degrees: the angle opposite the one between the lines. The screen shows the number inside the lines' angle, the arrows on the far side and an arc the long way round. `testdata/dims` looks the same. Alternative 0 is refused.
- **Text** ends in a 0 byte that the length counts.
- In DXF a dashed line has the line type `DSH3` and a dash-dot one `CEN3`.

## Not here

Surfaces, flat faces, coordinate systems by themselves, parts from the library, groups and level names are in `testdata/` already. Its attributes have no line width and no solid fill, so there's none of either. 3D DXF is there for `block` in `testdata/`. Perspective, shading and hidden-line views aren't kept in drawing files.
