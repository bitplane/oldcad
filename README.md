# oldcad

A Python library that reads drawings from old CAD programs.

It reads 2D drawings (`.xdr`) from X-CAD, for the Amiga. That
covers X-CAD Designer, X-CAD Professional and X-CAD 2000. Models from X-CAD's 3D
programs are in another format, which it doesn't read.

```python
import oldcad

drawing = oldcad.read("plan.xdr")
print(drawing.sheet.size, drawing.sheet.unit)
for item in drawing.objects:
    print(item.kind, drawing.layers[item.layer].name, item.shapes)
```

Curves stay as curves, text stays as text, and everything has its real coordinates,
in the units that it was drawn in. The shapes are described in `oldcad.drawing`, and
`item.source` has X-CAD's own version of an object, for anything that they leave out.

X-CAD also keeps the lines that it drew for each object, which are in `item.drawn`.
That's how text and symbols look right without X-CAD's fonts and symbol files. Use
`item.picture` for whichever is best to draw from: the real shapes when they give the
same picture as those lines, and the lines when they don't.

## Pictures

```bash
pip install oldcad[pillow]
```

```python
import oldcad.pillow  # registers the formats with Pillow
from PIL import Image

with Image.open("plan.xdr") as image:
    image.load(size=(1600, 1200))
    image.save("plan.png")
```

Leave out `load()` to draw at 72 DPI, or use `load(dpi=300)`. Sheets can be anything
from a few millimetres to a few miles, so ones that would be tiny or huge at 72 DPI
open with a longest side of 640 or 2048 pixels. The drawing is in `image.drawing`.

It looks like X-CAD 2000 on the screen, without the marks that it doesn't print:

- Every layer is shown, as X-CAD shows them all again when it opens a drawing.
  `drawing.layers[1].was_visible` says if one was showing when it was saved.
- A line's weight is in dots, whatever size the drawing is. Here, a dot is a pixel at
  the size that the drawing opens at, and it grows from there.
- Drawings from X-CAD Professional use the first of their colours as the background,
  which is usually black. X-CAD 2000 uses the second for every drawing, and that hides
  some of the lines in these.

## The programs

Each picture was drawn in the old program, on an emulator, and this is how oldcad shows
it. Click one for a film of it being drawn. There are notes on how to use the programs too.

