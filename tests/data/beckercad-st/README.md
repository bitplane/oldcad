# BeckerCAD ST test drawings

The two drawings below are the initial save and restart checks. Both were made with the first icon bar's single-line tool on layer 1, with a solid 0.35 mm pen, an A4 page and the STANDARD font. Their screenshots show the drawings reopened from the B: floppy after a full Hatari restart.

| File | Release | Contents | Reopened |
| --- | --- | --- | --- |
| LINE129.CAD | US-1.29 | One diagonal line from (57.592, 40.736) to (176.990, 121.505) mm. Screen placed at approximately (190, 100) and (360, 215). | LINE129.png |
| LINE12.CAD | 1.2 | One horizontal line from (50.568, 112.374) to (202.976, 112.374) mm. Screen placed at approximately (179, 201) and (396, 201). | LINE12.png |

Each file is 194 bytes and carries the same internal `BCAD V1.2` header. Coordinates here are from the recorded binary values in thousandths of a millimetre. 1.2 originally saved `LINE12` without an extension, so the FAT directory entry was renamed to `LINE12.CAD` before opening. The contents are unchanged.

## Further fixtures

- Geometry includes blank, line-style, circle, ellipse, arc and drawing-toolbar examples.
- Advanced drawing and layers includes hatching and a visibility comparison.
- Measurement, text and settings includes a scale-only pair, dimensions, text and `BCAD.PAR`.
- Range and Work includes grouped geometry, symbol placement, a macro, a parts list and a vector font.
- File output uses one drawing to compare picture, plotter, printer and GEM metafile output.
- Butter print is the drawing made in the film, with its saved picture.
