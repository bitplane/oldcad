# First CADD 1.0 test drawings (Atari ST, Generic Software, 1985)

Made by us in the program. Each has the `.DWG` (Atari ST binary), the `.TXT` (Save ASCII) and a `.png` of it opened again with `LD` after the emulator was restarted (cleared with `ED`, loaded, `ZL`). Every picture's status line says `RECT.DWG`, because `LD` keeps the name typed at start; the drawing shown is the one named. TEXTROT's picture, a window zoom round the text, says SHOW.DWG. Inches, origin bottom left; layer 0, colour 1, line type 0 unless said.

| Name | Contents |
|---|---|
| POINT | a point at 10,10 |
| LINE | a line 10,6 to 20,6 |
| LINECOL | as LINE, colour 2 (mono screen: looks the same) |
| LINETYPE | as LINE, line type 2 (dashed) |
| LINELAY | as LINE, layer 5 |
| RECT | rectangle corners 4,4 and 12,10 |
| POLYGON | regular hexagon, centre 10,10, vertex 14,10 |
| CIRC2 | circle centre 10,10 through 14,10 (C2) |
| CIRC3 | the same circle from 3 points 14,10 10,14 6,10 (C3) |
| ARC3 | A3 through 10,10 14,10 10,14 |
| ARC4 | A4 centre 10,10, start 14,10, through 10,14, end 6,10 (upper half circle) |
| ELLIPSE | major axis 6,10 to 18,10, minor 12,7 to 12,13 (the .TXT lacks the fourth point) |
| CURVE | curve through 4,4 8,10 12,4 16,10 |
| TEXT | `PANEL` and `PART` below it, size 2, font MAIN, starting 4,10 |
| COMP | a 4x4 rectangle and circle (radius 1) at 4,4; component PAD made from them (reference 4,4), placed at 14,4, and at 22,4 with scale 2 and rotation 45 |
| TEXTROT | `AB`, font MAIN, size 0.25, rotation 30 degrees, text colour 2, starting 6,6 (.DWG and .TXT, .png) |
| TEXTPC.DWG | TEXT.DWG converted to the PC form by `CONVDWG.TTP` (no picture: the ST program does not read it) |
| COMPPC.DWG | COMP.DWG converted to the PC form (no picture) |
| PADPC.CMP | PAD.CMP converted to the PC form (no picture) |
| ELLIPSPC.DWG | ELLIPSE.DWG converted to the PC form (no picture) |
| PAD.CMP | the component PAD saved by `CV` (no picture; loaded with `CL` and placed after a restart) |

A converted PC-format pair is in `../try/` (SHAPES.DWG and SHAPESPC.DWG).

`porch-rail/`: the porch rail drawn for the film (see its README).
