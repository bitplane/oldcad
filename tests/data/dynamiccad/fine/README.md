# DynamicCAD Rev 2.10 (Amiga, Drafting Dynamics, 1986): fine test drawings

95 drawings, each one thing, made in the program on an emulated A1200 (Kickstart 3.1) with keys and the pointer. Each has its `.drw` (geometry), `.dbm` (settings) and `.pic` (the program's own Save Screen of the file after a restart, IFF ILBM; as PNG in `pictures/`). `resaved/` holds the `.drw` that the program wrote after opening each file again: the same records, possibly in another order.

Positions are column,row in major divisions (4 basic grids, 0.25 inch at unit size 625), rows downward. The records column shows what was saved after the leading empty `N1 V1` groups, cut short if long. The names of settings pairs start with `set-`; compare their `.dbm` with that of `line-base`. Pictures that are the same on purpose: the settings that do not change the screen match line-base; the blank ones are other levels and the all-deleted drawing; the three weight hatches match hatch-fourth.

Not here: plotter and printer output (needs a device), net lists (the two in `../` are empty: extraction found nothing), a group moved to another level (the G-menu's V changed nothing in our tries), a library or drawing written by another release, mirroring, scaling and turning of symbols (the program offers no such command; only L F +/- turns a line), ellipses, splines and fills (none in the program). The earlier set in `../` has doglegs, transitions, custom pseudos, isometric planes and circuits.

| File | What is in it | Pair / what differs | Saved records | Picture | Opened again |
|---|---|---|---|---|---|
| `line-base` | solid line, typed points (8,8) to (20,8), level 1 | base for most pairs | `N8 8L20:8 C9` | png | yes |
| `line-reversed` | same line clicked right to left | line-base: end order | `N8 20L8:8 C9` | png | yes |
| `line-vertical` | (12,6) to (12,18) | line-base | `N6 12L12:18 C9` | png | yes |
| `line-diagonal` | (8,8) to (20,14) | line-base | `N8 8L20:14 C9` | png | yes |
| `line-dash4` | E D: 4-unit dashes | line-base: opcode D | `N8 8D20:8 C9` | png | yes |
| `line-dash2` | E C: 2-unit dashes | line-base: opcode E | `N8 8E20:8 C9` | png | yes |
| `line-two` | two parallel lines | line-base: a second record | `N8 8L20:8 C9 N12 8L20:12` | png | yes |
| `polyline-open` | E T, three segments | stored as separate lines | `N8 8L20:8 C9 N8 20L20:14 N14 20L14:18` | png | yes |
| `polyline-closed` | E T back to its start (rectangle) | polyline-open | `N8 8L20:8 C9 N8 20L20:16 N16 20L8:16 N16 8L8:8` | png | yes |
| `corner-base` | two lines meeting at (14,8) | base of the corner edits | `N8 8L14:8 C9 N8 14L14:14` | png | yes |
| `corner-m` | L on the top line, pointer moved to (18,11), M: nearest end moves | corner-base | `N8 C9 N8 14L14:14 V1 N8 V1 N11 18L8:8` | png | yes |
| `corner-j` | same with J: end moves, joined line is carried along parallel | corner-base, corner-m | `N8 C9 N8 V1 N8 V1 N11 18L8:8 N11 18L18:17` | png | yes |
| `corner-k` | same with K: the corner moves, both lines stay joined | corner-base, corner-m | `N8 C9 N8 V1 N8 V1 N11 18L8:8 N11 18L14:14` | png | yes |
| `line-split` | L on line-base with pointer at (14,14), L: split into two at the pointer | line-base | `N8 V1 N8 8L14:14 N14 14L20:8` | png | yes |
| `line-deleted` | two lines, one deleted (an N record stays) | line-two | `N8 N12 8L20:12` | png | yes |
| `line-all-deleted` | the only line deleted (only an N record stays) | line-base | `N8` | png | yes |
| `turn30` | L F + 30 Return, Return: copy turned 30 degrees counterclockwise about the nearer end | line-base | `N8 8L20:8 N8 8L18.:2` | png | yes |
| `turn30-arc` | same, A: with the arc between them | turn30 | `N8 8L20:8 N8 8L18.:2 N2 18.R20:8R8:8` | png | yes |
| `turn-minus90` | L F - 90, pointer near the right end; new end is at row -3, saved as 65533; the first line is rewritten from the pivot end | turn30 | `N8 V1 N8 20L8:8 N8 20L20:65533` | png | yes |
| `arc-quarter` | E R start (20,12), second (14,6), center (14,12): three quarters, clockwise on screen | base of arcs | `N12 20R14:6R14:12` | png | yes |
| `arc-quarter-swapped` | start and second point swapped: one quarter | arc-quarter | `N6 14R20:12R14:12` | png | yes |
| `arc-half` | start (20,12), second (8,12), center (14,12) | arc-quarter | `N12 20R8:12R14:12` | png | yes |
| `arc-across-0` | start (18,8), second (18,16), center (14,12): crosses 0 degrees | arc-half | `N8 18R18:16R14:12` | png | yes |
| `arc-circle` | start = second: full circle, center (14,12) | arc-quarter | `N12 20R20:12R14:12` | png | yes |
| `arc-big-small` | two concentric circles | arc-circle | `N14 24R24:14R16:14 N14 18R18:14R16:14` | png | yes |
| `arc-deleted` | a line, a circle drawn then deleted | line-base | `N8 8L20:8 N14` | png | yes |
| `text-left` | E A "DYNAMIC" | base of text | `N12 16ADYNAMIC` | png | yes |
| `text-center` | E F | text-left: code F | `N12 16FDYNAMIC` | png | yes |
| `text-right` | E J | text-left: code J | `N12 16JDYNAMIC` | png | yes |
| `text-up-bottom` | E B vertical | text-left: code B | `N14 15.BDYNAMIC` | png | yes |
| `text-up-center` | E G vertical | text-up-bottom: code G | `N14 15.GDYNAMIC` | png | yes |
| `text-up-top` | E K vertical | text-up-bottom: code K | `N14 15.KDYNAMIC` | png | yes |
| `text-size80` | Alpha Size 80, then E A. C8 follows the label, so reopened it draws at 140 (same picture as text-size200) | text-size200 | `N12 12ASIZE TEXT 123 C8` | png | yes |
| `text-size200` | Alpha Size 200, then E A. C3 follows the label; reopened it draws at 140 | text-size80: case code | `N12 12ASIZE TEXT 123 C3` | png | yes |
| `text-lowercase` | Alpha Size "140 Lower case", typed "Lower Case abc XYZ" | text-size80 | `N12 12ALOWER CASE ABC XYZ C4` | png | yes |
| `text-reverse` | Alpha Size "150 Reverse Lettering" | text-size80 | `N12 16AREVERSE 123 C5` | png | yes |
| `text-nonprint` | a line, then Alpha Size NON-PRINT text | line-base | `N8 8L20:8 C9 N12 12ANOT PRINTED C7` | png | yes |
| `text-all-sizes` | six labels typed at 80 100 120 140 175 200. Reopened, each draws at the size of the C record before it: 140 80 100 120 140 175 | case codes side by side | `N6 10ASIZE 80 C8 N9 10ASIZE 100 C0 N12 10ASIZE 120 C1 N15 10ASIZE 1...` | png | yes |
| `text-punctuation` | three rows of punctuation, O and 0. The middle row (: ; < = > ? [ \ ] ^ _ ` { } ~ and bar) draws as long lines, not letters; a typed @ was not accepted |  | `N8 8A!"#$%&'()*+,-./ N11 8A:;<=>?[\]^_`{\|}~ N14 8AO0 O0 0123456789` | png | yes |
| `text-long` | 54-character label |  | `N10 6ATHE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789` | png | yes |
| `text-one-char` | one letter |  | `N12 12AA` | png | yes |
| `text-spaces` | two leading and two trailing spaces | text-one-char | `N12 12A  TWO SPACES` | png | yes |
| `text-moved` | A then M: label moved to (20,16); an N record stays |  | `N12 V1 N16 20AMOVE ME` | png | yes |
| `text-deleted` | two labels, one deleted |  | `N12 N16 12AKEPT` | png | yes |
| `sym-one` | E S E G at (14,12) | base of symbols | `N12 14SEG` | png | yes |
| `sym-moved` | S then M: moved to (22,16) | sym-one | `N12 V1 N16 22SEG` | png | yes |
| `sym-repeat` | EG, then E Z twice | sym-one | `N12 10SEG N12 16SEG N12 22SEG` | png | yes |
| `sym-arrows` | E S with SB ZB SG SC, each labelled: only ZB (arrowhead) has a pattern |  | `N12 10SSB N15 10ASB N12 16SZB N15 16AZB N12 22SSG N15 22ASG N12 28S...` | png | yes |
| `sym-sheet-e` | symbols EA to EM, each labelled |  | `N6 8SEA N7 8AEA N6 12SEB N7 12AEB N6 16SEC N7 16AEC N6 20SED N7 20A...` | png | yes |
| `sym-sheet-s` | codes SA to SM, each labelled: none has a pattern, the records are still saved |  | `N6 8SSA N7 8ASA N6 12SSB N7 12ASB N6 16SSC N7 16ASC N6 20SSD N7 20A...` | png | yes |
| `pseudo-one` | OUTLET from ARCH1.LIB at (14,12). A second placement at (3,3.5) came from the click in the library requester | base of pseudos | `(definitions) N12 14POUTLET N3 3/POUTLET` | png | yes |
| `pseudo-twice` | OUTLET at (14,12) and (22,12). A second placement at (3,3.5) came from the click in the library requester | pseudo-one: one definition, two references | `(definitions) N12 14POUTLET N3 3/POUTLET N12 22POUTLET` | png | yes |
| `pseudo-moved` | OUTLET moved with P M to (22,16). A second placement at (3,3.5) came from the click in the library requester | pseudo-one | `(definitions) N12 N3 3/POUTLET V1 N16 22POUTLET` | png | yes |
| `pseudo-deleted` | a line; OUTLET at (14,12) placed then deleted, definition stays. A second placement at (3,3.5) came from the click in the library requester | line-base, pseudo-one | `(definitions) N8 8L20:8 N12 N3 3/POUTLET` | png | yes |
| `pseudo-sink` | SINK from ARCH1.LIB (lines and arcs in its definition). A second placement at (3,3.5) came from the click in the library requester |  | `(definitions) N12 16PSINK N3 3/PSINK` | png | yes |
| `pseudo-fields` | RES1?7?8?R9?47K from MISC.LIB | pseudo-fields-blank | `(definitions) N12 14PRES1?7?8?R9?47K` | png | yes |
| `pseudo-fields-blank` | RES1 without fields at (14,12). A second placement at (3,3.5) came from the click in the library requester | pseudo-fields | `(definitions) N12 14PRES1 N2 3/PRES1` | png | yes |
| `group-base` | symbol EG and two lines | base of group edits | `N10 12SEG C9 N10 12L18:10 N10 18L18:14` | png | yes |
| `group-moved` | G G S M: moved so the symbol is at (22,16) | group-base | `N10 N10 N10 V1 N16 22SEG V1 N16 22L28:16 V1 N16 28L28:20` | png | yes |
| `group-repeated` | G G S R: copied | group-base, group-moved | `N10 12SEG N10 12L18:10 N10 18L18:14 V1 N16 22SEG V1 N16 22L28:16 V1...` | png | yes |
| `group-deleted` | group and one line outside it; G G D | group-base | `N10 N10 N10 N8 24L30:8` | png | yes |
| `hatch-left` | rectangle, G G F E L M: every grid, weight M | base of hatches | `N10 13/L29:10/ N10 29/L29:23/ N23 29/L13:23/ N23 13/L13:10/ N10 28;...` | png | yes |
| `hatch-right` | F E R M | hatch-left: direction | `N10 13/L29:10/ N10 29/L29:23/ N23 29/L13:23/ N23 13/L13:10/ N10 13,...` | png | yes |
| `hatch-second` | F S L M: every second grid | hatch-left | `N10 13/L29:10/ N10 29/L29:23/ N23 29/L13:23/ N23 13/L13:10/ N10 28....` | png | yes |
| `hatch-fourth` | F F L M: every fourth | hatch-left | `N10 13/L29:10/ N10 29/L29:23/ N23 29/L13:23/ N23 13/L13:10/ N10 28/...` | png | yes |
| `hatch-weight-n` | F F L N; the screen draws every weight alike | hatch-fourth: weight | `N10 13/L29:10/ N10 29/L29:23/ N23 29/L13:23/ N23 13/L13:10/ N10 28/...` | png | yes |
| `hatch-weight-o` | F F L O | hatch-fourth: weight | `N10 13/L29:10/ N10 29/L29:23/ N23 29/L13:23/ N23 13/L13:10/ N10 28/...` | png | yes |
| `hatch-weight-p` | F F L P: P is stored with no prefix | hatch-fourth: weight | `N10 13/L29:10/ N10 29/L29:23/ N23 29/L13:23/ N23 13/L13:10/ N10 28/...` | png | yes |
| `dim-vertical` | line (14,8)-(14,18), L F V at column 9, C, C (computed) | dims in ../ | `N8 14L14:18 C9 N18 13.L8:18 N8 13.L8:8 N13 8.G2.5 N18 9SGB N8 9SCB ...` | png | yes |
| `dim-typed` | horizontal dimension with typed text "12 MM" | dim-vertical | `N14 10L22:14 C9 N13 10/L10:9 N13 22/L22:9 N10 16F12 MM N10 10SDB N1...` | png | yes |
| `dim-at-pointer` | Return instead of C: text placed at the pointer | dim-typed | `N14 10L22:14 C9 N13 10/L10:9 N13 22/L22:9 N10 13F3.0 N10 10SDB N10 ...` | png | yes |
| `level-2` | line-base entered on level 2; the saved entry level is 1, so the picture is blank | line-base: V record | `V2 N8 8L20:8 V1` | png | yes |
| `level-5` | level 5; picture blank for the same reason | level-2 | `V5 N8 8L20:8 C9 V1` | png | yes |
| `level-1005` | level 1005; picture blank | level-2 | `V1005 N8 8L20:8 C9 V1` | png | yes |
| `level-9999` | level 9999; picture blank | level-2 | `V9999 N8 8L20:8 C9 V1` | png | yes |
| `level-mixed` | lines and labels on levels 1 2 3 1001 2001 3001; the picture shows level 1 only |  | `V1 N6 8L20:6 C9 N6 22AV1 V2 N9 8L20:9 N9 22AV2 V3 N12 8L20:12 N12 2...` | png | yes |
| `level-display-1` | lines on 1 and 2, display level 1 saved: the level 2 line is hidden | .dbm only differs for display | `N8 8L20:8 C9 V2 N12 8L20:12 V1` | png | yes |
| `set-unit500` | line-base, unit size 500 | line-base .dbm line 6 | `N8 8L20:8 C9` | png | yes |
| `set-weights` | line weights P M N O = 111 222 333 444 | .dbm lines 11-14 | `N8 8L20:8 C9` | png | yes |
| `set-third-off` | "Third Line showing" off | .dbm line 10 | `N8 8L20:8 C9` | png | yes |
| `set-inches` | Inches selected | .dbm line 8 | `N8 8L20:8 C9` | png | yes |
| `set-metric` | Metric selected | .dbm line 9 | `N8 8L20:8 C9` | png | yes |
| `set-grid-unit` | grid snap every grid; points saved on quarter positions | .dbm line 19 = 65535 | `N8 8^L20:8^ C9` | png | yes |
| `set-grid-16` | grid snap every 16th grid | .dbm line 19 = 65520 | `N8 8/L20:12/ C9` | png | yes |
| `set-linesnap-hv` | horizontal and vertical only | .dbm line 20 | `N8 8L20:8 C9` | png | yes |
| `set-slash-zero` | slash number zero instead of letter O | .dbm line 21 | `N8 8L20:8 C9` | png | yes |
| `set-alpha200` | Alpha Size 200, one label | .dbm line 22 = 3 | `N12 12AALPHA 200 C3` | png | yes |
| `set-view66` | view 66 percent | .dbm line 15 | `N8 8L20:8 C9` | png | yes |
| `set-ratio2` | alpha/numeric ratio 2 | .dbm line 7 | `N12 12ARATIO 2 123 C9` | png | yes |
| `set-position` | view at row 5, column 3 | .dbm lines 17, 18 | `N8 8L20:8 C9` | png | yes |
| `set-iso-off` | Isometric Presentation off | .dbm line 43 = 0 | `N8 8L20:8 C9` | png | yes |
| `set-lines-hidden` | Show Lines off when saved; the reopened picture still draws the line | .dbm line 42 = 1 | `N8 8L20:8 C9 N12 12ALINES OFF` | png | yes |
| `far-position` | view at row 501, column 700, two lines there | large coordinates | `N508 708L720:508 C9 N512 708L720:516` | png | yes |
| `everything` | line, dashes, rectangle, arcs, label, symbol, pseudo, level 2 line |  | `(definitions) N8 8L20:8 C9 N10 8D20:10 N6 24L32:6 N6 32L32:10 N10 3...` | png | yes |
| `many` | 60 lines and arcs plus 12 labels |  | `N5 6L6:10 N5 7L7:10 N5 8L8:10 N5 9L9:10 N5 10L10:10 N5 11L11:10 N5 ...` | png | yes, not saved again |
