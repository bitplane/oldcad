# Using EasyCab Pro 5.0 (Windows, 1999)

[![A cabinet for a packing counter](pictures/easycab.png)](https://youtu.be/MC-8ruc8kis)

EasyCab Pro designs cabinets from dimensions, stock and construction choices. It draws the front as you add openings, shelves, drawers and doors, and then calculates the pieces to cut. You can arrange library cabinets and appliances on four separate wall elevations and calculate a cutting list for the project. Clay Reid is credited in the supplied readme.

This guide covers the 32-bit EasyCab 5.0 Pro release from `easy3250.zip`. The workflows were checked in its limited mode under Wine 11. Where a feature is described from the supplied Information Index (`Cabhelp.rtf`) or the first-cabinet and oven-cabinet walkthroughs (`Readme.rtf`), the guide says so when the result could not be checked.

There's a [film of drawing two cabinets under a packing counter](https://youtu.be/MC-8ruc8kis) in it.

## Install and start

The archive contains `Easy32s.exe`, the self-extracting installer for Windows 95, 98 and NT. The package requests a Pentium 133, 16 MB RAM and an 800 × 600 screen. Run the installer and start `Easycab.exe` from the installed `Easycab v5.0` folder. Use Windows Small Fonts if EasyCab reports a Large Fonts display setting. In Wine, a larger desktop helps when a designer, a table and the main form need to be visible together. [DiscMaster item 10269](https://discmaster.textfiles.com/browse/10269)

Choose **Start Easycab v5.0** on the title dialog. If the registration form appears, the required identification fields must contain values before **I Accept Limited Features** will proceed. Leave the activation fields empty for the built-in evaluation. A confirmation and another **Start** or **OK** may follow. Close the title picture if it remains in front of the main window. The tested mode reported a 30-day trial. It saved cabinets, wall projects and panel presets and calculated the **All** cutlist. Several dedicated cutlist buttons were grey. The supplied readme warns that **All** can also be grey in copies that require activation.

If setup reports negative free disk space on a large volume, try a small Windows volume. The tested Wine install was staged by copying the entries of `Source.inf` to the corresponding paths in `Target.inf` and creating the directories in `Folders.inf`. Its private Wine prefix also needed the matching 32-bit Wine libraries including `winspool.drv`. If first launch reports **Unable To Finish Installation** during trial setup, create `C:\System` in the Windows environment and try the built-in limited-mode choice again.

## How EasyCab is organised

The main form holds **Dimension Settings**, **Cabinet Editing / Include Parts**, **Wood Settings**, the material **Listing Index**, and **Sectional Dimensions**. **Cabinet Designer** holds the front and the controls that add parts. Its section editor and the main form have separate **Enter** buttons. **Wall Designer** has its own **Enter** for the selected tab and **Place** for a library cabinet.

- A **section** is a side-by-side bay. One mullion makes two sections and two mullions make three. A divider is the board behind a mullion. A **partition** is a horizontal split within one section. In the section editor, **upper** means above that partition. On a wall, an upper or elevated cabinet is a placement mode.
- The main form's **Sectional Dimensions** gives the clear width, upper and lower opening heights, shelf gaps, heights of lower drawer openings 1–4 and widths of upper drawer openings 1P–3P. Empty rows indicate absent parts. Scroll right for section 3.
- Hover over toolbar icons for their names. Clicking a drawn cabinet part can show its size in the hint line and bring the relevant parameter into view. Double-click a group on the main form for help on that group.
- **Zoom Toggle** switches the cabinet front between ×1 and ×2. Closing Cabinet Designer resets zoom to ×1 according to the Index. Use ×1 and clear other windows off the front before saving its library picture.

## Build and save a cabinet

1. Choose **Files → New Cabinet**. The supplied starting cabinet is one section, 48 inches wide by 35¼ high by 24 deep. If asked to save the previous job, use a new filename or decline the save as appropriate.
2. In **Dimension Settings**, select **Cabinet Width**, **Cabinet Height** and **Cabinet Depth** in turn. Type the value and click that group's **Enter** after each row. In inches, the first box holds whole inches and the second a fraction. For 31½, enter `31` and `1/2`. **Size Cabinet** in Cabinet Designer scrolls the main form to these rows.
3. Under **Include Parts**, switch on the pieces you need. For a solid top, switch on **Top** and answer the warning about the alternative **Carcass Rails**. Add **Cabinet Back** if wanted. For an upper cabinet, clear **Toekick** and set the shallower depth and overall height.
4. Open **Tools → Cabinet Designer**. Select **Add/Remove Mullions**, pick 1 in the editing box and click the designer's **Enter**. In section 1, select **Add/Remove Drawers**, choose 1 and enter. Do the same for a door and a shelf. Click **Next Section To Edit** for section 2. Add three drawers there with **Add/Remove Drawers**, then use **Add/Remove Drawer Bank** at 3 to size them to fill the opening. Click **Enter** after setting each count. The bundled first-cabinet walkthrough uses a drawer and door at left and a bank at right.
5. Inspect the part sizes under **View** and run **All** for a cutting list. Set stock and joints before using the dimensions for cutting.
6. In the designer choose **Save Cabinet As**, or use **Files → Save To Library As** to choose a folder. Keep the `.ecf` extension. EasyCab saves a same-name `.bmp` of the front for the library and wall designer. Keep the whole front visible during the save. Use **Files → Open Cabinet Library** to reopen the editable cabinet. In **Cabinet Library Viewer**, double-click a folder and single-click the file to select it and see its front. The same selection is available to Cabinet Designer and Wall Designer.

### Cabinet Section Editor

| Control | Use |
| --- | --- |
| **Next Section To Edit** | Cycle through existing bays and back to 1. Read the section number before committing a change. |
| **Editing Box**, **Enter**, **Clear** | Set the selected tool's count, then click **Enter**. To remove the selected kind of part in that area, click **Clear** and then **Enter** to commit zero. |
| **Add/Remove Mullions** | Divide the width into bays. The first split puts existing work in the left bay in the tested cabinet. **Dividers** in Cabinet Options controls the boards behind the mullions. |
| **Add/Remove Shelves**, **Doors**, **Drawers** | Set the count for the current section and area. For an upper part, create a partition, leave the partition tool pressed and then select the shelf, door or drawer tool. |
| **Add/Remove Drawer Bank** | Create drawers first with the single-drawer tool, then set how many of the last drawers to bank. EasyCab divides the available height among them. It reports an error if you ask it to bank drawers that do not exist. Per-drawer height parameters apply to the unbanked lower drawers. |
| **Add/Remove Partition** | Enable the horizontal split in the current section and click **Enter**. Keep its button down when choosing an upper-area shelf, door or drawer. |
| **Move Partition Above Center / Below Center** | Apply the section's **Partition n Offset** upwards or downwards. Change the offset in **Dimension Settings**. Moving the partition also changes the height available for upper drawers. |
| **Center Partition / Center All Partitions** | Reset the split to the centre in the current bay or across the cabinet. |
| **Add Mullion Offset** | With the mullion tool pressed, activate the selected bay's **Mullion n Offset**. Enter the desired bay width in its parameter. With both partition and drawer tools pressed, this instead applies the **Drawer nP… Offset** to the selected upper drawer. |
| **Remove Mullion Offsets** | With the mullion tool pressed, clear bay-width offsets throughout the cabinet. In upper drawer mode, clear drawer offsets for the current section. |
| **Size Cabinet** | Bring cabinet height, width and depth into view on the main form. |
| **Exit Cabinet Designer** | Return to the main form. |

The supplied oven-cabinet walkthrough illustrates using a tall opening in place of a drawer. Make a 96 × 28-inch cabinet (height × width), enable **Double Partition** in **Misc. Options**, add a partition and move it up using a 20⅞-inch offset. Add two lower drawer openings, set **Drawer Height 1A** to 54 inches, and use the **Drawers** detail dialog under **Include Parts** to disable **Drawer 1A** and **Face 1A** while retaining the opening. The walkthrough then uses **Drawer Bank** at 1 and adds two doors above the partition. Use `.ecf` when saving a 5.0 cabinet. The walkthrough still mentions the older `.cab` extension.

### Include Parts and materials

The following are the **Include Parts** rows from the shipped settings. Rows with a detail dialog let you turn off particular parts within a group. For example, click the **Drawers** label to reveal separate drawer and face switches for individual openings. Lower openings use A, B and C suffixes. Upper openings add P, as in **Drawer1PA Enabled**. The panels detail switches use A/B/C for lower and AP/BP/CP for upper areas. Turn on the relevant parent part before expecting it in a construction view or list.

| Area | Include Parts rows |
| --- | --- |
| Shell | Top, Bottom, Left Side, Right Side, Cabinet Back, Cabinet Front, Nailers, Toekick, Carcass Rails |
| Face and openings | Face Frame, Mullions, Mid Rails, Shelves, Partitions, Partition Rails |
| Drawers and doors | Drawers, Drawer Faces, Raised Panels, Door Panels, Door Mullions, Drawer Mullions, Drawer Dividers |
| Panelled case | Left Side Raised, Right Side Raised, Back Raised |

**Cabinet Style** shows the working library folder and filename. **Cabinet Front** and its inset parameter can be used for a solid front such as a speaker enclosure. **Back Raised** gave a smaller back panel plus back rails and stiles in the cutlist. **Left Side Raised** was retained in the saved cabinet. Its separate rail and stile calculations were unverified in the plain case used for the test. Use **Side Construction** and the complete cutlist to check the resulting parts.

Select a part in **Wood Settings**, then select a material under **Listing Index**. Click **Change Wood Settings** to assign the listed material, thickness and cost to that part. Face-frame stiles and rails, drawer sides and bottoms, and door rails and stiles have separate rows. A cabinet may use different stock thicknesses even for left and right sides.

The **Wood Selection Editor** shows **Wood Type**, **Thickness** and **Board Cost** for the selected material. Enter the thickness using accepted fractions in inch mode and the price per square foot with a leading zero for prices under one unit of currency, for example `0.60`. **Add To Listing Index** creates an entry. **Change Listing Index** updates the highlighted entry. To assign that entry to the working cabinet, use **Change Wood Settings**. **Tools → Delete From Wood Listing** removes the highlighted entry. The cabinet file stores its assigned stock. Keep a copy of `Wood.dat` when moving a customised installation.

### Units and dimension parameters

**Tools → Inches** and **Tools → Milli Meters (Metric System)** change entry and display units. Confirm the switch. Inch entry accepts whole inches plus fractions in sixteenths, including reduced forms such as `1/8`, `3/8`, `1/2` and `3/4`. **View → Fraction Table** opens the corresponding help entry. In metric mode enter millimetres for dimensions. Area reports use square centimetres in metric mode. The Index gives 929 cm² per square foot for the stock-cost basis. A display-only switch left the ECF byte-for-byte identical. Entering 943 mm changed the saved depth to about 37⅛ inches.

The named parameters below come from the bundled settings list and the Index. A dependent parameter takes effect when its corresponding part and construction option are enabled. **Enter** in Dimension Settings commits each edit.

| Parameters | What they control |
| --- | --- |
| Cabinet Height, Width, Depth | Outside size used in cabinet calculations. |
| Toekick Height, Depth | Rise and setback of the toe kick. |
| Cabinet Offset Bottom, Front | Move the bottom down from the top of the face-frame bottom rail. Move the optional solid front back from flush. |
| Stile Width Right / Left, Rail Width Top / Bottom / Mid / Partition, Mullion Width | Face-frame members, including rails between drawers or at partitions and the vertical members between sections. |
| Blind Corner Depth, Scribe Depth | Clearance for the mating blind-corner cabinet and allowance at an enabled scribe edge. |
| Adj. Shelve Width Trim, Length Trim | Amount taken off each shelf dimension in adjustable-shelf mode. |
| Drawer Height 1A–4C | Individual lower opening heights. A, B and C refer to sections 1, 2 and 3. Four lower drawer positions are available in each. |
| Drawer 1PA–3PC Offset, Drawer Mullion Width | Upper drawer widths and the width of the mullions between them. A, B and C again identify sections. The partition sets their available height. |
| Drawer Depth, Offset Height, Slide Type | Working drawer depth, clearance taken off the calculated drawer-box member height, and slide clearance deducted at each side. |
| Drawer Offset Bottom, Dado Drawer Bottom, Dado Drawer Divider | Lift the bottom above the bottom edge, set its groove engagement, and set the dado allowance for the drawer dividers. |
| Drawer Face OverLay / Inset, Door Panels OverLay / Panel Inset | Add or subtract clearance on all edges of the drawer face or door assembly. **Insets** selects which allowance applies. |
| Partition 1–3 Offset, Mullion 1–3 Offset | Move a partition from centre or target a bay width. Enable them with the respective designer buttons. |
| Door Stiles Width Left / Right, Door Rails Width Top / Bottom / Mid, Door Mullion Width | Frame-member sizes for doors, including the intermediate member in a divided design. |
| Mortise Depth, Mortise Space Length / Width | Joinery depth and panel slack for a raised door, raised side or raised back. |
| Panel Gap, Panel Offset Lower / Upper | Gap between paired door panels with no intervening door mullion, and amount to move the division of a double raised panel. |
| Rail Width Carcass, Top/Carcass Offset, Top OverLay Length / Width | Carcass-rail width, downward offset for a dadoed top or carcass rails, and added dimensions for an overlay top. |
| Nailer Width, Rabbit/Dado Nailer | Nailer strip width and its joint depth. The options dialog controls how many to cut. |
| Dado Partition, Divider, Shelf/Bottom, Top, Carcass Rail | Joint depth or cutting allowance when the respective piece is dadoed. The shelf and bottom share a parameter. |
| Rabbit Back, Toekick, Top/Bottom, Carcass Rail, Drawer, Dovetail Remainder | Rabbet depth for the selected member and stock allowance removed by the dovetail machine. The interface uses **Rabbit** for rabbet. |
| Stiles Side Front / Rear Width, Rails Side Top / Bottom Width | Frame dimensions for raised cabinet sides. |
| Stiles Back Left / Right Width, Rails Back Top / Bottom Width | Frame dimensions for a raised back. |

### Cabinet Options Settings

Click **Cut Settings** on the main form or **Tools → Cabinet Cut/Options Settings**. Selecting an option can scroll **Dimension Settings** to the corresponding allowance. Use the joint labels on the screen. Some descriptions of the top and carcass joints in the Information Index interchange the words dado and rabbit.

**Trap:** some controls in this dialog keep the choices of the cabinet you worked on before. Opening another cabinet and then opening the dialog can write the old drawer joint (for example dovetail) or divider position into the new one, and saving keeps it. Opening and saving without the dialog changes nothing. After opening a cabinet, check the Drawer Options and Dividers tabs before you save, or restart EasyCab first.

| Tab | Controls |
| --- | --- |
| **Cut Options** | **Dadoes Partitions**, **Dadoes Drawer Dividers**, **Dadoes Dividers**, **Dadoes Shelves**, **Dadoes/Rabbits Bottom**, separate **Rabbit Toekick Right / Left**, **Rabbit Back**, **Rabbit Nailers**, **Back Inside**, **Detached Base**, **Blind Corner**, **Adjustable Shelves**, and **Double Toekick**. Scroll down to see the whole list. With a dado switch off, the Index describes a butt fit. For the bottom it describes a dado with a face frame and a rabbet in applicable frameless designs. **Back Inside** fits the back between the sides. **Detached Base** changes the integral toe-kick construction to a toe kick and two sleepers. Also check **Back Inside** to satisfy the warning EasyCab displays when it calculates a detached-base cabinet. **Adjustable Shelves** uses the shelf trim parameters. **Double Toekick** gave two toe-kick pieces in the tested integral-base cabinet. |
| **Cabinet Top** on Cut Options | **Rabbit Joint**, **Dado Joint**, **OverLay**. An overlay top sits over the case and uses the two top overlay dimensions. |
| **Carcass Rail** on Cut Options | **Rabbit Joint**, **Dado Joint**, **Butt Joint** for carcass rails if included. |
| **Dividers** | **Set Divider** separately for positions 1 and 2. One split has one available divider. Place the board **Center**, **Flush to Left** or **Flush to Right** behind its mullion. |
| **Drawer Options** | Set the **Front Cut** and **Back Cut** separately to **Rabbit Joint**, **Dovetail Joint** or **Butt Joint**. **Dadoes For Bottoms** controls the drawer-bottom groove. Changing the front joint from butt to rabbet was saved and reopened independently of the rear. |
| **Scribe** | Check **Left Scribe**, **Right Scribe**, or both, and enter **Scribe Depth** for the allowance against an uneven wall. |
| **Blind Corner** | Select **Left** or **Right** with the blind-corner option enabled. **Mate** selects the cabinet intended to meet it. The Index directs you to set **Blind Corner Depth** to the depth of the mating cabinet. Check the resulting face-frame rails and blind panel in the view and cutlist. |
| **Insets** | Enable **Drawer Faces** or **Door Panels** to use their inset clearances instead of overlay. The drawer switch visibly changed the faces of both lower and upper drawers in the test. |
| **Misc Options** | **Notched Divider(s)** run the vertical divider to the underside of the top, with a notch for a carcass rail when present. With the switch off, the Index describes the top of the divider ending beneath the rail. Set **Nailers To Cut** in the drop-down. **Double Partition** adds an extra partition at the first mid rail for cases such as oven cabinets. |

### Doors and raised panels

First add a door to a lower opening or above a partition and check the appropriate door and panel groups in **Include Parts**. Use **Door Stiles Width**, **Door Rails Width**, **Mortise Depth** and **Mortise Space** to size the frame and panel. Set **Panel Gap** for adjacent doors when the door mullion is disabled. To choose inset construction, use **Cabinet Options Settings → Insets → Door Panels**, then set **Panel Inset**.

Open **Tools → Raised Panel Designer**. Its two columns cover lower openings and upper partition openings. For the appropriate section check **Double Panel**. **Horizontal** puts the division across the door. **Vertical** puts it down the door. To move that division, enable **Double Panels Offset** at the top of the column, enter **Panel Offset Lower** or **Panel Offset Upper** on the main form, and check **Negative Offset** for the section if the division should move in the other direction. The toolbar has jumps to the offset and mortise depth parameters and a button to open Door Construction View.

To inspect the result, choose the section and upper or lower opening in **Door Construction**. A tested double panel in upper section 2 drew a vertical centre member and produced a smaller panel width and an extra member in the part table. Save the cabinet if you want those choices in that cabinet. Save a separate `.rpl` to reuse the switches with other cabinet dimensions. **New Raised Panel** resets the working preset. **Open Raised Panel Library** loads a preset, sometimes without opening a window. Open the designer to see it. **Save Raised Panel As** chooses the name and folder. **Save Raised Panel** updates that preset after the first Save As. The designer's exit can prompt for a save.

### Construction views

Each view has a print icon, a close control, and a drawing with a mini cutlist. The section arrows step through existing cabinet sections, including sections that can be empty for the current kind of part. Clicking a piece in the shell views brings its size into the hint line. Status bars can show the overall size, opening size, zoom or mortise depth. Use these views to check dimensions before a full report.

| **View** command | What you can inspect |
| --- | --- |
| **Front/Shell Construction** | Front with the interior visible. Sides, bottom, top or carcass rail, back, front, toe kick, dividers, partitions and shelves. **Next Section** updates the section-dependent list. |
| **Top Construction** | Top projection with sides, stiles, rails, divider positions and the cabinet depth. |
| **Side Construction** | Side projection with the toe-kick notch, side, stile, top and related cuts. |
| **Face Construction** | Face frame with the stiles, rails, mullions and openings. **Next Parts In Section** changes section. **Show Section** filters variable members such as mid rails and partition rails. **Show Complete** lists the whole frame. **Send Face Frame To Cutlist Viewer** puts the frame in the main grid. |
| **Door Construction** | Stiles, rails, panel and any intermediate member. **Upper/Lower Toggle** changes between the area above a partition and the lower area. **Next Section With Doors** steps through the sections. **Show Selected** gives the selected opening. **Show Section** gives its door parts together. **Send Doors To Cutlist Viewer** calculates the cabinet's doors. |
| **Drawer Construction** | Drawer face, box front, back, sides and bottom. **Next Drawer In Section** and **Next Section With Drawers** change the selected drawer. **Show Upper** checks the partition area. **Show Selected** gives one drawer and **Show Section** gives the section's drawers. **Send Drawers To Cutlist Viewer** calculates the cabinet's drawers. |

## Cutting lists, costs and printing

The **Cutlist Editor** is the long report. Press **All** on the main form to calculate the complete cabinet with face frame, cabinet, drawers and doors. **View → Cutlist Editor** shows the current report. The editor accepts typed notes. Use the toolbar to recalculate or select **All**, **Cabinet**, **Face**, **Drawers** or **Doors**, print the report or close the window. In the tested limited mode the subset editor buttons and its **Print** button were grey. A cabinet calculation works even if the master project reports are unavailable.

The **Cutlist Viewer** is the small grid at the bottom of the main form. **Files → Send To Cutlist Viewer** offers **Complete Cutlist**, **Cabinet Cutlist**, **Face Frame Cutlist**, **Drawers Cutlist** and **Doors Cutlist**. The equivalent send buttons in the views are handy while inspecting a piece. The Index says the Viewer keeps the last set sent, so recalculate after edits. The main **All** editor calculation can clear that grid. **Wood Estimator** is another way to populate it and the cost summary together. The tested **Doors** estimator button filled the viewer with the door parts while the editor's **Doors** button was disabled.

To export, calculate the intended report in the editor, then use **Files → Save Cutlist Editor To File**. The default folder is **Xport** and the default complete-list filename is `Complete.txt`. The tested export is headerless CSV with item number, quantity, **length**, **width**, part name, and stock with thickness. The screen orders width before length and shows fractions in inch mode. The exported numbers are decimals. Type a distinct filename for each report. The export is a parts table and does not carry the editor's typed notes or the cabinet recipe. Check the report unit before passing numbers to a spreadsheet or cutting optimiser.

The Index describes additional milling data in the editor. Horizontal grooves for dividers on bottoms, tops and carcass rails are measured from the left. Vertical grooves down cabinet sides and dividers are measured from the top. Drawer-bottom grooves are measured from the bottom edge of the side. Raised-panel milling data lists mortise depth and the length and width slack.

**Tools → Wood Estimator** has **All**, **Cabinet**, **Face**, **Drawers** and **Doors** calculation buttons. Each lists the part, its material, calculated area and part cost, with column totals at the bottom. It also refreshes the main form's **Cost/SqFt Calculator**, which groups by material and thickness and rounds the required area up to whole units according to the Index. This can give a different total from the estimator's sum of individual part areas. Enter labour **Hours** and hourly **Cost**, then click **Job Total** to add labour. With either labour value zero, the total is material only. Stock estimates are based on part area, so allow for nesting, waste and the way your supplier sells stock.

**Files → Print Setup** selects the Windows printer. **Print View Options** has **Zoom**, **Space**, and **Fonts**. The dialog suggests zoom 2.0–2.5 for dot matrix and 3.0–5.0 for laser printers. Choose line spacing for your printer and keep Courier New for the fixed-width reports. **Files → Print Options** lists **Cutlist**, **Cabinet Cutlist**, **Face Frame Cutlist**, **Drawers Cutlist**, **Doors Cutlist**, **Cabinet Construction Views**, **Door/Drawer Construction Views**, and **Cutlist/Cabinet Construction**. The construction group is front/shell, top, side and face. The combined report adds materials, costs and the complete parts list. Individual construction forms print their own view. In the test the construction menu entries were available. Attempting to print a wall brought up **There is no default printer currently selected**. Paper, printer-file and label output were not verified. If a selected printer gives blank pictures or garbled tables, the Index suggests trying another Windows driver for that printer.

## Build a wall project

1. Open **Tools → Project Manager**, choose **File → New Project File**, and enter a **Project Description**. Set **Label** if you have several jobs that need distinct part labels. The default is E.
2. Open **Wall Designer (Vertical Floorplan Layout)** from **Tools** or the Project Manager toolbar. On **Wall**, enter width and height and press **Enter**. Use the wall selector to cycle through walls 1–4. On **Name**, type the wall name and press **Enter**. Set wall dimensions and **Reveal** before adding items. EasyCab refused to change the reveal with a cabinet already on that wall.
3. If needed, enter side clearances in **Holds**. Add appliances or openings that should reserve room as you build from the left. Place decorative free objects last.
4. Click **Cabinet Library Viewer** on the wall toolbar. Double-click a folder, then click a cabinet file. In **Modes**, check **Elevations Off** for lower placement and clear it for upper placement. Close or move library and preview windows out of the way, then click **Place**. Lower cabinets start at the floor and advance across the lower run. Upper placement has a separate run. In the tested project with no reveal applied it began at the wall top.
5. Use the **Project Manager** button on the wall toolbar, then **File → Save Project File As** to save an `.ecp`. **Open Project File** loads it, and the **Wall Designer** button shows the elevations again. Cabinet recipes and previews stay linked. Keep each `.ecf` and its matching `.bmp` at the same location relative to the library root. The program asks you to resave a cabinet in Cabinet Designer if a required preview is missing.

### The Wall Designer tabs

| Tab | Operation |
| --- | --- |
| **Wall** | Select one of four walls. Set width and height, then click **Enter** on a clear wall. The readout under the toolbar gives the wall size and remaining upper and lower runs. |
| **Name** | Write the current wall name and click **Enter**. |
| **Modes** | **Elevations Off** selects the lower run. **WallPaper** chooses a BMP for the current wall, **Background Color** chooses the backdrop, and **Clear** removes the wallpaper/background choices for the project according to the Index. These controls apply directly. |
| **Cabinet** | Change the working cabinet's width, height and depth. **Enter** sends the dimensions to Cabinet Designer. Save there for a new recipe and picture. Select the intended cabinet first and save a fitted variant under its own name if other placements still use the original. |
| **Objects** | **Appliances** opens **Hold & Assignment**. It lists **Doorway**, **Window**, **Refrigerator**, **Walloven**, **Microwave**, **Range**, **Hood**, **Dishwasher**, **Cooktop** and **Space**. Select an item, edit its offered width and height, then press wall **Enter**. In **Object Setting**, choose **From Top** or **From Bottom** for the corresponding advancing run, or **Free** for a measured offset. For free placement, enter the top offset and a horizontal offset with **From Left** or **From Right**. Click the small red exit icon to place the object. The tested window was 36 × 36 inches, 44 inches from the left and 10 inches down from the top. A floor-aligned **Space** worked as a measured blank between units. |
| **Fit** | **To Wall Or Cabinet** and its **Under** threshold offer automatic fitting when the space left is small enough, as described in the Index. **Calculate** divides the available run by the selected number of cabinets. Choose the run in **Modes**, select the count, and press **Enter**. The tested calculation divided 48¼ inches by two and put 24⅛ in the **Cabinet** tab. Press **Enter** there and save the resized cabinet in its designer. |
| **Holds** | Check **Left Wall** or **Right Wall** and enter the corresponding edge hold. **Object Hold** reserves clearance around non-free objects according to the Index. Press **Enter** before placing items. A tested left hold of 3¾ inches reduced both available runs by that amount and started the first cabinet 3¾ inches from the left. |
| **Reveal** | Enter **LowHt**, **UpHt** and **MidHt**, the lower run height, upper run height and gap between them. Press **Enter** on an empty wall. EasyCab displays the top remainder as the reveal and starts elevated placements below it. A wall of 89¼ with 35¼ lower, 35¼ upper and a 10-inch gap displayed an 8¾-inch reveal. |

The wall toolbar also opens **Cabinet Designer**, **Undo Last Operation**, **Replace Cabinet Or Object**, **Cut Cabinet Cutlist**, and **Print This Wall Picture**. Undo removes the last placement, including an object. To replace a cabinet, first click the existing cabinet on the wall, select the new cabinet from the library, then press **Replace** and confirm the named item. For an object, select the corresponding replacement in **Objects**. Select the cabinet on the elevation before clicking **Cut Cabinet Cutlist**. Check the cabinet name in the resulting editor, which can also display the previous list. **Print This Wall Picture** acts on the visible wall. The bundled Index mentions wall bitmaps. Saving a cabinet produces its front BMP. A separate wall bitmap save was not located.

A cabinet removed by Undo leaves the screen and stays off after reopening, but its record is still inside the `.ecp` file. A wall holds at most 18 cabinets and objects ("Wall designer max capacity per wall 18 objects!"). A wall is at most 192 inches wide: 240 becomes 192. The distance boxes in **Object Setting** work only with **Free** chosen. **Modes → Background Color** asks for a bitmap, not a colour. The Project Manager **Label** letter is not saved in the project file. With **Fit → To Wall Or Cabinet** on, placing a cabinet can first ask whether to fit it to the remaining wall.

### Project Manager and master lists

**New Project File** starts with an empty list and description. **Open Project File** and **Save Project File As** handle the file. The toolbar also opens the library, editor and Wall Designer. Clicking a cabinet name in the project list loads it for viewing or editing. The Index states a maximum of 48 cabinets per project.

The **Cutlists** menu contains **Compile From Wall Designer** and **Compile From Cabinet Library**. In library mode, confirm the mode change and double-click each wanted cabinet in the library. The names appear in Project Manager without placing them on elevations. In the tested copy, **Open Project File** and **Save Project File As** were grey in library mode. Choose **Compile From Wall Designer** for saved wall projects. **Labels Off (Compress Cutlist)** groups parts with matching names and dimensions. **Include Door Sizes** controls whether door sizes are included. The menu lists **Master All**, **Master Cabinets**, **Master Faces**, **Master Drawers**, **Master Doors**, **Master Milling Options** and **Master All [Milling Options]**. The Index says these write to the Cutlist Editor. **Master Cabinets** covers the case group. **Master All [Milling Options]** includes both the parts and milling instructions.

The documented **Cutlists → Print Options** commands are **Master All**, **Master Cabinets**, **Master Faces**, **Master Drawers**, **Master Doors**, **Master Milling Options**, **Master Construction Views**, **Master All [Milling Options]** and **Master All [Milling/Construction]**. They send the chosen reports and views to the printer. **Assembly Labels** uses Avery 2160 mini laser labels. The program requires a master cutlist before it can make labels. The master calculation and printing entries were grey in tested limited mode, while the compile-source and compression switches were selectable.

## File and command reference

| File | What to keep or open |
| --- | --- |
| `.ecf` | Editable EasyCab 5.0 cabinet. Open from **Files → Open Cabinet Library** or select it through the library viewer. Contains size, stock and part and construction settings. |
| matching `.bmp` | Cabinet front created when the recipe is saved. Keep it beside the ECF for library viewing and wall layouts. A clipped or obscured canvas can produce a bad preview. Uncover the front and save again. |
| `.rpl` | Reusable raised-panel switches. Load from **Files → Open Raised Panel Library**. The cabinet supplies the opening dimensions and offsets. |
| `.ecp` | Project with wall geometry, names, placement data and references to library files. Open from Project Manager. Keep referenced wall graphics under the installation's `Graphics` and `Graphics\WallPaper` folders if used. |
| `.txt` | Cutting-list export from the current Cutlist Editor. Open it in a text editor or spreadsheet as CSV. |
| `.cab` | Older cabinet recipe. **Tools → Cabinet File Conversion** opens a utility whose dialog names versions 4.0.6 to 4.0.8 as input and 5.0 ECF as output. Click **Open** there to pick a legacy file. Conversion was not tested with an authentic file from those releases. Other versions are unverified. |
| `.dat` templates and settings | `Newcab.dat` and `Newpanel.dat` supply the initial cabinet and panel settings. `Dims.dat`, `IncParts.dat` and `CabParts.dat` name parameters and part groups. Keep them with the installed program alongside `Wood.dat`, `Standard.dat` and `Printopt.dat`. |

**Files** contains cabinet and panel New, Open and Save commands, cutlist export, printer and Viewer commands, and **Exit Easycab**. **View** contains the six construction views, **Cutlist Editor** and **Fraction Table**. **Tools** opens the designers, Project Manager, Cabinet Library Viewer, Wood Estimator, unit and cut settings, and the conversion utility. **Delete Selected Cabinet** acts on the selected library cabinet. Check the selected folder and file before using it. Renaming or deleting a cabinet that a saved wall uses can break its project link. **Delete From Wood Listing Index** acts on the selected stock entry.

**Tools → Enable Information Index** enables contextual help. **Help → Read Me First (EasyTutor)** opens the maker's introductory material. **Information Index** opens the manual, which you can scroll, open at a topic or print with **Print Index**. **Exit Index** closes it. The remaining Help groups link to Tools, materials and dimensions, Cabinet Editing, Cutlist Viewer, Cabinet Style and Options, the designers and six construction views, Cutlist Editor, costs, sectional sizes, and printer and number-format problems. **About Easycab** gives program information. If a valid-looking decimal such as `0.5` raises a floating-point error, use a period for the Windows regional decimal symbol, as directed in **Help → Problems**.
