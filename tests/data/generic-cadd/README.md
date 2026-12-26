# Generic CADD 6.0 Limited Demo Version plot fixtures

`PLATE.DPF`, `PLATE.DEV` and `PLATE.EPS` were written by the demo from a drawing made in the editor. The outline chain uses absolute points `(0,0)`, `(48,0)`, `(48,15)`, `(32,15)`, `(32,31)`, `(0,31)` and back to `(0,0)`. The holes have centers `(10,9)` and `(23,22)` and radius 3. It was drawn on layer 5 with color 14. No text was added to this drawing. CADD adds its own demo stamp to all three plots.

The output was set to Current view after Zoom All.

| File | Device and port | Content |
| --- | --- | --- |
| `PLATE.DPF` | HP 7475A plotter, Disk file | HP-GL pen paths. The outline and two faceted circles render correctly. |
| `PLATE.DEV` | PostScript, Device file | PostScript with a final `showpage`. Color 14 plots light in the default grayscale mapping. |
| `PLATE.EPS` | PostScript, EPS file | Same marks as the device file. Supply a page when rendering it standalone. |

The three files are unedited outputs. An independent HP-GL pen-move render and Ghostscript rendering of both PostScript files showed the outline, two holes and stamp. PostScript carries a generic title, creator, bounds and DOS date. There are no personal or host names, private paths, serial numbers or embedded fonts in these files.

The demo has no native save fixture. These plots contain page geometry. They cannot restore the original layers, circular entities and editor settings.

The PNGs in `pictures` show the independent render of each plot.

## Retail 6.0.1 drawings

The five-disk commercial edition wrote the following files. All drawing coordinates are absolute, in an English installation with inch database units. The drawings were made in the editor using its supplied resources and then opened from disk in Generic CADD. The pictures show the reopened files fitted to the drawing area. The demo also opened the new ellipse, hatch and two-placement component drawing.

| Drawing | Exact content | Reopened picture |
| --- | --- | --- |
| `LINE.GCD` | A single solid line from (0,0) to (12,4), layer 0, color 11, type 0, width 0. | LINE |
| `LINECOL.GCD` | Same line except color 14. | LINECOL |
| `LINELAY.GCD` | Same line except layer 7. | LINELAY |
| `LINETYPE.GCD` | Same line except dashed line type 2. | LINETYPE |
| `LINEWID.GCD` | Same line except width 3. | LINEWID |
| `LAYVIEW.GCD` | Same geometry and appearance as LINELAY. Layer 7 is named OUTLINE and the fitted view is named OVERALL. | LAYVIEW |
| `POINT.GCD` | One standard point at (1,2), color 11. | POINT |
| `CIRC2.GCD` | Color 11 circle entered as center (5,4) and rim (8,4). | CIRC2 |
| `CIRC3.GCD` | Same circle entered as (8,4), (5,7), (2,4). Its geometry record bytes match CIRC2. | CIRC3 |
| `ARC2.GCD` | Upper semicircle, center (5,4), start (8,4), end near (2,4), color 14. | ARC2 |
| `ARC3.GCD` | Upper semicircle through (8,4), (5,7), (2,4), color 11. | ARC3 |
| `ELLIPSE.GCD` | One true ellipse. Major-axis endpoints (1,4) and (11,4), minor-axis endpoints (6,7) and (6,1), color 11. | ELLIPSE |
| `SPLINE.GCD` | Curve interpolated through (0,0), (3,5), (6,2), (9,4), color 14. | SPLINE |
| `BEZIER.GCD` | One cubic with start (0,0), controls (3,7) and (8,−2), end (12,4), color 14. | BEZIER |
| `RECT.GCD` | Rectangle drawn with RE from (1,1) to (9,6), four separate color 14 lines. | RECT |
| `HATCH.GCD` | Color 11 ANSI31 boundary hatch, scale 1, rotation 0, across (0,0), (10,0), (10,6), (0,6). Contains the hatch and its generated data. | HATCH |
| `FILL.GCD` | Solid color 3 boundary fill from the same four vertices as the hatch. | FILL |
| `TEXT.GCD` | One text line `PANEL A`, MAIN stroke font, height 1, at (0,0), color 11. | TEXT |
| `COMPS.GCD` | PAD is a 3 × 2 rectangle with a radius 0.35 circle centered at local (1,1). Two insertions at (0,0) and (5,0), both unit scale and no rotation. | COMPS |
| `DIMS.GCD` | Line from (0,0) to (9,0) with a 9-inch horizontal linear dimension placed at Y=2. Uses the supplied dimension font. | DIMS |
| `ANG45.GCD` | Lines from (0,0) to (8,0) and (4,4), with a 45-degree angular dimension positioned at (6,2). | ANG45 |
| `RADIAL.GCD` | Circle centered at (5,4) with radius 3. The radial dimension is positioned at (10,5). | RADIAL |
| `DIAMETR.GCD` | Circle centered at (5,4) with radius 3. The diameter dimension is positioned at (10,6). | DIAMETR |
| `TAGPAD.GCD` | Plain 3 × 2 rectangle at the origin, and a 3 × 2 TAGPAD component at (5,0). Its TAG attribute shows label ID and value A17 at (5.5,1). | TAGPAD |
| `ENVIRON.GCD` | Empty drawing template written by `EN`, with current line color 14. The reopened screen shows the settings with zero geometry. | ENVIRON |

