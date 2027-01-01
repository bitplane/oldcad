# ARCADE 1.2: files that oldcad wrote

ARCADE opened each of these after a restart. `NAME.png` is its screen with the file, which has the upper left part of
the sheet. It saved `WINDPUMP`, `EGGS` and `SHOP1` again with the same bytes, except for the two check words at 14.

| File | What it was made from |
|---|---|
| `WINDPUMP.BID` | `windpump` in `xcad` |
| `EGGS.BID` | `EGGLABEL` in `easy-draw-atari` |
| `WAGON.BID` | `wagon` in `draftchoice`, which has white lines over black areas and more corners than ARCADE can open in one polygon |
| `HIVE.BID` | `hive` in `supercad` |
| `SHOP1.BID` | `SHOP.ZNG` of this program, written anew as one layer |
| `LAMP.SMD` | `fine/MINE.SMD` with another symbol, which is on its second page |

A polygon can have 50 points with the first one again at its end. With 51 the program crashes.
