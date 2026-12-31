# TigerCad 1.004: one of each

186 small drawings made in TigerCad 1.004 (Windows, TigerCad.com, 2003), each as the program's own `.tgc` and as the `.dxf` that TigerCad wrote of it. Most differ from another one in one thing: the last column names it.

- Drawn with typed coordinates (key `x`), so the numbers are exact. Lengths are drawing units, y goes up, angles are in degrees anticlockwise from east. Lines and arcs are standard thickness, continuous, plain and black unless the table says otherwise. *Arrow length* and *bullet diameter* are the drawing's settings, where it has them.
- `pictures/` has each `.tgc` opened again after the program was started afresh, zoomed to fit and then one step out. The small square is the cursor's reference point at (0,0) and not part of the drawing.
- **All of them opened again**, in the installation that made them. The program refuses drawings from another free trial; these carry the value 10962 in the header, the ones in `../` 10961. A TigerCad with a different trial says "Sorry you can't open this drawing because it was created during a TigerCad free trial different from the one you are enjoying now." For a file reader it makes no difference.
- The "exact contents" come from `new/notes/tools/tgcread.py`. Its lines, arcs and circles are the same as in TigerCad's DXF in every file here (`new/notes/tools/check.py`). The DXF has no text, dimensions, hatching or line styles, so those rest on the `.tgc`, what was typed and the pictures.

Not here: layers, colours, line widths in millimetres, fonts, symbols, splines, solid fill, groups, units and paper size, because TigerCad has none. It has no older file version and no other export. There are no prints: File > Print needs a printer installed in Windows, and there was none. A region is always one closed outline, so there is no hatching with a hole. Curves and ellipses are stored as short lines. See the drawings in `../` for Arc Tangent and a tangent to two circles.

## Empty and lines

| File | What it is | Exact contents | Pair of |
|---|---|---|---|
| empty | a new drawing, saved with nothing in it | nothing |  |
| line-base | the base for the line drawings | line (0, 0)-(100, 50) |  |
| line-reversed | drawn from the other end | line (100, 50)-(0, 0) | line-base |
| line-horizontal | ends (100,0) | line (0, 0)-(100, 0) | line-base |
| line-vertical | ends (0,100) | line (0, 0)-(0, 100) | line-base |
| line-negative | negative coordinates | line (-300, -200)-(-100, -150) |  |
| line-fraction | typed 0.125 -0.333333 to 12.345678 98.7654321 | line (0.125, -0.333333)-(12.345678, 98.765432) |  |
| line-tiny | 100,000 times smaller | line (0, 0)-(0.001, 0.0005) | line-base |
| line-huge | 10,000 times larger | line (0, 0)-(1000000, 500000) | line-base |
| line-polar-30deg | typed as `p100 30`: 100 long at 30 degrees | line (0, 0)-(86.60254, 50) |  |
| two-lines | a second line 20 above | line (0, 0)-(100, 50); line (0, 20)-(100, 70) | line-base |
| two-lines-swapped | drawn in the other order | line (0, 20)-(100, 70); line (0, 0)-(100, 50) | two-lines |
| line-arrow-start | arrow at the start | line (0, 0)-(100, 50), arrow at the start. *arrow length 1.25* | line-base |
| line-arrow-end-only | arrow at the end | line (0, 0)-(100, 50), arrow at the end. *arrow length 1.25* | line-base |
| line-arrows-both | arrows at both ends | line (0, 0)-(100, 50), arrow at the start, arrow at the end. *arrow length 1.25* | line-base |
| line-bullet-end | bullet at the end | line (0, 0)-(100, 50), bullet at the end. *bullet diameter 1* | line-base |
| line-bullets-both | bullets at both ends | line (0, 0)-(100, 50), bullet at the start, bullet at the end. *bullet diameter 1* | line-base |
| line-bullet-to-arrow | bullet at the start, arrow at the end | line (0, 0)-(100, 50), bullet at the start, arrow at the end. *arrow length 1.25, bullet diameter 1* | line-base |
| line-thick-dashed | thick and dashed | line (0, 0)-(100, 50), thick, dashed | line-base |
| line-thin-chain | thin and chain | line (0, 0)-(100, 50), thin, chain | line-base |
| line-thick-chain-arrow | thick, chain, arrow at the end | line (0, 0)-(100, 50), thick, chain, arrow at the end. *arrow length 1.25* | line-base |
| line-arrow-length-10 | arrow length set to 10 first | line (0, 0)-(100, 50), arrow at the end. *arrow length 10, bullet diameter 10* | line-arrow-end-only |
| line-arrow-length-20 | arrow length 20 | line (0, 0)-(100, 50), arrow at the end. *arrow length 20, bullet diameter 10* | line-arrow-length-10 |
| line-bullet-diameter-5 | bullet at the start, bullet diameter set to 5 first | line (0, 0)-(100, 50), bullet at the start. *arrow length 12.5, bullet diameter 5* |  |
| line-bullet-diameter-10 | bullet diameter 10 | line (0, 0)-(100, 50), bullet at the start. *arrow length 12.5, bullet diameter 10* | line-bullet-diameter-5 |
| parameters-only | arrow length 7 and bullet diameter 9 set, but no arrow or bullet drawn | line (0, 0)-(100, 50). *arrow length 7, bullet diameter 9* | line-base |
| line-construction-dashed | drawn in construction mode, dashed | line (0, 0)-(100, 50), dashed, construction | line-base |

