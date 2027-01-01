# Home Builders CAD 2.0 fixtures

Each directory contains one new project drawn in the Amiga program. Keep all
four companion files together, including zero-byte files. In Project >
Open, enter the directory as the Amiga path and the filename stem as the
project name. The PNGs show each project reopened in a fresh emulator
session. They are outside the native project set.

| Project | Contents and controlled difference | Reopened |
| --- | --- | --- |
| `wall` | One horizontal 3½-inch frame wall from (7141, 5581) to (18601, 5581) in raw plan units. It is 15 ft 11 in. long, with saved elevations 0 and 5850. The row is type 10, ID 16. | Plan |
| `wall-window` | The same wall, unchanged, plus a 24 × 40-inch casement opening toward the top of the plan. Code 30000 cuts the wall from X 11941 to 13381. Code 35026 gives the casement symbol at its start. Both reference the wall. | Plan |
| `wall-window-text` | The same three rows, plus one text placement at (7441, 8461) and the label `SAMPLE` in `.TEXT`. The tiny final glyph in the reopened view is a display artifact. The file has exactly the six ASCII letters. | Plan |
| `triangle-pad` | One 6-inch-thick free-form foundation pad, from Z −360 to 0 in raw units. Its vertices in drawing order are (7020, 4620), (17340, 5280), (13560, 11880). This has populated `.CUSTOM`, anchor and child rows, a stippled top view, and negative elevation. | Plan |
| `farm-stand` | The farm stand drawn in the film, with four frame walls, a casement, an exterior door and a two-part gabled roof. | Plan, contents and exports |

The raw measurements are in 1/60-inch units. See the format notes
for field interpretations. The emulator metadata and software-supplied
example drawings are absent from the fixture directories.

The bundled ScreenSave utility captured the reopened casement plan in
wall-window.iff. Its matching
`wall-window.iff.info` is the generated Workbench icon. The
decoded IFF was reopened with FFmpeg.
It is a plain overhead view without the drafting rulers and tools.
The wall item-cost screen shows the four bill-of-materials
rows calculated by 2.0 from the original wall and stock price table.

wall-item-report.txt is the byte-for-byte
`RAM:item.file` created by **Estimate > Print Item Cost** for the same
wall. It opens as a fixed-width text report, with material 35.76, labor
53.02, overhead 0.00 and total 88.78. The picture above is 2.0's
on-screen view of the same item cost.

## Written by oldcad

`written/doors` came from oldcad. It has 36 doors in six walls at three angles, each drawn in both directions. Every wall has a door for each side with its hinge at each end, and a double one for each side. Home Builders CAD showed them all, and saved the same bytes.
