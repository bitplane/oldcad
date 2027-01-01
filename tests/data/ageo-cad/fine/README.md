# AGeo-CAD 0.78b: finer test drawings

AGeo-CAD is by João Pedro Falcão Ralha (1996-2000), an Amiga program that turns surveyed points into a terrain grid.
All files were made by us in version 0.78b (FS-UAE, A1200, Kickstart 3.1): points placed by clicking at known map
positions, heights, names and settings typed, then Project > Save. Positions are map metres with Y running downwards,
heights in metres. `scan.iff` is our own picture, used by `background-map`.

The scripts that drove the program are in ../../notes/tools/data/. Each `.Taq` was loaded again after a restart of the program; `pictures/NAME.png` is the screen then (the title bar
names the file). `pictures/NAME-log.png` (and `-log-b`) is a drill hole's log, opened after reloading with Edit Point.
The map shows only positions, heights and marker names, so files that differ in something else (settings, drill
samples) look the same. The ruler and label lettering is a stand-in font (the program wants MagicWB's XEN).

## Points (height = the label beside the point)

| File (`.Taq`) | What is in it | Pair of | Differs in | Pictures | Reopened |
|---|---|---|---|---|---|
| `empty` | New project saved straight after the program started: 0 records (the file still carries 44 zero bytes) |  |  | map | yes |
| `point-base` | one point X 60, Y 60, height 20 | empty | one point | map | yes |
| `point-x` | one point (120,60) h 20 | point-base | X | map | yes |
| `point-y` | one point (60,120) h 20 | point-base | Y | map | yes |
| `point-z` | (60,60) h 21 | point-base | height | map | yes |
| `point-z0` | (60,60) h 0 | point-base | height 0 | map | yes |
| `point-z-decimal` | (60,60) h 20.5 (decimal box, through Edit Point) | point-base | fraction | map | yes |
| `point-z-5000` | 5000 typed; the program keeps 200 (Max Height) | point-base | clamped | map | yes |
| `point-z-negative` | -5 typed with Min Height 0; the program keeps -1 | point-base | below Min Height | map | yes |
| `point-z-negative-min` | Min Height -100, then -5: kept as -5 | point-z-negative | Min Height | map | yes |
| `point-far` | (399,298) h 20, near the far corner | point-base | X, Y | map | yes |
| `points-two` | (60,60) h 20, (120,60) h 40 | point-base | a second point | map | yes |
| `points-two-reversed` | the same two, (120,60) entered first | points-two | order | map | yes |
| `point-moved` | the base point dragged to (120,120) with Move Point | point-base | moved | map | yes |
| `point-edited` | the base point's height changed to 35 with Edit Point | point-base | height | map | yes |
| `point-erased` | points-two with (120,60) erased | points-two | 1 record left | map | yes |
| `points-undo` | points-two after UNDO: the last point gone | points-two | 1 record left | map | yes |
| `points-all-erased` | the base point erased: 0 records, but its 44 bytes are still written | point-base | count 0 | map | yes |
| `many-100` | Max points 300; 100 points, rows of 20: X = 18, 36 ... 360; Y = 24, 52, 78, 106, 132; h = 10 + ((7k + 11j) mod 90), k = column, j = row, from 0. Rows in order. The header still has background-map's picture path (line 1 = 0: not used) |  |  | map | yes |
| `many-200` | the same with 10 rows: Y = 24, 52, 78, 106, 132, 160, 186, 214, 240, 268 | many-100 | 100 more points | map | yes |

## Markers (no height; Z = 0)

| File (`.Taq`) | What is in it | Pair of | Differs in | Pictures | Reopened |
|---|---|---|---|---|---|
| `marker-base` | marker at (60,60) with the name offered, `Marco #1` | empty | one marker | map | yes |
| `marker-x` | marker at (120,60) | marker-base | X | map | yes |
| `marker-name` | marker (60,60) named `Station A` | marker-base | name | map | yes |
| `marker-name-long` | 44 characters typed; the gadget keeps `ABCDEFGHIJKL` (12) | marker-name | longest name | map | yes |
| `marker-name-empty` | name cleared | marker-name | empty name | map | yes |
| `markers-two` | `A` (60,60), `B` (120,60) | marker-base | two | map | yes |
| `marker-erased` | markers-two with `A` erased | markers-two | 1 left | map | yes |
| `marker-moved` | marker-name dragged to (120,120) | marker-name | moved | map | yes |
| `marker-then-point` | marker `A` (60,60), then point (120,60) h 20 |  |  | map | yes |
| `point-then-marker` | the same two, point entered first | marker-then-point | order | map | yes |

## Drill holes (at (240,180) unless said)

| File (`.Taq`) | What is in it | Pair of | Differs in | Pictures | Reopened |
|---|---|---|---|---|---|
| `drill-nosample` | drill hole, name S-00, no sample | empty | one hole | map log | yes |
| `drill-base` | S-00, one sample: 150 cm, `Sand` | drill-nosample | a sample | map log | yes |
| `drill-depth` | sample at 250 cm | drill-base | depth | map log | yes |
| `drill-description` | sample `Clay` | drill-base | description | map log | yes |
| `drill-name` | hole named `BH-7` | drill-base | name | map log | yes |
| `drill-cota` | ground height (Cota) 12 | drill-base | Cota | map log | yes |
| `drill-two-samples` | 150 `Sand`, 300 `Clay` | drill-base | two samples | map log | yes |
| `drill-three-samples` | 150 `Sand`, 300 `Clay`, 450 `Rock` | drill-two-samples | three | map log | yes |
| `drill-type` | sample type set to `Rocha` (rock) instead of `Solo`: **not stored**, only addresses differ | drill-base | type | map log | yes |
| `drill-weathering` | weathering W3 and fracturing F2 set: **not stored** | drill-base | W, F | map log | yes |
| `drills-two` | S-00 (240,180) 150 `Sand`, and S-01 (120,90) 200 `Peat` | drill-base | a second hole | map log log | yes |

## Project settings (the base point, one setting changed in Settings > Project)

| File (`.Taq`) | What is in it | Pair of | Differs in | Pictures | Reopened |
|---|---|---|---|---|---|
| `set-surveyby` | Survey by `Surveyor` | point-base | header line 7 | map | yes |
| `set-comment` | Comment `Test comment` | point-base | line 8 | map | yes |
| `set-comment-long` | comment typed as `0123456789 a..z A..Z 0123456789` (73 characters, all kept) | set-comment | length | map | yes |
| `set-begin-x` | Begin X 100 | point-base | line 19 | map | yes |
| `set-begin-y` | Begin Y 50 | point-base | line 21 | map | yes |
| `set-dist-x` | Dist. X 800 | point-base | line 20 | map | yes |
| `set-dist-y` | Dist. Y 600 | point-base | line 22 | map | yes |
| `set-cols` | Cols 20 | point-base | line 15 | map | yes |
| `set-rows` | Rows 15 | point-base | line 14 | map | yes |
| `set-max-height` | Max Height 500 | point-base | line 17 | map | yes |
| `set-min-height` | Min Height -100 | point-base | line 18 | map | yes |
| `set-max-points` | Taq.pts. 300 | point-base | line 11 | map | yes |
| `set-scale` | Scale 1: 500 | point-base | line 3 | map | yes |
| `set-scale-decimal` | Scale 1: 1.5 | point-base | line 3 | map | yes |
| `set-units` | Units `Cmts` (one step from `Mts`) | point-base | line 9 = 2 | map | yes |
| `set-show` | Show: one step from `Heights` | point-base | line 10 = 2 | map | yes |
| `set-show-2` | Show: two steps | point-base | line 10 = 3 | map | yes |
| `empty-after-settings` | New after the settings above: defaults again, 0 records, the last loaded point's 44 bytes still written | empty | stale record | map | yes |
| `colour-points-red` | Points set to red in Item Colours: **not stored**, byte-identical to point-base | point-base | nothing | map | yes |

## Origin, scale, background picture

| File (`.Taq`) | What is in it | Pair of | Differs in | Pictures | Reopened |
|---|---|---|---|---|---|
| `begin-x-point` | set-begin-x (Begin X 100) plus a point clicked where the rulers read 160, 120: stored as (60,120) | set-begin-x | coordinates are relative to Begin | map | yes |
| `begin-negative-point` | Begin X -100, Begin Y -50, point clicked at ruler (-40,10): stored (60,60) | point-base | negative origin | map | yes |
| `scale-150-point` | Scale 1:150; the point where the rulers read about 42000, 9000 is stored (280,60), h 25 | set-scale | stored values are before scaling | map | yes |
| `background-map` | Import > Ilbm Map of our own 160x120 picture `scan.iff` at 50 dpi, then a point (60,60) h 20. Line 1 = -1, line 2 = the picture's path, line 3 = .0005 | point-base | background picture | map | yes |

## Everything at once

| File (`.Taq`) | What is in it | Pair of | Differs in | Pictures | Reopened |
|---|---|---|---|---|---|
| `everything` | Place `Test hill`, Survey by `Surveyor`, Comment `A bit of everything`, Taq.pts. 100, Max Height 160. Points (60,60) 20, (330,60) 40, (180,150) 150, (60,240) 30, (330,240) 20, (120,120) 75.5; markers `Station A` (150,60), `BM 1` (270,180); S-01 (240,120) ground 65.5, 150 `Sand`, 420 `Blue clay`; S-02 (120,210) ground 28.5, 200 `Rock`. (Cota was typed as 65 and 28: the decimal box still held the 5 of 75.5). `image` path left over from background-map, line 1 = 0 |  |  | map log log | yes |

## Exports

After Operations > Interpolation, Project > Export of these drawings gives `NAME.bin` (Binary Array: Rows x Cols
32-bit big-endian), `NAME.asc` (Ascii Array, faulty: see ../../notes/format.md) and `NAME.iff` (Colour Ilbm, one pixel
per cell): `everything`, `many-200`, `point-base`, `point-z-decimal`, `point-z-negative-min`, `points-two`, `set-begin-x`, `set-cols`, `set-dist-x`, `set-rows`. Grids are 40 x 30 except `set-cols` (20 x 30) and
`set-rows` (40 x 15). In some (`point-base`, `point-z-negative-min`, `set-cols`) the first four cells of row 0 hold nonsense. The exports were not loaded back into the program (its imports do not read them faithfully).

## What is not here

- **Lines, groups (Add Element), layers:** 0.78b draws no lines and saves no groups (../seven-points.Taq). Choosing
  Add Element right after New and drill holes ended the program twice ("Uninitialized Window").
- **Text objects, circles, arcs, dimensions, colours, line styles:** the program has none of these in its files.
- **Not stored in the `.Taq`,** each saved and byte-identical to `point-base` (so only `colour-points-red` is kept):
  Item Colours (also the AutoCAD set), zoom 200 %, the screen grid switched off, Grid Div. 40.
- **Accented names:** the keys could not be typed in this set-up.
- **Vista DEM export** ends the program; **Gray Ilbm, Save as GDEM / GDSM** answer "Not Implemented yet".
- Begin or Dist values beyond a few thousand: the Dist. fields did not take 60000, so no coordinate reaches the
  16.16 limit of 32767.
