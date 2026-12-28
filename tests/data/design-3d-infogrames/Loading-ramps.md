# Loading-bay ramps

The model from the Design 3D 1.0 film contains two matching brown ramps and a blue loading-bay lip. A prepared wedge was resized in the editor. A second instance was loaded and moved across the bay. A separate prepared block represents the lip. The open strip between the ramps is the space reserved for the drain.

| Object | X | Y | Z |
|---|---:|---:|---:|
| Ramp 1 | −40 to 40 | −40 to −20 | 0 to 20 |
| Ramp 2 | −40 to 40 | 10 to 30 | 0 to 20 |
| Bay lip | −50 to −40 | −43 to 33 | 0 to 20 |

The tutorial uses one drawing unit per centimeter. X runs along each ramp, Y runs across the bay, and Z increases downward from the bay surface. Each ramp has an 80 cm run, a 20 cm width and a 20 cm rise. Their heels meet the blue lip at X −40 and Z 0. The inner edges at Y −20 and 10 leave 30 cm clear. The wheels are 50 cm apart at the centers of the ramps.

| Drawing | Contents | Reopened picture |
|---|---|---|
| Loading-ramps | Editable Object with three objects, 20 vertices, 16 facets and a 16-color palette. | Cold reopen in the editor |
| Loading-ramps.part | The same 20 vertices and 16 facets as one reusable Part. | Load Part |
| Loading-ramps.vso | VideoScape 3DG1 mesh with 20 vertices and 32 face records. The exporter writes each face in both directions. | Load VSO |
| Loading-ramps-wire | Flat 32086 export with 64 outlines from the four panes. | Preview from exported paths |
| Loading-ramps-solid | Flat 32086 export with 16 fill paths and 16 outlines from the enlarged perspective. | Preview from exported paths |
| Loading-ramps.iff | 640 × 256 IFF ILBM screen bitmap of the enlarged solid view. | Decoded bitmap at display aspect |
| Loading-ramps.asc | Text from the supplied DESIGN_ASC converter. The bare filename in the first line is the scene name. ASC_DESIGN reconstructed the native file byte for byte. | Round-trip Object opened in Design 3D |
| Loading-ramps.anim | Recorded ANIM attempt with the original six-frame input script. The writer left the outer length at `0x80000001` and emitted one complete ILBM with no delta frames. | Decoded opening frame |

The palette changes when the program imports VSO. The 32086 previews use the saved path order and palette. The outline records of the solid drawing can show edges that the editor's filled perspective hides.
