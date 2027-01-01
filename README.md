# oldcad

A Python library that reads drawings from old CAD programs, and writes some of them.

| program | files | reads | writes |
|---|---|---|---|
| X-CAD Designer, Professional and 2000, Amiga | `.xdr` | yes, but not models from its 3D programs | no |
| DraftChoice, DOS | `.dch`, `.dcw`, `.sym` | yes | `.dch` |
| AllyCAD 3, Windows | `.drg` | yes, but not from AllyCAD for DOS | `.drg` |
| MiniCAD+ 1.0, Macintosh | `.mcd`, or in MacBinary | yes | yes |
| MacDraft 1.2, Macintosh | `DRWG`, bare or in MacBinary | yes | yes |
| Claris CAD 2, Macintosh | `CAD2` and stationery, bare or in MacBinary | yes | yes |
| Professional Power CADD 6.5, DOS | `.dwg`, `.prt`, `.sym` | yes, but not AutoCAD's `.dwg` | `.dwg`, and changes to a `.sym` |
| FelixCAD 2.1, 3.0 and 5, Windows | `.flx` | yes | `.flx`, as version 3.0 if it's new |
| FastCAD 32 5.16, Windows | `.fcw`, `.fsc`, `.fct` | yes, and files of versions 5.06 and 6 | yes, and it opens in 5.16 |
| EasyCAD 4.50, Windows | `.ecw` | yes, and files of version 4.07 | yes, and it opens in 4.50 |
| MicroCAD 2.0, DOS | `DIAGRAM#.001` and other numbers | yes | yes |
| TurboDraw (EZCAD 2.0), DOS | `.drw` | yes | yes, with areas as lines. Choose the size of the sheet before you load one that isn't on A |
| Micro CADAM Cornerstone 1.3C, DOS | `MC0nnnnn.XXX` | yes | yes, and `microcadam.group.add` puts it in a group, where the program can find it |
| NorthCAD-3D 4.2, DOS | `.n3d` | yes, but not the surfaces of version 8, as no file with any is known | yes, with everything as lines, 3000 at most |
| RiscCAD 8.01, RISC OS | `,020` | yes, and files from before version 8 | yes |
| TigerCad 1.004, Windows | `.tgc` | yes | yes, but its free trial only opens changes to its own drawings |
| Drafix 1, Atari ST | `.dwg`, `.sym` | yes | `.dwg`, and changes to a `.sym` |
| First CADD 1.0, Atari ST | `.dwg`, `.cmp`, `.fnt` | yes, and what its converter makes for the PC | `.dwg`, and changes to the others |
| AutoSketch 2.0, Acorn Archimedes | `,de9` | yes, but not from AutoSketch for DOS | yes |
| AutoSketch 5, Windows | `.skf`, `.skt` | yes | `.skf` |
| MiniDraft 1.10, Atari ST | `.dbd`, `.blk` | yes, but shapes that are mixed with what is behind them are drawn plain | `.dbd`, and changes to a `.blk` |
| MultiCAD 1.30, Atari ST | `.mdf`, `.blk` | yes, with the names of the layers if the `.INF` is beside it or in `INFFILES` | `.mdf`, and changes to a `.blk` |
| PC-Draft-CAD 3.06g, DOS | `.dwg`, `.lib`, `.cav` | yes, but not AutoCAD's `.dwg`. The figures and texts are in its usual unit and font, as the file doesn't say which. A `.cav` doesn't have the points of joined lines | `.dwg` |
| DESI-III 6.03, DOS | `.din` | yes, and older ones, but without the shapes along its special lines. Not the text form, `.asc`, which has the same drawings with the wrong layers | `.din`, with new dimensions as lines and text, and new copies of symbols as loose shapes |
| STudent-CAD2 3.5, Atari ST | `.zei` | yes, but not its own fill picture, which isn't in the file | yes, with areas that aren't boxes or round as many thin boxes |
| CAD project 1.3, Atari ST | `.cad` | yes | yes, in black and white with texts in its two sizes, and it opens in the demo of 1.3, which takes up to 1500 records |
| ST CAD 1.2 by Yaron Kidron, Atari ST | `.cad` | yes, but every arc is an upper half, as the angles aren't in the file | yes, with short lines in place of round shapes, which the program opens with the wrong size |
| SuperCAD, Atari ST | `.zng`, `.bid`, `.smd` | yes, with flood fills as they are in its normal view | `.zng`, and changes to the others |
| T-CAD-Y, Atari ST | `.tex`, `.pex`, `.pol`, `.mat` | yes, as the shapes of what's black, since its drawings are pictures without lines, texts or a scale. TeX's `.tex` is something else | `.tex`, in black and white, `.pex` as its version "part", and changes to a `.pol` |
| ARCADE 1.2, Atari ST | `.zng`, `.bid`, `.smd` | yes, with the layers of a `.zng` from the files beside it or the folder that it names. What's drawn in XOR mode is only see-through | `.bid`, as all the shapes are in those, and changes to a `.smd` |
| ZPCAD 1.00, Atari ST | `.zng` | yes, with what's in its details, as its plots have | yes, with filled areas as hatching |
| Easy-Draw 2.26, Atari ST, and others that save GEM metafiles | `.gem` | yes | yes, for Easy-Draw |
| DeltaCad 2.4, Windows | `.dc`, `.sym` | yes | `.dc`, and changes to a `.sym` |
| Key CAD Complete 6.0, DOS | `.kcf`, `.lib` | yes | `.kcf` |
| JustCad 4.00, Windows | `.jcd`, `.jca`, `.jch`, `.jcm` | yes | `.jcd`, and changes to the others |
| Home Plan Pro 5, Windows | `.pln`, `.clp` | yes, and plans from its older versions. The figures need the `.fg` files of the program beside the drawing | `.pln`, and changes to a `.clp` |
| Home Plan 3.1, DOS | `.pln` | yes | yes, with areas as lines, letters in one size and everything at the nearest inch or more. 999 elements at most |
| ArCon+ 5.0, Windows | `.acp` | yes, with the steps and roofs worked out, but not the program's own doors, windows and furniture, or the roofs of older versions | no, as too little of a project is known to make one |
| FloorPlan 3D 7, Windows | `.bmf` | yes, but not the shapes of cookers, skylights and dormers, or the textures | yes, but a new plan has lines and solids, and no walls |
| FloorPlan Plus 2.0, Windows 3.1 | `.fp2` | yes, but not from the 1992 version, which are `.fpw` | yes, but a new file has no list of walls, doors and floors to draw more with |
| 3D Landscape 1.0, Windows 3.1 | `.lnd` | yes, with plants as circles, as their pictures come with the program, and without the shape of the ground | yes, with lines as edging, areas as the ground with the nearest colour, and texts as notes |
| Jw_cad 2, DOS | `.jwc`, `.jwk` | yes | `.jwc`, and changes to a `.jwk` |
| MTcad 2.22, Windows | `.dra`, `.par` | yes, with what's linked to it if that's in the same folder, but linked pictures are only frames | `.dra`, and changes to a `.par` |
| mCAD 1.2.5, Amiga | `.cad`, and parts without an ending | yes, and the text files that IntroCAD's converter makes, which are the same | yes, with everything as lines |
| Home Builders CAD 2.0, Amiga | `.COORDINATES`, and the `.TEXT`, `.CUSTOM` and `.TYPES` beside it | yes, with plain shapes in place of its own fixtures and windows, which aren't in the file | yes, all four files, with 450 parts at most, curves as lines and black areas as dots |
| MagnifiCAD 1.2, Amiga | `.cd2`, `.symbol` | yes | `.cd2`, with its texts as lines, and changes to a `.symbol` |
| CADintosh 6.1.1, Macintosh | `.cad`, `.bib`, bare or in MacBinary | yes, but not the oldest ones | `.cad`, and changes to a `.bib` |
| VersaCAD 2.1, Macintosh | `2D` drawings, `2DL` libraries and `3D` models, bare or in MacBinary | yes | drawings, and changes to a library |
| TurboCAD 4, Windows | `.tcw`, `.tct` | yes, and much of what versions 3 to 7 save | yes |
| CAD/DRAW 1.11, Windows | `.mpg`, `.tvl` | yes, with the sheet, the unit and the layers if the `.mpi` is beside it | `.mpg` for its default A4 sheet, with texts as lines, and changes to a `.tvl` |
| Easymodel 2.1, Windows | `.emd`, `.obq` | yes, with plain colours in place of the pictures on its faces, which aren't in the file | `.emd`, with lines and texts as thin strips, and changes to an `.obq` |
| DesignWorkshop Lite 1.8, Windows and Macintosh | `.dw` | yes, in 3D, with its saved views. Its materials are only names | yes, with texts as lines |
| CAD Vantage 1.00, Windows 3.1 | `.dwg` | yes, but not AutoCAD's `.dwg` | yes, with areas as lines side by side |
| SunsetCAD 1.00, Windows 3.1 | `.ssd` | yes | yes, with areas as lines side by side, other than round dots |
| Malz++Kassner CAD 4.5, Windows | `.t4g`, `.t4l` | yes | `.t4g`, and changes to a `.t4l` |
| Technobox CAD4 4.1, Windows | `.tcd`, `.tcb` | yes | `.tcd`, and changes to a `.tcb` |
| Visual CADD 2.04 and earlier, Windows | `.vcd`, `.vcs` | yes | yes, and it opens in 2.04 |
| DesignCAD 97 to 3D MAX 12, Windows, and DesignCAD for DOS | `.dcd`, `.dc`, `.dc3`, `.dc2` | yes, but not its paper space, nor most hatches, whose lines aren't in the file | `.dc3` and `.dc2` |
| ProtoCAD 3D 2.0, DOS | `.pcf` | yes, but not the surface of a patch that doesn't have four edges | yes, with areas as outlines and no letters beyond ASCII |
| Thinking2D 3.0, Windows | `.2d` | yes, but not what its fill brush filled, nor the size of texts, which aren't in the file | yes, with texts, and areas that aren't boxes or round, as lines |
| Master CAD 1.00, Atari ST | `.obj`, `.prf` | yes, but not Wavefront's `.obj`. Its texts and dimensions are only lines | `.obj`, with texts and curves as lines, and changes to a `.prf` |
| 3D Studio by Cobra Soft, Amstrad CPC | `.obj`, `.ani` | yes, but not Wavefront's `.obj`. An animation shows its first picture, and the others are hidden | `.obj`, with curves and texts as lines. The program has room for about 80 points and edges |
| EPANET 2.00.12, Windows, for water pipes | `.net`, `.inp`, `.map` | yes, with what's written about each pipe, pump and tank, but not the picture behind a map | `.net` and `.inp`, with lines as pipes between junctions, and texts as labels. All in one colour, with areas as their edges |
| WinRail 5.0, Windows, for model railways | `.ral` | yes, with structures and the ground in 3D, but not the pictures in it | yes, with lines, areas and texts. Tracks stay if they were in the file, and there are no new ones |
| XTrkCad 1.1.2, Windows 3.1, for model railways | `.xtc`, `.xti` | yes, but not its `.xtp` libraries | yes, with lines, arcs and texts, and areas as their edges. Tracks stay if they were in the file, and there are no new ones |
| 3D Home Architect 1.1, Windows 3.1 | `.pl1`, and `.pl0` to `.pl4` for the other floors | yes, as its plan view shows it, but not the sizes that it can write in rooms | yes, with walls, doors, windows and texts. Lines and arcs are furniture, in two colours, with areas as their edges |
| Rad CAD 1.01, DOS | `.cad` | yes, with the other position of whatever moves | yes, all in white, with areas as their edges and texts as lines |
| CAD-M, Commodore 64 | `.seq`, as all three of these are when they're copied from a disk | yes, in 3D | yes, with everything as polygons in 3 colours, 252 at most, and it opens in the program |
| CAD GEM, Commodore 64 | `.seq` | yes, in 3D | yes, with everything as lines in one colour, and it opens in the program if its name on the disk starts with byte 1 |
| Giga-CAD 1.0, Commodore 64 | `.seq`, for `ob.` objects and `ma.` macros, but not those of GIGA-CAD Plus | yes, in 3D | objects, with everything as surfaces in one colour, and changes to a macro. It opens in the program |
| Anim8or 0.9, Windows | `.an8` | yes, the objects in it, but not its figures, sequences and scenes, nor what a skew or curvature modifier does | yes, with solids and areas as meshes, and lines and texts all in black |
| QuikGrid 3.1 and 5.4, Windows, for contour maps | `.qg`, `.grd` | yes, with the contours that it opens with, but not the numbers on them. `oldcad.formats.quikgrid.read` also opens the points in an `.xyz`, which could be from anything | `.qg`, with the heights of a surface or of whatever is on top of a solid, and nothing flat |
| most CAD programs, old and new | `.dxf` | yes, text and binary | as R12 or 2007 |
| web browsers and drawing programs | `.svg` | no | yes |
| 3D viewers and editors | `.glb`, `.gltf` | no | yes |

