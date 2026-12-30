# EPANET 2.00.12 test drawings (made in the program, 29 December 2026)

EPANET 2 is by Lewis A. Rossman, U.S. EPA (the program credits the EPA's Water Supply and Water Resources Division).
All maps are 0..10000 units, map units "None", GPM, Hazen-Williams.

## The pairs
- `pipe.net`: two junctions, (2609.03, 6822.43) and (7281.93, 6822.43), IDs 1 and 2, one pipe 1, all defaults (length 1000,
  diameter 12, roughness 100).
- `pipe-vertex.net`: same, but the pipe has one vertex at (4945.48, 4485.98).
- `pipe-autolength.net`: same as pipe.net but drawn with Auto-Length on: length 4672.90.
Each also as `.inp` (File > Export > Network). Autolength and plain files have no run settings changed.

## demo (every object type)
Junctions 1-5: (2609.03,6822.43) (4945.48,6822.43) (7281.93,6822.43) (4945.48,4485.98) (7281.93,4485.98), elevation 700,
base demand 100. Reservoir 6 (272.59,6822.43) head 700. Tank 7 (9618.38,6822.43) elevation 830, level 10/0/20, diameter 50.
Pipes 1: 1-2, 2: 2-3, 3: 2-4, 4: 4-5, 5: 3-7 (tank); all 1000/12/100. Pump 6: 6-1, curve 1 (600 gpm, 150 ft).
Valve 7: 3-5, PRV, diameter 12, setting 0. Label "Demo network" (272.59,9158.88), Arial 10. Pattern 1: 0.5 1.0 1.5 1.0
0.8 1.2. Total Duration 24 h.

| file | written by |
|---|---|
| demo.net | File > Save (with map views Pressure and Flow in use) |
| demo.inp | Export > Network |
| demo.map | Export > Map, Text File |
| demo.emf | Export > Map, Enhanced Metafile (includes legends and time box) |
| demo-junctions-open.dxf, -filled.dxf, -squares.dxf | Export > Map, DXF, the three junction symbols |
| demo.scn | Export > Scenario, all six boxes ticked |
| demo-full.rpt | Report > Full after the 24 h run |
| demo-copy.bmp, demo-copy.emf | Edit > Copy To > File, Bitmap and Metafile, of the map |
| demo-table-nodes.txt | Edit > Copy To > File from the node table (only the one selected cell) |

## pictures/
Each `.net` and `.inp` of the pairs, and demo.net and demo.inp, opened again after the program was restarted.
`demo.emf-as-backdrop.png`: demo.emf loaded with View > Backdrop into a new project. The DXF, BMP, map, scenario and
report files have no picture of being reopened (EPANET cannot open DXF).

## farm-water/
A spring, a house, a barn and a stock trough, with a daily pattern; the drawing made in the film. See `farm-water/README.md`.
