# Design Your Own Home: Landscape: finer test drawings (Apple IIGS, ProDOS $C5/$C006)

Design Your Own Home: Landscape, Abracadata (Rodger Smith; "Rob Turner" is also in the program), disk files dated 1990.
Made by us on 31 December 2026 in MAME (apple2gs, 4 MB), driven by script, on a clean copy of the program disk, saved
with File > Save As. A second set; the first is one folder up. All 101 drawings were opened again after a restart and each
has a picture of that in pictures/NAME.png (704 x 231 emulator screen: 2 picture pixels per program pixel across, border
32 left and 20 top). Files are NAME#TTAAAA (ProDOS type and aux type).

"In the file" is read by notes/tools/land.py: v1,h1,v2,h2 in the program's sheet pixels (320 mode), front-most first,
house walls left out. At 1/16" = 1' the sheet is 128 x 88 ft, about 2.45 pixels a foot across and 1.93 down.
Default House Size is 60 x 40 x 14 ft. Plant sizes and ages as printed by the program are in plantlists.tsv
(File > Print Info List, 14 drawings; ref 1 is the front-most); ALL.SMALLTREES-plantlist.imagewriter is one as sent to
the printer. The reader's plant numbers and ages agree with every one of those lists.

Also here: SHAPES.CUSTOM#C5C002 (Objects > Save To Disk..., one custom object: a grouped red and blue rectangle).

