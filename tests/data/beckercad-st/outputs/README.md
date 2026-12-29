# BeckerCAD ST export fixtures

All files here come from one line drawn in BeckerCAD ST US-1.29 on layer 1, from (40.033, 26.689) to (148.896, 103.946) mm on an A4 page, in solid 0.35 mm pen. The CAD fixture was saved, the emulator was restarted with 1.2, and the file was opened there to produce the plotter streams. The native file includes an unused final object slot as discussed in the format notes.

| File | Writer and contents | Reopened display |
| --- | --- | --- |
| OUTLINE.CAD | US-1.29 native CAD, one diagonal vector | Opened in 1.2 |
| OUTLINE.PIC | US-1.29 Save picture, black diagonal after scaling screen selection to the 640 × 400 one-bit raster | Raw bitmap read as PBM |
| HPGL.PLF | 1.2 Plot, HPGL.PLT, File, Trimmed. One diagonal pen-down vector. | Rendered with hp2xx |
| EPSON.PLF | 1.2 Plot, EPSON.PLT, File, Trimmed. One diagonal made by MA and DA commands for the Epson plotter. | Rendered from its move and draw commands |
| GEMFILE.GEM | BC_OUT V 1.4, Print → Metafile, GDOS META.SYS with the filename termination corrected on a private driver copy. One diagonal VDI polyline. | Reopened through the GEM parser |
| FX-PRINT.PRN | BC_OUT V 1.4 with the US-1.29 auxiliary disk's FX-80 GDOS driver. One diagonal rasterized into dot-matrix printer commands. Filename supplied to Hatari's printer capture. | Raster decoded from its ESC/P commands |
| B_OUTPUT.PAR | BC_OUT V 1.4, Parameters → Form length, changed from 11 to 10 inches. Four bytes, ASCII `10` and CRLF. | Reopened setting after cold launch |

See the file and output tests for save, reopen and driver procedures.
