# Pond skiff mainsail in Sailcut CAD 1.2.4

These files come from the filmed design made in the 2006 Debian i386 release. The sail ID is **Pond skiff main**. Sailcut CAD was written by Robert Lainé and Jeremy Lainé.

The skiff is 4,600 mm overall. The tack is 1,280 mm back from the stem and 380 mm up. The fore-triangle base and hoist are 1,120 and 3,400 mm, with 35 mm mast rake. The luff, foot, leech and gaff chords are 2,850, 1,650, 3,180 and 580 mm. Their rounds are 14, 35, 42 and 8 mm. The maximum luff and leech rounds fall at 45% and 55%. Foot and gaff use 50%. The gaff angle is 58° from the luff. Sailcut reported 3.41 m² in Dimensions during the take before the Mould edit.

The final bottom, middle and top depths are 2%, 11% and 5%. The middle profile is at 40% height. The luff shape coefficients from bottom to top are 1, 3 and 5. The corresponding leech coefficients are 0, 0.04 and 0.02. Twist is 10° and sheeting is 0°. The cross cut uses 12 mm seam allowance, a 20 mm leech hem and 10 mm other hems.

The definitions differ only in `clothW`. The 1,000 mm roll gives four pieces and the 600 mm roll gives six. Both definitions were opened with a fresh Sailcut process. Every export below uses the 600 mm sail. The rig embeds its six 3D panels at X/Y/Z zero and refers to the definition by basename. Launch Sailcut with this directory as its working directory to use **Reload** in the Rig viewer.

| File | Contents and picture source |
| --- | --- |
| pond-1000.saildef | Editable 1,000 mm version with four numbered pieces. Reopened in Sailcut |
| pond-600.saildef | Editable 600 mm version with six numbered pieces. Reopened development, assembled view |
| pond-600.sailrig | One sail from the narrow definition, embedded and linked by a relative source name. Reopened in Rig |
| pond-600-3d.dxf | 312 triangular 3DFACEs on six layers, 52 per panel. Reader render |
| pond-600-3d.txt | Six sets of sampled XYZ edges and their label records. Reader render |
| pond-600-3d.sail3d | Six sampled, assembled panel outlines. Imported in Rig, reader render |
| pond-600-flat.dxf | Twelve polylines on six layers, with a finished and a cut outline for each spaced panel. The coordinates are in millimetres. Use millimetres in the plotting program because this DXF omits units metadata. Reader render |
| pond-600-flat.sp4 | Six Carlson plotter records with a draw circuit, cut circuit and plotter label per panel. Each circuit has 56 XY points. All six cut contours span less than 600 mm across the roll. Reader render |
| pond-600-flat.txt | Six flat panels with finished and cut edges sampled in panel-local XY and text labels. Reader render |
| pond-600-hand.txt | Six records from **Export development → to Hand-plotting format**. Use the printed development for the tabulated hand-plotting offsets. Reader render |
| pond-600-flat.sail3d | Six pairs of finished and cut outlines at Z=0. Their local origins overlap in Rig. Imported in Rig, reader render with spaced panels |
| pond-600-data.pdf | One portrait A4 sheet printed with **Print → data**. Poppler render |
| pond-600-drawing.pdf | One portrait A4 page with the projected sail and seams, from **Print → drawing**. Poppler render |
| pond-600-development.pdf | Six landscape A4 pages with one fitted panel and its plot coordinates per page. All six pages rendered by Poppler |
| pond-600-development.ps | The same six development pages sent to PostScript via Qt's print dialog. All six pages rendered by Ghostscript |
