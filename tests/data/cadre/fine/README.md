# CADRE 1.02: one of each, and pairs that differ in one thing

Program: CADRE 1.02 for Windows 3.1, by CADRE Analytic, May 1996 (shareware, unregistered). It works out frames of straight beams. Every model was made by typing the numbers into its forms (the Tools and Edit variants then changed with the menu named), saved by the program, and **opened again after a restart**, when the pictures were taken. Run in Wine 9.0 (32-bit). The numbers are made up to show the format; none is a design. The older set one folder up has complete structures (trusses, roofs, vibration with ten masses, free vibration).

## The files

| Ending | What it is |
|---|---|
| `NAME.FEM` | the model, the program's own file |
| `NAME.DTA` | its results: movements (static) or frequencies and shapes (vibration) |
| `NAME.SIC` | the flexibility table that the program writes before it solves a vibration |
| `NAME.TXT` | the program's "Print Input" report, printed to a file: a second opinion on the model |
| `NAME-R.TXT` | its "Print Results" report: a second opinion on the `.DTA`, plus member forces and reactions, which no other file has |
| `pictures/NAME.png` | the model opened again; `-bent` after solving (scale 10); `-num` with node numbers; `-turned` seen from above |

The reports use a comma between fields, except where the table of separators says otherwise. The program asks for names of at most 8 characters, so `TAPERED-R.TXT`, `TWOBEAM-R.TXT`, `LOADSCI-R.TXT`, `TACCENT-R.TXT` and the `BASE-*-s*.TXT` files were typed under shorter names (`TAPEREDR.TXT`, `B0.TXT` ...) and renamed here. The reports carry the date and time of printing.

### Field separators (the same two reports of `BASE`, printed again)

| Model report | Results report | Separator chosen |
|---|---|---|
| `BASE.TXT` | `BASE-R.TXT` | Comma |
| `BASE-s0.TXT` | `BASE-R-s0.TXT` | None |
| `BASE-s1.TXT` | `BASE-R-s1.TXT` | Tab |
| `BASE-s2.TXT` | `BASE-R-s2.TXT` | Arrow -> (in the file it is the single byte 0x15, not `->`) |
| `BASE-s4.TXT` | `BASE-R-s4.TXT` | SemiColon |

`NODEY` is printed with None, `NODEZ` with Tab, `REFZ` with Arrow and `NEG` with SemiColon.

### Others

| File | What it is |
|---|---|
| `BASEINC.DTA` | `BASE.FEM` solved with Solve, Incr. Displacement in 10 load increments. Pair of `BASE.DTA`: Y is -1.11111083797598 instead of -1.11111107318519 and the end also moves -5.55e-4 in X |
| `TWOBEAM.BMP` | a rectangle of `TWOBEAM`'s picture saved as a bitmap (drag over the picture, Save) |

## The models

Unless the row says otherwise, a model is `BASE` with the one change. Node and beam numbers are the ones typed.

