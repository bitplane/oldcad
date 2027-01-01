# PV Elite (DOS demo, version 1.0, 1995): one of each

PV Elite draws and calculates pressure vessels. It is by COADE Engineering Software. These vessels were made in the maker's demo to test a file format. **They are made-up shapes, not designs for real pressure vessels.** No maker's sample is among them and no names are in them.

This set adds to the folder above (34 vessels with several things each): here most files hold one thing, and differ from a base in one thing.

## Formats

| File | What it is |
|---|---|
| `NAME.PVI` | the vessel. The only format that holds one |
| `NAME.PCX` | the program's own picture export (`Dump Graphics to PCX`), made after opening the file again. 640x480, black on white, with ruler, file name and date |
| `NOZ1.LIS` | the text report of `NOZ1`, Input Echo. It shows the demo's fixed wall, pressure and corrosion allowance, not the typed ones |
| `pictures/NAME.png` | the screen after a restart with the file opened again: the Define page, or for settings and heading files the page that holds the value |

The program has no DXF or other drawing export. Every `.PVI` here was opened again after a restart, and the title bar was checked before the picture was taken.

## How they were made

By script, with the mouse and keys, in DOSBox-X (`../../notes/scripts/`). Every value was typed, or is what the form itself fills in, as the table says. Lengths are feet, diameters and walls inches. Unless the table says otherwise a file is `SH1` with the one change.

