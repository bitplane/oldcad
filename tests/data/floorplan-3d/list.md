# FloorPlan 3D test plans

We drew all of these for this purpose, in FloorPlan 3D 7.0.289, the trial. There are no names in them. The only paths are the program's own folders, `C:\fw\in.dxf` in 18, `C:\fw\box.3ds` in `52-plain-box` and `C:\fw\sheet.3ds` in `92-bathroom-checked`.

Most are pairs: one plan, and the same plan with one thing changed.

Plans with shapes from the program's library, such as entry doors, furniture and lamps, aren't here, since those belong to the maker. These have only sizes, our own shapes in `52-plain-box` and `92-bathroom-checked`, and the names of the program's types and colours.

## Units and places

Millimetres, x to the right and y up, as in the file. "Clicked" points snap to a grid of 500. A door or window goes where the mouse is, so its real place is a little off, and it is given here as the file has it: the middle of the opening, in plan coordinates.

Unless it says otherwise, a wall is `8" Wall`, 203.2 thick, from 0 to 2438.4 high, with the line in the middle. The two storeys of a new plan are there in every file, "Ground floor" at 0 and "Second floor" at 2743.2.

## Walls, room and storeys

| File | What it is |
|---|---|
| `01-empty` | nothing |
| `02-wall` | one wall from 1000,500 to 5000,500 |
| `03-wall-longer` | 02, to 5500,500 |
| `04-wall-6in`, `05-wall-4in` | 02 as `6" Wall` 152.4 thick, and `4" Wall` 101.6 thick |
| `06-wall-higher` | 02, 3000 high |
| `07-wall-raised` | 02 with its base level at 250. The top goes up with it |
| `08-wall-backwards` | 02 drawn from 5000,500 to 1000,500 |
| `09-wall-moved` | 02, from 1500,500 to 5500,500 |
| `10-room` | four walls, corners -2000,-1000 to 3000,2000. Room(0), 4796.8 x 2796.8 inside |
| `11-room-named` | 10, with the room named Den |
| `12-wall-upstairs` | 02 on the second floor |
| `13-text` | 02 and the text "Front door" at about 1000,1500, Arial, 350 high |
| `14-dimensions-shown` | 10, with Display Dimensions on. The outside sizes are 5203 and 3203 |
| `15-second-floor-at-3000` | 02, with the second floor's level at 3000 |
| `16-loft-added` | 15, and a third storey "Loft" at 5500 |
| `17-wall-not-packed` | 02 saved with Write compression off |
| `19-wall-2500` | 02, and then the ground floor's Wall Height set to 2500. The wall that was there keeps its 2438.4 |
| `19-head-2100` | the same with Head Height 2100 |
| `19-ceiling-2600` | the same with Ceiling Height 2600 |
| `19-wall-2500-room` | Wall Height 2500 first, then four walls from 1000,500 to 6000,3500. Their tops are at 2500 |
| `19-ceiling-2600-room` | the same with Ceiling Height 2600. The walls are 2438.4 high |
| `18-dxf-traced` | an empty plan with `18-dxf-source.dxf` read in, in millimetres. It has two lines on the layer WALLS and a circle of radius 600 on ROUND |

## Doors and windows, in the wall of 02

The door types are our own, made with Add New: a flat leaf, 2050 high, in a frame 38.0 x 101.6. The maker's entry door, which the program otherwise puts into every plan with a door, was deleted from our copy of the list first. So these plans hold no shape of the maker's.

"Along" is the number in the file, the distance from the wall's start to the outer edge of the frame. The middle of the door is 38.0 and half the door's width further.

| File | Type | Along | Middle at x | |
|---|---|---|---|---|
| `21-door-double` | Plain double door 1500 | 705.8 | 2493.8 | |
| `22-door-right` | Plain door 900 right | 1005.8 | 2493.8 | the pairs below start from this one |
| `23-door-left` | Plain door 900 left | 1005.8 | 2493.8 | hinged on the other side |
| `24-door-moved` | as 22 | 2028.2 | 3516.2 | |
| `25-door-wider` | Plain door 1000 right | 955.8 | 2493.8 | |
| `26-door-open60` | as 22 | 1005.8 | 2493.8 | open by 60 percent, not 15 |
| `27-door-turned` | as 22 | 1981.8 | 2493.8 | dragged across the wall, so it opens to the other side. Angle 180, and it runs back from its edge |
| `30-window` | 30x48 Awning-2p window, 762 wide | | 2493.8 | sill at 812.8 |
| `31-window-sill900` | as 30 | | 2493.8 | sill at 900 |

## Roofs, all on the room of 10

| File | What it is |
|---|---|
| `40-roof-hip-6-12` | "Asphalt shingles, 6/12": four hips, 6 in 12, overhang 406.4, thickness 152.4 |
| `41-roof-hip-8-12` | the same with 8 in 12 |
| `42-roof-overhang-600` | 40, with an overhang of 600 on the south edge |
| `43-roof-edge-12-12` | 40, with 12 in 12 on the south edge |
| `44-roof-gable-end` | 40, with a gable at the west end |
| `47-roof-saved-view` | 40, with a saved 3D view "Front corner", from the front left |
| `48-roof-two-slopes` | 40, with two slopes on the south edge: 6 in 12 up to a height of 400, then 12 in 12 |

