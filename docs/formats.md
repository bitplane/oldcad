# The formats that oldcad reads and writes

The name in the second column is what `--format` and `format=` take, for endings that several programs share.
What doesn't make it through is under each table. [The manuals](programs.md) say how to use the programs.

Some programs don't have letters, filled areas or curves of their own, and get them as lines. A program that has them gets its own.

## Files of today

| program | name | files | reads | writes |
|---|---|---|---|---|
| DXF | `dxf` | `.dxf` | yes | as R12 or 2007 |
| glTF | `gltf` | `.glb`, `.gltf` | no | yes |
| SVG | `svg` | `.svg` | no | yes |

- **DXF.** Reads text and binary files. R12 opens nearly everywhere, and 2007 keeps more. Pictures are links to files beside it, which only 2007 has. Sheets with their windows are read from any version. 2007 keeps all of them, and R12 has room for one. Dimensions are read with what they measure, except VariCAD's, which don't say that in the file and become lines and text.

## Windows

| program | name | files | reads | writes |
|---|---|---|---|---|
| [3D Home Architect 1.1, Windows 3.1](3d-home-architect.md) | `homearchitect` | `.pl1`, and `.pl0` to `.pl4` for the other floors | yes | yes |
| [3D Landscape 1.0, Windows 3.1](landscape-3d-btw.md) | `landscape` | `.lnd` | yes | yes |
| [bCAD 1.00, DOS](bcad.md) | `bcad` | `.bdf`, `.mcr` | yes | yes |
| [CYCAS 2.08, Linux](cycas.md) | `cycas` | no ending | yes | yes |
| [Sierra LandDesigner 3D 7.0, Windows 95](sierra-landdesigner.md) | `landdesigner` | `.3dl` | yes | yes |
| [SolveSpace 2.0, Windows](solvespace-2.md) | `solvespace` | `.slvs` | yes | yes |
| [AllyCAD 3](allycad.md) | `allycad` | `.drg` | yes | `.drg` |
| [Anim8or 0.9](anim8or.md) | `anim8or` | `.an8` | yes | yes |
| [ArCon+ 5.0](arcon.md) | `arcon` | `.acp` | yes | yes |
| [AutoSketch 5](autosketch.md) | `autosketch` | `.skf`, `.skt` | yes | `.skf` |
| [CAD Vantage 1.00, Windows 3.1](cad-vantage.md) | `cadvantage` | `.dwg` | yes | yes |
| [CadStd Lite 3.6 and 3.7](cadstd-lite.md) | `cadstd` | `.cad` | yes | yes |
| [CAD/DRAW 1.11](cad-draw.md) | `caddraw` | `.mpg`, `.tvl` | yes | `.mpg` |
| [DeltaCad 2.4](deltacad.md) | `deltacad` | `.dc`, `.sym` | yes | `.dc` |
| [DesignCAD 97 to 3D MAX 12, and DesignCAD for DOS](designcad.md) | `designcad` | `.dcd`, `.dc`, `.dc3`, `.dc2` | yes | `.dc3` and `.dc2` |
| [DesignWorkshop Lite 1.8, Windows and Macintosh](designworkshop.md) | `designworkshop` | `.dw` | yes | yes |
| [EasyCAD 4.50](easycad.md) | `easycad` | `.ecw` | yes | yes |
| [Easymodel 2.1](easymodel.md) | `easymodel` | `.emd`, `.obq` | yes | `.emd` |
| [EPANET 2.00.12, for water pipes](epanet-2.md) | `epanet` | `.net`, `.inp`, `.map` | yes | `.net` and `.inp` |
| [FastCAD 32 5.16](fastcad-32.md) | `fastcad` | `.fcw`, `.fsc`, `.fct` | yes | yes |
| [FelixCAD 2.1, 3.0 and 5](felixcad.md) | `felixcad` | `.flx` | yes | `.flx` |
| [FloorPlan 3D 7](floorplan-3d.md) | `floorplan3d` | `.bmf` | yes | yes |
| [FloorPlan Plus 2.0, Windows 3.1](floorplan-plus.md) | `floorplanplus` | `.fp2` | yes | yes |
| [Home Plan Pro 5](home-plan-pro.md) | `homeplan` | `.pln`, `.clp` | yes | `.pln` |
| [JustCad 4.00](justcad.md) | `justcad` | `.jcd`, `.jca`, `.jch`, `.jcm` | yes | `.jcd` |
| [Malz++Kassner CAD 4.5](malz-kassner-cad-45.md) | `malzkassner` | `.t4g`, `.t4l` | yes | `.t4g` |
| [MegaCAD Lt 1.5](megacad.md) | `megacad` | `.prt`, `.mac` | yes | `.prt` |
| [Metasequoia LE 2.1](metasequoia-le.md) | `metasequoia` | `.mqo`, `.mqm` | yes | `.mqo` |
| [MTcad 2.22](mtcad.md) | `mtcad` | `.dra`, `.par` | yes | `.dra` |
| [OCAD 6](ocad.md) | `ocad` | `.ocd` | yes | yes |
| [QuikGrid 3.1 and 5.4, for contour maps](quikgrid.md) | `quikgrid` | `.qg`, `.grd` | yes | `.qg` |
| [Sailcut CAD 1.2, for sails](sailcut-cad.md) | `sailcut` | `.saildef`, `.sail3d`, `.sailrig`, `.txt`, `.sp4` | yes | `.sail3d`, `.sailrig` |
| [SunsetCAD 1.00, Windows 3.1](sunsetcad.md) | `sunsetcad` | `.ssd` | yes | yes |
| [Technobox CAD4 4.1](technobox-cad4-win.md) | `technobox` | `.tcd`, `.tcb` | yes | `.tcd` |
| [Thinking2D 3.0](thinking2d.md) | `thinking2d` | `.2d` | yes | yes |
| [TigerCad 1.004](tigercad.md) | `tigercad` | `.tgc` | yes | yes |
| [TurboCAD 4](turbocad-4.md) | `turbocad` | `.tcw`, `.tct` | yes | yes |
| [Visual CADD 2.04 and earlier](visual-cadd.md) | `visualcadd` | `.vcd`, `.vcs` | yes | yes |
| [WinRail 5.0, for model railways](winrail.md) | `winrail` | `.ral` | yes | yes |
| [XTrkCad 1.1.2, Windows 3.1, for model railways](xtrkcad.md) | `xtrkcad` | `.xtc`, `.xti` | yes | yes |

