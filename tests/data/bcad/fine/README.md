# bCAD test drawings, the fine set

Made in the shareware edition of bCAD 1.00 for DOS (ProPro Group, Novosibirsk, 1993), in DOSBox-X. They fill gaps in the first set (`testdata/`, see its
README), and don't repeat it. We drew all of them; there are no names or paths of ours in them.

For each drawing `NAME`:

- `NAME.BDF`, the program's own drawing
- `NAME.DXF`, the DXF that it wrote of it
- `NAME.PCX`, the picture that it wrote of its window, with the grid. The window is the one in which the
  drawing was made, so a drawing with far or negative positions can look empty in it
- `pictures/NAME.png`, the screen after bCAD was started again and `NAME.BDF` was opened. The view is the
  program's own choice: it may cut off part of an arc or a text, or show nothing

All 43 drawings were opened again after a restart; each picture has its file name in the title bar. None was
saved again, so texts are stored the right way round. Positions are x,y in mm, y up. Typed positions
are exact. Everything is on layer `default`, colour 7 (light grey), continuous, except where it says so.
Dimensions came out with red (1) arrows and lines and grey letters, the setting of this installation.

"Pair" names the file that differs in one thing; some of those are in `testdata/`.

## Lines, circles, arcs

| File | What is in it | Pair and difference |
|---|---|---|
| LINETHCK | Line 100,100 to 250,160, type thick | testdata/LINE: type |
| LINECENT | The same, type center | LINE: type |
| LINEPHAN | The same, type phantom | LINE: type |
| LINEFAR | Line 0,0 to 10000,11. Lines to x = 16383 and beyond were refused | |
| LINEZERO | Line from 200,150 to 200,150. Nothing shows | |
| NEGATIVE | Line -250,-160 to -100,-100 and a circle, centre -200,-50 radius 30 | |
| BOXDASH | Box 100,100 to 190,160, dashed | testdata/BOX: type |
| BOXTURN | That box turned 45 degrees about 100,100 | testdata/BOX: turned |
| CIRCTHCK | Circle centre 200,150 radius 50, thick | testdata/CIRCLE1: type |
| CIRCBIG | Circle centre 0,0 radius 100000. The picture is blank | |
| CIRCTINY | Circle centre 200,150 radius 0.01. The picture is blank | CIRCTHCK, CIRCLE1: radius |
| ARCDASH | Upper half circle, centre 200,150 radius 50, dashed | testdata/ARC1: type |
| ARCBIG | Arc, same centre and radius, from 0 degrees through 270 | testdata/ARC3: angle |
| ARCNEG | The same from 0 degrees by -75 (clockwise) | testdata/ARC3: direction |
| ARCZERO | Start 230,110 (-53.13 degrees), angle 120: crosses 0 degrees | |
| ARCTURN | testdata/ARC1 turned 90 degrees about 200,150: 200,200 to 200,100 through 150,150 | ARC1: turned |
| ARCMIRR | testdata/ARC3 mirrored about the line x = 200: from 150,150, now clockwise to 187.06,198.30 | ARC3: mirrored |

## Changed things

| File | What is in it | Pair and difference |
|---|---|---|
| CUTPOLY | The polyline 100,100 150,160 220,120 300,200 380,90, cut at 125,130 and 260,160: three polylines | testdata/POLY |
| SPLCLOSE | Closed polyline 100,100 150,160 220,120 100,100 made into a smooth curve | testdata/POLYSHUT: kind |
| SPLMOVE | The five-point polyline above, made smooth, then moved by 150,30 | testdata/SPLINE: moved |
| LAYNAME | A new layer `abcdefghijklmno` (15 letters, the most that is safe) with the line 100,100 to 250,160; `default` empty | testdata/LINEWALL: name |

## Hatching and fill

Hatching: angle 45, spacing 4, the first pattern, picked by one click on the outline.

