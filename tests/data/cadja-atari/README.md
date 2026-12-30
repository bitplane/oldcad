# CADja 1.2 demo (Atari ST, Michael Rauch, Computer Technik Kieckbusch): test files

The demo saves and exports nothing (`nicht in der Demoversion`), so these `.ASC` files are **not written by CADja**:
we wrote them (`../notes/tools/mkasc.py`) and imported each with `ASCII laden` (command 151). Each `.png` is the
program's screen after that import on an emptied drawing and `Blatt neu` (640x400, full sheet, 1.75 px per mm on
A4 landscape, origin bottom left). Format: `../notes/format.md`. All have the header `M,1,1` / `D,4,Q` /
`x0=0,y0=0`, layer 1, pen 3, solid, CR LF, unless said. Coordinates in mm.

| File | Contents | Seen |
|---|---|---|
| `LINIE.ASC` | one line 20,20 - 100,60 | the line, solid |
| `PUNKT.ASC` | point 50,50 nr 1; point 100,50 nr 2000 | two stars |
| `KREIS.ASC` | circle centre 100,80 r 40 | |
| `BOGEN3.ASC` / `BOGEN2.ASC` | pair: arc centre 100,80 r 40, 0-90 degrees, `g=3` / `g=2` (end points swapped) | same picture; `Elementeninfo` shows G 3.0 / 2.0 |
| `BOGENW.ASC` | arc 60,80 r 30 0-90 whose end points are wrongly given as 180,80 and 150,110; arc 200,80 r 30 270-45 | drawn from centre and angles |
| `LINIEN.ASC` | lines from x 20 to 150 at y 20,40..120 in `Vo S-k S-l S-p-p S-p P-p`, each labelled; y 150 in the unknown style `XX` | XX is solid |
| `STIFTE.ASC` | lines at y 20,32..80 in pens 1,2,3,4,5,12, labelled; unlabelled: y 110 layer 2 pen 1, y 125 layer 5 pen 4 | `STIFTE-zeige-stifte.png` = same with `Zeige Stifte` |
| `TEXT.ASC` | texts `H 2.5`, `H 5`, `H 10`, `H 20` with those heights; `Winkel 90`, `Winkel 45` turned; umlauts, ß and `,;=x1=`; small letters and digits | 2.5 mm is a placeholder |
| `SCHRAFF.ASC` | square 20-60 (4 lines) and one `SC` hatching, 45 degrees, 5 mm apart in y, pen 1 | |
| `BEM.ASC` | a hand-made dimension in a `BE`..`BEE` block (3 lines pen 1, text `80` pen 2) over a line 20,40 - 100,40 | loose elements after import; no arrowheads |
| `BASIS.ASC` | line 20,20 - 100,20; text `Test` 10 mm at 20,40; circle 100,80 r 20 | the three elements |
| `MASS2.ASC` | BASIS with `M,1,2` | half size |
| `FMTA3H.ASC` | BASIS with `D,3,H` | sheet A3 portrait |
| `NULL50.ASC` | BASIS with `x0=50,y0=50` | same places, origin mark at 50,50 |
| `UNBEK.ASC` | two lines with an unknown `ZZ` record between | both lines, no message |
| `NOHEAD.ASC` | BASIS without the header (broken on purpose) | `falsches Format` |
| `LF.ASC` | BASIS with LF only (broken on purpose) | the text record swallows the following lines |
| `GRENZ.ASC` | lines on layer 40, layer 41, pen 13, then pen 1, and one from x -20 to 350 | all drawn; layer 41 = hatch layer |

`film-hayloft-hinge.png`: the drawing made in the film (`../film/`), a barn strap hinge on A5 landscape 1:1, taken from
the recording of the program's screen (header lines, pointer and the strip beside the sheet painted out, three times
enlarged). There is no file of it, because the demo can't save. It shows: centre line (dash-dot), eye and pin, pointed
spike with two filleted bends, strap mirrored to a round penny end, three square holes, a view from on top with a
hatched ring, dimensions 40, 50, 55, 30, 50, and the texts `HAYLOFT DOOR HINGE` and `5 x 50 BAR, 10 PIN`.
