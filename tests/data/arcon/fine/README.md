# ArCon+ 5.04 fine test drawings

These drawings were made in the English ArCon+ 5.04 trial by mb Software and Eleco Software. They isolate values which the earlier drawing set combines or leaves out.

Project coordinates in this inventory are plan centimetres, x to the right and y up. For the default page, file x = plan x / 100 − 11.5 and file y = plan y / 100 − 7, in metres. All projects have one building and one ground floor. Unless noted, the floor height is 280, floor space 8, ceiling thickness 16, suspended ceiling 0, and level above ground 0.

## Controls

| Project | Contents |
|---|---|
| `empty` | No geometry. |
| `wall` | One straight 36.5 cm outer wall centred on (400, 600) to (1600, 600). |
| `wall-resave` | The same in-memory wall, saved again with no drawing edits. |
| `wall-deleted` | Reopened `wall`, deleted the wall, then saved the empty result. |

## Wall cutouts

Each has the wall from `wall` and one cutout with its +x edge at (1000, 600). Values are from the Wall cutout dialog. **Height from ceiling** and **Up to ceiling** are clear. Both miter angles are 90°, and the lining uses the default grey colour with no texture.

| Project | Width | Left bottom | Left height | Right bottom | Right height |
|---|---:|---:|---:|---:|---:|
| `cutout-130` | 130 | 31 | 95 | 56 | 115 |
| `cutout-wide` | 174 | 31 | 95 | 56 | 115 |
| `cutout-right-high` | 130 | 31 | 95 | 56 | 132 |

## Designed windows

Each has the wall from `wall` and one free placement at (1000, 600), on the same side of that wall. Sills in the table are the typed **Height above floor** values. **Measure from floor surface** is clear. Frame depth is 5 cm.

| Project | Window tool and dimensions |
|---|---|
| `window-flat` | Simple window construction. Width 123, height 112, upper and lower arch both 0, sill 91, frame width 7. |
| `window-arch` | The same simple window with upper arch 27. |
| `window-frame` | The same simple window with frame width 9 and upper arch still 0. |
| `window-wide` | Window construction, wide. Width 146, left and right height 117, upper arch 0, sill 78, frame width 7, zero muntins. |
| `window-muntin` | The same wide window and one centred vertical muntin, 3 cm wide. |
| `window-toplight` | Window construction with toplight and sill item. Width 124, sill 34, frame width 7, round toplight with height 12 and arch 45, toplight bar width 3, main section height 117, barred sill item height 49 and bar width 8. |

The simple window uses the default beige frame and two `rosardo` sills. The wide and toplight tools use their default white frames and `rosardo` sills.

## Solar fittings

The three projects have four outer walls of 36.5 cm on (400, 350), (1600, 350), (1600, 1150), (400, 1150). The ground floor is 550 cm high. There is one gable roof from the outer walls with both long sides at 60 cm overhang, 35° pitch and 60 cm knee height. Both ends have 35 cm overhang. The ridge runs east–west.

| Project | Contents above the roof |
|---|---|
| `roof-base` | Bare roof. |
| `roof-solar` | One BRAAS PV 700, 1.05 kWp, from the Photocell tool, clicked at (1000, 500). ACP size approximately 360 × 344.44 cm. |
| `roof-collector` | One BRAAS Thermokollektor TK6, from the solar panel tool, clicked at (1000, 500). ACP size approximately 314 × 236 cm. |

## Saved design view

`roof-view-before` and `roof-saved-view` both show the bare roof from `roof-base` in the same Design-mode perspective. The latter has one additional saved viewpoint named **Roof overview**.

## Lamp

Both projects have the same four walls as the solar drawings, with the default floor height and no roof. There is one catalogue **Halogen standing light**, asset `LAMP01.ACO`, with the displayed default size 140 × 51 × 190 cm. It was dragged into the room at roughly plan (1030, 726) and has free fall enabled with a displayed base height of 0.

| Project | Lamp setting |
|---|---|
| `lamp-on` | **With lighting** checked. |
| `lamp-off` | **With lighting** clear. |

## Files and pictures

- `.acp` is the native project. Every project has a screenshot from reopening it in `screen/`. The `-3d.png` and `-night.png` pictures show extra views of those same reopened projects.
- The construction exports are `.dxf` from the mb-Interpreter, `.emf` for the vector plan, `.hpg` for the HPGL plot, `.mba` for MB Exchange, and `pcf/PROJECT/0000.pcf` for the ground floor. PCF coordinates are in centimetres and its text uses Windows-1252. Its opening records carry the vertical bounds of each opening.
- `.wrl` is VRML 2. The standard exports use ArCon's day settings with textures and catalogue objects excluded. The four exports with the maker's own solar panels and lamp in them were left out. In the two of the lamp at night its `PointLight` had `on TRUE` and intensity 0.5 with the light on, and `on FALSE` and intensity 0 with it off. The output filename is retained in the VRML title, with the staging directory removed.
- `picture/` has the same roof-solar construction view written by **Save as picture** in BMP, JPEG, WMF and EMF. The bitmap is 947 × 658 pixels with an indexed palette. The JPEG uses quality 85 and the same dimensions.
- `roof-saved-view-design.dxf`, `.hpg` and `.mba` are perspective line exports from Design mode. The **Remove mask** option was selected for DXF. The construction exports with the same project stem show the flat plan.
- The two perspective-control WRL files were exported directly from Design mode. ArCon sometimes closed during export, so these files were verified after retrying.
- The two blank controls each have a zero-byte `0000.pcf`, as written by ArCon. Their VRML exports are empty scenes with global lighting.
