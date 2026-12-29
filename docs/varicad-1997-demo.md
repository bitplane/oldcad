# Using VariCAD Demo 5.1 (Windows, Czech, 1997)

VariCAD is a mechanical engineering CAD program by **VariCAD s.r.o. of Liberec, Czech Republic**. This demo, from the
July 1997 cover CD of the Czech magazine Chip, has a Czech interface: 2D drafting, dimensioning, libraries of machine
parts, calculations and 3D solid modelling. It will not save drawings.

Coordinates are in millimetres.

## What the demo will and will not write

| what | result |
|---|---|
| Save `ulo` (F2), save as `ulj` | refused: **"demo nepíše soubory na disk"** (`ulj` shows the file dialog first) |
| Save block `ubl` | refused: **"demo nepíše na disk"** |
| Batch converter `hks`, "do dxf" | refused: **"demo nepíše soubory na disk"** (where a `.dxf` of that name exists it first asks: Přepsat, Přepsat vše, Přeskočit, Zrušit konverzi) |
| Quit `kon` with a drawing changed | asks **"uložit změny vykresy\priruba.dwb ?"**; **Ano** answers **"demo nepíše soubory na disk"**, **Ne** leaves |
| Title-block data, `zin` | **written**: `vykresy\name.inf` beside the (unsaved) drawing, and read back later |
| Batch converter `hks`, "z dxf" | **no file appeared** (19 DXF files): a black console window flashed and closed. See below |

The converter window offers "z dxf" (from DXF), "do dxf" (to DXF) and "z igs" (from IGES).
Why: the program calls `bin\dxfin.exe` through the command shell without quotes, so a path with spaces breaks it
(`C:\VariCAD\errors`: "Can't recognize 'c:\program files (x86)\varicad\bin\dxfin.exe …'"). Run it yourself
for each file, `"C:\Program Files (x86)\VariCAD\bin\dxfin.exe" -o name.dwb -s name.dxf`; all 19 files came out **byte for byte the same** as from the 1999 demo, so the format is the same.


No demo notice appeared at start-up. Treat every session as temporary.

## Running it today


- `varicad.exe` is a self-extracting archive of an InstallShield 3 installer (`setup.exe`, `data.1`…). Unpack it
  with an unzip tool into an empty folder and run `setup.exe`: Next through the pages, No to reading the README,
  OK. A box "Instalujete verzi pro Win95 do WinNT" (you are installing the Win95 version on WinNT) appeared: OK.
  Boxes can hide behind the blue installer background.
- Program: `C:\Program Files (x86)\VariCAD`; working folder `C:\VariCAD`.
- First start: "neexistující nebo nepřístupné konfigurované adresáře požadované pro zápis" (missing folders
  `vykresy` drawings, `bloky` blocks, `symboly` symbols, `makra` macros, `backup`): press **"vytvořit chybějící
  adresáře"** (create them).
- The window is sized from the screen when the program starts and may hang off it: move it to the top left corner.
  Resizing it afterwards did not move the contents.
- Send function keys carefully when scripting: an F4 that arrives as Alt+F4 closes the program.
- On an X server without a real desktop (Xvfb), the program vanished when a menu was opened, with the X error
  MIT-SHM `BadValue`. Switching the MIT-SHM extension off (`-extension MIT-SHM`) cured it.

## The screen


- **Menu bar:** Soubor (File), Menu (drawing and editing), Pohled (View), Snap, Výběr (Selection), Knihovny (Libraries), **Změna** (change: settings), Undo, Redo, Help, **3D** (reads **2D** in 3D). The 3D bar is Soubor, Menu, Pohled, Snap, Výběr, Změna, Help and, at the right end, 2D: it has no Knihovny, Undo or Redo.
- **Drawing area:** black with a dot grid.
- **Top right box:** current layer, colour and line style, cursor position.
- **Icon panel** down the right side, four buttons wide.
- **Prompt area** at the bottom; idle it says **"vyber položku z menu nebo zadej příkaz :"** (pick a menu item or
  type a command) with the last command as `[name]` under it.

## Giving commands

Every command has a short name of 2 to 8 characters. **Type it and press Enter**, or pick it in the menus. This guide gives the short names; the full list by menu is at the end.

- **Enter or a right click at the idle prompt repeats the last command**, shown as `[name]`. One Enter too many reopens a dialog you have just left.
- **Left button:** give a point or pick an item. **Right button** (or Enter): confirm. **Middle button:** one step back.
- **Esc leaves the command and throws away whatever is not yet confirmed.** Confirm first, then Esc.
- Most commands repeat until Esc.
- In pop-up menus (colours, line styles) click the **numbered button** itself.
- Dialogs open centred on the mouse pointer. Close result windows with Esc: in some, Enter presses a button that opens something else.

### Keys

From this version's key files (`cfg\fkeys.cz`, `cfg\ctrlk.cz`); the menu shows Ortho as F11 and Shift+F11 while `fkeys.cz` gives F10 and Shift+F10.

- Function keys: F1 `hci` help on current activity, F2 `ulo` Save, F3 `f3opt`, F4 `f4opt`, F5 `zoom`, F6 `prk` redraw, F7 `ape` cursor, coordinate read-out, F8 `nvs` Layers, F9 `ste` step mode, F10 `ort` ortho, Shift+F1 `zvy` Switch drawing, Shift+F2 `man` manual, Shift+F3 `info` show information, Shift+F4 `ucs`, Shift+F5 `zpo`, Shift+F6 `reg` regenerate, Shift+F7 `red` redo, Shift+F8 `und` undo, Shift+F9 `cal` calculator, Shift+F10 `nor` ortho off.
- Ctrl keys: a `kon` Quit, b `zne` Hide, c `ibl` integrate (create) block, d `mpo` Erase, e `arc` Archive, f `dvr`, g `sit` grid, i `vyv` Open/New, k `vbl` insert block, l `car` line, free input, n `poz` note (text), o `ekv` offset (equidistants), p `mpe` change pen of items, q `rbs` break Boolean tree, r `kdi` diameter dimension, s `spt` union solids, t `pos` move, u `zvi` Unhide, v `kve` vertical dimension, w `rte` subtract solids, x `zdy` dynamic zoom, y `dpo` dynamic (dragged) move, z `pan` pan.

## Entering points

At any point prompt the program lists **"Snap mody: L M A @ O X F P Z S G 1 2 3 4 5 6 / K D R B # T E I C Q W mez, +/- zapíná/vypíná dynamický navigátor"**. Without a key, a click is only as exact as the screen pixel (about half a millimetre on a whole A3 sheet), so use these.

**Rest the cursor on the item and type the letter. Do not click: the key itself gives the point**. A click afterwards gives a further point.

| key | point | key | point |
|---|---|---|---|
| L | line end | P | a point item |
| M | midpoint | Z | reference point of a block |
| A | arc end | S | constraint (connection) point of a block |
| @ | centre of arc or circle | 1 2 3 4 | circle quadrant at 0, 90, 180, 270 degrees |
| O | nearest point on an item | C | intersection of construction lines |
| X | intersection | space | nearest grid point |
| F | intersection of two picked items or their extensions | I | the cursor position |

Typed or constructed:

- **K**: absolute `x,y`. Type `k`, then for example `100,150` and Enter. The comma separates x and y (a space loses y). The program stays in number mode: type the next `x,y` straight away, **without another k**, and the mouse is ignored meanwhile.
- **D** relative dx,dy. **R** radius and angle. **G** from a segment end by a distance. **B** from the last point at an angle to an item. **#** perpendicular. **T** tangent. **E** between two points. **W** set the origin by typing, **Q** set it at the cursor.
- At angle prompts **L, R, U, D** take the direction of a picked segment.
- **+ / -** turn the dynamic navigator (automatic alignment) on and off.

Snaps can also be set from the **Snap** menu: "Trvale" (permanently), "Jednorázově" (once), "Úhel" (angle). `0` in the permanent list clears them.

**Grid and steps.** `sit` sets the grid.

## Selecting items

- Click an item. Picked items are highlighted. **Confirm** (right click or Enter) when you have them all.
- A click on empty space while a command asks for items can start a selection window instead: the prompt reads "definuj výřez zadej druhý roh" (give the second corner).
- A single pick that fails says **"položka nenalezena"** (item not found).
- If picks often miss, enlarge the aperture: `ape` (F7), 2 to 14 pixels, default 8.

