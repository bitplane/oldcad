# X-CAD Designer 1.0 test drawings: one thing each

Made in X-CAD Designer Release 1.0 (Amiga, (C) 1989 Cadvision International), 1 January 2027, in FS-UAE. The
commands for each drawing are in `commands.txt`, under its name; the program ran them from its startup file and
saved with `close drawing name`. All coordinates are typed, in the sheet's units, from its bottom left corner.
Unless said otherwise the sheet is A4 (297 x 210 mm), layer 0, black, a plain pen.

- `NAME.xdr`: the drawing. `mark.sym`, `nest.sym`: the two symbols.
- `other/NAME.hpgl`: the program's HP-GL plot of the drawing opened again (40 units per mm). The program has no DXF.
  `other/everything.epson` (8-pin graphics, `scale 0.5`) and `other/everything.iff` (a picture of the screen) show
  its other two plot formats.
- `pictures/NAME.png`: the drawing opened again after the emulator was restarted (the title bar names it).
- `NAME.txt`: what the reader lists. Reader: `../../notes/tools/xdr.py`. Format notes: `../../notes/format.md`.

**Same drawing in the sister program.** Names marked * have the same name and, object for object, the same numbers
as the drawing in the X-CAD 2000 3.1 set (`programs/x-cad-2000/new/testdata/`). The one difference the reader sees
is the last 8 bytes of a dimension's point list, which hold rubbish in both.

All drawings listed here opened again.

## The earlier drawings

The files one folder up (`../`) are larger drawings from the first day; see `../README.md`.


## Lines, pens, layers and colours

| File (`.xdr`) | Holds | Differs from |
|---|---|---|
| `line01` * | one line (20,50)-(100,50) |  |
| `line02` * | as `line01`, ending at (120,50) | `line01` |
| `line03` * | one line (20,50)-(100,110) | `line01` |
| `lines2` * | `line01` and a second line (20,80)-(100,80) | `line01` |
| `layer5` * | `line01` on layer 5 | `line01` |
| `colred` * | `line01`, layer 0 coloured red (2) | `line01` |
| `colblue` * | `line01`, layer 0 coloured blue (3) | `line01` |
| `layers2` | (20,50)-(100,50) on layer 1 coloured red (2), (20,80)-(100,80) on layer 2 coloured blue (3) | `lines2` |
| `style3` * | `line01` in line style 3 (short dashes) | `line01` |
| `style7` | `line01` in line style 7 (dash-dot) | `line01` |
| `weight3` * | `line01`, weight 3 | `line01` |
| `width4` * | `line01`, 4 wide, outlined | `line01` |
| `width4f` * | `line01`, 4 wide, filled | `line01` |
| `dash52` * | `line01` with dashes 5 and gaps 2 (`font spacing 5,2`) | `line01` |
| `chglayer` | `line01`, then `change layer layer 5` | `line01` |
| `chgstyle` | `line01`, then `change font style 3 weight 3` | `line01` |

## Shapes

| File (`.xdr`) | Holds | Differs from |
|---|---|---|
| `string` * | joined line (20,50) (60,100) (100,50) |  |
| `strclose` * | the same, closed | `string` |
| `strrect` | `draw string rectangle` (20,50)-(100,90): one object | `rect` |
| `rect` * | `draw line rectangle` (20,50)-(100,90): saved as four lines |  |
| `polygon` * | filled triangle (20,50) (100,50) (100,90) |  |
| `polyhole` * | filled rectangle (20,50)-(100,100) with a hole (40,60)-(80,90) | `polygon` |
| `spline` * | spline through (20,50) (40,90) (60,50) (80,90) |  |
| `splclose` * | the same, closed | `spline` |
| `circle25` * | circle at (100,100), radius 25 |  |
| `circle40` * | circle at (100,100), radius 40 | `circle25` |
| `arc90` * | arc at (100,100), radius 25, from 0 to 90 degrees |  |
| `arc270` * | the same from 90 round to 0 degrees | `arc90` |
| `arcover0` | arc at (100,100), radius 25, from 330 to 30 degrees (across 0) | `arc90` |
| `ellipse` * | ellipse at (100,100), diameters 80 and 40, level |  |
| `ellrot` * | the same turned 30 degrees | `ellipse` |
| `ellpart` * | `ellipse` from 0 to 90 degrees only | `ellipse` |
| `fillet` * | lines (20,50)-(100,50) and (20,50)-(20,110), radius 20 fillet; level line picked first |  |
| `fillet2` * | the same, upright line picked first | `fillet` |
| `filletnt` | the same as `fillet2` with `notrim` | `fillet2` |
| `cpoint` * | construction point at (100,100) |  |
| `arrow` * | filled arrow, head at (20,50), tail to (100,50) (`arrowhead filled extension`): a polygon and a joined line |  |
| `arrowhd` | the arrowhead alone, tip (20,50), pointing from (100,50) | `arrow` |
| `arrowop` | `arrowhd` open, length 10, ratio 2 | `arrowhd` |
| `hatch45` * | hatching 5 apart in (20,50)-(100,100), at 45 degrees |  |
| `hatch135` * | the same at 135 degrees | `hatch45` |
| `hatch10` | `hatch45` with spacing 10 | `hatch45` |
| `hatchole` | `hatch45` with a hole (40,60)-(80,90) | `hatch45` |

