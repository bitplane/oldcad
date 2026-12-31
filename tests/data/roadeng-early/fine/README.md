# Test drawings: RoadEng 3.138 (Softree Technical Systems Inc.), one thing each

Made by us in the program (Windows 3.1 in DOSBox-X), 31 December 2026. Terrain files were saved in FreeWare mode; positions were typed (metres unless stated) except where a file says imported. MADE.DXF, GRID300.DXF, MANY.TXT and ACC.TXT are our own input files. Survey/Map is the same install without a key.

Every file below was opened again after a restart of the emulator; `pictures/NAME.png` is the program's own picture of it. Unless noted, nothing is selected, so colours are the stored ones. Each NAME.TER has a NAME.TLT beside it (layout, units, coordinate offset).

## Terrain (.TER + .TLT)

| File | Content | Pair: what differs |
|---|---|---|
| LINE | one feature "line": (0,0,0)-(100,0,0), connected, elevations on, black, linetype 0 solid | the base |
| RESAVE | LINE opened and saved again, nothing changed | LINE: noise only |
| LINEX200 | (0,0,0)-(200,0,0); runs off the window in the picture | LINE: end x |
| LINEY50 | (0,0,0)-(100,50,0) | LINE: end y |
| LINEZ10 | (0,0,0)-(100,0,10) | LINE: end z |
| NAMEROAD | LINE named "road" | LINE: name |
| POINT1 | feature "point", one point (10,20,5); picture with the feature current (crosshair) |  |
| PLINE4 | "pline", open: (0,0,0) (100,0,0) (100,50,0) (50,80,0) |  |
| SQUARE | "sq", closed by a fifth point: (0,0) (100,0) (100,50) (0,50) (0,0), all z 10; area 0.5 ha; picture with it current | base of HATCH*, NEGAREA |
| NEGFRAC | "neg": (-100,-50,-7.25) (0.25,0.5,0.75) (100.125,-0.375,2.5) |  |
| BIGCOORD | "big": (500000.25,5450000.5,1234.5) (500100.25,5450050.5,1240.25). The .TER holds (0.25,0.5) and (100.25,50.5); the .TLT `offset=500000,5.45e+006` |  |
| COLMAR | colour maroon 127,0,0 | LINE: colour |
| COLNAVY | colour navy 0,0,128 | LINE: colour |
| COLLIME | colour lime 0,255,0 | LINE: colour |
| COLRED | colour red 255,0,0 | LINE: colour |
| COLRGB | colour (204,153,204), the last of the list; very faint in the picture | LINE: colour |
| LTDASH | linetype "1 - dash" | LINE: linetype |
| LTDOT | linetype "2 - dot" | LINE: linetype |
| LTTHICK | linetype 5, thick (medium) | LINE: linetype |
| SYMSQ | point symbol Square (small at the ends) | LINE: symbol |
| SYMCROSS | point symbol Cross | SYMSQ: symbol |
| HATCHH | hatch Horizontal | SQUARE: hatch |
| HATCHV | hatch Vertical | HATCHH: hatch |
| HATCHD | hatch Forward Diagonal | HATCHH: hatch |
| UNCONN | Connected off (two faint dots) | LINE: flag |
| NOELEV | Elevations off; z 0 and 10 kept. Looks like LINEZ10 | LINEZ10: flag |
| BRKLINE | Breakline on, spacing 10 (the default). Looks like LINE | LINE: flag |
| BRK25 | Breakline on; the spacing field was not changed, so it holds the same settings as BRKLINE (a second save) | BRKLINE: none |
| NEGAREA | Negative Area on: status shows -0.5 ha; picture with it current | SQUARE: flag |
| TWOFEAT | "line" (0,0,0)-(100,0,0) and "road" (0,30,5)-(100,30,5) | base of the next ten |
| HIDE1 | "line" has Display off | TWOFEAT: flag |
| MOVED | "road" moved by x 20, y 10, z 1: (20,40,6)-(120,40,6) | TWOFEAT: move |
| ROT90 | "road" turned 90 degrees anticlockwise about (50,30): (50,-20,5)-(50,80,5) | TWOFEAT: rotate |
| SIZE200 | "road" sized 200 % about its middle: (-50,30,5)-(150,30,5) | TWOFEAT: size |
| REVERSED | "road" reversed: (100,30,5)-(0,30,5). Looks like TWOFEAT | TWOFEAT: point order |
| DUPLIC | "road" duplicated in place: three features, two of them identical. Looks like TWOFEAT | TWOFEAT: one more feature |
| TOBACK | Shuffle To Back on "road": the file order is road, line. Looks like TWOFEAT | TWOFEAT: order |
| DELETE1 | "line" deleted: only "road" is left | TWOFEAT: delete |
| CMT1 | LINE with comment "MARK" on point 1 | LINE: comment |
| CMT2 | comment "MARK" on point 2 | CMT1: which point |
| CMTBOTH | comments "FIRST" on point 1, "SECOND" on point 2 |  |
| CMTLONG | comment "ABCDEFGHIJ abcdefghij 01" (24 characters) on point 1 | CMT1: length |
| LBLSIZE | CMT1 with comment label font size 18 (from 9) | CMT1: label size |
| LBLANG | label angle 90 degrees (from 180) | CMT1: label angle |
| LBLLEFT | label offset side Left (from Right) | CMT1: label side |
| SCALE500 | plan scale 500 (the others are 2000); only the .TLT should matter; runs off the window | LINE: scale |
| ROT30 | plan rotation 30 degrees; coordinates unchanged | LINE: view rotation |
| UNITFT | unit Imperial (ft.), line 100 ft long; .TLT `units=3048` | LINE: units |
| MANY400 | one unconnected feature "MANY" of 400 points from MANY.TXT: x,y = 0..95 in steps of 5, z = 100 + (i*i+j*j) mod 17 |  |
| GRID300 | 300 features "GRID" imported from GRID300.DXF: line i from (10*(i mod 20), 8*(i div 20), i) by (+6,+4) |  |
| IMPDXF | imported from MADE.DXF: LINES (0,0)-(100,0); CURVES circle centre (30,40) radius 15 (65 points) and arc centre (80,40) radius 15 from 0 to 90 degrees (17 points); POINTS (10,70,2.5); WORDS "HELLO DXF" 5 high at (20,70); PLINES closed (60,60) (90,60) (90,80) (60,80), z 1 |  |
| IMPACC | two points from ACC.TXT, unconnected, comments "café Ø 45°" (code page 1252) and "END" |  |
| ALLSTUFF | HATCHD plus the contents of MADE.DXF plus "note", one point (0,-20,0) with comment "ALL": eight features | HATCHD: more features |

