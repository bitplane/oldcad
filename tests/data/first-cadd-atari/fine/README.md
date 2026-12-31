# First CADD 1.0 (Atari ST): finer test drawings

Made by us in the program (Generic Software's First CADD 1.0, 1985, on a mono ST in Hatari with EmuTOS), on 29 and 31 December 2026, beside the drawings one folder up (`../README.md`). The program writes two drawing formats, and each `NAME` has both: `NAME.DWG` (binary) and `NAME.TXT` (Save ASCII). Its PC-form `.DWG` (by `CONVDWG.TTP`) and `.CMP` are one folder up.

`pictures/NAME.png` is the program's screen with the `.DWG` loaded by `LD` after a restart and the drawing cleared (`ED`). All 64 opened. For all but EMPTY, CPUNUSED and CPERASE (nothing to draw; blank pictures) the loaded drawing was saved as ASCII again. It gave the same bytes as `NAME.TXT`, except: ALLKINDS, TXLINES, TXLONG, TXSPACE and TXSYMB list the same records with the definitions moved to the front (as in the `.DWG`); TXERASE lacks the unused `A`; MMLINE comes back in inches. The status line always says `SHOW.DWG`, the name typed at start: `LD` does not change it. `LD` fits the view to the drawing, so the pictures are at different zooms. A drawing that is one dashed line is shown solid by that first view, so LCHANGE's and LTYPE5's pictures are after `ZL` (whole sheet). Pictures that are alike differ only in colour or layer (mono screen), or in history (table).

Inches, origin bottom left. Layer 0, colour 1, line type 0 unless said. Coordinates were typed (`MO x,y`), not picked. "The line" below is 10,6 to 20,6, as `../LINE`. The screen is monochrome, so colours look the same.

## Numbers and lines
| Name | Contents | Pairs with |
|---|---|---|
| EMPTY | nothing drawn: a 10-byte `.DWG` | |
| NEG | line -5,-3 to 5,3 | sign bit of the floats |
| FRAC | line 0,0 to 0.5,0.015625 | zero, exponents below 1 |
| BIG | line 0.1,100 to 1000.5,12345 | large values, 0.1 (not exact in binary); columns of the `.TXT` touch |
| LAY255 | the line on layer 255 | `../LINE` |
| COL3, COL15 | the line, colour 3 and 15 | `../LINE` |
| LTYPE1, LTYPE5 | the line, line type 1 (looks solid) and 5 (dashed) | `../LINE` |
| MMLINE | 254,152.4 to 508,152.4 typed with the program set to millimetres: the line. `.TXT` in mm, `.DWG` in inches | `../LINE` (`.DWG` differs in the last byte of two floats) |
| LIMITS | the line, with the sheet limits set to 100 x 200 (`LI`) first | `../LINE`: limits are not stored |
| LAYERS2 | the line on layer 0 and 10,8 to 20,8 on layer 5 | |
| LAYHID | LAYERS2 saved with only layer 0 displayed (`DL`) | LAYERS2: same bytes |

## Other shapes
| Name | Contents | Pairs with |
|---|---|---|
| POLY3 | regular polygon, 3 sides, centre 10,10, vertex 14,10 | `../POLYGON` (6 sides) |
| POLY6UP | regular hexagon, centre 10,10, vertex 10,14 | `../POLYGON` (vertex 14,10) |
| ARC3REV | A3 through 10,14 14,10 10,10 | `../ARC3` (the same arc, points given the other way) |
| ARC0X | A3 through 14,7 15,10 14,13 (centre 10,10, radius 5): crosses 0 degrees | ARC3REV |
| ELLTILT | ellipse, major axis 6,6 to 14,14, minor 12,8 to 8,12 (tilted 45 degrees) | `../ELLIPSE` |
| ELLSKEW | ellipse, major 6,10 to 18,10, "minor" points 10,7 and 14,13 (not square to the major axis: stored as typed, drawn upright) | ELLTILT |
| CURVECL | closed curve through 4,4 8,10 12,4 16,10 4,4 (drawn as straight pieces) | `../CURVE` |

## Editing (what stays in the file)
| Name | Contents | Pairs with |
|---|---|---|
| LINES3 | three lines from x=10 to 20 at y=6, 8, 10, drawn in that order | |
| ERASE1 | LINES3, then the y=6 line erased (`LE`) | LINES3 |
| WERASE | LINES3, then the y=6 line erased by window (`WE`) | ERASE1: same bytes |
| MOVE1 | LINES3, then the y=6 line moved to y=12 (`LM`): it stays first in the file | LINES3 |
| WCHANGE | LINES3, then the y=6 and y=8 lines changed by window (`WG`) to line type 2, colour 3, layer 5 | LINES3 |
| LLAST | the line and 10,8 to 20,8, then `LL` (erase last) | `../LINE`: same bytes |
| LCHANGE | the line, then changed (`LG`) to line type 2, colour 3, layer 5 | `../LINE` |
| LCOPY | the line copied 3 times (`LC`), 2 up each time: y = 6, 8, 10, 12 | `../LINE` |
| BREAK | the line with 13..17 broken out (`LB`): two lines, the first stored from 13 to 10 | `../LINE` |
| ORIGIN | the line, then re-origin (`OR`) at 10,6: stored 0,0 to 10,0 | `../LINE` |
| MPOINT | rectangle 4,4 to 12,10, then corner 12,10 moved to 14,12 (`MP`): the other corners stay | `../RECT` |
| WSTRETCH | rectangle 4,4-12,10 and line 4,12-12,12; window 10,3-14,13 moved 2 right with line stretch: line ends at 14,12, rectangle unchanged | `../RECT` |
| WCOPY | line 4,4-6,4 and circle centre 5,5 through 5.5,5, window-copied (`WC`) twice, 6 to the right each time | |

## Components
`L1` is two lines from its reference point: 2 to the right, 1 up (drawn at 4,4; the originals erased before saving). The CP files hold the definition and one placement at 10,10.

| Name | Contents | Pairs with |
|---|---|---|
| CPL1 | scale 1, rotation 0 | |
| CPSX2 / CPSY2 | X scale 2 / Y scale 2 | CPL1 |
| CPMIRR | X scale -1 (mirrored) | CPL1 |
| CPR90 | rotation 90 degrees | CPL1 |
| CPLAY5 | placed while the current layer was 5 | CPL1 |
| CPLG | the placement changed afterwards (`LG`) to line type 2, colour 3, layer 5 | CPL1 |
| CPUNUSED | `L1` defined, never placed: not in the `.DWG` (10 bytes), but in the `.TXT` | EMPTY |
| CPERASE | `L1` placed at 10,10, then the placement erased (`LE`): the same | EMPTY, CPUNUSED |
| CPREMOVE | the line, and a component `K1` (line 2 long) placed at 10,10 and then removed (`CX`): only the line is left | `../LINE`: same bytes |
| L1.CMP | component L1 saved with `CV` (no picture) | |
| NESTED | component L2 = a placement of L1 (at 0,1 from L2's reference point) and a line 2 long; L2 placed once at 16,10 | |
| NEST3 | NESTED's L1 and L2, and L3 = one placement of L2; L3 placed once at 10,10 | NESTED |
| MEMSRC | two lines from 4,4: to 6,4 on layer 5, colour 2, line type 5; to 4,5 plain | |
| MEMATTR | MEMSRC's two lines made into component M1 (with `AL`, edit all layers, on), originals erased, M1 placed at 10,10. The member that was on layer 5 is stored on layer 0; colour and line type stay in the file, but the placing is drawn solid: the screen shows the placement's line type (compare CPLG) | MEMSRC |
| CPTEXT | component T1 = line 4,4-8,4 and the text `OK` (size 1) at 4,5, reference 4,4; placed at 14,10 | |

## Text
Font MAIN, height 1, starting at 4,10, unless said.

| Name | Contents | Pairs with |
|---|---|---|
| TXA | `A` | |
| TXSIZE2 | `A`, height 2 | TXA |
| TXAA | `AA` | TXA |
| TXSPACE | `A B` (the space is stored as a character) | TXAA |
| TXROT90 | `A`, rotation 90 | TXA |
| TXLOWER | `g` (lower case, with descender) | TXA |
| TXCOL3 | `A`, text colour 3 | TXA |
| TXLAY5 | `A` placed while the current layer was 5 | TXA |
| TXOURS | `A` in our own font OURSFONT | TXA |
| TXMOVE | `A`, then moved (`LM`) to 4,6 | TXA |
| TXERASE | `AB`, then the `A` erased (`LE`): `B` at 5,10; A's definition only in the `.TXT` | |
| TXLINES | `AB`, Return, `CD` (two lines) | |
| TXLONG | `THE QUICK BROWN FOX 0123456789`, height 0.5, at 2,10 | |
| TXSYMB | ``!"#$%&()*+-./:?@`` at 2,10 | |
| OURSFONT.FNT | our font, made with `FS`, `TD`, `TE`: one character `A`, lines 0,0 - 0.5,1 - 0.75,0 (no picture) | |

## Several things
| Name | Contents |
|---|---|
| ALLKINDS | point 2,2; line 4,2-10,2; rectangle 12,2-18,6; pentagon centre 6,8 vertex 8,8; circle centre 12,9 through 14,9; arc 16,9 18,11 20,9; ellipse axes 22,4-30,4 and 26,2-26,6; curve 4,14 8,18 12,14 16,18; component L1 (as above) at 26,12; text `ALL` height 2 at 20,14 |
| MANY | 303 objects: a line 1,1-2,1, a circle centre 8,1.5 through 8.3,1.5 and a rectangle 15,1-15.5,1.4, each copied 100 times (`LC`), 0.2 right and 0.2 up each time |

## Checks
`python3 -I ../../notes/tools/check_fine.py .` compares every `.DWG` (by `read_fcadd.py`) with its `.TXT` and with the numbers above: 64 drawings, no differences. Known differences it allows for: the `.TXT` has only three of an ellipse's four points; it keeps definitions that nothing uses (CPUNUSED, CPERASE, TXERASE); it lists definitions where they were made, the `.DWG` puts them first; MMLINE's is in millimetres. See `../../notes/format.md`.

## Not here
The program has no dimensions, hatching, fills, line widths, text justification or slant, groups, or named or locked layers. Not made: the other printer outputs (`PD`), a second font size in one string, and accented letters (not tried). Removing with `CX` a component whose placement is on another layer than the current one breaks the program (it then saves 10-byte files until restarted), so that file is not kept.
