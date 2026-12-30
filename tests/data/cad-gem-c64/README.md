# CAD GEM test drawings

Made in CAD GEM (Wesley James and Anthony Manso, 1985) in VICE. Coordinates were typed; Y points down.
Each file was loaded again in a freshly started program and shown with VIEW (the `-reopened` pictures).

| file | contents |
|---|---|
| box.seq | one figure BOX: points (40,20,0) (140,20,0) (140,80,0) (40,80,0); lines 0-1, 1-2, 2-3, 3-0 |
| box-drawn.png, box-reopened.png | BOX when drawn, and after reopening |
| box-z30.seq | the same, also saved as BOX, but the third point is (140,80,30): box.seq and box-z30.seq differ in that one value only |
| box-z30-reopened.png | it after reopening (the third corner is drawn in perspective) |
| two.seq | two figures, saved with "SAVE AS ONE FIGURE? N": BOX as above; TRI (-90,-60,0) (-30,-60,0) (-60,-10,25); lines 4-5, 5-6, 6-4 |
| tri-drawn.png, two-reopened.png | TRI when drawn, and both figures after reopening |
| draw.d64 | 1541 disk "testdata" holding the three files as BOX, BOXZ30 and TWO (each name preceded by byte 1) |

draw.d64 was put together with c1541 from the files the program saved.

The film's drawing, typed and joined in CAD GEM and saved there (reopened in a freshly started program, shown with VIEW):

| file | contents |
|---|---|
| tote.seq, tote.d64 | one figure TOTE, a tool tote, 10 points and 15 lines. Bottom (-80,50,-40) (80,50,-40) (80,50,40) (-80,50,40); rim (-90,0,-50) (90,0,-50) (90,0,50) (-90,0,50); handle ends (-99,-75,0) (99,-75,0), raised from Y=-60 with EDIT > POINTS. One unit stands for a tenth of an inch. tote.d64 is the disk CAD GEM wrote (name TOTE preceded by byte 1) |
| tote-reopened.png | it after reopening |
