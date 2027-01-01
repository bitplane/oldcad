# Finer test drawings: Technobox Drafter light 2.0 (Atari ST demo, Technobox Software GmbH, Bochum, 1990)

Made by us in the program on 31 December 2026 and 1 January 2027 (Hatari, mono ST, EmuTOS 1.4). 70 drawings, one kind of thing each. Each `NAME.TDR` has `NAME.TPL`, the program's plot file of the same drawing (the only export this version has: `Metafile` and `Fremdprogramm` are refused), and `pictures/NAME.png`: the drawing area after the program was started again and the file loaded (the window title was checked for every picture). All 70 opened again. Dimensions also have `pictures/NAME-zoom.png`, taken the same way with a zoom window, because at whole-sheet size the numbers are only a mark.

Typed values are given below. Unless said: A3 landscape (420 x 297), scale 1:1, mm, origin bottom left, y up, pen 3, solid, layer 1. The short names are the Atari's (8 characters). The symbol library of `SYM2` is `../MYLIB.TSY`.

Reader: `python3 -I ../../notes/tools/tdr.py *.TDR` (numbers it prints are mm on the sheet, that is typed value x scale). Its output for all 70 files was compared by script with the values typed here.

## Pictures that look alike
- `BASE`, `DELETED`, `TEMPTY`: the three `.TDR` files are byte-identical, which is the finding (an erased line and an empty text leave nothing).
- `LAY2`, `ORDERAB`, `TWOLINES`: the layer and the order in the file cannot be seen.
- `TBASE`, `TPEN`: pen 5 and pen 3 look the same on the mono screen.
- `DDOT`, `DLIN1`: the dots show only in the zoom picture.
- `EMPTY`, `LARGE`: blank. `LARGE` holds a line to (100000,50000) that the program stores but does not draw in the whole-sheet view.

## Sheet, scale, origin

| file | contents (typed values) | pair of: what differs | picture | reopened |
|--|--|--|--|--|
| `BASE` | line (20,20)-(120,20), pen 3, solid, layer 1, A3 landscape, 1:1, mm. The base of most pairs |  | `pictures/BASE.png` | yes |
| `EMPTY` | new drawing, nothing drawn (64 bytes) |  | `pictures/EMPTY.png` | yes |
| `A0` | BASE on an A0 sheet | BASE: sheet 1189 x 841 | `pictures/A0.png` | yes |
| `A4P` | BASE on A4 upright (`Hochkant`) | BASE: sheet 210 x 297 | `pictures/A4P.png` | yes |
| `ANSIA` | ANSI A sheet, line typed (10,10)-(60,10): **on ANSI sheets the typed unit is 1/10 inch**, stored (25.4,25.4)-(152.4,25.4) | BASE: sheet and unit | `pictures/ANSIA.png` | yes |
| `SCALE10` | BASE at scale 1:10: typed (20,20)-(120,20), stored (2,2)-(12,2) | BASE: scale 1:10 | `pictures/SCALE10.png` | yes |
| `SCALE2` | typed (20,20)-(120,20) at 2:1, stored (40,40)-(240,40) | BASE: scale 2:1 | `pictures/SCALE2.png` | yes |
| `UINCH` | new drawing, then unit set to Inch (`Parameter > Einheiten`), line typed (1,1)-(5,1): stored (25.4,25.4)-(127,25.4), no unit in the file | BASE: unit of the typed numbers | `pictures/UINCH.png` | yes |

## Numbers

| file | contents (typed values) | pair of: what differs | picture | reopened |
|--|--|--|--|--|
| `NEG` | line (-50,-30)-(50,40): starts off the sheet |  | `pictures/NEG.png` | yes |
| `LARGE` | line (0,0)-(100000,50000): accepted and stored |  | `pictures/LARGE.png` | yes |
| `FRAC` | line (12.345,67.891)-(100.5,200.25) |  | `pictures/FRAC.png` | yes |
| `TINY` | line (100,100)-(100.001,100) |  | `pictures/TINY.png` | yes |

## Lines, arcs, ellipse

| file | contents (typed values) | pair of: what differs | picture | reopened |
|--|--|--|--|--|
| `RECT` | rectangle tool, corners (20,20) and (100,70): four plain lines |  | `pictures/RECT.png` | yes |
| `POLYC` | polygon (20,20), (80,20), (80,60), (20,60), back to (20,20): four plain lines, no closed flag |  | `pictures/POLYC.png` | yes |
| `CIRC30` | full circle, centre (100,100), radius 30 |  | `pictures/CIRC30.png` | yes |
| `ARC90` | arc anticlockwise, centre (100,100), from 0 degrees by 90, radius 40 |  | `pictures/ARC90.png` | yes |
| `ARCCCW0` | arc anticlockwise, radius 40, from -30 to +30 degrees (across 0) |  | `pictures/ARCCCW0.png` | yes |
| `ARCCW0` | the same entries with the clockwise tool: from -30 clockwise to +30, sweep -300 | ARCCCW0: direction | `pictures/ARCCW0.png` | yes |
| `ARCCHAIN` | chained arcs: two half circles of radius 20, centres (70,100) and (110,100) |  | `pictures/ARCCHAIN.png` | yes |
| `ARCCLOSE` | ARC90, then `Kreisbogen schließen`: a full circle | ARC90: arc closed | `pictures/ARCCLOSE.png` | yes |
| `ELLROT` | ellipse, centre (150,100), main axis typed to +(40,40), second radius 28.284 (at 45 degrees): stored as 20 arcs, no ellipse record |  | `pictures/ELLROT.png` | yes |