## Survey/Map traverses

Each as NAME.DB1 .DB2 .DB3 .KY1 .KY2, as "Ver 1 Traverse" NAMEV.RD + NAMEV.IRD, and as NAME.DXF (all layers). Pictures: NAME.png and NAMEV.png.

| Traverse | Content | Pair |
|---|---|---|
| SV1 | one shot: azimuth 90, slope distance 100, slope 0 | base |
| SV45 | azimuth 45 | SV1: azimuth |
| SVSLP | slope 10 %: horizontal 99.504, rise 9.950 | SV1: slope |
| SVSIDE | side slopes -20 % left and 20 % right at station 0 | SV1: side slopes |
| SV2 | two shots: 90/100/0, then 0/50/0 | SV1: a second shot |
| SVNEG | azimuth 270, distance 80, slope -5 % |  |
| MAPNEG.MAP, MAPNEG.DXF | Quick Map of SVNEG, default options, and its DXF | |

## Not here

- Location designs: the program refuses to save without a key ("Demonstration mode: save not allowed.").
- Terrain exports, contours, triangles, profiles: demonstration mode only, which cannot save.
- Softree ASCII export and printing: refused without a key.
- Features drawn with the mouse, curves, Break, Join, Interpolate, Shape, Close (our try left the points as they were), saved screen layouts, edited symbol or linetype tables: not tried or not obtained.
- Radial shots, station labels, ground types and closing: see ../TRAV1 and ../CREEK.

## Check

`../../notes/tools/ter.py` reads all 53 .TER. Names and points (with the .TLT offset) of 51 agree with the numbers typed or in our text files, as do flags, colour, linetype, and in one-feature files symbol and hatch. Comments agree except label formats, which it does not decode. IMPDXF and ALLSTUFF were compared by eye. The six .DB1 give the typed azimuth, slope and distance, and each traverse DXF holds the end point worked out from them.
It does not read .RD, .MAP, label formats, or which format record (symbol, hatch) belongs to which feature when there are several. See ../../notes/format.md.
