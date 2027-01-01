# Using PC-DOGS 3.1B (DOS, 1988)

[![A gear for a laundry mangle](pictures/pc-dogs.png)](https://youtu.be/3DVWZUerIjM)

PC-DOGS is a flat (2D) drafting program for DOS, by PAFEC of Nottingham. It is the small
sister of DOGS, which ran on workstations. This page is about version 3.1B, from January
1988, in the edition that the maker gave away.

These notes are from running it. Things that were only read about, and not tried, are
marked *(not tried)*.

There's a [film of drawing a gear wheel for a laundry mangle](https://youtu.be/3DVWZUerIjM) in it.

## Getting it

The ten disks are in two archives on the CD-ROM Libris Britannia:
[h129a.zip](https://discmaster.textfiles.com/browse/10594/LibrisBritannia.cdr/graphics/cad_draw/h129a.zip) and
[h129b.zip](https://discmaster.textfiles.com/browse/10594/LibrisBritannia.cdr/graphics/cad_draw/h129b.zip).

The program and its manual call this "FREE PC DOGS". There's no key and no time limit. The
same manual also came with the full program, and it opens with PAFEC's general notice that
copies may not be passed on without their written agreement.

The free edition can do everything that's needed for a drawing. It has these limits, which
option `ME40` lists:

- 1,200 objects in a drawing
- only views 0, 1 and C
- 20 symbols
- 300 commands in one run of a parametric symbol
- no archive, no private symbol file and no IGES

## Starting it

It has an installer *(not tried)*. It also works to copy all ten disks into `C:\PCDOGS` and
unpack the squeezed files with the `UNSQU.COM` that comes with them. We ran it in DOSBox-X
with a VGA screen.

A text file called `CONDOG` in that folder has the settings:

```
TER=VGA
MOU=2
DRA=C:\DRAWINGS
```

`TER` is the screen, `MOU=2` a Microsoft mouse, and `DRA` where drawings go. Another useful
line is `PAP=A4`, the size of the sheet. Without it, the sheet is A3.

```
CD \PCDOGS
PCDOGFRE/R 2048
```

1. Type two or three letters as your initials.
2. The main menu comes up. **Move the cross with the mouse and press the space bar** to pick
   something. The left button works too.
3. Pick `Create Drawing` and type a name. `CURVES` was refused as an illegal name, and we
   don't know why.
4. The next menu has the paper, unit and scale. Pick `Start`.

`Retrieve` in the main menu opens a drawing again. **The screen stays empty until you use
`FA1`, redraw.**

## The screen

| Where | What it is |
|---|---|
| Left edge | the 13 groups of commands, by two letters |
| Beside them, 1 to 40 | the number of the command in the group |
| `90` and `0` | upright and level lines |
| `AC` | accept: "that's all", or "do it" |
| `TI` | typed input, for a position |
| `HE` | help |
| Two lines at the bottom | what it asks, and what you type |

A command is a group and a number. For separate lines, pick `LN` and then `2`. The names of
the commands aren't on the screen, so you need the lists below, or `HE`.

**Press `K` to use the keyboard only.** Then `LN2` and Return is a command, and an empty
Return goes back to the cross. That's faster than the menu once you know the numbers.

**Small letters are drawn as a bow tie.** Zoom in to read them. With the whole A3 sheet on the
screen, 5 mm is too small and 7 mm can be read.

## Positions

| Typed | Means |
|---|---|
| `X=20, Y=30` | a position in the unit of the drawing |
| `A=45, L=30` | an angle and a length |

What a position is measured from depends on the command:

- **Lines:** the first from the lower left corner of the sheet, the next from the one before.
- **Arcs and circles:** the centre from the corner of the sheet, and the start and end from the
  centre. For the end, `A=` without a length is how far the arc swings, so `A=30` is an arc of
  30 degrees and `A=360` a full circle. The same point for start and end is a full circle too.
- **Dimensions, and picking something:** always from the corner of the sheet.
- **Boxes** round something to copy, move or make into a symbol: the second corner from the
  first.

A point typed outside the sheet is put on its edge, without a word. A level line from `X=-20, Y=50`
with a length of 60 goes from 0 to 60.

By hand, a number or a text is typed as it is: `10`, or `COVER PLATE`. The forms `N=10` and
`T=/COVER PLATE/` are only for parametric files. By hand, the first is a syntax error, and
the second comes out in the drawing with its `T=/`.

## Commands

These are the ones that we used, and a few more. End most of them with `AC`.

### LN, lines

| | |
|---|---|
| `LN1` | lines, each from the end of the last |
| `LN2` | separate lines |
| `LN3`, `LN34` | smooth curve through points. It's made of arcs |
| `LN4`, `LN5` | arc, clockwise and anticlockwise: centre, start, end |
| `LN6` | arc through three points |
| `LN8`, `LN12` | line parallel to another or touching a circle, and the same at a distance *(not tried)* |
| `LN9` | a line at a right angle to another: start, point on the other line, then roughly where it ends |
| `LN10` | the same at an angle, which it asks for first |
| `LN11` | a common tangent: a point on each of two circles, near where it should touch |
| `LN14` | parallels: a point on the line, the distance, then how many. An arrow shows which side is positive |
| `LN28`, `LN27` | a circle of a given radius through two points: radius, the two points, and a point near the arc that you want. After `LN27` you get the whole circle, not the arc |
| `LN17` | round a corner: a point near each of its two lines. `LN22` sets the radius |
| `LN36` | cut a corner. `LN35` sets the two sizes, as `X6,Y9` |

### LT, line types and pens

| | |
|---|---|
| `LT1` to `LT6` | solid, short dashes, chain, long dashes, barbs, wavy |
| `LT7`, `LT8` | two of your own: dash, gap, dash, gap in mm, such as `5,2,1,2` |
| `LT9` to `LT15` | pens 1 to 7, which the program calls intensity. On our screen they were shades of grey |
| `LT16` | construction, which isn't plotted |
| `LT19`, `LT20` | change a line to the current type, to the current pen |

### TE, text

| | |
|---|---|
| `TE1` to `TE5` | 2, 3, 5, 7 and 10 mm high |
| `TE6`, `TE7` | two heights of your own, which `TE8` sets |
| `TE9`, `TE10` | upright and slanted letters |
| `TE13`, `TE14` | ordinary text, and properties for a parts list |
| `TE17`, `TE18` | one line, several lines. Place first, then the text |
| `TE21` | angle |
| `TE23` | change the height of a text: pick the height first, then `TE23` and a point on the text. `AC` in place of the point asks for a size number and changes every text of that size |
| `TE28` | change a text |
| `TE29`, `TE30`, `TE31` | held at the left, middle, right |

### DI, dimensions

| | |
|---|---|
| `DI1`, `DI27` | arrow, arrow with a text |
| `DI2`, `DI3`, `DI4` | length between two points: the two points, then the place of the dimension. The arrows are whole, broken for the text, or outside. They lie along the slope from point to point |
| `DI5`, `DI6` | diameter, radius: a point on the circle, then the place of the text |
| `DI8` | angle |
| `DI11` | direction of the arrows, in degrees. With 0, a slanted line gets its width |
| `DI13` | decimals |
| `DI14` | tolerance, put behind the number with a plus-minus sign. In any text, `*` is that sign |
| `DI15`, `DI16` | several from the same edge, a chain |
| `DI26` | your own text instead of the number |
| `DI34` | don't work out the number again when a dimension is copied. It normally does: a copy at half size says half. A line moved or changed under a dimension still leaves the old number |

### HA, hatching

| | |
|---|---|
| `HA1` to `HA10` | patterns. Then a letter such as `A` for the automatic way, and a point near each outline, holes too |
| `HA11` | solid shading, made of close lines |
| `HA12` | distance between the lines |
| `HA16` | lines at your own angle: the angle, then `A` and a point near the outline |

### SY, symbols

| | |
|---|---|
| `SY1` | make a symbol: a box round it, a name, and one to three key points |
| `SY2` | place one: the name, then where the key points go |
| `SY30` | the editor for parametric files, see below |
| `SY9` to `SY16` | what `SY1` makes: a symbol or a shape, and whether it may be turned, stretched or skewed |

Two key points turn and enlarge a symbol. A third one can mirror it. A **shape** comes in as
loose lines, and a **symbol** stays together.

### The others

| | |
|---|---|
| `VS9`, `VS12` | zoom to a box, whole page |
| `VS1` | the views to show. The first is the one to draw in |
| `VS28` | scale, as `1/2` |
| `DE1`, `DE2`, `DE4`, `DE6` | delete what's in a box (`AC` in place of a box takes the whole view), a line, a text *(not tried)*, a symbol or hatching (then a point on it) |
| `CP1`, `CP3` | copy, turned and enlarged if you like; copy as a mirror image |
| `DR1` | move what's in a box |
| `DR3`, `DR4` | mirror what's in a box in a line, or turn it round a point |
| `CP4`, `CP5` | copy turned round a point; how many copies the next copy makes, each turned once more |
| `CP8` | read a DXF file |
| `CN1`, `CN11` | construction point, a grid to snap to |
| `ME6`, `ME13`, `ME19` | length, area, calculator *(all not tried)* |
| `FA1`, `FA3`, `FA17` | redraw, undo the last one, make a plot file of **what is on the screen** (`VS12` first for the whole sheet) |
| `FA12` to `FA16` | mm, cm, m, inches, feet |
| `FA2` | move the origin, so that positions are measured from another point. `AC` puts it back |
| `FA40` | stop. **It saves, without asking,** and goes back to the main menu |

## Parametric symbols

These are the best part of the program. A parametric symbol is a text file, `NAME.PAR`, with
the same commands that you'd type, one on each line. It can also have numbers with names,
questions, sums, tests and loops:

```
START/3.1
LET N=0
*AGAIN
LN2
X=20+N, Y=30
X=0, Y=N/2+5
AC
LET N=N+2
IF(N.LT.50) GOTO AGAIN
END
```

Put it with the drawings and run it with `SY2` and the name `NAME.PAR`. This one draws 25
upright lines, each longer than the last.

- `PROMPT HOLES, GAP` shows a text, and `STORE/N H, G` then waits for two numbers. So the
  same file can draw every size. Our rack for drill bits asks for the number of holes, the
  smallest one and the gap, and draws the block and its length.
- For a circle, `LN5` with `A=360` as its end draws one of any size. Giving the start again
  works for large circles, but it stopped at one of 3 mm.
- **A circle that is to be hatched needs the start given again, not `A=360`.** With `A=360` the
  circle comes out at 360.000032 degrees, and automatic hatching with that circle as a hole draws
  nothing, without a message. With the same point for start and end it works.
- A `/` inside a text is written `//`.
- If a line is wrong, the program names its number and stops. What was drawn so far stays.
- There's `SIN`, `COS`, `ARCCOS`, `SQRT` and more, with angles in degrees. An `A=` above 360 is
  an "illegal angle". A length may be negative, which is the opposite direction.
- `FA2` in the file sets the origin to the middle of the part. Then every point can be an angle
  and a length, and a gear wheel is one tooth in a loop.
- What it draws is ordinary lines. The drawing doesn't remember the file or the numbers, so
  for another size, delete it and run it again.

### Writing one in the program

`SY30` asks for the name, and whether to create it. `I` starts typing, and an empty line ends it.
`P20` prints 20 lines and `T` goes to the top. `FILTXNAME.PAR` saves a new file. `FIL` alone
answers `NO FILE` to a new one. `Q` leaves without saving *(not tried)*. The file can be run at
once, without a restart.

**When the page is full, it says `HIT RETURN FOR NEW PAGE`.** Press Return first. If you type on,
that line is lost without a word.

### Trying something out

Undo (`FA3`) doesn't take back a whole run. So try things in another view: `VS1` with `0,1` shows
both views and draws in view 0. `DE1` and `AC` then empties view 0 only, and `VS1` with `1,0` goes
back.

## Files

| Name | What it is |
|---|---|
| no extension | the drawing |
| `.U1`, `.U2` | the old one, after `Compact Drawing File`, which throws out deleted objects |
| `.CPS` | the drawing as plain text, from `Compress` in the main menu. `Retrieve` offers to unpack a `.CPS` if the drawing itself isn't there. If there's much deleted in it, it's compacted at once, and you type `OK` |
| `.PAR` | parametric symbol |
| `SSPUBL` | the symbols that all drawings share, in the program's folder |
| any name | plot file, from `FA17`. It holds your initials and the date |

`HPGL.EXE` sends a plot file to an HP plotter on the serial port, and `HOUSTON.EXE` to a
Houston one *(not tried)*.

**There's no way to write DXF.** Use the `.CPS` or the plot file to get a drawing out. Reading
DXF works for lines, arcs, circles and text. The file has to be in the program's folder.
Line types that belong to a layer come in solid. Our file with a placed block made the
program stop with an error, and the drawing was left empty.

**A plot is of the window, not of the drawing.** Zoomed in, `FA17` writes only what is in the
window, with the window's lower left corner as 0,0. Lines, arcs and texts are cut at its edges,
and a dimension that reaches over an edge is left out altogether.

## Traps

- **A dimension jumps to the nearest end of a line.** Once a corner is rounded, its point is
  gone, and the dimension goes to where the arc starts. Our plate of 120 by 60 came out as
  116 by 56, on a slant. So put the sizes in first, and round the corners last.
- A dimension doesn't follow. Move the line, and the old number stays.
- The ends of lines are taken for a circle too: its start counts, and its centre doesn't.
  Draw centre lines first, and measure between their ends.
- A copy or a move takes only what's completely in the box. The rest stays behind.
- If the box round a turned symbol or copy would leave the sheet, nothing is drawn.
- After a mistake in a parametric file, the program is still in keyboard mode, or not. Look
  at the bottom of the screen before you go on.
- Copy new `.PAR` files into place before starting DOSBox-X. It reads the folder once.

## What it's good at

Flat drawings of parts with exact sizes, and anything that comes in many sizes, with a
parametric file. Typed commands are quick, and the dimensions and hatching are neat. The
manual is complete, and is on the disks.

It's slow to learn, since the screen shows only numbers. Letters can't be read without
zooming in, it has no layers apart from its views, and no DXF comes out.
