# Finer test drawings, CAD project 1.3 demo (Atari ST)

Program: CAD project 1.3, demo version, D. Schwarzstein Software, 1987 (Dieter Schwarzstein, Arne Schween, Claus Seyfarth), run in
Hatari 2.6.1 as a mono ST under EmuTOS 1.3. All drawings are ours, made 29 and 31 December 2026 by scripts that type positions into
the program's dialogs or click screen dots (normal view, 1 dot = 0.375 mm). `.CAD` is the only format the demo writes: no export,
no plot or print. Scripts: `../../notes/tools/fine/`; format: `../../notes/format.md`; check: `python3 ../../notes/tools/verify.py .`

Unless a row says otherwise: sheet A4 landscape, mm, scale 1:1, positions in paper mm from the top left, y down, solid line, pen 1,
rectangles filled white with an outline. **Every file was opened again in a freshly started program** (several per run, the area
emptied between them); `pictures/NAME.png` is the screen after that, from the file of that name. The icon columns hide the leftmost
and rightmost 9 mm or so. SHA0, SHA3, SHA5, UNITM and SCALE5/10/25 look the same as BLINE on screen: what differs is in the header (or nowhere, for UNITM).

## Lines and their attributes (base: BLINE)
| File | Contents | Pair with, and what differs |
|---|---|---|
| BLINE | line (60,40)-(140,40) | base |
| PEN2, PEN8 | the line with pen `Nr.2`, `Nr.8` | BLINE: width |
| DOTS5 | the line with `Alternativ Breite in Pixeln` 5 | BLINE: width; stored like pen 3 |
| LSTYLE4 | the line with the fourth line icon (dash-dot) | BLINE: line type (dotted and dashed: `../LINEDOT`, `../LINEDASH`) |
| ARROW1, ARROW2 | arrow at the first point, at the last point | BLINE: one flag |
| ARROWS | arrows at both ends | ARROW1, ARROW2 |
| LCOLOR | the line with `LINIEN-TEXTFARBE` clicked: white | BLINE: colour. **The picture is blank**, rightly (white on white) |

## Rectangles, fills, order (base: BRECT)
| File | Contents | Pair with, and what differs |
|---|---|---|
| BRECT | rectangle (60,60)-(120,100) | base |
| RRECT | rounded rectangle, same box, from its dialog | BRECT: shape |
| ROT45 | BRECT turned by the `ROTATION` icon: 45 degrees about (90,80) | BRECT |
| OVWHITE | line (40,80)-(140,80), then BRECT over it: the line is hidden in the middle | base of the next three |
| OVNOFILL | the same with `No Pattern` (no fill): the line shows | OVWHITE: fill |
| OVTRANSP | the same with `TRANSPARENT`: the line shows | OVWHITE: transparent flag |
| OVNOLINE | the same with `No Line`: white gap, no outline | OVWHITE: outline flag |
| PATTERNS | forty rectangles, one for each box of the pattern window: column c (0-4), row r (0-7) at (40+45c, 20+22r)-(70+45c, 35+22r). The first (c0 r0) is the white box, c0 r1 the black one | picture is the overview |
| FRONT | black rectangle (60,60)-(120,100), then brick rectangle (90,80)-(150,120) on top | base of BACK |
| BACK | the same, then `IN DEN HINTERGRUND` on the brick one: its records move to the front, black is on top | FRONT: order |

## Circles, arcs, polygons
| File | Contents |
|---|---|
| CIRC | circle, centre (60,60), diameter 40 |
| ARC | the same circle from 30 to 120 degrees, radius rays off |
| ARCRAYS | ARC with `Radiusstrahlen` switched on: one bit differs |
| ARCX0 | arc from 330 to 30 degrees (across 0) |
| NGON3 | triangle: centre (60,60), diameter 40, first corner at 0 degrees; a group with a centre cross |
| NGON12 | 12-gon: same centre and size, first corner at 15 degrees |
| POLYCL | closed polygon clicked at dots (100,100) (300,100) (300,260) and (100,100) again: mm (37.5,37.5) (112.5,37.5) (112.5,97.5) |
| TANGENT | circles (80,80) d40 and (180,80) d60, both selected, `TANGENTENKONSTRUKTION`: the program adds two tangents and four radii to the touching points |
| DIVIDE | line (60,80)-(140,80), `STRECKE TEILEN` into 3, linear: two tick marks as separate 3 mm lines |

