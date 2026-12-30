# Test drawings made in ZPCAD V1.00 ST (Burkhard E. Strauß, ZP Systems, Aachen, 1990)

For each name: `NAME.ZNG` (the program's drawing), `NAME.TXT` (the program's plain-text export, `KL_WRITE` of KLARTEXT.ZBS) and `NAME.png`
(the drawing loaded again after restarting the program). Created by typing the commands below on the command line, in an empty drawing
(area about x -784..784, y -500..500). Angles in radians. Unless stated: layer 0, pen/type index 0 (shown as 1), justification centre.

| name | content |
|---|---|
| POINT | POINT(-300,100), POINT(300,-100). The TXT lists none: KL_WRITE leaves points out |
| LINE | LINE(-400,-200,400,200) |
| LINEY | as LINE, y2 = 300 |
| RECT | RECTANGLE(-300,-200,300,200), stored as four lines |
| CIRCLE | CIRCLE(0,0,250) |
| ARC | CIRCLEARC(0,0,250,0,1.5708) |
| ELLIPSE | ELLIPSE(0,0,400,200,0) |
| ELLROT | as ELLIPSE, rotation 0.5236 |
| ELLARC | ELLARC(0,0,400,200,0,0,4.7124) |
| TEXT | TEXTSIZE(60); TEXT("ZPCAD TEST 123",-300,0), set A (ISONORM) |
| TEXTW | as TEXT, baseline angle 0.5236 |
| TEXTSL | as TEXT, TX_SLANT=1.2 |
| PEN2 | LINE with LA_PEN=2 |
| TYPE2 | LINE with LA_TYP=2 |
| JUSTR | LINE with LA_JUST=1 |
| LAYER1 | LINE on layer 1 (ACTIVATEPLANE(1)) |
| TWOLINE | LINE(-400,0,0,300), LINE(0,300,400,0) |
| GROUP | as TWOLINE, then ALLSELECT(), GROUP() |
| SHADE | RECTANGLE(-300,-200,300,200), ALLSELECT(), SH_DIST=40, SHADE(): 4 lines and a hatching of 17 lines on layer S1 (20) |

Not made: symbols, freehand curves, justification -1.
`../try/TEST1.ZPL` is an HPGL plot of a line and a rectangle from the first save test.

## Added by the second explore pass
| name | content |
|---|---|
| DIM | dimensions from MASS.ZBS (ordinary grouped lines, arcs, texts; TEXTSIZE(30)): MASS(1.0,2) 400 long, SMASS(1.0,0) 60 long, BMASS(1.0,1) centre (-400,-300) radius 200 angle 59.5 degrees (its text says 200.0, the radius), RMASS(1.0,1) radius 150 about (300,-150) plus CIRCLE(300,-150,150). Saved after KL_READ rebuilt it from DIM.TXT, so group links may differ from a freshly made one. DIM.png: loaded after a restart |
| DETAIL | parent: LINE(-300,300,300,300) and one detail framed by the points (+-200,+-150), shown as a crossed box; inside the detail only CIRCLE(0,0,100). DETAIL.png: loaded after a restart |
| TRIM | the seven trim functions, one test per layer (layers 0-8, all shown with SHOWALL), left to right and top to bottom: layer 0 line lengthened to a second line; 1 line split by a second line; 2 line end point moved; 3 two lines lengthened to their crossing; 4 circle trimmed to a quarter arc; 5 the same with two radius lines; 6 circle split into three arcs; 7 the same with radius lines; 8 a quarter arc trimmed back to a full circle. 9 arcs/circles, 13 lines. The radius lines made by the program (layers 5 and 7) have junk attributes (pen/type/justification bytes such as 0x9D3C and 0x9D40) although nothing was set. No TXT. TRIM.png: loaded after a restart |

## Plot files of DIM.ZNG

Plot window: two selected points (-700,-450) and (700,250); standard placement and scale 1.0. Text and dimensions come out as strokes.

| file | plotter format | content |
|---|---|---|
| DIMH.ZPL | HPGL_FA3.ZPF | HPGL |
| DIMT.ZPL | TEX.ZPF | "CS-Graphics V 1", included in TeX with \special |
| DIMC.ZPL | C_SOURCE.ZPF | C source, `void plot_all()` with `line()` calls |

## Milk-pail yoke from the film

`YOKE.ZNG` is the drawing saved on camera in ZPCAD V1.00. `YOKE.png`
shows that same file opened after restarting Hatari. `YOKE.TXT` is
the plain-text drawing exported by ZPCAD using `KL_WRITE` from
`KLARTEXT.ZBS`.

The front pattern uses millimetres. The outside is 1,100 mm wide.
Seven straight segments and three semicircles form the outline on
layer 01. The two outer R60 semicircles and the two Ø36 rope holes
share the centres (−490, 35) and (490, 35), 980 mm apart.
The R150 shoulder opening is centred at (0, −50).
Layer 02 holds five ISONORM text objects for the title, units and
working sizes. Layer S1 holds one 45° hatch with 34 strokes at 27 mm
spacing. The outline and both holes bound the hatch.

The three `.ZPL` files were written by ZPCAD. The plot window runs
from (−625, −358) to (625, 405). The two temporary points used to
set the window are outside the saved drawing.

| File | ZPCAD plotter format | Contents |
| --- | --- | --- |
| `YOKEHP.ZPL` | `HPGL_FA3.ZPF` | HPGL at the drawing's 1:1 scale. The 1,100 mm span is wider than an A3 sheet. |
| `YOKETEX.ZPL` | `TEX.ZPF` | CS-Graphics V1 strokes scaled to the format's paper area. |
| `YOKEC.ZPL` | `C_SOURCE.ZPF` | C plot function with vector strokes scaled to the format's paper area. |
