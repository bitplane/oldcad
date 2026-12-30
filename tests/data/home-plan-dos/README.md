# HOME PLAN 3.1 (DOS) test plans

Drawn by us in the shareware 3.1 (Chuck Herndon, Home Plan Software). PNG = the screen after the emulator was restarted and the plan loaded. No export format exists.
All USA mode, size 53' x 39' unless said. Positions in screen pixels (1 px = 1 inch); "start" is (319,234), "8 ft" is 96 px to the right.

| file | contents |
|---|---|
| empty | header and end record only |
| line1 / line2 / line3 | one 8 ft line from start: thin / thick / dotted |
| erase | line1 plus an erased stretch over x 343..379 |
| delarea | line1 plus a deleted area (343,222)-(379,246) |
| clone | line1 plus its clone 3 ft lower |
| rect / rectdbl | rectangle 8 x 4 ft, plain / double wall, thickness 4 |
| frame16 / frame24 | the same rectangle framed at 16 in / 24 in |
| circle / circdbl | circle, radius 36 px, centre at start: plain / double, thickness 4 |
| arc / arcrev | arc from start to 8 ft right, radius 80 / the same after Reverse Horiz |
| walls | two Alt+W walls, thickness 4: right 8 ft, then down 6 ft |
| door / doordn | 3 ft door hinged at start, doorway to the right, opening up / down |
| dim | dimension, 8 ft |
| metrdim | dimension saved in Metric mode (header byte 1 = 1), 64 px = 1600 mm; pictured in USA mode after accepting the mode warning, so the figure is in feet |
| text | text ROOM1 |
| sofa / sofarot | sofa at start: as picked / turned a quarter and enlarged two steps (size 1.2) |
| love | love seat at start |
| size2 | 8 ft line in the next plan size up (header byte 0 = 12, 2 inches a pixel, so 16 ft) |
| two / tworev | a line and a small rectangle / the same after Reverse Vertical |
| room | the guide's first plan: 16 x 12 ft double wall, door, sofa, LIVING ROOM, 16 ft dimension |
| scow | the film's drawing: a house on a river scow. Heavy-line hull 35 x 16 ft with an arc bow, double-wall house 27 x 11 ft, inside wall, two doors, two heavy-line windows (the second a clone), nine figures (bathtub, commode, bath sink, bed, dining set, wood stove, refrigerator, kitchen sink, cook top), deck framed at 16 in, dimensions 39 ft, 27 ft and 2 ft 6 in twice, text SCOW HOUSE. A first wood stove was placed and undone before saving |
