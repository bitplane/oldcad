# Using Vectoria 3D 1.2 (Amstrad CPC 6128, CP/M Plus, 1987)

[![A birdbath](pictures/cpc-vectoria-3d.png)](https://youtu.be/qMlqejvaXns)

Vectoria 3D is a small French wire-frame 3D modeller by Marc Merzoug ("M.M.C presente", "(c) 1987 Marc Merzoug Creation"). You build
objects from points and edges in three flat views and see them in a fourth, three-dimensional view. All its words are French.

There's a [film of drawing a birdbath for a potter](https://youtu.be/qMlqejvaXns) in it.

## What you need and how to start
- A CPC 6128 (128K), real or emulated.
- A **CP/M Plus system disc** for the 6128. **It does not come with Vectoria 3D**: it is Amstrad's system disc, supplied with the computer. The
  Vectoria disc is a data-format disc: it cannot be started with `|cpm` by itself, and it has no BASIC loader.
- The Vectoria 3D disc. Use a complete (extended DSK) image, and work on a copy, because your drawings go onto it.

1. Put the CP/M Plus disc in drive A and type `|cpm`. Wait for `A>`.
2. Take it out, put the Vectoria disc in drive A, and type `vectoria`.
3. On the title screen (`M. M. C presente`, `VECTORIA 3D`, `pressez une touche pour continuer`, press a key to go on) press a key and wait
   while the program loads. When the bottom line says `commande` it is ready.

If the line at the bottom says `inserer la disquette Vectoria` (insert the Vectoria disc), put the Vectoria disc in **drive A** and press a
key. Starting it from drive B is not enough.

In the Caprice32 emulator: set the model to CPC 6128; press F1, *Load / Save*, *Drive A* to change discs; F10 quits. Make sure changed discs
are written back to the image file, or your drawings are lost when you quit.

## The screen
| place | view | meaning |
|---|---|---|
| top left | `vue de face` x/z | front |
| top right | `vue de cote` y/z | side |
| bottom left | `vue de dessus` x/y | top |
| bottom right | (no caption) | 3D view |

The menu is the column on the right. The bottom line shows the pointer's `X`, `Y`, `Z`, the current object `OBJ`, and what the program is
waiting for. A small `+` marks the centre of each flat view.

## Controls
There is a pointer (a small cross) that you move with the keyboard; **Return** chooses what is under it, or places a point.

| key | does |
|---|---|
| cursor keys | move the pointer one step (10 units) for each press; holding a key down does not sweep it across |
| Return | choose the menu entry, button or point under the pointer |
| `1` to `9` | jump to that row of the menu column, counted from the top **with the title row as row 1** |
| `0` | jump to `fin` (end), which goes back one menu level |
| `i` | jump to the middle of the front view |
| `k` | jump to the middle of the top view |
| `-` `+` | make the step smaller or larger by one (down to 1 unit), for positions between the tens |

The number and letter keys only move the pointer; press Return afterwards. The bottom line shows the pointer's `X`, `Y`, `Z` in the
program's units. In the front view right is +X and up is +Z. In the top view moving **up** gives **negative** Y.

Near the bottom of the menu column are two arrow buttons `<-` `->`, a box below them (a number, or `OK`) and `fin`. From the main menu's
keys, `9` puts the pointer on the row above the arrows; `9`, Down twice, Right puts it on `->`. `0` then Up four times puts it on the box.

## A first object: a cube
Start the program as above; the bottom line says `commande`.

1. `1` Return (`creat`, create), then `3` Return (`recta`, rectangle). It asks `Rectangle: < origine >` (first corner).
2. `i`, Left 3 times, Up 3 times (`X:-30 Z:30`), Return. It asks `Rectangle < point oppose >` (opposite corner).
3. `i`, Right 3 times, Down 3 times (`X:30 Z:-30`), Return. It asks `Coordonnee < Y >` (the Y coordinate, the depth).
4. `k`, Up 3 times (`Y:-30`), Return. The rectangle appears in all four views; the menu now reads `recta`, `joint`, `eleva`, `annul`.
5. `3` Return (`eleva`, extrude). It asks `Elevation Y`. `k`, Down 3 times (`Y:30`), Return. You have a cube: 8 points, 12 edges.
6. `0` Return, `0` Return (back to `commande`).
7. `8` Return (`disk`), then `3` Return (`sauve`, save). At `Entrer le nom:` (type the name) type up to 8 letters or digits, for example
   `cube`, and press Return. It saves at once, without asking anything. Wait for the drive to stop.
8. Leave the program: `9` Return (`quit`), then `o` (oui, yes) at `Confirmation du Choix (o/n)` (confirm your choice). You are back at `A>`.
9. With the Vectoria disc still in drive A, type `vectoria`, press a key at the title, and wait for `commande`.
10. `8` Return, `2` Return (`charg`, load), type `cube`, Return. The cube is back in all four views.

While a shape is half drawn, the menu does not react: Return with the pointer over it is taken as the next point. Finish the shape first;
the menu works again when the program asks for a new `origine` or `Centre`.

## Main menu (`commande`)
### creat: make things (`Creation Objet`)
- `point`: it asks `Point`: place it in a view (that gives two coordinates), then at `Coord Y` (or `X`, `Z`) give the third in another view.
- `recta`: rectangle, as above. Starting it in another view makes the program ask for the third coordinate (`< X >`, `< Y >` or `< Z >`).
- `ellip`: ellipse. `Centre ellipse`, then `Rayon Horizontal` (horizontal radius), `Rayon Vertical` (vertical radius), then the third
  coordinate. It is made of 25 points and 25 edges. Drawn in the **top view**, it is stored with its Y the other way round: clicked at
  Y=-30, it lies at Y=+30. The top view only shows this after the drawing is loaded again, but the 3D view shows it at once.
- `polyg`: a line of several segments. At `Polygone < origine >` place the first point, then each next one with Return; when you have them
  all, put the pointer on the `OK` box and press Return. It then asks `Coordonnee < Y >` for the depth. The line is left open: it does not
  join the last point to the first. Its menu offers `eleva` and `annul`.
- `revol`: surface of revolution about the vertical (Z) axis. At `Revolution profil` place the points of the profile, then `OK`. At
  `Nombre de repetition` (number of steps) the box starts at 2; `->` adds 1; then `OK`. At `Angle de Revolution` the box starts at **0**;
  each `->` adds 5 degrees; then `OK`. The angle is the **whole** sweep: a two-point profile with 4 steps and 20 degrees makes the profile
  five times, at 0, 5, 10, 15 and 20 degrees, joined up (10 points, 13 edges). If you leave the angle at 0, all the copies lie on top of
  each other. For a full turn the angle has to be 360.
- `annul`: cancel. In a shape's menu it removes the shape just drawn. It removes the edges; the points stay in the object and are saved.

In the shape menus, `eleva` extrudes the shape along the third axis (`Elevation X`, `Y` or `Z`). The rectangle menu also offers `joint`
(join): it lights a `joint` box and asks for a new `origine`, the start of another rectangle. Draw that with two
corners and the third coordinate, and four edges join its corners to the first one's.

### outil: tools (`mode outils`)
The rows are `arete`, `objet`, `destr`, `obser`, `flip`, `optim`.
- `arete` (edge): `creat` asks `Creat:Sommet de depart` then `Creat:Sommet extremite` (make an edge: start point, end point); `effac` asks
  `Efface:Sommet de depart` / `extremite` (erase one). There is an `OK` box. Pointing near a corner can draw a small mark there. In an
  emulator, pointing at two corners of a rectangle with Return, or with `OK`, left its edges unchanged; how a point is accepted is not known.
- `objet` (`Manipulations des objets`): up to 40 objects, each with its own points and view angles, all saved in one file. After loading,
  object 1 is the current one. `nuobj` (object number, by its name), `copie` (copy), `effac` (erase, by its name). The box shows an object
  number, changed with `<-` `->`. `copie` first asks for the source, `Objet Depart non vide` (source object, which must not be empty), and
  then for the destination, `Objet Arrivee vide` (destination object, empty): set the number and press Return on `OK` for each. To copy object
  1: `copie`, `OK` with the box at 1, then `->` to 2, `OK`. An empty source is not accepted. Check what you save after a refused copy by loading
  it again: one object saved just then held its points but opened with empty views.
- `destr` (destroy): asks `Confirmation du Choix (o/n)`; `o` empties the views and removes the points. There is no undo, so save first.
- `obser` (`Position Observateur`, where you look from): `horiz`, `verti`, `paral`, `persp`. `horiz` asks `donner angle horizontal` (give
  the horizontal angle): the box starts at 45, each arrow press changes it by 5; Return on the box redraws the 3D view. `verti` is the same
  for the vertical angle (`donner angle vertical`, from the program's texts). `persp` gives a perspective 3D view, `paral` a parallel one. The flat views do not change. The two angles are saved with
  each object, but perspective is not.
- `flip` (`Flip Objet`): mirror the object: `flipX` changes the sign of X, and `fl.XY` exchanges X and Y. `flipY`, `flipZ`, `fl.XZ` and
  `fl.YZ` do the same for the others. Choosing one acts at once.
- `optim`: optimise (`Debut Optimisation`, `Optimisation termine`: started, finished). It merges points in the same place, so a full turn of `revol` gets
  smaller. It does **not** remove points that have no edges:
  a rectangle carrying four such points still had them after `optim` and saving.

### trans, rotat, elast: move, turn, stretch
Choose the command (`3`, `4` or `5` then Return in the main menu), then the axis: `ax ox`, `ax oy` or `ax oz` (`2`, `3`, `4` then Return).
**Values are not typed.** The box above `fin` shows the amount; put the pointer on `->` and press Return to raise it, on `<-` to lower it,
then put the pointer **on the box and press Return** to carry it out.

| command | bottom line | box starts at | each arrow press | |
|---|---|---|---|---|
| `trans` | `Deplace Ox` (move along X) | 0 | 15 units | |
| `rotat` | `Rotation Axe Ox:` | 0 | 5 degrees | turns about the axis through the origin |
| `elast` | `Facteur Ox` (factor) | 1.0 | times or divided by 1.2 | stretches from the origin; shows one decimal, so 1.44 reads `1.4` |

The names change with the axis (`Oy`, `Oz`). After it is carried out the box goes back to 0 or 1.0 and the same axis stays chosen. `0`
Return (`fin`) goes back to the axis menu, and once more to `commande`. Example: a cube from X -36 to 34 moved by two presses goes to -6 to
64; turned about Z by 10 degrees, or stretched along X by two presses to -51.84 and 48.96.

### zoom
`Facteur de Zoom` (zoom factor), with `1.0` in the box above `fin`. `->` multiplies it by 1.2 (`<-` divides, from the program's code); Return
on the box carries it out and the box goes back to `1.0`. One `->` makes a cube 60 units wide into one 72 wide. This changes the object
itself and its saved coordinates, not only the view.

### affic: display (`Mode Affichage`)
- `G.ecr` (grand ecran, big screen): the 3D view fills the drawing area.
- `4vues`: the four views.
- `scene` (`Mode Scene`): arrange objects in a scene, shown in one big view. Rows: `nouve` (new), `place`, `effac`, `objet`, `impri`; the box
  shows an object number. `place` (`Placer Objet`) puts the object where the pointer is when you press Return. `effac` is for removing one
  (`Efface objet en scene`). The places are saved in the drawing's file. To place another object, choose it first with `outil` > `objet` >
  `nuobj`.

### disk: files (`Utilitaire Fichier`)
`charg` (load, row 2), `sauve` (save, row 3), `quit` (row 9). A bad name gives `Nom de Fichier incorect`. **Do not use the
digit 0 in a name**: it jumps to `fin` and is lost, so `a0b1c2d3` is saved as `AB1C2D3`. An empty drawing is not saved.

### impri, <- ->
`impri` (imprimer, print) asks `Confirmation du Choix (o/n)`; `o` prints the four views (in `scene`, the scene) on an Epson-compatible
printer, without the menu and bottom line, and `n` leaves without printing. `<-` and `->` change the number boxes.

## Files
An object is saved as two files on the current drive: `NAME.DT1` (the edges) and `NAME.DT2` (the points). Keep them together. The disc
comes with three example objects, `SCEPTRE`, `SIGLE` and `VASE`: load one with `disk`, `charg`.

Both start with two 16-bit numbers, the item count and the item size. `DT2` holds Turbo Pascal 6-byte real numbers, three (x, y, z) for each
point. `DT1` holds 16-bit integers: 41 groups of four (the totals, then for each of the 40 objects its number of points, of edges and
its two view angles), then each edge as a pair of point numbers counted from 0 within its object, then 40 pairs with the place of each
object in the scene.