## Circles and arcs

| File | What it is | Exact contents | Pair of |
|---|---|---|---|
| circle-d80 | the base for the circles | circle, centre (0, 0), radius 40 |  |
| circle-moved | centre (150,-75) | circle, centre (150, -75), radius 40 | circle-d80 |
| circle-tiny | diameter 0.001 | circle, centre (0, 0), radius 0.0005 | circle-d80 |
| circle-huge | diameter 1,000,000 | circle, centre (0, 0), radius 500000 | circle-d80 |
| circle-200 | diameter 200 | circle, centre (0, 0), radius 100 | circle-d80 |
| circle-dashed | dashed | circle, centre (0, 0), radius 40, dashed | circle-d80 |
| circle-thick | thick | circle, centre (0, 0), radius 40, thick | circle-d80 |
| circle-arrow-end | drawn with an arrow at the end | circle, centre (0, 0), radius 40, arrow at the end. *arrow length 1* | circle-d80 |
| circle-construction | drawn in construction mode | circle, centre (0, 0), radius 40, construction | circle-d80 |
| circles-concentric | diameters 40, 80 and 120 | circle, centre (0, 0), radius 20; circle, centre (0, 0), radius 40; circle, centre (0, 0), radius 60 |  |
| circles-parallel-20-twice | circle of diameter 100 and Parallel: offset 20, multiple 2 | circle, centre (0, 0), radius 50; circle, centre (0, 0), radius 70; circle, centre (0, 0), radius 90 |  |
| arc-0-90 | the base for the arcs: centre (0,0), points (100,0) and (0,100) | arc, centre (0, 0), radius 100, from 0° through 90° |  |
| arc-90-0 | the points in the other order, so three quarters | arc, centre (0, 0), radius 100, from 90° through 270° | arc-0-90 |
| arc-315-45 | points (100,-100) and (100,100): crosses 0 degrees | arc, centre (0, 0), radius 141.421356, from 315° through 90° |  |
| arc-180-270 | opposite quarter | arc, centre (0, 0), radius 100, from 180° through 90° | arc-0-90 |
| arc-end-far | second point at (0,250). It only gives the angle | arc, centre (0, 0), radius 100, from 0° through 90° | arc-0-90 |
| arc-full-turn | the same point twice | circle, centre (0, 0), radius 100 | arc-0-90 |
| arc-3point-anticlockwise | Arc thru 3 points: (0,0), (50,-50), (100,0) | arc, centre (50, 0), radius 50, from 180° through 180° |  |
| arc-3point-clockwise | Arc thru 3 points: (0,0), (50,50), (100,0). Stored anticlockwise too | arc, centre (50, -0), radius 50, from 0° through 180° |  |
| arc-3point-major | Arc thru 3 points: (0,0), (50,120), (100,0) | arc, centre (50, 49.583333), radius 70.416667, from 315.24° through 269.521° |  |
| semicircle-down | from (0,0) to (100,0) | arc, centre (50, 0), radius 50, from 180° through 180° |  |
| semicircle-up | from (100,0) to (0,0) | arc, centre (50, 0), radius 50, from 0° through 180° | semicircle-down |
| semicircle-sloped | from (0,0) to (60,80) | arc, centre (30, 40), radius 50, from 233.13° through 180° |  |
| arc-arrow-end | arrow at the end | arc, centre (0, 0), radius 100, from 0° through 90°, arrow at the end. *arrow length 1.25* | arc-0-90 |
| arc-arrow-start | arrow at the start | arc, centre (0, 0), radius 100, from 0° through 90°, arrow at the start. *arrow length 1.25* | arc-0-90 |
| arc-bullets-both | bullets at both ends | arc, centre (0, 0), radius 100, from 0° through 90°, bullet at the start, bullet at the end. *bullet diameter 1* | arc-0-90 |
| arc-dashed | dashed | arc, centre (0, 0), radius 100, from 0° through 90°, dashed | arc-0-90 |
| arc-chain-thick | chain, thick | arc, centre (0, 0), radius 100, from 0° through 90°, thick, chain | arc-0-90 |
| arc-construction | drawn in construction mode | arc, centre (0, 0), radius 100, from 0° through 90°, construction | arc-0-90 |

## Shapes made of lines

