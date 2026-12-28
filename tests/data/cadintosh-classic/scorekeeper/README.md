# Horseshoe scorekeeper in CADintosh 6.1.1 Classic

This is the two-player board drawn in the film. The drawing uses millimeters at 1:1. The 300 × 90 mm board has R8 corners. Each player has 22 holes, numbered from 0 through 21. Hole diameter is 6 mm, and the two rows are at Y 25 and Y 65. Centers run from X 24 to X 276 at 12 mm pitch.

The native drawing stores a rounded rectangle, a five-circle symbol named `pitch5` with its grab point at the first center, eight placements, and four individually drawn end holes. Centered labels mark 0, 5, 10, 15, 20 and 21 along Y 45. Two text objects form the title and drill note. Six dimensions mark the 300 × 90 blank, the 24 mm starting offset, the 12 mm pitch, the 25 mm lower-row height and the 40 mm row separation.

| File | Contents and reopen picture |
| --- | --- |
| scorekeeper.cad | Normal saved drawing from the film, with editable symbols and dimensions. Opened in CADintosh |
| scorekeeper-stationery.cad | Stationary Pad version with the PICT and HPGL export areas. Finder stationery opens as an untitled copy. Opened in CADintosh |
| scorekeeper.DXF | AutoCAD R12 DXF. The holes retain their positions and the corner radii survive. The reimport displays smaller dimension labels. Opened in CADintosh |
| scorekeeper.HPGL | Plot of the annotated board from the defined plot area. Its coordinates use the plot-area origin. Opened in CADintosh |
| scorekeeper.PICT | QuickDraw picture of the annotated board, opened with **Interpret PICT files** unchecked. Opened in CADintosh |
| scorekeeper.IGS | Direct IGES export. The holes survive and the special rounded rectangle exports with square corners. Opened in CADintosh |
| scorekeeper-r8.igs | IGES export of a temporary copy with four straight edges and four explicit corner arcs. The annotated outline retains the four R8 corners. Opened in CADintosh |

The HPGL and PICT regions both run from `(-40,128)` to `(310,-38)`. The Macintosh ZIP preserves the data forks and their AppleDouble counterparts in `__MACOSX/`. Use the paired files to restore the Finder stationery flag and the native resource forks. The separate files above are the original data forks for direct inspection.
