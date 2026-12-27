# Seedling watering can in Sheet Lightning 3.60

The design has an open cylindrical body, Ø60 × 100 mm, and a tapered spout,
Ø26 at the tee and Ø14 at the mouth. The spout starts on the body axis 60 mm
below the rim and rises at 60° from vertical. The two filmed drawings differ in
the spout's length. After the Parametric System transfers the revision back,
the base is the new height datum and the rim is at z = 100 mm.

| File | Contents | Picture |
| --- | --- | --- |
| `SEED90.GRD` | Filmed short checkpoint. The spout is 90 mm along its axis and its lower lip is 21.06 mm below the rim. | Reopened in Sheet Lightning |
| `SEED136.GRD` | Filmed revision. Spout length 136 mm. Its lower lip is 1.94 mm above the rim. | Reopened and cut in Sheet Lightning |
| `SEEDSH.GRD` | The 136 mm design with both cut patterns placed side by side in Arrange → Pattern. | Reopened sheet layout in Sheet Lightning |
| `SEED136.GRP` and `SEED136.PAR` | The arranged revision saved as a parametric group and its companion list of retained sizes, titled “Seedling watering can”. Keep the pair together and open the PAR in the Parametric System. | Reopened parametric group |
| `SEEDF.DXF` | Stacked flat patterns. Layer L0 contains the body and spout outlines, L1 the body hole and L2 the ruling lines. | DXF read back |
| `SEEDF.HGL` | Filmed HP-GL pattern at 40 plotter steps per mm. The body is 188.50 × 100.00 mm unrolled. The cut spout fits in 70.075 × 109.775 mm. | HP-GL read back, body in Sheet Lightning, spout in Sheet Lightning |
| `SEEDM.DXF` | Cut 3D export. Layer L3 contains 54 faces and 51 lines. | DXF read back |
| `SEEDW.DXF` | Cut wire model export. Layer L3 contains 298 lines. | DXF read back |
| `SEEDSH.DXF` | DXF Sheet export. The two patterns keep their positions on the arranged sheet. | DXF read back |
| `SEEDSH.HGL` | HP-GL Sheet export with the arranged patterns and plotter border. | HP-GL read back |
| `SEEDSH.TXT` | XY-Coords Sheet export with the element axes, pattern outlines and ruling lines rounded to whole units. | XY coordinates read back |
| `seedling-can-a4.pdf` | Paper trial page from the filmed HP-GL output, with a 60 mm base circle and a 100 mm print scale. | Printable pattern |

Open the GRD files with **File → Load**. Use **Scene → Centre View** to frame
the drawing and **Compute → Cut_3D_Model → ALL** to recalculate the joint before
viewing or exporting patterns. Both filmed GRDs and the HP-GL pattern from
the reopened model matched the separately rehearsed files byte for byte.

Print the paper trial at Actual Size and check the 100 mm rule. Cut the hole
while the body is flat, then tape the edges together and fit the wide end of
the spout into the hole. Add the base from below. The paper pattern uses
edge-to-edge seams and the model has zero thickness.
