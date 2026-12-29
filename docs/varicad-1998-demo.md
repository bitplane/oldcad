# Using VariCAD Demo 6.0-1.0 (Windows, Czech, 1998)

VariCAD is a mechanical engineering CAD program by **VariCAD s.r.o. of Liberec, Czech Republic**. This demo, from the
January 1998 cover CD of the Czech magazine Chip, has a Czech interface: 2D drafting, dimensioning, libraries of machine
parts, calculations and 3D solid modelling. It will not save drawings.

Coordinates are in millimetres.

## What the demo will and will not write

| what | result |
|---|---|
| Save `ulo` (F2), save as `ulj` | refused: **"demo nepíše soubory na disk"** (`ulj` shows the file dialog first) |
| Save block `ubl` | refused: **"demo nepíše na disk"** |
| Quit `kon` with a drawing changed | asks **"uložit změny draw\priruba.dwb ?"** (save changes?): answer **Ne** to leave. Ano writes no drawing |
| Title-block data, `zin` | **written**: `draw\name.inf` beside the (unsaved) drawing, and read back later |
| Batch converter `hks`, "z dxf" | **written**: a `.dwb` for every `.dxf` in the folder |
| Batch converter `hks`, "do dxf" | refused: **"demo nepíše soubory na disk"** |

No demo notice appears at start-up. Treat every drawing made here as temporary.

## Running it today

- `VARICAD.EXE` is a self-extracting archive of an InstallShield 3 installer (`setup.exe`, `data.1`…). Unpack it
  with an unzip tool into an empty folder and run `setup.exe`: **Další** (Next) through the pages, **No** to
  "Chcete číst soubor README.TXT ?", OK. The last two boxes can hide behind the blue installer background; if the
  installer seems stuck there, bring them to the front.
