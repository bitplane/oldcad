# Test drawings: ESCAD A.63 (Atari ST), one thing per file

ESCAD is by Andreas Wilcek, Elmstreet Soft, Petershagen (shareware, unregistered copy). 79 drawings, made
31 December 2026 - 1 January 2027 in Hatari (mono ST, EmuTOS 1.4) with batch files and typed commands.

For each NAME:

- `NAME.MOD` the program's own file (plain text, see `../../notes/format.md`)
- `NAME.DXF` the same drawing through ESCAD's own converter `DXF\DXF2MOD.PRG`, factor 1 (AC1006; y upwards)
- `pictures/NAME.png` the file opened again by ESCAD after a restart
- `batches/NAME.BAT` the batch file that drew it (the edits after it are in the table)

Also `SQUARE.ESU`, `TWO.ESU`, `MIXED.ESU` (command `APT/name`, the "universal" export of the picked elements) and
`SQUARE.APT` (command `DAT/name`, the wire-EDM path: sides picked in order, approach Nein, header Nein, exit Ja, file end Ja; Y upwards).

Millimetres, **y downwards** as in the file (the program's status line shows y upwards). Colour 1, style Solid,
text size 2.5 and construction-line length 12 unless said.

## How the pictures were taken

ESCAD shows no file name, and LADEN hangs on a drawing with no width or height. So for each file: delete all, load a
frame drawing (two points, at (-50,-65) and (100,75): the two dots near opposite corners), add `NAME.MOD` with
HINZULADEN, take the picture, save everything under another name and compare the element lines after the frame's two
with those of `NAME.MOD`. "yes" in the last column means they were equal (78 of 79). Every picture therefore has the
same scale and shows moves and turns. LARGE was opened with LADEN alone, and CIRCBIG was followed by ZOOM Fit.
TEXTCOMA could not be opened again (see below).

## Lines and styles

| file | holds | pair of | differs in | DXF | reopened |
|---|---|---|---|---|---|
| BASE.MOD | one line (0,0)-(40,30), colour 1, Solid |  |  | yes | yes |
| DASHED.MOD | as BASE, style 2 Dashed | BASE | style | yes | yes |
| DOTTED.MOD | as BASE, style 3 Pointed | BASE | style | yes | yes |
| CENTRE.MOD | as BASE, style 4 Centerline | BASE | style | yes | yes |
| COLRED.MOD | as BASE, colour 3 ("Rot", picked in the colour list). Nothing else differs | BASE | colour | yes | yes |
| CHAIN.MOD | open chain of 3 lines (0,0)-(30,5)-(40,25)-(10,30): ESCAD has no polyline, these are 3 elements |  |  | yes | yes |
| CLOSED.MOD | the chain closed back to (0,0): 4 lines | CHAIN | one line more | yes | yes |
| SLOPEH.MOD | line (0,0)-(40,0) and line (0,10)-(40,10.5): a level line is stored as type 3, a slanted one as type 1 |  |  | yes | yes |
| NEGATIVE.MOD | line (-40,-30)-(-5,-12) | BASE | negative numbers | yes | yes |
| LARGE.MOD | line (0,0)-(100000,75000) | BASE | size | yes | yes |
| SMALL.MOD | line (0,0)-(0.004,0.003) | BASE | size | yes | yes |
| DECIMAL.MOD | typed (1.234567,2.345678)-(45.678912,33.000001); stored with 4 decimals | BASE | decimals | yes | yes |

## Points, circles, arcs (y down, as typed and stored)

| file | holds | pair of | differs in | DXF | reopened |
|---|---|---|---|---|---|
| POINT.MOD | one point (10,5) |  |  | yes | yes |
| POINTS.MOD | points (0,0), (10,5), (-20,15.5); (0,0) is stored as (0.00001,0) | POINT | count | yes | yes |
| CIRCLE.MOD | circle centre (20,15), diameter 10 (typed CIRC 10; radius stored 5.00001) |  |  | yes | yes |
| CIRC20.MOD | circle centre (20,15), diameter 20 | CIRCLE | diameter | yes | yes |
| CIRCNEG.MOD | circle centre (-20,-15), diameter 10 | CIRCLE | negative centre | yes | yes |
| CIRCBIG.MOD | circle centre (20,15), diameter 2000 | CIRCLE | diameter | yes | yes |
| ARCPT.MOD | CIRCLE plus a point at its centre (the base of the arcs) | CIRCLE | one point | yes | yes |
| ARCS.MOD | ARCPT with the circle broken at its top (BRAK): arcs (25,15)->(20,10) and (20,10)->(25,15) | ARCPT | broken | yes | yes |
| ARC90.MOD | ARCS with the long arc deleted: the quarter arc (25,15)->(20,10), and the point | ARCS | DELE-PIC | yes | yes |
| ARC270.MOD | ARCS with the short arc deleted: the 270 degree arc (20,10)->(25,15), across 0 degrees | ARCS | DELE-PIC | yes | yes |
| ARCSWAP.MOD | ARC90 after SWAP: start and end exchanged. Arcs are stored start to end anticlockwise on screen, so this is now the 270 degree arc, and the picture shows it so | ARC90 | SWAP | yes | yes |
| ARCCROSS.MOD | ARC90 turned -45 degrees about its centre: (23.5355,18.5355)->(23.5355,11.4645), across 0 degrees | ARC90 | ROTA-PIC | yes | yes |
| ARCMIRR.MOD | ARC90 mirrored (MIRR-PIC, about y=0): centre (20,-15), (20,-10)->(25,-15); the point stays | ARC90 | MIRR-PIC | yes | yes |
| ARCOFFS.MOD | ARC90 plus OFFS 3 of the arc: a dotted full circle, radius 6.5 (half of 3 is added to the radius) | ARC90 | OFFS | yes | yes |

## Text

| file | holds | pair of | differs in | DXF | reopened |
|---|---|---|---|---|---|
| TEXT.MOD | "ESCAD 123" at (5,5), size 2.5, horizontal |  |  | yes | yes |
| TEXTBIG.MOD | size 10 | TEXT | size | yes | yes |
| TEXTSM.MOD | size 0.5 | TEXT | size | yes | yes |
| TEXTVER.MOD | entered with TEXT VER: angle 90 | TEXT | angle | yes | yes |
| TEXTCOMA.MOD | A,B;C "D" 1,5 (commas inside the last field) | TEXT | string | yes | differs |
| TEXTPUNC.MOD | !$%&/()=?#*+-_<>:.' | TEXT | string | yes | yes |
| TEXTLONG.MOD | typed THE QUICK BROWN FOX ... 0123456789 ABC...Z; the field holds 37 characters and each further one overwrites the last: "THE QUICK BROWN FOX JUMPS OVER THE LZ" | TEXT | length | yes | yes |
| TEXTNEG.MOD | "NEGATIVE" at (-30,-20) | TEXT | place, string | yes | yes |
| TEXTEMPT.MOD | BASE, then a text with nothing typed at (0,0): no element is stored, so the element lines equal BASE | BASE | nothing | yes | yes |

## Dimensions and fill

| file | holds | pair of | differs in | DXF | reopened |
|---|---|---|---|---|---|
| DIMH.MOD | horizontal ordinate dimension x=30: a line and a vertical text "30.000" |  |  | yes | yes |
| DIMV.MOD | vertical ordinate dimension y=15: a line and a text "-15.000" | DIMH | direction | yes | yes |
| DIMNEG.MOD | horizontal dimension x=-12.5: "-12.500" | DIMH | negative | yes | yes |
| SQUARE.MOD | four lines, 20 mm square from (0,0) |  |  | yes | yes |
| FILL.MOD | SQUARE plus FILL at (10,10): a type 8 element holding the seed point | SQUARE | one fill | yes | yes |

## Edits of one element (BASE unless said)

| file | holds | pair of | differs in | DXF | reopened |
|---|---|---|---|---|---|
| MOVED.MOD | MOVE-PIC X 5, Y 3 (up): (5,-3)-(45,27) | BASE | moved | yes | yes |
| COPYMOVE.MOD | MOVE-PIC-COPY X 5 Y 3: both lines | BASE | copy | yes | yes |
| ROTA90.MOD | ROTA-PIC 90 about (-10,-10): (0,-20)-(30,-60) | BASE | rotated | yes | yes |
| ROTA30.MOD | ROTA-PIC 30 about (-10,-10): 6 decimals | BASE | rotated | yes | yes |
| ROTACOPY.MOD | ROTA-PIC-COPY 90: both | BASE | copy | yes | yes |
| SCAL2.MOD | SCAL-PIC 2 about (-10,-10): (10,10)-(90,70) | BASE | scaled | yes | yes |
| SCALHALF.MOD | SCAL-PIC 0.5: (-5,-5)-(15,10) | BASE | scaled | yes | yes |
| MIRRORED.MOD | MIRR-PIC: (0,0)-(40,-30), x of the start stored as 0.000014 | BASE | mirrored | yes | yes |
| MIRRCOPY.MOD | MIRR-PIC-COPY: both | BASE | copy | yes | yes |
| CIRCSCAL.MOD | CIRCLE scaled 1.5 about (-10,-10): centre (35,27.5), radius 7.500015 | CIRCLE | scaled | yes | yes |
| TEXTMOVE.MOD | TEXT moved X 5 Y 3: (10,2) | TEXT | moved | yes | yes |
| TEXTROTA.MOD | TEXT turned 90 about (-10,-10): anchor (5,-25), the text itself stays level (angle 0) | TEXT | rotated | yes | yes |
| TEXTR45.MOD | TEXT turned 45 about (-10,-10): ESCAD stores the anchor as (0,0); by the numbers it should be (11.2,-10). The same three times | TEXT | rotated | yes | yes |
| TEXTSCAL.MOD | TEXT scaled 2: (20,20), size 5 | TEXT | scaled | yes | yes |
| TEXTMIRR.MOD | TEXT mirrored: (5,-5) | TEXT | mirrored | yes | yes |
| TEXTEDIT.MOD | CHTEX: the text changed to "CHANGED" | TEXT | string | yes | yes |

## Several elements: order, delete, mask, hot, change

| file | holds | pair of | differs in | DXF | reopened |
|---|---|---|---|---|---|
| TWO.MOD | lines (0,0)-(40,30) and (0,30)-(40,0) |  |  | yes | yes |
| ORDER.MOD | the same two drawn the other way round | TWO | order in the file | yes | yes |
| THREE.MOD | TWO plus line (-30,-20)-(-30,20) | TWO | one line | yes | yes |
| DELETED.MOD | THREE with the first line deleted: it is not in the file | THREE | DELE-PIC | yes | yes |
| UNDELETE.MOD | DELETED then UNDD: the line is back in its old place, element lines equal THREE | THREE | nothing | yes | yes |
| MASKALL.MOD | TWO after MASK-ALL: type 21 instead of 1 | TWO | mask | yes | yes |
| MASKPIC.MOD | TWO, first line masked | TWO | mask | yes | yes |
| HOTALL.MOD | TWO after HOT-PLUS-ALL: first field 1 instead of 0 | TWO | hot | yes | yes |
| HOTPIC.MOD | TWO, first line hot | TWO | hot | yes | yes |
| CHDBCOL.MOD | TWO after CHDB-ALL-COL 03 and "Rot" in the list: colour 3 | TWO | colour | yes | yes |
| CHDBSTY.MOD | TWO after CHDB-PIC-STY 02 on the first line | TWO | style | yes | yes |
| BREAK.MOD | BASE broken at (20,15) (BRAK): two lines | BASE | BRAK | yes | yes |
| OFFSLINE.MOD | BASE plus OFFS 4: dotted help line (27.2,25.4)-(8,11), 24 long (twice SETA LEN), 4 from the line, on the side away from the point clicked at (30,0) | BASE | OFFS | yes | yes |

## Construction commands

| file | holds | pair of | differs in | DXF | reopened |
|---|---|---|---|---|---|
| WINK30.MOD | WINK 30: dotted help line through (0,0), 12 each way (SETA LEN) |  |  | yes | yes |
| WINK135.MOD | WINK 135 through (5,5) | WINK30 | angle, place | yes | yes |
| HELPHV.MOD | WINK 180 and WINK 90 through (0,0): level and upright help lines (type 3, style 3) |  |  | yes | yes |
| CROSS.MOD | lines (0,0)-(40,0) and (30,-20)-(30,20) |  |  | yes | yes |
| TRIMMED.MOD | CROSS after one TRIM: the first line now ends at (30,0) | CROSS | TRIM | yes | yes |
| INTSPT.MOD | TWO, then INTS on both and POIN: a point at the crossing (20,15) | TWO | one point | yes | yes |
| TANGENT1.MOD | circle d 10 at (20,15); TG1K from (-10,-5), LINE: tangent and radius |  |  | yes | yes |
| TANGENT2.MOD | circles d 10 at (0,0) and d 14 at (30,15); TG2K, LINE: a common tangent |  |  | yes | yes |

## Bigger

| file | holds | pair of | differs in | DXF | reopened |
|---|---|---|---|---|---|
| MIXED.MOD | lines (0,0)-(40,0)-(40,30), circle (20,15) d 10, point (5,25), text "TEST 1" at (5,35) |  |  | yes | yes |
| MANY.MOD | 300 short lines: line i from (5*(i%20), 5*(i//20)) by (+3,+2), in that order |  |  | yes | yes |

## Seen while making them

- **TEXTCOMA.MOD saves but cannot be opened again**: adding it stopped ESCAD with "Panic: Address Error", three times. Its
  text holds commas and quotes; the program's own key file says "Komma bitte nicht im Text!" (no commas in texts, please).
  Its picture shows the crash.

- After DELE-PIC leaves one element, SADB (save) answers "KEINE ELEMENTE !" (no elements) and saves nothing. DELETED
  and the arc drawings keep two or more elements for that reason.
- DELE-ALL on an empty drawing also says "KEINE ELEMENTE !", and an empty drawing cannot be saved: there is no EMPTY.MOD.
- MIRR-PIC with only the one pick on the element did nothing; with a pick on empty paper first it mirrored about y=0.
- A colour above 1 cannot be typed in: CHDB-ALL-COL 03 opens the colour list, and one click there sets it.
- `TEXT VER` is the command that writes vertical text; it is not a setting for a later `TEXT`.
- TEXTR45: rotating a text by 45 degrees put its anchor at (0,0). 90 degrees was right.
- TG2K with a pick that is not on a circle closed ESCAD to the desktop (once).
- The number before a text's string (11th field) is left over from earlier work: do not read it.
- The 6th settings field was 2, and 3 or 4 after OFFS (ARCOFFS, OFFSLINE).

## Not here, and why

- No empty drawing (see above). ESCAD has no polyline, rectangle, polygon, ellipse, spline, freehand, hatch, symbol,
  group, layer, line width, font, slant or arrowhead, and no 3D.
- `RDAT` (round the database) changed nothing in any drawing tried here: typed coordinates already have 4 decimals.
- The other choices of SETA (construction colour, fill colour, dimension colour, background) are screen settings.
- DXF to MOD import is not repeated: `testdata/PROBE.DXF` and `PROBE.MOD` show it.

## DXF compared with the MOD files

74 of the 79 hold exactly the MOD's elements (y negated, to 0.002). The others:

- FILL.DXF has the four lines; the fill is left out.
- MASKALL.DXF has no entities and MASKPIC.DXF one: masked elements are not converted.
- TEXTCOMA.DXF stops after the header sections: the converter cannot take that text either.
- Vertical texts (TEXTVER, DIMH, DIMNEG) carry no rotation: they come out level.

The converter ended in a bus error after about 30 files in one run, and needs a while for 300 elements.
SMALL.png looks empty: a line 0.004 mm long cannot be seen.
