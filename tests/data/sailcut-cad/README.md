# Sailcut CAD 1.2.4 test drawings

All specimens came from the Debian i386 build's editor, exporter or Qt print dialog. The design is an original small gaff-headed mainsail. No packaged sample file is included.

## Design and controlled pair

**Small crosscut main** has LOA 4200 mm, fore-triangle I/J 3200/1000 mm, tack at X/Y 1150/350 mm and rake 30 mm. The luff, foot, leech and gaff chords are 3000, 1500, 3300 and 20 mm. Gaff angle is 55°. The corresponding rounds are 12, 15, 25 and 0 mm. Luff and leech maximum rounds are at 45% and 55%. Foot and gaff use their 50% defaults. The bottom/middle/top mould depths are 2/8/5%, the middle profile is at 40% height, and twist and sheeting are 8° and 0°. The middle profile has luff/leech coefficients 3/0.04 and the top 5/0.03. Seam allowance is 12 mm, leech hem 20 mm and other hems 10 mm.

`main.saildef` uses 1100 mm cloth and makes four panels, including a small separate piece at the peak. `main-narrow.saildef` changes only the cloth width to 720 mm and makes five panels. The two native XML files differ by exactly the `clothW` value. Both were opened after restarting Sailcut. The development screenshots show the resulting panel counts.

The rig was made in the Rig viewer with the base definition and its sampled 3D XML. The second copy is named **Offset copy** and translated by X/Y/Z 1700/200/80 mm. The source paths were shortened to portable basenames, then the rig was opened and saved again in Sailcut. The two files remain available by basename for Reload when Sailcut starts in this directory. The rig itself opens with both sets of embedded geometry.

## Inventory and reopen pictures

| File | Exact contents and picture source | Picture |
| --- | --- | --- |
| `main.saildef` | Editable base design and mould. Reopened in Sailcut and switched to development. | Sailcut |
| `main-narrow.saildef` | Editable 720 mm cloth variant. Reopened in Sailcut and switched to development. | Sailcut |
| `main-rig.sailrig` | Two four-panel sail entries with embedded samples and the translation above. Reopened in the Rig viewer. | Sailcut |
| `main-3d.sail3d` | Four 3D panels with four sampled finished sides per panel and no cut contours. Imported into the Rig viewer. | Sailcut |
| `main-3d.txt` | The same four sampled 3D panel outlines, plus text label fields. Parsed and drawn from this file. | Reader |
| `main-3d.dxf` | 208 triangular 3DFACEs in four layers, 52 per panel. Parsed and drawn from this file. | Reader |
| `main-flat.sail3d` | Four flat panels with finished and cut sides in local coordinates. Imported into the Rig viewer, where they overlap. | Sailcut, separated panels |
| `main-flat.txt` | Four flat panels with the same points as the XML, plus label fields. Parsed and drawn from this file. | Reader |
| `main-hand.txt` | Hand-plotting menu output. The same four panel and label records as regular flat TXT, with the blank separators omitted. Parsed and drawn from this file. | Reader |
| `main-flat.sp4` | Four plotter panel records, each with 56 XY points for the draw circuit and 56 for the cut circuit. Parsed and drawn from this file. | Reader |
| `main-flat.dxf` | Eight finished and cut polylines on four layers in the staged development arrangement. Parsed and drawn from this file. | Reader |
| `main-narrow-flat.sail3d` | Five flattened pieces for the 720 mm cloth version, with both sets of sides per piece. Imported into the Rig viewer. | Sailcut, separated panels |
| `main-data.pdf` | Base sail data sheet, one portrait A4 page from **Print → data**. Reopened by Poppler. | Page |
| `main-drawing.pdf` | Base sail projected drawing, one portrait A4 page from **Print → drawing**. Reopened by Poppler. | Page |
| `main-development.ps` | Four landscape A4 pages from **Print → development** on the base sail, with contour drawings and coordinates. Reopened by Ghostscript. | All pages |
| `main-narrow-development.pdf` | Five landscape A4 pages from **Print → development** on the 720 mm variant, with contour drawings and coordinates. Reopened by Poppler. | All pages |

The program can reopen the definitions, rig and panel XML. Its own menus do not read DXF, TXT, SP4 or print files. The images in those rows render the saved files using the included reader or the named document renderer.

## Written by oldcad

`written/lines.sailrig` is a sheet with a box, a line, a circle and a text, as panels with no width.
`written/rig.sailrig` is `main-rig.sailrig` without the second panel of its first sail, with its second sail moved and given
another name, and with two lines for a deck. Sailcut CAD opened both in **View > Rig** and saved them with **File > Save As**
as `lines-kept.sailrig` and `rig-kept.sailrig`, with the same bytes.
