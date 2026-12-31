# Fine-grained test drawings: Drafix 1.00 for the Atari ST (Foresight Resources)

Made in Drafix from blank drawings under Hatari 2.6.1 with EmuTOS 1.3, monochrome, inches unless said.
The first table's positions were picked on the 0.125" grid, the second table's were typed (Coord mode). Values are as `../../notes/read_drafix.py` reads them. A line is stored with its **second**
point first. No individual programmers are known; the files name Foresight Resources.

All 80 drawings were loaded again in Drafix after a restart, with the name checked at the Save prompt;
each `.png` is the program's own picture of that. Each `.ASC` is the export of the same drawing by DFXPORT
1.00c, the program's own converter. The reader agrees with the exports on every item (the exports do not keep
the group and mask lists). `ELLF.SYM` is a symbol file (File > Symbol > Save, the two lines of LSHAPE, base
(0, 0)); Drafix wrote its name as `ellf`, one stray byte, `.sym`.

## Settings, shapes and notes picked on the grid

| File | Export and picture | Contents (compare the pairs) |
| --- | --- | --- |
| L1 | ASC · picture | one line (-4.125, 2)-(2, 2), pen 1, layer 0, solid |
| B1 | ASC · picture | one open-outline box (-4.125, -1)-(2, -3); poly fields 22, 111, 10 |
| B1F | ASC · picture | as B1 but filled: fields 22, 111, 11 |
| B1L1 | ASC · picture | box, then line drawn: line stored first |
| L1B1 | ASC · picture | line of L1, then box of B1 drawn: box stored first |
| B2 | ASC · picture | B1 plus a second box (3, -1)-(6, -3), drawn second, stored first |
| PHEX | ASC · picture | Poly > Hexagon, centre (0, 0), vertex (2, 0); fields 22, 171, 10 |
| PELL | ASC · picture | Ellipse centred (0, 0), half axes 3 and 2, stored as 24 points; fields 22, 231, 10 |
| F0 | ASC · picture | one line (-3, 2)-(2, 2) |
| FMASK | ASC · picture | F0 with the line masked: it is in the third item list, so the picture is blank |
| FGROUP | ASC · picture | F0 with the line grouped: second item list (drawn thick) |
| FCOPY | ASC · picture | then Copy > Move of the group, 2.125 down: original in the normal list, copy at y -0.125 in the group list |
| FCLEAR | ASC · picture | then Group > Clear: both in the normal list |
| S0 | ASC · picture | the line of F0, as a settings baseline |
| S0B | ASC · picture | S0 saved again, nothing changed: shows which header bytes vary by themselves |
| SPEN | ASC · picture | current pen 2. Project fields: draftsman NUM, number REV, revision DRF |
| SLT | ASC · picture | SPEN then current linetype 2 |
| SBASE | ASC · picture | second baseline; title TTL, project PRJ, company COM, draftsman FOURTH, number FIFTH, revision SIXTH |
| SLAY | ASC · picture | SBASE then current layer 3 |
| SLNAME | ASC · picture | SLAY then layer 3 named WALLS |
| SMM | ASC · picture | SLNAME then Params > Units > Linear > Millimeters |
| SSCALE | ASC · picture | SMM then Params > Scale 1 : 4 |
| SFONT | ASC · picture | SSCALE then current font Gothic Bold (7). Drawing is at 1:4 |
| LN0 | ASC · picture | line, no names |
| LN1 | ASC · picture | LN0 plus layer 3 = WALLS |
| LN2 | ASC · picture | LN1 plus layer 17 = DOORS |
| LN3 | ASC · picture | LN2 plus layer range 1 (16-31) = UPPER |
| PJ0 | ASC · picture | line, project fields at their defaults |
| PJ1 | ASC · picture | PJ0 with all six typed: TITLE ONE, PROJECT TWO, COMPANY THREE, DRAFTER FOUR, NUMBER 5, REV 6. The company field reads `COMPANY THREEources`: the end of the old text stayed |
| NTL | ASC · picture | note `ABC`, Block, height 0.5, left, at (-3, 0) |
| NTC | ASC · picture | centred; stored at (-3.414, -0.25). The y differs from NTL too: probably the click, so not a pure pair in y |
| NTR | ASC · picture | right side; stored at (-3.829, 0) |
| NT2 | ASC · picture | left, two lines `ABC` / `DE` |
| NTF | ASC · picture | NTL in font Gothic Bold (record says font 7). The picture looks like NTL: the program shows all notes in one face in its Fast font mode |

## Typed positions

