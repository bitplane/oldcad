# Using ATcad Max 3.35 (Amiga, 2026)

[![A wheel with six spokes for a garden cart](pictures/atcad-max.png)](https://youtu.be/S_Zr5NF5T4s)

ATcad Max is a German 2D drafting and plotter preparation program for 68k Amigas. Andreas
Thiele wrote the program and its AmigaGuide for A.T.S. Burgwall. The 2026 Max edition saves
native drawings and symbols, which can be named with `.atc` and `.ats` respectively. The full freeware archive contains the program,
converters, fonts, symbols, templates, examples, German help and BASIC source. It saves
drawings without a key. [Download ATcad Max](https://aminet.net/gfx/edit/ATcadMax.lha)

This guide uses the running 3.35 editor, its `Anleitung` and the menu and BASIC files in the
archive. **Tried** indicates an operation exercised in the emulator. Menu entries without
that marking describe the bundled help or code.

There's a [film of drawing a wheel for a garden cart](https://youtu.be/S_Zr5NF5T4s) in it.

## Install and start

1. Extract the whole archive onto an Amiga volume, preserving its directory structure and
   Workbench icons. Use Topaz 8 or a similar system font. Leave the supplied 17,100-byte
   `arp.library` beside the programs. The author reports startup trouble with different
   versions of ARP installed system-wide.
2. For an RTG setup, use a UAEGFX/Picasso96 monitor with 8-bit display modes. The editor ships
   configured for 1280 × 720. The separate `Printer` program ships configured for 1024 × 768.
   Both ran under FS-UAE with Kickstart and Workbench 3.1. See [FS-UAE video setup](#fs-uae-video-setup) for RTG and PAL configurations.
3. Double-click `IconAssign` to set `ATcad:` and create file aliases for the German glyphs
   in both font folders. Run it again after reboot to restore the assign. For ordinary
   drawing from Shell, enter the program's drawer and run `Execute CAD-Start`. The
   Workbench `CAD-Start` icon opens the same script.
4. Dismiss the version box with **OK**. Keep `Vorlage` blank for a new, empty drawing.
   The six project presets under `Vorlagen` select DIN A0 through A4, including landscape
   A4. `Vorlage aus` resets the startup template. The presets write the name of a native
   drawing into `Vorlage`. Save the working drawing under your own name.

A direct Shell invocation of `ATcad-DE` opens the editor. It accepts a drawing filename as
its argument. Workbench project icons can also start it using `ATcad:`. Use `CAD-Start`
for automatic handoff to the output tools. If a crash leaves it refusing to start, check that
the program has closed, then delete the stale `RAM:atc.tmp` flag or reboot. The script itself
clears the flag when it finishes normally.

### FS-UAE video setup

The tested configuration was FS-UAE 3.2.35 with an A1200 and 68020, 8 MiB Fast RAM, 32 MiB Zorro III RAM, 16 MiB UAEGFX graphics memory and JIT enabled. The author recommends 16 MB system memory and a fast CPU. Set `amiga_model = A1200`, `cpu = 68020`, `fast_memory = 8192`, `zorro_iii_memory = 32768`, `graphics_card = uaegfx`, `graphics_memory = 16`, `jit_compiler = 1` and `uae_cpu_speed = max`. In RTG, `mouse_integration = 1` gave reliable pointing. [FS-UAE graphics card setting](https://fs-uae.net/docs/3/options/graphics_card/)

For RTG, install the UAEGFX components from Picasso96 in your Workbench, including `LIBS:Picasso96/rtg.library`, `LIBS:Picasso96/uaegfx.card` and `LIBS:Picasso96API.library`. Copy the Picasso96 monitor and its icon to `DEVS:Monitors/uaegfx` and `DEVS:Monitors/uaegfx.info`. Set the icon tool type `BOARDTYPE=uaegfx`. If Workbench does not start it, run `DEVS:Monitors/uaegfx` before `IPrefs` in the guest startup sequence. [Picasso96 2.0](https://aminet.net/driver/video/Picasso96.lha)

For PAL without Picasso96, copy `Config/Configs/PAL` over `aconfig/screen.ini` in your program copy. The editor started on Kickstart 3.1 in this mode. The first viewport clipped the bottom and right edges and used relative mouse input. FS-UAE's auto zoom offers PAL cropping controls. [FS-UAE zoom modes](https://fs-uae.net/docs/3/options/zoom/)

## Give points and choose tools

Hold the **right mouse button** at the top edge to show the Amiga menu bar. Drag to a command
and release. Toolbar buttons use the left button. The status line says **Menü/Tool auswählen**
when ready for a tool and **1.Punkt**, **2.Punkt** or **3.Punkt** when waiting for points. A
completed line, rectangle or circle leaves the same tool ready for another. Move into a
toolbar before clicking the next tool. In the emulator, a click made during the move out of
the canvas sometimes only brought the pointer back to the toolbar.

| Input | How |
| --- | --- |
| Give a point with the mouse | Click in the drawing. The start setting snaps to a 5 mm grid. |
| Type an absolute point | Select a tool that asks for points. **Tried.** Move to the coordinate readout at bottom right and click until a `>` appears. Enter X and press Return, then enter Y and press Return. X increases to the right and Y increases down. |
| Type an incremental point | **Tried.** Prefix either value with lowercase `i`. The offset is from the reference point marked by the small cross. Most drawing points move that reference. |
| Choose a reference point | **Optionen > Bezugspunkt** or the target button on the left, then click or type the point. The `iX` and `iY` display gives distances from it. |
| Snap to an existing object | **Objektfang**, the magnet, or **F**. It targets line endpoints, rectangle corners and circle centres. **X** marks the visible snap points. Window zoom disengages object snap when selecting the box. |
| Specify grid | **Raster einstellen** accepts 0.1 through 50 in 3.35. The bundled help gives a lower minimum of 0.05. **Raster anzeigen** turns the grid on and **Raster aus** releases grid snap. Dots are skipped when they would be too dense. |

Confirmation boxes use **OK** and **Nein**. For entry boxes, first click the input strip,
then type and press Return. Escape cancels many entry boxes and interrupts long redraw,
grid plotting and loading operations. A partial load can leave only part of a drawing in
memory. The author advises disabling Workbench commodity mappings that close windows with
Escape if this key misbehaves.

## Dateien · Files

| Command | What it does |
| --- | --- |
| Zeichnung laden | **Tried.** Open a native `atc` drawing and restore its saved view. This replaces the contents of the editor. |
| Zeichnung speichern | **Tried.** Save the current drawing and view. A filename extension is optional. Use a new name for a copy. Saving and reopening reclaims slots used by deleted elements. |
| Datei löschen | Delete the chosen file and its matching `.info` after confirmation. |
| Symbol einfügen | **Tried.** Give the insertion point, then open an `ats` symbol. Its geometry joins the current drawing at the selected point. |
| Symbol ausschneiden | **Tried.** Give opposite corners around the geometry, then an insertion origin and a filename. This saves a reusable symbol and leaves the original geometry in the drawing. Put the box a little outside the shapes. |
| Plotfile laden | Open the supported semicolon-delimited HPGL subset as linework. For the Plotter export tested here, use the separate HPGL_In converter. |
| Drucken | Confirm to send a hardcopy of the current editor screen to the configured Amiga printer. |
| Ende… | Confirm to close the editor. Save your work first. |

The ARP requester has **Drawer** and **File** fields. Pick a subdirectory from the list,
use **Parent** or **Drives**, or put a full Amiga drawer path such as `Work:drawings/` in
**Drawer**, then use the basename in **File**. If the drawer is already populated, typing
another full path into **File** can append the device and directory a second time. Right
Amiga+X clears the active requester field. On a US PC keymap the right Windows/Super key
normally acts as Right Amiga.

The first line of a native drawing is `atc`. Open drawings
through **Zeichnung laden**. Insert `ats` files through **Symbol einfügen**. A Workbench
`.info` alongside a drawing is its project icon. The editor can load its drawings directly
when that sidecar is absent. Max 3.35 also opened the extensionless Turbo 3.1 project
`Vorverst` from the 2025 disk. [Download ATcad Turbo](https://se.aminet.net/gfx/edit/ATcad-Turbo.zip).
For example, open `plate-hole.atc` as a drawing or insert `plate-hole.ats` as a symbol.

## Optionen · Options and layers

| Command | What it does |
| --- | --- |
| Raster einstellen / Raster anzeigen / Raster aus | Set the spacing, show and enable grid, or turn it off. |
| Aktuelle Ebene | **Tried using the top buttons.** Select the layer for new objects. |
| Sichtbare Ebenen | Toggle the on/off entries in the visibility column, then OK. The stack-of-sheets button opens this dialog. |
| Fadenkreuz | Toggle the crosshair spanning the canvas. |
| Bezugspunkt | Place the incremental coordinate reference. |
| Objektfang | Toggle snap to eligible points. |

The ten layers are numbered 0–9. They carry fixed styles and palette colours. Layers 1, 5
and 9 are patterned, and the others are solid. In the stock theme, 0/1 are pale, 2 is gray,
3 is dark, 4/5 are blue, 6 magenta, 7 red and 8/9 yellow. The active layer, the colour and
line sample, and the visible layer list are in the status strips. Group operations work
with visible layers. Save setting changes with **Service > Einst.speichern** if you want
the same defaults at the next startup.

## Zeichnen · Draw

| Command | Points and result |
| --- | --- |
| Linie | **Tried.** Start and end. The next pair starts a separate line. |
| Polylinien | **Tried.** Start, then successive endpoints. Switch tools to end the chain. Click the original start again if a closed shape is wanted. Each segment becomes a line record. |
| Rechteck | **Tried.** Opposite corners of an axis-aligned rectangle. |
| Kreis | **Tried.** Centre and any point at the desired radius. |
| Text | **Tried.** Give the position, click the text strip in the dialog, type up to 36 characters and press Return. `Textformat` sets width, height and font. Letters become geometry immediately. The bundled fonts cover digits, letters and a limited punctuation set. |
| Bemaßung H / Bemaßung V | **Tried.** Click two measured points and then a point on the horizontal or vertical dimension line. The third point also positions the number along the line. Dimensions become individual strokes. |

There is no dedicated arc, spline, hatch or 3D drafting tool in this release. **Editieren >
Zerlegen** can turn a circle into a polygonal approximation. The program holds about
32,000 primitive records. An outline with many font strokes or imported plotter segments
can reach that count.

## Editieren · Edit

Except for **Zerlegen**, start by giving two corners of a selection box. Leave a margin
around selected endpoints. A circle is selected by its centre. Turning off a layer takes
those objects out of the box operations.

| Command | What it does after the box |
| --- | --- |
| Verschieben | Give a destination for the upper-left corner of the selection. |
| Kopieren | **Tried.** Give a destination for a duplicate, measured from that same corner. |
| Spiegeln XY | Give a point outside the box. Its Y sets the mirror line when above or below, and its X sets the line when to the side. A diagonal point outside both ranges can flip both axes. |
| Skalieren | Click the entry field and type one factor for both axes or type the X and Y factors with a semicolon between them. The anchor is the upper-left selection corner. |
| Drehen | **Tried.** Type an angle in degrees. The upper-left selection corner is the pivot. An intact rectangle remains axis-aligned after rotating its two stored corners. Its dimensions can change. |
| Ebene ändern | **Tried.** Click the status column for the new layer in the layer box, then OK. |
| Strecken | Give a destination for the upper-left selection corner. Endpoints inside the box move, so a line crossing the box can change length. |
| Zerlegen | **Tried on a rectangle.** Target a centre, endpoint or corner. The tool adds two halves for a line, four sides for a rectangle, or segments for a circle after asking for an angular step. It leaves the original object in place. The latest matching object is considered first. |

For a rotated rectangular outline, put the four new sides on a different active layer
with **Zerlegen**, hide the original rectangle’s layer and then rotate the sides. The
added primitives use the active layer when you explode the object.

## Ansicht · View

| Command | What it does |
| --- | --- |
| Normal | Restore the standard A3-style view and zoom of 2. |
| Fenster Zoom | Give a window by two corners. The window also defines the grid bounds. |
| Zoom Merken / Zoom Zeigen | Record or recall a view in slots 0–9 for the current session. Slot 0 is set when opening a drawing. **M** and **Z** open the corresponding slot choosers from point-entry mode. |
| Verschieben | Pan by giving the start and end of the pan vector. Arrow keys also pan. |
| Neuzeichnen | Press **R** or use this command to remove stale pixels and redraw. |
| Auto Zoom | Fit the visible drawing to the canvas. Use this after opening converter output that shows only part of the geometry. |

**H** zooms out and **D** zooms in. The `config.ini` zoom cap controls coordinate overflow
at high zoom. The author recommends keeping the supplied limit.

## Löschen · Delete

| Command | What it does |
| --- | --- |
| Alles löschen | **Tried.** Clear the drawing in memory after confirmation. |
| Bereich | Delete elements in the selection box. |
| Element Typ | Select line, circle or rectangle to delete that primitive type on visible layers. Text and dimensions contain linework, so deleting lines can remove their strokes too. |
| Ebenen | Delete all geometry on the chosen layer. |
| Undo | **Tried after Copy.** Remove the last addition when enabled. The help limits this to commands that add elements. |

## Service · Settings and helper programs

| Command | What it does |
| --- | --- |
| Einst.speichern | Confirm to write editor defaults to `aconfig/config.ini`. |
| Textformat | Set width, height and one of the two ATfonts for new lettering. |
| Bemaßungsformat | Set lettering width, height and font and the dimension-end style. The source defines 1 as slashes, 2 as open arrows and 3 as closed arrows. |
| Druckprogramm | Close the editor and open `Printer` via `CAD-Start`. |
| Plottprogramm | Close the editor and open `Plotter` via `CAD-Start`. |
| DXF Import | Close the editor and run `DXF_in` via `CAD-Start`. |
| DXF Export | Close the editor and run `DXF_Out` via `CAD-Start`. |
| Version | Show the About box. Set the final number in `aconfig/config.ini` to 0 to suppress it at startup. |

Save first. The handoff uses the current filename on disk. Restart `CAD-Start` to return
to drawing after using a helper. Each helper also runs from Shell when the working
directory is the ATcad program drawer. In the console-style converters, type full Amiga
paths and press Return. Use a blank Return at each of the two prompts to quit, or
Ctrl+C if an external program stops responding.

## Toolbar reference

- **Top, left to right** — Open, Save, Delete file, Insert symbol, Save symbol.
  Then Normal, Auto Zoom, Pan, Window Zoom, Redraw. Next are layer buttons 0–9, then
  Visible layers, Text format, Dimension format, Print screen and Version.
- **Left, top to bottom** — Line, Polyline, Rectangle, Circle, Text, Horizontal dimension,
  Vertical dimension and Explode. Below the divider are Reference point and Crosshair.
  The bottom group is HPGL input, DXF input, DXF output, Printer and Plotter.
- **Right, top to bottom** — Move, Copy, Mirror, Scale, Rotate, Change layer, Stretch.
  Then Clear all, Delete by type, Delete by box, Delete by layer. The bottom three are
  Grid on, Grid off and Object snap.

## Plotting, printing and exchange files

- **Plotter**, tried with the `plate-hole.atc` example, opens a native drawing from **Projekt > Zeichnung Laden** or receives the
  saved drawing through the editor's PLT PRG button. In **Projekt > Plotfile Ausgabe**,
  confirm and give the output filename. **Ende…** closes it. The file uses pairs of
  pen up/down and absolute position commands and approximates circles as short chords.
  The scale is 40 plotter units per mm. Real pen, speed and page compatibility depends
  on the plotter.
- **Plotfile laden** in the editor accepts simple semicolon-separated `PU`, `PD`, `PA` and
  `SP`. It converts loaded paths to individual lines. The separate `HPGL_In` console
  program expects the older line-oriented plotter text, typically `PU;PAx,y;` or
  `PD;PAx,y;` on each line. The built-in loader showed an empty drawing with the supplied Plotter output. Running the standalone HPGL_In on those same bytes produced the plate with the circle made of straight segments. Its two prompts are source plot file and destination
  native drawing. Open the resulting drawing in the editor.
- **DXF_Out**, tried with the `plate-hole.atc` example, asks for a saved native drawing and a destination DXF. Launching it through
  the editor fills the first path automatically. Its ASCII DXF uses lines and circles,
  with four lines for each native rectangle. The exporter flips Y into the usual CAD
  orientation and writes layer names such as `Ebene4`. Lettering exports as linework.
- **DXF_in** asks for an old ASCII DXF and the destination native filename. Its code
  expects the old group ordering used by its supported exporters. It understands lines
  and circles and has conversion paths for arcs, text, solids and classic polyline
  vertices. Modern DXF features fall outside its supported subset. Expect conversions to flatten
  entities and change their styling. In a DXF round-trip test it kept the circle, but only some entities kept their layer; others went to layer 0. Use **Auto Zoom** after loading the native result.
- **TXT_in**, tried with two lines of lettering, is a standalone Workbench tool. Input is plain text with simple ASCII letters
  and digits. It creates a native drawing of strokes using ATfont1. Its source changes
  the layer for lines starting with `-`, `*`, `#` or `/`.
- **Printer** opens or receives a native drawing. **Projekt** offers **Zeichnung Laden**,
  **Auto Zoom**, **Drawing Zoom**, **Drucken** and **Ende…**. Auto Zoom fits the artwork,
  and Drawing Zoom restores the drawing's stored view. Drucken sends the preview to the
  Amiga printer driver. The author recommends a 4:3 printer screen and describes IFF
  output through a file-capable printer driver set to horizontal aspect with limits ignored.
  The RTG print attempt returned a blank page. The PAL screen and IFF_Printer generated
  a colour IFF page. To reproduce it, copy `Drucker/Configs/PAL` to `bconfig/screen.ini`. Install `IFF_Printer` in `DEVS:Printers` and assign `Pages:` to a writable drawer. Select **IFF_Printer** in Workbench **Printer** and set **Horizontal**, **Ignore** for Limits, **Color** and density **6** (240 × 240 dpi) in **PrinterGfx**. Open the drawing in **Printer** and choose **Projekt > Drucken**. The driver writes a numbered file such as `Page.00001`. A density-1 monochrome test had broken edges and omitted the blue circle. [VirtPrinters2](https://aminet.net/text/print/VirtPrinters2.lha)

## Configuration and troubleshooting

The `Config` drawer contains PAL overscan and UAEGFX 768, 720p and 1080p presets for the
editor. Theme presets copy palettes into `aconfig`. The matching `Drucker` drawer
configures the separate printer program in `bconfig`. `GFX-Edit` opens the current
screen definition in the Amiga text editor. In `screen.ini`, the first three lines are
width, height and a hexadecimal Amiga display mode ID. Use a mode actually exposed by
your monitor or emulator. For a large template that opens partly off screen, use Auto
Zoom and save a private copy with the new view.

The `aconfig/config.ini` values include zoom cap, icon generation, visible and active
layers, view scale and offsets, crosshair, grid bounds, text and dimension defaults,
and the version-box toggle. Change settings in the program where available. The literal
`"icons"` in the second field enables project icon generation. The disk's German menu
definitions are in `menu-de.ini`. There are separate palette files for the editor and its
helpers, while the Max editor itself is German.

The bundled help notes that the BASIC program can monopolize the CPU while it waits for
input. Open a file requester before switching to Workbench if the editor makes Workbench
unresponsive. `Anleitung` is the on-disk German AmigaGuide. Open its Workbench icon or run
MultiView on the file. The `Basic` drawer includes implementation details for the editor
and converters. FS-UAE may also create `.uaem` filesystem metadata. The drawing itself is independent of those sidecars and the optional Workbench `.info` icon.
