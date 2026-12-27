# EasyCab Pro 5.0 test drawings

The files were made with the 1999 EasyCab Pro 5.0 shareware release, in its limited mode. The original program reopened the native fixtures, with separate relaunch checks on the original set, the partition and upper-opening cabinet variants, the new panel preset and five of the new projects. The cabinet preview BMPs also opened through the library viewer. The PNGs in `pictures` show the reopened files. The newer cabinets had their reports recalculated and exported after loading. Each cabinet has an exported full cut list in `Xport`. EasyCab exports the list as headerless CSV in a TXT file and does not provide a matching report import command in the menus explored.

## Cabinets

All have a height of 35¼ inches, a toe kick 4 inches high and 3 inches deep, and a 2-inch face-frame stile on each outside edge. The initial test cabinet has a top and a back, and excludes the alternative carcass rail. Sizes below are width × depth in inches. Changes carry forward as listed.

| ECF, BMP and TXT stem | Size | Difference |
| --- | --- | --- |
| Case | 31½ × 24 | One empty opening in the case. No shelf, drawer or door. |
| Shelf | 31½ × 24 | Case with one lower shelf in section 1. |
| Wide | 37¼ × 24 | Shelf with width changed to 37¼. |
| Drawer | 37¼ × 24 | Wide with one drawer above the lower opening. |
| Door | 37¼ × 24 | Drawer with one lower door. |
| Material | 37¼ × 24 | Door with only the left side changed to Baltic birch, ⅜ inch, cost 0.60 per square foot. The right side is still ¾-inch oak plywood. |
| Joint | 37¼ × 24 | Material with the shelf dado switch turned off. |
| Split | 37¼ × 24 | Joint with a central mullion. Left opening has the drawer, door and shelf. Right opening is open. The clear openings are each 15⅝ inches wide. |
| MetricDepth | 37¼ × about 37⅛ | Split with depth entered as 943 mm in metric mode. The file holds `37.1259100` inches. The cutting list was exported in inch mode. |

### Cabinet variants

The original sizes above apply unless a different size is listed. Each row names its comparison cabinet.

| ECF, BMP and TXT stem | Difference |
| --- | --- |
| Partition | Split with a centred horizontal partition in the right bay. Both right openings are 12⅜ inches high. |
| UpperDrawers | Partition with two drawers side by side above the right partition. The left opening still has its original lower drawer, shelf and door. |
| InsetDrawers | UpperDrawers with **Insets → Drawer Faces** on. All three drawer faces shrink by 1¼ inches in each dimension in the report. |
| RabbetFront | InsetDrawers with drawer **Front Cut** changed from butt to rabbet. The drawer fronts gain ½ inch in length. The backs keep the butt joint. |
| Fitted | RabbetFront narrowed from 37¼ to 24⅛ inches using Wall Designer's **Fit → Calculate** for two cabinets in a remaining 48¼-inch run. The height and depth were kept. |
| UpperDoor | Partition with one door above the right partition. The left door stays as before. |
| DoublePanel | UpperDoor with a vertical double raised panel on the upper-right door. It has two 5 1/16 × 9-inch panels and the added middle member. The lower-left door still has a single panel. |
| ThreeDrawers | Case with three individual lower drawers in its only bay. Each drawer face is 6 inches high. |
| BankedDrawers | ThreeDrawers with the last three drawers banked. They fill the opening with equal 8 19/32-inch faces. |
| LeftScribe | Case with **Left Scribe** on and the default ¼-inch scribe depth. The report shortens the back, bottom, toe kick and nailers. |
| DetachedBase | Case with **Detached Base** on. The list includes a toe kick and two sleepers. EasyCab warns to enable **Back Inside** before continuing to the report. |
| SeparateBase | DetachedBase with **Back Inside** on. The report has the shorter, narrower back fitted within the case and different side, bottom and sleeper widths. |
| DoubleToekick | Case with **Double Toekick** on. The report quantity doubles for the toe kick. |
| BlindLeft | Case with **Blind Corner** enabled, **Left** selected and **Blind Corner Depth** set to 11½ inches. A solid blind panel leaves a 16-inch opening. |
| BlindRight | BlindLeft with **Right** selected. The front is mirrored with the same cut sizes. |
| RaisedSide | Case with **Left Side Raised** on. The setting differs in the ECF and the front and complete list match Case for this design. |
| RaisedBack | RaisedSide with **Back Raised** on. The report adds two back rails and two back stiles and reduces the back panel to 31⅞ × 28 inches. |
| AdjustableShelf | Shelf with **Adjustable Shelves** on. The shelf is 29⅞ × 22⅞ inches in the report instead of 30½ × 23. |

Each BMP is a front view created by EasyCab at about four pixels per inch. The imperial cut lists give item number, quantity, length, width, part name and stock. The material of the left side is recorded in the recipe and report.

## Projects