## Things done to an object

| File (`.xdr`) | Holds | Differs from |
|---|---|---|
| `moved` | `line03`, then moved by (10,20) | `line03` |
| `copied` | `line03`, then copied by (10,20) | `line03` |
| `rotated` | `line03`, then turned 30 degrees about (20,50) | `line03` |
| `mirrored` | `line03`, then a mirrored copy about x = 120 | `line03` |
| `scaled` | `line03`, then scaled by 2 about (20,50) | `line03` |
| `stretch` | `line03`, then its end (100,110) stretched to (130,110) | `line03` |
| `broken` | `line03`, then broken in two at (40,65) | `line03` |
| `cross` | lines (20,50)-(100,50) and (60,20)-(60,80) |  |
| `trimmed` | `cross`, then the level line trimmed against the upright one, right part thrown away | `cross` |
| `deleted` * | `lines2`, then the second line deleted | `lines2` |

## Text

| File (`.xdr`) | Holds | Differs from |
|---|---|---|
| `textab` * | "AB" at (100,100), 6 high, 4 wide, left justified |  |
| `textcd` * | says "CD" | `textab` |
| `textht10` * | height 10 | `textab` |
| `textwid9` * | width 9 | `textab` |
| `textang` * | turned 30 degrees | `textab` |
| `textslnt` * | slanted 20 degrees | `textab` |
| `textctr` * | justified centre | `textab` |
| `textrt` * | justified right | `textab` |
| `textpen1` * | pen style 1 | `textab` |
| `textwt3` | pen weight 3 | `textab` |
| `textuni` | `spacing uniform` | `textab` |
| `text2ln` * | two lines, "AB" and "CD" | `textab` |
| `textls3` | `text2ln` with `linespacing 3` | `text2ln` |
| `textacc` | accented letters and signs: the Latin-1 bytes e9 e8 fc f1 c5 df a3 b0 b1 | `textab` |
| `textlong` | a long text: the alphabet in both cases and the digits, 62 characters, width 3, at (10,100) | `textab` |
| `textbox` | "AB" fitted to the rectangle (20,50)-(100,90) | `textab` |
| `textchg` | `textab`, then `change text height 10` | `textab` |
| `label` | label "Hole" with a filled arrow, points (50,50) (80,80) (100,80) |  |

## Dimensions

| File (`.xdr`) | Holds | Differs from |
|---|---|---|
| `dimhor` * | horizontal, (20,50) to (100,50), figure at (60,70) |  |
| `dimhor0` * | as `dimhor` with precision 0 | `dimhor` |
| `dimtrail` | `dimhor` with `text trailzero off` | `dimhor` |
| `dimfill` | `dimhor` with filled arrowheads | `dimhor` |
| `dimopen` | `dimhor` with open arrowheads, length 8, ratio 0.5 | `dimhor` |
| `dimdash` | `dimhor` with `arrowhead dash` | `dimhor` |
| `dimnoarr` | `dimhor` with `arrowhead none` | `dimhor` |
| `dimsup1` | `dimhor` with `suppresslead first` | `dimhor` |
| `dimsup2` | `dimhor` with `suppresslead both` | `dimhor` |
| `dimgap6` | `dimhor` with `leadgap 6` | `dimhor` |
| `dimext10` | `dimhor` with `leadext 10` | `dimhor` |
| `dimtxt8` | `dimhor` with the figure 8 high | `dimhor` |
| `dimver` * | vertical, (20,50) to (20,100), figure at (40,75) |  |
| `dimverh` | `dimver` with `text position horizontal` | `dimver` |
| `dimlin` * | linear (aligned), (20,50) to (80,130), figure at (40,100) |  |
| `dimang` | angular: corner (20,50), legs to (100,50) and (80,110), figure at (80,70) |  |
| `dimdia` * | circle at (100,100) radius 25 with a diameter dimension, picked at (125,100), figure at (150,130) |  |
| `dimrad` * | the same circle with a radius dimension | `dimdia` |
| `dimexp` | `dimhor`, then `explode dimension` | `dimhor` |

