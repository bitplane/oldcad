# Test drawings, VersaCAD Macintosh Edition 2.1 D (VersaCAD Corporation, 1989)

Drawn in the program. `.vcad` = data fork of the native file (type `2D  `, creator `VCAD`, resource fork empty);
`.vcad.macbin` = the same in MacBinary with type and creator. Units mm, y up. Colour 255 (black), level 1, object name "neu"/"new".

| file | what is in it | picture (reopened after a restart) |
|---|---|---|
| four-objects.vcad | line from (17,113), 48 long, level; rectangle corner (80,170), 32 by -25; circle centre (33,151), radius 13; text `TEST123` at (80,113), height and width 0.25 (tiny on screen: a short dash) | four-objects.png (text shows highlighted) |
| four-objects.pict | Sichern unter > PICT Format of the same drawing, data fork as written (type PICT, creator MDRW) | not opened |
| four-objects.dxf | VersaLINK "VersaCAD to DXF" (AC2.10) | not opened |
| four-objects.igs | VersaLINK "VersaCAD to IGES" | not opened |
| four-objects.versalink.txt | VersaLINK "VersaCAD to ASCII Text" (CR line ends) | not opened |
| line-a.vcad, line-b.vcad | one level line from (2,18), 4 long. Meant as a colour pair, but the colour change did not take: both are colour 255 and differ in **one byte**, 0x11 (43 / 78), with no edit to the object between the two saves | line-a.png, line-b.png |

## Second round (29 December 2026)

Each file: data fork (`.vcad`), MacBinary (`.vcad.macbin`), picture (`.png`, opened again after an emulator restart unless
said). mm, y up. View when drawn: left/bottom 0, right 300. All opened again show objects highlighted (pink/selected).
Unless said: level 1, pen 1, colour 255 (black), width 1, line type 1, density 1. Object name is `neu` or `new`.

| file | what is in it |
|---|---|
| obj-line | 1 line (33,176), dx 79. **Base of the five pairs** |
| obj-polyline | 3 lines (Fortlaufende Linie, 4 points) |
| obj-multiline | two Mehrfach Linie (2 lines each, 4 records), widths 0.25 and 10; drawn in a 30 mm view |
| obj-rectangle | rectangle (33,176), 63 by -37 |
| obj-octagon | Vieleck, 8 sides, centre (65,161), radius 31 |
| obj-circle | centre (65,161), radius 22 |
| obj-ellipse | centre (64.5,161), radii 15.008 and 31.5, rotated 1.537 rad |
| obj-arc | Bogen by three points, centre (64.5,149.45), radius 33.55 |
| obj-bezier | 1 Bezier, one control point: start (17,161), control +(63,0), end +(32,22) |
| obj-points | 2 points (33,176), (65,176) |
| obj-text-5mm | text `TEXT 123 abc` at (33,161), 5 x 5 |
| obj-dim-linear-79 / -63 | linear dimension (a pair: only the second point differs), text 0.25 (shows as a dot) |
| obj-dim-linear-79-text5 | as -79, text 5 x 5 (`79.0000`), text corner 1.5 mm from -79's. Text-size pair with -79. Picture taken BEFORE closing: reopened, only the two handles were drawn, seen once |
| obj-dim-angular | angular dimension, 5 clicks, text 0.25 |
| obj-dim-radius | circle r 22 + radius dimension: stored as text `22.0000 R` and three lines |
| pair-line-colour35 | obj-line with Farbe 35 (red) |
| pair-line-level2 | obj-line with Ebene 2 |
| pair-line-type2 | obj-line with Typ 2 (dashes too fine to see at this view) |
| pair-line-pen3 | obj-line with Stift 3 |
| pair-line-width3 | obj-line with Weite 3 (visibly thicker) |
| import-from-dxf | VersaLINK "DXF to VersaCAD" of four-objects.dxf; came out in **inches**, level 2; picture shows the default view only |
| import-from-iges | VersaLINK "IGES to VersaCAD" of four-objects.igs; rectangle as lines; picture shows the default view only |
| plot-draw1.hpgl | Plotten to file, plotter "Bruning Zeta 824CS", of the first round's four-object drawing draw1 (HPGL, 769 bytes) |

No text-size pair of plain text: the 10 mm text was never placed.

## Third round (30 December 2026)
Typed points (Eingabe), view Basis Fenster 0,0..300, colour 255. Pictures taken after quitting and starting VersaCAD again.

| file | what is in it |
|---|---|
| rect-typed | one rectangle (40,100) to (140,160). Pair with plate-typed |
| plate-typed | the same rectangle, circle centre (90,130) r 15, text `Lochplatte` 5 x 5 at (40,170), linear dimension (40,100)-(140,100), depth -15, its text `100.0000` 5 x 5 at (75,87) |
| symbol-placed | one placed symbol `draw1` from library `lib1`, insertion point (112,139); the symbol is the first round's four objects (line 48, rectangle 32 x -25, circle r 13, text `TEST123`). Pair with four-objects |
| symbol-library.vcadlib | the library `lib1` (100 cells, 10 x 10), symbol `draw1` in cell 1. Type `2DL `, creator `VCAD`. Used to place the symbol; not reopened after a restart of its own |

## Fourth round, 30 December 2026 (colour 255, typed points in mm; each opened again after quitting VersaCAD; selected objects show pink)
- obj-fillet-r8: lines (20,180)-(60,180) and (70,170)-(70,130), then Rundung radius 8 ("Automatisch Ausrichten"). Saved as: line from (20,180) 42 long, arc radius 8 centre (62,172), line (70,130) 42 long.
- obj-mirror: an L, (40,120)-(40,180) and (40,120)-(70,120), mirrored (no copy) about the horizontal line y=150. Saved: from (40,180), 60 down and 30 right.
- pair-layers: two 60 mm lines from (40,180) on Ebene 1 and from (40,150) on Ebene 2.
- pair-group: the same drawing saved under another name after clicking the upper line in group mode and Gruppe > "bilden durch invertieren". Differs from pair-layers in one byte (offset 18, 0x44 / 0xE4), meaning unknown; no sign that the group is stored.
- `hatch-square.vcad` (+ `.macbin`, `.png` opened again): a 30 x 30 mm rectangle, corners (60,140) and (90,170), with line hatching (spacing 3, angle 45, no. 1) and over it the pattern "sand" (scale 5 typed, no. 2).

## Snowshoe (from the film, 30 December 2026)
`snowshoe.vcad` (+ `.macbin`, `snowshoe.png` opened again after quitting VersaCAD). mm, y up, view Links -80, Rechts 1190, Unten -100. A snowshoe
1000 long, 300 wide, middle line y = 300. Frame: lines and arcs in colour 101, width 3 (typed points, Absolute, Relative and Polar; fillets radius 250 and,
at the toe, 80; chamfer 25 on the tail corners), top half mirrored with copy about y = 300. Two crossbars as pairs of lines at x = 500/530 and
760/790. Lacing: rectangle (550,170)-(740,430) in colour 95 with two line hatches, spacing 40, angles 45 and 135. Linear dimensions `1000` and `300`
in colour 210 (precision 1, text 30 x 30, font 1). Text `SCHNEESCHUH` 40 x 40 at (280,520).
