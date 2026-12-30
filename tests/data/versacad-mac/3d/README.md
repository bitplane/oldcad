# VersaCAD Macintosh 2.1 D: 3D test files (29 December 2026)

Made by us in VersaCADII 2.1 Deutsch (the 2D drawings) and Versacad3D Deutsch (everything else). VersaCAD
Corporation (T&W Systems), 1988-89. `.macbin` = MacBinary with type, creator and resource fork. Units mm.

## 2D drawings used as input (`2D  `/`VCAD`)
| file | contents |
|---|---|
| box-flat.vcad | one rectangle 55,80 to 161,144; Z top 0, Z bottom 0 |
| box-z20.vcad | the same rectangle, Z 20 / 0 |
| box-z40.vcad | the same, Z 40 / 0 (pair with box-z20: the object differs only in Z top) |
| box-z20b10.vcad | the same, Z 20 / 10 (pair with box-z20: Z bottom) |
| shapes-z20.vcad | rectangle, circle, line, ellipse, arc, 8-sided polygon, all Z 20 / 0 |

box-z20 also has Z top 20 as its default attribute, and box-flat 0; headers differ in that and in a time byte.

## Made by Versacad3D
| file | contents |
|---|---|
| box3d.3D | box-z20 (its name then: box20) extruded; camera turned and zoomed before saving. Opened again after a restart |
| ext-z20.3D / ext-z40.3D | box-z20 / box-z40 extruded, default options and view (pair: height) |
| rev-180.3D / turn-360.3D | box-z20 revolved about X, 32 segments, 180 / 360 degrees (pair: angle) |
| shapes.3D | shapes-z20 extruded. Data fork only: read off the disk before the Mac had written the file type |
| box3d-from3d.vcad | "Sichern als 2D File" of the box3d view: flat 2D lines |
| box3d.eps | "Sichern als EPSF File" of the same view |

The pairs were not each made from a fresh program start, so the 3D files may also differ in empty segment names
left from drawings opened earlier, in the title, and in the file name stored inside.

## Pictures
`*.3D.png` show each model on screen when it was saved; only `box3d.3D-reopened.png` is after a restart (the
others were **not** opened again). `box-flat.vcad.png`, `shapes-z20.vcad.png`: the 2D program (box-flat.vcad.png is
the same rectangle under its first name, box40). `box-flat-in-3d.png`: box-flat in the 3D program.
