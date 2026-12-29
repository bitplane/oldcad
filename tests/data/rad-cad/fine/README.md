# Rad CAD: finer test drawings

More drawings, one thing each, made by us in Rad CAD revision 1.01 of 14 April 1990 by Matthew J. W. Ratcliff, in DOSBox-X. They add to those already in `testdata/`. The format has no room for names.

`.cad` is the only format that the program writes. `screen/NAME.png` is the program's own picture of each file, loaded again after a restart (640 x 480, all 36 looked at). Positions are screen dots, x right, y down. All are VGA (639 x 479 in the head). "Pair" means: the two differ in that one thing (and possibly in the junk float `w`, see notes).

**The L** is one closed outline: 100,100 200,100 200,140 140,140 140,220 100,220 (7 points, the first repeated). Its middle is 150,160.
**The spin** is the line 200,100 to 240,200 spun in 90 degree steps about the upright axis 150,80 to 150,220: 4 copies of 2 points. "Cleaned" means after Objects > Cleanup > UNDO, so the file has no other state.

A changed object is followed by its state before the change (`other`), except where it says none.

| File | What is in it | Pair with |
|---|---|---|
| base | The L | |
| base2 | The L again, drawn after a restart. Identical to base, byte for byte | base |
| numpt | The L, after Misc > Num Points was used on it (it turned cyan) | base |
| mov | The L moved: middle from 150,160 to 350,160. Other: the L | base |
| movuu | mov, then Undo twice. Identical to mov, byte for byte | mov |
| movcopy | mov, then Copy of it with the middle at 350,340. The copy has no other state | mov |
| scu | The L, Scale > Uniform, corner dragged to 250,270: 2 times as wide (200), 220/120 as high. Other: the L | scd, base |
| scd | The L, Scale > Differential, corner dragged to 250,280: 2 times as wide and high | scu |
| rz90 | The L turned 90 degrees about Z round 150,160 (anticlockwise). Other: the L | base |
| rzm90 | The same with -90 | rz90 |
| rz360 | The same with 360. Points as the L, the box is off by one | base |
| rx60 | Turned 60 degrees about X round 150,160 | base |
| ry60 | Turned 60 degrees about Y round 150,160 | rx60 |
| cir | A circle of 6 sides, radius 40, centre 200,200 | |
| cirfin | The same, but placed at 300,200 with the last click (final place). No other state | cir |
| sp | The spin, not cleaned: the other state is the flat line | spclean |
| spclean | The spin, cleaned | sp |
| spcopy | sp, then Copy with the middle at 470,150. The copy has no other state and no axis | sp |
| spmov | spclean moved: middle to 320,250. Other: spclean | spclean |
| spsca | spclean, Scale > Differential, corner dragged to 330,250: about 1.9945 times as wide, 2 times as high. z unchanged | spclean |
| spry30 | spclean turned 30 degrees about Y round 150,150 | spclean |
| sprx30 | spclean turned 30 degrees about X round 150,150 | spclean |
| sprxy | sprx30, cleaned, then 30 degrees about Y round 150,150. Other: sprx30's shape | sprx30 |
| sprxz | sprx30, cleaned, then 90 degrees about Z round 150,150. Other: sprx30's shape | sprx30 |
| spuner | spclean, erased and unerased. The change number is 0 and not 7 | spclean |
| offbase | A line 40,200 to 140,200 | off |
| off | offbase turned 180 degrees about Z round 40,200: its end is at x -60, off the screen. Other: offbase | offbase |
| lines3 | Three lines from x 100 to 200, at y 100, 200 and 300 | uner1, short |
| short | lines3 with the third erased | lines3 |
| uner1 | lines3, the first erased and unerased. It is still first | lines3 |
| unerpair | mov, erased and unerased: keeps its other state, change number 0 and not 1 | mov |
| erpair | The L moved as in mov, a line 100,300 to 200,300 added, the L erased. Only the line is left | |
| erall | Two lines, Erase ALL, then a line 100,300 to 200,300. Only that one is left | erpair (same content) |
| egavga | `testdata/ega.cad` opened on a VGA screen and saved: all y times 479/349 | ega.cad |
| cgavga | `testdata/cga.cad` the same: all y times 479/199 | cga.cad |
| mergega | The L, then `testdata/ega.cad` added with Load > Merge: its y are scaled too | base, egavga |
