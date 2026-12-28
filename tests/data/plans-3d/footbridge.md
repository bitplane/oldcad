# Garden footbridge from Plans 3D 3.1 Demo

The film layout uses 12 closed 3D blocks on layer 0. X runs along the bridge, Y across it and Z up. All model sizes below are inches.

| Timber | Count | Size X × Y × Z | Lower corner |
| --- | ---: | --- | --- |
| Sill | 2 | 6 × 32 × 6 | X=0 and 66, Y=2, Z=0 |
| Stringer | 2 | 72 × 4 × 6 | X=0, Y=4 and 28, Z=6 |
| Deck board | 8 | 8.5 × 36 × 2 | X=0.25, 9.25, 18.25, 27.25, 36.25, 45.25, 54.25, 63.25, Y=0, Z=12 |

The sill faces are 60 inches apart. The story places a 48-inch ditch between them, with six inches of ground between each edge and its sill. The deck has seven half-inch gaps and a quarter-inch setback at each end. The drawing contains the timber layout. The ditch, railings and fasteners are outside its scope.

The model view is `SetView3D 220 55 68`. **3D → Hide Lines → Keep Model** creates the visible 2D edges at that angle in a second drawing. **Full** in Write Postscript fitted the page at scale 0.0769902 with projected centre X=−24.6016, Y=−11.6533. The page has a 7.5 × 10 inch print area, 0.5-inch X and Y offsets, B & W shading and default pen width 0.00666667 inch.

| Original file | Contents | Reopened picture |
| --- | --- | --- |
| Footbridge.eps | The film's EPSF-2.0 export of the hidden-line projection. | EPS read-back |
| Footbridge.ps | A PostScript print file from a repeat of the hidden-line pass on the same model, with the complete far sill visible. | PostScript read-back |
| Footbridge.ai | The same visible edges as early Illustrator EPSF-1.2. | Illustrator read-back |
| Footbridge-full.eps | EPSF-2.0 of the repeat pass, paired with the film EPS to show the two hidden-line results. | Alternate EPS read-back |
| Footbridge.iff | The Plans screen showing the repeat hidden-line pass. | ILBM read-back |
| Footbridge-wire.iff | The Plans screen showing the original wireframe at the same angle. | Wireframe ILBM read-back |

The filmed EPS and the Illustrator export rendered pixel for pixel alike in Ghostscript. A separate hidden-line pass on the same rebuilt model kept an additional corner and edges on the far sill. The print file and alternate EPS from that pass rendered pixel for pixel alike. The Illustrator preview supplies the older Illustrator operators in a temporary input. FFmpeg reopened the 640 × 512 ILBM bitmaps. The screen exports include the Plans interface and its coordinate display.

The demo disables native model saves. To rebuild the editable model, run the model commands in a blank drawing.
