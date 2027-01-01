# Stratos PipeCAD 3.7.0.144 test drawings

These were drawn and saved in PipeCAD in metric mode. Each native project was reopened after an application restart. The pictures show those reopened layouts and DXF imports, with two independent plan plots from the exported files. Coordinates below are the saved XYZ values in metres. Y is vertical. Hole sizes are in millimetres.

The stored self-path was cleared from each `.pl`. The embedded DXF in `background.pl` also recorded the Windows username, which was cleared from its string record. The resulting file reopened with the background visible. The project and report identity fields are empty. The detector displayed as ModuLaser uses the saved type name `MULTISENSE`.

## Native projects

| File | Contents | Picture |
|---|---|---|
| [straight.pl](straight.pl) | One ModuLaser detector at `(-45, 0, 9)`, one 35 m horizontal segment to `(-10, 0, 9)), and a 4 mm sampling endcap. No inline sampling holes. | [Plan](screens/straight.png) |
| [hole-3.pl](hole-3.pl) | The same run with a 3 mm inline hole at `(-27, 0, 9)`, 18 m from the detector. | [Plan and hole properties](screens/hole-3.png) |
| [hole-4.pl](hole-4.pl) | Identical to `hole-3.pl` after clearing the save paths, except for the inline hole diameter of 4 mm. | [Plan and hole properties](screens/hole-4.png) |
| [calculated.pl](calculated.pl) | The `hole-3.pl` route after **Use set hole sizes**. The geometry and hole sizes stay the same. The saved calculation includes two point results and a detector result table. | [Plan](screens/calculated.png), [reopened results](screens/calculated-results.png) |
| [branch.pl](branch.pl) | Calculated tee at `(-35, 0, 9)`. The inlet is 10 m. One arm runs 25 m along X with a 3 mm inline hole and 4 mm cap. The other runs 20 m along Z with a 3 mm bulkhead capillary of length 1.5 m, then rises 8 m along Y to a 4 mm cap. The capillary is halfway down the 20 m segment. | [Isometric](screens/branch.png), [perspective](screens/branch-perspective.png) |
| [room.pl](room.pl) | Four straight outline edges around a 24 × 18 m rectangle, a ModuLaser detector and 18 m pipe with a 3 mm inline hole halfway along and 4 mm endcap, one burner at `(-15, 0, 4)`, and a bold bordered label reading **ROOM A**. Includes calculated results and is the source for the FDS export. | [Plan](screens/room.png) |
| [floors.pl](floors.pl) | The room on **Floor**, plus a second floor called **Upper**. Upper has one horizontal outline, one Bézier outline with start `(-51, 0, 26)`, control `(-34, 0, 16)` and end `(-17, 0, 26)`, and an embedded 240 × 120 PNG showing an original rectangle with a partition. The image was imported as BMP and saved by PipeCAD as PNG. | [Upper](screens/floors-upper.png), [first-floor geometry](screens/room.png) |
| [background.pl](background.pl) | An otherwise empty floor with [calculated.dxf](calculated.dxf) imported as a reference. The drawing, scale 10 and offset `(-20, 0, 10)` are stored in the project. The reference has no editable pipe runs. | [Reopened reference](screens/background.png) |

## DXF and other outputs

| File | Contents | Picture |
|---|---|---|
| [calculated.dxf](calculated.dxf) | One 35 m line, 12 detector box edges and two elliptical sampling marks. AutoCAD 2000 text DXF. | [Re-imported](screens/calculated-dxf.png) |
| [floors000.dxf](floors000.dxf) | The first floor of `floors.pl`. It contains four outline lines, 12 detector box edges, one pipe line, two sampling marks and the **ROOM A** text. | [Re-imported](screens/floors000-dxf.png) |
| [floors001.dxf](floors001.dxf) | The upper floor of `floors.pl`. Its only exported entity is the straight outline. | [Plot of the opened DXF](screens/floors001-dxf.png). The import succeeded in PipeCAD and its canvas appeared blank with this single horizontal line. |
| [room.fds](room.fds) | Text Fire Dynamics Simulator input from `room.pl`, with the room footprint, burner, detector, pipe and sampling points. The plot reads the exported coordinates. | [FDS input plan](screens/room-fds.png), [reopened source](screens/room.png) |
| [materials.csv](materials.csv) | Bill of Materials exported from `calculated.pl`. It contains the stock pipe, detector, cap, socket, clips, label and cement rows with part numbers and quantities. | [PipeCAD materials table](screens/materials.png) |
