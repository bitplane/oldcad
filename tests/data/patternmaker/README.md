# PatternMaker 7.5.2.3 test drawings

These PATs were saved in the free Basic Viewer. PatternMaker drew the geometry by running the original MAC files in macros. For the seam comparison, the program then applied Draw > Offset interactively. The PATs are unmodified saves. Keep the same-stem TXT files for the LaunchPad notes. The PNGs show the files opened again in PatternMaker. The app's title bar was cropped to omit its local path.

| Drawing | Contents | Reopened |
| --- | --- | --- |
| pocket.pat | Named closed rectangle on the blue Stitch layer. Corners (0,0), (6,0), (6,4), (0,4) in inches. | PNG |
| pocket-seam.pat | The same pocket plus a second closed outline, added using Draw > Offset, distance +0.5 inch. Outer corners (−0.5,−0.5), (6.5,−0.5), (6.5,4.5), (−0.5,4.5). | PNG |
| cuffs.pat | A pair of grouped cuffs. Both cut outlines are 6 × 4 inches, with a 1-inch round corner on the facing upper ends. Cuff A spans X 0–6 and Cuff B X 8–14, both Y 0–4. Each group contains a red open grain arrow and a red text label. The two facing edges have a vertex named Match at Y 2. | PNG |
| cuffs-notches.pat | The same cuffs, with one inward notch at each Match vertex, (6,2) and (8,2). The short blue ticks show after reopening. | PNG |
| cuffs-grade.pat | The same cuffs, with the rule Cuff end attached to Cuff A at (6,3). Nominal increments (0.25, 0.125) inch, and a breakpoint at layer 3 with (0.375, 0.25) inch. Basic displays the same base contours. | PNG |
| cuffs-marker.pat | The same cuffs, with cut contours carrying bundle counts A = 2 and B = 1. Marker origin (−1,−1) inches, width 20 inches, fabric Plain weave, style Cuffs, and one marker note. The marker area stays off. | PNG |
| marks.pat | A 7 × 3 inch placket with a custom closed diamond symbol inserted at (1,1.5) and (6,1.5) at scales 1 and 1.5. A dimension spans (0,3) to (7,3), anchored at (3.5,4). Basic was set to centimetres and displayed 17.78 cm. | PNG |
| Seed pocket.pat | The film's 8 × 6½ inch apron pocket, with rounded lower corners, a ½-inch turn-under, and two folds at the mouth. See the film drawing notes. | PNG |

fixture-measurements.mtb is an original synthetic measurement table made through **Settings > Create Measurements** with Leena's women template. Starting at the top of the reopened table, the values in inches are 14, 36, 30, 35, 39, 8, 14, 21, 16, 14, 5, 3.5, 7, 12, 7, 23, 40 and 10. Leena's supplied Basic Pants macro accepted the table. Its generated drawing was used for a local check.

calculator-shortcut.key is a program-saved shortcut map. Its one change from the default assignments in the tested session binds Calculator to Ctrl+K. The reloaded Hot Keys tab shows the binding restored after clearing it.

To reproduce, put the MACs in a collection folder beneath PatternMaker's installed `Shared\Designers` directory, use **File > New**, then **File > Macro** and select the appropriate MAC. Save through **File > Save As**. Use `draft.mac` for both pocket drawings and add **Draw > Offset**, +0.5 inch, before saving the second.
