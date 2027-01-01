# Stratos PipeCAD 3.7.0.144: fine test drawings

PipeCAD is by AirSense Technology; this edition's program file credits KGS. Each file was made in the program from
../straight.pl (detector at X=-45 Y=0 Z=9, one pipe to X=-10, 4 mm endcap) by one action, then Save As.
Y is height; plan view shows X and Z, Z upwards. Metres and millimetres except `us.pl`.
The only edit outside the program: the text of `properties/FileName` (the save path) was emptied in each `.pl`.
The `.dxf` files are as PipeCAD wrote them. After a restart each edited `.pl` was opened again; pictures are in `screens/`.

| File | What differs from straight.pl |
|---|---|
| heater.pl | Heater box on the pipe at (-30, 0, 9). |
| trap.pl | Condensation trap, same place. |
| filter.pl | External filter, same place. |
| valve.pl | Valve (saved as QuickValve), same place. |
| psu.pl | Power supply unit placed at the same point (stored with the floor, not the pipe). |
| battery.pl | Batteries, same point, also stored with the floor. |
| label.pl | Floor label `LABEL` from (-35, 0, 22) to (-25, 0, 18): border, left, size 12, black. |
| lbold.pl | label.pl with Bold. |
| litalic.pl | label.pl with Italic. |
| lunder.pl | label.pl with Underline. |
| lnobord.pl | label.pl without the border. |
| lalign.pl | label.pl with the second Align choice (centred). |
| lsize.pl | label.pl with size 14. |
| lred.pl | label.pl with standard colour red. |
| display.pl | Display device at (-30, 0, 22). |
| expand.pl | Expansion housing at (-30, 0, 22). |
| iomod.pl | I/O module at (-30, 0, 22). |
| virtual.pl | TWO virtual detectors, at (-30, 0, 22) and (-21, 0, 20) (a click, then a drag, each placed one). |
| riser.pl | A vertical pipe from (-30, 0, 9) to (-30, 8, 9), drawn in front view. Saved with front view as the view. |
| oblique.pl | Detector "Oblique mode" ticked. |
| addr5.pl | Detector address 5. |
| dettype.pl | addr5.pl with the detector type changed to the next in the list (saved as SOLO). |
| us.pl | straight.pl converted by the program to English (US) units: feet and inches. |

| DXF export | Of |
|---|---|
| heater.dxf | heater.pl. The heater box is not in it: it shows the bare detector, pipe and endcap. |
| lred.dxf | lred.pl. One TEXT `LABEL`; the red colour is not carried. |
| riser.dxf | riser.pl. The rise is DXF Z. |

Not made here: FDS, HTML report and CSV (they need a calculation; one of each is in the parent folder), pipe labels,
curves, imported images, pipe stock and grid settings, project properties.

**DXF pictures are missing.** After the restart `heater.dxf` was imported into a new project, and the canvas in the
screenshot was blank (the imported drawing may have been outside the view); no usable picture was made of the other two
either. The three DXF files were checked by reading their entities, not by eye.