## Symbols

| File (`.xdr`) | Holds | Differs from |
|---|---|---|
| `symdef` * | a circle (30,100) radius 10 and a line (30,100)-(50,120), then saved as the symbol `mark` (handle (30,100)) |  |
| `sym1` * | `mark` placed at (100,100) |  |
| `symsc2` * | as `sym1`, scaled 2 | `sym1` |
| `symang45` * | turned 45 degrees | `sym1` |
| `symmirx` * | mirrored, `mirrorx` | `sym1` |
| `symmiry` | mirrored, `mirrory` | `sym1` |
| `sym2` | `mark` placed twice, at (60,100) and (140,100) | `sym1` |
| `symexp` | `sym1`, then `explode symbol` | `sym1` |
| `symchg` | `sym1`, then `change symbol scale 0.5` | `sym1` |
| `symnest` | `mark` at (100,100) and a line (100,100)-(140,100), defined as the symbol `nest` (handle (100,100)) |  |
| `symnest1` | `nest` (a symbol that holds a symbol) placed at (60,60) |  |

## Views, sheets, units and numbers

| File (`.xdr`) | Holds | Differs from |
|---|---|---|
| `vport` * | a viewport PLAN, 1:10 in metres, frame (20,20)-(120,90), with a line (0,0)-(0.5,0.5) in it |  |
| `vport2` | `vport` and a second view SIDE, 1:50 in metres, frame (150,20)-(270,90), with a circle r1 at (2,1.5) | `vport` |
| `vneg` | view NEG, 1:1 in mm, frame (20,20)-(220,170), origin at sheet (120,95), a line (-50,-30)-(50,30): negative coordinates |  |
| `sheeta3` * | `line01` on an A3 sheet | `line01` |
| `uinch` * | sheet 11 x 8 inches, line (1,2)-(5,2) |  |
| `umetre` * | sheet 11 x 8 metres, line (1,2)-(5,2) |  |
| `frac` | one line (20.123,50.456)-(100.789,50.987) |  |
| `bignum` | custom sheet 100000 x 70000 mm, line (1,2)-(99999,69999) |  |
| `empty` * | an A4 sheet and nothing else |  |

## Layer lists, grid, many objects

| File (`.xdr`) | Holds | Differs from |
|---|---|---|
| `grid10` * | `line01` after `select grid size 10` | `line01` |
| `lname` * | a layer list named WALLS (active layer 5), and `line01` on layer 5 | `line01` |
| `loff` * | the two lines of `lines2` on layer 5, which is switched off before saving | `lines2` |
| `many` | 300 objects: 200 short lines in 20 rows of 10, from (10+13c,10+9r) to (18+13c,16+9r) on layer r mod 4, and 100 circles r2 at (150+14c,12+18r) |  |
| `everything` | a bit of everything: rectangle, circle, arc, ellipse, spline, filled triangle, hatched square, string, cpoint, text, label, dimension, symbol `mark` |  |

## Notes on what the files show

- `sym2`: one `draw symbol` command with two places put the second one on layer 1, though layer 0 was active
  (the program's `verify entity` says the same). The first is on layer 0.
- `fillet` and `fillet2` differ only in which line was picked first; the arc of `fillet` goes the long way round.
- `deleted`: the second line's numbers are no longer in the file.
- `symmiry` is stored as the `mirrorx` flag and 180 degrees.
- `many` holds more than 255 objects, so the object numbers run past one byte.
- `loff`: the file marks the layer and its two lines as hidden, but opening it shows every layer again, so the
  picture has both lines (the same in X-CAD 2000).
- `textacc`: the typeface draws only Å £ ° ± of the nine characters. All nine are in the file.
- `arrow` is the same command as `arrow` in the X-CAD 2000 set (`arrowhead filled extension`).
- The HP-GL agrees with the typed numbers to the plot unit (`uinch` and `umetre` are plotted in real size,
  `bignum` much coarser).

## Not here

- An empty text: `draw text text "":` took the following lines of the startup file as its text and the program
  crashed (error 8000000B). Seen once.
- DXF: the program has none.
- `plot preferences` (a printout through the Amiga's printer driver).
- Epson and IFF plots of the other drawings: one of each is enough to read the format, and they hold pixels only.
