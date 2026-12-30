# Test drawings: 3D Landscape 1.0 (Books That Work, 1994)

Made in the program (Windows 3.1, 16 colours), saved as `.lnd`, the only format it saves; it has no export.
Each `NAME.png` is the drawing opened again after quitting the emulator and starting it anew (Top View, canvas only; `-3d.png` = 3D View, `-slope.png` = Slope View).
A small balloon-help box at the left edge of some pictures is screen furniture, not part of the drawing.
The plot is 100 x 80 ft unless said otherwise. No sample plans of the program were used.

## One drawing per tool page (every tool placed once, default settings)
- `empty`: nothing. Its NORTHVECTOR is the one left over from the compass in `tools` (New keeps it).
- `lot`: Road, Sidewalk, Driveway (boxes along the top), Property Line (dash-dot rectangle around them).
- `house`: House (8 ft) with Door, Window, Steps, Downspout attached; Garage with Garage Door.
- `trees`: the 8 tree shapes (Round, Pyramidal, Oval, Irregular, Weeping, Broad-spreading, Vase, Columnar).
- `shrubs`: the 8 shrub shapes.
- `plants`: Vine, Hedge, Ground Cover, Lawn.
- `project`: Retaining Wall, Patio, Walkway, Stairs, Fence, Gate, Wall, Raised Bed, Edging.
- `struct`: Shed, Trellis, Arbor, Gazebo, Deck, Pool, Planter, Bench.
- `utility`: Overhead Line, Buried Line, Meter, Drain, Light, Sprinkler (radius 15 ft, full circle).
- `other`: Fountain, Pond, Boulder, Furniture, BBQ, Plant Bed.
- `tools`: Note ("Test note one"), Arrow, Bubble, Compass (needle pointing down and right). The Tape Measure only shows a length, it leaves nothing.

- `mixed`: House, one round tree, Sprinkler, Overhead Line, Note ("Test note two").

## Pairs
| a | b | what differs |
|---|---|---|
| house | hous12 | house Height 8 to 12 ft (House Inspector); the attached items are also listed in another order, and MIN/MAX fields change from -1 to -0.999756. See `-3d.png` |
| house | tilt1 | Slope view, one click on the top Tilt arrow: ground from +0.79 ft (bottom) to -0.79 ft (top) |
| tilt1 | fill1 | Fill at +3' dragged over a patch near the bottom edge; only the terrain heights differ. The patch is hard to see in the pictures |
| shrub1 | abelia | default round shrub (PLANTINDEX 173) and Glossy Abelia (PLANTINDEX 0) chosen in the Plant Selector; position differs by about 2 ft, height 3 and 5 |
| abelia | abelia8 | Width 4 to 8 ft (Shrub Inspector) |
| empty | gridon | Show Grid on |
| gridon | size60 | plot length 80 to 60 ft; Show Labels was also on in size60 (nothing to label) |
| mixed | mixedex | the House marked Existing (Edit > Mark as New/Existing); besides EXISTING, some numbers differ in the 4th place |
| house | dig1 | Slope view, Dig at -3' over a patch below the house |
| dig2 | smooth2 | empty plot with a patch dug to -3'; smooth2 is the same after Smooth was dragged over it (deepest -2.37 ft) |

