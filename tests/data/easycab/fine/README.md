# EasyCab Pro 5.0: fine test drawings

EasyCab Pro 5.0 (1999), by Clay Reid / Atlantis Software Development, the shareware release in its built-in limited mode, under Wine 11. Everything here was made in the program with typed values: a saved cabinet is opened, one thing is changed and it is saved under a new name. Bases `Case`, `Shelf`, `Drawer`, `Door` and `Split` are the files of the same name in `../Base` (see `../README.md`).

Folders: `Base` (cabinet `.ecf`, its front bitmap `.bmp` written by the program, panel presets `.rpl`), `Projects` (`.ecp`), `Xport` (cut list `.txt`, headerless CSV, cp1252), `pictures`. To reopen, copy `Base` and `Projects` into the EasyCab folder; projects point at `Base\Split` and `Base\Narrow9` (also copy `../Base/Split.*`). Appliance, wallpaper and background bitmaps are the program's own and are not copied here.

Every file with a picture was opened again after a restart of the program, and the picture is of that. Sizes are inches. Case is 31 1/2 wide, 35 1/4 high, 24 deep: toe kick 4 x 3, stiles 2, top rail 2 1/4, bottom rail 1 1/2.

## Dimensions (`Base`, with `.bmp` and `Xport` cut list)

| File | Pair of | What differs | Picture |
| --- | --- | --- | --- |
| Height48 | Case | height 48 | png |
| Depth12 | Case | depth 12 (front bitmap same as Case) | png |
| ToeHigh | Case | toe kick height 6 | png |
| ToeDeep | Case | toe kick depth 5 (front bitmap same as Case) | png |
| StileLeft3 | Case | left stile 3 | png |
| RailTop4 | Case | top rail 4 | png |
| RailBottom3 | Case | bottom rail 3 | png |
| WidthSixteenth | Case | width 31 9/16 | png |
| Narrow9 | Case | width 9 | png |
| Wide96 | Case | width 96 | png |
| Width900mm | Case | width typed as 900 mm in metric mode; the file holds 35.4330000 | png |
| MullionWide | Split | mullion width 4 | png |
| RailMid3 | Drawer | mid rail 3 | png |
| DrawerHeight8 | Drawer | drawer height 1A 8 | png |
| ParamsAll | Case | all 93 named parameters set, no two alike: height 60, width 48, depth 20, every other one (n+1)/16 where n is its place (from 0) in the on-screen alphabetical list. Proves that text slot i is line i of Dims.dat | png |

## Include Parts switches

| File | Pair of | What differs | Picture |
| --- | --- | --- | --- |
| NoBottom | Case | Bottom off | png |
| NoLeftSide | Case | Left Side off | png |
| NoBack | Case | Cabinet Back off | png |
| SolidFront | Case | Cabinet Front on | png |
| NoNailers | Case | Nailers off | png |
| NoToekick | Case | Toekick off | png |
| NoFaceFrame | Case | Face Frame off. The program also sets stile and rail widths to 0.75, mid rail, partition rail and mullions to 1.125, and Cabinet Offset Bottom to 0 | png |
| NoTop | Case | Top off | png |
| CarcassRails | NoTop | Carcass Rails on | png |

## Cabinet Options Settings

| File | Pair of | What differs | Picture |
| --- | --- | --- | --- |
| TopRabbet | Case | top joint Rabbit (was OverLay) | png |
| TopDado | Case | top joint Dado | png |
| RailsDado | CarcassRails | carcass rail joint Dado (was Rabbit) | png |
| RailsButt | CarcassRails | carcass rail joint Butt | png |
| NoBottomDado | Case | Dadoes/Rabbits Bottom off | png |
| NoBackRabbet | Case | Rabbit Back clicked (one byte, 2858, goes 0 to 1) | png |
| NailersThree | Case | Nailers To Cut 3 | png |
| NotchedOff | Split | Notched Divider(s) off | png |
| DividerLeft | Split | divider 1 Flush to Left | png |
| DividerRight | Split | divider 1 Flush to Right | png |
| FrontDovetail | Drawer | drawer front cut Dovetail | png |
| BackDovetail | Drawer | drawer back cut Dovetail | png |
| DrawerNoGroove | Drawer | Dadoes For Bottoms off | png |
| DoorInset | Door | inset door panels on | png |
| RightScribe | Case | Right Scribe on | png |
| DoublePartition | PartitionMid | Double Partition on (no mid rail to act on, so the front is the same) | png |