| key | restricts the pick to | key | selects a group |
|---|---|---|---|
| L | lines | 1-8 | selection set 1-8 |
| P | points | V / B / Y / T | by layer / colour / line style / type |
| A | arcs and circles | R / I | window: completely inside / touching inside |
| S | symbols | U / O | window: outside / completely outside |
| ^ | arrows | M / G | a solid / a view that came from 3D |
| C | hatching | X | switch between selecting and deselecting |
| N | text | | |
| D | dimensions | Q | an association |
| Bk | blocks | +/- | advanced (navigator) mode |

The prompt itself lists the letters it takes, for example "Select-mody pro jednotlivé výběry: L P A S ^ C N D mez Bk" and "pro skupinové výběry: 1-8 V B Y T R I U O Q, X".

`kmn` highlights a set's items. `vmn` removes items from a set, clicked one at a time, and `smn` empties a set. At any later item prompt, press the set's number to take all of it.

## Drawings and files

Drawings are `.dwb` files. The open dialog "vyber výkres k editaci" offers `*.dwb`, `*.dwa`, `*.dxf`, `*.igs`.
Its folder buttons are `vykresy\` and `…\lib\demo`.

- **New drawing:** `vyv`, click the name field "Soubor", type a new name, Enter. The dialog "Definice výkresu" says
  "… nebyl nalezen" (not found) and asks for the format (with units absent: sheet A0, A1, A2, A3, A4 or "jiný" (other; A3 reads 430 x 307), scale 1:1, 1:2, 1:5, 1:10, 2:1, 5:1 or "jiné", "síť zapnuta" (grid on), "Nastav síť" (set grid), OK).
- **Open / switch / close:** `vyv`, `dvy` (open another), `zvy`, `kvy`.
- **Attach** another drawing: `vca`. **Browse:** `vkr`, `vtx`.
- **View the whole sheet:** `zfo`. **Zoom to everything:** `zau`.
- **Quit:** `kon`. It asks about a changed drawing.

### DXF

`hks` opens "Hromadná konverze souborů" (batch conversion): "z dxf" (from DXF), "do dxf", "z igs"; folder buttons; the
list "Soubory ke konverzi"; "Konvertuj". It takes every file listed.

The menu converter wrote nothing here (path with spaces, see above): run `bin\dxfin.exe -o name.dwb -s name.dxf` by hand.

`vbl` (insert block) also takes a DXF into the open drawing.

A DWB made this way opens with `vyv`: type `name.dwb`, Enter; `zfo` shows the sheet (a dimension, a square and a text).

## First drawing: a flange, step by step

Diameter 100, bore 30, four 10 mm holes on a 70 pitch circle.

1. `vyv`, type `priruba`, Enter, OK.
2. `ram` (frame), `zfo`.
3. `ksr`; press `k`, type `150,150`, Enter; radius `50`, Enter; Esc.
4. The same with radius `15`, and at `185,150` radius `5`.
5. `rot`; `k`, `150,150`, Enter; angle `90`, Enter; copies `3`, Enter; click the small circle where no other line
   passes, right click, Esc.
6. `kdi`, click the outer circle, click a place, Enter: ⌀100. Esc.
7. Pitch circle: `ksr`, `k`, `150,150`, radius `35`, Esc. Then `mst`: in "Vyber styl" **click** the numbered button (2 gives
   dotted, 3 dash-dot) and then the circle, right click, Esc.
8. Centre lines: `osy`, **Kružnic** in the little menu, click the outer circle, Esc.
9. A horizontal dimension: `kho`, two points (rest the cursor on a circle and type `@` to take its centre, without a click; do it where only that circle
   is, or you get the centre of another), click the place, Enter.
10. A line of text: `tex`, click its start, type, Enter, Enter.
11. Title block: see "Title blocks and parts lists" below.
12. `ulo` answers "demo nepíše soubory na disk".

## First model: a drilled plate in 3D

1. `3d`.
2. `3hr` (box): fields **c, a, b**; type `60`, Tab, `20`, Tab, `80`, Enter, Enter; `k`, `0,0,0`, Enter, right click;
   `piz`, `zau`.
3. `3di` (hole): at "vyber těleso, do kterého se vrtá díra" click an **edge** of the plate (a click on a face gives
   "položka nenalezena"). The dialog has three fields in the order **l, l1, d** (length, overhang of the tool, diameter)
. Type `30`, Tab, `5`, Tab, `10` and click **OK** (the dialog remembers the values). Then place the tool so that it
   runs through the 20 mm thickness (see "Placing a body") and right click.
4. `obj`, click an edge, right click: volume and centre of gravity (the default precision is rough).
5. `plb`, `zau`: the face seen along X. To put this view on the 2D sheet, see `e32` below.

## Drawing in 2D

Prompts are quoted as the program shows them.

### Lines and shapes

| command | what you get | steps |
|---|---|---|
| `car` Volný vstup | polyline, up to 128 segments per item | "bod lomené čáry (F4 další volba)": click points, confirm. F4 options: close, orthogonal, freehand, whole polyline or separate segments |
| `obd` Obdélník | rectangle (one closed polyline) | "zadej první roh obdélníku", then the opposite corner |
| `mno` Mnohoúhelník | regular polygon | dialog: počet vrcholů (number of corners), poloměr (radius), vepsaná (the circle is inscribed) or opsaná (circumscribed), rotation by cursor / on an edge / on a corner. Then click each centre (the dialog offers 6 corners and radius 25) |
| `nca` Násobná čára | multiline | dialog: corner radius, distances of line 1 and 2 from the centre line, one or two lines each side, centre line, closed. Then "zadej bod středové čáry": click points, confirm |
| `tan` Tangenty | common tangent of two circles | click the first circle and then the second, each near where the tangent should touch. No confirm |
| `osy` Osy | centre lines (dash-dot, layer osa) | menu Lineární: two points; the line runs a little past both. Menu Kružnic: click a circle, get crossed axes |
| `sip` Šipky | arrow | points, confirm; the head is at the last point |
| `eli` Elipsa | ellipse or elliptic arc | centre, direction of the major half-axis, its length, minor half-axis, start angle, end angle, all by clicking (F4 where the prompt offers it, to type). Equal start and end angle = full ellipse. Digits typed without F4 are ignored |
| `spl` Spline | spline | "Prochází body" (through the points) or "Vyhlazuje nerovnosti" (smoothing); the points, Enter; number of line segments for the curve, Enter |
| `gra` Graf | polyline from a data file | give the name of a text file in the working folder with one `x y` pair per line |
| `hri` Hřídele | side view of a stepped shaft | dialog: corner radius or chamfer, and whether lengths are measured from the first point (as from a base line) or from the last one (as in a chain). "ukaž posici - výchozí bod": start of the axis. Then one click per step, at (end of step, radius), Enter to finish |

`esp` edits a spline: pick it, confirm the segment count, drag points, Enter.

### Points

`bod` one point (shown as a small mark). `bup` points dividing a segment by count: two ends, then the number [3]. 4 over 60 mm gives points every 20 mm, ends included. `buv` points by spacing: two ends, "zadej vzdálenost". `bkr` points on a circle: centre, a point on it, two limit angles, count.

### Circles and arcs

| command | input |
|---|---|
| `ksr` circle, centre and radius | "střed", then "zadej poloměr (F4 interaktivně): [10]": type it, Enter |
| `ksb` centre and a point on it | two points |
| `k3b` through 3 points | "1.bod", "2.bod", "3.bod" |
| `k2b` radius and 2 points | radius, two points, then the side the centre is on |
| `2ek` tangent to 2 items | pick two lines or circles, give the radius: a full circle on the picked side |
| `tg3` tangent to 3 items | pick three items |
| `osr` arc, centre, radius, angles | centre, then one line "poloměr,počáteční a koncový úhel": for example `25,30,150` |
| `osb` arc, centre and point | centre, point on the arc (F4 type the radius), start direction, end direction (F4 type angle) |
| `o3b` arc through 3 points | three points |
| `o2b` arc, radius and 2 points | radius, two points, side of the centre |
| `obt` arc to a tangent | radius, end point, pick the tangent item, side of the radius |
| `2er` fillet arc between 2 items | pick two, give radius: adds only the arc, the lines are not trimmed |

Angles are counter-clockwise from the X axis; arcs run counter-clockwise.

### Construction lines

Dotted help lines across the whole screen. Horizontal: `vkv` free (click, Enter), `vkp` by increment, `vka` absolute, `vkt` tangent to a circle. Vertical: `skv`, `skp`, `ska`, `skt`. Two settable angles: `1kn` / `2kn` set the angle, `1kv 1kp 1ka 1kt` and `2kv 2kp 2ka 2kt` draw. Erase one: `m1v m1s m11 m12`; all of one kind: `mvv mvs mv1 mv2`; everything: `mvk` ("jsi si jist ? [n]" Ano/Ne). Snap to their crossings with C.

## Editing in 2D

**The order differs from most CAD programs: you give the points and numbers first and pick the items last.** Picking ends with a confirm. A copy count of **0 moves** the original.

| command | steps |
|---|---|
| `mpo` Mazání (erase) | pick, confirm. F4 erases the whole drawing |
| `und` / `red` | undo / redo (the program's Undo and Redo menu words) |
| `pos` Posun (move, copy) | "odkud" (from), "kam" (to), number of copies [0], pick, confirm |
| `rot` Rotace | centre, angle (positive = counter-clockwise), copies, pick |
| `zve` Zvětšení (scale) | centre, factor, copies, pick |
| `zrc` Zrcadlení (mirror) | click the axis line (F4 draws one), copies [1], a mirror value [-1 = plain mirror; other values also scale across the axis], pick |
| `plo` Do plochy (rectangular array) | raster origin, step along row 1, step along row 2 (two points), "počet kopií 1. a 2. řady" [1,1]; `3,2` makes a 4 x 3 field |
| `ekv` Ekvidistanty (offset) | dialog: počet kopií (copies), vzdálenost ekvid. (distance, 5), "ve vzdálenosti" or "bodem" (through a point), "čarám, kružnicím" (lines, circles), "linii" (chain), "dotvořené linii" (completed chain), "jen k jednomu segmentu" (one segment only). Then pick the line or arc and click the side |
| `pro` Protáhnout (stretch) | two corners of a window, a reference point, its new position |
| `dro` `dpo` `dzv` `dpr` `dpt` | rotate, move, scale, move+rotate and stretch by dragging |
| `ore` Odřezání hranicí (trim) | pick the boundary (F4 make one), **click the side to cut off**, pick the item |
| `nat` Natáhnout (extend) | pick the boundary, pick the item |
| `dbo` split at a point | pick line or arc, give the point |
| `dhr` split by a boundary | pick boundary (F4 make one), then the item |
| `vsg` Vytržení segmentu (break) | first break point, second break point, the item |
| `roh` Tvorba rohu (corner) | pick the two lines or arcs; they are trimmed or extended to meet (F4: no trimming) |
| `shr` Srážení hran (chamfer) | pick two lines, "vzdálenost 1. a 2. sražení" [1,1] (F4 distance and angle) |
| `zhr` Zaoblení hran (fillet) | pick two lines, radius [1]; the lines are shortened |
| `ckr` full circle from an arc | pick the arc, confirm |
| `roz` Rozpad (explode) | pick, confirm: polylines into segments, dimensions into text, arrows and lines, blocks into their parts |
| `rbf` explode text into lines | pick, confirm |

### Layers, colours, line styles

- `nvs` (F8), "Vrstvy": a new drawing has the layers **0** (white), **obrys** (outlines, yellow), **osa** (axes), **kota** (dimensions), **srafy** (hatching), **pomoc** (auxiliary, red) and **text** (cyan). Buttons: Nová (new), Změnit (change), Zruš vrstvu (delete), set only colour or only line style, OK.
- `mvr` moves items to another layer: first pick an item on the wanted layer (or F4 to give the layer), then the items to move. `vrs` highlights what is on a layer.
- `mpe` change the pen (colour) of items; F4 takes the colour of an item you pick.
- `mst` change line style, same order ("Vyber styl"): 1 solid, 2 dotted, 3 dash-dot, 4 short dashed, 5 long dashed, 6 phantom, 7 dash-dot (second form).
- `zne` hide picked items; `zvi` unhide: "Položky" (items; answer Ano for the whole drawing) or "Vrstvy" (layers).

## Text

| command | what | steps |
|---|---|---|
| `tex` Řádky textu | lines of text | click the start of the line, "piš text"; Enter ends a line, an empty line ends. F4 attributes |
| `poz` Poznámka | note of up to 10 lines | type, Enter twice; then click its place, Enter |
| `etx` | rewrite a text | pick it, edit, Enter |
| `atx` | change attributes | dialog: výška (height, 3), úhel (angle), sklon (slant), relativní šířka (width factor), meziřádková rozteč (line spacing 1.7), reference point, font (simplex); tick which of these to apply, OK; pick texts or dimensions, confirm |
| `ztx` | justify | "doleva / doprostřed / doprava" (left / centre / right), give the x position, then pick lines |
| `ptx` | shift text lines up or down | pick the lines, confirm, pick the line the shift goes by, type the number of lines (positive = down, negative = up) |
| `stx` | change width | pick the text, measure its old width and the new width on screen |
| `vlt` | insert a text file | |

`tpr` sets the defaults for new text. Czech letters are typed on a Czech keyboard.

## Dimensions

**A dimension is kept only after you confirm it: click its place, then Enter.** The text is the measured value (for example 59,8981, with a decimal comma), so snap the points (L, M, @) to get round numbers.

| command | dimension | steps |
|---|---|---|
| `kho` / `kve` | horizontal / vertical | first point, second point, position of the dimension |
| `ksi` | aligned (oblique) | same |
| `kdi` | diameter (⌀) | pick a circle, place |
| `kra` | radius (R) | pick an arc or circle, place (F3 centre of the arc) |
| `kuh` | angle | first line, second line (F4 the angle over 180, F3 the supplement), place |
| `khz` `khr` `hrz` | horizontal from a baseline / chain / chain from a baseline | give points one after another, place, confirm |
| `kvz` `kvr` `vrz`, `skz` `skr` `srz` | the same, vertical and oblique | |
| `khd` `kvd` `ksd` | with ⌀ in front of the value | like `kho`, `kve`, `ksi` (vertical and oblique) |
| `hza` `vza` `sza`, `dza` | thread, with M in front; thread diameter | likewise |

While placing, **F4** changes the text and **F3** the shape of the dimension.

- `ekt` rewrite a dimension: click it; the old value is offered for editing; F4 attributes, F3 tolerances; Enter.
- `pkt` move only the text of a dimension or a text: pick, confirm, give the new place, click, Enter.
- `eko` change the shape of a dimension already drawn.

### Surface finish, welds, tolerances

Click the line it belongs to (F4 puts it in the drawing corner, F3 extends an extension line), then give the direction.
Then the arrow position, further points, Enter. It reads like `5 ◣ 1 x 30`.

## Hatching

| command | how |
|---|---|
| `sra` | "zadej úhel a vzdálenost šraf" [45,2] (angle, spacing; F4 crossed). Then pick all boundary items, or a window round them, and confirm. F3 builds the boundary from segments |
| `asr` (automatic) | angle and spacing; click one edge of the boundary ("ukaž segment hranice šraf", F4 hides a segment for a moment, F3 repairs a failure); click **the side to be hatched**; Enter when asked for more boundaries; confirm |
| `srv` / `asv` | pattern hatching, picked or automatic: dialog "vyber vzor šraf" with preview and density |
| `vsv` | define a new pattern |

## Parametric associations and developments

In this version's command list and menu: `tpa`, `kpa`, `epa` make, draw and edit parametric associations; `rkk`, `rkr`, `rrh`, `rro`, `rrr` are developments of cones, prisms and pipes; `e32n` exports 3D to 2D without hidden-line removal; `ptv2` parametric shapes; `edi` edits icons.

## Measuring and information

`vzd` gives "vzdálenost, úhel, delta X, delta Y" (distance, angle, differences in X and Y). Snap both points with their keys.
- `pol`: pick an item: type, colour, layer, line style, and for every vertex X, Y, dx, dy, length and angle. The best way to check what you have drawn.
- `uhe`: angle, with a menu of ways to define it. `sou`: coordinates of a point (F4 absolute).
- `_info` (Nastavení > Vypsat informace) and Shift+F3 show system information.

## Blocks and symbols

- `ibl` make a block: reference point; up to 32 connection points (may be none), confirm; pick the items, confirm; a list of attribute names opens (množství quantity, název - rozměr name and size, norma standard, materiál, materiál výchozí raw material, třída odpadu scrap class, čistá / hrubá hmotnost net / gross mass, číslo výkresu drawing number, posice item number). OK.
- `vbl` insert a block (`.bkb`) or a DXF: pick folder and file in the dialog, click the place, Enter. While placing, F4 rotates, scales or puts it at 0,0.
- `ubl` save a block to file.
- `eda` attributes ("Editovat, doplnit" edit / "Vyřadit" remove): click a block or association. `eab` its name and name supplement. `erb` move its reference point, `ebl` edit its lines.
- `ili` joins connected lines and arcs into a path ("linie"): click the start (an end point) on the first item, then pick the items to join.
- `tas` make an association (attributes on items that are not a block), `eas` edit it, `zas` cancel it.
- **Symbols:** `vls` insert: choose from "vyber symbol" (1 straightness, 2 flatness, 3 roundness, 4 cylindricity, then profile, surface, parallelism, perpendicularity, angularity, position, concentricity, symmetry and more), click, Enter; F4 rotates, F3 scales. `vsy` make one: reference point, connection points, pick the items, give its number. A symbol library is saved together with the drawing, which the demo refuses.
- `ram` draws the double frame of the sheet format at once.

## Standard parts

The 2D menu **Knihovny** holds (from this version's menu file): Šrouby, Matice, Podložky, Kolíky a pera, Ložiska, Drážkování, závity, Válcované profily, Kroužky a ostatní, Hydraulika, Tolerance, Elektro, Pneu, Svary, Razítka.
Pick a standard from the picture window "vyber prvek", choose size and length, OK, click the reference point, Enter.
The standards inside each library are shown by its picture window.

## Title blocks and parts lists

The demo cannot save the drawing but **does** write the title-block data, to `vykresy\name.inf` beside it: after a restart,
a new drawing of the same name shows them again in `zin`.

1. Knihovny > **Razítka**: a window of pictures, "vyber prvek". Click the first form. Click where the **lower right corner** of the title block goes (rest the cursor on the frame corner and type L), Enter. F3 while placing sets a new point to hold it by. Keep the mouse near the middle of the screen before the next steps: dialogs open around it and can hang off the bottom.
2. `zin` (fill in): in "vyber informační masku" click the `…\lib\cfg\` folder button (the second one) and then `stand.ims`. Answer Ano to "vykreslit informace do razítka - tabulky ?". From the list "vyber typ negrafické informace" choose a field: NÁZEV (name), ČÍSLO VÝKRESU (drawing number), MĚŘÍTKO (scale), POČET KUSŮ (quantity), NÁZEV - ROZMĚR, POLOTOVAR (blank), MAT. KONEČNÝ, MAT. VÝCHOZÍ (final and raw material), TŘÍDA ODPADU, Č. VÁHA (net mass) and so on. Type the text, Enter. Repeat, then OK.
3. "zadej referenční bod razítka": give the lower right corner of the title block again, Enter; the texts are drawn from that point.

The rest of this system:

- `gzi` fills the same fields by clicking into the boxes, `vyi` erases data, `vin` lists a drawing's data.
- `exa` collects the attributes of all blocks and associations, counting equal ones, into a text or an archive file. An attribute containing `*N` marks a bought part with no drawing; `*NB` keeps an item (frames, title blocks) out of the list.
- `arc` edits an archive (a product structure): remove, move, add, indent items; `pda` adds the current drawing. Export/Import turns archives into parts lists, fills title blocks from them and exports to other databases. `vlt` puts a finished list into the drawing.
- Masks: `pri` title blocks (`*.ims`), `ama` archive and attributes (`stand.ams`), `tkm` transfer between the two (`stand.xms`), `ema` export to ASCII (`stand.ems`).
- The Menu has ready macros for this: `!kus`, `!kus5`, `!kus10`, `!kus15`, `!kus20`, `!kus22` (1 to 22 parts-list rows), `!exa`, `!exa1` (parts list), `!razkus` (title block with parts list), `!zin` (corner title block), `!ram` (frame), `!arc`, `!vykr` (a sample drawing).

## Calculations

Typed commands, also in the menu. The dialogs are in Czech without accents.

| command | calculation | command | calculation |
|---|---|---|---|
| `vlo` | bearing load rating | `vds` | splines |
| `voh` | beam (bending) | `vkh` | torsion |
| `tla` / `taz` | compression / tension spring | `vrp` | belt drive |
| `vss` | bolted joint | `vcs` | spur gears |
| `vkk` | pins | `vks` | bevel gears |
| `vps` | parallel key joint | `_cal` (Shift+F9) | calculator |

The bolt dialog (`vss`) takes thread, load, allowed stress, stiffness of bolt and flange, preload. The beam dialog (`voh`) wants the beam's character first, then sections, supports and loads, and draws deflection, forces, moments and stresses.

## 3D solids

Type `3d` (or click **3D** at the right end of the menu bar); `2d` or the **2D** word returns. The menu words stay
the same, their contents change. The box at top right shows the axes X, Y, Z. The demo will not save.

VariCAD builds solids from basic bodies and from 2D outlines, combines them in Boolean trees, and computes their properties.

### Basic bodies

Each opens a dialog with a picture showing what the letters mean; the fields below are in the order shown.

| command | body | fields |
|---|---|---|
| `3hr` Hranol | box | **c, a, b** |
| `3va` Válec | cylinder, standing along Z on its origin | h, d |
| `3ku` Kužel | cone, truncated | l, d1, d2 |
| `3kj` Komolý jehlan | truncated pyramid | h, a, b, c, d, e, f |
| `3tr` Trubka | tube | l, d1, d2 |
| `3kt` Kuželová trubka | conical tube | l, d1, d2, d3 |
| `3ko` Koleno trubka | pipe elbow | a (angle), d1, d2, d |
| `3kp` Koleno plné | solid elbow | in the menu, but typed it answers "neznámý příkaz" (unknown command) |

"odměřit" measures a value, "převzít" takes a value from an existing body, "převzít vše" takes all of them, "barva tělesa" sets the colour. The origin of a body is in the **middle of one end face**: a box typed 60, 20, 80 is 20 x 80 x 60 along x, y, z.

### Placing a body

The prompt **"umístění tělesa (těles)"** appears with a small icon menu.

- Right click accepts the offered position. **A new body is offered where the last one was put**, not at the origin
; `n3l` sets that.
- Press `k` and type `x,y,z` to put it at coordinates (`0,0,0`).
- The point letters are in the Snap menu: M midpoint, E end point, @ arc centre, C centre of an intersection curve,
  O nearest, K coordinates, D dx dy dz, G from a point, B between points, P reference point.
- Alignment modes: `x<` `y<` `z<` turn the body's x, y or z axis to match an axis of another body; `x+ y+ z+`
  along the normal of a picked face, `x- y- z-` against it; `-` / `+` set a face of the body against / with another face.
  The x axis is drawn red, y blue, z magenta.
- Several copies can be placed while inserting or moving (`tte`).

### Bodies from a 2D outline

Draw closed outlines in 2D first, then give the command in 3D; the program goes to the 2D screen to collect them and comes back to place the body.

**Extrusion, `ep3`:** draw, say, a rectangle with a circle inside.

1. "položky pro vytažený profil (F4 …)": pick the sides of the outline; selection modes can find a whole closed outline
. F4 switches between giving a reference point and letting the program take one.
2. "ukaž segment obrysu blíže začátku": click a side. "ukaž stranu vně obrysu": click outside the outline.
3. Pick any hole outlines inside it, Enter.
4. "zadej referenční bod" (the body's origin), "zadej výšku tělesa" (height). Place it.

**Revolution, `rp3`:** pick the outline the same way, then "ukaž první bod osy rotace" and "druhý bod" (two points
of the axis). The outline must be one continuous line that does not cross the axis.

Outlines must not cross.

### Holes, fillets, chamfers, milling

- `3di` Díra: dialog **l** (length), **l1** (how far the tool sticks out), **d** (diameter), in that order, with no other
  options. The dialog comes after "vyber těleso, do kterého se vrtá díra" (click an edge of the body); then place
  the tool. A hole has a flat end. `mte` changes it later.
- `zh3` fillet edges: click edges, right click, give the radius, OK. `sh3` chamfer edges: the same. Several edges must form one continuous curve. The command stays active: Esc.
- `3fr` milling with a cylindrical cutter, `3ds` end-mill slot.

### Combining and changing

- `spt` union: click an edge of one body, then an edge of the other. `rte` subtract: first the tool ("které se odečítá"), then the body it is taken from. Bodies must overlap or touch over a face.
- `mp3` erase, `und` undo, `red` redo.
- `tte` move, rotate, copy: pick bodies, right click, then the placing keys above.

**Selecting bodies.** Click edges (a click on a face finds nothing). The Výběr menu gives: **T** all from the
tree, **A** the whole model space, **S** from the tree one by one, **B** a subset of the tree, **N** subsets with the
differences. Right click ends the selection.

### Views and display

Views are in the Pohled menu (basic views, rotation about the axes, zoom, pan); `plb` is the left side view, `piz` the isometric one, `zau` shows all.

### Measuring bodies

- `obj` volume, centre of gravity, mass: choose precision (hrubá, střední, přesná, nejvyšší = coarse to finest), pick an edge, right click: "výsledný objem těles", "souřadnice těžiště", "hmotnost". The window has **"měrná hmotnost"** (density) for a material list (steels, cast irons and more; 7.87 g/cm³ for steel). Close with Esc.

### Assemblies and sections

This version does not work with assemblies: one drawing can hold several bodies, which can be edited, added, moved and
erased. A section is made only with Boolean operations: mill with `3fr`, or subtract a cutting body with `rte`, then export
the view; `mp3` removes the cut.

### From 3D to a 2D drawing, `e32` (Ctrl+X)

The view **on the screen** is what gets drawn, so set the view first.

1. `e32`. "vyber položky k exportu do 2D": press **A** (all), right click.
2. The 2D screen asks "ukaž referenční bod vkládání (RETURN pro vložení do 0,0)": click a place for the view.
3. "připojený export ze 3D :" choose **Zachovat** (keep), Posunout (move) or Zrušit (cancel).
4. A menu follows: **Pokračovat** (go on), **Konec, 3D** or **Konec, 2D**, which says where you end up.

The view arrives as ordinary 2D lines that can be dimensioned, with hidden edges removed; `e32n` exports all edges
.

### Parts in 3D

The 3D menus of this version have no parts libraries: the entries for bolts and bearings are commented out in
`cfg\menu3.cz`.

## Settings (menu Změna)

The Změna menu: Vrstvy (`nvs`, layers), Výkresu (`zvy`, drawing), Step `ste` F9, Step vypne (off) `nst` F9,F4,
Ortho `ort` F11, Ortho vypne `nor` Shift+F11, Síť (grid) `sit`. In 3D it holds the centre of view rotation and view
rotation. The Help menu: Činnost (F1), Komunikace (Shift+F2), Manuál, Nové, O VariCADu.

`_info` lists the release, "Licence udělena: Demonstracni verze", the drawing's name, units, grid, format, scale
and folders.

Files in `C:\VariCAD\cfg`: menus `menu.cz`, `menu3.cz`, icons `imenu.cz`, keys `fkeys.cz`, `ctrlk.cz`, `system.con`.

## Printing

`wps` prints on the default Windows printer, `wpr` lets you choose one, `ntw` sets line widths per colour.

## Help

F1 is help on the current step, `man` the Czech manual (from the program's key and command files). The manual is in
`lib\` (`man.cz`, Kamenický code).

## Traps

1. **Drawings cannot be saved.** Answer Ne when quitting.
2. A click where lines cross may pick the wrong one: in `rot` it took the pitch circle and then a centre line.
3. A dialog that does not appear may be behind the window (installer).
4. Views do not zoom to fit after changing: `zau`.
5. The volume from `obj` at default precision is noticeably off.

## All commands by menu

Taken from this version's own menu files (`cfg\menu.cz`, `menu3.cz`). The Czech is the program's; the English is a translation. `lib\commands.cz` lists 354 command names; some are typed only. A blank English cell means the entry is self-explanatory from the Czech or was not worked out. Commands are typed without the leading underscore.

## 2D menus

**top level**

| command | Czech | English |
|---|---|---|
| `und` | Undo | undo |
| `red` | Redo | redo |
| `3d` | 3D | switch to model (3D) space |

**Soubor — File**

| command | Czech | English |
|---|---|---|
| `vyv` | Otevřít/Nový    Tab | Open/New |
| `dvy` | Otevřít další | Open another |
| `zvy` | Změna výkresu | Switch drawing |
| `kvy` | Zavřít | Close |
| `ulo` | Uložit           F2 | Save |
| `ulj` | Uložit jako | Save as |
| `uca` | Uložit část | Save part |
| `vca` | Připojit výkres | Attach (merge) a drawing |
| `hks` | Export/Import | batch conversion |
| `zfo` | Náhled | zoom to sheet format |
| `kon` | Konec | Quit |

**Soubor — File > Prohlížení — Browse**

| command | Czech | English |
|---|---|---|
| `vkr` | Výkresů | drawings |
| `vtx` | Textů | texts |

**Soubor — File > Tisk — Print**

| command | Czech | English |
|---|---|---|
| `wps` | Systémová tiskárna Windows | print to the default Windows printer |
| `wpr` | Tiskárny Windows | print (Windows printers) |
| `plt` | Výstup plotter | |
| `prn` | Výstup tiskárna | |
| `las` | Výstup laser. tisk | |
| `imp` | Implicitní výkres | save settings |

**Soubor — File > Bloky — Blocks**

| command | Czech | English |
|---|---|---|
| `ubl` | Uložení bloku | save block |
| `vbl` | Vyvolání bloku | insert block |
| `ibl` | Tvorba bloku | integrate (create) block |
| `ebl` | Editace bloku-linie | edit block lines |
| `eda` | Editace atributů | edit attribute |
| `erb` | Editace ref. bodu | edit block reference point |
| `eab` | Editace názvu bloku | edit block name |
| `ili` | Integrace linie | integrate line into block |

**Soubor — File > Symboly — Symbols**

| command | Czech | English |
|---|---|---|
| `akn` | Aktivace knihovny | activate symbol library |
| `vsy` | Vytvoření symbolu | create symbol |
| `vls` | Vložení symbolu | insert symbol |
| `isy` | Integrace do symbolu | integrate into symbol |

**Soubor — File > Archiv — Archive**

| command | Czech | English |
|---|---|---|
| `arc` | Archiv | Archive |
| `pda` | Uložit do archivu | add drawing to archive |
| `zin` | Vyplnění razítek | fill in title block |
| `exa` | Extrakt položek | extract block attributes (parts list) |
| `vlt` | Vložení textu | insert text file |
| `vyi` | Výmaz dat z razítek | erase title-block data |
| `vin` | Výpis obsahu razítek | list title-block information |

**Soubor — File > Nastavení — Settings**

| command | Czech | English |
|---|---|---|
| `info` | Vypsat status | show information |

**Soubor — File > Nastavení — Settings > Nastavení kreslení**

| command | Czech | English |
|---|---|---|
| `kpr` | Kót | dimension parameters |
| `tpr` | Textu | Text |
| `spr` | Šipek | Arrows |
| `for` | Formát | change drawing format |
| `jed` | Jednotky-rámečky | formats and units |
| `zje` | Změna jednotek | change units |
| `imp` | Uložit nastavení | save settings |

**Soubor — File > Nastavení — Settings > Nastavení systému — system settings**

| command | Czech | English |
|---|---|---|
| `ces` | Cesty souborů | file paths |
| `zal` | Zálohování | drawing backup |
| `scr` | Display, kružnice | display, circles |
| `ngl` | OpenGL | OpenGL |
| `n2v` | Volba výřezu | selection window type |
| `ape` | Kursor, apertura | cursor, coordinate read-out |
| `zvu` | Zvuk | sound |
| `nmy` | Pohyb myši | mouse movement |
| `nwi` | Vlastnosti oken | window properties |
| `nfo` | Nastavení fontu | font sizes |
| `ntv` | Mapování tlačítek myši | mouse button mapping |
| `nkl` | Mapování klávesnice | keyboard mapping |
| `vom` | Autom. vyp. ortho | switch ortho off |
| `zst` | Malá a velká písmena | upper/lower case |
| `upg` | Uprade menu | upgrade menus from new version |
| `edt` | Editace knihoven | edit libraries |

**Soubor — File > Nastavení — Settings > Nastavení systému — system settings > Barvy**

| command | Czech | English |
|---|---|---|
| `nba` | Barvy | colours |
| `!b1` | Barva ocel | |
| `!b2` | Barva default | |
| `!b3` | Barva šedá | |
| `!b4` | Barva modrá | |

**Soubor — File > Nastavení — Settings > Nastavení masek — mask settings**

| command | Czech | English |
|---|---|---|
| `ama` | Pro archiv a atributy | for archive and attributes |
| `pri` | Pro razítka | for title blocks |
| `tkm` | Pro přenos archiv - razítka | archive-to-title-block transfer |
| `ema` | Pro přenos archivu do ASCII | archive to ASCII |
| `ema` | Pro export | archive to ASCII |

**Soubor — File > Nastavení — Settings > Výstup na periferie**

| command | Czech | English |
|---|---|---|
| `ntw` | Výstup na tiskárny Windows | print settings |
| `ppr` | Výstup na plotter | |
| `nti` | Výstup na tiskárnu | |
| `nlt` | Výstup na las. tiskárnu | |

**Menu — Menu (all drawing and editing commands)**

| command | Czech | English |
|---|---|---|
| `esc` | Ven                  Esc | Leave (Esc) |

**Menu — Menu (all drawing and editing commands) > Kreslení — Drawing**

| command | Czech | English |
|---|---|---|
| `sip` | Šipky | Arrows |

**Menu — Menu (all drawing and editing commands) > Kreslení — Drawing > Čára — line**

| command | Czech | English |
|---|---|---|
| `car` | Volný vstup | line, free input |
| `nca` | Násobná čára | multiline |
| `tan` | Tangenty | tangent lines |
| `osy` | Osy | axes |
| `obd` | Obdélník | rectangle |
| `mno` | Mnohoúhelník | polygon |
| `gra` | Graf | graph |
| `hri` | Hřídele | shafts |

**Menu — Menu (all drawing and editing commands) > Kreslení — Drawing > Kružnice/Oblouky — Circles/Arcs**

| command | Czech | English |
|---|---|---|
| `ksr` | Kružnice střed a poloměr | circle: centre and radius |
| `ksb` | Kružnice střed a bod | circle: centre and point |
| `k3b` | Kružnice 3 body | circle: 3 points |
| `k2b` | Kružnice poloměr a 2 body | circle: radius and 2 points |
| `2ek` | Kružnice 2 body na tečně a poloměr | circle tangent to 2 items |
| `tg3` | Kružnice 3 body na tečně | circle tangent to 3 |
| `osr` | Oblouk střed, poloměr a úhel | arc: centre, radius, angle |
| `osb` | Oblouk střed, bod a úhel | arc: centre, point, angle |
| `o3b` | Oblouk 3 body | arc: 3 points |
| `o2b` | Oblouk poloměr a 2 body | arc: radius and 2 points |
| `obt` | Oblouk poloměr a bod na tečně | arc: radius and point to tangent |
| `2er` | Oblouk 2 body na tečně a poloměr | fillet arc tangent to 2 items |

**Menu — Menu (all drawing and editing commands) > Kreslení — Drawing > Body — Points**

| command | Czech | English |
|---|---|---|
| `bod` | Volný vstup | point, free input |
| `buv` | Na úsečce vzd. | points on segment, by distance |
| `bup` | Na úsečce počet | points on segment, by count |
| `bkr` | Na oblouku počet | points on circle/arc, by count |

**Menu — Menu (all drawing and editing commands) > Kreslení — Drawing > Text — Text**

| command | Czech | English |
|---|---|---|
| `poz` | Poznámka | note (text) |
| `tex` | Řádky textu | lines of text |
| `vlt` | Vlož. text. souboru | insert text file |

**Menu — Menu (all drawing and editing commands) > Kreslení — Drawing > Šrafování — Hatching**

| command | Czech | English |
|---|---|---|
| `sra` | Šrafování | Hatching |
| `asr` | Aut. šraf. | automatic hatching |
| `srv` | Šrafování vzorem | pattern hatching |
| `asv` | Aut. šraf. vzorem | automatic pattern hatching |
| `vsv` | Vytvořit vzor | define/set hatch pattern |

**Menu — Menu (all drawing and editing commands) > Kreslení — Drawing > Kótování jednoduché — simple dimensions**

| command | Czech | English |
|---|---|---|
| `kho` | Vodorovné | horizontal dimension |
| `kve` | Svislé | vertical dimension |
| `ksi` | Šikmé | oblique (aligned) dimension |
| `kdi` | Průměr | diameter dimension |
| `kra` | Poloměr | radius dimension |
| `kuh` | Úhel | Angle |
| `kdr` | Drsnost | surface roughness symbol |

**Menu — Menu (all drawing and editing commands) > Kreslení — Drawing > Kótování sdružené — combined (chain/baseline) dimensions**

| command | Czech | English |
|---|---|---|
| `khz` | Vodorovné základna | horizontal dims from a baseline |
| `khr` | Vodorovné řetěz | horizontal chain dims |
| `hrz` | Vod. základna řetěz | horizontal chain-baseline dims |
| `kvz` | Svislé základna | vertical baseline dims |
| `kvr` | Svislé řetěz | vertical chain dims |
| `vrz` | Svislé základna řetěz | vertical chain-baseline dims |
| `skz` | Šikmé základna | oblique baseline dims |
| `skr` | Šikmé řetěz | oblique chain dims |
| `srz` | Šikmé základna řetěz | oblique chain-baseline dims |

**Menu — Menu (all drawing and editing commands) > Kreslení — Drawing > Kótování předznačené — prefixed dimensions (diameter, thread)**

| command | Czech | English |
|---|---|---|
| `khd` | Vodorovné D | horizontal diameter (D) dim |
| `kvd` | Svislé D | vertical D dim |
| `ksd` | Šikmé D | oblique D dim |
| `hza` | Vodorovné závit | horizontal thread dim |
| `vza` | Svislé závit | vertical thread dim |
| `sza` | Šikmé závit | oblique thread dim |
| `dza` | Průměr závit | thread diameter dim |

**Menu — Menu (all drawing and editing commands) > Kreslení — Drawing > Křivky — Curves**

| command | Czech | English |
|---|---|---|
| `eli` | Elipsy | ellipse |
| `spl` | Spline | spline |
| `esp` | Editace spline | edit spline |

**Menu — Menu (all drawing and editing commands) > Editace — Editing**

| command | Czech | English |
|---|---|---|
| `mpo` | Mazání | Erase |
| `zne` | Zneviditelnění | Hide |
| `zvi` | Zviditelnění | Unhide |

**Menu — Menu (all drawing and editing commands) > Editace — Editing > Transformace — Transformations**

| command | Czech | English |
|---|---|---|
| `pos` | Posun | move |
| `rot` | Rotace | rotate |
| `zve` | Zvětšení | scale |
| `plo` | Do plochy | copy into the plane (array) |
| `zrc` | Zrcadlení | mirror |
| `ekv` | Ekvidistanty | offset (equidistants) |
| `pro` | Protáhnout | stretch |

**Menu — Menu (all drawing and editing commands) > Editace — Editing > Dynamická transformace — Dynamic transformations**

| command | Czech | English |
|---|---|---|
| `dro` | Rotace | dynamic rotate |
| `dpo` | Posun | dynamic (dragged) move |
| `dzv` | Zvětšení | dynamic scale |
| `dpr` | Posun a rotace | dynamic move and rotate |

**Menu — Menu (all drawing and editing commands) > Editace — Editing > Modifikace — Modify (properties)**

| command | Czech | English |
|---|---|---|
| `roz` | Rozpad položek | explode items |
| `rbf` | Rozpad fontu | explode font (text to lines) |
| `pre` | Čára částečného řezu | partial section line (broken line) |
| `mvr` | Vrstvy | Layers |
| `mpe` | Pera | change pen of items |
| `mst` | Styl čáry | change line style of items |

**Menu — Menu (all drawing and editing commands) > Editace — Editing > Modifikace 1 položky — Modify one item (geometry)**

| command | Czech | English |
|---|---|---|
| `dbo` | Rozdělení bodem | split item at a point |
| `dhr` | Rozdělení hranicí | split item by a boundary |
| `ore` | Odřezání hranicí | trim item by a boundary |
| `nat` | Natáhnout k hranici | extend item to a boundary |
| `ckr` | Vytvořit celou kr. | make full circle from arc |
| `roh` | Tvorba rohu | make a corner |
| `vsg` | Vytržení segmentu | cut a segment out of an item |
| `shr` | Srážení hran | chamfer edges |
| `zhr` | Zaoblení hran | fillet edges |

**Menu — Menu (all drawing and editing commands) > Editace — Editing > Kóty a text — Dimensions and text**

| command | Czech | English |
|---|---|---|
| `etx` | Přepis textu | rewrite text |
| `atx` | Změny atr. textu | change text attributes |
| `ztx` | Zarovnání textu | justify text |
| `ptx` | Posun řádku | move a text line |
| `ekt` | Přepis a tol. kóty | rewrite dimension and tolerance |
| `stx` | Změna šířky textu | change text width |
| `pkt` | Posun textu kóty | move dimension text |

**Menu — Menu (all drawing and editing commands) > Výpočty — Calculations**

| command | Czech | English |
|---|---|---|
| `tla` | Tlačná pružina | compression spring calculation |
| `taz` | Tažná pružina | tension spring calculation |
| `vps` | Perový spoj | feather-key joint calculation |
| `vds` | Drážkování | spline joint calculation |
| `vss` | Šrouby | screws |
| `vkk` | Kolíky | pin calculation |
| `vkh` | Krut | torsion calculation |
| `vlo` | Ložiska | bearings |
| `vrp` | Řemenový převod | belt drive calculation |
| `vcs` | Čelní ozubení | spur gear calculation |
| `vks` | Kuželové ozubení | bevel gear calculation |
| `voh` | Ohyb nosníku | shaft bending calculation |
| `cal` | Kalkulačka | calculator |

**Menu — Menu (all drawing and editing commands) > Výpočty — Calculations > Rozviny**

| command | Czech | English |
|---|---|---|
| `rkk` | Rozvin kuželu | development of a cone |
| `rkr` | Rozvin kužel-roura | development: cone meeting pipe |
| `rrh` | Rozvin hranolu | development of a prism |
| `rro` | Rozvin roury | development of a pipe |
| `rrr` | Rozvin roura-roura | development: pipe meeting pipe |

**Menu — Menu (all drawing and editing commands) > Makra — Macros**

| command | Czech | English |
|---|---|---|
| `tma` | Tvorba makra | record a macro |
| `!vykr` | Makro Vyvolání ukázkového výkresu | macro: open sample drawing |
| `!arc` | Makro Vytvoření archivu | macro: create archive |
| `!exa1` | Makro Výstup na oddělený kusovník | macro: separate parts list |
| `!exa` | Makro Výstup na kusovník | macro: parts list |
| `!ram` | Makro Rámeček | macro: frame |
| `!razkus` | Makro Razítko s kusovníkem | macro: title block with parts list |
| `!zin` | Makro Vyplnit rohové razítko | macro: fill title block |

**Menu — Menu (all drawing and editing commands) > Makra — Macros > Makro Řádky kusovníku — parts-list rows**

| command | Czech | English |
|---|---|---|
| `!kus` | 1 řádek kusovníku | 1 parts-list row |
| `!kus5` | 5 řádků kusovníku | 5 rows |
| `!kus10` | 10 řádků kusovníku | 10 rows |
| `!kus15` | 15 řádků kusovníku | 15 rows |
| `!kus20` | 20 řádků kusovníku | 20 rows |
| `!kus22` | 22 řádků kusovníku | 22 rows |

**Menu — Menu (all drawing and editing commands) > Parametrizace, asociace**

| command | Czech | English |
|---|---|---|
| `kpa` | Kreslení param. asociace | draw parametric associations |
| `tpa` | Parametrizace | create parametric associations |
| `epa` | Editace param. asociace | edit a parametric association |
| `zas` | Zrušit asociaci | |
| `tas` | Tvorba běžné asociace | |
| `eas` | Editace běžné asociace | |

**Menu — Menu (all drawing and editing commands) > Kontrola — Check/query**

| command | Czech | English |
|---|---|---|
| `sou` | Souřadnice | typed coordinates |
| `vzd` | Vzdálenost | query distance |
| `uhe` | Úhel | Angle |
| `pol` | Údaje o položce | item information |
| `vrs` | Kontrola vrstev | check layer usage |

**Menu — Menu (all drawing and editing commands) > Množiny — Selection sets**

| command | Czech | English |
|---|---|---|
| `pmn` | Přidání do množiny | add to a selection set |
| `vmn` | Vypuštění z množiny | remove from a set |
| `smn` | Vypustit celou množ. | empty a whole set |
| `kmn` | Kontrola množin | check sets |

**Menu — Menu (all drawing and editing commands) > Kreslící pomůcky — Drawing aids**

| command | Czech | English |
|---|---|---|
| `sit` | Síť | grid |
| `ram` | Rámeček výkresu | drawing frame |

**Menu — Menu (all drawing and editing commands) > Kreslící pomůcky — Drawing aids > Vodorovné kon. čáry — horizontal construction lines**

| command | Czech | English |
|---|---|---|
| `vkv` | Volný vstup | horizontal construction line, free |
| `vkp` | Přírůstkem | horizontal construction line, by increment |
| `vka` | Absolutní | horizontal construction line, absolute |
| `vkt` | Tangenciální | horizontal construction line, as tangent |

**Menu — Menu (all drawing and editing commands) > Kreslící pomůcky — Drawing aids > Svislé kon. čáry — vertical construction lines**

| command | Czech | English |
|---|---|---|
| `skv` | Volný vstup | vertical construction line, free |
| `skp` | Přírůstkem | vertical c.l., by increment |
| `ska` | Absolutní | vertical c.l., absolute |
| `skt` | Tangenciální | vertical c.l., tangent |

**Menu — Menu (all drawing and editing commands) > Kreslící pomůcky — Drawing aids > Kon. čáry úhlu 1 — construction lines at angle 1**

| command | Czech | English |
|---|---|---|
| `1kv` | Volný vstup | angle-1 construction line, free |
| `1kp` | Přírůstkem | angle-1 c.l., increment |
| `1ka` | Absolutní | angle-1 c.l., absolute |
| `1kt` | Tangenciální | angle-1 c.l., tangent |
| `1kn` | Nastavení úhlu 1 | set angle 1 |

**Menu — Menu (all drawing and editing commands) > Kreslící pomůcky — Drawing aids > Kon. čáry úhlu 2 — construction lines at angle 2**

| command | Czech | English |
|---|---|---|
| `2kv` | Volný vstup | angle-2 c.l., free |
| `2kp` | Přírůstkem | angle-2 c.l., increment |
| `2ka` | Absolutní | angle-2 c.l., absolute |
| `2kt` | Tangenciální | angle-2 c.l., tangent |
| `2kn` | Nastavení úhlu 2 | set angle 2 |

**Menu — Menu (all drawing and editing commands) > Kreslící pomůcky — Drawing aids > Mazaní kon. čar — erase construction lines**

| command | Czech | English |
|---|---|---|
| `m1v` | Vodorovné | erase one horizontal c.l. |
| `m1s` | Svislé | erase one vertical c.l. |
| `m11` | Úhel 1 | erase one angle-1 c.l. |
| `m12` | Úhel 2 | erase one angle-2 c.l. |
| `mvv` | Všechny vodorovné | erase all horizontal c.l. |
| `mvs` | Všechny svislé | erase all vertical c.l. |
| `mv1` | Všechny úhel 1 | erase all angle-1 c.l. |
| `mv2` | Všechny úhel 2 | erase all angle-2 c.l. |
| `mvk` | Úplně všechny | erase all construction lines |

**Pohled — View**

| command | Czech | English |
|---|---|---|
| `prk` | Překreslit | redraw |
| `reg` | Regenerace | regenerate |
| `zpr` | Předchozí | previous zoom |
| `vyr` | Výřez | zoom window |
| `poh` | Pohled | bird's-eye view |
| `zdy` | Dynamicky | dynamic zoom |
| `pan` | Pan | pan |
| `zau` | Vše | zoom all |
| `zfo` | Formát | zoom to sheet format |
| `zul` | Uložit | save view |
| `zvv` | Vyvolat | recall view |

**Knihovny — Libraries (standard parts)**

| command | Czech | English |
|---|---|---|
| `@srouby97` | Šrouby | |
| `@mp97` | Matice | nuts |
| `@podlo97` | Podložky | washers |
| `@kol97` | Kolíky a pera | pins and keys |
| `@loz97` | Ložiska | ZKL bearings |
| `@dra97` | Drážkování, závity | splines, threads |
| `@42-97` | Válcované profily | rolled sections |
| `@kro97` | Kroužky a ostatní | rings and others |
| `@hy0` | Hydraulika | hydraulics |
| `@tol` | Tolerance | |
| `@wq` | Elektro | electrical |
| `@pneu` | Pneu | pneumatics |
| `@sva` | Svary | |
| `@rr` | Razítka | title blocks |

**Změna**

| command | Czech | English |
|---|---|---|
| `nvs` | Vrstvy | Layers |
| `zvy` | Výkresu | Switch drawing |
| `ste` | Step                F9 | step mode |
| `nst` | Step vypne       F9,F4 | |
| `ort` | Ortho              F11 | ortho |
| `nor` | Ortho vypne  Shift+F11 | ortho off |
| `sit` | Síť | grid |

**Help — Help**

| command | Czech | English |
|---|---|---|
| `hci` | Činnost           F1 | help on current activity |
| `hco` | Komunikace  Shift+F2 | help on communication |
| `man` | Manuál | manual |
| `nov` | Nové | new features |
| `infs` | O VariCADu | system information |

## 3D menus

**top level**

| command | Czech | English |
|---|---|---|
| `2d` | 2D | |

**Soubor — File**

| command | Czech | English |
|---|---|---|
| `vyv` | Otevřít/Nový    Tab | Open/New |
| `dvy` | Otevřít další | Open another |
| `zvy` | Změna výkresu | Switch drawing |
| `kvy` | Zavřít | Close |
| `ulo` | Uložit           F2 | Save |
| `ulj` | Uložit jako | Save as |
| `uca` | Uložit část | Save part |
| `vca` | Připojit výkres | Attach (merge) a drawing |
| `kon` | Konec | Quit |

**Soubor — File > Nastavení — Settings**

| command | Czech | English |
|---|---|---|
| `info` | Vypsat status | show information |

**Soubor — File > Nastavení — Settings > Nastavení modelování**

| command | Czech | English |
|---|---|---|
| `n3d` | Tvorba 3D | set 3D solid creation |
| `n3l` | Vstupy 3D | 3D body placement |
| `n3z` | Zobrazení 3D | 3D display settings |
| `ndz` | Rotace pohledu | dynamic redraw setting |

**Soubor — File > Nastavení — Settings > Nastavení systému — system settings**

| command | Czech | English |
|---|---|---|
| `ces` | Cesty souborů | file paths |
| `zal` | Zálohování | drawing backup |
| `scr` | Display, kružnice | display, circles |
| `ngl` | OpenGL | OpenGL |
| `n2v` | Volba výřezu | selection window type |
| `ape` | Kursor, apertura | cursor, coordinate read-out |
| `zvu` | Zvuk | sound |
| `nmy` | Pohyb myši | mouse movement |
| `nwi` | Vlastnosti oken | window properties |
| `nfo` | Nastavení fontu | font sizes |
| `ntv` | Mapování tlačítek myši | mouse button mapping |
| `nkl` | Mapování klávesnice | keyboard mapping |
| `vom` | Autom. vyp. ortho | switch ortho off |
| `zst` | Malá a velká písmena | upper/lower case |
| `upg` | Uprade menu | upgrade menus from new version |
| `edt` | Editace knihoven | edit libraries |

**Soubor — File > Nastavení — Settings > Nastavení systému — system settings > Barvy**

| command | Czech | English |
|---|---|---|
| `nba` | Barvy | colours |
| `!b1` | Barva ocel | |
| `!b2` | Barva default | |
| `!b3` | Barva šedá | |
| `!b4` | Barva modrá | |

**Menu — Menu (all drawing and editing commands)**

| command | Czech | English |
|---|---|---|
| `esc` | Ven                Esc | Leave (Esc) |

**Menu — Menu (all drawing and editing commands) > Modelování obecně — general modelling**

| command | Czech | English |
|---|---|---|
| `rp3` | Rotace profilu | solid of revolution |
| `ep3` | Vytažení profilu | extruded profile |
| `rpr` | Neúplná rotace | revolve less than 360 |
| `jeh` | Komolý jehlan | pyramid |

**Menu — Menu (all drawing and editing commands) > Základní objemy — basic solids**

| command | Czech | English |
|---|---|---|
| `3hr` | Hranol | 3D box |
| `3va` | Válec | 3D cylinder |
| `3kj` | Komolý jehlan | 3D truncated pyramid |
| `3ku` | Kužel | 3D cone |
| `3vz` | Válec + zaoblení | |
| `3vs` | Válec + sražení | |
| `3tr` | Trubka | 3D tube |
| `3kt` | Kuželová trubka | 3D conical tube |
| `3ko` | Koleno | 3D pipe elbow |

**Menu — Menu (all drawing and editing commands) > Odebírání objemu — removing volume**

| command | Czech | English |
|---|---|---|
| `3di` | Díra | 3D flat-bottomed hole |
| `3dk` | Vrtaná díra | |
| `3fr` | Frézování | 3D milling |
| `3ds` | Drážka | 3D end-mill slot |
| `zh3` | Zaoblení hran | 3D edge fillet |
| `sh3` | Sražení hran | 3D edge chamfer |

**Menu — Menu (all drawing and editing commands) > Editace — Editing**

| command | Czech | English |
|---|---|---|
| `mp3` | Mazání | Erase |
| `tte` | Transformace a kopírování | transform solids |
| `zn3` | Zneviditelnění | Hide |
| `zv3` | Zviditelnění | Unhide |
| `mte` | Změna tvaru | modify solids |
| `nb3` | Změna barvy | 3D colour |

**Menu — Menu (all drawing and editing commands) > Booleovské stromy — Boolean trees**

| command | Czech | English |
|---|---|---|
| `rte` | Rozdíl těles | subtract solids |
| `rtz` | Rozdíl se zachováním | subtract keeping tool |
| `spt` | Součet těles | union solids |
| `rbs` | Rozbití stromu | break Boolean tree |

**Menu — Menu (all drawing and editing commands) > Kontrola — Check/query**

| command | Czech | English |
|---|---|---|
| `vz3` | Vzdálenost | 3D distance |
| `so3` | Souřadnice | typed coordinates |
| `obj` | Hmotnost a těžiště | solid volume |
| `klz` | Kolize těles | solid interference |
| `klzo` | Opakovaná kolize | repeated interference check |

**Menu — Menu (all drawing and editing commands) > Výstup do 2D**

| command | Czech | English |
|---|---|---|
| `e32` | Výstup se zneviditelněním | export 3D to 2D |
| `e32n` | Bez zneviditelnění | 3D to 2D without hidden-line removal |

**Pohled — View**

| command | Czech | English |
|---|---|---|
| `crp` | Rotace pohledu | partial view rotation |
| `zdy` | Zvětšení | dynamic zoom |
| `pan` | Pan | pan |
| `zpr` | Undo | previous zoom |
| `zrd` | Redo | zoom redo (3D) |
| `vyr` | Výřez | zoom window |
| `zau` | Vše | zoom all |

**Pohled — View > Základní pohledy — basic views**

| command | Czech | English |
|---|---|---|
| `pna` | Nárys | front view |
| `plb` | Levý bokorys | left side view |
| `ppb` | Pravý bokorys | right side view |
| `ppu` | Půdorys | top view |
| `pzp` | Pohled zpět | back view |
| `pze` | Pohled zespodu | bottom view |

**Pohled — View > Rotace kolem os — rotate about axes**

| command | Czech | English |
|---|---|---|
| `x90` | Kolem x o 90 | rotate 90 about X |
| `x180` | Kolem x o 180 | rotate 180 about X |
| `x270` | Kolem x o -90 | rotate 270 about X |
| `y90` | Kolem y o 90 | rotate 90 about Y |
| `y180` | Kolem y o 180 | rotate 180 about Y |
| `y270` | Kolem y o -90 | rotate 270 about Y |

**Změna**

| command | Czech | English |
|---|---|---|
| `srp` | Střed rotace pohledu | view rotation centre |
| `srpi` | Střed rotace interaktivně | interactive rotation centre |
| `ndz` | Rotace pohledu | dynamic redraw setting |

**Help — Help**

| command | Czech | English |
|---|---|---|
| `hci` | Činnost           F1 | help on current activity |
| `hco` | Komunikace  Shift+F2 | help on communication |
| `man` | Manuál | manual |
| `nov` | Nové | new features |
| `infs` | O VariCADu | system information |

## Command names in no menu

Listed in `lib\commands.cz`, not reached from a menu (not all tried): `dpt`, `edi`, `eko`, `f3opt`, `f4opt`, `gzi`, `mkb`, `nar`, `pdc`, `piz`, `prg`, `pros`, `psp`, `ptv`, `ptv2`, `pzi`, `rep`, `rtp`, `sca`, `scl`, `setdbg`, `sms`, `stm`, `sys`, `test`, `ucs`, `uv1`, `uv2`, `uv3`, `uv4`, `uv5`, `uv6`, `uv7`, `uv8`, `vv1`, `vv2`, `vv3`, `vv4`, `vv5`, `vv6`, `vv7`, `vv8`, `z3d`, `zmm`, `zoom`, `zpo`.