## Exact contents
Printed by `../notes/tools/lnd.py`: position is the top-left corner of the item's box in feet (x right, y up from the bottom left of the plot), size is x, y, z in feet. Indented items are attached to the item above.
```
abelia8.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Plant                pos 30.8 x 49.8 size 8 x 8 x 5 PLANTINDEX=0 AGE=0
abelia.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Plant                pos 30.8 x 49.8 size 4 x 4 x 5 PLANTINDEX=0 AGE=0
empty.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
fill1.lnd plot <<0, 0>, <100, 80>> grid 5 hidden terrain 357 heights -0.791016..3 ft
  0 House                pos 8.6 x 63.2 size 48.4 x 33.5 x 0 HEIGHT=8
      1 Window               pos 36.9 x 29.7 size 3 x 0.3 x 0
      2 Steps                pos 18.3 x 29.7 size 3 x 3 x 0
      3 Downspout            pos 57.0 x 59.8 size 0.5 x 0.5 x 0
      4 Door                 pos 20.1 x 29.7 size 3 x 0.5 x 0
  5 Garage               pos 71.9 x 59.5 size 22.3 x 22.3 x 0 HEIGHT=8
      6 Garage Door          pos 73.5 x 37.2 size 8 x 0.5 x 0
gridon.lnd plot <<0, 0>, <100, 80>> grid 5 shown flat
hous12.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 House                pos 8.6 x 63.2 size 48.4 x 33.5 x 0 HEIGHT=12
      1 Window               pos 36.9 x 29.7 size 3 x 0.3 x 0
      2 Steps                pos 18.3 x 29.7 size 3 x 3 x 0
      3 Downspout            pos 57.0 x 59.8 size 0.5 x 0.5 x 0
      4 Door                 pos 20.1 x 29.7 size 3 x 0.5 x 0
  5 Garage               pos 71.9 x 59.5 size 22.3 x 22.3 x 0 HEIGHT=8
      6 Garage Door          pos 73.5 x 37.2 size 8 x 0.5 x 0
house.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 House                pos 8.6 x 63.2 size 48.4 x 33.5 x 0 HEIGHT=8
      1 Door                 pos 20.1 x 29.7 size 3 x 0.5 x 0
      2 Window               pos 36.9 x 29.7 size 3 x 0.3 x 0
      3 Steps                pos 18.3 x 29.7 size 3 x 3 x 0
      4 Downspout            pos 57.0 x 59.8 size 0.5 x 0.5 x 0
  5 Garage               pos 71.9 x 59.5 size 22.3 x 22.3 x 0 HEIGHT=8
      6 Garage Door          pos 73.5 x 37.2 size 8 x 0.5 x 0
lot.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Sidewalk             pos 27.2 x 76.3 size 16.8 x 14.9 x 0 HEIGHT=0.010986
  1 Driveway             pos 51.0 x 76.3 size 16.8 x 14.9 x 0 HEIGHT=0.010986
  2 Road                 pos 3.4 x 76.3 size 16.8 x 14.9 x 0 HEIGHT=0.01001
  3 Property Line        pos 3.4 x 75.9 size 47.6 x 27.2 x 0
other.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Planting Bed         pos 27.2 x 50.2 size 16.8 x 14.9 x 0 HEIGHT=0.02002
  1 Pond                 pos 25.3 x 78.1 size 20.5 x 18.6 x 0 HEIGHT=0
  2 Boulder              pos 50.0 x 77.3 size 2 x 2 x 1
  3 FurnitureSet         pos 71.9 x 79.3 size 6 x 6 x 4
  4 BBQ                  pos 2.4 x 51.2 size 2 x 2 x 3
  5 Fountain             pos 1.9 x 77.8 size 3 x 3 x 4
plants.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Lawn                 pos 74.9 x 76.3 size 16.8 x 14.9 x 0 HEIGHT=0.011963
  1 Ground Cover         pos 51.0 x 76.3 size 16.8 x 14.9 x 0 HEIGHT=0.25 PLANTINDEX=164 AGE=0
  2 Vine                 pos 1.0 x 78.9 size 21.5 x 20.2 x 0 HEIGHT=10 PLANTINDEX=178 AGE=0
  3 Hedge                pos 25.9 x 77.7 size 19.3 x 17.8 x 0 HEIGHT=4 PLANTINDEX=165 AGE=0
project.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Edging               pos 2.9 x 24.7 size 17.7 x 16 x 0 HEIGHT=0.25
  1 Patio                pos 27.2 x 76.3 size 16.8 x 14.9 x 0 HEIGHT=0.199951
  2 Walkway              pos 51.0 x 76.3 size 16.8 x 14.9 x 0 HEIGHT=0.199951
  3 Stairs               pos 74.9 x 76.3 size 16.8 x 14.9 x 0 HEIGHT=0.199951
  4 Raised Bed           pos 74.9 x 50.2 size 16.8 x 14.9 x 0 HEIGHT=1.199951
  5 Retaining Wall       pos 2.9 x 76.8 size 17.7 x 16 x 0 HEIGHT=3
  6 Garden Wall          pos 50.5 x 50.7 size 17.7 x 16 x 0 HEIGHT=3
  7 Fence                pos 2.9 x 50.7 size 17.7 x 16 x 0 HEIGHT=4
  8 Gate                 pos 26.7 x 50.7 size 17.7 x 16 x 0 HEIGHT=4
shrub1.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Plant                pos 32.6 x 48.5 size 4 x 4 x 3 PLANTINDEX=173 AGE=0
shrubs.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Plant                pos 72.4 x 78.8 size 5 x 5 x 2 PLANTINDEX=171 AGE=0
  1 Plant                pos 24.7 x 52.7 size 5 x 5 x 2 PLANTINDEX=175 AGE=0
  2 Plant                pos 48.5 x 52.7 size 5 x 5 x 2 PLANTINDEX=166 AGE=0
  3 Plant                pos 0.9 x 78.8 size 5 x 5 x 3 PLANTINDEX=168 AGE=0
  4 Plant                pos 25.2 x 78.3 size 4 x 4 x 3 PLANTINDEX=173 AGE=0
  5 Plant                pos 1.4 x 52.2 size 4 x 4 x 4 PLANTINDEX=161 AGE=0
  6 Plant                pos 49.0 x 78.3 size 4 x 4 x 5 PLANTINDEX=176 AGE=0
  7 Plant                pos 72.9 x 52.2 size 4 x 4 x 6 PLANTINDEX=169 AGE=0
size60.lnd plot <<0, 0>, <100, 60>> grid 5 shown flat
struct.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Pool                 pos 25.3 x 52.1 size 20.5 x 18.6 x 0 HEIGHT=0
  1 Shed                 pos 3.4 x 76.3 size 16.8 x 14.9 x 0 HEIGHT=6
  2 Planter Box          pos 51.0 x 50.2 size 16.8 x 14.9 x 0 HEIGHT=0.659912
  3 Deck                 pos 3.4 x 50.2 size 16.8 x 14.9 x 3 HEIGHT=3
  4 Trellis              pos 26.7 x 76.8 size 17.7 x 16 x 0 HEIGHT=7
  5 Arbor                pos 51.0 x 76.3 size 16.8 x 14.9 x 8 HEIGHT=8
  6 Gazebo               pos 68.9 x 82.3 size 12 x 12 x 12
  7 Bench                pos 74.9 x 50.2 size 16.8 x 14.9 x 1.5 HEIGHT=1.5
tilt1.lnd plot <<0, 0>, <100, 80>> grid 5 hidden terrain 357 heights -0.791016..0.791016 ft
  0 House                pos 8.6 x 63.2 size 48.4 x 33.5 x 0 HEIGHT=8
      1 Window               pos 36.9 x 29.7 size 3 x 0.3 x 0
      2 Steps                pos 18.3 x 29.7 size 3 x 3 x 0
      3 Downspout            pos 57.0 x 59.8 size 0.5 x 0.5 x 0
      4 Door                 pos 20.1 x 29.7 size 3 x 0.5 x 0
  5 Garage               pos 71.9 x 59.5 size 22.3 x 22.3 x 0 HEIGHT=8
      6 Garage Door          pos 73.5 x 37.2 size 8 x 0.5 x 0
tools.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Bubble               pos 8.6 x 40.9 size 22.3 x 14.9 x 0
  1 Arrow                pos 43.5 x 71.5 size 25.2 x 16.5 x 0
  2 Compass Rose         pos 59.8 x 41.8 size 12.4 x 12.4 x 0
  3 Note                 pos 30.9 x 55.8 size 14.9 x 2.4 x 0 STRING=Test note one
trees.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Plant                pos -3.6 x 83.3 size 14 x 14 x 14 PLANTINDEX=174 AGE=0
  1 Plant                pos 45.0 x 82.3 size 12 x 12 x 16 PLANTINDEX=170 AGE=0
  2 Plant                pos -6.6 x 60.2 size 20 x 20 x 16 PLANTINDEX=179 AGE=0
  3 Plant                pos 45.0 x 56.2 size 12 x 12 x 16 PLANTINDEX=177 AGE=0
  4 Plant                pos 14.7 x 62.7 size 25 x 25 x 17 PLANTINDEX=162 AGE=0
  5 Plant                pos 65.9 x 85.3 size 18 x 18 x 20 PLANTINDEX=167 AGE=0
  6 Plant                pos 21.2 x 82.3 size 12 x 12 x 25 PLANTINDEX=172 AGE=0
  7 Plant                pos 72.4 x 52.7 size 5 x 5 x 28 PLANTINDEX=163 AGE=0
utility.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 Drain                pos 73.9 x 77.0 size 2 x 1.5 x 0.8
  1 WaterMeter           pos 50.0 x 77.0 size 2 x 1.5 x 0.8
  2 Sprinkler Head       pos 27.0 x 50.4 size 0.5 x 0.5 x 0.5 RADIUS=15
  3 FloodLight           pos 3.0 x 50.6 size 0.8 x 0.8 x 1.5
  4 Overhead Utility     pos 2.9 x 76.8 size 17.7 x 16 x 0
  5 Underground Utility  pos 26.7 x 76.8 size 17.7 x 16 x 0
mixed.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 House                pos 8.6 x 70.7 size 26.1 x 18.6 x 0 HEIGHT=8
  1 Plant                pos 50.0 x 70.2 size 14 x 14 x 14 PLANTINDEX=174 AGE=0
  2 Sprinkler Head       pos 19.5 x 24.4 size 0.5 x 0.5 x 0.5 RADIUS=15
  3 Overhead Utility     pos 43.7 x 34.1 size 28.5 x 12.5 x 0
  4 Note                 pos 68.1 x 5.5 size 14.7 x 2.4 x 0 STRING=Test note two
mixedex.lnd plot <<0, 0>, <100, 80>> grid 5 hidden flat
  0 House                pos 8.6 x 70.7 size 26.1 x 18.6 x 0 HEIGHT=8
  1 Plant                pos 50.0 x 70.2 size 14 x 14 x 14 PLANTINDEX=174 AGE=0
  2 Sprinkler Head       pos 19.5 x 24.4 size 0.5 x 0.5 x 0.5 RADIUS=15
  3 Overhead Utility     pos 43.7 x 34.1 size 28.5 x 12.5 x 0
  4 Note                 pos 68.1 x 5.5 size 14.7 x 2.4 x 0 STRING=Test note two
dig1.lnd plot <<0, 0>, <100, 80>> grid 5 hidden terrain 357 heights -3..0 ft
  0 House                pos 8.6 x 63.2 size 48.4 x 33.5 x 0 HEIGHT=8
      1 Window               pos 36.9 x 29.7 size 3 x 0.3 x 0
      2 Steps                pos 18.3 x 29.7 size 3 x 3 x 0
      3 Downspout            pos 57.0 x 59.8 size 0.5 x 0.5 x 0
      4 Door                 pos 20.1 x 29.7 size 3 x 0.5 x 0
  5 Garage               pos 71.9 x 59.5 size 22.3 x 22.3 x 0 HEIGHT=8
      6 Garage Door          pos 73.5 x 37.2 size 8 x 0.5 x 0
dig2.lnd plot <<0, 0>, <100, 80>> grid 5 hidden terrain 357 heights -3..0 ft
smooth2.lnd plot <<0, 0>, <100, 80>> grid 5 hidden terrain 357 heights -2.36987..0 ft
```

