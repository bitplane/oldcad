# GeoCAD 1.0 test maps

Made in GeoCAD 1.0 (Benedikt Stratmann, 1995), Atari ST, mono. A `.MAP` (4216 bytes) holds settings only; the geography comes from the program's `EUROPA.GEO`. Pictures in `pictures/` are the maps loaded again after a restart and computed, sheet 540 x 320. Decode with `../notes/tools/readmap.py`.

| File | Settings | Differs from |
|---|---|---|
| BASIS.MAP | new map: Mercator, all continents, graticule automatic, default objects | |
| PLATT.MAP | Plattkarte | BASIS: projection |
| GITTER.MAP | latitude and longitude "zeichnen" off (equator, tropics, polar circles still on) | BASIS: graticule (the stored automatic spacing also differs: 18° for 15°) |
| OHNEKUE.MAP | Küste and Insel off | BASIS: two layers |
| EUROPA.MAP | only Europa ticked | BASIS: continents |
| DREH30.MAP | rotation 30° | EUROPA: rotation |
| FILTER25.MAP | screen filter 25 | DREH30: filter |
| GLOBUS.MAP | Parallelprojektion, only Europa, graticule fixed 15° / 30° | (made in an earlier session) |
| GLOBUS.IMG | raster export of GLOBUS.MAP, 1376 x 688, 1 plane, GEM IMG | `pictures/GLOBUS-IMG.png` is this file decoded |
| INSELN.MAP | Mercator, coasts and islands only, a section round the British Isles cut with the scissors | BASIS: objects, section |
| KEGEL.MAP | Kon. mittelabstandstreu, coasts and islands only, centre moved off the equator | projection 9, principal point set |
| AZIMUT.MAP | Az. mittelabstandstreu, coasts and islands only, centre off the equator | KEGEL: projection 4 |

`pictures/projections.png`: screen captures of 12 projections (ZYLFL cylinder equal-area; KEGMA, KEGFL, LAMBERT conic; AZMA, AZFL, STEREO, ZENTRAL azimuthal; HAMMER, SANSON, WINKEL, STABW pseudo), labelled; no map files for most.

The coordinate file covers only parts of Europe, so the pictures show a small patch of land in the north and a heap of place names at the upper left edge. `pictures/GLOBUS.png` is GLOBUS.MAP on screen.

No GEM metafile: it needs GDOS.

## The film's map

| File | Settings | Differs from |
|---|---|---|
| NORD.MAP | Mercator, only Europa ticked, coasts, islands and national borders only, a section of the north of Ireland cut with the scissors, latitude lines fixed at 55° 20' (so one falls on the sheet), longitude lines off, sheet 540 x 310 | made in `../film/`; `pictures/NORD.png` is it loaded again after a restart and computed |

The line at 55° 20' runs over Rathlin Island and under Malin Head: the northern tip of the island of Ireland is in the Republic.
