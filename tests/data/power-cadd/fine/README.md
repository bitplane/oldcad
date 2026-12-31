# Professional Power CADD 6.5: one of each

Made in Professional Power CADD 6.5.0 (the 19 October 1992 DOS build, shown as ProPower CAD) by
Professional Power Cadd, Inc., New Orleans, running in DOSBox-X. Points and values were typed; where
a click was needed to pick something the table says so or the value does not depend on it. The files
were saved by the program itself in US units (inches) unless said, with drawing number 1, revision A
and description Test.

Every native file was opened again in a later run of the program. The pictures in `pictures/` are
those reopenings: the green line at the top is the program's own file list row for the file that was
loaded. The view is zoomed to show the whole drawing, so pictures are not to a common scale.

`../../notes/tools/read_propower.py` reads all of them, and `../../notes/tools/verify_fine.py`
compares what it reads with the numbers here. The layout is in `../../notes/format.md`.


## Lines and their attributes

| File | Contents (inches) | Pair of; differs in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| EMPTY.DWG | Nothing: the 158-byte header and the end marker |  | png | yes |
| BASE.DWG | One line (-2,0) to (2,0). Colour 16, structure 1, width 1, layer 1 (as every drawing below unless said) |  | png | yes |
| COL15.DWG | BASE in colour 15 | BASE; colour | png | yes |
| STR2.DWG | BASE in line structure 2 (dashed) | BASE; structure | png | yes |
| WID2.DWG | BASE in width 2 (screen shows no difference) | BASE; width | png | yes |
| LAY2.DWG | BASE on layer 2 | BASE; layer | png | yes |
| LMAX.DWG | BASE on layer 120, colour 16, structure 8, width 8 (the highest of each) | BASE; layer, structure, width | png | yes |
| LAYERS.DWG | Three lines x -2 to 2: y -1 on layer 1, y 0 on layer 2, y 1 on layer 120 |  | png | yes |
| MBASE.DWG | The same typed line saved with METRIC UNITS: stored as -5.08 to 5.08 cm | BASE; units | png | yes |
| SC12.DWG | BASE typed after SET SCALE 1:2: stored as -1 to 1 | BASE; drawing scale | png | yes |
| ORIG.DWG | BASE typed after moving the origin to (1,1): stored as (-1,1) to (3,1) | BASE; origin | png | yes |

## Numbers

| File | Contents (inches) | Pair of; differs in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| NEG.DWG | Line (-3.25,-1.75) to (-0.125,-0.5) |  | png | yes |
| BIG.DWG | Line (0,0) to (100000,50000) |  | png | yes |
| TINY.DWG | Line (0,0) to (0.01,0.005). Picture with WINDOW SET SIZE 0.4 |  | png | yes |

## Objects

| File | Contents (inches) | Pair of; differs in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| RECT.DWG | Rectangle (-2,-1) to (2,1): one entity of four lines |  | png | yes |
| CHAIN.DWG | Chain line (-2,1), (-2,-1), (1,-1): two entities |  | png | yes |
| CORNER.DWG | The same two lines drawn again; the file is byte-identical to CHAIN.DWG | CHAIN; nothing | png | yes |
| FILLET.DWG | CORNER with a fillet of radius 0.25: two shortened lines and an arc | CORNER; fillet | png | yes |
| CIRC.DWG | Circle, centre (0,0), radius 1 |  | png | yes |
| A90.DWG | Arc radius 1 from (1,0) anticlockwise to (0,1) |  | png | yes |
| A270.DWG | Arc radius 1 from (0,1) anticlockwise to (1,0) | A90; ends swapped | png | yes |
| AX0.DWG | Arc radius 1 from (0,-1) to (0,1), across 0 degrees |  | png | yes |
| EL0.DWG | Ellipse, centre (0,0), radii 2 and 1, axis at 0 degrees |  | png | yes |
| EL30.DWG | Ellipse, ratio 2, axis at 30 degrees, through (2,0): radii 2.6458 and 1.3229 | EL0; slope (and with it size) | png | yes |
| EARC.DWG | Elliptical arc, centre (0,0), radii 2 and 1, from (2,0) to (0,1) | EL0; arc | png | yes |
| ERARC.DWG | Elliptical arc at 30 degrees: centre (1,1), radii 1.3229 and 0.6614, from (2,1) to (1,1.734). The file has its ends as (1.866,0.5) and (1.367,1.636), before the turn |  | png | yes |
| SPL0.DWG | Spline through (-2,0), (-1,1), (1,-1), (2,0); end directions 45 and 45 degrees |  | png | yes |
| SPL7.DWG | Spline through (-3,0), (-2,1), (-1,-1), (0,0.5), (1,-0.5), (2,1), (3,0); end directions 45 and -45 |  | png | yes |
| SPLSL.DWG | SPL7 with ENDPOINT SLOPE 90 at the first point | SPL7; start direction | png | yes |

