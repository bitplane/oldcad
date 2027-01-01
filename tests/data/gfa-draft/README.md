# GFA-DRAFT plus 3.13 test drawings

These are original drawings constructed in the Atari program. The numbered files contain geometry. Keep each **.INF** with its same-stem numbered file. The INF files are Atari settings sidecars emitted by the program and contain generic guest paths. Screenshots show the files reopened in the monochrome 640×400 application after an emulator restart.

`fine/` has a second set with smaller drawings, many of them in pairs that differ in one thing; see its README.

| Drawing | Exact contents | Reopened |
| --- | --- | --- |
| BLANK.000 | Empty image. Only the six-byte level header is present. | BLANK |
| LINE.000 | Solid 0.30 mm line from (40,40) to (100,60) mm. | LINE |
| ENDUP.000 | Same line with its end moved to (100,80) mm. Only the final two bytes change. | ENDUP |
| THICK.000 | Same endpoints as LINE, with thickness set to 0.60 mm. Only the draw opcode changes. The stock screen view draws both as hairlines. | THICK |
| CORNER.000 | LINE with a second segment continuing from (100,60) to (45,100) mm. | CORNER |
| RECT.000 | Closed, solid rectangle with corners (35,45), (115,45), (115,90) and (35,90) mm. | RECT |
| RING.000 | Radius 25 mm circle centred at (70,75) mm with the default centre marker. The native file has 36 chords. | RING |
| LABEL.000 | Lowercase **cad 313** in internal character set 1, baseline Y = 74.5 mm, with leading glyph at X = 53 mm. | LABEL |
| STACK.000 + STACK.001 | The rectangle from RECT in slot 1 and the solid segment from LINE in slot 2. Open STACK.000 and use **Show all levels**. Both file assignments are in STACK.INF. | Both levels reopened |
| RECT2.SYM | The same 80×45 mm rectangle as RECT captured as a symbol. The lower-left point is (11.5,9.5) mm from the capture origin. | RECT2 |
| CMDLINE.MAC | Command line saved by the app with Ctrl+S. Replaying it in an empty image with Ctrl+L produces LINE. The lower-case command text ends in CRLF. | Macro replay |
| RECT.PLT | HP 7475 HPGL output of RECT at zoom 1.000. Pen 1, with coordinates (1400,1800) to (4600,3600) in 0.025 mm plotter units. | HPGL rendered with hp2xx |
| RECT.PRN | Epson bit-image command stream from RECT at zoom 1.000, in the utility's Landscape setting. The preview is cropped to the ink and accounts for different horizontal and vertical dot pitches. | Epson raster |
| RECT.GEM | GEM metafile from the June 1992 META utility and Atari GDOS 1.0. Four VDI polylines form the same rectangle, spanning (840,1080) to (2760,2160) in metafile units. | GEM polylines rendered from the file |

The controlled line, corner and rectangle positions were entered with **MA** and **DA** commands, **TH** changed the pen width, and **CI** made the circle. The label was typed directly in **EDIT** with font 1 selected. The symbol was written with **Symbols → Store symbol** with the rectangle enclosed in the dotted selection window. To reopen it, select **Symbols → Load symbol** in an empty drawing and place the preview.
