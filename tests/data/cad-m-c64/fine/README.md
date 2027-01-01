# CAD-M test drawings (C64), one thing each

Made 31 December 2026 to 1 January 2027 in **CAD-M** by Mike Milroy (Loadstar #64, (C) 1989), VICE 3.9 x64sc with a 1541. `NAME.seq` is the
SEQ display file exactly as CAD-M saved it (the only format it writes), taken off the disk with c1541. `fine.d64` holds all
of them for loading in CAD-M. Coordinates were typed with COORDS: X right, Y up, Z towards the viewer, units as stored
(range 8448). The layout is in `../../notes/format.md`; `../../notes/tools/cadm.py` reads every file here.

`pictures/NAME.png`: the file loaded in a newly started CAD-M, front view (a loaded drawing shows no world box; solid =
the face is towards the viewer, dotted = away). All were opened in one new VICE, one after another, and the name under NAME OF CURRENT FILE was checked for each.
`pictures/NAME-left.png` or `-top.png`: the same turned, for shapes that are flat or unreadable from the front.
A polygon that was entered again is stored with the point it was selected by last (see `drag`).

The name is stored inside the file, so two files that "differ only in one thing" also differ there. `../tri` and the other
files one folder up are the first set and the base of many pairs.

## Objects

| file | contents | differs / note | picture | opened again |
|---|---|---|---|---|
| `empty` | nothing: saved straight after starting | the base of an empty file; 108 bytes | `empty.png` | yes |
| `point` | one polygon of 1 point (2000,1000,500) | a point | `point.png` | yes |
| `line-y` | 2 points (0,-4000,0) (0,4000,0) | `../line2` (the same along X) | `line-y.png` | yes |
| `line-z` | 2 points (0,0,-4000) (0,0,4000); seen end-on from the front | `line-y` | `line-z.png` `line-z-left.png` | yes |
| `line-3d` | 2 points (-3000,-2000,-1000) (1000,2000,3000) | all three coordinates differ | `line-3d.png` | yes |
| `tri-xz` | (-4000,0,-2000) (4000,0,-2000) (0,0,4000); edge-on from the front | plane of the face | `tri-xz.png` `tri-xz-top.png` | yes |
| `tri-yz` | (0,-2000,4000) (0,-2000,-4000) (0,4000,0); edge-on from the front | plane of the face | `tri-yz.png` `tri-yz-left.png` | yes |
| `tri-tilt` | (-3000,-1000,-2000) (3000,-1000,1000) (500,3000,2500) | a sloping face | `tri-tilt.png` | yes |
| `tri-neg` | (-7000,-6000,-5000) (-3000,-6000,-5000) (-5000,-2000,-1000) | negative numbers | `tri-neg.png` | yes |
| `limits` | (-8448,-8448,-8448) (8448,-8448,-8448) (8448,8448,8448) (-8448,8448,8448) | the corners of the world box, the largest values | `limits.png` | yes |
| `tiny` | (0,0,0) (1,0,0) (0,1,0) | the smallest steps: one unit | `tiny.png` | yes |
| `odd` | (1234,-5678,4321) (-8191,255,-256) (4095,127,-129) | uneven values either side of byte boundaries | `odd.png` | yes |
| `collinear` | (-4000,0,0) (0,0,0) (4000,0,0) | a polygon with no area | `collinear.png` | yes |
| `bowtie` | (-3000,-3000,0) (3000,3000,0) (3000,-3000,0) (-3000,3000,0) | crosses itself | `bowtie.png` | yes |
| `warped` | (-3000,-3000,0) (3000,-3000,0) (3000,3000,3000) (-3000,3000,0) | four points not in one plane | `warped.png` `warped-left.png` | yes |
| `pts15` | 15 points on a circle of radius 5000 (point i at angle 360 i/15, rounded) | one polygon | `pts15.png` | yes |
| `pts17` | 17 such points typed | **two** polygons: 16 and 1 | `pts17.png` | yes |
| `pts33` | 33 such points typed | **three** polygons: 16, 16 and 1 | `pts33.png` | yes |

## Primitives

| file | contents | differs / note | picture | opened again |
|---|---|---|---|---|
| `circle-coords` | CIRCLE at 0,0,0 at its starting size (radius 512), then COORDS 3000,2000,0 typed: it had no effect | 16 points | `circle-coords.png` | yes |
| `circle-big` | CIRCLE at (2000,1000,-500), CURSOR held down about 2 s (radius about 980) | a larger circle | `circle-big.png` | yes |
| `circle-left` | CIRCLE at 0,0,0 made in view LEFT | lies in the YZ plane | `circle-left.png` `circle-left-left.png` | yes |
| `circle-add` | the starting circle, then ADDPNT of (-3000,0,0) at point (-512,0,0) | circle of 16 plus a polygon of 1: the 17th point | `circle-add.png` | yes |
| `ellipse` | the starting circle, STRTCH about (-512,0,0) sideways about 2 s | 16 points, 1429 wide and 1024 high | `ellipse.png` | yes |
| `box-xz` | BOX in view TOP from (-3000,0,-1000) to (3000,0,2000) | a rectangle in XZ | `box-xz.png` `box-xz-top.png` | yes |
| `box-yz` | BOX in view LEFT from (0,-1000,-3000) to (0,2000,3000) | a rectangle in YZ | `box-yz.png` `box-yz-left.png` | yes |
| `cyl` | starting circle at (0,0,-2000), CUBE at (-512,0,-2000) to (-512,0,2000) | 18 polygons: a cylinder | `cyl.png` `cyl-left.png` | yes |
| `prism` | `../tri`, then CUBE at A to Z=4000 | 5 polygons | `prism.png` `prism-left.png` | yes |
| `frustum` | square of side 6000 at Z=-3000, CUBE to Z=3000, GROW (CURSOR up about 1 s) before ENTER | 6 polygons, the far end smaller | `frustum.png` `frustum-left.png` | yes |

## Colours, faces and views (the triangle A(-4000,-2000,0) B(4000,-2000,0) C(0,4000,0) of `../tri`)

| file | contents | differs / note | picture | opened again |
|---|---|---|---|---|
| `col2` | drawn with COL 2 active | `../tri` (colour 1), `../col3`, `../colch`; flag a3 | `col2.png` | yes |
| `three-cols` | three small triangles in colours 1, 2, 3, side by side at Y=-3000 | colour is per polygon (file name `3cols`) | `three-cols.png` | yes |
| `face1` | `tri`, then view BACK and 1 FACE | `../tri`: flag 43 for 63 | `face1.png` | yes |
| `face2-front` | `tri`, then 2 FACE (the face already towards the viewer) | `../tri`: flag 73 for 63 | `face2-front.png` | yes |
| `abface-twice` | `tri`, then ABFACE twice | `../tri`: back to 63 (file name `abface2x`) | `abface-twice.png` | yes |
| `view-back` | `tri` drawn while looking from BACK | `../tri`: flag 43 | `view-back.png` | yes |
| `view-left` | the `tri-yz` points typed while in view LEFT | `tri-yz`: compare the flag | `view-left.png` `view-left-left.png` | yes |
| `view-top` | the `tri-xz` points typed while in view TOP | `tri-xz`: compare the flag | `view-top.png` `view-top-top.png` | yes |
| `view-moved` | `tri`, then ROTATE, SLIDE, MAG and CLOCKWS each held about 1 s, then PERS 0 | `../tri`: nothing but the name (file name `viewmoved`) | `view-moved.png` | yes |

## Things done to a polygon

| file | contents | differs / note | picture | opened again |
|---|---|---|---|---|
| `drag` | `tri` selected at A, DRAG to (-2000,-1000,2000) | stored B,C,A, each moved by (2000,1000,2000) | `drag.png` | yes |
| `move1` | `tri` selected at A, MOVE 1 to (-5000,-3000,1000) | stored B,C,A | `move1.png` | yes |
| `reorder` | T1 (-6000,-3000,0) (-2000,-3000,0) (-4000,0,0) then T2, the same 4000 further in X; T1 selected and dragged nowhere | T2 is now stored first, T1 as points 2,3,1 | `reorder.png` | yes |
| `all-move` | (-4000,0,0) (4000,0,0) (0,4000,0) and (4000,0,0) (-4000,0,0) (0,-4000,0); selected at (4000,0,0), ALL, MOVE 1 to (6000,0,2000) | the shared point moved in both | `all-move.png` | yes |
| `delpln-one` | T1 and T2 entered, then DELPLN | only T1 is left: nothing of the deleted polygon stays | `delpln-one.png` | yes |
| `delpln-all` | `tri` entered, then DELPLN | `empty`: nothing is left (file name `delpln-all`) | `delpln-all.png` | yes |
| `fdrag` | T1 and T2, then F DRAG to (1000,2000,3000) with the cursor at 0,0,0 | both stored shifted by that | `fdrag.png` | yes |
| `f0coor` | F0COOR at (1000,2000,3000), then `tri` typed in false coordinates | stored as true ones: typed + origin (file name `f0draw`) | `f0coor.png` | yes |

## Units, colour table, notes, names

| file | contents | differs / note | picture | opened again |
|---|---|---|---|---|
| `range16896` | range 16896 chosen first, `tri` typed doubled | `../tri`: byte 0x66 = 1, same points | `range16896.png` | yes |
| `range33792` | range 33792 first, typed times 4 | byte 0x66 = 2, same points | `range33792.png` | yes |
| `range67584` | range 67584 first, typed times 8 | byte 0x66 = 3, same points (compare `../tset`, range changed afterwards) | `range67584.png` | yes |
| `dec1` | `tri`, then decimal point XXXX.X | byte 0x65 = 5 | `dec1.png` | yes |
| `dec5` | `tri`, then decimal point .XXXXX | byte 0x65 = 1 | `dec5.png` | yes |
| `newcol-bg` | `tri`, then NEWCOL: background to light green | byte 0x64 (`../tcol` changed colour 1) | `newcol-bg.png` | yes |
| `newcol-23` | `tri`, then NEWCOL: colours 2 and 3 changed | bytes 0x61, 0x62 | `newcol-23.png` | yes |
| `notes2` | `tri`, NOTES with two full lines: `LINE ONE: 0123456789 .,:;!?()+-*/=<>#%&` and `LINE TWO ABCDEFGHIJKLMNOPQRSTUVWXYZ $@` | `../tnotes` | `notes2.png` | yes |
| `longname` | `tri` saved as a 16-letter name, `ABCDEFGHIJKLMNOP` | the whole name field | `longname.png` | yes |

## Several together

| file | contents | differs / note | picture | opened again |
|---|---|---|---|---|
| `merge-twice` | `tri-tilt` merged into an empty drawing twice | two identical polygons in the same place | `merge-twice.png` | yes |
| `many` | `cyl` merged 8 times with F DRAG by 1000 in X between: 144 polygons (file name `many-cyl`) | count byte 0x6A = 147 | `many.png` `many-top.png` | yes |
| `everything` | `three-cols`, `frustum` and `tri-tilt` merged, a point (5000,5000,1000) and a line (-7000,5000,0)-(-3000,7000,-2000) in colour 2, a BOX (-7000,-7000,0)-(-4000,-5000,0) and a small 2 FACE circle at (5000,-5000,0) in colour 3, notes `A BIT OF EVERYTHING` | 14 polygons | `everything.png` | yes |

## Not here, and why

- A drawing with a polygon still being made: SAVE answers `UNENTERED POLYGON`.
- Arcs, splines, text, dimensions, hatching, fills, layers, line styles, symbols, groups: CAD-M has none. An ellipse is a
  stretched circle, an open line is a polygon of two points, MERGE is the nearest thing to a symbol.
- More than one format, exports or plots: CAD-M writes only this file.
- A full drawing of 252 polygons: `many` stops at 144.
- ENCLOS, FOLLOW, CENTER, SKETCH, HIDE, SHOW, DOTS, BNDRY: they change what is shown, not the polygons (from the manual and
  `view-moved`; not saved one by one). DUPLCT, DELPNT, ADDPNT, GROW, TIP, STRTCH are in the first set (`../tri-dup`,
  `../delp`, `../tri-add`, `../tri-grow`, `../tri-tip`, `../strtch`).

## Pictures that come out the same, on purpose

The difference is in the file, not on the screen: `abface-twice`, `face2-front`, `longname`, `range16896`, `range67584` and
(but for the readout or flashing) `range33792`, `notes2`, `view-moved` are all the triangle of `../tri`; so is `newcol-23`
(nothing in it uses colours 2 or 3). `merge-twice` looks like `tri-tilt` (two polygons on top of each other), `empty` like
`delpln-all`, `face1` like `view-back`, and `view-top` / `view-left` seen from their side like `tri-xz` / `tri-yz`.
`point` and `tiny` are a single dot; `many` from above is a solid block.
