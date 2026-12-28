# Original WinRail 5.0 Demo fixtures

The drawings were made from blank plans in WinRail. Fl-6101 is a stock part from the included H0 library. SHED01 is an original PartComp part. The maker's two example filenames were opened during testing and neither was used as a fixture. The native saves, exports, price and inventory files retain the bytes written by the program. The RAL pictures are from reopened files, and LINEBOX and PRICE were also opened in newly started processes.

## Editable layouts

Coordinates in the descriptions are model-board millimetres, with positive x right and positive y up. WinRail's side ruler shows the corresponding y distance down from the top. The default board is 4000 × 2000 mm. Rendered zoom can differ from the file being illustrated.

| File | Exact contents | Opened picture |
| --- | --- | --- |
| EMPTY.RAL | Empty default board, four default ground corners at z = 0. | Empty board |
| LINE.RAL | One horizontal zero-width black line from (250, −200) to (650, −200). Solder-pad diameter zero and colour name Black. | Line |
| LINEBOX.RAL | LINE plus one closed zero-width, pad-free chain from (250, −350) through (650, −350), (650, −650), (250, −650) and back. The colour name Black labels both objects. | Line and box after restart |
| TRACK.RAL | One 200 mm Fl-6101 straight from (400, −300) to (600, −300), level at z = 0. Both ends open. | One straight |
| JOINED.RAL | TRACK plus a second Fl-6101 attached at (600, −300), ending at (800, −300). The outside ends are open. The centre joint is connected and uninsulated. | Connected pair |
| INSULATE.RAL | JOINED with both rails electrically isolated at the centre joint. It is still a connected pair. | Cross at the isolated joint |
| ISOLA.RAL | The same pair with the first single-rail isolation state. Native right end of the first part and left end of the second carry codes 3 and 2 respectively. | First single-rail mark |
| ISOLB.RAL | The same pair with the other single-rail isolation state. The two joint codes are 2 and 3. | Opposite single-rail mark |
| RAISED.RAL | INSULATE with both straights level at z = 20 mm. | Raised pair with height labels |
| SLOPED.RAL | JOINED with end heights going 0 → 10 → 20 mm. Stock length remains 200 mm per piece. Each plan projection is about 199.749844 mm. | Sloping pair with height labels |
| TERRAIN.RAL | RAISED plus a dark green terrain point at (680, −550), z = 120 mm. The terrain lattice adds one x column and one y row. | Landscape tool view |
| TERR2.RAL | TERRAIN plus a dark red point at (1200, −550), z = 60 mm, on the same y row. The lattice adds an x column. | Two terrain points |
| EASEMENT.RAL | One left-hand flex-track easement from **Spezial → Gleisübergangsbogen**, radius 285 mm, Winkel 15° and Bogen 30°. Origin (468, −473). | Easement |
| SHED.RAL | One placed SHED01 at origin (469, −524), z = 0. The plan symbol is a 160 × 100 mm box with one centre line. The 3D form is a light grey box 80 mm high. Article label SHED01, price 12.50 per package of two. | Shed plan |
| PRICE.RAL | SHED with the price updated via **Preise in Layout übernehmen** from 12.50 to 14.50. Same parts, positions and dimensions. | Reopened parts list |
| SHED3D.RAL | SHED on an 800 × 700 mm board. This only changes the working-area settings for a closer 3D view. | Reopened 3D view |

## LINEBOX graphic and exchange exports

The same RAL is the source of every export. WinRail wrote WMF and EMF after adding its contents to an unnamed plan, so those files have a generic document title in their headers. The usual raster export crop leaves the box's bottom stroke and second label outside the image. PCX is illustrated after reinsertion in WinRail, where the image's independent boundary is also visible. The metafile pictures show the results from LibreOffice Draw, including an oversized clipped label in that renderer. The DXF picture uses conventional DXF layer colours.

