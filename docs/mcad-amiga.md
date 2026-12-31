# Using mCAD 1.2.5 (Amiga, 1987)

[![A tail vane for a windmill](pictures/mcad-amiga.png)](https://youtu.be/1WO-fRiTEkY)

mCAD is Tim Mooney’s 1987 two-dimensional drafting program. It draws connected
strokes and lets you edit them individually, group them, and save groups as
reusable parts. This version saves editable `.cad` drawings, often
extensionless part files, HP-GL `.plt` plots and dot-matrix printer streams. The screen title, startup usage message and
`mCAD.doc` identify the tested version as 1.2.5. The disk’s `READ.ME`, by
Thomas H. Handel, describes the older 1.2.2 release. Charlie Heath of
MicroSmiths supplied the file requester and palette tool.

The full shareware release supports saving. Mooney asked users to register, with support and access to source code included in registration. [Amiga Museum disk archive](https://amigamuseum.emu-france.info/Fichiers/ADF/Utilitaires-Applications/mCAD%20v1.2.5%20%281987%29%28Tim%20Mooney%20-%2017-Bit%20Software%29%28SW%29.zip)

There's a [film of drawing a tail vane for a windmill](https://youtu.be/1WO-fRiTEkY) in it.

## Starting it

Use your own bootable Workbench system. FS-UAE 3.2.35 with an A1200,
Kickstart 3.1 and 8 MB Fast RAM worked. Booting the distribution ADF
directly gave a black screen in both A1200 and A500 profiles with
Kickstart 3.1. Mount it as a data disk, or extract its files to a writable
Amiga volume. Keep the supporting files alongside the executable. You
can attach a separate host directory as a writable Amiga volume named
`Results:` for drawings and output.

Open a Shell and `CD` into the program directory. Enter `Stack 30000`
and then `mCAD` for a blank drawing. At the CLI, `mCAD ?` prints
`mCAD [filename]`. For example, `mCAD Results:example.cad` opens an existing
drawing or gives a new drawing that name. The application opens its own
screen. **Project → Quit** returns to the CLI when started there.

Keep these in the working directory.

| File or directory | Use |
| --- | --- |
| `mCAD` | Executable. |
| `mCAD.txt` | Stroke font used by typed text. Lettering depends on this file. |
| `mCAD.rgb` | Sixteen palette entries. mCAD uses built-in colors if it is missing. |
| `Part/` | Default drawer for reusable parts. Keep the drawer even for a fresh installation. |
| `mCAD.prtdef` | Destination, orientation, resolution and control codes for PrtScrn. |
| `PRTDEF/` | Alternative Epson MX-80 and Star Gemini-10X settings with their own readme. |
| `sendplt` | AmigaDOS Execute script for serial single-pen plotting. |
| `stage.cad`, `OptoDAC.cad` | Supplied examples. Both opened successfully in 1.2.5. |
| `mCAD.doc`, `READ.ME` | Original menu reference and release notes. |

## Mouse, menus and selection

Hold the **right button** to show the Amiga menu bar. While holding it, move
over the menu and then down to the command. Release on the highlighted row.
The **left button** supplies points and confirms choices. Many tools stay
available for another operation. When in doubt, right-click to abandon a
preview before opening another menu.

When a tool asks for an object, click on its visible stroke. mCAD highlights
the candidate, including all members if the object belongs to a group. A right
click cycles candidates where geometry overlaps. A second left click accepts
the candidate. Tools such as Move and Size then preview the change. A further
left click commits that preview and a right click cancels it. The Edit table
describes the tools that commit as soon as selection is confirmed.

Use the point under the tip of the pen pointer. The program can show an
additional graphics cursor dot because the hardware pointer is coarser than
the drawing screen. The manual recommends putting the pointer’s hot spot on
a transparent pixel in Amiga Preferences, under **Edit Pointer → Set
Point**, to see the dot. **Options → X-Hair** gives a crosshair instead.
The manual also describes the Amiga-arrow keys for fine mouse motion and
Amiga-Alt for keyboard mouse clicks. Host emulator key mappings may differ.

## First drawing and save

1. Choose **Draw → Line**. Click a starting point and a second point. Click
   again at that second point to finish the line. For several connected
   segments, keep clicking new points and repeat the last click.
2. Choose **Draw → Box**. Click one corner and then the opposite corner.
   A light preview appears while choosing the opposite corner.
3. Choose **Project → Save As**. Put `Results:example.cad` in the **file**
   field while the **drawer** field is empty. Press Return or click **OK**.
   The requester may prefill an earlier name with its insertion point at
   either end. Clear the whole field before typing.
4. Reopen with **Project → Open** and confirm the erase prompt if it appears.
   Enter the saved path. Opening fits the view to the drawing. A single line
   can span almost the whole viewport when reopened.

A CAD drawing and a part use the same file syntax. Use `.cad` for a drawing
you intend to open from Project. Parts on the supplied disk have bare names.
The drawing coordinates are independent of zoom and use positive Y upward.
Use **ShowXY** to read their values.

## Project menu

| Command | Operation |
| --- | --- |
| **New** | Clears the drawing after confirmation when there is geometry. Save before clearing. |
| **Open** | Replaces the drawing with a native ASCII mCAD drawing or part. The MicroSmiths requester allows selecting a file in the current drawer or entering its name. An open drawing can trigger an erase confirmation before the requester. |
| **Save** | Writes the current drawing name. A startup filename, an opened file or a successful Save As establishes the name. A plain start uses `mCAD.out`. |
| **Save As** | Prompts for a new filename and makes that the current drawing name. A volume-qualified filename worked with the drawer field empty. A bare name is relative to the drawer shown. Keep a separate working file when exploring bundled samples. |
| **Plot** | Writes a whole-drawing HP-GL file with suffix `.plt`, derived from the current drawing path. The file contains plotter initialization, scaling and serial handshaking commands. Plotting was verified to a file. |
| **..1 Pen** | Writes 16 files, `.plt0` through `.pltF`, for manual pen changes. Send `.plt0` first because it initializes the plotter. The streams select plotter pen 1. |
| **PrtScrn** | Writes a monochrome screen-area raster using `mCAD.prtdef`. Rotate and scale via that file. A file output is useful for capturing the exact printer bytes. |
| **About** | Toggles the title bar, which carries the version and author. |
| **Quit** | Exits mCAD. It can ask to save a modified drawing. |

The native file can be reopened after restarting the emulator. The device
streams from Plot, ..1 Pen and PrtScrn are intended for their respective
devices. The example `line.cad` is a single line that can be used to compare drawing and device output.

## Part menu

| Command | Operation |
| --- | --- |
| **Open** | Opens a saved part into the current drawing. Choose a file, then move the mouse to see the highlighted part follow the pointer. Left-click at the placement point. This adds geometry to the drawing. |
| **Save** | Select and confirm a group to write under the current part name. |
| **Save As** | Select and confirm a group, then enter a filename. In the default drawer `part`, enter a bare name such as `box-and-circle`. |
| **Group** | Draw a rectangle that fully encloses the objects to combine. Include objects from existing groups to merge those groups. A later selection of any member highlights the whole group. |
| **UnGroup** | Select and confirm a member of the group to split it into individually selectable objects. |

The requester starts in `part` for these commands. A missing drawer can
produce **Wrong disk?**. Choose the drawer separately when changing location.
Putting `Results:box-and-circle` into the file field while the drawer was
`part` produced an insert-volume request for `part/Results` and a crash after
Cancel in this setup. Save to a bare filename and move or copy the file from the
host’s `system/Part/` directory when transferring it.

When it is hard to enclose a complete group all at once, use several grouping
rectangles with a member of the existing group in each next rectangle. Groups
are the unit for editing and part export. There is one drawing canvas and one
global palette. Use group membership, pen color and line style to organize it.

## Options menu

| Command | Operation |
| --- | --- |
| **RePlot** | Redraws the view. Use it after changing display toggles or if old highlights remain. |
| **Zoom** | Click opposite corners of a rectangle around the area to magnify. The view keeps its aspect ratio. Click twice at the same spot to zoom out by a factor of two. |
| **Slide** | Click a point to grab the page and click its destination to pan by that displacement. |
| **FullPlot** | Fits the entire drawing in the viewport. |
| **Axes** | Toggles axes and coordinate labels on top of the drawing. Select **RePlot** to show the change. |
| **Grid** | Toggles the visible grid. Select **RePlot** to show the change. |
| **X-Hair** | Toggles a crosshair in place of the pointer. |
| **GridSnap** | Snaps supported draw operations to grid points when the final click commits them. The enabled label is **GRIDSNAP**. Grid visibility has its own toggle. |
| **DataSnap** | Snaps supported draw operations to nearby geometry on the final click. Points have priority over segments. The enabled label is **DATASNAP**. |
| **nTics*2** | Increases the density of grid lines and axis ticks up to the program’s limit, and redraws. |
| **nTics/2** | Decreases the density down to the program’s limit, and redraws. |
| **ShowXY** | Displays the pointer’s X and Y in user coordinates and the X and Y differences from the latest left click. The readout uses the current pen color. |

The manual lists text, circles and arcs as exceptions to the draw-tool snaps.
Check the final position, since the preview can show the unsnapped location.
Use **ShowXY** and the deltas for coordinate inspection. The drawing format
has no units setting, and the tested interface has no numeric coordinate entry.

## Draw menu

| Command | Operation |
| --- | --- |
| **Line** | Click successive vertices. Click the final vertex twice to finish the connected stroke. |
| **Box** | Click two opposite corners for a closed rectangle. |
| **Circle** | Click the center, move the pointer to set the radius, then click to finish. |
| **Arc** | Click the center, then click to establish the radius and starting direction. Move to the ending direction and click a third time. Watch the preview for the sweep you want. |
| **Measure** | Shown disabled in this release. Use **ShowXY** for coordinate differences. |
| **Clone** | Select and confirm an object or group. The duplicate follows the mouse. Left-click to place it or right-click to cancel. |
| **TextSize** | Click opposite corners of a sample character box to set the width and height of subsequent letters. The rectangle sets a size and serves as a preview. |
| **Cursor** | Click where the next text should start, then type. The cursor indicates the lower left of the letter. |

Text appears as strokes drawn from `mCAD.txt`. Set **TextSize**, choose
**Cursor**, click the baseline start, and type. Each character is separate
geometry. To edit several characters as a unit, group them. Change the text
by erasing the old strokes and typing replacements. Tab, Return and Backspace
move the cursor. Backspace leaves drawn strokes behind. New letters are solid
even when a dashed line type is current. To change existing lettering use
**Edit → SetLType**. Some glyphs have unexpected connecting strokes because
each character is made from one continuous path.

To reuse a lettering size, save a box of the desired character size as a
part. Temporarily place that part, use its corners with TextSize and erase the
box after setting the size. The included `Part/textsize` demonstrates the idea.

## Edit menu

Every command starts with object selection. Click a stroke to highlight the
candidate and confirm on the next left click, using the right button to
cycle overlapping candidates. **Point** uses the location of the confirming
click to choose a vertex.

| Command | Operation |
| --- | --- |
| **Erase** | Confirm the highlight to remove the selected object or group. |
| **Size** | Confirm the group, then click a corner of its bounding rectangle and move to scale. Click to commit or right-click to cancel. A line can have a degenerate bounding rectangle. |
| **Move** | Confirm the group and move until its preview is positioned correctly. Left-click to place it. |
| **Rotate** | Confirm the group and move the pointer to rotate around the object’s center. Left-click to accept the angle. |
| **Rot +90** | Confirm the group to turn it a quarter turn counterclockwise. |
| **Rot -90** | Confirm the group to turn it a quarter turn clockwise. |
| **Point** | When the intended object is highlighted, click the vertex you want to move. The vertex and adjacent connected segments follow the mouse. Click to set the point. |
| **Color** | Confirm the object to apply the current pen color immediately. |
| **SetLType** | Confirm the object to apply the current line type immediately. |

## Colors and LineType menus

**Colors** offers 16 pens in four rows of four. The first swatch in the
second row is pen 4, the initial drawing color. The swatches set the active
pen for new geometry. **Modify Colors** shows the MicroSmiths palette with
swatches, R, G and B controls, and OK, Cancel and Reset. Editing a palette slot
changes the appearance of existing objects using that pen. **Save Colors**
writes `mCAD.rgb` in the working directory for the next launch. A drawing
stores pen numbers, so keep the palette nearby when appearance matters.

**LineType** shows samples of the available solid and broken patterns. Click a
pattern to use it for new geometry. The top sample is solid. SetLType applies
it to existing geometry. The third sample produced native line type 2 in the
dashed example `line-dashed.cad`. Compare it with `line.cad` for the same geometry with a solid style.

## Plotting and printing

Plot writes geometry for the full drawing. The manual describes sending the
combined `.plt` to an HP-compatible plotter by copying it to AmigaDOS `SER:`.
For single-pen plotting, send the files in hexadecimal suffix order and change
the pen between jobs. The bundled `Execute sendplt example` script copies the
files to `SER:`. The manual suggests pausing it by typing into the CLI while the
plotter works, then deleting that keystroke after changing pens. The physical
serial transfer was outside the emulator tests.

PrtScrn uses the current viewed area. The file capture showed the line in the
visible view and the rotation requested in the printer definition. It omitted
the visible grid. Copy an appropriate definition from `PRTDEF/` to
`mCAD.prtdef` in the working directory. To capture bytes, set the second line
to a writable path such as `Results:example.prn` before invoking PrtScrn. The
bundled `mCAD.prtdef` defaults to `PAR:` and rotates an Epson-style print.
The seven lines are described in `mCAD.doc`.

| Line | Content |
| --- | --- |
| 1 | Version `1.2.5`, optionally preceded by `R ` for rotation. |
| 2 | Destination device, usually `PAR:` or `SER:`, or a file path. |
| 3 | Dot columns, dot rows and addressable pins. The manual gives a 2,000-column limit and up to eight pins. |
| 4 | Initialization bytes such as reset, unidirectional printing and line spacing. |
| 5 | Prefix for each band of graphics. Its column count must agree with line 3. |
| 6 | Suffix for each band, commonly carriage return and linefeed. |
| 7 | Finish bytes such as form feed and reset. |

Lines 4 through 7 use a decimal byte count followed by that many hex bytes,
such as `2 0x0D 0x0A`. A zero count sends no bytes for that step. Verify the
addressable pin count and feed spacing against the printer’s graphics mode.

## Limits and recovery

- Save incremental versions. The manual warns that memory allocation is
  unchecked. An Open or Save As requester that fails to appear can indicate
  low memory. The manual suggests using Project Save to the current name.
- There were two crashes during exploration. Cancelling the malformed Part
  path produced `80000006`. Another session reported `01000005` after a sequence
  of drawing, text and menu operations. The precise trigger for that second
  failure is unknown. A fresh launch recovered all files that had been saved.
- A drawing that holds only one vertical line crashes mCAD when you open it. Add
  something else before you save.
- An empty drawing saves as an empty file, and mCAD doesn't start if you give it that
  file to open.
- An object can have 255 points. If a file has a longer one, mCAD cuts it up when it
  opens the file. That leaves a gap, and the first part turns black and solid.
- Big drawings take a while on an A1200. One with 1,800 objects took about 25 seconds to
  open, and one with 10,000 took more than a minute.
- Project Open and Part Open were checked with 1.2.5. Exact compatibility
  with other executable releases is unverified. The two bundled sample
  drawings use the same grammar as fresh 1.2.5 saves.
- A drawing saves strokes, pen indices, line styles and group links. It has no
  separate records for text, circle centers, dimensions, view or palette.
  mCAD re-fits geometry at load.

The emulator tests covered startup and usage help, drawing lines, boxes,
circles, arcs and lettering, style changes, group and part persistence, native
reopen, both plot export commands, and printer output to a file. The menus and
palette dialog were inspected. The remaining detailed edit operations, printer
setup and hardware-transfer instructions follow Tim Mooney’s `mCAD.doc` and
the supplied supporting files.
