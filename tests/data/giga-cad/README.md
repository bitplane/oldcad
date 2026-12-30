# Test objects made in Giga-CAD 1.0 (C64)

Giga-CAD is by Stefan Vilsmeier and Stefan Lippstreu (64'er / Markt & Technik, 1986). All objects here are our own.

`ob.NAME.seq` = the SEQ file; `giga-cad-tests.d64` holds them all. `NAME.png` = the object **loaded again from the file**
with Disk > A. Objekt laden into the freshly started program (a VICE snapshot taken at the empty main menu before
anything was made), shown in the main menu's front view (b right, c down; depth a is not visible there).
"Read back" is what `../notes/tools/obread.py -v` finds; coordinates are (a depth, b right, c down), 1 unit = 1 pixel
of the 2D drawing screen, origin at the cross. All files were written by the program itself (it has no other export).

## Pairs that differ in one thing
| Pair | Difference | In the file |
|---|---|---|
| `pair1` / `pair2` | third corner of a triangle one unit lower (screen y 130 / 131) | one byte, offset 40: `2c` / `36` (c = +30.0 / +31.0) |
| `square` / `squarey20` | the square moved 20 up (key 5) | every c 20 less |
| `square` / `squarex20` | a second square, 20 to the right (key 6); the first stays | header and one more surface |
| `cube` / `cuberot` | Form: key 2 = 30, key 1 = 25, key 0 = 1.5 | same size and order, all coordinates changed |

## ob.pair1, ob.pair2
Flaeche: corners at screen (130,70) (190,70) (190,130) - pair2: (190,131) - closed with the left arrow.

```
ob.pair1.seq size 56 header [2, 3, 0]  surface 1 rule 0 macro 0 [(0,-30,-30), (0,30,-30), (0,30,30)]
ob.pair2.seq size 56 header [2, 3, 0]  surface 1 rule 0 macro 0 [(0,-30,-30), (0,30,-30), (0,30,31)]
```

## ob.cube
Flaeche: square (130,70) (190,70) (190,130) (130,130); `+` (duplicate), key 4 value 60 (depth), `*` (join).
A cube of side 60: a = -60..0, b and c = -30..30. 6 surfaces, 24 points, rule 0, no names. Order: original, copy, 4 sides.

## ob.cuberot
`ob.cube` loaded, then in the main menu's Form: key 2 "Drehwinkel" 30, key 1 "Drehwinkel" 25, key 0
"Verzerrungsfaktor" 1.5. All about the origin (not the object's centre), values rounded to 0.1. Surface 1:
(22.5,-54.5,-24.5), (-22.5,16.0,-57.3), (-22.5,54.1,24.3), (22.5,-16.4,57.1).

## ob.pyramid (a body of revolution)
Rotation: one line from screen (130,100) to (190,180) (the axis), "Anzahl der Facetten" 4, "Rotationswinkel" 360,
"Verbindungsvorschrift" 0, "Makro - Name" pyr. A square pyramid: apex (0,0,30), base corners (+-80 or 0) at c = -30,
base open. 4 surfaces of 4 points each, the apex written twice; macro 1 = `PYR`.

## ob.box
The same square, then key 4 value 40, key 5 value 30, + (duplicate), key 6 value 80, * (join).

Read back:
```
ob.box.seq size 198 header [7, 24, 0] surfaces 6 rules [0] macros [] points/surface [4]
  range [(-40.0, -40.0), (-30.0, 110.0), (-60.0, 0.0)]
  surface 1 rule 0 macro 0 [(-40.0, -30.0, -60.0), (-40.0, 30.0, -60.0), (-40.0, 30.0, 0.0), (-40.0, -30.0, 0.0)]
  surface 2 rule 0 macro 0 [(-40.0, 50.0, -60.0), (-40.0, 110.0, -60.0), (-40.0, 110.0, 0.0), (-40.0, 50.0, 0.0)]
  surface 3 rule 0 macro 0 [(-40.0, 30.0, -60.0), (-40.0, -30.0, -60.0), (-40.0, 50.0, -60.0), (-40.0, 110.0, -60.0)]
  surface 4 rule 0 macro 0 [(-40.0, 30.0, 0.0), (-40.0, 30.0, -60.0), (-40.0, 110.0, -60.0), (-40.0, 110.0, 0.0)]
  surface 5 rule 0 macro 0 [(-40.0, -30.0, 0.0), (-40.0, 30.0, 0.0), (-40.0, 110.0, 0.0), (-40.0, 50.0, 0.0)]
  surface 6 rule 0 macro 0 [(-40.0, -30.0, -60.0), (-40.0, -30.0, 0.0), (-40.0, 50.0, 0.0), (-40.0, 50.0, -60.0)]
```

## ob.square
Flaeche: corners at screen (130,70) (190,70) (190,130) (130,130), closed with the left-arrow key. The base of the pairs.

Read back:
```
ob.square.seq size 62 header [2, 4, 0] surfaces 1 rules [0] macros [] points/surface [4]
  range [(0.0, 0.0), (-30.0, 30.0), (-30.0, 30.0)]
  surface 1 rule 0 macro 0 [(0.0, -30.0, -30.0), (0.0, 30.0, -30.0), (0.0, 30.0, 30.0), (0.0, -30.0, 30.0)]
```

## ob.squarex20
Two squares: the base square, plus a second one moved with key 6 value 20 (the first was still in memory).

Read back:
```
ob.squarex20.seq size 89 header [3, 8, 0] surfaces 2 rules [0] macros [] points/surface [4]
  range [(0.0, 0.0), (-30.0, 50.0), (-30.0, 30.0)]
  surface 1 rule 0 macro 0 [(0.0, -30.0, -30.0), (0.0, 30.0, -30.0), (0.0, 30.0, 30.0), (0.0, -30.0, 30.0)]
  surface 2 rule 0 macro 0 [(0.0, -10.0, -30.0), (0.0, 50.0, -30.0), (0.0, 50.0, 30.0), (0.0, -10.0, 30.0)]
```

## ob.squarey20
Base square moved with key 5 value 20.

Read back:
```
ob.squarey20.seq size 62 header [2, 4, 0] surfaces 1 rules [0] macros [] points/surface [4]
  range [(0.0, 0.0), (-30.0, 30.0), (-50.0, 10.0)]
  surface 1 rule 0 macro 0 [(0.0, -30.0, -50.0), (0.0, 30.0, -50.0), (0.0, 30.0, 10.0), (0.0, -30.0, 10.0)]
```

## Added 29 December 2026 (second session): tilted cube, macro, pictures, film

`giga-cad-tests.d64` holds the first set only; these are separate files.

| File | What is in it | Picture |
|---|---|---|
| `ob.w3.seq` | `cuberot` turned once more in Form: key `3` = 30. Three faces show. 6 surfaces, 24 points, rule 0 | `w3.png`: loaded again after a restart |
| `ob.w4.seq` | `w3` after: one face of the cube deleted (Löschen A, `L`), the other five made one macro (Makro H, name `wuerfel`), then one small triangle drawn with Zeichnen: (0,6,0) (0,6,12) (0,0,12). Header 7, 23, 1; macro `WUERFEL` | `w4.png`: loaded again after a restart (the deleted face is not visible in a wire frame: its edges belong to other faces too) |
| `ma.teilfel.seq` | that macro (5 surfaces) saved on its own with Makro B. The name came out as `teilfel` because `teil` was typed over the offered `wuerfel` | listed by Makro D |
| `pi.draht.prg` | wire frame of `w3`, saved with `S` in the viewer. 8194 bytes: load address $2000, 8192 bytes of hi-res bitmap | `pi.draht.png`: Disk E after a restart |
| `pi.verdeckt.prg` | the same, hidden lines removed | `pi.verdeckt.png` |
| `pi.schatten.prg` | the same, shaded, light at 0,500,-200 (the default) | `pi.schatten.png` |
| `giga-cad-film.d64` | a wire-frame film of `w3`: `fi.dreh 1` to `fi.dreh 24` (1922 bytes each: load address $2000, 160 x 96 bitmap in C64 cell order), Drehung des Koerpers about Z; and the working file `cad.main.datas` | `film.png`: the player CAD.MOVIE |
| `hardcopy-epson.prn` | what CAD.HARDCOPY sent to the printer for `pi.schatten` (1-fach, single density, Epson set-up): `ESC A 8`, then 25 rows of `ESC K` with 320 bytes. 8128 bytes | the picture is `pi.schatten.png` |

## Made by following the guide (29 December 2026)

| File | What is in it | Picture |
|---|---|---|
| `ob.wuerfel.seq` | the guide's worked example, corners set with the joystick, then `+`, key 4 = 60, `*`, and in Form key 2 = 30, key 1 = 25, key 3 = 30. **Not an exact cube:** two corners of the square were off, at screen (190,124) and (132,128) instead of (190,130) and (130,130). 6 surfaces, 24 points, rule 0; coordinates by `obread.py -v` | `wuerfel.png`: loaded again after a restart |
| `pi.bild1.prg` | the same, shaded, light at 0,500,-200, saved with `S` | `bild1.png`: Disk E after a restart |
| `hv.gross1.prg` to `hv.gross4.prg` | a shaded 4-fold picture (`hv.gross 1` to `4` on the disk) of `cuberot`, 8194 bytes each, load address $2000, hi-res bitmap | `hv.gross.png`: the four pieces decoded from the files (1 2 / 3 4), not opened in the program |

## Filmed rain-gauge funnel

The rain-funnel files contain the object built in the tutorial, its macro, shaded picture, large wire-frame pictures, C64 animation, and printer output.
