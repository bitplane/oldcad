# Original Terrain 3.111B test drawings

The TERs were saved in Softree Terrain Tools from empty drawings. Keep each `.TER` with its same-named `.TLT`. The images below show the distributed copies after opening them again in the program. Coordinates are X/Y/Z in metres. All point order and text in the tables are intentional.

| Files | Exact contents | Reopened |
| --- | --- | --- |
| `RIDGE.TER`, `RIDGE.TLT` | One connected elevation feature `ridge-0`, keyed into the editor. Vertices (100, 200, 10) `Toe`, (140, 200, 22) `Crest`, (150, 230, 18) `Shoulder`. Open ends. | RIDGE |
| `GROUND.TER`, `GROUND.TLT` | Two connected elevation features imported as Softree Terrain ASCII. `ground-0` has (100, 200, 10) `toe`, (140, 200, 22) `crest`, (150, 230, 18) `shoulder`, (110, 245, 14) `bench`, (120, 218, 27) `peak`. `edge-0` has (100, 200, 10) `from` and (140, 200, 22) `to`; it coincides with the first ground segment. The screenshot has the peak current, at Z 27. | GROUND |
| `RAISED.TER`, `RAISED.TLT` | Same coordinates, sequence, feature properties and comments as GROUND except the `peak` Z is 37. The plan is the same, and the screenshot status shows the new elevation. | RAISED |
| `SEAM.TER`, `SEAM.TLT` | One connected elevation feature `seam-0`, keyed at (−30, −10, 5) `start` and (55, 35, 14) `end`. Breakline off. | SEAM |
| `BREAK.TER`, `BREAK.TLT` | Same named line, vertices and comments as SEAM, with Breakline on and spacing 10. The status bar displays `3D~`. | BREAK |
| `BREAK7.TER`, `BREAK7.TLT` | Same as BREAK with spacing 7. The displayed geometry is unchanged. | BREAK7 |
| `DXF12.TER`, `DXF12.TLT` | Imported an original ASCII AC1009 DXF, then saved in Terrain. Layer EDGE became feature names `EDGE-0` and `EDGE-1`. One line runs from (0, 0, 12) to (90, 45, 21); one standalone point lies at (25, 60, 17). | DXF12 |
| `RASTER.TER`, `RASTER.TLT`, `GRID.BMP` | One `BMP1-0` image feature. The original 80 × 60, 24-bit BMP has a dark rectangular border, orange block, diagonal line and blue triangle. In Terrain its upper left is (100, 200), with X/Y pixel sizes 1.25 and 2.5, 15° rotation, display enabled and zero washout. The saved footprint is a closed nine-point outline with its edge midpoints. The raster has no elevation. Keep `GRID.BMP` alongside the drawing. | RASTER with GRID.BMP |
| `MAPVIEW.ILT` | Reusable Terrain screen layout saved from the raster plan. Includes Plan at 1:2200 and the Status readout. Retrieve it from **File → Retrieve Screen Layout**. | Layout applied |
| `MARKS.SYM` | Symbol library saved in **Edit Symbols**. The default table is followed by two copies of the Geo59 tick. One retained the original name; the last is **Station Tick**, marked rotatable and sizeable. | Symbol library |
| `STYLES.LIN` | Custom library imported into **Edit Line Types** and re-saved there. It has the two internal highlight entries and one 0.2 mm dashed **Site Boundary** line type. | Linetype library |
| `GROUND.PS` | One portrait page plotted from GROUND at 1:1250 via the Windows 3.1 Apple LaserWriter driver. The linework and its comments are drawn near the centre of the page. | Ghostscript rendering |

Geometry and layout data come from the program's own saves. For the distributed TERs the guest save-directory text was zeroed in place. In RASTER the inactive Undo copy of the image link was shortened to the same basename as the active link. The printer footer's guest pathname was shortened to the drawing basename. These edits removed machine-specific path fields while keeping the saved geometry and placement. Files from the application's sample and tutorial directories are kept outside this inventory.