| Name | Files | What is in it | Pair of | What differs | Pictures | Opened again |
|---|---|---|---|---|---|---|
| `BASE` | FEM, DTA, TXT, -R.TXT | Node 1 at 0,0,0 fixed, node 2 at 1000,0,0, third node 99 at 0,1000,0. One straight beam, definition 'Bar A' (AE 1e8, EIy 2e10, EIz 3e10, JG 4e10). Load 0,-100,0 at node 2 |  |  | `BASE`, `BASE-bent` | yes |
| `NODEY` | FEM, DTA, TXT, -R.TXT | Node 2 at 1000,250,0 | `BASE` | one coordinate (Y of node 2) | `NODEY`, `NODEY-bent` | yes |
| `NODEZ` | FEM, DTA, TXT, -R.TXT | Node 2 at 1000,0,250 | `BASE` | Z of node 2 | `NODEZ`, `NODEZ-bent` | yes |
| `REFZ` | FEM, DTA, TXT, -R.TXT | Third node 99 at 0,0,1000 | `BASE` | position of the third node (beam turned 90 degrees) | `REFZ`, `REFZ-bent` | yes |
| `NEG` | FEM, DTA, TXT, -R.TXT | Nodes 1 -1500.5,-250.25,-75.125; 2 -500.5,-250.25,-75.125; 99 -1500.5,-1250.75,-75.125 | `BASE` | negative and fractional positions (third node is below) | `NEG`, `NEG-bent` | yes |
| `BIG` | FEM, DTA, TXT, -R.TXT | Node 2 at X 25000000, 99 at Y 1000000. AE 7.5e15, EIy 8.25e18, EIz 9.125e19, JG 6.5e17. Load -125000000 in Y | `BASE` | large numbers, written as 2.5E+07 | `BIG`, `BIG-bent` | yes |
| `SMALL` | FEM, DTA, TXT, -R.TXT | Node 2 at X 0.00125, 99 at Y 0.001. AE 0.00075, EIy 2.5e-7, EIz 3.5e-7, JG 4.5e-8. Load -0.000015 in Y | `BASE` | small numbers, written as .00125 and 2.5E-07 | `SMALL`, `SMALL-bent` | yes |
| `EIZ` | FEM, DTA, TXT, -R.TXT | EIz 9e10 | `BASE` | EIz only | `EIZ`, `EIZ-bent` | yes |
| `NONAME` | FEM, DTA, TXT, -R.TXT | The same four numbers typed without Define | `BASE` | [Definitions] is empty and the beam's library number is 0 | `NONAME`, `NONAME-bent` | yes |
| `SPARE` | FEM, DTA, TXT, -R.TXT | Two definitions with the same numbers, 'Spare' then 'Bar A'; the beam uses 'Bar A' | `BASE` | an unused definition is kept; library number 2 | `SPARE`, `SPARE-bent` | yes |
| `SNAME` | FEM, DTA, TXT, -R.TXT | Definition named 'Räng 40x60 (3 mm) #2 / old' | `BASE` | accent, brackets, # and / in the name | `SNAME`, `SNAME-bent` | yes |
| `TAPERED` | FEM, DTA, TXT, -R.TXT | Tapered beam 'Bar T': AE 1e8, EIy 2e10, EIz 3e10, JG 4e10 at node 1; AE 5e7, EIy 1e10, EIz 1.5e10, JG 2e10 at node 2 | `BASE` | beam type 2, eight values | `TAPERED`, `TAPERED-bent` | yes |
| `PINNED` | FEM, DTA, TXT, -R.TXT | Pinned beam 'Bar P': AE 1e8, EIy 2e10, EIz 3e10, JG 4e10, YPINo 0.1, ZPINo 0.2, YPINa 0.3, ZPINa 0.4 | `BASE` | beam type 3, the four joint values all unequal | `PINNED`, `PINNED-bent` | yes |
| `TWOBEAM` | FEM, DTA, TXT, -R.TXT | Nodes 1 0,0,0 fixed; 2 1000,0,0; 3 1000,800,0; 99 0,0,1000. Two beams 1-2 and 2-3 of 'Bar A'. Load 50 in X at node 3 |  |  | `TWOBEAM`, `TWOBEAM-bent` | yes |
| `TWOSEC` | FEM, DTA, TXT, -R.TXT | As TWOBEAM, second beam 'Bar B' (AE 1.5e8, EIy 2.5e10, EIz 3.5e10, JG 4.5e10) | `TWOBEAM` | a second definition | `TWOSEC`, `TWOSEC-bent` | yes |
| `MIXED` | FEM, DTA, TXT, -R.TXT | Beams 1-2 straight 'Bar A', 2-3 tapered 'Bar T' (as in TAPERED), 3-4 pinned 'Bar P' (joints 1,0,1,0). Node 4 at 2000,800,0 fixed. Load 50,-70,0 at node 3 | `TWOBEAM` | three beam types in one model | `MIXED`, `MIXED-bent` | yes |
| `HINGE` | FEM, DTA, TXT, -R.TXT | Node 1 held in X, Y, Z and turning about X; node 2 held in Y and Z. Load: moment 5000 about Z at node 2 | `BASE` | bounds | `HINGE`, `HINGE-bent` | yes |
| `PUSH` | FEM, DTA, TXT, -R.TXT | Node 2 bound: X pushed 2.5, Y -3.75, turned 0.01 about Z; load of nothing | `BASE` | support movements instead of fixed | `PUSH`, `PUSH-bent` | yes |
| `ZEROB` | FEM, DTA, TXT, -R.TXT | Node 2 has a second bound with 0 typed for Y (the others free) | `BASE` | a movement of 0 | `ZEROB`, `ZEROB-bent` | yes |
| `LOAD6` | FEM, DTA, TXT, -R.TXT | Load 11,-22,33 and moments -44,55,-66 at node 2 | `BASE` | all six load values | `LOAD6`, `LOAD6-bent` | yes |
| `LOAD2` | FEM, DTA, TXT, -R.TXT | Load 5 in X at the fixed node 1 and -100 in Y at node 2 | `BASE` | two load rows | `LOAD2`, `LOAD2-bent` | yes |
| `NOLOAD` | FEM, DTA, TXT, -R.TXT | A load row of six zeros at node 2 | `BASE` | loads all zero | `NOLOAD`, `NOLOAD-bent` | yes |
| `LOADSCI` | FEM, DTA, TXT, -R.TXT | Load at node 2: 12500000, -0.00035, 123456789, -1.5e-9, 2.5e12, 0 | `BASE` | how large and small loads are written | `LOADSCI`, `LOADSCI-bent` | yes |
| `TMULTI` | FEM, DTA, TXT, -R.TXT | Title of three lines | `BASE` | line breaks inside the title | `TMULTI`, `TMULTI-bent` | yes |
| `TACCENT` | FEM, DTA, TXT, -R.TXT | Title 'über-Brücke: façade ±45° 10 µm (naïve)' | `BASE` | characters outside ASCII | `TACCENT`, `TACCENT-bent` | yes |
| `TLONG` | FEM, DTA, TXT, -R.TXT | Title of 40 words 'word01' to 'word40' (279 characters) | `BASE` | a long title | `TLONG`, `TLONG-bent` | yes |
| `TEMPTY` | FEM, DTA, TXT, -R.TXT | No title | `BASE` | an empty title | `TEMPTY`, `TEMPTY-bent` | yes |
| `IDLONG` | FEM, DTA, TXT, -R.TXT | Nodes numbered 12345, 67890 and 99999 | `BASE` | node numbers of five digits; see the beam's name | `IDLONG`, `IDLONG-bent`, `IDLONG-num` | yes |
| `IDZERO` | FEM, DTA, TXT, -R.TXT | Nodes numbered 0, -5 and 0.125 (third node) | `BASE` | zero, negative and fractional node numbers | `IDZERO`, `IDZERO-bent`, `IDZERO-num` | yes |
| `DBASE` | FEM, DTA, SIC, TXT, -R.TXT | Dynamic. Mass 0.05 at node 2, moves in Y only | `BASE` | [Operation] 3, mass instead of load | `DBASE`, `DBASE-bent` | yes |
| `DZ` | FEM, DTA, SIC, TXT, -R.TXT | Mass 0.05 at node 2, moves in Z | `DBASE` | the marked direction | `DZ`, `DZ-bent` | yes |
| `DALL` | FEM, DTA, SIC, TXT, -R.TXT | Mass 0.05 at node 2, all six directions, moments of inertia 300, 500, 900, centre at the node | `DBASE` | marks and inertia | `DALL`, `DALL-bent` | yes |
| `DCEN` | FEM, DTA, SIC, TXT, -R.TXT | As DALL with the centre at 1100,50,-25. The program ignored the centre typed into a new model, so it was set with Edit, Mass and saved again | `DALL` | centre of the mass | `DCEN`, `DCEN-bent` | yes |
| `DTWO` | FEM, DTA, SIC, TXT, -R.TXT | Model of TWOBEAM; masses 0.02 at node 2 and 0.035 at node 3, X, Y, Z | `DBASE` | two masses | `DTWO`, `DTWO-bent` | yes |
| `DIDS` | FEM, DTA, SIC, TXT, -R.TXT | DBASE with nodes numbered 200 (fixed) and 100 (mass) | `DBASE` | node numbers differ from places in the list | `DIDS`, `DIDS-bent`, `DIDS-num` | yes |
| `MESS` | FEM, DTA, TXT, -R.TXT | Nodes typed 30 (0,0,0), 10 (2000,0,0), 20 (1000,0,0), 5 (1000,700,0), 99; beams 20-10, 5-20, 30-20. Node 30 fixed, node 10 held in X,Y,Z. Load 40,-60,0 at node 5 |  |  | `MESS`, `MESS-bent`, `MESS-num` | yes |
| `GRID` | FEM, DTA, TXT, -R.TXT | 121 nodes (1 to 121, every 500 in X and Z, 11 x 11), third node 999, 220 beams. Corners held in X, Y, Z. Load -1000 in Y at node 61 |  |  | `GRID`, `GRID-bent`, `GRID-turned` | yes |
| `MESSRI` | FEM, DTA, TXT, -R.TXT | MESS after Tools, Re-Identify Nodes with 101 and step 2, saved with Save As | `MESS` | node numbers 101 to 109 | `MESSRI`, `MESSRI-bent`, `MESSRI-num` | yes |
| `MESSRO` | FEM, DTA, TXT, -R.TXT | MESS after Tools, Re-Order Nodes starting at node 30, 'keep numbering' answered Yes | `MESS` | nodes renumbered 1 to 5 in a new order | `MESSRO`, `MESSRO-bent`, `MESSRO-num` | yes |
| `MESSSE` | FEM, DTA, TXT, -R.TXT | MESS after Tools, Sort Elements | `MESS` | order of the beams | `MESSSE`, `MESSSE-bent` | yes |
| `MESSNS` | FEM, DTA, TXT, -R.TXT | MESS typed with Tools, Disable Autosort; 'Sort Now?' answered No | `MESS` | **broken by the program**: node list is sorted but the places in [Bounds] and [Loads] are those of the typed order, so supports and load act on the wrong nodes | `MESSNS`, `MESSNS-bent` | yes |
| `TWODEL` | FEM, TXT | TWOSEC with the second beam deleted (Edit, Elements, Delete) | `TWOSEC` | node 3 stays, marked unjoined, with its load; 'Bar B' stays in [Definitions]. Not solved, so no .DTA | `TWODEL` | yes |

