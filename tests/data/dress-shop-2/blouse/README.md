# Dress Shop 2.0: the film's blouse

Made in Dress Shop 2.0 (LivingSoft, DOS, 1994) in DOSBox-X for `../../film/`. An invented person, GARDEN; inches.
Blouses > B Unfitted Shirt: Jewel neck, Mandarin collar, Back Button, Gathered sleeve (normal wrist length), Elastic cuff (0.250), Shirttail; seam 0.625, the program's ease and recommendations.

| file | what |
|---|---|
| `sleeve.plt`, `front.plt`, `back.plt`, `collar.plt` | the four pieces as saved with "Y", never printed. HPGL, 1016 units to the inch. Program names `NNNNN_01..04.PLT` |
| `sleeve-overarm22.plt` | the sleeve before the one change: overarm length 22 instead of 24. The drawn sleeve is 2.00 in shorter. Both say PIECE LENGTH 31.10 in their lettering, which takes in a stray point far beyond the cuff |
| `USER-GARDEN.DBF` | the measurements (dBASE III). The maker's SAMPLE records were cut out of the file by script afterwards |
| `pieces.png`, `sleeve-pair.png` | drawn from the files by `../../notes/tools/draw.py` |
| `reopened-measurements-screen.png` | the Sleeves screen after quitting and starting again (in the film) |
| `reopened-sleeve-screen.png` | the sleeve drafted again from the saved measurements after a restart of the emulator |

Measurements: 1: 5 | 2: F18 B18 | 3: F15 B16 | 4: F19 B17 T36 | 5: F15 B13 T28 | 6: F17 B17 | 7: 11 | 8: 3, cup B | 9: 8 | 10: 9 | 11: 7,7 | 12: 7,7 | 13: 6 | 14: 13 | 15: 22, then 24 | 16: 11 | 17: 10 | 18: 11 | 19: 6 | 20: 8 | 21: 4 | 22: F19 B18 T37 | 23: F21 B21 T42 | 24: 8,8 | 25: 8 | 39: 55 | 40: 64 | 41: 20.

The program warns on this person that it moved the sleeve's top notch and that the front bust quarter may be small; the warning is also written on the pieces.
In a rehearsal with the same measurements, the program was restarted, the shirt drafted again, and all four files came out byte for byte the same.