| File | What it is | Exact contents | Pair of |
|---|---|---|---|
| rectangle-100x50 | corners (0,0) and (100,50) | line (0, 50)-(100, 50); line (0, 0)-(100, 0); line (0, 50)-(0, 0); line (100, 50)-(100, 0) |  |
| rectangle-negative | second corner (-100,-50) | line (-100, 0)-(0, 0); line (-100, -50)-(0, -50); line (-100, 0)-(-100, -50); line (0, 0)-(0, -50) | rectangle-100x50 |
| rectangle-moved | moved by (30,20) | line (30, 70)-(130, 70); line (30, 20)-(130, 20); line (30, 70)-(30, 20); line (130, 70)-(130, 20) | rectangle-100x50 |
| polygon-3 | centre (0,0), centre to corner 100 | line (100, 0)-(-50, 86.60254); line (-50, 86.60254)-(-50, -86.60254); line (-50, -86.60254)-(100, 0) |  |
| polygon-5 | 5 sides | line (100, 0)-(30.901699, 95.105652); line (30.901699, 95.105652)-(-80.901699, 58.778525); line (-80.901699, 58.778525)-(-80.901699, -58.778525); line (-80.901699, -58.778525)-(30.901699, -95.105652); line (30.901699, -95.105652)-(100, 0) | polygon-3 |
| polygon-12 | 12 sides | line (100, 0)-(86.60254, 50); line (86.60254, 50)-(50, 86.60254); line (50, 86.60254)-(0, 100); line (0, 100)-(-50, 86.60254); line (-50, 86.60254)-(-86.60254, 50); line (-86.60254, 50)-(-100, 0); line (-100, 0)-(-86.60254, -50); line (-86.60254, -50)-(-50, -86.60254); line (-50, -86.60254)-(-0, -100); line (-0, -100)-(50, -86.60254); line (50, -86.60254)-(86.60254, -50); line (86.60254, -50)-(100, 0) | polygon-3 |
| ellipse-200x100 | the two lines of its box, and 72 short lines | line (0, 0)-(200, 0); line (200, 0)-(200, 100); line (200, 50)-(199.384615, 44.461538); line (199.384615, 44.461538)-(197.560976, 39.02439); line (197.560976, 39.02439)-(194.594595, 33.783784); line (194.594595, 33.783784)-(190.588235, 28.823529); line (190.588235, 28.823529)-(185.673352, 24.212034); line (185.673352, 24.212034)-(180, 20); line (180, 20)-(173.726542, 16.219839); line (173.726542, 16.219839)-(167.010309, 12.886598); line (167.010309, 12.886598)-(160, 10); line (160, 10)-(152.830189, 7.54717); … 74 elements in all |  |
| ellipse-200x200 | box 200 high | line (0, 0)-(200, 0); line (200, 0)-(200, 200); line (200, 100)-(199.384615, 88.923077); line (199.384615, 88.923077)-(197.560976, 78.04878); line (197.560976, 78.04878)-(194.594595, 67.567568); line (194.594595, 67.567568)-(190.588235, 57.647059); line (190.588235, 57.647059)-(185.673352, 48.424069); line (185.673352, 48.424069)-(180, 40); line (180, 40)-(173.726542, 32.439678); line (173.726542, 32.439678)-(167.010309, 25.773196); line (167.010309, 25.773196)-(160, 20); line (160, 20)-(152.830189, 15.09434); … 74 elements in all | ellipse-200x100 |
| curve-4-points | zigzag (0,0) (100,150) (200,0) (300,150) and its fitted curve | line (0, 0)-(100, 150); line (100, 150)-(200, 0); line (200, 0)-(300, 150); line (0, 0)-(4.019998, 5.968779); line (4.019998, 5.968779)-(7.999184, 11.753903); line (7.999184, 11.753903)-(11.937557, 17.355372); line (11.937557, 17.355372)-(15.835119, 22.773186); line (15.835119, 22.773186)-(19.691868, 28.007346); line (19.691868, 28.007346)-(23.507805, 33.057851); line (23.507805, 33.057851)-(27.28293, 37.924702); line (27.28293, 37.924702)-(31.017243, 42.607897); line (31.017243, 42.607897)-(34.710744, 47.107438); … 102 elements in all |  |
| curve-5-points | one more point, (400,0) | line (0, 0)-(100, 150); line (100, 150)-(200, 0); line (200, 0)-(300, 150); line (300, 150)-(400, 0); line (0, 0)-(6.014692, 8.884298); line (6.014692, 8.884298)-(11.937557, 17.355372); line (11.937557, 17.355372)-(17.768595, 25.413223); line (17.768595, 25.413223)-(23.507805, 33.057851); line (23.507805, 33.057851)-(29.155188, 40.289256); line (29.155188, 40.289256)-(34.710744, 47.107438); line (34.710744, 47.107438)-(40.174472, 53.512397); line (40.174472, 53.512397)-(45.546373, 59.504132); … 103 elements in all | curve-4-points |
| line-tangent-from-origin | circle of diameter 100 at (200,0) and the line from (0,0) that touches it | line (0, 0)-(187.5, 48.412292); circle, centre (200, 0), radius 50 |  |