## Pictures that look alike

Most pairs differ in something the picture doesn't show (a section, a title, a load, a node number), so their pictures are the same: there the picture only shows that the file opened (the name was checked in the menu bar). `-bent` looks straight where nothing moves across the view: `HINGE` (only turns), `NOLOAD`, `SMALL`, `LOADSCI` (too small to see at this scale, or along the bar), and the vibrations `DZ`, `DALL`, `DCEN`, whose first mode goes towards the viewer. `GRID` lies flat in X and Z, so it shows as a line until turned. `TWODEL` has no bent picture: it says "Improper node in load: 3".

## What isn't here

- **DXF**: needs a registered copy.
- **Merge** (Tools): stops Wine with an error in `winevdm.exe`, as it did on another Wine version before. So no merged model.
- **Free vibrations**: only the older set's `VIBFREE.DTA`. A single mass gives "No modes available".
- **Screen Edit**: only the older set's `EDITED`.
- Printing the picture on paper, and the clipboard: no file.
- Units, colours, layers, text, symbols: the program has none.
- Very long or accented file names: 8 characters at most.

## Reading them

`../../notes/readcadre.py` reads `.FEM`, `.DTA` and `.SIC`; all of them here read. `../../notes/checkcadre.py FOLDER` compares the models and results with the program's own reports: 46 model and 45 result reports, no differences (to the digits printed). The typed numbers were compared with the files by script and agree; where the program did something other than what was asked (`DCEN`'s centre at first, the node places in `MESSNS`), the table says so. Member forces and reactions in the `-R.TXT` files are not in any other file and the reader doesn't read reports. Layout: `../../notes/format.md`.