- Program: `C:\Program Files (x86)\VariCAD`; working folder `C:\VariCAD` (`cfg\`, `draw\`). Start with that as
  the working folder.
- First start: "neexistující nebo nepřístupné konfigurované adresáře požadované pro zápis" (missing folders `draw`,
  `backup`): press **"vytvořit chybějící adresáře"** (create them). Then upgrade notes (OK, Ven), then
  "upgrade privátních menu novými systémovými" (OK), then "změny se provedou až při novém spuštění VariCADu".
  Quit with `kon` and start again; if the program is killed instead, the notes come back.
- The window is sized from the screen when the program starts and may hang off it: move it to the top left corner.
  Resizing it afterwards does not move the contents.

## The screen

- **Menu bar:** Soubor (File), Menu (drawing and editing), Pohled (View), Snap, Výběr (Selection), **F3**, **F4** (the two options of the current prompt), Knihovny (Libraries), Nastavení (Settings), Undo, Redo, Help, **3D**. In 3D, F3 and F4 are not on the bar and the last word is **2D**.
- **Drawing area:** black, with a dot grid in 2D.
- **Top right box:** current layer, colour and line style, cursor position; in 3D the axes.
- **Icon panel** down the right side, four buttons wide. A corner triangle marks a button with more behind it (hold the button down).
- **Prompt area** at the bottom; idle it says **"vyber položku z menu nebo zadej příkaz :"** (pick a menu item or
  type a command).

To open a submenu, click the menu entry near its right end, by the arrow.

## Giving commands

Commands have short names of 2 to 8 characters. **Type the name and press Enter**, or pick it in the menus. This guide gives the short names; the full list by menu is at the end.

- **Left button:** give a point or pick an item. **Right button** (or Enter): confirm. **Middle button** or Ctrl+Backspace: one step back.
- **Esc** ends the command and returns to the idle prompt. Confirm what you want to keep first.
- Many commands repeat until Esc.
- Dialogs open centred on the mouse pointer. Result windows close with Esc.
- In the line-style box click the **numbered button** itself.

### Keys

From `cfg\fkeys.cz` and `cfg\ctrlk.cz`; change the files to change the keys.

- F1 `hci` help on the current step, F2 `ulo` save, F3 and F4 options of the prompt, F5 `zoom`, F6 `prk` redraw, F7 `ape` cursor and coordinate read-out, F8 `nvs` layers, F9 `ste` step mode, F10 `ort` ortho.
- Shift+F1 `manb` back into the manual, Shift+F2 `man` manual, Shift+F3 `info` status, Shift+F4 `ucs` coordinate origin, Shift+F5 `zpo` highlight an item, Shift+F6 `reg` regenerate, Shift+F7 `red` redo, Shift+F8 `und` undo, Shift+F9 `cal` calculator, Shift+F10 `nor` ortho off.
- On Windows the manual and the Nastavení menu give **F11** and Shift+F11 for ortho, not F10. The menus and manual also differ from the file on Shift+F2 (help on the dialogue).
- Ctrl: A `osb` arc, B `zne` hide, C `ibl` make block, D `mpo` erase, E `arc` archive, F `dvr` layers, G `sit` grid, I (or Tab) `vyv` open/new, K `vbl` insert block, L `car` line, N `poz` note, O `ekv` offset, P `mpe` change pen, Q `tte` move solids, **R `sms` delete the open drawing's file from disk**, S `spt` union solids, T `pos` move, U `zvi` unhide, V `kve` vertical dimension, W `rte` subtract solids, X `e32` 3D to 2D, Y `dpo` dragged move, Z `mte` change a solid. The table printed in the manual is older and differs.

## Entering points

While a command asks for a point, the prompt lists **"Snap mody: L M A @ O X F P Z S G 1 2 3 4 5 6 / K D R B # T E I C Q W mez, +/- zapíná/vypíná dynamický navigátor"**. A click without them is only as exact as a screen pixel (about half a millimetre on a whole A3 sheet).

**Rest the cursor on the item and type the letter. Do not click: the key itself gives the point.** Clicking afterwards gives a second point, and the command goes wrong.

| key | point | key | point |
|---|---|---|---|
| L | nearer line end | P | a point item |
| M | middle of a line or arc | Z | reference point of a block or symbol |
| A | nearer arc end | S | connection point of a block or symbol |
| @ | centre of an arc or circle | 1 2 3 4 | circle at 0, 90, 180, 270 degrees |
| O | nearest point on the item | C | crossing of construction lines |
| X | intersection | space | nearest grid point |
| F | intersection of two items picked in turn, extended if need be | I | the cursor position |

Typed or constructed points:

- **K**: absolute `x,y`. Type `k`, then for example `150,150` and Enter.
- **D** relative dx,dy. **R** radius and angle from the last point. **G** at a distance from a line end. **B** from the last point at an angle, onto an item. **#** perpendicular. **T** tangent. **E** between two points. **W** choose a new coordinate origin, **Q** put it at the cursor.
- At angle prompts **L, R, U, D** with the cursor on a line take its direction (left, right, up, down).
- **+ / -** turn the dynamic navigator (the "intelligent cursor" that marks ends, middles, crossings and centres) on and off.

The **Snap** menu (greyed while no command is running) sets a mode permanently (**Trvale**; "Zrušit nastavení" clears it), for one input (**Jednorázově**) or an angle mode (**Úhel**: Doleva, Doprava, Nahoru, Dolu).

### Numbers

Several values are separated by commas; a value offered in `[ ]` is accepted with Enter. Any number field takes an expression (`+ - * / ^`, brackets, `sin cos tan asin acos atan log ln exp sqr sqrt rtd dtr`, angles in degrees) and the variables Lv (last result), Lx, Ly, La, Lr. In a number prompt Shift+F1 to F4 measure a distance, angle, X or Y in the drawing. In texts, with an English keyboard, `~1` is ±, `~2` the diameter sign, `~3` the degree sign.

## Selecting items

- Click an item; picked items are highlighted. **Confirm** (right click or Enter) when you have them all.
- A single pick that hits nothing answers **"položka nenalezena"** (item not found).
- If picks often miss, enlarge the cursor's catch area with `ape` (F7).

The keys, also in the **Výběr** menu:

| key | picks only | key | picks a group |
|---|---|---|---|
| L | lines | 1-8 | selection set 1-8 |
| P | points | V / B / Y / T | by layer / colour / line style / type |
| A | arcs and circles | Q | an association |
| S | symbols | R / I | window: wholly inside / inside or crossing |
| ^ | arrows | U / O | window: outside or crossing / wholly outside |
| C | hatching | X | switch between adding and removing |
| N | text | | |
| D | dimensions | | |

Selection sets: `pmn` adds items to set 1-8, `vmn` removes them one click at a time, `smn` empties a set, `kmn` highlights it.

## Drawings and files

Drawings are `.dwb` files. The open dialog "vyber výkres k editaci" offers `*.dwb`, `*.dxf` and `*.igs`, with folder buttons for `draw\` and `…\lib\demo`.

- **New drawing:** `vyv`, click the name field "Soubor", type a new name, Enter. The dialog "Definice výkresu" says
  "… nebyl nalezen" (not found) and asks for the format (A0 to A4 or "jiný", other; A3 is 430 x 307), the scale
  (1:1, 1:2, 1:5, 1:10, 2:1, 5:1 or "jiné") and the grid ("síť zapnuta", "Nastav síť"). OK.
- **Open another** and keep this one: `dvy`. **Switch** `zvy`, **close** `kvy` (up to 32 open).
- Typing `new=old` as the name copies an existing drawing `old` to start from. `vca` attaches another drawing at a point you give (its lower left corner); it takes on this drawing's scale.
- `vkr` previews drawings, `vtx` reads text files. `sms` **deletes the open drawing's file** after asking.
- **Views:** `zfo` whole sheet, `zau` everything. `vyr` window, `zpr` previous, `zdy` dynamic zoom, `pan`, `poh` bird's-eye view, `zul` / `zvv` store and recall views 1-8, `prk` redraw, `reg` regenerate. Shift+left drag zooms, Ctrl+left drag pans.
- **Quit:** `kon`.

### DXF and IGES

`hks` opens "Hromadná konverze souborů" (batch conversion): **"z dxf"** (from DXF), **"do dxf"** (to DXF), **"z igs"**;
folder buttons, a file filter, the list "Soubory ke konverzi", **Konvertuj**. It takes every file listed.

- "z dxf": every `.dxf` in the folder becomes a `.dwb`. Small drawings with lines, circles, an arc, a polyline, a
  point, a solid, text, a dimension, a block, layers, colours and dashed lines converted to the same bytes as the later
  demo 7.0 (1999) makes, and open with `vyv`.
- "do dxf": refused with "demo nepíše soubory na disk" (where a `.dxf` of that name exists it first asks about overwriting it: Přepsat, Přepsat vše, Přeskočit, Zrušit konverzi).
- "Nastavení" on the converter chooses the DXF's origin (AutoCAD, Profi, ME10), output as drawing or block,
  another colour mapping, or a template drawing. The tables are `cfg\dxfin0.dat` (characters, Latin-2 by default),
  `dxfin1.dat` (colours and line types) and `dxfin.con` (font, units).
- Opening a `.dxf` or `.igs` with `vyv` converts it on the way. The converter also runs alone:
  `dxfin [-o out] [-p template] [-b] [-im|-mm|-ii|-mi] file`, and `igesin [-o out] file`.

## First drawing: a flange, step by step

Diameter 100, bore 30, four 10 mm holes on a 70 pitch circle.

1. `vyv`, click "Soubor", type `priruba`, Enter, OK.
2. `ram` (frame), `zfo`.
3. `ksr`; type `k`, `150,150`, Enter; radius `50`, Enter; Esc.
4. The same with radius `15` (bore), and at `185,150` radius `5` (one hole).
5. `rot`; `k`, `150,150`, Enter; angle `90`, Enter; copies `3`, Enter. Click the small circle **where no other line
   passes** (at 45 degrees, not on its top or right), right click, Esc.
6. `ksr` at `150,150` radius `35` (pitch circle). `mst`, button **3** (dash-dot), click the pitch circle, right click, Esc.
7. `osy`, "Kružnic", click the outer circle, right click, Esc.
8. `kdi`, click the outer circle, click a place for the figure, Enter: ⌀100. Likewise the bore: ⌀30. Esc.
9. Hole spacing: `kho`; rest the cursor on the upper right part of the left hole and type `@`; the same on the right
   hole and type `@`; click below the flange, Enter, Esc: **70**.
10. `tex`, click right of the flange, type `4 OTVORY 10` ("4 holes 10"), Enter, Enter, Esc.
11. Knihovny > **Razítka**, click the first form (top left). Rest the cursor on the inner frame line just by its lower
    right corner, type `L`, then Enter, Esc.
12. `zin`; click the folder button `…\lib\cfg\`, then `stand.ims`; answer **Ano** to "vykreslit informace do razítka
    - tabulky ?"; click NÁZEV, type `PRIRUBA`, Enter, OK. Rest the cursor at the same corner, type `L`, Enter.
13. `ulo` answers "demo nepíše soubory na disk". The title-block texts are in `draw\priruba.inf`: after a restart, a new
    drawing called `priruba` offers PRIRUBA under NÁZEV in `zin`.

## First model: a drilled plate in 3D

1. `3d` (or **3D** at the right end of the menu bar).
2. `3hr` (box): fields **c, a, b**; type `60`, Tab, `20`, Tab, `80`, Enter, Enter. Type `k`, `0,0,0`, Enter, right
   click. `piz`, `zau`.
3. `3di` (hole): at "vyber těleso, do kterého se vrtá díra" click an edge of the plate (the middle of a long edge).
   Dialog: d `30`, l `20`, l1 `5`, Enter, Enter. Type `k`, `-10,0,30`, Enter, right click, Esc.
4. `obj`, click an edge, right click: volume and centre of gravity. At the default precision it reads **83968.5 mm³**
   (z 29.9961); the exact figure for this plate is about 81900. F4 at the prompt chooses a finer precision.
5. `plb`, `zau`: the drilled face.
6. `e32`; "vyber položky k exportu do 2D": type `a`, right click; "ukaž referenční bod vkládání (Enter pro vložení do
   0,0)": click; "připojený export ze 3D": **Zachovat** (keep). In the menu that follows choose **Konec, 2D**: you are on
   the 2D screen with the view as ordinary lines. ("Pokračovat" exports another; Enter picks it.)

## Drawing in 2D

### Lines and shapes

| command | what you get | steps |
|---|---|---|
| `car` Volný vstup | polyline, up to 128 segments per item | click points, confirm. F4: close, at right angles, freehand, one item or separate segments; F3 back to free input |
| `obd` Obdélník | rectangle | two opposite corners |
| `mno` Mnohoúhelník | regular polygon | number of corners, centre, inscribed or circumscribed radius, standing on a corner or an edge |
| `nca` Násobná čára | multiline | like `car`, with up to 2 parallels each side of the centre line, optional rounded bends |
| `tan` Tangenty | tangents of two circles | click each circle near where the tangent should touch |
| `osy` Osy | centre lines | "Lineární": two points, the line runs past both. "Kružnic": click a circle, right click, get crossed axes |
| `sip` Šipky | arrow | points, confirm; F3: arrow length, which ends, shape |
| `eli` Elipsy | ellipse or arc of one | centre, point on the major half-axis, its length, minor length, start and end angle (equal = full); or deform a circle by a viewing angle |
| `spl` Spline | spline | through the points or smoothing; points, then number of segments; F4 closes a through-spline |
| `gra` Graf | polyline from a text file | X Y pairs separated by spaces or new lines; end the last line with a space or Enter |
| `hri` Hřídele | side view of a stepped shaft | dialog: lengths from the first or the last point, chamfer or rounding. Click the start, then each step (x = length, y = radius); F4 conical parts; Enter |

`esp` edits a spline: pick it, confirm the segment count, drag points, Enter.

### Points

`bup` points dividing a segment by count: two ends, then the number; 4 over 60 mm gives points every 20 mm, ends included. `bod` one point (a small square mark), `buv` points by spacing between two ends, `bkr` points on a circle or arc: centre, point on it, two limit angles, number.

### Circles and arcs

| command | input |
|---|---|
| `ksr` circle, centre and radius | centre, then the radius typed (F4 measure it) |
| `ksb` centre and a point on it | two points |
| `k3b` through 3 points | three points |
| `k2b` radius and 2 points | radius, two points, side of the centre |
| `2ek` tangent to 2 items | pick two lines or circles, give the radius |
| `tg3` tangent to 3 items | pick three items |
| `osr` arc: centre, radius, angles | centre, radius, start angle, end angle |
| `osb` arc: centre and point | centre, point on the arc (or radius), start direction, end direction (or angle) |
| `o3b` arc through 3 points | three points |
| `o2b` arc: radius and 2 points | radius, two points, side of the centre; drawn counter-clockwise, so order matters |
| `obt` arc to a tangent | radius, end point, the line or circle to touch, side of the centre |
| `2er` arc tangent to 2 items | pick two, give the radius |

Angles run counter-clockwise from the X axis (0 to the right).

### Construction lines

Guide lines across the screen; they are not part of the drawing and are not printed. `vkv` (horizontal) and `skv` (vertical): click a place, Enter. `vkp` / `skp` by increment, `vka` / `ska` by distance from a fixed origin, `vkt` / `skt` tangent to a circle; up and right are positive. Two slanted families: `1kn` / `2kn` set the angle, `1kv 1kp 1ka 1kt` and `2kv 2kp 2ka 2kt` draw. Erase one: `m1v m1s m11 m12`; a family: `mvv mvs mv1 mv2`; all: `mvk`, which asks "jsi si jist ? [n]" (Ano / Ne). Snap to their crossings with C.

## Editing in 2D

**The order differs from most CAD programs: you give the points and numbers first and pick the items last.** Picking ends with a confirm. A copy count of **0 moves** the original.

| command | steps |
|---|---|
| `mpo` Mazání (erase) | pick, confirm. F4 erases the whole drawing |
| `und` / `red` | undo / redo (also on the menu bar) |
| `pos` Posun (move, copy) | from, to, number of copies, pick, confirm |
| `rot` Rotace | centre, angle (positive = counter-clockwise), copies, pick |
| `zve` Zvětšení (scale) | centre, factor (or two lengths), copies, pick |
| `zrc` Zrcadlení (mirror) | pick the axis line (F4 two points), copies (0 or 1), factor (-1 = plain mirror), pick |
| `plo` Do plochy (array) | origin, step along the first row, step along the second, two counts, pick |
| `ekv` Ekvidistanty (offset) | dialog: by distance or through a point; then the line or arc and the side |
| `pro` Protáhnout (stretch) | window, reference point, new position, Enter; dimensions caught follow |
| `dro` `dpo` `dzv` `dpr` | rotate, move, scale, move and rotate by dragging |
| `dpt` | stretch by dragging: direction, a dividing line, the items, reference point (typed command) |
| `ore` Odřezání hranicí (trim) | pick the boundary (F4 two points), **show the side to cut off**, pick items, confirm |
| `nat` Natáhnout (extend) | pick the boundary, then each item |
| `dbo` split at a point | pick line or circle, give the point |
| `dhr` split by a boundary | pick the boundary, then the items |
| `vsg` Vytržení segmentu (break) | two break points, then the line or arc |
| `roh` Tvorba rohu (corner) | pick two lines or arcs; the sides you clicked are kept, trimmed or extended to meet |
| `shr` Srážení hran (chamfer) | pick two lines (F4 while picking: keep or trim), two distances, or distance and angle |
| `zhr` Zaoblení hran (fillet) | pick two lines or arcs, radius |
| `pre` | turn a line into a broken (partial section) line: pick it, give the points of the zigzags, Enter |
| `ckr` full circle from an arc | pick arcs, confirm |
| `roz` Rozpad (explode) | polylines into segments, dimensions into text, arrows and lines, hatching into lines, blocks into parts |
| `rbf` | text into lines |

### Layers, colours, line styles

- `nvs` (F8), "Vrstvy": the layers supplied are **0** (white), **obrys** (outlines, yellow), **osa** (axes), **kota** (dimensions), **srafy** (hatching), white, and **pomoc** (auxiliary, red). Buttons: Nová (new), Změnit (change), Zruš vrstvu (delete), "Nastav jen barvu" and "Nastav jen styl" (set only colour or only style).
- Up to 250 layers; layer 0, the current layer and layers in use cannot be deleted. Drawing commands switch layer by themselves (outlines, axes, dimensions, hatching); `avr` turns this off and on.
- `mst` change line style: pick the style, then the items. 1 solid, 2 dotted, 3 dash-dot, 4 short dashes, 5 long dashes, 6 phantom, 7 dash-dot (second form).
- `mpe` change colour (pen) the same way: 1 white, 2 red, 3 green, 4 blue, 5 cyan, 6 magenta, 7 yellow, 8 dark red, 9 dark blue. F4 in `mpe` and `mst` copies the colour or style of a picked item.
- `mvr` moves items to another layer: pick an item whose layer is wanted (or F4 for the list), then the items to move.
- `zne` hides picked items; `zvi` shows them again, by items or by layer, in the whole drawing or a window.

## Text

| command | what | steps |
|---|---|---|
| `tex` Řádky textu | horizontal lines of text | click the start, type, Enter ends a line, an empty line ends. F4 size and font, F3 continue under an existing text |
| `poz` Poznámka | note of up to 10 lines, any angle | type the lines, Enter twice; place it, Enter. F4 attributes, font, reference point; F3 angle, width |
| `etx` | rewrite a text | pick, edit, Enter |
| `atx` | change attributes of texts and dimensions | height, angle, slant, line spacing, font, reference point; then pick |
| `ztx` | justify | give the X position, choose left, centre or right, pick lines, Enter |
| `ptx` | shift lines up or down | pick horizontal texts, give a number of lines (positive = down) |
| `stx` | change width | pick the text, measure the old and the new width |
| `vlt` | insert a text file | file name, start point, up or down; Enter per line, X stops |

 `tpr` sets the defaults for new text. National letters are typed on the matching Windows keyboard layout.

## Dimensions

**A dimension is kept only after you confirm it: click its place, then Enter.** The figure is the measured length with a decimal comma, so snap the points to get round numbers.

| command | dimension | steps |
|---|---|---|
| `kho` / `kve` | horizontal / vertical | two points, place |
| `ksi` | aligned | same |
| `kdi` | diameter (⌀) | pick a circle, place |
| `kra` | radius (R) | pick a circle or arc, place; F3 can add the centre mark |
| `kuh` | angle | two lines, place; F3 can put the figure on a leader flag |
| `khz` `khr` `hrz` | horizontal from a baseline / chain / from a baseline in one row | two points, place, then further points |
| `kvz` `kvr` `vrz`, `skz` `skr` `srz` | the same, vertical and oblique | |
| `khd` `kvd` `ksd` | with ⌀ before the figure | like `kho`, `kve`, `ksi` |
| `hza` `vza` `sza`, `dza` | thread (M before the figure); thread diameter of a circle | likewise |

 While placing, **F4** changes the text, then its attributes and tolerances (upper and lower); **F3** changes the form: level with another dimension, stepped from it (also for all the following ones), dots instead of arrows, style of another standard, centred text.

- `kpr` (Nastavení > Kóty) sets the form: distance from the dimension line (1), spacing between dimensions (7), overshoot, gap, tolerance size, measuring scale, decimals, angles in degrees and minutes or in decimals.
- `ekt` rewrite a dimension's text (F3 tolerances), `pkt` move only the text, `eko` change the shape of a horizontal, vertical, radius or diameter dimension.
- `kdr` surface roughness: the Ra value (F4 the unmachined sign), the line, arc or extension line that takes it, then the direction it faces. Welds and form tolerances are libraries (Knihovny > Svary, Tolerance).

## Hatching

| command | how |
|---|---|
| `asr` (automatic) | angle and spacing (for example `45,3`), Enter; click a segment of the boundary; click **the side to be hatched**; Enter (no more boundaries), Enter |
| `sra` | angle and spacing (F4 crossed); pick every boundary segment (F3 draw missing ones), Enter. Boundaries inside one another alternate, leaving islands |
| `srv` / `asv` | the same two ways with a pattern chosen from a menu |
| `vsv` | define a pattern (kept in `hatch.con`) |

 A boundary must be closed. In `asr`, F4 hides items temporarily so that hatching runs over them; if the boundary is not found the program offers a wider search or shows where it stopped.

## Parametric associations and developments

`tpa`, `kpa`, `epa` make, draw and edit parametric associations; `tpa` asks "vyber položky do asociace". `rkk`, `rkr`, `rrh`, `rro`, `rrr` develop a cone, a cone meeting a pipe, a prism, a pipe and two meeting pipes; `rkk` opens a form for a truncated cone (angles ALFA, BETA, GAMA, TAU, heights V1, V2, divisions N1, N2, a results file).

## Measuring and information

- `pol`: pick an item: type, colour, layer, style and its geometry (for a circle centre, radius, angles, circumference). The best way to check what you have drawn.
- `vzd`: two points; the prompt area shows "vzdálenost = …, úhel = …" (distance, angle) (also dx, dy).
- `uhe` angle (of one line, of 2 points, between 2 lines, or of 3 points), `sou` coordinates of a point (F4 absolute), `zpo` highlight an item and show its extent, `vrs` highlight a layer, Shift+F3 (Nastavení > Vypsat status) drawing name, libraries, grid, format, scale and folders, `chp` area properties.

## Blocks and symbols

A **block** is a group that acts as one item but can still be snapped to part by part; it carries a name and attributes. A **symbol** acts as one item only.

- `ibl` make a block: reference point; up to 32 connection points, Enter; pick the items; name; attributes.
- `vbl` insert a block file (`.bkb`): choose it, click the place, Enter; F4 rotates or scales (also to the drawing's scale), F3 changes the reference point. `ubl` (save a block) is refused.
- `eda` add, change or remove attributes; `eab` name and supplement; `erb` move the reference point; `ebl` open a block, edit its parts, call `ebl` again to close it. `ili` joins connected lines and arcs into a "linie" (path). `tas` puts attributes on items that are not a block, `eas` edits, `zas` removes.
- Symbols: `akn` open a symbol library, `vls` insert, `vsy` make one (reference point, connection points, items, number), `isy` make one that stays in this drawing. A library is saved together with the drawing, which the demo refuses.
- `ram` draws the double frame of the sheet format.

## Standard parts

The 2D menu **Knihovny**: Šrouby (screws), Podložky (washers), Matice (nuts), Kolíky a pera (pins and keys), Ložiska (bearings), Drážkování, závity (splines, threads), Válcované profily (rolled sections), Kroužky a ostatní (rings and others), Příruby (flanges), Hydraulika, Tolerance, Elektro, Pneu, Svary (welds), Razítka (title blocks). Razítka opens a picture window "vyber prvek". For parts: pick the standard, choose size and length, then place it (F4 rotate or scale, F3 other reference point) and Enter. The parts follow Czech ČSN standards.

## Title blocks and parts lists

1. Knihovny > **Razítka**, click a form, give the point for its **lower right corner**, Enter.
2. `zin` (fill in): "vyber informační masku": click the `…\lib\cfg\` folder button and then `stand.ims` (also there: `pm1`, `pmk`, `razitko`, `tab`). Answer Ano to "vykreslit informace do razítka - tabulky ?". Choose a field: NÁZEV (name), ČÍSLO VÝKRESU (drawing number), MĚŘÍTKO (scale), POČET KUSŮ (quantity), NÁZEV - ROZMĚR, POLOTOVAR (blank), MAT. KONEČNÝ, MAT. VÝCHOZÍ (final and raw material), TŘÍDA ODPADU (scrap class), Č. VÁHA (net mass) and more. Type the text, Enter. Repeat, then OK.
3. "zadej referenční bod razítka": give the same corner again, Enter. The texts appear.

 The rest of the system:

- The data live in `name.inf` beside the drawing. `gzi` fills the fields by pointing into the boxes, `vyi` erases data, `vin` lists a drawing's data.
- `exa` collects the attributes of all blocks and associations, counting equal ones, into a text or archive file. An attribute containing `*N` marks a bought part with no drawing; `*NB` keeps an item (frames, title blocks) out of the list.
- `arc` edits an archive (`.arc`, a product structure): remove, move, add, indent, sort, filter, and Export/Import to parts lists, title blocks and other databases. `pda` adds the current drawing. `vlt` puts a finished list into the drawing.
- Masks: `pri` title blocks (`*.ims`), `ama` archive and attributes (`stand.ams`), `tkm` transfer between the two (`stand.xms`), `ema` export to ASCII (`stand.ems`).
- The Menu > Makra entries: `!kus`, `!kus5` … `!kus22` (parts-list rows), `!exa`, `!exa1` (parts list), `!razkus` (title block with parts list), `!zin` (corner title block), `!ram` (frame), `!arc`, `!vykr` (a sample drawing). `tma` records a macro.

## Calculations

Menu > Výpočty, or type the command. The dialogs are in Czech without accents.

| command | calculation | command | calculation |
|---|---|---|---|
| `vss` | bolted joint | `vds` | splines |
| `tla` / `taz` | compression / tension spring | `vkh` | torsion |
| `vps` | parallel key joint | `vrp` | belt drive |
| `vkk` | pins | `vcs` | spur gears |
| `vlo` | bearings | `vks` | bevel gears |
| `voh` | beam bending | `cal` (Shift+F9) | calculator |

The bolt dialog (`vss`) takes the thread (from a standard), load, allowed stress, stiffness of bolt and flange and preload; "Kontrola" checks. The other dialogs are (their menu names).

## 3D solids

`3d` goes to model space, `2d` back. The model and the 2D sheet are separate; `e32` carries a view across. The menus keep their names and change their contents. The demo cannot save a model.

### Basic bodies

| command | body | dialog fields |
|---|---|---|
| `3hr` Hranol | box | c, a, b |
| `3va` Válec | cylinder, along X | d, l; ticks "sražení" (chamfer, x1 to x4) and "zaoblení" (fillet, r1, r2) at start and end |
| `3ku` Kužel | truncated cone | h, d1, d2 |
| `3kj` Komolý jehlan | truncated pyramid | h, a, b, c, d, e, f (height, base a x b, top c x d and its offset; the dialog draws them) |
| `3tr` Trubka | tube | l, d1, d2 |
| `3kt` Kuželová trubka | conical tube | l, d1, d2, d3 |
| `3ko` Koleno trubka | pipe elbow | a (angle), d1, d2, d (bend) |
| `prch` | transition from a rectangle to a circle | the two outlines, drawn in 2D first |

"Koleno plné" (`3kp`, solid elbow) is in the menu but has no entry in `lib\commands.cz`. "odměřit" measures a value, "převzít" takes it from a body, "převzít vše" all values, "barva tělesa" sets the colour. A box typed 60, 20, 80 is 20 x 80 x 60 along x, y, z, with its origin in the middle of an end face.

### Placing a body

The prompt "umístění tělesa (těles)" appears, with a small icon menu. Right click accepts the position.

 A new body is offered where the last one was put (`n3l` sets this). `x`, `y`, `z` move along the body's own axes (type the distance), `u`, `v`, `w` turn about them (type the angle), capitals use another body's axes; `r` defines an axis of rotation by two points, `t` moves along it. `+` then Enter leaves a **copy**, `*` makes identical copies that change together, `=` steps back. Snap points on edges: E end, M middle, @ circle centre, C centre of a curve, O nearest; also B between two points, G at a distance, K coordinates, D dx dy dz, P a body's reference point.

### Bodies from a 2D outline

Draw closed outlines in 2D, then give the command; the program goes to the 2D screen to collect them and comes back to place the body. With the cursor on an outline, **f** finds the closed profile (then show the side outside it), **e** follows it piece by piece. Outlines must not cross.

- **`ep3`** extrusion: the profile (inner outlines become holes), Enter, reference point, height.
- **`rp3`** revolution: the profile, then two points of the axis. An open profile is closed along the axis joining its ends. `rpr` through a given angle.
- `jeh` pyramid between a base and a top profile; `rop` a transition turned about an axis; `srb` screw surface (helix radius, pitch, turn in degrees; negative = left hand).

### Holes, fillets, chamfers, milling

- `3di` Díra: dialog d, l, l1 (how far the tool sticks out), a, l2, d2 with ticks "sražení hrany" (edge chamfer), "zahloubení" (counterbore) and "kuželové dno" (pointed bottom). Then click the body, then place the tool: in the plate above it drills along +X.
- `zh3` / `sh3` fillet or chamfer edges (straight and circular ones); `3fr` milling with a cylindrical cutter, `3ds` end-mill slot; place them like a hole.

### Combining and changing

- `spt` union. `rte` difference: the **first** body picked is taken out of the second and disappears. `rtz` keeps the tool. `sro`, `sroz`, `sso` keep only the part you point at. `rbs` breaks a body back into its parts. Bodies must overlap or touch over a face.
- `mte` change the size of a body or hole, `tte` move, turn, copy (the placing keys above), `nb3` colour, `mp3` erase, `und` / `red`.
- `zn3` / `zv3` hide and show, `3sk` named groups, `ziv` take a body out of identical copies; `zvs`, `zss`, `zzs` visibility, shading and snapping by group.
- **Selecting bodies:** click highlighted edges. A everything, T a whole body tree, S one feature (rib, hole, fillet), B part of a tree, N a feature with its holes, W a group, X add or remove.

### Views

- `piz` isometric, `plb` left side, `zau` everything (give it after changing the view).
- `pna` front, `ppb` right side, `ppu` top, `pze` bottom, `pzp` back, `rpn` square on to a face, `x90 x180 x270 y90 y180 y270` turns, `zpr` / `zrd` previous and next view, `p3dz` shaded or wire, `n3z` display settings, `uv1`-`uv8` / `vv1`-`vv8` store and recall views. Ctrl+Shift+left drag rotates, Shift zooms, Ctrl pans.

### Measuring bodies

- `obj` volume and centre of gravity: pick, right click; "měrná hmotnost" (density) then gives the mass. F4 precision.
- `pvt` surface area, `mso` moment of inertia about an axis through two points, `klz` interference of two bodies or groups (`klzo` repeat), `so3` coordinates, `vz3` distance.

### Sections, views on the sheet, assemblies

- **`rez`** (Výstup do 2D a řezy 3D > Řez 3D): add a section and name it, choose the cutting tool (a simple box or extrusion, not a combined body or one in a group), add the bodies to cut, switch it on by clicking its name.
- **`e32`** draws the view as it is on the screen, hidden edges left out; `e32n` draws all edges. A section that is switched on is exported cut.
- **Assemblies:** `ase` takes a body from a file of its own, `asd` offers one for that, `asi` / `asz` / `zai` cancel, `asp` redefines, `asa` opens the next part, `rga` reloads, `ask` sets when parts are saved. All of this needs saved files.
- Knihovny in 3D: Šrouby, Podložky, Matice, Kolíky a pera, Ložiska, Válcované profily, Kroužky a ostatní, Příruby; `alt` switches a part between simple and detailed forms.

## Settings (menu Nastavení)

| command | menu entry | |
|---|---|---|
| `nvs` | Vrstvy | layers |
| `ste` / `nst` | Step / Step vypne | cursor moves in steps of dx, dy; off |
| `ort` / `nor` | Ortho / Ortho vypne | horizontal and vertical input; repeated `ort` alternates H and V |
| `sit` | Síť | grid spacing for the space-bar snap and for display |
| `kpr` `tpr` `spr` | Kóty, Text, Šipky | defaults for dimensions, text, arrows |
| `for` `zje` | Formát výkresu, Změna jednotek | sheet format; millimetres or inches |
| `imp` | Uložit nastavení | make this drawing's settings the default for new ones (`defdr.con`) |
| `info` | Vypsat status | status |

**Nastavení systému** (system settings) holds: `ces` folders, `zal` automatic backup into `backup\`, `scr` display and how circles are drawn, `ngl` OpenGL, `n2v` selection window, `ape` cursor, `zvu` sound, `nwi` windows, `nfo` font size, `n3l` / `n2e` 3D panels, `nmy` mouse, `ntv` mouse buttons, `nkl` keyboard, `vom` when ortho applies, `zst` upper and lower case, `upg` upgrade menus, `edt` edit the parts tables, Barvy `nba` colours.

Files in `C:\VariCAD\cfg`: menus `menu.cz`, `menu3.cz`, icons `imenu.cz`, keys `fkeys.cz`, `ctrlk.cz`, `system.con`.

## Printing

Soubor > Tisk: `wps` prints on the default Windows printer, `wpr` lets you choose one, `plt` plotter, `prn` and `las` other printers; `ntw`, `ppr`, `nti`, `nlt` set them up (line widths by colour).

## Help

The Help menu has "Činnost" (F1, help on the current step), "Manuál", "Manuál 3D" and "O VariCADu". The manual texts are in `lib\`: `man.cz`, `man3.cz` (Kamenický code) and `man.1250`, `man3.1250` (Windows-1250, readable today in any editor).

## Traps

1. **Drawings cannot be saved.** Answer Ne when quitting.
2. A snap key **is** the point: do not click after it.
3. After a visit to 3D the 2D screen may stay black although the drawing is there, even after `reg` (seen under Wine). Work in 2D first, or restart before going on.
4. A click where lines cross may pick the wrong one: in `rot` pick the hole away from other lines.
5. The volume from `obj` at default precision is noticeably off.
6. Ctrl+R is not radius dimension: it deletes the drawing's file.
7. A dialog of the installer may be behind its blue background.

## All commands by menu

Taken from this version's own menu files (`cfg\menu.cz`, `menu3.cz`). The Czech is the program's; the English is a translation. Every menu below was opened and looked at in this version; the commands themselves were tried only where the chapters above say so. `lib\commands.cz` lists 391 command names; some are typed only. Commands are typed without the leading underscore.

## 2D menus

**top level**

| command | Czech | English |
|---|---|---|
| `f3opt` | F3 | first option of the prompt |
| `f4opt` | F4 | second option of the prompt |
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
| `zfo` | ZOOM formát | zoom to sheet format |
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
| `plt` | Výstup plotr | plotter |
| `prn` | Výstup tiskárna | printer |
| `las` | Výstup laser. tisk | laser printer |

**Soubor — File > Tisk — Print > Nastavení výstupu na periferie**

| command | Czech | English |
|---|---|---|
| `ntw` | Výstup na tiskárny Windows | print settings |
| `ppr` | Výstup na plotter | plotter settings |
| `nti` | Výstup na tiskárnu | printer settings |
| `nlt` | Výstup na las. tiskárnu | laser printer settings |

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
| `ili` | Integrace linie | join lines and arcs into a path |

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

**Soubor — File > Archiv — Archive > Nastavení masek — mask settings**

| command | Czech | English |
|---|---|---|
| `ama` | Pro archiv a atributy | for archive and attributes |
| `pri` | Pro razítka | for title blocks |
| `tkm` | Pro přenos archiv - razítka | archive-to-title-block transfer |
| `ema` | Pro přenos archivu do ASCII | archive to ASCII |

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
| `mvr` | Vrstvy | move to a layer |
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
| `voh` | Ohyb nosníku | beam bending calculation |
| `chp` | Výpočet plochy | 2D area properties |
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
| `zas` | Zrušit asociaci | remove an association |
| `tas` | Tvorba běžné asociace | make an association |
| `eas` | Editace běžné asociace | edit an association |

**Menu — Menu (all drawing and editing commands) > Kontrola — Check/query**

| command | Czech | English |
|---|---|---|
| `sou` | Souřadnice | coordinates of a point |
| `vzd` | Vzdálenost | query distance |
| `uhe` | Úhel | Angle |
| `pol` | Údaje o položce | item information |
| `vrs` | Kontrola vrstev | check layer usage |
| `rep` | Reparace bloků | repair blocks |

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
| `poh` | Pohled sokolí oko | bird's-eye view |
| `zdy` | ZOOM   Shift+výb.tl.myši | dynamic zoom |
| `pan` | PAN     Ctrl+výb.tl.myši | pan |
| `zau` | Vše | zoom all |
| `zfo` | Formát výkresu | zoom to sheet format |
| `zul` | Uložit pohled | save view |
| `zvv` | Vyvolat pohled | recall view |

**Knihovny — Libraries (standard parts)**

| command | Czech | English |
|---|---|---|
| `@sby97` | Šrouby | screws |
| `@podlo97` | Podložky | washers |
| `@mp97` | Matice | nuts |
| `@kol97` | Kolíky a pera | pins and keys |
| `@loz97` | Ložiska | ZKL bearings |
| `@dra97` | Drážkování, závity | splines, threads |
| `@42-97` | Válcované profily | rolled sections |
| `@kro97` | Kroužky a ostatní | rings and others |
| `@pby` | Příruby | flanges |
| `@hy0` | Hydraulika | hydraulics |
| `@tol` | Tolerance | tolerances |
| `@wq` | Elektro | electrical |
| `@pneu` | Pneu | pneumatics |
| `@sva` | Svary | welds |
| `@rr` | Razítka | title blocks |

**Nastavení — Settings**

| command | Czech | English |
|---|---|---|
| `nvs` | Vrstvy | Layers |
| `ste` | Step                F9 | step mode |
| `nst` | Step vypne       F9,F4 | step mode off |
| `ort` | Ortho              F11 | ortho |
| `nor` | Ortho vypne  Shift+F11 | ortho off |
| `sit` | Síť | grid |
| `kpr` | Kóty | dimension parameters |
| `tpr` | Text | Text |
| `spr` | Šipky | Arrows |
| `for` | Formát výkresu | change drawing format |
| `zje` | Změna jednotek | change units |
| `imp` | Uložit nastavení | save settings |
| `info` | Vypsat status | show information |

**Nastavení — Settings > Nastavení systému — system settings**

| command | Czech | English |
|---|---|---|
| `ces` | Cesty souborů | file paths |
| `zal` | Zálohování výkresů | drawing backup |
| `scr` | Display, kružnice | display, circles |
| `ngl` | OpenGL | OpenGL |
| `n2v` | Typ výřezu výběru položek | selection window type |
| `ape` | Kursor, výpis souřadnic | cursor, coordinate read-out |
| `zvu` | Zvuk | sound |
| `nwi` | Vlastnosti oken | window properties |
| `nfo` | Velikosti fontu | font sizes |
| `n3l` | Umístění těles 3D | 3D body placement |
| `n2e` | Poloha panelu editace 3D | 3D edit panel position |
| `nmy` | Pohyb myši | mouse movement |
| `ntv` | Mapování tlačítek myši | mouse button mapping |
| `nkl` | Mapování klávesnice | keyboard mapping |
| `vom` | Autom. vyp. ortho | switch ortho off |
| `zst` | Malá a velká písmena | upper/lower case |
| `upg` | Uprade menu nové verze | upgrade menus from new version |
| `edt` | Editace knihoven | edit libraries |

**Nastavení — Settings > Nastavení systému — system settings > Barvy**

| command | Czech | English |
|---|---|---|
| `nba` | Barvy | colours |
| `!b1` | Barva ocel | colour preset |
| `!b2` | Barva default | colour preset |
| `!b3` | Barva šedá | colour preset |
| `!b4` | Barva modrá | colour preset |

**Help — Help**

| command | Czech | English |
|---|---|---|
| `hci` | Činnost             F1 | help on current activity |
| `hco` | Komunikace    Shift+F2 | help on communication |
| `man` | Manuál | manual |
| `man3` | Manuál 3D | 3D manual |
| `manb` | Manuál zpět   Shift+F1 | manual, go back |
| `nov` | Nové | new features |
| `infs` | O VariCADu | system information |

**Snap** and **Výběr** (the same in 2D and 3D) hold no commands, only the point modes and selection keys described above.

## 3D menus

**top level**

| command | Czech | English |
|---|---|---|
| `und` | Undo | undo |
| `red` | Redo | redo |
| `2d` | 2D | back to the sheet |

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
| `srb` | Šroubová plocha | screw surface |
| `rop` | Rotační přechod profilů | rotational transition |

**Menu — Menu (all drawing and editing commands) > Základní objemy — basic solids**

| command | Czech | English |
|---|---|---|
| `3hr` | Hranol | 3D box |
| `3va` | Válec | 3D cylinder |
| `3kj` | Komolý jehlan | 3D truncated pyramid |
| `3ku` | Kužel | 3D cone |
| `prch` | Přechodka obdelník - kružnice | rectangle-to-circle transition |
| `3tr` | Trubka | 3D tube |
| `3kt` | Kuželová trubka | 3D conical tube |
| `3ko` | Koleno trubka | 3D pipe elbow |
| `3kp` | Koleno plné | solid elbow |

**Menu — Menu (all drawing and editing commands) > Sestavy — assemblies**

| command | Czech | English |
|---|---|---|
| `ase` | Definice importu | assembly import definition |
| `asi` | Zrušit jeden import | cancel insertion |
| `asd` | Definice exportu | assembly export definition |
| `asz` | Zrušit jeden export | cancel assembly export |
| `zai` | Zrušit všechny exporty | cancel all |
| `asp` | Přeměnit export | redefine export element |
| `asa` | Další výkres ze sestavy | open the next part of the assembly |
| `rga` | Regenerace vazeb sestavy | regenerate all constraints |
| `ask` | Nastavení komunikace v sestavě | assembly communication |

**Menu — Menu (all drawing and editing commands) > Odebírání objemu — removing volume**

| command | Czech | English |
|---|---|---|
| `3di` | Díra | 3D flat-bottomed hole |
| `3fr` | Frézování | 3D milling |
| `3ds` | Drážka | 3D end-mill slot |
| `zh3` | Zaoblení hran | 3D edge fillet |
| `sh3` | Sražení hran | 3D edge chamfer |

**Menu — Menu (all drawing and editing commands) > Editace — Editing**

| command | Czech | English |
|---|---|---|
| `3sk` | 3D skupiny těles | 3D groups |
| `mp3` | Mazání | Erase |
| `tte` | Transformace a kopírování | transform solids |
| `ziv` | Zrušení identických vazeb | remove identical constraints |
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
| `sro` | Směrový rozdíl | subtract solids |
| `sroz` | Směrový rozdíl se zachováním | subtract keeping |
| `sso` | Směrový součet | union solids |

**Menu — Menu (all drawing and editing commands) > Kontrola — Check/query**

| command | Czech | English |
|---|---|---|
| `vz3` | Vzdálenost | 3D distance |
| `so3` | Souřadnice | coordinates of a point |
| `klz` | Kolize těles | solid interference |
| `klzo` | Opakovaná kolize        F11 | repeated interference check |
| `rep3` | Počet 3D položek a 2D vazeb | count of 3D items and 2D links |
| `test` | Test HW | hardware/OS speed test |

**Menu — Menu (all drawing and editing commands) > Výpočty těles — solid calculations**

| command | Czech | English |
|---|---|---|
| `obj` | Objem, hmotnost a těžiště těles | solid volume |
| `pvt` | Povrch těles | solid surface area |
| `mso` | Moment setrvačnosti | moment of inertia about an axis |

**Menu — Menu (all drawing and editing commands) > Výstup do 2D a řezy 3D — output to 2D and 3D sections**

| command | Czech | English |
|---|---|---|
| `e32` | Export ze 3D do 2D se zakrytím hran | export 3D to 2D |
| `e32n` | Export ze 3D do 2D bez zakrytí hran | 3D to 2D without hidden-line removal |
| `rez` | Řez 3D | sections (cut views) |

**Pohled — View**

| command | Czech | English |
|---|---|---|
| `crp` | Rotace  Ctrl+Shift+výb.tl.myši | partial view rotation |
| `zdy` | ZOOM         Shift+výb.tl.myši | dynamic zoom |
| `pan` | PAN           Ctrl+výb.tl.myši | pan |
| `zpr` | Undo pohled | previous zoom |
| `zrd` | Redo pohled | zoom redo (3D) |
| `vyr` | Výřez | zoom window |
| `zau` | Vše | zoom all |
| `p3dz` | Pohled Stín / Drát | toggle 3D display |

**Pohled — View > Základní pohledy — basic views**

| command | Czech | English |
|---|---|---|
| `pna` | Nárys | front view |
| `plb` | Levý bokorys | left side view |
| `ppb` | Pravý bokorys | right side view |
| `ppu` | Půdorys | top view |
| `pzp` | Pohled zpět | back view |
| `pze` | Pohled zespodu | bottom view |
| `piz` | Pohled izo | isometric view |
| `rpn` | Natočení pohledu dle plochy | align view to a face |

**Pohled — View > Rotace kolem os — rotate about axes**

| command | Czech | English |
|---|---|---|
| `x90` | Kolem x o 90 | rotate 90 about X |
| `x180` | Kolem x o 180 | rotate 180 about X |
| `x270` | Kolem x o -90 | rotate 270 about X |
| `y90` | Kolem y o 90 | rotate 90 about Y |
| `y180` | Kolem y o 180 | rotate 180 about Y |
| `y270` | Kolem y o -90 | rotate 270 about Y |

**Knihovny — Libraries (standard parts)**

| command | Czech | English |
|---|---|---|
| `@sby97` | Šrouby | screws |
| `@podlo97` | Podložky | washers |
| `@mp97` | Matice | nuts |
| `@kol97` | Kolíky a pera | pins and keys |
| `@loz97` | Ložiska | ZKL bearings |
| `@42-97` | Válcované profily | rolled sections |
| `@kro97` | Kroužky a ostatní | rings and others |
| `@pby` | Příruby | flanges |

**Nastavení — Settings**

| command | Czech | English |
|---|---|---|
| `n3d` | Tvorba 3D | set 3D solid creation |
| `n3z` | Zobrazení 3D | 3D display settings |
| `zzs` | Zachytitelnost skupin | group snappability |
| `zvs` | Viditelnost skupin | group visibility |
| `zss` | Stínování skupin | group shading |
| `zs3` | Stín / drát 3D tělesa | 3D shading |
| `alt` | Alternativní zobrazení | alternative display |
| `srp` | Střed rotace pohledu auto | view rotation centre |
| `srpi` | Střed rotace pohledu určit | interactive rotation centre |
| `ndz` | Rychlost rotace pohledu | dynamic redraw setting |
| `niz` | 3D izo pohled | set isometric view |
| `info` | Vypsat status | show information |

**Nastavení — Settings > Nastavení systému — system settings**

| command | Czech | English |
|---|---|---|
| `ces` | Cesty souborů | file paths |
| `zal` | Zálohování výkresů | drawing backup |
| `scr` | Display, kružnice | display, circles |
| `ngl` | OpenGL | OpenGL |
| `n2v` | Typ výřezu výběru položek | selection window type |
| `ape` | Kursor, výpis souřadnic | cursor, coordinate read-out |
| `zvu` | Zvuk | sound |
| `nwi` | Vlastnosti oken | window properties |
| `nfo` | Velikosti fontu | font sizes |
| `n2e` | Poloha panelu editace 3D | 3D edit panel position |
| `n3l` | Umístění těles 3D | 3D body placement |
| `nmy` | Pohyb myši | mouse movement |
| `ntv` | Mapování tlačítek myši | mouse button mapping |
| `nkl` | Mapování klávesnice | keyboard mapping |
| `vom` | Autom. vyp. ortho | switch ortho off |
| `zst` | Malá a velká písmena | upper/lower case |
| `upg` | Uprade menu nové verze | upgrade menus from new version |
| `edt` | Editace knihoven | edit libraries |

**Nastavení — Settings > Nastavení systému — system settings > Barvy**

| command | Czech | English |
|---|---|---|
| `nba` | Barvy | colours |
| `!b1` | Barva ocel | colour preset |
| `!b2` | Barva default | colour preset |
| `!b3` | Barva šedá | colour preset |
| `!b4` | Barva modrá | colour preset |

**Help — Help**

| command | Czech | English |
|---|---|---|
| `hci` | Činnost           F1 | help on current activity |
| `hco` | Komunikace  Shift+F2 | help on communication |
| `man` | Manuál | manual |
| `man3` | Manuál 3D | 3D manual |
| `manb` | Manuál zpět   Shift+F1 | manual, go back |
| `nov` | Nové | new features |
| `infs` | O VariCADu | system information |

## Command names in no menu

Listed in `lib\commands.cz`, not reached from a menu (not all tried): `3dk`, `3vs`, `3vz`, `avr`, `dpt`, `eko`, `gzi`, `jed`, `mkb`, `nar`, `net`, `npa`, `osyk`, `osyl`, `pdc`, `pgr`, `prg`, `pros`, `psp`, `ptv`, `pzi`, `rtp`, `sca`, `scl`, `setdbg`, `sms`, `stm`, `sys`, `ucs`, `uv1`, `uv2`, `uv3`, `uv4`, `uv5`, `uv6`, `uv7`, `uv8`, `vv1`, `vv2`, `vv3`, `vv4`, `vv5`, `vv6`, `vv7`, `vv8`, `z3d`, `zmm`, `zoom`, `zpo`.
