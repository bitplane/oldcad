# Using Sierra LandDesigner 3D 7.0 (Windows 95/98, 2000)

[![A nursery yard](pictures/sierra-landdesigner.png)](https://youtu.be/GDJhCcw0s-Q)

Sierra LandDesigner 3D (also sold as Sierra Custom LandDesigner 3D) is a garden and landscape planner from Sierra On-Line's SierraHome line. You draw the lot, house, paving, fences, beds, plants and irrigation on a flat plan, then walk round the result in 3D. Its credits name Barbary Brunner (executive producer), Fred Shean (director of engineering), Tyler McKenzie (senior producer), Leigh Allen (lead designer) and David Elliott (lead engineer), among many others; the full list is under **Help > Credits**.

Where this guide says, the fact comes from the program's own help file (`SIERRA3DL.HLP`), its printed-manual PDF (`Manual.pdf` on disc 1) or text on its screens, and may behave differently in practice. Everything else describes what the program does when run.

There's a [film of drawing a nursery yard](https://youtu.be/GDJhCcw0s-Q) in it.

## Getting it running

- **Use a real Windows 98, for example in an emulator.** Under Wine 11 the program starts and saves, but the Start/Site/Design/Finish tabs and the object toolbar along the bottom are not drawn, so you cannot design anything.
- A setup that works: Windows 98 SE in QEMU (`qemu-system-i386 -machine pc,accel=tcg -cpu pentium2 -m 256 -vga cirrus`), disc 1 as the CD drive, display set to High Color, 1024 x 768.
- Install from disc 1 with `s3dl\Setup.exe`. It goes to `C:\Sierra\Land3D`; the program is `ld3d.exe`. No serial number is asked for. At the registration window choose **Register Later**. The Indeo video codec offered at the end is optional. Leave the CD in.
- On first start a note about 3D hardware acceleration appears; press **OK**.

## The screen

**Opening screen:** **Start a New Design** (also what Enter does), **Designer Gardens Library** (sample gardens), **Open a Saved Design**, **Open Most Recent...**, **Help**, **Quit**. Before a design is open the menu bar has only File, Edit, Features and Help.

With a design open, from top to bottom:

1. **Menu bar:** File, Edit, Features, View, Design Guide, Help.
2. **Step-by-step tabs:** **Start**, **Site**, **Design**, **Finish**, and a **Design Guide** button. They are the suggested order of work; you may jump between them at any time.
3. **Sub-tabs** of the current step. Site: Lot, House, Slope, Symbols, Roads/Driveway. Design: Hardscape, Structures, Plants, Gardens, Irrigation, Dynamic F/X.
4. A green **wizard bar** where a wizard is running: its title, the step number, **Back**, and **Next** or **Done**.
5. Left panel: **Guide** (advice for the current step and a **Tutorial** button) and **Mini View** (controls described under *Mini View*).
6. Main area: the **3D** and **Top** tabs, then in Top view zoom in, zoom out, **Visible Layers**, **Note**, **Ruler** (tape measure) and **Drag Select**.
7. **Object toolbar** at the bottom: **Search Plants** and **Objects** buttons, a strip of category menu buttons, a row of thumbnails (with **More** when they do not all fit), and the **Draw Type** button at the far right.

The square in Top view is the ground, 100 ft by 100 ft in a new design. The compass at its lower right shows north; the red camera marks where the 3D view is taken from.

## A first garden, from start to finish

Give the program a few seconds after each click; it is slow to redraw, and an old or emulated machine can take half a minute to change tabs.

1. Start the program and click **Start a New Design**. The Lot Wizard (or a welcome page) appears.
2. Click the **Design** tab. The **Hardscape** sub-tab opens with the empty square plan.
3. **A patio.** At the bottom, click the second category button (it names the current group, such as *Fences*) and choose **Patios**. Click the first patio picture: it gets a green frame and the **Draw Type** button at the far right shows a rectangle. In the lower left of the lot, hold the mouse button and drag from one corner of the patio to the opposite one.
4. **A fence.** Click the second category button again and choose **Fences**; the third button reads *Metal*. Click the fourth picture (an iron fence). In the upper part of the plan, click where the fence starts, click at the corner, and **double-click** where it ends.
5. **Change the fence height.** Double-click the fence, on the line itself and away from the diamond handles. The **Spec Sheet** opens. Double-click in the **Height** box, select everything in it, type `4'` and click **OK**. (With metric units on, this reads `1.219m` next time.)
6. **Plants.** Click the **Plants** sub-tab. Drag a picture from the bottom toolbar into the plan and let go. Drag a second one somewhere else. Some small annuals show as little more than a dot.
7. **A label.** Click the yellow **Note** button above the plan. Click the spot you want to point at, then double-click where the label should go. A yellow label reading *Notes* appears. Double-click it, replace the word in the **Text** box with your own, and click **OK**.
8. **Save.** Press **Ctrl+S** (or **File > Save**). The **Save As** dialog opens in the `Designs` folder with the name *Design1*. Type `garden1` and press Enter. The title bar now reads *garden1*.
9. **Quit and come back.** Choose **File > Exit**, start the program again, click **Open a Saved Design**, type `garden1` and press Enter. The design opens on the same tab you saved it from, with everything in place.
10. Click the **3D** tab above the plan and wait. Drag in the picture to walk round your garden; click **Top** to go back to the plan.

## Menus

Unavailable items are greyed. Alt plus the underlined letter opens a menu.

### File

| item | what it does |
|---|---|
| **New** (Ctrl+N) | new design. If the current one has changed it asks *Save changes to …?* Yes / No / Cancel. The new design usually opens on the Lot Wizard |
| **Open...** (Ctrl+O) | open a `.3dl` design |
| **Open Designer Gardens...** | open a supplied sample design |
| **Save** (Ctrl+S), **Save As...** | save the design |
| **Save as Sample File...** | keep the design as a starting point; it is then listed under **My Samples** in the sample dialog |
| **Mail this Design...** | send the design as an attachment through a MAPI e-mail program |
| **Export Bitmap...** | save the 3D view as a BMP; enabled only in 3D view |
| **Print...** (Ctrl+P), **Print Preview**, **Print Setup...** | see *Printing* |
| recent files, **Exit** | |

If a keyboard shortcut such as Ctrl+O does nothing, use the menu with the mouse.

### Edit

**Undo** (Ctrl+Z, repeatable; there is no Redo), **Cut** (Ctrl+X), **Copy** (Ctrl+C), **Paste** (Ctrl+V), **Delete** (Del), **Select All** (Ctrl+A), **Select None**, **Drag Select**, **Group Objects**, **UnGroup Objects**, **Lock Selected In Place** (and the matching unlock item), **Clear Your Object Bar**, **Options...**.

### Features

| item | what it does |
|---|---|
| **Add your own Objects...** | make a flat stand-up object from a BMP or JPG picture that turns to face the viewer; you mask off the parts to hide |
| **Add your own Materials...** | turn a BMP picture into a material, filed under **My Materials > Custom Materials** |
| **Material Painter...** | recolour a material template into your own material |
| **Wizards** | Interview, Lot, House, Slope, Irrigation, Garden Bed |
| **Render** | **Render This View...**, **Render Recorded Snapshots...** |
| **Recorder Control** | **Walkthrough...**, **Snapshot...**, **Virtual Tour...** |
| **Dynamic F/X** | **Shadow Caster**, **Growth Over Time**, **Seasonal Change** |
| **Design Review**, **Shopping List...**, **Resources...** | see *Finish*; Resources is a list of outside sources of help and supplies |

The **Interview Wizard** asks about your zone, climate, soil and whether you want common or Latin plant names; the answers become your defaults until you run it again.

### View, Design Guide, Help

- **View:** **2D View**, **3D View**, **Zoom** (Zoom In, Zoom Out, Zoom to Lot Size), **Search Options** (Plant Search..., Object Search...). *Zoom to Lot Size* brings the whole lot back.
- **Design Guide:** the built-in gardening book. **Contents**, **Search...**, and eight chapters: Ideas, Design, Preparing, Building, Selecting Plants, Planting Techniques, Tools, Materials.
- **Help:** **Contents**, **Credits**, **About...**, **Version...**.

Before a design is open the menus are shorter: File has New, Open, Open Sample... and Exit; Features has Options..., Cartoon Color Mode and Plant Finder; Help adds Guided Tour, Tips & Tricks and Using Help.

### Right-click menus

- **In the plan:** *Object Specs* (Enter), **Group Objects**, **UnGroup Objects**, **Plant Labels...**, **Select Object** (picks something lying under another object). With several objects selected, a right-click lists them with tick marks so you can untick one.
- **On an inner "Pull" handle:** **Split** (add a point), **Join** (remove a point), **Change curve/line**.
- **In the 3D view:** switch between **Mouse WalkAbout** and **Mouse Edits Objects**. **On your own object bar:** Remove This Object, Clear Your Object Bar.

## Start

The **Start** tab has a welcome page with a **Getting Started** button and the **Interview** wizard.

## Site

### Lot Wizard (3 steps)

1. **Set scene size:** type **Width** and **Depth** (5 ft to 1000 ft, or 2 m to 300 m). Make it at least a tenth larger than your real lot so the 3D scene does not stop abruptly. **Change 3D Ground...** opens the Material Picker (Colors, Fabric, Ground Cover, Metal, Stone, Tile, Wall Cover, Water, Wood, Other, My Materials; with Search Materials, Add Materials..., Material Painter...). **Change 3D Backdrop...** picks the distant scenery, or your own bitmap. Press **Next**.
2. **Create property lines:** choose a lot shape from the toolbar and put it in the plan. It appears as a dashed outline with diamond handles at corners and mid-sides, triangles to stretch and a dot to rotate. **Next**.
3. **Set North:** drag the black dot on the compass to turn north, then **Done**. Shadows depend on this.

### House Wizard (7 steps)

1. **Choose a template:** square, L, T or a fourth footprint, a custom shape, or **Use a finished sample home**. (With a custom shape or sample home you skip to step 4.)
2. **Dimensions:** the length of each side (for the square 45 ft by 30 ft to begin with), with **Rotate** and **Flip** buttons.
3. **Attributes:** **Roof Type** Gable / Hip / Flat, **Roof Slope** slider, **Roof Overhang** Yes/No, **Number of Stories** 1/2/3, and **Wall**, **Roof** and **Trim Material...**.
4. **Adding house blocks:** add further wings from the **House Block** bar.
5. **Windows and doors:** you are now in 3D; take items from the bar (Doors > Entry > Single, **More**, and so on) and place them on the walls. **Mouse Moves Objects** / **Mouse WalkAbout** decides what dragging does; the Mini View shows the camera on a circular track round the house.
6. **Other details:** parts such as chimneys.
7. **Place house on your lot**, then **Done**.

Leaving before step 4 throws the house away; the program warns: *If you leave the House Wizard now, no house will be created.* Double-click a finished house to come back to it.

### Slope Wizard (2 steps)

1. **Cross section:** set **Maximum Ground Height**, then a height for each of the four sides of the lot, as seen from the south looking north. Raising one side lowers the opposite one, because the ground tilts about the middle: with a 20 ft maximum and sides at 10 ft, typing 16 ft at the top turns the bottom into 4 ft. **Reset Tilt** flattens it. **Advanced** shows a side profile whose middle point you can drag to bend the slope, with a button to choose the direction and **Reset Profile**.
2. **Fine detail:** **Terrain > Mounds & Holes** offers six shapes, three of which you draw yourself. Click a shape, click the plan; resize with the triangles and turn with the dot. **Done** goes on to Symbols.

Mounds and holes are hidden in Top view unless **Visible Layers > Slope Detail** is ticked.

### Symbols

Markers for the things to plan around: wind, noise, good and bad views, sun, water, utilities (marker lines such as a **Gas Line**) and so on. Drag an icon from **Lot > Utilities** into the plan. They never appear in 3D, and **Visible Layers > Utilities and Symbols** hides them.

### Roads/Driveway

**Lot > Pavement > Roads** (or Driveways, from the menu button) offers paving surfaces. Drag one into the plan and you get a rectangle of that surface with two rings of handles: the outer triangles resize it, the inner ones reshape it. For any other outline, click the thumbnail, choose a shape under **Draw Type**, and draw. Paving is a texture on the ground.

## Drawing and placing: the rules for everything

**The object toolbar.** The strip of category buttons is a set of nested menus: a group, then a kind, sometimes a sub-kind (*Hardscape ▸ Fences ▸ Metal*; *Plants ▸ Annual ▸ Generic Shapes*). Thumbnails with a small pencil are shapes you draw yourself. **More** shows the rest of a long row.

**Single objects** (plants, furniture, sprinklers, symbols, ready-made shapes): drag the thumbnail into the plan and let go. Plants can also be placed by clicking the thumbnail and then the plan; some things, sprinklers among them, only respond to dragging.

**Lines** (fences, walls, edging, pipes): click the thumbnail, then **Draw Type** if you want a different tool. **Multi-line**: click each point and double-click the last (Enter, Esc or Backspace are also said to end it). **Single line**: two clicks. **Curved line**: each click adds an arc.

**Areas** (patios, decks, paths, pools, lawns, paving): pick the object, then **Draw Type**. From the top: **rectangle**, **polygon**, **circle**, **free form** and a fifth tool that draws through points. Rectangle and circle are drawn by dragging; polygon and free form by clicking points and double-clicking to close. Free form makes a smooth closed curve through your clicks. At least three points are needed; otherwise the program says *Please enter at least 3 points before closing the curve* and switches the tool off, so pick the object again. While you draw, the length of the current side is shown at the pointer.

Watch the **Draw Type** button: while it shows a tool, the next click or drag in the plan draws; when it reads *None* you are back to selecting. A tool sometimes stays on after use and starts another object where you did not want one; undo with Ctrl+Z. A line already begun is finished with a double-click (the program's on-screen guide also gives right-click and Enter); do not count on Esc.

### Selecting and changing

- Click to select. Shift-click adds to the selection; **Drag Select** takes everything in a box.
- **Move:** drag the object (the pointer shows *Move*). Arrow keys nudge it.
- **Resize:** drag one of the outer triangles. A plant keeps its proportions, and its current size is shown while you drag.
- **Rotate:** drag the round dot below the object.
- **Reshape** a drawn object: the inner handles either **Stretch** (move a corner) or **Pull** (move a side or curve). Right-click a Pull handle to add or remove points.
- **Copy:** select, **Ctrl+C**, **Ctrl+V**, then drag the copy away; it keeps size, colours and materials.
- **Delete:** the Del key removes at once, without asking. **Ctrl+Z** brings it back.
- **Group Objects** makes several things move as one; **UnGroup Objects** frees them. **Lock Selected In Place** stops accidental moves.
- To reach a small thing under a large one, right-click and use **Select Object**, or zoom in.

### Spec Sheets

Double-click an object (or right-click and take the specs item) to open its sheet. Tabs, as they apply:

- **Basics:** name and exact dimensions (a fence has Length, Depth, Height and **Height Above Ground**, the height of its underside), **Replace With...**, **Lock Size**, **Lock Size & Location**; areas also show Perimeter, Area, **Materials** and **Lock Materials**. To put one material on another part, drag from one material panel to the other.
- **Preview:** the object in 3D; drag to turn it, or tick **Spin**. Not for plants.
- **Personal Notes:** your own remarks, which also appear in the Shopping List.
- **Info:** more about the object.
- **Price:** Low / Medium / High installed prices or **Yours**, the unit, **Add to the shopping list** and the total.

Click **OK** with the mouse; pressing Enter in a size box does not close the sheet. Sizes can be typed as `4'` or `87' 6"` (metres when metric units are on).

When you place a small thing on a larger one it is set on top of it, but it does not follow if you later change the lower object's height; correct its **Height Above Ground**.

## Design

### Hardscape

Decks, Edging, Fences, Gates, Paths, Patios, Pavement, Railings, Raised Beds, Rocks, Stairs, Walls and Water (with Pools). Pick the kind from the second category button.

A deck made in Sierra's **3D Deck** can be brought in: in 3D Deck use *File > Export Deck Design*; it then appears among the deck categories here.

### Structures, and other objects

Buildings, furniture and decorations come from the **Structures** sub-tab and are placed like any single object. The **Objects** button under **Search** opens the Object Search: type a word or part of one (`sprink`), narrow with **Advanced Options**, press **Search Now**, and add what you want to your own object bar.

### Plants

Drag plants from the toolbar. *Generic Shapes* are placeholders for a size and form; replace them later with real species by double-clicking and using **Replace With**.

**Search Plants** opens the plant database (4666 plants). Search by name, or combine Type, Shape, Height, Usage, Sunlight, Flower Color, Bloom Season, Plant Features, Zone, Soil, Deciduous / Evergreen and **Show Custom Plants**; **Clear Search Items** starts again. Sort by common or botanical name, tick the plants and press **Add** to put them on **Your Object Bar**. **View Plant Info** shows a photograph, a description, attributes, a button that speaks the name, and **Prev / Next Plant**.

**Add Custom Plant...** adds your own: a common name, the nearest **Type** and **Shape** (these decide how it looks in 3D), optional details, and a picture chosen with **Browse**.

**Visible Layers > Plant Labels** writes each plant's name in the plan; the right-click **Plant Labels...** sets how they look. Labels of closely set plants print over one another.

### Gardens: the Garden Bed Wizard (4 steps)

1. **Choose a bed:** drag a ready shape from **Beds** into the plan, or take the first thumbnail (with the pencil) and draw your own with a **Draw Type**.
2. **Choose your plantings:** drag clusters from **Clusters ▸ Top Picks** into the bed.
3. **Add/change plants:** drag single plants in. A cluster is a group: select it and use **Edit > UnGroup Objects** to change or delete plants one at a time, then regroup with **Group Objects**.
4. **Edging:** choose from **Edgings**, pick a **Draw Type** and draw round the bed; stop with the right mouse button or Enter.

**Done** moves on to Irrigation.

### Irrigation: the Irrigation Wizard (4 steps)

1. **Choosing a system:** an explanation of sprinklers and drip. **Next**.
2. **Place sprinklers:** drag heads from **Lot ▸ Irrigation ▸ Sprinklers**: square, quarter, half, three-quarter, full-circle and wedge patterns. Each is drawn with blue lines showing its coverage. Aim for every spot to be reached by two heads: quarter circles in corners, half circles along sides, full circles down the middle. **Visible Layers > Sprinkler Coverage** turns the coverage off.
3. **Place pipes and valves:** from **Pipes**, drag in a valve; to lay pipe click a pipe thumbnail, click along the route and double-click to end. Put plants with the same water needs on one circuit, and keep the heads of a circuit to one type and to no more than 75% of the available flow (the program's advice).
4. **Drip irrigation:** from **Drip**, two sizes of drip line and several emitters and a bubbler. Draw the line round the plants, then put emitters along it. **Done**.

### Dynamic F/X

Choose **Design > Dynamic F/X**, stay in Top view and click the **Mini View** tab. The object toolbar is not shown here. The panel has:

- **Cast Shadows:** **Date**, **Time**, **Latitude** (38 to begin with); **Animate Shadows** with a Slow–Fast slider and **One Day** / **One Year** buttons. Set the compass first. The Shadow Caster works only in Top view.
- **Growth Over Time:** type the number of **Years** and press **Age Plants**; **Reset Age** goes back. Drawing can be slow. How fast plants grow is set in Options.
- **Seasons:** a slider through Spring, Summer, Fall and Winter. The effect is seen in 3D.
- **Draft Mode** tick box.

## Views and tools

- **Top / 3D** tabs, or the View menu.
- **Zoom in:** click the tool and drag a box. **Zoom out:** click the other. **View > Zoom > Zoom to Lot Size** restores.
- **Visible Layers:** ticked items are shown: **Foliage** (off: plants become circles, much faster), **Slope Detail**, **Utilities and Symbols**, **Sprinkler Coverage**, **Plant Labels**, **Your Notes**. At first Slope Detail and Plant Labels are off. The ticks are saved with the design, but after opening a file a note or a mound can be drawn although its layer is unticked.
- **Note:** click the tool, click the point to be labelled, then double-click where the label goes. Double-click the label for **Text and Background Properties**: Font, style, Size, Strikeout, Underline, Color, Script, the **Text**, **Show Arrowhead**, **Draw Border**, **Background Color**. If you delete all the text, the label turns into a tape measure showing the length of its line.
- **Ruler:** click the tool, then click the two ends; a line appears with its length in the middle. Drag the line to move it, drag an end to change it, Del removes it, double-click the label to change its look.
- **Camera:** the red icon in Top view is your eye for 3D. Drag it to move; turn it with its dot.

### 3D view

Opening it can take most of a minute on a slow machine. Drag in the picture to walk; with **Shift** you step sideways, with **Ctrl** you change height. The bar offers **3D Photo**, **View** (helicopter for overhead, person for eye level), move arrows, **Height** (5 ft at eye level, 60 ft from the helicopter) and **Tilt**. Symbols do not show.

To change the ground or sky scenery later, use **Edit > Options > View**.

### 3D Photo (a high-quality rendering)

**3D Photo** (or **Features > Render**) opens **Render 3D View**: **Date**, **Time**, **Camera Lights**, **Rendered Image Size** (160x120 up to 1024x768, or custom), **Anti-Alias**, then **Start** (which becomes **Stop** and shows *Percent Complete*), **Save**, **Cancel**, **Recorder Options**. It is slow: from minutes to hours, so try a small size first. On Cancel it asks whether to save the picture.

### Snapshots, walkthroughs, virtual tour

**Features > Recorder Control** opens **Recorder Options**, with three tabs.

- **Walkthroughs:** go to the starting spot in 3D, press **Record**, move about, press **Stop**, type a name and **Save**. Pick one from the list to **Play** or **Delete**. It records your speed as well as your path.
- **Snapshots:** remembered viewpoints: **Take Snapshot**, name it; later select it and **Go to View**. **Features > Render > Render Recorded Snapshots...** renders them.
- **Virtual Tour:** **Share a Design**, type the other computer's IP address and **Connect**; both need the program running.

**Render 3D photo quality** in the same window starts a rendering.

## Finish

The **Finish** tab has three sub-tabs.

### Design Review

The left panel gets a **Problems** tab: open it and press **Review All**. Click a problem in the list and the objects concerned are highlighted red in the plan; **Hide Pointers** removes the highlighting. What is checked is chosen in **Edit > Options > Design Review**: trees too close to the house; plants shaded by other plants; evergreens blocking sun on the south side; driveway or path too narrow; whether irrigation exists; plants hardy in your zone; plants too close together; generic placeholder plants; deck or shed too close to the lot line; deck railing; size of lawn; and more further down the list.

### Shopping List

Also **Features > Shopping List...**. Columns: **Name, Size, Quantity, Unit Price, Subtotal, Notes**, grouped by category, with a **Total cost**. **Expand / Collapse All Categories**; drag a column edge to widen it.

- An item is listed when its Spec Sheet's **Price** tab has **Add to the shopping list** ticked; **Options > Program > Show All on Shopping List** lists everything that has a price.
- **Export Spreadsheet** writes a tab-separated text file (by default into `Designs`). It can take a minute. The export may give areas in square feet even when the list shows square metres.
- **Print...** asks for a title, which columns, **Merge Similar Items**, font size and orientation.

### Printing

You need a printer installed in Windows; without one the program says *Before you can print, you need to install a printer.* **File > Print...** (Ctrl+P) opens the ordinary Windows print dialog (printer, page range, copies, **Print to file**), and prints the Top or 3D view, whichever is active. The help also describes a print-options step with a title, a **scale** for the plan, optional **Scale** and **Ruler** marks and **Hide Area Fills** (outlines only, good for black and white). **Finish > Print Plans** offers the Top view, the 3D view, or the list of plants and materials. **Print Preview** and **Print Setup...** are on the File menu.

## Files and getting work out

| what | how | notes |
|---|---|---|
| design, `.3dl` | Save / Save As | the only design format. Binary; near the start it holds the text `BTW Landscape File`. Saved by default in the `Designs` folder of the program |
| picture of the 3D view, `.bmp` | File > Export Bitmap..., only in 3D view | types *16-bit image* and *8-bit image*. The "16-bit" one is in fact a 24-bit BMP, about 804 x 517 and 1.2 MB, too big to share a floppy with much else |
| shopping list, `.txt` | Shopping List > Export Spreadsheet | tab-separated |
| 3D Photo | 3D Photo > Save | rendered picture |

- The top view cannot be exported as a picture; print it, or take a screen capture.
- A design opens again on the step where it was saved. The File menu lists the last four files.
- You can type a full path in the Save and Open boxes, for example `A:\garden1` for a floppy.
- **Mail this Design...** attaches the `.3dl`; the recipient needs the program.

### Sample designs

**Designer Gardens Library** on the opening screen (or **File > Open Designer Gardens...**) has finished landscapes and garden beds to open and adapt; your own, saved with **Save as Sample File...**, are under **My Samples**.

## Settings: Edit > Options

**View tab**

- **Scene Lighting:** dim to bright in 3D.
- **Quality of scene:** *Full light, all materials* (slowest), *Minimal light, all materials*, *Full light, no materials* (fastest).
- **Use 3D Hardware Acceleration if available**; **Display 3D ground beyond site boundary**.
- **Change 3D Ground / Backdrop**.
- **2D View:** **Display Grid**, **Display Metric Units**, **Hide Area Fills**, **Enforce minimum and maximum sizes**, **2D Grid Spacing** (10 ft, **Default** restores it), **Plant Labels...**.
- **When I take a 3D Photo:** depth-of-field blur; time-of-day shading.

**Program tab:** how fast plants grow in your area (Slow – Average – Fast); **Hide plant photo insets in object bar** (faster); **Show All on Shopping List**; **Walkthrough Sound** (ambient wave, footsteps, percussion, music and others) with **Audition**; **Program Sounds**.

**Design Review tab:** the checks listed above.

Settings such as metric units stay as you left them the next time you start.

## Help inside the program

**F1** or **Help > Contents** for the help file; **Design Guide** for the gardening book; **Tutorial** in the Guide panel for video lessons; blue underlined links in the Guide panel open the matching pages.

## Traps

- **Del removes at once.** Ctrl+Z restores; keep pressing and it also undoes the drawing itself. There is no Redo.
- **Nothing drawn, no tabs:** you are probably running it under Wine. Use real Windows.
- **A click did nothing:** wait; then check that the picture you clicked in the object toolbar has its green frame.
- **A double-click did not open the Spec Sheet:** you were on a handle. Move off it, along the object.
- **A second fence or line appeared:** the drawing tool was still on. Ctrl+Z.
- **A sprinkler will not place by clicking:** drag it in.
- **Mounds and holes are invisible:** tick **Visible Layers > Slope Detail**.
- **House gone:** you left the House Wizard before step 4.
- **The plan is slow:** turn off **Foliage** in Visible Layers.
- **Enter** on the opening screen starts a new design; in a Spec Sheet size box it may not close the sheet, so click OK.
