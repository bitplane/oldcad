# Finer test files, Sétra Piste 5 demo 5.05 (Sétra, CITS/EPI, Bagneux, France)

Made on 1 January 2027 in the program (Wine 11), from our own numbers. Angles: gisement, grades. Metres.
`-` in "pair of" means a starting file. The first plain set is one folder up.

- Plan (`.dap`) and long profile (`.dpl`) files: commands typed on the command line; the program writes the file as you go.
  `.Hap`/`.Hpl` (history) and `.Eap`/`.Epl` are kept as first written. **Opening a file again starts its history afresh**,
  so the reopen pass was made on copies.
- `.PIS`: `TAB A1 PIS` from a plan file; ground typed in *Calcul > Terrain* or interpolated; levels with `TAB` in a long profile.
- `.SEM`: *Fichier > Importer > Semis de points* from the `.xyz` beside it. `.typ`: the typical-section editor.
- Pictures are in `pictures/` (75 % size, 32 colours), taken after the program was restarted and each file opened from a copy
  (title checked by script), except the `.SEM` import reports.
- Check: `python3 -B -I ../../notes/tools/check_fine.py .` compares the reader's values with the typed ones (776 checks, none differ).

## Pictures that look alike, and why
Names and distance or bearing values are not drawn (points3/rename, dist/dist-neg, point/name/comment); an intersection point
lies on P2 (lines2/intersect); zones are not drawn (axis/zone50/zone25); the title shows only in the information box
(pis-line/title); typ-base and typ-two both show T1. The view fits the points only.

## Exports (second opinion on the numbers)
`pis-sem-points.txt` (terrain points), `pis-sem.TRF` (TRF version 4) of pis-sem; `pis-terr3-profils.txt` (terrain profiles) of pis-terr3.

## Not here
- An empty drawing: a new plan or long profile closed without a command leaves no file.
- Colours, line styles, layers, text: the design files hold geometry only; the program colours by element type.
- Finished project (superelevation, project sections, DXF, TRF 3, setting-out listings): in `../projet/` and `../hill-road/`.
- `.SEG` terrain models (`../hill-road/hill.SEG`), `.PTG`, `.PLG`, `.BTN`, `.IMP`: not made.

