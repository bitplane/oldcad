# Fine test drawings, Spectrum C.A.D. (G. Leusch, Profisoft, 1984; ZX Spectrum 48K)

Made in the program (Fuse 1.6.0, Sinclair 48K ROM) by scripted key presses (`../../notes/tools/fine.py`) and saved by it to tape, one CODE file per `.tzx`, loading at 32976. Coordinates are (right, up, deep), typed with the cursor. All 31 were loaded again, each in a fresh emulator started with only the loaded program; the program's memory then matched the file, and `pictures/` shows the axonometric view at that moment. The reader agrees with the numbers below for all of them (and the one-byte sections).

| File (.tzx, pictures/*.png) | Contents | Pair of / what differs | Reopened |
|---|---|---|---|
| line-reversed | Line drawn from (120,40,40) to (40,40,40): the points are stored in the order placed | testdata line-x: order of the two points | yes |
| line-plus1 | Line (41,41,41)-(121,41,41), placed with cursor step 1 | testdata line-x: every coordinate (x by 1, up and deep by 1) | yes |
| line-diagonal | Line (11,22,33)-(201,152,103) | line-x: all three axes differ | yes |
| line-extremes | Line (0,0,0)-(255,255,255) | - | yes |
| line-wrapped | Line (245,40,40)-(9,40,40): the cursor was moved right past 255. Drawn as a long line from 9 to 245 | - | yes |
| points-lone | Three points (40,40,40) (120,40,40) (120,120,40), no lines. Nothing is visible | testdata point | yes |
| redrawn-kept | Line (40,40,40)-(120,40,40) placed twice; at the blinking square a key other than 0 keeps it. One line stored | testdata line-x: no difference but the name | yes |
| redrawn-erased | As above, then 0 0: 2 points, 0 lines | redrawn-kept: the line is gone, points stay | yes |
| redrawn-backwards-erased | The same, the second time from (120,40,40) to (40,40,40) | redrawn-erased: no difference but the name | yes |
| sq-erased-first | Points (40,40,40) (120,40,40) (120,120,40) (40,120,40); lines 2-3 3-4 1-4 (line 1-2 erased) | testdata square: the list closed up | yes |
| sq-other-way | Square drawn up first: points (40,40,40) (40,120,40) (120,120,40) (120,40,40), lines 1-2 2-3 3-4 1-4 | testdata square: point order | yes |
| line-to-earlier | Points (40,40,40) (120,40,40) (120,120,40). Line 1-2, then from point 3 to point 1, stored 1-3 | - | yes |
| pick-join | Points as above; lone points 1 and 2, pen down at 3, then k and y picked point 1: one line 1-3 | line-to-earlier: no line 1-2 | yes |
| fan | Points (80,80,80) (40,40,80) (120,40,80) (120,120,80) (40,120,80); lines 1-2 1-3 1-4 1-5 (one shared point) | - | yes |
| axes | Points (40,40,40) (120,40,40) (40,100,40) (40,40,80); lines 1-2 1-3 1-4. Base of the next group | - | yes |
| axes-turn-w | axes, then w: (140,40,40) (140,40,120) (140,100,40) (100,40,40) | axes | yes |
| axes-turn-e | axes, then e: (140,40,40) (140,120,40) (80,40,40) (140,40,80) | axes | yes |
| axes-turn-q | axes, then q: (40,140,40) (120,140,40) (40,140,100) (40,100,40) | axes | yes |
| axes-centred | axes, then z: (50,60,70) (130,60,70) (50,120,70) (50,60,110) | axes | yes |
| odd-line | Line (40,40,40)-(45,47,51) | - | yes |
| odd-centred | odd-line, then z: (88,87,85)-(93,94,96), so the middle is rounded down | odd-line | yes |
| axes-moved-all | axes moved with h j: right 15, up 5, deep 10 | axes | yes |
| axes-moved-wrap | axes moved left 50: x = 246, 70, 246, 246 | axes | yes |
| axes-view-changed | axes, then perspective, view point moved, free turning on and turned, then saved | axes: none; the view is not saved | yes |
| cube-corner-moved | 8 points, 12 lines, (40..120); point 7 marked and moved to (130,120,120) | testdata cube | yes |
| cube-top-raised | Points 3, 4, 7, 8 marked and moved up: their height is 130 | testdata cube | yes |
| line-after-dots | Three dots, Shift+0, then line (40,40,40)-(120,40,40). Section 3 is 1, not 2: leftover memory | testdata line-x: one byte | yes |
| mixed | Points (40,40,40) (120,40,40) (120,120,40) (40,120,40) (80,160,40) (160,80,40); lines 1-2 3-4 1-4 1-3 6-6 4-5 3-5 (a square with one side erased, a diagonal, a roof, a dot; point 5 began as a lone point) | - | yes |
| name-long | line (40,40,40)-(120,40,40) saved as `abcdefghijkl`: tape name `abcdefghij` | testdata line-x: name | yes |
| name-empty | The same saved with no name: tape name `CAD-FILE` | testdata line-x: name | yes |
| grid | 100 points (40..130, 40..130, 40) and 180 lines: ten rows drawn to and fro, then ten columns. 1051 bytes | - | yes |

Pictures that are the same: line-reversed, line-after-dots, redrawn-kept, name-long, name-empty (all one line A-B); axes and axes-view-changed (the view is not saved); points-lone and the two redrawn-erased (lone points are not drawn).

## Microdrive
`cartridge.mdr` (Interface 1, ROM edition 2): formatted as "cad", then `axes`, `mixed`, `cube-corne` (cube-corner-moved) and `grid` were loaded from tape and saved to it with `m`. Each file is byte for byte the same as its `.tzx`, and all four loaded again in a fresh emulator (`pictures/cartridge-*.png`).

## Not here
The program has only points and lines: no curves, text, colours, layers, groups or dimensions, and no export. The ZX Printer copy (`9`) was tried once in Fuse and gave no output file; it prints the screen, so it would add nothing to the pictures. A third `p` on one spot asks to erase, so there is no doubled dot. Limits on the number of points were not sought.
