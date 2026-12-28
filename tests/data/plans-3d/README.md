# Original Plans 3D 3.1 Demo output fixtures

These drawings were made in Plans 3D. The demo's native drawing writer is disabled. Its PostScript dialog and screen bitmap writer produced the unmodified data files here. A picture of every reopened file is in `reopened/` with `.png` appended to the original name. No bundled drawing was used.

| Files | Exact contents |
| --- | --- |
| `rectangle-3x2.ps`, `rectangle-3x2.eps`, `rectangle-3x2.ai`, `rectangle-3x2.iff` | One closed, unfilled rectangle on layer 0, from (0,0) to (3,2), made with `Rect 0,0 3,2`. Black default pen. |
| `rectangle-4x2.ps`, `rectangle-4x2.eps`, `rectangle-4x2.ai`, `rectangle-4x2.iff` | Same rectangle with its right edge moved to X=4. The screen output has the whole rectangle. The three paper outputs use the same scale and print window as the 3×2 rectangle. They clip the top and bottom strokes at the right boundary and omit the right edge. |
| `block-wireframe.iff` | A 3 by 2 by 1 block based at the origin, made with `Block3D 0,0,0 3,2,1`. The view is `SetView3D 50 35 60`. All wireframe edges are shown. |
| `block-hidden.iff`, `block-hidden.eps` | The visible 2D linework from the same block and view after **3D → Hide Lines → Keep Model**. The EPS has the flattened projection as two black stroked paths. |

**Paper settings.** Scale 1, centre (0,0), X and Y offsets 0.5 inches, print width 7.5 inches, print height 10 inches, default pen width 0.00666667 inch, B & W. The rectangles only differ in X size. Screen captures also include the program's title, crosshair and cursor readout, which can vary with pointer position.

**Read-back.** Ghostscript rendered both PostScript types. For the old Illustrator files, the render supplied the small operator prolog expected by Illustrator and issued `showpage` for the preview. These additions were made to the render input only. FFmpeg reopened the ILBMs, and Plans opened the 3×2 ILBM as its tracing background. The PLANS ARexx port was used for screen capture so the file path did not appear in the screenshot.

The footbridge from the film has its own drawing inventory and reopened pictures.
