# GeoCAD 1.0 test maps: one setting at a time

GeoCAD 1.0 by Benedikt Stratmann (1995), Atari ST, run on Hatari with EmuTOS 1.3, mono 640 x 400, 4 MB. Each `.MAP` was made by loading the base in the last but two columns, setting one thing in the program's dialogs, and "speichern als". A `.MAP` holds settings only; the land drawn comes from the program's own `EUROPA.GEO`. 70 maps and 3 raster exports. Numbers below are what was typed or clicked; `../../notes/tools/checkfine.py .` compares them with what `readmap.py` reads (0 problems), and `../../notes/format.md` has the offsets.

Bases: `W0.MAP` is a new Mercator map of the whole world with only Küste and Insel ticked. `I0.MAP` is `../INSELN.MAP` (a section round the British Isles) saved again.

All 70 were loaded again after a restart; `pictures/NAME.png` is the screen with the file's name in the title bar, after computing. For PR09KEGM, PR10KEGF and PR11LAMB the picture is the program's answer to computing a conic map centred on the equator ("Ungültiger Hauptpunkt ... ersetzen oder abbrechen?"): they load, but need their centre moved before they can be drawn. Press Abbruch there; Return replaces the map with a cylindrical one.

| File | What is in it | Pair of (differs only in that) | Picture | Opened again |
|---|---|---|---|---|
| AETYP.MAP | Äquator Typ: dashed | W0 | pictures/AETYP.png | yes |
| GRB1000.MAP | Breitengrade fest 10° 00' | W0 | pictures/GRB1000.png | yes |
| GRB1030.MAP | Breitengrade fest 10° 30' | W0 | pictures/GRB1030.png | yes |
| GRBAUS.MAP | Breitengrade 'zeichnen' off | W0 | pictures/GRBAUS.png | yes |
| GRGLEICH.MAP | 'Längen/Breiten gleich' on | W0 | pictures/GRGLEICH.png | yes |
| GRL2000.MAP | Längengrade fest 20° 00' | W0 | pictures/GRL2000.png | yes |
| GRLAUS.MAP | Längengrade 'zeichnen' off | W0 | pictures/GRLAUS.png | yes |
| GROAEQU.MAP | Äquator off | W0 | pictures/GROAEQU.png | yes |
| GROPOL.MAP | Polarkreise off | W0 | pictures/GROPOL.png | yes |
| GROWEND.MAP | Wendekreise (tropics) off | W0 | pictures/GROWEND.png | yes |
| GRSHEET.MAP | sheet size set to another fixed size before saving: not stored in the file | W0 | pictures/GRSHEET.png | yes |
| HPAZIM1.MAP | Hauptpunkt moved by a press on the sheet (first place) | PR04AZMA | pictures/HPAZIM1.png | yes |
| HPAZIM2.MAP | Hauptpunkt moved by a press on the sheet (second place) | PR04AZMA | pictures/HPAZIM2.png | yes |
| I0.MAP | coasts and islands, a section round the British Isles (testdata/INSELN.MAP saved again) |  | pictures/I0.png | yes |
| KOAFRIK.MAP | Kontinente: only Afrika | W0 | pictures/KOAFRIK.png | yes |
| KOANTAR.MAP | Kontinente: only Antarktis | W0 | pictures/KOANTAR.png | yes |
| KOASIEN.MAP | Kontinente: only Asien | W0 | pictures/KOASIEN.png | yes |
| KOAUSTR.MAP | Kontinente: only Australien | W0 | pictures/KOAUSTR.png | yes |
| KOEUAF.MAP | Kontinente: Europa and Afrika | W0 | pictures/KOEUAF.png | yes |
| KOEUROP.MAP | Kontinente: only Europa | W0 | pictures/KOEUROP.png | yes |
| KOGROEN.MAP | Kontinente: only Grönland | W0 | pictures/KOGROEN.png | yes |
| KOPAZIF.MAP | Kontinente: only Pazif. Inseln | W0 | pictures/KOPAZIF.png | yes |
| KOUSA.MAP | Kontinente: only USA | W0 | pictures/KOUSA.png | yes |
| KUART.MAP | Küste Art: Symbol | I0 | pictures/KUART.png | yes |
| KUDICK.MAP | Küste Dicke 0,7 mm | I0 | pictures/KUDICK.png | yes |
| KUFARB1.MAP | Küste line Farbe: pop-up column 2, row 1 | I0 | pictures/KUFARB1.png | yes |
| KUFARB2.MAP | Küste line Farbe: pop-up column 1, row 2 | I0 | pictures/KUFARB2.png | yes |
| KUINVERS.MAP | Küste Modus: invers | I0 | pictures/KUINVERS.png | yes |
| KUKREIS.MAP | Küste Symbol: Kreis | I0 | pictures/KUKREIS.png | yes |
| KULINIE.MAP | Küste Linie: dashed | I0 | pictures/KULINIE.png | yes |
| KUMUFARB.MAP | Küste Muster Farbe: pop-up column 2, row 3 | I0 | pictures/KUMUFARB.png | yes |
| KUMUSAB.MAP | Küste Muster 'ab Größe' 9 | I0 | pictures/KUMUSAB.png | yes |
| KUMUSTER.MAP | Küste Muster: a fill pattern from the pop-up | I0 | pictures/KUMUSTER.png | yes |
| KUSTERN.MAP | Küste Symbol: Stern | I0 | pictures/KUSTERN.png | yes |
| KUSYMAB.MAP | Küste Symbol 'ab Größe' 5 | I0 | pictures/KUSYMAB.png | yes |
| KUSYMMM.MAP | Küste symbol 'Größe' 3,5 mm | I0 | pictures/KUSYMMM.png | yes |
| KUTEXT.MAP | Küste 'Text ein' | I0 | pictures/KUTEXT.png | yes |
| KUTRANS.MAP | Küste Modus: transp. | I0 | pictures/KUTRANS.png | yes |
| KUTXTAB.MAP | Küste Text 'ab Größe' 7 | I0 | pictures/KUTXTAB.png | yes |
| KUTXTF.MAP | Küste Text Farbe: pop-up column 1, row 2 | I0 | pictures/KUTXTF.png | yes |
| KUTXTGR.MAP | Küste text 'Größe' 12 Punkt | I0 | pictures/KUTXTGR.png | yes |
| KUUMRAND.MAP | Küste 'Umrandung ein' | I0 | pictures/KUUMRAND.png | yes |
| KUXOR.MAP | Küste Modus: xor | I0 | pictures/KUXOR.png | yes |
| MIXALL.MAP | Parallelprojektion, Europa and Afrika, Drehung 15° 30', Breitengrade fest 10°, grid line 0,3 mm, Küste 0,5 mm | PR08PARA | pictures/MIXALL.png | yes |
| NLDICK.MAP | Netzlinien Dicke 0,5 mm | W0 | pictures/NLDICK.png | yes |
| NLFARB1.MAP | Netzlinien Farbe: pop-up column 2, row 1 | W0 | pictures/NLFARB1.png | yes |
| NLFARB2.MAP | Netzlinien Farbe: pop-up column 1, row 2 | W0 | pictures/NLFARB2.png | yes |
| NLTYP.MAP | Netzlinien Typ: dashed | W0 | pictures/NLTYP.png | yes |
| OBJALL.MAP | Objekte: ALLE (every named kind ticked but Ozean, which stayed off) | W0 | pictures/OBJALL.png | yes |
| OBJNONE.MAP | Objekte: KEINE ticked | W0 | pictures/OBJNONE.png | yes |
| PR02PLAT.MAP | Typ: Plattkarte | W0 | pictures/PR02PLAT.png | yes |
| PR03ZYFL.MAP | Typ: Zylinder flächentreu | W0 | pictures/PR03ZYFL.png | yes |
| PR04AZMA.MAP | Typ: Azimutal mittelabstandstreu | W0 | pictures/PR04AZMA.png | yes |
| PR05AZFL.MAP | Typ: Azimutal flächentreu | W0 | pictures/PR05AZFL.png | yes |
| PR06STER.MAP | Typ: Stereographische | W0 | pictures/PR06STER.png | yes |
| PR07ZENT.MAP | Typ: Zentralprojektion | W0 | pictures/PR07ZENT.png | yes |
| PR08PARA.MAP | Typ: Parallelprojektion | W0 | pictures/PR08PARA.png | yes |
| PR09KEGM.MAP | Typ: Kegel mittelabstandstreu | W0 | pictures/PR09KEGM.png | yes |
| PR10KEGF.MAP | Typ: Kegel flächentreu | W0 | pictures/PR10KEGF.png | yes |
| PR11LAMB.MAP | Typ: Konform (Lambert) | W0 | pictures/PR11LAMB.png | yes |
| PR12HAMM.MAP | Typ: Hammer | W0 | pictures/PR12HAMM.png | yes |
| PR13SANS.MAP | Typ: Mercator-Sanson | W0 | pictures/PR13SANS.png | yes |
| PR14WINK.MAP | Typ: Winkel | W0 | pictures/PR14WINK.png | yes |
| PR15STAB.MAP | Typ: Stab-Werner | W0 | pictures/PR15STAB.png | yes |
| PWTYP.MAP | Polar_/Wendekr. Typ: dashed | W0 | pictures/PWTYP.png | yes |
| ROT4500.MAP | Drehung 45° 00' | W0 | pictures/ROT4500.png | yes |
| ROT4530.MAP | Drehung 45° 30' | W0 | pictures/ROT4530.png | yes |
| ROT5935.MAP | Drehung: 359 Tab 59 typed; the two-digit fields took it as 59° 35' | W0 | pictures/ROT5935.png | yes |
| W0.MAP | new map: Mercator, all continents, graticule automatic, only Küste and Insel ticked |  | pictures/W0.png | yes |
| W0COPY.MAP | W0 loaded and saved again, nothing changed | W0 | pictures/W0COPY.png | yes |

