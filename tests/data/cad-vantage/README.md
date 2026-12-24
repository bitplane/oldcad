# CAD Vantage test drawings

These were all drawn for these tests in CAD Vantage 1.00 (Windows 3.1, shareware, 1992), which ran in Wine. The program saved every one of them. It calls itself "1.00c" in the files.

- `*.dwg`: the drawings. They have nothing to do with AutoCAD's `.dwg`. The program has no other formats.
- `list.md`: everything that is in each drawing, with its numbers.
- `screen/NAME.png`: what the program shows for each one, cut down to its drawing area. `compass.png` is 911x683, from a full screen window. The others are 647x483.

There are no printed references. The plot command only said "Could not plot drawing" here, as no printer was set up.

0,0 is at the bottom left of a new drawing, and X goes from 0 to 133.9. In `compass.png`, X is at 6.81 X pixels across, and Y at 683 - 6.81 Y down. In the small pictures of drawings with the first view, X is at 4.84 X, and Y at 482 - 4.83 Y. Both are right to a pixel or two. `list.md` has the view that is saved in each file.

Every drawing was opened in the program again. There are no names of people, serial numbers or paths in them.

## The whole drawing

**`compass.dwg`**: an old brass pocket compass from above, with a chain. It was drawn with the mouse at a steady hand speed. Its 202 objects are 157 lines, 37 circles, 2 arcs, 2 points and 4 texts. The plot scale is 20 units to an inch, and the middle is at 50,42.

The program has no fills. Everything solid is a wide line, circle or arc, with round ends. Later objects cover earlier ones, so the order in the file matters. In that order, with colours as red, green, blue:

- A point, a plus, at 50,42. The last circle at 50,42 covers it.
- The dial, black: 72 marks from radius 28 to 29.5 every 5 degrees, width .3, and 12 from 26 to 29.5 every 30, width .8. The first of each was drawn. The rest are copies, turned round the middle.
- The case: two circles of radius 34 round the middle, 128,64,0 with width 8, and 255,128,0 with width 6.6. Two arcs of the same radius in 255,255,128, width 2, from 75 to 195 degrees and from 255 to 15.
- The stem, from 50,80.5 to 50,84.5, and the ring, a circle of radius 5 at 50,91. Both are in 128,64,0 with widths 7 and 2.4, then in 255,128,0 with widths 5.6 and 1.4.
- The star, 0,64,64. One point is a run of five lines of width 1.3 through 50,60 53.2,45.2 50,60 51.9,43.9 50,60 50.6,42.6, and two of width .3 through 50,60 46.5,45.5 50,42. A copy was turned by 45 degrees and scaled by .65, and then the pair was copied and turned by 90 degrees three times.
- N, W, S and E at 50,62.3, 29.7,42, 50,21.7 and 70.3,42, turned by 0, 90, 180 and 270 degrees. Times New Roman bold, 30 point, with the middle of the baseline on the position.
- The needle, two runs of nine lines of width .9, in 255,0,0 and 0,0,255. It was drawn upright at 110,42 with its tip 24 units away, turned by -24 degrees, cut, and pasted in the middle.
- The pin: a circle of radius 1.2 and width 2.4, in 255,128,0, and a point, an x, of size 1.6.
- The chain: 32 circles of radius 1.7 and width .8, in 255,128,0.

The numbers here are what was aimed at. The ones in the file are up to .1 away, because a click lands on a pixel.

## One thing at a time

Positions were typed, unless `list.md` says otherwise.

| File | What |
|---|---|
| `01-empty` | nothing |
| `02-lines` | the 5 line types, 5 widths, a wide dashed line, and a run of 4 lines |
| `03-colors` | the 48 colours of the colour box, in the same rows |
| `04-circles-arcs` | circles and arcs with types, widths and colours, and an arc that is a full circle |
| `05-points` | the 4 shapes in 4 sizes, in colour, and a run of 4 |
| `06-text-justify` | the 9 text positions, with a red x on each |
| `07-text-angle` | text at 10 angles |
| `08-fonts` | fonts, styles, sizes, underline, strikeout and text colours |
| `09-scale-50`, `10-scale-10` | text at plot scale 50, then the same at 10 with a second text that has no font |
| `11-characters` | spaces, signs, accented letters and a long text |
| `12-coordinates` | very big, very small and negative positions |
| `13-view`, `14-view-zoomed` | the same box, saved with two views |
| `15-edit-before` to `19-edit-deleted` | one of each kind, then after a paste, a turn, a scaling and a delete |
| `20-changed` | two equal groups, the second with other colours, type, width, font, angle and so on |
| `21-snaps` | lines joined with the four snaps |
| `22-orientation` | bitmap fonts, and text with an orientation |
| `23-metric` | saved while Windows was set to metric |
| `practice-clock` | a clock face, a practice piece |
| `practice-boat` | a sailing boat drawn with the pointer, a practice piece |

## Things to know

**Fonts.** The files hold only the names of the fonts, and no fonts are included here. The program used the ones on a Linux machine, so the shapes of letters in `screen` can differ a little from those in Windows.

| File | Fonts that it names |
|---|---|
| `compass`, `practice-clock` | Times New Roman bold |
| `06`, `07`, `09`, `10`, `11`, `15` to `19`, `23` | Arial |
| `08-fonts` | Arial in four styles, Times New Roman in two, Courier New |
| `20-changed` | Arial, Times New Roman bold |
| `22-orientation` | MS Sans Serif, Arial, Courier, System, Fixedsys |
| the others | none |

**Text without a font.** The program forgets the font after every save. New text then has font -1, and shows in the small System font. `10-scale-10` has one such text.

**Text size.** The height is in inches on paper, so the plot scale decides how big text is in the drawing. It is the height of the font's cell. In Arial, the size that the letters are made to was about .87 of it.

**Metric.** With Windows set to metric, a plot scale of 10 means 10 units to a centimetre, and the file has 25.4, which is per inch.

**Turned angles.** The program saves -30 degrees as 330.