- **bCAD 1.00, DOS.** Reads drawings and macros, but not the files from version 2 and later, which have the same extension. Dimensions are groups of lines and texts, as that's all there is in the file. Colours become the nearest of its 14, widths are thin or thick, other curves become short lines, and it has no letters with accents.
- **3D Home Architect 1.1, Windows 3.1.** Reads it as its plan view shows it, but not the sizes that it can write in rooms. Writes it with walls, windows, texts, and doors that are hinged, sliding, folding or for a garage and open the way they should. A file is one floor, so if several storeys show, the walls of the others are only lines. Lines and arcs are furniture, in two colours, with areas as their edges. New dimensions become its own if the drawing is in inches or feet, the length goes by eighths of an inch and the angle is a multiple of 15°. All of them have numbers of the same height.
- **3D Landscape 1.0, Windows 3.1.** Reads it with plants as circles, as their pictures come with the program, and without the shape of the ground. Writes it with lines as edging, areas as the ground with the nearest colour, and texts as notes.
- **CYCAS 2.08, Linux.** Reads plans and models, but not the textures of its materials, which are only names in the file. Walls keep their doors and windows when they're written, and roofs become solids. Doors open the way they should, but all of them are hinged. There are eight pens and eight types of line, so other lines get the nearest, and materials do too. A dimension with other words stays lines and text, as its own can only have another number with a star.
- **Sierra LandDesigner 3D 7.0, Windows 95.** Reads the Top view, with plants and accessories as plain shapes, as their pictures come with the program, and without the slope of the ground. Writes it with lines as marker lines, walls as stone walls, areas as the paving or pool with the nearest colour, and texts as notes. Circles become lines with many sides. New dimensions become its tape measures if the drawing is in inches or feet and the length is whole inches.
- **SolveSpace 2.0, Windows.** Reads sketches, comments, lengths, diameters and angles, and the finished solid, whose curves have as many corners as the program gave them. Other constraints, such as parallel lines, are only in `source`. Things added to a file go into a new group, and the rest stays as it was. If anything else changes, what held it together is gone. Lengths, diameters and angles of any drawing become its own, which hold on to the lines and circles on their layer, and work out their number. The ones that it couldn't solve for, as others give that size already, only measure. It shows those of one group at a time. Radii and other words stay lines. Solids become the lines along their edges, and texts are in Arial, Times New Roman or Courier New.
- **AllyCAD 3.** Reads it, with its pictures if they're in the same folder, but not from AllyCAD for DOS. Changes keep the pictures that were there, and new ones are frames. New dimensions become its own if they have arrows and letters as tall as most of the others, as a drawing has one size for all.
- **Anim8or 0.9.** Reads the objects in it with the pictures on them, but not its figures, sequences and scenes, nor what a skew or curvature modifier does. Writes it with solids and areas as meshes, and lines and texts all in black.
- **ArCon+ 5.0.** Reads it with the steps and roofs worked out, but not the program's own windows and furniture, or the roofs of older versions. Doors have one plain leaf, open as far as in the file. Writes it with storeys, walls, windows, doors, rooms, simple roofs and dimensions as its own. Windows are all of one plain kind. So are doors, which are a room door from the library that comes with the program, with a single leaf and the right hinge and side, open as far as they were. Without that library there's only a wall. It has nothing that's only a line, so lines are blocks without any width, which look like black lines on the plan, and solids that don't go straight up are only their edges. Texts are level.
- **CAD Vantage 1.00, Windows 3.1.** Reads it, but not AutoCAD's `.dwg`. Writes it.
- **CadStd Lite 3.6 and 3.7.** Reads it, with the radius, diameter and angle dimensions that only the Pro version can draw. Writes it with a colour for each of its 16 layers, so things go on the layer with their colour, and 3.6 shows layers 8 to 15 in white. Filled areas become lines that are close together, and curves that it doesn't have short lines. Texts are in the nearest of its five sizes, or become lines if none is near. New dimensions become its own if they look like most of the others, as a drawing has one look and one number of decimals for all.
- **CAD/DRAW 1.11.** Reads it with the sheet, the unit and the layers if the `.mpi` is beside it. Writes `.mpg` for its default A4 sheet, and changes to a `.tvl`. The program works out its dimensions from the size on the paper, in millimetres. So lengths stay lines and text if the drawing is in another unit or has to be smaller to fit, and angles don't.
- **DeltaCad 2.4.** Writes `.dc`, and changes to a `.sym`. New dimensions become its own if their arrows are as long as most of the others', as a drawing has one size for all.
- **DesignCAD 97 to 3D MAX 12, and DesignCAD for DOS.** Reads it with the sheets of its paper space and what the windows on those show. One in perspective is drawn without it, and one that's turned on its side stays empty. Most hatches are missing, as their lines aren't in the file. Writes only the drawing itself, without the sheets. New dimensions become its own if they say what was measured, as it always works out the number. Others are lines and text.
- **DesignWorkshop Lite 1.8, Windows and Macintosh.** Reads it in 3D, with its saved views. Its materials are only names. Writes it.
- **EasyCAD 4.50.** Reads it, and files of version 4.07. Writes it, and it opens in 4.50. New dimensions become its own if they say what they measure, with words before and after it. Others are lines and text.
- **Easymodel 2.1.** Reads it with the pictures on its faces. Writes `.emd`, with lines and texts as thin strips, and changes to an `.obq`.
- **EPANET 2.00.12, for water pipes.** Reads it with what's written about each pipe, pump and tank, and the picture behind a map if that's in the same folder. Writes `.net` and `.inp`, with lines as pipes between junctions, and texts as labels. All in one colour, with areas as their edges.
- **FastCAD 32 5.16.** Reads it, and files of versions 5.06 and 6, with the pictures that fill areas. The program only finds those by their whole path, or in the folder that it's working in. The sheets for printing are there too, with their scales and named views, if the files that they show are beside it. Writes it, and it opens in 5.16. The sheets stay as they were, but new ones are left out. New dimensions become its own if there's a number in them, and that's always in the middle of the line.
- **FelixCAD 2.1, 3.0 and 5.** Writes `.flx`, as version 3.0 if it's new. New dimensions become its own and keep their looks, until the program draws one again because somebody changed it. It has one layout, so the sheet in front becomes that, with its windows.
- **FloorPlan 3D 7.** Reads it, but not the shapes of cookers, skylights and dormers, or the textures. Writes it with walls, doors and windows, which are plain ones in the right sizes. Doors open the way they should, and can be hinged, sliding, folding or for a garage. Rooms have no floors or ceilings of their own, and everything else is lines and solids. Its dimensions are only ever those of closed walls, so new ones are lines and text.
- **FloorPlan Plus 2.0, Windows 3.1.** Reads it, but not from the 1992 version, which are `.fpw`. Writes it, but a new file has no list of walls, doors and floors to draw more with. New dimensions become its own if the drawing is in inches or feet and the length is a whole number of sixteenths of an inch.
- **Home Plan Pro 5.** Reads it, and plans from its older versions. The figures need the `.fg` files of the program beside the drawing, and pictures need theirs. Writes `.pln`, with only the names of pictures, and changes to a `.clp`. New dimensions become its own if they say a length in whole millimetres, or in inches down to 1/32. The program doesn't look at which of the two a plan is in, so choose Metric Drawing Mode before opening one in millimetres, or the numbers will be wrong.
- **JustCad 4.00.** Writes `.jcd`, and changes to the others. New dimensions become its own, but it has none for a diameter, and it doesn't leave a gap for a text in its line.
- **Malz++Kassner CAD 4.5.** Writes `.t4g`, and changes to a `.t4l`. New dimensions become its own.
- **MegaCAD Lt 1.5.** Reads it, and what older versions saved. Writes `.prt` for 1.5, and changes to a `.mac`. New dimensions become its own. It has 15 colours, 8 widths and a few kinds of dashes, so everything gets the nearest. Filled areas are close lines, long texts are cut up, and a pattern that isn't parallel lines becomes loose lines.
- **Metasequoia LE 2.1.** Reads it with its curved patches, mirrors and lathes made. Blobs are about the right size, and don't flow into each other. Reads the pictures on things, but not the ones that say how see-through or bumpy something is. Writes `.mqo`, with solids and areas as faces, and lines and texts as lines.
- **MTcad 2.22.** Reads it with the drawings, texts and pictures that it's linked to if they're in the same folder. Writes `.dra` with new pictures as frames, and changes to a `.par`.
- **OCAD 6.** Each symbol is a layer. Reads everything but the picture under a map, which is another file. Places are counted from the middle of the paper, and not from the real-world point that a map can have. New maps get a symbol for each look that's on a layer. It draws colour by colour, so a colour that lies both under and over another is in its table twice. Copies of a symbol stay copies if they only have lines and plain areas, and aren't stretched. Dimensions become lines and text, and sizes below 1:1 aren't kept.
- **QuikGrid 3.1 and 5.4, for contour maps.** Reads it with the contours that it opens with. `oldcad.formats.quikgrid.read` also opens the points in an `.xyz`, which could be from anything. Writes `.qg`, with the heights of a surface or of whatever is on top of a solid, and nothing flat.
- **Sailcut CAD 1.2, for sails.** Works out the shape of a sail from its `.saildef`, in one piece and without the seams between its panels. Flat panels are put one above the other, as the file has them all in one place. Writes panels and rigs. Everything but cloth becomes lines, which the program shows in blue.
- **SunsetCAD 1.00, Windows 3.1.** Writes it, with round dots as its own.
- **Technobox CAD4 4.1.** Writes `.tcd`, and changes to a `.tcb`. New dimensions become its own if they have arrows, and not slashes or dots.
- **Thinking2D 3.0.** Reads it, but not what its fill brush filled, nor the size of texts, which aren't in the file. Writes it with texts, and areas that aren't boxes or round, as lines. Lengths and diameters become its measured lines and keep their words, if there's room for its letters, which only have one size. Radii and angles stay lines.
- **TigerCad 1.004.** Writes it, but its free trial only opens changes to its own drawings. New dimensions become its own if they're a number and then words, with one size for all of them. We couldn't open those in the program, so we compared them with the ones in its own files.
- **TurboCAD 4.** Reads it, and much of what versions 3 to 7 save. New dimensions become its own, which it draws again in its own way, with a level text. A dimension with its arrows or ends missing is lines.
- **Visual CADD 2.04 and earlier.** Writes it, and it opens in 2.04. Dimensions become its own, with other words where they have them. The text of a straight one is always in the middle of its line, so one with its text elsewhere is lines and text.
- **WinRail 5.0, for model railways.** Reads it with structures and the ground in 3D. Writes it with lines, areas, texts and pictures, though a turned picture is only a frame. Tracks stay if they were in the file, and there are no new ones. Lengths in millimetres become its dimensions, which work out their own number in letters of one size. They stay lines if those would be much too big, or the drawing has to change its size.
- **XTrkCad 1.1.2, Windows 3.1, for model railways.** Reads it, and the pieces in an `.xtp` library, which are put one above the other. Writes plans with lines, arcs and texts, and areas as their edges. Tracks stay if they were in the plan, and there are no new ones.

