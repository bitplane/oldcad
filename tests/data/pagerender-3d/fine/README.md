# PageRender3D v1.0: one of each (1 January 2027)

The program is by Michael Abrams and Mindware International, Barrie, Ontario (1989). Made in the program itself
(FS-UAE, A1200, Kickstart 3.1) with its own `save work as`, `record to`, `save setup as` and `save iff as`.
Format: `../../notes/format.md`. Units cm, colours RGB hex.

**How.** Typed cases start from a small text file with those numbers, loaded, changed by the command shown and
saved by the program (so the saved file is the program's own writing). `draw-*`, `edit-*`, `cube-erased-facet`
and `rec-pick` were done with the mouse. The library shapes and letters are the program's own.

**Reopened.** All files were loaded again after an emulator restart. The picture of each (`pictures/NAME.png`) is the
program's own `save iff`, taken after that load with `ffo off` and `outline on`; `distopp` was chosen per file
(30 to 90; setups use their own). Recorded scripts were run on the cube. Facet and setup files were saved once
more and compared: all equal except the two noted below. Facet pictures show both sides of facets (`ffo off`).

## facet/ (57 files)

| File | What is in it | Pair of / differs | Picture | Reopened |
| --- | --- | --- | --- | --- |
| tri-red | triangle 0 0 0 / 0 10 0 / 10 0 0, f00 | - | tri-red.png | yes |
| tri-green | `paint 0f0` | tri-red: colour | tri-green.png | yes |
| tri-move-x | `move x 5` (centre 5 0 0) | tri-red: position | tri-move-x.png | yes |
| tri-move-neg | `move y -7.5` | tri-red: negative, not whole | tri-move-neg.png | yes |
| tri-move-z | `move z 3.25` | tri-red | tri-move-z.png | yes |
| tri-rot-z90 | `rotate z 90`: (0,0,0) (-10,0,0) (0,10,0) | tri-red | tri-rot-z90.png | yes |
| tri-rot-z-30 | `rotate z -30`: (0,0,0) (5,8.66,0) (8.66,-5,0) | tri-red | tri-rot-z-30.png | yes |
| tri-rot-x90 | `rotate x 90`; the axis turns too: theta 90 phi 270 | tri-red | tri-rot-x90.png | yes |
| tri-stretch-x2 | `stretch x 2` | tri-red | tri-stretch-x2.png | yes |
| tri-stretch-x-1 | `stretch x -1`: corners mirrored, order kept, so the front now faces down | tri-red | tri-stretch-x-1.png | yes |
| tri-stretch-yz | `stretch yz .5` | tri-red | tri-stretch-yz.png | yes |
| tri-mirror-y | `mirror y`: 2 facets, the copy with its corner order turned round | tri-red | tri-mirror-y.png | yes |
| tri-centre-moved | `move ctr x 3`: centre 3 0 0, corners as before | tri-red: centre only | tri-centre-moved.png | yes |
| tri-axis | `rotation axis 45 60` | tri-red: axis only; same picture | tri-axis.png | yes |
| tri-undo | `move x 5`, `undo` | tri-red: same facet; same picture | tri-undo.png | yes |
| centre-axis | the triangle with `center 1.5 -2.25 3`, `axis 30 120` | tri-red: header | centre-axis.png | yes |
| fraction | corners (-7.125,-3.5,0.25) (-1.375,8.625,-0.75) (6.875,-2.062,1.5) | - | fraction.png | yes |
| negative | (-30,-30,-10) (-30,-20,-10) (-20,-30,-10) | - | negative.png | yes |
| large | (0,0,0) (0,100000,0) (1234567,0,0); saved as 1234567.046. **Too large to show: the picture has no triangle** | - | large.png | yes |
| small | (0,0,0) (0,0.001,0) (0.0005,0,0.0015) typed; saved 0.0005 -> 0, 0.0015 -> 0.002. **Too small to see in the picture** | - | small.png | yes |
| polygons | one facet each of 3, 4, 5 and 6 corners: f00, 0f0, 00f, ff0 | - | polygons.png | yes |
| concave | one L-shaped facet of 6 corners (-6,-6) (-6,6) (0,6) (0,0) (6,0) (6,-6), 0ff | - | concave.png | yes |
| colours | 12 squares of 4 cm: f00 0f0 00f ff0 0ff f0f fff 000 888 123 abc 0af | - | colours.png | yes |
| square | 10 x 10 square in z=0, centred on 0 0 0, f00 | - | square.png | yes |
| square-extrude-neg | `extrude -5`: closed box from z=0 to z=+5, 6 facets | square (facet/m_extr is `extrude 5`: z -5..0) | square-extrude-neg.png | yes |
| square-lines-2 | `subdivide facet lines` twice: 16 facets | square | square-lines-2.png | yes |
| many-256 | the same four times: 256 facets | square-lines-2 | many-256.png | yes |
| square-angles-2 | `subdivide facet angles` twice: 12 triangles | square | square-angles-2.png | yes |
| square-rot-y30 | `rotate y 30`; axis 30 0 | square | square-rot-y30.png | yes |
| square-front | `move to front`: centre 23.038 x3 | square | square-front.png | yes |
| square-repro-move | `repro`, `move z 5`: **1 facet**, the copy only; the original is a second object and is not saved | square-repro-merge | square-repro-move.png | yes |
| square-repro-merge | `repro`, `move z 5`, `merge all`: 2 facets, z=0 and z=5 | square-repro-move | square-repro-merge.png | yes |
| square-array-3d | `array spacing z 8`, `x 12`, `y 12`, `array 2 2 2`: 8 facets, x y -11..11, z -4..4 | square | square-array-3d.png | yes |
| square-hex-3 | `array hex spacing 12`, `array hex 3`: 37 facets | square | square-hex-3.png | yes |
| cube | 10 cm cube centred on 0 0 0; facet 1 +x f00, 2 +y 0f0, 3 top 00f, 4 -x ff0, 5 -y 0ff, 6 bottom f0f | - | cube.png | yes |
| cube-erased-facet | Er > Pick Facet on the top: 5 facets, no 00f left (`erase (3)`) | cube: deleted facets are not kept | cube-erased-facet.png | yes |
| cube-twist-neg | `twist -3` | cube | cube-twist-neg.png | yes |
| cube-rot-xyz | `rotate x 45`, `rotate y 35.264` (has `-0` values; saved again after loading they are `0`) | cube | cube-rot-xyz.png | yes |
| edit-move-point | Object Editor > Move Pt, z 1.0, corner (5,-5,5) clicked: it is now (5,-5,6) in all three facets that share it | cube: one number in 3 lines | edit-move-point.png | yes |
| edit-facet-lines | Object Editor > SubDv FCT > Lines on the top facet: 9 facets | cube | edit-facet-lines.png | yes |
| edit-facet-tri | SubDv FCT > Into Tri on the top facet: 7 facets | cube | edit-facet-tri.png | yes |
| edit-facet-long-one | a 24 x 4 strip (00f), SubDv FCT > Long: 2 facets of 12 x 4, the second with its corners in another order | - | edit-facet-long-one.png | yes |
| two-merged | square painted 00f, `move x -6`, named a; the triangle, `move x 2`, named b; `merge a b`. The centre is b's (2 0 0) | - | two-merged.png | yes |
| lib-star-yellow | the program's library star, `paint ff0` | - | lib-star-yellow.png | yes |
| lib-text-AB | library letters A (`move x -5`) and B (`move x 5`), merged: lettering | - | lib-text-AB.png | yes |
| lib-number-19 | library digits 1 and 9, the same way: 55 facets | lib-text-AB | lib-number-19.png | yes |
| everything | a bit of everything: cube `stretch xyz .8` `move x -10`; square `move z -6`; the polygons `move z 7`; star `paint f0f` `move x 10`; letter Z `paint 000` `move y 10`; `merge all` | - | everything.png | yes |
| grid-arch-y | 16 squares of 4 cm, flat, 8c8, `arch y 1` | facet/f_arch (`arch x 1`) | grid-arch-y.png | yes |
| grid-dome-x | 16 squares of 4 cm, flat, 8c8, `dome x 4` | facet/f_dome (`dome z 4`) | grid-dome-x.png | yes |
| grid-wave-y | 16 squares of 4 cm, flat, 8c8, `wave y 2` | facet/f_wave (`wave x 3`) | grid-wave-y.png | yes |
| draw-flat-tri | Create Object > Flat, 3 corners, depth 0: 1 facet; drawn with the mouse on the page (start view), black 000, centre 57.705 57.594 57.739, axis 35.264 225 | - | draw-flat-tri.png | yes |
| draw-flat-slab | 4 corners, depth 3: slab of 6 facets | draw-flat-tri | draw-flat-slab.png | yes |
| draw-flat-8 | an outline of **8** corners, depth 0: the program splits it into a 6-corner and a 4-corner facet | - | draw-flat-8.png | yes |
| draw-flat-two | two squares, one inside the other, before the stop button: 2 separate facets in the same plane (no hole) | - | draw-flat-two.png | yes |
| draw-flat-concave | L outline of 6 corners, depth 2: 10 four-cornered facets | draw-flat-slab | draw-flat-concave.png | yes |
| draw-cyl-3sides | Create Object > Cylindrical, 3-corner outline, 3 sides: 9 facets | - | draw-cyl-3sides.png | yes |
| draw-cyl-cone | 3-corner outline with one upright side, 8 sides: 24 facets | draw-cyl-3sides | draw-cyl-cone.png | yes |

## script/ (recorded by the program)

| File | What is in it | Pair of / differs | Picture | Reopened |
| --- | --- | --- | --- | --- |
| rec-moves | `move x 5`, `rotate z 45`, `stretch y 2`, `paint 0f0` | - | rec-moves.png | yes |
| rec-semicolon | one line `move x 1 ; move y 2`: kept as one line | rec-append | rec-semicolon.png | yes |
| rec-append | `record to` the same name twice (`move x 1`, then `move y 2`): the second is added after a `^` comment line | rec-semicolon: same result and picture | rec-append.png | yes |
| rec-repeat | `{ rotate z 30 }*3`: kept as typed | - | rec-repeat.png | yes |
| rec-files | `erase all`, `load`, `echo`, `save work as` | - | rec-files.png | yes |
| rec-pick | made with buttons only (Er > Pick Facet, click the top of the cube): `erase (3)` | picture as cube-erased-facet | rec-pick.png | yes |

## setup/

| File | What is in it | Pair of / differs | Picture | Reopened |
| --- | --- | --- | --- | --- |
| setup-base | after `default setup` | - | setup-base.png | yes |
| setup-watts | `watts 500`: Wattage 500.00 | base | setup-watts.png | yes |
| setup-light-off | `light off` | base | setup-light-off.png | yes |
| setup-wire | `dmode wire`: DrawMode wire | base | setup-wire.png | yes |
| setup-distopp | `distopp 50` | base | setup-distopp.png | yes |
| setup-observer | `move obs x 10`: ObservPoint 85 75 75 | base | setup-observer.png | yes |
| setup-background | `paint bg 005`: BackGround 005. Loading it kept the value but **did not recolour the screen** (picture = base); `setup-background-painted.png` is after `paint bg 005` | base | setup-background.png | yes |
| setup-page-width | `page width 200`: Pixels 200 256, and also Dimensions 15.62 18.75, DistOPP 23.72 | base | setup-page-width.png | yes |
| setup-array-spacing | `array spacing z 33` (nothing to see) | base: same picture | setup-array-spacing.png | yes |
| setup-view-top | `view top`: ObservPoint 0.030 0 30. **Loaded and saved again it is 0.021 0.021 30** | base | setup-view-top.png | yes |
| setup-dither | `dither 1` (too fine to see here) | base: same picture | setup-dither.png | yes |

## iff/ (pictures as files)

| File | What is in it | Pair of / differs | Picture | Reopened |
| --- | --- | --- | --- | --- |
| base.iff | the cube, 320x256, 5 bitplanes | - | base-iff.png | yes, same pixels |
| bitplanes1.iff | `bitplanes 1` | base | bitplanes1-iff.png | yes, same pixels |
| bitplanes3.iff | `bitplanes 3` | base | bitplanes3-iff.png | yes; a few pixels differ in the top left corner |
| lace.iff | after `default setup`, `lace on`: BMHD 320x256, shown 320x512 by ffmpeg | base | lace-iff.png | yes, same pixels |
| page-200x128.iff | `bitplanes 5`, `page width 200`, `page height 128`: the file stays 320x256 with the title bar and a small page | base | page-200x128-iff.png | yes; shading pattern differs |

## Not here, and why

- Animation: `../anim/` has two. Ray traced, stereo, HAM, hires and draw-mode pictures: `../pictures/`.
- The program has no points, lines, curves, text, dimensions, layers, line styles, lights or materials to save:
  only coloured facets of 3 to 6 corners, one object per file. Library letters stand in for text.
- `.info` icons written beside each file are Workbench's and are left out.
- X-Specs pictures and printing: no such hardware.
- `facet/` files in `tetra` coordinates: only `../facet/tettri_r`; the meaning of the numbers is not checked.
