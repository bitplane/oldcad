# Finer test drawings: ZPCAD V1.00 ST

ZPCAD V1.00 (Burkhard E. Strauß, ZP Systems, Aachen, 1990), Atari ST, run in Hatari (ST, 4 MB, monochrome, EmuTOS 1.4).
Made by typing commands on ZPCAD's command line, one empty drawing each (FREEHAND: mouse strokes).
Each was saved, then loaded again in a freshly started program; the picture is that screen, after REDRAW(), with the file name checked in the I/O form first.
`NAME.ZNG` is the program's own format (notes/format.md, reader notes/tools/zng.py). `NAME.TXT` is ZPCAD's plain-text export
(`KL_WRITE` of KLARTEXT.ZBS, made from the reopened drawing; it leaves out points).

Unless the table says otherwise: coordinates in drawing units (area x -784..784, y -500..500, y up), angles in radians, layer 0 (screen: 01),
pen and type 0 (screen: 1), justification 0.
The pictures are black and white, so pens, types and justification do not show in them.
Lines from RECTANGLE, POLYGON and the like are stored newest first.

| file | content | pair of | what differs | picture | opened again | export |
|---|---|---|---|---|---|---|
| BASE | line (-400,-200)-(400,200); pen, type, justification 0; layer 0; all settings as at program start |  |  | png | yes | TXT |
| PEN7 | line (-400,-200)-(400,200), LA_PEN=7 (screen: pen 8) | BASE | pen of the line (and the current pen in the header: the setting was still 7 when saved) | png | yes | TXT |
| TYP7 | line (-400,-200)-(400,200), LA_TYP=7 (screen: type 8) | BASE | line type | png | yes | TXT |
| JUST2 | line (-400,-200)-(400,200), drawn after typing LA_JUST=2 (outside the documented range -1..1) | BASE | justification byte, if the program took the value | png | yes | TXT |
| JUSTM | line (-400,-200)-(400,200), drawn after typing LA_JUST=0-1 (the documented -1, left/below) | BASE | see format notes: no difference | png | yes | TXT |
| SETPEN | line (-400,-200)-(400,200); LA_PEN=5 set after drawing, before saving | BASE | only the current pen setting | png | yes | TXT |
| SETTXT | line (-400,-200)-(400,200); TEXTSIZE(60) set before saving, no text | BASE | only the text size settings | png | yes | TXT |
| SETSHD | line (-400,-200)-(400,200); SH_DIST=40 set before saving, no hatching | BASE | nothing: the hatch spacing is not stored | png | yes | TXT |
| CURPL3 | line (-400,-200)-(400,200) on layer 0; current layer 3 when saved | BASE | only the current layer | png | yes | TXT |
| PL19 | line (-400,-200)-(400,200) on layer 19 (screen: 20) | BASE | layer | png | yes | TXT |
| PL2 | line (-400,-200)-(400,200) on layer 0 and line (-400,200)-(400,-200) on layer 1 | BASE | second line on another layer | png | yes | TXT |
| PL2HIDE | as PL2, with layer 1 hidden (HIDEPLANE(1)) when saved | PL2 | layer 1 hidden when saved (only the order of the two lines in the file differs; both show on reopening) | png | yes | TXT |
| AREA2 | line (-400,-200)-(400,200) with the drawing area set by SETAREA(-1568,-1000,2000) | BASE | drawing area | png | yes | TXT |
| NUMFRAC | line (-0.5,0.25)-(123.456,-78.9), then line (-700.125,-450.375)-(-1.001,0.001) |  |  | png | yes | TXT |
| NUMBIG | line (-100000,-50000)-(100000,50000) in SETAREA(-160000,-100000,200000), all typed with .0 | BASE | very large numbers | png | yes | TXT |
| NUMSMALL | line (-0.4,-0.2)-(0.4,0.2) in SETAREA(-1.568,-1,2) | BASE | very small numbers | png | yes | TXT |
| EMPTY | nothing |  |  | png | yes | TXT |
| CIRCOFF | circle centre (100,50) radius 250 |  |  | png | yes | TXT |
| CIRPEN | circle centre (100,50) radius 250, LA_PEN=1 | CIRCOFF | pen | png | yes | TXT |
| ARCMID | arc centre (100,50) radius 250 from 1.5708 to 3.1416 | CIRCOFF | start and end angle | png | yes | TXT |
| ARCWRAP | arc centre (100,50) radius 250 from 4.7124 to 1.5708, counter-clockwise across 0 (right half) | ARCMID | angles | png | yes | TXT |
| ELLARCW | ellipse arc centre (100,50), radii 400 and 200, turned 0.5236, from 1.5708 to 3.1416 |  |  | png | yes | TXT |
| DELETED | circle (0,0) r 100 drawn, selected and deleted (bin not emptied), then line (-400,-200)-(400,200) | BASE | a deleted object in the bin | png | yes | TXT |
| ORDERLC | line (-400,-200)-(400,200) drawn first, then circle (0,0) r 100 |  |  | png | yes | TXT |
| ORDERCL | circle (0,0) r 100 drawn first, then line (-400,-200)-(400,200) | ORDERLC | drawing order | png | yes | TXT |
| TXTBASE | text "ABC abc 123" at (-300,100), height 60, width 60, font A |  |  | png | yes | TXT |
| TXTPEN | text "ABC abc 123" at (-300,100), height 60, width 60, font A, LA_PEN=1 | TXTBASE | pen | png | yes | TXT |
| TXTWIDE | text "ABC abc 123" at (-300,100), height 60, width 30 (TX_WIDTH=30), font A | TXTBASE | character width | png | yes | TXT |
| TXTJL | text "ABC abc 123" at (-300,100), height 60, width 60, font A, LA_JUST=-1 typed | TXTBASE | nothing: the two files are identical | png | yes | TXT |
| TXTJR | text "ABC abc 123" at (-300,100), height 60, width 60, font A, LA_JUST=1 | TXTBASE | justification byte | png | yes | TXT |
| TXTSETB | text "ABC abc 123" at (-300,100), height 60, width 60, font B (ROMAN), TX_SET=1 | TXTBASE | font | png | yes | TXT |
| TXTSETC | text "ABC abc 123" at (-300,100), height 60, width 60, font C (GOTHIC), TX_SET=2 | TXTBASE | font | png | yes | TXT |
| TXTSETE | text "ABC abc 123" at (-300,100), height 60, width 60, font E (GREEK), TX_SET=4 | TXTBASE | font | png | yes | TXT |
| TXTUML | text typed as "\8E\99\9A\84\94\81\9E" (Atari codes of the German umlauts and sharp s), height 60, at (-300,100) | TXTBASE | accented characters | png | yes | TXT |
| TXTLONG | (picture made with TX_POINT=1, else it shows as a box) text "The quick brown fox jumps over the lazy dog. 0123456789 +-*/=.,:;!?()" at (-760,100), height 22 |  |  | png | yes | TXT |
| POLY | POLYGON() through (-400,-200) (-200,200) (0,-100) (200,250) (400,0): four lines; the points removed |  |  | png | yes | TXT |
| CPOLY | CPOLYGON() through the same five points: five lines | POLY | closed | png | yes | TXT |
| HEXAGON | N_ECK(6,0,0,250): regular hexagon |  |  | png | yes | TXT |
| ARROW | line (-400,-200)-(400,200), then ARROW(40) on it | BASE | arrow head (extra lines) | png | yes | TXT |
| ROUND | lines (-300,-200)-(300,-200)-(300,200), corner rounded with ROUNDOFF(80) |  |  | png | yes | TXT |
| MARKERS | MARKER(x,0,type,40) for types 0-9 at x = -450, -350 ... 450 |  |  | png | yes | TXT |
| MOVED | line (-400,-200)-(400,200), then MOVE_TRANSLATE(100,150) | BASE | moved | png | yes | TXT |
| ROTATED | line (-400,-200)-(400,200) turned 30 degrees about the point (0,0) with MOVE_ROTATE(30) | BASE | turned | png | yes | TXT |
| MIRTXT | text "ABC" at (100,100) height 60, copied by COPY_REFLECT() in the y axis (the copy is stored with height -60, angle pi) |  |  | png | yes | TXT |
| MIRARC | arc centre (200,50) radius 150 from 0 to 1.5708, copied by COPY_REFLECT() in the y axis; the program draws and stores the copy as three quarters of a circle, not as the mirrored quarter |  |  | png | yes | TXT |
| FREEHAND | one freehand curve drawn with the mouse (FREEBEND): stored as short lines |  |  | png | yes | TXT |
| UGCIRC | circles (-250,0) and (250,0), radius 150 |  |  | png | yes | TXT |
| GRCIRC | as UGCIRC, then ALLSELECT(), GROUP() | UGCIRC | grouped | png | yes | TXT |
| UGTEXT | texts "EINS" at (-300,0) and "ZWEI" at (100,0), height 60 |  |  | png | yes | TXT |
| GRTEXT | as UGTEXT, grouped | UGTEXT | grouped | png | yes | TXT |
| UGMIX | line (-400,-200)-(400,-200), circle (0,0) r 100, text "ABC" at (-300,200) height 60 |  |  | png | yes | TXT |
| GRMIX | as UGMIX, all in one group | UGMIX | grouped | png | yes | TXT |
| GRTWO | two groups of two horizontal lines: x -400..-100 at y 100 and -100; x 100..400 at y 100 and -100 |  |  | png | yes | TXT |
| UGDET | detail framed by (-300,-100) (-100,-100) (-100,100), empty, and line (100,0)-(300,0) |  |  | png | yes | TXT |
| GRDET | as UGDET, detail and line grouped | UGDET | grouped | png | yes | TXT |
| SHBASE | rectangle (-300,-200)-(300,200), stored as four lines, hatched with SHADE() at SH_DIST=100, 45 degrees |  |  | png | yes | TXT |
| SHCUR | rectangle (-300,-200)-(300,200), stored as four lines, hatched with SHADE() at SH_DIST=100, 45 degrees, hatch layers switched off (SHPLANE(-1)): the hatching goes on layer 0 | SHBASE | layer of the hatching | png | yes | TXT |
| GRSHADE | as SHCUR, then rectangle and hatching grouped | SHCUR | grouped | png | yes | TXT |
| GRSHADE2 | two pairs of lines (-400,0)-(-200,200)-(0,0) and (0,0)-(200,200)-(400,0), each turned into a hatching object with MAKESHADE(), the two then grouped |  |  | png | yes | TXT |
| SHANG0 | rectangle (-300,-200)-(300,200), stored as four lines, hatched at SH_DIST=100, SH_ANGLE=0 | SHBASE | hatch angle | png | yes | TXT |
| SHDIST50 | rectangle (-300,-200)-(300,200), stored as four lines, hatched at SH_DIST=50, 45 degrees | SHBASE | hatch spacing | png | yes | TXT |
| SHPL2 | rectangle (-300,-200)-(300,200), stored as four lines, hatched with SHADE() at SH_DIST=100, 45 degrees, hatching on layer S2 (SHOWPLANE(21), SHPLANE(1)) | SHBASE | hatch layer | png | yes | TXT |
| SHPEN | SHBASE loaded again, everything given pen 1 with LASET() (lines and hatching), saved as a new file; the load has reversed the order of the objects in the file | SHBASE | pen | png | yes | TXT |
| SHHOLE | rectangle (-300,-200)-(300,200), stored as four lines with circle (0,0) r 120 as a hole, hatched at SH_DIST=40 |  |  | png | yes | TXT |
| MKSHADE | lines (-400,0)-(0,300)-(400,0) turned into one hatching object with MAKESHADE() |  |  | png | yes | TXT |
| DETEMPTY | one empty detail framed by the points (-300,-200) (300,-200) (300,200) |  |  | png | yes | TXT |
| DETLINE | as DETEMPTY, line (-200,-150)-(200,-150) moved into it with TRDETAIL() (the detail also holds its three definition points) | DETEMPTY | one line inside | png | yes | TXT |
| DETNEST | detail framed as DETEMPTY with a second detail (-200,-100) (200,-100) (200,100) inside it (details show as their frames; contents are inside) |  |  | png | yes | TXT |
| DETCOPY | detail (-300,-200) (-100,-200) (-100,-50) holding line (-250,-180)-(-150,-130), copied by COPY_TRANSLATE(400,250) |  |  | png | yes | TXT |
| DETROT | the same detail turned 30 degrees about (0,0) with MOVE_ROTATE(30) |  |  | png | yes | TXT |
| DETMIR | the same detail copied by COPY_REFLECT() in the y axis |  |  | png | yes | TXT |
| MANY | 256 objects: line, circle r 30, half circle r 45, text "N" (height 20) in a cell at (-720..-600,-440), copied into an 8 x 8 grid with steps 180 and 110 |  |  | png | yes | TXT |
| ALL | a bit of everything: a detail with a line, rectangle with a circular hole hatched at 30, circle, arc, tilted ellipse, text, dashed line in pen 3 type 4, line on layer 2, two points |  |  | png | yes | TXT |

