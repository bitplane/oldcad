# Using Animasia 3-D 1.1b1 (Apple IIGS, 1998)

[![The pendulum of a kitchen clock](pictures/animasia-3d.png)](https://youtu.be/rI1tgrIv0cg)

Animasia 3-D is a 3D modelling and keyframe animation program for the Apple IIGS by Michael "Mad Dog" Lutynski. You build solid and line objects, light them, view them through cameras, move them over time and save the result as a playable animation. Version 1.0 came out in early 1995; 1.1b1, described here, is the 1998 shareware release (its splash screen still says 1.0).

The author's shareware note (4 December 1998) calls it complete and not crippled, at $10 instead of the earlier $99.

There's a [film of drawing a clock pendulum](https://youtu.be/rI1tgrIv0cg) in it.

## What you need and how to start

- An Apple IIGS with **GS/OS System Software 6.0.1 or later** and **at least 2 MB** of memory. The author recommends a hard disk and strongly recommends an accelerator.
- The program disk, `ANIMASIA.3D` (800K, ProDOS). It does not contain GS/OS: start the computer from a System 6 disk first.
- A second disk for your work. The program disk has only about 10K free.

The four disks of the set:

| Disk | Contents |
|---|---|
| ANIMASIA.3D | the program, HyperCard IIGS commands (XCMDs) for playing animations, the shareware note |
| A3D.TUTORIALS | project files for the printed Tutorial manual; `EXTRAS.SEA`, a self-extracting archive (about 820K unpacked) with characters and the long "Warning" project |
| A3D.ANIMATIONS | finished animations and `ANI.SHOW`, a small player by Jason Harper |
| A3D.PROJECTS | a Helvetica alphabet, digits and punctuation as objects; ready models (robot, anvil, computer, fighter jet, fish, spheres and others); "key" objects for bouncing and spinning |

**On a real IIGS:** boot System 6, open the `ANIMASIA.3D` disk and double-click the `Animasia.3D` icon. No serial number or key is asked for.

**In an emulator:** MAME's `apple2gs` driver runs it, for example `mame apple2gs -ramsize 4M -mouse -flop3 system6.po -flop4 animasia1.2mg`. MAME writes a changed disk back when it exits or when the disk is unloaded, so work on copies. In MAME the left Alt key is Command (Open-Apple), the right Alt key is Option, and left Ctrl is Control.

Loading takes two or three minutes at the normal speed of a 4 MB machine. After the splash screen you get an empty grey desk with the menu bar. **File > New** (Command-N) opens your first world.

## The screen

A project is called a world. Its window is titled `"name" (World - Main)`: the name of the file and the camera you are looking through. It starts black with the ground, a flat grid, in the lower part.

- **Menu bar:** Apple, File, Edit, Windows, Object, Appearance, Align, Camera, Image, Animation.
- **Top strip of the window:** the clock icon (opens the Timeline), the eye icon (opens the Groups window), `h:` and `v:` (where the pointer is), `Time:` with two arrows to step backwards and forwards, and `Selected:` (how many objects are selected).
- **Left edge:** two columns of tools, and under them the colour palette.
- **Right and bottom:** scroll bars and a size box.

Objects, cameras, lights, the Ground and the Anchor (a reference point used by the Align menu) are all objects with names. A new world already has the lights Ambient and Directional, the cameras Main, Front, Right, Top and Diagonal, the Ground and the Anchor.

## The keys that change what the mouse does

| Key held | With a click | With a drag (move, turn, size) |
|---|---|---|
| Shift | adds to or removes from the selection | |
| Command | selects a surface (polygon); on a tool, opens its settings | Move: on one selected surface. Turn: about one selected surface |
| Option | selects a point (vertex) | Move: along two selected points. Turn: about two selected points |
| Control | | works in the third axis: move away and towards, spin, change depth |
| Caps Lock (down) | | Move: along the Ground. Turn: about the Ground |

Selected points show as green dots and a selected surface is outlined. Shift+Option-click collects several points. Pick points and surfaces on an object that is already selected.

## A first world: a turning profile makes a cup

1. **File > New** (Command-N). A black window "Untitled" opens.
2. Click the **Polygon** tool (right column, fifth row). Click six corners of half a cup's outline, then press Return. Watch `h:` and `v:` at the top of the window to place them:

   | Point | h | v |
   |---|---|---|
   | 1, bottom of the axis | -22 | -50 |
   | 2, the foot | 48 | -50 |
   | 3, outer lip | 78 | 77 |
   | 4, inner lip | 62 | 77 |
   | 5, inside of the bottom | 34 | -31 |
   | 6, on the axis again | -22 | -31 |

   The first and sixth points are the axis of the cup.
3. Click the **Pointer** tool. Option-click the first point, then Shift+Option-click the sixth. Both get green dots.
4. Click the **Lathe** tool (right column, eighth row). The outline is swept round the axis into a cup of 12 slices (50 points, 108 edges, 60 surfaces).
5. Click the orange colour in the palette. Choose **Image > Display as Solids** (Command-]).
6. **Animation > Set Time** (Command-T): double-click the middle field (seconds), type `01`, click **Set**.
7. Drag the cup to the right.
8. Command-T again, set the seconds back to `00`, **Set**. The cup is back where it began: you have two key moments.
9. **Animation > Animate to Window**, press Return. The cup slides across in 4 frames at 3 frames a second. It is drawn in lines unless you choose **Solids** in that dialog, and the clock is left at the stop time, 00:01.00.
10. **File > Save**. Click **Disks**, click your data disk in the list, click **Open**, type a name in the box, click **Save**. The window title changes to that name. **File > Open** brings the world back with its key moments, at the time and in the view mode it was saved with.

