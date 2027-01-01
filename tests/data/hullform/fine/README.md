# One of each: hulls from Hullform 3.28A for DOS (Blue Peter Marine Systems, P.J. Rye, 1990)

Made by typing numbers and menu choices into the program in DOSBox-X. All the hulls are our own. This goes with the first set in `../../../testdata`.

- `NAME.HUD`: the hull, as the program saved it. Layout in `../../notes/format.md`, reader `../../notes/hud.py`.
- `NAME.OFF`: the program's section offsets of the reopened file: points along each section, **heights upward**, positions measured from the first section. It is a second opinion on every number. The first point marked k is the point of hull line k.
- `NAME.PLT`: the three views in HPGL, 3 waterlines, 2 buttock lines.
- `NAME.WL` (BASE, FAIR, CHINE): waterline offsets, 0.05 m apart from height 0.
- `pictures/NAME.png`: plan, side and end view on the screen, after a restart.

Heights below are upward, as typed. **The file stores them downward.** "(a, b)" is distance out and height. The first section is the stem seen from the side: its distances run forward. Lengths are metres, except in FEET.

**Opened again:** every file was opened in a freshly started program, saved again and compared byte for byte. All are identical except OVERFLOW (see its row). EMPTY was compared the same way.

| File | Against | What is in it | Also |
|---|---|---|---|
| `BASE.HUD` | - | The base: 3 lines, stem of zeros at -0.001, sections at 0, 2, 4. Each: line 1 at 0.5 out, 0.3 up; line 2 at 0.4, -0.1; keel 0, -0.2. Side controls 0, vertical 1 (line 1: 0, 0) | OFF, PLT, WL |
| `EMPTY.HUD` | BASE | Delete current hull, then saved: the first line only, no sections. Opens as "no hull defined" (picture is the main menu) | - |
| `OUTPT.HUD` | BASE | Section at 2, line 2: distance out 0.45 instead of 0.4 | OFF, PLT |
| `UPPT.HUD` | BASE | Section at 2, line 2: height -0.15 instead of -0.1 | OFF, PLT |
| `SECTPOS.HUD` | BASE | The section at 2 moved to 2.5 | OFF, PLT |
| `SC02.HUD` | BASE | Section at 2, line 2: side control 0.2 | OFF, PLT |
| `SCNEG.HUD` | BASE | The same, side control -0.2 | OFF, PLT |
| `VC05.HUD` | BASE | Section at 2, line 2: vertical control 0.5 | OFF, PLT |
| `VC00.HUD` | BASE | The same, 0 | OFF, PLT |
| `VC01.HUD` | BASE | The same, 0.1 | OFF, PLT |
| `VC2.HUD` | BASE | The same, 2 | OFF, PLT |
| `VCNEG.HUD` | BASE | The same, -0.2 | OFF, PLT |
| `TOPCTL.HUD` | BASE | Section at 2, line 1 (top edge): controls 0.3 and 0.7. Stored, but nothing uses them | OFF, PLT |
| `KEELOUT.HUD` | BASE | Section at 2, keel (line 3) 0.1 out from the middle | OFF, PLT |
| `KEELNEG.HUD` | BASE | The same, -0.1 (across the middle) | OFF, PLT |
| `TUMBLE.HUD` | BASE | Section at 2, top edge 0.3 out: narrower than the corner below it | OFF, PLT |
| `STEMFWD.HUD` | BASE | Stem (first section), line 1: 0.5 forward | OFF, PLT |
| `STEMFULL.HUD` | BASE | Stem: 0.6, 0.3, 0 forward; vertical controls 0.5 (line 2), side 0.1 and vertical 0.4 (keel) | OFF, PLT |
| `NEGPOS.HUD` | BASE | All positions 4 less: -4.001, -4, -2, 0 | OFF, PLT |
| `DEC4.HUD` | BASE | Four decimals: positions -0.0012, 0, 1.2345, 3.9999; line 1 0.5678, 0.3456; line 2 0.4321, -0.1234, controls 0.0123, 0.9876; keel -0.2345, vertical control 0.5432 | OFF, PLT |
| `BIG.HUD` | BASE | Everything x100 (400 m long, 100 m wide; stem stays at -0.001) | OFF, PLT |
| `TINY.HUD` | BASE | Everything x0.01 (4 cm long; stem at -0.001). Drawing or plotting the three views crashes the program (divide by 0): the picture is the side view alone, and there is no PLT | OFF |
| `ALLDRY.HUD` | BASE | All heights 0.5 higher: the whole hull above height 0 | OFF, PLT |
| `ALLWET.HUD` | BASE | All heights 0.5 lower: the whole hull below height 0 | OFF, PLT |
| `WEIGHT.HUD` | BASE | Weight 750 kg typed (calculations, 3). Only the first line differs | OFF, PLT |
| `LCG.HUD` | BASE | Centre of mass 1.7 m along typed (4) | OFF, PLT |
| `VCG.HUD` | BASE | Centre of mass 0.12 m up typed (5); stored as -.120 | OFF, PLT |
| `CALC.HUD` | BASE | "Find hull state given above waterline" (8) with the waterline as it was on opening (0.05 m up): 679.1 kg, LCG 2.000 written into the file | OFF, PLT |
| `CALCWL10.HUD` | CALC | The same with the waterline set to 0.1 m: 861.1 kg | OFF, PLT |
| `FAIR.HUD` | - | A round-bilged 3 m boat, the second base. Stem at 0: (0.3, 0.55), (0.15, 0.15, vc 0.5), keel (0, -0.05, vc 0.5). At 1: (0.5, 0.45), (0.4, 0.05), (0, -0.1); at 2: (0.6, 0.4), (0.5, 0), (0, -0.15); at 3: (0.45, 0.45), (0.35, 0.1), (0, 0). After the stem, line 2 has vc 0.5 and the keel 0.1 | OFF, PLT, WL |
| `FEET.HUD` | FAIR | FAIR after Rescale, 4 (to ft and lb): every length x3.28084, unit code 3 | OFF, PLT |
| `LENX2.HUD` | FAIR | Rescale, 3 (lengths) x2: positions and the stem's forward distances doubled | OFF, PLT |
| `WIDX15.HUD` | FAIR | Rescale, 2 (widths) x1.5: distances out x1.5, except on the stem | OFF, PLT |
| `HGTX15.HUD` | FAIR | Rescale, 1 (heights) x1.5 | OFF, PLT |
| `LINE2.HUD` | FAIR | Line 2 deleted: 2 lines | OFF, PLT |
| `LINE4.HUD` | FAIR | One line added between 1 and 2, where the program put it: 4 lines | OFF, PLT |
| `LINE6.HUD` | FAIR | Three lines added there: 6 lines, the most | OFF, PLT |
| `SECADD.HUD` | FAIR | A section added at 1.5, as the program guessed it (Q, then Y) | OFF, PLT |
| `SECDEL.HUD` | FAIR | The section at 2 deleted | OFF, PLT |
| `STEMLIN2.HUD` | FAIR | Alter line to which stem fits: 2. Only the third number of the first line differs | OFF, PLT |
| `CHINE.HUD` | - | 4 lines, hard chines (vertical controls 1). Stem 0.25, 0.15, 0.05, 0 forward at 0.5, 0.2, 0, -0.1 up; sections at 1, 2.5, 4 with distances (0.6, 0.55, 0.4, 0), (0.75, 0.7, 0.5, 0), (0.6, 0.55, 0.4, 0) at heights 0.4, 0.1, -0.1, and the keel at -0.2, -0.25, -0.15 | OFF, PLT, WL |
| `TUNNEL.HUD` | - | Tunnel hull, 4 lines: sections at 0, 1.5, 3 with (0.9, 0.4), (0.85, -0.25), (0.4, -0.25), (0, -0.02); the keel is above lines 2 and 3. Stem of zeros at -0.001 | OFF, PLT |
| `WINEGLAS.HUD` | - | Wine-glass sections, 4 lines, side controls 0.5 and -0.3. At 1.5, 3, 4.5: distances 0.9k, 0.85k, 0.35k, 0 at heights 0.6, 0.1, -0.3, -k (k = 0.8, 1, 0.75); vertical controls 0.5, 0.3, 0.8 | OFF, PLT |
| `RESEC7.HUD` | FAIR | FAIR re-sectioned to 7 uniform sections | OFF, PLT |
| `RESECNU.HUD` | FAIR | FAIR re-sectioned to typed positions 0, 0.4, 1.2, 2.5, 3 | OFF, PLT |
| `RESWILD.HUD` | BASE | BASE re-sectioned to 5: the spline through the stem at -0.001 runs away, to 161 m out at position 1 and -53 m at 3 | OFF, PLT |
| `LUMPY.HUD` | RESEC7 | RESEC7 with section 4 (at 1.5), line 2, moved out to 0.7 | OFF, PLT |
| `SMOOTHED.HUD` | LUMPY | Smooth hull lines, line 2, lateral offset: S, section 4, take 1. The 0.7 becomes 0.4866; nothing else differs | OFF, PLT |
| `MAX.HUD` | LINE6 | LINE6 re-sectioned to 60 sections: 60 x 6, the most | OFF, PLT |
| `OVERFLOW.HUD` | MAX | The other order: FAIR re-sectioned to 60, then 3 lines added. Lines 2 to 4 of the last section don't fit their fields and are written as *********. The program opens it with 59 sections (picture, OFF and PLT are of those 59) | OFF, PLT |

## Pictures that look the same

BASE, ALLDRY, ALLWET, BIG, CALC, CALCWL10, LCG, NEGPOS, TOPCTL, VCG and WEIGHT have identical pictures. The screen is scaled to fit the hull and shows no positions. The water is drawn where the program puts it on opening a file, which follows the hull up and down. Weight, centre of mass and the top edge's controls don't show. The files differ.

## Not here

- Saved with heel 10 and pitch 2 degrees set: byte for byte BASE, so not kept. Floating BASE at a typed 750 kg (option 7) gave the same file as WEIGHT.
- The bow and stern curvature factors of the smoother leave nothing in a version 3 file: RESEC7 saved after setting them to 0.7 and 0.3 was unchanged.
- Unit codes 2 and 4, a catamaran, the plotter and printer formats (Tektronix, Epson, IBM, C. Itoh) and perspective are in the first set. Version 3 has no DXF, text, dimensions or symbols, so nothing of those.
- Dynamic waterline data, which version 3 only reads.
- `DING2X.HUD` of the first set is described there as all widths x2. The file has positions and stem distances doubled and the widths unchanged: it is lengths x2.
