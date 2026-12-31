# Visual CADD 2.04: one thing per file

Drawn in the IMSI evaluation of Corel Visual CADD 2.04 (Numera Software Corporation) under Wine 11.0, on 29 and 31 December 2026. Numbers are what was typed, in inches (the default unit). Unless a row says otherwise: a new document, layer 0, colour 12, line type 0, width 0, after a zoom window (0,0)-(12,8).

All VCD files were opened again after a restart of the program, and each picture is the program's own display of the reopened file. 20 of them were also saved as GCD (Generic CADD 6.0), DWG and DXF (AutoCAD R11/R12) and WMF. GCD, DWG and DXF were opened again in Visual CADD (pictures after Zoom All and Zoom Out); WMF pictures are rendered by LibreOffice, not by the program. A plot file (HP-GL) is in ../line.plt.

The program keeps some settings from one drawing to the next, so two files can differ in more than the row says: the last symbol name (at 0x4c9 in the settings), the current text, hatch and dimension settings, and view bytes. Compare records, not whole files.

## One line and its attributes

| File | Contents | Picture | Also saved as |
| --- | --- | --- | --- |
| BASE.VCD | line (1,2)-(7,5); colour 12, layer 0, line type 0, width 0. The partner of most files below. | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| COLOR1.VCD | vs BASE: colour 1 | picture |  |
| COLOR3.VCD | vs BASE: colour 3 | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| COLOR255.VCD | vs BASE: colour 255 | picture |  |
| LAYER1.VCD | vs BASE: layer 1 | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| LAYER200.VCD | vs BASE: layer 200 | picture |  |
| LTYPE1.VCD | vs BASE: line type 1 | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| LTYPE2.VCD | vs BASE: line type 2 | picture |  |
| WIDTH1.VCD | vs BASE: line width 1 | picture |  |
| WIDTH5.VCD | vs BASE: line width 5 | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| LINE2.VCD | vs BASE: second line (1,4)-(7,7) | picture |  |
| LINENEG.VCD | line (-1,-2)-(7,5) | picture |  |
| LINEREV.VCD | vs BASE: entered the other way round, (7,5)-(1,2) | picture |  |
| LINEMM.VCD | vs BASE: entry and display unit millimetres, typed (25.4,50.8)-(177.8,127). Stored in inches: the same numbers as BASE | picture |  |

## Objects

| File | Contents | Picture | Also saved as |
| --- | --- | --- | --- |
| POINT.VCD | point (3,4) | picture |  |
| CIRC2P.VCD | circle, command C2: centre (6,4), point (8,4) | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| CIRC3P.VCD | same circle by three points (8,4), (6,6), (4,4) (C3) | picture |  |
| CIRCDIA.VCD | same circle by diameter (4,4), (8,4) (CD) | picture |  |
| ARC3P.VCD | arc (A3) through (8,4), (6,6), (4,4) | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| ARCCW.VCD | the same arc entered the other way, (4,4), (6,6), (8,4) | picture |  |
| ARC0.VCD | arc across 0 degrees, centre about (6,4), radius 2: (7.732,3), (8,4), (7.732,5) | picture |  |
| ARC2P.VCD | quarter arc (A2): entered (6,4), (8,4), (6,6) | picture |  |
| ELLIPSE.VCD | ellipse (EP): entered (6,4), (10,4), (6,6). Both half axes are 2 (equal axes: it is a circle) | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| ELLARC.VCD | elliptical arc (EA): entered (6,4), (10,4), (6,6), (10,4), (6,6). Equal axes, so a circular arc | picture |  |
| ELLIPSE2.VCD | uneven ellipse (EP): axis ends (2,4), (10,4), third point (6,5.5): half axes 4 and 1.5 | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| ELLROT.VCD | vs ELLIPSE2: turned 30 degrees about (6,4) with Rotate | picture |  |
| ELLARC2.VCD | arc of the ELLIPSE2 ellipse (EA), from (10,4) to (6,5.5) | picture |  |
| RECT.VCD | rectangle (R2) corners (1,1), (7,5) | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| RECT3P.VCD | turned rectangle (R3): (2,1), (8,3), (7,6) | picture |  |
| POLY.VCD | regular hexagon (PC): centre (6,4), point (8,4) | picture |  |
| LINECONT.VCD | open continuous line (LC): (1,1), (5,1), (5,5) | picture |  |
| LINEDBL.VCD | double line (LD) picked (1,2), (7,2), default widths | picture |  |
| CURVE.VCD | curve (CV) through (1,1), (3,5), (5,2), (8,6) | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| BEZCONT.VCD | continuous Bezier (BC): entered (1,1), (4,1), (2,4), (3,5) | picture |  |

