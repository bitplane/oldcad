# Finer FloorPlan 3D 7 plans

Made in the trial of FloorPlan 3D 7.0.289. They continue the numbered plans in the folder above, and each pair differs in one thing. Plans with the maker's windows, dormers, gates, lamps and furniture in them were left out.

Lengths and coordinates are in millimetres unless indicated otherwise. The ground storey is at zero. The 8-inch wall is 203.2 thick and 2438.4 high by default. The room under the small roof has wall centrelines on the rectangle from (-2000, -1000) to (3000, 2000) and inside dimensions of 4796.8 by 2796.8.

Each pair describes an edit in the UI. The writer can also change previews, object IDs and unrelated bytes. The BMF pictures were captured after opening the saved files. The export pictures show decoded rasters and reopened text.

## Walls and dimensions

| File | Contents | Reopened |
|---|---|---|
| [wall-control.bmf](wall-control.bmf) | One 8-inch wall from (1000, 500) to (5000, 500). Default exterior Masonry, Brick at catalog scale 203, RGB (190, 149, 103). | [Picture](pictures/wall-control.png) |
| [wall-exterior-rgb.bmf](wall-exterior-rgb.bmf) | The same wall with exterior RGB (17, 93, 201). Brick remains selected. | [Picture](pictures/wall-exterior-rgb.png) |
| [wall-exterior-scored.bmf](wall-exterior-scored.bmf) | The control wall with exterior texture Scored Split, which has catalog scale 812. Exterior RGB is still (190, 149, 103). | [Picture](pictures/wall-exterior-scored.png) |

## Roofs

| File | Contents | Reopened |
|---|---|---|
| [roof-control.bmf](roof-control.bmf) | The rectangular room under a four-hip Asphalt shingles 6/12 roof, overhang 406.4 and thickness 152.4. | [Picture](pictures/roof-control.png) |
| [dormer-control.bmf](dormer-control.bmf) | A larger room with 8-inch walls on the rectangle (-5000, -4000) to (5000, 4000). Four-hip Clay tile 9/12 roof, nominal overhang 406.4 and thickness 152.4. | [Picture](pictures/dormer-control.png) |

## Saved camera

| File | Contents | Reopened |
|---|---|---|
| [camera-lens-60.bmf](camera-lens-60.bmf) | The small hip roof with saved 3D view Lens test. Southwest camera, tilt 70°, height 5657 and lens angle 60°. | [Restored view](pictures/camera-lens-60.png) |
| [camera-lens-90.bmf](camera-lens-90.bmf) | The same saved view with lens angle 90°. | [Restored view](pictures/camera-lens-90.png) |

## Site and fence

| File | Contents | Reopened |
|---|---|---|
| [lot-control.bmf](lot-control.bmf) | A 50′×50′ Lot - square, side 15,240, four 1,524 setbacks and annotated pegs. | [Picture](pictures/lot-control.png) |
| [lot-setback-3000.bmf](lot-setback-3000.bmf) | The square recipe copied as Setback lot with the closing edge's setback changed to 3,000. The other three setbacks are 1,524. The source catalog type remains in the file. | [Picture](pictures/lot-setback-3000.png) |
| [fence-base.bmf](fence-base.bmf) | Private fence from (1000, 500) to (4000, 500). | [Picture](pictures/fence-base.png) |

## A box

| File | Contents | Reopened |
|---|---|---|
| [box-control.bmf](box-control.bmf) | A 600×400×450 box at (1000, 500, 0), angle 0°. The embedded mesh has 8 points and 12 faces. The 3DS source, `52-plain-box.3ds` in the folder above, was imported as Custom Furniture. | [Picture](pictures/box-control.png) |
| [box-rotated-30.bmf](box-rotated-30.bmf) | The box turned to 30° at the same insertion point. | [Picture](pictures/box-rotated-30.png) |
| [box-raised-700.bmf](box-raised-700.bmf) | The box at 0° with Distance Off Floor set to 700. | [Picture](pictures/box-raised-700.png) |

## Other output formats

| File | Contents | Reopened |
|---|---|---|
| [room-materials.csv](room-materials.csv) | Tools → Material List for the dimensioned room. Ground floor, Room(0), 40.067 m² of interior 8-inch wall, one awning window, and 36.103 m² of exterior 8-inch wall. The totals are zero. | |
| [empty-export.dxf](empty-export.dxf) | File → Export from a blank plan. A 52-byte ASCII DXF with one empty ENTITIES section. | |
