
## Files the demo opens (our own input files; the demo can write none)
- `import-r12.dxf` — made by us as text, AutoCAD R12 (`AC1009`). Layer GEOMETRY (colour 1): line 0,0 to 10,0; circle centre 3,4 radius 2; arc centre 8,3 radius 2, 0 to 90 degrees. Layer NOTES (colour 3): text "TEST 123" at 0,8, height 1. Picture: `import-r12-dxf.png` (imported with 1 unit = 1000 mm).
- `SMP12.DWG` — our MegaCAD drawing of a plate (a copy of programs/megacad/testdata/SMP12.DWG), AutoCAD 11/12 format. Picture: `SMP12-dwg.png`: text "Plate", dashed line, hatched rectangle with a circle, a small block, a polyline, a dimension reading 60.
- `picture.bmp` — 320x200, 24-bit, made with ImageMagick: red rectangle, blue circle, black diagonal. Picture: `picture-bmp.png`.
The pictures show each file opened in the demo.

## The film's drawing: a covered bridge (no project file, the demo can't save)
- `film-covered-bridge.png` — ArchiCAD's own photo rendering of it, taken from the screen. Deck slab 12 x 4.6 m; two side walls 4.4 m high and 0.2 thick with four windows each (1.2 x 1.1 m, sill 1.3); a header wall over each entrance from 3.6 m up; two roof planes (65 % pitch, from 4.2 m), walls trimmed to them; grass banks, water, sandstone abutments and dirt road as slabs; a load of hay (top 3.3 m, 2.6 m wide) on a wagon; five library trees; a two-camera path. Made as in `../film/tools/script.py`.
