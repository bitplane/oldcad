# Using Floorplan Construction Set 2.0 (Amiga, 1990)

[![A lending library in an old depot](pictures/floorplan-construction-amiga.png)](https://youtu.be/RRu7stanJTM)

Floorplan Construction Set, also called FLO, is Jim Hennessey's monochrome floor-plan program for Gramma Software. Build a plan by drawing straight lines and copying parts from sheets of walls, windows, doors and furnishings. The parts on a sheet have drawn sizes. On the plan they become pixels, so editing a laid-out door works the same way as editing any other patch of the picture. Save IFF writes the page as a 640 × 400 Amiga ILBM picture with the extension `.FCSPic`.

This is the September 1990 version. The publisher's `DataDisk NEWS` and `Update NEWS` supply the disk-installation instructions, the room list and the grid units.

There's a [film of drawing a lending library in an old depot](https://youtu.be/RRu7stanJTM) in it.

## Start FLO

1. Put the program disk, **FLO**, in DF0: and the library disk, **FLO DATA**, in DF1:. Turn on or reset the Amiga. When the cover appears, click the left mouse button and wait for the blank drawing page.
2. On a one-drive Amiga, boot with FLO and swap in FLO DATA after the program has started. The maker's notes say that **Load Room** will ask for the library disk when it is missing. Put a writable drawing disk in the drive when saving.
3. Keep the disk labels `FLO` and `FLO DATA`. FLO looks for assets by those AmigaDOS volume names. The disk's files `Cover` and `Main7` are the title and drawing-page artwork.

A600 emulation with Kickstart 3.1 worked from a copy of the boot disk after its startup sequence was reduced to the line `"FLOorplan Constr Set"`. If the supplied startup stalls after `Alert patched`, try this on a working copy, or launch from Workbench. The original startup runs two old utilities, `SetPatch` and `FastMemFirst`, before FLO. The disk also supplies `APatch`, a separate utility for switching PAL/NTSC or limiting chip RAM on compatible hardware. FLO ran in PAL without using it.

### Install on a hard disk

The maker's installation notes name the executable `FLO`. On the September 1990 program disk it is called `FLOorplan Constr Set`.

1. Make a drawer called `FLO` on the hard disk. Copy the program and its `.info` icon, `Cover`, `Main7` and the entire `Libs` drawer into it.
2. Make a drawer named `FLO DATA` inside `FLO`. Copy `Rooms` and all 19 room files from the second disk into it. Preserve spaces, the ampersand, and the single Amiga character `¼` in the three small-scale filenames.
3. Put these two assigns in the hard disk startup sequence, using the name of your own volume in place of `DH0:`.

```text
Assign FLO: DH0:FLO
Assign "FLO DATA:" "DH0:FLO/FLO DATA"
```

4. Open the program from the `FLO` drawer. From a shell, `CD FLO:` and enter `"FLOorplan Constr Set"`, including the quotes. It runs on an A1200 with Workbench 3.1, 2 MB of chip RAM and 8 MB of fast RAM.

## The drawing page

The white page has a frame and a FLO title across the foot. At the right are **System** and **Edit** button panels. Most operations return to the drawing page when complete. The panels disappear during some tools to expose the whole page. Press **m** to toggle the panel display yourself. It helps when working near the right margin.

For the pull-downs, move to the top of the FLO screen and hold the right mouse button. The four menu headings appear as blank bars. Move from the relevant bar down to its item with the button still held, then release. The tables below follow their left-to-right order.

## Draw a plan

1. Decide the scale before drawing. Start with **Clr Scrn**, then choose **Large Grid** or **Small Grid** if you want dots. Save before applying a grid to an existing drawing. A grid added to a drawing made in the current session keeps the artwork, but a grid applied right after loading a drawing can replace it.
2. Select **Line** or press **l**. Press the left button at one end, drag to the other end and release. Select Line again for each segment. Very long diagonal lines (about 600 pixels across and 300 or more down) stop with `MEMORY ERROR! Not enough memory for that operation!` and leave only the first dot, so draw them in shorter pieces. You can trace a room perimeter with individual thin lines, or build it from copied wall pieces for thick or studded walls.
3. Select **Load Room** and click the square beside **Walls**. A library sheet opens over the plan. Drag a rectangle with the left button around just the piece you want. Leave its printed name or size outside the rectangle unless you want those pixels on the plan. Releasing the button captures the rectangle and returns to the drawing.
4. Press **p** or select **Paste**, move the piece into position and left-click once to place it. The piece follows the pointer by the centre of the clip. Press **p** again to reuse the same clip. Escape and right-click don't cancel a pending paste. To get out of it, place the piece and use **Undo Last**.
5. Leave a gap for a door or window. For instance, clip the 30-inch door swing from Walls and align its baseline with a gap in the room outline. Turn or flip the clip before pasting to put the hinge and swing on the desired sides. You can correct an edge with **Erase** and redraw it with **Line**.
6. Load a sheet such as **Office Furniture** and clip a desk or chair. Once you have a sheet open, **Clip** or **c** brings back that sheet for another selection. **Clip Top Page** instead lets you take a rectangle from the plan itself. Copying a rectangle leaves the original in place.
7. Check the result and **Save IFF**. Save under a new name before making a major edit. Undo only gives you one step, and a saved picture can be loaded again as the basis of another layout.

## The object sheets

A “room” in FLO is a sheet of pieces to clip from. Loading one changes the source for Clip and keeps the plan behind it. To change libraries, choose **Load Room** again. In the chooser, click the small square in the right-hand column. If Clip tells you to load a room, open a sheet first.

| Sheets | What to look for |
| --- | --- |
| Walls | Studded and solid walls and corners, 2×4 and 4×4 posts, windows labeled 24, 30, 36 and 48 inches and door swings labeled 24, 28, 30, 32 and 36 inches. |
| Bathroom, Living Room, Dining Room, Master Bedroom, Child Bedroom, Kitchen | Furnishings and fixtures arranged by room. |
| Utilities, Home Office, Rec Room, Shop Tools | Household and workshop fixtures and equipment. |
| Lines&Patterns | Copyable line and fill patterns. Clip the patch you want to use. |
| ¼ Size 1 2 3 4, ¼ Size 5 6 7 8, ¼ Size 9 10 11 12 | Reduced-size library sheets for the smaller drawing scale. The numbers refer to the grouped sheets. |
| Handicapped Access | Accessibility figures and reference graphics, including wheelchair and crutch users, according to the maker's disk notes. |
| Office Furniture | Desk, drafting table, chair, stool, cabinets and other office furniture. |
| Office Equipment, Open Office | Equipment including copiers and computers, and modular office partitions for solid and windowed layouts, according to the maker's disk notes. |

Use the Large Grid with full-size pieces and the Small Grid with the corresponding reduced-size ones. The default is **Grid=ENGLISH**, with one foot between the grid points. The metric setting uses 250 mm. These are the units given in the maker's update notes. Toggling the menu item only selects the units for a grid you generate next. It does not resize anything you paste. Grid dots are part of the picture, so they come back with the saved page. For your own scale, decide what a known span on the page should represent and follow that convention throughout the drawing. The supplied `SitePlan.FCSPic` is the maker's example of a custom scale.

## Commands

### First pull-down

| Command | Operation |
| --- | --- |
| Save IFF | Save the current page as `.FCSPic`. See the file requester steps below. |
| Load IFF | Open a picture as the drawing page. Confirm **Continue** when asked to replace the current page. |
| Print | Print the current picture. The confirmation asks for paper and an online printer. **Start Print** sends a raster print through the Amiga's printer setup. **Cancel** returns to the page. |
| Info | Show the program name, author, version and date. Click to dismiss it. |
| Quit | Leave FLO after confirmation. Save first. |

### Second pull-down

| Command | Operation |
| --- | --- |
| Undo / Undo Last, **u** | Back up one edit. Inspect the result. Undoing a line can leave a single dot at its starting point. Remove it with Erase. |
| Turn 90 | Turn the current clip clockwise by a quarter-turn. The little view at the upper left previews the clip. Paste to apply it to the drawing. |
| Flip X | Mirror the current clip left to right. |
| Flip Y | Mirror the current clip top to bottom. |

### Third pull-down

| Command | Operation |
| --- | --- |
| Clip, **c** | Bring up the current object sheet. Drag a rectangle a little outside the pixels to copy, then release. Ink on the edge of the rectangle can be left out. |
| Paste, **p** | Preview the current clip at the pointer. Left-click to stamp it once. The underlying picture and the clip combine as pixels. Where a stippled chair and desk overlap, both patterns show. |
| Line, **l** | Draw one straight thin line with a left drag. Repeat the command to draw another segment. |
| Erase, **e** | Drag out a rectangle to clear that part of the drawing. It clears every mark in the rectangle, including any grid dots there. |

### Fourth pull-down

| Command | Operation |
| --- | --- |
| Clr Scrn | Replace the current page with a blank page. Choose **Continue** or **Cancel**. |
| Load Room | Choose one of the room sheets from FLO DATA. |
| Large Grid | Apply widely spaced dots for full-size pieces. It can replace everything on the page, so put it down before you draw. |
| Small Grid | Apply closely spaced dots for the reduced-size pieces. Start with a blank page for predictable results. |
| Grid=ENGLISH / Grid=METRIC | Switch the grid unit convention for the next grid. The menu item shows the current choice. |
| Menu Bar, **m** | Show or hide the on-page System and Edit panels. The right-button pull-downs remain available. |
| Clip Top Page | Drag a rectangle on the plan itself to copy part of it. Paste, Turn and Flip then work on that rectangle. |

FLO's **Preferences** icon on the floppy is the Amiga system preferences program. Printer setup is an Amiga setting. FLO's own editing and page options are the commands above. For lettering, arbitrary shapes or further image work, use an Amiga paint program that can open the saved ILBM.

## Save and reopen drawings

**From a writable floppy:** Choose **Save IFF**, click the drive shortcut, for example **DF0:**, and click the name field to the right of the displayed drive name. Type a short stem, for example `Study`, press Return to commit the field, then click **OK**. FLO adds `.FCSPic`. The same requester has **DF1:**, **DH0:** and **RAM:** shortcuts. RAM: contents disappear at reset.

**From another volume or drawer:** In the name field, enter an AmigaDOS path such as `Drawings:Study`. Press Return, then click **OK**. To list an existing volume or drawer instead, enter its volume or drawer path, for example `Drawings:`, and press Return. Read the complete field before confirming. It can retain a previous name or drive prefix, and typing can insert characters into the old value. Clicking a drive shortcut repopulates it with the drive prefix. Use a valid mounted volume name. Cancelling a missing-volume system request during Save IFF can restart the Amiga.

**To reopen:** Choose **Load IFF** and select a drive or enter a directory. The chooser lists FLO pictures. Click the filename, then **OK** and **Continue** at the replacement prompt. You can also type the full filename. Return can submit a typed Load request directly. The September 1990 disk includes `Example.FCSPic`, `Office.FCSPic`, `Dentist.FCSPic`, `OpenOffice.FCSPic` and `SitePlan.FCSPic` in the same ILBM layout.

An external image prepared for FLO should use a saved picture as its template, including a 640 × 400 single-plane canvas. It may be compressed with ByteRun1. A picture with another ending, such as `Other.iff`, opens when you type its full filename. Use the `.FCSPic` suffix to show a picture in the list. The unextended library sheets belong in **Load Room**.

The saved bitmap includes the drawing frame and FLO footer. In ordinary saves the controls and pointer were absent. In one save after adding a grid over an existing drawing, FLO painted both panels into the file. Some other saves retained fragments of the frame or panel shadow. Check the saved result, especially if you worked behind the panels. You can keep editing the loaded image with Line, Erase and Clip Top Page. The file has no separate wall, furniture or dimension records. To share it outside FLO, open the ILBM in an image editor or convert it to an ordinary bitmap.
