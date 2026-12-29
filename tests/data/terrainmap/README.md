# TerrainMap 2.0 test data

Our own point sets and everything built from them in TerrainMap 2.0 (shareware, 1996, by Yiping Song, Waukesha, Wisconsin).
Each binary file was loaded again after a restart; `pictures/NAME_EXT.png` shows it. Pictures show the whole drawing (View > Fit, then one Zoom Out, because Fit puts the outer edges just outside the window). The line of text at the top of each window is the program's scrolling advertisement. No VOR files: the program has no command that writes one. Its ASCII exports are refused in the shareware version.

## Inputs (`input/`, ASCII, CR LF; written by `../notes/tools/mkdata.py`)
| file | content |
|---|---|
| PYR50.XYZ | square (0,0)-(100,100) with corners at z 0, centre (50,50) at z 50 |
| PYR150.XYZ, PYR160.XYZ | the same with corners at z 100 and centre at 150 / 160 |
| SQUARE.XYZ | the four corners only, z 100 |
| HILL81.XYZ | 81 points, 9 x 9 over 800 x 800 with inner points shifted at random; two hills, z 100.09 to 159.289 |
| CONT3.TXT | three closed octagons centred (100,100), radius 90 / 60 / 30 at z 10 / 20 / 30 |
| GRID54.TXT | 5 columns x 4 rows, spacing 25; row r (0-3) col k (1-5) = 100 + 10r + k |
| BRK1.TXT | one break line, red: (10,50), (50,50), (90,50) at z 130 |

## Saved by the program
| file | how made | holds |
|---|---|---|
| PYR50.TIN | XYZ To TIN | 5 points, 4 triangles; z = 0 corners |
| PYR150.TIN / PYR160.TIN | XYZ To TIN | pair: only the centre height differs |
| CLICK5.TIN | File > New, Add Point, five clicks | 5 points in window coordinates, heights made up by the program (1, 14, 15, 28, 5), 4 triangles |
| SQUARE.TIN / SQUAREBR.TIN | before / after Import Breaklines BRK1.TXT | pair: 4 points 2 triangles / 7 points 8 triangles |
| HILL81.TIN | XYZ To TIN | 81 points, 128 triangles |
| PYR150.TGC | File > Save after T2C (start 0, interval 10), grid and Voronoi | TIN + 4 contours at 110-140 (grid and Voronoi are not stored) |
| PYR160.TGC | File > Save after T2C (start 100, interval 10) | TIN + 6 contours at 100-150 |
| HILL81.TGC | File > Save after T2C (start 100, interval 10) | TIN + 5 contour lines at 110-150 |
| CONT3.TGC | Import Contours CONT3.TXT, File > Save | the 3 octagons and an empty TIN (0 points). Unlike CONT3.CTO it loads and shows |
| PYR150.CTO | Save Contour | the 4 contours of PYR150.TGC |
| HILL81.CTO | Save Contour | 5 contour lines at 110-150 |
| CONT3.CTO | Import Contours CONT3.TXT, Save Contour | 3 octagons. **Loads to a blank window**; its picture is after Contour To TIN |
| PYR150.GRD | TIN To Grid 5 x 5 | 25 heights, spacing 25 |
| HILL81.GRD / HILL81S.GRD | TIN To Grid 21 x 21 / then Smooth 3x3 | pair: unsmoothed / smoothed |
| GRID54.GRD / GRID54UL.GRD | Import Grid GRID54.TXT / then Flap > Upper-Left as origin | pair: rows in order / rows reversed |

GRD pictures show the grid after Grid To Contour (interval 2), so that the heights can be seen.

## stock-tank/ (the drawing made in the film)

Our own survey of a made-up lot 600 x 400 ft: a knoll (top about 140 ft) and a dry gully. TerrainMap 2.0 by Yiping Song.

| File | What is in it | Picture |
|---|---|---|
| `HILL.XYZ` | input: 117 points, `x y z`, CRLF; z 95.6 to 140.8 | |
| `GULLY.TXT` | input: one red break line of 11 points down the gully | |
| `TANK.TGC` | TIN (128 points, 212 triangles) with 26 contours, 96 to 140 step 2 (StartZ 90) | `TANK_TGC.png` |
| `TANK.TIN` | the same TIN alone | `TANK_TIN.png` |
| `TANK.CTO` | the same 26 contours alone | `TANK_CTO.png` |
| `TANK.GRD` | grid of 31 columns x 21 rows, 20 ft cells, z 95.6 to 140.5 | `TANK_GRD.png` |