| [X-CAD 2000](https://bitplane.net/dev/python/oldcad/x-cad.html), Amiga |
|---|
| [![A wind pump from the front and the side, with dimensions](https://bitplane.net/dev/python/oldcad/windpump.png)](https://youtu.be/cnmJWEe4sgk) |

There are also manuals for these programs:

- [DraftChoice](https://bitplane.net/dev/python/oldcad/draftchoice.html), DOS. [Film](https://youtu.be/uxTnX42DiwM): a covered wagon
- [ProtoCAD 3D](https://bitplane.net/dev/python/oldcad/protocad-3d.html), DOS. [Film](https://youtu.be/i8P2f0zrrNc): chess pieces
- [CADKEY Light](https://bitplane.net/dev/python/oldcad/cadkey.html), DOS. [Film](https://youtu.be/Iavknt5-ZH4): a bearing stand
- [DESI-III](https://bitplane.net/dev/python/oldcad/desi-iii.html), DOS. [Film](https://youtu.be/Qlv81hBB9Co): a stained glass window
- [T-Square](https://bitplane.net/dev/python/oldcad/t-square.html), DOS. [Film](https://youtu.be/bOV2iTuy2Nc): a belt drive for a saw
- [Hullform](https://bitplane.net/dev/python/oldcad/hullform.html), DOS. [Film](https://youtu.be/FqC-2bWrkq8): a rowing boat
- [CC-SURVeyor](https://bitplane.net/dev/python/oldcad/cc-surveyor.html), DOS. [Film](https://youtu.be/FXMhRgqF9Wo): a field shared in two halves
- [CADRE](https://bitplane.net/dev/python/oldcad/cadre.html), Windows 3.1. [Film](https://youtu.be/3XvsEhCByls): a workshop fan's arm that shakes
- [DANCAD3D](https://bitplane.net/dev/python/oldcad/dancad3d.html), DOS. [Film](https://youtu.be/C0xJafnhpQM): a field gate on a slope
- [Jw_cad](https://bitplane.net/dev/python/oldcad/jw-cad.html), DOS, in Japanese. [Film](https://youtu.be/3sOZvQ0YaUk): a sunny place for a garden shed
- [PV Elite demo](https://bitplane.net/dev/python/oldcad/pv-elite.html), DOS. [Film](https://youtu.be/j4o9n_kHKkg): the column of a still
- [Easy Draft](https://bitplane.net/dev/python/oldcad/easy-draft.html), DOS. [Film](https://youtu.be/wxTufrDfVWg): a small stage in frames
- [PrintCADD 3-D](https://bitplane.net/dev/python/oldcad/printcadd-3d.html), DOS. [Film](https://youtu.be/0ivcfxF6r3s): a round brick oven
- [Rad CAD](https://bitplane.net/dev/python/oldcad/rad-cad.html), DOS. [Film](https://youtu.be/9otGx4am9uo): a hand pump that moves
- [NorthCAD-3D](https://bitplane.net/dev/python/oldcad/northcad-3d.html), DOS. [Film](https://youtu.be/gBHtIS_sZrs): a sailing boat
- [PC-Draft-CAD](https://bitplane.net/dev/python/oldcad/pc-draft-cad.html), DOS. [Film](https://youtu.be/_kP7sEDUva4): a blacksmith's workshop
- [PC-DOGS](https://bitplane.net/dev/python/oldcad/pc-dogs.html), DOS. [Film](https://youtu.be/3DVWZUerIjM): a gear wheel for a laundry mangle
- [Sheet Lightning](https://bitplane.net/dev/python/oldcad/sheet-lightning.html), DOS. [Film](https://youtu.be/8z6gSWg9zPo): a watering can for seedlings
- [IBM CAD](https://bitplane.net/dev/python/oldcad/ibm-cad.html), DOS. [Film](https://youtu.be/QldLBY7S82o): a boot jack
- [bCAD](https://bitplane.net/dev/python/oldcad/bcad.html), DOS. [Film](https://youtu.be/jcC37YW7pcA): a bracket to hang a ladder on
- [VersaCAD Design 5.3](https://bitplane.net/dev/python/oldcad/versacad.html), DOS
- [Professional Power CADD 6.5](https://bitplane.net/dev/python/oldcad/power-cadd.html), DOS
- [Key CAD Complete 6.0](https://bitplane.net/dev/python/oldcad/keycad.html), DOS
- [TerrainMap 2.0](https://bitplane.net/dev/python/oldcad/terrainmap.html), Windows 95
- [MicroCAD 2.0](https://bitplane.net/dev/python/oldcad/micro-cad.html), DOS
- [TurboDraw](https://bitplane.net/dev/python/oldcad/turbodraw.html), DOS
- [LayOut 4.0](https://bitplane.net/dev/python/oldcad/layout-dos.html), DOS
- [Home Plan 3.1](https://bitplane.net/dev/python/oldcad/home-plan-dos.html), DOS
- [AI-CAD 1.13](https://bitplane.net/dev/python/oldcad/ai-cad.html), PC-98 DOS
- [Generic CADD](https://bitplane.net/dev/python/oldcad/generic-cadd.html), DOS. [Film](https://youtu.be/bSNtnimwfZY): a drill jig for drawer pulls
- [Cascade DRAW](https://bitplane.net/dev/python/oldcad/cascade-draw.html), DOS. [Film](https://youtu.be/qA-jIjPx1nI): a sliding shutter for a cellar vent
- [PD CADD demo](https://bitplane.net/dev/python/oldcad/pd-cadd.html), DOS. [Film](https://youtu.be/ZA2RA0zuupg): a carrier for nursery pots
- [Dizzy](https://bitplane.net/dev/python/oldcad/dizzy-road.html), DOS, for roads. [Film](https://youtu.be/l5rc9qcWppg): a lane around a springhouse
- [DeedPlot 0.53](https://bitplane.net/dev/python/oldcad/deedplot.html), DOS, for land deeds. [Film](https://youtu.be/_H-oe-j_E8Q): the fence of a mill yard
- [CNC-CAD-CAM 3](https://bitplane.net/dev/python/oldcad/cnc-cad-cam-3.html), DOS. [Film](https://youtu.be/OYwrYMm1Mro): the blade of a canoe paddle
- [PC-CAD](https://bitplane.net/dev/python/oldcad/pc-cad.html), NEC PC-98, partly in Japanese. [Film](https://youtu.be/aUi49-Jnvls): a mask for darkroom test strips
- [Aegis DRAW Plus](https://bitplane.net/dev/python/oldcad/aegis-draw-plus.html), Amiga. [Film](https://youtu.be/BjrE7y0JXPg): a wall rack for garden rakes
- [Aegis DRAW 2000](https://bitplane.net/dev/python/oldcad/aegis-draw-2000.html), Amiga. [Film](https://youtu.be/oav3hTVTtYU): a lid for a sap bucket
- [mCAD](https://bitplane.net/dev/python/oldcad/mcad-amiga.html), Amiga. [Film](https://youtu.be/1WO-fRiTEkY): a tail vane for a windmill
- [ATcad Max](https://bitplane.net/dev/python/oldcad/atcad-max.html), Amiga, in German. [Film](https://youtu.be/S_Zr5NF5T4s): a wheel for a garden cart
- [CYCAS for the Amiga](https://bitplane.net/dev/python/oldcad/cycas-amiga.html), Amiga. [Film](https://youtu.be/wXCHfSDPdcI): a pump shed
- [Home Builders CAD](https://bitplane.net/dev/python/oldcad/home-builders-cad.html), Amiga. [Film](https://youtu.be/lsVPZ8eQVL4): a farm stand
- [UltraDesign](https://bitplane.net/dev/python/oldcad/ultradesign.html), Amiga. [Film](https://youtu.be/OhGEZmkNFRg): a slide that meters seed
- [DynamicCAD](https://bitplane.net/dev/python/oldcad/dynamiccad.html), Amiga. [Film](https://youtu.be/hhctyXMCUD8): a faceplate for a letter box
- [DynaCADD](https://bitplane.net/dev/python/oldcad/dynacadd-amiga.html), Amiga, in German. [Film](https://youtu.be/dLnAq_1Qs4Y): a cradle for a cream can
- [GFX-CAD](https://bitplane.net/dev/python/oldcad/gfx-cad.html), Amiga
- [LandScape 1.0](https://bitplane.net/dev/python/oldcad/landscape-amiga.html), Amiga
- [PageRender3D 1.0](https://bitplane.net/dev/python/oldcad/pagerender-3d.html), Amiga
- [AGeo-CAD 0.78b](https://bitplane.net/dev/python/oldcad/ageo-cad.html), Amiga
- [Real 3D 1.3 demo](https://bitplane.net/dev/python/oldcad/real-3d.html), Amiga
- [Imagine 4.0](https://bitplane.net/dev/python/oldcad/imagine-amiga.html), Amiga
- [Draw4D-Pro 1.0](https://bitplane.net/dev/python/oldcad/draw4d-pro.html), Amiga
- [DynaCADD 2.04 demo](https://bitplane.net/dev/python/oldcad/dynacadd-amiga-demo.html), Amiga
- [MagnifiCAD 1.2](https://bitplane.net/dev/python/oldcad/magnificad.html), Amiga. [Film](https://youtu.be/823IKB-b2Ns): a board for two washhouse thermometers
- [Floorplan Construction Set 2.0](https://bitplane.net/dev/python/oldcad/floorplan-construction-amiga.html), Amiga. [Film](https://youtu.be/RRu7stanJTM): a lending library in an old depot
- [PolyWog 1.94](https://bitplane.net/dev/python/oldcad/polywog.html), Amiga. [Film](https://youtu.be/0kqiKOjPWzY): a wire cloche for a seed bed
- [Design 3D 1.0](https://bitplane.net/dev/python/oldcad/design-3d-infogrames.html), Amiga. [Film](https://youtu.be/slq240-ggqA): two ramps for a loading bay
- [Plans 3D 3.1 demo](https://bitplane.net/dev/python/oldcad/plans-3d.html), Amiga. [Film](https://youtu.be/j82Qf6sq448): a footbridge for a garden
- [IntroCAD](https://bitplane.net/dev/python/oldcad/introcad.html), Amiga. [Film](https://youtu.be/hyQY8JpF2dQ): the plan of a small bedroom
- [MaxonCAD demo](https://bitplane.net/dev/python/oldcad/maxoncad.html), Amiga, in German. [Film](https://youtu.be/L9OHVemWsTE): an adapter ring for a motor
- [CadStd Lite](https://bitplane.net/dev/python/oldcad/cadstd-lite.html), Windows. [Film](https://youtu.be/dpI_GclaTEE): a bicycle
- [GFA-DRAFT plus](https://bitplane.net/dev/python/oldcad/gfa-draft.html), Atari ST. [Film](https://youtu.be/ACHqOUPJWEk): a new front for a nest box
- [CADintosh 6.1.1](https://bitplane.net/dev/python/oldcad/cadintosh-classic.html), Classic Mac. [Film](https://youtu.be/b0GRqqUITPk): a scorekeeper for a horseshoe game
- [Claris CAD](https://bitplane.net/dev/python/oldcad/claris-cad.html), Classic Mac. [Film](https://youtu.be/PtBnGgVp2eU): a screen for drying seeds
- [Supercharged Easy-Draw 2.26](https://bitplane.net/dev/python/oldcad/easy-draw-atari.html), Atari ST. [Film](https://youtu.be/enT0FhOSJkY): a label for an egg carton
- [BeckerCAD ST](https://bitplane.net/dev/python/oldcad/beckercad-st.html), Atari ST
- [Campus CAD 1.2a](https://bitplane.net/dev/python/oldcad/campus-cad-12es.html), Atari ST, in Spanish and German
- [Campus Draft](https://bitplane.net/dev/python/oldcad/campus-draft-atari.html), Atari ST, in German and French
- [Drafix 1.00](https://bitplane.net/dev/python/oldcad/drafix-atari.html), Atari ST
- [MiniDraft 1.10](https://bitplane.net/dev/python/oldcad/minidraft-atari.html), Atari ST
- [Free_Dee](https://bitplane.net/dev/python/oldcad/free-dee-atari.html), Atari ST
- [MultiCAD 1.30](https://bitplane.net/dev/python/oldcad/multicad-atari.html), Atari ST
- [T-CAD-Y](https://bitplane.net/dev/python/oldcad/t-cad-y-atari.html), Atari ST
- [First CADD 1.0](https://bitplane.net/dev/python/oldcad/first-cadd-atari.html), Atari ST
- [ARCADE 1.2](https://bitplane.net/dev/python/oldcad/arcade-atari.html), Atari ST, in German
- [Master CAD 1.00](https://bitplane.net/dev/python/oldcad/master-cad.html), Atari ST
- [3D-Dreh](https://bitplane.net/dev/python/oldcad/cpc-3d-dreh.html), Amstrad CPC, in German
- [3D Mini-Painter](https://bitplane.net/dev/python/oldcad/cpc-3d-mini-painter.html), Amstrad CPC, in German
- [Model Universe](https://bitplane.net/dev/python/oldcad/cpc-model-universe.html), Amstrad CPC
- [CAD 3D by DIMensionNEW](https://bitplane.net/dev/python/oldcad/cpc-cad-3d.html), Amstrad CPC, in Spanish
- [Volumes](https://bitplane.net/dev/python/oldcad/cpc-volumes.html), Amstrad CPC 464, in French
- [Hi-Eddi Plus](https://bitplane.net/dev/python/oldcad/hi-eddi-plus.html), Commodore 64, in German
- [CAD GEM](https://bitplane.net/dev/python/oldcad/cad-gem-c64.html), Commodore 64
- [3D Studio by Cobra Soft](https://bitplane.net/dev/python/oldcad/cpc-cobra-3d-studio.html), Amstrad CPC, in French
- [Flexidraw 5.5](https://bitplane.net/dev/python/oldcad/flexidraw-c64.html), Commodore 64
- [The CAD System 3.0D](https://bitplane.net/dev/python/oldcad/cad-system-c64.html), Commodore 64
- [Vectoria 3D 1.2](https://bitplane.net/dev/python/oldcad/cpc-vectoria-3d.html), Amstrad CPC 6128, in French
- [AMX 3D Zicon 1.1](https://bitplane.net/dev/python/oldcad/cpc-amx-3d-zicon.html), Amstrad CPC
- [geoPaint 2.0](https://bitplane.net/dev/python/oldcad/geopaint-c64.html), Commodore 64 with GEOS
- [3D Graphics Drawing Board](https://bitplane.net/dev/python/oldcad/3d-graphics-drawing-board-c64.html), Commodore 64
- [CAD 64 by Orpheus](https://bitplane.net/dev/python/oldcad/cad-64-orpheus.html), Commodore 64
- [CAD-M](https://bitplane.net/dev/python/oldcad/cad-m-c64.html), Commodore 64
- [DR Draw 1.0.1](https://bitplane.net/dev/python/oldcad/cpc-dr-draw.html), Amstrad CPC 6128
- [C.A.O. (Loriciels)](https://bitplane.net/dev/python/oldcad/cpc-cao-loriciels.html), Amstrad CPC
- [Giga-CAD 1.0](https://bitplane.net/dev/python/oldcad/giga-cad.html), Commodore 64
- [GIGA-CAD Plus](https://bitplane.net/dev/python/oldcad/giga-cad-plus.html), Commodore 64
- [INPUT-CAD V4](https://bitplane.net/dev/python/oldcad/input-cad-c64.html), Commodore 64
- [CAD System C+4](https://bitplane.net/dev/python/oldcad/cad-system-plus4.html), Commodore Plus/4
- [Cad Master 1.9](https://bitplane.net/dev/python/oldcad/cad-master-ti99.html), TI-99/4A
- [Design Your Own Home: Interiors](https://bitplane.net/dev/python/oldcad/design-your-own-home-interiors.html), Apple IIGS
- [Design Your Own Home: Landscape](https://bitplane.net/dev/python/oldcad/design-your-own-home-landscape.html), Apple IIGS
- [VU-3D](https://bitplane.net/dev/python/oldcad/zx-vu-3d.html), ZX Spectrum
- [GeoCAD 1.0](https://bitplane.net/dev/python/oldcad/geocad-atari.html), Atari ST, in German, for maps of the Earth
- [Spectrum C.A.D.](https://bitplane.net/dev/python/oldcad/zx-spectrum-cad.html), ZX Spectrum
- [ZPCAD 1.00](https://bitplane.net/dev/python/oldcad/zpcad-atari.html), Atari ST, in German
- [Cyber Sculpt 1.0](https://bitplane.net/dev/python/oldcad/cyber-sculpt-atari.html), Atari ST
- [ARKEY CAD 1.30 demo](https://bitplane.net/dev/python/oldcad/arkey-atari.html), Atari ST
- [DynaCADD 2.04](https://bitplane.net/dev/python/oldcad/dynacadd-atari.html), Atari ST
- [ESCAD A.63](https://bitplane.net/dev/python/oldcad/escad-atari.html), Atari ST, in German
- [GFA-DRAFT plus 1.5E](https://bitplane.net/dev/python/oldcad/gfa-draft-plus-15e.html), Atari ST
- [Technobox Drafter light 2.0](https://bitplane.net/dev/python/oldcad/technobox-drafter-atari.html), Atari ST, in German
- [tbxCAD 2.23 demo](https://bitplane.net/dev/python/oldcad/tbxcad-atari.html), Atari ST
- [GFA-Draft 2.0 (French)](https://bitplane.net/dev/python/oldcad/gfa-draft-20-fr.html), Atari ST
- [3D-Zeichnen](https://bitplane.net/dev/python/oldcad/3d-zeichnen-atari.html), Atari ST
- [Athena II 1.80](https://bitplane.net/dev/python/oldcad/athena-ii.html), Atari ST
- [CADja 1.2 demo](https://bitplane.net/dev/python/oldcad/cadja-atari.html), Atari ST
- [CAD project 1.3 demo](https://bitplane.net/dev/python/oldcad/cad-professional-atari.html), Atari ST
- [Perspektive 1.1](https://bitplane.net/dev/python/oldcad/perspektive-pd-atari.html), Atari ST
- [JIL2D](https://bitplane.net/dev/python/oldcad/jil2d.html), Atari ST. [Film](https://youtu.be/hHLaEU78WNg): a wrench for a feed grinder
- [ST-CAD](https://bitplane.net/dev/python/oldcad/st-cad.html), Atari ST. [Film](https://youtu.be/vNAE1plgyaU): an oil lantern
- [ST CAD by Yaron Kidron](https://bitplane.net/dev/python/oldcad/st-cad-kidron.html), Atari ST, not the ST-CAD above
- [STudent-CAD2](https://bitplane.net/dev/python/oldcad/student-cad2.html), Atari ST, in German. [Film](https://youtu.be/EX0D-yDQAxI): tables and chairs for a supper in a hall
- [Cyber Studio CAD-3D 2.02](https://bitplane.net/dev/python/oldcad/cyber-studio-atari.html), Atari ST
- [CAD-3D](https://bitplane.net/dev/python/oldcad/cad-3d.html), Atari ST. [Film](https://youtu.be/bAkKkO0KwIE): a wooden knob for a pan lid
- [SuperCAD](https://bitplane.net/dev/python/oldcad/supercad.html), Atari ST. [Film](https://youtu.be/oC_jc2DpIug): a beehive box with the right gaps
- [3D Editor](https://bitplane.net/dev/python/oldcad/3d-editor.html), Acorn RISC OS. [Film](https://youtu.be/KJ1dDoxlnv4): a lampshade over a kitchen table
- [XTrkCad](https://bitplane.net/dev/python/oldcad/xtrkcad.html), Windows 3.1, for model railways. [Film](https://youtu.be/H-GPo90IFI8): railway track beside a creamery
- [QuikGrid 3.1 and 5.4](https://bitplane.net/dev/python/oldcad/quikgrid.html), Windows, for contour maps. [Film](https://youtu.be/Cu8xkSo-8qU): a clay pit with two hollows
- [WinRail 5.0](https://bitplane.net/dev/python/oldcad/winrail.html), Windows, in German. [Film](https://youtu.be/IkpQHWCNX7U): a railway bridge over a farm lane
- [MetalMan](https://bitplane.net/dev/python/oldcad/metalman.html), Windows. [Film](https://youtu.be/S-IOJylAJNo): a chute for a seed cleaner
- [Visual CADD](https://bitplane.net/dev/python/oldcad/visual-cadd.html), Windows. [Film](https://youtu.be/Nil2WGIDmaE): a dial for a grain mill
- [EasyCab Pro](https://bitplane.net/dev/python/oldcad/easycab.html), Windows. [Film](https://youtu.be/MC-8ruc8kis): two cabinets under a packing counter
- [Thinking2D](https://bitplane.net/dev/python/oldcad/thinking2d.html), Windows. [Film](https://youtu.be/pawX_s_XZ5s): a pierced tin panel for a pie safe
- [DeltaCad](https://bitplane.net/dev/python/oldcad/deltacad.html), Windows. [Film](https://youtu.be/XYRnHeteWmY): a boat shuttle for a hand loom
- [JustCad](https://bitplane.net/dev/python/oldcad/justcad.html), Windows. [Film](https://youtu.be/ZuSAIxycKJk): a winder for a mason's line
- [SunsetCAD](https://bitplane.net/dev/python/oldcad/sunsetcad.html), Windows 3.1. [Film](https://youtu.be/Tn3WsdcVh68): a drain board for a cider press
- [EasyCAD](https://bitplane.net/dev/python/oldcad/easycad.html), Windows 3.1. [Film](https://youtu.be/m-dNv5JtKKQ): a gasket for a cistern
- [Terrain Tools](https://bitplane.net/dev/python/oldcad/softree-terrain-tools.html), Windows 3.1, for surveying. [Film](https://youtu.be/oPyiCg-VgJg): a ditch beside a farm lane
- [CAD Vantage](https://bitplane.net/dev/python/oldcad/cad-vantage.html), Windows 3.1. [Film](https://youtu.be/XdqcH1w8A2Q): a pocket compass
- [Home Plan Pro](https://bitplane.net/dev/python/oldcad/home-plan-pro.html), Windows. [Film](https://youtu.be/2ZYfomkj8w0): a small cabin
- [DesignCAD 3D MAX](https://bitplane.net/dev/python/oldcad/designcad.html), Windows. [Film](https://youtu.be/VlkwYFlq0cM): a light tower
- [DesignWorkshop Lite](https://bitplane.net/dev/python/oldcad/designworkshop.html), Windows. [Film](https://youtu.be/V8dBmPLzXt4): a bird blind on posts
- [AutoSketch 5.01](https://bitplane.net/dev/python/oldcad/autosketch.html), Windows. [Film](https://youtu.be/faldx2CGGdo): a hanging sign for a harness shop
- [Drafix Windows CAD 1.00](https://bitplane.net/dev/python/oldcad/drafix.html), Windows 2. [Film](https://youtu.be/3AD9FIg71Kc): a mud scraper that lifts out of a doorstep
- [CAD/DRAW](https://bitplane.net/dev/python/oldcad/cad-draw.html), Windows. [Film](https://youtu.be/NH4j5HUI-KE): a dripping faucet, cut open
- [FastCAD 32](https://bitplane.net/dev/python/oldcad/fastcad-32.html), Windows. [Film](https://youtu.be/7Ca58qGflzM): a small orchard for a school
- [TurboCAD 4](https://bitplane.net/dev/python/oldcad/turbocad-4.html), Windows. [Film](https://youtu.be/PW2ZtOWNpQA): a bench around an old tree
- [FloorPlan Plus for Windows 2.0](https://bitplane.net/dev/python/oldcad/floorplan-plus.html), Windows 3.1
- [3D Landscape 1.0](https://bitplane.net/dev/python/oldcad/landscape-3d-btw.html), Windows 3.1
- [Technobox CAD4 bhv Edition 4.1](https://bitplane.net/dev/python/oldcad/technobox-cad4-win.html), Windows 3.1, in German
- [EPANET 2.00.12](https://bitplane.net/dev/python/oldcad/epanet-2.html), Windows
- [SolveSpace 2.0](https://bitplane.net/dev/python/oldcad/solvespace-2.html), Windows
- [Easymodel 2.1](https://bitplane.net/dev/python/oldcad/easymodel.html), Windows
- [Fast Plans 6.1](https://bitplane.net/dev/python/oldcad/fast-plans.html), Windows
- [Sétra Piste 5](https://bitplane.net/dev/python/oldcad/setra-piste.html), Windows, in French
- [Malz++Kassner CAD 4.5 Economy](https://bitplane.net/dev/python/oldcad/malz-kassner-cad-45.html), Windows, in German
- [QCad 1.4.7](https://bitplane.net/dev/python/oldcad/qcad-1.html), Linux
- [Home Design 3D 2.0](https://bitplane.net/dev/python/oldcad/home-design-3d.html), Windows 3.1
- [RoadEng 3.138](https://bitplane.net/dev/python/oldcad/roadeng-early.html), Windows 3.1, for road design
- [Elite Software Drawing Board 6.01](https://bitplane.net/dev/python/oldcad/elite-drawing-board.html), Windows
- [Pythagoras 10.21 demo](https://bitplane.net/dev/python/oldcad/pythagoras-cad.html), Windows, in Spanish
- [AllyCAD 3.6 Freeware](https://bitplane.net/dev/python/oldcad/allycad.html), Windows
- [Inquire Design 2.05](https://bitplane.net/dev/python/oldcad/inquire-design.html), Windows
- [A9CAD 2.2.1](https://bitplane.net/dev/python/oldcad/a9cad.html), Windows
- [Malz++Kassner CAD 5](https://bitplane.net/dev/python/oldcad/malz-kassner-cad-5.html), Windows
- [myHouse 9 demo](https://bitplane.net/dev/python/oldcad/myhouse.html), Windows, in French
- [ProCAD+ 1.08 evaluation copy](https://bitplane.net/dev/python/oldcad/procad-plus.html), RISC OS
- [Sierra LandDesigner 3D 7.0](https://bitplane.net/dev/python/oldcad/sierra-landdesigner.html), Windows
- [CoCreate OneSpace Drafting (ME10) 11.00](https://bitplane.net/dev/python/oldcad/cocreate-drafting.html), Windows
- [MiniCAD 7 demo](https://bitplane.net/dev/python/oldcad/minicad.html), Windows
- [Trimble Terramodel 10.60](https://bitplane.net/dev/python/oldcad/terramodel.html), Windows
- [Anim8or 0.9](https://bitplane.net/dev/python/oldcad/anim8or.html), Windows
- [TigerCad 1.004](https://bitplane.net/dev/python/oldcad/tigercad.html), Windows
- [Active Dimensions 3 v2.2](https://bitplane.net/dev/python/oldcad/active-dimensions-3.html), Windows
- [ArchiCAD 5.0 demo](https://bitplane.net/dev/python/oldcad/archicad-5-demo.html), Windows
- [ArchiCAD 6.0 R2 demo](https://bitplane.net/dev/python/oldcad/archicad-6-demo.html), Windows
- [BobCAD-CAM 16 demo](https://bitplane.net/dev/python/oldcad/bobcad.html), Windows 3.1
- [Madori Windows 1.42](https://bitplane.net/dev/python/oldcad/madori.html), Windows 3.1
- [TechSoft Perspectives demo](https://bitplane.net/dev/python/oldcad/perspectives-acorn.html), Acorn RISC OS
- [RiscCAD Professional 8f demo](https://bitplane.net/dev/python/oldcad/risccad-demo.html), Acorn RISC OS
- [VariCAD 5.1 demo](https://bitplane.net/dev/python/oldcad/varicad-1997-demo.html), Windows
- [VariCAD 6.0 demo](https://bitplane.net/dev/python/oldcad/varicad-1998-demo.html), Windows
- [VariCAD 7.0 demo](https://bitplane.net/dev/python/oldcad/varicad-1999-demo.html), Windows
- [Vector 1.55 demo](https://bitplane.net/dev/python/oldcad/vector-riscos.html), Acorn RISC OS
- [WATT Mechanism Design Tool 0.71 demo](https://bitplane.net/dev/python/oldcad/watt.html), Windows
- [3D Home Architect 1.1](https://bitplane.net/dev/python/oldcad/3d-home-architect.html), Windows 3.1. [Film](https://youtu.be/gq0DYe_DwiY): a summer kitchen
- [FloorPlan 3D](https://bitplane.net/dev/python/oldcad/floorplan-3d.html), Windows. [Film](https://youtu.be/aNSv1XYG7Ik): a bathroom for a wheelchair
- [ArCon+](https://bitplane.net/dev/python/oldcad/arcon.html), Windows. [Film](https://youtu.be/wrbU9-x54cY): a bakery with a flat above
- [OCAD](https://bitplane.net/dev/python/oldcad/ocad.html), Windows. [Film](https://youtu.be/tWQOlhhyFpw): water pipes on a farm
- [VariCAD](https://bitplane.net/dev/python/oldcad/varicad.html), Windows. [Film](https://youtu.be/cB6jvU0GwMw): a hand crank for a well winch
- [SURFCAM](https://bitplane.net/dev/python/oldcad/surfcam.html), Windows. [Film](https://youtu.be/w8w-7WdeeVw): a ship's ventilator cowl
- [MegaCAD Lt](https://bitplane.net/dev/python/oldcad/megacad.html), Windows. [Film](https://youtu.be/GKwH8qj5-yE): a bush for a worn gate hinge
- [MTcad](https://bitplane.net/dev/python/oldcad/mtcad.html), Windows, in Japanese. [Film](https://youtu.be/YbvbGr_k_24): a boot wash for a dairy
- [KOMPAS-3D LT V8](https://bitplane.net/dev/python/oldcad/kompas.html), Windows, in Russian. [Film](https://youtu.be/jeNwwgVHx1M): a corner shoe for a greenhouse
- [freeCAD 1](https://bitplane.net/dev/python/oldcad/freecad-1.html) from 2000, not today's FreeCAD, Windows. [Film](https://youtu.be/O8s4tiRQOk0): a garage door that has to clear a car
- [Isoptikon](https://bitplane.net/dev/python/oldcad/isoptikon.html), Windows. [Film](https://youtu.be/KuJp9fuO8kI): a curved slot in a treadle guard
- [MINOS](https://bitplane.net/dev/python/oldcad/minos.html), Windows. [Film](https://youtu.be/abU8v3Xx9Hc): a new foot for an old shed post
- [FelixCAD 3.1b](https://bitplane.net/dev/python/oldcad/felixcad-31b.html), Windows 95
- [FelixCAD 5 LT](https://bitplane.net/dev/python/oldcad/felixcad.html), Windows. [Film](https://youtu.be/INhLnaFK4Zw): a trough cover in two halves
- [Quilt-Pro 1.0](https://bitplane.net/dev/python/oldcad/quilt-pro.html), Windows 3.1
- [CADTERNS 5.0](https://bitplane.net/dev/python/oldcad/cadterns.html), Windows
- [PCQuilt 1.0 demo](https://bitplane.net/dev/python/oldcad/pc-quilt.html), Windows 3.1
- [Wild Things! 1.0](https://bitplane.net/dev/python/oldcad/wild-things.html), Windows
- [Garment Designer 2.1 demo](https://bitplane.net/dev/python/oldcad/garment-designer.html), Windows
- [PatternMaster Boutique 2.2 demo](https://bitplane.net/dev/python/oldcad/patternmaster-boutique.html), Windows
- [Personal Patterns 4 Deluxe demo](https://bitplane.net/dev/python/oldcad/personal-patterns.html), Windows
- [Dress Shop 4 Lite](https://bitplane.net/dev/python/oldcad/dress-shop-4.html), Windows
- [My Pattern Designer 1.05 demo](https://bitplane.net/dev/python/oldcad/my-pattern-designer.html), Windows
- [Tau Meta Tau Physica](https://bitplane.net/dev/python/oldcad/tmtp.html), Python, for sewing patterns
- [Richpeace Garment CAD 8.0](https://bitplane.net/dev/python/oldcad/richpeace-garment-cad.html), Windows
- [Knitwear Designer](https://bitplane.net/dev/python/oldcad/knitwear-designer-bbc.html), BBC Micro
- [PatternMaker 7.5](https://bitplane.net/dev/python/oldcad/patternmaker.html), Windows. [Film](https://youtu.be/krLrY3s0xHY): a seed pocket for an apron
- [GammaCAD](https://bitplane.net/dev/python/oldcad/gammacad.html), Windows. [Film](https://youtu.be/6FanjAWBDG0): a steam engine
- [Varkon](https://bitplane.net/dev/python/oldcad/varkon.html), Linux. [Film](https://youtu.be/lFJQtL3tFXE): pantry shelves that fit the jars
- [Valentina 0.3.3](https://bitplane.net/dev/python/oldcad/valentina.html), Linux, for sewing patterns. [Film](https://youtu.be/dCDoN4l6dYI): a cover for a sleeve board
- [Sailcut CAD 1.2.4](https://bitplane.net/dev/python/oldcad/sailcut-cad.html), Linux. [Film](https://youtu.be/oKBjipdOUek): the mainsail of a pond skiff
- [CYCAS](https://bitplane.net/dev/python/oldcad/cycas.html), Linux. [Film](https://youtu.be/iB2jnxDNlAU): a lean-to roof over a side door

## Limits

- `Image.save()` can't write these, as the format holds shapes and not pixels.
- X-CAD can save drawings without the lines that it drew. Those have their text in
  Pillow's font, and no symbols or dimensions. Patterned areas are plain in any
  drawing. Whatever's affected is listed in `image.info["missing"]`.
- Damaged drawings raise `oldcad.FormatError`. To see what can be read of one that's
  cut short, use `oldcad.read(path, tolerant=True)`, or set Pillow's
  `ImageFile.LOAD_TRUNCATED_IMAGES`.

What's known about the format is in
[bitplane/formats](https://github.com/bitplane/formats/blob/master/formats/x/x-cad.md).
