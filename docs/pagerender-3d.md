# Using PageRender3D v1.0 (Amiga, 1989)

[![A concrete flower urn](pictures/pagerender-3d.png)](https://youtu.be/upxJvNvE5YE)

PageRender3D (`Page3D` on disk) is a 3D modeller and renderer for the Commodore Amiga by Michael Abrams and
Mindware International of Barrie, Ontario. A model is a set of flat coloured facets with 3 to 6 corners,
measured in centimetres. You see it in perspective on a "page", as shaded, hatched, wire or ray-traced drawing,
and can save the object, the settings, the picture or an animation.

There's a [film of drawing a concrete flower urn](https://youtu.be/upxJvNvE5YE) in it.

## Starting it

- Disk 1 is the program and its shape library. Disk 2 holds example scripts, stills, videos, fonts and tools.
- The disk should be named **`Page3D`**: the Lib menu looks for its shapes in `Page3D:3Dlib/`.
- Start `Page3D` from Workbench by its icon, or from a Shell:

      stack 20000
      cd Page3D:
      Page3D

- No hardware key or manual word is asked for.
- Disk 1's Startup-Sequence sets a US keyboard map (`usa1`). For another keyboard change the `SetMap` line
.
- Disk 2 has `Page3D_68881` for a 68020 with 68881 maths chip. Without both, it crashes the machine.

**Today, in an emulator:** FS-UAE set to an A1200 with Kickstart 3.1 and 8 MB of fast memory runs it. Put the
disk's files in a folder used as a hard drive with the volume name `Page3D`, and boot with the three lines above
in `s/Startup-Sequence` (no Workbench is needed).

## The screen

- **The page**, the large area: a 320 x 256 picture with the X, Y and Z axes, and four small squares as
  guides. Z points up, X down to the left, Y down to the right. A cross marks the point you look at, a circle the
  centre of the work object.
- **28 buttons** in two rows under the page (see *The buttons*).
- A number box and a **slider** below the buttons: the amount for the command you are building.
- **The `3D>` command line** at the bottom right. Just type; no click is needed. Press Return to run a line.
  It shows only the last two or three lines. `Ctrl`+`X` empties the line.
- **The red stop button** appears left of the command line while the program is waiting for clicks or working
  (drawing outlines, picking, ray tracing). Click it to finish or to interrupt.
- **Menus** are Amiga menus: hold the **right** mouse button, move to a title and an item, let go.
  The titles are `Page3D`, `Setup`, `Lib`, `Object`, `Move`, `Script`.

Everything is done on one object at a time, the **work object**. Further objects can be kept in memory under
names and merged into one.

## A first job: draw a block, colour it, save it, open it again

1. Start the program. The page shows the empty axes and the command line `3D>`.
2. Menu **Object > Create Object > Flat**. A message says to outline a shape.
3. With the left button, click four points on the lower half of the page to make a rough rectangle, going
   clockwise. Then click on the first point again to close it (close to it is enough).
4. Click the **red stop button**. You are asked for the object depth in centimetres. Type `3` and press Return.
   You now have a slab with six facets.
5. The new object is called `my_file`. Type `paint f80` and press Return. The whole object turns orange (three hex digits: red, green, blue).
6. Type `rotate z 30` and press Return. The object turns about the vertical line through its centre mark, which
   for a drawn shape is the middle of the page.
7. Type `move z 5` and press Return. It rises 5 cm, a long way on screen because it is close to your eye.
8. Type `save work as Page3D:block` and press Return. This writes the file `block` on the program's disk.
   **Do not leave out the path:** a bare name is saved in `RAM:` and is lost when the Amiga is switched off.
9. Menu **Page3D > Quit**, then press Return to confirm.
10. Start `Page3D` again and type `load Page3D:block`. The reply is `"block" has 6 facets` and the block is back,
    orange, where you left it.

To keep a picture too: `save iff as Page3D:blockpic` writes an IFF ILBM picture of the page (not the buttons or
the command line), which paint programs can read.

A shape is only made when its outline is closed **and** you then press the stop button and give a depth. A depth
of `0` gives a single flat facet. An outline left open is thrown away.

## Files

`Page3D > Load File` loads three kinds of file and tells them apart itself. `Page3D > Save File` offers
`Work Object`, `Setup File` and `Picture (IFF)`. Animations are made separately (see *Animation*). No file has a
required extension. There is no import or export of other 3D or CAD formats.

| Kind | Made by | Contents |
| --- | --- | --- |
| Facet file ("Work Object") | `save work as NAME` | the object, plain text |
| Setup file | `save setup as NAME` | the settings, plain text |
| Picture | `save iff as NAME` | the page as IFF ILBM |
| Animation | `anim NAME`, `save anim`, `anim off` | IFF ANIM |
| Script | a text editor, or `record to NAME` | commands, plain text |

The requester keeps the last name in its name box: click in the box and delete it before typing a new one.
**The current drawer is `RAM:` when the program starts.** A name without a path is loaded from and saved to the
RAM disk, which is emptied when the Amiga is switched off or reset. Give a path (`Page3D:block`, `DF1:block`), or
first set the drawer with `Page3D > Disk:Drawer` or `drawer Page3D:`.

With **Create Icons** on (as it starts), every saved file gets a Workbench `.info` icon beside it. The icons open
text files with `Sys:Utilities/More`, pictures with `Sys:Utilities/Display` and animations with
`Sys:Utilities/ShowANIM`.

### The facet file

This is the drawing format. It is plain text with Amiga line ends (LF only) and you can write it in any editor.
One file holds **one object**. This complete file is a small pyramid with five facets:

    facet   cart   pyramid
    center  0.000  0.000  0.000
    axis  theta 0.000   phi 0.000

    f00   0 0 8   5 5 0   5 -5 0
    0f0   0 0 8   5 -5 0   -5 -5 0
    00f   0 0 8   -5 -5 0   -5 5 0
    ff0   0 0 8   -5 5 0   5 5 0
    888   5 5 0   -5 5 0   -5 -5 0   5 -5 0

Save it as `pyramid` on a disk and type `load Page3D:pyramid` (with your path).

- Line 1: `facet`, the coordinate system, a name.
- Line 2: `center`, then x y z of the object's centre (the point it turns and scales about). It is taken as
  written, not worked out from the corners.
- Line 3: `axis`, the object's rotation axis as two angles in degrees. `theta 0 phi 0` is straight up.
- Line 4: empty.
- Then one line per facet: a colour of three hex digits (`f00` red, `0af` the program's default blue), then
  x y z for each corner. Spaces separate the values.
- **Corners go clockwise as seen from the front** (from outside a solid). A facet seen from behind is not drawn.
  If a file loads and counts correctly but parts are missing, reverse those corner lists.
- **3 to 6 corners.** One line with 2 or with 7 or more corners makes the whole file fail.

Coordinate systems: `cart` (x y z), `cyl` (rho phi z), `spher` (radius theta phi; theta from the Z axis, phi
from the X axis) and `tetra`. A file is saved back in the system it was loaded in; the `csys` setting does not
convert it.

The loader is strict. It refuses the whole file, with `Error in "NAME"; line N`, for: tabs or commas between
values, a facet split over two lines, a two-digit colour, CR LF line ends, a missing `center` or `axis` line,
an empty line before `facet`, or a second `facet` header. A file without a header gives
`Not Facet, Setup or IFF File`. Capital hex digits, numbers such as `+8.0` or `.5`, a missing last newline and a
file with no facets are accepted. Saved numbers have up to three decimals, and arithmetic is approximate (90
may come back as `89.999`).

### The setup file

Plain text: a first line `setup     filename: NAME` (indented), then a table of names and values for the settings
in the Setup menu and more (drawing modes, light, page size, distances, observer position, array spacing,
icons, centres, printer columns and so on). `load NAME` restores them all. To change one, set it in the program
and save again. The background colour is stored but did not change the screen when loaded (`paint bg` does).
After loading a setup the screen colours may look wrong until the next redraw (`draw`).

## Making shapes

### Flat shapes and slabs: Object > Create Object > Flat

Click the corners with the left button and finish by clicking on the first point (`Outline Shape`). The right
button undoes lines. You may outline further shapes; click the stop button when done, then type
the depth in cm. With a depth you get a closed slab (four corners give six facets); with `0`, flat facets.
An outline of more than six corners is split (eight corners become a six-cornered and a four-cornered facet).
A second outline drawn inside the first is a separate facet, not a hole. Shapes drawn before anything had been
painted were black (`000`). The closing click is sometimes missed: wait for `Make other shapes or Hit Stop Gadget`
before pressing the stop button, or the outline is dropped.

### Turned shapes: Object > Create Object > Cylindrical

Outline a **closed** profile to one side of the vertical axis line; a mirror image is drawn on the other side as
you go. Click the stop button, then give the number of sides (type it and press Return, or use the slider). The
profile is turned about the vertical axis: a four-cornered profile with 8 sides gives 32 facets. An outline not
closed before the stop button is dropped. The new object is called `my_file` until you save it.

### Where drawn shapes are

A shape you outline is built **on the page itself**, facing you, not at the origin. With the starting view (eye
at 75, 75, 75 and page 30 cm from the eye) that is about 100 cm from the origin: the saved centre is near
57.7, 57.7, 57.7 and the object's axis is `theta 35.264 phi 225`. That centre is the middle of the page, not the
middle of your shape, so turning and scaling work about that point. `move to 0 0 0` (Move > Object > To 0 0 0)
brings it to the origin, where it looks much smaller because it is now far from the page.

### Ready-made shapes: the Lib menu

- **Load Figure**: a box of names: `tri sqr hex cube hexbk star tetra elbow cyl` and `fig1` to `fig21`.
  Hold the right button, move into the box and let go on a name.
- **Load Letter**: A to Z, `$` and `?`. **Load Number**: 0 to 9.
- **Disk:Drawer**: where the library is (`Page3D:3Dlib/` at first).

The same from the command line: `load lib star`, `load lib fig5`. The library drawer also holds shapes that are
not in the menus, such as `chiclets`, `cyl2`, `cyltube`, `hexbar`, `hexmat`, `hextube`, `hshoe`, `pent`, `trimat`
and `tube`. Library objects are centred on the origin with a vertical axis.

## The menus

### Page3D

| Item | What it does |
| --- | --- |
| Disk:Drawer | Chooses the drawer for loading and saving (`drawer NAME`). |
| Load File | Loads a facet file, setup file or IFF picture (`load NAME`). |
| Save File > Picture (IFF), Setup File, Work Object | `save iff as`, `save setup as`, `save work as`. |
| Edit File | Opens a text file in AmigaDOS `ED`, which must be in `C:`. |
| Delete File | Deletes a file after `Press RETURN to Confirm DELETE` (`delete NAME`). |
| Anim File > Create Anim File, ShowANIM -L, ShowANIM -C | Record and play animations. |
| Ray Trace | `ray trace`. See *Drawing and rendering*. |
| Print > Display, 3D> CLI | Prints the page, or the command-line text, on a graphics printer. `print` answers `Check that your Printer is ON then Press RETURN`. |
| Free Memory | `free`: bytes free and about how many more facets fit. |
| Amiga Dos > NewCli, Info, Dir, List | Opens a Shell, or runs these AmigaDOS commands. |
| Functions Keys | Lists the function keys: F1 Flip Screens, F2 WBench Up-Down, F3 Overscan On-Off, F4 Pointer On-Off, F5 UnDo Last Command, and keys you have defined. |
| Setlace | Changes Workbench interlace (`setlace on`). |
| Create Icons | On/off: write a `.info` icon with each saved file (`icons off`). |
| Quit | Asks `Press RETURN to Confirm QUIT`. |

### Setup

| Item | What it does |
| --- | --- |
| Auto Draw | Redraw after each command (`autodraw on/off`). With it off, type `draw`. |
| Auto Clear | Clear the page before redrawing (`autoclear`). |
| Draw Modes > Fill | Solid shaded faces, the normal mode (`dmode fill`). |
| Draw Modes > Outlined | Adds dark edges (`outline on/off`). |
| Draw Modes > Lines | Hatched faces with edges (`dmode lines`). |
| Draw Modes > Wire Frame | Edges only (`dmode wire`). |
| Draw Modes > Work Enhanced | Picks out the work object; on at first. |
| Draw Modes > FrontFacetsOnly | Draws only facets seen from the front; on at first. |
| Draw Modes > Dither Level Off 1 3 7 | Mixing of shades; 7 at first (`dither off`, `dither 3`). |
| Stereo > Red-Blue | A picture for red/blue glasses (`stereo red-blue`). |
| Stereo > X-Specs | For Haitex X-Specs LCD glasses; needs interlace and a width of at most 512. Left-Amiga+Space swaps the eyes. |
| Stereo > Off | `stereo off`. |
| Light > Off, Natural, More, Strange | Lighting; More at first. Off shows each facet in its full colour (`light off`). |
| Wattage 800 | Strength of the light; lower is darker (`watts 100`). |
| Display > Hires, Interlace, Ham Mode | `hires on`, `lace on`, `ham on`. Ham needs 6 bitplanes and excludes Hires. |
| Display > DualScreen | Two screens to draw unseen and swap; not with interlace or Ham. |
| Display > BitPlanes 1-6 | 5 at first (`bitplanes 3`). Low resolution up to 5, hires up to 4, Ham 6. |
| Page Size > Pixels Width, Height | 320 x 256 at first (`page width 400`, `page height 400`). Changing the width also changes the page size in cm and DistOPP (width 200: 15.62 cm, 23.72). |
| Page Size > Overscan Full, Half, Quarter, Eight | Page sizes as overscan screen or fractions (`page full`, `page half`). PAL overscan is 768x580. |
| Page > Dimensions Width, Height | Size of the page in cm, 25.0 x 18.8 at first (`page dimension width 25`). |
| Page > Positions X Pos, Y Pos | Shifts the view on the page (`page position x .5`), used for poster tiles. |
| DistOPP 30cm | Distance from the eye to the page (`distopp 40`): the strength of perspective and size. |
| Printer > Columns, Rows | Print size in printer dots (`printer cols 640`). |
| Genlock | For mixing with video (`genlock on`). |
| Default | Back to the starting settings (`default setup`). |

### Object

| Item | What it does |
| --- | --- |
| Create Object > Flat, Cylindrical | See *Making shapes*. |
| Object Editor | Point and facet editing; see below. |
| Merge > Pick Object, All Objects | Joins objects in memory into one (`merge a b`, `merge all`). |
| Erase All | Removes everything (`erase all`). |
| Erase All > Facets | Pick facets to remove. |
| Erase All > Back Facets | Removes facets now facing away (`erase backs`): a cube keeps 3 of 6. |
| Erase All > Off Facets | Removes facets off the screen. |
| Rotation Axis | Sets the object's axis (`rotation axis THETA PHI`); then `rotate DEGREES` turns about it. |
| Array > Rectangular | Copies in a grid: `array NX NY NZ` (`array 2 2 1` gives four). |
| Array > Spacing x, y, z | Distance between copies, 15 cm at first (`array spacing y 30`). |
| Array > Hex Array, Hex Spacing | Copies in hexagonal rings: `array hex 1` gives 7, `array hex 2` gives 19 (`array hex spacing 30`). |
| Form Into > Arch, Crevice, Dome, Funnel, Wave | Bends the object: `arch x 1`, `crevice x 1`, `dome z 4`, `funnel z 2`, `wave x 3`, `wave radial 3 10`. |
| Forge Into > Cone, Cylinder, Sphere | Wraps it about the z axis: `cone 20` (degrees), `cylinder 20`, `sphere 20` (radius, cm). |
| SubDivide Facets > Triangle | Each triangle into 4 (`subdivide triangles into triangles`). |
| SubDivide Facets > Into Tri | Into triangles (`subdivide into triangles`): a square gives 2. |
| SubDivide Facets > Angles | Lines from the middle to the corners (`subdivide facet angles`): a square gives 4 triangles. |
| SubDivide Facets > Lines | Lines joining the middles of the sides (`subdivide facet lines`): a square gives 4 squares. |
| SubDivide Facets > Long | Halves long facets (`subdivide long facets`). |
| SubDivide Facets > Bent Facets | Splits facets that are not flat into triangles (`subdivide bent facets`). |
| Extrude Facets | `extrude 5`: gives a face depth (a square becomes a closed 6-facet box). |
| Twist Facets | `twist 3`: degrees of twist per cm. |

Forming and forging move corners, so **subdivide first** to get a smooth bend. A forge can answer
`COMMAND ABORTED` / `This command is too destructive for this object` and restore the object: a flat sheet lying
round the z axis is such a case. Stand the sheet upright and move it away from the axis first.

### Object Editor

The buttons are replaced by an editing panel:

- **Exit** returns to the normal buttons.
- Five picture buttons subdivide **one facet**: Triangle, Into Tri, Angles, Lines, Long. Choose one, then click
  a facet (`Select FACET to Subdivide`).
- **SubDv FCT / SubDv OBJ** chooses whether a facet or the whole object is subdivided.
- **Move Pt** with **x y z** and the slider: set the amount and the axis, then click on a facet near the corner
  (`Select Points to Move`). The corner moves at once, in every facet that shares it. `Not a facet. Try Again.`
  means you missed.
- **CSys Cart / Spher / Cyl**: the coordinate system for moving points.
- **UD** undoes, **D** redraws.

### Move

Most items here only **type the start of a command** and answer `Enter direction and amount`. Finish it with a
direction (arrow buttons) or an axis (x y z) and the slider, or type the rest and press Return.

| Item | What it does |
| --- | --- |
| Object > Center | types `move ctr `: moves the object's centre mark, leaving the facets where they are. |
| Object > To 0 0 0 | `move to 0 0 0`: moves the object to the origin. |
| Object > To Front | `move to front`: moves the object onto the page, about 100 cm from the origin. |
| View Point | types `move view `: the point looked at, at first 0 0 0. |
| Observ Point | types `move obs `: the eye, at first 75 75 75. |
| Light Source | types `move light `. |
| CSys Origin | types `move csys `: the origin of the coordinate system. |
| Gord Origin | types `move gord `: the centre for `gord` movements. |
| Look > At Object | Turns the eye to the object (`look at object`). |
| View > Top, Side, Front, 45 Degree | Standard views (`view top`, `view side`, `view front`). |
| Coord System > Cartesian, Cylindrical, Spherical, Tetrahedral | The system used for moving (`csys cart`, `csys spher`). It does not change how files are saved. |

### Script

| Item | What it does |
| --- | --- |
| Record To > file, printer | Writes each command that follows into a script file (`record to NAME`), button and mouse actions too (`erase (3)`). Recording to an existing file adds to its end. Or records to the printer. |
| Record Off | Ends recording (`record off`). |
| Read | Runs a script (`read NAME`). |
| Edit, Delete | Edit a script in `ED`, or delete it. |

## The buttons

Most buttons **type a word on the command line**, so you can build a command with the mouse. Buttons for an
amount give you the slider: drag it and let go, and the number is added and the command runs.

| Top row, left to right | |
| --- | --- |
| **GO** | `go ` (move the eye: `go back 50`) |
| Hooked arrow | `gord ` (move about a centre point) |
| Two eyes | `look ` |
| **M** | `move ` |
| Curved arrow | `rotate ` |
| Arrow from corner to corner | `stretch ` |
| Arrows pointing inwards | `cyclic ` |
| Divided square with arrows | `mirror ` |
| Two boxes | `repro`, run at once: makes a copy of the object in the same place, as a new object which becomes the work object |
| **Wk** | Pick the work object: click a facet of it, or the stop button to give up |
| Slanting brush line | Opens the paint panel |
| **Er** | Opens the erase panel: **Object** (erases the work object at once), **Pick Object**, **Pick Facet**, **UD**, **Exit** |
| **UD** | `undo`, run at once |
| **D** | `draw`, run at once |

| Bottom row | |
| --- | --- |
| Up, down, left, right arrows | Direction words after `go`, `gord`, `look`, `move` (`go up`, `look down`, `move left`, `gord right`) |
| Circled cross, circled dot | `forward` (away from you), `back` |
| **x y z** | The axis, after `move`, `rotate` and the rest |
| Cross-shaped mark | `centers off` / `centers on` (the centre marks) |
| Three-legged mark | `axis off` / `axis on` (the axes and guides) |
| **Clr** | `clear` (empties the page; the object stays) |
| **{ }** | Opens a group with `{`, and closes it when pressed again |
| **\*** | After the closing `}`: the repeat count, chosen with the slider |

With no object loaded, buttons such as **M** answer `First load a facet file`.

Examples. Press **M**, press **x**, drag the slider and let go: `move x 18` appears and runs. Press **{ }**,
**M**, **x**, drag the slider, **{ }**, **\***, drag the slider to 2: the move in the group runs twice.

### The paint panel

The brush button replaces the buttons with three sliders **R G B**, the colour they make with its three digits
under it, and:

| Button | Paints |
| --- | --- |
| Object | the work object (`paint 9af`) |
| Pk OBJ | the object you click (`Pick object to paint`) |
| Pk FCT | the facet you click (`paint (3) 0af`: facet number 3) |
| BkGrnd | the background (`paint bg 0af`) |
| Reg0 | colour register 0 (`paint reg0 0af`) |
| Detail | axes, guides and lines (`paint detail 9af`) |
| UD | undo |
| Exit | back to the normal buttons |

Typed: `paint f80` colours the whole object; `paint +b` and `paint -r` move one of red, green or blue a step up
or down.

## Drawing and rendering

The page is redrawn after each change. `draw` redraws, `clear` empties it. **Ray Trace** (`ray`) renders the
view properly, line by line (`ray tracing...`). It is very slow on a plain 68020 or 68000 Amiga: a single cube
takes minutes. The red stop button ends it; wait for it to finish before typing. It does not work with stereo
on (`Can't ray trace in stereo`).

## The command line

Commands are words followed by values; `;` separates several on a line. On the command line put a space on both
sides of it: `move x 1 ; move y 2` works, `move x 1; move y 2` answers `Incorrect argument format`. In scripts many have short forms:
`m` move, `r` rotate, `e` erase, `d` draw, `l` load, `w` work, `nn` newname.

**Files**

| Command | |
| --- | --- |
| `load NAME`, `load lib NAME` | load a file, or a library shape |
| `save work as NAME`, `save setup as NAME`, `save iff as NAME` | save; scripts also write `save iff NAME` |
| `drawer NAME`, `drawer lib NAME` | current and library drawers |
| `delete NAME`, `copy`, `rename`, `makedir`, `type`, `dir`, `list`, `info` | file commands |
| `read NAME` | run a script |
| `anim NAME`, `save anim`, `anim off` | make an animation |
| `showanim -l NAME`, `showanim -c NAME` | play one |

**The object**

| Command | |
| --- | --- |
| `move x|y|z CM`, `move phi DEG` | move |
| `move to 0 0 0`, `move to front` | |
| `move ctr x CM` | move only the centre mark |
| `rotate x|y|z DEG`, `rotate DEG` | turn about an axis, or about the object's own axis |
| `rotation axis THETA PHI` | set that axis |
| `stretch x F`, `stretch yz F` | scale by a factor along one or more axes |
| `mirror x` | add a mirrored copy (same object) |
| `ffo off` | the same as switching off Draw Modes > FrontFacetsOnly |
| `repro` | copy the object in place; the copy is a separate object and is now the work object (`merge all` joins them) |
| `cyclic z N` | N copies spaced round the z axis |
| `array ...`, `arch`, `crevice`, `dome`, `funnel`, `wave`, `cone`, `cylinder`, `sphere`, `subdivide ...`, `extrude`, `twist` | as in the Object menu |
| `paint RGB` | colour |
| `erase all`, `erase backs`, `erase off`, `erase NAME` | remove (`erase NAME` from ReadMe scripts) |
| `undo` | take back the last change |

**Several objects.** `newname a` (or `nn a`) gives the work object a name and keeps it; load or make the next
one and `newname b`. `work a` makes `a` the work object again, `merge a b` or `merge all` joins them. Save
writes only one object, so merge first to keep everything.

**View and settings**: `view top|side|front`, `look`, `go`, `gord`, `csys`, `distopp`, `light`, `watts`,
`dmode`, `outline`, `dither`, `stereo`, `hires`, `lace`, `ham`, `bitplanes`, `page ...`, `autodraw`,
`autoclear`, `axis on|off`, `centers on|off`, `icons on|off`, `genlock on|off`, `printer cols|rows`,
`default setup`.

**Other**: `echo TEXT`, `free`, `print`, `title`, `wait`, `pause`, `scroll`, `pointer`, `wbench`, `newcli`,
`run`, `quit`.

**Calculation**: variables `var0`... and `num0` to `num9` can be set and used as values:
`num1=sqrt(16)` answers `num1 = 4.000`; `rotate z var0`. Functions: `sin cos tan asin acos atan sinh cosh tanh
exp pow log sqrt abs`.

## Scripts

A script is a text file whose first line is `script   NAME`, followed by commands, one per line or separated by
`;`. `{ ... }*N` repeats a group, `^` starts a comment:

    script   spin
    ^ ten steps of a turn
    { rotate z 36 }*10

Run it with `read Page3D:spin` (or set the drawer first). A script **stops at the first command that fails**, sometimes without a visible
message; put `echo` lines in to find where. Disk 2's drawers `SimpleScripts`, `BasicScripts`, `Stills`,
`Videos` and `FontScripts` are good examples: give `drawer` their path first, then `read`.

## Animation

In a script (or typed):

    anim Page3D:spin.anim
    { rotate z 15; save anim }*6
    anim off

Each `save anim` adds the current picture as a frame to an IFF ANIM file. Three bitplanes and a smaller page
save time and space. Play it from **Page3D > Anim File > ShowANIM -L** (once through) or **-C** (round
and round), or type `showanim -l Page3D:spin.anim`. The player is `ShowANIM`, looked for in `C:`, the root of the
disk and `Utilities`. While it plays: down arrow pause, up arrow continue, right arrow one frame,
left arrow restart, function keys speed, `Esc` or `Ctrl`+`C` quit. For a seamless loop with `-C`, the last two
frames must be exactly the same as the first two. `showanim -c200 +6 NAME` in disk 2's scripts sets
looping and frame timing.

## Stereo, video and printing

- **Red-Blue** stereo draws a two-colour picture for red/blue glasses. **X-Specs** drives LCD shutter glasses
  on the joystick port; disk 2's `Tools/X-Specs` shows saved X-Specs files afterwards.
- **Genlock** is for putting the picture over video.
- **Printing** uses the Amiga's printer driver from Preferences and needs a graphics printer.
  `printer cols` and `printer rows` set the size in dots. For a poster, print several pages while shifting
  `page position`.

## Keys

| Key | |
| --- | --- |
| Return | run the command line, or accept an amount |
| `Ctrl`+`X` | empty the command line |
| F1 to F4 | flip screens, Workbench up/down, overscan on/off, pointer on/off |
| F5 | undo the last command |
| other function keys | can be given your own commands; `Functions Keys` lists them |

## Traps

- **A name without a path goes to `RAM:`** and is gone after switching off.
- `stretch x -1` mirrors the corners but keeps their order, so the faces point the other way and vanish.
- **A facet with its corners the wrong way round is invisible**, though the file loads and counts it.
- **Seven or more corners** on one line, a tab, a comma or a CR LF line end refuses the whole facet file.
- One object per file. `merge all` before saving if you keep several.
- Drawn shapes are about 100 cm from the origin, on the page (see *Where drawn shapes are*). World-axis
  commands such as `cyclic` and the forges work about the origin's axes, so `move to 0 0 0` first.
- Releasing the right button over a menu item runs it. Move off the menu to back out.
- An outline not closed, or not followed by the stop button and a depth or side count, is lost.
- `cylinder`, `sphere` on the wrong shape: `This command is too destructive for this object`.
- `wattage 100` is not a command (use `watts 100`); `funnel 4` and `cylinder z 8` give
  `Incorrect argument format` (use `funnel z 2`, `cylinder 20`).
- Very large copy commands run out of memory (`No Can Do, Not Enough Memory`); `free` tells you the room left.