## Text

| File | What it is | Exact contents | Pair of |
|---|---|---|---|
| text-base | the base for the texts: `Shelf` at (0,0), height 25 | text `` Shelf `` at (0, 0), height 25 |  |
| text-other-word | `Plate` | text `` Plate `` at (0, 0), height 25 | text-base |
| text-moved | at (50,30) | text `` Shelf `` at (50, 30), height 25 | text-base |
| text-height-2.5 | height 2.5, by scaling the text by 0.1 before placing it: the Text Height box took no decimal point | text `` Shelf `` at (0, 0), height 2.5 | text-base |
| text-height-10 | height 10 | text `` Shelf `` at (0, 0), height 10 | text-base |
| text-height-100 | height 100 | text `` Shelf `` at (0, 0), height 100 | text-base |
| text-45deg | turned 45 degrees | text `` Shelf `` at (0, 0), height 25, 45° | text-base |
| text-90deg | turned 90 degrees | text `` Shelf `` at (0, 0), height 25, 90° | text-base |
| text-180deg | turned 180 degrees | text `` Shelf `` at (0, 0), height 25, 180° | text-base |
| text-minus-30deg | turned -30 degrees; stored as 330 | text `` Shelf `` at (0, 0), height 25, 330° | text-base |
| text-scaled-2 | made twice as large with Clipboard Transform > Scale | text `` Shelf `` at (0, 0), height 50 | text-base |
| text-one-letter | `A`. It is in the file, but TigerCad under Wine showed only its corner mark when zoomed to fit, perhaps because the letter would be so large | text `` A `` at (0, 0), height 25 | text-base |
| text-empty | nothing typed. TigerCad saves it with length 0 and shows its corner mark | text ``  `` at (0, 0), height 25 | text-base |
| text-spaces | two spaces before, between and after the words | text ``   two  spaces   `` at (0, 0), height 25 |  |
| text-digits | the digits | text `` 0123456789 `` at (0, 0), height 25 |  |
| text-symbols | all ASCII signs that aren't letters or digits | text `` !"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~ `` at (0, 0), height 25 |  |
| text-accents | accented letters, one byte each (Windows code page 1252) | text `` äöüß éèç ñ ø å °±²½ `` at (0, 0), height 25 |  |
| text-euro | signs in the 0x80 to 0x9F range of code page 1252 | text `` € 5 – “ab” `` at (0, 0), height 25 |  |
| text-long | 5 times a sentence was typed; the box took the first 80 characters | text `` The quick brown fox jumps over the lazy dog. The quick brown fox jumps over the  `` at (0, 0), height 5 |  |
| text-two | `Shelf` first, then `Plate` 60 above. The later one is first in the file | text `` Plate `` at (0, 60), height 25; text `` Shelf `` at (0, 0), height 25 |  |
| text-in-construction-mode | placed in construction mode, which changes nothing: the same bytes | text `` Shelf `` at (0, 0), height 25 | text-base |
| text-changed-height-50 | height changed to 50 afterwards | text `` Shelf `` at (0, 0), height 50 | text-base |
| text-changed-word | wording changed to `Bracket` afterwards | text `` Bracket `` at (0, 0), height 25 | text-base |

## Dimensions

