# mCAD 1.2.5 (Tim Mooney, 1987, Amiga): one-thing drawings

Drawn and saved in mCAD on an emulated Amiga (FS-UAE, Kickstart 3.1), 29 Dec 2026.
Coordinates are in mCAD's user units, Y up; values below are what was clicked,
with GridSnap on. The files carry the program's float rounding
(400 is written 400.00001). Pen 4 (black, the default) and a solid line unless
said otherwise. Format findings: ../../notes/format.md.

For each `NAME.cad`: `NAME.png` shows it opened again after a restart (Project
Open fits the view to the drawing), and `NAME.plt` is Project Plot of that
reopened drawing (the file name proves which drawing was open). `resaved/NAME.cad`
is there where opening and saving again changed a number (tried for ARC180 to LINES2 in alphabetical order only).

Exceptions: **LINEVERT.cad** has no plot; opening it crashed mCAD (two tries), and LINEVERT.png is the screen after the second.
**RELTYPE.cad** has no picture or plot: its reopening was not confirmed.
The pictures were checked by script (not blank, plot point count equals the drawing's); only LINE, THREE and UNGROUP were looked at by eye.

| File | Contents |
| --- | --- |
| LINE | Line (200,400) to (600,400). The base of most pairs. |
| LINEREV | The same line drawn from right to left. |
| LINEVERT | Line (400,200) to (400,600). |
| PEN3 | LINE in pen 3. |
| PENS | 16 lines from x=200 to 600 at y = 100 + 40n, in pen n = 0 to 15. Pen 0 is invisible on screen (background colour). |
| LTYPE1 | LINE in line type 1 (second menu sample). |
| LTYPES | Seven lines x=200 to 800: y=600 solid, then y=540, 480, 420, 360, 300, 240 in line types 1 to 6. |
| OPEN | Polyline (200,300) (400,500) (600,300). |
| CLOSED | OPEN with a fourth point back at (200,300). |
| BOX | Box clicked (200,200) then (600,500). |
| BOXREV | The same box clicked (600,500) then (200,200). |
| CIRCSML, CIRCMED | Circles, centre about (400,400), radius about 40 and 100, radius clicked to the right. |
| CIRCTOP | CIRCMED with the radius clicked above the centre. |
| CIRCBIG | Circle, centre about (500,400), radius about 300. |
| ARC90 | Arc, centre (400,400), from the right (600,400) counterclockwise to the top. |
| ARC90CW | From the right clockwise to the bottom. |
| ARCCW | From the top (400,600) clockwise to the right. |
| ARC180 | From the right counterclockwise to the left. |
| ARC270 | From the right counterclockwise through top and left to the bottom (pointer swept the whole way). |
| LINES2 | Two lines x=200 to 400 at y=300 and y=500. |
| GROUP2 | LINES2, grouped. |
| GRPSTYLE | GROUP2 in pen 3 and line type 2. |
| UNGROUP | GROUP2 after UnGroup. Same bytes as LINES2. |
| THREE | Lines A (200,200)-(400,200), B (600,400)-(800,400), C (200,600)-(400,600), drawn in that order. |
| GRP13 | THREE with A and C grouped. |
| ERASE2 | THREE after Erase of B. |
| MOVED | LINES2 after Move of the lower line by about (+100,-100). Move does not snap. |
| RECOLOR | LINES2 with the lower line changed to pen 3 by Edit Color. |
| RELTYPE | LINES2 with the lower line changed to line type 2 by SetLType. |
| CLONE | LINES2 plus a Clone of the lower line, about 300 to the right. |
| ROTP90, ROTM90 | OPEN turned by Rot +90 and by Rot -90. |
| SIZE | Box (200,200)-(400,300) scaled about two times with Size. |
| POINT | OPEN with its middle point dragged to about (400,600). |
| TEXTA | The letter A, TextSize box 100 by 140 at (300,300). |
| TEXTABIG | The same with a 200 by 280 box. |
| TEXTDASH | TEXTA typed while line type 2 was current (stays solid). |
| TEXTSLT | TEXTA, then SetLType 2 on the letter. |
| FONT | The stroke font, text size 20 by 40: A-Z, a-z, digits and punctuation on five rows. |
| NEG | Polyline (-600,-400) (-200,-200) (200,-400), drawn after sliding the view. |
| BIG | Polyline (-2560,-1600) (3520,2880) (3520,-1600), drawn zoomed out. |
| EMPTY.cad | Saved straight after New: 0 bytes. No picture or plot. |

Other formats:

| File | Contents |
| --- | --- |
| PENS.plt0 to PENS.pltF | Project ..1 Pen of PENS: one HP-GL file per pen. |
| LTYPES.prn | Project PrtScrn of the reopened LTYPES, with the supplied rotated Epson definition (only the destination changed). |
| DASHPAIR | Part Save As of the group in GRPSTYLE. |

`RECOLOR.cad` has no confirmed picture or plot: the ones made did not match the drawing and were taken out.