## DOS

| program | name | files | reads | writes |
|---|---|---|---|---|
| [CADKEY Light 7](cadkey.md) | `cadkey` | `.prt`, `.ptn` | yes | `.prt` |
| [DESI-III 6.03](desi-iii.md) | `desi` | `.din` | yes | `.din` |
| [DraftChoice](draftchoice.md) | `draftchoice` | `.dch`, `.dcw`, `.sym` | yes | `.dch` |
| [Generic CADD 6.0](generic-cadd.md) | `genericcadd` | `.gcd`, `.cmp`, `.fnt`, `.atb`, `.dwg` | yes | `.gcd` |
| [Home Plan 3.1](home-plan-dos.md) | `homeplandos` | `.pln` | yes | yes |
| [Jw_cad 2](jw-cad.md) | `jwcad` | `.jwc`, `.jwk` | yes | `.jwc` |
| [Key CAD Complete 6.0](keycad.md) | `keycad` | `.kcf`, `.lib` | yes | `.kcf` |
| [Micro CADAM Cornerstone 1.3C](micro-cadam.md) | `microcadam` | `MC0nnnnn.XXX` | yes | yes |
| [MicroCAD 2.0](micro-cad.md) | `microcad` | `DIAGRAM#.001` and other numbers | yes | yes |
| [NorthCAD-3D 4.2](northcad-3d.md) | `northcad` | `.n3d` | yes | yes |
| [PC-Draft-CAD 3.06g](pc-draft-cad.md) | `pcdraftcad` | `.dwg`, `.lib`, `.cav` | yes | `.dwg` |
| [Professional Power CADD 6.5](power-cadd.md) | `powercadd` | `.dwg`, `.prt`, `.sym` | yes | `.dwg` |
| [ProtoCAD 3D 2.0](protocad-3d.md) | `protocad` | `.pcf` | yes | yes |
| [Rad CAD 1.01](rad-cad.md) | `radcad` | `.cad` | yes | yes |
| [T-Square 2.3](t-square.md) | `tsquare` | `.drw`, `.seg` | yes | `.drw` |
| [TurboDraw (EZCAD 2.0)](turbodraw.md) | `turbodraw` | `.drw` | yes | yes |
| [VersaCAD Design 5.3](versacad.md) | `versacad` | `.2d`, `.2dl` | yes | `.2d` |

