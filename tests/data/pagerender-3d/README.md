# PageRender3D v1.0 test data

The program is by Michael Abrams and Mindware International (1989). `facet/`, `setup/`, `pictures/` and `anim/`
were saved by the program itself (FS-UAE, A1200). **`hand/` was written by us in a text editor, not saved by the
program.** Format: `../notes/format.md`. Units cm; colours RGB hex.

## hand/  (text we wrote ourselves; each loads)
tri (one 0af triangle), sqred / sqgreen (10x10 square in the z=0 plane, differ only in colour), sqrev (sqred
with the corners in reverse order: loads, invisible from above), ngon6 (hexagon), cube6 (12 cm cube, six colours),
sphtri / cyltri / tettri (one triangle in `spher`, `cyl`, `tetra` coordinates), grid (16 squares of 4 cm, flat),
vgrid (the same standing in the x=0 plane), longq (24x4), bentq (square with one corner lifted 5), pyramid
(square base 10x10, apex 8 up, five colours).

## facet/  (written by the program's `save work as`)
| File | Made from | Command | Facets |
| --- | --- | --- | --- |
| tri_r, sqred_r, sqrev_r, ngon6_r, cube6_r, sphtri_r, cyltri_r, tettri_r | hand/ file | load, save | as source |
| t_ctr_r | a triangle with `center 1 2 3`, `axis 45 30` | load, save | 1 |
| t_empty_r | header only | load, save | 0 |
| sph1 | a box drawn with the mouse (`../try/box1`) | save after `csys spher` | 6 |
| m_move / m_rot / m_stretch | cube6 | move x 5 / rotate z 45 / stretch x 2 | 6 |
| m_paint | cube6 | paint 73b | 6 |
| m_twist | cube6 | twist 3 | 6 |
| m_back | cube6 | erase backs | 3 |
| o_cyc | cube6 | cyclic z 4 | 24 |
| m_mirror | tri | mirror x | 2 |
| m_cyclic | tri | move x 15 (cyclic z 4 refused) | 1 |
| m_array / o_sp | sqred | array 2 2 1 / array spacing y 30, array 1 2 1 | 4 / 2 |
| m_hex / o_hexsp | sqred | array hex 2 / array hex spacing 30, array hex 1 | 19 / 7 |
| m_extr | sqred | extrude 5 | 6 |
| m_subl / m_suba / m_subt | sqred | subdivide facet lines / facet angles / into triangles | 4 / 4 / 2 |
| s_tri | tri | subdivide triangles into triangles | 4 |
| s_long / s_bent | longq / bentq | subdivide long facets / bent facets | 2 / 2 |
| m_merge | sqred + tri | newname a, load tri, newname b, merge a b | 2 |
| p_add | sqred | paint +b, paint +b, paint -r (-> e02) | 1 |
| p_rep | sqred | repro, move z 5, paint 00f | 1 |
| o_axis | tri | rotation axis 90 0, rotate 90 | 1 |
| f_arch / f_crev / f_dome | grid | arch x 1 / crevice x 1 / dome z 4 | 16 |
| f_cone / f_fun | grid | cone 20 / funnel z 2 | 16 |
| f_wave / f_waver | grid | wave x 3 / wave radial 3 10 | 16 |
| f_cyl / f_sph | vgrid | move x 20, cylinder 20 / sphere 20 | 16 |

| e_edit | cube6 | Object Editor: Angles subdivide on the one facet at x=6 (ff0 -> 4 triangles about its middle) | 9 |
| c_cyl8 | a closed 4-point outline drawn with the mouse | Create Object > Cylindrical, 8 sides (lies on the page, centre near 57.7 57.6 57.7) | 32 |

`cube6_r.info` is the Workbench icon the program writes beside a saved file.

## setup/
setup-default (saved before changing anything) and setup-changed (DistOPP, AutoDraw off, Dither 3, Genlock on,
Light natural, page width 400, printer columns 640, observer 30 0 0, icons and centres off, array spacing x 22).
setup-changed was loaded and saved again: identical apart from the name line.

## pictures/  (IFF ILBM, `save iff`): all of cube6, one thing changed from r_fill
r_fill (fill, light More, 800 W, dither 7), r_lines, r_wire, r_outline, r_lightoff, r_natural, r_strange,
r_watt (100 W), r_dither0 (dither off), r_noaxis (no axes or centre marks), r_top, r_side, r_front (views),
r_redblue (red-blue stereo), r_ham (HAM), r_hires (hires interlace 640x400), r_ray (ray traced). All 320x256 unless said.

## opened/
facets-reopened.png: 42 facet files (program-written and hand/), each loaded after an emulator restart and saved
by the program as a picture (labels drop the `_r`). Empty-looking cells (sqrev, tettri, o_axis; f_cyl and f_sph
nearly so) are facets seen from behind. Not in it: sph1, o_hexsp, t_empty_r, grid, vgrid, longq, bentq.
e_edit-reopened.png and c_cyl8-reopened.png: each file loaded after a restart and saved by the program as a
picture.

## anim/
anim1.anim: IFF ANIM, cube6, six frames, 15 degrees about z between them. Plays in the disk's ShowANIM.

## urn (the drawing made in the film, 30 December 2026)
A concrete flower urn: one closed outline of 11 corners drawn with the mouse, turned with Create Object > Cylindrical into
12 sides (120 facets), moved to 0 0 0, stood upright (`rotate z -45`, `rotate y 35.264`), `stretch xyz 5`, painted `ddd`, with
the 12 floor triangles (facets 10, 20 ... 120) painted `741` one at a time with Pk FCT. 57 cm across the bowl, 63 cm high,
foot at z = -33, centre of work at 0 0 0. Background and view are not in the facet file.
- `facet/urn` (`save work as`), `setup/urnset` (`save setup as`, DistOPP 20, background 465),
  `pictures/urnpic` (`save iff as`, the ray traced view, 320x256) and `pictures/urn.png` (the same as PNG).
- `anim/urn.anim` (`anim`, then `rotate x 10`, `save anim` three times, `anim off`); it was not played back.
- `opened/urn-reopened.png`: `facet/urn` loaded into a freshly started program (then `distopp 20`) and saved as a picture.
