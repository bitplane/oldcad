# Test files for Pythagoras 10.21 demo (ADW Software)

The demo saves no drawing and exports nothing. It does write ONE kind of file we have found: the volume results as text (`volumen.txt`).
The rest are INPUT files made by us, and screenshots.

- `points25.txt`: 25 lines `Nr,N,E,Z`, CRLF. Grid N = 10..50 and E = 10..50 step 10; numbers run northwards first, then east (1 = N10 E10, 2 = N20 E10, 6 = N10 E20,
  25 = N50 E50); Z = 100 + column + row (100 at point 1, 108 at point 25). `points25-imported.png`, `points25-numbered.png` (point numbers shown).
- `basic.dxf`: ENTITIES only, coordinates as (x, y): LINE (0,0)-(50,0), layer LINEA, colour 1; CIRCLE centre (15,20) r 10, layer CIRCULO, colour 3;
  ARC centre (35,20) r 10, 0-90 degrees, layer ARCO, colour 5; TEXT "TEXTO 123" at (5,40) height 4, layer TEXTO, colour 6.
  Imported at scale 1/500: `basic-dxf-imported.png`, report `basic-dxf-report.png`.
- `dwg-r12-imported.png`: our AllyCAD test drawing T20_ALL.DWG (AC1009) imported. `dwg-2000-report.png`: import report of
  our A9CAD test drawing arc-0-90.dwg (AC1015). The DWG files are not copied here.


## Written by Pythagoras
- `volumen.txt` (529 bytes, CRLF, tabs): Calculos > Volumenes > Guardar Resultados. points25 as terrain model, 40x40 m polygon on points 1, 5, 25, 21, level 100,
  10 sections: header `Nr + -`, rows 0..10 (cut 0.0, then 352.0 rising by 64 to 928.0; fill 0.0), totals 6400.0 and 0.0. `volume-dialog-6400.png` is the dialog.

## Screenshots of results (computed from points25.txt; none could be saved as drawings)
- `dtm-points25.png`: terrain model (green triangles), with the contour dialog open over it.
- `profile-line-1-25.png`: longitudinal profile of the line point 1 - point 25 (56.57 m, heights 100.00 to 108.00, reference 100, scale 1/500).
- `cross-section-station-20.png`: cross section at station 20 of that line (-20, 0, 20 m, all 102.83).

Each was imported into a new drawing in one session; none could be saved, so none was "reopened".

`film-bank.txt` (from the film): 25 points `number,north,east,height` in feet, a 60 x 40 ft bank, heights 100 to 129. `film-bank.png`: the drawing made from them
(terrain model, contours every 3 ft, outline polygon with grey cross pattern, two lines of text). Program's sloped area: 2913.6 sq ft against 2400 flat.
The demo cannot save, so there is no program file and nothing to reopen.
