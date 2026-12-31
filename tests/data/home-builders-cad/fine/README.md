# Home Builders CAD 2.0 (Dale Scott-Morris): fine test drawings

Made 29 and 31 December 2026 with Home Builders CAD 2.0 in FS-UAE 3.2.35 (A1200, Kickstart 3.1,
Workbench 3.1). Each project is four files (`NAME.COORDINATES`, `.TYPES`, `.CUSTOM`, `.TEXT`); keep
them together. The program writes no other drawing format (no DXF or plot file).

Positions: "10,10" is the point picked at X 10 ft, Y 10 ft (X right, Y down). 720 units = 1 ft, so
10,10 is stored as 7200,7200 or 7201,7201 (the odd unit comes from the view origin of the session;
rectangles often end at 14341 for 20 ft, a screen-pixel step). Unless said otherwise: 50 ft view,
home position, current height 0, the program's default heights. Numbers in brackets are the menu's
part codes, which are column 1 of the file. Where a file came from "open w35, change, Save As",
its wall is byte for byte the w35 wall.

`NAME.png` is the program's screen after a restart of the program (or Project > Clear) and
Project > Open of that project. "Opened again" says what saving the opened project under another
name gave: `yes` means all four files came out identical.

Not covered: other wall coverings, floor coverings, lumber sizes, window and door sizes (one or a
few of each family are here); kitchen items other than counter and stove; breaker box, sinks other
than kitchen, plumbing and drain lines; 1, 5 and 8 steps; deck steps and angle rail; free-form pad and
deck (the free-form pad is in `../triangle-pad`); Define Foundation (block, brick); side elevations;
non-ASCII labels. Estimates and reports are not drawings and are left out.

Reader: `../../tools/read_hbc.py` (`--describe` names each row). `../../tools/fine/check.py` compares
every project here with the positions picked: 78 read, 0 differences. Format notes:
`../../notes/format.md`. The scripts that drove the program are in `../../tools/fine/`.