```python
import oldcad

drawing = oldcad.read("plan.xdr")
print(drawing.sheet.size, drawing.sheet.unit)
for item in drawing.objects:
    print(item.kind, drawing.layers[item.layer].name, item.shapes)
```

Curves stay as curves, text stays as text, and everything has its real coordinates,
in the units that it was drawn in. The shapes are described in `oldcad.model.shapes`, and the
ones with some depth in `oldcad.model.solids`. The tree of objects that they're in is described
in `oldcad.model.drawing`, and `drawing.walk()` follows it and gives every shape that there is
to see, with the copies of symbols where they belong. `item.source` has the program's own
version of an object, for anything that they leave out.

X-CAD also keeps the lines that it drew for each object, which are in `item.drawn`.
That's how text and symbols look right without X-CAD's fonts and symbol files. Use
`item.picture` for whichever is best to draw from: the real shapes when they give the
same picture as those lines, and the lines when they don't.

## Saving

```python
for note in oldcad.write(drawing, "plan.dch"):
    print(note)
```

Old formats can't hold everything, so what they lack is swapped for the nearest thing
that they have, and the notes say what changed. A drawing that's saved in the format that
it came from keeps whatever wasn't changed, byte for byte.

The end of the name says which format to use, and some endings belong to several programs.
Those need the name of the format too, as in `oldcad.write(drawing, "plan.dwg", format="powercadd")`
or `oldcad plan.xdr plan.dwg --format powercadd`.

