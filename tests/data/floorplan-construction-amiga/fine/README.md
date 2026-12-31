# Floorplan Construction Set 2.0: fine test drawings

Made in Floorplan Construction Set (FLO) 2.0 by Jim Hennessey (Gramma Software, 1990), Amiga, run in FS-UAE as an A1200 with Kickstart 3.1. Save IFF, the only format FLO writes, made every file; each is the untouched output: a 32,096-byte IFF ILBM, 640 x 400, one bitplane. Format: ../../notes/format.md.

Coordinates are picture pixels, x 0-639 from the left, y 0-399 from the top. Drawn points land on even rows only. "Black pixels" counts x 8-631, y 8-369 (inside the frame, above the footer): count, then bounding box.
A clip is given by the rectangle dragged on the library sheet. FLO copies what is inside the dragged box, so ink on the outline itself can be lost (seen as up to 1 pixel per side, 2 at top or bottom). The sheets are the program's own library files; a paste is centred on the pointer.
pictures/NAME.png is FLO's screen after it was restarted and NAME.FCSPic loaded, panels hidden; "identical" means it equals the file over x 8-631, y 8-391.

| File | What's in it | Black pixels | Pair of: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- | --- |
| BLANK.FCSPic | Clr Scrn, nothing drawn. | none | base of all | pictures/BLANK.png | yes, identical |
| DOT.FCSPic | Line tool pressed and released at (100,100) without moving: one pixel. | 1: x 100-100, y 100-100 | BLANK: one pixel | pictures/DOT.png | yes, identical |
| LINEH.FCSPic | One Line (100,100)-(300,100). | 201: x 100-300, y 100-100 | BLANK: one line | pictures/LINEH.png | yes, identical |
| LINEHB.FCSPic | LINEH saved a second time. | 201: x 100-300, y 100-100 | LINEH: nothing (byte-identical) | pictures/LINEHB.png | yes, identical |
| LINEH1.FCSPic | Line asked for at y=101. FLO drew it on row 100. | 201: x 100-300, y 100-100 | LINEH: nothing (byte-identical) | pictures/LINEH1.png | yes, identical |
| LINEH2.FCSPic | One Line (100,102)-(300,102). | 201: x 100-300, y 102-102 | LINEH: two rows lower | pictures/LINEH2.png | yes, identical |
| LINEV.FCSPic | One Line (100,100)-(100,300). | 201: x 100-100, y 100-300 | LINEH: direction | pictures/LINEV.png | yes, identical |
| LINE45.FCSPic | One Line (100,100)-(300,300). | 201: x 100-300, y 100-300 | LINEH: end point | pictures/LINE45.png | yes, identical |
| SLOPE.FCSPic | One Line (100,100)-(300,150). | 201: x 100-300, y 100-150 | LINE45: end point | pictures/SLOPE.png | yes, identical |
| LINEWIDE.FCSPic | One Line (10,20)-(625,20), almost the page width. | 616: x 10-625, y 20-20 | LINEH: length and place | pictures/LINEWIDE.png | yes, identical |
| PANELLINE.FCSPic | One Line (500,100)-(620,100), where the right-hand panels stand. | 121: x 500-620, y 100-100 | LINEH: place | pictures/PANELLINE.png | yes, identical |
| NOPANEL.FCSPic | LINEH saved from the pull-down menu with the panels hidden (m). | 201: x 100-300, y 100-100 | LINEH: how saved (byte-identical) | pictures/NOPANEL.png | yes, identical |
| ERASE.FCSPic | LINEH, then Erase dragged (180,90)-(220,110): x 180-220 gone. | 160: x 100-300, y 100-100 | LINEH: erased part | pictures/ERASE.png | yes, identical |
| UNDO.FCSPic | Lines on y=100 and y=200 (x 100-300), then Undo Last. The first pixel (100,200) of the undone line stays. | 202: x 100-300, y 100-200 | LINEH: one pixel | pictures/UNDO.png | yes, identical |
| DOOR.FCSPic | Clip (486,262)-(587,361) from the Walls sheet (36 inch door swing), pasted with the pointer at (200,200). | 693: x 152-246, y 153-247 | BLANK: one clip | pictures/DOOR.png | yes, identical |
| DOOR30.FCSPic | Clip (244,274)-(332,361) from the Walls sheet (30 inch door), pasted with the pointer at (200,200). | 612: x 156-239, y 158-241 | DOOR: size | pictures/DOOR30.png | yes, identical |
| QDOOR36.FCSPic | Clip (253,131)-(305,181) from the ¼ Size 1 2 3 4 sheet (36 inch door at quarter size), pasted with the pointer at (200,200). | 202: x 176-222, y 177-223 | DOOR: scale of the sheet | pictures/QDOOR36.png | yes, identical |
| DOORMOVE.FCSPic | Clip (486,262)-(587,361) from the Walls sheet, pasted with the pointer at (400,200). | 693: x 352-446, y 153-247 | DOOR: 200 pixels right | pictures/DOORMOVE.png | yes, identical |
| DOOR2.FCSPic | DOOR, then Paste again at (400,200). | 1386: x 152-446, y 153-247 | DOOR: a second copy | pictures/DOOR2.png | yes, identical |
| DOORUNDO.FCSPic | DOOR, then Undo Last. | none | DOOR: undone (no pixel of it left) | pictures/DOORUNDO.png | yes, identical |
| DOORT90.FCSPic | As DOOR, Turn 90 pressed once before Paste. | 693: x 153-247, y 152-246 | DOOR: turned 90 | pictures/DOORT90.png | yes, identical |
| DOORT180.FCSPic | As DOOR, Turn 90 pressed twice. | 693: x 155-249, y 153-247 | DOOR: turned 180 | pictures/DOORT180.png | yes, identical |
| DOORT270.FCSPic | As DOOR, Turn 90 pressed three times. | 693: x 153-247, y 155-249 | DOOR: turned 270 | pictures/DOORT270.png | yes, identical |
| DOORFX.FCSPic | As DOOR, clip mirrored with the left-right Flip button. | 693: x 155-249, y 153-247 | DOOR: mirrored left to right | pictures/DOORFX.png | yes, identical |
| DOORFY.FCSPic | As DOOR, clip mirrored with the up-down Flip button. | 693: x 152-246, y 153-247 | DOOR: mirrored top to bottom | pictures/DOORFY.png | yes, identical |
| OVERLAP.FCSPic | Line (100,200)-(300,200), then the DOOR clip pasted at (200,200) over it. One pixel of the line is gone. | 887: x 100-300, y 153-247 | DOOR: a line under it | pictures/OVERLAP.png | yes, identical |
| RESAVE.FCSPic | DOOR.FCSPic loaded and saved under another name. | 693: x 152-246, y 153-247 | DOOR: nothing (byte-identical) | pictures/RESAVE.png | yes, identical |
| WINDOW48.FCSPic | Clip (448,204)-(590,225) from the Walls sheet (48 inch window), pasted with the pointer at (300,100). | 942: x 229-369, y 91-107 | BLANK: one clip | pictures/WINDOW48.png | yes, identical |
| WINDOW24.FCSPic | Clip (36,204)-(136,225) from the Walls sheet (24 inch window), pasted with the pointer at (300,100). | 752: x 250-348, y 91-107 | WINDOW48: size | pictures/WINDOW24.png | yes, identical |
| WALLCORNER.FCSPic | Clip (143,104)-(237,189) from the Walls sheet (solid corner), pasted with the pointer at (200,200). | 2560: x 153-245, y 158-240 | BLANK: one clip | pictures/WALLCORNER.png | yes, identical |
| DIMENSION16.FCSPic | Clip (306,58)-(360,78) from the Walls sheet (the 16" dimension mark; FLO has no dimension tool), pasted with the pointer at (200,200). | 134: x 174-221, y 190-206 | BLANK: one clip | pictures/DIMENSION16.png | yes, identical |
| CHAIR.FCSPic | Clip (25,166)-(92,227) from the Office Furniture sheet (swivel arm chair), pasted with the pointer at (200,200). | 1615: x 168-228, y 171-228 | BLANK: one clip | pictures/CHAIR.png | yes, identical |
| CHAIRT90.FCSPic | Clip (25,166)-(92,227) from the Office Furniture sheet, turned once, pasted with the pointer at (200,200). | 1615: x 172-229, y 168-228 | CHAIR: turned 90 | pictures/CHAIRT90.png | yes, identical |
| DESK.FCSPic | Clip (28,19)-(186,142) from the Office Furniture sheet (30 x 60 desk), pasted with the pointer at (200,200). | 2321: x 121-277, y 138-258 | BLANK: one clip | pictures/DESK.png | yes, identical |
| STIPPLE.FCSPic | Clip (417,19)-(483,77) from the Lines&Patterns sheet (first fill pattern), pasted with the pointer at (300,200). | 513: x 267-331, y 172-227 | BLANK: one pattern patch | pictures/STIPPLE.png | yes, identical |
| BRICK.FCSPic | Clip (491,146)-(557,203) from the Lines&Patterns sheet (brick pattern), pasted with the pointer at (300,200). | 839: x 267-331, y 172-226 | STIPPLE: pattern | pictures/BRICK.png | yes, identical |
| LETTERS.FCSPic | Clip (442,265)-(490,281) from the Lines&Patterns sheet (letters A B C of its alphabet; FLO has no text tool), pasted with the pointer at (300,200). | 106: x 279-318, y 195-203 | BLANK: lettering | pictures/LETTERS.png | yes, identical |
| TREE.FCSPic | Clip (79,316)-(160,384) from the Lines&Patterns sheet (tree), pasted with the pointer at (300,200). | 2892: x 260-338, y 166-231 | BLANK: one clip | pictures/TREE.png | yes, identical |
| CAR.FCSPic | Clip (172,359)-(268,397) from the Lines&Patterns sheet (car), pasted with the pointer at (300,200). | 1123: x 254-345, y 182-217 | BLANK: one clip | pictures/CAR.png | yes, identical |
| CLIPTOP.FCSPic | Lines (100,100)-(300,100) and (120,80)-(120,120), then Clip Top Page (80,70)-(180,130) pasted at (200,250). | 361: x 100-300, y 80-269 | LINEH: a copy from the page itself | pictures/CLIPTOP.png | yes, identical |
| ROOM.FCSPic | Lines (100,60)-(450,60)-(450,300)-(300,300) and (200,300)-(100,300)-(100,60); 30 inch door at (244,258), 48 inch window at (280,60), desk at (190,140), chair at (190,235). | 6425: x 100-450, y 51-300 | a bit of everything | pictures/ROOM.png | yes, identical |
| MANY.FCSPic | 20 lines x 40-520 on y = 30, 46 ... 334 and 16 lines y 30-334 on x = 40, 72 ... 520. | 14180: x 40-520, y 30-334 | many lines | pictures/MANY.png | yes, identical |
| GRIDSE.FCSPic | Small Grid, units ENGLISH (the default). | 897: x 10-618, y 16-368 | BLANK: grid dots | pictures/GRIDSE.png | yes, identical |
| GRIDLG.FCSPic | Large Grid, ENGLISH. | 240: x 10-618, y 16-368 | GRIDSE: spacing (32 pixels) | pictures/GRIDLG.png | yes, identical |
| GRIDSMMET.FCSPic | Small Grid after switching to Grid=METRIC. | 1269: x 10-622, y 16-362 | GRIDSE: units | pictures/GRIDSMMET.png | yes, identical |
| GRIDLGMET.FCSPic | Large Grid, METRIC. | 336: x 10-622, y 16-362 | GRIDLG: units | pictures/GRIDLGMET.png | yes, identical |
| GRIDLINE.FCSPic | Large Grid, then Line (100,100)-(300,100). | 441: x 10-618, y 16-368 | GRIDLG: one line | pictures/GRIDLINE.png | yes, identical |
| LINEGRID.FCSPic | Line (100,100)-(300,100), then Large Grid. The grid replaced the line. | 240: x 10-618, y 16-368 | GRIDLINE: order of the two steps (same page as GRIDLG) | pictures/LINEGRID.png | yes, identical |
| ERASEGRID.FCSPic | Large Grid, the same line, then Erase (180,90)-(260,130). The line is cut; the grid dots inside the rectangle stay. | 360: x 10-618, y 16-368 | GRIDLINE: erased part | pictures/ERASEGRID.png | yes, identical |

## Not here

FLO has no other objects to draw: no circle, arc, rectangle, polygon, ellipse, spline, freehand, text or dimension tool, no colours, line styles or widths, layers, symbols as objects, scale or 3D. Those shapes exist only as pixels of its library sheets. It has no other save format and no export (Print goes to a printer; none was available). The program disk's own example pictures are not copied.