## Things done to an object, groups
| File | Contents | Pair with |
|---|---|---|
| MOVED | BRECT dragged by dots (100,40): (97.5,75)-(157.5,115) | BRECT |
| RESIZED | BRECT with a corner handle dragged with the right button: (57.43,58.29)-(122.57,101.71), about the same centre | BRECT |
| CRESIZE | circle (80,80) d40 with a handle dragged the same way: a circle of d 5.71 (no ellipse comes out) | CIRC |
| SCALED | polygon (60,60) (120,80) (60,100), closed, enlarged about its centre by a handle drag: box (-42.86,-8.79)-(222.86,168.91), over the sheet edge | |
| DELETED | two lines (y 40 and 60), the second deleted: not in the file | UNGRP |
| UNGRP | two lines (60,40)-(140,40), (60,60)-(140,60), grouped and ungrouped again: same as never grouped | DELETED, NEST |
| NEST | the two lines grouped, a circle (100,100) d40 added, all grouped: a group in a group | UNGRP |

## Numbers, sheets, units, scales
| File | Contents |
|---|---|
| NEG | line (-30,-20)-(60,40): negative positions are kept (the minus was typed on the numeric keypad; the script's main-row `-` arrives as `/`) |
| BIG | line (60,40)-(1000,700), far off the sheet |
| FRAC | line (60.125,40.875)-(140.625,41.375) |
| SHA0, SHA3, SHA5 | line (60,40)-(140,40) on A0, A3, A5 landscape (portrait: `../PORTRAIT`) |
| UNITIN | unit `Inch`, line typed (2,1)-(5,1): stored (50.8,25.4)-(127,25.4) |
| UNITM | unit `M`, line typed (0.06,0.04)-(0.14,0.04): stored (60,40)-(140,40) |
| SCALE5, SCALE10, SCALE25 | scale 1:5, 1:10, 1:25; typed real sizes (300,200)-(700,200), (600,400)-(1400,400), (1500,1000)-(3500,1000): all stored (60,40)-(140,40), scale in the header. Opening one asks `Neuer Maßstab - übernehmen?` |

## Text (base: TBASE, `ABC` typed at dot (160,160) = (60,60))
| File | Contents |
|---|---|
| TBASE | `ABC`, size 10 |
| TSIZE6, TSIZE8, TSIZE12 | size button 6, 8, 12 pressed first. 6 and 8 look almost alike on screen and have the same box |
| TFETT, TKURS, TOUT, TUNDER, TDRAFT | bold, italic, outline, underlined, draft (grey) |
| TROT90 | `ABC` typed at dot (200,200) = (75,75), selected and turned once by 90 degrees: another record type |
| TLINES | three lines `FIRST LINE`, `second line`, `3rd` |
| TSYM | `0123456789 !"#$%&()*+,-./:;=?@` as typed: the `-` shows and is stored as `/` (the scripted key, not the program) |
| TLONG | `ABCDEFGHIJKLMNOPQRSTUVWXYZ`: one word too long for one record |

## More at once
| File | Contents |
|---|---|
| ALL | rectangle (40,40)-(120,90) and circle (150,65) d40 in the brick pattern, pentagon (200,65) d40 turned 90, dashed line y=110 and solid line y=120 from x=40 to 230, half circle (80,65) d30, text `PLATE 1` |
| MANY | 300 points: 20 x 15, x = (80+24i) x 0.375, y = (40+22j) x 0.375 mm. 1,200 records |

## Not here, and why
- **Copy** (`KOPIEREN`): the demo ended with an error at the save after copying, so no file.
- **Mirrored, distorted**: the right-button handle drag only resized; no other way found. **Ellipse**: none.
- **Symbols / libraries**: the library window can only be left by ending the program, so a placed part was never saved.
- **Dimensions**: automatic ones are full version only; write them as lines and text. **Hatch** is a fill pattern (PATTERNS).
- **Slot and pocket** (`TASCHE / NUT`) crash under EmuTOS. **Transform** is full version only.
- **Umlauts**: could not be typed with this keyboard setup. Spline, bisector, radius, lengthen, shorten, fillet, fill area: not tried.
- The demo's object limit (1500) was not tried. `../` holds the first set (point, freehand, screen file, portrait and others).
