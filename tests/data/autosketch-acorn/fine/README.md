# Fine test drawings: AutoSketch 2.0 for Acorn Archimedes (release 2.0, 3 April 1989)

AutoSketch is by Ben Halpern, Kern Sibbald and John Walker; Archimedes conversion by David Thompson and Mike Somekh (Autodesk). Run in RPCEmu 0.9.5 with RISC OS 4.02.

148 small drawings, one kind of thing in each, and many pairs that differ in one thing. All points were **typed**, so the numbers here are exact (kept as single-precision floats). Unless said: limits 0,0 to 12,9, layer 1, black (7), solid, standard font at height 0.3, three decimals, Snap, Grid and Coords off. The 39 older drawings in `../skd` are not repeated.

| folder | what |
|---|---|
| `skd/` | the program's drawings (type &DE9) |
| `dxf/` | its own DXF of each (&DEA), written straight after saving |
| `slide/` | AutoCAD slide of each (&DEC), of the view in the picture |
| `plot/` | plot to file for an HP 7475 (&DEB, HP-GL), A paper, 1 drawing unit = 1 inch (1021 plotter units in these files). Not for `empty`, `circ_neg`, `d_v_neg`, `l_large`, `l_negative`, `pt_neg`: nothing of them falls on the paper |
| `plotters/` | `mix` plotted to a file for the other plotters: PostScript, Roland DXY 880 (HP-GL), Houston Instrument DMP-56 (DM/PL), Plotmate (BBC mode, A4), Epson FX-80 and HP LaserJet at 75 dpi (raster). The plots of `mix` are cut off at the edge of the paper, through `Front plate` and `7.000` |
| `sprite/` | the screen with `mix` as a RISC OS sprite (&FF9) |
| `dxf-in/` | our own DXF files that were read with Read DXF: the source of the `x_` drawings |
| `pictures/` | each drawing opened again after a restart |

All 148 opened again. A star: the picture and slide were made after Zoom full, because the drawing is larger or smaller than the paper.

`notes/tools/read_skd.py` reads all of them, every check value is right, and `cmp_dxf.py` finds the same objects, layers, colours, line types and texts in the DXF of each.