| File | What it is | Exact contents | Pair of |
|---|---|---|---|
| dim-horizontal | the base for the linear dimensions: a line 200 long | line (0, 0)-(200, 0); linear dimension, value 200, label (100, 60). *arrow length 2.5* |  |
| dim-horizontal-swapped | measured from right to left | line (0, 0)-(200, 0); linear dimension, value 200, label (100, 60). *arrow length 2.5* | dim-horizontal |
| dim-label-below | label at (100,-60) | line (0, 0)-(200, 0); linear dimension, value 200, label (100, -60). *arrow length 2.5* | dim-horizontal |
| dim-label-outside | label at (280,60) | line (0, 0)-(200, 0); linear dimension, value 200, label (280, 60). *arrow length 2.5* | dim-horizontal |
| dim-vertical | a line straight up | line (0, 0)-(0, 200); linear dimension, value 200, label (-60, 100). *arrow length 2.5* |  |
| dim-sloped | along a line at 36.87 degrees | line (0, 0)-(200, 150); linear dimension, value 250, label (60, 140). *arrow length 2.5* |  |
| dim-sloped-measured-flat | the direction taken from a level line, so it reads 200 | line (0, -50)-(200, -50); line (0, 0)-(200, 150); linear dimension, value 200, label (100, 200). *arrow length 2.5* | dim-sloped |
| dim-fraction | 123.4567 long | line (0, 0)-(123.4567, 0); linear dimension, value 123.4567, label (60, 60). *arrow length 1.54321* |  |
| dim-short | measures only the first 20 | line (0, 0)-(200, 0); linear dimension, value 20, label (10, 60). *arrow length 2.5* | dim-horizontal |
| dim-extra-text | additional text `TYP` | line (0, 0)-(200, 0); linear dimension, value 200, label (100, 60), text `TYP`. *arrow length 2.5* | dim-horizontal |
| dim-extra-long | a longer additional text | line (0, 0)-(200, 0); linear dimension, value 200, label (100, 60), text `both sides, +0.1 -0.2`. *arrow length 2.5* | dim-horizontal |
| dim-arrow-length-10 | arrow length 10 (the figures grow too) | line (0, 0)-(200, 0); linear dimension, value 200, label (100, 60). *arrow length 10, bullet diameter 10* | dim-horizontal |
| dim-arrow-length-20 | arrow length 20 | line (0, 0)-(200, 0); linear dimension, value 200, label (100, 60). *arrow length 20, bullet diameter 10* | dim-arrow-length-10 |
| dim-two | a second one, upright. The later one is first in the file | line (0, 0)-(200, 0); line (200, 0)-(200, 150); linear dimension, value 150, label (260, 75); linear dimension, value 200, label (100, 60). *arrow length 2.5* | dim-horizontal |
| dim-angle-45 | between lines at 0 and 45 degrees | line (0, 0)-(200, 0); line (0, 0)-(150, 150); angle dimension, value 45, label (180, 80). *arrow length 2.5* |  |
| dim-angle-45-swapped | the lines picked in the other order; the same measurement | line (0, 0)-(200, 0); line (0, 0)-(150, 150); angle dimension, value 45, label (180, 80). *arrow length 2.5* | dim-angle-45 |
| dim-angle-45-other-side | label on the opposite side | line (0, 0)-(200, 0); line (0, 0)-(150, 150); angle dimension, value 45, label (-180, -60). *arrow length 2.5* | dim-angle-45 |
| dim-angle-90 | between lines at 0 and 90 degrees | line (0, 0)-(200, 0); line (0, 0)-(0, 200); angle dimension, value 90, label (130, 130). *arrow length 2.5* |  |
| dim-angle-120 | between lines at 0 and 120 degrees | line (0, 0)-(200, 0); line (0, 0)-(-100, 173.205081); angle dimension, value 120, label (120, 180). *arrow length 3.75* |  |
| dim-angle-extra-text | additional text `REF` | line (0, 0)-(200, 0); line (0, 0)-(0, 200); angle dimension, value 90, label (130, 130), text `REF`. *arrow length 2.5* | dim-angle-90 |
| dim-radius | the base for these: a circle of diameter 200 | circle, centre (0, 0), radius 100; radius dimension, value 100, label (150, 120). *arrow length 2.5* |  |
| dim-radius-inside | label inside the circle | circle, centre (0, 0), radius 100; radius dimension, value 100, label (30, 20). *arrow length 2.5* | dim-radius |
| dim-radius-moved | circle and label moved 100 to the right | circle, centre (100, 0), radius 100; radius dimension, value 100, label (250, 120). *arrow length 2.5* | dim-radius |
| dim-radius-extra-text | additional text `MAX` | circle, centre (0, 0), radius 100; radius dimension, value 100, label (150, 120), text `MAX`. *arrow length 2.5* | dim-radius |
| dim-arc-radius | radius of a quarter arc | arc, centre (0, 0), radius 150, from 0° through 90°; radius dimension, value 150, label (180, 150). *arrow length 1.875* |  |
| dim-diameter | Diameter chosen in the box | circle, centre (0, 0), radius 100; diameter dimension, value 200, label (150, 120). *arrow length 2.5* | dim-radius |
| dim-diameter-extra-text | additional text `4 OFF` | circle, centre (0, 0), radius 100; diameter dimension, value 200, label (150, 120), text `4 OFF`. *arrow length 2.5* | dim-diameter |
| dim-large-fraction | arrow length 10, so that the figures can be read | line (0, 0)-(123.4567, 0); linear dimension, value 123.4567, label (60, 60). *arrow length 10, bullet diameter 10* | dim-fraction |
| dim-large-sloped | arrow length 10 | line (0, 0)-(200, 150); linear dimension, value 250, label (60, 140). *arrow length 10, bullet diameter 10* | dim-sloped |
| dim-large-vertical | arrow length 10 | line (0, 0)-(0, 200); linear dimension, value 200, label (-60, 100). *arrow length 10, bullet diameter 10* | dim-vertical |
| dim-large-extra-text | arrow length 10 | line (0, 0)-(200, 0); linear dimension, value 200, label (100, 60), text `TYP`. *arrow length 10, bullet diameter 10* | dim-extra-text |
| dim-large-angle | between lines to (200,0) and (120,160), 53.13 degrees; arrow length 10 | line (0, 0)-(200, 0); line (0, 0)-(120, 160); angle dimension, value 53.1301, label (180, 80). *arrow length 10, bullet diameter 10* |  |
| dim-large-radius | arrow length 10 | circle, centre (0, 0), radius 100; radius dimension, value 100, label (150, 120). *arrow length 10, bullet diameter 10* | dim-radius |
| dim-large-diameter | arrow length 10 | circle, centre (0, 0), radius 100; diameter dimension, value 200, label (150, 120). *arrow length 10, bullet diameter 10* | dim-diameter |