## Edits (one line, then one operation)

| File | Contents (inches) | Pair of; differs in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| MOVED.DWG | BASE moved up: picked by click near (0.01,0), placed at typed (0,1). Stored (-2.0103,1) to (1.9897,1) | BASE; move | png | yes |
| ROTATED.DWG | BASE turned 30 degrees about (0,0): ends (-1.7321,-1), (1.7321,1) | BASE; rotate | png | yes |
| MIRRORED.DWG | Line (-2,0) to (1,0) mirrored in the line x=2: stored (6,0) to (3,0) |  | png | yes |
| DELETED.DWG | Lines at y 1 and y -1, the lower one deleted. Nothing of it is in the file |  | png | yes |
| MANY.DWG | 300 lines: COPY ARRAY of (-4,-4)-(-3.5,-3.5), 15 rows 0.5 apart, 20 columns 0.4 apart |  | png | yes |

## Text (Real Text in the pictures; size 0.5 unless said)

| File | Contents (inches) | Pair of; differs in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| T0.DWG | ABC, left justified, font 0 |  | png | yes |
| TCENT.DWG | ABC centred | T0; justification | png | yes |
| TRIGHT.DWG | ABC right justified | T0; justification | png | yes |
| TBOLD.DWG | ABC bold (screen looks the same) | T0; style | png | yes |
| TITAL.DWG | ABC italic | T0; style | png | yes |
| TUNDL.DWG | ABC underlined | T0; style | png | yes |
| TFONT1.DWG | ABC in font 1 | T0; font | png | yes |
| TROT30.DWG | ABC at 30 degrees | T0; rotation | png | yes |
| TROT90.DWG | ABC at 90 degrees | T0; rotation | png | yes |
| TSIZE1.DWG | ABC, size 1 | T0; size | png | yes |
| T2LINE.DWG | ABC and DEF typed as two lines at the automatic spacing: two text entities 0.833 apart | T0; second line | png | yes |
| TSPACE.DWG | ABC and DEF, size 0.25, SPACING 1 | T2LINE; spacing and size | png | yes |
| TLONG.DWG | THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789, size 0.25. Picture with SET SIZE 16 |  | png | yes |

## Dimensions (stored as finished lines, arcs and a label)

| File | Contents (inches) | Pair of; differs in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| DHOR.DWG | Horizontal, (-2,0) to (2,0): 4" |  | png | yes |
| DVER.DWG | Vertical, (0,-1) to (0,1): 2" |  | png | yes |
| DPAR.DWG | Parallel, (0,0) to (3,2): 3 5/8". Picture with SET SIZE 6 |  | png | yes |
| DANG.DWG | Angular, (2,0), corner (0,0), (0,2): 90^ |  | png | yes |
| DRAD.DWG | Circle of radius 1 with a radial dimension: 1" (the arrow points where the circle was clicked) | CIRC; dimension added | png | yes |
| DARC.DWG | Arc of radius 2 from (2,0) to (0,2) with its arc length: 3 1/8" |  | png | yes |
| DLAB.DWG | Label with arrow at (0,0); the text is stored as 'EDGE ' with a trailing space |  | png | yes |

## Hatching (boundary entities, then one entity of strokes)

