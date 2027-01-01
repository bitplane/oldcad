# Giga-CAD 1.0 (C64): one of each

Giga-CAD is by Stefan Vilsmeier and Stefan Lippstreu (64'er / Markt & Technik, 1986). All objects here are our own.

**How they were made.** VICE 3.9 `x64sc` with true drive emulation, in the box. Every drawing starts from a snapshot of the
empty editor, is made with the program's own commands, and is saved by the program (Disk > B. Objekt speichern, or
Makro > B for `ma.`) to a blank data disk; the files here were copied off that disk with `c1541`, unchanged. Corners were set
by writing the program's two cursor variables and pressing fire (`../../notes/how-to.md`), numbers were typed at the
program's own prompts. The program has no other export of an object (no DXF, no plot file); its pictures, large pictures,
film and printer output are in `../`.

**Opened again.** After all files were saved, VICE was stopped and started afresh. Each file was then loaded into the empty
program (`ma.mix` with Makro > A), and the picture is the editor's three views of what was loaded: side (top left, depth
runs across), front (top right), top (bottom right); the nine symbols are the program's. Because memory was empty before
each load, nothing else can be in a picture. `move6big` and `move5neg` lie far outside the editor's views: their pictures
are the main menu's front view after Zoom > C (best fit).

**Coordinates** are (a, b, c): a = depth (towards the viewer), b = right, c = **down**; one unit is one dot of the drawing
screen; a corner at screen pixel (x, y) is a = 0, b = x-160, c = y-100. "Screen square (x0,y0)-(x1,y1)" below is four
corners in the order top left, top right, bottom right, bottom left. Stored values are **cut down** (towards minus
infinity) to a tenth: 12.36 added to -30 gives -17.7.

`S` = the base square, screen (130,70)-(190,130), so b and c = -30..30, a = 0. `A`, `B`, `C` = screen squares
(110,60)-(130,80), (170,90)-(200,120), (120,120)-(130,130). `L` = the L-shaped hexagon (b,c) (-30,-40) (-10,-40) (-10,10)
(30,10) (30,30) (-30,30).

Pictures are `pictures/NAME.png`. The file is `ob.NAME.seq` (C64 name `ob.NAME`) unless the row says otherwise.