## Editing

| file | contents (typed values) | pair of: what differs | picture | reopened |
|--|--|--|--|--|
| `TWOLINES` | lines (20,20)-(120,20) and (20,60)-(120,60), drawn in that order |  | `pictures/TWOLINES.png` | yes |
| `ORDERAB` | the same two lines drawn in the other order | TWOLINES: order in the file | `pictures/ORDERAB.png` | yes |
| `DELETED` | TWOLINES with the second line erased: **gone from the file**, byte-identical to BASE | BASE | `pictures/DELETED.png` | yes |
| `MOVED` | TWOLINES with the second line moved by (30,40) | TWOLINES: one line moved | `pictures/MOVED.png` | yes |
| `STRETCH` | BASE with its right end stretched to the mouse, (150.38,80.829) | BASE: one end | `pictures/STRETCH.png` | yes |
| `SYM2` | symbol `box1` (library `../MYLIB.TSY`, a 50 x 40 box) placed twice: reference points (50,50)-(100,50), and (200,50)-(200,75), which turns it 90 degrees at half size |  | `pictures/SYM2.png` | yes |

## Layers

| file | contents (typed values) | pair of: what differs | picture | reopened |
|--|--|--|--|--|
| `LAY2` | BASE plus line (20,60)-(120,60) on layer 2; both shown, layer 2 active | TWOLINES: layer | `pictures/LAY2.png` | yes |
| `LAYHID` | LAY2 with layer 1 hidden (`Ebene ausblenden`) when saved | LAY2: layer 1 hidden | `pictures/LAYHID.png` | yes |

## Text

| file | contents (typed values) | pair of: what differs | picture | reopened |
|--|--|--|--|--|
| `TBASE` | `Abc123` at (100,100), height 10, angle 0, pen 3 |  | `pictures/TBASE.png` | yes |
| `TH25` | height 25 | TBASE: height | `pictures/TH25.png` | yes |
| `TANG90` | text angle 90 | TBASE: angle | `pictures/TANG90.png` | yes |
| `TANG45` | text angle -45, stored as 315 | TBASE: angle | `pictures/TANG45.png` | yes |
| `TUNDER` | underlined (`Unterstreichen`) | TBASE: underline | `pictures/TUNDER.png` | yes |
| `TITALIC` | italic (`Text kursiv`) | TBASE: slant | `pictures/TITALIC.png` | yes |
| `TBOTH` | underlined and italic | TBASE: both | `pictures/TBOTH.png` | yes |
| `TCENTRE` | centred (`Mittig`) on (100,100): stored start (70,100) | TBASE: justification | `pictures/TCENTRE.png` | yes |
| `TRIGHT` | right aligned (`Rechtsbündig`) at (100,100): stored start (40,100) | TBASE: justification | `pictures/TRIGHT.png` | yes |
| `TPEN` | pen 5 | TBASE: pen | `pictures/TPEN.png` | yes |
| `TPUNCT` | all ASCII punctuation ``!"#$%&'()*+,-./:;<=>?[\]^{\|}~`` |  | `pictures/TPUNCT.png` | yes |
| `TLONG` | 40 characters, `the quick brown fox jumps over a dog 123`, at (20,100) |  | `pictures/TLONG.png` | yes |
| `TMULTI` | several lines (`Mehrzeiliger Text`) `one`, `two`, `three`: three separate text records 12 mm apart |  | `pictures/TMULTI.png` | yes |
| `TEMPTY` | BASE, then the text tool with nothing typed: no record, byte-identical to BASE | BASE | `pictures/TEMPTY.png` | yes |

## Dimensions (written with pen 2)

