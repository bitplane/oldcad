# Using LandScape 1.0 (Amiga, 1991)

[![A front yard with roses and trees](pictures/landscape-amiga.png)](https://youtu.be/BclGhEaOj0w)

LandScape is Steve Goddard's garden designer for the Amiga. You draw a flat site plan with lawns, footpaths, earth and plants, then choose a viewpoint and let LandScape draw a stylised perspective. Save the plan as **Data** before you start the perspective. Drawing the perspective ends the editing session.

The commands and examples below were checked in LandScape V1.0 on an emulated Amiga 1200 with Kickstart and Workbench 3.1 in PAL mode. The supplied `LandScape.docs` gives the approximate plant heights and describes the renderer. The supplied `LandScape.release_notes` records the author's known drawing problems. This version has no in-program help.

There's a [film of drawing a front yard](https://youtu.be/BclGhEaOj0w) in it.

## Installation and controls

Keep the `LandScape` executable and its `LandScape.info` icon together. It needs `arp.library` in `LIBS:`. If the system already has that library, try it as installed. Otherwise open an AmigaDOS Shell, change to the LandScape drawer, and copy in the supplied library. Substitute your actual volume and drawer for `Work:LandScape`.

```text
CD Work:LandScape
COPY arp.library LIBS:
LandScape
```

From Workbench, open that drawer and double-click the LandScape icon. The title reads **LandScape V1.0 by Steve Goddard**. The black area is the plan. A Shell launch shows an error message in the Shell when LandScape reports a problem. The author's documentation says a Workbench launch uses a beep and screen flash instead. A PAL screen was tested. The documentation describes limited testing of NTSC mode by the author.

The distribution's `InstallLibrary` script checks for `arp.library` and offers to replace a copy it finds. Its Workbench icon expects `C:Xicon`. The accompanying `LandScape.docs` icon expects `C:MuchMore`. You can read the text with a Shell command such as `TYPE LandScape.docs`. LandScape uses Amiga fast floating-point math. The tested system included `mathtrans.library` in `LIBS:`, and the author states that a hardware FPU is unnecessary.

Hold the right mouse button to open the menu bar, move onto a heading and then an item, and release on the item. For a submenu, keep holding the button while you move sideways into it. Left-click gadgets and positions in the plan. Every shortcut below uses the **right Amiga** key, the logo key to the right of the space bar. Check the right Amiga mapping in your emulator if the shortcuts have no effect.

The overlapping rectangles at the upper right are the screen-depth gadget. Click it to put LandScape behind Workbench when both screens are open. Use the Workbench depth gadget to bring LandScape to the front again. Switching screens leaves the plan or the active viewpoint in place.

## Start a garden

1. Choose **Edit → Boundary** or press right Amiga+B. **Boundary** is the first editing command available. The **Screen Resolution is** requester asks how much real ground the whole drawing area represents.
2. Set the scale before placing the boundary. On a PAL screen it starts at **640 cms across (x)** by **246 cms down (y)**, or 1 cm per drawing pixel. Use the small up and down arrows, or click a number, erase it, type the replacement and press Return. The fields are linked. An entry of 1280 across sets 492 down, or 2 cm per pixel. An entry of 500 down gives 1300 across. Small arrow changes can round to the same displayed value in the other field. The finest scale is 1 cm per pixel: a width typed below 640 goes back to 640. Click **OK** to take the scale and start the outline.
3. Put the crosshair at the first corner of the boundary and left-click. Move and click once at each further corner. A line is drawn between each pair. Click the first corner again to close the outline. The manual gives a closure tolerance of about five drawing pixels, but clicking exactly at the first corner makes the measurement origin agree with that corner.
4. The white outline stays visible in the plan and in viewpoint setup. The other editing commands become available and **Boundary** is disabled. To replace the boundary or change the scale after drawing it, use **Project → New** and start a fresh plan.

The scale is for the entire black drawing area. Leave enough margin to place the boundary and enough real ground for the plants. A 5 m tree is sizeable at the default scale. The editor uses one screenful and the units are centimetres. The title bar shows distances in the plane of the ground, with X increasing right and Y increasing down. On a fresh start the first boundary position is measured from the upper-left of the drawing area. After **New**, the first-position readout can still refer to the old origin until you close the new boundary. As you enter the next corner of an outline, the numbers are the offsets from the preceding corner. In the finished plan the position readout uses the exact boundary closing click as its origin, including a nearby click accepted by the closure tolerance.

The boundary frames the view when you render. It is invisible in the finished picture and supplies no fill. Keep the areas and positions of plants inside the boundary. The author reports that the editor permits entries outside and that some can cause drawing to fail. A lawn drawn partly outside was rendered whole, not cut off at the boundary, in an overhead view.

## Lay out earth, lawns and paths

| Edit item | Right Amiga | Outline on the plan | In the perspective |
|---|---|---|---|
| Boundary | B | White | Frames the garden |
| Earth | E | Brown | Bottom ground surface |
| Lawn | L | Green | Over earth |
| Footpath | F | Grey | Over earth and lawn |
| Plant | P | Green plant symbol | Over the ground surfaces |

Choose **Earth**, **Lawn** or **Footpath**, click each polygon corner with the left button, and click back at the start to close. Use the title-bar offsets to make straight horizontal and vertical sides or to space the points by known distances. Menus become inactive during an unfinished outline. Escape and a plain right click leave it active. Close it to regain the menus, then select and delete the unwanted area if necessary.

The perspective orders the fills by type, even if you draw the path first and add earth last. Leave a gap in the lawn where you want a flower bed to show through. For a bed in the middle, draw the earth beneath the whole area, then make the lawn in two adjoining polygons with half the bed's outline cut out of each. A bed whose earth sits entirely under unbroken lawn is hidden in the finished view. Areas of the same type can overlap and appear to merge. They remain separate objects in the plan.

There are no curve tools. Approximate a rounded bed with short sides. The manual gives a limit of about 250 points per area and suggests breaking complex outlines into simpler polygons. The program closes the outline by itself after the 251st point, and ignores later clicks. A path is an area too. Draw both sides of the path and close across its ends.

## Put in plants

1. Choose **Edit → Plant** or press right Amiga+P. The requester says **Select a plant type and then a sub type.** Click **Tree**, **Non-Flowering** or **Flowering**. The selected option is red.
2. Click the subtype. For **Flowering**, also click **Red**, **Orange**, **Yellow**, **Blue** or **Multi**. The manual says **Multi** chooses one of the four colours for each bloom.
3. Click **OK**. The pointer becomes a planting symbol with a white hotspot. Put the hotspot on the desired spot and left-click. Each click places another copy of the active plant. The size and flower colour are stored with each plant even though the plan symbol has a fixed size and flowering symbols look alike.
4. Invoke **Plant** again to choose another kind or choose a different menu command, such as **Project → Select**, to leave planting mode. Escape and a plain right click leave planting active. In the Plant requester itself they leave the requester open, which has only **OK**. Saving also leaves the planting pointer active when you return to the plan.

| Group | Choices and approximate finished heights |
|---|---|
| Tree | **Dwarf Deciduous** 1 m, **Small Deciduous** 2 m, **Medium Deciduous** 5 m |
| Tree | **Dwarf Fir** 1 m, **Small Fir** 2 m, **Medium Fir** 5 m |
| Non-Flowering | **Small Plant** 10 cm, **Medium Plant** 60 cm, **Large Plant** 150 cm |
| Non-Flowering | **Small Hedge** 75 cm, **Medium Hedge** 150 cm |
| Flowering | **Small Flower** 10 cm, **Medium Flower** 60 cm, **Rose** 60 cm |

The heights are the author's estimates. Use the title-bar coordinates for spacing, especially for hedge elements. The spacing that makes the plan symbols touch may leave gaps in the rendered hedge. Keep distinct plants at distinct positions if you want to be able to select each one. You can plant on the path, so check the hotspot before clicking.

## Inspect, change and clear the plan

| Project item | Right Amiga | What it does |
|---|---|---|
| About | A | Identifies Steve Goddard. Click **OK** to dismiss it. |
| New | N | **YES** at **Are you sure ?** clears the plan and makes **Boundary** available again. **NO** keeps the plan. |
| Open | O | Opens an editable LandScape Data file into the empty editor. Save and use **New** first if a plan is already open. |
| Save → IFF | | Saves the current editor screen as an IFF bitmap. |
| Save → Data | | Saves the editable garden. |
| What is | W | Describes the selected object. Click **OK** to dismiss it. |
| Select | S | Lets you pick an object for inspection or deletion. |
| Delete | | Removes the selected object after **YES**. **NO** keeps it. |
| Quit | Q | In the editor, **YES** at **Are you sure ?** exits. **NO** keeps the plan open. |

Choose **Select** to get a question mark and small arrow. Aim the arrow at an area **corner** or the base of a plant and left-click. LandScape picks the nearest eligible corner or base, even if you click far away or on the edge of another area. The selection turns red. Left-click again to clear it. The boundary itself is excluded. With only a boundary, clicking with the selection cursor can exit LandScape. The Shell message in the tested copy was **Can't select anything - garden is empty.**

**What is** names the selected kind of area or plant and gives plant coordinates. The coordinates are raw drawing pixels relative to the boundary origin. Multiply them by the centimetres per pixel to compare them with the title-bar values. The flower colour named by **What is** comes from the current **Plant** chooser setting. Changing that setting changes the information shown for previously planted flowers. The Data file retains each flower's own colour, which the renderer uses.

**Delete** and **What is** both ask you to select something first if there is no selection. To move or reshape something, delete it and enter it again. There is no undo. Keep an earlier Data save before removing anything you might want back. Two objects can occupy the same location, but repeated clicks there can select only the same one until it is removed.

## Save and reopen files

Use **Project → Save → Data** to keep an editable garden. Name it yourself, for example `garden.dat`. Use **Project → Save → IFF** for an image of the editor. LandScape adds no suffix, so include `.iff` in an image name to make it easier to recognise. The tested version can overwrite a file of the same name without asking. Give separate names to the Data file, plan image and perspective image.

**Open** and both **Save** choices use the ARP file requester. **Drives** lists volumes and assigns. Click the volume to enter it, or type its name and drawer into **Drawer** and press Return. For example, type `Work:Drawings` for an existing drawer on Work. **Parent** goes up a drawer. Use the list arrows or drag its scrollbar to see more entries. A single file click fills in **File**. In **Open**, double-clicking a file opens it. To type a different name, clear the text in **File**, enter the name and click **OK**. The requester can remember the previous drawer and filename, including a name from a different save command. **CANCEL** and the small gadget in the upper-left corner dismiss the requester. Clicking **OK** on an empty filename dismissed the save requester without writing a file in the tested copy. Entering the name of a nonexistent file in **Open** can return you to the blank editor without a requester message.

A Data save can be opened after quitting and relaunching, with one exception: a file saved before any boundary is drawn cannot be opened, and trying it ends the program with **Error while reading from file.** Draw the boundary before you save. **Open** refuses to replace a plan already in the editor and tells you to use **New**. Both IFF saves are Amiga ILBM screen images. In PAL mode they contain the full 640 × 256, 16-colour screen including the title bar. The editor IFF records the plan outlines. The final IFF records the filled perspective. Open either image in an ILBM-capable viewer or paint program such as Deluxe Paint, where you can also crop or print it. On a modern system, FFmpeg can convert it with `ffmpeg -i garden.iff -frames:v 1 garden.png`. LandScape's **Open** accepts only Data. Trying to open an IFF in the Shell-launched copy ended the session with **This is not a LandScape data file.**

## Draw the perspective

1. Save the plan with **Project → Save → Data**. Choose **Draw → Draw Garden** or press right Amiga+D. The editor goes away for the rest of this session. LandScape shows the boundary and marks its first corner with a red square to help you follow its rotation.
2. When the title asks **Place cross at point to look at & click**, left-click the part of the garden you want at the centre of the image. Start with the middle of the garden. The view starts directly overhead.
3. At **Use gadgets to move eye position**, use the controls at the upper left. The view turns around the look-at point, which stays centred. The title shows `t1` (azimuth around the garden), `t2` (elevation above the ground) and `r` (distance from the look-at point).
4. Click the small **Quit** gadget there to accept the viewpoint and start drawing. While **Drawing in progress...** appears, wait. The author warns that a heavily planted garden can take several minutes. A finished picture brings a new **Project** menu.
5. In the final **Project** menu, choose **Save (IFF)** or press right Amiga+S to save the screen image. Give it a different name from the plan. Wait for the save to finish before quitting. **Quit** or right Amiga+Q on the finished screen exits immediately in the tested copy. To edit the garden again or set another view, relaunch LandScape and open the Data file.

| Viewpoint gadget | Action |
|---|---|
| ← | Subtract 10° from azimuth. From 0° it wraps to 350°. |
| → | Add 10° to azimuth. |
| ↑ | Raise the eye by 10° up to 90°, directly overhead. |
| ↓ | Lower the eye by 10° down to 0°, level with the garden. |
| IN | Move 10 distance units closer when the projected boundary fits. |
| OUT | Move 10 distance units farther away. |
| Quit | Accept this viewpoint and start drawing. |

A centred aim gave `t1=0, t2=90, r=500` with the test plan. Aiming near a corner can start farther away. LandScape backs the eye out when a turn would push the boundary off-screen, and **IN** stops when the boundary reaches the screen edge. Choose the viewpoint anew each time you draw the garden. For a first perspective, try four downward clicks to reach 50° and turn left or right a step to see which side looks better. At 0° the ground surfaces are edge-on and collapse to a single line, with the plants visible above it.

Plants are drawn afresh from their types each time. Even two renders from the same viewpoint can have small differences in branch or bloom shapes. In the release notes, Goddard reports that tall plants near small ones may overlap in the wrong order around 20–40° elevation. At 20° or 30°, screen proportions may make a rectangular garden look longer as azimuth approaches 90°. Very close plants show the limits of the stylised drawing. The author also mentions possible rounding drift after a great deal of rotation, which he had not observed in normal use. If a stack-overflow requester appears, the supplied documentation warns that aborting it can leave memory unavailable until reboot.

## A first garden from start to finish

1. Set **Boundary** to 1280 cm across. Draw a rectangle inside the black area, about 8 m by 3 m. The title should show offsets near 800 cm on a long side and 300 cm on a short side. Close exactly at the first corner.
2. Make a brown **Earth** rectangle slightly inside it. Make a smaller green **Lawn** over part of the earth. Draw a narrow grey **Footpath** rectangle crossing the lawn and extending a little way past it at both ends. Leave all three inside the boundary.
3. In **Edit → Plant**, choose **Flowering**, **Small Flower** and **Blue**, then place a flower in exposed earth. Open **Plant** again, choose **Non-Flowering** and **Medium Plant**, and place one on the other side. Keep the two base positions apart. Save Data, then save the editor IFF if you want a plan image.
4. Use **New** and **Open** to check the Data save. The outlines and symbols should return. Save any further edits as Data before drawing. Aim near the centre and lower the elevation to 50°. Click the viewpoint **Quit** gadget and wait for the finished perspective. The path covers the lawn where they overlap and the lawn covers the earth. Save the finished IFF using the final menu.
