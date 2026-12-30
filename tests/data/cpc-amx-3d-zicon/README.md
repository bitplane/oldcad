# AMX 3D Zicon v1.1 test drawings

Made in the program (Amstrad CPC 6128, Caprice32). The program is by Zicon Computer Graphics, 1986. Format: ../notes/format.md.
Each `.png` beside a `.3d` shows that file loaded again from disc after a restart. All end with Dist 1000, Move 50, Zoom 100, rot 0.392699 rad, Pers 1000.

| File | Contents |
|---|---|
| box.3d | TubeMaker 4 sides, 2 levels, side 100, level 100: 8 points, 12 lines, corners at radius 70.71, z = -50 and 50 |
| boxrot.3d | box.3d after one click of the 5th icon (rotate Z): 45°, corners at (±50, ±50) |
| boxmove.3d | box.3d after one click of "move right": every x + 50 |
| boxwide.3d | box.3d magnified X 200 (Y, Z 100): every x doubled |
| tri.3d | TubeMaker 3 sides, 1 level, side 100: 3 points, 3 lines, flat (radius 50, then auto-centred, so x = 37.5 and -37.5) |
| oct.3d | TubeMaker 8 sides, 2 levels, side 50, level 100: 16 points, 24 lines |
| sketch.3d | Sketch, flat: an open run of two segments, plus zero-length lines at the last point from repeated button presses: 5 points, 4 lines. Saved by the program as `0.3D` |
| extr0.3d | Sketch of a closed L of six segments, extruded with Z Value 100: 26 points (13 in front at z = 50, then the same 13 at z = -50), 37 lines. Every corner is doubled with a zero-length line (presses counted twice). Outline about (-136,58) (20,60) (20,0) (-74,0) (-74,-98) (-134,-106) (-134,64); the last corner is a little off the first. Turned 45° about Y and back before saving, hence values like -73.9999999 |
| extrc.3d | extr0.3d after Auto centre: same lines, every point moved by x + 58, y + 21 |
| mirx.3d | extrc.3d mirrored on X (Utilities, Mirror): same lines, every x negated |
| lasso.3d | TubeMaker 4 sides, 1 level, side 100 (flat square, corners at radius 70.71), then corner 1 lassoed and moved left once: it is at (-50, 70.71) instead of (0, 70.71) |
| box-screen.zsc | Output > Screen with box.3d loaded (16K MODE 2 dump with AMSDOS header). `box-screen-zsc.png` is the file loaded again from BASIC with `MODE 2:LOAD`, so in BASIC's colours |

## The film's drawing

A barn outline with a door and a six-sided silo, made in the program (run in MAME, `cpc6128`) for `../film/cpc-amx-3d-zicon.mp4`. The `.3d` files are the text the program wrote with `PRINT#9`, read back from the disk in BASIC line by line (MAME didn't write the disk image back), so each ends at the &1A and lacks the leftover bytes up to the 128-byte record. Each `.png` shows that file loaded again after a restart of the program (the same run, after its memory and the machine's program were reset).

| File | Contents |
|---|---|
| barn.3d | Sketch of the barn's end wall (-90,-100) (-90,-20) (-62,22) (0,50) (62,22) (90,-20) (90,-100), closed, Z Value 200: 18 points, 25 lines. (0,50) and the closing corner are doubled (presses counted twice), so 2 lines have no length and 2 repeat others: 21 different lines |
| door.3d | Flat sketch: door 60 x 70 with two crossed braces, and a post from (150,100) to (150,132): 11 points, 7 lines, one of no length |
| yard.3d | barn.3d and door.3d loaded with LOAD two Files, barn turned 90° about Y, moved twice by 50 and turned back, so the door is in the front wall; saved as one: 29 points, 32 lines |
| silo.3d | TubeMaker 6 sides, 2 levels, side 52, level 200, turned upright (two 45° clicks): 12 points, 18 lines |
| roof.3d | yard.3d and silo.3d together (silo moved right 150), six lines added from the top ring to the top of the post (Edit), auto-centred, turned with Rot 15, tipped once, Dist 1200: 41 points, 56 lines, 51 of them different |
| roof-screen.bin | The 16384 bytes of the MODE 2 screen from Output > Screen (`ROOF.ZSC`), loaded at &4000 and dumped, without the AMSDOS header. `roof-screen.png` is drawn from these bytes |
