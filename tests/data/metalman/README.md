# Original MetalMan 2.0 test parts

Both views came from the same new part made in MetalMan on blank stock. The single hand-edited input between the two states was the brake angle. Native drawing files are unavailable because the evaluation build produced no output from Save, Save As, Export or Print. The PNGs show the in-session part and reports.

## Punched flange

- Sheet aluminum, 2024-T3, 2.0000 × 2.0000 in. Nominal and actual thickness 0.0500 in.
- One round 1/16-in punch at flat X 0.5000, Y 1.0000. The toolbar size display reads .062 in. It is marked P1 in the Shop Pattern.
- One straight upward angle brake of 1/32-in inside radius (displayed .0313), across the X direction, near the lower edge in Top view. At 90° the centerline was placed at flat Y 0.5000 in. The left end is at the left stock edge and the drag ends about 0.2500 in past the right edge. B1 marks the brake. The default material K-factor is 0.4000.
- The 60° state was made by setting the same operation's **Angle (degrees)** in Properties to 60. Smart Referencing kept the outside dimension displayed as 0.5410 in. The flat centerline therefore moved slightly as the bend deduction changed. The raw size, actual thickness, tooling, hole and reference settings were preserved. The guide provides the complete construction sequence.

| State | Folded outer dimensions in inches | MetalMan design | Flat Shop Pattern |
| --- | --- | --- | --- |
| 90° up | 2.0000 × 1.5410 × 0.5410 | Isometric | Top with P1 and B1 |
| 60° up | 2.0000 × 1.7697 × 0.4935 | Isometric | Top with P1 and B1 |

## Files written by MetalMan

MetalMan wrote these text files as the report windows were opened. The sample vendor identity in QuikQuote and QuikProto is the factory-supplied MetalManufacturing Inc. profile. The generated files carry no workshop identity or host path. QuikQuote output can be identical between the angles because the shop, stock and count of each operation are the same.

| Report | 90° | 60° |
| --- | --- | --- |
| QuikSpec mechanical data, folded | Text · on screen | Text · on screen |
| QuikQuote cost and time estimate | Text · on screen | Text · on screen |
| QuikProto shop operations | Partial file | — |

QuikProto wrote the header, stock and the first machine heading, then faulted. The exact partial file is included. The two geometry states could only be photographed during the session. They could not be reopened as drawings, and the screenshots are not inputs to the MMO reader.
