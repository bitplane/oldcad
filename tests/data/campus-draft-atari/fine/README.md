# Campus Draft: one drawing of each kind

Campus Draft, the Atari ST drawing program by Technobox GmbH (April 1988), German edition, run in Hatari 2.6.1 (monochrome ST) with EmuTOS 1.4. Each drawing is a `.DRA` (the program's own file) and a `.PLT` (its plot file, visible layers only). Coordinates are millimetres from the lower left corner of the sheet, as typed. Unless stated: A5 landscape (210 x 148), solid line, pen 3, layer 1. The French edition (ZZ-Draft 1.0) writes the same bytes for the same drawing (see `../README.md`).

Every `.DRA` below was opened again after a restart of the program, its name checked in the program's sheet information, and `pictures/NAME.png` taken then. The reader in `../../notes/read_campus.py` reads all of them and the numbers agree with those typed; each PLT holds the same records as the visible layers of its DRA. The PLT files were not each previewed in Campus Output.

## Lines, line types, pens

Base: LINE, one line (20,30)-(100,30), solid, pen 3, layer 1.

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| LINE.DRA, PLT | one line (20,30)-(100,30) | - | picture | yes |
| LINEBEG.DRA, PLT | line (20,40)-(100,30) | LINE: start point | picture | yes |
| LINEEND.DRA, PLT | line (20,30)-(100,50) | LINE: end point | picture | yes |
| LINEVERT.DRA, PLT | vertical line (20,30)-(20,110) | LINE | picture | yes |
| STY2.DRA, PLT | the line, line type 2 of the menu: long dashes (attribute byte 1a) | LINE: line type | picture | yes |
| STY3.DRA, PLT | the line, line type 3 of the menu: dash-dot (attribute byte 1c) | LINE: line type | picture | yes |
| STY4.DRA, PLT | the line, line type 4 of the menu: dash-dot-dot (attribute byte 1e) | LINE: line type | picture | yes |
| STY5.DRA, PLT | the line, line type 5 of the menu: short dashes (attribute byte 1d) | LINE: line type | picture | yes |
| STY6.DRA, PLT | the line, line type 6 of the menu: dots (attribute byte 1b) | LINE: line type | picture | yes |
| PEN1.DRA, PLT | the line with pen 1 (attribute byte 09) | LINE: pen | picture | yes |
| PEN2.DRA, PLT | the line with pen 2 (attribute byte 11) | LINE: pen | picture | yes |
| PEN4.DRA, PLT | the line with pen 4 (attribute byte 21) | LINE: pen | picture | yes |

## Numbers, sheet, units, origin

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| NEGATIVE.DRA, PLT | line (-30,-20)-(-10,-5), off the sheet | LINE | picture | yes |
| LARGE.DRA, PLT | line (1000,2000)-(5000,3000), off the sheet | LINE | picture | yes |
| FRACTION.DRA, PLT | line (20.125,30.3)-(100.7,45.55) | LINE | picture | yes |
| TINY.DRA, PLT | line (20,30)-(20.01,30): 0.01 mm long | LINE | picture | yes |
| SHEETA4.DRA, PLT | the line on an A4 sheet, 297 x 210 | LINE: sheet | picture | yes |
| SHEETA3.DRA, PLT | the line on an A3 sheet, 420 x 297 | LINE: sheet | picture | yes |
| SHEETA2.DRA, PLT | the line on an A2 sheet, 594 x 420 | LINE: sheet | picture | yes |
| ORIGIN.DRA, PLT | origin set to (50,40), then the line typed as (20,30)-(100,30): stored as (70,70)-(150,70). The origin itself is not stored | LINE | picture | yes |
| UNITCM.DRA, PLT | units set to cm, line typed as (2,3)-(10,3): stored as (20,30)-(100,30) mm, same as LINE | LINE: units | picture | yes |

## Shapes and drawing tools

There are no polyline or rectangle records: both are separate lines.

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| POLYOPEN.DRA, PLT | chained lines (20,30)-(100,30)-(100,90)-(150,110) | - | picture | yes |
| POLYSHUT.DRA, PLT | closed chain (20,30)-(100,30)-(100,90)-(20,30) | POLYOPEN | picture | yes |
| RECT.DRA, PLT | rectangle tool, corner (20,30), 80 x 50: four lines | - | picture | yes |
| CIRCLE.DRA, PLT | circle, centre (100,70), radius 40 (arc with sweep 360) | - | picture | yes |
| CIRCLE2.DRA, PLT | circle, centre (100,70), radius 30 | CIRCLE: radius | picture | yes |
| ARC90.DRA, PLT | arc, centre (100,70), from (140,70), sweep +90 | - | picture | yes |
| ARC270.DRA, PLT | arc, centre (100,70), from (100,110), sweep +270 | ARC90 | picture | yes |
| ARCZERO.DRA, PLT | arc, centre (100,70), radius 39.598, from (128,42) to (128,98): +90 across angle 0 | - | picture | yes |
| ARC3CCW.DRA, PLT | three-point arc (140,70), (100,110), (60,70): sweep +180 | - | picture | yes |
| ARC3CW.DRA, PLT | three-point arc (60,70), (100,110), (140,70): sweep -180 | ARC3CCW: direction | picture | yes |
| PARALLEL.DRA, PLT | the line (20,30)-(100,30) and its parallel (50,90)-(130,90) | LINE | picture | yes |
| PERPEND.DRA, PLT | the line and a perpendicular (50,50)-(50,90) | LINE | picture | yes |
| TANGENT.DRA, PLT | circle centre (100,70) radius 30 and a tangent (60,100)-(140,100) | - | picture | yes |
| NORMAL.DRA, PLT | the circle and a "normal" (radial) line (150,70)-(170,70) | - | picture | yes |
| FILLET.DRA, PLT | lines (20,30)-(100,30) and (20,30)-(20,90), corner rounded with radius 10: lines from (30,30) and (20,40), arc centre (30,40), sweep -90 | - | picture | yes |
| TRIM.DRA, PLT | lines (20,60)-(120,60) and (60,20)-(60,100) trimmed to (20,60)-(60,60) and (60,20)-(60,60) | - | picture | yes |

## Changing objects

Base: XBASE, an L of two lines (30,30)-(70,30) and (30,30)-(30,50).

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| XBASE.DRA, PLT | the L | - | picture | yes |
| XMOVE.DRA, PLT | the L moved 60 up | XBASE: moved | picture | yes |
| XCOPY.DRA, PLT | the L and a copy 60 up | XBASE: copied | picture | yes |
| XMIRROR.DRA, PLT | the L, an axis line (100,20)-(100,120), and the mirrored L at x=170 | XBASE: mirrored | picture | yes |
| XSCALE.DRA, PLT | the L and a copy made with reference points giving twice the size and 90 degrees: (100,30)-(100,110) and (100,30)-(60,30) | XBASE: scaled and turned | picture | yes |
| XROTATE.DRA, PLT | the L and three copies rotated 30, 60 and 90 degrees about (50,50) | XBASE: rotated | picture | yes |

## Erasing

A deleted object leaves nothing in the file.

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| ERASED.DRA, PLT | LINE plus a second line that was erased: same bytes as LINE | LINE | picture | yes |
| ERASEBOX.DRA, PLT | a rectangle and a line (150,30)-(150,90); area eraser removed the rectangle | - | picture | yes |
| ERASETXT.DRA, PLT | texts HELLO (30,40) and WORLD (30,80); WORLD erased | TEXT | picture | yes |
| ERASEDIM.DRA, PLT | a line with a distance dimension; the dimension erased | - | picture | yes |

## Layers

The state byte of a layer: 0 hidden, 1 visible, 2 active.

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| LAYERS2.DRA, PLT | the line on layer 1, line (20,60)-(100,60) on layer 2 (active) | LINE: second layer | picture | yes |
| LAYER2.DRA, PLT | only the layer-2 line; layer 1 is there and empty | LAYERS2 | picture | yes |
| LAYERHID.DRA, PLT | as LAYERS2 with layer 2 hidden and layer 1 active. The PLT holds only the layer-1 line | LAYERS2: hidden | picture | yes |
| LAYER9.DRA, PLT | the line on layer 9 | LINE: layer number | picture | yes |

## Text

Base: TEXT, "HELLO" at (30,40), height 5 mm, angle 0, upright.

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| TEXT.DRA, PLT | HELLO | - | picture | yes |
| TEXTPOS.DRA, PLT | HELLO at (50,70) | TEXT: position | picture | yes |
| TEXTSTR.DRA, PLT | HELLP | TEXT: one letter | picture | yes |
| TEXTH10.DRA, PLT | height 10 | TEXT: height | picture | yes |
| TEXTA45.DRA, PLT | angle 45 | TEXT: angle | picture | yes |
| TEXTA270.DRA, PLT | angle 270 | TEXT: angle | picture | yes |
| TEXTUND.DRA, PLT | underlined (underline field 1) | TEXT: underline | picture | yes |
| TEXTITAL.DRA, PLT | italic (slant field 75, upright is 90) | TEXT: slant | picture | yes |
| TEXTPUNC.DRA, PLT | "ab-XY +1.5 (2*3)/4 = %,.;:!?" | - | picture | yes |
| TEXTLONG.DRA, PLT | height 3 at (10,40): typed "...THE LAZY DOG 0123456789", the field holds 40 characters and stored "THE QUICK BROWN FOX JUMPS OVER THE LAZY9" | - | picture | yes |
| TEXT2LN.DRA, PLT | multi-line input ONE, TWO, THREE from (30,80): three separate records, 9 mm apart | - | picture | yes |
| TEXTACC.DRA, PLT | height 8, the seven characters ä ö ü Ä Ö Ü § (Atari bytes 84 94 81 8E 99 9A DD); typed with the German EmuTOS ROM | - | picture | yes |

## Dimensions

Text height 3.5, pen 2: the program's own defaults.

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| DIMDIST.DRA, PLT | line (30,30)-(110,30), distance dimension at y=50: "80.0" | - | picture | yes |
| DIMOWN.DRA, PLT | the same with the value typed over: "ABOUT 80" | DIMDIST: text | picture | yes |
| DIMPOS.DRA, PLT | dimension line at y=70 | DIMDIST: position | picture | yes |
| DIMVERT.DRA, PLT | vertical line (30,30)-(30,100), dimension at x=10: "70.0" | - | picture | yes |
| DIMSLANT.DRA, PLT | line (30,30)-(90,110), dimension beside it: "100.0" | - | picture | yes |
| DIMANG.DRA, PLT | two lines from (30,30), angle dimension "90.0" | - | picture | yes |
| DIMCIRC.DRA, PLT | circle centre (100,70) radius 30, full-circle dimension with leader: "60.0" (type 16) | - | picture | yes |
| DIMDIAM.DRA, PLT | the circle, diameter dimension across it: "60.0" (type 17) | DIMCIRC: kind | picture | yes |
| DIMRAD.DRA, PLT | the circle, radius dimension: "R30.0" (type 17) | DIMDIAM: kind | picture | yes |
| DIMRADA.DRA, PLT | radius dimension on a quarter arc, radius 30 | DIMRAD: arc instead of circle | picture | yes |

## Hatching

Base: rectangle (30,30)-(110,90). The working contour stays in the DRA on a hidden layer 0; the PLT does not have it.

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| HATCH.DRA, PLT | hatched at 45 degrees, spacing 5 | - | picture | yes |
| HATANG.DRA, PLT | angle 90 | HATCH: angle | picture | yes |
| HATGAP.DRA, PLT | spacing 10 | HATCH: spacing | picture | yes |
| HATISLE.DRA, PLT | with an inner rectangle (50,50), 30 x 20, left empty | HATCH: island | picture | yes |
| HATHOLE.DRA, PLT | with an inner circle, centre (70,60) radius 15, left empty | HATCH: round hole | picture | yes |
| HATCLEAR.DRA, PLT | contour layer deleted afterwards: no layer 0 | HATCH: contour layer | picture | yes |
| HATERASE.DRA, PLT | hatch removed with the hatch eraser; rectangle and hidden contour stay | HATCH: erased | picture | yes |
| HATEMPTY.DRA, PLT | the contour frame caught too little: a hatch header with 0 strokes and bounds (0,0),(2097152,2097152), no lines | HATCH | picture | yes |

## Symbols

Library symbols are placed as ordinary lines and arcs. ELL: lines (30,30)-(60,30), (30,30)-(30,50), circle (50,45) r5, reference points (30,30), (60,30). BOX: rectangle (30,30) 30 x 20, same reference points.

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| SYMSAME.DRA, PLT | ELL placed at (100,30), same size and direction | - | picture | yes |
| SYMTWICE.DRA, PLT | ELL placed at (100,30) and (100,80) | SYMSAME: second copy | picture | yes |
| SYMTURN.DRA, PLT | ELL turned 90 degrees at (100,30) | SYMSAME: angle | picture | yes |
| SYMBIG.DRA, PLT | ELL at (80,40), twice the size | SYMSAME: scale | picture | yes |
| SYMBOX.DRA, PLT | BOX at (100,60) | - | picture | yes |

## Larger drawings

| File | Contents | Pair of / differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| BIG.DRA, PLT | a 20 x 6 rectangle and a circle of radius 3, copied 71 times at 5 degrees round (105,74): 288 lines and 72 circles | - | picture | yes |
| EVERYTH.DRA, PLT | layer 1: rectangle hatched (45 degrees, 4 mm), circle, quarter arc, dash-dot and long-dash lines, text "CAMPUS 1988", a distance dimension; layer 2 (active): circle and text "LAYER 2"; layer 0: hatch contour | - | picture | yes |

## Symbol libraries

All were made in the program (Datei > Bibliothek Erstellen, Global > Symbole definieren). Each was activated again after a restart; `pictures/NAME.png` shows the program's list of its symbols.

| File | Contents | Pair of / differs |
| --- | --- | --- |
| SYMONE.SYM | ELL | - |
| SYMTWO.SYM | ELL and BOX | SYMONE: second entry |
| SYMDEL.SYM | BOX deleted: still in the file, first byte 255 | SYMTWO: deleted |
| SYMPACK.SYM | the same library after activating it once more: BOX is gone | SYMDEL: rewritten |

## Also here

`EMPTY.PLT` is the plot file of an empty drawing (24 bytes, header only). The program writes no `.DRA` for an empty drawing: Sichern als does nothing.

## Not here

- Plot lists (`.LST`), plotter files (`.PLO`) and printer output come from Campus Output, not the editor; `../README.md` has examples of the first two.
- Points, polylines, ellipses, splines, freehand, solid fill and groups: the program has none.
- Line width: the pen number stands for it; `../README.md` and the PEN drawings here cover pens.
- A mirrored symbol: placing by two points turns and scales but cannot mirror.
- Renamed or locked layers: the program has neither.
- Chained arcs, editing an existing text or dimension, changing the type of drawn lines: named in the program's messages, but no way to call them was found.
- ß and ° in a text: not typed.

## Pictures that look alike

The editor draws every pen with the same width, and an unchanged shape looks the same: `LINE`, the `PEN` drawings, `UNITCM` and `ERASED`; `ERASETXT` and `TEXT`; `HATERASE` and `HATEMPTY`; `ARC3CCW` and `ARC3CW` (the same curve drawn both ways). `NEGATIVE` and `LARGE` lie off the sheet and `TINY` is 0.01 mm long, so their pictures are blank. The files differ as the table says, except `LINE`, `UNITCM` and `ERASED`, which are byte for byte the same. In `TEXTACC` the program's lettering has no § and shows a small mark.
