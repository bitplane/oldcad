# KOMPAS-3D LT V8 Plus: second set of drawings

Program: KOMPAS-3D LT V8 Plus, ASCON, 2006, in Russian, the maker's free edition, under Wine 11. These add to the set in the folder above; they cover what that one lacks, mostly in pairs that differ in one thing.

Made by the program's own scripting interface (KOMPAS API 5, and API 7 for the views). All were opened again in the program after a restart; the picture in `pictures/` is the program's screen with the file open, its name checked in the title bar. Fragments and parts are zoomed to fit, so pictures of things that differ only in size look alike.

Some pictures are the same, as the difference doesn't show: a layer's name, a view's name, a group, a material, the format, the order of line and fill, italic asked for, a deleted line beside a hidden one, and parts that differ only in size or place.

Millimetres, X right, Y up, angles against the clock from the right. Line styles by the API's number: 1 main (blue), 2 thin, 3 centre. Lines are main unless it says otherwise. Colours are red, green, blue.

Formats: `.frw` fragment, `.cdw` sheet, `.m3d` part, `.frt`, `.cdt`, `.m3t` their templates. LT writes nothing else: by its own help, DXF, DWG, IGES, STEP, pictures and the older KOMPAS versions (5.11, V8 full) are for the paid program, and so are `.kdw` and `.spw`.