## Regions and hatching

| File | What it is | Exact contents | Pair of |
|---|---|---|---|
| frame | the outline for these: a rectangle 300 x 200, no region | line (0, 200)-(300, 200); line (0, 0)-(300, 0); line (0, 200)-(0, 0); line (300, 200)-(300, 0) |  |
| region-none | a region owned by the bottom line, no hatching | line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch none | frame |
| hatch-on-line-left | hatched left | line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch left | region-none |
| hatch-on-line-right | hatched right | line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch right | region-none |
| hatch-back-to-none | then set to None | line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch none | hatch-on-line-left |
| region-on-top-line | the top line owns it | line (0, 0)-(300, 0); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 200)-(300, 200), owns a region of 4 pieces, hatch left | hatch-on-line-left |
| hatch-owner-deleted | the owning line deleted; the region goes with it | line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0) | hatch-on-line-left |
| region-circle | a region. The program splits the circle into two half arcs | arc, centre (0, 0), radius 100, from 180° through 180°; arc, centre (0, 0), radius 100, from 0° through 180°, owns a region of 2 pieces, hatch none | circle-200 |
| hatch-circle-left | hatched left | arc, centre (0, 0), radius 100, from 180° through 180°; arc, centre (0, 0), radius 100, from 0° through 180°, owns a region of 2 pieces, hatch left | region-circle |
| hatch-circle-right | hatched right | arc, centre (0, 0), radius 100, from 180° through 180°; arc, centre (0, 0), radius 100, from 0° through 180°, owns a region of 2 pieces, hatch right | region-circle |
| hatch-dome | a line and a half circle, owned by the line | line (0, 0)-(200, 0), owns a region of 2 pieces, hatch left; arc, centre (100, 0), radius 100, from 0° through 180° |  |
| hatch-dome-on-arc | owned by the arc | line (0, 0)-(200, 0); arc, centre (100, 0), radius 100, from 0° through 180°, owns a region of 2 pieces, hatch left | hatch-dome |
| hatch-hexagon | six sides | line (100, 0)-(50, 86.60254); line (50, 86.60254)-(-50, 86.60254); line (-50, 86.60254)-(-100, 0); line (-100, 0)-(-50, -86.60254); line (50, -86.60254)-(100, 0); line (-50, -86.60254)-(50, -86.60254), owns a region of 6 pieces, hatch left |  |
| hatch-six-corners | an L-shaped outline | line (200, 0)-(200, 80); line (200, 80)-(80, 80); line (80, 80)-(80, 160); line (80, 160)-(0, 160); line (0, 160)-(0, 0); line (0, 0)-(200, 0), owns a region of 6 pieces, hatch left |  |
| hatch-two-shapes | two rectangles, one hatched each way | line (0, 100)-(200, 100); line (0, 100)-(0, 0); line (200, 100)-(200, 0); line (0, 0)-(200, 0), owns a region of 4 pieces, hatch left; line (250, 100)-(450, 100); line (250, 100)-(250, 0); line (450, 100)-(450, 0); line (250, 0)-(450, 0), owns a region of 4 pieces, hatch right |  |
| hatch-copied-scaled-2 | a hatched rectangle, and a copy twice as large; the hatching comes along | line (0, 80)-(100, 80); line (0, 80)-(0, 0); line (100, 80)-(100, 0); line (0, 0)-(100, 0), owns a region of 4 pieces, hatch left; line (150, 160)-(150, 0); line (150, 160)-(350, 160); line (350, 160)-(350, 0); line (150, 0)-(350, 0), owns a region of 4 pieces, hatch left |  |
| crossed-before | a line through it, one inside, one outside, and a circle of diameter 40 inside | line (-100, 100)-(400, 100); line (50, 50)-(250, 50); line (50, 250)-(250, 250); line (0, 200)-(300, 200); line (0, 0)-(300, 0); line (0, 200)-(0, 0); line (300, 200)-(300, 0); circle, centre (150, 150), radius 20 | frame |
| region-delete-inside | Region > Delete, Inside | line (-100, 100)-(400, 100); line (50, 250)-(250, 250); line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch none | crossed-before |
| region-delete-outside | Region > Delete, Outside. The owning line goes too | line (-100, 100)-(400, 100); line (50, 50)-(250, 50); line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); circle, centre (150, 150), radius 20 | crossed-before |
| region-delete-overlapping | with Include Overlappers | line (50, 250)-(250, 250); line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch none | region-delete-inside |
| region-delete-split | with Split at Boundary | line (50, 250)-(250, 250); line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch none; line (-100, 100)-(0, 100); line (300, 100)-(400, 100) | region-delete-overlapping |
| region-trim-inside | Region > Trim, Inside: keeps the inner part of the long line | line (50, 50)-(250, 50); line (50, 250)-(250, 250); line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch none; line (0, 100)-(300, 100); circle, centre (150, 150), radius 20 | crossed-before |
| region-trim-outside | Region > Trim, Outside | line (50, 50)-(250, 50); line (50, 250)-(250, 250); line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch none; line (-100, 100)-(0, 100); line (300, 100)-(400, 100); circle, centre (150, 150), radius 20 | crossed-before |
| region-move-stretch | Region > Move by (0,-300) with Stretch Overlappers | line (50, 250)-(250, 250); line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch none; line (50, -250)-(250, -250); line (-100, 100)-(400, -200); circle, centre (150, -150), radius 20 | crossed-before |
| region-to-construction | what is inside turned into construction lines | line (50, 50)-(250, 50), construction; line (-100, 100)-(400, 100); line (50, 250)-(250, 250); line (0, 200)-(300, 200); line (0, 200)-(0, 0); line (300, 200)-(300, 0); line (0, 0)-(300, 0), owns a region of 4 pieces, hatch none; circle, centre (150, 150), radius 20, construction | crossed-before |

