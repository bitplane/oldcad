# EPANET 2.00.12 test drawings, one thing each (1 January 2027)

EPANET 2 is by Lewis A. Rossman of the U.S. EPA (Water Supply and Water Resources Division). Program 2.00.12, Windows,
run under Wine. 77 drawings. The plain first set (`pipe`, `demo`, `farm-water`) is in the folder above.

**How they were made.** For each drawing an input file with typed numbers was written, opened in EPANET with File > Open,
saved with File > Save As (`.net`), and exported with Export > Network (`.inp`), Export > Map (`.map`, and for some `.dxf`,
`.emf`). So the `.net` and every export are the program's own writing, but the objects were not clicked onto the map by
hand. Things an input file cannot say were set in the program before saving (named in the table). `backdrop.bmp` is our
own picture; `backdrop.net` refers to it as `C:\d\src\backdrop.bmp`.

**Reopening.** Every `.net` was opened again after the program was restarted, the file name checked in the title bar, and
a picture taken (`pictures/NAME.png`): the map, or the map with the editor that shows the changed value. The `.inp`, `.map`,
`.dxf` and `.emf` files were not reopened, except `curves-four-types.inp` (that is `curves-reimported`).

**Checked.** `notes/tools/fine_verify.py` reads every `.net` with `notes/tools/epanet_net.py` and compares it with the typed
numbers: all values match.

Unless said otherwise: map 0,0 to 10000,10000, units None, GPM, H-W. Base `pipe`: J1 (2000,5000) and J2 (8000,5000),
elevation 100, demand 0; pipe P1 J1-J2, length 1000, diameter 12, roughness 100, loss 0, Open.

## What the files show about the formats
- `.net` keeps coordinates in full (80-bit); `.inp` and `.map` round them to 2 decimals (`coords-small`: 0.001234,
  0.005678 become 0.00, 0.01); `.dxf` holds single-precision values (`coords-large`: X 123456789.25 becomes 123456792).
- Text with non-ASCII characters is UTF-8 in `.net` and Windows-1252 in `.inp` (`junction-accents`, `label-accents`).
- Opening an exported `.inp` makes every curve a PUMP curve and puts the old type in front of its description
  (`curves-reimported` against `curves-four-types`).
- The map colouring is not saved: `map-view.net` is byte for byte `pipe.net`; only its `.emf` shows the legend.
- A deleted pipe is gone from the file (`pipe-deleted`).
- A node without map coordinates is written with X and Y = -1E10 (`coords-none`).
- `junction-long-id`: a 31-character ID is kept.

## Not here
Analysis results (EPANET does not store them; `.rpt` and `.scn` are in the first set), `.bmp` copies (first set), flow units
other than GPM and LPS, legend colours and ranges, Preferences, Project > Defaults, calibration file names, printing options,
graph and table settings, and a hand-drawn version of each (the first set and the film drawing are hand-drawn).

