# Test drawings

These were all drawn for these tests, in X-CAD 2000 on an emulated Amiga. `xcad/commands`
has the commands that drew them.

- `dynacadd-amiga`: a cradle for a cream can and eight smaller drawings from DynaCADD 2.04 for the Amiga. The part
  (`.PRT`) holds the 3D shapes and each sheet (`.DWG`, nothing to do with AutoCAD's) the flat ones. With
  DEF, DXF, mesh, plotter and printer files.
- `dynamiccad`: a faceplate for a letter box and 17 smaller drawings from DynamicCAD for the Amiga. The `.drw` has the
  shapes and the `.dbm` beside it the settings, both as text. `.pic` is the screen as an IFF picture, and
  `.net` the list of connections from the two circuits.
- `xcad/*.xdr`: the drawings, as X-CAD saved them.
- `xcad/plain`: some of them again, saved with `nographics`, so without strokes.
- `xcad/printed`: what X-CAD prints for each one on an Epson printer, at 72 dots to the
  inch, with a pixel for each dot. It sometimes leaves out a blank row between things.
- `xcad/screen`: what X-CAD shows for each one, from its own `plot iff`, cut down to the
  sheet. Its pixels are about twice as tall as they are wide.
- `xcad/other`: X-CAD's other kinds of file.

`windpump.xdr` is a whole drawing instead of a list of features: a wind pump from the front
and the side on an A3 sheet, in three layers, with circles, joined-up lines, hatching,
dimensions and text. Most of its positions were clicked, with `gridon `.
`commands/windpump.txt` has the same positions as numbers, and X-CAD draws the same shapes
from it, though the edges of the hatched areas run the other way. `wheel.xdr`
is its wheel, saved on the way.

In `xcad/other`:

- `windpump.dxf`: `windpump.xdr`, from `output dxf`. X-CAD reads it back onto an A3 sheet,
  but all in black. The flat part has no other formats, only pictures and plots.
- `windpump.x3d`: a wire model of the same wind pump, from the 3D part's `save drawing`.
  The wheel in it is `wheel.xdr`, from `add xcad`. The 3D part has no other formats that
  hold wire models.
- `windpump-3d.txt`: commands that make the same model, for `execute file`. The footing is
  drawn first here, so that `all` picks it. It was picked with a click when the model was
  made.
- `windpump-3d.png`: the model in the 3D part, from `save iff`, cut down to its window. The
  view is `rotate display x -15 y 30`, `set perspective on` and `zoom scale absolute 1.35`.

All of these were saved by X-CAD 2000 release 3.1, and opened in it again.

To run the commands again, put a space at the end of each line that ends in a number or
`all`. X-CAD needs it to finish the word.

Other drawings are made by the tests themselves, with `tests/xcad/build.py`. X-CAD 2000
was used to check how it treats files like them.

## Other programs

Each folder has its own README, with what is in every file:

- `northcad-3d`: a sailing boat and 13 smaller wire models, from NorthCAD-3D 4.2 for DOS.
  `written` has two that oldcad made and the program saved.
- `felixcad-31b`: drawings (`.FLX` 3.0 and 2.1) with DXF and DWG exports from FelixCAD 3.1b
- `felixcad`: a trough cover in two halves and 15 smaller drawings from FelixCAD 5 LT for Windows: lines, arcs, polylines,
  hatches, layers, parts, 3D shapes, dimensions and a sheet with views. It can't save anything but its own
  `.flx`.
- `quilt-pro`: drawn in Quilt-Pro 1.0. Every patch shape and pen, a block, border and sash, a palette, a fabric, quilt
  layouts, and PostScript printouts
- `cadterns`: drawn in the AutoSketch 2 demo that comes with CADTERNS 4.0G, as macros, PostScript and HPGL. CADTERNS
  itself saves nothing in the Limited Version
- `wild-things`: made in Wild Things! 1.0. Pattern pieces for every style and pocket as .LAS, style sheets as DXF, pairs
  that differ in one size, and embroidery layouts
- `garment-designer`: saved body measurement sets (Custom Sizes) from the Garment Designer 2.1.2 demo, which can't save
  drawings, with screenshots
- `patternmaster-boutique`: design sheets (`.dxf`) and two PostScript print-outs from the PatternMaster Boutique 2.2 demo,
  which can't save pattern pieces
- `personal-patterns`: drawings (`.ptn`), measurements (`.mes`, `.wfs`, `.chl`), settings and PostScript print-outs from
  the Personal Patterns demos
- `my-pattern-designer`: measurement sets (`.mea`) and PostScript print-outs from the My Pattern Designer 1.05 demo, which
  can't save patterns
- `tmtp`: pattern designs, measurements and SVG output from Tau Meta Tau Physica
- `richpeace-garment-cad`: sewing patterns (`.dgs`), markers (`.mkr`) and exports from Richpeace Garment CAD 8.0
- `knitwear-designer-bbc`: sweater patterns (`.pattern`) and a printout from Knitwear Designer
- `patternmaker`: a seed pocket for an apron and seven smaller sewing patterns from PatternMaker 7.5 for Windows: a pocket
  with and without a seam allowance, cuffs with notches, rules for other sizes and marker data, and a
  placket with symbols and a dimension, with the macros that drew them.
- `gammacad`: a steam engine and 20 smaller drawings, from GammaCAD PRO 3.00 for Windows. With
  DXF copies, and two symbols.
- `gfa-draft`: the front of a nest box and 9 smaller drawings from GFA-DRAFT plus 3.13 for the Atari ST, with symbols,
  a macro, plots and screen pictures.
- `cadintosh-classic`: a scorekeeper for a horseshoe game and 11 smaller drawings from CADintosh 6.1.1 for the Classic Mac
  OS: lines, arcs, areas, texts, title fields, a symbol with its library, reports, and DXF, IGES,
  PICT and HPGL copies. The files with their Mac parts are in `appledouble`.
- `claris-cad`: a mesh screen for drying seeds and 13 smaller drawings from Claris CAD 2.0v3 for the Macintosh: lines,
  arcs, texts, hatches, dimensions, layers, walls and symbols. Some also as MacDraw II, PICT and a table of
  objects. `.bin` is MacBinary, which keeps both halves of a Mac file.
- `easy-draw-atari`: a label for an egg carton and nine smaller GEM drawings from Supercharged Easy-Draw 2.26 for the
  Atari ST, with a pattern, an IMG picture that it made and printer settings.
- `beckercad-st`: drawings, symbols, vector fonts, a macro and picture, plotter and GEM metafile output from BeckerCAD ST
- `campus-cad-12es`: drawings (`.CAD`), a symbol library and HP-GL plots from Campus CAD 1.2a
- `campus-draft-atari`: drawings, a symbol library, plot files and plotter output from Campus Draft and its French edition
  ZZ-Draft 1.0
- `drafix-atari`: drawings, symbols and text exports from Drafix 1.00 for the Atari ST
- `minidraft-atari`: drawings (`.DBD`) and blocks (`.BLK`) from MiniDraft 1.10
- `free-dee-atari`: wire-frame models (`.ASC` and `.DEE`) and a command list from Free_Dee
- `multicad-atari`: drawings (`.MDF`) with their settings files from MultiCAD 1.30
- `t-cad-y-atari`: pictures (`.TEX`), shapes and material lists from T-CAD-Y
- `first-cadd-atari`: drawings (`.DWG`), components and ASCII exports from First CADD 1.0
- `arcade-atari`: layers (`.BID`), drawings (`.ZNG`) and a symbol file (`.SMD`) from ARCADE 1.2. `written` has files
  from oldcad that it opened
- `master-cad`: drawings (`.OBJ`), a print file and an HP-GL plot from Master CAD 1.00
- `cpc-3d-dreh`: figures as BASIC `DATA` lines for 3D-Dreh
- `cpc-3d-mini-painter`: solids (`.3D`) and a screen picture from 3D Mini-Painter
- `cpc-model-universe`: wire-frame models and a plot listing from Model Universe
- `cpc-cad-3d`: wire-frame bodies (pairs of `.BIN`), a screen and a printout from CAD 3D
- `cpc-volumes`: screen pictures from Volumes
- `hi-eddi-plus`: pictures, sprites and fonts (`.PRG`) from Hi-Eddi Plus
- `cad-gem-c64`: 3D wire-frame drawings and a disk from CAD GEM
- `cpc-cobra-3d-studio`: 3D objects (`.OBJ`), an animation and a printout from Cobra Soft's 3D Studio
- `flexidraw-c64`: pictures, a colour file and a disk from Flexidraw 5.5
- `cad-system-c64`: pictures in four formats, figures and disks from The CAD System 3.0D
- `cpc-vectoria-3d`: wire-frame objects (`.DT1` and `.DT2` pairs) from Vectoria 3D 1.2
- `cpc-amx-3d-zicon`: wire-frame objects (`.3D`) and a screen from AMX 3D Zicon 1.1
- `geopaint-c64`: pictures (`.cvt`) from geoPaint 2.0
- `3d-graphics-drawing-board-c64`: 3D wire-frame bodies, a disk and plotter output from 3D Graphics Drawing Board
- `cad-64-orpheus`: 3D figures (`.FIG`), screens and disks from CAD 64 by Orpheus
- `cad-m-c64`: 3D wire-frame drawings and a disk from CAD-M
- `cpc-dr-draw`: drawings (`.PIX`) and a printout from DR Draw 1.0.1
- `cpc-cao-loriciels`: wireframe drawings (`.BIN`) from C.A.O. by Loriciels
- `giga-cad`: 3D objects (`ob.*`), pictures and a film disk from Giga-CAD 1.0
- `giga-cad-plus`: 3D objects (`ob.*`) and a picture from GIGA-CAD Plus
- `input-cad-c64`: drawings (`.g`) and line patterns (`.l`) from INPUT-CAD V4
- `cad-system-plus4`: 3D wire models (SEQ files) from CAD System C+4
- `cad-master-ti99`: drawings (`SCREENS`) and disk images from Cad Master 1.9
- `design-your-own-home-interiors`: room plans from Design Your Own Home: Interiors
- `design-your-own-home-landscape`: garden plans from Design Your Own Home: Landscape
- `design-your-own-home-architecture`: floor plans from Design Your Own Home: Architecture for the Apple IIGS: a hired
  man's room, a shed and small drawings of one thing each. ProDOS type $C5, aux
  $C000.
- `cadpak-64`: 18 screen pictures, an object sheet and a fill pattern set (`p.`, `o.`, `z.`) from CADPAK-64
- `home-designer-c128`: 13 drawings (`.seq`) and a text library part from Home Designer 2.4
- `hi-res-architectural-design`: 12 screen pictures (`.bin`), one of them a house floor plan, from Hi Res Architectural
  Design
- `animasia-3d`: 8 worlds, an animation and an exported picture from Animasia 3-D
- `zx-vu-3d`: models on tape images (`.TZX`) from VU-3D
- `geocad-atari`: map settings (`.MAP`) and an `.IMG` picture from GeoCAD 1.0
- `zx-spectrum-cad`: wire-frame drawings on tape images (`.TZX`) from Spectrum C.A.D.
- `zpcad-atari`: drawings (`.ZNG`), text exports and plots from ZPCAD 1.00. `written` has files from oldcad that the
  program opened and saved
- `cyber-sculpt-atari`: 3D models (`.3D2`), outlines, a path and cross-sections from Cyber Sculpt 1.0
- `arkey-atari`: line exports (`.LIN` and `.PLN`), a picture and a part list from the ARKEY CAD 1.30 demo
- `dynacadd-atari`: parts and drawing sheets from DynaCADD 2.04 for the Atari ST
- `escad-atari`: drawings (`.MOD`), batch files, DXF and machining paths from ESCAD A.63
- `gfa-draft-plus-15e`: drawings (`.000` with `.INF`) and plots from GFA-DRAFT plus 1.5E
- `technobox-drafter-atari`: drawings (`.TDR`) and a symbol library from Technobox Drafter light 2.0
- `tbxcad-atari`: drawings (`.TBX`) made by tbxCAD's own DXF converter, with the DXF files they came from
- `gfa-draft-20-fr`: drawings from the French GFA-Draft 2.0
- `3d-zeichnen-atari`: 3D line drawings (`.crd`) and viewing positions from 3D-Zeichnen
- `athena-ii`: drawings (`.AII`), a part and a printout from Athena II
- `cadja-atari`: hand-written `.ASC` drawings, each loaded in CADja
- `cad-professional-atari`: drawings (`.CAD`) from CAD project 1.3, and some that oldcad wrote and the program saved again
- `perspektive-pd-atari`: 3D models (`.PER`, `.CAD`, `.AOB`) for Perspektive
- `macdraft-1`: 33 drawings from MacDraft 1.2b for the Macintosh, among them a parade wagon to scale: lines, arcs,
  polygons, text, dimensions, fills, scales. `.bin` is MacBinary; one PICT export each of a box and the
  wagon.
- `versacad-mac`: drawings (`.vcad`), a symbol library and 3D models (`.3D`) from VersaCAD 2.1 for the Macintosh
- `minicad-mac-1`: 23 drawings (`.mcd` data forks and MacBinary) with the program's pictures, and PICT and text exports of
  one
- `architecte-atari`: 16 plans (`.des` and `.elm`) and two component libraries with the program's pictures, and two HP-GL
  plots
- `jil2d`: a wrench for a feed grinder and 35 smaller drawings from JIL2D 1b for the Atari ST, each also as a figure, with
  a font, bitmaps and screen pictures.
- `st-cad`: an oil lantern, 24 smaller drawings, a template and a symbol library, from ST-CAD 1.63
  for the Atari ST.
- `st-cad-kidron`: 9 small drawings from ST CAD 1.2 by Yaron Kidron for the Atari ST, a different
  program from ST-CAD. Plain text, one value per line. The program draws circles in the wrong size
  after loading, so there's a picture of each drawing as drawn and as reopened.
  `fine` has 44 more with one thing each, and `written` has files from oldcad that the program opened.
- `cadstd-lite`: a bicycle, its wheel and smaller drawings, from CadStd Lite 3.6.4 and 3.7.9 for
  Windows. With DXF copies, and a DAE.
- `xtrkcad`: 35 track plans for model railways from XTrkCad 1.1.2 for Windows 3.1, with their exports, printed
  bitmaps and screen pictures.
- `quikgrid`: a clay pit with two hollows and smaller surfaces from QuikGrid 3.1 and 5.4 for Windows: measured points,
  grids with and without holes, outlines, contours, and every grid, DXF and VRML file it writes.
- `winrail`: a railway bridge over a farm lane and about 15 smaller layouts from the demo of WinRail 5.0 for Windows:
  joined and raised track, an easement, insulated joints, ground with heights, a shed with its parts library,
  prices and stock, and one layout in seven picture and drawing formats. `solids` has every shape that a part can have,
  and `written` has files from oldcad that the program opened.
- `metalman`: the reports and screen pictures of a chute for a seed cleaner and a small bent and punched part, from the
  MetalMan 2.0 evaluation for Windows, which can't save.
- `visual-cadd`: the dial of a grain mill in six formats and 10 smaller drawings from Corel Visual CADD 2.04 for
  Windows, with a symbol and screen pictures.
- `easycab`: 28 kitchen cabinets, 13 wall projects and 5 panel settings from EasyCab Pro 5.0 for Windows, with cutting
  lists and screen pictures. The film's are Packer and Packing.
- `thinking2d`: a pierced tin panel for a pie safe and 28 smaller drawings from Thinking2D 3.0 for Windows, which saves a
  drawing as its steps, with a screen picture of each.
- `deltacad`: a boat shuttle for a hand loom and 36 plain drawings from DeltaCad 2.4 for Windows, each also as DXF, with
  three symbol files: lines, arcs, turned ellipses, splines, fills, nested groups, layers and all eight kinds
  of dimension. A picture shows each one opened again.
- `justcad`: a winder for a mason's line and 27 smaller drawings from JustCad 4.00 for Windows, with reusable parts
  (`.jca`), hatch tiles (`.jch`), multiple lines (`.jcm`) and some DXF. A picture shows each one opened again.
- `sunsetcad`: the drain board of a cider press and 35 smaller drawings from SunsetCAD 1.00 for Windows 3.1: every drawing
  tool, most edits, layers, copies in rows and rings, and paper sizes. A picture shows each one opened again. `fine` has
  25 more for arcs, text, colours and styles, and `written` has files that oldcad made.
- `easycad`: a cistern gasket and 13 smaller drawings from EasyCAD 4.50 for Windows 3.1: holes in rows, rounded and cut
  corners, curves, fills, symbols and parts. Some also as DXF, WMF and PostScript. `replay` has the commands
  that draw them.
- `softree-terrain-tools`: a ditch beside a farm lane and eight smaller surveys from Softree Terrain Tools 3.11 for Windows
  3.1. The `.TER` has the measured points and lines, the `.TLT` beside it how they are shown.
  `SEAM`, `BREAK` and `BREAK7` differ only in how the line shapes the ground.
- `cad-vantage`: a pocket compass and 25 smaller drawings, from CAD Vantage 1.00 for Windows 3.1.
- `pc-draft-cad`: a blacksmith's workshop and 13 smaller drawings, from PC-Draft-CAD 3.06g for
  DOS. With libraries, and CAV exports, which lose some of the drawing.
- `home-plan-pro`: a small cabin, a studio flat and 21 smaller plans, from Home Plan Pro 5.2.19 for
  Windows. With exports as DXF, PDF, EMF and GIF.
- `designcad`: a light tower with its plan, a goblet, a workshop plan and smaller drawings, flat and
  in 3D, from DesignCAD 3D MAX 12 for Windows. In its own formats, DXF and DWG in several versions,
  and IGES. `fine` has 28 more that differ in one thing, in all eleven formats: filled lines, a
  placed symbol, layers, hatches, materials, lights, a hammered mesh, a cut plane and paper space.
- `arcon`: a bakery with a flat above it, a cottage and 15 smaller drawings of walls, storeys, stairs,
  roofs and dormers with known sizes, from ArCon+ 5.04 for Windows. With DXF and HPGL plans, VRML for
  those that are all our own, and its text formats PCF and MB Exchange for the bakery.
  `fine` has 20 more that differ in one thing: cutouts, windows, solar panels, a saved view, a lamp.
- `draftchoice`: a covered wagon, a garden shed, a test sheet and 27 smaller drawings, from
  DraftChoice 2.15a for DOS. With PIC, WPG and VALUE exports, and HPGL and PostScript plots.
- `protocad-3d`: chess pieces on a board and 13 smaller drawings of solids, surfaces, holes and
  text, from ProtoCAD 3D 2.0 for DOS. With DXF and POV exports, and HPGL plots.
- `desi-iii`: a round stained glass window at 1:5, a cart wheel and 16 smaller drawings, from DESI-III
  6.03 for DOS. With its text exports, which have the wrong layers, and HPGL plots.
- `cadkey`: a bearing stand as a sheet and as wires in space, a bearing cover, a wire block and smaller
  parts, flat and in space, and a pattern, from CADKEY Light 7 for DOS. With DXF and DWG exports, and
  pictures of the screen.
- `designworkshop`: a bird blind with a cut list, a bus shelter and 12 smaller models of blocks,
  openings, cuts, groups and copies, from DesignWorkshop Lite 1.8 for Windows. With DXF, PICT and 3DMF exports.
- `hullform`: two rowing boats, a canoe and 19 plainer hulls with known sizes, from Hullform 3.28A for DOS.
  With tables of offsets and HPGL plots.
- `t-square`: a belt drive for a saw and 27 smaller drawings, one of them at 1:50, and three symbols,
  from T-Square 2.3 SS for DOS. With DXF exports and HPGL plots.
- `surfcam`: points, curves, surfaces and trimmed surfaces with known sizes, turned from our own IGES
  files into SURFCAM's by its converter, and a ventilator cowl and other parts from the SURFCAM 6.1
  demo for Windows, which scrambles what it saves.
- `ocad`: the water pipes of a farm, in two orders of colour, a camp site and 30 smaller maps, with
  symbols of our own, from OCAD 6 for Windows. With what it printed to EPS files, which has the exact
  shapes, and some DXF exports.
- `aegis-draw-plus`: a wall rack for garden rakes with its plots, bitmap and part, and 19 smaller drawings with their exports, from
  Aegis DRAW Plus 2.01 for the Amiga. With screen pictures.
- `aegis-draw-2000`: a lid for a sap bucket and 18 smaller drawings from Aegis DRAW 2000 for the Amiga, with parts, plots
  for seven kinds of plotter or printer, bitmaps and settings.
- `mcad-amiga`: the pattern for a windmill's tail vane, 6 smaller drawings and their plots, from mCAD 1.2.5 for the
  Amiga. With screen pictures.
- `atcad-max`: a cart wheel and 11 smaller drawings from ATcad Max 3.35 for the Amiga, with DXF files, plots and
  bitmaps, and with screen pictures.
- `cycas-amiga`: a pump shed and 11 smaller drawings from CYCAS 1.78 for the Amiga, some also as DXF and LightWave objects, with a part, a
  symbol and screen pictures.
- `home-builders-cad`: a farm stand and 4 smaller plans from Home Builders CAD 2.0 for the Amiga, four files each, with
  screen pictures.
- `ultradesign`: a seed metering slide and 13 smaller drawings from UltraDesign 1.0 for the Amiga, with DXF files, plots,
  a sheet layout, libraries, a hatch tile and screen pictures.
- `landscape-amiga`: garden plans (`.dat`) and plan and perspective pictures (IFF) from LandScape 1.0 for the Amiga
- `pagerender-3d`: 3D objects, settings, pictures and an animation from PageRender3D 1.0
- `ageo-cad`: survey projects (`.Taq`), height grids and exports from AGeo-CAD 0.78b
- `imagine-amiga`: 3D objects (`.iob`), forms, walk cycles, a stage and pictures from Imagine 4.0
- `draw4d-pro`: 3D drawings (`.4d`), animations and pictures from Draw4D-Pro 1.0
- `dynacadd-amiga-demo`: DXF and DEF files to open in the DynaCADD demo, and plots from it
- `magnificad`: a board for two washhouse thermometers and smaller drawings from MagnifiCAD 1.2 for the Amiga: a line, a
  point, hatched shapes, a group, layers, a symbol, a text, settings and a PostScript plot.
- `floorplan-construction-amiga`: a lending library in an old depot, a study, wall corners and grid pages from Floorplan
  Construction Set 2.0 for the Amiga. Its plans are pictures, 640 by 400 in one colour.
- `polywog`: a wire cloche for a seed bed, a cube, a triangle and lists of objects from PolyWog 1.94 for the Amiga, as
  NFF, VideoScape GEO, PLG, Slim and POV-Ray.
- `design-3d-infogrames`: a pair of loading-bay ramps, a wedge, a line and a letter from Infogrames' Design 3D 1.0 for the
  Amiga, in all six kinds that it saves, with turning scripts and what it recorded.
- `plans-3d`: a garden footbridge, a block and two rectangles from the demo of Plans 3D 3.1 for the Amiga, which can't
  save its own format: PostScript, EPS, Illustrator and screen pictures.
- `introcad`: the plan of a bedroom, the first try that didn't fit, a birdhouse, 17 smaller drawings
  and two parts, from IntroCAD 2.0 for the Amiga. With its exports for Aegis Draw, HPGL plots and
  pictures of the prints.
- `rad-cad`: two hand pumps whose handles move and 25 smaller drawings, some of them moving or spun into 3D
  shapes, from Rad CAD 1.01 for DOS. With a screen picture of each. Four in `written` were made by oldcad and opened
  in the program.
- `versacad`: 2D drawings, 3D scenes and objects, a symbol library, exports (DXF, IGES, TWGES, plots) and a bill of
  materials from VersaCAD Design 5.3, with pictures
- `power-cadd`: drawings (`.DWG`, not AutoCAD's), a part, a symbol set and HP-GL and DMPL plots from Professional Power
  CADD 6.5
- `keycad`: drawings (`.KCF`), a symbol library and one drawing in every export format from Key CAD Complete 6.0
- `terrainmap`: triangle models, height grids and contours from TerrainMap 2.0, with the points they were made from
- `micro-cad`: diagrams (`DIAGRAM#.nnn`) and their DXF exports from MicroCAD 2.0
- `turbodraw`: drawings (`.DRW`), a symbol library and plots from TurboDraw
- `layout-dos`: area plans (`.LY4`, `.LY3`), a CSV and printouts from LayOut
- `home-plan-dos`: floor plans (`.PLN`) from Home Plan 3.1 for DOS
- `ai-cad`: survey points (`.XYZ`), observations and an export from AI-CAD
- `flash-cad`: 26 drawings (`.DGB`), two DXF exports and a plot file from FLASH! CAD
- `micro-cadam`: 24 drawings (`.XXX`) with the program's pictures, DXF both ways and a printer file
- `generic-cadd`: a drill jig in every format, and 25 smaller drawings, from Generic CADD 6.0 for DOS, with its plots, bitmaps and a macro, and with screen
  pictures.
- `cascade-draw`: a drill jig and 29 smaller drawings from Cascade DRAW, 1990, for DOS. With a screen
  picture of each.
- `pd-cadd`: a board for nursery pots, a stepped plate and smaller drawings, with blocks, from the PD CADD 2.1A demo for DOS.
  With a screen picture of each.
- `dizzy-road`: a lane around a springhouse and ten smaller roads from Dizzy for DOS: points, the line of the road, its
  heights and slopes, a step, and files for two kinds of surveying instrument.
- `deedplot`: the fence of a mill yard with and without a mistake in a distance, and five smaller plots from DeedPlot 0.53
  for DOS: a rectangle, a branch, a gap, the same closed by the program, and two plots in one file.
- `cnc-cad-cam-3`: the blade of a canoe paddle and five smaller drawings from CNC-CAD-CAM 3 for DOS. The `.SRC` has the
  lines and the path of the tool, `.CNC` the G-code made from it, and `.@01` and `.@02` the code of each
  tool.
- `pc-cad`: a panel and 23 smaller drawings from PC-CAD 3.31 for the NEC PC-98, each with its GDSII
  export and a screen picture of both.
- `dancad3d`: a field gate on a slope, shut and opened both ways, a smaller gate and ten 3D
  drawings, in up to four of the program's formats, from DANCAD3D 2.5G for DOS. With its plots,
  exports and the macros that draw them.
- `cadre`: the arm of a workshop fan with no brace, one and two, and 23 smaller frames of beams, from
  CADRE 1.02 for Windows 3.1, with what the program worked out for each. They are no designs.
- `varicad`: a hand crank for a well winch, a smaller crank, and 39 solids, flat views and flat drawings
  from the trial of VariCAD 9 for Windows. Most also as STEP, IGES, DXF or DWG. `fine` has 21 more
  that differ in one thing: nested cuts, groups, springs, a block, a symbol, a linked assembly with its
  parts list, sheet sizes, marks and changed solids.
- `pv-elite`: a still's column and 33 smaller tanks, towers and boilers from the PV Elite demo for
  DOS, each with the program's own picture. They are test drawings and no designs: the demo
  calculates with fixed numbers.
- `cc-surveyor`: a field divided in two halves by a fence, and 17 smaller surveys, from CC-SURVeyor 4
  for DOS: lots, curves, layers and line types, each with its DXF and plots, and exact positions for
  every point. The land is invented.
- `jw-cad`: 18 small drawings and a figure from Jw_cad 2.22B for DOS: line types, arcs, texts, layers
  and groups, several scales on one sheet, and heights for shadows. With DXF and plots.
  `shedplan` is the drawing from the film: a shed in two places near a vegetable bed, with its
  shadows and hours of shade.
- `floorplan-plus`: drawings from FloorPlan Plus for Windows 2.0 and two from the 1992 version, with DXF, metafile,
  PostScript and list exports
- `landscape-3d-btw`: garden plans (`.lnd`) from 3D Landscape 1.0 by Books That Work, with plants, buildings and shaped
  ground
- `technobox-cad4-win`: drawings (`.TCD`), a symbol library, a metafile and a DXF from Technobox CAD4 bhv Edition 4.1
- `epanet-2`: pipe networks (`.NET`), their `.INP` text, and map, DXF, metafile and report exports from EPANET 2.00.12
- `solvespace-2`: sketches, solids and an assembly (`.slvs`) with exports in every format from SolveSpace 2.0
- `easymodel`: 3D scenes (`.EMD`), an object file, a modeller file, and DXF, VRML and 3DS exports from Easymodel 2.1
- `fast-plans`: house plans (`.DB0`) from the Fast Plans 6.1 demo
- `setra-piste`: a road project (axis, long profile, sections, terrain) with DXF and `.TRF` exports from the Sétra Piste 5
  demo
- `malz-kassner-cad-45`: drawings (`.T4G`) and metafiles from Malz++Kassner CAD 4.5 Economy
- `qcad-1`: DXF drawings and an EPS from QCad 1.4.7
- `roadeng-early`: terrain drawings (`.TER`), survey traverses, maps and DXF from RoadEng 3.138
- `elite-drawing-board`: drawings (`.dbp`) and exports from Elite Software Drawing Board 6.01
- `pythagoras-cad`: survey points and a DXF to import, and volume results from the Pythagoras 10.21 demo
- `allycad`: drawings (`.DRG`), geometry, macros, DXF and DWG from AllyCAD 3.6
- `inquire-design`: 3D projects (`.ipf` with its folder) and exports from Inquire Design 2.05
- `a9cad`: drawings in DWG and DXF (AutoCAD 2000) from A9CAD 2.2.1
- `malz-kassner-cad-5`: metafiles and imported drawings from the Malz++Kassner CAD 5 demo
- `myhouse`: DXF files to import and parts lists from the myHouse 9 demo
- `procad-plus`: Draw and DXF files to import into ProCAD+ 1.08
- `sierra-landdesigner`: garden plans (`.3dl`) from Sierra LandDesigner 3D 7.0
- `cocreate-drafting`: drawings (`.mi`) and exports in seven formats from CoCreate ME10 11.00
- `minicad`: DXF, DWG and text files to import into the MiniCAD 7 demo
- `terramodel`: survey projects (`.pro`) and exports from Trimble Terramodel 10.60
- `anim8or`: 3D models, figures and scenes (`.an8`) and exports from Anim8or 0.9
- `tigercad`: drawings (`.tgc`) and DXF exports from TigerCad 1.004
- `active-dimensions-3`: outlines (`.ad3`) from Active Dimensions 3
- `archicad-5-demo`: DXF, DWG and BMP files to open in the ArchiCAD 5.0 demo
- `archicad-6-demo`: DXF and DWG files to open in the ArchiCAD 6.0 demo
- `bobcad`: DXF files to open in BobCAD-CAM 16 and a PostScript print
- `madori`: floor plans (`.MDW`) from Madori Windows
- `varicad-1999-demo`: drawings (`.dwb`) made by VariCAD's own converter, with the DXF files they came from
- `autosketch-acorn`: 39 drawings from AutoSketch 2.0 for the Acorn Archimedes (`.SKD`, RISC OS type &DE9): a compass
  rose, a plate and small drawings of one thing each, with the program's own DXF of all but one.
- `hamapatch`: 30 spline patch models (`.hmp`) from hamaPatch 2.9: a vase and small models of one thing each, and the vase
  in its 12 export formats.
- `metasequoia-le`: 49 models (`.mqo`), a material file and exports of a textured box in 8 formats from Metasequoia LE
- `risccad-8`: 37 drawings (`&020`), with DXF, HPGL and list exports, from RiscCAD 8.01
- `3d-home-architect`: a summer kitchen and six smaller plans from 3D Home Architect 1.1 for Windows 3.1: one wall in two
  thicknesses, a room, a doorway, a window and a house with four floors and a foundation, with lists
  of materials, DXF, WMF and PostScript copies.
- `floorplan-3d`: 57 plans from the FloorPlan 3D 7 trial for Windows, most of them differing from a
  neighbour in one thing only: walls, a room, storeys and their heights, doors, windows, roofs,
  stairs, slabs, fences. The doors, the box, the circle and the sheet are types of our own. Plans
  with the maker's furniture and doors in them are left out. The edges of a slab, a balcony or a
  deck are stored as walls 2438.4 high, and only the kind of their type tells them apart.
  `fine` has 13 more: wall finishes, roofs, the lens of a saved view, a lot, and a box moved and turned.
- `printcadd-3d`: 27 drawings from PrintCADD 3-D 1.09 for DOS: faces with and without holes,
  thickness, turned shapes, patterns, line styles, layers, lettering and four windows. `OVEN` and
  `OVENLOW` are from the film, a round brick oven with a high and a low door.
- `easy-draft`: 19 small drawings from the freeware Easy Draft for DOS: lines, boards with a width,
  arcs, circles, fills, lettering, named objects, and two framing plans. `DW20` is the drawing from
  the film, a low stage in four frames, and `DW19` is its door. It has no other format.
- `megacad`: 36 small drawings and two symbols from MegaCAD Lt 1.5 PL for Windows, each with a DXF:
  line styles, pens, layers, hatches, tolerances, texts and symbols. Some show what follows and what
  doesn't when a shape is stretched or scaled. `BUSH30`, `BUSH40` and `BUSHX2` are from the film, a
  bush for a hinge, also saved as DWG and as plots. In `BUSHX2`, 80 mm says "40".
- `mtcad`: small drawings from MTcad 2.22 for Windows, from Japan, with DXF and HP-GL: line types,
  arcs, texts, hatches, layers, live copies, linked drawings, a shed plan and a boot wash for a dairy. Eight of them differ
  from `s100` in one thing only: scale, sheet, precision or unit.
- `autosketch`: a hanging sign for a harness shop and four smaller drawings from AutoSketch 5.01 for Windows: a line in
  two lengths, a blank sheet, and one with a line, a box, a circle, an arc and a text, with a template, a
  symbol library and copies as DXF, DWG, DWF, WMF, Drafix CAD and POR.
- `drafix`: a mud scraper for a doorstep and about 20 smaller drawings from Drafix Windows CAD 1.00: lines, arcs, circles,
  hatches, texts, dimensions, symbols with a library, and database reports, also as POR and DXF.
- `cad-draw`: 87 drawings from CAD/DRAW 1.11a for Windows 3.1: outlines of corners and Bézier curves
  with holes, fills and patterns, stacking order, real line widths, hatches, turned and slanted
  ellipses, dimensions, scales, layers and groups. Many differ from a neighbour in one thing only.
  `faucet` and `faucet-open` are from the film, a faucet cut open, shut and running. Its `.mpg` files
  aren't video. There's no lettering, as the program saves letters as strokes.
- `fastcad-32`: 131 drawings from the FastCAD 32 5.16 demo for Windows 95: three kinds of smooth
  curve, trimmed curves that keep all of their points, solid shapes with holes, four kinds of fill,
  hatches at many angles, line styles, symbols turned, stretched, mirrored and nested, symbols with
  attributes, dimensions and all 256 colours. `school-orchard` is from the film, 15 apple trees by a
  creek, also as it was before and after the field was stretched. Some are there as DXF, DWG and EMF
  too, where hatches, widths and units are lost and the colours are wrong. `fine` has 67 more that
  differ in one thing: arrowheads, dimensions, hatches, picture fills, layers, grids and nodes.
- `turbocad-4`: 74 drawings from the TurboCAD 4 trial for Windows 95: B-splines and Bézier curves,
  double lines, hatches, fills with holes, blocks turned and sheared, dimensions tied to their line,
  frames that show a part of the drawing, and scales. The `tree-bench` ones are from the film, a bench
  in four stages. Some are there as DXF, DWG, DWF and WMF too.
- `varkon`: 55 jobs from Varkon 1.15 for Linux, where a drawing is a small program: `.MBS` is the
  program as text, `.MBO` compiled, `.RES` the shapes that it made and `.JOB` the settings. Lines,
  curves, surfaces, parts with parameters, dimensions and hatches. The `pantry` jobs are from the
  film, shelves for jars that change with one number, flat and in 3D.
- `kompas`: 79 files from KOMPAS-3D LT V8 for Windows: 42 flat drawings (`.frw`), 12 sheets (`.cdw`)
  and 25 solid parts (`.m3d`). The sheets hold views and a section made from a part. Each part is
  stored as steps, as exact faces and as triangles. The `corner-shoe` ones are from the film, and
  one of its sheets has a size that no longer fits the part.
- `cyber-studio-atari`: solids (`.3D2`), pictures and an object list from Cyber Studio CAD-3D 2.02
- `cad-3d`: 38 models and 5 animations from CAD-3D 1.0 for the Atari ST: spun and stretched solids,
  joined, cut and stamped, with lights and colours. `.3d` version 1 has Motorola fast floats. The
  `knob` ones are from the film: the same solids before a cut, after the first and after the second.
- `student-cad2`: 30 drawings from STudent-CAD2 3.5d for the Atari ST: 13 kinds of shape, patterns,
  line types and ends, texts, and macros in macros, turned, mirrored and scaled. `hall` and the ones
  that belong to it are from the film, tables and chairs for a supper.
- `supercad`: 25 files from the German SuperCAD for the Atari ST: drawings (`.zng`), single layers
  (`.bid`) and symbol files (`.smd`). Lines, shapes, text, 36 patterns, six layers and placed symbols.
  A fill is stored only as the point where it starts. `hive` is a beehive box in which nine placed
  symbols point to one that was deleted, and `hiveblk` is the same box before that.
- `3d-editor`: 48 scenes from 3D Editor 2.16 for Acorn RISC OS: planes, meshes, sweeps, extrusions,
  materials, lamps and objects placed in objects. With the program's exports to Draw and to two ray
  tracers. `lampshade`, `lampshort` and `lampdeep` are from the film, a shade over a kitchen table.
  `.050` is the RISC OS file type, as the names have no ending there.
- `valentina`: a cover for a sleeve board in two widths and several pockets from Valentina 0.3.3: drafts driven by
  measurements, tables of measurements, seam allowances, and every layout file it writes.
- `sailcut-cad`: the mainsail of a pond skiff and a small mainsail from Sailcut CAD 1.2.4 for Linux: the definition, the
  sail in space and laid flat, a narrower cloth, a rig of two sails, DXF, text and plotter copies.
- `cycas`: 154 drawings and a symbol from CYCAS 2.08 for Linux, a house design program: walls with
  doors and windows, rooms, roofs, stairs, dimensions, patterns and views, most of them in pairs that
  differ in one thing. The `porch-roof` row is from the film, a small roof in four stages. With EPS
  and POV-Ray exports. The program gives its files no ending.
- `pc-dogs`: 53 drawings from PC-DOGS 3.1B for DOS, each also in its text form `.CPS`: lines, arcs,
  texts, dimensions, hatchings, symbols, views and deleted objects. Some also as plot files (`.PLT`)
  and HP-GL (`.HP`). With a symbol file, two parametric files and a DXF. `MANGLE` and the `WHEEL`
  ones are gear wheels, from the film. Drawings have no ending.
- `sheet-lightning`: a watering can and 40 smaller designs from Sheet Lightning 3.60 for DOS, sheet metal pipes, cones and ducts.
  `.GRD` and `.GRP` hold only the recipe: sizes, places and which piece joins which. The shapes and
  the flat patterns are in the DXF and HP-GL exports beside them, to check a reader by.
- `ibm-cad`: a boot jack and 42 smaller drawings from IBM CAD/3SX 3.0.1 for DOS, with HP-GL plots, a symbol, two TIFF
  pictures and a screen picture of each.
- `bcad`: a ladder bracket, and 91 smaller flat drawings and macros, from bCAD 1.00 for DOS, from 1993:
  circles, arcs, smooth curves, text, hatching, dimensions, layers and groups. Most also as DXF, and 12 as
  the program's own PCX picture.
  Each time the program saves an opened drawing it reverses the order of the points and letters.
- `freecad-1`: 48 assemblies from freeCAD 1 for Windows, from 2000 and not today's FreeCAD: extruded
  solids, joints, motors, springs, dampers, forces and gravity. Eight hold a finished simulation,
  with the place and speed of every part at every step. Among them `GARAGE1` and `GARAGE2`, a garage
  door that swings into a parked car and one that clears it. With three tables of plotted curves.
- `isoptikon`: the curved slot of a treadle guard and 33 geometry drawings from Isoptikon 2.0 for
  Windows: circles, lines, curves with their formula and their points, cubics, graphs and text. The `.iso` files have nothing to do with CD
  images. Some also as EMF and BMP.
- `minos`: 73 drawings and 2 libraries from MINOS 2.2 for Windows: solids that keep both their steps
  and their flat faces, curved patches, linked and mirrored parts, and flat drawings. Some also as
  IGES and VRML, with a picture of the screen for each drawing.
  `post-foot` is the bolted splice of an old shed post from the film.
- `stratos-pipecad`: pipe layouts (`.pl`) with their DXF exports and a parts list from Stratos PipeCAD 3.7
- `maxoncad-full`: drawings (`.mcdraw`, `.v1`), symbol libraries, DXF, HP-GL, EPS and page pictures from the full
  MaxonCAD 2.5. `fine` has 59 more that differ in one thing, in all eight formats: arcs each way round, hatches, turned
  symbols, kinds of text and dimension. A picture shows each drawing file opened again
