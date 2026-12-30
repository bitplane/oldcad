# Test drawings: Design Your Own Home: Architecture (Abracadata, Ltd.), Apple IIGS

Made by us in the program, under MAME, 29 December 2026. `drawings/NAME#C5C000` = ProDOS file NAME, type $C5, aux $C000
(the program's only drawing format). Every one was opened again after a restart: `pictures/name.png`.
Default page: 1/4" = 1', feet-inches, 32 x 44 ft = 320 x 378 drawing pixels (10 px per ft across). Numbers below are
drawing pixels as stored, (v,h) = down, across. "pen" is the line width stored in the file.

| file | exactly what is in it | differs from |
|---|---|---|
| LINE1 | one black line, pen 1, from (16,20), 80 px (8 ft) to the right | |
| LINE2 | the same line at v=33 | LINE1: position |
| LINE3 | the same line as LINE1, pen 3 | LINE1: width |
| WALL1 | one double line (wall tool) over LINE1's points, second pen width | LINE1: tool |
| RECT1 | rectangle, v 33-68, h 20-102 (bounds include the 2x2 pen), black outline, white fill | |
| RECT2 | the same, red fill (colour 7) | RECT1: fill |
| RRECT1 | rounded rectangle, same bounds, white fill | RECT1: tool |
| OVAL1 | oval, same bounds, white fill | RECT1: tool |
| ARC1 | quarter arc dragged over the same two points, pen 2 | |
| POLY1 | 4-corner polygon (33,19) (33,100) (66,100) (83,60), white fill, pen 2 | |
| STAIR1 | stud tool, default 12" spacing: 8 studs, v 33-67, h 20-93, white fill. (The name is a mistake; it is not stairs.) | |
| STUD1 | the same studs with black fill | STAIR1: fill |
| DIM1 | one dimension arrow from (33,20) to (33,99), labelled 8'0" | |
| TEXT1 | the text "room a", default font, black | |
| TEXT2 | the text "room b" | TEXT1: one letter |
| DOOR1 | one object from Objects > Doors (first of the third row: plan swing door). Info: Width 3'1", Height 3'2" | |
| DOOR2 | DOOR1 after Adjust > Flip Horizontal | DOOR1 |
| DOOR3 | DOOR2 after Adjust > Rotate Right | DOOR2 |

No names, paths or accounts are in them. TEXT files hold leftover bytes from the program's memory after the text.

## Second round (29 December 2026)
All 16 were opened again after a restart: pictures in `pictures/` (`pictures-at-save/` holds the views at save time;
METRIC shows as `Grid`, its name on the disk). Start palette and 1/4" = 1' unless said.

| file | what was done | pair with |
|---|---|---|
| TWO | two rectangles, black pen, white fill | |
| GRP | TWO after Edit > Group | TWO |
| LOCK | the two after UnGroup, with the first one locked | TWO |
| PASTE | several overlapping rectangles after Copy/Paste, Undo, Clear and colour/Trn trials; exact content not checked | |
| MIX | one rectangle, palette colour 7 (red) changed to magenta with Mix | |
| SWAP | one solid green rectangle (was brick, then given a colour) | |
| TRN | a transparent (Trn) rectangle, a green one and a purple one | |
| PAL | one purple rectangle; palette changed by Dupe, Swap and Blend (gradient purple to brown) | palette words at $1E |
| TXT | text "abc def", Shaston 8 | |
| FONT | the same text, Times Bold 12 | TXT |
| MEAS | one black rectangle, saved with Show Measurements on and ft-dec chosen | |
| BASE | one rectangle, white fill | |
| SCALE8 | BASE after Scale 1/8" = 1', objects not rescaled | BASE |
| RESCALE | SCALE8 back to 1/4" with Rescale Objects (rectangle twice the size). Check with the reader: a later metric save may have touched it | SCALE8 |
| METRIC | the rectangle after changing to Metric 1:10 with Rescale Objects (saved as GRID on the disk) | RESCALE |
| GRID1 | one rectangle drawn with 1' grid, Show Grid and Snap To Grid | |

## Third round (30 December 2026)

| file | exactly what is in it | pair with | picture |
|---|---|---|---|
| SHED | the guide's shed: four walls (fourth line width) 4,2 - 14,2 - 14,10 - 4,10 ft, a swing door on the bottom wall, a dimension 10'0" below it, the text `SHED`; 1' grid shown | | `pictures/shed.png` (reopened) |
| ROTL | one swing door symbol after Adjust > Rotate Left | DOOR1 (position also differs) | `pictures/rotl.png` (reopened) |
| STACK1 | a swing door (flipped vertically), a red rectangle, a black one over it, a bathroom symbol; red last moved with Move To Top | STACK2 | `pictures/stack1.png` (reopened) |
| STACK2 | STACK1 after Move To Bottom on the red rectangle | STACK1: drawing order only | `pictures-at-save/stack2.png` (not reopened) |
| STUD16 | a run of 7 studs at 16" on centre, board 2 x 4 inch x 8 ft | STAIR1 (12"; position and length also differ) | `pictures-at-save/stud16.png` (not reopened) |


The drawing from the film:

| file | exactly what is in it | picture |
|---|---|---|
| HIREDMAN | A 16 ft x 10 ft room for a hired man, scale 1/4" = 1', grid 6". Six walls (wall tool, fourth pen width): the outer four and two that make a 7 ft x 6 ft washroom in the upper right. Two plan swing doors, the front one last moved with Move To Top; two plan windows, the left one after Rotate Left; a tile-pattern rectangle over the washroom, moved to the bottom; a shower, a toilet and a basin from Objects > Bath; a bed 4'6" x 6'6" (cyan) with two white pillows; a stove (grey rectangle with a white oval) and a table (brown oval); the texts "BED" and "HIRED MAN"; four dimensions, 16'0", 10'0", 7'0", 6'0". | `pictures/hiredman.png` (reopened after a restart) |