## Changed after drawing

| File | What it is | Exact contents | Pair of |
|---|---|---|---|
| line-moved-by-0-100 | moved up 100 | line (0, 100)-(100, 150) | line-base |
| line-changed-to-thick-dashed | style changed afterwards; the same as line-thick-dashed | line (0, 0)-(100, 50), thick, dashed | line-base |
| line-changed-dash-only | drawn thick with an arrow at the end, then only the dash changed | line (0, 0)-(100, 50), thick, dashed, arrow at the end. *arrow length 1.25* |  |
| line-changed-to-construction | converted | line (0, 0)-(100, 50), construction | line-base |
| construction-changed-to-normal | drawn in construction mode, then converted; the same bytes as line-base | line (0, 0)-(100, 50) | line-base |
| construction-erased | a construction line and a normal line, then Erase Construction | line (0, 60)-(100, 110) |  |
| lines-before-delete | two lines, 60 apart | line (0, 0)-(100, 50); line (0, 60)-(100, 110) |  |
| line-deleted | the lower one deleted. Nothing of it stays in the file | line (0, 60)-(100, 110) | lines-before-delete |
| line-deleted-other | the upper one deleted | line (0, 0)-(100, 50) | lines-before-delete |
| line-delete-undone | then Undo. The line comes back at the end of the file | line (0, 60)-(100, 110); line (0, 0)-(100, 50) | line-deleted |
| line-delete-undone-redone | then Redo | line (0, 60)-(100, 110) | line-delete-undone |
| copy-settings | a thick dashed line, then Copy Settings from it and a second line | line (0, 0)-(100, 50), thick, dashed; line (0, 60)-(100, 110), thick, dashed |  |
| corner-before | two crossing lines | line (0, 0)-(200, 0); line (150, -50)-(150, 150) |  |
| corner-joined | Join, picked on the left and above | line (150, 0)-(150, 150); line (0, 0)-(150, 0) | corner-before |
| fillet-radius-10 | Fillet, radius 10 | line (150, 10)-(150, 150); line (0, 0)-(140, 0); arc, centre (140, 10), radius 10, from 270° through 90° | corner-before |
| fillet-radius-50 | radius 50 | line (150, 50)-(150, 150); line (0, 0)-(100, 0); arc, centre (100, 50), radius 50, from 270° through 90° | fillet-radius-10 |
| crossing-before | two lines that cross in the middle | line (0, 0)-(300, 0); line (150, -150)-(150, 150) |  |
| crossing-joined-left-up | Join, picked on the left and above | line (150, 0)-(150, 150); line (0, 0)-(150, 0) | crossing-before |
| crossing-joined-right-down | Join, picked on the right and below | line (150, -150)-(150, 0); line (150, 0)-(300, 0) | crossing-before |
| extend-horizontal | lines (0,0)-(100,0) and (200,-50)-(200,150): the first extended to the second | line (200, -50)-(200, 150); line (0, 0)-(200, 0) |  |
| extend-vertical | the second picked last, so it is the one that was cut | line (0, 0)-(100, 0); line (200, 0)-(200, 150) | extend-horizontal |

## Copies

