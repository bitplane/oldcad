# Design 3D 1.0 test files

All geometry was made for these tests. The wedge and line were specified as coordinates and imported with the disk's `ASC_DESIGN` utility. The wedge was then saved from the editor in each of the Project > Save as formats. **Letter-L** was created with the editor's Text tool and the bundled font. The model files and pictures contain no workshop names or host paths.

The wedge has six points in drawing units. Its base corners are (−24, −16, 0), (24, −16, 0), (24, 16, 0) and (−24, 16, 0). The raised corners are (−24, −16, 24) and (−24, 16, 24). The result has nine wire edges and five faces, three quads and two triangles. There is one object and a 16-entry palette.

| File | Contents | Reopened view |
|---|---|---|
| `Wedge` | Native Object. Wedge with point color 3, an orange-red palette entry, and continuous line mask 65535. | Cold reopen in Design 3D, with a rotated solid perspective |
| `Wedge-green` | Same bytes as the wedge except for the six point color bytes, each changed from 3 to 2, green. | Design 3D |
| `Wedge.part` | The wedge written by Save as > Part. The mesh and RGB palette agree with the Object save. Two range words differ. | Design 3D Load > Part |
| `Line` | Two white vertices (−25, −15, −10) and (25, 15, 10) with reciprocal connections, solid line mask, no facets. Produced by `ASC_DESIGN`. | Design 3D |
| `Letter-L` | One white capital L generated as geometry with the bundled 3D font. Twelve points and eight facets. Approximately 37.33 wide, 35.01 high and 7.24 deep. | Design 3D after reopening and rotating |
| `Wedge.asc` | Wedge in the text layout written by the disk’s DESIGN_ASC converter. The dump has the same coordinates, bounds, edges, faces and colors as the source text fed into ASC_DESIGN. | Converted object subsequently opened and saved in Design 3D |
| `Wedge.vso` | VideoScape ASCII `3DG1`. Six points and ten indexed face records. Each original face is written in both directions. | Design 3D Load > VSO. The imported color number is interpreted through the VSO import palette, which also changes the UI colors. |
| `Wedge.iff` | IFF ILBM still of all four panes with the perspective filled. 640 × 256, four planes. | Decoded image at display aspect |
| `Wedge-wire` | Flat 32086 export. Twenty outline paths, five per view, with the perspective turned. Some paths are edge-on in orthographic projection. | Rendered from the saved vector records |
| `Wedge-solid` | Flat 32086 solid perspective. Ten paths, five fill paths and their outlines. | Rendered from the saved vector records |
| `Tilt-script` | Five text frames, second column changing 0, 15, 30, 45, 60. Load it over an open wedge. | Recorded opening frame |
| `Wedge.anim` | Recorded ANIM attempt with the wedge on-screen. The editor wrote an opening ILBM and left the outer FORM size at `0x80000001`. This file documents the incomplete recording. | Opening ILBM decoded from the saved file |

The screen captures show the view after loading. Panes were rotated for legibility where indicated. The 32086 previews use the saved vectors in their original order. Device plotting was attempted through an emulated serial port and did not yield a usable HP-GL specimen. See the format notes for native offsets, verified record lengths and the Python reader.

The film's loading-bay ramps add a three-object scene, its export files and reopening pictures.