## Picking things

With the **Pointer** tool, click an object to select it and drag it to move it. Shift-click selects more than one. Command-click picks a surface, Option-click a point (see the table above).

- **Edit > Select All** (Command-A), **Select All Children**, **Select All in Current Group**, **Unselect All**, **Select By Name...**
- A menu command that needs objects, chosen with nothing selected, shows a list titled like "Flip the shape of which objects..." or "Obtain information on which objects..." (Command-I), with **Help**, **Cancel** and **OK**. Command-click picks several names, Shift-click a range. A dimmed name is in a hidden or unselectable group, is invisible while Show Invisible is off, is the current camera, or cannot take that command.
- **BackSpace** (Delete) removes the selected objects. With nothing selected it lists what can be deleted. With Command held, only the selected surfaces go; with Option, only the selected points. A deleted parent leaves its children unlinked. The special objects cannot be deleted.
- **Edit > Undo** (Command-Z) or the **UNDO** button takes back the last step.

## Tools

Command-click a tool to open its settings. Rows are counted from the top.

| Row | Left column | Right column |
|---|---|---|
| 1 | Move (four arrows) | Pointer |
| 2 | Sizing | Rotate |
| 3 | Unlink | Link |
| 4 | Oval | (camera icon) |
| 5 | Path | Polygon |
| 6 | Mesh | Box |
| 7 | Path Extrude | Extrude |
| 8 | Cone | Lathe |
| 9 | Spiral | Ring |
| 10 | UNDO | Bevel |
| 11 | Guides | Grid |

A drawing tool stays active after use. Click the Pointer before you try to select something.

### Drawing

- **Box:** drag from one corner to the opposite one. It makes a flat rectangle.
- **Oval:** drag from the centre outwards. Setting: **Line Segments Per Oval**, 24.
- **Path:** click the points of an open line, then press Return.
- **Polygon:** click the corners of a surface, then press Return (or click the first corner). A shape whose points are all in one line is refused. A surface has one outline only: to make a hole, run a narrow "bridge" from the outer outline to the hole and go round it, so that the two sides of the bridge touch. With an object selected, Option-clicking the corners round a gap in it with this tool patches the gap; do it seen from outside.
- **Mesh:** drag to make a sheet of polygons. Settings: **Columns** 4, **Rows** 3, **Polygons Per Square** 1, 2 or 4. The mesh can come out much larger than the drag.
- **Guides:** a switch; the button turns black when on. It shows alignment guides while you draw.
- **Grid:** snaps corners to even spacing. Settings: **Grid Spacing** 30 Horizontal, 30 Vertical.

### Making solids from shapes