## One object each, no wall unless it says so

| File | What it is |
|---|---|
| `50-stairs-straight` | "Open riser - 3'w" from 1000,500 to the east, 914.4 wide, run 5880, rise 3962.4 |
| `55-stairs-short` | the same, run 1434, rise 1066.8 |
| `63-stairs-L` | the same, 1000,500 to 3000,500 to 3000,2500, two flights |
| `62-stairs-round` | "Circular without pole-4'w" at 1000,500 |
| `51-column` | "Concrete, 12x12" at 1000,500 |
| `51-flat-column` | our type "Turning circle 1525", a round column 1525 across and 5 high, blue, at 2500,-500 |
| `52-plain-box` | our type "Plain box 600x400x450", a box of 8 points that we wrote as a `.3ds` file (`52-plain-box.3ds`) and imported as furniture. Its middle is at 1000,500 |
| `56-slab-250` | 56 with our type "Slab 250", 250 thick and not 304.8 |
| `56-slab`, `57-balcony`, `58-deck` | outline 1000,500, 4000,500, 4000,-1500, 1000,-1500. Their edges are stored as walls 2438.4 high, and only the kind of their type tells them from real walls |
| `56-slab-upstairs` | the slab of 56 on the second floor. It lies on the floor's level, 2743.2, and its top is at 3048 |
| `59-fence` | "Private fence" from 1000,500 to 4000,500 |
| `60-driveway`, `61-balustrade` | the same line |
| `60-driveway-bent` | a driveway 1000 wide through 0,0, 4000,0 and 6000,3000. The plan shows its outline in orange. Zoom Extents doesn't count driveways, so it goes to an empty place when there's nothing else |
| `64-cabinet-run` | the wall of 02 and base cabinets "4 drawers-24"w" from 2000,1000 to 3000,1000 |
| `65-lot` | a square lot of 15,240, corner at 1000,500 |
| `92-bathroom-checked` | the room of 3500 x 2350 with its closet, a door, a turning circle and a floor sheet. See below |

## A bathroom, checked with two shapes

`92-bathroom-checked` has the walls of the film's new bathroom, but none of the fixtures, because those are the maker's shapes. The grid was 100 here, not 500.

- **Walls:** 4" Wall, 101.6 thick and 2438.4 high. The four outer walls run along the middle lines 0,0, 3601.2,0, 3601.2,2451.2 and 0,2451.2. Their outer corners are -50.8,-50.8 and 3652,2502, and their inside corners 50.8,50.8 and 3550.4,2400.4.
- **The wall between:** its middle is at x 2700, its faces at 2649.2 and 2750.8. It makes two rooms, 2598.4 and 799.6 wide.
- **Door:** our type "Plain door 900 right", in the lower wall. Along is 1608.9, across -50.8, the angle 0, so the middle is at x 2096.9. It opens out of the room, to y below 0.
- **Turning circle:** our type "Turning circle 1525", the round column of `51-flat-column`, 1525 across and 5 high, blue. Its middle is at 1800,900.
- **Toilet floor:** our type "Toilet floor 1525 x 1420", a green sheet 5 thick that we wrote as `92-toilet-floor.3ds` and imported as furniture. Its middle is at 761.8,813.3, turned by 90 degrees, and it hangs 700 off the floor. So it covers x 51.8 to 1471.8 and y 50.8 to 1575.8.

The circle and the sheet overlap on the plan. The program lets them, because the sheet hangs higher.

## Lines from a DXF file

`93-dxf-colours` has the wall of 02 and `93-dxf-colours.dxf`, a file that we typed, read in with File > Import in millimetres. On its layer FRAME, whose colour is 3, there's a line in that colour, a red one (1), a blue one (5), and an arc of radius 500. NOTES, whose colour is 5, has the texts "Hello world", 200 high, and "Up", 300 high, red and turned by 90 degrees, a line of three points and a solid. The program moved it all to the middle of its plan.

## Written by oldcad

The plans in `written` came from oldcad, and the ones that end in `-saved` are what the program made of them when it opened them and saved them again.

| File | What it is |
|---|---|
| `lines-and-texts` | a frame of 4000 x 3000, black, with a red diagonal. On another layer a blue circle of radius 1000, "Straight words" and "Turned words" at 37 degrees. The layer "Hidden", with one line, is hidden. The filled triangle became lines |
| `solids` | "Big box", 2000 x 1500 x 1000, red, the edges of a blue one like it that hangs at 1000, and a green triangle that stands up |
| `wall-text-changed` | `13-text`, with "Back door" turned by 0.5 radians in place of its text, a red line, and a blue box of 900 x 600 x 700, "Crate" |
| `walls` | a house of 8000 x 6000 with two walls inside that cross, three doors, one of them double, a bare opening and two windows. Beside it are two walls that meet at a sharp corner, one of them 300 and the other 200 thick, three that meet like a Y, and a blue one that hangs at 1500 |
| `doors` | 36 doors in six walls at three angles, each drawn in both directions. Every wall has a door for each side with its hinge at each end, and a double one for each side |
| `door-kinds` | two walls drawn in opposite directions, with a sliding door, six folding ones, two garage doors, a hinged one that's open by 60 degrees, a plain one, a window and an opening |
