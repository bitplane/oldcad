# CAD Vantage test drawings, second round

Drawn for these tests in CAD Vantage 1.00 (Gamma Software, 1992, shareware; it calls itself `1.00c` in the files). `*.dwg` are its own drawings, the only format it writes, and have nothing to do with AutoCAD's. `screen/NAME.png` is each one opened again after a restart, cut down to the drawing area.

The 33 files up to `symbol` were made in Wine (pictures 647x483, x = 4.84 X, y = 482 - 4.83 Y). The six `v*` files were made in real Windows 3.1 in DOSBox-X, because Wine lacks the vector fonts (pictures 675x436, view 0..154.69 by 0..100).

Plot scale is 20 units to an inch unless said. Colour black, line type solid, width 0 unless said. Text is Arial 24 point unless said (height .3333 in). Positions were typed.

## Settings and the header
| File | What |
|---|---|
| `opt0` | empty, every setting as the program starts (plot scale 100) |
| `opt1` | empty, after changing line colour, type and width, point colour, type and size, justification, text angle, selection colour, cursor increment, snap, and choosing Arial Bold. Differs only by one font entry |
| `lcblack` | one line 10,80 to 60,80 |
| `lcred`, `lcwhite` | the same line in 255,0,0 and in 255,255,255 (its picture is blank) |
| `ltdash`, `lwide` | the same line dashed, and 2 wide |
| `scale10` | the same line, plot scale 10. Only the header differs |

## One element
| File | What |
|---|---|
| `circle` | centre 60,50, radius 20 |
| `arc` | centre 60,50, radius 20, from 0 to 90 degrees |
| `ptplus`, `ptx` | a point at 60,50, size 2: plus, and x |
| `txbase` | `AB` at 60,50, left and top |
| `txang30`, `txsize36`, `txbold`, `txital`, `txunder`, `txstrike`, `txcb` | the same with one change: 30 degrees, 36 point (.5 in), bold, italic, underline, strikeout, centre and baseline |
| `symbol` | `abc` at 20,50 in Symbol and at 60,50 in Wingdings. Wine's Wingdings shows boxes |

## The font table
| File | What |
|---|---|
| `fnt1` | `AB` at 20,50 |
| `fnt0` | `fnt1` with the text deleted. The font entry stays |
| `fnt2` | `fnt1` reopened, plus `CD` at 20,20 with no font chosen (font -1) |
| `fnt3` | plus `EF` at 60,20 in Times New Roman (entry 1) |
| `fnt4` | plus `GH` at 60,70 in Arial 36 point (entry 0 again) |
| `pst1` | `EF` copied from `fnt3` and pasted at the same place into a new drawing. Both font entries come with it |

## Selection and editing
| File | What |
|---|---|
| `sel0` | line 10,90-40,70; circle 70,80 r10; arc 115,80 r10 0..180; plus point 20,40 size 2; `ABC` at 60,40 |
| `sel1` | `sel0` saved again with the elements selected. The same bytes |
| `xf0` | line 10,10-40,20 width 3; circle 60,60 r10 width 2; arc 90,60 r10 0..90 width 2; plus point 30,60 size 4; `ABC` at 70,20; `XY` at 20,80 at 30 degrees |
| `xfscl2`, `xfsclh` | `xf0`, all selected, scaled by 2 and by .5 about 60,40. Line widths don't change |
| `xfrot90` | `xf0` turned 90 degrees about 60,40 |

## Vector fonts (Windows 3.1)
All are `ABC` at 40,40, 36 point (.5 in). "True Type Fonts Only" was off.

| File | Font, baseline angle, orientation | On screen |
|---|---|---|
| `vr00` | Roman, 0, 0 | upright |
| `vra30` | Roman, 30, 0 | line and letters turned 30 |
| `vro30` | Roman, 0, 30 | the same pixels as `vr00` |
| `vra30o30` | Roman, 30, 30 | line at 30, letters turned about 60 and spread out |
| `vscript` | Script, 0, 30 | upright |
| `vmodern` | Modern, 0, 30 | upright |

In the six `v*` files the bytes after each font name's zero are leftover memory.
