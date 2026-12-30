# Test drawings for The CAD System V3.0D (Stephen P. Nye, 1984), Commodore 64

Made in the program (The CAD System V3.0D by Stephen P. Nye; VICE 3.9), 29 Dec 2026. `*.hr.prg` = hires save (8194 bytes, load address $6000), named as on the C64 disk
plus `.prg`/`.seq`. Coordinates are screen pixels (x 0-319, y 0-199, origin top left). `pictures/<name>.png` is each file loaded
again in the program after a restart (C64 screen, white on blue, the black crosshair is the cursor, not part of the drawing);
`pictures/*.decoded.png` is the reader's rendering.

| File | What is in it |
|---|---|
| box.hr / boxfill.hr | pair: box / solid box, corners (40,40) (120,100) |
| line.hr | one line (40,40)-(120,100) |
| polyline.hr | continuous lines (40,40)-(120,40)-(120,100)-(200,100) |
| snap.hr | snap lines: (40,40)-(120,40), and (40,80)-(40,149) |
| rectline.hr | recti-linear (40,40)-(120,40)-(120,100) |
| radial.hr | radial lines from (100,100) to (160,40), (180,100), (100,170), (40,100) |
| dashed.hr | broken lines, dash 10 space 5: horizontal from (41,50) to x 115, vertical down to y 154 |
| circle.hr / circle-mark.hr | pair: circle by radius, centre (101,110), 81x67 overall (40 wide radius) / same with centre + |
| disc.hr | solid disc, 81 wide, centre (100,99): has one-pixel vertical gaps (the program's own) |
| disc-small.hr | solid disc, 61 wide, centre (100,100), no gaps |
| disc-erased.hr | disc-small's markers with a smaller disc erase started; saved before the erase finished |
| arc.hr | quarter circle from (140,110) to (101,70) |
| ellipse.hr | ellipse, bbox (61,70)-(182,150) |
| hexagon.hr | hexagon, bbox (62,75)-(141,144) |
| parallelogram.hr | three corners (60,70),(140,70),(170,130), fourth computed |
| fan-vert.hr / fan-horiz.hr | vertical / horizontal fanout, three branches each |
| sine-h.hr | one horizontal sine wave, x 40-119, y 60-139 |
| sine-tall.hr | horizontal sine wave, x 100-139, clipped at the top, y 0-119 |
| sine-vert.hr | one vertical sine wave, bbox (100,40)-(140,120) |
| sine-border.hr | pair with sine-h: after ERASE LINE (40,100)-(80,100) and DRAW BORDER (frame on the screen edge) |
| square.hr | one square wave, bbox (40,60)-(120,140) |
| hatch-h.hr / hatch-v.hr | pair: crosshatch of the same area, horizontal / vertical lines, spacing 5, bbox (41,50)-(141,110) |
| grid.hr | grid 20x20 over the whole screen |
| line-inverted.hr | one line (40,100)-(120,40), screen inverted with `#` (pair with line.hr in kind, not position) |
| four.hr.prg, ddfour.prg, jjfour.prg, four.rle.seq | **the same screen in all four formats**: polar line (R 1 inch, 30 degrees) from (160,100), box (40,40)-(100,80), solid box (220,130)-(250,160) |
| figures.hr | the `four` screen after stamping figure `a` on the solid box (no visible change) |
| a.fig.prg | figure saved with WINDOW: 8x6 solid block, offsets x -12..-5, y -10..-5 from the cursor |
| k.fig.prg | figure drawn in the stand-alone FIGURE DRAW (reference `l`): three dots, at offsets (39,0), (39,12) and (2,12); the other pairs are repeats. `pictures/k.fig.png` is it stamped with `f` after a restart (the three small dots by the foot of the box; the rest of that screen is `first` loaded by RLE) |
| drawings1.d64, drawings2.d64 | all of the above on two 1541 disks, for drive 9 |

`four.rle` loads back inverted (see `pictures/four.rle.png`); that is the program's doing.

Rectangles are inclusive. Some drawings sit 10 pixels lower than round numbers would suggest (a slip in our driver); the table
gives what is in the files.

## The barn light (the drawing made in the film, 30 Dec 2026)

A barn seen from the side with the wiring of a light switched from both ends, drawn in The CAD System V3.0D by Stephen P. Nye.

| File | What is in it |
|---|---|
| barn-light.hr.prg | hires, as saved in the film (`barn light.hr` on the C64 disk), 8194 bytes |
| ddbarn-light.prg | the same screen as Doodle (`ddbarn light`), 9218 bytes, saved after a restart and loading the hires file |
| jjbarn-light.prg | the same as compressed Doodle (`jjbarn light`), 2152 bytes |
| barn-light.rle.seq | the same as CompuServe RLE (`barn light.rle`), 3253 bytes: only the top left 256 x 192 dots, so the east end is cut off at x 255 |

What is drawn (screen pixels): barn outline in continuous lines 30,176 30,92 66,44 160,12 254,44 290,92 290,176 30,176; solid boxes
for the doors 31,132-36,175 and 284,132-289,175; vertical hatching, spacing 5, in 6,178-316,188 (the ground); seven radial lines
from 160,64 with their middle erased by a disc (the shine); a circle by radius, centre 160,64, to 172,64 (the bulb), with a
filament of 19 single dots set in zoom mode, x 155-165, y 65-72; two switches, each three solid boxes and a line (the east one
stamped from the west one and flipped left to right); recti-linear wires; a fuse box (open box 46,150-66,170); a snap line
between the upper switch terminals and a broken line (dash 5, space 3) between the lower ones; the words WEST, EAST, FUSE and
BARN LIGHT in 9 x 9 letters. The lettering is placed by the program's `t` command from figure files of our own, written by a
script (`../film/tools/font.py`), not drawn in the program.

`pictures/barn-light.{hr,dd,jj,rle}.png` are the four files each loaded again in the program after a restart (default colours, the
black crosshair is the cursor). The RLE one comes back inverted, as this program does. `pictures/*barn-light*.decoded.png` are the
reader's rendering: hires, Doodle and compressed Doodle give the same 3702 lit dots.
