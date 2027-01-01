# PC-CAD 3.31: one of each

Drawings made in PC-CAD Version 3.31 (M. Shirata; stream writer STROUT 4.22), NEC PC-98 DOS, run in DOSBox-X's PC-98 mode. Each was typed in through a `RUN` macro in its own session of the program, saved with `CLOSEFILE`, and then opened again with `OPENFILE` in a fresh session, photographed, and exported with `STROUT`. One session per file matters: display settings carry over from one file to the next and are saved into it. Creation dates inside the files are the day they were made (2027-01-01).

- `.CAD` is the program's own file, `.STR` is its GDSII export of the same drawing (0.001 drawing units per database unit). The program reads DXF but writes none; plotting needs a printer that the emulator does not give it.
- Unless said otherwise, each drawing is in cell `TOP` with an empty cell `SIDE` after it, and the picture's window is (−5,−5) to (45,35) or slightly wider. Coordinates are drawing units, X right, Y up. Typed values are given; the files store thousandths.
- `BASE` is the drawing most pairs are compared with: a rectangle (2,3)-(22,13) on layer 1.
- The pictures are the whole PC-CAD screen; the file name is top left. The `+` is the mouse cursor, `◇` a text or placement anchor.
- Check: pc-cad.py reads all of them. Every `.STR` agrees with its `.CAD` object by object except for the scaled or mirrored arrays marked below (`ARRROT`'s turned pitches were checked by hand).

The earlier set, one folder up, has lines, widths, the 64 layers, booleans, edits, polygon lettering, a Japanese cell name and an R12 import; they are not repeated here.

| File | Contents | Pair: what differs | Picture | Opened again |
| --- | --- | --- | --- | --- |
| `BASE` CAD STR | One rectangle on layer 1 from (2,3) to (22,13). Every setting at its default: layer 1 is cyan, solid outline, hatch leaning like `/` (`RFILL`). |  | BASE | yes |
| `CRED` CAD STR | BASE, then `RED 1` (layer 1 bright red). | BASE: layer 1 colour | CRED | yes |
| `CDRED` CAD STR | BASE, then `DRED 1` (layer 1 dark red). | CRED: bright against dark | CDRED | yes |
| `CALL14` CAD STR | 14 rectangles, layers 1 to 14, each layer given one colour: 1 RED, 2 BLUE, 3 YELLOW, 4 CYAN, 5 GREEN, 6 MMAGENTA, 7 WHITE, 8 DRED, 9 DBLUE, 10 DYELLOW, 11 DCYAN, 12 DGREEN, 13 DMAGENTA, 14 DWHITE. Layers 1-7 in the upper row (x = 6×(layer−1), y 12 to 20), 8-14 in the lower (y 2 to 10), each 5×8. |  | CALL14 | yes |
| `SDASH` CAD STR | BASE, then `DASH 1` (layer 1 outline dashed). | BASE: layer 1 line style | SDASH | yes |
| `SDOT` CAD STR | BASE, then `DOT 1` (layer 1 outline dotted). | BASE: layer 1 line style | SDOT | yes |
| `SCHAIN1` CAD STR | BASE, then `D1DASH 1` (layer 1 outline one-dot chain). | BASE: layer 1 line style | SCHAIN1 | yes |
| `SCHAIN2` CAD STR | BASE, then `D2DASH 1` (layer 1 outline two-dot chain). | BASE: layer 1 line style | SCHAIN2 | yes |
| `FLEFT` CAD STR | BASE, then `LFILL 1` (left-leaning hatch on layer 1; the default is the other direction). | BASE: hatch direction | FLEFT | yes |
| `FOFF` CAD STR | BASE, then `AFLAYER -1` (hatch off on layer 1). | BASE: hatch on/off of the layer | FOFF | yes |
| `FSTEP300` CAD STR | BASE, then `STEP 300` (hatch spacing; the default is 100). | BASE: hatch spacing | FSTEP300 | yes |
| `FMOLD0` CAD STR | BASE, then `FMOLD 0` (hatch display master switch off). | BASE and FOFF: master switch against one layer | FMOLD0 | yes |
| `TWOLAY` CAD STR | Rectangles (2,3)-(18,13) on layer 1 and (22,3)-(38,13) on layer 4. |  | TWOLAY | yes |
| `LHIDE` CAD STR | TWOLAY, then `AVLAYER -4` (layer 4 not visible). | TWOLAY: layer 4 hidden | LHIDE | yes |
| `LNOSEL` CAD STR | TWOLAY, then `ASLAYER -4` (layer 4 not selectable). Looks the same as TWOLAY; header byte 0x84 is 0. | TWOLAY: layer 4 locked against picking | LNOSEL | yes |
| `LNAMES` CAD STR | BASE with layer names: 0 = `ZEROTH`, 1 = `METAL`, 63 = `LAST-LAYER`. Looks the same as BASE. | BASE: layer name table | LNAMES | yes |
| `LNAMEJP` CAD STR | BASE with layer 1 named `配線層` (CP932, 6 bytes). | BASE and LNAMES: Japanese name | LNAMEJP | yes |
| `ARCCCW` CAD STR | Path made by `SETARC 0 0 24` then `ARC` with start (25,10), centre (15,10), end (15,20): 90° counterclockwise, radius 10. 7 vertices stored. |  | ARCCCW | yes |
| `ARCCW` CAD STR | The same three points with `SETARC 0 1 24`: clockwise, so 270°. 19 vertices stored. | ARCCCW: direction | ARCCW | yes |
| `ARCZERO` CAD STR | `SETARC 0 0 24`, centre (10,12), start (17.071,4.929), end (17.071,19.071): counterclockwise from −45° to +45°, across 0°. 7 vertices stored. |  | ARCZERO | yes |
| `ARCAUTO` CAD STR | ARCCCW with `SETARC 0 0 0` (automatic subdivision). 9 vertices stored. | ARCCCW: number of segments | ARCAUTO | yes |
| `CIRCLE` CAD STR | Area (`ELEMENT 4`) made by `SETARC 0 0 32`, `ARC` with start (28,12), centre (18,12), end (28,12): a full circle, radius 10. 33 vertices stored. |  | CIRCLE | yes |
| `ELLFULL` CAD STR | Area made by `SETARC 1 0 32`, `ARC` with start (32,12), centre (18,12), end (18,19), then start (18,19) centre (18,12) end (4,12), and two more quarters: a full ellipse, half-axes 14 and 7. 33 vertices stored. |  | ELLFULL | yes |
| `ROUNDED` CAD STR | One area: straight runs and four `SETARC 0 0 16` arcs making a rectangle (4,4)-(34,20) with corner radius 4. 21 vertices stored. |  | ROUNDED | yes |
| `PCLOSED` CAD STR | A path (not an area) of width 0 that closes on itself: (3,3), (30,3), (30,20), (3,20), (3,3). |  | PCLOSED | yes |
| `PCLOSEDW` CAD STR | The same closed path with width 2. | PCLOSED: width | PCLOSEDW | yes |
| `SHARP0` CAD STR | Path of width 3 through (3,4), (34,12), (3,20) with `ACUTEMOLD 0` (the sharp corner runs on to a point). |  | SHARP0 | yes |
| `SHARP1` CAD STR | SHARP0 with `ACUTEMOLD 1`. | SHARP0: acute-corner mode | SHARP1 | yes |
| `BOWTIE` CAD STR | A self-crossing area: (3,3), (33,19), (33,3), (3,19), (3,3). |  | BOWTIE | yes |
| `HOLE` CAD STR | Rectangle-shaped area (2,2)-(34,24) on layer 1, then `JOINT -` with a temporary area (12,8)-(24,16) wholly inside it: how a hole is stored. Stored as one area on layer 1: (2,2) (12,2) (12,16) (24,16) (24,8) (12,8) (12,2) (34,2) (34,24) (2,24) (2,2). |  | HOLE | yes |
| `MANYPT` CAD STR | One path of 190 vertices: x = 1 + 0.2×i, y = 4 for even i and 24 for odd i, i = 0 to 189. One record of 1532 bytes. |  | MANYPT | yes |
| `TXT` CAD STR | Text `Abc 123` at (5,10) on layer 3, magnification 3, angle 0. |  | TXT | yes |
| `TXTMAG` CAD STR | TXT at magnification 6. | TXT: size | TXTMAG | yes |
| `TXT90` CAD STR | TXT at angle 90, anchor (20,5). | TXT: angle (anchor differs too) | TXT90 | yes |
| `TXTNEG45` CAD STR | TXT at angle −45, anchor (5,25). | TXT: negative angle (anchor differs too) | TXTNEG45 | yes |
| `TXTMIR` CAD STR | TXT with `REFLECTION 1`. The text is drawn below its anchor, letters not mirrored. | TXT: reflection | TXTMIR | yes |
| `TXTHIGH` CAD STR | TXT with `HIGHTEXT 7` (base text height; default 1). The height is a header byte, not part of the text record. | TXT: base height | TXTHIGH | yes |
| `TXTSTEP` CAD STR | TXT with magnification 2.345 and angle 12.345678. | TXT: fractional size and angle | TXTSTEP | yes |
| `TXTLONG` CAD STR | A text typed as 70 characters (0123456789 seven times) at (0,10), magnification 1; 68 are stored. |  | TXTLONG | yes |
| `TXTEMPTY` CAD STR | A rectangle (2,2)-(10,6), then `TEXTSTRING` answered with Enter only and placed at (5,10): no text record is written. |  | TXTEMPTY | yes |
| `TXTJP` CAD STR | Three texts on layer 3, magnification 3: `図面テスト漢字` at (3,20), half-width kana `ｱｲｳ ｶﾀｶﾅ` at (3,12), full-width `ＡＢＣ１２３` at (3,4). |  | TXTJP | yes |
| `TXTSYM` CAD STR | Two texts on layer 3 at magnification 2: `A !"#$%&()*+,-./` at (2,15) and `B :;<=>?@[\]^_`{\|}~` at (2,5). (No apostrophe: see TXTAPOS.) |  | TXTSYM | yes |
| `REF1` CAD STR | Cell PIN: a triangle (0,0), (8,0), (2,4) on layer 4. TOP places PIN once at (15,10), scale 1, angle 0. |  | REF1 | yes |
| `REF45` CAD STR | REF1 at angle 45. | REF1: angle | REF45 | yes |
| `REFMIR` CAD STR | REF1 with `REFLECTION 1`. | REF1: reflection | REFMIR | yes |
| `REFSC` CAD STR | REF1 at scale 2.5. | REF1: scale | REFSC | yes |
| `REFNEG` CAD STR | REF1 with a typed magnification of −1.5; the program stores 1.5. | REFSC: a negative magnification | REFNEG | yes |
| `ARR` CAD STR | Array of PIN, 3 columns × 2 rows, pitch 10 and 8, at (5,5), angle 0. |  | ARR | yes |
| `ARRROT` CAD STR | ARR at angle 30. The pitches turn with the array. **The .STR agrees.** | ARR: do the pitches turn with the array | ARRROT | yes |
| `ARRMIR` CAD STR | ARR with `REFLECTION 1`, anchor (5,20). The pitches are mirrored with the array (second row below). **The .STR written by the program is wrong**: its row point is (5,−36) where it should be (5,4). | ARR: reflection (anchor differs too) | ARRMIR | yes |
| `ARRNEG` CAD STR | Array 3 × 2 of PIN at (28,16), typed with pitch −10 and −8; the program stores 10 and 8. | ARR: sign of the pitches (anchor differs too) | ARRNEG | yes |
| `ARRSC` CAD STR | ARR with magnification 0.5. On screen the pitches are not scaled. **The .STR written by the program is wrong**: it scales them (5 and 4). | ARR: scale | ARRSC | yes |
| `NEST3` CAD STR | Three levels. PIN as above. MID places PIN at (10,0) turned 90. OUTER places MID at (0,10) with reflection. TOP places OUTER at (20,5) at scale 1.5 and also PIN once at (2,2). |  | NEST3 | yes |
| `REFMISS` CAD STR | TOP places PIN at (5,5) and a cell called `NOPE`, which does not exist, at (20,10). The file is saved with the dangling name; only the anchor mark shows. |  | REFMISS | yes |
| `REFTEXT` CAD STR | Cell LABEL holds the text `UP` at (1,1), magnification 2, and a rectangle (0,0)-(8,4). TOP places it at (5,5) and again at (30,10) turned 90 with reflection. |  | REFTEXT | yes |
| `DELRECT` CAD STR | Rectangles (2,3)-(18,13) and (22,3)-(38,13) on layer 1; the second is then fetched with `GET` and dropped with `CLEAR`. The dropped rectangle stays as record type 103. | DELOPT: deleted record kept | DELRECT | yes |
| `DELOPT` CAD STR | DELRECT followed by `OPTIMIZE 1`. The inactive type-103 record is **still there**: the command file says `OPTIMIZE 1` drops the traces of deleted cells, and says nothing of objects. | DELRECT: after clean-up | DELOPT | yes |
| `DELTEXT` CAD STR | A rectangle (2,3)-(18,13) and a text `GONE` at (22,8); the text is then deleted. The dropped text stays as record type 102. |  | DELTEXT | yes |
| `DELREF` CAD STR | TOP: a rectangle (2,3)-(18,13) and a placement of PIN at (22,8); the placement is then deleted. The dropped placement stays as type 101. |  | DELREF | yes |
| `DELARR` CAD STR | TOP: a rectangle (2,3)-(18,13) and a 2×2 array of PIN at (22,8), pitch 9 and 7; the array is then deleted. The dropped array stays as type 100. |  | DELARR | yes |
| `ORDAB` CAD STR | Overlapping rectangles, (3,3)-(22,17) on layer 1 put first, then (14,9)-(34,24) on layer 4. |  | ORDAB | yes |
| `ORDBA` CAD STR | The same two put in the other order. | ORDAB: record order | ORDBA | yes |
| `NEG` CAD STR | Rectangle (−90,−60) to (−70,−50) and a path (−95,−65), (−65,−45). |  | NEG | yes |
| `BIG` CAD STR | Path from (0,0) to (2000000,1500000) and a rectangle (1000000,100000)-(1900000,600000). |  | BIG | yes |
| `HUGE` CAD STR | Path from (−2147483.648,−2147483.648) to (2147483.647,2147483.647), the manual's limits. |  | HUGE | yes |
| `SMALL` CAD STR | Rectangle (0,0)-(0.005,0.003) and a path (0.001,0.004), (0.006,0.004). |  | SMALL | yes |
| `ROUND` CAD STR | Path with vertices typed to four places: (1.0004,2.0004), (10.0005,3.0005), (20.0006,4.9999), (−0.0005,12.3456). Stored vertices: (1,2) (10.001,3.001) (20.001,5) (0,12.346) (rounded to 0.001). |  | ROUND | yes |
| `SGRID` CAD STR | BASE with `GON` and `GRID 5` (dots shown). | BASE: grid | SGRID | yes |
| `SGSCALE` CAD STR | BASE with `GSCALE 0.5`. Looks the same as BASE; header i32 at 0x14 is 500. | BASE: snap pitch (nothing to see) | SGSCALE | yes |
| `SMODES` CAD STR | REF1 with `SMOLD 0` (hide contents of placements) and `BMOLD 2` (show base marks). | REF1: display settings | SMODES | yes |
| `MANY` CAD STR | 300 rectangles 2×1 on layer 1, 20 a row: number i (0 to 299) has its lower left corner at (3×(i mod 20), 2×(i div 20)). 13800 bytes of records in seven chained blocks. |  | MANY | yes |
| `GROW` CAD STR | Cells written in turns, to show how blocks follow one another: TOP gets 60 rectangles (layer 1, 10 a row, from (0,0), steps 3 and 2), cell B gets 60 (layer 4, from (35,0)), then TOP is opened again and gets 60 more (layer 2, from (0,14)). TOP is 120 × 46 = 5520 bytes in three 2004-byte blocks, B 2760 bytes in two; the chains interleave. The second picture is cell B. |  | GROW · B | yes |
| `MIX` CAD STR | A bit of everything. PIN as above; TOP: outline area (0,0),(40,0),(40,28),(0,28) layer 1; rectangle (3,3)-(12,9) layer 2; path width 1 through (3,14),(12,14),(12,22) layer 3; 16-segment circle area centre (22,19) radius 4 layer 4; text `MIX` at (3,24) magnification 2; PIN at (28,4) turned 30; 2×2 array of PIN at (18,3), pitch 9 and 6, scale 0.5; `DASH 2`, `LFILL 2`, `DOT 3`, layer 1 not hatched; layer 1 named `FRAME`. **The .STR scales the array pitches** (see ARRSC). |  | MIX | yes |
| `DXFX` CAD STR DXF | A hand-written R12 DXF (DXFX.DXF, kept beside it) brought in with `DXFIN`: closed and open POLYLINE, SOLID, POINT, TRACE, a block of three lines inserted twice (once at scale 2, turned 90), LINE with its own colour, TEXT, layers `1`, `2`, `WALLS`. Saved as a CAD file in cell `ENTITIES` with an empty cell `SIDE`. What arrives: LINEs of the block go into `ENTITIES` as a path at block coordinates and both INSERTs become placements of a cell `TAB` that does not exist; the closed POLYLINE loses its closing side; SOLID becomes an area; POINT and TRACE are dropped; LINE colour is ignored; layers `1`, `2`, `WALLS` become 1, 2, 3 and are named with a trailing CR byte; TEXT, which has no angle, comes in at 90°, the angle of the INSERT before it. |  | DXFX | yes |
| `TXTAPOS` CAD STR | The string `AB'CD` entered at `Strings:` from a macro, at (5,10): only `CD` is stored. |  | TXTAPOS | yes |
| `DXFCR` CAD STR DXF | DXFX.DXF with CR LF line endings instead of LF (DXFCR.DXF). The result is the same, including the CR in the layer names. | DXFX: line endings (pictures and records are the same) | DXFCR | yes |

## Not here, and why

- Point, dimension, spline, freehand, solid colour fill, groups, justification, fonts, arrowheads, 3D: PC-CAD has no such thing. Its objects are rectangle, area, path, text, single placement and array.
- Deleted, copied and renamed cells: `DCELL`, `COPYCELL`, `RCELL` and `UCELL` return to the prompt without doing anything in this copy.
- Unequal x and y scale of a placement: there is one `MAGNIFY` value.
- Empty text: the program stores none (`TXTEMPTY`).
- Older file versions: the program writes only its own.
- `OUTLINES` and `KIND` change the display but are not saved in the file.
