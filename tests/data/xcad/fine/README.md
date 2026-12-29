# X-CAD 2000 test drawings: one thing each

Made in X-CAD 2000 release 3.1 (Amiga, (C) 1995 DMI), flat part `Xcad2000`, in FS-UAE, by typed
commands. `commands.txt` has the commands for each drawing, under its name. All coordinates are
typed, in the sheet's units, from its bottom left corner. Unless said otherwise the sheet is A4
(297 x 210 mm), layer 0, black, a plain pen. `pictures/NAME.png` is the drawing opened again
after the program was restarted. None of the program's sample drawings is used.

Format notes: `../notes/format.md`. Reader: `../notes/tools/xdr.py`.

## Lines, pens, layers and colours

| File (`.xdr`) | Holds |
|---|---|
| `line01` | one line (20,50)-(100,50) |
| `line02` | as `line01`, ending at (120,50) |
| `line03` | one line (20,50)-(100,110) |
| `lines2` | `line01` and a second line (20,80)-(100,80) |
| `layer5` | `line01` on layer 5 |
| `colred`, `colblue` | `line01`, layer 0 coloured red (2) or blue (3) |
| `style3` | `line01` in line style 3 |
| `weight3` | `line01`, weight 3 |
| `width4`, `width4f` | `line01`, 4 wide, outlined or filled |
| `dash52` | `line01` with dashes 5 and gaps 2 |
| `lname` | a layer list named WALLS (active layer 5), and `line01` on layer 5 |
| `loff` | the two lines of `lines2` on layer 5, which is switched off before saving (after reopening, the program shows both lines all the same) |
| `deleted` | `lines2`, then the second line deleted |
| `grid10` | `line01` after `select grid size 10` |

## Shapes

| File | Holds |
|---|---|
| `string`, `strclose` | joined line (20,50) (60,100) (100,50), open or closed |
| `rect` | `draw line rectangle` (20,50)-(100,90): saved as four lines |
| `polygon` | filled triangle (20,50) (100,50) (100,90) |
| `polyhole` | filled rectangle (20,50)-(100,100) with a hole (40,60)-(80,90) |
| `spline`, `splclose` | spline through (20,50) (40,90) (60,50) (80,90), open or closed |
| `circle25`, `circle40` | circle at (100,100), radius 25 or 40 |
| `arc90`, `arc270` | arc at (100,100), radius 25, from 0 to 90 degrees, or 90 to 0 |
| `ellipse`, `ellrot` | ellipse at (100,100), diameters 80 and 40, level or turned 30 degrees |
| `ellpart` | `ellipse` from 0 to 90 degrees only |
| `fillet`, `fillet2` | lines (20,50)-(100,50) and (20,50)-(20,110), radius 20 fillet. The same but for the order of the two picks: `fillet` picked the level line first and its arc goes the long way round (270 degrees); `fillet2` has the quarter circle |
| `cpoint` | construction point at (100,100) |
| `arrow` | filled arrow, head at (20,50), tail at (100,50) |
| `hatch45`, `hatch135` | hatching 5 apart in (20,50)-(100,100), at 45 or 135 degrees |

## Text

`textab` is "AB" at (100,100), 6 high, 4 wide, left justified. Each of the others differs from it
in one thing:

| File | Difference |
|---|---|
| `textcd` | says "CD" |
| `textht10` | height 10 (the width follows, 6.667) |
| `textwid9` | width 9 |
| `textang` | turned 30 degrees |
| `textslnt` | slanted 20 degrees |
| `textctr`, `textrt` | justified centre or right |
| `textpen1` | pen style 1 |
| `text2ln` | two lines, "AB" and "CD" |

`label`: a label "Hole" with a filled arrow, points (50,50) (80,80) (100,80).

## Dimensions

| File | Holds |
|---|---|
| `dimhor` | horizontal, (20,50) to (100,50), figure at (60,70): 80.000 |
| `dimhor0` | as `dimhor` with precision 0: 80 |
| `dimver` | vertical, (20,50) to (20,100), figure at (40,75): 50.000 |
| `dimlin` | linear (aligned), (20,50) to (80,130), figure at (40,100): 100.000 |
| `dimdia`, `dimrad` | circle at (100,100) radius 25, with a diameter or radius dimension, picked at (125,100), figure at (150,130) |

There is no angular dimension: the program said "Insufficient locations entered" or drew
nothing. (The older `dimensions.xdr` has none either, though its command file asks for one.)

## Symbols, views, sheets

| File | Holds |
|---|---|
| `symdef` | a circle (30,100) radius 10 and a line (30,100)-(50,120), then saved as the symbol `mark` |
| `mark.sym` | that symbol, handle (30,100) |
| `sym1` | `mark` placed at (100,100) |
| `symsc2`, `symang45`, `symmirx` | as `sym1`, scaled 2, turned 45 degrees, or mirrored in x |
| `vport` | a viewport PLAN, 1:10 in metres, frame (20,20)-(120,90), with a line (0,0)-(0.5,0.5) in it |
| `sheeta3` | `line01` on an A3 sheet |
| `uinch`, `umetre` | sheet 11 x 8, line (1,2)-(5,2), in inches or metres |
| `empty` | an A4 sheet and nothing else |

The console covers the bottom of the screen, so the pictures cut off about the lowest 20 mm of
the sheet (the foot of the viewport frame in `vport`).

A symbol placing holds only the symbol's name: open `sym*` with `mark.sym` on the `SYMBOLS:`
path.

## Other formats

In `other/`: DXF (`output dxf`), each made from the reopened drawing of the same name. There are
no HP-GL or IFF copies: `plot hpgl to file` and `plot iff to file`, typed by script, left no files.