A DXF is the way into a modern CAD program. It's written as R12, which old and new programs
can open. Ask for 2007 to keep curves, hatches, line weights and exact colours as they are, with
`oldcad.write(drawing, "plan.dxf", version="2007")` or `oldcad plan.xdr plan.dxf --file-version 2007`.
R12 can't say what unit it's in, so its numbers are always millimetres, or inches if the drawing
was in feet or inches.

An SVG is as big as the real thing, or as the sheet if there is one. Each layer is a group with
its name, and text can still be edited. Solids are drawn from the same side as in a picture, with
what's behind them hidden.

A glTF is for looking at models in today's 3D viewers, from `oldcad.write(drawing, "model.glb")` or
`oldcad model.n3d model.glb`. A `.gltf` is the same as text, also in one file. Everything is at its real
size in metres. Solids and filled areas become triangles, and lines, curves and the letters of texts become
thin lines. Layers, symbols and objects keep their names, and copies of a symbol share one mesh. A flat
drawing stands up on a sheet of its paper.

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
open with a longest side of 640 or 2048 pixels. The drawing is in `image.drawing`, and
`image.info["missing"]` lists what isn't in the file, such as fonts and symbols, which have
something plain in their place.

There's a command too. `oldcad plan.xdr plan.png` draws a file, `oldcad plan.xdr plan.dch`
turns it into another kind of drawing, `oldcad --info plan.xdr` says what it is, and `oldcad --help` has its exit codes for use in a script.

