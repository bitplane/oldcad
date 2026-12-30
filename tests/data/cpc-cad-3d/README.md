# CAD 3D (DIMensionNEW / Idealogic, Amstrad CPC, 1986): test files

Made by us in the program. Each body is two AMSDOS binary files, NAME.BIN (points) and NAME1.BIN (description), with their 128-byte header, as they lie on the disk. Name in every file: as below; date 01/01/86, time 12.00, password CAD.
NAME.png: the body loaded again after a restart, in Proyec, turned a few steps (ALFA and BETA shown in the picture) so that depth is visible.

| Body | What is in it |
|---|---|
| LINEA | a straight line as two planes (Z 100 and -100), one object |
| CUADRO | a four-cornered outline as two planes, Z 100 and -100 |
| PIRAMID | like CUADRO, but the second plane has FACTOR -0.5 (half size); outline drawn afresh, so corners differ by a few units |
| GIRO | like CUADRO, but the second plane has ALFA 45; outline drawn afresh |
| TRES | like CUADRO with three planes, at Z 100, 0 and -100; outline drawn afresh |
| DOS | CUADRO exactly, plus a second object (triangle, Z 50 and -50) |
| ARCO | an arc of height 40 closed by a straight side, Z 100 and -100 |

VISTA.BIN is not a body: the screen saved with Guarda while CUADRO was shown (VISTA.png is how the screen looked just before).

## Contents as read by ../notes/tools/cad3d.py (X, Y, Z)
```
name='LINEA' date='01/01/86' time='12.00' password='CAD' points=6
object 0: 2 planes of 3 points
  plane 0: (-37,0,100) (42,0,100) (-37,0,100)
  plane 1: (-37,0,-100) (42,0,-100) (-37,0,-100)
name='CUADRO' date='01/01/86' time='12.00' password='CAD' points=10
object 0: 2 planes of 5 points
  plane 0: (-40,36,100) (34,36,100) (34,-15,100) (-19,-15,100) (-40,36,100)
  plane 1: (-40,36,-100) (34,36,-100) (34,-15,-100) (-19,-15,-100) (-40,36,-100)
name='PIRAMID' date='01/01/86' time='12.00' password='CAD' points=10
object 0: 2 planes of 5 points
  plane 0: (-25,39,100) (34,39,100) (34,-15,100) (-22,-15,100) (-25,39,100)
  plane 1: (-12.5,19.5,-100) (17,19.5,-100) (17,-7.5,-100) (-11,-7.5,-100) (-12.5,19.5,-100)
name='GIRO' date='01/01/86' time='12.00' password='CAD' points=10
object 0: 2 planes of 5 points
  plane 0: (-38,37,100) (39,37,100) (39,-17,100) (-16,-17,100) (-38,37,100)
  plane 1: (-0.7,53,-100) (53.7,-1.4,-100) (15.6,-39.6,-100) (-23.3,-0.7,-100) (-0.7,53,-100)
name='TRES' date='01/01/86' time='12.00' password='CAD' points=15
object 0: 3 planes of 5 points
  plane 0: (-36,39,100) (40,39,100) (40,-16,100) (-23,-16,100) (-36,39,100)
  plane 1: (-36,39,0) (40,39,0) (40,-16,0) (-23,-16,0) (-36,39,0)
  plane 2: (-36,39,-100) (40,39,-100) (40,-16,-100) (-23,-16,-100) (-36,39,-100)
name='DOS' date='01/01/86' time='12.00' password='CAD' points=18
object 0: 2 planes of 5 points
  plane 0: (-40,36,100) (34,36,100) (34,-15,100) (-19,-15,100) (-40,36,100)
  plane 1: (-40,36,-100) (34,36,-100) (34,-15,-100) (-19,-15,-100) (-40,36,-100)
object 1: 2 planes of 4 points
  plane 0: (71,53,50) (100,53,50) (100,29,50) (71,53,50)
  plane 1: (71,53,-50) (100,53,-50) (100,29,-50) (71,53,-50)
name='ARCO' date='01/01/86' time='12.00' password='CAD' points=48
object 0: 2 planes of 24 points
  plane 0: (-56,0,100) (-56,0,100) (-51,17,100) (-46,24,100) (-41,29,100) (-36,32,100) (-31,35,100) (-27,37,100) (-22,38,100) (-17,39,100) (-12,40,100) (-7,40,100) (-2,40,100) (3,39,100) (8,38,100) (13,37,100) (18,35,100) (22,32,100) (27,29,100) (32,24,100) (37,17,100) (42,0,100) (42,0,100) (-56,0,100)
  plane 1: (-56,0,-100) (-56,0,-100) (-51,17,-100) (-46,24,-100) (-41,29,-100) (-36,32,-100) (-31,35,-100) (-27,37,-100) (-22,38,-100) (-17,39,-100) (-12,40,-100) (-7,40,-100) (-2,40,-100) (3,39,-100) (8,38,-100) (13,37,-100) (18,35,-100) (22,32,-100) (27,29,-100) (32,24,-100) (37,17,-100) (42,0,-100) (42,0,-100) (-56,0,-100)
```

PRINT.PRN is not a body: the bytes sent to the printer by Impres in Proyec, with the codes as on the disk (ESC L, density 0). On screen: a body of two outlines 40 wide and 38 high at Z 50 and -50, head-on, moved up and right with Desp, and the notes CUADRO 40X40 / ABCD / EF / GH written with Text. PRINT.png is that stream drawn out as dots (not a screen shot).

## CHAPEL (made while filming, ../film/)
CHAPEL.BIN and CHAPEL1.BIN: a chapel with a steeple and a door, three objects, ten units to the foot; name CHAPEL, date 01/01/86, time 12.00, password BELL. Object 0, the hall: a five-cornered gable outline at INCZ 70 and -70. Object 1, the steeple: one 40 unit square laid flat (BETA 90, INCZ 45) at INCY -6 and 30, again 1.25 times as large at INCY 30 (FACTOR .25), and shrunk to a point at INCY 90 (FACTOR -1). Object 2, the door: an outline with an arc of height 10, twice at INCZ 70. Dist from the point to a corner of the eaves reads 69.6419414, vector (25, 60, 25).
CHAPEL.png: loaded again after a restart, in Proyec, GAMMA 30 and BETA 20.
CHAPSCR.BIN: the screen saved with Guarda from the front view in Proyec (a 16K screen picture, not a body). CHAPSCR.png: the screen after that save.
