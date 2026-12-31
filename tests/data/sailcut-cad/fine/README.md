# Sailcut CAD 1.2.4: fine test drawings

Sailcut CAD (Robert Lainé, Jeremy Lainé), Debian i386 package 1.2.4-1, under Linux. 38 sail definitions that each differ from a parent in one thing, every file format the menus write from each, and 9 rig files: 351 files.

## How they were made

A script of ours wrote each definition with the values below. Sailcut loaded it and wrote it again with **File → Save**, so the `.saildef` here is the program's own output (the values were not typed into its dialogs). The other eight files come from **File → Export 3D** and **File → Export development**. The rigs were built in **View → Rig** with **File → Add sail**, the Name and x, y, z boxes and **Update**, then saved. Sailcut was run in a neutral folder for the rigs, so the source names in them are `/tmp/sails/...`.

Every `.saildef`, `.sail3d` and `.sailrig` was opened again in a fresh or cleared Sailcut and photographed. For the definitions the status line `loaded 'NAME.saildef'` was checked on each picture, for `.sail3d` the file name in the rig panel. Sailcut cannot open DXF, TXT or SP4; those have no picture, but their coordinates were compared with the XML by script (no differences beyond rounding).

## Files of each definition NAME

| File | Menu |
| --- | --- |
| `NAME.saildef` | Save |
| `NAME-3d.sail3d`, `NAME-3d.dxf`, `NAME-3d.txt` | Export 3D: XML, DXF, TXT |
| `NAME-flat.sail3d`, `NAME-flat.dxf`, `NAME-flat.txt`, `NAME-flat.sp4`, `NAME-hand.txt` | Export development: XML, DXF, TXT, Carlson plotter, Hand-plotting |

Pictures in `pictures/`: `NAME.saildef.3d.png` (shaded view, from the front), `NAME.saildef.dev.png` (development), `NAME-3d.sail3d.png` and `NAME-flat.sail3d.png` (rig viewer; flat panels all start at their own origin, so they overlap). `NAME.saildef.turned.png` (azimuth 118 degrees) exists for base, depth, depthmid, kluff, kleech, vertpos, twist, sheet, wing, wing90, and `NAME.saildef.dims.png` (Dimensions dialog) for base, idmark, idutf.

## The base definition

`sailCut` "CROSS", `sailType` "MAINSAIL", `LOA` 4000, `foreI` 3000, `foreJ` 1000, `tackX` 1000, `tackY` 500, `luffL` 2000, `rake` 0, `gaffDeg` 90, `gaffL` 500, `footL` 2000, `leechL` 2500, `luffR` 0, `gaffR` 0, `leechR` 0, `footR` 0, `luffRP` 50, `gaffRP` 50, `leechRP` 50, `footRP` 50, `clothW` 500, `seamW` 10, `leechHemW` 20, `hemsW` 10, `twistDeg` 0, `sheetDeg` 0, `vertpos` 50, `depth` [0, 0, 0], `kluff` [0, 0, 0], `kleech` [0, 0, 0], `sailID` "Base", `nbSections` 3, `nbGores` 3, `nbLuffGores` 1, `dihedralDeg` 168.

Lengths in mm, angles in degrees, round positions and vertpos in %. depth, kluff and kleech are lists for the bottom, middle and top profile (depth 0.1 = 10% of chord).

## Definitions