| File | Export and picture | Contents (compare the pairs) |
| --- | --- | --- |
| EMPTY | ASC · picture | after Erase > All: no items (and no symbol definitions, although one existed before) |
| LT0 | ASC · picture | line (-3, 1)-(3, 1), pen 1, layer 0, linetype 0 Solid. Base of LT, PEN and LAY3 |
| LT1 | ASC · picture | LT0 in linetype 1, Short dash |
| LT2 | ASC · picture | LT0 in linetype 2, Long dash |
| LT3 | ASC · picture | LT0 in linetype 3, Centerline |
| LT4 | ASC · picture | LT0 in linetype 4, Phantom |
| LT5 | ASC · picture | LT0 in linetype 5, Dotted |
| LT6 | ASC · picture | LT0 in linetype 6, Divided |
| LT7 | ASC · picture | LT0 in linetype 7, Border |
| PEN0 | ASC · picture | LT0 in pen 0 (White: the picture is blank, as it should be) |
| PEN5 | ASC · picture | LT0 in pen 5 |
| PEN15 | ASC · picture | LT0 in pen 15 |
| LAY3 | ASC · picture | LT0 on layer 3 |
| LAY30 | ASC · picture | two lines: (-3, 1)-(3, 1) on layer 3 and (-3, -1)-(3, -1) on layer 0 |
| LAYHID | ASC · picture | LAY30 after Mask > Layer on layer 3: that line moves to the third (masked) list |
| MK0 | ASC · picture | one point marker 0 (Cross +) at (2, 1), size 0.125, angle 0. Base of the MK files |
| MKBOX | ASC · picture | MK0 with marker 2 (Box) |
| MKSIZE | ASC · picture | MK0 with size 0.5 |
| MKANG | ASC · picture | MKSIZE with angle 45 degrees |
| MKALL | ASC · picture | all 23 markers, size 0.5: marker k at (-5+2*(k mod 6), 3-2*(k div 6)), k = 0..22 |
| CIRC | ASC · picture | circle, centre (1, 0.5), radius 2 (2ptCir: centre, then (3, 0.5)) |
| ARC | ASC · picture | 3ptArc from (3, 0) to (0, 3) through (2.121, 2.121): anticlockwise quarter, radius 3.001 |
| ARCCW | ASC · picture | ARC with start and end swapped: same arc, start 90 degrees, sweep -90 |
| ARC0 | ASC · picture | 3ptArc from (2.121, -2.121) to (2.121, 2.121) through (3, 0): crosses 0 degrees (start 315, sweep 90) |
| NUM10 | ASC · picture | line (-10, -6)-(10, 6), ends off the 17 x 11 sheet (much farther off crashes the program) |
| NUMTINY | ASC · picture | line (0.001, -0.001)-(-0.0025, 0.0033); too small to see |
| TWO | ASC · picture | two lines, (-3, 2)-(2, 2) then (-3, -1)-(2, -1) |
| ERASE1 | ASC · picture | TWO then Erase > Last: the second line is gone from the file |
| NTBASE | ASC · picture | note `ABC` at (-3, 0), height 0.5, angle 0, Block. Base of the NT files below (NTL is the same made earlier) |
| NTSIZE | ASC · picture | NTBASE with height 1 |
| NTANG | ASC · picture | NTBASE at 30 degrees |
| NTLOWER | ASC · picture | note `abc xyz 123` at (-3, 0), height 0.5 |
| NTPUNC | ASC · picture | note `!"#$%&()*+,./:;=?@[]^?{}~` at (-3, 0), height 0.5 |
| NTLONG | ASC · picture | note of 54 characters, `THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789`, at (-6, 0) |
| LSHAPE | ASC · picture | two lines (0, 0)-(1, 0) and (0, 0)-(0, 0.5). They lie on the origin cross, which the screen draws inverted, so little shows |
| SYDEF | ASC · picture | LSHAPE made into an indrawing symbol (Use Visible, base (0, 0), typed name `ell`): one definition, one insert at (0, 0), the two lines still there |
| SYM1 | ASC · picture | SYDEF plus an insert at (2, 1), scale 1, angle 0 |
| SYM2 | ASC · picture | SYM1 plus an insert at (-3, -2) |
| SYMANG | ASC · picture | SYM2 plus an insert at (3, -2) turned 90 degrees |
| SYMSC | ASC · picture | SYMANG plus an insert at (-3, 2), scale 2 |
| SYMNEST | ASC · picture | SYMSC saved as a second symbol `pair` (Use Visible, base (0, 0)): its definition holds 5 inserts of `ell` and 2 lines; one insert of `pair` added at (0, 0) |
| SYMM0 | ASC · picture | indrawing symbol `ell`, its insert at (0, 0), the two lines, and one more insert at (2, 1) scale 2 |
| SYMMIR | ASC · picture | SYMM0 then Copy > Mirror > All about the line (0, -3)-(0, 3), Copy. Lines are mirrored; each insert is copied with 180 degrees added to its angle and is not flipped, at (-2, 1) and (0, 0) |
| SYMDISK | ASC · picture | empty drawing, symbol file ELLF.SYM inserted from disk at (2, 1): one definition, one insert |
| MIXED | ASC · picture | note `MIXED` h 0.5 at (2, 3); marker 5 at (1, 3); line (-6, 3)-(-2, 3); line (-6, 2)-(-2, 2) pen 5 linetype 2 layer 3; circle (-4, -1) r 1; 3ptArc from (3, -3) to (0, 0) through (2.121, -0.879) |
| MANY256 | ASC · picture | 256 lines 0.25 long in a 16 x 16 grid: from (-6+0.5i, 4-0.5j) to (-5.75+0.5i, 4-0.5j) |

## Not here

Slides (`../LINES.PIC`), more symbol files (`../VALVE.SYM`, `../LINES.SYM`), dimensions and hatches (`../DIMS.DWG`,
`../DIMS2.DWG`, `../HATCH.DWG`, `../HATCH2.DWG`: they are stored as plain lines, markers and notes), Path polys
(`../SHAPES.DWG`). Not tried: uneven symbol scale (the program has one factor only), accented text, plot output
(Plot Start gave nothing in this emulator), grid, colour and dimension settings (no trace seen in the file).
Drafix 1 has no 3D, attributes, line width or other drawing formats.