## Text (vector font unless said)

| File | Contents | Picture | Also saved as |
| --- | --- | --- | --- |
| TEXTABC.VCD | text "ABC" at (1,1), HELVET vector font, height 1.2 | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| TEXTABD.VCD | vs TEXTABC: "ABD" | picture |  |
| TEXTMOVE.VCD | vs TEXTABC: at (1,3) | picture |  |
| TEXTH2.VCD | vs TEXTABC: height 2 | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| TEXTR90.VCD | vs TEXTABC: rotation 90 degrees | picture |  |
| TEXTBOLD.VCD | vs TEXTABC: bold | picture |  |
| TEXTITAL.VCD | vs TEXTABC: italic | picture |  |
| TEXTUNDR.VCD | vs TEXTABC: underline | picture |  |
| TEXT2LN.VCD | two lines "ABC", "DEFGH" at (6,4), left justified | picture |  |
| TEXTCENT.VCD | vs TEXT2LN: centred | picture |  |
| TEXTRGHT.VCD | vs TEXT2LN: right justified | picture |  |
| TEXTSPC.VCD | vs TEXT2LN: line spacing 250 % (default 150) | picture |  |
| TEXTLONG.VCD | one line of 109 characters: the 0123456789 pangram twice | picture |  |
| TEXTACC.VCD | "é ü ñ ß ° ± ø" (Windows-1252) | picture |  |
| TEXTFONT.VCD | vs TEXTABC: TrueType font Liberation Sans (a font of the Linux host, not one of Visual CADD) | picture |  |
| TEXTSLNT.VCD | vs TEXTABC: slant 15 degrees | picture |  |
| TEXTASP.VCD | vs TEXTABC: aspect 2 | picture |  |
| TEXTCSPC.VCD | vs TEXTABC: character spacing 80 % (default 20) | picture |  |
| TEXTMONO.VCD | monospace on, "WIM" | picture |  |
| TEXTFILL.VCD | vs TEXTABC: filled | picture |  |

## Dimensions and leader

| File | Contents | Picture | Also saved as |
| --- | --- | --- | --- |
| DIMHOR.VCD | linear dimension (DL) (1,2)-(7,2) placed at (4,4); no line under it; default style, so the label is huge | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| DIMHOR8.VCD | linear dimension (1,2)-(9,2) placed at (5,4), default style | picture |  |
| DIMVER.VCD | (2,1)-(2,7) placed at (4,4), default style | picture |  |
| DIMSLANT.VCD | (1,1)-(7,5) placed at (3,5), default style | picture |  |
| DIMHORS.VCD | line (1,2)-(7,2) and its dimension placed at (4,4); dimension text height 0.3, arrow size 0.25 | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| DIMARROW.VCD | vs DIMHORS: the next arrow type in the list | picture |  |
| DIMRAD.VCD | circle centre (6,4) radius 2 and a radius dimension (DR), text 0.3 | picture |  |
| DIMDIA.VCD | vs DIMRAD: diameter dimension (DD) | picture |  |
| DIMANG.VCD | lines from (2,2) to (8,2) and (6,6), angle dimension (DA): vertex (2,2), rays (8,2), (6,6), placed (6,3.5) | picture |  |
| LEADER.VCD | leader (LE) (2,2), (4,5), (6,5), text "NOTE", side (7,5) | picture |  |

## Hatch and fill

