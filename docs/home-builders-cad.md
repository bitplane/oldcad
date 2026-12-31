# Using Home Builders CAD 2.0 (Amiga, 1990)

[![A farm stand with a serving window](pictures/home-builders-cad.png)](https://youtu.be/lsVPZ8eQVL4)

Home Builders CAD is an Amiga house-layout and materials-estimating program
by **Dale Scott-Morris**. Version 2.0 identifies itself as a 1990 release in
Project > Copyrights. It draws an overhead plan and can show the structure
from the sides. Walls, windows, floors and fixtures are building parts
linked to an estimating library. Imperial dimensions appear in feet and
inches. A project comprises four files with the same basename and the suffixes
`.COORDINATES`, `.TYPES`, `.CUSTOM` and `.TEXT`.

The steps below are from the 2.0 disk and running the software under
Workbench 3.1. Menu entries were inspected in the program. Where a group
was surveyed from menu names or prompts without a full worked example,
it is marked accordingly. The 2.0 disk has a short README about two
utilities. A printed manual accompanied the earlier commercial package,
as documented in the July 1989 review. [AmigaWorld review, pp. 12–13](https://electronicsandbooks.com/edt/manual/Magazine/A/Amiga%20World/AmigaWorld0507-Jul1989.pdf#page=14)

There's a [film of drawing a farm stand](https://youtu.be/lsVPZ8eQVL4) in it.

## Get it running

The tested release is the one-disk `CadEaseLib` image in the archive's
2.0 ZIP. It saves and opens projects with no registration prompt in this
setup. The same archive has the earlier commercial package, catalogued as
1987 and containing files dated 1988. Its first disk carries Workbench
1.2. The second carries the program and example projects. A 1994
catalogue distinguishes the standard HomeBuilders' CAD 2 from a Deluxe
bundle with the Contractor's Upgrade, Library 1 and DeckBuilders CAD.
The 2.0 disk used here contains the base set of parts and costing tools.
[2.0 disk](https://amigamuseum.emu-france.info/Fichiers/ADF/Utilitaires-Applications/Home%20Builders%20CAD%20v2.0%20%281990%29%28D.%20Scott-Morris%29%5BWB%5D.zip) · [Earlier disk 1](https://amigamuseum.emu-france.info/Fichiers/ADF/Utilitaires-Applications/Home%20Builders%20CAD%20%281987%29%28D.%20Scott-Morris%29%28Disk%201%20of%202%29.zip) · [Earlier disk 2](https://amigamuseum.emu-france.info/Fichiers/ADF/Utilitaires-Applications/Home%20Builders%20CAD%20%281987%29%28D.%20Scott-Morris%29%28Disk%202%20of%202%29.zip) · [1994 catalogue](https://electronicsandbooks.com/edt/manual/Magazine/A/Amiga%20World/AmigaWorld1004-Apr1994.pdf#page=81)

1. Boot Workbench. The 2.0 disk is a data disk and has no bootable startup
   sequence. Insert it as `CadEaseLib` and double-click `HomeBuilders_2.0`.
   From the Shell you can instead use `CD CadEaseLib:` and
   `HomeBuilders_2.0`. Give the program a few seconds to initialize.
2. For a hard-disk installation, copy the **whole** disk to a writable folder,
   then assign the old name to that folder. The program uses it to find part
   geometry, prices and helper executables even when projects live elsewhere.
   A tested arrangement is `Assign CadEaseLib: SYS:HBC`, then
   `CD SYS:HBC` and `HomeBuilders_2.0`.
3. The startup message **Custom Library NOT FOUND..continuing** is expected
   with this image. Wait for the drafting screen. The built-in library
   remains available. If the project chooser appears for a missing
   `Untitled` file, use CANCEL to start a new drawing.
4. Use a separate writable project directory. In FS-UAE you can mount a host
   directory as an Amiga hard drive named `Test:`. Keep all four files of
   each project together when moving it. FS-UAE may write `.uaem` filesystem
   metadata beside guest files.

The tested setup used FS-UAE 3.2.35, an A1200, Kickstart and Workbench 3.1,
2 MiB chip RAM and 8 MiB Fast RAM. Relative mouse mode gave usable drafting
input. F12+G toggles the emulator's input grab. Leave enough time for each
click to register and for the next prompt to appear. To bring Workbench
forward, use Left Amiga+N. Left Amiga+M cycles screens. To send the ARexx
commands below, start RexxMast in Workbench if it is not already running.
[FS-UAE keyboard shortcuts](https://fs-uae.net/docs/3/keyboard-shortcuts/)

## How the screen works

- The **Drafting Window** is the plan. Its rulers show location relative
  to the view, with X to the right and Y down. The number in the lower
  left counts records. One visible part can add several records.
- Hold the **right mouse button** over the top to show the menu bar. Move
  along it, down to the command, and sideways into a submenu if one opens.
  Release over the highlighted choice. A submenu may open on the left
  to fit the screen. The left button picks points and activates gadgets.
- An active command gives its instructions near the bottom of the plan.
  Some commands repeat. Click **STOP** in the upper-left corner to finish
  a repeating command or abort the next pick. To leave a requester use
  its own CANCEL or close gadget.
- Turn **Display > Cross Hairs On** on before beginning a drawing. As you
  move during a point pick, the orange lines and X/Y figures should track
  the pointer. Wait for that update before clicking. With crosshairs off,
  some box tools produced zero-length geometry even when the pointer
  appeared to move. If a count increases and the view is blank
  or shows a dot, use Undo or Clear and retry while watching the readout.
- **A click takes the point where the crosshairs are, which can be behind the arrow.** Move
  across the plan to the point and wait for the orange lines to reach it. A click just after
  the pointer has jumped, as with an absolute mouse in an emulator, records the old position.
- Slide the **PULL ME UP TO SEE** bar on the lower Amiga screen upward
  to reveal **Other Views**. Select an elevation with BACK, FRONT, RIGHT
  or LEFT on the View panel. Pull the drafting screen back over the
  lower screen to get the plan and menus again.
- **Undo!** is on the View panel. It successfully undid the last
  placement in testing. Clear and Open are separate project commands.
  Save before replacing the current drawing.

## First plan and placement recipes

### Frame wall and opening

1. Choose **Frame > Draw 3 1/2" Wall (10)**. Left-click the first point of
   a horizontal wall and then its other end. Move before each click and
   watch the X/Y. Click STOP once the line is there.
2. Open **Draw > Make Windows**, choose **24x40" Casement (35026)** and
   click the desired starting position on that wall. Click the side of
   the wall the casement should open toward. Use STOP to finish.
3. For a door, choose **Draw > Make A Door** and its style. Select a point
   on the wall, then its opening side when asked and its hinge position
   when prompted. For the plain **Doorway** pick both ends of the desired
   opening on the same wall. These door prompts were confirmed from the
   program's strings. The casement was tried end to end.
4. To label the plan, choose **Utility > Add Text**, click the text
   field, type a short label and accept it. Then pick the label's
   insertion point. In 2.0, reopening can append a tiny box-like glyph
   to the displayed label. The next save writes it into the label,
   one character longer each time that you open and save. A label holds 20
   characters. The field keeps the last one, so clear it with Ctrl+X first.
   **Project > Clear** leaves old labels in the saved `.TEXT` file, so restart
   the program before a new drawing that has text.
5. Use **Project > Save As** and follow the file steps below.

### Free-form foundation pad

1. Choose **Foundation > Define Pad**. The dialog starts at 4 inches.
   Click UP twice for a 6-inch pad and confirm with OK.
2. Choose **Foundation > Draw Pad > Free Form (391)**. Pick a starting
   point, two more points, then pick the starting point again to close
   the triangle. The status line tells you to return to the start.
3. The pad shows as a stippled surface. Save it as a separate project.
   Other free-form surface tools use the same pattern of successive
   vertices and returning to the first point. The in-program strings
   give a limit of twenty sides for a free-form surface.

For a complete building start at the site and foundation, set the current
height before drawing a story, and put floor, framing and openings at the
intended levels. Use the level filters and elevations to inspect what you
placed. Add joist, wall and floor finishes before running a cost report.

## Projects

| Project command | Action |
| --- | --- |
| Clear | Discard the open layout after the confirmation and start empty. |
| Open | Bring up HBCII Project Window. Enter the directory in the path field and confirm the field with Return. Enter the name in FILE or click a listed name. Click OK. |
| Print Top | Use the Amiga printer for the overhead drawing. |
| Print View | Use the Amiga printer for the current alternate view. |
| Save | Write the current project using its assigned name and path. Use Save As to choose a name first. |
| Save As | Choose a different name and path and write the project there. |
| Delete | Select a project to remove in the chooser. Keep your own copy before using it. |
| Quit | Return to Workbench. Save your work first. |
| Copyrights | Display the author's copyright information. |

In the project chooser, enter a path such as `Test:` or `Test:plans/`.
**New Path** asks the chooser to list that location. The UP/DN buttons
scroll the file list. Type the basename in FILE with **no extension**.
An Amiga string gadget can be cleared with Ctrl+X. Press Return to finish
editing the field, then click OK. A listed name can still fail to open
if a companion is missing. Verify a new save with **Project > Open** after
restarting the program. The list is based on `.COORDINATES`.

Keep `.COORDINATES`, `.TYPES`, `.CUSTOM` and `.TEXT` together. Version 2.0 reports **FILE NOT FOUND. TRY AGAIN** if any one of the
last three is absent. The 1987-labelled set's `house1` with all four
opened directly. Its `garage` has only coordinates and types. A working
copy with an empty `garage.CUSTOM` and an empty `garage.TEXT` opened
from a fresh Open. With a missing otherwise-empty companion, fix the
working copy and start a fresh Open. This approach preserves the disk
as supplied. The four-file examples include `wall` and `wall-window`,
which adds one casement to the same wall. Coordinates in the project data
use units of 1/60 inch.

## Utility

| Command | What to do |
| --- | --- |
| Edit Parts Costs | Open the separate price editor. See the estimating section below. |
| Set Ceiling Height | Use the numeric dialog to set height in inches for new framing. |
| Set Pan Z Increment | Set the distance in inches that UP and DN change the working/viewing height. |
| Set Current Height | Set the working elevation in inches for subsequently placed items. |
| Add Text | Enter a label and pick its insertion point. |
| Set Roof Pitch | Enter the rise per 12 inches of run before placing roofing. It starts at 5 in 12. |
| Draw/Freeform Line | Pick points for a non-building line. Read the command prompt for the repeat/stop behavior. |
| Add Dimensions | Pick the points to measure, following the prompt. Use Display to show or hide the result. |
| Deck Joist Size | The deck setup includes joist size and centers, in inches. |
| Floor Joist Size | Change the floor joist size in inches. |

The numeric requesters use UP and DN for small steps and UP 10 and DN 10
for larger ones, then OK or CANCEL. Pad thickness was checked this way.
Working height, pan increment and ceiling height are different settings.

## Display, scale and view

| Display command | What it changes |
| --- | --- |
| Show Dimensions / Hide Dimensions | Dimension graphics. |
| Cross Hairs On / Cross Hairs Off | Pick crosshairs and the live coordinate readout. |
| Show Current Level / Current And Below / Show All Levels | The floors or heights represented in plan. |
| Show Plumbing Only / Show Electric Only | Restrict the shown trades. |
| Show All | Bring the trades back into the drawing view. |
| Hide Plumbing / Show Plumbing | Toggle the plumbing display. |
| Hide Electric / Show Electric | Toggle the electrical display. |
| Hide Floors / Show Floors | Toggle floor visibility when inspecting framing or fixtures. |
| Switch Resolutions | Switch the drafting display resolution. The palette and screen position may change. |

**Scale > Scale** offers 900 × 600 ft, 450 × 300 ft, 90 × 60 ft,
45 × 30 ft, 18 × 12 ft, 9 × 6 ft, 18 × 12 in. and 9 × 6 in.
**Pan Home** returns to the reference position. **Zoom Point** lets you
indicate a focus point. **Z+** and **Z−** change scale. **PN**, **PS**,
**PW** and **PE** pan north, south, west and east. **UP** and **DN**
change the vertical interval, numerically shown below the buttons.
**BACK**, **FRONT**, **RIGHT** and **LEFT** pick a side view. The **OR.=** gadget cycles an orientation setting. The blank setting,
H and F were observed. **Undo!** reverses the latest placement.

## Landscape and Foundation

The menu families below were surveyed in the running version. A free-form
pad was exercised as above. Numbers in parentheses are program part codes.

| Command | What it places or sets |
| --- | --- |
| Landscape > Survey (500) | Give the altitude in feet in the box that opens (UP, UP 10, OK), pick a run of points at that height, then press STOP. |
| Add Trees (50000), Add Bushes (55000) | Pick positions for site symbols. |
| Add Pavement | Rectangular (600) or Free Form (601) pavement. |
| Show Topography / Hide Topography | Show or hide the survey overlay. |
| Foundation > Draw 8" Wall&Footer (310), Draw 12" Wall&Footer (330) | Axis-aligned foundation wall and its footing, picked by endpoints. |
| Draw 8" Angle (313), Draw 12" Angle (333) | Angled versions of the foundation wall and footing. |
| Define Pad | Set the pad thickness in inches. |
| Define Foundation | Choose Concrete, Block or Brick to set the foundation construction. Prompts include wall thickness, footer width and footer thickness. |
| Draw Pad | Rectangular (390) from opposite corners, or Free Form (391) by vertices. Set the thickness before picking points. |

## Frame

| Command | What it places or changes |
| --- | --- |
| Draw 3 1/2" Wall (10), Draw 6" Wall (30) | Pick wall start and end for horizontal or vertical framing. |
| Draw 3.5 Angle Wall (20), Draw 6" Angle Wall (40) | Pick endpoints for diagonal walls. |
| Draw Floor | Rectangular (200) or Free Form (201) floor. |
| Draw Roof | Gabled Roof (400), Half Gabled Roof (410) or Skylight (25000). Set the pitch first. Follow the shape and orientation prompts. |
| Add Insulation (190), Remove Insulation | Apply or remove insulation on selected framing. |
| Add 1 Step (67046), Add 5 Steps (67047), Add 8 Steps (67048), Add 13 Steps (67049) | Place stairs at the current height. |
| Add Wall Covering, RemoveWall Covering | Select a wall and its finish or remove the finish. |
| Add Rect. Ceiling (203), Free Form Ceiling (204) | Pick a rectangular or free-form ceiling. |
| Lumber | Pick a stock section and give its height in inches. Each pick then places one post. |

The wall-covering list runs from painted or papered sheetrock and plaster
through two paneling grades, brick, clapboard, siding, wood shingling and
stucco (170–180). The lumber sections span 5/4×4 and 5/4×6, 1×1 through
1×10, 2×2 through 2×12, 4×4, 4×6, 4×8, 6×8 and 8×8 (810–829).
The untried choices are listed from the 2.0 menus and part captions.

## Draw

| Command | What it places or changes |
| --- | --- |
| Make Four Walls | Pick two corners for the enclosing walls. Check the live crosshairs before both clicks. |
| Make Deck | Rectangular Deck,Req (70), Free Form Deck,FF (71), Right Rail (80), Angle Rail (83), or 1, 2, 5, 8 or 13 deck steps (67076–67080). Set deck joist values in Utility. |
| Kitchen | Right/angle counters and cabinets, island, stove, refrigerator, dishwasher, washer/dryer and kitchen sink. Pick endpoints for runs and follow the prompts for individual fixtures. |
| A Bath Tub (16000), Shower Stall (17000), Toilet (18000), Make A Bidet (19000) | Pick a location for the fixture, then orient it if requested. |
| Make Windows | Casements in 20, 24 and 40-inch widths and a 120 × 72-inch size (35019–35037). Pick a start on a wall and its opening side. |
| Make More Windows | Double-hung styles in 20, 26, 30, 32, 38 and 42-inch widths (35001–35018). |
| Make A Door | Plain doorway, exterior, interior, French, sliding glass, patio and garage doors (30000–30020). Select the wall and follow the opening and hinge prompts. |
| Lights ,Outlets etc. | Electric plug, electric switch, cheap and expensive lights and breaker box. Plugs and switches need a point on a wall, then the side that they face. |
| Make Sink | Kitchen sink, bathroom sink, corner sink, wash basin, water meter and water heater. |
| Make Floor Coverings | Hardwood, carpet, ceramic tile, cheap vinyl or expensive vinyl (210–250). Select a floor at one of its blue crosshairs. |
| Remove Floor Covering | Select the covering to strip. |

The captions include catalogue numbers rather than drawing record IDs.
Menus may place construction rows as well as the numbered part. The
casement is an example. The window and drawing procedures above were tried.
Other catalogue placements here are from the menus and prompts.

## Alter

For an **Item** operation, the program shows selection marks such as blue
crosshairs. Pick the mark for the part you intend to change. For an
**Area** operation, pick opposite corners of a bounding rectangle.
Follow the prompt for the new point, angle or height.

| Command | Operation |
| --- | --- |
| Copy Item / Copy Area | Select the source then choose the destination. |
| Move Item / Move Area | Select the source then choose the new location. |
| Delete Item / Delete Area | Select the part or bound the area to remove. |
| Rotate | Pick an item and adjust its angle. The angle requester has 90°, 45°, 5° and 1° steps. |
| Raise Item / Raise Area | Change the elevation for an item or selected area. |

This inventory comes from the 2.0 menus and command prompts. Undo was
tested separately. For multi-part assemblies, save a checkpoint before
experimenting with a move or a deletion.

## Estimating and Editparts

**Estimate > Show Cost Sum.** calculates the project total. **Show Item Cost**
asks you to pick an item at a selection crosshair. **Show Area Cost** applies
to a bounded area. The print commands are **Print Cost Sum.** for a total
report, **Print Cost Det.** for detail, **Print Item Cost** and **Print Area
Cost** for subsets, and **Print Aud.Trail** for the audit that relates
quantities and material, labor and overhead to individual items. The
utilities on the disk handle the calculation and report generation. The
numbers use the installed price library. Drag **PULL ME UP TO SEE**
up to read the entire report on screen. Both the summary and item
cost were checked for the single-wall example. Item costing listed framing labor, lumber,
nails and studs, for a total of 88.78 using the original price table.

Use **Utility > Edit Parts Costs** or run `Editparts` from Workbench.
Its window may be on the Workbench screen behind the drawing. Left Amiga+N
brings Workbench to the front. Click an editable value, type the new
number and press Return. The new value and total are shown immediately.
The columns are material cost, labor cost, overhead, units per day and
total cost. **UP** and **DOWN** page through the list. **SAVE ALL**
writes `CadEaseLib:cost.lib` and closes the editor. **CANCEL** exits
without committing an edit. **PRINT** offers a paper copy of the list.
In the test, changing the first row's material from 125.00 to 126.50
changed the total from 199.60 to 201.10. The editor also added a zero
end row when writing the price library. Keep a backup of the price
table before editing. The companion HomeBuilders Choice was sold for
changing underlying construction definitions.
[AmigaWorld review](https://electronicsandbooks.com/edt/manual/Magazine/A/Amiga%20World/AmigaWorld0507-Jul1989.pdf#page=14)

## Printing, IFF and ARexx

**Print Top**, **Print View** and the Estimate print commands use the
Workbench printer setup. Set a driver appropriate for the destination.
You can retrieve the item report even when printing fails.
Choose **Print Item Cost**, pick the selection crosshair, then copy
`RAM:item.file` from a Shell before starting another report. If Workbench
shows **Printer Trouble**, cancel the printer request. The report file
already exists. Graphics printer output remains unverified in this setup.
The disk does not have a DXF or plotter export command in its menus.

The included `screensave` utility, credited to C. Scheppner, takes an IFF
ILBM image of the front screen. Run it from the Shell or Workbench, give
it a writable filename and press Return when ready. It waits ten seconds
for you to bring the desired screen to the front. You may also get an
`.info` icon. Keep the IFF for an image and the project files for editing.
The disk's README pairs ScreenSave with ARexx `SEETOP` and `SEEPULL`.

If RexxMast is running, the application registers the **hbc2** host.
This script reached the running 2.0 application with return code 0 for
both documented commands.

```rexx
/* Home Builders CAD view commands */
address 'hbc2'
'SEETOP'
/* Send SEEPULL separately when the pulled-up view is wanted. */
```

For a clean IFF capture, start the ten-second timer, send `SEETOP` to
`hbc2`, then send `VIEWBACK` to bring the overhead picture to the front. Use the Amiga screen-cycle key to get
back to Workbench when finished. `EXIT` closed the CAD
application in testing. The executable also contains command names
`VIEWFRONT`, `VIEWBACK`, `CADFRONT`, `CADBACK`, `PULLFRONT`,
`PULLBACK`, `SPAWN`, `SAVE`, `SHOW`, `NORTH`, `SOUTH`, `EAST`,
`WEST`, `NEXT`, `DOWN`, `DELETE`, `ADD`, `PUT` and `INFO`.
The remaining argument syntax was not verified. Save before trying commands
that modify a project.

The other utility, `Poke $00`, is the disk's period workaround for
software that corrupts address zero. It was unnecessary in the tested
emulator.