## Exchange, libraries and printer output

| File | Check | Picture |
| --- | --- | --- |
| `LINE.DWG` | Level 3 Generic CADD drawing from `SA L`. Reopened with `DL` and the explicit `.DWG` name. | DWG |
| `LINE.DXF` | AutoConvert vector export of the same line. Re-imported through retail `LO X`, placed at default origin and fitted. | DXF |
| `LINE.MCR` | DOS text replay commands from `SB`. Running it in an empty drawing with `LB` recreated the line. | MCR |
| `PAD.CMP` | The PAD definition from COMPS, saved with `SA C`. Imported with `LO C` and placed with `CP`. | CMP |
| `TAG.ATB` | Attribute definition TAG with label ID and default value A17. Loaded through `LO T`. The screenshot shows the load confirmation. | ATB |
| `SIGN.FNT` | Original one-glyph font created with `WT`. A is two strokes, from (0,0) through (0.5,1) to (1,0). The proof is a text line entered using SIGN after clearing the drawing and reselecting the disk font. | FNT |
| `TAGS.ASC` | Attribute export from TAGPAD. It records the component, insertion and scale, attribute name, field and value. | ASCII |
| `TAGROW.WK1` | Retail Lotus row-layout export. It lists the component and attribute, with ID above A17. The preview comes from LibreOffice Calc's import. | WK1 row layout |
| `TAGCOL.WK1` | Retail Lotus column-layout export. It puts TAGPAD, TAG, ID and A17 under separate field headings. The preview comes from LibreOffice Calc's import. | WK1 column layout |
| `LINE.PRF` | The same line printed to disk with the Epson 8-pin high-resolution printer, fitted to the page. Independent ESC/P dot render. | PRF |

## Raster exports

All are unedited `SA I` outputs of the fitted LINE drawing with a white background. The available color choice used for these files was effectively monochrome. The checked retail driver offered the six formats below. It did not expose GX2. The preview decodes each file independently. BMP, TIFF and MSP1 declare more rows than are stored. Their previews preserve the available pixels without filling in the absent rows. All six contain the same 510 dark pixels. See the format notes for details.

| File | Raster format | Opened picture |
| --- | --- | --- |
| `LINE.PCX` | PCX, one bitplane with RLE. | PCX |
| `TIFF.TIF` | TIFF, uncompressed one-bit raster. | TIFF |
| `BMP.BMP` | BMP, one-bit bottom-up raster. | BMP |
| `IMG.IMG` | GEM IMG, one bitplane. | IMG |
| `MSP2.MSP` | Microsoft Paint 2.0, `LinS` signature, row map and RLE. | MSP2 |
| `MSP1.MSP` | Microsoft Paint 1.0, `DanM` signature and raw rows. | MSP1 |
