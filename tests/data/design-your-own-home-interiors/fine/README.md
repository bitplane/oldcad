# Design Your Own Home: Interiors: finer test drawings (Apple IIGS, ProDOS $C5/$C004)

Design Your Own Home: Interiors, Version 1.2, Abracadata (Rodger Smith), program file dated 1989.
Made by us on 31 December 2026 in MAME (apple2gs, 4 MB), driven by script, on a clean copy of the program disk, saved
with File > Save As onto a blank data disk. A second set; the first is one folder up. All 86 drawings were opened again
after a restart and each has a picture of that in pictures/NAME.png (704 x 231 emulator screen: border 32 left and about
16 top; one sheet pixel is 2 screen pixels across, 1 down). Files are NAME#TTAAAA (ProDOS type and aux type).

"In the file" is read by notes/tools/interiors.py: `item N @v1,h1,v2,h2` is a ready-made piece (number, box in sheet
pixels), `h12` its height above the floor in inches; drawn shapes are given by their kind and box. Front-most first, walls
left out except for rooms. At 1/4" = 1' a foot is about 9.8 pixels across and 7.75 down; the default room is 15 x 12 x 7 ft,
walls h 86..233, v 42..135. Positions of placed and drawn things come from dragging the mouse, sizes of rooms were typed.

Also here: CUSTOM.TWO#C5C002 (Objects > Save To Disk: one custom object, a grouped red and blue rectangle; loaded again
after a restart, pictures/CUSTOM.TWO.png).

