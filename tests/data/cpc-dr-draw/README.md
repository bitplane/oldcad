# DR Draw 1.0.1 (Amstrad CPC 6128, CP/M Plus) test drawings

Our own drawings, made in the program (Digital Research, 1984; this version dated 11 Nov 85). 40-column screen, portrait layout, default grid. Coordinates below are the file's own page units (x right, y up), as read by `../notes/tools/readpix.py`. `*-reopened.png` is the screen after loading the file again; the dashed box and stars are the selection mark.

| File | Contents | Picture |
|---|---|---|
| `p3.pix` | one filled (solid) polygon, 3 corners: (1.75,9.5) (4.5,9.5) (3.25,7.75), colour 1 | `p3-drawn.png` (before saving), `p3-reopened.png` |
| `p4.pix` | the same three corners and a fourth, (1.75,7.75) | `p4-reopened.png` |
| `p4-hollow.pix` | `p4` with the empty fill pattern (style 0) | `p4-hollow-reopened.png` |
| `p4-vertical.pix` | `p4` with vertical-line fill (style 3); this is the `.BAK` the program left | none of its own: see the red one |
| `p4-vertical-red.pix` | `p4-vertical` with colour 2 (red) | `p4-vertical-red-reopened.png` |
| `p4-copy.pix` | `p4-vertical-red` plus one copy made with `Copy`, moved by (+0.25,-2.5) | `p4-copy-drawn.png` (before saving; the copy not yet redrawn in colour), `p4-copy-reopened.png` (it opens zoomed in; taken during the redraw, so only part of the first shape shows, in outline) |
| `line-solid.pix` | one line (1.0,9.5)-(4.75,9.5), line type 1 | `line-solid-drawn.png` (before saving), `line-solid-reopened.png` |
| `line-longdash.pix` | the same line, line type 2 (long dashes) | `line-longdash-drawn.png` (before saving), `line-longdash-reopened.png` |
| `arc-open.pix` | one arc, centre (4.25,8.0), radius 1.5, from 0 to 90 degrees anticlockwise, finished with `Open` | `arc-open-reopened.png` |
| `arc-fill.pix` | the same arc finished with `Fill`: a solid pie slice | `arc-fill-reopened.png` |
| `simp-small.pix` | the word `draw` in Simplex (`Chng`, `Styl`), base line starting at (1.75,8.0), height 0.2339 | `simp-small-reopened.png` |
| `simp-large.pix` | the same text enlarged with `Chng`, `Scal`: base line at (0.3102,9.0788), height 2.098 | `simp-large-reopened.png` shows only the selection box: the letters run past the top of the page and were not visible |
| `first.pix` | the guide's first drawing: a two-segment line, an empty (style 0) triangle, the text `hello` | `first-reopened.png` |
| `test1.pix` | line of two segments, circle (open), two markers, bar, text `Workshop test 123` in Machine lettering | `test1-reopened.png` |
| `test1.bak` | the first save of `test1`: what the program kept as `.BAK` | none |
| `line-epson.prn` | `Outp`, `Pntr` of `line-solid` with driver DDFXLR7, captured at the emulator's 7-bit printer port: Epson `ESC A` / `ESC K` graphics | `line-epson-rendered.png` (our rendering) |
| `rota.pix` | the film's crop rotation chart: four filled quarter arcs (colours 3, 1, 2, 1), Complex lettering (title `CROP ROTATION`, `PEAS`, `CORN`, `SQUASH`, `ROOTS`), four lines made with `Copy`, two open arcs and two triangles as arrows; grid off | `rota-reopened.png`: recalled with `Rec` after a restart, first object selected |

`p4-vertical.pix` and `test1.bak` have no picture of their own.
