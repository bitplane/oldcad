# Using DynaCADD 2.04 (Amiga demo version, Ditek International, 1992)

DynaCADD is a 2D and 3D drafting program by **Ditek International** (2800 John St., Unit 15, Markham, Ontario,
Canada). This page is about the free demo for the Amiga, on four disks dated 20 January 1992 (distributed on Fred
Fish disks 603 to 605). Its title bar says `DynaCADD 2.04 DEMO`; the program file is version 2.04.02.

**What the demo is good for.** You can draw, dimension, edit, work in 3D, open DynaCADD parts and DXF or DEF files,
and plot or print to a disk file (HP-GL, PostScript, IFF picture). **You cannot save your work or export it**
("all save and export related functions have been disabled", says its ReadMe). To keep a drawing, plot it.

Where this page says "the help says" or "the ReadMe says", the statement comes from the program's own texts
(`Config/Help.HLP` and `ReadMe!`). "In the Atari version" marks something known from DynaCADD for the Atari ST.

## Install and start

**What it needs**: an Amiga with at least 1 MB of RAM, a hard disk or two floppy drives, and a screen of at
least **640 x 400**.

**Installing.** The disks come with an installer, `InstallHD`. You can also copy the drawers of disks 1, 2 and 4
into one drawer called `DynaCADD` and add two empty drawers in it, `Figures` and `Transfer`. Disk 1 has the normal
68000 program; disk 3 has a build for machines with a 68881/68882 maths coprocessor.

**Starting.** From a Shell:

    stack 60000
    cd SYS:DynaCADD
    DynaCADD

(The ReadMe asks for a stack of at least 16384.)

**The screen mode matters.** DynaCADD opens its screen in the same mode as your Workbench. On an ordinary PAL
640 x 256 Workbench, half of the program is off the bottom of the screen. Before starting it, set the Workbench to
an interlaced mode (Prefs > ScreenMode, for example PAL: High Res Laced, 640 x 512).

**In an emulator** (FS-UAE, for example): an A1200 with Kickstart 3.1, 8 MB of fast RAM and a hard-disk directory
works, with a laced Workbench screen as above. No dongle or key is asked for.

## The first screen

A box called **Current Drawing Parameters** appears. DynaCADD works on a **part** (the model) that holds one or more
**drawings** (sheets showing the model). Nothing can be drawn until both are active.

1. Click `Activate Part`. In the file selector, type a new name in the `File` field (or pick an existing part) and
   press Return. Wait for the busy pointer to go away.
2. Click `Activate Drawing`, type a name, press Return, and wait again.
3. Choose units (`Inches`, `mm`, `Feet`, `cm`, `Yards`, `m`, `Miles`, `km`), a sheet size (`A` to `E`, `AA` to `AE`,
   `A4` to `A0`, or type `W` and `H`; the start-up sheet is 11 x 8.5) and a scale (`D:` drawing units to `A:` actual
   units).
4. Click `OK`.

If you click `OK` without a part, it says "No Part currently active. Please activate a Part." After changing to
another part you get "No Drawing currently active. Please activate a Drawing."

The same box comes back from the menu **Set > Drawing...**. Changing part or drawing there first warns: "Activating
a new Part will abort any changes to the current Part which have not been saved." (the same for a drawing).

**File selector** (`Select Part`, `Select Drawing`, `Select File`): a list, a path bar, `Parent`, `Drives`, `Sort`,
`Path`, `File`, `OK`, `Cancel`. The `File` field takes a **bare name only**. If you type `RAM:test` there you get a
file literally called that in the current drawer; change drawer with the path bar, `Parent` or `Drives`.

## The screen

* **Menu bar** (title bar): `DynaCADD  File  Set  Tools  Images  GCP`. It opens with the right mouse button **only
  while the pointer is in the title bar**.
* **Icon pads** at the left. The top twelve icons are the command groups, the `2D`/`3D` mode button and `UNDO`.
  Picking a command shows its options in the pads below, then the selection and location pads.
