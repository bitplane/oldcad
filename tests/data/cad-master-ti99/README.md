# Cad Master 1.9 test drawings (made in the program; no samples from the disk)

Program by John Miller (freeware, Tigercub Software). Each `NAME.dsk` is a 90K TI disk image holding only the file
`SCREENS`; `NAME.SCREENS` is that file's bytes; `NAME.opened.png` is the drawing loaded again after a restart.
Coordinates are dots, x 0-255, y 0-191. The status line (y 180 and below) is saved as part of every picture.
Bytes 0-9215, which the program never writes, are set to zero in these copies.

| Name | On screen 1 above the status line | Status line in the file |
|---|---|---|
| blank | nothing | scale .25"=2', measure .00 |
| line | one horizontal line, x 127-198, y 95-95 (72 dots) | measure 1.18 |
| line-circle | `line` plus one circle (x 83-171, y 1-82), top cut off by the screen edge, gaps in the sides | measure .00 |
| line-circle-text | `line-circle` plus the text ROOM 1 (x 4-26, y 89-94) | 1.00"=1' |
| line-circle-box | `line-circle` plus one filled box (x 50-91, y 10-115) | 1.00"=1' |
| room | rectangle of four CTRL K lines with two overshooting ends at the top left, a circle, the text ROOM | .25"=1', measure 4.27 |
| ride-on-engine | the drawing of the film, a 3 ft ride-on engine: two wheels (centres 72,128 and 182,128, radius 22), hubs radius 5, filled boxes (frame 46,96-208,103; cab 50,30-100,96 with inverted window 62,40-88,62; roof, front block, smokestack, cap, dome, side rod), CTRL K and CTRL D lines (boiler, cowcatcher), three smoke circles, texts RIDE-ON ENGINE and AXLES 22 IN APART | 1.00"=1', measure 1.83 |
| two-screens | screen 1 as `room`; screen 3 is `room` overlaid with a never-saved screen (vertical stripes every 8 dots). The screen 2 area was never saved and holds 0xE5 disk filler | |

Pairs: line / line-circle (one circle); line-circle / line-circle-text (one text); line-circle / line-circle-box (one box).
