# TurboCAD 4 test drawings: paper space

Made in the trial edition of TurboCAD v4 for Windows 95, version 4.0 build 35.1 (IMSI, 1997), on 2 January 2027.

## What the program has

**There is no paper space to switch to.** We found no tab, menu entry, property sheet or help topic for one. There is one drawing space. "The Paper" in the help is the print sheet drawn behind it, and the button in the corner of the rulers only changes their units.

**A `.tcw` can still hold objects marked as paper space.** They come from a DXF with paper-space entities (group 67 = 1). In every drawing here that has them, they sit in the same list as the model objects (section 0x0A), with bit 0x40000000 of the object flags (property 0x0E) clear. Section 0x07 is in none of these files. On screen they look like any other object. A viewport doesn't show them.

So the files with paper objects were not drawn with the mouse: we wrote a small DXF of our own (`source/`), opened it in TurboCAD and saved it as `.tcw`. Then TurboCAD exported each `.tcw` as `.dxf`. The viewports were made in TurboCAD.

**Not possible here:** a file saved "while the model was open" (there is nothing to switch), and more than one paper (one bit: an object is model or paper).

## The objects

Inches, 0,0 at the lower left of an 11 x 8.5 page, y up. All black, layer 0, solid.

| Object | Position |
|---|---|
| line A | 1,1 to 4,3 |
| circle | centre 6,5, radius 1.5 |
| line B | 4,7 to 8,7 |
| text | "Paper only", height 0.3, placed at 4,6.5 in the DXF; TurboCAD stores its box as 4,6.4 to 5.711713,6.8 |

## The files

Each `.tcw` has a `.dxf` of the same name, written by TurboCAD.

| File | What is in it, and how it was made | Against | Picture | Opened again |
|---|---|---|---|---|
| model-only | All four in model space. Opened `source/model-only.dxf`, Save As `.tcw` | | pictures/model-only.png | yes |
| paper | Line A and the circle in the model; **line B and the text in paper space** (67 = 1 on the two, `$TILEMODE` 0). Opened `source/paper.dxf`, saved. Positions are as in the DXF | model-only | pictures/paper.png | yes |
| paper-viewport | `paper`, then View > Create View: two clicks at 3.5,7.75 and 8.5,3.25 (pixels 547,166 and 994,569), View Name `win`. Insert > Viewport: two clicks at 8.5,2.75 and 11,0.5 (pixels 994,613 and 1218,815), chose `win`, Go to, Close. The frame shows **the circle only** | paper | pictures/paper-viewport.png | yes |
| model-only-viewport | The same two steps on `model-only`. The frame shows the circle, **line B and the text** | paper-viewport | pictures/model-only-viewport.png | yes |
| paper-mview | `source/paper-mview.dxf`: as `paper.dxf` plus one AutoCAD `VIEWPORT` in paper space (centre 2.5,5, 4 x 3, view centre 4,3.5, view height 6, so half size). TurboCAD makes **no frame**. It moves and shrinks the model objects into place: line A is now 1,3.75 to 2.5,4.75, the circle 3.5,5.75 with radius 0.75. The paper objects stay | paper | pictures/paper-mview.png | yes |

`model-only.png` and `paper.png` are the same picture, as they should be: paper objects look like model objects. There is only one screen, so there is no separate picture of "the model"; a viewport is the only thing that shows the model alone (`paper-viewport.png`).

### The viewport's numbers, as stored

| | x | y |
|---|---|---|
| view `win` (section 0x0B) | 3.500089 to 8.494278 | 3.244457 to 7.747048 |
| frame (object kind 4) | 8.494278 to 10.99696 | 0.4959777 to 2.752859 |

**Scale 0.501** (frame width / view width; the height gives the same), that is 1 to 2. In the picture after the restart, the circle in the frame is centred at 9.74,1.38 and is 1.49 across.

## The DXF exports

Pictures `NAME-dxf.png` are the exports opened again after a restart.

| Export | `$TILEMODE` | Group 67 | Comes back |
|---|---|---|---|
| model-only.dxf | 1 | 0 on all | as it was |
| paper.dxf | 1 | **text 1, line B 0** | looks the same; line B would now be model |
| paper-mview.dxf | 1 | text 1, line B 0 | looks the same |
| model-only-viewport.dxf | 0 | 0 on all; two `VIEWPORT`s with 67 = 1 (the whole page, and the frame) | **only what the frame showed, at half size, where the frame was. No frame** |
| paper-viewport.dxf | 0 | text 1, line B 0; two `VIEWPORT`s | the text stays; line A, the circle and line B are shrunk into the frame's place |

Lines and polylines are written with 67 = 0 even when they are paper objects. Circles, arcs, points and texts keep 67 = 1 (tried with throwaway DXFs).

The AutoCAD viewport of the source is not kept by TurboCAD: none of `paper.tcw`'s or `paper-mview.tcw`'s exports has one.

## Source files

`source/model-only.dxf`, `paper.dxf` and `paper-mview.dxf` are ours, written by `../../notes/psdxf.py` (AutoCAD R12, header and tables taken from one of our own TurboCAD exports).
