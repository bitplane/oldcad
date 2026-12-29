# STudent-CAD2 test drawings, the finer set

Made for this purpose in STudent-CAD2 3.5d (Atari ST, German, by Uwe Gohlke, 1988 to 1990), running in Hatari 2.6.1 under EmuTOS 1.3, black and white. There are no names of ours in them and none of the maker's symbols. The one maker's thing is the program's built-in fill picture in BOXF04 (the screen picture shows it; the file holds only its number).

- One drawing per start of the program, so no setting is carried over from another.
- Positions are x,y in the file's units (0.01 mm by the program's count, at cm and 1/1), y down, zero at the upper left. Raster 10.
- "Line box unused": line type, width and ends are 0. "Line box used": the box Stellen > Linie was confirmed first, which makes them type 1, width 1, ends 3 (flat). Both look the same.
- `screen/NAME.png` is the drawing opened again after a restart, at factor 1.0 (a window of 6180 by 3170). `_page` is the view Zoom > Seite.
- `../notes/tools/student-cad2.py` reads all the `.ZEI` files without a complaint.

## Pairs

Each pair differs only in the bytes named (and, where said, in the ids). Offsets are in the 110-byte record.

| Files | What they hold | The difference |
|---|---|---|
| RNDF00 / RNDF22 | Filled-type rounded rectangle 500,500 to 2500,1700. Filling none / pattern 22 | 53: pattern 0 → 22; 57: filling 0 → 2 |
| ELLF00 / ELLF22 | Filled-type ellipse, centre 1500,1200, radii 1000 by 500 | the same two |
| EPIF00 / EPIF22 | Filled-type slice of an ellipse, centre 2000,1500, radii 1200 by 500, 0 to 90 degrees | the same two |
| CIRC01 / CIRC03 | Circle, centre 1500,1500, radius 800. Line box used. Type 1 / type 3 (dots) | 43 |
| CIRC01 / CIRC05 | The same circle. Width 0.2 / 0.5 mm | 45: 1 → 5 |
| ARCEND / ARCBEG | Arc, centre 2000,2000, radius 1200, 0 to 90 degrees. Arrow set under "Ende" / under "Anfang" | 47 and 49. "Ende" puts the arrow at 90 degrees (top), "Anfang" at 0 degrees (right) |
| LINE01 / LINE02 | Line with an arrow at "Ende". Drawn 1000,1000 → 3000,2000 / drawn 3000,2000 → 1000,1000 | the two points change places (0 to 3 and 60 to 63). The arrow is where the button was let go |
| BOXF01 / BOXF02 | Filled rectangle 1000,1000 to 3000,2000, hatching 1. "Umrandungen an" on / off | 51: 1 → 0 |
| BOXF01 / BOXF04 | The same, with hatching 1 / with the program's own picture | 53: 1 → 39; 57: 3 → 4 |
| MACR00 / MARK01 | Two lines, 1000,1000 to 2000,1000 and 1000,1500 to 2000,1500. Neither marked / the second marked when saved | record 1, 21: 2 → 3. The program draws no frame on loading it |
| MACR00 / MACR01 | The same two lines, loose / in a macro AB | a macro record in front, and bytes 8 to 11 of the lines |
| MACR01 / MACR11 | The macro's name AB / ABCDEFGHIJK (11 letters) | record 0, 24 to 32 |
| MACR01 / MACRHD | The macro shown / hidden (Macro > Unsichtbar). MACRHD's picture is blank, as it should be | 21: macro 2 → **1**, both lines 2 → 0 |
| MACR01 / MACF01 | Saved with Datei > Sichern / with Macro > Sichern after Macro > Alle | same records; MACF01 has the macro last, and marked (status 3) |
| TEXT01 / TEXT02 | "ABC def" at 2000,1500, size 12 / 18 | 107: 12 → 18 |
| TEXT01 / TEXT03 | No style / all six (Fett, Hell, Schräg, Unterstrichen, Breit, Schatten) | 103: 0 → 63 |
| TEXT01 / TEXT05 | No style / Fett and Schräg | 103: 0 → 5 |
| TEXT01 / TEXT09 | Angle 000 / 090 | 100, 101: 0 → 900 |
| BIGX00 / BIGX01 | Rectangle (not filled) 4000,1000 to 6000,2000 / the same after Edit > groß/klein 4.0: 16000,4000 to 24000,8000 | the four positions |
| BIGX00 / BIGX02 | The same after 4.0 and then 1.5. The far x would be 36000; **the file has 8CA0, which the program reads as -29536**: 24000,6000 to -29536,12000. See `screen/BIGX02_page.png` | the four positions |

The ids are the same within each pair, except where records are added (MACR00 / MACR01).

## Single files

| File | What it holds |
|---|---|
| MACR02 | The two lines in a macro INNER, and that in a macro OUTER |
| MACR03 | The two lines in a macro AB, then a circle centre 4000,1500 radius 500 drawn afterwards, outside the macro |
| TEXT40 | 40 letters typed, "123456789A123456789B123456789C123456789D". The file holds 35: "123456789A123456789B123456789C1234D" |
| UMLAUT | "äöü ÄÖÜ ß §" at 2000,1500, size 12. Bytes from 60: 84 94 81 20 8E 99 9A 20 9E 20 DD. Typed on a German keyboard layout |
| FOTO01 | Line box used. Rectangle 500,500 to 2500,1500, circle centre 4000,1500 radius 800, line 1000,2000 to 5000,2500 with an arrow at "Ende" |

## Other formats the program writes

| File | What it is |
|---|---|
| FOTO01.PI3 | Photo, DEGAS, 32,034 bytes |
| FOTO01.DOO | Photo, Doodle, 32,000 bytes |
| FOTO01.NEO | Photo, NEOchrome, 32,128 bytes |
| FOTO01.PRN | Photo, printer, caught in a file: Taxan KP-810 / Epson codes, 257,607 bytes. `printed/FOTO01.png` is drawn from it, the page turned a quarter |

The three pictures hold the same 32,000 bytes of screen after their headers (34 bytes in PI3, 128 in NEO, none in DOO; compared). `printed/FOTO01_screenfile.png` is drawn from them. They are the drawing window without the frame or menu.
