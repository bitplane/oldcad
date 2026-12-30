# LandScape 1.0 test drawings

These files were made in LandScape by hand. The `.dat` extension is a name chosen in the file requester. The `.iff` images were exported by LandScape and reopened with FFmpeg's ILBM decoder. Their pictures below show the decoded 640 × 256 pixels.

| File | Contents | Reopened |
| --- | --- | --- |
| `boundary-lawn.dat` | A white rectangular boundary and one green rectangular lawn inside it. Default 640 × 246 cm screen scale. Relative to the first boundary corner, the opposite boundary corner is (401, 148) cm and the lawn runs from (90, 34) to (288, 94) cm. Both outlines were entered clockwise from their upper-left corners. No plants or other areas. | LandScape after a full emulator restart |
| `boundary-only.dat` | The same visible white boundary rectangle as `boundary-lawn.dat`, at 640 × 246 cm screen scale, with no other areas or plants. The closing click was three guest pixels right of the first corner. The actual outline still closes at the first corner. The saved origin moves to the closing click. | LandScape after New and Open |
| `boundary-earth.dat` | The `boundary-only.dat` boundary plus one brown rectangular earth patch. Relative to the first boundary corner, the patch spans (90, 34) to (288, 94) cm. | LandScape after New and Open |
| `boundary-path.dat` | The same outline and coordinates as `boundary-earth.dat`, with a grey footpath in place of the brown earth patch. The earth was removed with **Project → Delete** before drawing the path. | LandScape after New and Open |
| `boundary-two-paths.dat` | `boundary-path.dat` plus a triangular footpath sharing the rectangular path's first vertex. Relative to the first boundary corner the triangle is (90, 34), (194, 27), and (230, 16) cm. The native footpath list has the rectangle first and the triangle second. | LandScape after New and Open |
| `area-overlap.dat` | `boundary-two-paths.dat` with an overlapping green lawn and a broad brown earth patch containing both. Created paths first, then lawn, then earth. Relative to the first boundary corner the lawn spans (115, 21) to (352, 117) cm and the earth spans (46, 10) to (378, 131) cm. No plants. | LandScape after New and Open |
| `boundary-scale-2.dat` | The same screen outline and closure click as `boundary-only.dat`, with the scale set to 1280 × 492 cm. One guest pixel now represents 2 cm. It is 802 × 296 cm from the first to the opposite corner, with no other objects. | LandScape after restarting and reopening |
| `plant-catalog.dat` | The `boundary-only.dat` rectangle with 17 plants in three rows. Top, left to right: two Dwarf Deciduous, Small Deciduous, Medium Deciduous, Dwarf Fir, Small Fir, Medium Fir. Middle: Small Plant, Medium Plant, Large Plant, Small Hedge, Medium Hedge. Bottom: red Small Flower, orange Medium Flower, yellow Rose, blue Small Flower, Multi Medium Flower. Positions are listed below. | LandScape after New and Open |
| `plant-red.dat` | The `boundary-only.dat` rectangle with a Small Flower at (195, 68) cm relative to the saved origin. Red. | LandScape after New and Open |
| `plant-blue.dat` | The same single Small Flower at the same position. Blue. | LandScape after New and Open |
| `plant-multi.dat` | The same single Small Flower at the same position. Multi. | LandScape after New and Open |
| `plant-coincident.dat` | The same Multi Small Flower as `plant-multi.dat`, followed by a Dwarf Deciduous planted at its exact anchor. Both plants survive reopening. The editor selects the flower first. | LandScape after New and Open |
| `flower-colours.dat` | The `boundary-only.dat` rectangle with only a 3 × 5 grid of flowers. Rows are Small Flower, Medium Flower and Rose, at Y = 90, 111 and 131 cm respectively. Columns are Red, Orange, Yellow, Blue and Multi, at X = 43, 115, 184, 263 and 339 cm respectively. Coordinates are relative to the saved origin. | LandScape after New and Open |
| `area-plan.iff` | Editor **Save → IFF** from `area-overlap.dat`. The white boundary and grey, green and brown area outlines appear in the exported editor screen, beneath the LandScape title bar. | Decoded ILBM |
| `area-render.iff` | Finished **Save (IFF)** from `area-overlap.dat`, aimed near the middle of its boundary at capture position (453, 376), with azimuth `t1=0`, elevation `t2=80` and radius `r=500`. Grey paths cover green lawn and brown earth, and the white boundary is absent. | Decoded ILBM |
| `red-flower.iff` | Finished render of `plant-red.dat`. A single red flower grows against black beneath the title bar. The look-at point was at the plant's screen position (451, 361) with `t1=0`, `t2=50`, `r=500`. | Decoded ILBM |
| `blue-flower.iff` | Finished render of `plant-blue.dat` from the same camera. The single bloom is blue. | Decoded ILBM |
| `red-flower-repeat.iff` | A second render of the same `plant-red.dat` bytes, aimed and set up exactly as `red-flower.iff`. The red flower pixels show a different shape. | Decoded ILBM |
| `guide-first-garden.dat` | The guide's first garden at 2 cm per logical pixel. The 802 × 296 cm boundary starts at the upper-left corner. Relative to that corner in centimetres, the earth goes from (90, 30) to (716, 258), the lawn from (180, 68) to (576, 188), and the footpath from (438, 44) to (480, 244). A blue Small Flower sits in exposed earth at (640, 136) and a Medium Plant in the lawn at (272, 136). | LandScape after New and Open |
| `guide-first-plan.iff` | Editor view of `guide-first-garden.dat`, saved with the white, brown, green and grey outlines, two green plant symbols, and title bar. | Decoded ILBM |
| `guide-first-view.iff` | Finished render of `guide-first-garden.dat` aimed near the middle of the boundary at capture (453, 376), with `t1=0`, `t2=50`, `r=500`. The footpath overlaps the lawn, the lawn overlaps the earth, and both plants appear in the scene. | Decoded ILBM |
| `dooryard.dat` | The film's front yard as last saved, 2 cm per pixel (1280 × 492 cm screen). Boundary 1100 × 440 cm; earth from (20, 12) to (1080, 428); lawns from (90, 100) to (420, 340) and (680, 100) to (1010, 340); footpath from (500, 4) to (600, 436). 42 plants: 4 red Rose left of the path and 4 yellow right of it, 24 Small Hedge along the near side, 7 multi Medium Flower along the far side, 2 Small Fir far right and 1 Small Deciduous far left. | LandScape after a restart and Open |
| `dooryard-first.dat` | The earlier save from the same session. It differs in the tree: a Medium Deciduous where `dooryard.dat` has a Small Deciduous at the same anchor, (102, 64) cm. The tree was deleted and the new one planted, so its record also moves to the end of the plant list. | LandScape after a restart and Open |
| `dooryard.iff` | Finished render of `dooryard.dat`, **Save (IFF)**: `t1=340`, `t2=40`, `r=660`, aimed near the middle of the boundary. | Decoded ILBM |
| `dooryard-plan.iff` | Editor **Save → IFF** of `dooryard.dat`, saved after a restart and Open. | Decoded ILBM |

The three single-flower Data files differ at one byte. All show the same plan graphic. **Project → What is** can mislabel colour. For example, it describes the blue Small Flower as red although its saved colour remains blue. The files' default scale is 1 cm per logical drawing pixel. The flowers are small at full image scale. Enlarged comparison of the three IFFs in table order

The catalog plant positions, in centimetres relative to the saved origin and listed left to right, are:

| Row | Y | X positions |
| --- | ---: | --- |
| Trees | 28 | 43, 97, 151, 205, 260, 314, 368 |
| Non-Flowering | 61 | 43, 115, 184, 263, 339 |
| Flowering | 99 | 43, 115, 184, 263, 339 |
