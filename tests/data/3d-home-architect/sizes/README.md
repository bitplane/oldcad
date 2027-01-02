# Room sizes, 3D Home Architect 1.1 (Broderbund 1993; program by Advanced Relational Technology)

Six pairs of plans, each saved with the room sizes shown (`..SZ`) and hidden (`..NO`), made in
the program under Windows 3.1 in DOSBox-X, January 2027. Lengths are inches, y up.

**Where the program writes it.** The size itself is not stored: the program works it out from the
walls each time. The file holds only the switch: byte `0x0F3`, bit `0x20`. It is `0x63` in every
`..SZ` file and `0x43` in every `..NO` file, and apart from the file's own name in the stored path
that is the only byte that differs within a pair. Details in `../../notes/format.md`.

**How.** `Options > Show Items`: **Room Labels** ticked, then **Size** ticked for `..SZ` and unticked
for `..NO`. A room shows a size only if it has a name: a new rectangle with no name showed nothing
with both boxes ticked (not saved). Names were picked in **Room Specification** (double-click the
floor with the arrow). Walls are 4" Std Walls, dragged with the mouse, so no lengths were typed;
the numbers below are read from the files. Snap unit 1" except in the FRAC pair.

| files | what was set | walls (centrelines) | window shows (SZ; NO has the name only) |
|---|---|---|---|
| `RECTSZ` `RECTNO` | new plan, four walls, Room Name `Kitchen` | 244 x 122, from (-121,61) to (123,-61) | KITCHEN, `20' x 9'10` |
| `LSZ` `LNO` | new plan, six walls in an L, name `Living` | (-121,61) (123,61) (123,0) (1,0) (1,-61) (-121,-61) | LIVING, `20' x 9'10`: the overall inside extents of the L |
| `TWOSZ` `TWONO` | new plan, rectangle and a middle wall, names `Dining`, `Family` | 244 x 122, partition at x = 1 | `9'10 x 9'10` in both rooms |
| `TINYSZ` `TINYNO` | new plan, four walls, name `Nook` | 29 x 29, from (-14,15) to (15,-14) | NOOK, `2'1 x 2'1`; smaller lettering (height 5.0) |
| `NAMESZ` `NAMENO` | `RECTSZ` opened again, label double-clicked, **Edit Text** changed from `KITCHEN` to `SEWING` Ctrl+Return `ROOM` | as RECT | two lines, `20' x 9'10` under them |
| `FRACSZ` `FRACNO` | new plan, **Options > Dimensions Setup > Wall & Opening Snap Unit: Unrestricted**, name `Kitchen` | 237.061 x 116.913 | `19'5 x 9'5`: whole inches (inside is 233.061 x 112.913) |

All files are `NAME.PL1`. All 12 were opened again after restarting the emulator, with the name in the
title bar; none was saved again, and the files are byte for byte the ones saved before.

## Pictures

`pictures/NAME.PL1.png` is the whole screen (800 x 600) just after opening, about 2.16 px per inch.
`pictures/NAME.PL1-zoom.png` is the same after the Zoom tool was dragged round the writing:

| pictures | box dragged (screen px) | px per inch |
|---|---|---|
| RECT, NAME | (272,235)-(512,335) | 6.95 |
| L | (272,222)-(512,322) | 6.95 |
| TWO | (190,232)-(590,332) | 4.17 |
| TINY | (354,240)-(434,300) | 15.9 |
| FRAC | (272,232)-(512,332) | 6.95 |

## Height and place of the writing

Measured on the zoomed pictures from the text record's point (the name's anchor), in inches, ±0.3.
`H` is the character height stored in the name's record.

| plan | H | name: top, bottom below anchor | size line: top, bottom below anchor | size digits high |
|---|---|---|---|---|
| RECT, L, FRAC | 7.5 | 1.6, 9.3 | 18.6, 24.4 | 5.8 |
| TWO | 7.5 | 1.8, 9.0 | 18.8, 24.6 | 5.8 |
| TINY | 5.0 | 1.4, 6.5 | 12.6, 16.6 | 4.0 |
| NAME (two lines) | 7.5 | 1.6 to 9.3 and 13.1 to 20.8 | 30.1, 35.9 | 5.8 |

So the anchor is the middle of the top of the name, the capitals are about H high, and the size line
is centred under the anchor, starting about 2.5 H below it (one more line, 11.5", for a two-line
name). The lines of a two-line name are aligned on the left. In TINY the size line blanks the walls
behind it.

## Also to know

- After a plan is opened again the window also shows **LIVING AREA** under the plan (in FRAC, part
  of `202 sq ft` is visible too). Only `NAMESZ` and `NAMENO` have that text in the file, because they
  were saved after reopening, which also added a second room record (name 0, negative area).
  So they differ from `RECTSZ` in that as well as in the name.
- Not in this set: **Area**. Ticking it unticks Size (`0x0F3` became `0x53`), and the room showed
  `217 sq ft` in place of the size. Unticking Room Labels cleared bit `0x04` of byte `0x0F2`
  (`0xB4` to `0xB0`), hid names, sizes and LIVING AREA, and left the Size bit set.