| File | What is in it | Pair of (what differs) | Picture | Opened again |
|---|---|---|---|---|
| plan-point.dap .Hap .Eap | `POI P1 100 200` | - | plan-point.png | yes |
| plan-point-x101.dap .Hap .Eap | `POI P1 101 200` | plan-point: x 101 | plan-point-x101.png | yes |
| plan-point-y201.dap .Hap .Eap | `POI P1 100 201` | plan-point: y 201 | plan-point-y201.png | yes |
| plan-point-name.dap .Hap .Eap | `POI Q7 100 200` | plan-point: name Q7 | plan-point-name.png | yes |
| plan-point-neg.dap .Hap .Eap | `POI P1 -100.125 -200.5; POI F 100 100` | plan-point: negative, decimals; second point only to frame the view | plan-point-neg.png | yes |
| plan-point-large.dap .Hap .Eap | `POI P1 1234567.891 2345678.912; POI F 1234667.891 2345778.912` | large values; second point only to frame the view | plan-point-large.png | yes |
| plan-points3.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550` | - | plan-points3.png | yes |
| plan-dist.dap .Hap .Eap | `DIS R1 250` | - | plan-dist.png | yes |
| plan-dist-neg.dap .Hap .Eap | `DIS R1 -250` | plan-dist: sign | plan-dist-neg.png | yes |
| plan-bearing.dap .Hap .Eap | `GIS G1 23.333` | - | plan-bearing.png | yes |
| plan-line.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; DRO D1 P1 P2` | - | plan-line.png | yes |
| plan-line-reversed.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; DRO D1 P2 P1` | plan-line: direction | plan-line-reversed.png | yes |
| plan-line-bearing.dap .Hap .Eap | `POI P1 100 200; GIS G1 50; DRO D1 P1 G1` | - | plan-line-bearing.png | yes |
| plan-circle.dap .Hap .Eap | `POI F 0 0; POI G 1000 800; POI PC 500 500; DIS R1 100; CER C1 PC R1` | - | plan-circle.png | yes |
| plan-circle-neg.dap .Hap .Eap | `POI F 0 0; POI G 1000 800; POI PC 500 500; DIS R1 -100; CER C1 PC R1` | plan-circle: radius sign | plan-circle-neg.png | yes |
| plan-lines2.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; DRO D1 P1 P2; DRO D2 P2 P3` | - | plan-lines2.png | yes |
| plan-intersect.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; DRO D1 P1 P2; DRO D2 P2 P3; POI P4 D1 D2` | plan-lines2: + intersection point (lies on P2) | plan-intersect.png | yes |
| plan-link.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 250; DIS L60 60; LIA L1 D1 D2 LONG L60 R1 LONG L60` | plan-lines2: + clothoid, arc, clothoid | plan-link.png | yes |
| plan-link-l80.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 250; DIS L60 80; LIA L1 D1 D2 LONG L60 R1 LONG L60` | plan-link: clothoids 80 | plan-link-l80.png | yes |
| plan-link-circle.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 250; LIA L1 D1 D2 R1` | plan-link: arc only | plan-link-circle.png | yes |
| plan-axis.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 250; DIS L60 60; LIA L1 D1 D2 LONG L60 R1 LONG L60; AXE A1 P1 D1 L1 D2 P3 FIN` | plan-link: + axis (length 883.749) | plan-axis.png | yes |
| plan-axis-origin.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 250; DIS L60 60; LIA L1 D1 D2 LONG L60 R1 LONG L60; AXE A1 P1 D1 L1 D2 P3 FIN; ORI A1 1000` | plan-axis: origin station 1000 | plan-axis-origin.png | yes |
| plan-zone50.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 250; DIS L60 60; LIA L1 D1 D2 LONG L60 R1 LONG L60; AXE A1 P1 D1 L1 D2 P3 FIN; ZON A1 0 50` | plan-axis: + zone every 50 | plan-zone50.png | yes |
| plan-zone25.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 250; DIS L60 60; LIA L1 D1 D2 LONG L60 R1 LONG L60; AXE A1 P1 D1 L1 D2 P3 FIN; ZON A1 0 25` | plan-zone50: every 25 | plan-zone25.png | yes |
| plan-rename.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; REN P3 P30` | plan-points3: P3 renamed P30 | plan-rename.png | yes |
| plan-erased.dap .Hap .Eap | `POI P1 100 200; POI P2 500 200; POI P3 850 550; EFE P3` | plan-points3: P3 erased | plan-erased.png | yes |
| plan-comment.dap .Hap .Eap | `REM Essai accents é à ç è ù µ °`; `POI P1 100 200` | plan-point: + comment with accents, read with LIR from comment.CAP | plan-comment.png | yes |
| plan-formula.dap .Hap .Eap | `POI P1 100 200; POI P2 =X(P1)+50 =Y(P1)*2` | second point from formulas: P2 = (150, 400) | plan-formula.png | yes |
| plan-many.dap .Hap .Eap | `LIR` file, see many.CAP | 60 points, 30 distances, 30 circles, read with LIR from many.CAP | plan-many.png | yes |
| long-point.dpl .Hpl .Epl | `POI P1 0 104` | - | long-point.png | yes |
| long-point-z105.dpl .Hpl .Epl | `POI P1 0 105` | long-point: level 105 | long-point-z105.png | yes |
| long-line.dpl .Hpl .Epl | `POI P1 0 104; POI P2 450 114; DRO D1 P1 P2` | - | long-line.png | yes |
| long-parabola.dpl .Hpl .Epl | `POI P1 0 104; POI P2 450 114; POI P3 890 107; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 -3000; PAR PA1 D1 D2 R1` | - | long-parabola.png | yes |
| long-axis.dpl .Hpl .Epl | `POI P1 0 104; POI P2 450 114; POI P3 890 107; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 -3000; PAR PA1 D1 D2 R1; AXE P1 D1 PA1 D2 P3 FIN` | long-parabola: + axis (890.000) | long-axis.png | yes |
| long-axis-r5000.dpl .Hpl .Epl | `POI P1 0 104; POI P2 450 114; POI P3 890 107; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 -5000; PAR PA1 D1 D2 R1; AXE P1 D1 PA1 D2 P3 FIN` | long-axis: radius -5000 | long-axis-r5000.png | yes |
| long-axis-sag.dpl .Hpl .Epl | `POI P1 0 114; POI P2 450 104; POI P3 890 111; DRO D1 P1 P2; DRO D2 P2 P3; DIS R1 3000; PAR PA1 D1 D2 R1; AXE P1 D1 PA1 D2 P3 FIN` | long-axis: sag instead of crest | long-axis-sag.png | yes |
| sem-1.SEM (.xyz) | 1 point (100, 200, 10) | - | sem-1.png (import report) | no: a .SEM has no view of its own |
| sem-1-z11.SEM (.xyz) | 1 point, z 11 | sem-1: z | sem-1-z11.png (import report) | no: a .SEM has no view of its own |
| sem-1-x101.SEM (.xyz) | 1 point, x 101 | sem-1: x | sem-1-x101.png (import report) | no: a .SEM has no view of its own |
| sem-3.SEM (.xyz) | 3 points (100,200,10) (300,250,12.5) (150,400,8.25) | - | sem-3.png (import report) | no: a .SEM has no view of its own |
| sem-3-reordered.SEM (.xyz) | the same three, other order | sem-3: order | sem-3-reordered.png (import report) | no: a .SEM has no view of its own |
| sem-neg.SEM (.xyz) | (-100.125,-200.5,-3.25) (-50,-80,-1.75) | - | sem-neg.png (import report) | no: a .SEM has no view of its own |
| sem-large.SEM (.xyz) | (1234567.891, 2345678.912, 4321.123) and one 100 m on | - | sem-large.png (import report) | no: a .SEM has no view of its own |
| sem-400.SEM (.xyz) | 400 points, 20 x 20 grid every 25, z = 50 + ((7i+3j) mod 11)/2 | - | sem-400.png (import report) | used in pis-sem: yes |
| typ-base.typ | T1: carriageway L 3.5 | - | typ-base.png | yes |
| typ-width4.typ | carriageway L 4 | typ-base: width | typ-width4.png | yes |
| typ-shoulder.typ | base + shoulder L 1.5, -4 % | typ-base | typ-shoulder.png | yes |
| typ-shoulder-p2.typ | shoulder slope -2 % | typ-shoulder: slope | typ-shoulder-p2.png | yes |
| typ-cut.typ | base + cut slope L 10, 66 % | typ-base | typ-cut.png | yes |
| typ-fill.typ | base + fill slope L 10, -66 % | typ-base | typ-fill.png, typ-fill-remblai.png | yes |
| typ-assise.typ | base + subgrade E 0.5 | typ-base | typ-assise.png | yes |
| typ-assise08.typ | subgrade E 0.8 | typ-assise: depth | typ-assise08.png | yes |
| typ-full.typ | shoulder -4 %, cut, fill, subgrade 0.5 | - | typ-full.png, typ-full-remblai.png | yes |
| typ-two.typ | T1 as base and T2 with carriageway L 5 | typ-base: + second profile | typ-two.png, typ-two-T2.png | yes |
| typ-name.typ | base, profile named AUTRE | typ-base: name | typ-name.png | yes |
| pis-line.PIS .APL .dap .Hap .Eap | axis (0,0)-(100,0), sections every 50 m (0, 50, 100), title "Essai droite" | - | pis-line-info.png, pis-line.png | yes |
| pis-line-step25.PIS .APL .dap .Hap .Eap | sections every 25 m (5) | pis-line: step | pis-line-step25-info.png, pis-line-step25.png | yes |
| pis-line-title.PIS .APL .dap .Hap .Eap | title "Autre titre" | pis-line: title | pis-line-title-info.png, pis-line-title.png | yes |
| pis-line-first1001.PIS .APL .dap .Hap .Eap | first section number 1001 | pis-line: numbering | pis-line-first1001-info.png, pis-line-first1001.png | yes |
| pis-terr1.PIS .APL | section 3: one typed point "-10 100"; the program made (-50,100) (-10,100) (50,100) | pis-line: ground | pis-terr1-info.png, pis-terr1.png | yes |
| pis-terr1-z102.PIS .APL | the same at level 102 | pis-terr1: level | pis-terr1-z102-info.png, pis-terr1-z102.png | yes |
| pis-terr3.PIS .APL | section 3: -10 100; 0 100.5; 10 101 C (C = existing carriageway) | pis-line: ground | pis-terr3-info.png, pis-terr3.png | yes |
| pis-sem.PIS .APL | ground of the 3 sections interpolated from sem-400.SEM (search 34, 50 m each side, 40 points) | pis-line: ground | pis-sem-info.png, pis-sem.png | yes |
| pis-levels.PIS .APL .PEL .dpl .Hpl .Epl | levels from a long profile (0,102)-(100,103): 102, 102.5, 103 | pis-line: project level | pis-levels-info.png, pis-levels.png | yes |