- **CADKEY Light 7.** Reads it in 3D. Writes it with the 15 colours that the program has for lines, and up to 240 more for areas, which are in pieces with 8 corners at most. Solids become their edges. Anything round or written that slopes gets a view of its own, and the program only shows a text to somebody who looks straight at it. New lengths, radiuses, diameters and angles become its own dimensions, also at a scale.
- **DESI-III 6.03.** Reads it, and older ones, but without the shapes along its special lines. Not the text form, `.asc`, which has the same drawings with the wrong layers. Writes `.din`, with dimensions of any drawing as its own, but one that's measured at an angle of its own, or whose letters are much smaller than its smallest, as lines and text, and new copies of symbols as loose shapes, since the program only imports the first drawing in a file and a symbol is another one.
- **DraftChoice.** Writes `.dch`. It works out the number of a dimension itself, so those with other words are lines and text, and its unit goes after the number.
- **Generic CADD 6.0.** Reads it, and what Landscape by Autodesk saves, as that's a later version of it. An old `.dwg` has texts as single letters, which are put together. Writes `.gcd`, with the letters of new texts in a font of ours that's in the file, up to 255 components, and dimensions as its own, without the sign for a diameter. Names of components and views have up to 8 letters.
- **Key CAD Complete.** Dimensions of any drawing become its own if they're a length or an angle. It works out the number itself and puts the unit after it, so those with other words, or of circles, are lines and text.
- **Home Plan 3.1.** Writes it with letters in one size and everything at the nearest inch or more. 999 elements at most. New dimensions become its own if they're level or upright, and as long as some whole number of dots on the plan.
- **Jw_cad 2.** Writes `.jwc`, and changes to a `.jwk`. Dimensions are loose lines and texts in its files, so they are here too.
- **Micro CADAM Cornerstone 1.3C.** Writes it, and `oldcad.formats.microcadam.group.add` puts it in a group, where the program can find it. New dimensions become its own if they have arrows, and keep their words when somebody moves them there.
- **NorthCAD-3D 4.2.** Reads it, but not the surfaces of version 8, as no file with any is known. Writes it, with 3000 lines at most.
- **MicroCAD 2.0.** It writes how long a line is beside it. So new dimensions become its own if they're straight, say the length in whole units, tenths, feet and inches or sixteenths, and the drawing fits at its real size. Others are lines and text.
- **PC-Draft-CAD 3.06g.** Reads it, but not AutoCAD's `.dwg`. The figures and texts are in its usual unit and font, as the file doesn't say which. A `.cav` doesn't have the points of joined lines. Its dimensions are level or upright and work out their own number, so others stay lines and text: leaning ones, those with other words, and those that aren't a whole number of sixteenths of an inch.
- **Professional Power CADD 6.5.** Reads it, but not AutoCAD's `.dwg`. Writes `.dwg`, and changes to a `.sym`.
- **ProtoCAD 3D 2.0.** Reads it, but not the surface of a patch that doesn't have four edges. Writes it with areas as outlines and no letters beyond ASCII.
- **Rad CAD 1.01.** Reads it with the other position of whatever moves. Writes it all in white, with the edges of areas.
- **T-Square 2.3.** Reads it with its symbols if their files are beside it, or in `SEGMENTS` next to its folder. Writes `.drw`, and changes to a `.seg`. The program only opens drawings with a number for a name that are in its list, so save an empty one there and put the file in its place. Straight dimensions become its own, with its own sizes of arrow. It has 8 colours and no letters beyond ASCII, filled areas are close lines, and symbols from other programs become loose shapes.
- **TurboDraw (EZCAD 2.0).** Writes it. Choose the size of the sheet before you load one that isn't on A.
- **VersaCAD Design 5.3.** Reads its 2D drawings and libraries, but not the 3D ones. Writes `.2d`, and changes to a `.2dl`. New lengths and angles become its own dimensions, whatever they say, and those of circles are lines and text. It has 15 colours and no letters beyond ASCII. It opens 4000 objects and 100 symbols as it comes, and its setup has larger numbers for those.

