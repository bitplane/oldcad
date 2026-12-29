# My Pattern Designer 1.05 (demo) test data

All made 2026-12 in the demo under Windows 98 SE + IE 6, from invented measurements. The guest clock said
15 January 2007, which is the date inside the files. The demo cannot save patterns (.pat), so there are measurement
sets and PostScript prints only. Program by My Pattern Designer, LLC (design: Kaaren Hoback, Robert Clardy, Greg
Hightower; programming: Robert Clardy, Greg Hightower; web services: Craig Clayton; from Help > About).

Formats: `../notes/format.md`. Reader: `python3 -I ../notes/tools/mpdread.py FILE...`

## measurements/ (.mea, one line of text)
Each was saved with the program's Save, and the file name is the set's name. **Values are stored in inches.**

| file | made with | differs from "Test Set A" |
|---|---|---|
| `Test Set A.mea` | Wizard, Misses': height 66, bust 37, waist 29, hip 39, inseam 30 | (base) |
| `Set A Arm 26.mea` | Shoulder to Wrist 26 instead of 24 7/8 (Wizard > Advanced) | name, arm_length, elbow_depth, arm_length_entered |
| `bust-39/Test Set A.mea` | bust 39 instead of 37 | 30 fields, computed from the bust; same name |
| `saved-in-cm/Test Set A.mea` | saved while Settings said centimetres | nothing: byte for byte the same |
| `Test Set M.mea` | Wizard, Men's: height 70, chest 40, waist 34, hip 40, inseam 32 | 70 fields |
| `Odd & 'Name' (2) #50% a-b, c.mea` | a copy of Test Set A saved under this name | name only |
| `after-dress-shop-import/Test Set A.mea` | what Size > Import Measurements left behind with no Dress Shop installed | **the same record twice on one line** (1175 bytes, not 593) |

`MPDSettings.txt`: the settings file at the end of the session: inches, fractions, colour. `compChart=1` (Complete
Chart shown, set by the import above) and `Demo=2` (View Intro Demo used once).

Every file above was reopened after a restart of Windows (Size > Load Measurements, then the Wizard's Advanced view),
with a picture of each: `pictures/reopen-<row>-chart.png` (`test-set-a`, `set-a-arm-26`, `bust-39`, `saved-in-cm`,
`test-set-m`, `odd-name`, `after-dress-shop-import`). The doubled file opens as an ordinary "Test Set A": nothing on
screen shows that the record is there twice. The long name is cut off by the width of the name box.

## print/ (PostScript from "Apple Color LW 12/660 PS" to FILE:, 600 dpi, US Letter)
Each has a picture of the same name in `pictures/`, rendered with Ghostscript (several pages are tiled into one
picture, grey lines between them). These are renders of the print file; the program cannot open a print again.
All use the set "Test Set A" (bust 37) unless the name says arm26. "Blouse" is the Casual Blouse fit test.
"blouse11" is the same draft after Done Printing, when the program calls it "#11 Blouse" and Options > Pattern
Settings apply. Settings are inches, colour, seam 5/8, hem 5/8 unless said.

| file | content | pair |
|---|---|---|
| `blouse-front-set-a-25` | Casual Blouse Sloper, front left, 25%, 1 page | with `-arm26`: identical line work, only name and time differ |
| `blouse-front-arm26-25` | same, set "Set A Arm 26" | |
| `blouse-sleeve-set-a-25` | sleeve, 25%, height 28" | with `-arm26`: height 29", 227 segments differ |
| `blouse-sleeve-arm26-25` | sleeve with the longer arm | |
| `blouse-sleeve-set-a-100` | sleeve full size, 9 pages (3 x 3) | |
| `blouse11-front-seam-5-8-25` | front, 25% | base for the five below |
| `blouse11-front-seam-1-25` | seam allowance 1" | total width 13" instead of 12" |
| `blouse11-front-bw-25` | "Show patterns in color" off | all grey; fewer segments (815 against 1234) |
| `blouse11-front-cm-25` | "Use centimeters" | labels in cm (11.43 cm, 31 x 72 cm) |
| `blouse11-front-dark-25` | "Make pattern lines dark and bold" | thick lines |
| `blouse11-front-noseam-25` | "Never show seam allowances" | no cutting line; 11" x 27" |
| `blouse11-front-100-by-rows` | full size, 8 pages: A1, B1, A2, B2 ... | |
| `blouse11-front-100-by-columns` | "Print by columns": A1-A4 then B1-B4 | same line work, other page order |
| `pants-front-set-a-25` | Pants Sloper front, 2 pages | |
| `torso-front-set-a-25` | Torso Sloper front, 2 pages (the long red line past the hem is the program's own drawing) | |
| `bodice-front-set-a-25` | Bodice Sloper front, 1 page | |
| `fabric-layout-blouse-45in-folded` | File > Fabric Layout > Print: blouse front, back, sleeve on 45" folded | **a bitmap**, not vectors |
| `measurement-chart` | Print button on the Wizard: the dialog printed as a web page, right side cut off | footer holds the program's default install path |

Checked: no user, machine or account names in any file.
