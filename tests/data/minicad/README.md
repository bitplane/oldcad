# MiniCAD 7 demo: test data

The demo cannot save, export or print, so it has written no file. These are **import** tests: files of ours,
and screenshots of how the demo shows them (29 December 2026, File > Import, default options, "Convert" to
Feet and Inches). 1 drawing unit came in as 1 inch.

| File | What is in it | In MiniCAD | Picture |
|---|---|---|---|
| `mc-in.dxf` | ASCII DXF R12 (AC1009), written by hand (`../notes/tools/mk_imports.py`). Layer ONE (colour 7): LINE (0,0)-(4,0), CIRCLE centre (1,1.5) r 0.75. Layer TWO (colour 1, red): ARC centre (3,1.5) r 0.75, 0-180 degrees; TEXT "OLDCAD TEST" at (0,-1), height 0.5 | all four; layers ONE, TWO and 0; TWO active; arc and text red | `import-dxf.png` (Show/Snap/Modify Others) |
| `mc-r12.dwg` | DWG R12 (AC1009), our `allycad` drawing `T20_ALL.DWG`: line, circle, arc, rectangle, point, ellipse, stepped polyline, dashed line on layer WALLS, text "ABC 123", one linear dimension | line, circle, arc, rectangle, point (as a 2D locus), ellipse, polyline, text; a long pale line at the top (another layer). **No dimension seen** (compare `../../allycad/new/testdata/T20_ALL_DWG.png`); not examined further | `import-dwg-r12.png` |
| `mc-2000.dwg` | DWG 2000 (AC1015), our `allycad` `T20_2000.DWG`, the same drawing | refused: "An error was encountered while importing the DXF/DWG file.  Can not continue. (AD:8, Unsupported AutoCAD version)" | `import-dwg-2000-refused.png` |
| `mc-in.txt` | MiniPascal program (CR line ends): MoveTo/LineTo (0,0)-(4,0), Rect(0,3,1,2), Oval(2,3,3,2), TextOrigin(0,-1), BeginText 'OLDCAD TEXT' EndText, Run | line, square, circle, text, on Layer-1 | `import-text-minipascal.png` |

A first version of `mc-in.txt` used `CreateText('...')`: MiniCAD 7 answers "Identifier not declared".