## Atari ST

| program | name | files | reads | writes |
|---|---|---|---|---|
| [ARCADE 1.2](arcade-atari.md) | `arcade` | `.zng`, `.bid`, `.smd` | yes | `.bid` |
| [BeckerCAD US-1.29](beckercad-st.md) | `beckercad` | `.cad`, `.sym` | yes | `.cad` |
| [CAD-3D 1.0](cad-3d.md) | `cad3d` | `.3d`, `.ani` | yes | `.3d` |
| [Campus CAD 1.2](campus-cad-12es.md), [Campus Draft](campus-draft-atari.md) and [Technobox Drafter light 2.0](technobox-drafter-atari.md) | `campus` | `.cad`, `.dra`, `.tdr`, `.tpl`, `.plt`, `.sym`, `.tsy` | yes | `.cad`, `.dra` and `.tdr` |
| [CAD project 1.3](cad-professional-atari.md) | `cadprofessional` | `.cad` | yes | yes |
| [Drafix 1](drafix-atari.md) | `drafix` | `.dwg`, `.sym` | yes | `.dwg` |
| [DynaCADD 2 for the Atari](dynacadd-atari.md) and [the Amiga](dynacadd-amiga.md) | `dynacadd` | `.def`, `.dpt`, `.prt`, `.fig`, `.dwg` | yes | `.def`, `.dpt` with its `.dwg`, `.prt` and `.fig` |
| [Easy-Draw 2.26, and others that save GEM metafiles](easy-draw-atari.md) | `gem` | `.gem` | yes | yes |
| [First CADD 1.0](first-cadd-atari.md) | `firstcadd` | `.dwg`, `.cmp`, `.fnt` | yes | `.dwg` |
| [GFA-DRAFT plus 3.13](gfa-draft.md), [1.5E](gfa-draft-plus-15e.md) and [GFA-Draft 2.0 in French](gfa-draft-20-fr.md) | `gfadraft` | `.000` to `.009`, `.sym`, none | yes | yes |
| [JIL2D 1b](jil2d.md) | `jil2d` | `.dwg`, `.fig`, `.lib`, `.fnt` | yes | `.dwg` and `.fig` |
| [Master CAD 1.00](master-cad.md) | `mastercad` | `.obj`, `.prf` | yes | `.obj` |
| [MiniDraft 1.10](minidraft-atari.md) | `minidraft` | `.dbd`, `.blk` | yes | `.dbd` |
| [MultiCAD 1.30](multicad-atari.md) | `multicad` | `.mdf`, `.blk` | yes | `.mdf` |
| [ST CAD 1.2 by Yaron Kidron](st-cad-kidron.md) | `stcad` | `.cad` | yes | yes |
| [ST-CAD 1.63 by Matthias Krutz](st-cad.md) | `stcadkrutz` | `.dvg`, `.ptp`, `.sym` | yes | `.dvg` |
| [STudent-CAD2 3.5](student-cad2.md) | `studentcad` | `.zei` | yes | yes |
| [SuperCAD](supercad.md) | `supercad` | `.zng`, `.bid`, `.smd` | yes | `.zng` |
| [T-CAD-Y](t-cad-y-atari.md) | `tcady` | `.tex`, `.pex`, `.pol`, `.mat` | yes | `.tex` |
| [ZPCAD 1.00](zpcad-atari.md) | `zpcad` | `.zng` | yes | yes |