| file | what is in it | pair of: what differs |
|---|---|---|
| empty | nothing drawn: header only, 682 bytes |  |
| line | line (1,1)-(5,4), layer 1, black, solid | empty: one object |
| l_yellow | colour 2 | line: colour |
| l_green | colour 3 | line: colour |
| l_cyan | colour 4 | line: colour |
| l_blue | colour 5 | line: colour |
| l_magenta | colour 6 | line: colour |
| l_col15 | colour code 15, typed in Settings > Color | line: colour |
| l_hidden | line type Hidden (2) | line: line type |
| l_center | Center (3) | line: line type |
| l_phantom | Phantom (4) | line: line type |
| l_dot | Dot (5) | line: line type |
| l_dashdot | Dashdot (6) | line: line type |
| l_border | Border (7) | line: line type |
| l_divide | Divide (8) | line: line type |
| l_dots | Dots (9) | line: line type |
| l_dash_s2 | Dashed (1), line type scale 2 | `skd/line_dashed`: scale 2 for 0.5 |
| l_layer10 | on layer 10 | line: layer |
| l_2layers | `line`, and (1,5)-(5,8) on layer 2 | line |
| l_2hidden | the same two; layer 1 is current again and layer 2 is hidden | l_2layers: layer 2 off |
| l_reverse | (5,4)-(1,1) | line: direction |
| l_horiz | (1,3)-(5,3) |  |
| l_vert | (3,1)-(3,5) |  |
| l_negative * | (-3,-2)-(-1.5,4.25) |  |
| l_large * | (100000.5,200000.25)-(3000000,4000000) |  |
| l_small * | (1.001,1.0005)-(1.0025,1.0015) |  |
| l_zero | (1,1)-(1,1), no length |  |
| pt_neg * | point (-2.5,-1.25) | `skd/point` |
| pt_two | points (3,3), (4,5) | `skd/point`: one more |
| box_b | box (1,1)-(5,4) |  |
| box_rev | box, first corner (5,4), second (1,1): the same bytes as `box_b` but for junk | box_b: drawn backwards |
| box_red | `box_b` in red | box_b: colour |
| poly4 | polygon (2,2) (6,2) (8,5) (3,6) |  |
| poly5 | polygon with a dent: (2,2) (6,2) (4,3) (6,6) (2,5) |  |
| poly_cross | polygon that crosses itself: (2,2) (6,5) (6,2) (2,5) |  |
| circ_b | circle, centre (4,4), radius 2 |  |
| circ_blue | blue | circ_b: colour |
| circ_dash | dashed | circ_b: line type |
| circ_neg * | centre (-1.5,-2.25), radius 0.25 |  |
| arc_ccw | arc picked (6,2) (4,4) (2,2): centre (4,2), radius 2, 0 to 180 degrees |  |
| arc_cw | picked the other way round, (2,2) (4,4) (6,2): kept the same | arc_ccw: picking order |
| arc_low | (2,2) (4,0) (6,2): 180 to 360 degrees, kept as pi to 0 | arc_cw: lower half |
| arc_cross0 | (4,0) (6,2) (4,4): 270 to 90 degrees, across 0 |  |
| arc_270 | (6,2) (2,2) (4,0): 0 to 270 degrees |  |
| fill4 | Fill Region (2,2) (6,2) (7,5) (2,5) | `skd/fill`: four corners |
| fill4_red | red | fill4: colour |
| fill6 | L shape (2,2) (6,2) (6,4) (4,4) (4,6) (2,6) | fill4: six corners |
| curve3 | curve with 3 points (1,1) (3,4) (5,1): the middle one is kept twice |  |
| curve4 | curve (1,1) (3,4) (5,1) (7,4) |  |
| curve8 | 8 points, x 1 to 8, y 1 and 4 in turn |  |
| curve_shut | closed curve (2,2) (6,2) (6,6) (2,6): the first point was given again |  |
| curve_fram | `curve4` with Frame on | curve4: Frame |
| curve_s20 | `curve4` with 20 drawing segments | curve4: segments |
| t_base | text `TEST123` at (2,3), standard font, height 0.3 |  |
| t_ang90 | angle 90 | t_base: angle |
| t_angneg | angle -30 | t_base: angle |
| t_oblneg | obliquing angle -15 | t_base: slant |
| t_wide05 | width factor 0.5 | t_base: width |
| t_monotxt | font monotxt | t_base: font |
| t_italicc | font italicc | t_base: font |
| t_romanc | font romanc | t_base: font |
| t_2fonts | `TEST123` in monotxt at (2,3) and in romanc at (2,5) | t_monotxt: a second font |
| t_lower | `abc XYZ 0.5,-7 (a+b)/2` at (1,3) |  |
| t_symbols | `45%%d %%p0.1 %%c12 &"@!` at (1,3): degree, plus-minus and diameter codes, kept as typed |  |
| t_two | `TEST123` at (2,3), `SECOND` at (2,2) | t_base: one more |
| t_long * | 93 characters at (1,3), 26.5 units long |  |
| d_h | horizontal dimension (2,2)-(6,2), line at y=4: `4.000` |  |
| d_h_below | (2,4)-(6,4), line at y=2 |  |
| d_h_rev | points picked (6,2), (2,2) | d_h: order |
| d_h_red | red | d_h: colour |
| d_h_dash | line type Dashed in the file, but it is drawn solid | d_h: line type |
| d_h_uneven | (2,2)-(6,3), line at y=5: extension lines of unequal length, `4.000` |  |
| d_h_0dig | 0 digits: `4` | d_h: Units |
| d_h_6dig | 6 digits, (2,2)-(6.123456,2): `4.123456` |  |
| d_h_suff | suffix `cm`: `4.000cm` | d_h: Units |
| d_h_feet * | limits 48 by 36, Architectural 1/8", text height 1.2, (4,4)-(34.125,4), line at y=12: `2'-6 1/8"` |  |
| d_h_t06 | text height 0.6 | d_h: text height |
| d_h_roman | font romans | d_h: font |
| d_h_text | text angle 30, width 1.5, slant 15 were set: dimensions take no notice of them | d_h: text settings |
| d_v | vertical (2,2)-(2,6), line at x=4: `4.000` |  |
| d_v_neg * | vertical (-2,-3)-(-2,-0.5), line at x=-3: `2.500` |  |
| d_al | aligned (2,2)-(6,5), through (3,5): `5.000` |  |
| d_ang45 | lines (2,2)-(7,2) and (2,2)-(6,6), angle dimension `45.000%%d` |  |
| d_ang135 * | lines (2,2)-(7,2) and (2,2)-(-1,5), `135.000%%d` | d_ang45: a wider angle |
| e_moved | `line` moved by (2,1) | line |
| e_copied | `line` and a copy, (2,1) away | line |
| e_erased | `line` erased, (1,5)-(5,8) left: nothing of the erased line is in the file |  |
| e_undone | `line`; a second line was drawn and undone | line: nothing |
| e_prop | `line` made red with Property | line: colour |
| e_rot_box * | `box_b` turned 30 degrees about (1,1) | box_b |
| e_scal_box * | `box_b` scaled from (1,1), second point 4 units away: factor 4.4 | box_b |
| e_str_box | `box_b`, right side stretched by (2,1): (1,1) (1,4) (7,5) (7,2) | box_b |
| e_brk_box | `box_b` broken from (2,1) to (4,1): an open polyline of six points | box_b |
| e_rot_text | `t_base` turned 90 degrees about (2,3) | t_ang90: made by Rotate |
| e_mir_text | `t_base` and its mirror copy about x=6: the text stays readable, at (8.1,3) | t_base |
| e_rot_arc | `arc_ccw` turned 30 degrees about its centre | arc_ccw |
| e_mir_arc | quarter arc centre (2,2) radius 2, 0 to 90 (the start is kept as 360), and its mirror about x=6 |  |
| e_brk_line | `line` without (2,1.75)-(4,3.25) | line |
| e_brk_circ | `circ_b` without the quarter from 0 to 90: now an arc | circ_b |
| e_brk_arc | `arc_ccw` without the part from 45 to 135: two arcs | arc_ccw |
| e_mov_dim | `d_h` moved by (1.5,1) | d_h |
| e_str_dim | `d_h` with its right end stretched by 2: reads `6.000` | d_h |
| e_scal_dim | `d_h` scaled 2.2 times: `8.800`, text height still 0.3 | d_h |
| e_rot_dim | `d_h` turned 30 degrees about (2,2): still a horizontal dimension, `3.464` | d_h |
| f_fillet | lines (1,1)-(5,1) and (1,1)-(1,4), corner rounded, radius 0.5 |  |
| f_chamfer | the same lines, corner cut 0.25 and 0.75 | f_fillet |
| g_one | `line` and a circle centre (8,6) radius 1, grouped |  |
| g_ungroup | the same, ungrouped again | g_one: no group |
| g_moved | the group moved by (1,-0.5) | g_one |
| g_nested | the group of `g_one` with a box (6,1)-(10,3) in an outer group | g_one |
| g_two | two groups: two lines (1,1)-(5,4), (1,2)-(4,4.25); two circles about (8,6), radius 1 and 0.5 |  |
| g_layers | as `g_one`, the circle red on layer 3 | g_one |
| o_fill_cir | red `fill4`, then blue `circ_b` |  |
| o_cir_fill | the circle first, then the fill on top of it. The order is lost in the file: opened again, the circle is on top | o_fill_cir: order |
| a_box_30 * | Box Array, 2 rows 2.5 apart, 3 columns 3 apart, baseline 30 degrees, of a box (6,1)-(8,2) |  |
| a_ring_90 * | Ring Array, 3 items in 180 degrees about (5,5), items turned |  |
| a_ring_cw * | the same clockwise, items not turned | a_ring_90 |
| p_twice | `s_base` (part base 1.5,2.5) inserted at (3,3) and (8,6): two plain lines |  |
| p_group | `g_one` inserted at (2,1): the group comes with it | g_one |
| p_moved | `g_one` inserted at (0,0), then moved by (1,-0.5) | g_moved: came in as a part |
| b_plot | `line` and a plot box (Plot area, A paper, 1 = 1) | line |
| b_clip | `line` and a clip box | b_plot: kind of box |
| s_ortho | Ortho on | line: setting |
| s_coords | Coords on | line: setting |
| s_grid | Grid on, spacing 2, 1.5 | line: setting |
| s_snap | Snap on, spacing 0.25, 0.75 | line: setting |
| s_attach | Attach on | line: setting |
| s_att_end | attach kinds: only End point on | line: setting |
| s_limits | Limits -5,-3 to 25,20 | line: setting |
| s_base | Part base 1.5,2.5 | line: setting |
| s_colour | current colour 4 | line: setting |
| s_ltype | current line type 3 | line: setting |
| s_text | text height 0.5, angle 10, width 2, slant 20 | line: setting |
| s_font | current font monotxt | line: setting |
| s_units | 5 digits, suffix `mm` | line: setting |
| s_curve16 | curve segments 16 | line: setting |
| s_fillet | fillet radius 1.25 | line: setting |
| s_chamfer | chamfer 0.25, 0.75 | line: setting |
| s_prop | Property: color and layer unticked | line: setting |
| s_pick | pick interval 7: not kept in the file | line: nothing |
| s_boxarr | row distance 2.5, column distance 3.5, 5 rows, 6 columns, baseline 30 | line: setting |
| s_ring | centre (3,4), 8 items, clockwise, items not turned | line: setting |
| many300 | 300 circles, radius 0.2, first centre (0.5,0.5), 20 columns and 15 rows 0.55 apart |  |
| mix * | a bit of everything on 4 layers: box, point, red circle with centre lines as a group, green arc across 270 to 0, blue polygon and curve, yellow fill, three dimensions, `PANEL A`, and `Front plate` in romans, height 0.5, slant 15 |  |
| x_open | from `dxf-in/in_open`: open polyline (1,1) (4,1) (4,4) (7,4) |  |
| x_wide | from `dxf-in/in_wide`: open polyline of width 0.3 there, no width here |  |
| x_solid | from `dxf-in/in_solid`: a SOLID became a fill (2,2) (6,2) (7,5) (2,5); an arc centre (4,7) radius 1, 300 to 60 (on layer 10, though the DXF says 1) |  |
| x_accent | from `dxf-in/in_accent`: `caf` + byte E9 at (1,4), and a line of accents at (1,6), height 0.4 (on layer 10, though the DXF says 1). The bytes above 127 are kept in the file and nothing is drawn for them |  |

## Notes
- Names begin with what they are about: `l_` lines, `t_` text, `d_` dimensions, `e_` edited, `g_` groups, `a_` arrays, `p_` parts, `f_` fillet and chamfer, `o_` order, `b_` plot and clip box, `s_` a setting, `x_` from DXF.
- The bytes 0xe4-0x123, 0x19c and 0x210-0x24b of the header, and unused places in dimensions, are old memory and differ between any two files. Leave them out when comparing.
- A plot or clip box is only in the `.skd`: the DXF doesn't have it.
- `s_pick` and `d_h_text` show that a setting is **not** kept or used.
- `dxf-in/in_bulge` (closed polyline with bulges) gave an empty drawing, without a message, so there is no `x_bulge`.

## Not here
- Ellipses, hatches, line widths, layer names, arrowhead kinds, symbols kept as references, 3D: the program has none.
- A text of spaces only: the program keeps nothing.
- Accents can't be typed; `x_accent` got them from a DXF.
- Ring Array by pivot point, Box Array by Fit, other paper sizes, a turned plot, pens other than pen 1.