| NAME | Pair of | What differs, exactly | What it shows | Opened again |
| --- | --- | --- | --- | --- |
| `base` |  | none | 6 panels. The reference for every other row. | yes |
| `luffr` | base | `luffR` 0 → 100 | Luff bulges out. | yes |
| `luffrneg` | base | `luffR` 0 → -100 | Luff hollow. | yes |
| `luffrp` | luffr | `luffRP` 50 → 30 | Maximum of the luff round lower down. | yes |
| `leechr` | base | `leechR` 0 → 100 | Leech bulges out. | yes |
| `footr` | base | `footR` 0 → 100 | Foot bulges down. | yes |
| `footrp` | footr | `footRP` 50 → 30 | Maximum of the foot round nearer the tack. The Dimensions dialog has no box for this value; it was set in the file, and Sailcut kept it. | yes |
| `gaffr` | base | `gaffR` 0 → 50 | Head edge bulges up. | yes |
| `depth` | base | `depth` [0, 0, 0] → [0.1, 0.1, 0.1] | Camber: 3D Z up to 199.69. The front view looks like base; see turned picture and curved seams. | yes |
| `depthmid` | base | `depth` [0, 0, 0] → [0, 0.1, 0] | Middle profile only; Z up to 134.3. | yes |
| `kluff` | depth | `kluff` [0, 0, 0] → [8, 8, 8] | Fuller near the luff; see turned picture. | yes |
| `kleech` | depth | `kleech` [0, 0, 0] → [0.1, 0.1, 0.1] | Leech shape coefficient; see turned picture. | yes |
| `vertpos` | depthmid | `vertpos` 50 → 30 | Middle profile lower. | yes |
| `twist` | base | `twistDeg` 0 → 20 | Top falls off to leeward; see turned picture. | yes |
| `sheet` | base | `sheetDeg` 0 → 20 | Whole sail swung out; see turned picture. The development looks the same as base. | yes |
| `rake` | base | `rake` 0 → 200 | Luff leans. | yes |
| `tackx` | base | `tackX` 1000 → 1500 | Sail moved 500 aft. The development looks the same as base. | yes |
| `cuttwist` | base | `sailCut` "CROSS" → "TWIST" | Seams fan from the foot. | yes |
| `cuthoriz` | base | `sailCut` "CROSS" → "HORIZONTAL" | 5 panels, level seams. | yes |
| `cutvert` | base | `sailCut` "CROSS" → "VERTICAL" | 4 panels, seams parallel to the leech. | yes |
| `cutmitre` | base | `sailCut` "CROSS" → "MITRE" | 11 panels either side of a mitre. | yes |
| `cutrad` | base | `sailCut` "CROSS" → "RADIAL" | 15 radial panels. | yes |
| `radsec4` | cutrad | `nbSections` 3 → 4 | 21 panels. | yes |
| `radgor5` | cutrad | `nbGores` 3 → 5 | 21 panels. | yes |
| `radluf2` | cutrad | `nbLuffGores` 1 → 2 | 15 panels. | yes |
| `jib` | base | `sailType` "MAINSAIL" → "JIB" | Luff follows the forestay. | yes |
| `wing` | cuthoriz | `sailType` "MAINSAIL" → "WING" | Two halves. 23 panel records, 13 of them all zeros (see format notes). | yes |
| `wing90` | wing | `dihedralDeg` 168 → 90 | As wing, halves 90 degrees apart. The development looks like wing. | yes |
| `cloth250` | base | `clothW` 500 → 250 | 11 panels. | yes |
| `cloth100` | base | `clothW` 500 → 100 | 29 panels; the last one, above the peak, is 1402.5 high on 100 cloth. | yes |
| `seam30` | base | `seamW` 10 → 30 | Wider seam allowance. | yes |
| `seam0` | base | `seamW` 10 → 0 | No seam allowance. | yes |
| `leech50` | base | `leechHemW` 20 → 50 | Wider leech hem. | yes |
| `hems50` | base | `hemsW` 10 → 50 | Wider other hems. | yes |
| `idmark` | base | `sailID` "Base" → "A<B> & \"C\" 'D' 1,2" | XML metacharacters, quotes and comma in the name. No view shows the name, so the views equal base; see dims picture. | yes |
| `idutf` | base | `sailID` "Base" → "Voilé Ø Δ" | Non-ASCII name (UTF-8). Views equal base; see dims picture. | yes |
| `fraction` | base | `tackX` 1000 → 1000.123456, `tackY` 500 → 500.000001 | Saved as tackX 1000.12, tackY 500: the program keeps six significant digits. | yes |
| `huge` | base | LOA, foreI, foreJ, tackX, tackY, luffL, gaffL, footL, leechL, clothW, seamW, leechHemW, hemsW all x1000 | Every length x1000; exports use e+06 notation. The shaded view turns white (lighting only). | yes |

## Rigs

| File | Contents, in order | Pair of | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `rig-one.sailrig` | base.saildef, origin 0 0 0, name Base (3D) |  | `pictures/rig-one.sailrig.png` | yes |
| `rig-origin.sailrig` | as rig-one, origin 1700 200 -80. One sail is auto-centred, so the view equals rig-one; the boxes show the numbers | rig-one | `pictures/rig-origin.sailrig.png` | yes |
| `rig-name.sailrig` | as rig-one, name Offset copy | rig-one | `pictures/rig-name.sailrig.png` | yes |
| `rig-3dsail.sailrig` | base-3d.sail3d as a 3D sail (type SAIL3D) | rig-one | `pictures/rig-3dsail.sailrig.png` | yes |
| `rig-flat.sailrig` | base-flat.sail3d as a 3D sail: cut outlines inside a rig | rig-3dsail | `pictures/rig-flat.sailrig.png` | yes |
| `rig-two.sailrig` | base.saildef, jib.saildef, both at 0 |  | `pictures/rig-two.sailrig.png` | yes |
| `rig-order.sailrig` | jib.saildef, base.saildef: the other order | rig-two | `pictures/rig-order.sailrig.png` | yes |
| `rig-moved.sailrig` | jib.saildef at 1700 200 -80, base.saildef at 0 | rig-order | `pictures/rig-moved.sailrig.png` | yes |
| `rig-empty.sailrig` | no sails |  | `pictures/rig-empty.sailrig.png` | yes |

## Not here

- Print output (data sheet, drawing, development as PDF and PostScript) is in `testdata/` for two designs; not repeated for these.
- **View → Patches** is greyed out. Sailcut has no free drawing objects, layers, colours, line styles or text, so there is nothing of those to make.
- Language and window preferences go into `.sailcutrc`, which is not a drawing.
