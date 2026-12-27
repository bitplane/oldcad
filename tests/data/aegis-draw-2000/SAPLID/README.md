# Sap bucket lid in Aegis DRAW 2000 V1.00

These are the files from the filmed drawing. The native SAPLID has 17 entities on a 19 × 13.5 sheet at scale 1, with one drawing unit per inch. Reopened in DRAW 2000

| Layer | Geometry |
| --- | --- |
| A0 | White cut outline and drill holes. The long arc has center (6.5, 6.5), radius 5 and angles 106.2602° to 73.7398°. The stored open path runs through (7.9, 11.3), (7.9, 9.75), (5.1, 9.75) and (5.1, 11.3). Two circles have radius 0.125 and centers at (4.5, 6.5) and (8.5, 6.5). |
| B0 | Cyan reference rectangle for the existing hanger. Its lower-left corner is (5.25, 10.25), width 2.5 and height 1.5. It leaves 0.15 on each side and 0.5 below, and is hidden in the cut-and-annotation view. Fit check from the film |
| C0 | Peach lettering, four projection lines, a rule under the title, and horizontal dimensions of 4 and 2.8. The 4-inch dimension starts at (4.5, 5.35), and the 2.8-inch dimension starts at (5.1, 11.78). There are five text records, with a title and four shop notes. |

## Bitmap, reusable part and program options

| File | Content and check |
| --- | --- |
| SAPLID.hpic | Four-plane Amiga IFF bitmap of the reopened sheet and rulers, with the grid and hanger hidden. Decoded bitmap |
| LID.part | A reusable definition made by grouping only layer A0 from the recorded drawing. It has one arc, one open path and two circles. Loaded and placed in a fresh drawing |
| LID.LST | Plain-text part list for the grouping operation, with one LID instance. Rendered inventory |
| SAPPALETTE.hcol | Sixteen-color IFF palette used in the film. Reloaded palette menu |
| SAPVIEW.settings | Program settings from the finished view, with both snaps off, C0 active and the HP 7475A profile selected. Reloaded settings and layer visibility |

## Device plots

The plots are the cut-and-annotation view, exported by **Project > Save As > Plot** with drawing to scale declined. Each preview reads the emitted move and draw commands and fits them to the image. The device file retains the original coordinates and commands.

| Device profile | Program output | Rendered preview |
| --- | --- | --- |
| HP 7475A | HP-GL | Preview |
| Apple Plotter size A | Apple | Preview |
| Epson HI80 | Epson | Preview |
| HI DMP 52 MP | DMP | Preview |
| Enter Computer SP1200 | SP1200 | Preview |
| Mannesmann PIXY 3 | PIXY | Preview |
| Roland CAM3 | CAM3 | Preview |
| Roland DXY 800/101 | DXY | Preview |
