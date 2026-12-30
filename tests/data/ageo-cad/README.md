# AGeo-CAD 0.78b test drawings

Made by us in the program. AGeo-CAD is by João Pedro Falcão Ralha (1996-2000). Default map 400 x 300 m, heights
in metres, Y runs downwards on screen. `reopened.png` shows every `.Taq` loaded again after a restart.

**`main.Taq`**: 25 points, X = 60,120,180,240,300 by Y (rows below). Entered with Add Point; one height and one
stray point corrected with Edit Point and Erasor. Heights by row:

| Y \ X | 60 | 120 | 180 | 240 | 300 |
|---|---|---|---|---|---|
| 30 | 10 | 20 | 30 | 40 | 50 |
| 90 | 20 | 50 | 80 | 60 | 40 |
| 150 | 30 | 80 | 150 | 90 | 50 |
| 210 | 20 | 50 | 80 | 60 | 40 |
| 270 | 10 | 20 | 30 | 30 | 30 |

Pairs with `main.Taq`, one change each:
- `main-peak160.Taq`: point (180,150) is 160 instead of 150.
- `main-erased.Taq`: point (300,270) erased (24 points).
- `main-place.Taq`: Place = "Test hill" (points the same).
- `main-20x15.Taq`: from main-place, grid Cols 20, Rows 15 instead of 40, 30.

Other projects:
- `first-job.Taq`: the five points of the guide's first job, (60,60) 20, (330,60) 40, (180,150) 150, (60,240) 30,
  (330,240) 20; reopened after quitting the program (`first-job-reopened.png`). `first-job.bin`: its Binary Array
  export after Interpolation, 40 x 30 signed 32-bit big-endian, 4800 bytes (the peak reads 143).
- `two-points.Taq`: (63,32) height 25 and (123,30) height 40.
- `seven-points.Taq`: (90,60) (180,60) (180,120) (90,120) height 50, entered after naming a "Contour line" group
  `ring`; (210,150) (270,180) (330,240) height 20 after naming a "Water course" group `stream`. No lines, no groups saved.

Markers and drill holes, each the `first-job` points plus what is named; saved, then loaded again:
- `markers.Taq`: one marker `Station A` at (150,60) (`markers-reopened.png`).
- `drill-hole.Taq`: one drill hole at (240,180), name `S-00`, one sample: depth 150 cm, description `Sand`
  (`drill-hole-reopened.png`).
- `markers-drill.Taq`: markers `Station A` (150,60) and `Marco #2` (137,90, the default name) and the same drill hole;
  loaded after a full restart (`markers-drill-reopened.png`).

Exports after Interpolation of the `main` points (40 x 30 grid): `main.bin`, `main.asc` (faulty, see
../notes/format.md), `main-colour-ilbm.iff`, `main-vista-header-only.scape` (program crashed while writing it),
`main-theme-chart.iff` (Theme Chart, Col.+Cont., Save IFF). `main-20x15.bin` / `.asc`: same points on a 20 x 15 grid.
Pictures of the program's screen: `main-contours.png`, `main-theme-chart.png`, `main-20x15-isometric.png`.
`print-empty-project.eps`: the PostScript file the program wrote to `Ram:` for an empty new project: header and
trailer only, 160 bytes, no drawing. Which menu action wrote it is not certain (see ../notes/review.md).

The exports were not opened again in the program, apart from `main-20x15.bin` (see ../notes/explored.md, Import).

- `charger.Taq`: the film's drawing (AGeo-CAD 0.78b, saved in the film): 400 x 300 m, Max Height 60, comment "Wind charger", 15 spot heights (20 12 36 58 46 50; 28 18 38 32 22; 36 30 8 22) and four numbered markers "Marco #1" to "#4" (two by the house, two by the knob; they were not named). `charger-reopened.png`: loaded again after a restart.