| File | Contents | Picture | Also saved as |
| --- | --- | --- | --- |
| HATCH.VCD | rectangle (2,1)-(9,7) with seed hatch (HD) at (4,4): ZIGZAG, angle 0, scale 12 | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| HATCH45.VCD | vs HATCH: angle 45 | picture |  |
| HATCHS6.VCD | vs HATCH: scale 6 | picture |  |
| HATCHSQ.VCD | vs HATCH: pattern SQUARE | picture |  |
| FILL.VCD | rectangle (2,1)-(9,7) with seed solid fill (FD) at (4,4) | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| ISLAND.VCD | rectangle (2,1)-(9,7) and circle centre (6,4) radius 1, no hatch | picture |  |
| HATCHISL.VCD | ISLAND hatched from (3,2): two loops | picture |  |
| FILLISL.VCD | ISLAND filled from (3,2): two loops | picture |  |

## Things done to the BASE line

| File | Contents | Picture | Also saved as |
| --- | --- | --- | --- |
| MOVED.VCD | moved (MV) from (1,1) to (2,3): (2,4)-(8,7) | picture |  |
| ROTATED.VCD | rotated 90 degrees about (4,3.5): (5.5,0.5)-(2.5,6.5) | picture |  |
| MIRRORED.VCD | mirrored (MI) in x = 8, original kept: second line (15,2)-(9,5) | picture |  |
| SCALED.VCD | scaled 1.5 x 1.5 about (1,2): (1,2)-(10,6.5) | picture |  |
| ERASED.VCD | two lines, the second erased (EL): one left | picture |  |
| UNDONE.VCD | two lines, the second undone (OO): one left | picture |  |

## Numbers

| File | Contents | Picture | Also saved as |
| --- | --- | --- | --- |
| NUMFRAC.VCD | line (1.23456789,2.3456789)-(6.54321,4.000000001) | picture |  |
| NUMBIG.VCD | line (0,0)-(1000000,500000), saved after Zoom All | picture |  |
| NUMSMALL.VCD | line (0.000001,0.000002)-(0.000005,0.000003); the picture is after Zoom All | picture |  |

## Layers (lines (1,2)-(7,5) on layer 0 and (1,4)-(7,7) on layer 1)

| File | Contents | Picture | Also saved as |
| --- | --- | --- | --- |
| LAYNAMED.VCD | layer 1 was renamed WALLS, but the file does not hold the name | picture |  |
| LAYHIDE.VCD | layer 1 hidden (Visual CADD warns of hidden layers on opening) | picture |  |
| LAYLOCK.VCD | layer 1 with editing switched off (pencil button of the Layer Manager) | picture |  |
| LAYHID2.VCD | both lines, layer 1 hidden: the picture shows one line of the two | picture |  |
| LAYSHO2.VCD | vs LAYHID2: layer 1 shown, both lines in the picture | picture |  |

## Symbols (BRACKET = lines (1,2)-(3,2)-(3,3), handle (1,2); the source lines stay in the drawing unless said)

| File | Contents | Picture | Also saved as |
| --- | --- | --- | --- |
| SYMBOL.VCD | placed once at (6,4) | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| SYMTWICE.VCD | placed at (6,4) and (9,6) | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |
| SYMROT90.VCD | vs SYMBOL: turned 90 degrees | picture |  |
| SYMSCALE.VCD | vs SYMBOL: scale X 2, Y 0.5 | picture |  |
| SYMMIRR.VCD | vs SYMBOL: scale X -1 | picture |  |
| SYMNEST.VCD | nested: one instance of OUTER at (1,2). OUTER holds an instance of BRACKET and a line (0,2)-(2,2). Both made with "Replace original w/ symbol" | picture |  |

## Larger

| File | Contents | Picture | Also saved as |
| --- | --- | --- | --- |
| ATTR.VCD | line (1,1)-(5,1) and an attribute definition PART, field ID, default PN100. It is not attached to anything: attaching it left no record | picture |  |
| MANY300.VCD | 300 circles radius 0.2, centres (1,1) to (10.5,8) every 0.5, made by Array Copy | picture |  |
| MIX.VCD | layers 0 to 3: line, rectangles, circle, arc, ellipse, hexagon, curve, point, hatch (SQUARE), linear dimension, text "MIX" (slant 15 degrees, left over from TEXTSLNT) | picture | GCD (picture), DWG (picture), DXF (picture), WMF (picture) |

## Not here

- An attribute attached to an object, groups and front/back order: attaching left no record, and no command for the other two was found.
- Older VCD versions: 2.04 has no option to write them (the 1.2 and 2.0.1 notes are in format.md).
- Symbol, attribute and style library files: already in ../.
