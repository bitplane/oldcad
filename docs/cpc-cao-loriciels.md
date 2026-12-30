# Using C.A.O. by Loriciels (Amstrad CPC, 1986)

[![A covered rack for firewood](pictures/cpc-cao-loriciels.png)](https://youtu.be/LYzmtU84ots)

C.A.O. ("computer-aided design" in French) is a 3D wireframe drawing program. You make **nodes** (points with X, Y, Z), join them
with links, and look at the result from the front, side, top or in perspective. It is driven by typed three-letter commands.

There's a [film of drawing a covered firewood rack](https://youtu.be/LYzmtU84ots) in it.

## Starting it

It was sold on cassette in two versions: **Mode 1** (four colours, side A) and **Mode 2** (80-column, two colours, side B). On the
disk copies of those sides, on a CPC 6128 (tried in the Caprice32 emulator):

| Side | Type at BASIC's `Ready` |
|---|---|
| Mode 1 | `run"caocolor` |
| Mode 2 | `run"highcao` |

After about half a minute you see `ECRIVEZ EN MAJUSCULES` ("write in capitals") and `COMMANDE ?`. Use Caps Lock or Shift.
The disks also hold four sample drawings: `CAO`, `DESSIN`, `ELECTRON`, `VILLAGE`.

## Before your first drawing

Memory can hold leftover nodes and links, even where the node count is 000; new nodes may then appear already joined to odd
places. Erase the cells first: `CCL1`, `ERA`, `CCL2`, `ERA` and so on for cells 0 to 4, ending on `CCL0`, `ERA`.

## Ideas to know

- **Cells.** There are five drawing areas, 0 to 4, each with up to 200 nodes. `Cell 0` and `004/200` at top left show where you are.
- **Links.** A node can start at most four links (`Sortance maxi = 4`).
- **Previous and current node.** The editor remembers two nodes. Linking and unlinking act on that pair.
- **Commands** are capitals. A number follows with no space: `CCL1`, `INK1`. Unknown input gives `ERREUR DE COMMANDE :`.

## A first drawing

1. `CCL0`, `ERA`, then `EDT`. The editor shows a crosshair and `Dessinez...!` ("draw!").
2. Press `N`. At `COORD. X= Y= Z=` type `-200` Return, `-200` Return, `0` Return.
3. Do the same for `200,-200,0`, `200,200,0` and `-200,200,0`. The count reads `004/200`. (Until you use a view command the
   nodes look bunched together near the middle.)
4. Press `DEL` to redraw. This also resets the previous/current pair.
5. Press `SPACE` once (previous = node 1, current = node 2), then `V` four times. Each `V` draws a link and moves the pair on:
   1-2, 2-3, 3-4, 4-1.
6. Press `ESC` to leave the editor.
7. Type `SH3`: three views appear, `Dessus` (top) with your square, `Face` (front) and `Cote` (side) with it edge-on.
8. To save, have a formatted data disk in drive B (in an emulator, a blank data DSK image). Type `SYS`, press Return three times
   to reach `DESSIN :`, type `B:SQUARE`, press Return (this also leaves the settings screen), then type `SAV`.
9. To open it later: start the program with that disk in B, set `B:SQUARE` in `SYS` the same way, type `LOD`, **then at once
   `CCL0`**, then `SH3`.

Do not save on the program disk: the program itself sits on tracks that the disk directory does not list, and there is little
free room.

## The editor (`EDT`)

| Key | What it does |
|---|---|
| Cursor keys | Move the crosshair |
| `COPY` | Switch between slow and fast crosshair steps |
| `N` | New node, by typing X, Y and Z; decimals such as `-100.25` are kept (`Cellule pleine !!!` when the cell has 200) |
| `M` | Move the current node: shows its `X Y Z`, then asks `NOUVEAUX X= Y= Z=` (new ones). Type all three; empty means 0 |
| `SPACE` | Step on: the current node becomes the previous one and the next number becomes current. Shows `NOEUD 00n X= Y= Z=` |
| `P` | Pick the node nearest the crosshair on screen; the old current node becomes previous. If nodes coincide on screen, check the number shown |
| `A` | Draw a pair of guide lines through the current node. The crosshair itself does not move; `DEL` removes the guides |
| `V` | Link previous to current, then move the pair on |
| `K` | Remove the link between previous and current |
| `E` | Erase the current node and its links, after `EXECUTE (O/N) ?` (`O` = yes). The later nodes move down one number |
| `C` | Points on a circle or arc (below) |
| `G` | Dot grid: asks `PAS DE LA GRILLE (2-100)`, the spacing (20 gives a dot every 20 Mode 1 pixels). `DEL` removes it |
| `W` | Set the drawing window: move to one corner, `W`, move to the opposite corner, `W` (`WINDOW` is shown). Later views are drawn inside it; it is saved with the drawing |
| `DEL` | Redraw the cell; resets the pair. `VIDE !!!` elsewhere means the cell is empty |
| `ESC` | Leave the editor |

To link two nodes that are not neighbours in number: set a view first (`POV`, `SHP`) so that the nodes are apart on screen,
enter the editor, step with `SPACE` until the first is current, move the crosshair to the second, press `P` (the first
becomes previous, the picked one current), then `V`. Check the node number `P` shows. This is how the last four edges of a cube are added after `V` has gone round its eight nodes. The slow crosshair moves only about 17 units a second; `COPY` speeds it up.

### Circles and arcs (`C`)

Answer in turn: `Plan du cercle (XY=1 XZ=2 YZ=3)` (press the digit only, no Return); `Valeur Z du plan` (the height of the plane;
the letter follows the plane); centre; `RAYON` (radius); `ANGLE DE DEBUT` and `ANGLE DE FIN` (start and end, degrees);
`PAS DU CALCUL` (step, degrees); `EXECUTE (O/N) ?` (capital `O` = yes). It makes **nodes only**. A full circle with step 45 gives
eight; join them with `SPACE` and then `V` once per side.

## Commands

`HLP` lists them (`LISTE DES COMMANDES`).

### Typing commands

- Commands can be written **one after another on the same line, with no space**: `EFFSH3` clears the screen and draws the three views, `CCL1SHT` changes cell and shows it from the top. A space ends the line.
- Number questions show the previous value, but **pressing Return without typing gives 0**, not the value shown. Type every value.
- `CONFIRMER (O/N):` takes only a capital `O` (yes) or `N` (no).

### Cells
| Command | What it does |
|---|---|
| `EDT` | Edit the current cell |
| `CCL0`-`CCL4` | Change cell |
| `ERA` | Erase the current cell (the screen is not redrawn) |
| `COP` | Copy a cell, moved (below) |
| `INK0`-`INK3` | Drawing colour of the current cell. In Mode 1: `INK1` red, `INK2` green (as at the start), `INK3` yellow; `INK0` is the background colour, so the cell does not show. Saved with the drawing |

`COP` asks `Cellule Origine :` and `Destination :` (one digit each, no Return), `CONFIRMER (O/N):`, then
`TRANSLATION EN X:`, `Y:`, `Z:` (the offset of the copy, each ended by Return; 0, 0, 0 for an exact copy) and
`CONFIRMER (O/N):` again. The copy is added to any nodes the destination already has (a second copy of 8 nodes into the same cell gave 16, with their links), so `ERA` it first for a plain copy. The copy does not take the colour along. `Cellule pleine !` means it won't fit in 200 nodes.

### Views
| Command | What it does |
|---|---|
| `SHF` / `SHL` / `SHT` | Front, side, top view, fitted to the window |
| `SH3` | All three, in frames named `Face`, `Cote`, `Dessus` |
| `POV` | Set the point of view: `Rho` (eye to object distance), `Theta`, `Phi` (angles), `Distance oeil-ecran` (eye to screen). 1000, 30, 60, 600 suits a drawing a few hundred units across |
| `SHP` / `SPO` | Perspective view of the current cell / of all cells together |
| `IMG` / `IMO` | Redraw the last kind of view, of the current cell / of all cells |
| `PAN` | Fly round the object (below) |
| `TLI` / `TIO` | Slide the picture of the cell / of all cells about the screen (below) |
| `ZAV` | Zoom in on a box you mark (below) |
| `EXP` | Draw the picture again, enlarged to fill the window, over what is there |
| `EFF` | Clear the screen (views otherwise draw on top of each other) |
| `AXE` | Draw the three axes, with arrowheads, over the view |
| `FLS` | Give the drawing the full screen again |
| `BOR` | Draw a frame round the drawing window (`EFF` clears it) |
| `GRI1`-`GRI9` | Fill the window with a dot grid, `1` to `9` setting the spacing |
| `TXT` | Write lettering on the picture (below) |

**`PAN`** shows `PANORAMIQUE`, `ESC: Sortie` and its keys: cursor up `Monter`, down `Descendre`, left `Gauche`, right
`Droite`; `+` `S'approcher` (nearer), `-` `S'eloigner` (farther); `COPY` switches the speed between `LENTE` and `RAPIDE`.
In `MOD1`, `PAN` does not wait for keys: it plays back those of your last flight and returns to `COMMANDE ?` by itself, so a macro can repeat a fly-past.

**`TLI` / `TIO`** show `TRANSLATION IMAGE`, `Esc: Sortie`: cursor keys slide the picture, `COPY` changes speed, ESC leaves.
They move the picture only, not the nodes' coordinates.

**`ZAV`** (zoom): move the crosshair with the cursor keys to one corner of a box and type a capital `W`, move to the opposite
corner (the lines through the first corner stay on screen) and type `W` again. What was inside the box is drawn again at
once, enlarged to fill the window. `EFF` and a view command give the normal size again.

**`TXT`**: no question is asked. A crosshair appears near the middle: move it with the cursor keys and type; the writing is
put where the crosshair is and the crosshair moves along. `ESC` ends; the lettering stays on the picture. `DEL` did not rub
out the last character when tried. The lettering is on the screen only: it is not part of the drawing and is not saved.

### Changing the object

These change the nodes' coordinates; save afterwards to keep the change.

| Command | Changes | Asks |
|---|---|---|
| `TLC` / `TLO` | Move the current cell / all cells | `TRANSLATION EN X:`, `Y:`, `Z:` |
| `ECH` | Scale the current cell about the point 0,0,0 | `ECHELLE EN X:`, `Y:`, `Z:` (factors; `.5` halves, `1` leaves alone, 0 flattens) |
| `RTC` / `RTO` | Rotate the current cell / all cells | `ROTATION`: `Centre :` `X:` `Y:` `Z:`, then `Angle :` `X:` `Y:` `Z:` in degrees |

Each value ends with Return, then `CONFIRMER (O/N):`. A positive Z angle turns the object clockwise in the top view
(`Dessus`): about centre 0,0,0, an angle of 90 takes the point 100,0 to 0,-100. The views are not redrawn by itself in
interactive mode: type `EFF` and a view command.

### Interactive and automatic mode, macros
| Command | What it does |
|---|---|
| `MOD0` | Interactive mode (normal): `TLC`, `TLO`, `ECH`, `RTC`, `RTO` ask for values |
| `MOD1` | Automatic mode: they reuse the last values without asking |
| `MAD` | `Definition macro :` type a line of commands and press Return |
| `MAC` | Run the macro |
| `RPT` | `Nombre de repetition(s) (0-250):` |
| `ATT` | Wait about 9 seconds (to hold a picture in a macro) |

In `MOD1`, `TLC` and `RTC` also draw the current cell in perspective at once, and `TLO` and `RTO` all cells; holding
`SPACE` as the picture finishes does the step again. So set the values once in `MOD0`, then
switch to `MOD1`.

**`RPT` works only if the macro ends with `MAC`**, so that it calls itself. Then:

- `RPT` 3, macro `TLCMAC`: moves three times.
- `RPT` 3, macro `TLC`: moves once; the count has no effect.
- `RPT` 0 (or no `RPT` since starting) and a macro ending in `MAC`: runs for ever, until you **hold `ESC`**.

**Example: a spinning object.** With something in the cell:

1. `POV`, `1000`, `30`, `60`, `600`.
2. `MOD0`, `RTC`: centre `0`, `0`, `0`; angle `0`, `0`, `30`; `O`.
3. `MOD1`.
4. `MAD`, then `EFFRTCMAC`.
5. `RPT`, `12`.
6. `MAC`. The object turns once round in 12 steps of 30 degrees and ends where it was before `MAC`.
7. `MOD0` to get the questions back.

A macro is not saved with the drawing; type it again after restarting.

### Sound, printing, leaving
| Command | What it does |
|---|---|
| `BIP` | Sound a signal (useful in a macro) |
| `BOF` / `BON` | Sound off / on |
| `IMP` | Print the screen on an Epson-compatible printer. With none ready it says `DEFAUT IMPRIMANTE  appuyez sur 1 touche` (press a key). Printing takes over 45 seconds; the picture comes out sideways |
| `SYS` | Settings and current values |
| `SAV`, `LOD` | Save, load |
| `HLP` | List of commands |
| `FIN` | End the program: the computer is reset to BASIC. Unsaved work is lost |

## The settings screen (`SYS`)

The cursor starts on the first setting. `SPACE` changes a switch, Return goes to the next field; Return on the file name
(and then once more if you have not typed one) leaves the screen.

| Setting | Choices | Effect |
|---|---|---|
| `ECHELLE` | `Variable` (at start) / `Automatique` | `Automatique` enlarges each perspective view (`SHP`, `SPO`, `PAN`) to fill the window |
| `MODE` | `Interactif` (at start) / `Automatique` | The same as `MOD0` / `MOD1` |
| `COPIE n -----> n` | `Manuelle` (at start) / `Automatique` | `Automatique`: `COP` asks nothing and reuses the last cells and offset |
| `DESSIN` | a name, up to 12 characters | The file used by `SAV` and `LOD`. A drive letter works: `B:HOUSE` |

Below these it shows the point of view (`Distance oeil-objet`, `Theta`, `Phi`, `Distance oeil-ecran`) and the last
rotation, translation and scale.

## Files

`SAV` writes one binary file, `NAME.BIN`, holding **all five cells** (19200 bytes, so about nine to a data disk). The unused
parts of the file hold whatever was in memory, scraps of text included; only the nodes counted in each cell matter. There is no
export to any other format. Saving again under a name keeps the previous one as `NAME.BAK`. Drawings saved on one side open on
the other. With an empty name you get `FICHIER SANS NOM ! APPUYER SUR UNE TOUCHE` (no file name; press a key).

## Traps

- **Return on a number without typing gives 0**, even though the old value is shown.
- **`LOD` of a name that is not on the disk** can leave all five cells full of nonsense nodes. Check the name in `SYS`; if it happens, `ERA` every cell.
- **Type `CCL0` (or the cell you want) straight after `LOD`.** Until then the old node count stays in force, and entering and
  leaving the editor writes it over the loaded cell.
- **A full disk is not reported.** `SAV` returns to `COMMANDE ?` and no file appears. Check with `cat` in BASIC, or use a fresh
  disk. The program has no disk catalogue or delete command.
- **Erase the cells before starting**, so that old links do not turn up in the new drawing.
- Cells are not cleared by saving or loading under another name: the file always holds all five.
- Answer every `CONFIRMER (O/N):` before typing the next command, or the command is taken as the answer (and the copy or change
  may still be made).
- A command typed while in the editor is read as editor keys (`C` starts a circle, for instance). Press `ESC` first.

## Mode 2 side

Loading, saving format, `SH3`, `POV`, `SHP`, the editor and `SYS` work as above; the picture is finer and in two colours. Its
`SYS` screen words the last lines `Centre de rotation`, `Angle de rotation`, `Translation X Y Z`, `Echelle X Y Z`.
