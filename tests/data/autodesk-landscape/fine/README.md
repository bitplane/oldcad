# Test drawings, one of each: Autodesk Home Series Landscape R2 (DOS, 1993; Generic CADD 6.1.1 inside)

Made by us in the program on 1 January 2027, with points typed in inches. Each NAME is

- `NAME.GCD`: the program's own file (FILE > Save),
- `NAME.DXF`: FILE > DXF Save (AutoCAD R11/R12, AC1009 ASCII),
- `NAME.DWG`: FILE > ACAD Save (AutoCAD R11/R12 binary, AC1009). The DWGs were not opened in another program.

`pictures/NAME.png`: the GCD loaded into a freshly started program, view all, refresh. DXF and DWG were not loaded back
(the program's help says they do not load back properly). Loading fits the drawing to the screen, so pairs that differ
only in size (SP-360 / SP-360R, TR-DEC1 / TR-DEC1L, SH-DEC1 / SH-DEC6) look much alike in their pictures.

The first 19 drawings are one folder up (`../`, see its README); they now have a DWG each too, saved after loading
the GCD again.

Coordinates (x,y) are inches from the drawing origin. The program's screen shows feet and inches.
'Fill added' pairs: SF-BASE is four lines, a rectangle (120,120)-(240,216); the fill has the same corners.

## Surfaces (SF) and sidings (SD)

| File | Contents | Pair of, and what differs |
|---|---|---|
| SF-BRICK | SF-BASE + SURFACES Bricks over it, aligned to the bottom line | SF-BASE: fill added |
| SF-BRKV | SF-BASE + SURFACES Bricks aligned to the RIGHT (upright) line | SF-BRICK: direction of the bricks |
| SF-DK2X4 | SF-BASE + SURFACES 2 X 4 Deck over it, aligned to the bottom line | SF-BASE: fill added |
| SF-DK2X6 | SF-BASE + SURFACES 2 X 6 Deck over it, aligned to the bottom line | SF-BASE: fill added |
| SD-WOOD1 | SF-BASE + SIDING Wood 1 over it, aligned to the bottom line | SF-BASE: fill added |
| SD-WOOD2 | SF-BASE + SIDING Wood 2 over it, aligned to the bottom line | SF-BASE: fill added |
| SD-BRICK | SF-BASE + SIDING Brick over it, aligned to the bottom line | SF-BASE: fill added |
| SD-CINDR | SF-BASE + SIDING Cinder Blk over it, aligned to the bottom line | SF-BASE: fill added |
| SD-ROCK1 | SF-BASE + SIDING Rock 1 over it | SF-BASE: fill added |
| SD-ROCK2 | SF-BASE + SIDING Rock 2 over it | SF-BASE: fill added |
| SD-SHAKE | SF-BASE + SIDING ROOFS Wood Shake over it, aligned to the bottom line | SF-BASE: fill added |
| SD-COMPO | SF-BASE + SIDING ROOFS Composite over it, aligned to the bottom line | SF-BASE: fill added |
| SD-GABLE | three lines as a gable (120,120)(240,120)(180,180) + ROOFS Wood Shake inside, aligned to the bottom | SD-SHAKE: triangle for rectangle |
| SF-BASE | rectangle only, (120,120)-(240,216) |  |
| SF-EARTH | SF-BASE + SURFACES Earth over it | SF-BASE: fill added |
| SF-GRASS | SF-BASE + SURFACES Grass over it | SF-BASE: fill added |
| SF-CONCR | SF-BASE + SURFACES Concrete over it | SF-BASE: fill added |
| SF-GRSL | SURFACES Grass only, L-shaped boundary of 6 corners (no lines under it) | SF-GRASS: boundary shape, no lines |

## Doors, windows and style changes (WL, ST)

| File | Contents | Pair of, and what differs |
|---|---|---|
| WL-BASE | one wall line (120,240)-(480,240) |  |
| WL-DOOR | WL-BASE + plan 36" swing door D36, wall picked at (420,240), location (240,240) | WL-BASE: door |
| WL-WIN | WL-BASE + plan 48" window W48, wall picked at (420,240), location (240,240) | WL-BASE: window |
| WL-SLID | WL-BASE + plan 72" sliding door S72, wall picked at (420,240), location (240,240) | WL-BASE: sliding door |
| WL-GAR | WL-BASE + plan 16 ft garage door G16, wall picked at (420,240), location (240,240) | WL-BASE: garage door |
| ST-DOOR | floor line (120,120)-(480,120) + elevation 36" door DW36E, location (240,120) |  |
| ST-DGLAS | ST-DOOR + CHNG STYLE Door > Glass | ST-DOOR: style |
| ST-DLITE | ST-DOOR + CHNG STYLE Door > Lite | ST-DOOR: style |
| ST-GAR | floor line + elevation 16 ft garage door GP16E |  |
| ST-GARCR | ST-GAR + CHNG STYLE Garage > Cross | ST-GAR: style |

## Plants (TR plan, EL elevation, SH shrubs)

| File | Contents | Pair of, and what differs |
|---|---|---|
| TR-DEC1 | DEC1 (Style A), 5 ft at (360,240) |  |
| TR-DEC2 | DEC2, 20 ft at (360,240) | TR-DEC1L: style |
| TR-DEC3 | DEC3, 20 ft at (360,240) | TR-DEC2: style |
| TR-DEC4 | DEC4, 20 ft at (360,240) | TR-DEC2: style |
| TR-EVG1 | EVG1, 20 ft at (360,240) |  |
| TR-EVG2 | EVG2, 20 ft at (360,240) | TR-EVG1: style |
| TR-PALM | PALM, 20 ft at (360,240) |  |
| EL-DEC1 | DEC1E elevation, 20 ft at (360,240) |  |
| EL-EVG1 | EVG1E elevation, 20 ft at (360,240) |  |
| EL-PALM | PALME elevation, 20 ft at (360,240) |  |
| TR-HEDGE | DHEDGE section at (360,240) |  |
| TR-GCOV | GCOVER section at (360,240) |  |
| TR-EHEDG | EHEDGE section at (360,240) |  |
| SH-DEC1 | DSHRUB1, 1 ft at (360,240) |  |
| SH-DEC6 | DSHRUB1 picked 6 ft at (360,240) | SH-DEC1: size |
| SH-EVG6 | ESHRUB1, 6 ft at (360,240) |  |
| SH-EVGE | ESHRUBE1 elevation, 6 ft at (360,240) |  |
| TR-DEC1L | DEC1 picked 20 ft on the size menu at (360,240) | TR-DEC1: size |

## Sprinklers, garden and yard symbols (SP, MS, YD, GM, SHD)

| File | Contents | Pair of, and what differs |
|---|---|---|
| SP-360 | SP360, radius 10 ft at (360,240) |  |
| SP-360R | SP360, radius 30 ft at (360,240) | SP-360: radius |
| SP-180 | SP180, radius 10 ft at (360,240) | SP-360: which sprinkler |
| SP-SQR | SQUARE sprinkler at (360,240) |  |
| SP-SIDE | SIDESTRP sprinkler at (360,240) |  |
| MS-FENCE | FENCE, 9 ft at (360,240) |  |
| MS-RRTIE | RRTIE, 8 ft at (360,240) |  |
| MS-BWALL | BWALL1 brick row at (360,240) |  |
| MS-FLAG | FSTONE flagstone at (360,240) |  |
| MS-NORTH | NORTH arrow at (360,240) |  |
| YD-SPA | SPA at (360,240) |  |
| YD-GAZEB | GAZEBO at (360,240) |  |
| YD-CAR | CAR at (360,240) |  |
| YD-KPOOL | KPOOL kidney pool at (360,240) |  |
| GM-TENN | TENNIS1 court at (360,240) |  |
| SHD-PLAN | SHEDFP flat roof shed, plan at (360,240) |  |
| SHD-GFR | SHEDGF gable shed, front elevation at (360,240) |  |
| YD-CARFL | YD-CAR with HELP ALIGN Flip 180 pressed before placing | YD-CAR: turned 180 |
| YD-CARSW | YD-CAR with HELP ALIGN <Swap> pressed before placing; X scale -1 in the file. The car is symmetrical, so the picture looks like YD-CAR | YD-CAR: mirrored |
| YD-CAR45 | YD-CAR with HELP ALIGN 45 per Click pressed once before placing | YD-CAR: turned |

## Changes, and whole drawings

| File | Contents | Pair of, and what differs |
|---|---|---|
| CH-MOVE | YD-CAR, then Area Move 120 in to the right (angle draw on): car at (480,240) | YD-CAR: moved |
| CH-COPY | YD-CAR, then Area Copy once by (240,0) | YD-CAR: copied |
| CH-ERASE | YD-CAR, then Area Erase over the car. The GCD and DWG are byte for byte the same as EMPTY: nothing of the car stays | EMPTY: none |
| CH-ROT30 | YD-CAR, then Area Rot 30 degrees about (240,120): the car goes to (283.923,283.923), turned 30 | YD-CAR: rotated after placing |
| EMPTY | saved with nothing drawn |  |
| MANY300 | three rows of 100: DSHRUB1, ESHRUB1, RSTONE, each placed once and Area Copied 99 times at 6 in steps |  |
| GARDEN | plot 56x40 ft, house 30x20 ft, trees, shrub, sprinkler, door, window, grass, concrete path, car, north arrow (12 symbol placements, 2 surfaces) |  |

## Reopened
All 73 were loaded again from the GCD after a restart.

## Not here
- Drawing basics (lines, circles, arcs, dashed and contour lines, text, dimensions) are in the first set, and Generic
  CADD's own sets cover the file format underneath. The menus have no colour, layer or line type commands.
- The other symbols on the menus: all 120 are in the first set's SYM01-SYM08, several to a file.
- CHNG STYLE: Wood, Plain, pAnel doors, the other garage styles, and the window styles except the one in STYLE02.
- Shop List is in SHOP02 of the first set; its .WK1 and .CSV outputs are not here. No 3D Plan files and no printed
  output.
- Mark Crnrs, Align Home and X Marker (they only place or turn things).
