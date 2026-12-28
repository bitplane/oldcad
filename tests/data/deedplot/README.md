# DeedPlot 0.53 test drawings

All survey calls here were entered in David Perry Beiter's DeedPlot 0.53 for DOS and written with **W**. Directions below are clockwise from north and distances are US survey feet. The files retain the program's generated DOS text bytes, including the built-in fictitious user name `Sue Dough Nim`. No file was taken from the supplied examples.

| Drawing | Contents | Reopened in DeedPlot | Plot from saved positions |
| --- | --- | --- | --- |
| RECT.PLT | Title `Workshop rectangle`. Start `00` at (0E, 0N) with remark `Start corner`. Calls E 120 to `01` with remark `East side`, N 80 to `02`, W 120 to `03`, S 80 to `04`. Last three remarks blank. Closure is 0.0% of 400 ft and area is 0.22 acres in the program. | Screen | SVG |
| GAP70.PLT | Same title, stations, calls and remarks as `RECT`, except the last call is S 70 ft. Its endpoint is about 10 ft north of the start. DeedPlot reports 2.6% misclosure over 390 ft. | Screen | SVG |
| ADJUST.PLT | `GAP70` after **C** and accepting the direction-error correction. The calls, raw increments and remarks are identical to `GAP70`. The saved final position is at the start, and the intermediate northings change to about −5, 75 and 70 ft. | Screen | SVG |
| BRANCH.PLT | Title `Branched traverse`, prefix `B`. `B00` has remark `Origin`. `B01` from `B00` is `N 30/15/30 E`, `100/6` feet/inches (100.5 ft), remark `Fork, main`. `B02` from `B01` is 90°, `1/25` chains/links (82.5 ft), remark `Main end`. `B03` also starts at `B01` and runs `S 45 E`, 30 ft, remark `Side end`. | Screen | SVG |
| MERGED.PLT | **R** opened `RECT` and then appended `BRANCH` in the same session. **W** wrote both intact groups in that order, with nine station rows and two headers. The two plots share a local coordinate origin and have distinct station names. Reopening succeeds, then **M** aborts on the second header. | Screen | SVG |

The screen pictures show **M** after reopening the single-traverse files and **R** after reopening the combined file. DeedPlot 0.53 overlays its registration message on the maps in unregistered mode. The SVGs are independent renderings of the saved station positions, without the screen text. They leave the gap open where the calls do.

## Printer files

- RECT-CALLS.PRN is the plain-text **D** report after reopening `RECT`, with original data and remarks enabled. It reports the five source and destination names, directions, distances, and the two nonempty remarks.
- RECT-COORDS.PRN is the plain-text **L** listing of `RECT` after reopening. It includes the five station names, northings, eastings, and the two nonempty remarks.
- RECT-MAP.PRN is the raw generic 9-pin raster sent by **M** to emulated LPT1 after reopening `RECT`, at 30 feet per inch. The preview's registration overlay is present in the raster.

The printer files are captures of the output device. The editable drawings are the PLT files.

## Film drawings

The mill-yard fence includes both traverses from the
DeedPlot film, reopened map pictures, and all three printer outputs.