| File | What it is | Exact contents | Pair of |
|---|---|---|---|
| ell-shape | two lines, the shape that is copied below | line (0, 0)-(100, 0); line (0, 0)-(0, 50) |  |
| copy-pasted | a copy at (150,100) | line (0, 0)-(100, 0); line (0, 0)-(0, 50); line (150, 100)-(150, 150); line (150, 100)-(250, 100) | ell-shape |
| copy-pasted-twice | another at (-150,-100) | line (0, 0)-(100, 0); line (0, 0)-(0, 50); line (150, 100)-(150, 150); line (150, 100)-(250, 100); line (-150, -100)-(-150, -50); line (-150, -100)-(-50, -100) | copy-pasted |
| cut-pasted | cut instead of copied | line (150, 100)-(150, 150); line (150, 100)-(250, 100) | copy-pasted |
| copy-rotated-30 | the copy turned 30 degrees | line (0, 0)-(100, 0); line (0, 0)-(0, 50); line (150, 100)-(125, 143.30127); line (150, 100)-(236.60254, 150) | copy-pasted |
| copy-rotated-90 | the copy turned 90 degrees | line (0, 0)-(100, 0); line (0, 0)-(0, 50); line (150, 100)-(100, 100); line (150, 100)-(150, 200) | copy-pasted |
| copy-scaled-2 | the copy twice as large | line (0, 0)-(100, 0); line (0, 0)-(0, 50); line (150, 100)-(150, 200); line (150, 100)-(350, 100) | copy-pasted |
| copy-scaled-half | the copy half as large | line (0, 0)-(100, 0); line (0, 0)-(0, 50); line (150, 100)-(150, 125); line (150, 100)-(200, 100) | copy-pasted |
| copy-mirrored-horizontal | Mirror > Horizontal, upside down | line (0, 0)-(100, 0); line (0, 0)-(0, 50); line (150, 100)-(150, 50); line (150, 100)-(250, 100) | copy-pasted |
| copy-mirrored-vertical | Mirror > Vertical, left to right | line (0, 0)-(100, 0); line (0, 0)-(0, 50); line (150, 100)-(150, 150); line (150, 100)-(50, 100) | copy-pasted |
| row-of-5 | a circle, and Paste Multiple > Row, 5 copies 120 apart. The first lies on the original | circle, centre (0, 0), radius 50; circle, centre (0, 0), radius 50; circle, centre (120, 0), radius 50; circle, centre (240, 0), radius 50; circle, centre (360, 0), radius 50; circle, centre (480, 0), radius 50 |  |
| round-6-turned | Paste Multiple > Arc: 6 copies, 60 degrees each, turned | line (150, 0)-(150, 50); line (150, 0)-(250, 0); line (75, 129.903811)-(31.69873, 154.903811); line (75, 129.903811)-(125, 216.506351); line (-75, 129.903811)-(-118.30127, 104.903811); line (-75, 129.903811)-(-125, 216.506351); line (-150, 0)-(-150, -50); line (-150, 0)-(-250, 0); line (-75, -129.903811)-(-31.69873, -154.903811); line (-75, -129.903811)-(-125, -216.506351); line (75, -129.903811)-(118.30127, -104.903811); line (75, -129.903811)-(125, -216.506351) |  |
| round-6-upright | without Auto rotate | line (150, 0)-(150, 50); line (150, 0)-(250, 0); line (75, 129.903811)-(75, 179.903811); line (75, 129.903811)-(175, 129.903811); line (-75, 129.903811)-(-75, 179.903811); line (-75, 129.903811)-(25, 129.903811); line (-150, 0)-(-150, 50); line (-150, 0)-(-50, 0); line (-75, -129.903811)-(-75, -79.903811); line (-75, -129.903811)-(25, -129.903811); line (75, -129.903811)-(75, -79.903811); line (75, -129.903811)-(175, -129.903811) | round-6-turned |
| round-4-over-90 | 4 copies over 90 degrees in all | line (150, 0)-(150, 50); line (150, 0)-(250, 0); line (129.903811, 75)-(104.903811, 118.30127); line (129.903811, 75)-(216.506351, 125); line (75, 129.903811)-(31.69873, 154.903811); line (75, 129.903811)-(125, 216.506351); line (0, 150)-(-50, 150); line (0, 150)-(0, 250) | round-6-turned |

## Larger

| File | What it is | Exact contents | Pair of |
|---|---|---|---|
| everything | hatched outline, circle, thin chain line, dimension, text and a construction line | line (0, 160)-(200, 80), construction; line (200, 0)-(200, 80); line (200, 80)-(80, 80); line (80, 80)-(80, 160); line (80, 160)-(0, 160); line (0, 160)-(0, 0); line (0, 0)-(200, 0), owns a region of 6 pieces, hatch left; line (-20, 40)-(220, 40), thin, chain; circle, centre (40, 120), radius 15; text `` STEP 1 `` at (0, 200), height 15; linear dimension, value 200, label (100, -50). *arrow length 3* |  |
| many-400-lines | two rows of 100 pasted copies of ell-shape | line (0, 0)-(0, 50); line (0, 0)-(100, 0); line (120, 0)-(120, 50); line (120, 0)-(220, 0); line (240, 0)-(240, 50); line (240, 0)-(340, 0); line (360, 0)-(360, 50); line (360, 0)-(460, 0); line (480, 0)-(480, 50); line (480, 0)-(580, 0); line (600, 0)-(600, 50); line (600, 0)-(700, 0); … 400 elements in all |  |
