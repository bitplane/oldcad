# Test drawings: Design Your Own Home: Interiors (Abracadata, Rodger Smith)

Our own drawings, made in the program, saved on a ProDOS 800K data disk and extracted as NAME#TTAAAA (file type, aux type).
`$C5/$C004` is the program's drawing file (plan and finishing views alike), `$C1/$0000` is Save Paint File (a plain
IIGS super hi-res screen dump, 32768 bytes). "Default room" is what the program opens with: 15 x 12 x 7 ft.
`pictures/` are screenshots taken right after each save; `pictures/reopened-*.png` are after a restart (all of them, except PAINT1, which the program does not open).

| file | contents | pair |
|---|---|---|
| ROOM1 | default room, empty | |
| ROOM2 | empty room 14 ft wide | ROOM1: width |
| LROOM1 | custom L-shaped room, height 7 ft, empty | |
| SOFA1 | default room, sofa (key S) in the middle | |
| SOFA2 | SOFA1 with the sofa rotated right | SOFA1: rotation |
| SOFA3 | default-size room, sofa flipped horizontally (made after a New; room walls as SOFA1) | SOFA1: flip |
| DOOR1 | one door (key D) | |
| PICT1 | one picture (key P), 4'6" above the floor | |
| PICT2 | the same, 4'9" | PICT1: height (2 bytes differ, 54 and 57 inches) |
| FIN1 | finishing tools: sofa, 2 lines (line and wall tool), rectangle, rounded rectangle, oval, arc, a polygon that stayed one segment, a thick line, red text "Oak" | |
| RECT1 | finishing tools, one rectangle, black outline, white fill | |
| RECT2 | the same, red fill | RECT1: fill colour |
| LINE1 | finishing tools, a white rectangle with one thin diagonal line across it | RECT1: one line more |
| LIVING | the guide's first room: 14 x 12 x 8 ft, sofa, picture, armchair, lamp, window (rotated right), door, end table | |
| PARLOR | room 16 x 13 x 8 ft, door, wood stove (locked), grand piano, window, sofa and armchair rotated right, end table, lamp, picture raised to 5 ft | |
| PARLOR.FIN | the same from the front with the finishing tools: green wall and brown floor (palette copied with Dupe), text, oval with a red pattern | PARLOR: painted |
| PAINT1 | Save Paint File of the finishing screen while LINE work was open | |

Nothing of ours is in the files.