The dates inside these files are the real ones, 1 January 2027 (the first set's are set to 2006). Sheets hold the path where the program was installed (`C:\Program Files (x86)\ASCON\...`). The descriptions were typed; the reader in `notes/kompas.py` gives back the typed coordinates of 24 files checked by script, and the boxes' sizes.

## Lines, arcs, fills

"Base line" is 0,0 to 30,10 (`line` in the first set).

| File | What is in it | Differs from |
|---|---|---|
| `empty.frw` | nothing | |
| `line-negative.frw` | -12.5,-7.25 to 40,20 | |
| `line-third.frw` | 1/3,2/3 to 100/3,200/7 | |
| `line-huge.frw` | 0,0 to 1000000,500000 | |
| `line-tiny.frw` | 0,0 to 0.01,0.005 | |
| `line-deleted.frw` | base line; a second one, 5,20 to 25,40, drawn and deleted | `line` |
| `line-moved.frw` | base line moved by 10,5 | `line` |
| `line-turned.frw` | base line turned 90 degrees round 0,0: to -10,30 | `line` |
| `line-mirrored.frw` | base line mirrored in the Y axis: to -30,10 | `line` |
| `line-copied.frw` | base line and a copy 10 higher | `line` |
| `arc-zero.frw` | centre 12,7, radius 5, from 300 through 0 to 60 degrees | `arc` |
| `circle-thin.frw` | centre 12,7, radius 5, thin | `circle` |
| `fill-red.frw` | red (255,0,0) fill of the circle 20,20, radius 15 | |
| `fill-blue.frw` | the same, blue | `fill-red` |
| `fill-hole.frw` | red, with a hole of radius 6 | `fill-red` |
| `fill-red-under.frw` | red as above, then blue, centre 32,20, over it | |
| `fill-blue-under.frw` | blue at 32,20 first, red at 20,20 over it | `fill-red-under`: order |
| `order-line-first.frw` | line -20,0 to 20,0, then a red fill, radius 10, at 0,0 | |
| `order-fill-first.frw` | the fill first, then the line. The program shows the line on top in both, and stores the line first in both | `order-line-first`: order drawn |
| `hatch-45-3.frw` | square of 30 at 0,0, hatched at 45 degrees, step 3 | |
| `hatch-75-3.frw` | 75 degrees | angle |
| `hatch-45-6.frw` | step 6 | step |

## Layers

Two lines: 0,0 to 30,10 on layer 0, and 0,10 to 30,20 on layer 1.

| File | Layer 1 | Differs from `layer-base` |
|---|---|---|
| `layer-base.frw` | "Walls", red | |
| `layer-renamed.frw` | "Doors" | name |
| `layer-colour.frw` | colour 0,160,0 | colour |
| `layer-locked.frw` | locked (state 1 in the script, 4 in the file); shown dotted | state |
| `layer-hidden.frw` | hidden (state 2); its line isn't shown | state |

## Text

"Pipe 25" at 0,0, 5 high, width 1, font GOST type A, italic.

| File | What is in it | Differs from `text-base` |
|---|---|---|
| `text-base.frw` | as above | |
| `text-high.frw` | 10 high | height |
| `text-45.frw` | at 45 degrees | angle |
| `text-wide.frw` | width 1.5 | width |
| `text-italic.frw` | italic asked for, which is the default anyway: same picture | nothing meant to |
| `text-italic-off.frw` | upright | italic |
| `text-bold.frw` | bold | bold. Added after the others: italic too |
| `text-underline.frw` | underlined | underline |
| `text-red.frw` | letters red | colour |
| `text-arial.frw` | font Arial | font |
| `text-russian.frw` | typed "Труба Ø25 — ёж, Щит №3"; the program keeps O for Ø | text |
| `text-latin1.frw` | typed "Café üß 45° ±0,1"; kept as "Cafe u? 45° ±0,1" | text |
| `text-long.frw` | "part 101; part 102; " and so on to "part 120; " in one line | text |
| `text-three-lines.frw` | "First", "Second", "Third" on three lines | lines |

An empty text was refused by the program, so there is no file for it.

## Macros, groups, dimensions, more

"The pair" is a circle of radius 5 round 10,10 and a thin line from 0,0 to 20,3.

| File | What is in it | Differs from |
|---|---|---|
| `macro-one.frw` | the pair as a macro | |
| `macro-two.frw` | a second macro 30 to the right | count |
| `macro-moved.frw` | moved by 30,0 | `macro-one` |
| `macro-turned.frw` | turned 90 degrees round 0,0 | `macro-one` |
| `macro-scaled.frw` | drawn scaled 2 along X, 1 along Y: circle of radius 10 round 20,10, line to 40,3 | `macro-one` |
| `macro-nested.frw` | a macro with a line -5,-5 to 25,-5 and `macro-one`'s macro inside | nesting |
| `group-named.frw` | the pair, not a macro, as a group named "Pipes" | |
| `group-two.frw` | group "Rails": lines 30 long at y = 0, 10, 20. Group "Wheel": circle radius 5 at 15,40 | |
| `dim-40.frw` | line 0,0 to 40,0 and its size, 12 above | |
| `dim-42.frw` | 42 long | `dim-40`: length |
| `dim-typed.frw` | 40 long, the size reads 55, typed | `dim-40`: text |
| `many.frw` | 300 circles of radius 3 at 10 x i, 10 x j, i 0 to 19, j 0 to 14 | |
| `everything.frw` | frame 100 x 70, circle, half circle (thin), hatched circle, green triangle, point, centre line, text, the pair, a size 100 | |
| `template-line.frt` | the base line | format |

## Sheets

Standard frame, upright A4, unless it says otherwise.

| File | What is in it | Differs from |
|---|---|---|
| `sheet-a0.cdw`, `sheet-a1.cdw`, `sheet-a2.cdw` | empty A0, A1, A2, upright | format number |
| `sheet-a3-upright.cdw` | empty A3, upright (the first set has it lying) | `sheet-a3` |
| `sheet-a4-lying.cdw` | empty A4, lying | orientation |
| `sheet-a4x2.cdw` | A4 taken twice: 297 x 420, looks the same as `sheet-a3-upright` | multiple |
| `view-1to1.cdw` | one view "Front" at 60,150, 1:1: line 0,0 to 40,10, circle radius 10 round 20,20, size 40 | |
| `view-2to1.cdw` | scale 2 | scale |
| `view-half.cdw` | scale 0.5 | scale |
| `view-turned.cdw` | turned 30 degrees | angle |
| `view-renamed.cdw` | view named "Side" | name |
| `template-sheet.cdt` | a line 50,100 to 80,110 | format |

## Parts

"Box": 30 x 20 from 0,0 on XY, 12 up, part name "Box", Сталь 10, 7.82 g/cm³, colour 135,135,145.

| File | What is in it | Differs from `box-base` |
|---|---|---|
| `box-base.m3d` | the box | |
| `box-high.m3d` | 15 high | height |
| `box-moved.m3d` | from 5,3 | place |
| `box-negative.m3d` | from -40,-30 | place |
| `box-big.m3d` | 3000 x 2000 x 1200 | size |
| `box-small.m3d` | 0.3 x 0.2 x 0.12 | size |
| `box-renamed.m3d` | part name "Bracket" | name |
| `box-red.m3d` | red | colour |
| `box-material.m3d` | "Oak", 0.7 g/cm³ | material |
| `box-hole.m3d` | hole of radius 5 through at 15,10 | one step |
| `box-hole-excluded.m3d` | the same, the hole excluded from the part (crossed in the tree) | `box-hole`: one flag |
| `cylinder.m3d` | radius 8 round 10,5, 25 high | |
| `cone.m3d` | turned about the X axis: radius 10 at x = 0, point at x = 25 | |
| `pattern-round-six.m3d` | disc of radius 30, 8 high, one hole of radius 4 at 20,0 and an axis through the disc, the hole repeated to six | |
| `mirror-block.m3d` | plate from -30,-20 to 30,20, 10 high, a block x 10 to 20, y -4 to 4, 6 high on it, mirrored in the ZY plane | |
| `sweep.m3d` | circle of radius 4 along a path: 20 straight, a quarter turn of radius 15, 15 straight, in the ZX plane | |
| `sketch-only.m3d` | the rectangle's sketch, no solid | |
| `plane-only.m3d` | a plane 15 above XY, no solid | |
| `template-box.m3t` | the box as a template | format |

## Not here

Surfaces, space curves and imported bodies weren't tried. Assemblies, sheet metal, parts lists, inserted fragments and pictures aren't in LT.
