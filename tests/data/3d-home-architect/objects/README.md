# Test drawings, 3D Home Architect 1.1 (Broderbund 1993; Advanced Relational Technology)

Made by us in the program. Lengths in the plan are inches. `images/` shows each `.PL?` opened again after
restarting the emulator. Each plan contains its own guest path `C:\3DHOME\NAME.PLn`.

## Pairs (one difference)
- `WALL4IN.PL1` / `WALL6IN.PL1`: one horizontal wall, 139" long, 4" / 6" thick.
- `WALL6IN.PL1` / `WALL6TXT.PL1`: the same plus the text `ROOM A` (height 4) below the wall.

## A chain: each adds one thing to the one before
| file | adds |
|---|---|
| ROOM4.PL1 | four 4" walls, drawn top, right, bottom, left; lengths 185" x 115" |
| ROOM4D.PL1 | doorway (36" x 80") in the bottom wall; the room label LIVING AREA appears in the file |
| ROOM4DW.PL1 | standard window (36" x 36") in the top wall |
| ROOM4DWC.PL1 | base cabinet 24 x 24 x 36 on the left wall |
| FIXTURE.PL1 | Standard Toilet (FIXTLIB) top right |
| FURN.PL1 | 54" Loveseat (FURNLIB) in the middle |
| STAIRS.PL1 | straight stairs, bottom left, "UP" to the right |
| ELEC.PL1 | 110V outlet and switch on the bottom wall, ceiling light, switch-to-light connection |
| TEXT.PL1 | text `LIVING ROOM`, height 4, top left |
| DIMS.PL1 | automatic exterior dimensions |

## Door types, window types, fireplace
- `DOORS.PL1`: room of four 4" walls (277" x 130"). Top wall, left to right: sliding door (5'0" x 6'8"), pocket
  (2'6"), bifold (3'0"), doorway (3'0"). Bottom wall: garage door (8'0"), then a hinged door opening into the
  room. Right wall: a second hinged door.
- `WINDOWS.PL1`: the same size room. Top wall, left to right: bay, box, 5-section bow. Bottom wall: 7-section
  and 9-section bow. Left wall: 11-section bow. Right wall: standard window. All at default sizes.
- `FIREPL.PL1`: STAIRS.PL1 plus a masonry fireplace (48" x 48", default settings) in the right wall.

## Floors and materials
- `DIMS.PL0`: foundation derived from the 1st floor: 8" walls, 24" high, 18" footings.
- `DIMS.PL2`: 2nd floor derived from the 1st: four walls only.
- `DIMS.MT1`: materials list of DIMS.PL1 with one price, $12.50 on SF1 (plywood subfloor, 5).

## Exports (of DIMS)
- `DIMS1.DXF` 1st floor; `FOUNDALL.DXF` all three floors (layers FL0-, FL1-, FL2-).
- `DIMS1.WMF`: box dragged round the whole 1st floor, width 6". `images/DIMS1.WMF.png` is rendered on the host.
- `DIMS1.PS`: 1st floor printed to file at 1/4" = 1 foot (PostScript driver). `images/DIMS1.PS.png` likewise.
- `MATS2.TXT`: materials list export, tab-separated.

The program imports none of these, so the exports were not opened again in it.