* **Icon row** at the top right: zoom, scroll and repaint buttons.
* **Drawing area**, with the sheet as a dashed rectangle.
* **Status line** at the bottom: what the program is waiting for ("Select a 2D Location...", "Select a 2D
  Entity...") and the pointer's X and Y.

## How commands work

You can click icons or **type commands**. Just start typing: each word ends with a space, no click needed, and case
does not matter. For example `INSERT LINE ` or `TRANSFORM ROTATE `. **Wait a second or two after typing a command**
before clicking or typing values, or the first input can be lost and the command does nothing.

A command line has this order: command, type, options ("flags" such as `TEXTHEI`), then what to select, then where.
An option that needs a number opens a **Calculator** window: type the number and press Return.

**Ending a step.** `;` or the **right mouse button** (pointer not in the title bar) ends a selection or a chain.
A comma separates data.

**Giving a location.** Click in the drawing, or type coordinates: press **Return** (this opens the coordinate
entry), type `x,y` (in 3D `x,y,z`), press **Return**. Coordinates are in drawing units from the origin at the lower
left corner of the sheet.

**Snaps** (location pad, or typed before a location): `LOC` free location (F1), `END` of a line or arc (F2), `ORG`
centre or origin (F3), `INT` intersection (F4). The pad also has absolute and relative X, Y, Z, angle and distance
entries.

**Selecting entities.** Click them one by one, or choose from the selection pad or by typing: `BYALL` (everything),
`BYWIN` (inside a window: two corners), outside window, view, polygon, `LST` (last entity), layer, colour, style,
weight, chain, filter. Selected entities turn dotted. Finish with `;`.

**Keys**: F1 `LOC`, F2 `END`, F3 `ORG`, F4 `INT`, F5 `BYDIG` (pick one by one), F6 `BYWIN`, F7 `BYPWIN`
(polygon window), F8 `DZALL` (whole sheet), F9 `DZWINDOW` (zoom window), F10 `REPAINT`. The **Help** key shows help
for the active command.

**Zoom buttons** (top right) and their words: `DZLAST`, `DZIN`, `DZOUT`, `DZALL`, `DZEXTENTS`, `DZWINDOW`,
`SCROLL`, `CENTER`, `REPAINT`, `REGEN`.

**Undo and delete.** `DELETE `, pick the objects, `;`. `DELETE BYALL ` then `;` removes everything. The `UNDO`
button reverses the last major command (the Atari version asks for confirmation first).

## Worked example 1: a dimensioned plate and a plot file

Inches, on the default 11 x 8.5 sheet. "Give `2,3.5`" means: press Return, type `2,3.5`, press Return. Pause a
moment after each command.

1. At the start box: `Activate Part`, type `PLATE`, Return, wait; `Activate Drawing`, type `D1`, Return, wait; `OK`.
2. Type `DZALL `.
3. Type `INSERT CIRCLE CIRRAD `. In the calculator type `.5`, Return. Give `2,3.5`.
4. Type `TRANSFORM ARRAY NX `, type `3`, Return. Type `INCX `, type `2`, Return. Type `BYALL `, then press `;` once.
   You now have three holes, at x = 2, 4 and 6.
5. Type `INSERT BOX `. Give `1,2`, then `7,5`.
6. Type `INSERT TEXT TEXTLOC `. In the Text Editor type `PLATE`, press **Ctrl+Return**, wait a few
   seconds until the box has gone and the screen is redrawn, then give `1,5.5`.
7. Type `DIMENSION DIMHORI `. Give `1,2`, `7,2`, then `4,1.2` for the dimension line, then press `;`.
   It reads `6.000`.
8. Type `DIMENSION DIMVERT `. Give `7,2`, `7,5`, then `7.8,3.5`, and press `;`. It reads `3.000`.
9. Type `OUTPUT PLOTTER `. In **Current Plotter Parameters** click `Config` and choose `HP-7580.PLT` (type the name,
   Return, `OK`). Click `Disk`, then `PLOT`. Type `plate`, Return, `OK`.

The HP-GL plot is now `plate.PFL` in the drawer `DynaCADD/Parts/PLATE`.

## Worked example 2: a 3D block with hidden lines removed

A new 3D drawing has **no view**, so make one first or you will see nothing.

1. Activate a new part `BLOCK` and drawing `D1` as above. After the first example, choose **Set > Drawing...**,
   answer `OK` to the "will abort any changes" warnings and `Ok` to "No Drawing currently active", then finish with
   `OK`. Each activation takes 10 to 20 seconds; anything typed or clicked while the pointer is a clock is lost.
2. Type `INIT3D `. The `2D` button now reads `3D`.
3. Type `EDITVIEW DEFVIEW CVIEWGCP `. In **Select Geometric Co-ordinate Plane** click `Iso`. Give `5,3` (where the
   model's origin goes on the sheet), then press `;` to let the view fill the sheet. Axis arrows appear.
4. Type `INSERT BOX `. Give `0,0,0`, then `3,2,0`.
5. Type `TRANSFORM PROJECT PROJDEPTH `, type `2`, Return. Type `PROJFACES BYALL `, press `;`, wait, press `;` again.
   You have a block 3 x 2 x 2: four walls with faces, open at the top.
6. Type `EDITVIEW HIDEFACE ` and click inside the view. The hidden edges and the axis arrows disappear,
   and you look into an open box.

## Insert: drawing objects

All words follow `INSERT `.

| Words | What to give |
| --- | --- |
| `POINT` | positions; each makes a small cross |
| `LINE` | positions one after another; `;` or right button ends the chain |
| `LINE ORTHO` | as `LINE`, each piece forced horizontal or vertical |
| `LINE VERTICAL`, `LINE HORIZONT` | one direction only |
| `LINE PERPEND`, `LINE PARALLEL` | click the reference line, then start and end |
| `LINE TANTO` | click two circles; the side you click is the side touched |
| `LINE TANPOINT` | a start point, then a circle or arc. In this demo it has drawn nothing |
| `BOX` | two opposite corners |
| `CIRCLE` (`C2POINT`, default) | centre, rim point |
| `CIRCLE CIRRAD` / `CIRDIA` | radius or diameter, then centre |
| `CIRCLE CIRCIRCUM` | three points on the rim |
| `CIRCLE CBETWEEN` | the two ends of a diameter |
| `CIRCLE CIRRADLOC` | radius, then two rim points |
| `ARC` | centre, start, end; runs **anticlockwise** from start to end |
| `ARC ARCRAD` / `ARCDIA` | radius or diameter, then centre, start, end |
| `ARC ARCCIRCUM` | three points; see below |
| `ARC ABETWEEN` | the two ends of a diameter, anticlockwise |
| `ARC ARCRADLOC` | radius, then the two end points |
| `ELLIPSE` | centre, end of major axis, a point for the minor axis |
| `ELLARC` | as `ELLIPSE`, then start and end |
| `POLYGON` | centre, then a point; six sides. `POLYGON POLYSIDES ` changes the number |
| `SOLID` | corners in order, `;`: a filled area (2D) |
| `FACE` | three or four 3D corners |
| `FILLET FILRAD` | radius, then two lines |
| `TEXT ...` | see "Text" |
| `SECTION`, `HATCH` | fill a closed outline with parallel lines or a pattern; give a window round it (`BYWIN`), `;` |
| `SUBFIG`, `POLYFIG` | place a stored figure (as one group, or loose) |

`ARC ARCCIRCUM` draws anticlockwise from point 1 to point 3 **whichever side point 2 is on**, so give the points
in anticlockwise order. `LINANG` and `LINLEN` fix the angle and length of lines.

**Fillets.** The clean way is to draw the two lines so that each stops one radius short of the corner: the fillet
then joins them with a quarter circle. On two lines that already meet, the result can come out broken, with a short
slanting piece and no error message. Check every corner.

Other shape options: `ARCSTARTA`, `ARCENDA`; `ELLMAJRAD`, `ELLMINRAD`, `ELLMAJDIA`, `ELLMINDIA`, `ELLROT`;
`ELAMAJRAD`, `ELAMINRAD`, `ELAMAJDIA`, `ELAMINDIA`, `ELAROT`, `ELASTARTA`, `ELAENDA`; `POLYROT`, `POLYRAD`,
`POLYDIA`, `POLYAFLAT`; `FILDIA`, `CFILRAD`, `CFILDIA`; `SECTDIST`, `SECTANGLE`, `HATCHX`, `HATCHY`;
`SFIGROT`, `SFIGXSCA`, `SFIGYSCA`, `SFIGZSCA` (and `PFIG...`). Choose a hatch pattern with **Set > Hatch Pattern...**
(a preview, two arrows, `OK`).

## Text

`INSERT TEXT TEXTLOC ` opens the **Text Editor** (`OK`, `Cancel`). **Return starts a new line** (a paragraph mark
shows); **Ctrl+Return accepts**. Then give the position.

| Word after `INSERT TEXT` | Effect |
| --- | --- |
| `TEXTLOC` | place at one position |
| `TEXT2ROT` | two positions give start and direction |
| `TEXTDIGI` | three corners of a box; the text is fitted into it |
| `TEXTASSUM` | copy size and angle from existing text |
| `TEXTWID`, `TEXTHEI` | width and height of one character (width does not follow height) |
| `TEXTROT`, `TEXTSLANT` | angle; slant, for example -15 |
| `TEXTLEFT`, `TEXTRIGHT`, `TEXTCENT` | justification |
| `SETPSPACE` | character spacing |

`%%c` gives the diameter sign, `%%d` degrees, `%%p` plus/minus. Text sizes stay set for later text **and
dimensions**, arrowheads included: after a heading with `TEXTHEI` 0.5, set it back (0.125 high, 0.1 wide is
normal). In the Atari version these sizes are millimetres on a metric sheet, inches otherwise.

Fonts: `CREATE LOADFONT ` loads a font file, `CREATE SELFONT ` chooses one.

## Dimensions

Words follow `DIMENSION `. **Linear dimensions appear only after `;` or the right button**; until then you see small
x marks. Figures have three decimals by default.

| Words | What to give |
| --- | --- |
| `DIMHORI`, `DIMVERT`, `DIMLOC` | two points, then the place of the dimension line, `;` (`DIMLOC` is aligned) |
| `DIMHCHAIN`, `DIMHBASE` | several points, the line, `;`: a chain, or all from the first point |
| `DIMVCHAIN`, `DIMVBASE`, `CHCHAIN`, `CVCHAIN` | the vertical and constant-line forms |
| `DIMLINE` | a line, then a position |
| `DIMRAD`, `DIMDIA` | click a circle, then a position |
| `DIMANGLE` | two lines, then a position |
| `DIMCLINE` | click a circle: centre lines |
| `DIMCCLINE` | centre position, click a circle, `;`: circular centre line through it |
| `DIMLEADER` | text in the editor, then the arrow point and further points, `;`. In this demo nothing has appeared |

**Set > Dimension...** (Right Amiga+D), **Dimension Parameters** (* = as supplied): Arrowhead Type Arrow / Circle /
Slash; Arrows In* / Out; Arrow Fill / Open; Auto Tolerancing On / Off* / Set Limits, with Limits / Variation1 /
Variation2; Arch / Decimal*; In Line / Above / Below; Unidirect* / Angled / Align; Lead Zero(s), Trail Zero(s),
D.M.S. / Deg.*, Abb'r, 000,00 / 000.00*; Suppress Arrow 1, Arrow 2, Extnsn 1, Extnsn 2, Text; Prec 0-9 (3);
View Echo 1-4; Set Globals; OK.

## Transform: changing what is there

Words follow `TRANSFORM `. The usual order: type the command and its options, pick the objects (they turn dotted),
press `;`, give the positions, press `;` again. `Escape` closes dialog boxes.

| Words | What to give, and the result |
| --- | --- |
| `TRANSLATE TRANMOVE` / `TRANCOPY` | from, to: move or copy |
| `TRANSLATE TRANMCOPY` | from, to, then further "to" points: several copies |
| `ROTATE` | centre; 90 degrees anticlockwise. The pad has angle increment (`ROTANG`) and number of copies (`ROTNCOPY`) |
| `MIRROR` | two points of the mirror line; the original moves |
| `SCALE` | from, to: the ratio of distances resizes (a circle at 9,1.5 pulled from 9.5,2 to 10,2.5 doubled) |
| `STRETCH` | from, to: the line 1,4 to 3,4 pulled from 3,4 to 4,4 became 0,4 to 4,4 |
| `ARRAY` | `NX`, `INCX` (and `NY`, `INCY`; 3D `NZ`, `INCZ`), pick, **one** `;`. The number **includes** the original; spacing is 1 unless set |
| `OFFSET DISTANCE` | distance, pick, `;`, a point on the wanted side |
| `OFFSET THROUGH`, `TRACEPATH`, `TRACEENDS`, `SOLIDPATH` | parallel copy through a point; outlines or fills of a path |
| `TRIM TRIMCORNR` | two lines: cut or extended to meet |
| `TRIM TRIMINC` | amount, then click near the end to lengthen |
| `TRIM TRIMINTOF`, `TRIMDIST`, `TRIMONE`, `TRIMMULTI` | trim to another object, to a length, one end or many ends to a point |
| `DIVIDE DIVNDIV`, `DIVIDE DIVLOC` | split into equal pieces, or at a point |
| `EQUIDIST` | equally spaced points along a path |
| `ALIGN` | move and turn objects by reference points |
| `MASK`, `UNMASK` | hide objects, show them again |
| `MODIFY CHARAD`, `CHALAYER`, `CHAPEN`, `CHALOC` | change radius, layer, pen/weight/style, position |
| `MODIFY EDITTEXT`, `CHATWID`, `CHATHEI`, `CHATROT`, `CHATSLA`, `CHATFONT`, `CHATSPACE`, `TXTORIENT` | change existing text |
| `PROJECT`, `REVOLVE`, `SWEEP` | 3D, below |
| `BURNVIEW` | make 2D objects of what a 3D view shows |

## Layers, pens, settings and reports

**Set > Layers...** (Right Amiga+L), **Layer Attributes**: columns Layer, Name, S, A, L, C, W, Style (in the Atari
version S is visible, A active, L locked, C colour, W weight); eight rows with a scroll bar; `OK`, `Cancel`.
The active layer is shown above the sheet (`LAYER:0`).

Layer commands follow `EDITLAYER `: `SELLAYER` (give the number) makes a layer active **and switches all others
off**; `LAYERON` switches layers on (then redraw); `SELLAYERT` activates without hiding, `LAYEROFF`, `LAYLOCK`,
`LAYUNLOCK`, `LAYERNAME`, `COPYLAYER`, and `COLLAYER`, `COLSTYLE`, `COLWEIGHT` (objects take these from their
layer).

* **Set > Pen Indexes...** (Right Amiga+P), **Current Pen Parameters**: pen colour 1-9 and A-F, weight 1-3, line
  style (`CONTINUOUS`, arrows for others), each with `Set`; `OK`.
* **Set > Pen Style...**, **Define Pen Style**: name arrows, Line Index, Global Line Scale, Local Line Scale,
  `Load`, `Save`, `OK`, `Cancel`.
* **Set > Hidden Line...**, **Hidden Line Parameters**: Generate Entities (make 2D lines of the visible edges),
  Display All Entities, Blended Planes (merge faces in one plane), Hide View 1-4, `OK`, `Cancel`.
* **Set > Track/Grid/Axis...** (coordinate readout, grid and axis spacing), **Color Palette...** and
  **Paper Color...** (screen colours) as in the Atari version; **Preferences...** is an extra item of the Amiga.

**Reports** follow `INFORM `: `COUNT`; `MEASURE MEASDIST`, `MEASANG`, `MEASPERIM`, `MEASAREA`; `VERIFY`;
`LIST LSTDRAW`, `LSTIMAGE`, `LSTGCP`, `LSTVIEW`, `LSTLAYER`, `LSTEXTENT`, `LSTMACRO`. They appear in a command
history window (`SHOWCOM`).

**Figures, groups, pictures, macros** (words follow `CREATE `): `DEFFIG` stores selected objects as a figure
file; `GROUP` and `RELEASE` group and ungroup (release also splits dimensions, hatches and polygons); `DEFIMAGE` /
`REMIMAGE` name a zoomed screen window for the **Images** menu; `DEFORIGIN` moves the sheet's 0,0; `DEFMACRO` ties
command words to **Ctrl** and a letter; `DEFGCP`, `TRANGCP`, `REMGCP` manage work planes. Saving of these is subject
to the demo's ban on saving.

## Curves

`INSERT CURVE` or the curve pad: `BEZIER` and `BSPLINE` take control points, right button to finish;
`CONVERT TOBEZIER` / `TOBSPLINE`; `BREAK` at a control point; `JOIN`; `MODCURVE` with `MOVECP`, `DELETECP`,
`INSCPB`, `INSCPA`, `REVERSE`. **Tools > Close Curve** makes new curves closed; **Tools > Graphics** shows control
points.

## Working in 3D

A part holds one 3D model. You see it through **views**, windows placed on a sheet, and build it on the current work
plane (**GCP**). `INIT3D` / `INIT2D`, or the `2D`/`3D` button, set the mode. In 3D positions are `x,y,z`.

**Views.** `EDITVIEW DEFVIEW `, optionally `CVIEWGCP ` to choose Top, Front, Right, Bottom, Rear, Left or Iso (Top
if not chosen); give the sheet point for model 0,0, then two corners of the window, or `;` for the whole sheet.
`CVIEWSCL` sets the view's scale. Further `EDITVIEW` words: `DELVIEW`, `VIEWGCP`, `ROTVIEW`
(`AXROT`, `AYROT`, `AZROT`), `REVCLIP`, `REVORG`, `REVSCALE`, `RESETVIEW`, `DYNAMIC`, `VIEWZIN`, `VIEWZOUT`,
`VIEWZEXT`, `SCRVIEW`, `HIDE`, `SEEK`, `HIDEFACE`.

The sample part `Tutor3D`, drawing `Tutor` (scale 2: 1), can look empty when it opens; typing
`EDITVIEW DEFVIEW CVIEWGCP ` (and cancelling the box) has sometimes brought its four views up.

**Extrude**: `TRANSFORM PROJECT PROJDEPTH ` height; `PROJFACES ` for faces; pick; `;`; `;`. `PROJSCALE` makes the
far end larger or smaller.

**Revolve**: `TRANSFORM REVOLVE REVNCOPY ` number of copies (for example 4); click the profile line; `;`; give two
points of the axis; `;`. A line parallel to the axis, with 4 copies and the full turn, makes a square drum with
faces. `REVANG` sets the total angle (-360 to 360), `REVNMESH` adds arcs round the axis, `REVFACE` makes faces
(it was already on).

**Sweep**: `TRANSFORM SWEEP `, type the number of profiles per path piece in the calculator, pick the profile,
then a connected path, `;`. The path is read along Z and its distance from the start sizes each copy; `SWEEPFACE`
adds faces. A circle with one upright line as its path produced nothing.

**Hidden lines**: `EDITVIEW HIDEFACE ` and click in the view. It needs faces.

**Work planes**: the **GCP** menu lists Top, Front, Right, Bottom, Rear, Left, Iso (Top ticked at start). Your own:
`CREATE DEFGCP `, a name, then `GCPVIEW`, `GCPPLANE` (origin, point on X, point on Y), `GCPNORMAL` (two points on
Z) or `GCPARC`.

## Menus

Open with the right button on the title bar. Shortcuts are **Right Amiga** plus the letter.

| Menu | Items |
| --- | --- |
| DynaCADD | **Information...** (version 2.04.02; Ditek International, copyright 1988-1992) |
| File | **Save Part...** (S), **Save Part As...**, **Save Default...**, **Merge Drawing...** (M), **File Transfer...** (X), **Clear...**, **Restore...**, **Database Sort...**, **Memory Status...**, **Background Output...**, **Quit...** (Q) |
| Set | **Drawing...** (N), **Dimension...** (D), **Track/Grid/Axis...**, **Pen Indexes...** (P), **Pen Style...**, **Layers...** (L), **Hatch Pattern...**, **Hidden Line...**, **Preferences...**, **Color Palette...**, **Paper Color...** (Z) |
| Tools | switches, below |
| Images | 16 places for named screen windows, `Empty` until used |
| GCP | Top, Front, Right, Bottom, Rear, Left, Iso, own planes |

**File items** (from the Atari version unless said): **Merge Drawing** adds another drawing to the current one;
**Clear** empties the part and drawing from memory; **Restore** reloads them from disk; **Database Sort** compacts
the data; **Memory Status** shows free memory; **Background Output** plots a spool file while you work; **Quit**
opens **Quit DynaCADD** with `Quit` ("Quit the current session without saving. ALL CHANGES SINCE THE LAST SAVE WILL
BE LOST!"), `SAVE` and `Cancel` (seen in this demo).

**Tools** (* = ticked at start): Frame* (F, sheet outline), GCP* (J), Drawing Origin* (O), Grid (G), Axis (A),
Graphics* (Y, curve control points), Tracking* (T, coordinate readout), Help Messages* (H), Close Curve (W), View
Clipping* (V), Rubber Band* (R), Full Crosshairs* (C), Text Boxed (B, text as boxes), Printer Echo (E),
Inheritance* (I, copies keep their layer and pen).

**Right Amiga+N** is also an Amiga system key: it may bring the Workbench screen to the front instead of opening
**Drawing...**. Right Amiga+M brings DynaCADD back. Use the menu.

## Opening and importing files

The demo opens DynaCADD's own parts (`Parts/NAME.PRT`, with drawings `NAME/SHEET.DWG` and `SHEET.DPT`): activate
the part, then the drawing. The samples `Tutor2D` and `Tutor3D` come with it. Parts from DynaCADD 1.5 to 1.84 need
conversion first (Atari version).

Other formats: **File > File Transfer...** (Right Amiga+X), with a part and drawing active. Click the format on the
import side, type the file name with its extension, Return, `OK`. Files are looked for in `DynaCADD/Transfer`.

* **DEF**: DynaCADD's text exchange format, 2.0 and 3.0 detected automatically; the file `DEF300`
  describes it. Lines, circle, arc and text of a 3.0 file came in.
* **DXF 2D** and **DXF 3D**: asks **DXF Background Color** `Dark` / `Light` / `NONE` (NONE keeps colour numbers;
  DXF colours become pens of the same number). Answer the box before typing anything. LINE, CIRCLE, ARC and TEXT
  from a file with only an ENTITIES section come in correctly; DXF 3D switches to 3D mode and shows a slanted view.
  The ReadMe says DXF input is upgraded to AutoCAD Release 10.
* **IFF CADD** is greyed.

## What the demo refuses

A box with one button `Ok`: **"The selected command is not available in the Demo version."**

* **File > Save Part...** first asks "Saving the current Part will overwrite any existing files. Do you wish to
  continue with saving the current Part?" (`SAVE` / `Cancel`), then refuses. Nothing is written.
* **DEF 3.0 export** shows the file selector and refuses after you give a name.
* The ReadMe says all save and export functions are disabled; the export list (DEF 3.0, DXF 2D, DXF 3D, Imagine,
  Sculpt, LightWave, VideoScape, Caligari; IFF 2D greyed) is therefore of no use in the demo.

**Not refused:** plotting, PostScript, printing to disk and point files, described next.

## Output

All four start with `OUTPUT ` or the output pad. To write a file, choose `Disk`; DynaCADD then asks for a name,
type a bare name, Return, `OK`. Files go to the part's drawer.

**HP-GL plot: `OUTPUT PLOTTER `.** **Current Plotter Parameters** says "Plotter: No Plotter Active" at first:
`Config` opens **Select Plotter Driver** (`DynaCADD/Drivers/*.PLT`; HP, DMPL and others). Plot Extent Drawing /
View / Window / Dbase; Plot Scale None / Drawing / User / Best Fit; Paper Size A-E, MAX, AA-AE, A4-A0; Save, Config,
Mirror, Rotate, Inquire, Disk; pens 1-F with speeds; Serial / Parallel; `Abort`, `PLOT`. With `HP-7580.PLT`, `Disk`
and `PLOT` you get `NAME.PFL`, plain HP-GL text.

**PostScript: `OUTPUT POSTSCRPT `.** **Current PostScript Parameters**: PS Extents Drawing / View / Dbase; PS Scale
Drawing / None / Best Fit; Output To Serial / Parallel / Disk; Modifiers Mirror X, Mirror Y, Rotate; Set Pen 1-F;
Page Size, No., Color; Setup PS / EPS / Weights; `Save`, `Abort`, `PRINT`. To disk it writes `NAME.PS`. The plain PS
file has **no `%!PS` first line**; add one if a program or printer does not recognise it. Ghostscript renders it.

**Printer or picture: `OUTPUT PRINTER `.** **Current Printer Parameters**: Print Extents Drawing / View / Dbase;
Orientation Horiz / Vert / Multi; Scale Best Fit / Drawing / Maximum; Output To Parallel / Serial / Disk; Save,
Config, FormFeed; Sheet Size 9.0 to 14.0; `Abort`, `PRINT`. Without a driver, `PRINT` says "No Printer Driver has
been selected. Please select a Printer Driver using `Config' and retry." The drivers (`*.PNT`) include Epson LQ and
other printers, LaserJet, and two that make **picture files**: `ILBM072/150/300` (IFF) and `IMG072/150/300`.
With `ILBM072.PNT` and `Disk` you get `NAME.IFF`, a black and white IFF ILBM picture (560 x 724 for sheet size
10.0); with `Horiz` the drawing lies turned a quarter turn in it.

**Point file: `OUTPUT POINTFILE `.** Pick **point objects** (lines and circles give nothing), for example
`BYALL `, then `;`; **Select Point File** asks for a name. The file has one line per point:

    8.00000000, 2.00000000
    9.00000000, 3.00000000

## Programs that come with it

Run them from a Shell in the `DynaCADD` drawer.

* **FontEdit** (version 1.18): editor for the vector fonts. It opens an untitled font at character A (065) with a
  grid and tool buttons for drawing and editing strokes. In the Atari version its menus load and save fonts, choose
  the character, zoom and set the grid.
* **MakePlot** (version 1.12): editor for plotter drivers: Plotter name, `HPGL` / `DMPL` / `CLCP`, number of pens,
  resolution, post-processing commands, the plotter commands (pen speed, up, down, window clip, select pen, rotate,
  delimiter), ISO and ANSI plotter sizes; `Load`, `Save`, `Small plotter`, `QUIT`.
* `SetupWork` (a script) and `Networks` (a note on the `DynaCADD:` and `DynaWORK:` assigns for network use).

## Files

| File | Contents |
| --- | --- |
| `NAME.PRT` | the part (3D model) |
| `NAME/SHEET.DWG` | a drawing's settings and views; **not** an AutoCAD DWG |
| `NAME/SHEET.DPT` | the drawing's 2D objects |
| `*.PLT`, `*.PNT` | plotter and printer drivers |
| `*.PFL`, `*.PS`, `*.IFF` | plot, PostScript and picture output |
| `*.FIG`, `*.FNT` | stored figure; font or hatch pattern |
| `Config/Help.HLP`, `Config/HelpMsg.DAT` | help texts |

## Traps

| What happens | Why, and what to do |
| --- | --- |
| Half the program is off the screen | Workbench is not in a laced mode |
| A typed command does nothing | You clicked or typed too soon, or missed the space after the last word. Type it again |
| Menus do not open | The pointer must be in the title bar; elsewhere the right button means `;` |
| A dimension shows only x marks | Press `;` or the right button |
| A move or copy does not happen | Press `;` a second time |
| Huge arrows and figures in dimensions | Text height and width are still large from earlier text |
| The drawing vanished after choosing a layer | `SELLAYER` switched the others off; `LAYERON` 0, redraw |
| Nothing shows in a new 3D drawing | It has no view; `EDITVIEW DEFVIEW` |
| Clicks ignored while the pointer is a clock | Activating parts and drawings takes a while; wait |
| Everything is lost on leaving | The demo cannot save: plot or print to disk first |