| File | Contents (inches) | Pair of; differs in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| H0.DWG | Rectangle (-2,-1) to (2,1), lines at 0 degrees, spacing 0.5 | RECT; hatch | png | yes |
| H90.DWG | The same at 90 degrees | H0; angle | png | yes |
| H45.DWG | The same at 45 degrees, spacing 0.25 | H0; angle and spacing | png | yes |
| HHOLE.DWG | Rectangle (-2,-1.5) to (2,1.5) with a hole (-1,-0.5) to (1,0.5), 45 degrees, 0.25 | H45; hole (and taller outline) | png | yes |
| HSOLID.DWG | Rectangle (0,0) to (1,0.5), 0 degrees, spacing 0.02: a solid fill |  | png | yes |

## Symbols

| File | Contents (inches) | Pair of; differs in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| SYM1.DWG | Symbol BOX (a 1 by 0.5 rectangle, origin at its centre) placed at (1,1) |  | png | yes |
| SYMSC.DWG | BOX placed at twice the size | SYM1; scale | png | yes |
| SYMROT.DWG | BOX placed turned 90 degrees | SYM1; rotation | png | yes |
| FLAG1.DWG | Symbol FLAG, lines (0,0)-(0,1)-(0.6,0.75)-(0,0.5), origin (0,0), placed at (0,0) |  | png | yes |
| FLAG2.DWG | FLAG placed twice, at (-2,0) and (1,0) | FLAG1; second placing | png | yes |
| FLAGROT.DWG | FLAG at (0,0), ROTATION 30 | FLAG1; rotation | png | yes |
| FLAGMIR.DWG | FLAG at (0,0), MIRROR 90 | FLAG1; mirror | png | yes |
| FLAGSC.DWG | FLAG at (0,0), SCALE 1 to 2 | FLAG1; scale | png | yes |

## Libraries

| File | Contents (inches) | Pair of; differs in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| BASE.PRT | BASE saved as a standard part | BASE; kind of file | png | yes |
| BOX.SYM | Symbol set with BOX alone, no stored picture. Picture: BOX placed from it at (1,1) |  | png | yes |
| FLAG.SYM | Symbol set with BOX (page 1 slot 1) and FLAG (slot 2, with a stored picture). Number 11, revision AA, description TestTest. Picture: the loaded set and FLAG placed at (-1,0) | BOX.SYM; second symbol | png | yes |

## Everything

| File | Contents (inches) | Pair of; differs in | Picture | Reopened |
| --- | --- | --- | --- | --- |
| ALL.DWG | Rectangle, circle, arc, two lines (structure 2; colour 15), elliptical element (radii 1 and 1, 30 degrees), text, horizontal dimension, FLAG |  | png | yes |

## HP-GL plots at 1=1, D paper, landscape, device PR

| File | Plot of | Holds |
| --- | --- | --- |
| BASE.PLT | BASE.DWG | one move and one draw, 4064 units |
| STR2.PLT | STR2.DWG | the dashes as separate strokes |
| CIRC.PLT | CIRC.DWG | the circle as short chords |
| T0.PLT | T0.DWG | the text as an SI and an LB command |
| ALL.PLT | ALL.DWG | lines and LB labels |
| SPL7.PLT | SPL7.DWG | the curve as short chords |

## Not here

- **Other formats.** The program writes no DXF and no older versions of its drawing format. The DMPL
  (Houston Instrument) plot output is in `../BOXDM.PLT`; none was made for this set.
- **Ports, combine and separate, break line, attributes changed after drawing, edited text.** Already
  in `..` (`BPORT`, `BPON`, `BPOFF`, `BFREE`, `BCOMB`, `BSEP`, `LBREAK`, `BATTR`, `CTEXTE`).
- **Accented and other non-ASCII text.** The keys sent by script would not type them.
- **Empty text.** An empty line ends without making an entity (not tested as a file).
- **Point, polygon, freehand and filled-area objects, other arrowhead shapes,
  locked or named layers, 3D.** No such command was found in the program.
- **Uneven scaling.** The symbol and SCALE commands take one factor.
- **A layer switched off.** It only changes the view; there is nothing to store in the drawing.
