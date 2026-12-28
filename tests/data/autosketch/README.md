# AutoSketch 5.01 test drawings

All geometry was drawn in AutoSketch 5.01 (6 February 1998), installed from the March 2000 PC Plus cover disc. The coordinates below are in inches. The drawings use the program's default black, solid pen on layer `1`. The line pair was made by changing just the length field on the Edit Bar from 5 to 6 inches, with the same start point.

| File | Contents and verification |
| --- | --- |
| blank.skf | Empty drawing made with Start Drawing Immediately. Reopened after restart |
| line.skf | One line from (2, 4) to (7, 4). Reopened after restart |
| line-long.skf | The line from (2, 4) to (8, 4). Reopened after restart |
| primitives.skf | The five entities listed below. Reopened after restart |
| primitives.skt | The five entities and the drawing's page settings, created with Organize Templates and the option to retain entities. Opened as a new drawing from the template |
| primitives.cad | The five entities, using Save As → Drafix CAD. Reopened in AutoSketch |
| primitives.por | The five entities in Drafix CAD PORt, with the circle represented as a full-turn arc. Only the filename header line was reduced to its basename. Sanitized file reopened in AutoSketch |
| primitives-r12.dxf | The five entities, with a closed `POLYLINE` and four `VERTEX` records for the rectangle. AutoSketch rejected the file on reimport with `XMFLIB : 7 Invalid message number 305:22`. Reopened with LibreDWG and rendered from its entity data |
| primitives-r14.dxf | The five entities, with a closed lightweight polyline for the rectangle. Reopened in AutoSketch with Inches selected |
| primitives-r14.dwg | The five entities as AutoCAD Release 14 DWG. This edition's Open dialog lacks a DWG filter. Reopened with LibreDWG and rendered from its entity data |
| primitives.dwf | The same drawing exported as WHIP DWF V00.30 from an unnamed drawing loaded from the template. SourceFilename is empty. The drawing uses relative integer geometry and the text is Unicode. Reopened with a fixture-specific WHIP decoder |
| primitives.wmf | A placeable Windows metafile of the five marks. AutoSketch's Open attempt under Wine produced no new drawing window. Reopened with ImageMagick's WMF renderer |
| ring.slb | One symbol named `Ring`: the 0.75-inch-radius circle from the primitives drawing, with its centre as the basepoint. Large preview read from the saved library |

The five entities in the primitives drawing are these.

1. One horizontal line from (2, 4) to (8, 4).
2. One closed rectangular polygon with corners (2, 2), (8, 2), (8, 7) and (2, 7).
3. One circle centred at (5, 5.5) with radius 0.75.
4. One upper semicircular arc centred at (11, 3), with radius 1 and endpoints (10, 3) and (12, 3).
5. The single line of Arial text `TEST 5`, nominal height 0.25, at (10, 6) and zero rotation.

The corpus covers all eight drawing writers listed under Save As, plus the template and symbol library workflows. The tested print-to-file session displayed the file dialog but did not leave plot bytes. HP-GL import, Classic SKD import and database report export remain documented from Help.

The harness shop sign from the AutoSketch film has its own native drawing, template, exchange copies and reopen pictures.