## Sections

| File | Pair of | What differs | Picture |
| --- | --- | --- | --- |
| ThreeBays | Case | two mullions, three sections | png |
| ThreeBaysMixed | ThreeBays | section 1 one shelf, section 2 two drawers, section 3 three drawers | png |
| Shelves3 | Case | three shelves | png |
| Doors2 | Case | two doors in the opening | png |
| Drawers4 | Case | four drawers | png |
| PartitionMid | Case | one partition, centred | png |
| UpperShelves2 | PartitionMid | two shelves above the partition | png |
| PartitionUp4 | PartitionMid | Partition 1 Offset 4, moved above centre | png |
| PartitionDown4 | PartitionMid | Partition 1 Offset 4, moved below centre | png |
| MullionOffset12 | Split | Add Mullion Offset, Mullion 1 Offset 12 | png |

## Stock

| File | Pair of | What differs | Picture |
| --- | --- | --- | --- |
| TopBirch | Case | Top: Baltic birch, 1/4, 0.40 | png |
| CustomWood | Case | Cabinet Back: new wood "Chêne blanc", 5/8, 12.50 | png |
| LongWood | Case | Top: "Reclaimed heart pine" typed, 13 characters kept; 1 1/4; 100.00 typed, "100." kept | png |

## Projects (`Projects`)

| File | Pair of | What differs | Picture |
| --- | --- | --- | --- |
| Range | Wall (../Projects) | Range object, 31 x 36, at x 0, y 53.25 | png |
| AllObjects | Wall | width 240 typed (192 kept), height 96; all ten objects in list order: Doorway, Window, Refrigerator, Walloven, Microwave, Range, Hood, Dishwasher, Cooktop, Space, at their default sizes | png |
| FourWalls | Wall | four walls: Bench wall 103.5 x 89.25 (empty), Return wall 76 x 80 (empty), Third wall 120 x 96 with Narrow9, Fourth wall 48.5 x 84 with Split. Pictures of walls 2 to 4: 2 3 4 | png |
| RightHold | One | Right Wall hold 5 before placing; lower run left drops by 5 more, cabinet still at x 0 | png |
| FromRight | Wall | Dishwasher placed Free, 10 From Right: x = 69.5 | png |
| UndoSecond | Two | Split placed twice, then Undo Last Operation: the wall count is 1, but the second placement stays in the file (x 37.25). On reopening only one shows | png |
| Fraction | Wall | wall 120 5/16 x 96 3/16 with Narrow9 | png |
| ManyCabinets | Wall | wall 140 x 96 with the most a wall takes, 18: twelve Narrow9 below, six above | png |
| LongText | One | description with accents (60 characters kept) and a 51-character wall name with accents | png |
| Background | One | Modes > Background Color: WallPaper\Wall3.bmp (the area round the wall turns blue) | png |
| MetricWall | Wall | metric mode: wall 3000 x 2400 mm with Split | png |

## Raised-panel presets (`Base`, 26 bytes)

| File | Pair of | What differs | Picture |
| --- | --- | --- | --- |
| PanelNew | (New Raised Panel) | all off | png |
| PanelUpperH | PanelNew | upper section 1 double panel, horizontal | png |
| PanelUpperNeg | PanelUpperH | upper offset on, negative offset | png |
| PanelBoth | PanelNew | lower offset and section 1 double horizontal; upper offset and section 1 double vertical | png |

## Also

`Xport/SplitMetric.txt` is the cut list of `../Base/Split.ecf` exported in metric mode (whole millimetres); compare `../Xport/Split.txt`.

## Not here

Panel presets for sections 2 and 3 (their boxes were greyed out after New Raised Panel). Drawer mullion offsets, Object Hold, the Fit tab, Replace and Wallpaper (the last two are in `..`). Printing: no printer in the set-up. The label letter in Project Manager is not saved in the `.ecp` (a file saved with another letter was byte for byte the same as `One`, so it is not kept). No cabinet conversion, no DXF: the program has none.

## Trap met while making these

Cabinet Options Settings does not reload some of its controls when another cabinet is opened. Opening the dialog then writes the old choices (drawer cut joints, divider position) into the new cabinet. The option pairs here were made in a fresh session each, or checked byte by byte against their base.
