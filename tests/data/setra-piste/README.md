# Test files, Sétra Piste 5 demo 5.05 (Sétra, CITS/EPI, Bagneux, France)

All made in the program on 29 December 2026 from our own geometry. Angle setting: gisement, grades. Metres.
The files contain the date; no names, accounts or home paths (searched).

## Plan design: plan1.dap, plan1.Hap, plan1.Eap
Points P1 (100,200), P2 (500,200), P3 (850,550); lines D1 = P1-P2, D2 = P2-P3; distances R1 = 250, L60 = 60;
link L1 = clothoid 60 m, circle R 250, clothoid 60 m between D1 and D2; axis A1 = P1 D1 L1 D2 P3, length 883.749;
tabulation zone from 0 every 50 m. Picture: plan1-reopened.png.

## Long profile: long1.dpl, long1.Hpl, long1.Epl
Points (abscissa, level) P1 (0,104), P2 (450,114), P3 (890,107); lines D1, D2; distance R1 = -3000;
parabola PA1 radius 3000 between D1 and D2; main axis P1 D1 PA1 D2 P3 (890.000). Picture: long1-reopened.png.

## Cross-section project: route1.PIS, route1.APL, route1.PEL
Title "Route essai". 23 profiles (every 50 m plus tangent points, abscissa 0 to 883.749) from axis A1,
terrain interpolated from terrain.SEM (defaults: search 54, 50 m each side, 40 points), project levels from long1.
No superelevation and no project cross-sections yet. Picture: route1-reopened.png (the information box:
5 plan elements, 3 profile elements, 23 profiles, 23 terrain profiles).

## Terrain: terrain.xyz (our import file, 546 points, 40 m grid over 0-1000 x 0-800), terrain.SEM (after import)

## Typical cross-section: types.typ
One profile T1: carriageway L 3.5; shoulder L 1.5, slope -4 %; cut slope L 10 P 66 %; fill slope L 10 P -66 %;
subbase (assise) under carriageway E 0.5. Picture: types-editor-before-save.png. Reopened after restart in the second pass (types-reopened.png). projet/types.typ is byte for byte the same file as this one.

## Not made yet
.seg background plan; see below for what the second pass added.

## Second pass (29 December 2026): finished cross-section project, projet/
Same route1 project after: superelevation from table "R80 2 voies" (variation over the clothoid length; 8 change points,
2.50 % on straights, 6.71 % on the R 250 curve) and project cross-sections from typical profile T1 over 0-883.749
(23 profiles, all with "Talus tronqué à gauche et à droite"). The files in this folder itself stay in the earlier state.
- route1.PIS .APL .PEL (keep together), route1.DVT (change points, text), route1.PRO (zone line "0. T1 883.749"),
  route1.DES (written when the long-profile drawing was made), types.typ (T1, unchanged in content)
- route1.TRF (TRF version 4), route1v3.TRF (version 3), route1.dxf (ASCII 2D DXF; layers AXE_EN_PLAN, PROFILS,
  CHAUSSEE_INT, CHAUSSEE_EXT, PLATE-FORME, ASSIETTE, FOSSES, FONDS_DE_FOSSE, TALUS; POLYLINE and TEXT)
- profils.txt (terrain profiles export), points.txt (terrain points export), devers.txt (saved superelevation listing)
- Pictures: profile1-before-restart.png; reopened-info.png (after restart: 7 superelevation zones, 23 project profiles);
  longprofile-sheet1-preview.png (print preview of sheet 1 of 5). types.typ reopened after restart: ../types-reopened.png

Pairs: only route1v3.TRF / route1.TRF (same project, TRF version 3 / 4) is a one-difference pair.
- pairs/plan1 and pairs/plan2 (.dap+.Hap+.Eap): plan2 = plan1 plus one point P4 (100,500) (8 bytes of .dap differ; the command was typed twice, see plan2.Hap). Picture: pairs/plan2-reopened.png.
- Setting-out listings (Sorties > Implantation), saved with Sauvegarder (cp1252 text, tabs), profiles 1-23, visibility 200 m:
  implant_points_en_avant.txt (by points ahead, step 1) and implant_polygonale.txt (traverse from the three stations in
  poles.txt: B1 200,250; B2 500,150; B3 850,500; our own input file, read with Gestion des pôles > Lire).
  route1.IMP (binary) was written by the program beside the .PIS during these.
- pairs/plan2 was opened again from a copy of its three files alone: P4 at (100,500) shows beside the design, as in plan2-reopened.png.
- route1-project.png (this folder's root) is the same kind of view as projet/profile1-before-restart.png: cross-section 1 with its project.

## Hill road (the film's drawing), hill-road/
A farm road with its blind hilltop cut down, finished and opened again after a restart. See `hill-road/README.md`.
