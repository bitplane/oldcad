# Mason’s line winder from JustCAD 4.00

Jon Hoke wrote JustCAD 4.00 for Windows. This release dates to April 2001.

The front view is a plywood winder for a mason’s line. The plywood is ½ inch thick and the uncut stock is 12 × 6 inches. Relative to its lower-left corner, the semicircular notches are centered at (0, 3) and (12, 3) with a radius of 1½ inches. Each curves inward. The hanging hole is centered at (6, 5) with a diameter of ½ inch. The two notch midpoints are 9 inches apart.

| File | Contents | Opened in JustCAD 4.00 |
| --- | --- | --- |
| winder.jcd | Six straight outline segments, two arcs, one circle, two linear dimensions, one radius dimension, one leader and three labels. | Reopened drawing and 9.000-inch measurement. Use **ZA** to fit after opening in a fresh session. |
| winder.dxf | JustCAD’s R12 ASCII export on layer `clay`. It contains 39 lines, two arcs, one circle and seven text records. Line and text records carry the dimensions and leader. | JustCAD reimport omits the two outline arcs and the hole, and produces a stray arc near the lower-right corner. The exported records themselves contain the intended arc centers, sweeps and radii, and the intended hole center and radius. |
| Winder.jca | Nine editable profile objects relative to the lower-left corner. Use it to place the outline and hanging hole. | Opened and placed on a blank sheet after relaunching JustCAD. |

The JCA was exported and reopened in a separate verification guest from a byte-identical copy of the filmed JCD.

JustCAD uses JCH for hatch tiles and JCM for parallel-line definitions. The winder uses single strokes and has its reusable profile in the JCA file. The drawing was made for the narrated tutorial.
