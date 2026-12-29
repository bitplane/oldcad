# Easy Draft test drawings, set 2: one thing each, in pairs

Made in Easy Draft, freeware version (title screen 2.8, manual 2.6, DOS, 1993), in DOSBox-X. A drawing is a file
`DW` + number with no extension; `DRAW.DAT` (name, number, name, number...) is the program's list and belongs with
its folder. This is the only format the freeware writes (Save Object is refused). After a restart every drawing was
opened again; `screen/` has that picture.

Positions are the program's screen dots, 640x480, x right, y down, 16 dots to a foot (sheet 40 ft across). They are
what was clicked; the file's numbers lead there within 2 dots unless said otherwise. Every drawing begins with the
program's own blue line of 1 ft at 0,0 and a blank move to the first point. BASE is one white (colour 15) line
64,160 to 192,160.

## main/

| File | Name | What is in it | Compare with |
|---|---|---|---|
| DW1 | EMPTY | Nothing but the program's first line. Same file as DW8 of the first set | |
| DW2 | BASE | The white line | |
| DW3 | COLOR4 | The line in colour 4 (red) | BASE: colour |
| DW4 | DOTTED | The line in colour 30 (white dotted) | BASE: line type |
| DW5 | BOARD15 | The line as BOARD 1 1/2 IN. | BASE: item type |
| DW6 | BOARDDOT | The same board in colour 30 | BOARD15: line type |
| DW7 | TWO | BASE and a second white line 64,224 to 192,224 | BASE |
| DW8 | ERASE2 | TWO, then the second line erased | TWO |
| DW9 | UNDO2 | TWO, then Undo | TWO, ERASE2 |
| DW10 | CIRC | White circle, centre 320,240, through 384,240 (radius 4 ft) | |
| DW11 | MARKS | CIRC with "mark circle centres" chosen afterwards. Byte for byte the same file | CIRC |
| DW12 | CIRCDOT | CIRC in colour 30. The program draws it solid | CIRC: colour |
| DW13 | ARC | White arc, centre 320,240, start 384,240, end 320,176 (counter-clockwise quarter) | CIRC |
| DW14 | OBJ | Object SQ, a white square 160,160 to 224,224 | |
| DW15 | OBJMOVE | OBJ, moved: clicked at 320,160. It lands with its left side at 318 | OBJ: move |
| DW16 | OBJTURN | OBJ, turned by 90 degrees | OBJ: turn |
| DW17 | OBJHIDE | OBJ, hidden | OBJ: hidden flag |
| DW18 | OBJCOPY | OBJ and a copy, clicked at 320,160 | OBJ: copy |
| DW19 | OBJCOL | OBJ, recoloured to 4 | OBJ: colour |
| DW20 | OBJREM | OBJ, then the object removed | OBJ: remove |

## more/

| File | Name | What is in it | Compare with |
|---|---|---|---|
| DW1, DW2 | EMPTY, BASE | The same files as in main/ | |
| DW3 | ZOOMED | BASE saved while zoomed in. Same bytes as BASE | BASE |
| DW4 | PANLINE | BASE, then Pan with the right arrow, then a line clicked at 64,224 to 192,224 on the screen. In the file it is at about 265,224 to 393,224 | TWO: pan |
| DW5 | ROTLINE | BASE, then Rotate with the up arrow once, then the same clicks. In the file the line is upright, x -222, y 64 to 192 | TWO: turned view |
| DW6 | SCALE4 | BASE saved with 1/4 IN. = 1 FT. chosen. Same bytes as BASE | BASE |
| DW7 | SCALE8 | The same with 1/8 IN. = 1 FT. Same bytes | BASE |
| DW8 | SC4LINE | A new drawing, 1/4 IN. = 1 FT., then BASE's clicks. The file has feet: at 16 dots a foot the line is 40.2,102 to 121.8,102 | BASE: scale while drawing |
| DW9 | TXT0 | The letter L, 24 inches high, 0 degrees, marked at 160,240 | |
| DW10 | TXT90 | The same at 90 degrees | TXT0: angle |
| DW11 | DISKFT | The program's own object "WINDOW 60 X 48" (FT.) loaded after one click at 320,240 | |
| DW12 | DISKIN | The program's own object "5/8 BOLT HEAD" (IN.) loaded the same way. It comes in 12 times too big | DISKFT |
| DW13 | BOX | A square 96,96 to 224,224 in colour 4 | |
| DW14 | BOXFILL | BOX, filled with colour 14 at 160,160 | BOX: fill |
| DW15 | BOXFILL2 | BOXFILL with a line of colour 2 from 320,96 to 320,224, drawn before the fill | BOXFILL |
| DW16 | NOPAINT | BOXFILL saved with No Paint on. Same bytes as BOXFILL | BOXFILL |

The pictures of DW11 and DW12 show the objects 3 dots right and 5 down of where the file seems to put them.