| File | Pair of | What is in it | Opened again |
|---|---|---|---|
| `SH1` |  | The base of most pairs: one shell, standing: 36 in inside, 6 ft long, wall 0.5 in, SA516-70, joints 10 and 20, nothing else typed | yes |
| `SHH` | `SH1` | lying (Flip) | yes |
| `SHDIA` | `SH1` | inside diameter 37 | yes |
| `SHLEN` | `SH1` | length 7 ft | yes |
| `SHTHK` | `SH1` | wall 0.625 | yes |
| `SHCORR` | `SH1` | corrosion allowance 0.125 | yes |
| `SHWIND` | `SH1` | wind load multiplier 1.35 | yes |
| `SHEFF` | `SH1` | efficiencies: long 0.85, round 0.7 | yes |
| `SHPI` | `SH1` | internal pressure 150 psig | yes |
| `SHTI` | `SH1` | temperature for internal pressure 400 F | yes |
| `SHPE` | `SH1` | external pressure 15 psig | yes |
| `SHTE` | `SH1` | temperature for external pressure -20 F | yes |
| `SHNODE` | `SH1` | joints numbered 110 and 120 | yes |
| `SHMAT` | `SH1` | material SS430-PL from the list (Stainless Steel) | yes |
| `SHBIG` | `SH1` | very large: 600 inside, 200 ft long, wall 6 | yes |
| `SHSMALL` | `SH1` | very small: 6.625 inside, 0.25 ft long, wall 0.0625 | yes |
| `SHFRAC` | `SH1` | not whole: 35.4375 inside, 5.123456 ft long, wall 0.28125 | yes |
| `NOZ1` | `SH1` | one nozzle N1: 2 ft up, 4 in, 0 degrees, SCH 10, class 150, GR 1.1. The base of the nozzle pairs | yes |
| `NOZANG90` | `NOZ1` | angle 90 | yes |
| `NOZ270` | `NOZANG90` | angle 270. The picture is the same as at 90 | yes |
| `NOZSIZE` | `NOZ1` | size 6 in | yes |
| `NOZSCH` | `NOZ1` | schedule SCH 160 | yes |
| `NOZCLS` | `NOZ1` | class 300 | yes |
| `NOZGRD` | `NOZ1` | flange grade GR 1.2 | yes |
| `NOZBLIND` | `NOZ1` | blind flange Y. The picture is the same as NOZ1 | yes |
| `NOZWT` | `NOZ1` | overriding weight 123 lb. The picture is the same as NOZ1 | yes |
| `NOZDIST` | `NOZ1` | distance 4.5 ft | yes |
| `NOZNAMEL` | `NOZ1` | name typed as NOZZLE-NAME-1234567890; 16 characters are kept | yes |
| `NOZTWO` | `NOZ1` | two nozzles: N1 as in NOZ1, and N2 at 4 ft, 6 in, 180 degrees | yes |
| `NOZDEL` | `NOZTWO` | the same two, then N1 deleted with the form's Delete button: only N2 is left in the file | yes |
| `RING1` | `SH1` | stiffening ring R1 at 3 ft, 37 inside, 43 outside, 0.5 thick | yes |
| `PLAT1` | `SH1` | platform P1 at 3 ft, 0 to 180 degrees, 500 sq in, 900 lb | yes |
| `TRAY1` | `SH1` | trays T1 from 1 ft: 3, 12 in apart, 20 lb a sq ft, 2 in of liquid of 50 lb a cu ft | yes |
| `LEG1` | `SH1` | legs L1 at 1 ft: 2 in from the wall (stored as a circle of 41), 4 legs W8X24, 5 ft long | yes |
| `LUG1` | `SH1` | lugs LG1 at 3 ft: 4 on a circle of 44, 10 high, 8 wide, 30 lb each | yes |
| `WT1` | `SH1` | weight W1 of 500 lb at 2 ft | yes |
| `FORCE1` | `SH1` | force F1 at 5 ft: 100, 200, 300 lb; moments 40, 50, 60 | yes |
| `PACK1` | `SH1` | packing PK1 from 1 ft, 3.5 ft high, 25 lb a cu ft | yes |
| `LIQ1` | `SH1` | liquid LQ1 from 0, 4 ft high, 60 lb a cu ft | yes |
| `INS1` | `SH1` | insulation IN1 from 1 ft, 4 ft high, 3 in thick, 12 lb a cu ft | yes |
| `LIN1` | `SH1` | lining LN1 from 0.5 ft, 5 ft high, 2 in thick, 140 lb a cu ft | yes |
| `SAD1` | `SHH` | saddle S1 at 1.5 ft: 6 wide, 24 high, 120 degrees, plate 0.5, wear plate 8 x 0.375, 132 degrees | yes |
| `ELLI1` |  | one elliptical head alone: 36, straight edge 0.25 ft, factor 2, curve down | yes |
| `ELLIUP` | `ELLI1` | the same, turned with Flip as the first part: it lies, curve to the left | yes |
| `TORI1` |  | one torispherical head: crown 36, knuckle 2.16 (the form's own values) | yes |
| `HEMI1` |  | one half sphere, straight edge 0.25 ft | yes |
| `FLAT1` |  | one welded flat head, attachment factor 0.2, 0.5 ft (the form's own values) | yes |
| `FLANGE1` |  | one flange: 1.5 ft, outside 43.2, 4.5 thick, no hubs (the form's own values) | yes |
| `SKIRT1` |  | one skirt: 5 ft, 36 at the foot, base ring 36 to 43.2 and 5 thick (the form's own values) | yes |
| `CONE1` |  | one cone: 36 at the bottom, 24 at the top, 3 ft, cone length 36 in | yes |
| `TWO` | `SH1` | two shells like SH1 on each other, joints 10, 20, 30 | yes |
| `DELPART` | `TWO` | three shells, then the third deleted: nothing of it is left | yes |
| `INSPART` | `TWO` | two shells, then Insert on the lower one and 15 typed as its upper joint: three shells, in the file in the order of the vessel | yes |
| `SDPRES` | `SH1` | Global: design internal pressure 150 | yes |
| `SDTEMP` | `SH1` | Global: design internal temperature 400 | yes |
| `SMISC` | `SH1` | Global: miscellaneous weight 7 % | yes |
| `SBOX` | `SH1` | Global: the first design box ticked (wall thickness for internal pressure) | yes |
| `SWIND` | `SH1` | Wind: speed 95 instead of 70 | yes |
| `SWCODE` | `SH1` | Wind: code UBC instead of ASCE | yes |
| `SWUSER` | `SH1` | Wind: code USER DEFINE with 21 psf up to 10 ft and 34 psf up to 30 ft | yes |
| `SSCODE` | `SH1` | Seismic: code ASCE-93 instead of UBC, with the values that the form then shows (0.05, 2, 1.5) | yes |
| `HD1` | `SH1` | heading line 1: FIRST LINE | yes |
| `HDLONG` | `SH1` | three heading lines of 64 characters each (line 3 was typed longer and cut) | yes |
| `TTL1` | `SH1` | title page: one line, ONE TITLE LINE | yes |
| `TTLBIG` | `TTL1` | title page: 30 lines, TITLE LINE 01 to 30, with a Return after each | yes |
| `HIGHCHR` | `HD1` | heading line 1 holds bytes above 127, typed on a German keyboard layout (see below) | yes |
| `BIG` |  | 42 parts and 73 details: see below | yes |

## Notes on some files

- `BIG`: standing: elliptical head, 40 shells of 36 x 2 ft, elliptical head (turned with Flip so that it closes the top). On parts 2 to 13, five 2 in nozzles each, `Npp-1` to `Npp-5` (pp = part) at 0.2, 0.6, 1, 1.4 and 1.8 ft and 0, 90, 180, 270 and 45 degrees. A platform on parts 14 to 19 (`P14`..: 1 ft, 0 to 180, 300 sq in, 400 lb). Insulation on 20 to 22 (`IN20`..: 0 ft, 2 high, 2 thick, 8). Trays on 23 to 26 (`T23`..: 0.5 ft, 2 of them 12 in apart, 20, 2 in of liquid of 50).
- `HIGHCHR`: on a German keyboard layout the keys for o-umlaut, a-umlaut, u-umlaut, sharp s, O-umlaut and the section sign were typed. The file holds `F6 E4 FC DF D6 A7` (their codes in Latin-1), and the program draws those codes with its PC font, as a division sign, Sigma and so on. The picture shows that. It is how high bytes are stored, not a way to type accents.
- `ELLIUP`: the name was meant for a head turned over. Flip on the only part of a vessel lays the vessel down instead.
- `NOZANG90` and `NOZ270` give the same picture: the program draws both sides as a circle in front.

## Not here

- An empty vessel: the program will not save one (`'To Node' is not Defined.`), and New alone writes no file.
- Other units: `NOZZMM` and `NOZZSI` in the folder above. Toriconical cones, a skirt with top ring and gussets: `TORICONE` and `SKIRT` there.
- Pairs of their own for the other settings (hydrotest, construction, service, radiography, projections, lowest metal temperature, load cases, three of the four design boxes), for NBC wind, and for NBC and ASCE-88 seismic. `SETTINGS` in the folder above holds many of them together.
- Other leg profiles and orientations, user-defined materials.
- Accented letters of the PC's code page: Alt with the number pad did not arrive.
