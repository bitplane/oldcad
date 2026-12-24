# NorthCAD-3D test drawings

These were all drawn for these tests, by keyboard, in NorthCAD-3D 4.2 (DOS, shareware, 1991) in an emulator. The program saved every one of them in its only format, `.N3D`. It has no export and no printing, and its one kind of object is the straight line, so there are no circles, texts, dimensions, hatches or layers here.

- `*.n3d`: the drawings, as the program saved them. Only the names were changed, from capitals to small letters.
- `screen/NAME.png`: what the program shows for each one with View Menu, FULL SCRN: the whole 640x480 screen, with the view and colors that are saved in the file. Pixels are square.
- `screen/NAME-views.png`: the same with PLAN VIEW, for the three whole drawings: from above, from the front and from the right side, and the saved view at the top right.

`empty.n3d` has no picture, as the program doesn't draw a view of a file without lines.

Every file was opened in the program again and saved once more, and came out the same, byte for byte. There are no names of people, serial numbers or paths in them.

Positions are X, Y, Z as the program shows them: X to the right, Y away from the viewer, Z up. They're stored in another order and with other signs. Lines are in the order that they're in the file. Settings that aren't mentioned are the program's defaults: color 1, background 0, seen from the front, not zoomed.

## Whole drawings

**`boat.n3d`**: a small open sailing boat, 38 lines, drawn at a steady hand speed in one go. Rotation 60, tip 20, background 11, drawing unit 200. Color 4 has palette number 44 instead of 39, which makes the sails red. One wrong line was drawn and erased on the way, and left nothing in the file. Joined-up lines, a corner after another:

- Color 1, the hull's edge: 0,-2000,-1000; -600,-1000,-1200; -800,400,-1200; -600,1800,-1000; 600,1800,-1000; 800,400,-1200; 600,-1000,-1200; 0,-2000,-1000
- Color 1, its bottom and the bow: 0,-1600,-1800; -400,-1000,-1800; -600,400,-1800; -400,1800,-1600; 400,1800,-1600; 600,400,-1800; 400,-1000,-1800; 0,-1600,-1800; 0,-2000,-1000
- Color 1, six lines that join the two: -400,-1000,-1800 to -600,-1000,-1200; -800,400,-1200 to -600,400,-1800; -400,1800,-1600 to -600,1800,-1000; 600,1800,-1000 to 400,1800,-1600; 600,400,-1800 to 800,400,-1200; 600,-1000,-1200 to 400,-1000,-1800
- Color 2, the mast: 0,-600,-1800; 0,-600,2200
- Color 2, the boom: 0,-600,-600; 800,1400,-600
- Color 4, the big sail: 0,-400,-400; 0,-400,2000; 600,1200,-400; 0,-400,-400
- Color 4, the small sail: 0,-1800,-800; 0,-800,1400; 200,-800,-400; 0,-1800,-800
- Color 6, the seat: -600,400,-1400; 600,400,-1400; 600,800,-1400; -600,800,-1400; -600,400,-1400
- Color 6, the rudder and its stick: 0,1800,-1000; 0,2200,-1000; 0,2200,-2000; 0,1800,-2000; 0,1800,-1000; 0,1200,-1000

**`shed.n3d`**: a garden shed with a gable roof. Rotation 30, tip 20, 26 lines. Color 1: floor at Z -1000, eaves at Z 500, X from -1000 to 1000, Y from -1500 to 1500, ridge from 0,-1500,1500 to 0,1500,1500. Color 4: the door in the front wall, 600 wide and 1200 high, and its handle. Color 6: the window in the right wall, 1000 by 500, with one bar.

**`mast.n3d`**: a lattice mast. Rotation 30, tip 20, 33 lines. Color 1: square rings of 2000, 1600, 1200, 800 and 400 across, at Z -2400, -1200, 0, 1200 and 2400, then four legs. Color 6: a zigzag up the front and one down the right side. Color 14: an aerial from 0,0,2400 to 0,0,2800.

## One thing at a time

| File | Lines | What |
|---|---|---|
| `empty.n3d` | 0 | a new drawing, saved at once |
| `line1.n3d` | 1 | 100,200,300 to 1100,-400,700 |
| `axes3.n3d` | 3 | from 0,0,0: color 1 to 1000,0,0, color 2 to 0,2000,0, color 3 to 0,0,3000 |
| `cube12.n3d` | 12 | a cube from -500 to 500 each way. |
| `colors16.n3d` | 16 | upright lines in colors 0 to 15, from Z -1000 to 1000 at Y 0. Color n is at X -1500 + 200n. Color 0 is black on black |
| `limits.n3d` | 6 | the shortest, the longest and odd numbers. |
| `palette.n3d` | 4 | lines from X -1000 to 1000 at Y 0, with changed palette numbers. |
| `settings.n3d` | 3 | color 9: 0,0,0 to 1000,0,0 to 1000,1000,0 to 1000,1000,1000, with every setting changed. |
| `moved.n3d` | 1 | drawn from -1000,-1000,-1000 to 1000,1000,1000, then moved 200 right, 200 forward and 200 up. It ends at -800,-1200,-800 to 1200,800,1200 |
| `scaled.n3d` | 1 | the same line, then width smaller by .50, length larger by .50 and height smaller by .75. It ends at -500,-1500,-750 to 500,1500,750 |
| `erased.n3d` | 11 | `cube12` with its 11th line erased, saved over the 12-line file. Has 26 leftover bytes at the end. Seen with rotation 300, tip 20 |

**`cube12.n3d`**: Color 6, joined up: -500,-500,-500; 500,-500,-500; 500,500,-500; -500,500,-500; -500,-500,-500; -500,-500,500; 500,-500,500; 500,500,500; -500,500,500; -500,-500,500. Then color 12, three uprights from Z -500 to 500 at 500,-500, at 500,500 and at -500,500.

**`limits.n3d`**: 1: color 1, 0,0,0 to 1,0,0. 2: color 2, 0,0,0 to 0,0,0, with no length. 3: color 3, 123,-456,789 to -987,654,-321. 4 to 6: color 5, from -7000 to 7000 along X, then Y, then Z.

**`palette.n3d`**: Color 1 at Z 0, with its palette number changed from 46 to 47. Color 2 at Z 500, 54 to 56. Color 3 at Z 1000, 15 to 12. Color 8 at Z 1500, 28 to 38. Background 11.

**`settings.n3d`**: Rotation 30, tip 20, zoom level 4, panned one step right and one up. Axes grid on, small cursor, relative coordinates, Top-Bottom plane, drawing unit 37, move unit 77, scale factor .80.
