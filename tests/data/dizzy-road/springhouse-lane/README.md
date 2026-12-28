# Springhouse lane

This is the drawing saved in the film using Paul Kunkel’s July 1994 PC build of Dizzy. It uses local feet. An 80-foot eastbound tangent leads into a 60-foot-radius left turn, then a 90-foot northbound tangent. The lane is 16 feet wide. The springhouse footprint belongs to the companion plot.

| File | Contents |
| --- | --- |
| SPRING.ASC | Five controls, ten stakes along the centerline (6–15), ten along the left edge (16–25) and ten along the right edge (26–35). Points 36–41 support the TDS point list. Point 42 is the TDS road start. |
| SPRING.SEQ | One baseline, `.1 2 -3 4 5`. Point 3 is the center of the horizontal curve. |
| SPRING.PVI | Profile with a five-percent climb easing onto the level through a 60-foot vertical curve centered at 1+20. |
| SPRING.SUP | A two-percent crown on the approach, transitioning from 1+00 to 1+40 into a left-side fall of 4% and a right-side rise of 4%. The crown returns from 1+75 to 2+10. |
| SPRING.PL5 | Direct-form TDS point list. Its point IDs refer to the saved ASCII coordinates. |
| SPRING.RD5 | TDS road with horizontal elements, template references and cross-slope transitions. Its vertical records end at 1+50, so retain the PVI for the outgoing grade. |
| SPRING.RL | Geodimeter roadline. Radius field `64=-60.000` marks the left turn. |

At station 1+20, points 16, 6 and 26 have respective elevations of 105.385, 105.625 and 105.705 feet. The right edge is 0.320 feet above the left.

The companion plot uses the actual saved coordinates and roadline. The first and second DOS pages show the saved stake list. The reopened Dizzy session shows that point 43 follows the 42 saved records. To reopen, run `DIZZY`, select `SPRING.ASC`, sequence line 1 and profile `SPRING`, then accept the defaults. The TDS and Geodimeter exports were inspected as files.