| File | What is in it | Pair and difference |
|---|---|---|
| HATCHBOX | Box 100,100 to 190,160, hatched | SOLIDBOX |
| HATCHCIR | Circle centre 200,150 radius 50, hatched | SOLIDCIR |
| HATCHHOL | Box 100,100 to 220,180 with a circle 160,140 radius 20 inside, the box hatched: the hatching runs through the circle, since bCAD has no holes | |
| SOLIDBOX | The box, solid fill | HATCHBOX: pattern |
| SOLIDCIR | The circle, solid fill | HATCHCIR: pattern |
| REDGREEN | Solid square 100,100 to 180,180 in red (1), then 140,140 to 220,220 in green (3) on top | GREENRED: order |
| GREENRED | The green one first, the red one on top | REDGREEN: order |

## Text

The position typed is 120,130, the top left corner of the letters. The stored corner is the lower left
one, sometimes rounded to whole mm. Size is width x height of a letter. `Gate 12`, 10 x 10, angle 0,
upright, except where it says so.

| File | What is in it | Pair and difference |
|---|---|---|
| TEXTANG9 | Angle 90 | testdata/TEXT: angle |
| TEXTNEG | Angle -45. Stored corner 113,123 | testdata/TEXT: angle |
| TEXTSLR | "Italic" 345, leaning right; stored as 15 | testdata/TEXTSLAN (typed 15): slant |
| TEXTTINY | 0.5 x 0.8. Stored corner 120,129 | testdata/TEXT: size |
| TEXTLONG | 90 letters, `The quick brown fox ... over the`, 4 x 6, at 20,130 | |
| TEXTSYM | 8 x 10 at 40,200, two rows: ``!"#$%&'()*+,-./:;<=>?@`` and ``[\]^_`{\|}~`` | |
| TEXTRUS | Typed in code page 866 as `Привет АЯ` and then the numbers 240 and 248. Stored in KOI8-R; the last two show as `П` and `Ь` | |

## Dimensions and macros

The level dimension is testdata/DIMHOR: between 100,150 and 220,180, text at 150,110, number 120.

| File | What is in it | Pair and difference |
|---|---|---|
| DIMTURN | DIMHOR turned 30 degrees about 100,100 (number stays 120) | DIMHOR: turned |
| DIMMIRR | DIMHOR mirrored about x = 250 | DIMHOR: mirrored |
| DIMSIZE | DIMHOR made twice as large from 100,100. It still says 120 | DIMHOR: size |
| DIMANGRD | testdata/DIMANG drawn with the units set to radians. It came out in degrees all the same | DIMANG: setting |
| MACDIM | Green (3) circle 150,150 radius 15 and DIMHOR. Both were saved as `MACDIM.MCR`, base point 100,100 | |
| MACDIM.MCR | That macro | |
| MACROIN2 | `MACDIM.MCR` put into an empty drawing twice, at 100,100 and at 250,250: circles at 150,150 and 300,300 | MACDIM |

## Bigger ones

| File | What is in it |
|---|---|
| ALL | Three layers. `default`: box 40,40 to 400,300, red circle, green half circle, cyan polyline, blue hexagon. `walls`: box, dashed-and-dotted (center) magenta line, hatching of the box, yellow text `Bit of everything` (8 x 12), a level dimension of 100, an arrow. `notes`: empty |
| MANY | 320 lines, each from x,y to x+10,y+10, for x = 20, 40 ... 400 and y = 20, 40 ... 320 |

## Printouts

The part of testdata/PART (closed outline and a circle) printed to files. Paper set to 150 x 150 mm.
`pictures/NAME-print.png` is our rendering of the file, not a screen.

| File | Printer and way | First set |
|---|---|---|
| PARTLJF.PRN | HP LaserJet, 300 dpi, to fit the page | testdata/PART2.PRN is full size |
| PARTEPF.PRN | EPSON, 240 x 72 dpi, to fit the page | |
| PARTEP2.PRN | EPSON, full size, scale 1 | |

## Not here

bCAD has no points, ellipses, freehand lines, line widths (only the type `thick`), fonts other than its
own (none came with this copy), locked layers, attributes, nested groups, 3D or holes in a hatching. Its cut
tool did nothing to a circle, and an empty text isn't stored, so there are no files for those. The SCREEN
"printer" writes no file and wasn't used.
