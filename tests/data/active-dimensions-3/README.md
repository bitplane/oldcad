# Active Dimensions 3 v2.2 test drawings

Both files were made from scratch in the bundled `Outline.exe` demo. After
closing Outline, both were opened through **File → Open** in a fresh
`Ad3cad.exe` process. Both tell the 3D editor to use one surface.

| File | Geometry | Bytes | Reopened |
|---|---|---:|---|
| triangle-planar.ad3 | Three points with no repeated first point, saved with **Save As Planar Geometry**. One triangular face in the XY plane, three vertices, default gray. | 200 | Screenshot |
| cylinder-revolved.ad3 | Four-point profile from the left axis to the right, down, and back to the axis. **Save As Surface of Revolution** produced a gray, capped 24-sided cylinder about a vertical axis, with 50 vertices, 24 quadrilateral side faces and 48 triangular cap faces. | 3,320 | Screenshot with the selected cylinder tilted to show the cap and sides. |

The trial notes show the one-segment drawing and the separately
created cube. Outline rejected the segment as incomplete geometry and the 3D
demo blocked saving the cube. Those two drawings are represented by screenshots.

## Second set

Made in Outline.exe (program by Robert Lee, Micro Instructions), then each
opened in a freshly started Ad3cad.exe. Points are screen pixels in the order
clicked; "axis" is the left edge. All are default grey. Revolved shapes were
tilted with Rotate before the picture. `-profile.png` is the outline in Outline
before saving; lines through the selected point are the editor's marker, and it
does not draw the closing side.

| File | Contents | Bytes | Reopened | Outline |
|---|---|---:|---|---|
| outline-triangle.ad3 | Planar. 3 points: bottom left, bottom right, apex in the middle. | 200 | picture | profile |
| outline-triangle-apex.ad3 | Planar. As triangle, only the apex moved 100 px right (differs in one point). | 200 | picture | profile |
| outline-square.ad3 | Planar. 4 points of a 300 x 300 px square; 2 triangular faces. | 248 | picture | profile |
| outline-square-corner.ad3 | Planar. As square, only the top right corner moved 60 px right. | 248 | picture | profile |
| outline-tall-triangle.ad3 | Planar. 100 px wide, 400 px tall: shows that the longer side becomes 100 units. | 200 | picture | profile |
| outline-hexagon.ad3 | Planar. 6 points; 4 faces. | 344 | picture | profile |
| outline-dodecagon.ad3 | Planar. 12 points, the demo maximum; 10 faces. | 632 | picture | profile |
| outline-cylinder.ad3 | Revolved. (axis,200) (250,200) (250,400) (axis,400). 50 vertices, 72 faces. | 3320 | picture | profile |
| outline-frustum.ad3 | Revolved. As cylinder, only the second point moved to x=150: cut-off cone. | 3320 | picture | profile |
| outline-cone.ad3 | Revolved. (axis,150) (250,450) (axis,450). 26 vertices, 48 faces. | 2168 | picture | profile |
| outline-cone-low.ad3 | Revolved. As cone, only the first point moved down to y=300. | 2168 | picture | profile |

## Darning mushroom from the film

The twelve-point half-profile turns from a broad, shallow crown around a rounded rim, back under the head, and down a tapered handle with a clipped heel. The first and last points lie on the axis. Both versions were saved in Outline during the film and opened in a fresh 3D editor afterward.

| File | Geometry | Bytes | Reopened |
|---|---|---:|---|
| darning-mushroom-section.ad3 | Flat half-section in the XY plane. 12 vertices and 10 triangular faces. | 632 | Screenshot |
| darning-mushroom.ad3 | Closed 24-step turning. 242 vertices, 216 quadrilateral faces and 48 triangular faces. | 12,536 | Screenshot |

The files contain the default gray geometry. The film shows the later color, pose, and lighting in the live demo scene.
