# One of each: 3D-Zeichnen (Atari ST, GFA BASIC, 1986), by Louis Vincent, Schiltigheim

34 drawings (`.crd`) and 19 observer positions (`.po`). Made on 31 December 2026 in the program itself (ZEICHNEN.BAS run by GFABASRO, Hatari mono ST, EmuTOS 1.4 US): points set with the mouse until the x/y/z readout showed the value, then `+`; files written with `S SAVE` / `SP S BEOB.POS`. The program writes no other format. Names here are longer than the 8 letters that the Atari allows; the contents are untouched.

Every file was opened again after a restart, photographed, and saved once more: all 53 second saves are byte for byte the same. Drawings were opened in order of rising entry count, because the program otherwise draws one leftover line of the previous, longer drawing. `notes/tools/check_fine.py` reads the set and compares it with the typed numbers: all agree.

Coordinates are program units x,y,z. Start position for the pictures: AL 90, BE 35, GA 0, PH 10, XV -290, YV 770, ZV 130. In each picture: top left X right / Y down, top right Z right / Y down, bottom right Z right / X down, bottom left perspective.

| file | contents | pair of | picture | note | opened again |
|---|---|---|---|---|---|
| empty.crd | nothing; count 0, then one line 0,0,0 | - | pictures/empty.png | nothing drawn | yes |
| end-only.crd | only `*`: one 0,0,0 | empty | pictures/end-only.png | nothing drawn | yes |
| point.crd | one point (100,50,50) | empty | pictures/point.png | a single point is not drawn | yes |
| point-twice.crd | (100,50,50) twice: a line of no length | point | pictures/point-twice.png | a dot | yes |
| line.crd | line (20,30,50)-(120,30,50) | empty | pictures/line.png |  | yes |
| line-end-x130.crd | end point x=130 | line | pictures/line-end-x130.png | one number differs | yes |
| line-y80.crd | both points at y=80 | line | pictures/line-y80.png |  | yes |
| line-z90.crd | both points at z=90 | line | pictures/line-z90.png |  | yes |
| line-reversed.crd | the same points entered from x=120 to x=20 | line | pictures/line-reversed.png | looks like line | yes |
| line-ended.crd | line, then `*` | line | pictures/line-ended.png | looks like line | yes |
| line-ended-twice.crd | line, then `*` `*`: an empty polyline | line-ended | pictures/line-ended-twice.png | looks like line | yes |
| polyline-open.crd | 3 points (20,30,50) (120,30,50) (120,100,50) | line | pictures/polyline-open.png |  | yes |
| polyline-point-removed.crd | polyline-open, then `-`: the file is byte for byte line.crd (nothing deleted is kept) | polyline-open | pictures/polyline-point-removed.png | looks like line | yes |
| triangle.crd | closed: (20,30,50) (120,30,50) (70,100,50) (20,30,50) | - | pictures/triangle.png |  | yes |
| rectangle.crd | rectangle (20,30)-(120,100) at z=50, 5 points | - | pictures/rectangle.png |  | yes |
| lines-two.crd | line, `*`, then (20,80,50)-(120,80,50) | line | pictures/lines-two.png |  | yes |
| line-through-origin.crd | typed as line, the point 0,0,0, second line: the file is byte for byte lines-two.crd | lines-two | pictures/line-through-origin.png | origin = `*` | yes |
| coords-zero.crd | (0,0,50) (50,0,0) (0,50,0) (0,0,50): zeros that are not the end mark | - | pictures/coords-zero.png | lines on a window edge do not show | yes |
| coords-largest.crd | (1,1,1)-(199,199,318), nearly the largest that the windows give | - | pictures/coords-largest.png |  | yes |
| raise-wall.crd | line, `h` 2 points by 40 (11 entries) | line | pictures/raise-wall.png |  | yes |
| raise-wall-20.crd | the same by 20 | raise-wall | pictures/raise-wall-20.png |  | yes |
| raise-box.crd | rectangle (20,30)-(120,100) at z=50, 5 points, `h` 5 by 60 (26 entries) | rectangle | pictures/raise-box.png |  | yes |
| raise-box-after-star.crd | rectangle (20,30)-(120,100) at z=50, 5 points, `*`, `h` 6 by 60 (31 entries; the `*` is one of the 6) | raise-box | pictures/raise-box-after-star.png | looks like raise-box | yes |
| raise-part.crd | 3 points, `h` 2 by 40: only the last two are raised | polyline-open | pictures/raise-part.png |  | yes |
| raise-zero.crd | line, `h` 2 by 0: copies on top of the line | raise-wall | pictures/raise-zero.png | looks like line | yes |
| raise-negative.crd | line, `h` 2 by -80: z=-30 | raise-wall | pictures/raise-negative.png | negative numbers | yes |
| raise-fraction.crd | line, `h` 2 by 12.5: z=62.5 | raise-wall | pictures/raise-fraction.png | not whole | yes |
| raise-tiny.crd | line, `h` 2 by 0.001: z=50.001 | raise-zero | pictures/raise-tiny.png | looks like line | yes |
| raise-large.crd | line, `h` 2 by 100000: z=100050 | raise-wall | pictures/raise-large.png |  | yes |
| raise-twice.crd | wall by 40, `*`, then `h` 12 (everything) by 60 (61 entries) | raise-wall | pictures/raise-twice.png |  | yes |
| merge.crd | line.crd loaded, line-y80.crd merged: one extra 0,0,0 between | lines-two | pictures/merge.png | byte for byte lines-two.crd | yes |
| merge-itself.crd | line.crd loaded and merged with itself | merge | pictures/merge-itself.png | looks like line | yes |
| house.crd | box 20..120 x 30..100, z 50..110; ridge (20,65,150)-(120,65,150); two gables; a door at y=100, x 60..80, z 50..90 (42 entries) | raise-box | pictures/house.png |  | yes |
| many.crd | rectangle (20,30)-(120,100) at z=50, 5 points, `h` 5 by 20, `h` 26 by 30, `h` 80 by 40 (452 entries) | raise-box | pictures/many.png |  | yes |

