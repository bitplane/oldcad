# Fine test drawings, 3D Home Architect 1.1 (Broderbund 1993; program by Advanced Relational Technology)

Made by us in the program (Windows 3.1 under DOSBox-X), December 2026. 83 plans, one DXF export of
each, and `pictures/NAME.PLn.png`: each plan **opened again after restarting the emulator**, with its
name in the title bar. All 83 opened. Positions were dragged with the mouse (the program takes no
typed coordinates); sizes marked "typed" went into its dialogs. Lengths are inches, y up, origin
near the middle. Numbers below are as the reader gets them, and agree with the DXF.

Each plan holds its own path, `C:\3DHOME\NAME.PLn`. A few header bytes differ between plans for
no visible reason.

Some plans look the same on screen and differ only in the file: W / WRAIL / WREV / MDIM;
WBREAK / WDEL / WNOLOC; WINH48 / WINF96; FLOORS.PL2 / ROOMCEIL; WBEAM / WROOMDEF.

| file | contents | pair of: what differs | DXF | picture | reopened |
|---|---|---|---|---|---|
| `EMPTY.PL1` | new plan, nothing drawn | - | `EMPTY.DXF` | `pictures/EMPTY.PL1.png` | yes |
| `W.PL1` | W: one 4" Std Wall, 120", from (-60,0) to (60,0), drawn left to right | base of the wall pairs | `W.DXF` | `pictures/W.PL1.png` | yes |
| `W121.PL1` | one wall 121" (drag 3 px longer) | W: length | `W121.DXF` | `pictures/W121.PL1.png` | yes |
| `W240.PL1` | one long wall (drag twice as long) | W: length | `W240.DXF` | `pictures/W240.PL1.png` | yes |
| `WUP.PL1` | the W wall 10" higher (y=10) | W: position | `WUP.DXF` | `pictures/WUP.PL1.png` | yes |
| `WREV.PL1` | W drawn right to left, from (60,0), direction -x | W: order | `WREV.DXF` | `pictures/WREV.PL1.png` | yes |
| `WVERT.PL1` | one vertical wall 120" drawn downward from (0,60) | W: direction | `WVERT.DXF` | `pictures/WVERT.PL1.png` | yes |
| `WDIAG.PL1` | one wall at 45 degrees | W: angle | `WDIAG.DXF` | `pictures/WDIAG.PL1.png` | yes |
| `WANGLE.PL1` | one wall at 30 degrees, 141" | W: angle | `WANGLE.DXF` | `pictures/WANGLE.PL1.png` | yes |
| `WLONG.PL1` | one wall 1331" drawn zoomed out, starting (-646,-41) | large numbers | `WLONG.DXF` | `pictures/WLONG.PL1.png` | yes |
| `WL.PL1` | two walls meeting in a corner: 122" across, 61" down | W: second wall | `WL.DXF` | `pictures/WL.PL1.png` | yes |
| `W2W.PL1` | two parallel walls | W: second wall | `W2W.DXF` | `pictures/W2W.PL1.png` | yes |
| `W2.PL1` | 2" thick | W: thickness | `W2.DXF` | `pictures/W2.PL1.png` | yes |
| `W6.PL1` | 6" thick | W: thickness | `W6.DXF` | `pictures/W6.PL1.png` | yes |
| `W8.PL1` | 8" thick | W: thickness | `W8.DXF` | `pictures/W8.PL1.png` | yes |
| `WT10.PL1` | 10" thick, set in Wall Specification | W: thickness | `WT10.DXF` | `pictures/WT10.PL1.png` | yes |
| `W12.PL1` | 12" thick | W: thickness | `W12.DXF` | `pictures/W12.PL1.png` | yes |
| `WRAIL.PL1` | Railings wall (looks like W in the plan) | W: kind, flags 0x44 | `WRAIL.DXF` | `pictures/WRAIL.PL1.png` | yes |
| `WBEAM.PL1` | Beams wall (dotted) | W: kind, flags 0x0E | `WBEAM.DXF` | `pictures/WBEAM.PL1.png` | yes |
| `WROOMDEF.PL1` | Room Definition wall (dotted) | W: kind, flags 0x05 | `WROOMDEF.DXF` | `pictures/WROOMDEF.PL1.png` | yes |
| `WINVIS.PL1` | Invisible ticked | W: flag 0x01 | `WINVIS.DXF` | `pictures/WINVIS.PL1.png` | yes |
| `WNOLOC.PL1` | No Locate ticked (looks like W) | W: flag 0x04 | `WNOLOC.DXF` | `pictures/WNOLOC.PL1.png` | yes |
| `WCOLOR.PL1` | Std Walls colour set to yellow in Set Plan Colors | W: byte 0x1B9 | `WCOLOR.DXF` | `pictures/WCOLOR.PL1.png` | yes |
| `WBREAK.PL1` | W cut in two with Break Wall (no seam shows) | W: two wall records | `WBREAK.DXF` | `pictures/WBREAK.PL1.png` | yes |
| `WDEL.PL1` | two walls drawn, the lower one deleted (looks like W) | W2W: deletion; one wall record left | `WDEL.DXF` | `pictures/WDEL.PL1.png` | yes |
| `MDIM.PL1` | one wall; then a drag with the Dimension tool from empty space, which only measures: nothing stored (looks like W) | W | `MDIM.DXF` | `pictures/MDIM.PL1.png` | yes |
| `WALLDIM.PL1` | two parallel walls 40" apart (centres) and one dimension between them, shown as 3'4" | W2W: dimension | `WALLDIM.DXF` | `pictures/WALLDIM.PL1.png` | yes |
| `D.PL1` | W with a doorway, centre 60" along, 30 x 80 | W: door | `D.DXF` | `pictures/D.PL1.png` | yes |
| `DMOVE.PL1` | doorway 70" along | D: position | `DMOVE.DXF` | `pictures/DMOVE.PL1.png` | yes |
| `DW48.PL1` | doorway 48" wide, typed | D: width | `DW48.DXF` | `pictures/DW48.PL1.png` | yes |
| `DH96.PL1` | doorway 96" high, typed (same plan view as D) | D: height | `DH96.DXF` | `pictures/DH96.PL1.png` | yes |
| `DHD.PL1` | hinged door opening down | D: kind | `DHD.DXF` | `pictures/DHD.PL1.png` | yes |
| `DHU.PL1` | hinged door opening up | DHD: swing | `DHU.DXF` | `pictures/DHU.PL1.png` | yes |
| `DSLIDE.PL1` | sliding door 60 x 80 | D: kind | `DSLIDE.DXF` | `pictures/DSLIDE.PL1.png` | yes |
| `DPOCKET.PL1` | pocket door | D: kind | `DPOCKET.DXF` | `pictures/DPOCKET.PL1.png` | yes |
| `DBIFOLD.PL1` | bifold door | D: kind | `DBIFOLD.DXF` | `pictures/DBIFOLD.PL1.png` | yes |
| `DGARAGE.PL1` | room of four 4" walls, centre lines x -120..120, y -60..60 (drawn top, right, bottom, left); garage door 96" in the bottom wall | ROOM240: door | `DGARAGE.DXF` | `pictures/DGARAGE.PL1.png` | yes |
| `WIN.PL1` | W with a Std Window 36 x 36, floor to top 80, centre 60" along | W: window | `WIN.DXF` | `pictures/WIN.PL1.png` | yes |
| `WINMOVE.PL1` | window 70" along | WIN: position | `WINMOVE.DXF` | `pictures/WINMOVE.PL1.png` | yes |
| `WINW48.PL1` | width typed 48 (centre 61") | WIN: width | `WINW48.DXF` | `pictures/WINW48.PL1.png` | yes |
| `WINH48.PL1` | height typed 48: bottom at 32 (same plan view as WIN) | WIN: height | `WINH48.DXF` | `pictures/WINH48.PL1.png` | yes |
| `WINF96.PL1` | floor to top typed 96: bottom at 60 (same plan view as WIN) | WIN: floor to top | `WINF96.DXF` | `pictures/WINF96.PL1.png` | yes |
| `WINBAY.PL1` | room of four 4" walls (top wall from (-121,61) to (123,61), 244 x 122); bay window in the top wall | ROOM240: window | `WINBAY.DXF` | `pictures/WINBAY.PL1.png` | yes |
| `WINBOX.PL1` | room of four 4" walls (top wall from (-121,61) to (123,61), 244 x 122); box window | WINBAY: kind | `WINBOX.DXF` | `pictures/WINBOX.PL1.png` | yes |
| `WINBOW5.PL1` | room of four 4" walls (top wall from (-121,61) to (123,61), 244 x 122); bow of 5 sections | WINBAY: kind | `WINBOW5.DXF` | `pictures/WINBOW5.PL1.png` | yes |
| `WINBOW7.PL1` | room of four 4" walls (top wall from (-121,61) to (123,61), 244 x 122); bow of 7 | WINBOW5: sections | `WINBOW7.DXF` | `pictures/WINBOW7.PL1.png` | yes |
| `WINBOW9.PL1` | room of four 4" walls (top wall from (-121,61) to (123,61), 244 x 122); bow of 9 | WINBOW5: sections | `WINBOW9.DXF` | `pictures/WINBOW9.PL1.png` | yes |
| `WINBOW11.PL1` | room of four 4" walls (top wall from (-121,61) to (123,61), 244 x 122); bow of 11 | WINBOW5: sections | `WINBOW11.DXF` | `pictures/WINBOW11.PL1.png` | yes |
| `CBASE.PL1` | wall and Base Cab under it: 24 x 24, z 0-36, back middle (0.04,-2) | W: cabinet | `CBASE.DXF` | `pictures/CBASE.PL1.png` | yes |
| `CBASE2.PL1` | the same, back middle (10.05,-2) | CBASE: position | `CBASE2.DXF` | `pictures/CBASE2.PL1.png` | yes |
| `CFULL.PL1` | Full Height cabinet 24 x 24, z 0-84 | CBASE: kind | `CFULL.DXF` | `pictures/CFULL.PL1.png` | yes |
| `CWALL.PL1` | Wall Cab 24 x 12, z 54-84 | CBASE: kind | `CWALL.DXF` | `pictures/CWALL.PL1.png` | yes |
| `CSHELF.PL1` | Shelf / Rod 24 x 12 at z 70 | CBASE: kind | `CSHELF.DXF` | `pictures/CSHELF.PL1.png` | yes |
| `TOILET.PL1` | Standard Toilet (FIXTLIB); record (0.97,-8.01), 31 wide x 28 deep, DXF insert (0.97,-7.99) | - | `TOILET.DXF` | `pictures/TOILET.PL1.png` | yes |
| `TOILMOVE.PL1` | toilet at x 11.14 | TOILET: position | `TOILMOVE.DXF` | `pictures/TOILMOVE.PL1.png` | yes |
| `TOILREV.PL1` | toilet at x 11.14, then Options > Reverse Plan: x -11.14 | TOILMOVE: mirrored | `TOILREV.DXF` | `pictures/TOILREV.PL1.png` | yes |
| `SOFA.PL1` | 54" loveseat love3654 (FURNLIB, stored 55 x 37), facing -y, record (0.97,-3.51) | - | `SOFA.DXF` | `pictures/SOFA.PL1.png` | yes |
| `SOFAROT.PL1` | loveseat turned a quarter with the triangle handle: facing -x, record (19.47,-22.01), DXF angle -90 | SOFA: rotation | `SOFAROT.DXF` | `pictures/SOFAROT.PL1.png` | yes |
| `STAIRS.PL1` | straight stairs from (0.5,-77) going up the screen, 77" run | - | `STAIRS.DXF` | `pictures/STAIRS.PL1.png` | yes |
| `STAIRS2.PL1` | stairs with 102" run | STAIRS: length | `STAIRS2.DXF` | `pictures/STAIRS2.PL1.png` | yes |
| `FIREPL.PL1` | fireplace 48 x 48 in the W wall, centre 60" along | W: fireplace | `FIREPL.DXF` | `pictures/FIREPL.PL1.png` | yes |
| `E110.PL1` | 110V outlet on W, height 12, 60.04" along | W: outlet | `E110.DXF` | `pictures/E110.PL1.png` | yes |
| `E220.PL1` | 220V outlet, 60.97" along | E110: kind (and 0.9" position) | `E220.DXF` | `pictures/E220.PL1.png` | yes |
| `ESWITCH.PL1` | switch, height 48, 60.04" along | E110: kind | `ESWITCH.DXF` | `pictures/ESWITCH.PL1.png` | yes |
| `ELIGHT.PL1` | ceiling light at (0.04,-40.38), height 96; no wall | - | `ELIGHT.DXF` | `pictures/ELIGHT.PL1.png` | yes |
| `ECONN.PL1` | wall, switch 18.46" along, light at (0.97,-40.5) and the Connect curve between them | ESWITCH + ELIGHT: connection | `ECONN.DXF` | `pictures/ECONN.PL1.png` | yes |
| `MANY.PL1` | 100 ceiling lights in a chequered grid, x -134..129 step 13.9, y -96..70 step 18.5 | many objects | `MANY.DXF` | `pictures/MANY.PL1.png` | yes |
| `TEXTA.PL1` | text "A", height 4, at (0.04,-40.38) | - | `TEXTA.DXF` | `pictures/TEXTA.PL1.png` | yes |
| `TEXTB.PL1` | text "B" at the same place | TEXTA: one letter | `TEXTB.DXF` | `pictures/TEXTB.PL1.png` | yes |
| `TEXTAB.PL1` | text "ROOM 123", height 4, at (0.97,-40.50) | - | `TEXTAB.DXF` | `pictures/TEXTAB.PL1.png` | yes |
| `TEXTH8.PL1` | height typed 8 | TEXTAB: height | `TEXTH8.DXF` | `pictures/TEXTH8.PL1.png` | yes |
| `TEXTARR.PL1` | Include Arrow ticked | TEXTAB: arrow | `TEXTARR.DXF` | `pictures/TEXTARR.PL1.png` | yes |
| `TEXT2L.PL1` | two lines "FIRST" / "SECOND" | TEXTAB: lines | `TEXT2L.DXF` | `pictures/TEXT2L.PL1.png` | yes |
| `TEXTACC.PL1` | "AB  ßñ°½CD" (two spaces), the accents pasted from Character Map; the plan view shows only "AB ßñ°½" | TEXTAB: accents | `TEXTACC.DXF` | `pictures/TEXTACC.PL1.png` | yes |
| `TEXTLONG.PL1` | "The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs. 0123456789 !?&%()+-=/", wrapped on screen, at (-120.10,-40.50) | long text | `TEXTLONG.DXF` | `pictures/TEXTLONG.PL1.png` | yes |
| `XDIM.PL1` | room of four 4" walls (top wall from (-121,61) to (123,61), 244 x 122); exterior dimensions, shown as 20'8" and 10'6" (records hold 244 and 122) | ROOM240: dimensions | `XDIM.DXF` | `pictures/XDIM.PL1.png` | yes |
| `ROOM240.PL1` | room of four 4" walls, centre lines x -120..120, y -60..60 (drawn top, right, bottom, left) | base of the room pairs | `ROOM240.DXF` | `pictures/ROOM240.PL1.png` | yes |
| `ROOMNAME.PL1` | room of four 4" walls, centre lines x -120..120, y -60..60 (drawn top, right, bottom, left); Room Name set to Family (label at the middle) | ROOM240: room name | `ROOMNAME.DXF` | `pictures/ROOMNAME.PL1.png` | yes |
| `ROOMCEIL.PL1` | room of four 4" walls (top wall from (-121,61) to (123,61), 244 x 122); Ceiling Height typed 120, kept by the program as 103 1/2 | ROOM240: ceiling | `ROOMCEIL.DXF` | `pictures/ROOMCEIL.PL1.png` | yes |
| `FLOORS.PL1` | room of four 4" walls (top wall from (-121,61) to (123,61), 244 x 122); hinged door at the bottom, window at the top | 1st floor of the set | `FLOORS.DXF` | `pictures/FLOORS.PL1.png` | yes |
| `FLOORS.PL2` | 2nd floor derived from it: four walls only | FLOORS.PL1: floor | `FLOORS2.DXF` | `pictures/FLOORS.PL2.png` | yes |
| `FLOORS.PL0` | derived foundation: 8" walls, 24" high, 18" footings; one round pier (left wall, 58" along) and one square pad (bottom wall, 120" along) | FLOORS.PL1: floor | `FLOORS0.DXF` | `pictures/FLOORS.PL0.png` | yes |
| `ALL.PL1` | room with door, window, base cabinet, toilet, loveseat, stairs, fireplace, outlet, switch, light, text "TEST ROOM", exterior dimensions | a bit of everything | `ALL.DXF` | `pictures/ALL.PL1.png` | yes |

Other exports: `FLOORALL.DXF` (DXF All of the three FLOORS plans in memory), `ALL.MT1` (materials
list of ALL, saved) and `ALL.TXT` (its text export). WMF and print-to-file examples are one folder up
(`DIMS1.WMF`, `DIMS1.PS`) and were not repeated. The program imports none of its exports.

`scripts/`: how they were made. `jobs.txt` lines are `NAME|driver commands` run by `mk.py` through
`g.py` (guest screen pixels, 800 x 600); `reopen.py` is the reopen-and-export pass. FLOORS and the
materials list were driven by hand.

## Not here
- 3D views, camera and elevation (pictures on screen; no file of their own).
- 3rd and 4th floor (.PL3, .PL4), Room Definition splitting a room, hatched wall, L and winder
  stairs, resized or nested library symbols, a second library, Place Outlets, custom railing.
- Copy, cut, paste, Move Area; Dimensions Setup and Plan Setup changes.
- Layers, line styles, fills and groups: the program has none.
