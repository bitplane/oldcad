# Using MaxonCAD 2.5 (Amiga, 1994)

[![An adapter ring for a motor](pictures/maxoncad.png)](https://youtu.be/L9OHVemWsTE)

MaxonCAD is a flat drafting program for the Amiga, by MAXON Computer GmbH in Germany. Its menus and
messages are in German. Its drawings often end in `.mcdraw`, and many have no ending at all.

**These notes are from the demo of version 2.5, of 1994, and the demo can't save.** It opens
drawings, draws and prints. We used it on an Amiga 1200 with Kickstart 3.1. Things that were only
read about, and not tried, are marked *(not tried)*.

There's a [film of drawing an adapter ring for a motor](https://youtu.be/L9OHVemWsTE) in it.

## Getting it

The demo is on the Amiga Plus CD 2 of 1995, which is on
[DiscMaster](https://discmaster.textfiles.com/browse/4756/Amiga%20Plus%20CD%20-%201995%20-%20No.%202.iso/maxon/maxoncad_2.5-demo).
Its text says that all rights are reserved, and that it may not be copied or passed on without
permission. There's no time limit.

The full version cost DM 348 in 1994, and has [its own guide](maxoncad-full.md).

## Starting it

The program looks for its folders under two names. In an Amiga shell, with your own path:

```
assign CAD: Work:MaxonCAD
assign CADFONTS: CAD:cadfonts
assign BIB: CAD:bib
```

The third is for the symbol libraries. There's an installer too *(not tried)*. Then double-click
`maxoncad-demo`, and click OK in the title box.

The screen is 640 by 256 in 8 colours. Small circles look rough on it, but they're round on paper.

## Commands

There are three ways to give a command: hold the right mouse button for the menus, click the tools
at the right edge, or **type two letters over the drawing**, without Return. `l1` is a line and
`k1` a circle. The file `shortcuts` in the program's folder lists them all.

The command stays until you choose another. The line at the top right says what it wants next.

| Word | Meaning |
|---|---|
| Anfangspunkt, Endpunkt, Mittelpunkt | start, end, centre |
| Element(e) wählen | pick one or more objects |
| Lage der Maßlinie | where the dimension line goes |
| Drehpunkt, Drehwinkel | the point to turn about, the angle |
| Anzahl | how many |
| Ja, Nein, Abbruch, Zurück | yes, no, cancel, back |

`u` takes back the last step. **There's only one.** A second `u` brings it back.

## Positions

Everything is in millimetres, with Y up.

| To give | Do |
|---|---|
| Any place | click |
| An exact place | click the X field and type, then the Y field, then Return |
| Distance and angle from the last point | the same with the R and W fields |
| A place on the grid | `ra` switches the grid on and off, `rg` sets it. "festes Raster" keeps its size when you zoom |
| Where two lines cross, or a corner | `ps`, then click both |
| A centre | `pz`, then the circle |
| Top, side or bottom of a circle | `pq`, the circle, the side |
| Middle of two points | `pm`, then both |
| Square to a line | `pl`, the point, the line |

A click near a corner doesn't catch it by itself.

`z` zooms in: click the middle, then the edge. `v` shows everything, `+` and `-` go in steps.

## Drawing

| To | Type | Then |
|---|---|---|
| Line | `l1` | start, end |
| Parallel line, line square to another | `l3`, `l4` | what it asks |
| Tangent | `l6` | point, circle |
| Circle | `k1` | centre, edge. Or type the radius in the field that appears |
| Circle through three points | `k3` | the points |
| Arc | `b1`, `b2`, `b3` | centre and two points, two points and centre, three points |
| Ellipse | `e1`, `e2` | centre, corner, and for `e2` a turn |
| Rectangle | `re` | two corners |
| Shape with equal sides | `nk` | centre, radius, turn. The field N is the number of sides |
| Joined-up line | `py` | points, double-click the last |
| Wall | `dl` | start, end, side. The field D is its width |
| Opening in a wall | `db` | type its width in the field D, then click both lines |
| Text | `tl` | the start, then type |
| Dimension, level or upright | `bv` | two points, place of the line |
| Dimension along a slope | `bp` | the same |
| Diameter, radius | `bd`, `br` | circle, place |

Colours are `c0` to `c7`, line patterns `m1` to `m6` and widths `d1` to `d6`. They count for what you
draw next.

The field T in a dimension is for words before the figure, such as a sign for the diameter. It stays
for the next one.

### Hatching

1. `sb`, then click every edge of the area. The edges have to end at its corners. For a hole that
   stays empty, click its edge too.
2. `ss`, then click inside.
3. Bearbeiten > Selektion > Selektion löschen, before the next area.

`sg` takes the corners instead of the edges. `st` chooses the pattern, its size and its angle.

## Changing

Most of this is in the menu Bearbeiten.

| To | Type or choose |
|---|---|
| Delete | Element löschen, then the object |
| Trim a line | `t1`, the end that stays, the line to cut at |
| Make two lines meet | `t2`, both lines |
| Round a corner | `r2`, both lines, a click where the centre belongs |
| Cut off a corner | `f2`, both lines |
| Move, turn | Element ändern > Verschieben, Drehen |
| Stretch | Element ändern > Dehnen: two corners round the part that moves, from, to |
| Mirror a copy | `kf`, the object, two points on the mirror line |
| Row of copies | `mv`, the object, from, to, how many |
| Copies round a centre | `md`, the object, the centre, 0, the angle, how many |
| Pick several objects | `sm`, two corners |
| Pick only some kinds | Selektion > Selektionsfilter |
| Take a rectangle apart | Gruppe > Gruppierung lösen |

The number of copies doesn't include the first one.

## Layers and symbols

Ebene > Neue Ebene makes a layer. Ebenenaktivität lists them: S is visible, B can be edited, and a
click on the name makes it the one that you draw on.

`sy` opens the symbols, with a small picture of each. Pick a library, a symbol and a place. Four
libraries come with the demo, for electrical work, hydraulics, buildings and furniture. Load one
with Symbole > Bibliothek laden. You can make symbols of your own, but the demo can't save them, so
they're gone when it closes.

## Files

| To | Menu Zeichnung |
|---|---|
| Open a drawing or a DXF | laden |
| Count the objects | Statistik |
| Print | Zeichnung ausgeben > Drucker |

**What the demo refuses:** saving a drawing, a DXF or a library, and plotting. The commands for
PostScript and for pictures do nothing and don't say so. The settings can be saved.

**Printing works.** Set up a printer in the Amiga's own preferences first. In the print window,
"Dichte" is the density, "90° gedreht" turns the page and "Zeichnungsmaßstab" keeps the size. With an
HP DeskJet driver at 300 dots an inch, a frame of 192 by 142 mm came out at 192.1 by 142.5.

## Traps

- **Text doesn't end by itself.** Letters that you type for the next command land in the text.
  Return and Escape don't help. Choose the next command from the menu or the tools.
- **Choose Element löschen before you pick.** It ignores what was picked earlier.
- **Objects stay picked after a copy or a hatching**, and the next command uses them again. Clear
  them with Selektion löschen.
- Hatching spreads over everything around if an edge runs on past the area.
- With the grid on, clicks on objects often miss. Switch it off, or click where a grid point lies on
  the line. Pick text and dimensions by their letters.
- Clicks in the whole view can be a millimetre off. Zoom in or type the numbers, and check the
  dimensions.
- The Generic printer driver crashes the Amiga, because it can't print pictures.
- If a drawing's symbol library isn't where the drawing expects it, the symbols are missing and there's
  no warning.
- "Die Zeichnung wurde mit einer neueren Version von MaxonCAD erstellt" means that the file is too new
  for 2.5.

## What it's good at

Machine parts: round things with holes, sections with hatching, and dimensions. Trimming, rounding,
mirroring and copying round a centre each take a few clicks, and the printed page is much finer
than the screen. The one-step undo is its weak point, and with the demo a drawing lasts only as long as the
program is open.