| file | holds | pair (differs as said) | in the file |
|---|---|---|---|
| BASE | default house 60 x 40 x 14 ft, nothing else | - | 4 walls, first 127,86,50,86 |
| HOUSE.W61 | width 61 ft | BASE | 4 walls, first 127,85,50,85 |
| HOUSE.W60IN6 | width 60 ft 6 in | BASE | 4 walls, first 127,86,50,86 |
| HOUSE.D41 | depth 41 ft | BASE | 4 walls, first 128,86,49,86 |
| HOUSE.H20 | height 20 ft | BASE | 4 walls, first 127,86,50,86 |
| HOUSE.MAX | largest house, 128 x 88 x 30 ft (the picture shows only a corner) | BASE | 4 walls, first 175,1,2,1 |
| HOUSE.MIN | smallest house, 4 x 4 x 4 ft | BASE | 4 walls, first 91,156,86,156 |
| CUSTOM.TRI | Draw Custom House: a triangle of three walls, height 14 | BASE | 3 walls, first 117,158,57,98 |
| APPLE | one Apple, age 15, where the letter or palette puts it (middle) | BASE | polygon 71,136,105,179 |
| APPLE.RIGHT | the same Apple dragged 50 screen pixels right | APPLE | polygon 71,186,105,229 |
| APPLE.DOWN | dragged 40 screen pixels down | APPLE | polygon 111,136,145,179 |
| APPLE.AGE16 | age 16 (up arrow once) | APPLE | polygon 70,134,106,181 |
| APPLE.AGE0 | age 0 (a dot) | APPLE | polygon 88,157,89,158 |
| APPLE.AGE100 | age 100 | APPLE | polygon 54,114,121,201 |
| APPLE.TWO | two Apples | APPLE | polygon 71,218,105,261; polygon 71,53,105,96 |
| APPLE.PAIR | an Apple (left) and a Spirea (right) | APPLE.TWO | polygon 85,235,92,245; polygon 71,53,105,96 |
| APPLE.CUT | Apple and Spirea placed, then the Apple cut: only the Spirea is left | APPLE.PAIR | polygon 85,235,92,245 |
| APPLE.PASTE | an Apple moved up and left, Copy, Paste: two | APPLE.TWO | polygon 71,136,105,179; polygon 17,53,51,96 |
| APPLE.LOCK | Apple locked (Edit > Lock) | APPLE | polygon 71,136,105,179 |
| OVER | Apple, then American Holly overlapping it (Holly in front) | - | polygon 81,148,115,191; polygon 71,123,105,166 |
| OVER.TOP | the same, Apple selected and Move To Top | OVER | polygon 71,123,105,166; polygon 81,148,115,191 |
| MAPLE | one Japanese Maple | - | polygon 78,145,98,170 |
| MAPLE.FLIPH | Flip Horizontal | MAPLE | polygon 78,146,98,171 |
| MAPLE.FLIPV | Flip Vertical | MAPLE | polygon 79,145,99,170 |
| MAPLE.ROTL | Rotate Left | MAPLE | polygon 78,144,99,169 |
| MAPLE.ROTR | Rotate Right | MAPLE | polygon 78,146,99,171 |
| PORCH.BASE | one porch under the house | BASE | rectangle 145,153,148,163; rectangle 141,153,146,163 |
| PORCH.ROTR | porch, Rotate Right | PORCH.BASE | rectangle 140,154,148,158; rectangle 140,157,148,163 |
| ALL.YARD | every House & Yard item once, in palette order, on a 5-column grid; the fence stayed in the middle | - | oval 69,77,75,84; oval 66,73,78,88 (+13 more) |
| ALL.SMALLTREES | all 15 small trees, palette order, 5 columns (they overlap) | - | polygon 100,214,148,277; polygon 108,168,141,213 (+13 more) |
| ALL.LARGETREES | all 14 large trees | - | polygon 93,151,155,231; polygon 94,99,154,172 (+19 more) |
| ALL.SMALLSHRUBS | all 9 small shrubs | - | oval 68,186,76,196; line 69,189,69,189 (+9 more) |
| ALL.LARGESHRUBS | all 8 large shrubs | - | polygon 57,117,88,155; polygon 65,71,80,90 (+6 more) |
| SCALE32 | Scale 1/32" = 1', Rescale Objects off (looks like 1/16; only the scale differs) | APPLE | polygon 61,14,95,57 |
| SCALE32.RESCALE | Scale 1/32" = 1' with Rescale Objects on | SCALE32 | polygon 68,23,86,45 |
| RULERS | rulers shown while saving (the reopened picture has none: not a setting of the file as far as seen) | APPLE | polygon 61,14,95,57 |
| MANY4 | American Holly, Birch, Spirea, Apple in four places | - | polygon 107,224,141,267; polygon 104,11,144,61 (+2 more) |
| MANY.PASTED | MANY4 then Select All, Copy, Paste repeatedly: 64 plants (60 KB) | MANY4 | polygon 112,214,146,257; polygon 109,1,149,51 (+62 more) |
| V.FRONT | saved while showing the front view; one Apple left of the house | - | polygon 61,14,95,57; polygon 110,15,136,59 (+6 more) |
| V.BACK | back view | V.FRONT | polygon 61,14,95,57; polygon 116,264,142,308 (+6 more) |
| V.LEFT | left end view | V.FRONT | polygon 61,14,95,57; polygon 129,124,155,168 (+6 more) |
| V.RIGHT | right end view | V.FRONT | polygon 61,14,95,57; rectangle 138,109,158,211 (+6 more) |
| V.SLOPEL10 | front view, slope 10 degrees, left side high | V.FRONT | polygon 61,14,95,57; polygon 110,15,136,59 (+6 more) |
| V.SLOPER10 | slope 10, right side high | V.SLOPEL10 | polygon 61,14,95,57; polygon 110,15,136,59 (+6 more) |
| V.SLOPEL30 | slope 30, left side high | V.SLOPEL10 | polygon 61,14,95,57; polygon 110,15,136,59 (+6 more) |
| V.NOSKY | Hide Sky & Ground | V.FRONT | polygon 61,14,95,57; polygon 110,15,136,59 (+4 more) |
| V.DOOR | a door on the front wall | V.FRONT | polygon 61,14,95,57; polygon 110,15,136,59 (+8 more) |
| V.WINDOW | a window on the front wall | V.FRONT | polygon 61,14,95,57; rectangle 144,142,152,150 (+8 more) |
| F.BASE | finishing tools, default house, nothing added | BASE | 8 walls, first 127,86,50,86 |
| F.LINE | one thin black line | F.BASE | line 12,24,32,124 |
| F.LINE.W3 | third line width | F.LINE | line 12,24,32,124 |
| F.LINE.W5 | fifth (widest) width | F.LINE | line 12,24,32,124 |
| F.LINE.RED | line (pen) colour red: Command-click on the colour | F.LINE | line 12,24,32,124 |
| F.DLINE | double line tool, thinnest width (looks single) | F.LINE | double line 12,24,32,124 |
| F.DLINE.W5 | double line, widest | F.DLINE | double line 12,24,32,124 |
| F.RECT | one rectangle, black frame, white fill | F.BASE | rectangle 7,24,40,95 |
| F.RECT.RED | red fill | F.RECT | rectangle 7,24,40,95 |
| F.RECT.BLUEINK | blue frame (Command-click) | F.RECT | rectangle 7,24,40,95 |
| F.RECT.W5 | widest frame | F.RECT | rectangle 7,24,44,99 |
| F.RECT.PAT | fill pattern 3 of the brick and stone page | F.RECT | rectangle 7,24,40,95 |
| F.RECT.PAT2 | fill pattern 10 of the same page | F.RECT.PAT | rectangle 7,24,40,95 |
| F.RECT.SIDING | fill pattern 3 of the siding page | F.RECT.PAT | rectangle 7,24,40,95 |
| F.RECT.PAGE2 | fill pattern 3 of the grass and leaf page (the page the program starts with) | F.RECT.PAT | rectangle 7,24,40,95 |
| F.RECT.EDITPAT | that pattern changed in Options > Patterns... (four squares red) and used | F.RECT.PAGE2 | rectangle 7,24,40,95 |
| F.RECT.TRN | red rectangle, then Trn: fill no longer painted | F.RECT.RED | rectangle 7,24,40,95 |
| F.RECT.LOCK | red rectangle, locked | F.RECT.RED | rectangle 7,24,40,95 |
| F.RECT.MOVED | red rectangle, Dupe pressed, dragged +50, +40 pixels: it moved and no copy was made (on screen and in the file title: F.Rect.Dupe) | F.RECT.RED | rectangle 47,74,80,145 |
| F.RECT.CUT | red rectangle drawn and cut: gone | F.RECT.RED | 8 walls, first 127,86,50,86 |
| F.RRECT | rounded rectangle | F.RECT | rounded rectangle 7,24,40,95 |
| F.OVAL | oval | F.RECT | oval 7,24,40,95 |
| F.ARC | arc dragged from upper left to lower right | - | arc 7,24,39,94 |
| F.ARC.REV | arc dragged from lower right to upper left | F.ARC | arc 7,24,39,94 |
| F.ARC.UP | arc dragged from lower left to upper right | F.ARC | arc 7,24,39,94 |
| F.POLY | polygon of 3 corners, double-click on the last | - | polygon 62,74,103,150 |
| F.POLY.RED | red fill | F.POLY | polygon 62,74,103,150 |
| F.POLY.5 | polygon of 5 corners | F.POLY | polygon 57,74,103,160 |
| F.POLY5.ROTL | F.POLY.5, Rotate Left | F.POLY.5 | polygon 45,88,113,146 |
| F.POLY5.ROTR | Rotate Right | F.POLY.5 | polygon 46,87,114,145 |
| F.POLY5.FLIPH | Flip Horizontal | F.POLY.5 | polygon 57,74,103,160 |
| F.POLY5.FLIPV | Flip Vertical | F.POLY.5 | polygon 57,74,103,160 |
| F.TWO | red rectangle, then a blue one over it | - | rectangle 72,74,113,160; rectangle 52,24,93,100 |
| F.TWO.GROUP | the two grouped (looks the same) | F.TWO | rectangle 72,74,113,160; rectangle 52,24,93,100 |
| F.TWO.TOP | red moved to the top | F.TWO | rectangle 52,24,93,100; rectangle 72,74,113,160 |
| F.CUSTOM.PLACED | the custom object of SHAPES.CUSTOM taken from Objects > Custom... | F.TWO.GROUP | line 127,86,50,86; rectangle 52,114,93,200 (+2 more) |
| F.APPLE | an Apple from the plan, finishing tools | APPLE | polygon 67,54,101,97; polygon 67,54,101,97 |
| F.APPLE.RED | that Apple selected and clicked red | F.APPLE | polygon 67,54,101,97; polygon 67,54,101,97 (+1 more) |
| F.TEXT | text ABC, Shaston 8, black | - | text 22,19,32,53 |
| F.TEXT.MOVED | ABC 50 pixels further right | F.TEXT | text 22,69,32,103 |
| F.TEXT.RED | red | F.TEXT | text 22,19,32,53 |
| F.TEXT.BOLD | bold | F.TEXT | text 22,19,32,56 |
| F.TEXT.ITALIC | italic | F.TEXT | text 22,19,32,53 |
| F.TEXT.UNDERL | underline (not visible at 8 points) | F.TEXT | text 22,19,32,53 |
| F.TEXT.OUTLINE | Shaston 16, outline | F.TEXT.SHAS16 | text 22,19,43,80 |
| F.TEXT.SHADOW | Shaston 16, shadow | F.TEXT.SHAS16 | text 22,19,44,83 |
| F.TEXT.SHAS16 | Shaston 16 | F.TEXT | text 22,19,41,77 |
| F.TEXT.TIMES | Times 10 | F.TEXT | text 22,19,35,49 |
| F.TEXT.HELV12 | Helvetica 12 | F.TEXT | text 22,19,37,54 |
| F.TEXT.LONG | "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789": wraps at the sheet's right edge into several text objects | F.TEXT | text 42,286,52,328; text 32,286,42,328 (+3 more) |
| F.TEXT.2LINES | FIRST, Return, second | F.TEXT | text 22,19,32,77; text 12,19,22,68 |
| F.TEXT.PUNCT | abc !?&%$ 'quoted' (x) | F.TEXT | text 17,9,27,176 |
| F.TEXT.EMPTY | text tool clicked, nothing typed: no text object | F.TEXT | 8 walls, first 127,86,50,86 |

## Not here
No DXF or other exchange export exists. Save Paint File ($C1) and printed pages are in the first set. Not made: Scissors,
Blend, Mix, Swap, Show Measurements, Arrange, Scan, a font other than Shaston, Times, Helvetica, a changed palette, side-view
slope with plants of several depths. Accented letters were not typed. Dupe made no copy as tried.
