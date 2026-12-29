# TerrainMap 2.0: fine test data (one thing each, and pairs)

Made in TerrainMap 2.0 (shareware, 1996, by Yiping Song) from our own inputs in `input/` (`SQUARE.XYZ` and `PYR150.XYZ` are in `../input/`), in Wine. Every file was opened again after a restart; `pictures/NAME_EXT.png` shows it (View > Fit, one Zoom Out). Contour-only TGC files show small at the lower left, because Fit has no triangles to go by. GRD pictures show only the grid lines (grey, faint): the heights are in the table. CTO files marked "blank" open to an empty window in the program itself.

Offsets and findings: `../../notes/format.md`, "Additions".

## TIN and TGC from points
Each name exists as `.TIN` and `.TGC` (TGC = the same triangles + an empty contour list), except where said.
| name | points (x,y,z) | pair with |
|---|---|---|
| TRI | (0,0,10) (100,0,20) (0,100,30) | |
| TRIZ | third z = 40 | TRI: one height |
| TRIREV | TRI's points in reverse order | TRI: point order |
| TRIMOVE | TRI moved by x+1000, y+2000 | TRI: position |
| TRINEG | (-100,-100,-10) (0,-100,-20) (-100,0,-30) | negative numbers |
| SQUARE | corners of (0,0)-(100,100), z 100: 4 points, 2 triangles | |
| BRKRED | SQUARE + one break line, red, (25,50,130)-(75,50,130): 6 points, 6 triangles | SQUARE |
| BRKBLUE | the same, blue. **Byte-identical to BRKRED** | colour is not stored |
| BRKTWO | one break line file with two blocks: red y=25 z=130, green y=75 z=140. **Only the first was read**: 6 points | |
| BRK2X | BRKRED, then a second file with (25,75,140)-(75,75,140): 8 points, 10 triangles | BRKRED |
| DUP.TIN only | TRI + a 4th point (0,0,50) on top of the 1st: kept, used by no triangle. 4 points, 1 triangle | TRI |
| G32T.TIN only | Grid To TIN of G32: 6 points, 4 triangles | G32.GRD |
| CNEGT.TIN only | Contour To TIN of CNEG: 10 points (closing points are not repeated), 10 triangles | CNEG |

`input/LINE3.XYZ` (three points on one line) gave a blank window and no TIN file.

## Contours imported from ASCII (`.TGC` and `.CTO`)
| name | lines | CTO |
|---|---|---|
| CSQ10 | square (0,0)-(100,100) at z 10, 5 vertices | blank |
| CSQ20 | the same at z 20 | blank |
| CTWO | CSQ10 + square (25,25)-(75,75) at z 20 | blank |
| COPEN | open line (0,0) (100,0) (100,100) at z 10 | blank |
| CNEG | the two squares at z -5 and 0 | blank |
| CSQ10S.CTO only | CSQ10 after Contour > Contour Setting > OK (defaults: start 0, interval 2) | **shows**: header filled |

## Contours from a TIN: the pyramid PYR150 (z 100 at the corners, 150 at (50,50)); `.TGC` and `.CTO`
| name | StartZ / interval and setting | levels | differs from P10 |
|---|---|---|---|
| P10 | 100 / 10 | 100..140 (5) | |
| P25 | 100 / 25 | 100, 125 | interval |
| P105 | 105 / 10 | 105..145 (5) | start |
| P10R | 100 / 10, 3D Setting RatioZ 5, X -60, Y 30, Z 10 | as P10 | CTO header only; TGC identical |
| P10H.CTO only | 100 / 10, "Hidden line removal" ticked | as P10 | one byte at offset 116 |
| P10C | 100 / 10, contour colour changed blue to red | as P10 | nothing (CTO and TGC identical to P10) |
| P10S.TGC only | 100 / 10, Points and Point Label shown | as P10 | only the leftover byte at offset 10 |

## Grids (`.GRD`)
G32: 3 columns x 2 rows, GridWidth 10, GridHeight 20, origin (0,0), OriginZ 0, first row 101 102 103, second 104 105 106.
| name | differs from G32 |
|---|---|
| G32XY | OriginX 1000, OriginY 2000 |
| G32OZ | OriginZ 500 |
| G32W | GridWidth 20 |
| G32V | last value 200 |
| G32NEG | all values negated |
| G32C | OriginZ 101 |
| G32UL / G32UR / G32LR | Flap > Upper-Left / Upper-Right / Lower-Right as origin |

| name | content |
|---|---|
| SPIKE | 5 x 5, cell 25, all 10 except the centre 100 |
| SPIKE3 / SPIKE5 | SPIKE after Smooth 3x3 / 5x5 |
| SPIKEC.GRD | SPIKE with OriginZ 10 |
| SPIKEC.TGC / .CTO | Grid To Contour of it, StartZ 20, interval 20: 4 lines at 20..80; the TGC also holds 25 points and 32 triangles |
| TRI.GRD / TRIZ.GRD | TIN To Grid 3 x 3 of TRI / TRIZ; 0 outside the triangle |
| CTWOG.GRD | Contour To Grid 5 x 5 of CTWO |

No VOR files (no command writes one), and no ASCII exports (refused by the shareware version). No units, layers or line types were found in the program.
