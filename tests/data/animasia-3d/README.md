# Animasia 3-D test files (made 29 December 2026, Animasia 3-D 1.1b1 shareware by Michael Lutynski)

All are our own drawings, made in the program. Project files are ProDOS type $C5, aux $C008 (the `#C5C008` suffix).
`data-disk.po` is the 800K ProDOS disk they were saved on (names there: PROJECT.1, O, RED, T, IMAGE.1).

| File | Contents | Picture |
|---|---|---|
| 01-rect-and-path | "rectangle 1": flat rectangle (box tool). "path 1": open path of 3 points, a V. Default lights, cameras, ground. Time 00:00.00 | pictures/01-reopened.png |
| 02-box-extruded | 01 with the rectangle extruded once at the default depth, white | pictures/02-reopened.png |
| 03-box-red | 02 with the box coloured purple (swatch row 2, column 3; the file names say red). Pair with 02: colour only | pictures/03-after-save.png (just after saving; no picture of it reopened) |
| 04-box-red-moved-1s | 03, time set to 00:01.00, box dragged down and right, saved at 00:01.00. Its position at 00:00 was not looked at | pictures/04-reopened-after-restart.png |
| 05-export-image | File > Export Image of 04's view, type $C0/$0002; a picture, not a world. Not opened again | none |
| 06-cup-lathe-2keys-orange | "polygon 1": six-point profile lathed 360 degrees, 12 slices (50 points, 108 edges, 60 surfaces), orange, default light; key moments at 00:00 and 00:01 (moved right) | pictures/06-cup-reopened.png |
| 07-cup-lathe-2keys-saved-again | 06 reopened, white swatch clicked, Save As. Same length, 6 bytes differ. A colour pair with 06 | pictures/07-cup-saved-again.png (just after saving; no picture of it reopened) |
| 08-rect | one flat rectangle (box tool), lines view, Main camera | pictures/08-reopened.png |
| 09-rect-coned | 08 after one click of Cone (length 20): 5 points, 8 edges, 5 surfaces; apex at z = 20 | pictures/09-reopened.png, 09-reopened-top.png |
| 10-animate-to-disk | animation ($C2): 640x200, lines, 3 frames/s, 4 frames, 00:00-00:01, looping; a path-extruded rectangle, its path and a radial light | pictures/10-reopened.png, 10-playing.png |
| data-disk.po | the 800K ProDOS disk files 01-05 were saved on (names there: PROJECT.1, O, RED, T, IMAGE.1) | - |
| 11-clock-pendulum | the film's world "Clock" (31 December 2026). "polygon 1": eight-point profile (h,v: -21,118 -13,118 -13,-12 9,-22 21,-45 9,-68 -13,-80 -21,-80) lathed 360 degrees about its first and last points, 12 slices, yellow: the pendulum, a child of "rectangle 1", a small green extruded box (the pin, about 24 x 34 at v=123). "polygon 2": U-turned-over case, outline -130,-130 -130,160 130,160 130,-130 110,-130 110,138 -110,138 -110,-130, extruded once, dark red. Pin orientation z +20 at 00:00.00, -20 at 00:01.00, +20 at 00:02.00, tweened. Saved at 00:02.00 in solids view | pictures/11-clock-reopened.png (opened after a restart) |
| 12-clock-pendulum-animation | animation ($C2) of 11: 640x200, solids, 10 frames/s, 21 frames, 00:00-00:02, looping (60K on disk) | pictures/12-clock-playing.png (opened after a restart and playing) |
| 13-clock-export-image | File > Export Image of 11 as reopened, type $C0/$0002; a picture, not a world. Not opened again | none |