| file | contents (typed values) | pair of: what differs | picture | reopened |
|--|--|--|--|--|
| `DLIN1` | linear dimension, tool 10-1 (arrows inside), line (100,100)-(200,100), dimension line at y 135 |  | `pictures/DLIN1.png`, `DLIN1-zoom.png` | yes |
| `DLIN2` | tool 10-2: arrows from outside | DLIN1: arrows | `pictures/DLIN2.png`, `DLIN2-zoom.png` | yes |
| `DLIN3` | tool 10-3: number left of the line | DLIN2: number position | `pictures/DLIN3.png`, `DLIN3-zoom.png` | yes |
| `DLIN4` | tool 10-4: number right of the line | DLIN2: number position | `pictures/DLIN4.png`, `DLIN4-zoom.png` | yes |
| `DMANUAL` | `Manuelle Bemaßung` on, value typed as `77` | DLIN1: value | `pictures/DMANUAL.png`, `DMANUAL-zoom.png` | yes |
| `DTOL` | DLIN1, then `Bemaßungstext ändern`: tolerances 0.2 and -0.1 | DLIN1: tolerances | `pictures/DTOL.png`, `DTOL-zoom.png` | yes |
| `DDOT` | ends drawn as dots (`Bemaßungsoption`, Punkt) | DLIN1: ends | `pictures/DDOT.png`, `DDOT-zoom.png` | yes |
| `DSLASH` | ends drawn as strokes (Strich) | DLIN1: ends | `pictures/DSLASH.png`, `DSLASH-zoom.png` | yes |
| `DDIASIGN` | diameter sign in front of the value | DLIN1: sign | `pictures/DDIASIGN.png`, `DDIASIGN-zoom.png` | yes |
| `DHIGH` | dimension text height 7 | DLIN1: height | `pictures/DHIGH.png`, `DHIGH-zoom.png` | yes |
| `DNOHELP` | extension lines off (`Maßhilfslinien`): stored as a two-point dimension (type 17) | DLIN1: extension lines | `pictures/DNOHELP.png`, `DNOHELP-zoom.png` | yes |
| `DLEADER` | leader (tool 10-5) with the text `note`, on the line |  | `pictures/DLEADER.png`, `DLEADER-zoom.png` | yes |
| `DANG1` | angle dimension, tool 11-1, between lines at 0 and 45 degrees: `45.0` |  | `pictures/DANG1.png`, `DANG1-zoom.png` | yes |
| `DANG2` | tool 11-2 | DANG1: arrows from outside | `pictures/DANG2.png`, `DANG2-zoom.png` | yes |
| `DANG3` | tool 11-3 | DANG2: number position | `pictures/DANG3.png`, `DANG3-zoom.png` | yes |
| `DDIA1` | circle centre (150,150) radius 30, diameter with number outside, tool 12-1, placed by hand |  | `pictures/DDIA1.png`, `DDIA1-zoom.png` | yes |
| `DDIA2` | the same with tool 12-2 (arrows from outside) | DDIA1: arrows | `pictures/DDIA2.png`, `DDIA2-zoom.png` | yes |
| `DDIA3` | tool 12-3: diameter through the centre | DDIA1: kind | `pictures/DDIA3.png`, `DDIA3-zoom.png` | yes |
| `DRAD4` | circle radius 12, radius dimension, tool 12-4 (outside) |  | `pictures/DRAD4.png`, `DRAD4-zoom.png` | yes |
| `DRAD5` | tool 12-5 (inside) | DRAD4: side | `pictures/DRAD5.png`, `DRAD5-zoom.png` | yes |

## Hatching

| file | contents (typed values) | pair of: what differs | picture | reopened |
|--|--|--|--|--|
| `HBASE` | rectangle (20,20)-(100,70), outline copied (`Kontur kopieren`) and hatched, angle 135, spacing 10 |  | `pictures/HBASE.png` | yes |
| `HANG45` | hatch angle 45 | HBASE: angle | `pictures/HANG45.png` | yes |
| `HSP5` | spacing 5 | HBASE: spacing | `pictures/HSP5.png` | yes |
| `HCROSS` | cross hatching (`Kreuzschraffur`) | HBASE: cross | `pictures/HCROSS.png` | yes |
| `HHOLE` | HBASE with a circle, centre (60,45), radius 12, as a hole | HBASE: hole | `pictures/HHOLE.png` | yes |

## Bigger

| file | contents (typed values) | pair of: what differs | picture | reopened |
|--|--|--|--|--|
| `ASSORTED` | rectangle (20,20)-(120,80), arc centre (300,150) radius 40 from 0 to 90, text `assorted drawing` height 10 at (50,200), line (100,250)-(250,250) with its dimension, circle (200,150) radius 10 |  | `pictures/ASSORTED.png` | yes |
| `MANY` | line (250,150)-(300,150) copied 199 times about (200,150) in steps of 1.8 degrees (`Rotieren`): 200 lines |  | `pictures/MANY.png` | yes |

## Not here, and why
- Already in the folder above: pens 1 to 8, the six line styles, trim, fillet, chamfer, area copy, mirror, rotate, element copy and move, a dimensioned plate (`SCHEIBE`), a symbol library.
- The program has one font, no colour on a mono screen, and no spline, freehand line, point or solid fill. Rectangles, polygons and triangles are stored as plain lines.
- Not made: umlauts and other accented letters (the emulated US keyboard has no keys for them); square, plus-minus, approximately and degree signs in dimensions; `Punktbemaßung`; drawings in Isometrie, Dimetrie or X-Y-Z axes; `Zuladen`; a fixed symbol; a library with several symbols; editing a hatch contour; the drawing limit (24000 bytes). A locked or renamed layer does not exist in this program as far as we found.
