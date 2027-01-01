# Test drawings: Sierra LandDesigner 3D 7.0 (Sierra On-Line, 2000)
Made by us in Windows 98 SE, each on the default 100 ft x 100 ft lot, saved as `.3dl` (the only design format).
Each `.png` is the file opened again after the program was closed and restarted (Top view, 1024x768).
Positions are screen pixels in that view; the lot spans x 385..842, y 147..604 (1 px = about 0.219 ft).

| file | content |
|---|---|
| `empty.3dl` | new design, nothing added (the compass and camera the program puts there) |
| `fence1.3dl` | one "Iron Fence" (Hardscape > Fences > Metal), two segments (450,250)-(700,250)-(700,400); Spec Sheet: Length 87' 6", Depth 4", Height 6', Height Above Ground 0" |
| `fence1h4.3dl` | `fence1` with only Height changed to 4' |
| `plant.3dl` | `fence1h4` plus one plant (Plants > Annuals > Generic Shapes, the thumbnail at screen x=500) at (500,450) |
| `patio.3dl` | one rectangular "Concrete Tile Patio" dragged (450,250)-(600,400); Spec Sheet: Perimeter 131', Area 1076 sq ft |
| `circle.3dl` | the same patio type drawn with the circle tool, dragged (450,250)-(600,400) |
| `note.3dl` | one note: leader line from (500,300) to (650,380), text `TEST NOTE`, Arial 8, black on yellow, border and arrowhead |

`plant.3dl` was made from the fence after its height change (not from `fence1`).

## Second round (same program, same default 100 ft lot)
| file | content |
|---|---|
| `curve.3dl` | one "Concrete Slab Path" area drawn with the free form tool through about six clicked points; Spec Sheet: Perimeter 167', Area 1461 sq ft. Reaches past the top of the lot |
| `water.3dl` | one "Pool" (Hardscape > Water > Pools), polygon, corners near screen (300,240), (478,240), (594,240), (600,450); material "Pool Water". Saved with grid and metric display on: Perimeter 68.328 m, Area 97.036 m2 |
| `slope.3dl` | L-shaped property lines; a house from the House Wizard (square template, 45' x 30', hip roof, 1 storey); slope with top side 16', bottom 4', left and right 10' and a bent profile; one mound near the top right |
| `shopping-list.txt` | Shopping List > Export Spreadsheet for `water.3dl` (tab-separated) |

`curve.png`, `water.png`, `slope.png` are the files opened again after a restart. `slope.png` is in Top view on the Symbols tab, where the mound shows as a dashed circle.

## Third round (same program, saved 29 Dec session; guest clock 2001)
Saved to a floppy, then Windows was shut down and restarted; each `.png` is the file opened again after that (1024x768 screen). Positions are the screen pixels clicked.

| file | content |
|---|---|
| `irrig.3dl` | Irrigation Wizard: one "360 Degree Sweep" sprinkler dragged to (500,350), one "Rectangular Sprinkler" to (650,450), one valve to (600,250), one "Three Quarter Inch" water pipe drawn (450,500)-(650,500)-(650,350). No drip parts. Opens on wizard step 4 |
| `garden.3dl` | Garden Bed Wizard: one circular bed (mulch) at (550,350), one "Top Picks" cluster and one generic annual dragged into it (20 plant records and 2 groups in the file), no edging. Saved with metric display on |
| `site.3dl` | one "Asphalt" road (Site > Roads/Driveway, default rectangle) dragged to (500,300), one utility marker "Gas Line" (first Symbols icon) at (700,450), which shows as a faint yellow line |

## Nursery yard from the film

`nursery.3dl` is an original design from a blank 100 ft × 100 ft lot. It contains two Concrete Tile Patios for the turning pad and approach, one 145 ft Scallop Top Fence set to 4 ft high, two Brick Sided Beds, four Cascading annuals, four Mounded annuals, and two Wall Greenhouses. The two tape measures read 9 ft 2 in between the fence ends and 6 ft 4 in across the paving.

The first guest disk was damaged after filming. The native design was rebuilt in LandDesigner 3D 7.0 from the filmed coordinates and settings, saved to floppy, and opened again after quitting and restarting LandDesigner. `nursery.png` shows the reopened plan zoomed in. Drawing coordinates

- `nursery-view8.bmp` is the 804 × 517 overhead view from File > Export Bitmap, **8-bit image** (an indexed 8-bit BMP). The **16-bit image** option writes a 24-bit BMP.
- `nursery-shopping.txt` is the tab-separated, CRLF-terminated list from Features > Shopping List > Export Spreadsheet. It retains the program's quantities and default prices.

## Written by oldcad

`written/yard.3dl` was made from nothing, and has lines, a circle, areas, notes, and a wall with a gap for a door.
`written/changed.3dl` is `nursery.3dl` without its fence, with a plant moved, and with a note and a pool added. The
program opened both (Wine 11) and saved them again with **File > Save As** as `yard-kept.3dl` and `changed-kept.3dl`.