- **ARCADE 1.2.** Reads it with the layers of a `.zng` from the files beside it or the folder that it names. What's drawn in XOR mode is only see-through. Writes `.bid`, as all the shapes are in those, and changes to a `.smd`.
- **BeckerCAD US-1.29.** Numbers in inches, feet and yards are fractions, as the program shows them until it's told not to, since the file doesn't say. Its own feet are 0.07% too long, so a new drawing in feet has the right length and decimals instead. In a new one in inches, dimensions are fractions if all of them can be. Writes in black and white on a sheet that has room, with filled areas as lines close together. Its own dimensions are always 3.5 mm tall with up to three decimals, so those that say anything else become lines and text.
- **CAD-3D 1.0.** Reads it as the camera shows it at first, on white and in the red and blue that the program starts with, as the file doesn't say which two colours they are. An animation only shows its first picture. Writes up to 20 objects made of triangles in 7 shades of each colour, with lines and texts as thin strips. Flat drawings stand up to face the camera.
- **Campus CAD 1.2, Campus Draft and Technobox Drafter light 2.0.** They share one format. Reads their drawings, plot files and libraries. Writes drawings in black with texts in the program's own letters, filled areas as close lines and groups as symbols, or loose for Campus Draft. Colours and widths become the numbers of pens.
- **CAD project 1.3.** Writes it in black and white with texts in its two sizes, and it opens in the demo of 1.3, which takes up to 1500 records.
- **Drafix 1.** Writes `.dwg`, and changes to a `.sym`.
- **DynaCADD 2.** Reads parts of version 2, and not those of 1.5 or the DOS program. A `.DPT` is a sheet, and gets its model from the `.PRT` beside its folder. Letters are its own for `LEROY_R` and another font for most others. Writes an exchange file, which is a whole drawing, or a part's files one by one: `.PRT` for the model and `.DPT` for the sheet, in a folder with the part's name. Dimensions and hatches become groups of lines, as that's all it has. A model gets four views if it has no sheet, and filled areas in it are only their edges. There are 15 colours, and lines are up to three dots wide.
- **Easy-Draw 2.26, and others that save GEM metafiles.** Writes it for Easy-Draw.
- **First CADD 1.0.** Reads it, and what its converter makes for the PC. Writes `.dwg`, and changes to the others.
- **GFA-DRAFT plus 3.13 and 1.5E, and GFA-Draft 2.0.** They share one format, in which a letter is only a letter and a circle is short lines. Reads those as texts, circles and dimensions if they look like ones, with the levels from the files beside it and the sizes of letters from the `.INF`. Writes for 3.13 unless you ask for `1.5` or `2.0`. Sloping texts become lines, filled areas become close lines, and colours go. Drawings with more than one level of their own get a file for each.
- **JIL2D 1b.** Reads everything that it draws, with dimensions just as it draws them. The file only has the names of figures, so they need `STANDARD.LIB`, a library with the drawing's name or the figure's own `.fig` beside it. Without those you only get the arrow. Most files don't say their scale or unit, so they're read as inches at 1:1. Writes those into the file too, as the sizes of texts depend on them. Writes in black with its own letters, which are wide, so those of most texts are smaller. Filled areas become close lines and groups come apart. The shareware opens big drawings but only saves 400 lines. Changes to a library become a drawing.
- **Master CAD 1.00.** Reads it, but not Wavefront's `.obj`. Its texts and dimensions are only lines. Writes `.obj`, and changes to a `.prf`.
- **MiniDraft 1.10.** Reads it, but shapes that are mixed with what is behind them are drawn plain. Writes `.dbd`, and changes to a `.blk`.
- **MultiCAD 1.30.** Reads it with the names of the layers if the `.INF` is beside it or in `INFFILES`. Writes `.mdf`, and changes to a `.blk`.
- **ST CAD 1.2 by Yaron Kidron.** Reads it, but every arc is an upper half, as the angles aren't in the file. Writes it with short lines in place of round shapes, which the program opens with the wrong size.
- **ST-CAD 1.63 by Matthias Krutz.** Reads files from version 0095 of the format on. A line with corners and an area with more than four become groups, and dashes have the program's own lengths. Without a registration the program only opens drawings with up to 200 objects. Changes to a symbol library become a `.dvg`.
- **STudent-CAD2 3.5.** Reads it, but not its own fill picture, which isn't in the file. Writes it with areas that aren't boxes or round as many thin boxes.
- **SuperCAD.** Reads it with flood fills as they are in its normal view. Writes `.zng`, and changes to the others.
- **T-CAD-Y.** Reads it as the shapes of what's black, since its drawings are pictures without lines, texts or a scale. TeX's `.tex` is something else. Writes `.tex`, in black and white, `.pex` as its version "part", and changes to a `.pol`.
- **ZPCAD 1.00.** Reads it with what's in its details, as its plots have. Writes it with filled areas as hatching.