## walk1
`walk1.lnd` / `walk1.png`: plot 90 x 60 ft, grid shown. House with door, window and steps (house Locked); concrete patio whose
bottom side was split into two (a five-cornered outline) with the inspector note "Slope away from house"; a picket fence;
one Red Maple (Acer rubrum, picked by attribute search); three boulders, one of them outside the plot.
The only drawing here with a split side, a locked item, an item note and an item off the plot.

## supper (the film's drawing)
`supper.lnd` / `supper.png` (Top View) / `supper-3d.png` (3D View, camera as it opens), saved in the film and opened again after
restarting the emulator. Plot 80 x 60 ft. Lawn over the whole plot; concrete patio 16 x 18 ft with a table and chairs
(FurnitureSet 6 x 6 x 4); brick walkway 4 x 18 ft to the lower edge; house 26 x 26 ft, 8 ft high, with a window and a door on its
left (west) wall; four round shrubs (PLANTINDEX 173) below the house; one Golden Rain Tree (Koelreuteria paniculata,
PLANTINDEX 227), 30 x 30 x 25 ft; one 4 ft picket fence, 77 ft, along the top. The tree's AGE=4 was left by "Set Size from Age";
"Set Size to Default" then changed its size but not its age. Shadow Caster was used and left with Cancel or OK: the file holds no date or time.
