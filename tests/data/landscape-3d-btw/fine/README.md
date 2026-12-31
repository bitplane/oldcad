# Finer test drawings: 3D Landscape 1.0 (Books That Work, 1994)

85 drawings, made in the program (Windows 3.1, 16 colours, DOSBox-X) by scripting the mouse and keyboard.
`.lnd` is the only format it writes: it has no export and no older versions. No sample plans of the program were used.
No older drawings in `../` are repeated on purpose; a drawing with a bit of everything is there (`walk1`, `supper`).

Coordinates are feet, x right, y up from the bottom left of the plot. Unless said otherwise the plot is 100 x 80 ft.
Items placed with the mouse are within about 0.2 ft of the numbers given (one screen pixel is 0.19 ft).
`pictures/NAME.png` is the whole window after the emulator was restarted and the file opened again (the title bar shows
its name). `NAME-3d.png` and `NAME-slope.png` are the 3D and Slope views of the same reopened file.
All 85 were opened again.

Settings stay over File > New, so drawings made later in one sitting can carry the last values: read them from the file.

## Pictures that look alike
The Top View cannot show these differences:
- empty plot: `base`, `labels` (nothing to label), `nofoli`, `noutil`, `notools`, `noshadow`, `nocover` (nothing to hide),
  `lat55`, `soil-a`, `soil-b` (site data), `tree-del`;
- terrain: `size6040`, `dig-bl`, `dig-tr`, `dig-3br` (the slope views differ by a few pixels in the corners), `grid10` / `grid10-t`;
- height, colour of walls: `house1`, `hous-rs`, `hous-h12`, `hous-wc` (see `-3d`), `fence1` / `fence-h6`, `tree1` / `tree-h30`;
- flags and notes: `hous-ex`, `hous-lk`, `hous-nt`, `tree-ex`, `tree-lk`, `tree-nt`, `tree-prc`.