| Name | Contents | Differs from | Picture | Opened again |
| --- | --- | --- | --- | --- |
| empty | nothing drawn: three empty files and `.TYPES` |  | empty.png | yes |
| w35 | 3 1/2" wall (10), 10,10 to 20,10 |  | w35.png | yes |
| w35rev | the same wall picked right to left; same bytes | w35: pick order | w35rev.png | yes |
| w35vert | 3 1/2" wall 10,10 to 10,20 (code 15) | w35: direction | w35vert.png | yes |
| w6 | 6" wall 10,10 to 20,10 (30) | w35: thickness | w6.png | yes |
| w6vert | 6" wall 10,10 to 10,20 (35) | w35vert: thickness | w6vert.png | yes |
| a35 | 3 1/2" angle wall 10,10 to 20,20 (20) |  | a35.png | yes |
| a35b | angle wall 10,10 to 20,15 | a35: angle | a35b.png | yes |
| a35c | angle wall 10,20 to 20,10 | a35: rising | a35c.png | yes |
| a6 | 6" angle wall 10,10 to 20,20 (40) | a35: thickness | a6.png | yes |
| fourwall | Make Four Walls, corners 10,10 and 20,20: rows 10,15,10,15 |  | fourwall.png | yes |
| high | 3 1/2" wall 10,10 to 20,10 at current height 120 in; picture is the view 110-221 in | w35: height | high.png | yes |
| ceilh | the same wall with ceiling height 107 in | w35: ceiling height | ceilh.png | yes |
| wallmoved | the w35 wall moved: the pick at 15,10 put at 15,14 (moves +5 ft, +4 ft on the file: 15,14 to 25,14) | w35: position | wallmoved.png | yes |
| wallcopied | w35 wall and a copy at 15,14 to 25,14 | w35: one more wall | wallcopied.png | yes |
| walldeleted | wallcopied with the first wall deleted; the row is gone, the other keeps ID 1 | wallcopied: one wall | walldeleted.png | yes |
| wallraised | w35 wall raised by 30 in (Raise Item) | w35: heights | wallraised.png | yes |
| wall-insul | w35 wall with insulation (190) | w35: one row | wall-insul.png | yes |
| wall-brick | w35 wall with brick covering (menu says 176) | w35: one row | wall-brick.png | yes |
| winup | wall plus 24x40" casement (35026) at 12,10, opening up |  | winup.png | yes |
| windown | the same, opening down | winup: side | windown.png | yes |
| win20x40 | 20x40" casement (35020) | winup: width | win20x40.png | yes |
| windh | wall plus 20x56" double-hung window (35001) at 12,10. In plan it can hardly be told from a plain wall | w35: window | windh.png | yes |
| doorway | wall plus plain doorway (30000) from 12,10 to 15,10 |  | doorway.png | yes |
| doorend | wall plus 3' exterior door (30003) at 12,10, opening up, hinge at 15,10 |  | doorend.png | yes |
| doors2 | that door and a second one in the same opening with the hinge at the start | doorend: one more door | doors2.png | yes |
| doorint | 3' interior door (30007), same picks as doorend | doorend: door type | doorint.png | yes |
| garage | 8' garage door (30019), picks 11,10 and 19,10. The cut's columns 9-10 are 0,0 |  | garage.png | yes, cut heights filled in |
| garage-resaved | garage opened and saved again: the cut's columns 9-10 are 0,4800 | garage: two numbers | garage-resaved.png | yes |
| floor | rectangular floor (200); the first pick was not taken, so it starts at the view origin |  | floor.png | yes |
| floorrect | rectangular floor 10,10 to 20,20 | floor: first corner | floorrect.png | yes |
| floorcarpet | floorrect with carpet (220) | floorrect: one row | floorcarpet.png | yes |
| floorfree | free-form floor (201, 202), triangle 10,10 20,10 15,18 |  | floorfree.png | yes |
| ceiling | rectangular ceiling (203) 10,10 to 20,20 |  | ceiling.png | yes |
| ceilfree | free-form ceiling (204, 205), the same triangle | ceiling: form | ceilfree.png | yes |
| pavement | rectangular pavement (600) 10,10 to 20,20 |  | pavement.png | yes |
| pavefree | free-form pavement (601, 602), the same triangle | pavement: form | pavefree.png | yes |
| pad | rectangular pad (390) 10,10 to 20,20, 4 in |  | pad.png | yes |
| deck | rectangular deck (70) 10,10 to 20,20 |  | deck.png | yes |
| rail | right rail (80) 10,10 to 20,10 |  | rail.png | yes |
| found8 | 8" foundation wall and footer (310, 320) 10,10 to 20,10 |  | found8.png | yes |
| found12 | 12" foundation wall and footer (330, 340), same picks | found8: width | found12.png | yes |
| found8a | 8" angle foundation wall and footer (313, 323), 10,10 to 20,15 | found8: angle | found8a.png | yes |
| roof | gabled roof (400), picks 10,10 20,20 15,10, pitch 5 in 12 |  | roof.png | yes |
| pitch | the same at pitch 65 in 12 | roof: pitch | pitch.png | yes |
| roofhalf | half gabled roof (410 in the menu, saved as one 400 row), pitch 5 | roof: one slope | roofhalf.png | yes |
| skylight | two skylights (25000) at 15,15 and 15,18 |  | skylight.png | yes |
| stairs | 13 steps (67049) at 15,15 |  | stairs.png | yes |
| lumber | 2x4 (820) posts 10 in high at 10,10 and 20,10 |  | lumber.png | yes |
| counter | right counter (11000) 10,10 to 20,10 |  | counter.png | yes |
| stove | stove (13000) at 15,15 |  | stove.png | yes |
| ksink | kitchen sink (20000) at 15,15 |  | ksink.png | yes |
| heater | water heater (20005) at 15,15 |  | heater.png | yes |
| tubs2 | two bath tubs (16000), at 12,12 and 12,8 |  | tubs2.png | yes |
| shower | shower stall (17000) at 15,15 |  | shower.png | yes |
| toilet | toilet (18000) at 15,15 |  | toilet.png | yes |
| toiletrot | that toilet turned 90 degrees (Alter > Rotate) | toilet: angle | toiletrot.png | yes |
| bidet | bidet (19000) at 15,15 |  | bidet.png | yes |
| plug | wall 10,10 to 20,10 and an electric plug (40000) picked at 15,10, facing side 15,11 | w35: plug | plug.png | yes |
| switch | the same with an electric switch (40001) | plug: kind and heights | switch.png | yes |
| light | cheap light (45002) at 15,15 |  | light.png | yes |
| wiring | wiring (3) 10,10 to 20,10 |  | wiring.png | yes |
| tree | tree (50000) at 15,15 |  | tree.png | yes |
| bush | bush (55000) at 15,15 |  | bush.png | yes |
| survey | survey (500) points 15,15 25,15 25,22 at altitude 30 ft: two segment rows. The plan shows nothing, also with Show Topography |  | survey.png | yes |
| line | line (1) of zero length at 10,10 (second pick not taken) |  | line.png | yes |
| line2 | line 10,10 to 20,15 | line: end point | line2.png | yes |
| linetri | three lines closing a triangle 10,10 20,10 15,18 |  | linetri.png | yes |
| dim | dimension over 10,10 to 20,10 placed at 15,8 (rows 2 and 10001) |  | dim.png | yes |
| text | label "PLAN 1" at 12,12 |  | text.png | yes, text length +1 |
| text-resaved | text opened and saved again: length 8, the label ends in a newline | text: one byte, one length | text-resaved.png | yes |
| textlong | typed "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG", the field takes 20 characters, at 10,12 |  | textlong.png | yes, text length +1 |
| textnum | label "0123456789 .,;:!?()+" at 12,12 |  | textnum.png | yes, text length +1 |
| texttwo | labels "ONE" at 12,12 and "TWO" at 12,18 |  | texttwo.png | yes, text length +1 |
| scale90 | wall picked at the screen places of 10,10 and 20,10 after Scale 90x60: stored as 20,20 to 40,20 | w35: view scale | scale90.png | yes |
| panned | wall drawn after two presses of PW: negative X (about -30.3 to -20.3 ft); picture taken after panning again | w35: negative numbers | panned.png | yes |
| everything | four walls 10,10-30,22, interior door, double-hung window, tub, toilet, tree, label KITCHEN, a dimension (stored from X 0 to 20 ft at Y 8), a line |  | everything.png | yes, text length +1 |
| many | 160 shower stalls in 8 rows of 20 (records 0-159) |  | many.png | yes |
