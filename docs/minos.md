# Using MINOS 2.2 (Windows, 1998)

[![A new foot for an old shed post](pictures/minos.png)](https://youtu.be/abU8v3Xx9Hc)

MINOS is a solid modeller by Régis Le Boité of France, made between 1989 and 1998. You build shapes
by pulling and turning outlines, then cut, join and overlap them. It also has curved patches.
Drawings are `.IDS`, libraries of parts `.CLB`.

These notes are from using version 2.2 of 1998, in English, under Wine. Things that were only
read about, and not tried, are marked *(not tried)*.

There's a [film of drawing a new foot for an old shed post](https://youtu.be/abU8v3Xx9Hc) in it.

## Getting it

It's free. The maker's page called it "Full freeware", and it asks for no key. The page is gone,
but copies are left:

- [DiscMaster item 12772](https://discmaster.textfiles.com/browse/12772), in `11000.zip`, folder
  `AOLDLs/WIN_ CAD & Tech Drawing/MINOS_ V2.2 Solid Modeling CAD`, file `mfw22.zip`
- the [Wayback Machine](https://web.archive.org/web/20051124045907/http://perso.wanadoo.fr:80/rleboite/binaries/mfw22.zip)

Unpack it and run `SETUP.EXE`. It puts the program, `mfw.exe`, into `C:\Program Files\Minos`. Start it
**from that folder**, or it won't find its menus.

## The window

There is no menu bar. The pictures on the left are the menu. A click opens the next set, and the
word MINOS at the top goes back. Hold the mouse still over a picture to see its name and code.

It's quicker to type the code: `-`, the code, Return. `-BOX` makes a box. The codes below are
used that way.

A command opens a small box at the top left with a line for each thing it wants. The white line is
the current one.

| To do | Do |
|---|---|
| Give an object | click it |
| Give several | click them, then Return |
| Give a point | click, or type it (see below) |
| Change a setting, such as SOLID to SURFACE | click its line |
| Finish | Return |
| Leave the command | Esc. If the white line wants a number, press Return first |

Messages come up at the top right. "Branch not found" means that this part was never written.

**Look before you type.** Letters typed when no box is open are commands too. A list of points
that went astray emptied our drawing. There's no undo, only `-RECO` for deleted objects.

## Exact points

Type `n`, then the point, then Return:

    n
    X10,Y20,Z0        Return
    X30,Y20,Z0        Return
                      Return (no more points)

`n` is only needed before the first one. `DX5` counts from the last point, and what you leave
out stays the same. So `DX20` is 20 further in X.

The unit is a setting: `-FILE`, the picture with the tools, then the line Units. Click it for
millimetres, centimetres, metres, kilometres, inches or feet, then Return. It counts from the next
start. The numbers in a drawing are never changed: one in centimetres that is opened and saved in
millimetres becomes ten times smaller, without a message.

## Views

It starts with four: front, left, top, and one from a corner. `-TOP`, `-FRON`, `-LEFT`, `-RIGH`,
`-BOT`, `-DOS` (back) and `-AXO` (corner) fill the window with one. `-MU4` brings back four.

**In the top view, X runs down the screen and Y to the right.**

With the mouse in a view, Page Up and Page Down zoom, and the arrow keys turn it. End brings the
spot under the mouse to the middle. `-AXO` or another view starts afresh.

**A shaded picture:** make a lamp with `-LAMP`. Click DIRECT, give two points for where the light
comes from and goes to, then Return. It shows as a red line. Go to the corner view, type `-SHAD` and click
the red line. The next change of view brings the lines back.

A circle lies flat in the view that you click or work in. So to draw one that stands up, go to the
front or left view first.

## Outlines

| To do | Code |
|---|---|
| Open line with corners | `-POLY` |
| Closed shape | `-SHAP`, with at least three corners. It closes by itself |
| Rectangle | `-RECT` |
| Circle | `-CTR`: radius, Return, then the centre |
| Arc through three points | `-ARC3` |
| Curve by control points, through points | `-CDES`, `-CPAS` |
| Shape with holes | `-HOLE`: the outer shape, then the holes |
| Lines, arcs and curves as one line | `-STR` |

We couldn't round a corner with `-FILT`, neither on a line with corners nor between two lines.

If a click says "Element not found" in `-DEST`, `-ERA`, `-HTCH` or `-HOLE`, type the object's name
instead (`$PLYN_2`, `$SHAP_1`). A box that has found an object shows its name.

## Solids

| To do | Code |
|---|---|
| Box | `-BOX`, two opposite corners |
| Round bar | `-CCYL`, two ends of the axis, then the radius |
| Cone | `-CONE`, two ends, two radii |
| Pull a shape | `-CYL`, the shape, then two points for how far and which way. It can lean |
| Turn a line or shape round an axis | `-REVO`. For an open line, the axis can be left out: it's found from the ends. A half circle turned this way makes a ball; a whole circle turned round an axis beside it makes a ring |
| Along a path | `-PIPE`, the outline, then the path |
| A shape with a profile line run round its edge | `-EVVO`, the line, then the shape |
| Between two open lines | `-RULE` |
| Cut | `-CUT`, the solid, then one or more tools, Return |
| Join, keep only the common part | `-FUSE`, `-COMM` |

After a cut, the pieces vanish from the screen, but they aren't gone. `-DALL` shows them again, and
so does opening the file. To be rid of one, click it with `-DEST`. That doesn't harm the cut. For
two cuts with the same tool, draw the tool twice.

**Faces that lie in the same plane give trouble**, by the maker's own word: "Result is not correct".
Let a tool stick out past the solid.

Round solids are made of flat strips, 32 to a full turn, so volumes come out a little small. Setting
Seg/Circ (under `-DSPM`) to 8 changes how circles are drawn, but a round bar or a pulled circle made
after that still has 32 strips.

## How it was made

`-BEGT` and a click on a solid draws its steps as a tree over the model, with a box for each part.
`-ENDG` and Return take it away. `-REPL` should put another solid in the place of one, but "Branch not found"
came up when we tried it with a round bar for a box.

## Curved patches

`-PATD` makes one from rows of points: draw two or more curves with the same number of points, click
them in order, then Return twice. `-RULE`, `-CYL` and `-REVO` give patches too, if the line Result
says SURFACE.

A patch can't be trimmed, and patches can't be cut or joined like solids. `-POLD` makes flat
triangles of one.

## Moving and copying

| To do | Code |
|---|---|
| Move | `-MOVE`: the object, how many, copy or not, from where to where |
| Turn, mirror, scale | `-ROTA`, `-SYM`, `-SCAL` |
| Hide, show all | `-ERA`, `-DALL` |
| Delete, bring back | `-DEST`, `-RECO` |
| Name an object | `-NAME` |
| Put several into a set | `-ASSY` |

If the line Assembly is on, the copies become one set.

**What you used is hidden, not gone.** An outline vanishes when you pull it, just like a tool after a
cut. After `-DALL`, or after opening the file again, it lies on top of its solid, and a click often
takes the outline. The box shows the name of what you got, such as `$SHAP_2` or `$CUT_2`. Go to the
corner view and click an edge that only the solid has.

## Measuring

`-VOLU`, then click a solid. The answer comes up at the top right, and it was right for our cut
solid. `-AREA` and `-GRAV` (centre of gravity) aren't written yet.

## Colours and lines

At the bottom of the screen: click a colour, then the object. The two buttons above them, `0.1` and
`FIL`, are the width and the kind of line. They change with each click: eight widths, 0.1 to 0.8,
then 0.1 again; lines solid, dashed, or dash and dot.

## Libraries

| To do | Code |
|---|---|
| Make one | `-CRED`: a short name, then the file with its full path |
| Choose it | `-CNLB`. Without this, everything goes to DEMO, which is locked |
| Put a part in | `-STOR` |
| Get a copy | `-RETR` |
| Get a link | `-XRET` |
| Make a link into a copy | `-UNLK` |
| Pack or lock it | `-PKLB` |

**Don't save drawings with links.** After opening them again, our linked parts weren't shown, with
the library there or not. The link was still in the file. Use copies, or unlink first.

## Flat drawings

There are no dimensions. You have these:

- `-DSGN` makes a flat line drawing of a solid as one view shows it, without the hidden lines. It
  doesn't follow the solid later.
- `-TEXT`, in three fonts. Click the lines Vert Just and Horz Just to set which part of the text
  sits on the point: CENTER, TOP, BOTTOM and CENTER, RIGHT, LEFT. Length is the space from letter to
  letter, Height the size. Font 1 has no accented letters and no %: they are kept in the file, but
  come out as gaps.
- `-HTCH` fills a shape, or a face with holes, with lines. Set Angle and Step first

## Limits

The program says nothing when you pass them.

- **Save keeps only the first 255 things in a drawing** (the views count). Of 300 lines, 252 were
  in the file. Copies made with Assembly set to YES are one thing: 595 lines in six sets were all
  saved.
- A polyline takes 63 points. With 66 typed, nothing is drawn, and with 70, a line drawn before
  can be lost too.
- A text keeps 63 characters.
- A curve keeps 10 control points. Of 12 typed, the last two are left out.
- Very large numbers are saved right, but a line from -1,000,000 to 1,000,000 isn't drawn:
  "WARNING: Bad hidden line removal".

## Files

| To do | Code |
|---|---|
| Save | `-SAVE`. The line at the top says what: **set it to ALL** |
| Open | `-REST`. It adds to what is there |
| Start afresh | leave with `-BYE` and start again. We found no command that empties the drawing |
| IGES out, in | `->IGS`, `-IGS>` |
| VRML out | `-VRML` |

IGES out:

- Lines, circles, curves, shapes and boxes go out as they are.
- **Pulled, turned and cut solids give an empty file**, without a message. Use `-POLD` on them
  first. Then all their flat faces go out.
- Patches and texts can't be sent.
- **The file always says millimetres**, with the numbers unchanged. A drawing in centimetres comes
  out ten times too small.

IGES in brings lines, circles, curves and shapes back as they were. A solid comes back as a set of
loose faces.

VRML takes solids and patches, as triangles, all in grey.

## Good at, not good at

Cuts, joins and overlaps of solids take a second. Hidden lines go away by themselves. Exact sizes are
easy to type. It has no dimensions, no undo and no rounded edges.

## Printing

`-PLOT` prints through Windows. The box has View, Color (BLACK & WH or COLOR), Scale (FITTED, or a
number), Orientat., Frame (YES or NO), and ALL or ONLY. **Fill View first**, by clicking in the view
to print. With it empty, Return does nothing. Then press Return.

With Scale FITTED and Frame NO, on a PostScript printer, the lines, circles, hatching and letters
were all there, but everything came out black, thin and solid, even with COLOR chosen. That may be
the printer driver. Other scales and the frame are *(not tried)*.
