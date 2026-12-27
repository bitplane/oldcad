# Pump shed drawn in CYCAS 1.78 for Amiga

This drawing accompanies A pump shed in CYCAS 1.78. It was drawn in the English FFP build of CYCAS by Wolfgang Weidner and Verlag Anja C. Frese. Dimensions below are in metres relative to the southwest outside corner of the shed.

## The drawing

- **Layer 0 (Ebene 0)** has four black walls, 4.80 × 3.00 m outside to outside, 0.25 m thick and 2.50 m high. At 1.70 m east of the southwest corner the front wall has a floor-level 1.40 × 2.10 m opening. The front window starts at X 3.50 m, is 1.01 m wide and has a sill at 1.00 m and a head at 2.26 m.
- The blue 24-sided tank sits at (2.40, 1.45). It measures 1.20 m across and 1.60 m high. A short dashed line marks the exit route. The caption records the diameter and the horizontal dimension measures the door jambs. The plan leaves 0.10 m per side with the tank centered. The front elevation shows 0.50 m above it.
- **Layer 1 (Ebene 1)** contains the 79 two-dimensional segments produced by **3D → Hidden** from the model's southeast isometry. The projection is editable linework. Use **Layers** to make it active, then click **A** to fit.

## Files

| File | Contents | Reopened or rendered |
|---|---|---|
| Pump-Shed.CYC | The native project with both layers. | Plan, front elevation, hidden-line isometry |
| Pump-Shed-Plan.dxf | Layer 0 exported as 2D DXF in centimetres, with 175 LINE, two ARC and two TEXT records. | DXF readback |
| Pump-Shed-Model.dxf | 178 3DFACE records for the walls, openings and tank, in centimetres. The southwest outside corner is the export origin. | DXF readback |
| Pump-Shed-Flip-Y.dxf | The model exported with CYCAS's **DXF-3D Flip-Y (Reflections)** option. | DXF readback |
| Pump-Shed-Plan.eps | Layer 0 EPS at project scale 1:100. | Ghostscript render |
| Pump-Shed.hpgl | Visible plan plotted to disk at 1:100 with the default 0.0025 cm plotter resolution. | HP-GL readback |
| Pump-Shed.lwob | LightWave object with 58 polygons from the visible model layer. | LWOB geometry readback |
| Pump-Shed.rpl | Real3D macro with three extruded wall solids and 40 explicit polygons for the remaining wall and tank. | RPL geometry readback |
| Pump-Shed-Isometry.part | The 79 projection lines saved from layer 1 with **Save-Part**. | Loaded as a part |
| Pump-Shed-Isometry.sym | The same projection saved as an insertable symbol. The insertion point is the lowest outside corner. | Placed as a symbol |
| Pump-Shed.prefs | Project preferences from the completed drawing, including the 1:100 scale and 4 mm dimension figures. | Dimension settings after loading |