X-CAD's drawings look like they do in X-CAD 2000, without the marks that it doesn't print:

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
- [VersaCAD Design 5.3](https://bitplane.net/dev/python/oldcad/versacad.html), DOS. [Film](https://youtu.be/dfVsVktoopc): a face board for an old shop clock
- [Professional Power CADD 6.5](https://bitplane.net/dev/python/oldcad/power-cadd.html), DOS. [Film](https://youtu.be/e8MRYUYtOQk): a hand wheel for an irrigation headgate
- [Key CAD Complete 6.0](https://bitplane.net/dev/python/oldcad/keycad.html), DOS. [Film](https://youtu.be/5WxAqhi_GxQ): a sundial plate
- [TerrainMap 2.0](https://bitplane.net/dev/python/oldcad/terrainmap.html), Windows 95. [Film](https://youtu.be/Cbe8cyqOkgM): a stock tank site on a knoll
- [MicroCAD 2.0](https://bitplane.net/dev/python/oldcad/micro-cad.html), DOS. [Film](https://youtu.be/ALeB7EV9_BI): a rack for stove wood
- [TurboDraw](https://bitplane.net/dev/python/oldcad/turbodraw.html), DOS. [Film](https://youtu.be/1vijqAEjnTg): a hand sled side
- [LayOut 4.0](https://bitplane.net/dev/python/oldcad/layout-dos.html), DOS. [Film](https://youtu.be/qeUZEzKBDf8): a farm shop plan and inventory
- [Home Plan 3.1](https://bitplane.net/dev/python/oldcad/home-plan-dos.html), DOS. [Film](https://youtu.be/tZpPrT0dkaE): a new house for an old river scow
- [AI-CAD 1.13](https://bitplane.net/dev/python/oldcad/ai-cad.html), PC-98 DOS. [Film](https://youtu.be/WPqykDoY0tM): an old mill ring
- [FLASH! CAD 1.8](https://bitplane.net/dev/python/oldcad/flash-cad.html), DOS. [Film](https://youtu.be/saxHftWGixc): a birthday cake
- [Micro CADAM Cornerstone 1.3C](https://bitplane.net/dev/python/oldcad/micro-cadam.html), DOS. [Film](https://youtu.be/IFcA35Kws2k): a gingerbread man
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
- [LandScape 1.0](https://bitplane.net/dev/python/oldcad/landscape-amiga.html), Amiga. [Film](https://youtu.be/BclGhEaOj0w): a front yard
- [PageRender3D 1.0](https://bitplane.net/dev/python/oldcad/pagerender-3d.html), Amiga. [Film](https://youtu.be/upxJvNvE5YE): a concrete flower urn
- [AGeo-CAD 0.78b](https://bitplane.net/dev/python/oldcad/ageo-cad.html), Amiga. [Film](https://youtu.be/_PgCzorsvKo): a knob for a wind charger
- [Real 3D 1.3 demo](https://bitplane.net/dev/python/oldcad/real-3d.html), Amiga. [Film](https://youtu.be/JFux131pXfs): a wooden toy engine
- [Imagine 4.0](https://bitplane.net/dev/python/oldcad/imagine-amiga.html), Amiga. [Film](https://youtu.be/PEqngKi9T38): a pie-contest trophy
- [Draw4D-Pro 1.0](https://bitplane.net/dev/python/oldcad/draw4d-pro.html), Amiga. [Film](https://youtu.be/hDO8zuYdZBo): a toy train engine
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
- [BeckerCAD ST](https://bitplane.net/dev/python/oldcad/beckercad-st.html), Atari ST. [Film](https://youtu.be/2RXwYY3KIHI): a butter print
- [Campus CAD 1.2a](https://bitplane.net/dev/python/oldcad/campus-cad-12es.html), Atari ST, in Spanish and German. [Film](https://youtu.be/l-5c9IH0MTA): a guitar top
- [Campus Draft](https://bitplane.net/dev/python/oldcad/campus-draft-atari.html), Atari ST, in German and French. [Film](https://youtu.be/3TcLZ8g6ku4): a head gate hand wheel
- [Drafix 1.00](https://bitplane.net/dev/python/oldcad/drafix-atari.html), Atari ST. [Film](https://youtu.be/d8RnEPWeYrs): a chain guard for a delivery bicycle
- [MiniDraft 1.10](https://bitplane.net/dev/python/oldcad/minidraft-atari.html), Atari ST. [Film](https://youtu.be/tVHOCoH9RTU): a brick smokehouse front
- [Free_Dee](https://bitplane.net/dev/python/oldcad/free-dee-atari.html), Atari ST. [Film](https://youtu.be/HfGtz-zzwpw): a winding stair for a choir loft
- [MultiCAD 1.30](https://bitplane.net/dev/python/oldcad/multicad-atari.html), Atari ST. [Film](https://youtu.be/zC20DJAwm5s): a feed-store checkerboard
- [T-CAD-Y](https://bitplane.net/dev/python/oldcad/t-cad-y-atari.html), Atari ST. [Film](https://youtu.be/MuRZb3FgsV8): a brick orchard wall with an arched door
- [First CADD 1.0](https://bitplane.net/dev/python/oldcad/first-cadd-atari.html), Atari ST. [Film](https://youtu.be/Xk8_iCO_CkY): a porch rail
- [ARCADE 1.2](https://bitplane.net/dev/python/oldcad/arcade-atari.html), Atari ST, in German. [Film](https://youtu.be/WUtwMtxlCmM): a shop wiring plan
- [Master CAD 1.00](https://bitplane.net/dev/python/oldcad/master-cad.html), Atari ST. [Film](https://youtu.be/PBkhLtAL9qI): a ferry landing shelter
- [3D-Dreh](https://bitplane.net/dev/python/oldcad/cpc-3d-dreh.html), Amstrad CPC, in German. [Film](https://youtu.be/65uhObTyE7c): a bird feeder
- [3D Mini-Painter](https://bitplane.net/dev/python/oldcad/cpc-3d-mini-painter.html), Amstrad CPC, in German. [Film](https://youtu.be/BDx2CEqu6Qc): a pulpit sand glass
- [Model Universe](https://bitplane.net/dev/python/oldcad/cpc-model-universe.html), Amstrad CPC. [Film](https://youtu.be/Z8chuf-5hs4): a bandstand
- [CAD 3D by DIMensionNEW](https://bitplane.net/dev/python/oldcad/cpc-cad-3d.html), Amstrad CPC, in Spanish. [Film](https://youtu.be/cootFMaUyJ4): a chapel steeple
- [Volumes](https://bitplane.net/dev/python/oldcad/cpc-volumes.html), Amstrad CPC 464, in French. [Film](https://youtu.be/yENIOqxKckA): a ninepin
- [Hi-Eddi Plus](https://bitplane.net/dev/python/oldcad/hi-eddi-plus.html), Commodore 64, in German. [Film](https://youtu.be/sP5XrWcpBWo): a garden windmill
- [CAD GEM](https://bitplane.net/dev/python/oldcad/cad-gem-c64.html), Commodore 64. [Film](https://youtu.be/PjgSqolLYyk): a tool tote for fence mending
- [3D Studio by Cobra Soft](https://bitplane.net/dev/python/oldcad/cpc-cobra-3d-studio.html), Amstrad CPC, in French. [Film](https://youtu.be/KpHG_vpgrKU): a two-step plant stand
- [Flexidraw 5.5](https://bitplane.net/dev/python/oldcad/flexidraw-c64.html), Commodore 64. [Film](https://youtu.be/9UXVbfnHUz4): a blueberry sign
- [The CAD System 3.0D](https://bitplane.net/dev/python/oldcad/cad-system-c64.html), Commodore 64. [Film](https://youtu.be/jWBin06OFBA): a barn light switched from two doors
- [Vectoria 3D 1.2](https://bitplane.net/dev/python/oldcad/cpc-vectoria-3d.html), Amstrad CPC 6128, in French. [Film](https://youtu.be/qMlqejvaXns): a birdbath for a potter
- [AMX 3D Zicon 1.1](https://bitplane.net/dev/python/oldcad/cpc-amx-3d-zicon.html), Amstrad CPC. [Film](https://youtu.be/02fLrrjA84E): a rooftop Christmas barn
- [geoPaint 2.0](https://bitplane.net/dev/python/oldcad/geopaint-c64.html), Commodore 64 with GEOS. [Film](https://youtu.be/zz6crEnTOzs): a wanted poster for a raccoon
- [3D Graphics Drawing Board](https://bitplane.net/dev/python/oldcad/3d-graphics-drawing-board-c64.html), Commodore 64. [Film](https://youtu.be/rRUQ2U9TUpE): a roofed yard well
- [CAD 64 by Orpheus](https://bitplane.net/dev/python/oldcad/cad-64-orpheus.html), Commodore 64. [Film](https://youtu.be/w8S0a-mg4Ks): a wedding cake
- [CAD-M](https://bitplane.net/dev/python/oldcad/cad-m-c64.html), Commodore 64. [Film](https://youtu.be/78gudwnDNbA): a water tank on legs
- [DR Draw 1.0.1](https://bitplane.net/dev/python/oldcad/cpc-dr-draw.html), Amstrad CPC 6128. [Film](https://youtu.be/c8gI34LfVTQ): a crop rotation chart
- [C.A.O. (Loriciels)](https://bitplane.net/dev/python/oldcad/cpc-cao-loriciels.html), Amstrad CPC. [Film](https://youtu.be/LYzmtU84ots): a covered firewood rack
- [Giga-CAD 1.0](https://bitplane.net/dev/python/oldcad/giga-cad.html), Commodore 64. [Film](https://youtu.be/glrmtEqBr3U): a rain-gauge funnel
- [GIGA-CAD Plus](https://bitplane.net/dev/python/oldcad/giga-cad-plus.html), Commodore 64. [Film](https://youtu.be/h5veHHZed-E): a water stand for an old dog
- [INPUT-CAD V4](https://bitplane.net/dev/python/oldcad/input-cad-c64.html), Commodore 64. [Film](https://youtu.be/j62tr91a3MA): a coffee line from house to barn
- [CAD System C+4](https://bitplane.net/dev/python/oldcad/cad-system-plus4.html), Commodore Plus/4. [Film](https://youtu.be/841pknyvLiY): a picnic table
- [Cad Master 1.9](https://bitplane.net/dev/python/oldcad/cad-master-ti99.html), TI-99/4A. [Film](https://youtu.be/bCLJU4jujSQ): a ride-on engine drawn around old wheels
- [Design Your Own Home: Interiors](https://bitplane.net/dev/python/oldcad/design-your-own-home-interiors.html), Apple IIGS. [Film](https://youtu.be/Kwhx_ZEHl7o): a parlor for a grand piano
- [Design Your Own Home: Landscape](https://bitplane.net/dev/python/oldcad/design-your-own-home-landscape.html), Apple IIGS. [Film](https://youtu.be/lsYIj6H7OmM): a yard with a new oak
- [Design Your Own Home: Architecture 2.5](https://bitplane.net/dev/python/oldcad/design-your-own-home-architecture.html), Apple IIGS. [Film](https://youtu.be/ecroBs09xxA): a room for a hired man
- [CADPAK-64 version 5](https://bitplane.net/dev/python/oldcad/cadpak-64.html), Commodore 64. [Film](https://youtu.be/7S2CddnMAF0): new braces for a wheel hoe
- [Home Designer 2.4](https://bitplane.net/dev/python/oldcad/home-designer-c128.html), Commodore 128. [Film](https://youtu.be/EcF6-kMwRMk): a privy with a crescent moon
- [Hi Res Architectural Design](https://bitplane.net/dev/python/oldcad/hi-res-architectural-design.html), Apple II. [Film](https://youtu.be/rzDG3121qFg): a pool table in a back room
- [Animasia 3-D 1.1b1](https://bitplane.net/dev/python/oldcad/animasia-3d.html), Apple IIGS. [Film](https://youtu.be/rI1tgrIv0cg): a clock pendulum
- [VU-3D](https://bitplane.net/dev/python/oldcad/zx-vu-3d.html), ZX Spectrum. [Film](https://youtu.be/zDIdUSKSZuA): a porch dinner bell
- [GeoCAD 1.0](https://bitplane.net/dev/python/oldcad/geocad-atari.html), Atari ST, in German, for maps of the Earth. [Film](https://youtu.be/VskH8_IRapI): a map of the north of Ireland
- [Spectrum C.A.D.](https://bitplane.net/dev/python/oldcad/zx-spectrum-cad.html), ZX Spectrum. [Film](https://youtu.be/iXzYhsSw44g): a dog house
- [ZPCAD 1.00](https://bitplane.net/dev/python/oldcad/zpcad-atari.html), Atari ST, in German. [Film](https://youtu.be/frlETo4erTI): a milk-pail yoke
- [Cyber Sculpt 1.0](https://bitplane.net/dev/python/oldcad/cyber-sculpt-atari.html), Atari ST. [Film](https://youtu.be/Pwd0X7CV7VA): a teal decoy
- [ARKEY CAD 1.30 demo](https://bitplane.net/dev/python/oldcad/arkey-atari.html), Atari ST. [Film](https://youtu.be/wtEilvh5CJo): a three-step mounting block
- [DynaCADD 2.04](https://bitplane.net/dev/python/oldcad/dynacadd-atari.html), Atari ST. [Film](https://youtu.be/_ZlZUo4t-Qg): a bell for a ferry landing
- [ESCAD A.63](https://bitplane.net/dev/python/oldcad/escad-atari.html), Atari ST, in German. [Film](https://youtu.be/PRAgdPq0jJ0): a flat key for a pump house
- [GFA-DRAFT plus 1.5E](https://bitplane.net/dev/python/oldcad/gfa-draft-plus-15e.html), Atari ST. [Film](https://youtu.be/p_Rjgxcd7NA): a wheelbarrow
- [Technobox Drafter light 2.0](https://bitplane.net/dev/python/oldcad/technobox-drafter-atari.html), Atari ST, in German. [Film](https://youtu.be/oAyLftnkKdg): a meat chopper plate
- [tbxCAD 2.23 demo](https://bitplane.net/dev/python/oldcad/tbxcad-atari.html), Atari ST. [Film](https://youtu.be/egDHRL6HfkI): a blanket chest key
- [GFA-Draft 2.0 (French)](https://bitplane.net/dev/python/oldcad/gfa-draft-20-fr.html), Atari ST
- [3D-Zeichnen](https://bitplane.net/dev/python/oldcad/3d-zeichnen-atari.html), Atari ST. [Film](https://youtu.be/xCqwK09AI3s): the two marks a boat is rowed home by
- [Athena II 1.80](https://bitplane.net/dev/python/oldcad/athena-ii.html), Atari ST. [Film](https://youtu.be/-5rnuYYp9-A): a trout weather vane
- [CADja 1.2 demo](https://bitplane.net/dev/python/oldcad/cadja-atari.html), Atari ST. [Film](https://youtu.be/B7GjMRcI9Ww): a hayloft door hinge
- [CAD project 1.3 demo](https://bitplane.net/dev/python/oldcad/cad-professional-atari.html), Atari ST. [Film](https://youtu.be/dMOMII_FPAM): a ferry landing marker
- [Perspektive 1.1](https://bitplane.net/dev/python/oldcad/perspektive-pd-atari.html), Atari ST. [Film](https://youtu.be/elNIC-aJpMI): a barn that doesn't hide the henhouse
- [MacDraft 1.2b](https://bitplane.net/dev/python/oldcad/macdraft-1.html), Classic Mac. [Film](https://youtu.be/qDjBoF5uTb4): a parade covered wagon
- [VersaCAD 2.1](https://bitplane.net/dev/python/oldcad/versacad-mac.html), Classic Mac. [Film](https://youtu.be/Z5MmOj0DG8U): a snowshoe
- [MiniCAD+ 1.0](https://bitplane.net/dev/python/oldcad/minicad-mac-1.html), Classic Mac. [Film](https://youtu.be/AaHJCDPu76Q): a mill water wheel
- [L'Architecte (ARCOS)](https://bitplane.net/dev/python/oldcad/architecte-atari.html), Atari ST. [Film](https://youtu.be/Ec6TPkCTHRY): a voting booth
- [JIL2D](https://bitplane.net/dev/python/oldcad/jil2d.html), Atari ST. [Film](https://youtu.be/hHLaEU78WNg): a wrench for a feed grinder
- [ST-CAD](https://bitplane.net/dev/python/oldcad/st-cad.html), Atari ST. [Film](https://youtu.be/vNAE1plgyaU): an oil lantern
- [ST CAD by Yaron Kidron](https://bitplane.net/dev/python/oldcad/st-cad-kidron.html), Atari ST, not the ST-CAD above
- [MaxonCAD 2.5, full version](https://bitplane.net/dev/python/oldcad/maxoncad-full.html), Amiga, in German
- [TopoCal 2.0.48](https://bitplane.net/dev/python/oldcad/topocal.html), Windows, in Spanish
- [Stratos PipeCAD 3.7](https://bitplane.net/dev/python/oldcad/stratos-pipecad.html), Windows
- [STudent-CAD2](https://bitplane.net/dev/python/oldcad/student-cad2.html), Atari ST, in German. [Film](https://youtu.be/EX0D-yDQAxI): tables and chairs for a supper in a hall
- [Cyber Studio CAD-3D 2.02](https://bitplane.net/dev/python/oldcad/cyber-studio-atari.html), Atari ST. [Film](https://youtu.be/cFfheUNaIVo): a three-legged milking stool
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
- [FloorPlan Plus for Windows 2.0](https://bitplane.net/dev/python/oldcad/floorplan-plus.html), Windows 3.1. [Film](https://youtu.be/ltiieOdtalY): a seed packing room
- [3D Landscape 1.0](https://bitplane.net/dev/python/oldcad/landscape-3d-btw.html), Windows 3.1. [Film](https://youtu.be/dQSL9_KIDQ4): a shade tree for the supper table
- [Technobox CAD4 bhv Edition 4.1](https://bitplane.net/dev/python/oldcad/technobox-cad4-win.html), Windows 3.1, in German. [Film](https://youtu.be/wnuXq5DlXSs): a bell crank
- [EPANET 2.00.12](https://bitplane.net/dev/python/oldcad/epanet-2.html), Windows. [Film](https://youtu.be/z13M36YOmKA): a farm's water pipes
- [SolveSpace 2.0](https://bitplane.net/dev/python/oldcad/solvespace-2.html), Windows. [Film](https://youtu.be/5ha8DVeEZxo): a grindstone axle block
- [Easymodel 2.1](https://bitplane.net/dev/python/oldcad/easymodel.html), Windows. [Film](https://youtu.be/B9t4HXKaBdk): a ring stacking toy
- [Fast Plans 6.1](https://bitplane.net/dev/python/oldcad/fast-plans.html), Windows. [Film](https://youtu.be/feBHD5Kt68Y): a bunkhouse for sheep shearers
- [Sétra Piste 5](https://bitplane.net/dev/python/oldcad/setra-piste.html), Windows, in French. [Film](https://youtu.be/0frcDKs0r1U): a farm road with a blind hilltop cut off
- [Malz++Kassner CAD 4.5 Economy](https://bitplane.net/dev/python/oldcad/malz-kassner-cad-45.html), Windows, in German. [Film](https://youtu.be/raW9QM3P7DI): a branding iron for apple crates
- [QCad 1.4.7](https://bitplane.net/dev/python/oldcad/qcad-1.html), Linux. [Film](https://youtu.be/zeMN2jSPQy8): a pair of ice tongs
- [Home Design 3D 2.0](https://bitplane.net/dev/python/oldcad/home-design-3d.html), Windows 3.1. [Film](https://youtu.be/kDZ46FX_F7I): a bicycle repair shed
- [RoadEng 3.138](https://bitplane.net/dev/python/oldcad/roadeng-early.html), Windows 3.1, for road design. [Film](https://youtu.be/Ybb_LMH3Y6A): a culvert under a haul road
- [Elite Software Drawing Board 6.01](https://bitplane.net/dev/python/oldcad/elite-drawing-board.html), Windows. [Film](https://youtu.be/7pVYV8mzqeU): a deer camp duct plan
- [Pythagoras 10.21 demo](https://bitplane.net/dev/python/oldcad/pythagoras-cad.html), Windows, in Spanish. [Film](https://youtu.be/5KF-a1R_s_U): netting for a washed-out bank
- [AllyCAD 3.6 Freeware](https://bitplane.net/dev/python/oldcad/allycad.html), Windows. [Film](https://youtu.be/wwsrkT6UluU): a school bus loop
- [Inquire Design 2.05](https://bitplane.net/dev/python/oldcad/inquire-design.html), Windows. [Film](https://youtu.be/4E3dA93cHPs): a gatepost knob
- [A9CAD 2.2.1](https://bitplane.net/dev/python/oldcad/a9cad.html), Windows. [Film](https://youtu.be/w0FYAwuII8s): a bell rope guide plate
- [Malz++Kassner CAD 5](https://bitplane.net/dev/python/oldcad/malz-kassner-cad-5.html), Windows
- [myHouse 9 demo](https://bitplane.net/dev/python/oldcad/myhouse.html), Windows, in French. [Film](https://youtu.be/sJTnGFYGoWw): a house for a teacher
- [ProCAD+ 1.08 evaluation copy](https://bitplane.net/dev/python/oldcad/procad-plus.html), RISC OS. [Film](https://youtu.be/GtanMRjYFm8): a ball diamond
- [Sierra LandDesigner 3D 7.0](https://bitplane.net/dev/python/oldcad/sierra-landdesigner.html), Windows. [Film](https://youtu.be/GDJhCcw0s-Q): a nursery yard
- [CoCreate OneSpace Drafting (ME10) 11.00](https://bitplane.net/dev/python/oldcad/cocreate-drafting.html), Windows. [Film](https://youtu.be/THedYDqEh9Q): a school bell clapper
- [MiniCAD 7 demo](https://bitplane.net/dev/python/oldcad/minicad.html), Windows. [Film](https://youtu.be/21stt6N_fxM): a school bus shelter
- [Trimble Terramodel 10.60](https://bitplane.net/dev/python/oldcad/terramodel.html), Windows. [Film](https://youtu.be/YqhNl0lU4b4): a gravel stockpile
- [Anim8or 0.9](https://bitplane.net/dev/python/oldcad/anim8or.html), Windows. [Film](https://youtu.be/C4i84p1bWtw): a mailbox flag
- [TigerCad 1.004](https://bitplane.net/dev/python/oldcad/tigercad.html), Windows. [Film](https://youtu.be/oRbTUoxDZaY): a canning funnel shelf
- [Active Dimensions 3 v2.2](https://bitplane.net/dev/python/oldcad/active-dimensions-3.html), Windows. [Film](https://youtu.be/wRPZPcYU43A): a darning mushroom
- [ArchiCAD 5.0 demo](https://bitplane.net/dev/python/oldcad/archicad-5-demo.html), Windows. [Film](https://youtu.be/vF4d5szeKzI): a covered bridge for a hay wagon
- [ArchiCAD 6.0 R2 demo](https://bitplane.net/dev/python/oldcad/archicad-6-demo.html), Windows. [Film](https://youtu.be/ldXQEAFz848): a honey house
- [BobCAD-CAM 16 demo](https://bitplane.net/dev/python/oldcad/bobcad.html), Windows 3.1. [Film](https://youtu.be/W9mtV9MnoDQ): a fish-shaped serving board
- [Madori Windows 1.42](https://bitplane.net/dev/python/oldcad/madori.html), Windows 3.1. [Film](https://youtu.be/tQVLnXcWNJg): a little one-floor house
- [TechSoft Perspectives demo](https://bitplane.net/dev/python/oldcad/perspectives-acorn.html), Acorn RISC OS
- [RiscCAD Professional 8f demo](https://bitplane.net/dev/python/oldcad/risccad-demo.html), Acorn RISC OS. [Film](https://youtu.be/v9BYJH_LTU4): a nine men's morris board
- [VariCAD 5.1 demo](https://bitplane.net/dev/python/oldcad/varicad-1997-demo.html), Windows
- [VariCAD 6.0 demo](https://bitplane.net/dev/python/oldcad/varicad-1998-demo.html), Windows
- [VariCAD 7.0 demo](https://bitplane.net/dev/python/oldcad/varicad-1999-demo.html), Windows. [Film](https://youtu.be/wwSkHIsJkWs): a clothesline pulley
- [Vector 1.55 demo](https://bitplane.net/dev/python/oldcad/vector-riscos.html), Acorn RISC OS. [Film](https://youtu.be/sii3M3Az_us): a sunflower drum head
- [WATT Mechanism Design Tool 0.71 demo](https://bitplane.net/dev/python/oldcad/watt.html), Windows. [Film](https://youtu.be/e2cES4LPnOQ): a linkage to lift a hay rake tooth
- [AutoSketch 2.0](https://bitplane.net/dev/python/oldcad/autosketch-acorn.html), Acorn Archimedes. [Film](https://youtu.be/cehmiEGtJN4): a compass rose
- [hamaPatch 2.9](https://bitplane.net/dev/python/oldcad/hamapatch.html), Windows. [Film](https://youtu.be/pF1C4cDZIC4): a gold mortar and pestle sign
- [Metasequoia LE 2.1a](https://bitplane.net/dev/python/oldcad/metasequoia-le.html), Windows. [Film](https://youtu.be/C7rdgRtJnX8): a wooden owl
- [RiscCAD 8.01](https://bitplane.net/dev/python/oldcad/risccad-8.html), Acorn RISC OS. [Film](https://youtu.be/Zh_w8mYHGLU): a toy passenger coach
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
- [FelixCAD 3.1b](https://bitplane.net/dev/python/oldcad/felixcad-31b.html), Windows 95. [Film](https://youtu.be/vTCTQL1Jiv4): a water wheel
- [FelixCAD 5 LT](https://bitplane.net/dev/python/oldcad/felixcad.html), Windows. [Film](https://youtu.be/INhLnaFK4Zw): a trough cover in two halves
- [Quilt-Pro 1.0](https://bitplane.net/dev/python/oldcad/quilt-pro.html), Windows 3.1. [Film](https://youtu.be/G0dsXNnV9A4): a pinwheel lap quilt
- [CADTERNS 5.0](https://bitplane.net/dev/python/oldcad/cadterns.html), Windows. [Film](https://youtu.be/xSk4BXISQjk): a recital skirt for an organist
- [PCQuilt 1.0 demo](https://bitplane.net/dev/python/oldcad/pc-quilt.html), Windows 3.1. [Film](https://youtu.be/CunadqPTWTs): a wall quilt with nine apples
- [Wild Things! 1.0](https://bitplane.net/dev/python/oldcad/wild-things.html), Windows. [Film](https://youtu.be/1v2yV8_HHHs): a clothesline apron with a bellows pocket
- [Garment Designer 2.1 demo](https://bitplane.net/dev/python/oldcad/garment-designer.html), Windows. [Film](https://youtu.be/R2mPJ_7P6FQ): a pullover for a seed store
- [PatternMaster Boutique 2.2 demo](https://bitplane.net/dev/python/oldcad/patternmaster-boutique.html), Windows. [Film](https://youtu.be/DkRaruMQ2uM): a hooded rain cape
- [Personal Patterns 4 Deluxe demo](https://bitplane.net/dev/python/oldcad/personal-patterns.html), Windows. [Film](https://youtu.be/bqVYsm2z4y4): a potter's work blouse
- [Dress Shop 4 Lite](https://bitplane.net/dev/python/oldcad/dress-shop-4.html), Windows. [Film](https://youtu.be/qkjWH6YOMeU): a market-stall vest
- [My Pattern Designer 1.05 demo](https://bitplane.net/dev/python/oldcad/my-pattern-designer.html), Windows. [Film](https://youtu.be/790FGJxKJbc): a work-trouser fitting pattern
- [Tau Meta Tau Physica](https://bitplane.net/dev/python/oldcad/tmtp.html), Python, for sewing patterns
- [Richpeace Garment CAD 8.0](https://bitplane.net/dev/python/oldcad/richpeace-garment-cad.html), Windows. [Film](https://youtu.be/YRqFE9Aa7fU): a canvas tool roll
- [Knitwear Designer](https://bitplane.net/dev/python/oldcad/knitwear-designer-bbc.html), BBC Micro. [Film](https://youtu.be/wYaI2kAQ80o): a raglan work sweater
- [PatternMaker 7.5](https://bitplane.net/dev/python/oldcad/patternmaker.html), Windows. [Film](https://youtu.be/krLrY3s0xHY): a seed pocket for an apron
- [GammaCAD](https://bitplane.net/dev/python/oldcad/gammacad.html), Windows. [Film](https://youtu.be/6FanjAWBDG0): a steam engine
- [Varkon](https://bitplane.net/dev/python/oldcad/varkon.html), Linux. [Film](https://youtu.be/lFJQtL3tFXE): pantry shelves that fit the jars
- [Valentina 0.3.3](https://bitplane.net/dev/python/oldcad/valentina.html), Linux, for sewing patterns. [Film](https://youtu.be/dCDoN4l6dYI): a cover for a sleeve board
- [Sailcut CAD 1.2.4](https://bitplane.net/dev/python/oldcad/sailcut-cad.html), Linux. [Film](https://youtu.be/oKBjipdOUek): the mainsail of a pond skiff
- [CYCAS](https://bitplane.net/dev/python/oldcad/cycas.html), Linux. [Film](https://youtu.be/iB2jnxDNlAU): a lean-to roof over a side door

## Limits

- `Image.save()` can't write these, as they hold shapes and not pixels.
- X-CAD can save drawings without the lines that it drew. Those have their text in
  Pillow's font, and no symbols or dimensions. Patterned areas are plain in any
  drawing. Whatever's affected is listed in `image.info["missing"]`.
- Damaged drawings raise `oldcad.FormatError`. To see what can be read of one that's
  cut short, use `oldcad.read(path, tolerant=True)`, or set Pillow's
  `ImageFile.LOAD_TRUNCATED_IMAGES`.

What's known about the format is in
[bitplane/formats](https://github.com/bitplane/formats/blob/master/formats/x/x-cad.md).
