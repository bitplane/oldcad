# FastCAD 32: more print assemblies

FastCAD 32 demo 5.16 of 7 April 1998, by Michael Riddle, Susan Montooth, Ken Hill and Zhongtian Lin (Evolution Computing), under Wine 11. The printer was a local dummy queue, `CADProof`, with a generic PDF printer's paper sizes. Offsets are in `../../notes/sheets.md`.

All sheets hold the same drawing as `../export.fcw` and an assembly `Sheet` with one view, made from `../paper1.fcw`: portrait Letter, printable area 202 x 253 mm, view at left 20.13, bottom 117.13, right 181.20, top 230.91 mm, shows `$EXPORT.FCW`, Everything, Fit to page, Frame this view on, Print all black off. **Keep `export.fcw`, `views.fcw` and `turnsrc.fcw` beside them.**

Each file was opened again after a restart, and pictured in Print Assembly Layout with Show Contents on (`pictures/`).

## Sheets

| File | Differs from | What was set, where | What the window shows |
|---|---|---|---|
| `paper-landscape.fcw` | `../paper1.fcw` | Print Assembly (printer window): Landscape | sideways paper, printable 253 x 202 mm. The program moved the view to 25.21, 93.52, 226.94, 184.37 itself |
| `paper-a4.fcw` | `../paper1.fcw` | Printer window, Properties, Paper Size `A4`, Portrait | A4, printable 196 x 270 mm. View moved to 19.53, 125.00, 175.81, 246.43 |
| `scale-1to2.fcw` | `../paper1.fcw` | Edit View, Scale Factor, Paper distance `1`, Drawing distance `2` | drawing smaller, centred in the same frame |
| `scale-1to4.fcw` | `scale-1to2.fcw` | Drawing distance `4` | half that size |
| `scale-3to4.fcw` | `scale-1to4.fcw` | Paper distance `3` (Drawing distance `4`) | three times that size |
| `views-all.fcw` | `../paper1.fcw` | Edit View, Drawing file: full path to `views.fcw`, saved as `$VIEWS.FCW`. Everything | whole drawing, as paper1 |
| `views-window.fcw` | `views-all.fcw` | View to print: Active Window | the circle, as `views.fcw` was last zoomed |
| `views-named.fcw` | `views-all.fcw` | View to print: Named View, `Detail` typed into the box | the triangle |
| `current-dwg.fcw` | `../paper1.fcw` | Saved as `current-dwg` first, then Edit View, `Current Dwg`: `$CURRENT-DWG.FCW`, and saved | the drawing that it is in (looks like paper1) |
| `two-names.fcw` | `../paper1.fcw` | Assembly > New, name `Second`, paper left as it was. View location typed: Left 20, Bottom 20, Right 180, Top 100. Drawing file `$EXPORT.FCW`, Everything, Fit, Frame ticked | the list has `Second` and `Sheet`. `two-names.png` is Second, `two-names-sheet.png` is Sheet, unchanged |

## Drawings that the sheets show

| File | Made from | What was set | Picture |
|---|---|---|---|
| `export.fcw` | copy of `../export.fcw` | nothing | `../screen/export.png` |
| `views.fcw` | `export.fcw` | `ZWIN` 5.5,2 to 8.5,4.2, `SVNAME` `Detail`, `VSET` New `Keep`, then `unnamed` chosen again, `ZWIN` 1.75,2.75 to 4.25,5.25 | `views.png`: the circle |
| `turnsrc.fcw` | `export.fcw` | `Z3D`, View Rotation XY `90` | `turnsrc.png`: the window says 90.00000°, and the drawing stays upright |

## What could not be done

- **A view turned on its side.** Edit View has no rotation. `Z3D` takes XY 90 and saves it, but neither the window nor (tried with Active Window) the sheet turns, also with Perspective ticked.
- **The Named View list stayed empty** in this build, although `views.fcw` has the names. Typing `Detail` into the box works. Edit View shows the box empty again afterwards, so leave with Cancel.
- Nothing was sent to a printer. Print white as black and Print everything black of the printer window were not tried.
