# Using VersaCAD Design 5.3 (DOS, 1988)

[![The face board of an old shop clock](pictures/versacad.png)](https://youtu.be/dfVsVktoopc)

VersaCAD Design is a CAD system for DOS PCs from Versacad Corporation (earlier T&W Systems). The 3D
program's start screen also credits Leyland Watson Noble F. S. Limited and Company (consultant:
Dr G. D. Mallinson, University of Auckland). Version 5.3 has:

- **Drafting (2D)**: drawing, editing, dimensions, hatching, symbol libraries, plotting and macros
- **Modeling (3D)**: solids and surfaces, views, hidden-line and shaded pictures, export to 2D
- **Bill of Materials**: counts the library symbols in drawings and prices them
- **utilities**: plotting, DXF, IGES and TWGES translators, menu and message customising

It saves and reopens its own files. No serial number, password or dongle is asked for.

There's a [film of drawing a face board for an old shop clock](https://youtu.be/dfVsVktoopc) in it.

## Contents

- [Read this first](#read-this-first)
- [Getting and installing it](#getting-and-installing-it)
- [Running it today in DOSBox-X](#running-it-today-in-dosbox-x)
- [How the program works](#how-the-program-works)
- [How to do things](#how-to-do-things)
- [2D: keys, input and snap](#2d-keys-input-and-snap)
- [2D: Add](#2d-add) · [Modify](#2d-modify) · [Construct](#2d-construct) · [Group](#2d-group) ·
  [Hatch](#2d-hatch) · [Dimension](#2d-dimension) · [Inquire](#2d-inquire)
- [2D: Properties, Switches, Units](#2d-properties-switches-units)
- [2D: Filer, Window, Library, iNput](#2d-filer-window-library-input)
- [2D: Output and plotting](#2d-output-and-plotting) · [Macros and CPL](#macros-and-cpl)
- [3D Modeling](#3d-modeling) · [3D object editor](#3d-object-editor-create)
- [Bill of Materials](#bill-of-materials)
- [Utilities and translators](#utilities-and-translators)
- [Configuration (ENVIRO)](#configuration-enviro)
- [Files](#files)

## Read this first

- **Menus are worked by letter.** Press the capital letter in the name: `Add` is A, `eXit` is X,
  `iNput` is N. Q goes back.
- **Finish a command with Q, not Escape.** Escape throws away what the command has done: lines just
  added, text just typed, copies just made, **dimensions just made**. After dimensioning, avoid
  Escape altogether until you have saved.
- **In a typed input mode, letters go into the number field.** Switch back to the mouse (F1, M in
  2D; F1, D in 3D) before using a menu letter.
- **Old text stays in a name field.** Typing overwrites it in place. Press **Ctrl-End** before
  Enter, or the tail of the old name is kept.
- **Modify works on the blinking object only**, not on one you select first.
- **Filer > New does not reset settings.** Units, switches, grids, properties and dimension
  settings stay. Filer > Get brings in those saved with the drawing.
- **Set the units before you draw.** Once the workfile has objects they cannot be changed.
- **3D Inquire gives wrong areas and volumes at its default step of 1 inch.** See
  [3D Inquire](#inquire).
- **Some copies of disk 1 have a damaged `VPROMPT.EXE`.** See
  [below](#the-damaged-vpromptexe).

## Getting and installing it

Disk images of 5.3 are [at WinWorld](https://winworldpc.com/product/versacad/53): ten
5.25-inch 1.2 MB disks. Disks 1–5 are the program. Disks 6–10 are samples.

The installer needs a PC with 640K and a hard disk (here C:). 7-Zip opens the disk images. Put the
files of disks 1–5 together in one folder, or swap the disks when asked.

1. Put a `COMMAND.COM` in the root of C:. The installer stops without it. In DOSBox-X type
   `copy z:\command.com c:\`.
2. Put disk 1 in drive A:, **stay on C:** and type `a:install c:`. The drive letter is required.
   Typed from the `A:` prompt, the installer refuses with `ENVIRO.EXE was found on the root
   directory`.
3. Choose **F1, Standard configuration**. It copies to `C:\VCAD53`.
4. F1 adds `files=40` to `CONFIG.SYS` and `path=\vcad53\utils` to `AUTOEXEC.BAT`, keeping `.BAK`
   copies; F2 skips this. The path is for the [translators](#utilities-and-translators).
5. It runs [`enviro`](#configuration-enviro) to choose the devices. **I** is the input device,
   **N** goes to the next screen, where **O** is the plotter, and on the one after that **S** is the
   screen. In each list of devices a letter jumps to names starting with it, Space and Backspace
   step, and Enter moves to the next question. **X** saves. For an emulator choose
   **Microsoft Bus Mouse**, **Hewlett Packard 7475** and **Video Graphics Array, 640x480, 15
   colors, single**.
6. It lists the driver files chosen: **Y** to go on (N runs `enviro` again).
7. **F1** copies only the chosen drivers, **F2** copies them all. Take F2, so that you can change
   the screen or plotter later without the disks.
8. Answer whether to install the 2D module, the 3D module and the Bill of Materials module, and
   press a key at each `Insert Master Disk #2 in drive A:` to `#5` prompt.
9. It says to reboot. Then type `VCAD53`.

`reinstal.bat` on disk 1 is there to copy the device drivers again.

The installer puts the sample drawings `2DHOUSE`, `BRACKET`, `CABIN` and `ISOFLNG` in
`C:\VCAD53\V2D\DRAW`. Disks 6–10 hold more: copy `.2D` drawings to the same folder and `.3D`
scenes to `C:\VCAD53\V3D\SCENE`. They also hold shaded views (`.SHD`).

### Starting and leaving

Type `VCAD53` in the root of C:. The batch file runs `cd \vcad53`, then `ega` (the screen driver,
which stays in memory) and `vrun` (the main menu). If you run `vrun` without the driver you get
`Graphics device driver not installed`.

| Key | Main menu |
|---|---|
| D | Drafting (2D) |
| M | Modeling (3D) |
| B | Bill of Materials |
| O | [Output Utilities](#output-utilities) |
| T | [Translators](#translators) |
| C | [Customization](#customization) |
| E | Environment ([ENVIRO](#configuration-enviro), then a list of the chosen driver files) |
| S | System: a DOS prompt. Type `exit` to return |
| X | eXit to DOS (`Exit VersaCAD Design (Y/N) ?`) |

To leave the 2D program, press Q until you are at DRAFTING, then **X**. **Y** removes the workfile,
**K** (Keep) leaves it to come back next time. If the drawing could not be saved the program keeps
the workfile even on Yes.

## Running it today in DOSBox-X

DOSBox-X runs it with these settings:

```
[sdl]
autolock=true
[dosbox]
machine=svga_s3
[cpu]
cputype=486
cycles=fixed 30000
```

- **Installing.** Mount a folder for C: and the folder of disk files as a floppy:
  `mount c <folder>`, `mount a <folder> -t floppy`, then follow
  [the steps above](#getting-and-installing-it).
- **Screen.** The installer's VGA choice is 640x480. An [800x600 mode](#800x600-screen) can be
  added by hand.
- **Mouse.** Choose **Microsoft Bus Mouse** in the installer. It works with DOSBox-X's built-in
  mouse; no `mouse.exe` is needed. **The mouse must be captured** by DOSBox-X, or movement is
  ignored: with `autolock=true`, click in the window. The driver counts movement rather than
  reading a position, so the program's cursor does not follow your desktop pointer. It starts at
  the lower left corner, where it may not be visible: move up and right.
- **Function keys.** DOSBox-X takes some keys that the program uses: **Ctrl+F9 closes the
  emulator** and Ctrl+F5 never reaches the program; Ctrl+F2, Ctrl+F6 and Ctrl+F10 are also bound.
  Open the mapper editor (menu Main > Mapper editor, or host key + M), delete the bindings on those keys and save.
- **Utilities.** DOSBox-X does not run the `AUTOEXEC.BAT` in the mounted folder, so set the path
  yourself: `set path=z:\;c:\vcad53\utils`.

### 800x600 screen

The program comes with no entry for a plain VGA-type 800x600 mode that suits this setup, but its
EGA/VGA driver (`ega.com`) takes one. Add these lines to `C:\VCAD53\ENVIRO.CFG`, **with DOS
(CR LF) line ends**, just before the line beginning `SCREEN: vga1`:

```
SCREEN: vga800 ega.com n y n n n 15 - - - - -
.TITLE: VGA BIOS mode 6A, 800x600, 15 colors, single
.PARAMS: 7B 1 799 599 106 0
.MONITOR: 8513
..TITLE: 8513 color monitor, 12"
..PARAMS: 1.00
```

(The last number but one in `.PARAMS` is the BIOS video mode 6Ah, written in decimal.) Then:

1. `cd \vcad53` and `enviro`.
2. Press N twice for the screen menu, then **S**, Screen configuration.
3. Press **V**. The new entry comes first among the V names; check that the title above shows
   (Space and Backspace step through the list).
4. Enter through the remaining fields, then **X** to save. Start the program again with `VCAD53`.

This needs `machine=svga_s3`.

### Display list

Off as installed. It keeps a copy of the picture in memory so that the keypad can pan it. Run
`enviro`, press 3 (screen menu), S, Enter past the adapter and hardware-feature questions, and at
`What type of display list hardware is to be used by the Drafting program?` press Space to choose
**Expanded memory** or **Virtual memory**. Enter to the end and X. The last letter of the status
line is then `L`: the keypad arrows pan the view. Alt-F5 gives them back to the cursor. See
[Ctrl-F5](#display-list-ctrl-f5).

### The damaged VPROMPT.EXE

In the WinWorld set, `VPROMPT.EXE` on disk 1 is 57,824 bytes of noise (no `MZ` header). Their menus
still appear, but **choosing a job from Output Utilities, Translators or Customization hangs the
PC**. The rest works, and the
programs in `VCAD53\UTILS` can be [run directly from DOS](#the-programs-in-vcad53utils).

A good copy of the same size is in
[VERSA-09.ZIP at DiscMaster](https://discmaster.textfiles.com/file/29988/wbiz0040-0049/wbiz0041.tar/wbiz0041/VERSA-09.ZIP/VPROMPT.EXE)
(SHA-256 `aaf4c97f526d9be3e3682a94ef7cac47293d9193de7ec9f7bd8177313b1e9d73`). Put it in
`C:\VCAD53\`. The ZIP itself uses the old "reduce" method, which `unzip` and 7-Zip cannot unpack,
so take the unpacked file from that link.

## How the program works

### Screen and menus

The menu is down the left side and prompts are along the bottom. The status line looks like
`M I . T B . C   in [ 0", 0"]`:

| Place | Shows |
|---|---|
| 1 | input mode: `M` mouse, `K` keyboard cursor, `A`, `R`, `P` typed |
| 2 | snap: `.` none, `I` increment, `G` grid, `O` object, `T` intersection |
| 4 | `T` object tracking on (F4) |
| 5 | `B` object blink on (Ctrl-F4) |
| 7 | `C` keypad moves the cursor, `L` keypad pans the display list |
| then | the units and the coordinates |

`def` shows while a macro is being recorded. Lengths show as fractions: `9. 3/16"` is 9 3/16
inches, and `18.5/16"` is 18 5/16.

- A menu that ends in `[esc]` holds the **options of the command that is running**. An option shown
  in CAPITALS is on.
- **Q** (Quit) goes up a level and keeps the work. **?** opens the help (2D only): press the letter
  of the item you want to read about. **K** (sKetch) redraws the screen; Escape stops a redraw.
- With a digitizer tablet you can also point at menu items with the stylus.

The 2D top menu, DRAFTING: **A**dd, **M**odify, **G**roup, **F**iler, **W**indow, **L**ibrary,
**C**onstruct, **D**imension, **H**atch, **I**nquire, **P**roperties, **S**witches, **U**nits,
i**N**put, **O**utput, s**K**etch, e**X**it, **?**.

### The workfile

What you see is the **workfile**, not a drawing file. It holds the objects, deleted objects (until
Crunch), settings, saved windows and plot specs. It is stored on disk: after a crash or power-off
the work comes back at the next start. Filer > Save writes a drawing; Filer > New empties the
workfile.

In the file, a drawing is a list of objects in the order added. Every object has a level (1–250),
colour, pen, density, line width, line style, group name, and top and bottom Z heights.

### Text entry keys

These work when typing and editing text; in file name fields Ctrl-End matters most: Backspace, Delete, Insert (insert or replace),
Left/Right, Ctrl-Left/Right (start or end of line), Tab and Shift-Tab (next or previous word),
Up/Down (the last four entries), **Ctrl-End** (delete to the end), Enter, Escape.

The number prompts under Properties ignore a value out of range and keep the old one. The
Dimension Setup values and drawing units are stepped with Space and Backspace, not typed.

## How to do things

### A first drawing, saved

1. At the main menu press **D**.
2. For an empty sheet: **F** (Filer), **N** (New), **Y**, then **Q**.
3. **F2**, **I** selects increment snap (1/4 inch steps). The new workfile covers 30 inches across.
4. **A** (Add), **L** (Line). Click the first point, then each next point; lines chain. **Q** ends
   the line command.
5. **R** (Rectangle): click one corner, move, click the opposite one.
   **C** (Circle): click the centre, move, click. Each of these goes back to the ADD menu by
   itself.
6. **T** (Text): type the words, Enter, click where the lower left corner goes, then Enter on the
   empty `Text:` line.
7. **Q** back to DRAFTING, **F**, **S** (Save), **A** (All), type up to 8 characters, press
   Ctrl-End, Enter. An existing name asks `Drawing already exists, replace ?`.
8. **Q**, **Q**. The drawing is `C:\VCAD53\V2D\DRAW\NAME.2D`.

To open it again: **F**, **G** (Get), type the name, Enter. Get replaces the workfile without a
yes/no question.

### Drawing exact sizes

Press **F1**, **A** for absolute input. Each point is then asked as `Absolute X:` and
`Absolute Y:`; type the number (decimals allowed, inches from the origin) and Enter. A line from
(1,1) to (5,3):

1. **A**, **L** (from DRAFTING), then **F1**, **A**.
2. `1` Enter, `1` Enter, `5` Enter, `3` Enter.
3. **F1**, **M** to get the letters back, then **Q**.

**R** (relative) asks `Delta X:`, `Delta Y:` from the last point. **P** (polar) asks
`Polar Angle:` in degrees, then `Polar Length:`. F1 works in the middle of a command, so you can
pick one point with the mouse and type the next. Choose options such as Diameter or Three pts
before the first point.

Without typing, use [object or intersection snap](#snap-f2) to hit existing geometry.

### Changing something already drawn

1. **M** (Modify). The last object added blinks.
2. Press `,` or `.` to step back or forward until the one you want blinks, or **F** (Find) and
   click on it. If two cross, **F**, **N** takes the next one there.
3. Choose Move, Copy, Rotate, Delete, Properties and so on.

For many objects at once, build a [group](#2d-group). For corners, trimming and breaks, use
[Construct](#2d-construct).

### Dimensioning

1. From DRAFTING press **D** (Dimension). To set the look (units, precision, markers) use **S**
   (Setup), then **Q**. See [the settings](#setup).
2. **L** (Linear), **S** (Single).
3. **O** (Object) and click near each end of a line, or **T** (Two pts) and click two points.
4. Move to set the dimension line's distance and click. Press **X** or **Y** first for a
   horizontal or vertical dimension.
5. Move the text and click.
6. Carry on, then leave with **Q**, three times back to DRAFTING. **Not Escape.**

For a run of dimensions use **C** (Chain) or **B** (Baseline). There is no radius or diameter
dimension: draw a line with an arrowhead and add text.

### Hatching an area

Order: **New, Pick, Boundary, Hatch**.

1. **H** (Hatch), **N** (New), **Y**.
2. **P** (Pick). Click an object that bounds the area, **wait until it blinks**, and press **A**
   (All of it). Pick each other bounding object the same way. An inner circle or rectangle picked
   too becomes a hole. **Q**. (On entering Pick the current object is already blinking, and A would
   take that one.)
3. **B** (Boundary): `Hatch boundary calculated.` **I** blinks it so you can check.
4. **H** (Hatch): enter spacing, shift, angle and set number, Enter after each. Lines appear after
   the fourth.

Enter alone keeps the value shown. For cross-hatching, Hatch again with angle 135. To remove it, **D** and the set number.

### Making and using symbols

A symbol is a saved drawing put into a numbered box of a library.

1. Draw it in an empty workfile. **The first endpoint of the first object becomes its handle**
   (the point you place it by).
2. **F**, **S**, **A** to save it under a name.
3. **L** (Library), **M** (Make): library name and number of boxes (1–1000). Only needed once.
4. **A** (Active): type the library name.
5. **S** (Symbol), **A** (Add): the drawing's name, then the box number.
6. In any drawing: **A**, **S** (Add > Symbol), **A** to choose the library, **S** for the symbol
   number, then click to place it. **R** rotates, **I** mirrors, **F** sets X and Y scale factors.
   A symbol just placed may not show until the cursor moves off it. **Q** ends.

The library `demolib` that comes with it has large symbols in their own colours; in a new drawing
use a factor of 0.02 to 0.1.

### Plotting, or making a file for a plotter

1. Optionally set a scale: **O** (Output), **S** (Specs), **F** (Factor): type inches on paper and
   inches on screen (`.25` and `1` is quarter size), answer **B** to recalculate the boundary, then
   **S** (Save) and give the spec a name. **Q**.
2. **O**, **C** (Create spl) to write a spool file, or **P** (Plotter) to plot at once.
3. For Create spl give a name, then Enter at paper size (`A`), pen velocity (15) and plot specs
   (or type your spec's name).

The file is `C:\VCAD53\SPOOL\NAME.SPL`, in HP-GL for the HP 7475 when that is the plotter chosen.
It stays empty until the last prompt is answered. Without a named spec the current screen view is
made to fill the paper.

**For a modern PDF or print:** in `enviro` choose **Apple LaserWriter** as the Drafting output
device. Create spl then asks the number of copies, a name, the paper size, Portrait or Landscape
(press **P** or **L**) and the plot specs, and writes PostScript, which Ghostscript can turn into
PDF: `gs -sDEVICE=pdfwrite -o plan.pdf PLAN.SPL`. The PostScript driver is on the hard disk if
you chose to copy all drivers when installing.

### Exporting to other programs

Save the drawing first. Then either use the main menu **T** (Translators): **D** for DXF, **F1**,
type the drawing name (no folder or extension), Enter, and Enter again to give the DXF file the
same name; it is written beside the drawing in `V2D\DRAW`. Or type the command at the DOS prompt
(main menu **S**, and `exit` to come back):

```
cd \vcad53\v2d\draw
dlink /d plan.2d plan.dxf          DXF
ilink /i plan.2d plan.igs          IGES 3.0
vlink plan.2d plan.twg /t          TWGES
```

Give both names with their extensions. The translators are in `C:\VCAD53\UTILS`, which must be on
the path (in DOSBox-X: `set path=z:\;c:\vcad53\utils`). See [Translators](#translators) for
import and for what each format keeps.

### A first 3D model

1. Main menu **M**.
2. **A** (Add), **B** (Box).
3. **F1**, **A** for typed points. First corner 0, 0, 0; opposite corner 4, 3, 2 (X, Y, Z, each
   ended with Enter; Z is up). The box appears and you are back at ADD.
4. **F1**, **D** to get the menu letters back, then **Q**.
5. **F7** (Window), **C** (Camera), **F** (Full) fits the view. **Q**, **Q** closes.
6. **F** (Filer), **S** (Save), name, Enter, then **Q**. The scene is
   `C:\VCAD53\V3D\SCENE\NAME.3D`.
7. **D** (Display), **H** (Hidden), name: a hidden-line picture. **S** (Shade), name: filled
   shading (one even tone with the default light; see [Display](#display-hidden-line-and-shaded-pictures)).
   **Q**.
8. **E** (Export), **O** (Orthograph), **Z**, name: a true-size plan as a 2D drawing. **Q**, **Q**.

### Building a 3D object from points (a wedge)

1. In MODELING press **C** (Create), **A** (Add), **P** (Points).
2. **Move the mouse up and right until the 3D cursor shows**, then **F1**, **A**. Type (0,0,0),
   (4,0,0), (4,3,0), (0,3,0), (0,0,2), (0,3,2). Then **F1**, **D**, **Q**.
3. **S** (Surfaces). For each face: **F1**, **A**, type the coordinates of its corner points in
   order round it, then **F1**, **D**, **J** (Join). Numbering the points in the order above, faces
   1-2-3-4, 1-4-6-5, 2-3-6-5, 1-2-5 and 3-6-4 make the wedge.
4. **Q**, **Q** back to the CREATE menu. (In the SURFACES menu **F** means Front face, not Filer.)
5. **F** (Filer), **S** (Save), name: the object file, `.3DO`. **Q**, **Q** back to MODELING.
6. **T** (Transfer), **M** (Merge), Enter for all objects. To place it where it was built:
   **F1**, **A**, 0, 0, 0. Then **F1**, **D**, **Q**.
7. **F**, **S** to save the scene.

For a face with more than 4 corners, raise **T** (Type) in the SURFACES menu first.

### Turning a 2D plan into 3D walls

1. In 2D, before drawing: **P** (Properties), **Z**, type the wall height as top and 0 as bottom,
   each with Enter, then **Q**.
2. Draw the walls as lines and save the drawing. Leave the 2D program.
3. In 3D: **C** (Create), **I** (Import), **G** (Get): drawing name, `Z` for the constant
   coordinate (offered already), then **Y** to use the drawing's Z values. Each line becomes a wall.
4. Add floors and roofs with Add > Surfaces, then save the object and transfer it to the scene as
   in the wedge above.

### A surface of revolution (ring, pipe, wheel)

1. In the object editor (start empty: **F**, **N**, **Y**, **Q**), add four points for a profile in
   the XZ plane, as in the wedge: (2,0,0), (3,0,0), (3,0,1), (2,0,1). Join them into one surface
   and **Q**, **Q** back to CREATE.
2. **M** (Modify). The surface just made is current (drawn dashed); if another is, **F** (Find),
   **S**, and click it. Then **W** (sWeep).
3. Pivot: **F1**, **A**, 0, 0, 0. Axis: `z`.
4. Give two of: **S** sweep angle, **N** number of wedges, **W** wedge angle, rotation. **S** 360,
   Enter, **N** 12, Enter makes a closed ring. It runs as soon as the second value is entered.
5. **F1**, **D**, then **Q**. Save the object and transfer it as above.

### A bill of materials

1. Draw using library symbols, and save.
2. Main menu **B**. **L** (Load): a new match table name, then the library name. One record is made
   per symbol. Answer **Y** to `Are you done loading symbol libraries`.
3. **E** (Editor), **M** (Match tble), the table name, **M** (Modify), **E** (Edit). Enter twice
   to pass Code and Size, then fill in unit cost, weight, labour and grade. **F1** saves and goes to
   the next record; **E** edits it. **Q**, **Q** back to EDITOR.
4. **L** (Labor tble): a name, **Y** to create it, a maximum number of entries (say 20; an empty
   Enter gives up), then **A** (Add): grade, wage, type of labour, **F1**. Escape on the next blank
   record ends. **Q**. Then **D** (Desc tble) in the same way: a description for each code. **Q**,
   **Q** to the main menu.
5. **C** (Count): match table, a new count table name, drawing name. **Y** when all drawings are
   counted.
6. **R** (Report), **S** (Specs), **T** (Tble names): the count, labour and description tables,
   each with Enter. **S** (Save), a spec name. **Q**.
7. **G** (Generate): spec name, report name, then Enter at the paper prompt. Totals show and the
   text report is written to `VBM\REPORT`; Enter goes back.

## 2D: keys, input and snap

### Function keys

| Key | Does |
|---|---|
| F1 | input mode (below) |
| Ctrl-F1 | clear the type-ahead buffer |
| F2 | snap mode (below) |
| Ctrl-F2 | snap back to the last selected object |
| F3 | REF/ORG: **O**rigin (set a new 0,0; submenu Clear), **R**eference (the point that relative and polar readouts count from; Clear), **C**oor disp (Absolute / Relative / Polar readout), **T**racing (Yes/No) |
| Ctrl-F3 | SCREEN: **T**ext (show the text screen), **C**ommand (run one DOS command at `>`), **S**ystem (DOS shell; type `exit`) |
| F4 | object tracking on/off (the shape following the cursor) |
| Ctrl-F4 | object blink on/off. With blink off, Modify still acts on the current object but nothing marks it |
| F5 | cursor: small cross or full-screen crosshairs (the help also lists no cursor) |
| Ctrl-F5 | [display list menu](#display-list-ctrl-f5) |
| Alt-F5 | switch the keypad between cursor and display-list pan |
| F6 | UPDATE: change new-object properties during a command. **Q** closes it (Escape does not) |
| Ctrl-F6 | freeze the coordinate readout except when a point is accepted |
| F7 | device reset: cursor may use the whole screen |
| F8 | device scale: confine the cursor to the quarter of the screen it is in, for finer movement. F7 undoes it |
| Ctrl-F7 | [CPL](#macros-and-cpl) input line |
| Ctrl-F8 | screen dump to a graphics printer |
| F9, Ctrl-F9 | record a macro; macro menu |
| F10 + key, Ctrl-F10 | run a keyboard macro; run the current macro |

While UPDATE is open the other function keys are ignored.

### Input modes (F1)

**M**ouse, **A**bsolute, **R**elative, **P**olar, Quit. The first item reads Digitizer, Joystick or
Keyboard on other hardware. See [exact sizes](#drawing-exact-sizes). The *device* used for pointing
(mouse, digitizer, arrow keys, plotter) is chosen with [iNput](#input).

### Snap (F2)

| Key | Mode | Effect |
|---|---|---|
| N | None | free cursor |
| I | Increment | steps of the increment (1/4" at first). The starting mode |
| G | Grid | jumps between grid points. Set grids with Units > Grids first, or nothing happens |
| O | Object | click an object; the cursor then moves only along it (between a line's ends). Press **E** (Equation) before clicking to run past the ends along the infinite line. **N** (Next) is for the next object at that spot |
| T | inTersect | ONE PNT (default): click right on the crossing. Two pnts: click each of the two objects. The cursor locks on the crossing |

A click that misses the object leaves the previous snap on, with no message. Snap can be changed
in the middle of a command. It is stored with the drawing.

### Display list (Ctrl-F5)

Menu LIST: **C**ursor, disp**L**ist, **S**croll, **I**n, **O**ut, **H**ome, **F**ull, **R**edraw,
**B**irdseye, **Q**uit.

- **L** gives the keypad to panning; arrow keys (keypad) move the view. **C** gives it back to the
  cursor.
- In, Out, Home and Birdseye need a graphics board with hardware pan and zoom. On VGA they say
  `The display list does not support this option.`
- Without a display list they say `Display list not installed.`
- **Ctrl-F5 > Full can jump to a tiny window.** Use Window > Full. To zoom, use the
  [Window](#window) menu.
- Full calculates the smallest window round the display list, and Redraw redraws it.
  Scroll.

## 2D: Add

**A** from DRAFTING: **L**ine, **M**ultiline, **R**ectangle, **P**olygon, **C**ircle, **E**llipse,
**A**rc, **S**ymbol, **B**ezier, p**O**int, **T**ext, **G**uides, s**K**etch, **Q**uit, **?**.

Common switches: **A**rrow (arrowhead), **T**emplate (a dotted construction object, which can be
hidden with Switches, yet snapped to and dimensioned), **M**arker (a + at the centre or
ends), **X**axis / **Y**axis (lock horizontal or vertical), **F** FREE (release), **R**otate (each
press turns by the Units rotation angle, 90 degrees at first, counterclockwise). Options start
afresh each time a command is chosen, except Multiline width and number of lines.

### Line (A, L)

Click the first end, then each next end. Before the first point: Single, Erase, Quit.

| Option | Does |
|---|---|
| A, T, M | arrow at the second end; template; marker at the middle |
| G Guide | full-screen guide line along the line being drawn |
| X, Y, F, R | horizontal only; vertical only; free; turn the lock (the cursor then sets only the length) |
| D Detach | the next click starts a new line elsewhere |
| S Single | every line asks for both ends |
| E Erase | remove the last point; repeat to go further back |
| Q | keep the lines and leave |

### Multiline (A, M)

Parallel lines drawn together, such as walls. They are saved as ordinary separate lines.

| Option | Does |
|---|---|
| W Width | `Enter new width:` (starts at the increment) |
| N Numlines | `Enter new line count:` 2 to 255, default 2 |
| O Offset | on: width is the gap between neighbouring lines; off: the overall width |
| C Caps | cycles none, start, end, both |
| H Handle | the cursor holds the set by the outside edge, centre or inside edge |
| P Pivot | change the point the set turns about |
| J Join | with the handle within three screen dots of a line, rectangle or polygon, break it there and make a clean join |
| L Lock | (when Join is on) holds the set still and frees the cursor |
| M, T, X, Y, F, R, D, S, E, Q | as for Line |

### Rectangle (A, R)

- **Corners** (default): two opposite corners. Template, Marker, XAXIS (square to the axes),
  Rotate.
- **Three pts** (T): first corner, an adjacent corner, then the size. Template, Marker, ORIGINAL
  (any angle), Xaxis, Rotate.

### Polygon (A, P)

Press 3 to 9 for the number of sides, or **O** (Other) and type 3 to 180. Click the centre, then
move: distance sets the radius, direction the rotation. Template, Marker, Xaxis, Yaxis, FREE,
Rotate.

### Circle (A, C)

| Method | Points | Options |
|---|---|---|
| CENTER/RAD (default) | centre, a point giving the radius | Template, Marker, Xaxis, Yaxis, FREE, **R**adius (`Enter new circle radius:`, then click to place) |
| **D** Diameter | two ends of a diameter | **D**iameter again types it (`Enter new circle diameter:`) |
| **T** Three pts | three points on the circle | Template, Marker, FREE, Radius |

### Ellipse (A, E)

- **AXES ONLY** (default): one end of the minor axis, the other end, then an end of the major axis.
- **Centr/axes** (C): centre, end of minor axis, end of major axis.

Options: Template, Marker, Xaxis / Yaxis (major axis horizontal / vertical), Rotate, FREE,
**A**xis (`Enter new ellipse minor axis radius:`).

### Arc (A, A)

- **THREE PTS** (default): two ends, then a point on the arc. **R**adius types a radius; the cursor
  then picks which of the possible arcs.
- **Centr/2pts** (C): centre, first end, second end. The arc runs **counterclockwise**;
  **D**irection (offered once the first end is placed) reverses it. **I**nc angle types the included angle
  (`Enter new included angle:`). Radius.

Both also have Arrow, Template, Marker and FREE.

### Symbol (A, S)

Before placing: **A**ctive lib (`Name of the new library ?`), **S** Symbol num
(`Enter the symbol number (1..100) ?`), Erase, Quit. Then click to `place the symbol.`

| Option | Does |
|---|---|
| R Rotate | 90 degrees (the Units rotation angle) per press |
| I Image | mirror |
| H Handle | click a new handle point, for this drawing |
| F Factor | `X-axis scaling factor ?`, `Y-axis scaling factor ?` |
| O Outline | draw only the symbol's outline parts |
| G Global | give it the current properties instead of its own |
| C Cut | break and trim the object it is inserted into |
| A, S, E, Q | another library; another symbol; erase the last one placed; quit |

Rotate, Image and Factor stay on for later placements. Units > Symbol sets a scale applied to every
symbol added. The placed symbol's objects are saved inside the drawing, so the drawing does not
need the library to open.

### Bezier and Spline (A, B)

Choose **S**pline or stay with **BEZIER** (default).

**Bezier:** click the start, the end, then move to shape the control points and click. The next
curve starts at this one's end.

| Option | Does |
|---|---|
| A, T, M | arrow, template, markers at the four defining points |
| L Line | a dotted tangent line to help continue smoothly; sKetch removes it |
| F First / S Second / B BOTH | which control point follows the cursor |
| P Place | freeze both and move away |
| Q | keep the curves and leave |

**Spline:** click the points, then **Q** to draw the curve through them. The screen shows the end
types (`First: In  Last: In`), channel width and length. A spline is saved as one Bezier per span.

| Option | Does |
|---|---|
| A, T, M | arrow, template, markers |
| F, L, B | (offered once the first point is placed) end type for First, Last or Both ends: **I**n (curves toward the other end), **O**ut (away), **C**lamped (pulled tight), **R**elaxed (most curvature) |
| D Detach | start a new spline elsewhere |
| S Stream | freehand: points are taken as the mouse moves |
| C Channel | `Channel width:` and `length:`, the box limiting the curve and the spacing of segments |
| E Erase | remove the last point |

### Point (A, O)

Click to place points until Q. **A**rrow draws an arrowhead instead of a dot, **M**arker a +,
**T**emplate, **R**otate turns the arrowhead, **E**rase removes the last.

### Text (A, T)

At `Text:` type a line and press Enter, then click its lower left corner. Repeat. Enter on an empty
`Text:` line leaves.

A line takes 72 characters at most. A string holding a backslash or a backquote did not go in here.

| While typing | Does |
|---|---|
| Ctrl-I / K / J / L | move the start up / down / left / right by the text row and column size |
| Ctrl-R | turn by the rotation angle |
| Ctrl-B | block mode on/off: each further line goes below the last |
| Ctrl-E | erase the last string (it comes back into the field) |
| Ctrl-Q | leave text |

While placing: **R**otate, **B**lock, **E**rase, **Q**uit. For a text block, place the first line,
choose Block, then type the rest. Ctrl-B before the first line puts it at the cursor without
asking. Size and font are set in [Properties > Text](#properties-p-settings-for-new-objects). Font 1 is `std`, 2 `block`,
3 slanted (the `V2D\FONTS` folder holds STD, BLOCK and SLANT).

### Guides (G)

`place the guideline.` A full-screen line follows the cursor. **X** horizontal (default), **Y**
vertical, **R** rotate about the point where the cursor was, **M** move again with the angle kept,
**C** crosshairs. A click leaves it, dotted. Guide lines are not saved in the drawing. The same
item is in Modify, Construct and Group.

## 2D: Modify

**M** from DRAFTING: **M**ove, **C**opy, **R**otate, **S**cale, **I**mage, **D**elete,
**U**ndelete, **E**xplode, **T**ext, **H**andle, **P**roperties, **F**ind, **<** backward (`,`),
**>** forward (`.`), **G**uides, s**K**etch, **Q**uit, **?**.

Each acts on the blinking object. The list is circular. Find asks you to click on the object; a
click on empty space changes nothing.

### Move (M)

The object follows the cursor by its handle; click to drop. Escape cancels.

| Option | Does |
|---|---|
| H Handle | step to the next handle point (extra handle, first end, second end, middle for a line; a circle's is its centre) |
| X, Y, F | horizontal only, vertical only, free |
| O Original | jump back to where it was |
| S Swap | reverse the object's direction (which end has the arrowhead) |

### Copy (C)

Each click drops a copy until **Q**. **Escape removes all the copies made since Copy was chosen.**
Options: Handle, FREE, Xaxis, Yaxis, Original, **P**lace (hold the ghost still, then click to fix
it), **E**rase (remove the last copy), **R**epeat. A new copy can seem invisible until the cursor
moves off it.

**Repeat** (the total count **includes the original**):

| Method | Asks |
|---|---|
| One dir | `Total number of copies ?`, then click where the first copy's handle goes. 3 gives 2 new copies |
| Two dir | totals in X and in Y, then a click for the X step (only its horizontal part counts) and one for Y. 3 by 2 gives a grid of 6 |
| Circular | `Incremental rotation:` 90, `Total number of copies:` 4, `Object rotation:` 90, then the centre. Copies go counterclockwise, each turned by the object rotation |

The repeat offset is measured from the original, or from the last copy you placed by hand.

### Rotate (R)

The object turns about its pivot so that its handle points at the cursor. Click to accept. Two
dots mark pivot and handle.

**H** handle, **P** pivot (click a new one), **S** swap, **R** turn by the rotation angle per press
(the cursor then does not count), **O** original angle, **Z** zero (handle due east of the pivot),
**F** free. In a typed input mode you type the point, and only Handle, Pivot and Swap are offered.
The menu files also hold an Abs angle / Rel angle choice.

### Scale (S)

One handle stays fixed and the other follows the cursor along the line between them. **H** handle,
**F** factor (`Enter scaling factor ?`, applied at once: 1.5 turns 4 x 2 into 6 x 3), **S** swap,
**U** Unproprtnl (scale X and Y separately; adds Xaxis and Yaxis; U again turns it off). Text
grows with it.

### Image (I)

Mirrors in a full-screen line; the click does it, with no preview. **X** horizontal line
(default), **Y** vertical, **R** rotate the line about the cursor's position, **M** move it with
that angle, **C** Copy (keep the original too). Text is moved but stays readable.

### Delete (D), Undelete (U), Explode (E)

- **Delete** removes the blinking object at once, with no question; the next one blinks. Deleted
  objects stay in the workfile but are not saved in the drawing.
- **Undelete** blinks each deleted object in turn: **Y** restores, **N** skips.
- **Explode** breaks the object into parts: a rectangle into 4 lines, a symbol into its objects.
  **Circles, arcs and Bezier curves become many short straight lines** (a 3" radius circle gives
  180). Text, points and dimensions cannot be exploded. The original is only marked
  deleted, so Undelete offers it again (then delete the pieces).

### Text (T)

Menu TEXT: **E**dit, **J**ustify, **A**djust, **F**ind, `<`, `>` (texts only), sKetch, Quit.

- **Edit**: retype the blinking text. Ctrl-I, K, J, L move it by one column or row in its own
  direction; Ctrl-R turns it 90 degrees. Enter keeps; Escape undoes text, moves and turns.
- **Justify**: **R**ight, **L**eft, **C**enter, **T**op or **B**ottom; click to set the
  justification line; then click texts one after another and each moves onto it.
- **Adjust**: turns upside-down text to read the right way, in place.

### Handle (H)

Click to define an extra handle point for the object. It is saved with the drawing and used by
Move, Copy and Rotate.

### Properties (P): change existing objects

Changes existing objects in two steps: **propose, then Update**. Each item shows `current:` and
`proposed: none`; a `<` marks items with a proposal. **Nothing changes until U**, which applies all
proposals to the blinking object and blinks the next, so repeated U changes a run of objects.

| Item | Proposes |
|---|---|
| S lineStyle, D Density, W lineWidth, L Level, P Pen, C Color | numbers |
| N grp Name | up to 7 characters |
| R Rotation | 0 to 360 degrees |
| T Text | width, height, font |
| Z Z coord | top, bottom |
| M Misc | arrow, template, marker: Yes/No each |
| G Global | all the current [Properties](#properties-p-settings-for-new-objects) values (except rotation) |
| O Override | symbols only: restore their original properties |
| K Klear | forget the proposals |
| U Update | apply |

Also Find, `<`, `>`, Quit, ?.

## 2D: Construct

**C** from DRAFTING: **E**xtend, **B**reak, **F**illet, **C**hamfer, **N**ormal, **P**arallel,
**T**angent, **G**uides, s**K**etch, **Q**uit, **?**. Here you **click the objects** when asked.
Q keeps the work; Escape discards what the sub-command did.

### Extend / trim (E)

Click the first line or arc, then the second.

- **AUTOMATIC** (default): two lines are lengthened or cut to meet. **Of a line that crosses, the
  part you clicked stays.**
- **Manual**: pick the end to cut; **N** (No trim) keeps that object whole.
- A line with a circle or arc always goes manual: **N** (Next) blinks the pieces in turn; click to
  take the one shown.
- **E** erases the last extension. Ellipses can be used too.

### Break (B)

**T** Two pnts, **O** Object, **F** Fence, **U** Undo (one break at a time), sKetch, Quit, ?.

- **Two pnts**: two points on one object; the stretch between goes. On circles and rectangles the
  part removed runs **clockwise from the first click to the second**, so click order matters;
  **C** turns Clockwise off. With **A** (Automatic) off, the parts blink: **Y** deletes the
  blinking one, **N** shows the other.
- **Object**: click on a crossing (ONE PNT), or once on each object (Two pnts). The pieces are
  offered in turn with Yes / Next / Quit; two Yes answers make a clean corner.
- **Fence**: draw a box. **D** (default) deletes what is inside from all objects, **B** breaks it
  out and moves it (give a handle point and new location), **C** copies it. Before the second
  corner: **M** move, **R** rotate, **S** scale, **P** place the fence.

### Fillet (F)

Click the two objects. The radius starts at the increment (1/4").

| Option | Does |
|---|---|
| R Radius | `Enter new fillet radius:` |
| S SMALL / L Large | the ordinary arc / the long way round (270 degrees on a right angle) |
| C Circle | draw a full circle touching both |
| T TRIM | off: draw the arc only and leave the objects |
| A AUTOMATIC / M Manual | trim by itself, or pick the pieces to remove |
| E Erase | remove the last fillet and restore the lines |

### Chamfer (C)

Click two lines. Defaults: angle 45, length 1/4". **L**ength is measured back from the corner along
the **first** line; **A**ngle is between the chamfer and the first line (length 2 at 30 degrees
cuts 2" off the first and 1.155" off the second). **E**rase restores the corner.

### Normal (N): perpendicular line

Click a baseline, the first end, then the second (which only sets length and side). The angle and
distance show. **D**istance types the start's distance from the baseline; **R**otation another
angle; **O**riginal goes back; **S**nap locks the far end to the baseline; Arrow, Template,
Marker, **E**rase, Quit.

### Parallel (P)

- **MANUAL** (default): baseline, first end, second end, any length. Options as for Normal, with
  rotation measured from parallel.
- **A** Automatic: baseline, then one click: a copy of the whole line through that point.
- **D** Distance: type it; with Automatic the click then only chooses the side.
- **O**riginal, **E**rase.

A circle as baseline gives a concentric circle. A rectangle's side is not accepted: Explode first.

### Tangent (T)

| Item | Draws | Steps and options |
|---|---|---|
| F Free > LINE | a line leaving a curve | click the curve, then the end. Arrow, Template, Marker, **N**ext (other side), Undo |
| F Free > Circle | a circle touching a line or curve | click it, then move for centre and radius. Template, Marker, Diameter, Radius, FREE, Next |
| F Free > Arc | a tangent arc | click the object, then centre and radius, then the beginning angle. Direction, Undo |
| F Free > Ellipse | an ellipse touching a line | click the line, centre and minor axis, major axis end. Template, Marker, Axis, FREE, Undo |
| T Tangent | a line touching two circles or arcs | click both; **N**ext steps through the four; click to accept. Erase |
| P Parallel | a tangent parallel to a line | click the curve, the baseline, the other end. **N**ext, Rotation, Original, Snap |
| N Normal | a tangent square to a line | the same, offset 90 degrees |

The Tangent menu also has sKetch, Quit and ?.

## 2D: Group

**G** from DRAFTING: **B**uild, **M**ove, **C**opy, **R**otate, **S**cale, **I**mage,
**E**xplode, **P**roperties, **D**elete, **U**ndelete, **L**ist, **W**here, **N**umber, **V**iew,
**G**uides, s**K**etch, **Q**uit, **?**.

There is **one current group**, a selection made with Build. All the other commands act on it. It
stays until Build > New. A **group name** is something else: a 7-character name stored on each
object.

### Build (B)

Selections add up.

| Item | Does |
|---|---|
| N New | empty the group (`Proceed with New ?`) |
| A Add (default) / R Remove | whether what you pick next is added or taken out |
| I Inverse | swap members and non-members |
| S Subset | keep only the members that you pick next |
| C Choose | click an object, then **C** (Confirm). The click alone does not add it. `<`, `>`, Next |
| F Fence | two corners of a box. **An object the box merely crosses is taken.** Move, SCALE, Place adjust the box |
| O Objects | all of a kind: Line (All lines / Lines only / Hatch only / Guide only), Rectangle, Polygon, Circle, Ellipse, Arc, Symbol (library and number; Enter for all), Bezier, pOint, Dimension (Linear / Angular), Text |
| P Properties | by lineStyle, Density, lineWidth, Level, Pen, Color, grp Name, Text (width and height, or font), Z coord, Misc (arrow, template, marker) |
| W Where | blink the members |

In Properties, numeric choices repeat until Enter alone. **Level** shows a strip of levels: **Y**
marks, **N** unmarks, **U**/**D** move 50, **J** jumps, Enter finishes. In **grp Name**, `N*` takes
every name starting with N.

### Move (M)

Give a handle point, then the new location. Xaxis, Yaxis, FREE. For a group built with Fence,
**A** (Attached) **stretches**: points inside the fence move and the ends outside stay. Lines,
rectangles, Bezier curves and dimension lines stretch; circles, arcs, ellipses, symbols and text
only move.

### Copy (C)

**Single**, **One dir**, **Two dir**, **Circular**. Each first asks
`New group name (... for auto increment):`. Enter keeps the name shown; type `...` to number the
copies. **Answer this before typing anything else**, or coordinates go into the name. Then give
the handle and the direction or centre, as for [Modify > Copy](#copy-c). Totals include the
original.

### Rotate (R), Scale (S), Image (I), Explode (E)

- **Rotate**: pivot, handle, then turn. **Rel angle** types an angle (30 = 30 degrees
  counterclockwise); **Abs angle**.
- **Scale**: stationary point, handle point. **F** factor, **L** length (new distance from the
  stationary point to the handle). **M**ove scales only the spacing, **S**cale only the sizes,
  **B**oth (default) both. **U**nproportional is offered when all members have the same rotation
.
- **Image**: mirror line as in Modify. With **C** (Copy) it asks a group name and keeps the
  original.
- **Explode**: `Put exploded objects into the current group (Y/N) ?` With N the originals stay in
  the group so that they can be undeleted.

### Group properties (P)

As [Modify > Properties](#properties-p-change-existing-objects) but for every member: lineStyle, Density, lineWidth,
Level, Pen, Color, grp Name, Text, Z coord, Misc, Override, Global, Klear, then **U** (Update).
This is how to name a set of objects so that it can be picked again later.

### Delete, Undelete, List, Where, Number

- **D**elete asks `Proceed with Delete ?`. **U**ndelete brings the group back, but not after
  Build > New (then use Modify > Undelete).
- **L**ist: every group name with its object count, such as `new (3)   plate (1)`.
- **W**here blinks the current group; Enter stops.
- **N**umber: the starting number for `...` names.

### View (V): isometric drawings

Build one face of the object flat, choose **RIGHT**, **L**eft or **T**op, give a handle point.
With **C** (Copy) you then give the location (and a name) and keep the flat view. Edge lengths stay
true; rectangles become lines and circles become ellipses. **A**ngle sets 5 to 85 degrees, default
30. **U**n-iso turns an isometric face back to flat: build it as the current group, choose
which face it is, press U and click.

## 2D: Hatch

**H** from DRAFTING: **N**ew, **P**ick, **B**oundary, **I**nquire, **H**atch, **D**elete,
**W**here, **L**ist, **S**ize, **C**alculate, s**K**etch, **Q**uit, **?**. Hatching is sets of
parallel lines inside a computed boundary.

| Item | Does |
|---|---|
| New | forget the picked objects and boundary. Without it new picks are added to the old, and both areas are hatched |
| Pick | click bounding objects. **A**ll: the whole object. A takes the next click only: press A again before each further object (with one A and three clicks, only the last one was hatched here). A linear dimension's line can be found instead of an object lying along it (`You cannot select this type of object for the hatch boundary.`). **P**artial: only part. **U**npick removes one, `<` `>` **N**ext step through. **Q** ends |
| Boundary | compute it. It is also reported calculated for an open line, so check it. Kept until New, so you can hatch again |
| Inquire | blink the boundary; Enter stops |
| Hatch | `spacing:` (first time, the increment), `shift:` (0), `angle:` (45), `number:` (1) |
| Delete | `Delete what hatch line set ?` No undo. Enter alone cancels |
| Where | blink a set by number |
| List | each set and its number of lines, such as `1 (17)   2 (17)` |
| Size | the boundary file size, 3 to 30720 vectors, default 1024. Raise it if an area is "too large". Changing it clears the boundary |
| Calculate | area and section properties (below) |

- **spacing** is measured square to the lines; **angle** is counterclockwise from horizontal
  (-360 to 360); **shift** moves the whole set sideways. The set number goes up after each hatch;
  deleting a set does not give it back.
- Hatch lines are ordinary lines and take the current properties, so set line style 2 first for
  dashed hatching.
- **Partial picking is unreliable**: the part used is not always the part you clicked. Choose
  Partial, click the part, then its two intersection points, and check the result with Calculate >
  Area or Inquire. A zero area means nothing will be hatched, with no error. To avoid Partial,
  make the outline from whole objects that end at its corners (Construct > Break splits one) and
  pick each with All.

### Calculate (C)

Needs Pick and Boundary, not hatching.

- **D**ivisions: slices used (default 100; 2000 takes about a minute; Escape aborts an area
  calculation).
- **A**rea: approximate area, the divisions and the perimeter, including holes. A 10 x 8 rectangle
  with a radius 2 hole gives 67.49 sq in (true value 67.43).
- **S**ection: optionally writes to a file. Gives cross-section area, moment, centre of gravity,
  moment of inertia, radius of gyration and section modulus about the X-Y axes and about the
  centre of gravity, as X, Y pairs with no units printed.

### Patterns

There is no pattern list: build patterns by hatching one boundary several times. These are the
recipes in the supplied tablet command file `HATCH.CMD`, as spacing, shift, angle with spacing s
(dashed = line style 2):

| Pattern | Passes |
|---|---|
| single | (s, 0, 45) |
| double lines | (s, 0, 45), (s, s/3, 45) |
| alternate solid and dashed | dashed (s, s/2, 45), solid (s, 0, 45) |
| cross hatch | (s, 0, 45), (s, 0, 315) |
| cross, one way dashed | dashed (s, 0, 315), solid (s, 0, 45) |
| vertical, 1 dashed to 3 solid | dashed (s, 0, 90); solid (s, s/1.33, 90), (s, s/2, 90), (s, s/4, 90) |
| dashed triples over horizontal | dashed (4s, 0, 45), (4s, 3.5s, 45), (4s, 3s, 45); solid (s, 0, 0) |
| grid | (s, 0, 90), (s/2, 0, 0) |
| three directions | (s, 0, 0), (s, 0, 45), (s, 0, 315) |

`V2D\V2D.PAT` is a text file defining line styles 2–8 as draw and move lengths: 2 is
`d0.25 m0.25`, 3 `d0.375 m0.125`, 4 `d0.8125 m0.0625 d0.0625 m0.0625`, 5
`d0.625 m0.125 d0.125 m0.125`, 6 `d0.375 m0.125 d0.125 m0.125 d0.125 m0.125`, 7 `d0.0 m0.5`,
8 `d0.0 m0.25` (dots, used for templates).

## 2D: Dimension

**D** from DRAFTING: **L**inear, **A**ngular, **S**etup, s**K**etch, **Q**uit, **?**. Linear and
Angular each offer **S**ingle, **B**aseline, **C**hain.

- **Single**: each dimension separate.
- **Chain**: each new one starts where the last ended. You give only the next point. **H**eight
  (on by default) lines it up with the previous one; off, you set a new depth.
- **Baseline**: all from the first point; you set a new depth each time.

To start a new chain or baseline elsewhere, Quit and start again (the help mentions a Detach
option that the menus do not show).

### Linear steps

1. **O** Object (click near each end; the point jumps to the exact end) or **T** Two pts (as
   clicked, snap applies). The choice stays. `There is not an object near the point selected.`
   means click nearer. Circles cannot be picked.
2. **Depth**: move and click. Options: **X**axis / **Y**axis (only the horizontal or vertical part
   of the distance), **T**rue angle (parallel to the two points; the state of a fresh program),
   **E**xtensions (none, second only, first only, both), **M**arkers (next style), **U**ndo. Chain
   and Baseline offer no True, so a skew chain measures X or Y distances.
3. **Text**: move and click.

| Text option | Does |
|---|---|
| X, Y, T | as above |
| R Rotate | turn the text 90 degrees |
| B Break | break the dimension line round the text |
| L Lock | hold the text at a standard height off the line |
| C Center | hold it midway between the extension lines |
| O Outside | arrows outside the extension lines, pointing in |
| P Precision | 0 to 4 digits after the point (Space/Backspace, Enter) |
| D, F, I | decimal `12.0000`, feet `1'-0"`, inches `12"` |
| E Edit | retype the text, e.g. `REF 12` |
| U Undo | step back |

Feet and Inches are offered only when the drawing unit is an inch or foot kind.

### Angular steps

1. **T** Three pts (vertex, first point, second point; counterclockwise from first to second) or
   **O** Object (click near the end of each of two lines; the vertex is where they cross).
2. Arc radius: **D**irection (the reflex angle), Extensions, Markers, Undo. The radius is never
   less than the distance from the vertex to the first point.
3. Text, as above, in degrees. No Lock, Feet or Inches.

Chain adds each angle from the previous point; Baseline measures each from the first side.

### Setup

**D**efaults, **L**ock, **B**reak, **O**utside, **C**enter, **M**arkers, **U**nits,
**P**recision. Each shows a `Linear` and an `Angular` line. Change the highlighted value with
**Space/Backspace**; Enter moves on. Typed letters and digits are ignored.

| Setting | Values | Default linear / angular |
|---|---|---|
| Lock | Yes, No | Yes / (linear only) |
| Break | Yes, No | No / Yes |
| Outside | Yes, No | No / No |
| Center | Yes, No | Yes / Yes |
| Markers | arrows without extensions; forward slashes without; back slashes without; forward slashes with; back slashes with; arrows with extensions; none | arrows without extensions |
| Units | decimal, inch, feet; angular: decimal, degrees/minutes/seconds | decimal |
| Precision | 0–4 | 4 / 4 |

"With extensions" means the dimension line runs past the extension lines. Arrowheads are small at
the starting view; their size is set in [Output > Units](#output-units), not by the text size.

A dimension is stored as lines and arrows plus an ordinary text. **The number is fixed text and is
not recalculated** if you change the drawing. Text size and font are the current ones from
Properties.

## 2D: Inquire

**I** from DRAFTING: **O**bjects, **D**rawing, **M**easure, disp**L**ist, **V**ersion,
d**R**ive, s**K**etch, **Q**uit, **?**.

### Objects (O)

Describes the blinking object (change with `<`, `>` or Find).

| Object | Items |
|---|---|
| Line | Start/end, Change (dX, dY), Rotation, Length, Hatch (set number), Properties |
| Rectangle | Corners, Wdth/hght, Rotation, Area/perim, Properties |
| Circle | Center, Start, Diam/rad, Rotation, Area/perim, Properties |
| Arc | Center, Start/end, Diam/rad, Incl ang, Rotation, Length, Properties |
| Ellipse | Center, aXes, Rotation, Area/perim, Properties |
| Polygon | Center, Diam/rad, Sides, Rotation, Area/perim, Properties |
| Bezier | Start/end, Cntrl pts, Rotation, Length, Properties |
| Point | Location, Properties |
| Text | Text/font, Start, Wdth/hght, Rotation, Properties |
| Symbol | Libry/numb, Handle, Rotation, Properties |
| Dimension | Start/end, Measure, Height, Rotation, Properties |

Running totals of area and perimeter show underneath: **+** adds the object, **-** subtracts,
**Z**ero clears. A line adds its length to the perimeter.

### Drawing, Measure and the rest

- **Drawing**: a name, or Enter for the workfile. Shows which levels (1–250) and pens (1–31) are
  used.
- **Measure > Measure**: click two points; then **C**hange, **L**ength, **R**otation, **A**rea (of
  the box they span), **F**irst pnt follow the cursor, one at a time. **P**lace holds the second
  point. **Show all** lists everything from the last measurement.
- **dispList**: display list memory in use. **Version**: `VersaCAD (tm), Two-dimensional drafting,
  Version 5.3`. **dRive**: the drawings path.

## 2D: Properties, Switches, Units

### Properties (P): settings for new objects

What **new** objects get. Type a number and Enter. F6 changes the same things during a command,
and adds Rotation, Increment and Find (to update objects on screen).

| Key | Item | Range | Default |
|---|---|---|---|
| S | lineStyle | 1–63 | 1 (solid) |
| D | Density (plotter overstrikes) | 1–15 | 1 |
| W | lineWidth | 1–31 | 1 |
| L | Level | 1–250 | 1 |
| P | Pen | 1–31 | 1 |
| C | Color | 1 upward (1000 is accepted) | 1 |
| N | grp Name | 7 characters | `new` |
| T | Text: width, height, font, column, row | | 1/4", 1/4", 1, 3/8", 3/8" |
| Z | Z coord: top, bottom | | 0", 0" |

Column and row are the steps for Ctrl-J/L and Ctrl-I/K in text. These values stay after Filer >
New and are saved with a drawing.

### Switches (S)

Answer **Y** or **N**, Enter. Press K to redraw. Saved with the drawing.

| Key | Switch | Default | Effect |
|---|---|---|---|
| F | Fat lines | Yes | No: all lines one dot thick |
| M | Marker | Yes | No: hide centre markers |
| T | Template | Yes | No: hide template objects |
| G | Grids | Yes | No: hide grid dots |
| H | Hatch | Yes | No: hide hatching |
| S | Symbols | Yes | No: hide symbols |
| O | Outline | No | Yes: draw only symbols' outline parts |
| W | Words | Yes | No: show each text as two parallel lines |
| R | Reverse sketch | No | Yes: redraw newest first |
| U | Upright | No | Yes: text at 180 degrees is drawn reading left to right |
| A | All levels | Yes | No: show only the levels marked in Levels |
| L | Levels | all on | 250 levels: **Y**/**N** set, **U**/**D** move 50, **J** jump, Space/Backspace move, Enter done |

A hidden object is still in the drawing.

### Units (U)

All saved with the drawing, and not reset by Filer > New.

| Key | Item | Notes |
|---|---|---|
| S | Symbol | scale applied to symbols as added (1.0) |
| R | Rotation | step for Rotate options (90) |
| I | Increment | step for increment snap (1/4"). Fractions like `1.1/16"` in inch and foot units |
| U | Units | inches, inches as feet, inches decimal, feet, feet as inches, feet decimal, miles, millimeters, meters, kilometers, user defined. Space/Backspace, Enter |
| B | Base | the base window: `left:`, `right:`, `bottom:`; the top follows from the screen shape |
| G | Grids | `X spacing:`, `X divisions:`, `Y spacing:`, `Y divisions:` |
| A | Angle disp | **D**ecimal, **M**in/sec (`38.39'35.18"`), **B**earing (`N 71.13'48.12" W`) |
| C | Coor disp | Absolute, Relative or Polar readout |

- **User defined** units: give an abbreviation, the equivalent unit and the factor (yards: feet, 3).
- Changing units does not convert numbers. With objects present you get `Save this workfile and
  Merge into another workfile defined in units desired.`
- **Base window** is how you set the drawing's size on screen: a new one is 30 inches wide.
  Objects are stored full size; the plot scale is set in Output. It can only be changed while
  viewing the base window.
- **Grids** with divisions draw dots along the grid lines; Enter alone for divisions means 1. Too
  fine a grid is not drawn. Spacing 0 removes it.

## 2D: Filer, Window, Library, iNput

### Filer (F)

Names are up to 8 characters, typed without an extension.

| Key | Item | Does |
|---|---|---|
| G | Get | replace the workfile with a drawing |
| S | Save | **A**ll; **G**roup (current group only); disp**L**ist (the display list, to a `.LST` file, for post-processing; the Filer has no command that reads it back) |
| M | Merge | add a drawing at its own coordinates; asks whether to put it in the current group |
| D | Delete | delete a drawing file (asks; no undelete) |
| N | New | empty the workfile, including saved windows and plot specs (asks) |
| C | Crunch | discard deleted objects for good, freeing space (asks) |
| L | List | drawing names |
| E | Ext list | name, date, time, drawing time, object and symbol totals (the date can show blank) |
| W | What | objects used and available, symbol storage, drawing time, time since save, name, path |
| R | dRive | change the drawings path for this session (ENVIRO makes it permanent) |
| P | Pause | stop the drawing-time clock; Q restarts |

As configured when installed, a workfile holds 4000 objects.

### Window

**W** from DRAFTING. The menu stays open after each item; Q goes back.

| Key | Item | Does |
|---|---|---|
| B | Base | the base window |
| I | In | zoom in: two corners of a box. **M**ove, **S**CALE (default) and **P**lace adjust the box |
| O | Out | zoom out: the present view is shrunk into the box; a smaller box goes further out |
| P | Pan | click a handle point, then move the screen-sized box |
| F | Full | fit the whole drawing. Escape aborts |
| G | Get | **N**ame (a saved window); **B**egin, **E**nd, **F**orward, **R**everse walk the last views (up to 20, in and out kept apart) |
| S | Save | name the current view (`Save as what window ?`). Views are saved with the drawing |
| D | Delete | delete a saved window |
| L | List | saved window names |
| R | Redraw | draw everything, e.g. after a stopped sKetch |
| W | What | the current window's left, bottom, right, top |

sKetch, Quit and ? are also there.

### Library (L)

Libraries are `\VCAD53\V2D\LIB\NAME.2DL`.

| Key | Item | Does |
|---|---|---|
| M | Make | new library with 1–1000 boxes |
| A | Active | choose the library in use (starts as `demolib`) |
| D | Delete | delete a library (asks) |
| C | Crunch | recover unused space in the active library |
| L | List | library names |
| E | Ext list | name, date, time, boxes free and used, component total |
| O | Overlay | draw a contents sheet of the active library into the workfile. Asks symbols per row and column and whether to draw box numbers, symbols and title |
| S | Symbol | work on single symbols (below) |
| R | dRive | library path |

**Overlay is the easiest way to see what a library holds.** Do Filer > New first. It changes the
base window; Filer > Get of a normal drawing or Units > Base puts it back. Boxes are numbered from
the bottom row, left to right.

**Symbol (S):**

- **A**dd: a saved drawing's name and a box number; an occupied box asks
  `Do you want to replace it ?`. The symbol takes the drawing's name.
- **D**elete: box number (asks).
- **H**andle: box number, `Snap handle to endpoints (Y/N) ?`, then click on the enlarged symbol.
  Changes the library only.
- **O**utline: the parts blink in turn; **Y**es puts one in the outline, **N**o leaves it out,
  `<` `>` step. Needs a workfile that does not already hold the symbol.
- **L**ist: the symbols by box. d**R**ive: symbol drawing path.

**Supplied libraries.** `cabin`: 1 door3, 2 door2, 3 and 4 window, 5 ksink, 6 stove, 7 ref,
8 shower, 9 bsink, 10 wc (no free boxes). `demolib`: 1–10 doors, bath and kitchen fittings;
11–20 pipe and instrument circles; 31–40 electronic parts; 51–59 pipe fittings and valves;
71–77 bolts and nuts; 91–99 weld and arrow marks.

### iNput

**N** from DRAFTING.

- **D**igitizer: tablet input; the model must be set in ENVIRO.
- **M**ouse.
- **K**eyboard: the arrow keys move the cursor a screen dot a press, Home, PgUp, End and PgDn
  diagonally. **The keypad `*` key accepts the point.** Enter and Space do not. **Q** leaves the
  INPUT menu; choose **M**ouse there to go back.
- **P**lotter: digitise with a sight on the plotter's pen holder; the plotter must allow manual
  moves while on line.
- **O**verlay (tablet overlays; needs a digitizer): **A**rea, **G**et, **S**ave, **D**elete,
  **L**ist, **O**verlay (draw the layout into an empty workfile). Area: **A**dd (**D**rawing,
  **M**enu, **L**ibrary or **C**ommand areas), **D**elete, **R**eplace, **T**racing (map tablet
  positions to drawing coordinates, then switch with F3), **I**nquire.
- **A**lt menu: load a custom (crunched) menu file.

## 2D: Output and plotting

**O** from DRAFTING: **P**lotter, p**R**inter, **C**reate spl, **D**isplay, **S**pecs, **U**nits,
**L**ist spl, s**K**etch, **Q**uit, **?**.

- **Plotter**: plot now to the port set in ENVIRO.
- **pRinter**: screen dump to a graphics printer. `Printer is not available.` if none is set up.
- **Create spl**: write a [spool file](#plotting-or-making-a-file-for-a-plotter).
- **List spl**: spool files on the ENVIRO spool path.

### Specs

A plot spec is a screen window, a boundary on the paper and a scale factor
(inches on paper / inches on screen). The current one is shown.

| Key | Item | Does |
|---|---|---|
| W | Window | choose the area: **M**ove, **S**cale, **P**LACE, **U**nproprtnl; then recalculate **B**oundary or **F**actor |
| B | Boundary | type where it goes on the paper; may ask to recalculate factor or window |
| F | Factor | inches on paper, inches on screen; then recalculate **B**oundary or **W**indow |
| M | Maximum | read the paper limits from a connected plotter |
| G, S, D, L | Get, Save, Delete, List | named specs (up to 7 characters), kept in the workfile and drawing |

### Output Units

Says whether sizes are meant on paper (**D**evice) or in the drawing (**W**orld).

| Item | Sets | Default |
|---|---|---|
| Units | inches or millimeters for device sizes | inches |
| Factor | the scale you will plot at (or a plot spec's name) | 1" : 1" |
| Text | how text sizes are given | world |
| Dimension | slash length, object offset, outside length and chord | device: 1/8", 1/16", 1/4", 5/32" |
| lineStyle | pattern length | device, 1" |
| lineWidth | width step and overlap shift. Width n draws (n-1) steps thick | device, 1/64", 0.6250 |
| Arrow | length, **O**pen or **C**losed, included angle | device, 5/32", open, 16 degrees |
| Marker | size | device, 1/8" |

### Display: screen colours

Changes what each colour number looks like. **C**olor opens: **I**ndex (the colour number),
**R**ed, **G**reen, **B**lue (which primary `+` and `-` change), **S**tep, **M**anual (type all
three), **P**atch (a sample block), **F**ind, **O**riginal, **D**efault. Values are 0–255. Changes
show at once. **S**ave and **G**et keep tables as text files (`.LUT`), **L**ist names them,
**O**riginal returns to the table previously in use, **D**efault to the start-up table, d**R**ive
sets the path.

## Macros and CPL

VersaCAD has its own language, CPL (CAD Programming Language).

- **F9** starts recording (`def` on the status line in 2D, `D` in 3D), F9 stops.
- **Ctrl-F9**: **S**ave (`.MAC`, plain text CPL in `V2D\CUSTOM`), **D**elete, **L**ist, d**R**ive,
  **E**xecute.
- **Ctrl-F10** runs the current macro (the last recorded or run).
- **F10** then a letter is for a macro named by that letter.
- **Ctrl-F7** opens a prompt `? `. End statements with `;`: `2+3*4;` prints `14.0000`, and
  `cmd("AL");` types A, L into the program. Escape leaves.

Names found in macros, the supplied command files and the program include: `cmd`, `menu`, `pmenu`,
`menublnk`, `menutext`, `menusymb`, `fkey`, `nkey`, `wait(n,'c')`, `clr`, `gotorc`, `getrc`,
`print`, `input`, `int`, `getprops`, `setprops`, `setsymb`, `if`/`then`, `while`, `sin`, `asin`,
`atan`, `atan2`, `sqrt`.

`V2D\CUSTOM` also holds compiled command files for tablet overlay areas (`DEMO2D.CMD`,
`HATCH.CMD`, `EMS.CMD`), `TAB2D.TAB` and `V2D.LUT`. To read a `.CMD` file:
`crunch demo2d.cmd /u /c > demo2d.txt`.

## 3D Modeling

### Basics

- Menu top left, a viewport, prompts below, then the status line `M I . T B .   in [ X, Y, Z ]`:
  input (`M`, `A`, `R`), snap, tracking, blink.
- Inches by default. **Z is up.** The starting view looks from (50,-50,50) at (0,0,0).
- **A highlighted coordinate field is locked.** At the start Z is locked, so the mouse moves the
  point in X and Y. **Home/End** toggle the X lock, **Up/Down** the Y lock, **PgUp/PgDn** the Z
  lock. See Switches > Keyboard.
- **Typed points:** F1, **A**; each point asks `Absolute X:`, `Y:`, `Z:`. F1, **D** returns to the
  device.
- Some prompts (Find, camera In/Out/Pan, viewports) want a **screen** pick: a full-width crosshair
  appears and typed values do nothing.
- Escape goes back a level, Q quits. The F6 and F7 menus close only with **Q**.
- There is no help in 3D. **Wireframe** in any menu redraws.

| Key | 3D function |
|---|---|
| F1 | INP MODE: **D**evice, **A**bsolute, **R**elative. No effect while the Camera menu is up |
| F2 | SNAP: None, Increment (at start), Grid, Object |
| F3 | REF/ORG: **O**rigin, **R**eference, **T**race |
| F4, Ctrl-F4 | tracking, blink |
| F6 | UPDATE: settings for new objects |
| F7 | WINDOW: views and camera |
| F8 | show eyepoint and centre of the current view |
| F9 | record a [macro](#macros-and-cpl): `D` shows on the status line until F9 again |
| Ctrl-F9 | MACRO: Save, Delete, List, dRive, Execute. Save writes `V3D\CUSTOM\name.MAC` |
| Ctrl-F2 | object snap |
| Ctrl-F3 | SCREEN: Text, Command, System |
| Ctrl-F5 | LIST: Cursor, dispList, Inquire, Home, Zoom inc (display list) |

### The MODELING menu

**C**reate (the [object editor](#3d-object-editor-create)), **A**dd, **T**ransfer, **M**odify,
**G**roup, **F**iler, **I**nquire, **S**witches, **U**nits, i**N**put, **E**xport, **D**isplay,
**V**iewport, **W**ireframe (all edges), **B**ackface (redraw without faces turned away from the
eye; it does not test whether one object hides another), e**X**it.

**eXit** asks `Yes No Keep`: the workfile is removed unless you press **K**. Save the scene first.

### F6 UPDATE

| Item | Default |
|---|---|
| Level | 1 |
| Color | 1 |
| grp Name | `new` |
| Increment | 1/4" |
| Grid | 1" x 1" x 1" |
| Rotation | 90 degrees |
| Sides | 40: flat faces per full circle, for solids made afterwards |
| Density | 1.0 (used for mass) |

### Add

**B**ox, **C**ylinder, c**O**ne, **S**phere.

| Solid | Parts | Asks |
|---|---|---|
| Box | | two opposite corners |
| Cylinder | **W**hole, **H**alf, q**U**arter | **C**reate: `Cylinder length :`, `radius :`. **R**adius on: `radius1 :` (base), `radius2 :` (far end), giving a truncated cone. **B**aseline on: place by a point on the base rim instead of the base centre |
| cOne | Whole, Half, qUarter | `Cone length :`, `radius :`; Baseline |
| Sphere | Whole, Half, qUarter, **E**ighth | `Sphere radius :`. Placed by its centre; drawn open at the poles |

For cylinders, cones and spheres, after the sizes **X**, **Y**, **Z rotation** turn the solid by the rotation increment, then click
(or type) where to place it. Cylinders and cones stand along +Z. New objects are named `box`,
`cyl`, `cone`, `sphere`, in group `new`, colour 1. The last sizes are offered again.

### Modify

Works on the current (blinking) object. **F**ind it with the screen crosshair; `<` `>` step.

| Item | Steps |
|---|---|
| Move | type or click the object's new position |
| Copy | each point drops a copy. FREE, Xaxis, Yaxis, Zaxis, Original, Place, Erase, **R**epeat: One dir, Two dir, tHree dir, Circular. Totals include the original; steps are measured from the original |
| Rotate | pivot, handle, `Rotate around which axis X, Y, or Z?`, new handle position |
| Scale | stationary point, handle point, new handle position. **Scales only along the stationary-to-handle direction** (handle on the X axis stretches X only) |
| Image | mirror in a plane: **X**Y, **Y**z or x**Z** plane, **C**opy toggle; give the plane's position |
| Delete, Undelete | delete at once; Undelete offers each with Yes / No |
| Properties | Color, Level, grp Name, Obj name, Density: propose, then **U**pdate (applies to the current object and moves on). **K**lear drops proposals |

In a typed input mode, switch with F1 D before pressing an axis letter.

### Group

Entering says `Group1 is active.` There are groups numbered 1 to 8; **A**ctive changes which.
**B**uild, **M**ove, **C**opy, **R**otate, **S**cale, **I**mage, **P**roperties, **D**elete,
**U**ndelete, **A**ctive, e**X**hibit, Wireframe, Quit.

- **Build**: **N**ew, **A**dd, **R**emove, **I**nverse, **S**ubset, **C**hoose, **P**roperties
  (Color, Level, grp Name, Obj name, Density), **F**ence, **B**ox (two 3D corners; takes what is
  inside), e**X**hibit (show the members).
- **Copy**: Single, One dir, Two dir, tHree dir, Circular. **Circular** asks a group name, the
  orbit axis and each object's own rotation axis (Space steps X/Y/Z), the angles, the total
  number, then pivot, handle and an offset point.
- **Rotate**: choose X, Y or Z axis, then the pivot and so on.
- **Delete** asks first.
- Move, Scale, Image, Properties and Undelete are the group forms of the Modify items.

### Filer

**G**et, **S**ave, **M**erge, **D**elete, **N**ew, **L**ist, **E**xt list, **W**hat, d**R**ive.
Scenes are `V3D\SCENE\name.3D`. **Get replaces the workfile with no warning.** Merge adds a scene.
New asks, and also resets the views.

### Inquire

**O**bject, **G**roup, **I**ncrement, **Z**ero.

For an object: **A**rea (surface), **V**olume, **M**ass (volume x density), m**O**ment,
**G**ravity (centre), **+**/**-** add to or subtract from totals, Zero, Find, `<`, `>`.

**Set Increment first.** It is the integration step (`increment for Simpsons rule:`) and its
default of 1" is far too coarse: a 4 x 3 x 2 box gives area 49 and volume 18 instead of 52 and 24.
At 0.1 the area is right and the volume 23.38. Very small values (0.01) may give no answer.

**Group** offers Calculate, Area, Volume, Mass, mOment, Gravity, Zero, +, - for a group number.

### Views: F7 WINDOW

**C**amera, **I**sometric (parallel), **P**erspect (the start), **G**et, **S**ave, **L**ist,
**D**elete, **W**ireframe, Quit. Saved windows belong to the scene.

**Camera:**

| Item | Does |
|---|---|
| Angle | lens angle, default 60; smaller magnifies (perspective only) |
| Center | the point looked at |
| Eye | the viewpoint: type it (e.g. 30,-40,40), or press **X**, **Y**, **Z** to look along that axis from the positive side. Z gives a plan with +X to the left and +Y down. The axis stays locked: unlock with Home, Up or PgUp |
| Distance | from eye to centre (perspective only) |
| Full | fit all objects |
| In, Out | click a handle point, then drag a box. In: the box fills the view; Out: the reverse |
| Pan | click a point, then where it should go |
| oRbit | type a direction: the eye moves round the centre to that side |

### Viewport

**A**dd, **R**emove, **G**et, **S**ave, **D**elete, **L**ist, Quit.

- **Add**: **H**orizontal or **V**ertical (start), then click where to split.
- **The current viewport is the one the cursor was last moved into**; camera changes affect it.
- **Remove**: move onto the viewport (dashed border) and click. Some cannot be removed.
- Save, Get, List, Delete keep named screen groups (a layout with its views).

### Display: hidden-line and shaded pictures

**I**lluminat, **S**hade, **H**idden, **D**isplay, **L**ist, d**R**ive.

- **Hidden** and **Shade** ask `Save as what name:`, compute, draw and store `V3D\SHADE\name.SHD`.
- **Display** > **H**idden or **S**hade redraws a stored file either way.
- **Illuminat**: **A**mbient (default 100) and **S**ource: light position (50,-50,50) and
  intensity 0–100 (default 0). For shading with some modelling, try ambient 30, intensity 80.

### Export to 2D

**W**ireframe, **B**ackface, **H**idden (the current view, in screen units), **O**rthograph
(**X**, **Y** or **Z**: a true-size view in model units), **D**elete, **L**ist, **E**xt list,
d**R**ive. Each asks `Export as what drawing:` and writes a `.2D` in the 2D drawings folder. With
several viewports you pick one.

### Switches, Units, iNput, Transfer

- **Switches**: **A**ll levels, **L**evels (Y/N per level), **K**eyboard (toggles between the
  standard keys, Home +X, End -X, Up +Y, Down -Y, PgUp +Z, PgDn -Z, and a mode where Home locks
  the axis while the arrow keys move), **H**ide lines (hidden lines dotted or not shown).
- **Units**: drawing units as in 2D. They cannot be changed once objects are loaded: save the
  scene and merge it into a new one.
- **iNput**: **D**evice, **K**eyboard, **O**verlay (tablet: Area, Get, Save, Delete, List; Area:
  Add Drawing/Menu/Command, Delete, Replace, Tracing, Inquire), **A**lt menu.
- **Transfer** (editor to scene): **M**erge (`Enter object name (no name = all objects):`, then
  place it: Handle, Free, X-, Y-, Z-axis, Rotate, Next), **O**bjects (list only; it does not
  transfer).

The 3D menu file also has menus for Bezier and B-spline surfaces (Bezier, b_Spline, Construct,
sPacing, Division; Change, Append, Remove, Display) that none of the menus above leads to
.

## 3D object editor (Create)

MODELING > **C**reate: **A**dd, **M**odify, **G**roup, **F**iler, **I**mport, **T**ransfer,
**E**xamine, s**K**etch, **Q**uit. It works on its **own workfile** of points, surfaces and
objects, separate from the scene. Objects go to the scene with [Transfer](#switches-units-input-transfer).

**Typed points work only after the 3D cursor has been shown**: move the mouse, then F1 A.

### F6 UPDATE (editor)

| Item | Sets |
|---|---|
| Object | object name (`default`), scene group name (`new`), scene level (1) |
| Color | 1 |
| rAnge | `Coalesce range in world coordinate values`, x, y, z: 1/64" (by its name, the distance within which points are merged) |
| Increment | 1/4" |
| Grid | interval 1" and offset 0 on x, y, z |
| Rotation | 90 degrees |

The editor's snap menu is None, Increment, Grid, Point.

### Add

- **Points**: click or type points; Q ends. (Escape does not: F1 D, then Q.)
- **Surfaces**: each pick takes the **nearest existing point**; **J**oin closes the face. No
  outline shows until then. Faces are drawn shrunk toward their middle, the current one dashed.

| Surface option | Does |
|---|---|
| Type | the most corners a face may have (4). **Extra picks are ignored**: raise it first |
| Join | make the face from the picked points |
| Autofill | click inside a ring of points to fill a face (AUTOFILL prompt `fill in a surface...`) |
| Planar | warns about non-flat faces (`Warning! surface is not planar...`) |
| BOTH FACES, Front face, Rev face, Direction | which side of a face counts (one is chosen) |
| Erase | drop the current picks |

A face of two points is a line.

### Modify

Works on the current **point, surface or object**. **F**ind: **P**oint, **S**URFACE, **O**bject
or **L**ast, then click. `,` and `.` step. The options listed for Move, Rotate, Scale and Image
are as the program's menus give them.

| Item | Notes |
|---|---|
| Move | a moved point drags the surfaces joined to it. For objects: Handle, Detach, FREE, X/Y/Z-axis |
| Copy | Extrude, Handle, FREE, X/Y/Z-axis, Repeat (One dir, Two dir, tHree dir), Initial. See below |
| Rotate | pivot, then axis: Detach, X/Y/Z-axis, Angle |
| Scale | reference point, handle point: Detach, Unprop, X/Y/Z-axis |
| Image | mirror: MOVE, XY, Yz or xZ plane, Copy, INITIAL |
| sWeep | [surface of revolution](#a-surface-of-revolution-ring-pipe-wheel) |
| Delete, Undelete | deleted items stay listed until Filer > Crunch |
| Hide, Expose | hide the current item; Expose brings hidden ones back with Yes / No |
| Properties | surface: Color; object: Color, Name. Propose, then **U**pdate; Klear, Global |

**Extrude:** Find an object (**F**, **O**, click), Copy, Enter at the name (into itself), press **E**, then give where
the copy of its handle goes. Each line gets a wall face joining it to its copy. No top or bottom is
made: add them with Add > Surfaces. Two-point surfaces (bare lines) are not carried into the scene
by Transfer.

**Sweep** options: **S**weep ang (-360 to 360), **N**umber of wedges, **W**edge ang (0 to 180),
**R**otation, **E**XTRUDE, INITIAL. Sweeping 360 degrees closes the ring; less leaves copies of the
profile closing both ends. A full ring also keeps the profile copies inside, which you can delete.
If the current item is an object rather than a surface, it first asks for an object
name: Enter sweeps into the same object. Points cannot be swept.

### Group

**B**uild, **M**ove, **C**opy, **R**otate, **S**cale, s**W**eep, **I**mage, **P**roperties,
**D**elete, **U**ndelete, **H**ide, **E**xpose, **A**ctive (**P**oints, **S**URFACES or
**O**bjects: what the group holds), e**X**hibit. Build: New, Add, Remove, Inverse, Subset, Choose,
Properties, Fence, eXhibit. The operations match Modify.

### Filer (editor)

**G**et (`This option will clear CREATE work files.`), **S**ave, **M**erge, **N**ew (asks),
**D**elete, **L**ist, **E**xtd list, d**R**ive, **W**hat (objects, surfaces, points, path),
**C**runch (clear deleted items). Object files are `V3D\OBJECT\name.3DO`. The file name does not
rename the object inside it.

**Save the object before Transfer.** After deleting surfaces and crunching, Transfer can fail with
`CREATE surface workfile read error occurred!`: save, Get the object again, then transfer.

### Import a 2D drawing

**G**et, **M**erge, **L**ist, **E**xtd list, d**R**ive, **S**ides.

- **Sides**: segments for circles, ellipses and arcs, and for Bezier curves (40 and 40).
- **Get**: drawing name; the constant axis (`Z` lays it flat on the ground); then
  `Use the drawing's "Z" top and bottom values (Y/N) ?`
  - **Y**: each line becomes a wall from its bottom Z to its top Z.
  - **N**: give one constant value; each line becomes a two-point surface.

Coordinates are those of the drawing.

### Transfer (scene to editor)

**G**et, **M**erge, **O**bjects, sKetch, Quit. Merge asks a name, then
`Place each object after it has been transferred (Y/N) ?`. Get brings in scene objects.

### Examine

**P**oints, **S**urfaces or **O**bjects, then **L**ist (from which number; Enter = from 1) or
**C**hoose. Lists show number, deleted, hidden, clipped, and for points x y z; for surfaces the
number of corners, colour and point numbers; for objects name, surfaces and points.

In the editor, **F7** (Window) also has **R**ender (Points, Surfaces, Wireframe, Outline, Big
points), and its Camera menu a c**L**ip plane (Clip, Near limit, Far limit).

## Bill of Materials

A text-screen program. **It counts library symbols and nothing else.** A symbol is identified by
library name and symbol number; its description and prices are in separate tables, tied by a
"code". Scale, rotation and mirroring make no difference to the count.

Main menu: **E**ditor, **L**oad, **C**ount, **R**eport, **F**iler, e**X**it.

### Entry forms

Enter accepts a field, arrows move between fields, **F1 accepts the record**, Escape drops it.
Typing overwrites in place (Ctrl-End clears the rest of a field).

### Load (L)

`Please enter a name for the Match table:`, then the symbol library. One record is made for each
occupied box (code = symbol name, size = symbol number). `Are you done loading symbol libraries
(Y/N) ?`: N loads another library into the same table.

### Editor (E)

**D**esc tble, **L**abor tble, **M**atch tble, **C**ount tble. Give a table name; a new one asks
`Do you want to create this table (Y/N) ?` and `What is the maximum number of entries that this
table will contain ?` (**an empty Enter silently gives up**).

| Table | Fields (width or format) |
|---|---|
| Match | Code (10), Size (16), Unit Cost (99999.999), Unit Weight (9999.99), Unit Labor (999.9), Labor Grade (3), Library (8), Symbol (3) |
| Count | as Match without Library and Symbol, plus Units |
| Description | Code (10), Description (40) |
| Labor | Labor Grade (3), Labor Wage (999.999), Type of Labor (16) |

Each table's menu:

| Item | Does |
|---|---|
| Add | new records; F1 saves and opens the next blank one, Escape ends |
| Modify | **E**dit (F1 saves and goes on), **D**elete (asks), **F**ind (**N**ew: field with Space/Backspace, then what to find; **S**ame: again), **J**ump (record number), **L**ist, `<`, `>`, Quit |
| List | the table on screen |
| Grow | add space; it grows in blocks, so you may get more than asked |
| Crunch | remove empty records and trim the file (asks) |
| Print | print the table |
| Sort | **A**lphabetic or **N**umeric, then the field (Space/Backspace, Enter) |

### Count (C)

Match table, count table, drawing. `Are you done counting symbols from all drawings (Y/N) ?`: N
takes another drawing and **adds** to the same table. An existing count table asks to replace it.
Symbols missing from the match table are listed: **press Enter on that screen** before typing
anything else.

### Report (R)

- **S**pecs: **T**ble names (count, labor, description), **P**rinter (width 80; enable and disable
  codes written as `#nnn`), **H**eading (two lines, default `Bill of materials` / `Report`), sect
  **I**nfo (which columns show, and their order), **G**et, **S**ave, **D**elete, **L**ist, d**R**ive,
  **N**ext form. Columns in default order: Code, Size, Grade, Description, Units, U Wt, Ex Wt,
  U Cost, Ex Cost, Type of Labor, U Lbr, Ex Labor, U Wage, Ex Wage.
- **G**enerate: spec name, report name, `Please set the paper to top of the form. Press [enter]
  when ready.` Totals show: units, extended cost, weight, labour and wages (wages = units x labour
  x the grade's wage). The report is a plain 80-column text file, the columns spread over several
  pages.
- **P**rint a report, **L**ist, **D**elete, d**R**ive.

### Filer (F)

**L**ist (**D**rawings, **L**ibraries, **T**ables), **D**elete (**M**atch, **C**ount,
**D**escript, **L**abor), d**R**ives (show and change the paths: count tables and reports in
`VBM\REPORT\`, other tables in `VBM\TABLES\`, drawings and libraries in their 2D folders).

The module's menu files also hold macro, CPL and screen menus like the 2D ones.

## Utilities and translators

The main menu's O, T and C run `VPROMPT.EXE`, which asks a few questions, shows the command it
built (`C> ...`), runs it and waits for a key. Enter takes the default shown in `[brackets]`.
For DXF export and plotting a bare drawing name is enough: the drawing folder is added. See
[the damaged copy](#the-damaged-vpromptexe).

### Output Utilities

| Key | Job | Asks |
|---|---|---|
| F1 | 2D drawing to plotter | drawing; plot spec [full paper]; pen velocity [fastest]; spool file [plot directly]; paper size [A] |
| F2 | 2D drawing to dot matrix printer | drawing, plot spec, spool file, paper size |
| F3 | 2D drawing to laser printer | drawing, plot spec, portrait alignment, copies, spool file, paper size |
| F4 | spool file to serial port | spool file, port [com1:] |
| F5, F6, F7 | 3D shade file to plotter, dot matrix, laser | shade file, spool file, paper size and, as the device allows: hidden lines only, inverse shading, solid colours, trace edges, alignment, copies, pen velocity |
| Q | back | |

The velocity you type is passed on unchecked.

### Translators

**T** TWGES, **I** IGES, **D** DXF, **Q**.

| | TWGES | IGES | DXF |
|---|---|---|---|
| F1 | 2D drawing to TWGES | 2D to IGES | 2D to DXF |
| F2 | 3D scene to TWGES | 3D scene to IGES | DXF to 2D |
| F3 | shade file to TWGES | IGES to 2D | |
| F4 | shade file to 2D drawing | IGES to 3D object | |
| F5, F6, F7 | TWGES to 2D, to 3D scene, to shade file | | |

TWGES exports ask `Use the short ... format [y]?`; IGES exports ask whether to end lines with CR
and LF.

**What survives a round trip back into VersaCAD (2D):**

| Format | Result |
|---|---|
| TWGES | object types, hatch set and units are kept |
| IGES | rectangles come back as lines, hatch lines lose their set number; units become decimal inches |
| DXF | rectangles and ellipses come back as scaled symbols shown yellow (the DXF writes them as blocks `UNITSQUARE` and `UNITCIRCLE`); dimensions and hatching are plain lines; text is narrower; units decimal inches; the base window becomes the drawing's extents |

### Customization

| Key | Makes |
|---|---|
| F1, F2, F3 | a menu, message or command file from text |
| F4, F5 | a stroke (font) file from a text file or a drawing |
| F6, F7, F8, F9 | the reverse: uncrunch a menu, message, command or stroke file to text |

Give full path names. Uncrunching offers `[display]` to show the text on screen.

### The programs in VCAD53\UTILS

Run them from DOS. Put them on the path (`path \vcad53\utils`). Give full file names with
extensions. `vlink /d` looks for the TWGES file in the current folder unless given a path.

| Program | Use |
|---|---|
| `dlink /d plan.2d plan.dxf` | DXF out. `dlink /v plan.dxf plan2.2d` in |
| `ilink plan.2d plan.igs /i` | IGES out. `ilink plan.igs plan2.2d /d` in |
| `vlink plan.2d plan.twg /t` | TWGES out. `vlink plan.twg plan2.2d /d` in |
| `vplot` | plot a drawing or shade file |
| `vspool` | send a spool file to a port |
| `crunch` | compile and uncompile menu, message, command and stroke files |
| `conv3d old.3d new.3d` | convert a 5.0 3D scene to 5.3 |
| `prelink in.igs out.igs /eyy` | rewrite IGES line ends (`/eyn`, `/eny`, `/enn`); names must differ |
| `txtdmp file` | print a text file with `<CR>` `<LF>` marks |

**The two directions of `/d`:** in `dlink`, `/d` *exports*; in `ilink` and `vlink`, `/d`
*imports*. `ilink /d` given a `.2d` file complains and then hangs.

**3D files.** `ilink box.3d box.igs /3 /i` exports a scene; `ilink box.igs box.3do /d /3` imports
as an object. `vlink box.3d box.twg /3 /t` and `/3 /d`; `vlink view.shd view.twg /s /t` and `/s /d`;
`vlink view.shd view.2d /x` turns a shade file into a 2D drawing.

| Option | Meaning |
|---|---|
| ilink `/3` | 3D |
| ilink `/Bn`, `/Sn` | bytes per IGES line; sides of a circle in a 3D object |
| vlink `/2`, `/3`, `/s`, `/x` | 2D (default), 3D scene, shade file, shade file to 2D |
| vlink `/l`, `/o`, `/db` | long format; override "bad first record"; show record numbers |
| vplot `/s`, `/v`, `/p`, `/n`, `/a` | plot spec, velocity, paper (`/pOTHERl,r,b,t`), copies, alignment |
| vplot `/c`, `/e`, `/d` | write a spool file; environment file path; do not advance paper |
| vplot `/h`, `/i`, `/f`, `/t` | hidden lines, inverse shading, solid fill, trace edges |
| vspool `/p` | port: COM1:–COM4:, LPT1:–LPT3: |
| crunch `/m`, `/c`, `/t`, `/d` | menu, command menu, strokes from text, strokes from drawing |
| crunch `/u`, `/o`, `/a` | uncompile (redirect to save); old 5.1 menu format; allow any character |
| `/?` | help, for vplot, vspool, crunch, dlink, ilink, vlink and conv3d |

## Configuration (ENVIRO)

Main menu **E**, or `cd \vcad53` and `enviro`. **N** next menu, **X** save and exit, **Escape
abandons all changes**. Choose an item by letter; Space/Backspace step through values, Tab or a
letter skips, Enter accepts.

| Menu | Settings |
|---|---|
| 1, **I** input device | device, port, borders in inches |
| 2, **O** output devices | drafting plotter and port, hardware features, limits; plot utility device (`Same as above`); spool file path |
| 3, **S** screen | device, port, hardware features, pan/zoom, drafting display list, modeling display list, grid, cursor, menu, border and background colours, palette, monitor, print-screen device |
| 4, **D**, **M**, **B** | the Drafting, Modeling and Bill of Materials environments, each with sub-menus (**N** next, **Q** quit) |

- **Drafting**: workfile limits (objects 4000, different symbols 100, symbol components 1500);
  program file paths; paths for drawings, libraries, macros, commands, overlays, fonts, menus and
  colour tables; start-up macro, command, overlay, menu, colour table and button files.
- **Modeling**: workfile limits (points 800, object-editor memory in expanded memory), hardware
  polygon fill, paths and start-up files.
- **Bill of Materials**: paths, start-up files, report printer port (`lpt1:`).

**Devices supported** (names as listed):

- **Input:** AT&T, HP Vectra, Kraft, Logitech C-7/R-5/R-7, Microsoft Serial and Bus, Mouse
  Systems, SummaMouse, Tandy and Torrington mice; the keyboard; digitizers from Calcomp, Complot,
  Geo-Graphics, GTCO, HP, Hitachi, Houston Instrument, Kurta, Mutoh, Numonics, Pencept and
  Summagraphics.
- **Output:** Apple LaserWriter, AST, AT&T, Benson, Bruning Zeta, Calcomp, C.Itoh, Data Products,
  Enter Sweet-P, HP (7220, ColorPro, 7470, 7475, 7550, 7580, 7585, 7586, DraftPro, DraftMaster,
  7510 film recorder), Houston Instrument, Imagen, Ioline, JDL, KMW, LaserMaster, Mutoh, Numonics,
  Roland, United Innovations, Western Graphtec; printer dumps for HP PaintJet and LaserJet,
  Tektronix 4696, Epson FX-80, JDL, Okidata.
- **Screens:** CGA (640x200) and Hercules (720x348) up to 1280x1024, including EGA, VGA, PGA and
  many CAD boards, single or dual screen.

## Files

Paths are under `C:\VCAD53`.

| Extension | Folder | What it is |
|---|---|---|
| `.2D` | `V2D\DRAW` | 2D drawing |
| `.2DL` | `V2D\LIB` | symbol library |
| `.LST` | `V2D\DRAW` | saved display list |
| `.MAC` | `V2D\CUSTOM`, `V3D\CUSTOM` | macro (text) |
| `.LUT` | `V2D\CUSTOM` | screen colour table (text) |
| `.CMD`, `.TAB` | `V2D\CUSTOM` | tablet command areas and menus |
| `.3D` | `V3D\SCENE` | 3D scene |
| `.3DO` | `V3D\OBJECT` | 3D object from the editor |
| `.SHD` | `V3D\SHADE` | hidden-line or shaded view |
| `.SPL` | `SPOOL` | plot file (HP-GL, PostScript and so on) |
| `.DXF`, `.IGS`, `.TWG` | where you put them | DXF, IGES 3.0, TWGES |
| `.BMT` | `VBM\TABLES` | match table |
| `.BDF`, `.BLA` | `VBM\TABLES` | description and labour tables |
| `.BSP` | `VBM\TABLES` | report spec |
| `.BCT` | `VBM\REPORT` | count table |
| `.BRP` | `VBM\REPORT` | report (text) |

Other program files: `V2D.HLP` (2D help), `V2D.MNU` and `V2D.MES` (menus and messages, compiled),
`V2D.PAT` (line styles), `V2D.HAT` (hatch work file), `ENVIRO.CFG`, `IODOS.CFG` and `ENVIRO.ENV`
(device lists and your settings).

**Versions.** `.2D` and `.2DL` files written by 5.3 carry format number 52, `.3D` scenes 53 and
`.3DO` objects 50. The files are binary, little-endian: `.2D` and `.2DL` in 128-byte records,
`.3D` and `.3DO` in 32-byte records. 3D scenes from version 5.0 are converted with `conv3d`.
