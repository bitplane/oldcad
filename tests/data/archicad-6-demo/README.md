The demo writes no drawing files (see ../notes/explored.md, "Saving"). Here:
- `import-r12.dxf`: made by us for import tests (hand-written, ENTITIES only). Layer LINES: line (0,0)-(8,0), circle centre (2,3) r 1.5, arc centre (6,3) r 1.5 0-180 deg; layer NOTES: text "TEST DXF 8 m" at (0,5.5) height 0.5.
- `import-r12-opened.png`: the DXF opened in the demo (1 unit = 1000 mm, font prompt skipped, Fit in Window). Circle, arc and text show; the line at y=0 is not visible in this picture (probably under the palettes at the bottom; not checked).
- `screen-render-of-house.png`: screen picture of the demo after Image > PhotoRender Projection of the test house (the 228x169 picture window at top left).

Added in round 2 (import files are copies of small test drawings of ours made for other programs):
- `import-r14.dxf`: AutoCAD R14 (AC1014) DXF with MTEXT strings (from our Home Plan Pro set). Opens ("R-14").
  `import-r14-dxf-opened.png`: texts arrive with literal braces, "{Bold big}", "{Italic}", "{Red}", "{Line one}{Line two}",
  "{PrintScale}"; several overlap in the middle. Red stays red.
- `import-r12.dwg`: AutoCAD R11/R12 (AC1009) DWG (from our DesignCAD set, mixed-v4). Accepted after a restart: the
  import dialog and then the font prompt appeared. The opened drawing was not looked at (no picture).
- `import-r12-with-line.png`: import-r12.dxf opened again, Fit in Window: the line at y=0 **is there** (bottom of the
  view, partly behind the floating palettes).

Added in round 3:
- `screen-plan-zone-area.png`: screen picture of the 8 x 6 m house (walls 0.25, window 1.5 x 1.2, door 0.9 x 2) with the zone stamp "Living Room, A: 41.250 m2".
- `screen-walkthrough-rendering.png`: the same, after Image > PhotoRender Projection (no roof).
- `import-r14.dwg`: AutoCAD R14 (AC1014) DWG, a copy of a small test drawing of ours made with another program. Opens ("R-14").
  `import-r14-dwg-opened.png`: opened in the plan window (R14 DWG, unit taken as about 1 mm, font prompt skipped, Fit in Window):
  text "Export probe" (partly under the coordinate palette), a circle, an ellipse, a triangle and a line, all in green.