## Pictures that are the same

Pens, types, justification, grouping, order, settings and layer visibility do not show, so these look alike while the files differ:
BASE, CURPL3, DELETED, JUST2, JUSTM, PEN7, PL19, SETPEN, SETSHD, SETTXT, TYP7; CIRCOFF, CIRPEN; TXTBASE, TXTJL, TXTJR, TXTPEN;
the UG/GR pairs; ORDERLC, ORDERCL; PL2, PL2HIDE; SHBASE, SHCUR, GRSHADE, SHPEN, SHPL2. AREA2 and NUMSMALL look alike because the line
has the same share of the area. A detail shows as its frame only (DETEMPTY, DETLINE, DETNEST). TXTJL and SETSHD are byte for byte the same as their base, and JUSTM differs only in the text size then in force:
the setting was either not taken (LA_JUST=-1) or is not stored (SH_DIST). The small square in a corner of each picture is the pointer.

## Not here

- Empty text: ZPCAD refuses it (`ES WURDE VERSUCHT EIN TEXT ZU ERZEUGEN DER 0 ZEICHEN HAT.`).
- Spline: no such object (a freehand curve is short lines). Fill: only hatching. Symbols and libraries: only details (above).
- 3D, building, surveying and sewing objects: the program has none.
- Dimensions, the trim functions and a plot in HPGL, TeX and C form are in the folder above (DIM, TRIM, DIM?.ZPL).
- Other units, origin or sheet size: the program has only the drawing area (AREA2, NUMBIG, NUMSMALL) and the plot window, which these drawings do not set.
- No DXF export: no command set for it is on the disk we have.