## Files
| name | what is in it | pair of | formats | picture shows | reopened |
|---|---|---|---|---|---|
| `empty` | new project, nothing in it |  | net inp map | map | yes |
| `junction` | junction J1 at (5000,5000), elevation 100, demand 0 | `empty` | net inp map dxf | map + property editor | yes |
| `junction-elevation-123.45` | elevation 123.45 | `junction` | net inp map | map + property editor | yes |
| `junction-demand-250` | base demand 250.5 | `junction` | net inp map | map + property editor | yes |
| `junction-demand-pattern` | demand 250.5 with pattern PAT1 (0.5 1.0 1.5) | `junction-demand-250` | net inp map | map + property editor | yes |
| `junction-two-demands` | two demands: 10 "houses" with PAT1 and 20.5 "fire" without a pattern | `junction` | net inp map | map + property editor | yes |
| `junction-description-tag` | description "Market square", tag "zone-A" | `junction` | net inp map | map + property editor | yes |
| `junction-accents` | description "Éàüçñß øå 25°C µ ½", Windows-1252 bytes | `junction-description-tag` | net inp map | map + property editor | yes |
| `junction-emitter` | emitter coefficient 0.75 | `junction` | net inp map | map + property editor | yes |
| `junction-quality-source` | initial quality 1.25, source quality 2.5 type SETPOINT with pattern PAT1; quality parameter Chemical | `junction` | net inp map | map + property editor | yes |
| `junction-long-id` | ID ABCDEFGHIJKLMNOPQRSTUVWXYZ01234 (31 characters) | `junction` | net inp map | map + property editor | yes |
| `coords-negative` | junction at (-5000,-2500), map -10000..0 | `junction` | net inp map dxf | map + property editor | yes |
| `coords-large` | junction at (123456789.25,987654321.5) | `junction` | net inp map dxf | map + property editor | yes |
| `coords-small` | junction at (0.001234,0.005678), map 0..0.01 | `junction` | net inp map dxf | map + property editor | yes |
| `coords-none` | two junctions, only J1 has coordinates | `junction` | net inp map | map | yes |
| `elevation-negative` | elevation -12.5, demand -40 (an inflow) | `junction` | net inp map | map + property editor | yes |
| `reservoir` | reservoir R1 at (5000,5000), head 150 | `empty` | net inp map dxf | map + property editor | yes |
| `reservoir-head-pattern` | head pattern PAT1 | `reservoir` | net inp map | map + property editor | yes |
| `tank` | tank T1 at (5000,5000): elevation 100, levels 10/0/20, diameter 50, min volume 0 | `empty` | net inp map dxf | map + property editor | yes |
| `tank-sizes` | elevation 111, levels 5.5/1.25/15.75, diameter 40.5, min volume 500 | `tank` | net inp map | map + property editor | yes |
| `tank-volume-curve` | volume curve VC: (0,0) (10,8000) (20,20000) — curve type set in the Curve Editor | `tank` | net inp map | map + property editor | yes |
| `tank-mixing` | mixing model 2COMP, fraction 0.25, reaction coefficient -0.4 | `tank` | net inp map | map + property editor | yes |
| `pipe` | junctions J1 (2000,5000), J2 (8000,5000), elevation 100; pipe P1: length 1000, diameter 12, roughness 100, loss 0, open | `junction` | net inp map dxf emf | map + property editor | yes |
| `pipe-length-2500` | length 2500.5 | `pipe` | net inp map | map + property editor | yes |
| `pipe-diameter-6` | diameter 6 | `pipe` | net inp map | map + property editor | yes |
| `pipe-roughness-130` | roughness 130 | `pipe` | net inp map | map + property editor | yes |
| `pipe-loss-2.5` | loss coefficient 2.5 | `pipe` | net inp map | map + property editor | yes |
| `pipe-closed` | status Closed | `pipe` | net inp map | map + property editor | yes |
| `pipe-checkvalve` | status CV (check valve) | `pipe` | net inp map | map + property editor | yes |
| `pipe-reversed` | drawn from J2 to J1 | `pipe` | net inp map | map + property editor | yes |
| `pipe-reactions` | bulk coefficient -0.5, wall coefficient -1.5 | `pipe` | net inp map | map + property editor | yes |
| `pipe-description-tag` | description "High Street main", tag "cast-iron" | `pipe` | net inp map | map + property editor | yes |
| `pipe-3-vertices` | vertices (3500,7000) (5000,3000) (6500,7000) in that order | `pipe` | net inp map dxf emf | map | yes |
| `pipes-two-parallel` | second pipe P2 between the same nodes, through vertex (5000,6500) | `pipe` | net inp map dxf | map | yes |
| `pump` | reservoir R1 (2000,5000) head 100, junction J1 (8000,5000), pump PU1 with curve C1 = one point (600,150) | `pipe` | net inp map dxf | map + property editor | yes |
| `pump-curve-3-points` | curve C1: (0,200) (600,150) (1200,40) | `pump` | net inp map | map + property editor | yes |
| `pump-power-10` | constant power 10 hp instead of a curve | `pump` | net inp map | map + property editor | yes |
| `pump-speed-pattern` | speed 0.8, speed pattern PAT1 | `pump` | net inp map | map + property editor | yes |
| `pump-closed` | initial status Closed | `pump` | net inp map | map + property editor | yes |
| `pump-energy` | efficiency curve EC (300,60)(600,75)(900,65), energy price 0.12, price pattern PAT1 — curve type set in the Curve Editor | `pump` | net inp map | map + property editor | yes |
| `valve-prv` | junctions (2000,5000) (8000,5000); valve V1 diameter 12, PRV setting 50, loss 0 | `pipe` | net inp map dxf | map + property editor | yes |
| `valve-psv` | type PSV, setting 50 | `valve-prv` | net inp map | map + property editor | yes |
| `valve-pbv` | type PBV, setting 5 | `valve-prv` | net inp map | map + property editor | yes |
| `valve-fcv` | type FCV, setting 300 | `valve-prv` | net inp map | map + property editor | yes |
| `valve-tcv` | type TCV, setting 20 | `valve-prv` | net inp map | map + property editor | yes |
| `valve-gpv` | type GPV with headloss curve HL (0,0) (500,5) (1000,18) — curve type set in the Curve Editor | `valve-prv` | net inp map | map + property editor | yes |
| `valve-fixed-open` | fixed status Open | `valve-prv` | net inp map | map + property editor | yes |
| `label` | pipe drawing plus label "Label one" at (5000,7000) | `pipe` | net inp map dxf emf | map | yes |
| `label-anchored` | label anchored to node J1 | `label` | net inp map | editor dialog | yes |
| `label-accents` | label text "Éàüçñß 25°C µ ½ €" | `label` | net inp map dxf | map | yes |
| `label-long` | label of 200 characters ("abcdefghij" 20 times) | `label` | net inp map dxf | map | yes |
| `patterns` | PAT1: 3 factors 0.5 1.0 1.5 with description "Morning peak"; DAY: 24 factors 0.1, 0.2 ... 2.4 | `junction` | net inp map | editor dialog | yes |
| `curves-four-types` | curves PC (pump), EC (efficiency), VC (volume), HC (headloss), each with a description — curve types set in the Curve Editor | `junction` | net inp map | editor dialog | yes |
| `controls-none` | pipe drawing plus tank T1 (8000,8000) and pipe P2 J2-T1, no controls | `pipe` | net inp map | map | yes |
| `controls-simple` | three simple controls on P1: CLOSED AT TIME 5, OPEN AT CLOCKTIME 6:30 AM, CLOSED IF NODE T1 ABOVE 19.5 | `controls-none` | net inp map | editor dialog | yes |
| `controls-rule` | one rule-based control "full" closing P1 when T1 level is above 19 | `controls-none` | net inp map | editor dialog | yes |
| `units-lps` | flow units LPS (metric) | `pipe` | net inp map | options editor | yes |
| `headloss-dw` | headloss formula D-W | `pipe` | net inp map | options editor | yes |
| `headloss-cm` | headloss formula C-M | `pipe` | net inp map | options editor | yes |
| `options-hydraulic` | specific gravity 1.2, viscosity 1.3, trials 55, accuracy 0.0005, unbalanced STOP, default pattern PAT1, demand multiplier 2.5, emitter exponent 0.6 | `pipe` | net inp map | options editor | yes |
| `options-quality-age` | quality parameter Age | `pipe` | net inp map | options editor | yes |
| `options-quality-trace` | quality: trace from node J1, diffusivity 1.5, tolerance 0.02 | `pipe` | net inp map | options editor | yes |
| `options-reactions` | bulk order 2, tank order 2, wall order 0, global bulk -0.3, global wall -0.7, limiting potential 1.5, roughness correlation 0.5 | `pipe` | net inp map | options editor | yes |
| `options-times` | duration 72:00, hydraulic step 0:30, quality step 0:02, pattern step 2:00, pattern start 1:00, report step 3:00, report start 6:00, start clocktime 7 AM, statistic AVERAGED | `pipe` | net inp map | options editor | yes |
| `options-energy` | global efficiency 65, global price 0.15, price pattern PAT1, demand charge 4.5 | `pipe` | net inp map | options editor | yes |
| `title-notes` | title "Test network for title and notes", two lines of notes | `pipe` | net inp map | Project Summary | yes |
| `map-units-feet` | map units Feet, dimensions -100,-50 to 100,50; junctions at (-60,0) and (60,0) | `pipe` | net inp map dxf | Map Dimensions | yes |
| `map-units-meters` | map units Meters, dimensions -100,-50 to 100,50; junctions at (-60,0) and (60,0) | `pipe` | net inp map | Map Dimensions | yes |
| `map-units-degrees` | map units Degrees, dimensions -100,-50 to 100,50; junctions at (-60,0) and (60,0) | `pipe` | net inp map | Map Dimensions | yes |
| `backdrop` | our own 200x100 bitmap C:\d\src\backdrop.bmp as backdrop | `pipe` | net inp map emf | map | yes |
| `grid-225-junctions` | 225 junctions N0-0..N14-14 at (1000+570c, 1000+570r), elevation 100+r+c, demand 1+(r*c)%7; 420 grid pipes, reservoir R1 and pipe FEED |  | net inp map dxf emf | map | yes |
| `label-font` | label "Label one" in Tahoma Bold Italic 18 (set in the Label Editor; base is Arial 10) — Label Editor (font) | `label` | net inp map dxf emf | map | yes |
| `label-meter` | label turned into a meter: Meter Type Node, Meter ID J1 (set in the Label Editor) — Label Editor (meter) | `label` | net inp map | map | yes |
| `map-options` | Map Options changed: node size 6, node and link IDs shown, grey background — Map Options | `pipe` | net inp map emf | map | yes |
| `pipe-deleted` | pipe P1 deleted with the Delete button, the two junctions left — Delete button | `pipe` | net inp map dxf | map | yes |
| `map-view` | map coloured by link Roughness, with its legend (Browser, Map tab) — Browser, Map tab | `pipe` | net inp map emf | map | yes |
| `curves-reimported` | curves-four-types.inp, as the program exported it, opened again and saved: all four curves are now type PUMP and each description starts "PUMP: ", "EFFICIENCY: ", ... — opened from the exported .inp | `curves-four-types` | net inp map | editor dialog | yes |