| file | holds | pair (differs as said) | in the file |
|---|---|---|---|
| BASE | default room 15 x 12 x 7 ft, nothing else (the base of the pairs below; like ROOM1) | - | 4 walls, first 135,86,42,86, height 84 in |
| ROOM.D13 | room 15 x 13 x 7 ft | BASE: depth | 4 walls, first 139,86,38,86, height 84 in |
| ROOM.H8 | room 15 x 12 x 8 ft | BASE: height | 4 walls, first 135,86,42,86, height 96 in |
| ROOM.W15IN6 | room 15 ft 6 in x 12 x 7 ft | BASE: width by 6 inches | 4 walls, first 135,84,42,84, height 84 in |
| ROOM.MAX | largest room, 32 x 22 x 10 ft (the walls lie at the window's edges, so the picture shows little of them) | BASE: size | 4 walls, first 175,1,2,1, height 120 in |
| ROOM.MIN | smallest room, 4 x 4 x 4 ft | BASE: size | 4 walls, first 103,141,74,141, height 48 in |
| ROOM.TRI | custom room, a triangle of three walls | - | 3 walls, first 122,158,52,108, height 84 in |
| CHAIR | one armchair (key A) where the program puts it, the middle | BASE: one piece | item 234 @79,146,98,169 |
| CHAIR.RIGHT | the chair dragged 80 picture pixels (40 sheet pixels) right | CHAIR: x | item 234 @79,186,98,209 |
| CHAIR.DOWN | the chair dragged 30 pixels down | CHAIR: y | item 234 @109,146,128,169 |
| CHAIR.ROTL | Adjust > Rotate Left | CHAIR: rotation | item 234 @79,146,98,169 |
| CHAIR.ROTR | Adjust > Rotate Right | CHAIR: rotation | item 234 @79,146,98,169 |
| CHAIR.FLIPH | Adjust > Flip Horizontal | CHAIR: mirrored | item 234 @79,146,98,169 |
| CHAIR.FLIPV | Adjust > Flip Vertical | CHAIR: mirrored | item 234 @79,146,98,169 |
| CHAIR.UP12 | Hgt up arrow 12 times: 12 inches off the floor | CHAIR: height above floor | item 234 @79,146,98,169 h12 |
| CHAIR.LOCK | Edit > Lock | CHAIR: locked | item 234 @79,146,98,169 locked |
| CHAIR.45 | Objects > Living, page 1, second picture: the armchair drawn at 45 degrees | CHAIR: the 45 degree piece | item 235 @74,144,102,172 |
| CHAIR.TWO | two armchairs, left and right; the right one placed last | CHAIR: a second piece | item 234 @79,213,98,236; item 234 @79,78,98,101 |
| CHAIR.CUT | two armchairs, then the right one cut | CHAIR.TWO: one deleted | item 234 @79,78,98,101 |
| CHAIR.PASTE | one armchair moved up left, Edit > Copy, Edit > Paste | CHAIR.TWO: made by copy | item 234 @79,146,98,169; item 234 @30,78,49,101 |
| CHAIR.TABLE | armchair (left) and end table (key E, right) | CHAIR.TWO: another piece | item 306 @78,216,99,234; item 234 @79,78,98,101 |
| F.TABLE | CHAIR.TABLE with the finishing tools on, nothing selected | CHAIR.TABLE: finished mode | item 306 @78,216,99,234; item 234 @79,78,98,101; item 306 @78,216,99,234 (+1 more) |
| F.GROUP | F.TABLE opened, Select All, Group (only offered with the finishing tools) | F.TABLE: grouped | item 306 @78,216,99,234; item 234 @79,78,98,101; item 306 @78,78,99,234 |
| OVER | armchair, then a dining table (key T) overlapping it, table in front | - | item 144 @85,146,112,193; item 234 @79,133,98,156 |
| OVER.TOP | OVER opened, chair clicked, Move To Top. **Every piece was stored 10 up and 24 left** (see below) | OVER: stacking order | item 234 @69,109,88,132; item 144 @75,122,102,169 |
| OVER.BOTTOM | OVER opened, table clicked, Move To Bottom. Same order as OVER.TOP, positions as in OVER | OVER: stacking order | item 234 @79,133,98,156; item 144 @85,146,112,193 |
| KEYS.AG | letter keys A to G, placed in that order in two rows left to right (last placed is front-most) | - | item 312 @114,186,135,213; item 246 @123,100,126,140; item 306 @114,51,135,69 (+4 more) |
| KEYS.HN | letter keys H to N, placed in that order in two rows left to right (last placed is front-most). N (key N, the low table) was left in the middle | - | item 198 @82,147,94,169; item 378 @123,107,123,130 h60; item 252 @119,53,130,66 h18 (+4 more) |
| KEYS.OT | letter keys O to T, placed in that order in two rows left to right (last placed is front-most) | - | item 144 @111,96,138,143; item 276 @114,30,135,90; item 270 @28,241,51,268 (+3 more) |
| KEYS.UZ | letter keys U to Z, placed in that order in two rows left to right (last placed is front-most) | - | item 42 @117,106,132,134; item 0 @114,35,135,85; item 342 @38,247,38,260 h32 (+3 more) |
| PAL.LIVING | Objects > Living: page 1 no. 11, page 1 no. 12, page 1 no. 15, page 1 no. 7, page 2 no. 6, page 2 no. 3 (two pianos, long sofa, round piece, box with a disc, blue unit), placed in that order | - | item 283 @99,81,129,111; item 294 @104,27,124,44; item 252 @24,224,35,237 h18 (+3 more) |
| PAL.DINING | Objects > Dining: page 1 no. 1, page 1 no. 9, page 1 no. 13, page 1 no. 15, page 2 no. 1, page 1 no. 11 (sideboard, flowers, round table, long oval table, oval at 45 degrees, cabinet), placed in that order | - | item 144 @101,72,128,119; item 157 @94,14,135,57; item 156 @16,207,43,254 (+3 more) |
| PAL.BATH | Objects > Bath: page 1 no. 1, page 1 no. 5, page 2 no. 6, page 2 no. 7, page 1 no. 15, page 1 no. 8 (tub, shower, two toilets, vanity basin, towel rail), placed in that order | - | item 19 @104,85,125,106; item 42 @107,22,122,50; item 61 @21,222,38,240 (+3 more) |
| PAL.KITCHEN | Objects > Kitchen: page 2 no. 6, page 2 no. 7, page 2 no. 4, page 1 no. 11, page 1 no. 1, page 2 no. 1 (two hobs, sink unit, counters), placed in that order | - | item 205 @103,84,126,107 h32; item 162 @106,28,122,43; item 192 @19,211,39,251 (+3 more) |
| PAL.BEDROOM | Objects > Bedroom: page 1 no. 1, page 1 no. 2, page 1 no. 3, page 2 no. 1, page 1 no. 13 (beds, one at 45 degrees, chest), placed in that order | - | item 102 @108,14,121,57; item 109 @11,213,47,249; item 72 @17,142,41,209 (+2 more) |
| PAL.OTHER | Objects > Other: page 1 no. 1, page 1 no. 15, page 2 no. 1, page 2 no. 2, page 2 no. 14, page 3 no. 5, page 4 no. 1 (trolley, round pieces, a plant, small furniture, a grey slab), placed in that order | - | item 451 @104,165,125,186; item 420 @105,85,124,107; item 402 @73,126,84,142 h18 (+4 more) |
| V.PLAN | fireplace (F) by the top wall, armchair left, window (W) right of the middle; plan view | - | item 438 @103,196,103,210 h42; item 234 @79,94,98,117; item 246 @51,138,54,178 |
| V.FRONT | V.PLAN opened, view from the bottom edge (bottom triangle), saved in that view | V.PLAN: view | item 438 @103,196,103,210 h42; item 234 @79,94,98,117; item 246 @51,138,54,178 (+3 more) |
| V.BACK | V.PLAN opened, view from the top edge | V.FRONT: view | item 438 @103,196,103,210 h42; item 234 @79,94,98,117; item 246 @51,138,54,178 (+3 more) |
| V.LEFT | V.PLAN opened, view from the left edge | V.FRONT: view | item 438 @103,196,103,210 h42; item 234 @79,94,98,117; item 246 @51,138,54,178 (+3 more) |
| V.RIGHT | V.PLAN opened, view from the right edge | V.FRONT: view | item 438 @103,196,103,210 h42; item 234 @79,94,98,117; item 246 @51,138,54,178 (+3 more) |
| SCALE18 | CHAIR opened, Options > Scale 1/8" = 1', Rescale Objects off, saved under the new name | CHAIR: scale only | item 234 @79,146,98,169 |
| SCALE18.RESCALE | CHAIR opened, the same with Rescale Objects on | SCALE18: rescaled | item 234 @82,152,91,164 |
| F.BASE | finishing tools on the default room, nothing added | BASE: finished mode | 8 walls, first 135,86,42,86, height 84 in |
| F.LINE | one thin black line, 150,60 to 350,80 on the screen | F.BASE: a line | line 12,24,32,124 fill colour 0 |
| F.LINE.W5 | widest line width | F.LINE: width | line 12,24,32,124 pen 5 fill colour 0 |
| F.LINE.W3 | third line width | F.LINE: width | line 12,24,32,124 pen 3 fill colour 0 |
| F.LINE.RED | Open-Apple-click on red before drawing: the pen colour | F.LINE: pen colour | line 12,24,32,124 fill colour 7 |
| F.DLINE | wall (double line) tool, thinnest | F.LINE: double line | double line 12,24,32,124 |
| F.DLINE.W5 | double line, widest | F.DLINE: width | double line 12,24,32,124 pen 5 |
| F.RECT | rectangle, black frame, white fill, 150,55 to 270,80 | F.BASE: a rectangle | rectangle 7,24,33,85 |
| F.RECT.BLUE | blue fill | F.RECT: fill colour | rectangle 7,24,33,85 fill colour 4 |
| F.RECT.PAT3 | third pattern of the lower row | F.RECT: pattern | rectangle 7,24,33,85 fill 7ffffff7 |
| F.RECT.PAT10 | tenth pattern of the lower row | F.RECT.PAT3: pattern | rectangle 7,24,33,85 fill a5a5aa5a |
| F.RECT.W5 | widest frame | F.RECT: width | rectangle 7,24,37,89 pen 5 |
| F.RECT.TRN | Trn chosen first: outline only (looks like F.RECT on white paper; the fill flag differs) | F.RECT: no fill | rectangle 7,24,33,85 |
| F.RECT.EDITPAT | rectangle in the first pattern after two of its pixels were set to blue (Options > Patterns...) | F.RECT.PAT3: an edited pattern | rectangle 7,24,33,85 fill 4ffffff6 |
| F.RRECT | rounded rectangle on the same corners | F.RECT: shape | rounded rectangle 7,24,33,85 |
| F.OVAL | oval on the same corners | F.RECT: shape | oval 7,24,33,85 |
| F.ARC | arc dragged from top left to bottom right | F.RECT: shape | arc 7,24,32,84 start 0 sweep 90 |
| F.ARC.REV | the arc dragged the other way, same two corners | F.ARC: direction | arc 7,24,32,84 start 180 sweep 90 |
| F.ARC.UP | arc dragged from bottom left to top right | F.ARC: direction | arc 7,24,32,84 start 180 sweep -90 |
| F.POLY3 | polygon of three corners, the program closes it | F.BASE: polygon | polygon 12,24,35,85 |
| F.POLY5 | polygon of five corners | F.POLY3: two more corners | polygon 7,24,35,85 |
| F.FREE | freehand shape through five points, closed by the program | F.POLY5: freehand | freehand 7,24,35,80 |
| F.POLY5.ROTR | F.POLY5 then Rotate Right (now reaches above the sheet: negative v) | F.POLY5: rotated | polygon -4,36,45,71 |
| F.POLY5.FLIPH | F.POLY5 then Flip Horizontal | F.POLY5: mirrored | polygon 7,24,35,85 |
| F.TWO | red rectangle, then a blue one over its corner | F.RECT: two shapes | rectangle 17,49,38,100 fill colour 4; rectangle 7,24,28,70 fill colour 7 |
| F.TWO.TOP | the red one selected and moved to the top | F.TWO: order | rectangle 7,24,28,70 fill colour 7; rectangle 17,49,38,100 fill colour 4 |
| F.TWO.GROUP | Select All, Group | F.TWO: grouped | group of 2 @7,24,38,100 |
| F.TEXT | text ABC in black at 150,65, the font the program starts with | F.BASE: text | text 17,19,27,53 'ABC' fill colour 0 |
| F.TEXT.RED | the same in red | F.TEXT: colour | text 17,19,27,53 'ABC' fill colour 7 |
| F.TEXT.MOVED | the same 100 picture pixels to the right | F.TEXT: position | text 17,69,27,103 'ABC' fill colour 0 |
| F.TEXT.LONG | 55 characters typed in one line; the program cut it at the sheet's edge into five records | F.TEXT: length | text 42,286,52,328 '6789' fill colour 0; text 32,286,42,328 '2345' fill colour 0; text 22,286,32,324 'G 01' fill colour 0 (+2 more) |
| F.TEXT.2LINES | FIRST, Return, second | F.TEXT: two lines | text 27,19,37,77 'second' fill colour 0; text 17,19,27,68 'FIRST' fill colour 0 |
| F.TEXT.PUNCT | abc !?&%$ 'q' (x) | F.TEXT: punctuation | text 17,9,27,136 "abc !?&%$ 'q' (x)" fill colour 0 |
| F.TEXT.TIMES | ABC, Times 8 | F.TEXT: font | text 17,19,30,49 'ABC' fill colour 0 |
| F.TEXT.HELV | ABC, Helvetica, second size in the list | F.TEXT: font | text 17,19,32,54 'ABC' fill colour 0 |
| F.TEXT.SHAS16 | ABC, Shaston 16 | F.TEXT: font | text 17,19,36,77 'ABC' fill colour 0 |
| F.TEXT.BOLD | ABC, Shaston 8 bold | F.TEXT: style | text 17,19,27,56 'ABC' fill colour 0 |
| F.TEXT.ITALIC | ABC, Shaston 8 italic | F.TEXT: style | text 17,19,27,53 'ABC' fill colour 0 |
| F.TEXT.UNDERL | ABC, Shaston 8 underline (the underline does not show on screen) | F.TEXT: style | text 17,19,27,53 'ABC' fill colour 0 |
| F.TEXT.OUTLINE | ABC, Shaston 16 outline | F.TEXT: style | text 17,19,38,80 'ABC' fill colour 0 |
| F.TEXT.SHADOW | ABC, Shaston 16 shadow | F.TEXT: style | text 17,19,39,83 'ABC' fill colour 0 |
| MANY4 | armchair, end table, dining table, sofa in four places | - | item 276 @114,195,135,255; item 144 @111,66,138,113; item 306 @29,216,50,234 (+1 more) |
| MANY64 | MANY4, then Select All, Copy, Paste four times: 64 pieces | MANY4: repeated | item 276 @122,190,143,250; item 144 @119,61,146,108; item 306 @37,211,58,229 (+29 more) |

## Notes
- OVER.TOP: the pieces come back 10 pixels up and 24 left of where they stood, walls unmoved. The screen showed them in
  their old places when saving. It happened each time (three tries) with Move To Top, and also in discarded first tries
  after a change of view, a change of scale and Group; the cause is not known. The pure "order only" pair is OVER /
  OVER.BOTTOM.
- The PAL files were made in one run after a drawing with the finishing tools; their positions are not meant to be checked.
- CHAIR.ROTL, ROTR, FLIPH, FLIPV: the box round the chair is the same as CHAIR's (it is about square in feet); the four
  shapes inside it differ (interiors.py -a).
- MANY4 / MANY64: 4 and 64 pieces (MANY64 is 100 records, 27 KB).

## Not here
Undo, Blend, Mix, Swap, Dupe, a changed palette, Flip Vertical and Rotate Left of a drawn shape, Lock/Unlock of a drawn
shape, Courier, Geneva and Venice, Arrange, Change Room of a furnished room, Show Rulers, Scan, Save Paint File and a
drawing saved from a side view with the finishing tools (the first set has PAINT1 and PARLOR.FIN), printing.
