# MicroCAD 2.0 (David R. Allaway, 1992): one thing per drawing

`DIAGRAM#.nnn` is the program's own file, `Dnnn.DXF` the DXF it wrote on leaving (renamed from the `=name` given),
`pictures/DIAGRAM-nnn.png` the file opened again after a restart (Review Portfolio; the number top right was checked
against the name, and no diagram file changed by being opened). `P085.PRT` is the print-to-file of 085 (IBM/Epson
8-pin). `EMPTY.DXF` is the export of an empty diagram. The numbers are this folder's own, not those of `..`.
Positions are screen pixels (640x480, Y down) as dragged; where the file differs, both are given.

Shapes used, unless said otherwise:
**L** = line (200,200)-(400,300). **H** = horizontal line (200,240)-(400,240). **V** = vertical (300,150)-(300,350).
**C** = circle dragged from (350,240) to (450,240); stored as the box (450,341)-(248,139), so centre (349,240),
radius 101. **R** = rectangle (250,190)-(450,290). **B** = 3-D box dragged (250,190)-(390,330); stored
(250,190,-70)-(390,329,70). Start-up settings: colour 1 (green), solid, mix mode, no units, perspective.

| n | contents | compare with |
|---|----------|--------------|
|001| L | |
|002-009| L dashed, hidden, center, phantom, dotted, dash-dot, border, divide | 001 |
|010| H | |
|011, 012, 013| H with arrow at the right end, left end, both | 010 |
|014| V | |
|015| V with arrow at the top | 014 |
|016, 017, 018| L in colour 0 (cyan), 2 (red), 3 (orange) | 001 |
|019| C | |
|020-027| C as arc: top half, bottom, right, left, upper right, lower right, lower left, upper left | 019 |
|028| R | |
|029| R solid fill | 028 |
|030| R "outline" set, no pattern (looks like 028) | 028 |
|031, 032| R with pattern 1, pattern 2 | 028 |
|033| R pattern 1 with outline | 031 |
|034| R pattern 1 reversed (Fill on a patterned object) | 031 |
|035| C solid fill | 019 |
|036| square dragged (300,190)-(400,290) with the right button | 028 |
|037| ellipse dragged (250,240)-(450,290) with the right button; stored (250,190)-(450,290) | 019 |
|038| B | |
|039-042| R with dimensions: integer (200, 100), tenths (20.0, 10.0), ft-in (16'8", 8'4"), 16ths (12 1/2, 6 1/4) | 028 |
|043| as 039, then Erase once: the object's dimensions are off | 039 |
|044| R, axis windows on | 028 |
|045| R, axis lines on | 028 |
|046, 047| R, zoomed in x2, zoomed out x1/2 | 028 |
|048| R, perspective flattened (Perspective Min-Max) | 028 |
|049| R, overlay mode | 028 |
|050| R, dark grey background (Reset Colors once) | 028 |
|051, 052| B in orthographic, isometric projection | 038 |
|053, 054, 055| B spun, tilted, rolled (object): -129, -140, -105 degrees | 038 |
|056, 057, 058| B with the *view* spun -159, tilted -192, rolled -129 | 038, 053-055 |
|059| text HELLO, 5x7 font, clicked at (200,200) | |
|060| the same in the 8x14 font | 059 |
|061| texts AB at (200,200) and CDEF at (200,300) | 059 |
|062| 061 with CDEF erased | 061 |
|063| two squares (200,150)-(300,250), (350,150)-(450,250); the second starts at x=349 in the file | |
|064| 063 grouped | 063 |
|065| four squares (063 and two more at y 300-400), all one group | 083 |
|066| R moved 50 to the right (stored 301-501: one pixel more) | 028 |
|067| R resized by the right button (stored (250,190)-(501,320)) | 028 |
|068| R dragged off the top left: (-100,-60)-(100,40) | 028 |
|069| R moved in Z (both buttons): z = -80 | 028 |
|070| R, the whole diagram moved 50 right, 30 down | 028 |
|071| R and a clone of it 110 below | 028 |
|072| 063 with the second square erased | 063 |
|073| rectangle dragged (253,187)-(447,293) | 074 |
|074| the same drag with the grid on: snapped to (252,190)-(452,290) | 073 |
|075| C resized until its width was 0: (349,341)-(349,139); nothing visible | 019 |
|076| R dashed | 028 |
|077| C after a Line Types click: nothing changed in the object | 019 |
|078| C top half, solid fill | 020, 035 |
|079| R, colour 1 redefined to red in the gallery | 028 |
|080| R, "brick" pattern picked in the gallery | 028 |
|081| R, the same pattern reversed | 080 |
|082| R, pattern 1 edited (top row: one more dot, 4th column), then Pattern Fill once (object got pattern 2) | 032 |
|083| four squares in two groups of two | 065 |
|084| C widened by resize: (499,341)-(199,139) | 019 |
|085| R again, printed to P085.PRT | 028 |

A zero-length line (press and release on one spot) was tried: no object and no diagram file resulted, only
`EMPTY.DXF`. No way was found to make the manual's "point" object.