## Files
| file (.lnd) | contents | pair of | differs in | opened again |
|---|---|---|---|---|
| base | Empty, plot 100 x 80 ft, latitude 38, grid hidden, grid spacing 5, PAINTMASK 65471 | - | - | yes |
| nofoli | Empty; View > Show Foliage turned off (PAINTMASK 65469) | base | bit 0x02 | yes |
| noutil | Empty; Show Utilities off (65463) | base | bit 0x08 | yes |
| notools | Empty; Show Tools off (65455) | base | bit 0x10 | yes |
| noshadow | Empty; Show Shadows off (65439) | base | bit 0x20 | yes |
| labels | Empty; Show Labels on (65535) | base | bit 0x40 | yes |
| nocover | Empty; Show Sprinkler Coverage off (65343) | base | bit 0x80 | yes |
| grid10 | Grid Spacing 10, Show Grid on | base | GRIDSPACING, GRIDON | yes |
| lat55 | Latitude 55 typed in the Shadow Caster | base | LATITUDE | yes |
| soil-a | Local conditions: zone 4, Acid, Clay, Organic (latitude stayed 55) | lat55 | HARDINESSRATING 8, SOILPH 1, SOILTYPE 1, SOILATTRIB 1 | yes |
| soil-b | Zone 10, Acid + Alkaline, Clay + Sand, Organic + Dry | soil-a | 512, 5, 5, 17 | yes |
| size6040 | Plot 60 x 40 ft (x 60, y 40), top view grid follows: 3 | base | BOUNDS, GRIDSPACING | yes |
| dig-bl | 60 x 40 plot, one click of Dig on the bottom left corner: 294 heights (21 x 14), index 0 = -1 ft | size6040 | terrain | yes |
| dig-tr | The same plus one click on the top right corner: index 293 = -1 | dig-bl | one height | yes |
| dig-3br | The same plus the bottom right corner: index 280 = -1 | dig-tr | one height | yes |
| grid10-t | grid10 with one click on the top Tilt arrow: 357 heights (21 x 17) from +0.79 ft (bottom) to -0.79 (top) | grid10 | terrain | yes |
| house1 | House dragged from (20,30) to (60,60), 8 ft high | base | - | yes |
| hous-rs | house1 opened and saved again, nothing changed | house1 | only MIN/MAX -1 becomes -0.999756 and NORTHVECTOR's last digits | yes |
| hous-h12 | Height 12 | hous-rs | HEIGHT | yes |
| hous-ex | Existing Item ticked | hous-rs | EXISTING 1 | yes |
| hous-lk | Locked ticked | hous-rs | MOVEABLE 0 | yes |
| hous-nt | Note "North wall needs paint" | hous-rs | NOTES | yes |
| hous-wc | Wall colour RGB 255,0,0 | hous-rs | WALLCOLOR 65535 0 0 | yes |
| hous-rc | Roof colour RGB 0,0,255 | hous-rs | ROOFCOLOR 0 0 65535 | yes |
| hdoorl | Door on the left wall, at y 45 (SIDE 0) | house1 | attached item | yes |
| hdoort | Door on the top wall, at x 40 (SIDE 1) | house1 | attached item | yes |
| hdoorr | Door on the right wall, at y 45 (SIDE 2) | house1 | attached item | yes |
| hdoorb | Door on the bottom wall, at x 40 (SIDE 3) | house1 | attached item | yes |
| hwindow | Window on the top wall at x 30 (SIDE 1, LOCATION 0.25) | house1 | attached item | yes |
| hsteps | Steps on the bottom wall at x 40 | house1 | attached item | yes |
| hdown | Downspout at the bottom right corner (SIDE 2, LOCATION 1) | house1 | attached item | yes |
| garage1 | Garage dragged from (60,40) to (80,60) | base | - | yes |
| gardoor | Garage with a Garage Door on its right wall | garage1 | attached item (the garage is where garage1 has it) | yes |
| tree1 | Round tree (generic) clicked at (50,40): 14 x 14 x 14 ft | base | - | yes |
| tree-w20 | Width 20 typed | tree1 | SIZE 20 20 14 | yes |
| tree-h30 | Height 30 typed | tree1 | SIZE 14 14 30 | yes |
| tree-age | Age 5, then Set Size from Age | tree1 | AGE 5, SIZE 16.66 | yes |
| tree-prc | Price $123.45 | tree1 | YOURPRICE (OURPRICE stays 50) | yes |
| tree-ex | Existing Plant ticked | tree1 | EXISTING 1 | yes |
| tree-lk | Locked ticked | tree1 | MOVEABLE 0 | yes |
| tree-nt | Your Notes: "Water weekly" | tree1 | NOTES | yes |
| tree-mv | Tree dragged from (50,40) to (20,60) | tree1 | POSITION | yes |
| tree-del | Tree deleted with the Delete key: nothing of it stays in the file | tree1 | item gone | yes |
| tree-2x | Tree copied and pasted (Edit menu): the copy is 2 ft right, 2 ft down | tree1 | second item | yes |
| maple | Acer palmatum (tree) from Find By Name, clicked at (50,40): 8 x 8 x 8, PLANTINDEX 13, price 30 | base | - | yes |
| shrubr1 | Round shrub at (50,40) | base | - | yes |
| hedge1 | Hedge from (20,40) to (60,40) | base | - | yes |
| vine1 | Vine from (20,40) to (60,40) | base | - | yes |
| gcover1 | Ground Cover (20,20)-(50,50) | base | - | yes |
| lawn1 | Lawn (20,20)-(50,50) | gcover1 | type | yes |
| patio1 | Concrete patio (20,20)-(40,40) | base | - | yes |
| patio-br | Type set to Brick | patio1 | TYPE 1 | yes |
| pat-spl | Right side split: its round handle dragged from (40,30) to (50,30) | patio1 | POLYGON 8 to 10 points | yes |
| pat-str | Top right corner dragged from (40,40) to (55,50) | patio1 | POLYGON | yes |
| walkway1 | Walkway dragged from (10,30) to (60,35) | base | - | yes |
| fence1 | Fence from (10,40) to (50,40), Picket, 4 ft | base | - | yes |
| fence-h6 | Height 6 | fence1 | HEIGHT | yes |
| fence-ty | Type Chain Link | fence1 | TYPE 3 | yes |
| fence-2x | The fence copied and pasted (2 ft right, 2 down) | fence1 | second item | yes |
| gate1 | Gate from (10,40) to (50,40) | fence1 | type | yes |
| wall1 | Garden Wall from (10,40) to (50,40) | fence1 | type | yes |
| retwall1 | Retaining Wall, the same ends | fence1 | type | yes |
| edging1 | Edging, the same ends | fence1 | type | yes |
| over1 | Overhead Line, the same ends | fence1 | type | yes |
| stairs1 | Stairs (30,30)-(50,50) | base | - | yes |
| raised1 | Raised Bed (30,30)-(50,50) | base | - | yes |
| deck1 | Deck (30,30)-(50,50), 3 ft | base | - | yes |
| pool1 | Pool (30,30)-(50,50) (outline is larger than the drag) | base | - | yes |
| pond1 | Pond (30,30)-(50,50) | base | - | yes |
| shed1 | Shed (30,30)-(50,50), 6 ft | base | - | yes |
| gazebo1 | Gazebo clicked at (50,40), 12 x 12 x 12 | base | - | yes |
| road1 | Road (10,10)-(90,25) | base | - | yes |
| prop1 | Property Line (10,10)-(90,70) | base | - | yes |
| boulder1 | Boulder at (50,40), 2 x 2 x 1 | base | - | yes |
| sprink1 | Sprinkler Head at (50,40), range 15, full circle | base | - | yes |
| spr-r25 | Range 25 typed | sprink1 | RADIUS 25 | yes |
| spr-xy | X 20 and Y 30 typed in the inspector | sprink1 | POSITION exactly 20 30 | yes |
| spr-half | The square handle on top dragged counterclockwise to the left: sweep 268 degrees on screen | sprink1 | STARTSWEEP | yes |
| note1 | Note "Test note one" at (30,40) | base | - | yes |
| note-acc | Note "Café 20°" (Windows-1252 bytes E9, B0) | note1 | STRING | yes |
| arrow1 | Arrow from (20,30) to (50,50) | base | - | yes |
| bubble1 | Bubble (20,20)-(50,40) | base | - | yes |
| compass1 | Compass placed at (50,40): NORTHVECTOR 0, 1 | base | NORTHVECTOR | yes |
| comp-e | Its needle dragged to the right: NORTHVECTOR 0.986, 0.169 | compass1 | NORTHVECTOR | yes |
| many133 | 133 boulders, 19 columns x 7 rows, every 5 ft in x from 5 and 10 ft in y from 10 (row by row in the file) | boulder1 | count | yes |

## Not here
Trellis, Arbor, Bench, Planter, Sidewalk, Driveway, Meter, Drain, Light, Buried Line, Fountain, Furniture, BBQ and Plant Bed
have no file of their own here; each is in `../` (one drawing per tool page). The Tape Measure leaves nothing in a file.
The program has no layers, line styles, text sizes, rotation, scaling, mirroring, groups or units to set.
Not tried: Soil Neutral, Loam, Well Drained, Poorly Drained, Moist; roof pitch (no control for it was found);
other plot sizes for the terrain grid.
