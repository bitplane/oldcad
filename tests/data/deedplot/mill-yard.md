# The mill-yard fence in DeedPlot 0.53

These two drawings were entered in DeedPlot through **S** and saved with
**W** for the film. They use the same fictional mill yard, with zero
declination, clockwise azimuths from north, and distances in US survey
feet. The note **Mill yard fence** and the six station remarks are stored
in each file.

| Call | Direction entered | Feet in MILLGAP | Feet in MILLYARD | Remark |
| --- | --- | ---: | ---: | --- |
| Origin 00 | | | | Gate post |
| 00 to 01 | `90` | 240 | 240 | South fence |
| 01 to 02 | `0` | 120 | 120 | East fence |
| 02 to 03 | `N 36/52/11 W` | 100 | 100 | Stone wall |
| 03 to 04 | `270` | 180 | 180 | North fence |
| 04 to 05 | `180` | 180 | 200 | Back to gate |

- MILLGAP.PLT stops about 20 feet north of the gatepost.
  DeedPlot reports 2.4% misclosure over 820 feet. Reopened map
- MILLYARD.PLT returns within 0.001 foot of the gatepost.
  DeedPlot reports 0.0% misclosure over 840 feet and 1.05 acres. The
  saved positions are those computed from the entered calls before the
  in-memory direction adjustment for the area calculation. Reopened map

The maps above are DeedPlot's own screen output after reopening the files
with **R**. They include the program's registration notice. The PLTs
retain the original DOS text bytes, including the program's fictitious
default name.

All three print jobs were captured on LPT1 from the reopened
`MILLYARD.PLT`, using DeedPlot's generic 9-pin driver. The pictures below
are rendered from those same spool files.

| File | Contents | Picture |
| --- | --- | --- |
| MILLYARD-CALLS.PRN | Original direction strings and distances, numeric courses, station names, and remarks. Printed with **D**. | Call report |
| MILLYARD-COORDS.PRN | Northings and eastings in feet, and remarks for all six stations. Printed with **L**. | Coordinate report |
| MILLYARD-MAP.PRN | Epson-style eight-dot raster bands. DeedPlot rotates the plot on the page and includes its registration notice and worm graphic in the print job. Printed with **M** at 40 feet per inch. | Printer raster |
