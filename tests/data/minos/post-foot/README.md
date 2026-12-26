# MINOS 2.2 shed-post splice

These drawings were made from an empty document while filming, in MINOS 2.2 by Régis Le Boité. The two timbers are 100 × 100 mm and span Z−450 to Z+450 when fitted. The sloping shoulders meet across a 160 mm straight lap at Y50. Each timber has two 12 mm through bores along Y, centered at X50 and at Z−90 and Z−10. The pitch is 80 mm.

| File | Contents | Reopened in |
|---|---|---|
| [post-foot-fitted.ids](post-foot-fitted.ids) | Two assembled cut solids, with the outlines, pulls and cutters in their construction history. | [MINOS](reopened-fitted.png) |
| [post-foot-apart.ids](post-foot-apart.ids) | The new foot is orange. The old post is shifted +250 mm in Y. Saved before adding the directional light. | [MINOS](reopened-apart.png) |
| [post-foot-apart.igs](post-foot-apart.igs) | The two exploded bodies converted to planar faces with POLD and exported in millimetres. | [MINOS IGES import](reopened-iges.png) |
| [post-foot-apart.wrl](post-foot-apart.wrl) | VRML 2.0 meshes of the two exploded bodies, with the foot orange and the post grey. | [Blender readback](reopened-vrml.png) |

Use `-REST` in a fresh MINOS session to open each IDS. MINOS shows the construction objects again on opening. The bars in those pictures are the original cutting tools. Use `-IGS>` in a fresh session to read the IGES file as loose faces. The Blender readback uses the VRML vertices, material colors and triangle indices, with positions converted from millimetres to metres.

The IDS reader verified two 72-face cut solids in each drawing and 32 vertices per bore rim. All 280 solid vertices match the IGES endpoints and the VRML positions to the precision checked. The VRML contains 284 triangles per body. The upper timber alone moved between the two IDS saves.