Select the object first (and the points or surfaces the tool needs), then click the tool once.

- **Extrude:** gives the selected surface depth. The default depth is 20.
- **Path Extrude:** carries a surface along a path. Draw the shape and a path. With the Pointer, click the shape, Command-click its surface (easiest in Solids view), then Shift-click the path (`Selected: 2`), and click the tool.
- **Cone:** draws the selected surface to a point. Setting: **Measure Length** From Center, 20. A rectangle becomes a solid of 5 points, 8 edges and 5 surfaces. The tip lies 20 units behind the middle of the rectangle, so seen from the front almost nothing changes: look from the Top (Command-3).
- **Lathe:** turns a shape round an axis. Select **two consecutive points**: they are the axis. Settings: **Amount of Revolution** 360° (full circle) or a typed angle; **Slices** 12. The object needs one surface (a polygon, rectangle or oval). On an open path nothing happens, and no message appears.
- **Spiral:** select **one point**; its distance from the object's centre is the radius. Settings: **Coils** 1, **Slices Per Coil** 18, **Space Between Coils** 25. A rectangle with three coils gives a long spring.
- **Ring:** select **one point**, which likewise sets the radius. Settings: **Amount of Revolution** 360° or a typed angle; **Slices** 12. A rectangle gives 48 points and 48 surfaces.
- **Bevel:** chamfers the shape. Settings: **Measure Length** From Center 2.5, **Segments** 1; **Measure Width** From Center 2.5; **Flare Outwards**. A flat rectangle becomes 8 points and 6 surfaces.

Spiral, Ring and Lathe refuse an object with more than one surface, or with all its points in one line.

## Moving, turning and sizing

- **Move** tool, or a drag with the Pointer. Command-click Move for **Move Options**: Left/Right and Up/Down; Away/Towards; On Ground; On One Selected Surface; Along Two Selected Points; and **Points Radially About Center**.
- **Rotate:** drag sideways or up and down to turn the object. **Rotation Options:** Left/Right and Up/Down; Spin Around; About Ground; About One Selected Surface; About Two Selected Points; for cameras, **Pivots in Place** and **Untilted to Ground**; **Keypad Rotates** 90°.
- **Sizing:** drag to stretch. **Sizing Options:** Width / Height; Depth; **Force Sizing About** Width, Height, Depth.
- **Object > Flip...** mirrors: Left with Right, Top with Bottom, Front with Back.
- **Align > Size...** (Command-F): **Uniformly** by a percentage (100 %) or **To Dimensions** (width, height, depth). **Reset Size** returns to 100 %.
- Exact numbers can be typed in **Object Info**.

## Views and cameras

Camera menu, or the keys: **Main** Command-0, **Front** Command-1, **Right** Command-2, **Top** Command-3, **Diagonal** Command-4. The title bar names the view. Front, Right, Top and Diagonal are editing cameras and cannot be animated; Main and cameras you add can.

| Command | What it does |
|---|---|
| Make Object Current | looks through any object; a linked object cannot be used |
| Move In / Move Out (Command-+ / Command--) | moves the camera closer or away. The steps are large: in a new world, whose Main camera is 100 units in front of the ground's middle (Z = -100), one Move In took it to Z = 0, where shapes drawn at Z = 0 can no longer be seen; one Move Out took it to Z = -200 |
| Point at Objects | aims the camera at the middle of the selection |
| Untilt to Ground (Command-\) | levels the camera |
| Perspective (Command-Y) | switches perspective, on by default |
| Field of View... | the lens angle, 46.007° by default. About 20° looks flat; 100° distorts |
| Info... | Object Info for the current camera |
| Add Camera | makes another camera |

## Image menu: how the world is drawn