## Observer positions

Each is `default.po` with one thing changed by the key named. Pictures show raise-box.crd with the position loaded (`LP L BEOB.POS`).

| file | AL BE GA PH XV YV ZV view | how | picture | opened again |
|---|---|---|---|---|
| default.po | 90 35 0 10 -290 770 130 0 | the position at program start | pictures/default-po.png | yes |
| al120.po | 120 35 0 10 -290 770 130 0 | key 2 (AL 90→120); box out of the picture | pictures/al120-po.png | yes |
| al60.po | 60 35 0 10 -290 770 130 0 | key 8 (AL 60); box out of the picture | pictures/al60-po.png | yes |
| al95.po | 95 35 0 10 -290 770 130 0 | `r`, key 2 (step 5°) | pictures/al95-po.png | yes |
| be65.po | 90 65 0 10 -290 770 130 0 | key 4 (BE 65); box out of the picture | pictures/be65-po.png | yes |
| be-minus25.po | 90 -25 0 10 -290 770 130 0 | key 6 twice (BE -25) | pictures/be-minus25-po.png | yes |
| be395.po | 90 395 0 10 -290 770 130 0 | key 4 twelve times (BE 395, not brought back to 35) | pictures/be395-po.png | yes |
| ga30.po | 90 35 30 10 -290 770 130 0 | key 7 (GA 30) | pictures/ga30-po.png | yes |
| ga-minus30.po | 90 35 -30 10 -290 770 130 0 | key 9 (GA -30) | pictures/ga-minus30-po.png | yes |
| ph40.po | 90 35 0 40 -290 770 130 0 | key 1 (PH 40) | pictures/ph40-po.png | yes |
| ph-minus20.po | 90 35 0 -20 -290 770 130 0 | key 3 (PH -20) | pictures/ph-minus20-po.png | yes |
| xv-190.po | 90 35 0 10 -190 770 130 0 | key X (XV -190) | pictures/xv-190-po.png | yes |
| xv-280.po | 90 35 0 10 -280 770 130 0 | `d`, key X (step 10) | pictures/xv-280-po.png | yes |
| yv870.po | 90 35 0 10 -290 870 130 0 | key Y (YV 870) | pictures/yv870-po.png | yes |
| zv230.po | 90 35 0 10 -290 770 230 0 | key Z (ZV 230); box mostly below the screen | pictures/zv230-po.png | yes |
| view1.po | 90 35 0 10 -290 770 130 1 | OPTIONS V1 PERSPEKTIVE | pictures/view1-po.png | yes |
| view2.po | 90 35 0 10 -290 770 130 2 | OPTIONS V2 OBEN | pictures/view2-po.png | yes |
| view3.po | 90 35 0 10 -290 770 130 3 | OPTIONS V3 SEITE | pictures/view3-po.png | yes |
| view4.po | 90 35 0 10 -290 770 130 4 | OPTIONS V4 VORN | pictures/view4-po.png | yes |

## Not here

- Circles, arcs, text, dimensions, layers, colours, line styles, symbols, units: the program has none.
- Fills (`F1`-`F8`, `F`) are only paint on the screen and are not saved.
- Copy, move, turn, delete of one object: the program has none; `-` removes the last entry (polyline-point-removed).
- A printout (`P`): needs the full GFA BASIC.
- Numbers in exponent form: not reached. `h` by 1234567891234567 threw the program out to the desktop, and so did `h` on 131 entries (656 in all).
