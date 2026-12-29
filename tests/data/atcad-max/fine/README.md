# ATcad Max 3.35: one-thing drawings and pairs

Made in ATcad Max 3.35 (Andreas Thiele, A.T.S. Burgwall), FS-UAE, A1200, UAEGFX 1280 x 720,
29 December 2026. Coordinates in mm, Y down, typed at the coordinate readout with grid snap off.
No text, names or paths are stored in any file. `screenshots/NAME.png` shows each `NAME.atc` opened
again after an emulator restart (the status line at the bottom names the file); `rcmirry` and `rcscale`
are shown after Auto Zoom.

What the earlier set in `../` lacked and this one covers: every edit command, layers 2, 6, 8 and 9,
grid and view header fields, number formats, arrow types, the vertical dimension, the two fonts,
a symbol with negative coordinates, and all ten layers in DXF and HPGL.

"base" below is one layer-0 line (100,100)-(200,150). Edit commands used a selection box with
upper-left corner (90,90), or (90,80) for the `rc*` files. "rc" is rectangle (100,100)-(180,160)
plus circle centre (220,130) radius 30.

## Header and view (compare with empty.atc: `0,5,935,495,0,0,2,26,40,0`)

| File | Contents |
| --- | --- |
| empty.atc | Nothing drawn. |
| gridon.atc | Nothing; grid shown. Only field 1 differs (1). |
| grid2_5.atc | Nothing; grid spacing 2.5, grid shown. Differs from gridon.atc in field 2 only. |
| base.atc | The base line. Start-up view and grid bounds. |
| viewzoom.atc | base after Window Zoom (80,80)-(280,180): bounds 280,180,80,80, zoom 5.815, offsets -407,-400. |
| viewpan.atc | base after Normal and a pan from (100,100) to (150,120): offsets 126,80; bounds 615,315. |

## Edits

| File | Contents | Pair with |
| --- | --- | --- |
| moved.atc | base moved by (+20,+40). | base |
| copied.atc | base and a copy 90 lower (appended second). | base |
| mirrorx.atc | base mirrored about x=250. | base |
| rot90.atc | base turned 90 degrees about (90,90). Ends are slightly off (80.00047 and so on). | base |
| scale2.atc | base scaled by 2 about (90,90). | base |
| stretch.atc | Box (150,125)-(210,160) catches the second end only, moved 50 down. | base |
| explline.atc | base exploded: original, then two halves. | base |
| layer5.atc | base moved to layer 5 with Change layer. | base |
| delone.atc | Lines y=100 and y=150 drawn, the second deleted by box. One record. | - |
| rectcirc.atc | rc. The circle's unused fourth value is 60, left over in memory. | - |
| rcrot.atc | rc turned 90 degrees about (90,80). | rectcirc |
| rcscale.atc | rc scaled `2;3` about (90,80). Radius takes the X factor (60). | rectcirc |
| rcmirry.atc | rc mirrored about y=220. Rectangle corners stay in input order (y 340, then 280). | rectcirc |
| rectstr.atc | Rectangle alone; stretch box (150,130)-(200,170) catches one stored corner, moved 50 down. | - |
| circle.atc | Circle (150,130) radius 50 (unused value 160). | - |
| explcirc.atc | That circle exploded at 90 degrees: circle, a zero-length line, four chords. | circle |
| explrect.atc | Rectangle (100,100)-(180,160) on layer 0, exploded with layer 4 active: it stays, four layer-4 lines follow. | - |
| polyclos.atc | Polyline (100,100) (200,100) (150,180) and back to the start: three lines. | - |

## Numbers, layers, text, dimensions, symbols

| File | Contents |
| --- | --- |
| numbers.atc | Line (-100,-50)-(1000.5,250.25); line typed as (.001,.0005)-(1234567,12345.678). Stored `.001`, `5.000001E-04`, and 3000,3000: typed coordinates are limited to +/-3000. |
| layers.atc | Ten lines x 60 to 200, layer n at y = 40 + 20n, n = 0..9. |
| dimh-a1.atc, -a2, -a3 | Horizontal dimension of (100,100)-(200,100), line at y=70, reading 100, arrow type 1, 2, 3. Height 3, width 3, font 2. 98, 100, 102 line records; 96 are identical. |
| dimv.atc | Vertical dimension (100,100)-(100,160), line at x=70, reading 60, arrow type 2. |
| text-f1.atc, text-f2.atc | `AB1` at (100,100), height 8, width 6, font 1 (18 lines) and font 2 (85 lines). |
| sym1.ats | Line (100,100)-(140,100) and circle (120,120) r=10, box (80,80)-(160,150), origin (120,120). **Also holds one type-0 row** of left-over data (see format notes). |
| symins.atc | sym1.ats inserted at (200,150) in a cleared drawing. |

## Exchange files and their way back

| File | Made by | Read back by | Result (reopened, pictured) |
| --- | --- | --- | --- |
| layers.dxf | DXF_Out from layers.atc | DXF_in | layersdx.atc: layers 0,1,0,0,0,5,0,0,0,9 |
| rcscale.dxf | DXF_Out from rcscale.atc | DXF_in | rcscdx.atc: four lines and a circle |
| layers.plt | Plotter from layers.atc | HPGL_In | layershp.atc: layers 1,2,4,3,3,5,6,1,1,1 |

The DXF and PLT files have no picture of their own; the converted drawing is their view.
The PLT holds ESC bytes at its start and end. `.info` and `.uaem` sidecars are left out.