| Original output | Reopened with | Picture |
| --- | --- | --- |
| LINEBOX.BMP | Pillow | Bitmap |
| LINEBOX.PCX | WinRail **Bearbeiten → Grafik einfügen** | Paintbrush image in WinRail |
| LINEBOX.JPG | Pillow | JPEG |
| LINEBOX.PNG | Pillow | PNG |
| LINEBOX.WMF | LibreOffice Draw | Windows Metafile |
| LINEBOX.EMF | LibreOffice Draw | Enhanced Metafile |
| LINEBOX.DXF | ezdxf | DXF |

## Library, inventory and print

| File | Contents | Opened picture |
| --- | --- | --- |
| SHED.BDF | Original ASCII component source, one structure SHED01, rectangle with central line, a grey 160 × 100 × 80 mm box, 12.50 price and two pieces per pack. | Source in PartComp |
| SHED.BLB | Part library compiled from SHED.BDF by PCC. Contains just the one shed, in the library Plain structures, version 1. | Library loaded in WinRail |
| BESTAND.DBF | One inventory row for SHED01, description Shed, quantity 3, price 14.50. Created by **Statistik → Bestand editieren**, then reopened after restarting. | Inventory row |
| PRINT.PS | One Letter page at 1:4 of the unlabelled shed plan, printed from an unsaved drawing using **Datei → Drucken** and the Wine PostScript FILE: printer. | Ghostscript render |

The format notes give the matched fields and a read-only RAL inspector. The guide explains how to create these objects in WinRail.

## Farm lane overbridge

OVERPASS.RAL is the plan drawn and saved in the WinRail film. The drawing was reopened in a fresh process of WinRail 5.0 Demo, written by Gunnar Blumert. Turn on layer 001 with **Layer wählen** to see the three notes. The track, ramp and scenery are on layer 000. The plan contains the placed LANE01 component. LANE.BDF and LANE.BLB provide the original PartComp text and compiled one-part library for reuse.

The board is 2400 × 1000 mm, with the railway 450 mm down from its upper edge. Ten Fl-6101 straights form a single joined run, starting at x = 200 mm. The eight approach pieces are 200 mm long each. Their ends rise through 0, 7, 14, 21, 28, 35, 42, 49 and 56 mm, with a horizontal run of about 1599 mm. WinRail generated a ramp with 8 mm additional top width, 45° sides and a −2 mm base from those eight pieces. The two remaining straights are level at 56 mm. The first spans the lane. The scenery origin is (1899, −450) mm in WinRail drawing coordinates.

The model lane is 96 mm wide and the opening between the abutments is 120 mm wide. The bridge deck is 10 mm deep. Its underside is 46 mm above the road and the truck is 42 mm tall, so the nominal headroom is 4 mm. The truck is drawn beside the bridge. The 3D view shows the arrangement and the allowance follows from the model dimensions.

Reopened plan · Reopened 3D view

WinRail wrote six graphics exports from the layout imported into an untitled plan, so the metafile descriptions use the generic document name. The DXF came from the reopened RAL with both layers visible. All seven exports describe the 2D plan. The RAL holds the editable track connections, heights and 3D objects.

| File | Reopened or rendered picture |
| --- | --- |
| OVERPASS.BMP | Bitmap in Pillow |
| OVERPASS.PCX | Packed 24-bit bitmap from the export bytes |
| OVERPASS.JPG | JPEG in Pillow |
| OVERPASS.PNG | PNG in Pillow |
| OVERPASS.WMF | Windows Metafile in LibreOffice Draw |
| OVERPASS.EMF | Enhanced Metafile in LibreOffice Draw |
| OVERPASS.DXF | DXF outline and labels from ezdxf |

WinRail wrote both lines of the clearance note into one DXF group 1 text value. The second physical line breaks the group-code sequence, so ezdxf rejects the original file. The preview was made with the second line represented by a separate TEXT entity in memory. The DXF fixture retains the bytes WinRail wrote.

Pillow and ImageMagick reject WinRail's one-plane, packed 24-bit PCX. WinRail gave an access violation when reinserting this fixture. The preview tool decodes the PCX run-length stream as packed BGR. Its 996 × 289 RGB pixels matched the PNG export exactly.
