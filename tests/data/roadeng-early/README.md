# Test drawings: RoadEng (Softree) 3.138, made by us in the program. Units metres.

## Terrain (.TER, each with a .TLT screen-layout file)
BASE: one feature "SQUARE": closed rectangle, five points (0,0) (100,0) (100,50) (0,50) (0,0), all Z=10; Connected and
Elevations on; black, linetype "0 - solid". Length 300, area 0.5 ha. Saved after reopening SQUARE.TER.
SQUARE: the same drawing, saved straight after typing it in (6050 bytes against BASE's 5858).
The next ones are SQUARE.TER reopened with ONE change:

| File | Change |
|---|---|
| ZRAISED | point 4 (0,50) has Z=20 |
| POINTS | "Connected" off (shows as dots) |
| BRKLINE | "Breakline" on, spacing 10.00 |
| NEGAREA | "Negative Area" on (status shows -0.5 ha) |
| COMMENT | comment "MARKER" on the current point |
| COLOR | colour maroon |
| LTYPE | linetype "2 - dot" |
| HATCH | hatch "Vertical" |
| SYMBOL | point symbol "Cross" (program asked "Do you wish to reset point formatting") |
| TWOFEAT | second feature "LINE", Elevations off, two points (0,80) (120,80) |

BOXTERR: the BOXLINE traverse imported into Terrain (save test).

## Survey/Map
| Files | Content |
|---|---|
| BOXLINE.DB1 .DB2 .DB3 .KY1 .KY2 | traverse: a 100 x 80 box (azimuths 90, 0, 270, 180; slope 0) and one 60 m leg at 225 |
| BOXV1.RD .IRD | the same traverse saved as "Ver 1 Traverse" |
| BOXLINE.DXF | the same traverse exported to AutoCAD DXF |
| BOXMAP.MAP | View > Quick Map of that traverse, default options |
| MAPBOX.DXF | the map exported to DXF, default layer selection |

"Softree ASCII (.ASC)" export is refused: "Demonstration mode: this function not permitted."
The files carry only the program's install path C:\ROADENG.

## Pictures (taken after restarting the emulator)
reopened-terrain-1.png (NEGAREA COMMENT COLOR LTYPE HATCH SYMBOL TWOFEAT; its first four tiles are failed opens, ignore),
reopened-terrain-2.png (POINTS ZRAISED BRKLINE BASE), BOXTERR-reopened.png. reopened-traverse.png and
reopened-survey-map.png show BOXLINE.DB1 and its quick map. BOXV1.RD and the DXF files were not opened again; SQUARE was
reopened many times as the base of the others.

## TRAV1 (typed traverse, Survey/Map)
TRAV1.DB1 .DB2 .DB3 .KY1 .KY2 and TRAV1.MAP. Stations 0 to 358.8, ground type GR. Shots (azimuth, slope distance,
slope %): 90, 100, 5; 180, 80, -3; 270, 100, -2; 0, 79, 0 (misses the start by 0.97 m). Side slopes left/right:
station 0 -20/20, station 1 -25/25, station 2 -15/15, then 0/0. One radial shot from the last station: azimuth 135,
40 m, 0 %, label CORNER. Saved after Close Traverse. The map lists TRAV1, scale 1:2000, with radial shots, labels,
north arrow and grid on.
Pictures, taken in the same session (not after a restart): TRAV1-map.png, TRAV1-traverse-area.png (before closing).
BOXV1-reopened.png: BOXV1.RD opened again and converted.

## Imported points (third round)
PTS25.TXT: our 25-point text file, x,y,z per line: a 5 x 5 grid, spacing 20 m, x and y 0 to 80; z = 100 + 5 *
(min(i,4-i) + min(j,4-j)), a hill from 100 (corners) to 120 (centre). PTS25.TER (+ .TLT): File > Import, "ASCII
(X,Y,Z,comment)", saved in FreeWare mode: one feature "PTS25", 25 unconnected points. Reopened after a restart:
PTS25-reopened.png. TWOFEAT-reopened.png and TRAV1-reopened.png were also taken after a restart.
demo-contours.png (interval 5: 105, 110, 115, labelled) and demo-triangles.png (triangles shown) are from demo mode,
which saves and exports nothing, so there are no files for them.