## Amiga

| program | name | files | reads | writes |
|---|---|---|---|---|
| Aegis Draw, [Draw Plus 2.01](aegis-draw-plus.md) and [Draw 2000 1.00](aegis-draw-2000.md) | `aegisdraw` | drawings without an ending, `.part` | yes | yes |
| [CYCAS 1.78](cycas-amiga.md) | `cycasamiga` | `.cyc`, `.sym`, `.part`, and drawings without an ending | yes | `.cyc` |
| [Home Builders CAD 2.0](home-builders-cad.md) | `homebuilders` | `.COORDINATES`, and the `.TEXT`, `.CUSTOM` and `.TYPES` beside it | yes | yes |
| [MagnifiCAD 1.2](magnificad.md) | `magnificad` | `.cd2`, `.symbol` | yes | `.cd2` |
| [MaxonCAD 2.5](maxoncad-full.md) | `maxoncad` | `.mcdraw`, `.mclib`, and those of version 1 | yes | `.mcdraw` |
| [mCAD 1.2.5](mcad-amiga.md) | `mcad` | `.cad`, and parts without an ending | yes | yes |
| [X-CAD Designer, Professional and 2000](x-cad.md) | `xcad` | `.xdr`, `.sym` | yes | `.xdr` |

- **Aegis Draw.** Reads the drawings and parts of all three programs, which share one layout, but not those of version 2 of Draw 2000. Writes drawings for Draw Plus, and changes to one from Draw 2000 stay one of those. A changed `.part` becomes a drawing. It has 16 colours, four widths and nine types of line, curves that aren't its own become short lines, and a part can't be in another part, as Draw Plus crashes then. Only dimensions along what they measure, with the plain length as their number, become its own. The program shows the first 16 layers when it starts, so those get what's visible, and **Display > Layers Shown** has the others.
- **CYCAS 1.78.** Writes `.cyc`, and changes to a `.sym` or `.part`. Every line gets one of its four pens and four types of line, colour fillings become close patterns, and only straight dimensions stay dimensions. New drawings come without its lists of walls, texts and so on, which **Project → Preferences → Load** brings back.
- **Home Builders CAD 2.0.** Reads it with plain shapes in place of its own fixtures and windows, which aren't in the file. Writes all four files, with 450 parts at most, curves as lines and black areas as dots. Hinged doors are its own, with one leaf or two, and other doors and windows are only openings. New dimensions become its own if the drawing is in inches or feet and the length is whole inches.
- **MagnifiCAD 1.2.** Writes `.cd2`, with its texts as lines, as the program can't open its own drawings again with a text in them, and changes to a `.symbol`.
- **MaxonCAD 2.5.** Reads drawings and symbol libraries from versions 1 and 2. Symbols are in files of their own, which it looks for beside the drawing and in the folders below it that the drawing names. Writes `.mcdraw` for version 2, and changes to a library too. Everything gets one of its seven colours, six widths and five types of dashes, areas become close lines, and symbols from other programs become groups. New dimensions become its own, with a number that was in a gap of its line above it. A drawing with more than ten saved views only keeps the first ten.
- **mCAD 1.2.5.** Reads it, and the text files that IntroCAD's converter makes, which are the same. Writes it.
- **X-CAD Designer, Professional and 2000.** Reads it, but not models from its 3D programs. Symbols are in files of their own, which it looks for beside the drawing and in a `symbols` folder there. Writes `.xdr`, and changes to a `.sym`. Each layer has one of 8 colours, patterns become lines across the area, dimensions that say anything but their size become lines and text, and symbols from other programs become loose shapes.

