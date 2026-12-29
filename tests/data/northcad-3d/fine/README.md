# NorthCAD-3D test drawings, second set

Made in NorthCAD-3D 4.2 (DOS shareware, April 1991, The Quest Company) in DOSBox-X, by keyboard. All are `.N3D`, the only format the program writes. Each differs from `axes3.n3d` by one action. Only the file names were changed, to small letters.

- `screen/NAME.png`: the drawing screen (640x480, with menu and cursor position) after the emulator was restarted and the file opened again. Each was then saved once more and came out byte for byte the same.
- Positions are X, Y, Z as the program shows them. "Differs at" lists the byte offsets (from 0) that aren't as in `axes3.n3d`; for files of another length, within the shorter length.

| File | What was done | Lines | Bytes | Differs at |
|---|---|---|---|---|
| `axes3.n3d` | the base: a copy of testdata/axes3.n3d (colour 1 to 1000,0,0; colour 2 to 0,2000,0; colour 3 to 0,0,3000), opened and saved | 3 | 680 | - |
| `bg4.n3d` | Colors, Colr-Back, 4 | 3 | 680 | 22 |
| `grid.n3d` | F8, axes grid on | 3 | 680 | 24 |
| `smallcur.n3d` | T once while in Lines: small cross cursor (the base has the full-screen lines) | 3 | 680 | 26 |
| `relative.n3d` | O once in Lines: relative coordinates, shown with R | 3 | 680 | 32 |
| `planetb.n3d` | D once in Lines: Top-Bottom plane | 3 | 680 | 80 |
| `planelr.n3d` | D twice in Lines: Left-Right plane | 3 | 680 | 80 |
| `unit250.n3d` | F9, 250 in Lines | 3 | 680 | 88, 89 |
| `newcol7.n3d` | Colors, New Color, 7: colour for new lines | 3 | 680 | 78 |
| `rot30.n3d` | XYZ VP, Right three times: rotation 30 | 3 | 680 | 82 |
| `rotleft.n3d` | XYZ VP, Left twice: shown as 340 | 3 | 680 | 82, 83 |
| `tip20.n3d` | XYZ VP, Up twice: tip 20 | 3 | 680 | 84 |
| `tipdown.n3d` | XYZ VP, Down twice: tip -20, stored 340 | 3 | 680 | 84, 85 |
| `tipover.n3d` | XYZ VP, Up eleven times: tip 110, upside down | 3 | 680 | 84 |
| `step15.n3d` | XYZ VP, F9, 15, Return, not turned | 3 | 680 | 86 |
| `zoom4.n3d` | P, key 4, Escape | 3 | 680 | 7, 8, 9, 11, 12, 13, 15, 16, 17, 19, 20, 21, 90 |
| `panright.n3d` | P, Right once, Escape | 3 | 680 | 7, 8, 9, 15, 16 |
| `panup.n3d` | P, Up once, Escape | 3 | 680 | 11, 12, 13, 19, 20 |
| `moveu77.n3d` | Move Menu, Specify, 77; nothing moved | 3 | 680 | 94, 95 |
| `scale80.n3d` | Scale Menu, Specify, .8; nothing scaled | 3 | 680 | 96, 97, 98 |
| `vleft.n3d` | F3, left view | 3 | 680 | 80, 82, 83 |
| `vright.n3d` | F4, right view | 3 | 680 | 80, 82 |
| `vtop.n3d` | F5, top view | 3 | 680 | 80, 84 |
| `pal1.n3d` | Colors, Colr-Fore, 1, Right once: colour 1 gets palette number 47 instead of 46 | 3 | 680 | 36 |
| `recolor.n3d` | line 3 picked, then Chg Line 5 (colour 3 to colour 5) | 3 | 680 | 150 |
| `cgamode.n3d` | opened and saved with the program in CGA mode; nothing else done | 3 | 680 | 78 |
| `curmove.n3d` | in Lines, Right twice (cursor to 1000,0,3000), Escape; no point placed | 3 | 680 | 66, 67, 72, 73 |
| `pickmove.n3d` | in Pick Ln, Left twice (cursor to -1000,0,3000), Escape | 3 | 680 | 72, 73 |
| `menusnap.n3d` | in Lines, Down six times and Right once (cursor to 500,0,0), Escape; then Snap-Pt and Return (cursor to 0,0,0) | 3 | 680 | 66, 67, 68, 69, 74, 75 |
| `add1.n3d` | one line added, colour 3, 1000,0,3000 to 1000,0,2000 | 4 | 706 | 501 bytes from 66 |
| `add1away.n3d` | the same line, then in Lines again Left four times (cursor to -1000,0,2000), Escape | 4 | 706 | 501 bytes from 66 |
| `snapline.n3d` | one line added from 0,0,3000 to 1000,0,0; the second end found with the full stop key (snap) from 1500,0,500 | 4 | 706 | 499 bytes from 66 |
| `erase1.n3d` | Erase Ln on line 3 | 2 | 680 (26 left over) | 487 bytes from 116 |
| `eraseall.n3d` | Erase All, Yes | 0 | 680 (78 left over) | 470 bytes from 68 |
| `movert.n3d` | Move Menu, 1000, Right | 3 | 680 | 94, 95, 162, 163, 168, 169, 174, 175, 180, 181, 186, 187, 192, 193 |
| `small50.n3d` | Scale Menu, .50, Smaller (all sides) | 3 | 680 | 96, 97, 98, 168, 169, 184, 185, 194, 195 |
| `large50.n3d` | Scale Menu, .50, Larger (all sides): 1.5 times, not 2 | 3 | 680 | 96, 97, 98, 168, 169, 184, 185, 194, 195 |

Not included because the file came out identical to `axes3.n3d`: a line picked and left unchanged; Width chosen in the Scale Menu without scaling; opening and saving in EGA mode.

## Lines, where they changed

`axes3` has: colour 1, 0,0,0 to 1000,0,0; colour 2, 0,0,0 to 0,2000,0; colour 3, 0,0,0 to 0,0,3000.

| File | Lines in the file |
|---|---|
| `recolor` | the same three; the third is colour 5 |
| `add1`, `add1away` | the three, then colour 3, 1000,0,3000 to 1000,0,2000 |
| `snapline` | the three, then colour 3, 0,0,3000 to 1000,0,0 |
| `erase1` | the first two |
| `eraseall` | none. The cursor went to 0,0,0 |
| `movert` | 1000,0,0 to 2000,0,0; 1000,0,0 to 1000,2000,0; 1000,0,0 to 1000,0,3000 |
| `small50` | to 500,0,0; 0,1000,0; 0,0,1500, each from 0,0,0 |
| `large50` | to 1500,0,0; 0,3000,0; 0,0,4500, each from 0,0,0 |