## Raster exports (Datei > Rasterbild.. speichern als)

| File | What is in it | Picture (decoded from the file by readmap.py) |
|---|---|---|
| I0.IMG | I0.MAP, IMG, 2 colours, 320 x 203, filter 0 | pictures/I0-IMG.png |
| MIX2.IMG | MIXALL.MAP, 2 colours, 320 x 158 | pictures/MIX2-IMG.png |
| MIX4.IMG | MIXALL.MAP, 4 colours (2 planes), 320 x 158; differs from MIX2 in the colour count. Much of the grid does not show in it | pictures/MIX4-IMG.png |

## Pictures that come out the same

- W0, W0COPY, GRSHEET: same settings (the sheet size is not stored).
- GROPOL = W0: the polar circles are off the sheet in this Mercator section anyway.
- KOEUROP, KOEUAF = W0: the program's coordinates are European only, so adding or removing other continents changes nothing.
- KOAFRIK, KOANTAR, KOASIEN, KOAUSTR, KOGROEN, KOPAZIF, KOUSA, OBJNONE: no land at all (no data for those continents, or nothing ticked); only the graticule.
- NLFARB1, NLFARB2, NLDICK = W0, and KUFARB1, KUFARB2, KUDICK = I0: in mono every colour but white is black, and line thickness does not show on screen.
- KUKREIS, KUSTERN, KUSYMAB, KUSYMMM (symbol settings with Art still "Linie"), KUTXTAB, KUTXTF, KUTXTGR (text settings with "Text ein" off), KUMUFARB, KUMUSAB (pattern settings with no pattern), KUTRANS, KUUMRAND = I0: no visible effect in these maps.
- KUART = KUINVERS: in both only the islands are left to see; the coasts are not drawn visibly.

## Not here

- No GEM metafile or print output: they need GDOS, which this setup has not got.
- No 16-colour IMG: the program answered "Nicht genügend Speicher für diese Operation!".
- No map made with "..Farbdarstellung" changed (only "monochrom" can be chosen without NVDI) and no other font than the system font (needs GDOS).
- No new section cut with the scissors (`../INSELN.MAP` and `../NORD.MAP` have them).
- HPAZIM1 and HPAZIM2: the centre was moved by a press on the sheet, so there are no typed coordinates; the stored values are (-2.5682, -0.0323) and (-1.9038, -0.0388).
- Objects other than Küste: their looks were not changed one by one (same record layout).
