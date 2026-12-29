# Generic CADD 6.0 test drawings

Made in Autodesk's retail Generic CADD 6.0 (files say `GENERIC CADD Ver 6.0.1`), DOS, 1992, originally by Generic Software. All drawings are ours; fonts (MAIN, ENGINEER) and patterns are the program's. Database units are inches; coordinates below are inches. Defaults: layer 0, colour 11, line type 0, width 0.

`pictures/NAME.png` shows each `.GCD` loaded again after a restart of the emulator (`lo`, `d`, name, Return at the origin prompt, `za`).

## Drawings (.GCD)
| File | Contents |
| --- | --- |
| LINE | one line 0,0 to 10,0 |
| LINECOL / LINETYPE / LINEWID / LINELAY | the same line with colour 12 / line type 2 / width 3 / on layer 5 (one difference each from LINE) |
| POINT | points at 0,0 and 10,5 |
| RECT | rectangle 0,0 to 10,6 (four lines) |
| RP | hexagon, centre 5,5, one corner 8,5 |
| DOUBLE | double line through 0,0 10,0 10,6, offsets left 1, right 0 |
| MULTI | multiline with the default 16 traces along the same path |
| CIRC2 | circle, centre 5,5, rim 8,5 |
| CIRC3 | circle through 0,0 6,0 3,3 |
| ARC2 | arc, centre 5,5, from 8,5 to 5,8 |
| ARC3 | arc through 0,0 5,3 10,0 |
| ELLIPSE | major axis 0,0 to 10,0, minor point 5,3 |
| CURVE | spline through 0,0 3,4 6,1 10,5 |
| BEZIER | one Bezier 0,0 / 2,5 / 8,5 / 10,0 |
| BV | chained Beziers through 0,0 3,4 6,0 9,4 |
| TEXT | "Sample text" at 1,1, size 1.0 |
| TEXTBIG | the same, size 2.0 |
| TEXTROT | the same as TEXT, rotated 30 degrees |
| DIMHOR | line 0,0-10,0 with horizontal dimension placed at 5,3 |
| DIMVER | line 0,0-0,8 with vertical dimension at 3,4 |
| DIMALI | line 0,0-8,6 with aligned dimension at 3,6 |
| RADIAL / DIAM | circle centre 5,5 radius 3 with radius / diameter dimension at 11,8 |
| ANGLE | lines from 0,0 to 10,0 and 8,8 with a 45 degree dimension |
| LEADER | leader 0,0 - 4,4 - shoulder towards 8,4, text "Note" |
| HATCH | boundary hatch (NET, 1.0) of 0,0 10,0 10,6 0,6; no outline |
| FILL | boundary fill of the same four points |
| COMP | component PAD (rectangle 0,0-4,3 and circle centre 2,1.5 radius 1), reference 0,0, replacing its originals |
| COMP2 | COMP plus a second placement at 8,0 |
| LAYNAME | line 0,0-10,0 on layer 0, layer named WALLS |
| VIEW | lines 0,0 10,0 10,6 back to 0,0, and a named view DETAIL (of the screen as it then was) |
| MOVED | rectangle 4x3 moved by 5,2 |
| COPIED | rectangle 4x3 and two copies, 6 apart |
| MIRROR | rectangle 4x3 mirrored about x=5 |
| RADCOPY | rectangle 4x3, 4 items over 360 degrees about 10,0 |
| ROTATED | rectangle 4x3 rotated 30 degrees about 0,0 |
| SCALED | rectangle 4x3 scaled by 2 about 0,0 |
| STRETCH | rectangle 4x3 with its right side stretched by 2 (now 6 wide) |
| FILLET | lines 0,0 10,0 10,6, corner filleted radius 2 |
| CHAMFER | the same corner chamfered, distances 2 and 0.5 |
| TRIMMED | line 0,0-10,0 trimmed at the line x=6, keeping the right part; cutter 6,-3 to 6,3 stays |
| EXTENDED | line 0,0-4,0 extended to the line x=6 |
| BROKEN | line 0,0-10,0 with a gap from 4 to 6 |
| ERASED | rectangle 4x3; a circle was drawn and erased with `el` (the record may still be in the file) |
| UNERASED | the same, then `ue`: rectangle and circle centre 8,2 radius 1 |
| UNDONE | rectangle; circle removed with `oo` |
| ALLKINDS | rectangle 0,0-10,6, circle centre 5,3 radius 2, "Sample text" at 1,7 |

## The same ALLKINDS drawing in every other format
| File | Written by | Checked |
| --- | --- | --- |
| ALLKINDS.DWG | Save, Level3 drawing (old Generic CADD format, not AutoCAD) | reloaded with Load Drawing `allkinds.dwg` |
| ALLKINDS.DXF | Save, DXF | reloaded with Load DXF |
| ALLKINDS.MCR | Save, Batch file (text) | replayed with Load Batch file |
| ALLKINDS.PCX, .TIF, .BMP, .MSP, .IMG | Save, Image (IMG is GEM; MSP is version 2.0) | pictures made outside CADD; no picture of the IMG |
| ALLKINDS.PRF | plot, Epson 8-pin printer, to file | not rendered |
| ALLKINDS.DPF | plot, HP 7475A plotter, to file (HP-GL) | rendered outside CADD |
| ALLKINDS.EPS, .DEV | plot, PostScript EPS / device file | rendered with Ghostscript |
| PAD.CMP | Save, Component (the PAD of COMP) | loaded and placed: pictures/PAD-CMP.png |

Attribute files (.ATB) are missing: Attribute Create ends with F10, which did not reach the program here.