- **Display as Lines** (Command-[) is the wire view; **Display as Solids** (Command-]) fills and shades the surfaces.
- **Shading** is on by default; off, surfaces are drawn flat in their colour.
- **Shades of Gray**, **Color Mixing** (on by default), **Color Filtering** (no effect when the current camera is a light).
- **Set Background Color**, **White Background** (advised before printing).
- **Set Scale...**, **Toggle Full Screen**, **Toggle Menu Bar** (Command-M), **Redraw** (Command-`).

## Lights

A new world has an Ambient and a Directional light. **Object > Add Lights...** offers **Directional**, **Radial** (the default) and **Spotlight**, with a **Cone Angle** (60°) for the spotlight and a **Distance of Balanced Illumination** (20). Click **Add**, then **Done**. New lights are hidden with the Lights group; the program says so: open the Groups window and click in the empty space under the eye beside Lights.

Lights are objects: select, move, turn and colour them like anything else. A light coloured black is off. **Object > Create Highlight** positions selected lights so that one selected surface gets the full highlight. **Appearance > Self-Illuminated** makes an object show its own colour, unshaded, in Solids view.

## Colour, Object Info and appearance

Click a palette swatch to colour the selection.

**Object > Info...** (Command-I) shows and edits everything about the selected object: **Position** (X, Y, Z), **Orientation** (degrees), **Size** (%), **Body Color** (% red, green, blue), **Visible**, **Field of View**, **Ambient Reflection** (50 %), **Body Reflection** (100 %), **Highlight Reflection** (50 %), **Highlight Glossiness** (5), **H'light Color**, **Light Intensity** (1.0 Distance) and **Opacity** (100 %). On the right are its kind, group, numbers of points, edges and surfaces, parent, children, the four inherit settings and whether it is solid. Double-click a field, type the value and click **Done**. **Revert** puts back the old values; **Previous** and **Next** step through several selected objects. A negative Size mirrors an object.

Appearance menu:

| Command | Effect |
|---|---|
| Box / Boxes Override All | draws the object (or all objects) as its bounding box, which is much faster |
| Outline | shows only the outer edge in Lines view |
| Surface Coloring | on: each surface keeps its own colour, which cannot be animated. Off: the object has one Body Color, which can. To colour single surfaces, select them with this on |
| Self-Illuminated | no shading, not affected by lights |
| Invisible / Show Invisible | invisibility is the Visible attribute, so objects can appear and vanish in an animation; Show Invisible still displays them while editing |
| Force Solidity / Force Hollowness | hides all surfaces facing away from the camera / shows them all |
| Inherit ... from ... (four items) | what a linked child takes from its parent (below) |

## Object menu

- **Centers** and **Names** show each object's centre (the point it turns and sizes about) and name. **Recenter** (Command-R) puts the centre in the middle of the object, or of its selected points and surfaces. **Rename...** (Command-").
- **Put in Current Group** (Command-G).
- **Subdivide Surfaces**, **Convert Surfaces to Paths**, **Convert Paths to Surfaces**. A path cannot be extruded until it is converted. Subdivide Surfaces works on **selected surfaces** (Command-click a surface): with only the object selected it does nothing and says nothing. A rectangle's one surface becomes four triangles that meet at a new point in the middle.
- **Flip...**; **Fix** freezes the current size and turn as the new 100 %; **Fuse** joins objects into one, keeping the attributes of the one whose centre is selected, else of the one with most points.

## Groups

The eye icon opens the Groups window. Columns: **eye** (visible), **arrow** (selectable), **Group**. At first there are Lights, Cameras, Ground, Anchor and Default; Lights starts hidden. Click in a column to switch its tick. **New** adds a group; click a group to make it current, then use **Object > Put in Current Group**. **Delete** asks whether to delete its objects or move them to Default. Hiding detailed parts speeds up editing.

## Links: parents and children

To make one object the child of another, click the **Link** tool (row 3, right) and **drag from the child to the parent**. Both end up selected, and object lists then show the child's name indented under the parent's. Clicking the tool alone only highlights it. (The program also has list prompts for this, "Select the child to be linked..." and "Select a parent for the child...".) The child then follows the parent's position, orientation and size. **Unlink** (row 3, left) lists the children to be freed. An object has only one parent, circles are not allowed, and cameras and the other special objects cannot be linked.

The four **Inherit** items in the Appearance menu switch off parts of the following. For example, untick **Inherit Position from Orientation** to make a child turn in place instead of swinging round a spinning parent. The "key" files on A3D.PROJECTS use this: link an object to a small bouncing or spinning key and it takes on that motion.

## Animation

Time is written `minutes:seconds.frames`. The last part counts **frames, not hundredths**: at 3 frames a second, one step back from `00:02.00` is `00:01.02`, and typing 50 there gives `00:16.02`. Each object has attributes (position, orientation, size, colour, visibility and so on), and each can have key moments.

**Make motion:** set the time (Command-T, or the arrows beside `Time:`), then change the object. With **Animation > Auto-Tweening** (Command-E, on by default) the program joins the old value to the new one with a gradual change, a tween. With it off, the change is recorded as a separate key moment with no tween: the Timeline shows a lone mark at that time.

- **Mark Object Position / Orientation / Size / Body Color** and **Mark Camera Position / Orientation / Field of View / Body Color** plant a key moment without changing anything: use it where a movement should start from rest.
- **Tween Attributes** joins two selected key moments; **Untween Attributes** separates them; **Add Accel/Decel to Tween** eases the movement.
- **Duplicate Attributes** copies everything between the Timeline's start and stop markers to the current time, for repeated motion. It uses the kind of attribute the Timeline is viewing, or all kinds with Option held. The current time must be outside the copied range and clear of other tweens.

### The Timeline window

The clock icon opens it. **View:** chooses the attribute shown (Position, Orientation, Size, Body Color, Visible, Light Intensity, Field of View, the reflection values, Highlight Color, Highlight Glossiness, Opacity). **FPS:** 1, 2, 3, 6, 10, 15, 22 or 30 (default 3). **Scope:** how much time the ruler covers, 1 second to 1 hour. There is one row per object. The green triangle is the start time of the animation, the black one the current time, the red one the stop time; the close box is at the top left.

### Playing in a window and saving to disk

**Animation > Animate to Window...** and **Animate to Disk...** open **Animate Options**:

- **Objects Appear As:** Current, Boxes or Models; **Leave Trails**; **Show Invisible**.
- **Images Appear As:** Lines or Solids (with Shading, Color Mixing, Color Filtering), Shades of Gray, 320 x 200 or 640 x 200 pixels.
- **Animation Appears As:** start and stop time, frames per second, total frames, Numbered Frames with 1st Number, Optimize, Allow Looping.

Animate to Window then plays the frames. Animate to Disk asks for a file name (default `Animation.1`), and opens an animation window that shows its size on disk, a **Frames Per Second** box and **Play**; the menu bar is hidden while it plays. **File > Open** opens a saved animation in the same small window, without its project.

**Optimize** (Solids only) uses the IIGS fill mode for smaller, faster files. HyperStudio and the Second Sight video card do not handle fill mode: leave it off for them. A long animation cannot be stopped and continued later. If the program cannot play one for lack of memory, try `ANI.SHOW`; in HyperCard IIGS use the `Anim` (loops) and `AnimOne` commands from the XCMDs folder.

## Align menu

The **Ground** is the floor grid and the **Anchor** a movable reference point.

| Command | Effect |
|---|---|
| Align Editing Cameras (Command-L) | Front, Right, Top and Diagonal close in on the selection. With Option (one object) they take its orientation; with Command, the current camera's |
| Orient Ground to Surface (Command-B) | lays the Ground on the one selected surface |
| Orient to Ground (Command-U) | turns objects flush with the Ground |
| Orient to Point at Anchor / to Face Camera | turns the selected surface (or the back, or nearest side) that way |
| Position Ground (Command-;) / Position Anchor (Command-H) | moves Ground or Anchor to the middle of the selection |
| Position to Ground (Command-K) / to Anchor (Command-J) | moves objects there; Option moves them as one group |
| Position at Camera | moves objects to the current camera, facing as it does. Hold Control to choose them by name |
| Size... (Command-F) | uniform or exact size |
| Measure Distance (Command-D) | between two selected points; from one point to the camera; or from a point to the plane of a surface |
| Reset Orientation / Facing Camera / Reset Size | back to zero degrees / to the camera's orientation / to 100 % |
| Home Ground | returns the Ground to its place |

## The other menus

- **Apple:** About Animasia 3-D... and desk accessories.
- **File:** New (Command-N), Open... (Command-O), Close (Command-W), Save (Command-S), Save As..., Revert to Saved, Import DXF..., Export Image..., Page Setup..., Print... (Command-P), Quit (Command-Q).
- **Edit:** Cut (Command-X), Copy (Command-C), Paste (Command-V), Clear, the Select commands, Show Clipboard. Copy and paste carries objects between projects, for example letters from the alphabet files.

## Files and disks

| File | ProDOS type / aux type |
|---|---|
| Project (world) | $C5 / $C008 |
| Animation | $C2 / $0000 |
| Exported picture (**Export Image**) | $C0 / $0002 |
| Preferences (`A3D.PREFERENCES`) | $5A / $0000 |

- **Save** and **Save As** propose `Project.1`. In the file window, **Disks** lists the drives; click your data disk and then **Open**. The Open window lists projects and animations together.
- Closing a world with unsaved changes asks `Save changes to "name" before closing?` (**Don't Save**, **Cancel**, **Save**). Changing only the view counts as a change.
- **Quit** returns to the Finder.
- **Print** with the normal black background first warns that the printer may use a lot of ink, with **Cancel** and **Continue**.
- A project begins with the text `Anmsa3D`.
- If the program asks for a disk (for example `Please insert the disk: SYSTEM.DISK`, when the system disk was taken out to make room), insert it and press Return.
- Two disks with the same name in different drives bring up a message asking you to rename or eject one.
- **Import DXF** asks `Open which DXF?` and reads 3D DXF files. The result is one object named after the file; two separate triangles (`3DFACE` entries) in one file arrive as that single object. The author's advice: text converted from fonts arrives as paths, so use Convert Paths to Surfaces; doubled outlines (they blink when all are selected) can be removed with Command-Delete; to find inside-out objects, turn on Force Solidity and rotate; to turn one inside out, make one of its Size values negative in Object Info and then use **Fix**; to reverse single wrong surfaces, show them with Force Hollowness, select each and press Control-\.

## Messages

| Message | What to do |
|---|---|
| "... cannot be lathed because two consecutive points must be selected." | Option-click two neighbouring points |
| "... cannot be spiraled / ringed because one point must be selected." | select one point |
| "The path extrusion cannot proceed for ... because there are no selected surfaces." | Command-click the surface |
| "... because a path object is not selected." | select a path together with the shape |
| "... cannot be lathed/spiraled/ringed because all of its points are collinear." | use a shape with area |
| "... because there is more than one surface." | use an object with one surface |
| "Circular links are not allowed." | link from child to parent, not back again |
| "... has its Surface Coloring option turned on ..." | choose Turn Off Surface Coloring to see Body Color |
| "Because this image has a dark background color, your printer may use a lot of ink." | use Image > White Background |
| "There is not enough memory to complete this operation." | close windows, restart holding Shift, shrink the RAM disk, or add memory |
| "An internal error just occured..." | Save As under a new name at once |

## Traps

- Without System 6.0.1 the program will not work.
- The program disk is nearly full: save on another disk.
- A drawing tool stays on. Take the Pointer before clicking on objects.
- BackSpace deletes the selected objects when you are not typing in a box.
- Lathe on an open path does nothing and says nothing. Lathe wants two points, Ring and Spiral one, Path Extrude a selected surface.
- New lights cannot be seen until the Lights group is made visible.
- Everything is slow on an unaccelerated IIGS: wait for one step to finish before the next. Box appearance and hidden groups help.
- With Auto-Tweening on, moving something at a later time animates the whole stretch since its last key moment. Mark the attribute first if it should stay still until then. Turn Auto-Tweening off before repositioning cameras you do not want to move gradually.
- A click inside the outline of a large object picks that object, even over a smaller one inside it. Make a surrounding object (a case, a room) last, or pick by name.
- When turning or moving with key moments set, hold the button still for a moment at both ends of the drag: a quick drag can be lost. Control-drag with Rotate turns about 1 degree per pixel.
- Everything is slow on an unaccelerated IIGS: wait for one step to finish before the next. Box appearance and hidden groups help.
- With Auto-Tweening on, moving something at a later time animates the whole stretch since its last key moment. Mark the attribute first if it should stay still until then. Turn Auto-Tweening off before repositioning cameras you do not want to move gradually.