The project description throughout is **Wall study**. The four slots begin empty. **Bench wall** is wall 1 and **Return wall** is wall 2. The projects use `Base\Split.ecf` and `Base\Split.bmp` except for the cabinet replaced in Replaced.ecp. X is the cabinet's left edge measured from the wall's left edge. Y is the top edge measured down from the wall's top edge.

| Project | Geometry in inches |
| --- | --- |
| Empty.ecp | No defined walls or placements. |
| Wall.ecp | One wall, 103½ wide and 89¼ high. No placements. |
| One.ecp | Wall with a lower cabinet at x = 0 and y = 54. |
| Two.ecp | One with a second lower cabinet at x = 37¼ and y = 54. |
| Upper.ecp | Two with an elevated cabinet at x = 0 and y = 0. |
| Return.ecp | Upper with a 76 × 80 second wall and a lower cabinet at x = 0 and y = 44¾ on that wall. |
| Space.ecp | One plus an 18 × 30 **Space** object at x = 37¼, y = 59¼, aligned to the floor. EasyCab draws and labels this reserved opening itself. |
| Window.ecp | Space plus a 36 × 36 window at x = 44, y = 10, placed using **Free** and **From Left**. It uses the installed `Graphics\Window.bmp`. |
| Wallpaper.ecp | Window with cyan `Graphics\WallPaper\Wall2.bmp` applied as the wallpaper on the first wall. |
| LeftHold.ecp | One with a 3¾-inch left wall hold applied before placement. The lower cabinet is at x = 3¾, y = 54. |
| Reveal.ecp | Wall with 35¼-inch lower and upper run heights and a 10-inch gap. The remaining 8¾ inches appears as the reveal at the top. One elevated Split starts at x = 0, y = 8¾ in EasyCab. The workshop reader's existing upper-placement calculation gives the baseline y before the reveal. |
| Replaced.ecp | One with UpperDrawers substituted for Split through **Replace Cabinet Or Object**. The linked ECF and BMP change and the cabinet stays at x = 0, y = 54. |

To repeat the open check, put the cabinet files and BMPs in EasyCab's `Base` folder and the ECPs in `Projects`. In Project Manager, open the project and then open Wall Designer. Select wall 2 for the second Return elevation. Empty is blank after reopening. Keep the program’s installed `Graphics` folder available for Window and Wallpaper.

## Raised panels

The first four RPLs are presets for the first lower section. Open them from **Files → Open Raised Panel Library**, then use **Tools → Raised Panel Designer** to inspect the switches.

| Preset | Switches |
| --- | --- |
| PanelH.rpl | Double panel, horizontal, offset off. |
| PanelV.rpl | Same as PanelH, with vertical direction. |
| PanelO.rpl | Same as PanelV, with lower group offset enabled. |
| PanelN.rpl | Same as PanelO, with negative offset selected for lower section 1. |
| PanelUpperV.rpl | Double panel, vertical, offset off, for upper section 2 only. Load it with UpperDoor open. The extra picture `PanelUpperV-door.png` shows the resulting construction after reopening the preset and selecting upper section 2. |

All cabinets, projects and presets are workshop drawings made in EasyCab. Window and Wallpaper refer to installed graphics, which stay with the program. The original empty-cabinet working save matched the shipped default template and was left out.

## Packing counter film

EasyCab Pro 5.0 saved these files during the packing-counter tutorial. Copy each file into the matching folder under the EasyCab library root. The program resolves the cabinet recipe and preview from the project by their relative paths.

| File | Contents | Reopened view |
| --- | --- | --- |
| Base/Packer.ecf | 35 × 35¼ × 24 in base cabinet, width × height × depth. A center mullion and divider leave two 14½-inch face openings. There is one drawer above one door on the left and a full-height open bay on the right. The cabinet has a back, two carcass rails and no solid top. | Cabinet Designer |
| Base/Packer.bmp | EasyCab's native 140 × 141 px cabinet-front bitmap, generated with the ECF. This is the picture used for both wall placements. | Library viewer |
| Projects/Packing.ecp | Project **Packing Counter**, with wall 1 named **Packing Recess**, 72 × 96 in. The cabinets sit on the floor at x = 0 and x = 35 in, with 2 in left at the right edge. The other three wall slots are empty. | Wall Designer, Project Manager |
| Xport/Packer.txt | Complete cut list for one cabinet, with 20 headerless CSV rows in inches. The fields are item number, quantity, length, width, part and stock. Item 10 lists two sides at 35¼ × 23 in in ¾-inch oak plywood. Item 11 lists the divider at 30⅛ × 23 in in the same stock. | Cutlist Editor recalculated from the reopened ECF |

Open the ECF with **Files → Open Cabinet Library**, then open **Cabinet Designer** to edit the recipe. Open the ECP with **Project Manager → File → Open Project File**, then select **Wall Designer**. The TXT is a report export. Selecting **All** on the main form rebuilds the report from the cabinet. The stock door settings are stored in the ECF. EasyCab's separate RPL format stores reusable raised-panel switches.