| Name | What is in it | Pair of: what differs | Opened |
|---|---|---|---|
| base | S | identical, byte for byte, to `../ob.square.seq` made in another session | yes |
| penta | one surface, screen (130,70) (160,50) (190,70) (180,130) (140,130) | base: 5 corners | yes |
| lshape | L (concave, 6 corners) | | yes |
| bowtie | one surface (130,70) (190,130) (190,70) (130,130): its edges cross | base: corner order | yes |
| poly30 | 30 corners (the most a surface may have) on a circle of radius 60, screen centre (160,100), rounded to whole pixels, first at (220,100), every 12 degrees downwards | | yes |
| twoab | A drawn first, then B (2 surfaces) | twoba: order | yes |
| twoba | B drawn first, then A | twoab: order in the file | yes |
| three3 | A, B, C | delfirst, macall, rulemix | yes |
| delfirst | `three3`, then Löschen > A: the first surface (A) deleted with `L`. B and C remain; no trace of A | three3: one surface gone | yes |
| delmac | A made a macro `aa` (Makro > H), then B drawn, then the macro deleted (Löschen > C). Only B remains, no macro name | twoab: A and its macro gone | yes |
| move4 | S moved with key 4 by 40 (depth): a = -40 | base: a | yes |
| move4n | key 4 by -25: a = +25 | base: a | yes |
| move6frac | key 6 by 12.3 (right): b = -17.7, 42.3 | base: b | yes |
| move6round | key 6 by 12.36: b = -17.7, 42.3 (byte-identical to move6frac) | move6frac: nothing | yes |
| move6tiny | key 6 by 0.1: b = -29.9, 30.1 | base: b | yes |
| move6big | key 6 by 3000: b = 2970..3030 | base: b | yes |
| move5neg | key 5 ("up") by -3000: c = 2970..3030 (far down) | base: c | yes |
| turn1 | S turned with key 1 by 30 (about the depth axis) | base: b, c | yes |
| turn2 | key 2 by 30 (about the vertical axis) | base: a, b | yes |
| turn3 | key 3 by 30 (about the left-right axis) | base: a, c | yes |
| scale8 | key 8 (height) by 2: c = -60..60 | base: c | yes |
| scale9 | key 9 (width) by 0.5: b = -15..15 | base: b | yes |
| scale0 | key 0 (all) by 3: b, c = -90..90 | base | yes |
| mirrorl | L stretched with key 9 by -1: every b negated | lshape: b | yes |
| dup2 | S, `+`, key 4 by 60: a second square at a = -60, not joined | base: one more surface | yes |
| prism3 | screen triangle (130,70) (190,70) (190,130), `+`, key 4 by 40, `*`: 5 surfaces (2 triangles, 3 sides) | | yes |
| prisml | L, `+`, key 4 by 40, `*`: 8 surfaces, a concave solid | | yes |
| deep7 | S, `+`, key 4 by 60, `*` (a cube), then the editor's Form, key 7 (depth) by 2: a = -120..0 | | yes |
| rulev1 | S, then Löschen > A, `V`, `1`: connection rule 1 | base: one byte, flag 0x40 | yes |
| rulev2 | the same with `V`, `2` | base: one byte, flag 0x80 | yes |
| rulemix | A, B, C; leafing: A left at 0, `+` `V` 1 on B, `+` `V` 2 on C | three3: two flag bytes | yes |
| erule2 | Löschen > E set to 2 **before** S was drawn with Fläche. The rule did **not** reach the file: identical to base | base: nothing | yes |
| macall | A, B, C, then Makro > H, name `mix`: one macro of 3 surfaces | three3: flags and the name | yes |
| mamix | `rulemix`'s three surfaces (rules 0, 1, 2), then Makro > H `mix` | macall: rules; rulemix: macro | yes |
| ma.mix (`ma.mix.seq`) | that macro saved on its own with Makro > B: a macro file | mamix: other layout | yes |
| mactwice | A made macro `aa`; Makro > G `aa` again under the name `bb`, the copy moved right by 50 | | yes |
| mactwo | two bodies of revolution, macros `aa` (line (130,150)-(160,150), 4 facets) and `bb` (line (170,140)-(190,140), 3 facets) | | yes |
| zdraw | one triangle drawn with Zeichnen (3D cursor, joystick): corners (0,-6,-2) (0,36,-2) (-6,36,4); the third is at another depth. The positions are where the joystick stopped, not typed | | yes |
| zline | Zeichnen, **two** corners and `←`: a surface of 2 points, (0,-6,0) and (0,24,0) (joystick). The program keeps it: this is the only way to a single line | zrule2: one corner fewer | yes |
| zrule2 | Löschen > E set to 2, then Zeichnen with three corners (0,-6,0) (0,24,0) (0,24,6) (joystick). The rule did **not** reach the file | erule2: the same with Fläche | yes |
| rotcyl | Rotation: line (130,150)-(190,150), 8 facets, 360 degrees, rule 0, macro `cyl`: open cylinder, radius 30, c = -30..30 | | yes |
| rotr3 | the same with rule **3** typed (the prompt takes it) | rotcyl: flag bits 6-7 | yes |
| rothalf | the same line, 4 facets, 180 degrees: a = 0..30 | | yes |
| rotcap | line (130,180) (130,150) (190,150) (190,180), 6 facets: closed cylinder, 18 surfaces (the end ones have two corners on the axis) | | yes |
| rotring | closed profile (140,140) (180,140) (180,160) (140,160) (140,140), 6 facets: a ring, radii 20 and 40, c = -20..20 | | yes |
| rotball | half circle of 6 steps, radius 50, centre (160,180), 8 facets, rule 2: 48 surfaces, 192 points | | yes |
| rotbig | half circle of 12 steps, radius 70, 24 facets, rule 2: 288 surfaces, 1152 points, 7806 bytes | | yes |
| pi.deep7 (`pi.deep7.prg`) | the program's picture of `deep7`, wire frame (Darstellen, then `S`) | pi.deep7p | yes (Disk > E) |
| pi.deep7p (`pi.deep7p.prg`) | the same with Modi > A, perspective, vanishing point 50, 300, 30 | pi.deep7: perspective | yes (Disk > E) |

## Not here, and why

- An empty object: with nothing in memory Disk > B does nothing.
- Points, circles, arcs, text, dimensions, hatching, colours, line styles, layers, holes: the program has none of them. Help
  circles (`C`) are not stored.
- `hv.`, `hz.`, `fi.`, shaded and hidden-line `pi.` pictures and printer output: in `../`.
- A body too large for memory (12 steps with 32 facets = 384 surfaces, 1536 points): the program refuses it and asks
  `Anzahl der Facetten` again, so there is no file.
- A coordinate beyond 3276.7: key 6 with 3300 ends the program with `?illegal quantity error in 8621`. No file.

## Reader

`../../notes/tools/obread.py [-v] FILE...` reads every `ob.` and `ma.` file here; `../../notes/format.md` describes them.
`giga-cad-fine.d64` holds all of these files under their C64 names (`erule2` is `ob.rule2` there).
The 35 files whose coordinates follow from typed numbers agree with the reader exactly. It does not read `pi.` files
(8192 bytes of C64 hi-res bitmap).
