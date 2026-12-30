# CADPAK-64 test drawings

Our own drawings, made in CADPAK-64 ((C) Roy Wainwright, published by Abacus Software), keyboard version in VICE.
Small paper 4.5625 x 3.21875 in, coordinates in inches from the lower left, black on white.
`p.NAME` = the file (PRG with load address); `cadpak-test.d64` = the same files on one disk; `p.NAME.png` = rendered by
`../notes/tools/cadpak_read.py`.

**All files below were restored in CADPAK after a fresh start**: `reopened/p.NAME.png` = emulator screenshot of that.
`p.NAME.png` = the same file rendered by our reader.

- `p.blank`: cleared screen: only the black paper frame (pair with every other file)
- `p.line-solid`: one solid line (LINE, solid, any) from (0.5,0.5) to (3,2.5) inches
- `p.line-dash`: the same line, dashed (pair with line-solid)
- `p.linebox`: solid line (0.5,0.5)-(3,2.5) and a box drawn over it with the keyboard cursor; box corners not typed, see the picture
- `p.circle`: circle, centre (2.25,1.6), radius point (3.25,1.6)
- `p.arc`: arc from (1,1) to (3,1), centre point (2,2)
- `p.ellipse`: ellipse, long-axis end (0.5,1.6), side point (2.25,2.3), centre (2.25,1.6)

## Second set (`cadpak-test2.d64`), same paper and units
All restored in CADPAK after a fresh start (`reopened/`); `z.test` was read back with FILL, PATTERN, READ. Points are in inches from lower left.

- `p.rays`: RAYS from (2.25,1.6) to (3.5,2.5), (3.5,0.7) and (1,2.5)
- `p.points`: `p.rays` plus POINTS: six single dots at y 0.6, x 2.6, 2.8, 3.0, 3.2, 3.4, 3.6
- **Pair, fill pattern:** `p.pat1` and `p.pat4`: box (1,0.5)-(3,2.5) filled at (2,1.5). `p.pat1` = the pattern the list
  marker starts on (2nd from the top, bricks); `p.pat4` = three cursor-downs further (5th, upright stripes)
- `p.patmod`: as `p.pat1`, but with the bricks edited in the pattern editor: one dot of the 8 x 8 pattern added
  (255 more pixels than `p.pat1`, none fewer)
- `z.test`: the pattern set holding that edit (otherwise the program's own seven patterns, which are part of the
  program). Saved by the pattern editor; read back in a fresh start, the pattern memory matched the file byte for byte.
  `z.test.png` = our rendering of the seven
- **Pair, text size:** `p.text-n` (normal) and `p.text-l` (large = double height and width): `abc 123` set at (0.5,2.5),
  character set 3 (upper/lower case)
- `p.sizes`: `p.text-l` plus `height 2` (height x2) at (0.5,1.8), `width 2` (width x2) at (0.5,1.2), and at y 0.6 one
  string each in character sets 1 (x 0.5; shifted `ABC`, shows as graphics symbols), 2 (x 1.5; `abc`, reversed)
  and 4 (x 2.5; `Abc`, reversed)
- **Object:** `o.obj`: object sheet with one object of ours, a letter F (8 x 11 dots, a gap under its top bar),
  in the middle place of the sheet
- `p.useobj`: that object placed twice with USE OBJECTS: NORMAL with lower left (0.5,0.5), upper right (0.74,0.76);
  TURN with first point (3,1.6), second point (2.5,1.1), which came out turned 180 degrees. Both are at original size

- `p.plate`: the guide's worked example, saved by the program: box (.5,.5)-(3.5,2), circle centre (2,1.25) with radius point
  (2.4,1.25), two dimension lines with ticks, text `3.00 in` and `1.50`. `p.plate.png` is drawn by our reader.

## The film's drawing

- `p.hoe` (9266 bytes): a wheel hoe from the side, made in the program for the film. Small paper, units `in`, 16 per paper
  inch; points typed as x,y from the lower left. Ground (2,2)-(71,2); circles centre (16,14) with radius points x 28, 26,
  18; six rays from the centre to (26,14) (21,22.7) (11,22.7) (6,14) (11,5.3) (21,5.3); solid fill at (27,14); beam, shank
  and blade (16,14)-(36,10)-(37,4)-(45,2); dashed: (16,14)-(62,32)-(68,32), (36,10)-(44,25); solid:
  (16,14)-(58,40)-(64,40), (36,10)-(41.5,30); text `old 30` at (61,30), `new 38` at (58,43.5), `wheel hoe` at (4,48),
  `brace 20 3/4` at (47,20). CADPAK-64 by R. C. Wainwright. `p.hoe.png` (also in `reopened/`) is the program's own screen
  after a fresh start, CLEAR with the same answers, and restore from drive 9.