## Macintosh

| program | name | files | reads | writes |
|---|---|---|---|---|
| [CADintosh 6.1.1](cadintosh-classic.md) | `cadintosh` | `.cad`, `.bib`, bare or in MacBinary | yes | `.cad` |
| [Claris CAD 2](claris-cad.md) | `clariscad` | `CAD2` and stationery, bare or in MacBinary | yes | yes |
| [MacDraft 1.2](macdraft-1.md) | `macdraft` | `DRWG`, bare or in MacBinary | yes | yes |
| [MiniCAD+ 1.0](minicad-mac-1.md) | `minicad` | `.mcd`, or in MacBinary | yes | yes |
| [VersaCAD 2.1](versacad-mac.md) | `versacadmac` | `2D` drawings, `2DL` libraries and `3D` models, bare or in MacBinary | yes | `2D` |

- **CADintosh 6.1.1.** Reads it, but not the oldest ones. Writes `.cad`, and changes to a `.bib`. New dimensions become its own if they have arrows, and the text goes along the line. One that's measured at an angle of its own is lines and text.
- **Claris CAD 2.** New dimensions become its own if they have arrows. If you move the text of one, the program lays it out again and works out the number in inches.
- **MacDraft 1.2.** A new dimension becomes its own if it's a straight one that says its length and has room for that in its line. The label is level and has the unit after it. Those in millimetres that aren't whole are lines and text, as the program garbles them.
- **MiniCAD+ 1.0.** Dimensions are loose lines and texts in its files, with a class of their own, so they are here too.
- **VersaCAD 2.1.** Writes 2D drawings, and changes to a library. New lengths and angles become its own dimensions, whatever they say. Those of circles are lines and text, as it has no others.

## Acorn

| program | name | files | reads | writes |
|---|---|---|---|---|
| [AutoSketch 2.0](autosketch-acorn.md) | `autosketch2` | `,de9` | yes | yes |
| [RiscCAD 8.01](risccad-8.md) | `risccad` | `,020` | yes | yes |

- **AutoSketch 2.0.** Reads it, but not from AutoSketch for DOS. New dimensions become its own, but it has none for a radius or diameter.
- **AutoSketch 5.** Writes `.skf`. New dimensions become its own, but not those of a place across or up from another, and of angles over 180°.
- **RiscCAD 8.01.** Reads it, and files from before version 8. New dimensions become its own, but it has none for an angle, and a number has to be a decimal.

## Commodore 64

| program | name | files | reads | writes |
|---|---|---|---|---|
| [CAD GEM](cad-gem-c64.md) | `cadgem` | `.seq` | yes | yes |
| [CAD-M](cad-m-c64.md) | `cadm` | `.seq`, as all three of these are when they're copied from a disk | yes | yes |
| [Giga-CAD 1.0](giga-cad.md) | `gigacad` | `.seq`, for `ob.` objects and `ma.` macros, but not those of GIGA-CAD Plus | yes | objects |

- **CAD GEM.** Reads it in 3D. Writes it with everything as lines in one colour, and it opens in the program if its name on the disk starts with byte 1.
- **CAD-M.** Reads it in 3D. Writes it with everything as polygons in 3 colours, 252 at most, and it opens in the program.
- **Giga-CAD 1.0.** Reads it in 3D. Writes objects, with everything as surfaces in one colour, and changes to a macro. It opens in the program.

## Amstrad CPC

| program | name | files | reads | writes |
|---|---|---|---|---|
| [3D Studio by Cobra Soft](cpc-cobra-3d-studio.md) | `cobra` | `.obj`, `.ani` | yes | `.obj` |

- **3D Studio by Cobra Soft.** Reads it, but not Wavefront's `.obj`. An animation shows its first picture, and the others are hidden. Writes `.obj`, with curves and texts as lines. The program has room for about 80 points and edges.
