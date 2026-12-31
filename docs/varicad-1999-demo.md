# Using VariCAD Demo 7.0-1.6 (Windows, Czech, 1999)

[![A clothesline pulley](pictures/varicad-1999-demo.png)](https://youtu.be/wwSkHIsJkWs)

VariCAD is a mechanical engineering CAD program by **VariCAD s.r.o. of Liberec, Czech Republic**. This demo, from the
April 1999 cover CD of the Czech magazine Chip, has a Czech interface and holds the whole program: 2D drafting,
dimensioning, a library of standard machine parts, engineering calculations, 3D solid modelling and a way to turn
3D models into 2D views. What it will not do is save your work.

All coordinates are in millimetres.

There's a [film of drawing a clothesline pulley](https://youtu.be/wwSkHIsJkWs) in it.

## What the demo will and will not write

At every start a notice says **"Demo verze - nezapisuje editované soubory na disk"** (demo version, does not write
edited files to disk). Press **OK**. Quitting does not ask about unsaved work.

| you try | what happens |
|---|---|
| Save `ulo` (Ctrl+S, F2), Save as `ulj`, in 2D or 3D | refused: **"demo nepíše soubory na disk"**. The window title may take the new name, but no file appears |
| Save a block to a file `ubl` | refused: **"demo nepíše na disk"** |
| Export/Import `hks`: "do dxf", "do igs(2D)" | refused: **"demo nepíše soubory na disk"** |
| "do igs(3D)" | greyed out |

It **does** write these:

- **A drawing (`.dwb`) converted from a DXF**, by the batch converter (Soubor > Export/Import, `hks`, button
  "z dxf"). See "Getting a DXF in and a DWB out".
- **A parts list file (`.arc`)** from the attributes of 3D parts (`exa3`). See "Parts list".

So draw, measure, calculate and look, but treat each session as temporary. A drawing you must keep has to be made
as a DXF elsewhere and converted.

## Running it today

The download is `varicad.exe` with `varicad.txt`. It was written for 32-bit Windows of its day and runs in **Wine**
(tried with Wine 11).

- The outer `varicad.exe` is a 16-bit self-extracting stub that may quit without a word. Unpack it with an unzip
  tool into an empty folder and run `setup.exe` from there: Next, Next, Next, Next, and "No" to reading the README.
- The program goes to `C:\Program Files (x86)\VariCAD` (`bin\varicad.exe`; libraries and manual under `lib\`).
  Start it with `C:\VariCAD` as the working folder: your settings (`cfg\`) and drawings (`draw\`) live there.
- At the second start it may offer to create missing folders (`draw`, `lib\mcr`, `backup`:
  "vytvořit chybějící adresáře"). Accept.
- The installer's last message asks you to run the command `UPG` (upgrade menus) after the first start. The program
  works without it.
- If only one line of prompt shows at the bottom, resize the window: there should be room for three lines. A window
  placed partly off the screen must be moved back, or the prompts stay hidden.
- If the 2D screen stays black after working in 3D, minimise and restore the window, then type `zau`.

## The screen

- **Menu bar:** Soubor (File), Menu (all drawing and editing), Pohled (View), Snap, Výběr (Selection), Knihovny
  (Libraries), Nastavení (Settings), Undo, Redo, Internet, Help, and at the far right **3D** (which reads **2D** when
  you are in 3D).
- **Drawing area:** black, with a dot grid.
- **Top right box:** current layer, its colour and line style, the x/y position of the cursor.
- **Icon panel** down the right side, four buttons wide. A button with a corner mark holds a group of related tools.
- **Prompt area** at the bottom. When idle it says **"vyber položku z menu nebo zadej příkaz :"** (pick a menu item
  or type a command).

## Giving commands

Every command has a short name of 2 to 8 characters. **Type it and press Enter**, or pick it in the menus. This guide
gives the short names; the full list by menu is at the end.

- **Enter or a right click at the idle prompt repeats the last command**, shown as `[name]`. One Enter too many
  reopens a dialog you have just left.
- Anything typed without Enter stays in the line and spoils the next command ("neznámý příkaz", unknown command).
- **Left button:** give a point or pick an item. **Right button** (or Enter): confirm. **Middle button:** one step
  back.
- **Esc leaves the command and throws away whatever is not yet confirmed.** Confirm first, then Esc.
- Most commands repeat until Esc.
- In pop-up menus (colours, line styles) click the **numbered button** itself.
- Dialogs open centred on the mouse pointer. Close result windows with Esc: in some, Enter presses a button that
  opens something else.

### Keys

| key | does | key | does |
|---|---|---|---|
| F1 | help on what you are doing | Shift+F1 / Shift+F2 | manual, back / manual |
| F2, Ctrl+S | save (refused) | Shift+F3 | status report |
| F3, F4 | the option offered in the current prompt | Shift+F4 | user coordinate system |
| F5 | zoom | Shift+F5 | old/new export from 3D |
| F6 | redraw | Shift+F6 | regenerate |
| F7 | cursor aperture and read-out `ape` | Shift+F7 | redo `red` |
| F8 | layers `nvs` | Shift+F8 | undo `und` |
| F9 | step mode `ste` | Shift+F9 | calculator |
| F10 / Shift+F10 | ortho on / off | Tab | open or new drawing |

Ctrl keys (from the program's key file): a `spt` (**union of solids, not "select all"**: pressed by accident in 2D it
can leave the screen black until restart), b hide, c Esc, d erase, e archive, g grid, i open/new, k insert block,
l line, n note, o offset, p change colour, q transform solids, r delete a drawing file, s save, t move, u unhide,
v vertical dimension, w subtract solids, x export 3D to 2D, y drag move, z modify solids.

## Entering points

At any point prompt the program lists **"Snap mody: L M A @ O X F P Z S G 1 2 3 4 5 6 / K D R B # T E I C Q W mez,
+/- zapíná/vypíná dynamický navigátor"**. Without a key, a click is only as exact as the screen pixel (about half a
millimetre on a whole A3 sheet), so use these.

**Rest the cursor on the item and type the letter. Do not click: the key itself gives the point.** A click afterwards gives a further point.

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

- **K**: absolute `x,y`. Type `k`, then for example `100,150` and Enter. The comma separates x and y (a space loses y).
  The program stays in number mode: type the next `x,y` straight away, **without another k**, and the mouse is
  ignored meanwhile. The prompt says **F3** ends number entry.
- **D** relative dx,dy. **R** radius and angle. **G** from a segment end by a distance. **B** from the last point at an
  angle to an item. **#** perpendicular. **T** tangent. **E** between two points. **W** set the origin by typing,
  **Q** set it at the cursor.
- At angle prompts **L, R, U, D** take the direction of a picked segment.
- **+ / -** turn the dynamic navigator (automatic alignment) on and off.

Snaps can also be set from the **Snap** menu: "Trvale" (permanently), "Jednorázově" (once), "Úhel" (angle). `0` in the
permanent list clears them.

**Grid and steps.** `sit` sets the grid. `ste` (F9) asks for a cursor step in dx and dy ("zadej krokový pohyb 2D
kurzoru"); while it is on an "S" shows under the x/y read-out; "Zrušit krokový pohyb" switches it off. Under Wine,
step mode made the program read the pointer about 8 pixels away from the mouse: leave it off there.

## Selecting items

At an item prompt the program shows **"Select-mody pro jednotlivé výběry: L P A S ^ C N D mez …"** and **"Klávesy pro
skupinové výběry: 1-8 V B Y T R I U O Q M G, X …"**.

- Click an item. Picked items are highlighted. **Confirm** (right click or Enter) when you have them all.
- Click in **empty space** to start a selection window, then click the opposite corner ("definuj výřez zadej druhý
  roh"). So a click that misses looks like the program hanging.
- A single pick that fails says **"položka nenalezena"** (item not found), and the next click is swallowed.
- If picks often miss, enlarge the aperture: `ape` (F7), 2 to 14 pixels, default 8. 14 works much better.

| key | restricts the pick to | key | selects a group |
|---|---|---|---|
| L | lines | 1-8 | selection set 1-8 |
| P | points | V / B / Y / T | by layer / colour / line style / type |
| A | arcs and circles | R / I | window: completely inside / touching inside |
| S | symbols | U / O | window: outside / completely outside |
| ^ | arrows | M / G | a solid / a view that came from 3D |
| C | hatching | X | switch between selecting and deselecting |
| N | text | | |
| D | dimensions | | |

**Selection sets.** `pmn` adds items to one of eight numbered sets: choose "Množinu 1" to "8", pick ("vyber položku k
přidání do množiny 1"), confirm. `kmn` highlights a set's items. `vmn` removes items from a set, clicked one at a
time, and `smn` empties a set. At any later item prompt, press the set's number to take all
of it.

## Drawings and files

Drawings are `.dwb` files. The program also opens `.dxf` and `.igs` (the file dialogs list all three); DWG is not
offered.

- **New drawing:** `vyv` (Tab), click in the name field, type a name that does not exist, Enter, Enter. The dialog
  **"Definice souboru / Soubor nenalezen, nastav atributy"** asks: units (milimetry / palce = inches); sheet A4
  220x307, A3 430x307, A2 604x430, A1 851x604, A0 1199x851 or your own ("formát definovat"); scale 1:1, 1:2, 1:5,
  1:10, 2:1, 5:1 or other ("jiné"); grid. OK.
- **Open:** `vyv`, or `dvy` to open a further drawing beside it; `_zvy` switches between open drawings, `kvy` closes
  one. The dialog "vyber výkres k editaci" has preset folder buttons (lib\, draw\, …). Its name field takes **no
  path** ("Název souboru nesmí obsahovat oddělovač adresáře"): change folder with the buttons, then type the bare name.
- **Attach** another drawing into this one: `vca`. **Browse** drawings or text files: `vkr`, `vtx`.
  **Delete** a drawing file: Ctrl+R.
- **Sheet settings later:** `for` (format), `zje` (units), `zme` (scale), `jed` (formats and units).
- **View the whole sheet:** `zfo`. **Zoom to everything drawn:** `zau`.
- **Automatic backup:** `zal` sets after how many changes (2 to 4 recommended) a copy goes to the backup
  folder, to be offered again after a crash and deleted on a normal exit.
- **Quit:** `kon`. It does not warn you.

### Getting a DXF in and a DWB out

Two ways to use a DXF you made elsewhere:

**Into the drawing you are working on**, with the insert-block command:

1. `vbl`. In "vyber blok :" click the folder button holding your file (for example `draw\`), tick `*.dxf`, and
   **click the file in the list**. (A typed name is looked for as a `.bkb` block: "soubor … nenalezen".)
2. At "poloha vkládacího bodu" click a place, then press **Enter**.

**Into a new `.dwb` file**, with the converter:

1. Put your `.dxf` files into a folder of their own.
2. Soubor > Export/Import (`hks`): the window "Hromadná konverze souborů". Choose **"z dxf"** and that folder.
3. **Right-click** a file in the right-hand list (a left click or double click gives "Nejsou soubory ke konverzi",
   nothing to convert), then **"Konvertuj"**.
4. It converts **every file listed**, not only the one clicked. Where a target exists it asks Přepsat (overwrite),
   Přepsat vše (all), Přeskočit (skip), Zrušit konverzi (cancel) or Ven. Esc stops a long run.
5. Open the `.dwb` with `vyv`.

What arrives from a DXF (with simple R12 files): lines, circles, arcs, polylines, points, text with its height
and angle, dimensions, blocks, layers with their colours, entity colours and the DASHED line type. A SOLID arrives as
its outline only. **DXF text is read as code page 852**: Czech accents written in Windows-1250 are lost.

The same window has **"z igs"** for IGES files. IGES input and output options are `igsi` and `igso`.

## First drawing: a flange, step by step

A round flange of diameter 100 with a 30 bore and four 10 mm holes on a 70 pitch circle. Type each command and press
Enter. Points are typed, so the result is exact.

1. **New drawing.** `vyv`, type `priruba` (a name that does not exist), Enter, Enter. You have an empty A3 sheet in
   millimetres at 1:1.
2. **Frame.** `ram`. Then `zfo` shows the whole sheet.
3. **Outer circle.** `ksr`; press `k`, type `150,150`, Enter; radius `50`, Enter; Esc.
4. **Bore.** `ksr`; `k`, `150,150`, Enter; `15`, Enter; Esc.
5. **One hole.** `ksr`; `k`, `185,150`, Enter; `5`, Enter; Esc.
6. **The other three.** `rot`; centre `k`, `150,150`, Enter; angle `90`, Enter; number of copies `3`, Enter. Click the
   small circle, then right click. Esc.
7. **Pitch circle.** `ksr`; `k`, `150,150`, Enter; `35`, Enter; Esc. Make it dash-dot: `mst`, click button **3** in
   the menu, then click the pitch circle, right click; Esc.
8. **Centre lines.** `osy`, choose "Kružnic", click the outer circle, right click; Esc.
9. **Diameters.** `kdi`, click the outer circle, click a place up and to the right, **Enter**: ⌀100. Repeat on the bore
   (place up and to the left): ⌀30. Esc.
10. **Hole spacing.** `kho`. Rest the cursor on the **left side** of the left hole and type `@`, then on the **right
    side** of the right hole and type `@` (no clicks on the holes), click a place below the flange, **Enter**: 70. Esc. (With the cursor where the pitch circle
    passes, `@` may take the centre of that circle instead, giving 34,64.)
11. **Note.** `tex`, click under the dimension, type `4 OTVORY 10`, Enter, Enter; Esc.
12. **Title block.** Knihovny > Razítka, click the first form; rest the cursor on the inner frame line just by its lower right corner,
    type `L`; Enter; Esc.
13. **Fill it in.** `zin`; click the second folder button, `…\lib\cfg\` (the first, `cfg\`, is empty), then
    `stand.ims`; Ano. Click NÁZEV, type `PRIRUBA`, Enter; OK.
    Then rest the cursor at the same corner, type `L`, Enter.
14. **Check.** `pol`, then click any item away from other lines: a window shows its type, colour, layer and line
    style. Esc.

You cannot save it. (In the full program, `ulo` would.)

## First model: a drilled plate in 3D, and its drawing

A plate 20 thick and 80 x 60 across, with a 30 hole through it.

1. `vyv`, type `deska`, Enter, Enter. Then `3d`.
2. `3hr`: type `60` (z), Tab, `20` (x), Tab, `80` (y), Enter, Enter. At "umístění tělesa" press `k`, type `0,0,0`,
   Enter, then right click. Then `piz` and `zau` to see it.
3. `3di`: d `30`, l `20`, l1 `5`, OK. Click an edge of the plate. At the placing prompt press `k`, type `-10,0,30`,
   Enter, right click. Esc.
4. `obj`, OK, click an edge of the plate, right click. The volume is **81965 mm³** (96000 less the faceted hole; a
   true circle would give 81863), centre of gravity 0, 0, 30. Close with Esc.
5. Look at the drilled face: `plb`, `zau`. You see a 60 x 80 rectangle with the round hole.
6. **Make the drawing:** `e32`, OK, press `a`, right click. Click a place on the 2D screen, press "Zachovat", choose
   "ukončit, zůstat ve 2D", OK. You are now on the 2D screen. If it shows only a pink outline or black instead of
   yellow lines, minimise and restore the window, then type `zau`.
7. Dimension it: `kdi`, click the circle, click a place, Enter: ⌀30. Esc.


## Drawing in 2D

Prompts are quoted as the program shows them. "Confirm" means right click or Enter.

### Lines and shapes

| command | what you get | steps |
|---|---|---|
| `car` Volný vstup | polyline, up to 128 segments per item | "bod lomené čáry (F4 další volba)": click points, confirm. F4 options: close, orthogonal, freehand, whole polyline or separate segments |
| `obd` Obdélník | rectangle (one closed polyline) | "zadej první roh obdélníku", then the opposite corner |
| `mno` Mnohoúhelník | regular polygon | dialog: počet vrcholů (number of corners), poloměr (radius), vepsaná (the circle is inscribed) or opsaná (circumscribed), rotation by cursor / on an edge / on a corner. Then click each centre |
| `nca` Násobná čára | multiline | dialog: corner radius, distances of line 1 and 2 from the centre line, one or two copies, centre line (ticked by default), closed. Then "zadej bod středové čáry": click points, confirm |
| `tan` Tangenty | common tangent of two circles | click the first circle and then the second, each near where the tangent should touch. No confirm |
| `osy` Osy | centre lines (dash-dot, layer osa) | menu Lineární: two points; the line runs a little past both. Menu Kružnic: click a circle, get crossed axes |
| `sip` Šipky | arrow | points, confirm; the head is at the last point |
| `eli` Elipsa | ellipse or elliptic arc | centre, direction of the major half-axis, its length, minor half-axis, start angle, end angle, all by clicking (F4 where the prompt offers it, to type). Equal start and end angle = full ellipse. Digits typed without F4 are ignored |
| `spl` Spline | spline | "Prochází body" (through the points) or "Vyhlazuje nerovnosti" (smoothing); 4 to 64 points, Enter; segment count [32] (F4 closes the curve), Enter |
| `gra` Graf | polyline from a data file | give the name of a text file in the working folder with one `x y` pair per line |
| `hri` Hřídele | side view of a stepped shaft | dialog: corner radius, chamfer, options for which steps are chamfered, constant diameter or cone. "ukaž posici - výchozí bod": start of the axis. Then one click per step, at (end of step, radius), Enter to finish |

`esp` edits a spline: pick it, confirm the segment count, drag points, Enter. `pre` turns a line into a
broken "partial section" line: pick the line, give points where the zigzags go, Enter.

### Points

`bod` one point (shown as a small mark). `bup` points dividing a segment by count: two ends, then the number [3]. 4
over 60 mm gives points every 20 mm, ends included. `buv` points by spacing: two ends, "zadej vzdálenost". `bkr`
points on a circle: centre, a point on it, two limit angles, count.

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

### Groups of holes (`otv`)

Draws a set of equal circles. Its dialog **"Množina otvorů"** has "Rozmístění otvorů: do kruhu / do řady" (on a circle
/ in a row), "průměr" (diameter) and "počet" (count); **fill both fields, they start empty**. On a circle it then asks
"zadej střed kruhu" and "zadej střed prvního otvoru" (centre of the circle, centre of the first hole); in a row, the
first and the last hole. Under Wine the second point was not accepted, so no holes appeared. As a
substitute draw one circle and copy it with `rot` or `pos`.

### Construction lines

Dotted help lines across the whole screen. Horizontal: `vkv` free (click, Enter), `vkp` by increment, `vka` absolute,
`vkt` tangent to a circle. Vertical: `skv`, `skp`, `ska`, `skt`. Two settable angles:
`1kn` / `2kn` set the angle, `1kv 1kp 1ka 1kt` and `2kv 2kp 2ka 2kt` draw. Erase one: `m1v m1s m11 m12`; all of one
kind: `mvv mvs mv1 mv2`; everything: `mvk` ("jsi si jist ?" Ano/Ne). Snap to their crossings with C.

## Editing in 2D

**The order differs from most CAD programs: you give the points and numbers first and pick the items last.** Picking
ends with a confirm. A copy count of **0 moves** the original.

| command | steps |
|---|---|
| `mpo` Mazání (erase) | pick, confirm. F4 erases the whole drawing |
| `und` / `red` | undo / redo (the program's Undo and Redo menu words) |
| `pos` Posun (move, copy) | "odkud" (from), "kam" (to), number of copies [0], pick, confirm |
| `rot` Rotace | centre, angle (positive = counter-clockwise), copies, pick |
| `zve` Zvětšení (scale) | centre, factor, copies, pick |
| `zrc` Zrcadlení (mirror) | click the axis line (F4 draws one), copies [1], "hodnota zrcadlení" [-1 = plain mirror; other values also scale across the axis], pick |
| `plo` Do plochy (rectangular array) | raster origin, step along row 1, step along row 2 (two points), "počet kopií 1. a 2. řady" [1,1]; `3,2` makes a 4 x 3 field |
| `ekv` Ekvidistanty (offset) | dialog: number of copies, distance, at a distance or through a point, lines and circles or a whole chain. Then pick the line or arc and click the side |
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

- `nvs` (F8), "Vrstvy": the standard layers are **0** (white), **obrys** (outlines, yellow), **osa** (axes),
  **kota** (dimensions), **srafy** (hatching) and **pomoc** (auxiliary, red). Buttons: Nová (new), Změnit (change),
  Zruš vrstvu (delete), set only colour or only line style, OK.
- Drawing commands switch layer by themselves (dimensions to kota, hatching to srafy, axes to osa); `avr` sets this.
- `mvr` moves items to another layer: first pick an item on the wanted layer (or F4 to give the layer), then the items
  to move. `vrs` highlights what is
  on a layer.
- `mpe` change colour: **first** click a numbered button in the menu "Vyber barvu" (1 white, 2 red, 3 green, 4 blue,
  5 cyan, 6 magenta, 7 yellow, 8 dark red, 9 dark cyan), **then** pick the items ("vyber položku k modifikaci do čísla
  barvy 2" and so on) and confirm. F4 takes the colour of an item you pick.
- `mst` change line style, same order ("Vyber styl"): 1 solid, 2 dotted, 3 dash-dot, 4 short dashed, 5 long dashed,
  6 phantom, 7 dash-dot (second form).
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

**A dimension is kept only after you confirm it: click its place, then Enter.** The text is the measured value
(for example 59,8981, with a decimal comma), so snap the points (L, M, @) to get round numbers.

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

- `ekt` rewrite a dimension: click it; the old value is offered for editing; F4 attributes, F3 tolerances
; Enter.
- `pkt` move only the text of a dimension or a text: pick, confirm, give the new place, click, Enter.
- `eko` change the shape of a dimension already drawn.
- `kpr` dimension settings: gap from the dimension line 1, spacing between dimensions 7, extension overshoot 1, gap at
  the measured point 0, lower / upper tolerance -0.2 / 0.7, tolerance text height 0.5, scale of dimensioning 1,
  decimals (none, 1-4, optimal), angles in degrees-minutes-seconds or decimal degrees. `spr` sets arrows (length 3.75,
  which ends, style).

### Surface finish, welds, tolerances

- `kdr` roughness mark: dialog "definuj značku drsnosti": basic, machined or unmachined mark, value from 25 down to
  0,05 (1,6 offered), text attributes, OK. Click the line it belongs to (F4 puts it in the drawing corner, F3 extends
  an extension line), then give the direction.
- `ksv` weld mark: dialog "kótování svarů" with joint type, weld form (all round, on site, staggered), size, number,
  length, gap, shape and surface signs. Then the arrow position, further points, Enter. It reads like `5 ◣ 1 x 30`.
  `nzs` sets the weld signs.
- `ktp` geometric tolerance: dialog "geometrické tolerance" (tolerance or datum, value 0,01, local tolerance,
  primary, secondary, tertiary datum, further rows). Then "zadej polohu šipky" (arrow), points of the leader, Enter,
  "zadej polohu značky" (place of the frame), click, Enter.

## Hatching

| command | how |
|---|---|
| `sra` | "zadej úhel a vzdálenost šraf" [45,2] (angle, spacing; F4 crossed). Then pick all boundary items, or a window round them, and confirm. F3 builds the boundary from segments |
| `asr` (automatic) | angle and spacing; click one edge of the boundary; click **the side to be hatched**; Enter when asked for more boundaries; confirm |
| `srv` / `asv` | pattern hatching, picked or automatic: dialog "vyber vzor šraf" with preview and density |
| `vsv` | define a new pattern |
| `srr` / `srrv` | hatch a section exported from 3D |

## Measuring and information

- `vzd`: two points, gives "vzdálenost, úhel, delta X, delta Y". Snap both points.
- `pol`: pick an item: type, colour, layer, line style, and for every vertex X, Y, dx, dy, length and angle. The
  best way to check what you have drawn.
- `uhe`: angle, with a menu of ways to define it. `sou`: coordinates of a point (F4 absolute).
- `chp`: area, perimeter, second moments, section moduli and centre of gravity of a 2D outline, chosen like a hatch
  boundary.
- `_info` (Nastavení > Vypsat informace) and Shift+F3 show system information.

## Blocks and symbols

- `ibl` make a block: reference point; up to 32 connection points (may be none), confirm; pick the items, confirm;
  a list of attribute names opens (množství quantity, název - rozměr name and size, norma standard, materiál,
  materiál výchozí raw material, třída odpadu scrap class, čistá / hrubá hmotnost net / gross mass, číslo výkresu
  drawing number, posice item number). OK.
- `vbl` insert a block (`.bkb`) or a DXF: pick folder and file in the dialog, click the place, Enter. While placing,
  F4 rotates, scales or puts it at 0,0.
- `ubl` save a block to file: **refused by the demo** ("demo nepíše na disk").
- `eda` attributes ("Editovat, doplnit" edit / "Vyřadit" remove): click a block or association. `eab` its name and
  name supplement. `erb` move its reference point, `ebl` edit its lines.
- `ili` joins connected lines and arcs into a path ("linie"): click the start (an end point) on the first item, then
  pick the items to join.
- `tas` make an association (attributes on items that are not a block), `eas` edit it, `zas` cancel it.
- **Symbols:** `vls` insert: choose from "vyber symbol" (1 straightness, 2 flatness, 3 roundness, 4 cylindricity,
  then profile, surface, parallelism, perpendicularity, angularity, position, concentricity, symmetry and more),
  click, Enter; F4 rotates, F3 scales. `vsy` make one: reference point, connection points, pick the items, give its
  number. `akn` opens another symbol library, `isy` integrates items into a symbol, `zsy` deletes or renames symbols
  in a library. A symbol library is saved together with the drawing, which the demo refuses.
- `ram` draws the double frame of the sheet format at once.

## Standard parts

Menu **Knihovny** in 2D: Šrouby (screws), Podložky (washers), Matice (nuts), Kolíky a pera (pins and keys), Ložiska
(bearings to Czech standards: ball, self-aligning, angular contact, cylindrical roller, needle, spherical, tapered,
thrust), Ložiska SKF, Drážkování, závity (splines, threads), Válcované profily (rolled sections), Kroužky a ostatní
(rings and others), Příruby (flanges), Hydraulika, Elektro, Pneu (pneumatics), Tolerance, Svary (welds), Razítka
(title blocks).

To place a part, here a screw:

1. Knihovny > Šrouby. A picture window "GrafickaKnihovna - vyber prvek" shows the standards (ČSN EN 24014, 24015,
   28765, 24017, 28676, ČSN 02 1143, 1208, ČSN EN ISO 1207, ČSN 02 1146, ČSN EN ISO 2009, ČSN 02 1174, 1176, 1178;
   "DALŠÍ" for more).
2. Click a picture, say ČSN EN 24014. In the dialog pick "označení" (size, M1.6 upwards), then "délka [mm]" (length),
   and the view: whole side view, head only from the side, or along the axis. "hodnoty proměnných" shows the
   dimensions (M6 x 40: d 6, l 40, b 18, k 4, s 10, d1 4.773).
3. OK, click the reference point, Enter. The prompt stays for more copies; Esc ends.

`ptv` opens parametric part files directly; `edt` edits the libraries.

## Title blocks and parts lists

1. Knihovny > **Razítka**, click the first form. Click where the **lower right corner** of the title block goes, Enter.
2. `zin` (fill in): in "vyber informační masku" click the `…\lib\cfg\` folder button (the second one) and then `stand.ims`. Answer Ano to
   "vykreslit informace do razítka - tabulky ?". From the list "vyber typ negrafické informace" choose a field: NÁZEV
   (name), ČÍSLO VÝKRESU (drawing number), MĚŘÍTKO (scale), POČET KUSŮ (quantity), NÁZEV - ROZMĚR, POLOTOVAR (blank),
   MAT. KONEČNÝ, MAT. VÝCHOZÍ (final and raw material), TŘÍDA ODPADU, Č. VÁHA (net mass) and so on. Type the text,
   Enter. Repeat, then OK.
3. "zadej referenční bod razítka": click the lower right corner of the title block again, Enter. The texts appear.

The rest of this system:

- The data are also kept in a `.inf` file beside the drawing. `gzi` fills the same fields by clicking into the boxes,
  `vyi` erases data, `vin` lists a drawing's data.
- `exa` collects the attributes of all blocks and associations, counting equal ones, into a text or an archive file.
  An attribute containing `*N` marks a bought part with no drawing; `*NB` keeps an item (frames, title blocks) out of
  the list.
- `arc` edits an archive (a product structure): remove, move, add, indent items; `pda` adds the current drawing.
  Export/Import turns archives into parts lists, fills title blocks from them and exports to other databases.
  `vlt` puts a finished list into the drawing.
- Masks: `pri` title blocks (`*.ims`), `ama` archive and attributes (`stand.ams`), `tkm` transfer between the two
  (`stand.xms`), `ema` export to ASCII (`stand.ems`).
- The Menu has ready macros for this: `!kus`, `!kus5`, `!kus10`, `!kus15`, `!kus20`, `!kus22` (1 to 22 parts-list
  rows), `!exa`, `!exa1` (parts list), `!razkus` (title block with parts list), `!zin` (corner title block), `!ram`
  (frame), `!arc`, `!vykr` (a sample drawing). `!razkus` answered "makro nelze spustit" (the macro cannot be run).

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

**Bearing example** (`vlo`, "Vypocet unosnosti loziska"): X 1, Y 0, V 1, "Kuličková" (ball); Fr 1000 N, Fa 0, Ln
125000000 revolutions ("Trvanlivost v hodinách" switches to hours). Press **Přidej** (add the load case; without it
"Není zadané žádné zatížení!"), then **Vypočítej** (equivalent load 1000 N), then **Výpočet**: dynamic load rating
**5.00 kN**, as C = P·(L/10^6)^(1/3) gives.

The spring dialog (`tla`) comes pre-filled (F8 3000 N, F1 2000 N, allowed shear 800, safety 1.1, stroke 20, G 80500,
D 35, wire 7.92, wire sizes from the standard, check or find D). The bolt dialog (`vss`) takes thread, load, allowed
stress, stiffness of bolt and flange, preload. The beam dialog (`voh`) wants the beam's character first, then
sections, supports and loads, and draws deflection, forces, moments and stresses.

## 3D solids

Type `3d` (or click **3D** at the right end of the menu bar); `2d` returns. The menu words stay the same, their
contents change. The box at top right shows the axes. **A 3D model cannot be saved or exported: it is gone when you
quit.**

VariCAD builds solids from basic bodies and from 2D outlines, combines them in Boolean trees, and computes their
properties. There is **no sphere, no torus and no intersection** command.

### Basic bodies

| command | body | fields |
|---|---|---|
| `3hr` Hranol | box | **z, x, y** in that order |
| `3va` Válec | cylinder, along +X from its origin | d, l; ticks for a chamfer (sražení) or fillet (zaoblení) at the start and end |
| `3ku` Kužel | cone, truncated | h, d1, d2 |
| `3kj` Komolý jehlan | truncated pyramid | z, x, y, x1, y1, x2, y2 |
| `3tr` Trubka | tube | l, d1, d2 |
| `3kt` Kuželová trubka | conical tube | l, d1, d2, d3 |
| `3ko` Koleno trubka | pipe elbow | a (angle), d1, d2, d (diameter of the bend) |
| `prch` Přechodka | rectangle-to-circle transition | draw its two outlines in 2D first |
| `3kp` Koleno plné | solid elbow | in the menu, but typed it answers "neznámý příkaz" |

Fill the fields (Tab moves on), Enter, Enter or **OK** (from the second use of a dialog, click OK: Enter does not close
it). "odměřit" measures a value, "převzít" takes it from an existing body, "barva tělesa" sets the colour. The origin
of a body is in the **middle of one end face**: a box of x 20, y 80, z 60 reaches from x -10 to 10, y -40 to 40, z 0 to
60.

### Placing a body

The prompt **"umístění tělesa (těles)"** appears with a small icon menu.

- Right click accepts the offered position. **A new body is offered where the last one was put**, not at the origin
  (set with `n3l`).
- `k`: "zadej absolutní souřadnice x, y, z z vstupu", type `x,y,z`, Enter; then right click.
- `x`, `y`, `z` move along the body's own axes: type the distance. `u` (and `v`, `w`) rotate about them: type the
  angle. `r` defines a rotation axis first (two points, a cylinder's axis, or a point and plane).
- `+` then Enter leaves a **copy** behind and lets you move the new one; `*` makes identical copies, so that changing
  one changes all; `=` steps back.
- The rest: "Poloha: OEMCBKPG@ Posun: tTxXyYzZ Rotace: rRuUvVwW., / Směrování: hij Ostatní: A=<>nN +-*/". Points
  from the Snap menu: E end point, @ arc centre, C centre of an intersection curve, M midpoint, B between points,
  D dx dy dz, K coordinates, G from a point, P reference point, O nearest.
- **Esc twice** ends a command that keeps asking for places, and keeps what was placed.

### Bodies from a 2D outline

Draw closed outlines in 2D first, then give the command in 3D; the program goes to the 2D screen to collect them and
comes back to place the body.

**Extrusion, `ep3`:** draw, say, a rectangle with a circle inside.

1. "položky pro vytažený profil": put the cursor on a side of the rectangle and press **f** (finds the closed outline).
2. "ukaž segment obrysu blíže začátku": click that side. "ukaž stranu vně obrysu": click outside the rectangle.
3. Click the circle to add it as a hole. Enter.
4. "zadej referenční bod" (this becomes the 3D origin), "zadej výšku tělesa" (height, along +Z). Place it.

**Revolution, `rp3`:** pick the outline the same way, Enter, then "ukaž první bod osy rotace" and "druhý bod" (two
points of the axis; type the first as `k` `190,100` and the second as `190,130` without another `k`). The 2D axis
becomes the 3D X axis, starting at the first point. An open outline is closed along the line joining its ends
.

Related: `rpr` revolves through a given angle, `rop` a transition turned about an axis between two
outlines, `srb` a screw surface (radius, pitch, angle; negative = left hand), `jeh` a pyramid between two outlines.
Outlines must not cross.

### Holes, fillets, chamfers, milling

- `3di` Díra: dialog d, l, **l1** (how far the tool sticks out; must be filled and above 0), ticks for edge chamfer,
  counterbore (zahloubení: d2, l2) and pointed bottom (kuželové dno). Then "vyber těleso, do kterého se vrtá díra"
  (click an edge of the body), then place the tool: it **drills along +X from its origin**.
- `zh3` fillet edges: click edges, right click, radius [5], OK. `sh3` chamfer edges: the same. Several edges must form
  one continuous curve. The command stays active: Esc.
- `3fr` milling with a cylindrical cutter, `3ds` end-mill slot; `mte` changes a finished hole.

### Combining and changing

- `spt` union: click an edge of one body, then an edge of the other. `rte` subtract: first the tool ("které se
  odečítá"), then the body it is taken from. Bodies must overlap or touch over a face.:
  `rtz` subtracts but keeps the tool; `sro`, `sroz`, `sso` keep the part you point at; `rbs` breaks a tree back into its
  bodies.
- `mp3` erase, `und` undo, `red` redo.
- `tte` move, rotate, copy: pick bodies, right click, then the placing keys above.
- `zrc3` mirror: choose how the plane is defined (axis cross of an element or of the whole body, a plane, three points),
  click an edge, choose XY, XZ or YZ, pick the bodies, right click. It adds a mirrored copy.
- `zve3` enlarge: pick bodies, reference point (`k` `0,0,0`), factor.
- `nb3` colour, `zn3` / `zv3` hide / unhide, `3sk` groups.

**Selecting bodies.** Click edges (a click on a face finds nothing). While a command asks for bodies, letters are
selection keys: **A** the whole model space, T all from the tree, R window completely inside, I inside, U outside, O
completely outside, X remove. Right click ends the selection. Do not type the next command before pressing Esc.

### Views and display

`ppu` top, `pna` front, `plb` / `ppb` left / right side, `pzp` back, `pze` bottom, `piz` isometric, `rpn` square on to a
face, `x90 x180 x270 y90 y180 y270` turn in steps, `zau` zoom all (**type it after changing view**: the view does not
zoom itself), `zpr` / `zrd` previous / redo view. Ctrl+Shift+left drag rotates, Shift zooms, Ctrl pans.
`n3z` chooses wire frame or shading (with edges, wires or facets), `zs3` switches one body, `n3r` rotates with the
arrow keys.

Round surfaces are drawn **and calculated** with 32 sides, so volumes and areas are slightly below the exact values.

### Measuring bodies

- `obj` volume, centre of gravity, mass: choose precision (hrubá, střední, přesná, nejvyšší = coarse to finest), pick,
  right click. The result window has **"měrná hmotnost"** (density) for a material list (steels, cast irons and more;
  7.87 g/cm³ for steel). Close with Esc.
- `pvt` surface area in mm², dm², m².
- `mso` moment of inertia about an axis: precision, **two points of the axis, each as `k` x,y,z**, pick, right click;
  choose the density for the result in kg·m².
-: `vz3` distance, `so3` coordinates, `br3` point to plane, `bv3` point to cylinder, `vzt` distance
  between bodies, `uhr` angle of faces, `rov` cylinder size, `pol3` body data, `stat` counts. Interference: `kos` whole
  assembly (`kosn`, `kosv`, `koss` with picked bodies), `klz` two bodies, `klzo` repeat.

### Surface development, `rzv`

Unfolds flat faces, cylinder and cone shells, rectangle-to-circle transitions and fillets between two planes into a 2D
shape with a table of points. On its first call it may say its data file is missing and copy a default:
call it again. The dialog "Rozvin teles" sets minimum spacing, material thickness, bend coefficients and line types.

### Sections, `rez`

Menu "Výstup do 2D a řezy 3D" > "Řez 3D". Dialog "řezy 3D těles": **Přidat řez** (add a cut, give it a name),
**Definovat nástroj** (click an edge of a simple body, box or extrusion, that does the cutting), **Přidat / vyřadit
položky** (pick the bodies to be cut), **Zapnout-vypnout** (switch on or off). Without cut bodies it says "nejsou
definována žádná tělesa k řezu". The tool may not be a union or difference, or be in a group.

### Assemblies

Parts of an assembly can be kept in files of their own: `ase` defines that a body is imported from a file, `asd` that it
is exported, `asi` / `asz` cancel one, `zai` all imports, `asp` redefines an export, `asa` opens the next part's
drawing, `rga` rebuilds the constraints, `ask` sets the communication. None of this can be kept in the demo.

### From 3D to a 2D drawing, `e32` (Ctrl+X)

The view **on the screen** is what gets drawn, so set the view first.

1. `e32`. Dialog "Definuj způsob exportu do 2D": without or with hidden-edge removal ("zakrytí neviditelných hran"),
   take colours from the bodies, mark hidden edges, remove or mark tangent joints, remove overlapping lines. OK.
2. "vyber položky k exportu do 2D": press **A**, right click.
3. On the 2D screen, "ukaž referenční bod vkládání": click a place for the view (Enter puts it at 0,0).
4. "připojený export ze 3D": **Zachovat** (keep).
5. Choose "pokračovat v exportu pohledů" (export further views), "ukončit, přepnout do 3D" or "ukončit, zůstat ve 2D"
   (finish, staying in 2D). OK.

The view arrives as ordinary 2D lines that can be dimensioned. `r32` redraws the exported views after the model has
changed; `zre`, `zrv`, `zpe` cancel re-exports. A section is exported the same way while the cut is on
.

### Bolts and bearings in 3D; parts list

Knihovny in 3D: Šrouby, Podložky, Matice, Kolíky a pera, Ložiska ZKL, Ložiska SKF, Válcované profily, Kroužky a
ostatní, Příruby. Pick a standard, size and length, OK, place it, Esc.

`eda3` edits a body's attributes: click an edge, choose "editace - doplnění", click an attribute, type, Enter, Enter,
then **press OK in the list dialog** (Esc drops the change). `eav`, `zav`, `hzt` set attributes for selections and many
bodies.

`exa3` writes the parts list: give a file name, Enter, Enter. **The demo does write this file**, `name.arc`, in the
folder the dialog shows (`lib\` by default). It lists the bodies that carry attributes; library parts have them already
(name, quantity, standard, pitch).

## Settings (menu Nastavení)

Each command opens a dialog; OK keeps it for the drawing or session, and `imp` ("Uložit nastavení")
stores the current drawing's parameters as the default for new drawings (`defdr.con`).

- Drawing: `kpr` dimensions, `tpr` text, `spr` arrows, `for` format, `zje` units, `zme` scale, `jed` formats and
  units, `sit` grid, `nzs` weld marks, `ortho` with F10.
- System: `nba` colours, `npa` palette, `ces` file paths (drawings and symbols in `draw\`, blocks in `draw\` then `lib\`,
  macros and libraries in two places each), `zal` backup, `scr` display and circle quality, `ngl` OpenGL, `n2v`
  selection window, `ape` aperture (2-14 pixels), crosshair (full screen, 256, 32) and read-out (absolute, relative,
  radial, angle), `zvu` warning sound, `nwi` windows, `nfo` font sizes, `nmy` mouse movement, `ntv` mouse buttons,
  `nkl` keyboard, `zst` upper and lower case, `n3l` placing of bodies, `upg` update menus after an upgrade, `edt`
  libraries, `dns` more.
- Files in `C:\VariCAD\cfg`: menus (`menu.cz`, `menu3.cz`, `imenu.cz` for the icons), keys (`fkeys.cz`, `ctrlk.cz`),
  `system.con`. The `.cz` files are Windows-1250 text; the manual `lib\help\man.cz` is in the Czech Kamenický code.
- **Macros**: `tma` records your steps into a named file (end with Esc twice); run it with `!name`.

## Printing

`wps` prints on the default Windows printer, `wpr` lets you choose a printer: the whole sheet or what is on the screen,
a print scale (independent of the drawing scale), paper size, and optionally line widths and colour mapping; larger
sheets can be clipped, shrunk or tiled. `ntw` sets a width for each colour and swaps colours (white prints as black).
`xpr` is the program's own drivers, writing a printer file.

## Help

F1 gives help on what you are doing; `man` and `man3` open the Czech manual (Shift+F2; Shift+F1 goes back), `_hco` help
on communication, `nov` new features, `infs` about the program. The Internet menu belongs to the maker's site of 1999.

## Traps

1. **Nothing can be saved.** No warning on quitting.
2. **Esc throws away what is not confirmed**, including a dimension you have placed but not confirmed with Enter.
3. **Numbers first, items last** when moving, rotating, scaling and mirroring; a copy count of 0 moves the original.
4. A missed pick on empty space starts a selection window.
5. After typing a point with `k`, keep typing `x,y` without another `k`; a second `k` spoils the entry. The mouse is
   ignored until you leave number entry.
6. Enter at the idle prompt repeats the last command.
7. Ctrl+a is "union of solids", not "select all".
8. In 3D a new body appears where the last one was put, and letters typed during a selection are selection keys.
9. Views do not zoom to fit: `zau`.
10. Round 3D surfaces have 32 sides, which shows in volumes and areas.
11. `otv` needs both fields of its dialog filled.

## All commands by menu

The Czech wording is the program's own. The English says what the menu entry is for; see the chapters above
for how it works and what is known only from the manual. Commands are typed without the leading underscore.

## 2D menus

### Soubor — File

| command | Czech | English |
|---|---|---|
| `vyv` | Otevřít/Nový | Open/New |
| `dvy` | Otevřít další | Open another |
| `zvy` | Změna výkresu | Switch drawing |
| `kvy` | Zavřít | Close |
| `ulo` | Uložit | Save |
| `ulj` | Uložit jako | Save as |
| `uca` | Uložit část | Save part |
| `vca` | Připojit výkres | Attach (merge) a drawing |

**Prohlížení — Browse**

| command | Czech | English |
|---|---|---|
| `vkr` | Výkresů | drawings |
| `vtx` | Textů | texts |
| `hks` | Export/Import | batch conversion |

**Tisk — Print**

| command | Czech | English |
|---|---|---|
| `wps` | Systémová tiskárna Windows | print to the default Windows printer |
| `wpr` | Tiskárny Windows | print (Windows printers) |
| `xpr` | Tiskárny (drivery VariCAD) | print (VariCAD drivers, Unix style) |
| `ntw` | Nastavení tisků | print settings |

**Bloky — Blocks**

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

**Symboly — Symbols**

| command | Czech | English |
|---|---|---|
| `akn` | Aktivace knihovny | activate symbol library |
| `vsy` | Vytvoření symbolu | create symbol |
| `vls` | Vložení symbolu | insert symbol |
| `isy` | Integrace do symbolu | integrate into symbol |

**Archiv — Archive**

| command | Czech | English |
|---|---|---|
| `arc` | Archiv | Archive |
| `pda` | Uložit do archivu | add drawing to archive |
| `zin` | Vyplnění razítek | fill in title block |
| `exa` | Extrakt položek | extract block attributes (parts list) |
| `vlt` | Vložení textu | insert text file |
| `vyi` | Výmaz dat z razítek | erase title-block data |
| `vin` | Výpis obsahu razítek | list title-block information |

**Nastavení masek — mask settings**

| command | Czech | English |
|---|---|---|
| `ama` | Pro archiv a atributy | for archive and attributes |
| `pri` | Pro razítka | for title blocks |
| `tkm` | Pro přenos archiv - razítka | archive-to-title-block transfer |
| `ema` | Pro přenos archivu do ASCII | archive to ASCII |
| `kon` | Konec | Quit |

### Menu — Menu (all drawing and editing commands)

**Kreslení — Drawing**

**Čára — line**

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

**Kružnice/Oblouky — Circles/Arcs**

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
| `otv` | Skupina otvorů | group of holes |

**Body — Points**

| command | Czech | English |
|---|---|---|
| `bod` | Volný vstup | point, free input |
| `buv` | Na úsečce vzd. | points on segment, by distance |
| `bup` | Na úsečce počet | points on segment, by count |
| `bkr` | Na oblouku počet | points on circle/arc, by count |

**Text — Text**

| command | Czech | English |
|---|---|---|
| `poz` | Poznámka | note (text) |
| `tex` | Řádky textu | lines of text |
| `vlt` | Vlož. text. souboru | insert text file |
| `sip` | Šipky | Arrows |

**Šrafování — Hatching**

| command | Czech | English |
|---|---|---|
| `sra` | Šrafování | Hatching |
| `asr` | Aut. šraf. | automatic hatching |
| `srv` | Šrafování vzorem | pattern hatching |
| `asv` | Aut. šraf. vzorem | automatic pattern hatching |
| `srr` | Šrafování 3D řezu | section hatching |
| `srrv` | Šrafování 3D řezu vzorem | section pattern hatching |
| `vsv` | Vytvořit vzor | define/set hatch pattern |

**Kótování jednoduché — simple dimensions**

| command | Czech | English |
|---|---|---|
| `kho` | Vodorovné | horizontal dimension |
| `kve` | Svislé | vertical dimension |
| `ksi` | Šikmé | oblique (aligned) dimension |
| `kdi` | Průměr | diameter dimension |
| `kra` | Poloměr | radius dimension |
| `kuh` | Úhel | Angle |
| `kdr` | Drsnost | surface roughness symbol |
| `ksv` | Svary | welds |
| `ktp` | Tolerance tvaru a polohy | form and position tolerances |

**Kótování sdružené — combined (chain/baseline) dimensions**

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

**Kótování předznačené — prefixed dimensions (diameter, thread)**

| command | Czech | English |
|---|---|---|
| `khd` | Vodorovné D | horizontal diameter (D) dim |
| `kvd` | Svislé D | vertical D dim |
| `ksd` | Šikmé D | oblique D dim |
| `hza` | Vodorovné závit | horizontal thread dim |
| `vza` | Svislé závit | vertical thread dim |
| `sza` | Šikmé závit | oblique thread dim |
| `dza` | Průměr závit | thread diameter dim |

**Křivky — Curves**

| command | Czech | English |
|---|---|---|
| `eli` | Elipsy | ellipse |
| `spl` | Spline | spline |
| `esp` | Editace spline | edit spline |

**Editace — Editing**

| command | Czech | English |
|---|---|---|
| `mpo` | Mazání | Erase |

**Transformace — Transformations**

| command | Czech | English |
|---|---|---|
| `pos` | Posun | move |
| `rot` | Rotace | rotate |
| `zve` | Zvětšení | scale |
| `plo` | Do plochy | copy into the plane (array) |
| `zrc` | Zrcadlení | mirror |
| `ekv` | Ekvidistanty | offset (equidistants) |
| `pro` | Protáhnout | stretch |

**Dynamická transformace — Dynamic transformations**

| command | Czech | English |
|---|---|---|
| `dro` | Rotace | dynamic rotate |
| `dpo` | Posun | dynamic (dragged) move |
| `dzv` | Zvětšení | dynamic scale |
| `dpr` | Posun a rotace | dynamic move and rotate |

**Modifikace — Modify (properties)**

| command | Czech | English |
|---|---|---|
| `roz` | Rozpad položek | explode items |
| `rbf` | Rozpad fontu | explode font (text to lines) |
| `pre` | Čára částečného řezu | partial section line (broken line) |
| `mvr` | Vrstvy | Layers |
| `mpe` | Pera | change pen of items |
| `mst` | Styl čáry | change line style of items |

**Modifikace 1 položky — Modify one item (geometry)**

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
| `zne` | Zneviditelnění | Hide |
| `zvi` | Zviditelnění | Unhide |

**Kóty a text — Dimensions and text**

| command | Czech | English |
|---|---|---|
| `etx` | Přepis textu | rewrite text |
| `atx` | Změny atr. textu | change text attributes |
| `ztx` | Zarovnání textu | justify text |
| `ptx` | Posun řádku | move a text line |
| `ekt` | Přepis a tol. kóty | rewrite dimension and tolerance |
| `stx` | Změna šířky textu | change text width |
| `pkt` | Posun textu kóty | move dimension text |

**Výpočty — Calculations**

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
| `rzv` | Rozviny | surface development |
| `chp` | Výpočet plochy | 2D area properties |
| `cal` | Kalkulačka | calculator |

**Makra — Macros**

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

**Makro Řádky kusovníku — parts-list rows**

| command | Czech | English |
|---|---|---|
| `!kus` |  1 řádek kusovníku | 1 parts-list row |
| `!kus5` |  5 řádků kusovníku | 5 rows |
| `!kus10` | 10 řádků kusovníku | 10 rows |
| `!kus15` | 15 řádků kusovníku | 15 rows |
| `!kus20` | 20 řádků kusovníku | 20 rows |
| `!kus22` | 22 řádků kusovníku | 22 rows |

**Kontrola — Check/query**

| command | Czech | English |
|---|---|---|
| `sou` | Souřadnice | typed coordinates |
| `vzd` | Vzdálenost | query distance |
| `uhe` | Úhel | Angle |
| `pol` | Údaje o položce | item information |
| `vrs` | Kontrola vrstev | check layer usage |
| `rep` | Reparace bloků | repair blocks |

**Množiny — Selection sets**

| command | Czech | English |
|---|---|---|
| `pmn` | Přidání do množiny | add to a selection set |
| `vmn` | Vypuštění z množiny | remove from a set |
| `smn` | Vypustit celou množ. | empty a whole set |
| `kmn` | Kontrola množin | check sets |

**Kreslící pomůcky — Drawing aids**

| command | Czech | English |
|---|---|---|
| `sit` | Síť | grid |

**Vodorovné kon. čáry — horizontal construction lines**

| command | Czech | English |
|---|---|---|
| `vkv` | Volný vstup | horizontal construction line, free |
| `vkp` | Přírůstkem | horizontal construction line, by increment |
| `vka` | Absolutní | horizontal construction line, absolute |
| `vkt` | Tangenciální | horizontal construction line, as tangent |

**Svislé kon. čáry — vertical construction lines**

| command | Czech | English |
|---|---|---|
| `skv` | Volný vstup | vertical construction line, free |
| `skp` | Přírůstkem | vertical c.l., by increment |
| `ska` | Absolutní | vertical c.l., absolute |
| `skt` | Tangenciální | vertical c.l., tangent |

**Kon. čáry úhlu 1 — construction lines at angle 1**

| command | Czech | English |
|---|---|---|
| `1kv` | Volný vstup | angle-1 construction line, free |
| `1kp` | Přírůstkem | angle-1 c.l., increment |
| `1ka` | Absolutní | angle-1 c.l., absolute |
| `1kt` | Tangenciální | angle-1 c.l., tangent |
| `1kn` | Nastavení úhlu 1 | set angle 1 |

**Kon. čáry úhlu 2 — construction lines at angle 2**

| command | Czech | English |
|---|---|---|
| `2kv` | Volný vstup | angle-2 c.l., free |
| `2kp` | Přírůstkem | angle-2 c.l., increment |
| `2ka` | Absolutní | angle-2 c.l., absolute |
| `2kt` | Tangenciální | angle-2 c.l., tangent |
| `2kn` | Nastavení úhlu 2 | set angle 2 |

**Mazaní kon. čar — erase construction lines**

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
| `ram` | Rámeček výkresu | drawing frame |

**Vstupy ze 3D — Input from 3D**

| command | Czech | English |
|---|---|---|
| `r32` | Reexport do výkresu | re-export to drawing |
| `zpx` | Změnit pořadí vykreslení exportů | change export drawing order |
| `zpe` | Zrušit předchozí export ze 3D | cancel previous 3D export |
| `zrv` | Zrušit všechny reexporty | cancel all re-exports |
| `zre` | Zrušit vybraný reexport | cancel a chosen re-export |
| `esc` | Ven | Leave (Esc) |

### Pohled — View

| command | Czech | English |
|---|---|---|
| `prk` | Překreslit | redraw |
| `reg` | Regenerace | regenerate |
| `zpr` | Předchozí | previous zoom |
| `vyr` | Výřez | zoom window |
| `poh` | Pohled sokolí oko | bird's-eye view |
| `zdy` | ZOOM | dynamic zoom |
| `pan` | PAN | pan |
| `zau` | Vše | zoom all |
| `zfo` | Formát výkresu | zoom to sheet format |
| `pr2` | Starý-nový export ze 3D | old/new export from 3D |
| `zul` | Uložit pohled | save view |
| `zvv` | Vyvolat pohled | recall view |

### Snap — Snap

**Trvale — permanent snap modes**

| command | Czech | English |
|---|---|---|
| key 0 | Zrušit nastavení | clear permanent snaps |
| key L | Konec čáry | line end |
| key A | Konec oblouku | arc end |
| key M | Střední bod | midpoint |
| key @ | Střed oblouku | arc centre |
| key O | Nejbližší | nearest |
| key X | Průsečík | intersection |
| key P | Bod | point |
| key Z | Referenční bod | reference point |
| key S | Vazební bod | constraint point |
| key C | Konstrukční čáry | construction lines |
| key 1 | 1. kvadrant | 1st quadrant |
| key 2 | 2. kvadrant | 2nd quadrant |
| key 3 | 3. kvadrant | 3rd quadrant |
| key 4 | 4. kvadrant | 4th quadrant |

**Jednorázově — one-shot**

| command | Czech | English |
|---|---|---|
| key L | Konec čáry | line end |
| key A | Konec oblouku | arc end |
| key M | Střední bod | midpoint |
| key @ | Střed oblouku | arc centre |
| key O | Nejbližší | nearest |
| key X | Průsečík | intersection |
| key P | Bod | point |
| key Z | Referenční bod | reference point |
| key S | Vazební bod | constraint point |
| key C | Konstrukční čáry | construction lines |
| key 1 | 1. kvadrant | 1st quadrant |
| key 2 | 2. kvadrant | 2nd quadrant |
| key 3 | 3. kvadrant | 3rd quadrant |
| key 4 | 4. kvadrant | 4th quadrant |

**Úhel — Angle**

| command | Czech | English |
|---|---|---|
| key L | Doleva | angle: left |
| key R | Doprava | angle: right |
| key U | Nahoru | angle: up |
| key D | Dolu | angle: down |
| key K | Souřadnice | typed coordinates |
| key D | Dx Dy | relative dx,dy |
| key R | Radiálně | polar (radius, angle) |
| key F | Průsečík prodloužení | intersection of extensions |
| key G | Od kraje úsečky | from the end of a segment |
| key B | Z posice pod úhlem | from a position at an angle |
| key # | Kolmo | perpendicular |
| key T | Tečně | tangent |
| key E | Mezi body | between points |
| key W | Střed souřadnic | origin |
| key + | Dynamický navigátor | dynamic navigator on |
| key - | Zrušit dyn. navigátor - | dynamic navigator off |

### Výběr — Selection

**Jednotlivé položky — single item types**

| command | Czech | English |
|---|---|---|
| key L | Čára | line |
| key P | Bod | point |
| key A | Oblouk, kružnice | arc, circle |
| key S | Symbol | symbol |
| key ^ | Šipka | arrow |
| key C | Šrafy | hatching |
| key N | Text | Text |
| key D | Kóta | dimension |

**Předdefinované množiny — predefined sets**

| command | Czech | English |
|---|---|---|
| key 1 | Množina1 | selection set 1 |
| key 2 | Množina2 | selection set 2 |
| key 3 | Množina3 | selection set 3 |
| key 4 | Množina4 | selection set 4 |
| key 5 | Množina5 | selection set 5 |
| key 6 | Množina6 | selection set 6 |
| key 7 | Množina7 | selection set 7 |
| key 8 | Množina8 | selection set 8 |
| key X | Výběr/vyřazení | select/deselect |
| key R | Výhradně uvnitř | window: exclusively inside |
| key I | Uvnitř | inside |
| key U | Venku | outside |
| key O | Výhradně venku | exclusively outside |
| key V | Dle vrstvy | by layer |
| key B | Dle barvy | by colour |
| key Y | Dle stylu | by line style |
| key T | Dle typu | by type |
| key M | Těleso ze 3D | solid from 3D |
| key G | Pohled ze 3D | view from 3D |
| key + | Dynamický navigátor | dynamic navigator on |
| key - | Zrušit dyn. navigátor - | dynamic navigator off |

### Knihovny — Libraries (standard parts)

| command | Czech | English |
|---|---|---|
| `@sby97` | Šrouby | screws |
| `@podlo97` | Podložky | washers |
| `@mp97` | Matice | nuts |
| `@kol97` | Kolíky a pera | pins and keys |
| `@loz97` | Ložiska | bearings |
| `@skf` | Ložiska SKF | SKF bearings |
| `@dra97` | Drážkování, závity | splines, threads |
| `@42-97` | Válcované profily | rolled sections |
| `@kro97` | Kroužky a ostatní | rings and others |
| `@pby` | Příruby | flanges |
| `@hy0` | Hydraulika | hydraulics |
| `@wq` | Elektro | electrical |
| `@pneu` | Pneu | pneumatics |
| `ktp` | Tolerance | tolerances |
| `ksv` | Svary | welds |
| `@rr` | Razítka | title blocks |

### Nastavení — Settings

| command | Czech | English |
|---|---|---|
| `nvs` | Vrstvy | Layers |
| `ste` | Step | step mode |
| `ort` | Ortho | ortho |
| `nor` | Ortho vypne | ortho off |
| `sit` | Síť | grid |
| `kpr` | Kóty | dimension parameters |
| `tpr` | Text | Text |
| `spr` | Šipky | Arrows |
| `for` | Změnit formát výkresu | change drawing format |
| `zje` | Změna jednotek | change units |
| `zme` | Změna měřítka | change scale |
| `jed` | Formáty - jednotky | formats and units |
| `nzs` | Značky svarů | weld marks |
| `imp` | Uložit nastavení | save settings |

**Nastavení systému — system settings**

| command | Czech | English |
|---|---|---|
| `nba` | Barvy | colours |
| `npa` | Paleta barev | palette |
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
| `zst` | Malá a velká písmena | upper/lower case |
| `upg` | Uprade menu nové verze | upgrade menus from new version |
| `edt` | Editace knihoven | edit libraries |
| `igso` | Tvorba IGES | IGES output |
| `igsi` | Načítání IGES | IGES input |
| `dns` | Další nastavení | more settings |

**Nastavení masek — mask settings**

| command | Czech | English |
|---|---|---|
| `ama` | Pro archiv a atributy | for archive and attributes |
| `pri` | Pro razítka | for title blocks |
| `tkm` | Pro přenos archiv - razítka | archive-to-title-block transfer |
| `ema` | Pro přenos archivu do ASCII | archive to ASCII |
| `ntw` | Nastavení tisků | print settings |
| `info` | Vypsat informace | show information |
| `und` | Undo | undo |
| `red` | Redo | redo |

### Internet — Internet

| command | Czech | English |
|---|---|---|
| `ind` | Domovská stránka | internet: home page |
| `ino` | Objednávky systému | internet: orders |
| `inn` | Popis novinek | internet: news |
| `ini` | Kopie nové verze | internet: download new version |
| `inz` | Zaslání připomínek | internet: comments |
| `faq` | Časté dotazy | internet: FAQ |
| `nin` | Nastavení komunikace | internet settings |

### Help — Help

| command | Czech | English |
|---|---|---|
| `hci` | Činnost | help on current activity |
| `hco` | Komunikace | help on communication |
| `man` | Manuál | manual |
| `man3` | Manuál 3D | 3D manual |
| `manb` | Manuál zpět | manual, go back |
| `nov` | Nové | new features |
| `infs` | O VariCADu | system information |
| `3d` | 3D | switch to model (3D) space |

### (menu novloz97, not hung on the bar; from menu.cz)

| command | Czech | English |
|---|---|---|
| `@loz97` | Ložiska ČSN | CSN (Czech standard) bearings |

**Ložiska SKF — SKF bearings**

| command | Czech | English |
|---|---|---|
| `@skf_kl1` | Kuličková | deep-groove ball |
| `@skf_nkl1` | Naklápěcí kuličková | self-aligning ball |
| `@skf_ks1` | S kosoúhlým stykem | angular contact |
| `@skf_vl1` | Válečková | cylindrical roller |
| `@skf_jhl1` | Jehlová | needle |
| `@skf_kl-s1` | Soudečková | spherical roller |
| `@skf_kuzl1` | Kuželíková | tapered roller |
| `@skf_akul1` | Axiální kuličková | thrust ball |
| `@skf_avl1` | Axiální válečková | thrust cylindrical roller |
| `@skf_ajl1` | Axiální jehlová | thrust needle |
| `@skf_asl1` | Axiální soudečková | thrust spherical roller |
| `@skf_valte` | Valivá tělíska | rolling elements |
| `@skf_pri` | Příslušenství | accessories |

### (menu skfmen, not hung on the bar; from menu.cz)

| command | Czech | English |
|---|---|---|
| `@skf_kl1` | Kuličková | deep-groove ball |
| `@skf_nkl1` | Naklápěcí kuličková | self-aligning ball |
| `@skf_ks1` | S kosoúhlým stykem | angular contact |
| `@skf_vl1` | Válečková | cylindrical roller |
| `@skf_jhl1` | Jehlová | needle |
| `@skf_kl-s1` | Soudečková | spherical roller |
| `@skf_kuzl1` | Kuželíková | tapered roller |
| `@skf_akul1` | Axiální kuličková | thrust ball |
| `@skf_avl1` | Axiální válečková | thrust cylindrical roller |
| `@skf_ajl1` | Axiální jehlová | thrust needle |
| `@skf_asl1` | Axiální soudečková | thrust spherical roller |
| `@skf_valte` | Valivá tělíska | rolling elements |
| `@skf_pri` | Příslušenství | accessories |

## 3D menus

Soubor, Undo, Redo, Internet and Help are as in 2D. `2d` returns to drawing.

### 3D: Menu — Menu (all drawing and editing commands)

**Modelování obecně — general modelling**

| command | Czech | English |
|---|---|---|
| `rp3` | Rotace profilu | solid of revolution |
| `ep3` | Vytažení profilu | extruded profile |
| `rpr` | Neúplná rotace | revolve less than 360 |
| `jeh` | Komolý jehlan | pyramid |
| `srb` | Šroubová plocha | screw surface (development) |
| `rop` | Rotační přechod profilů | rotational transition (development) |

**Základní objemy — basic solids**

| command | Czech | English |
|---|---|---|
| `3hr` | Hranol | 3D box |
| `3va` | Válec | 3D cylinder |
| `3kj` | Komolý jehlan | 3D truncated pyramid |
| `3ku` | Kužel | 3D cone |
| `prch` | Přechodka obdelník - kružnice | rectangle-to-circle transition (development) |
| `3tr` | Trubka | 3D tube |
| `3kt` | Kuželová trubka | 3D conical tube |
| `3ko` | Koleno trubka | 3D pipe elbow |
| `3kp` | Koleno plné | solid elbow |

**Sestavy — assemblies**

| command | Czech | English |
|---|---|---|
| `ase` | Definice importu | assembly import definition |
| `asi` | Zrušit jeden import | cancel insertion |
| `asd` | Definice exportu | assembly export definition |
| `asz` | Zrušit jeden export | cancel assembly export |
| `zai` | Zrušit všechny importy | remove all imports |
| `asp` | Přeměnit export | redefine export element |
| `asa` | Další výkres ze sestavy | edit as next assembly part |
| `rga` | Regenerace vazeb sestavy | regenerate all constraints |
| `ask` | Nastavení komunikace v sestavě | assembly communication |

**Odebírání objemu — removing volume**

| command | Czech | English |
|---|---|---|
| `3di` | Díra | 3D flat-bottomed hole |
| `3fr` | Frézování | 3D milling |
| `3ds` | Drážka | 3D end-mill slot |
| `zh3` | Zaoblení hran | 3D edge fillet |
| `sh3` | Sražení hran | 3D edge chamfer |

**Editace — Editing**

| command | Czech | English |
|---|---|---|
| `3sk` | 3D skupiny těles | 3D groups |
| `mp3` | Mazání | Erase |
| `tte` | Transformace a kopírování | transform solids |
| `zrc3` | Zrcadlení | mirror solids |
| `zve3` | Zvětšení | scale solids |
| `ziv` | Zrušení identických vazeb | remove identical constraints |
| `zn3` | Zneviditelnění | Hide |
| `zv3` | Zviditelnění | Unhide |
| `mte` | Změna tvaru | modify solids |
| `nb3` | Změna barvy | 3D colour |

**Booleovské stromy — Boolean trees**

| command | Czech | English |
|---|---|---|
| `rte` | Rozdíl těles | subtract solids |
| `rtz` | Rozdíl se zachováním | subtract keeping tool |
| `spt` | Součet těles | union solids |
| `rbs` | Rozbití stromu | break Boolean tree |
| `sro` | Směrový rozdíl | subtract solids |
| `sroz` | Směrový rozdíl se zachováním | subtract keeping |
| `sso` | Směrový součet | union solids |

**Kontrola — Check/query**

| command | Czech | English |
|---|---|---|
| `pol3` | Údaje o tělese | 3D item data |
| `vz3` | Vzdálenost | 3D distance |
| `so3` | Souřadnice | typed coordinates |
| `br3` | Bod - rovina | 3D distance point-plane |
| `bv3` | Bod - válec | 3D distance point-cylinder |
| `vzt` | Vzdálenost mezi tělesy | distance between two solids |
| `uhr` | Úhel dvou rovin | angle of flat faces |
| `rov` | Rozměr válce | cylinder dimensions |
| `rep3` | Počet 3D položek a 2D vazeb | repair 3D |
| `test` | Test HW | hardware/OS speed test |
| `stat` | Statistika 3D | 3D statistics |

**Kolize — interference**

| command | Czech | English |
|---|---|---|
| `kos` | Kontrola celé sestavy | assembly interference |
| `kosn` | Kontrola, výběr nekontrolován | interference, pick unchecked |
| `kosv` | Kontrola, jen výběr kontrolován | interference, only picked checked |
| `koss` | Kontrola, jen výběr mezi sebou | interference, only among picked |
| `klz` | Kolize těles | solid interference |
| `klzo` | Opakovaná kolize | repeated interference check |
| `klzz` | Jen zobrazit výsledek kontroly | only show check result |

**Výpočty těles — solid calculations**

| command | Czech | English |
|---|---|---|
| `obj` | Objem, hmotnost a těžiště těles | solid volume |
| `pvt` | Povrch těles | solid surface area |
| `mso` | Moment setrvačnosti | moment of inertia about an axis |
| `rzv` | Rozviny povrchu | surface development |

**Výstup do 2D a řezy 3D — output to 2D and 3D sections**

| command | Czech | English |
|---|---|---|
| `e32` | Export ze 3D do 2D | export 3D to 2D |
| `r32` | Reexport ze 3D do 2D | re-export to drawing |
| `zrv` | Zrušit všechny reexporty | cancel all re-exports |
| `zre` | Zrušit vybraný reexport | cancel a chosen re-export |
| `rez` | Řez 3D | sections (cut views) |

**Kusovník a atributy těles — parts list and solid attributes**

| command | Czech | English |
|---|---|---|
| `eda3` | Zadání a editace atributů | edit 3D attributes |
| `exa3` | Tvorba archivu (kusovníku) | archive from 3D |
| `hzt` | Hromadná změna atributů | bulk attribute change |
| `eav` | Zadání atributů z výběru | edit 3D from selection |
| `zav` | Kontrola všech těles | assign attributes to all solids |
| `esc` | Ven | Leave (Esc) |

### 3D: Pohled — View

**Základní pohledy — basic views**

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

**Rotace kolem os — rotate about axes**

| command | Czech | English |
|---|---|---|
| `x90` | Kolem x o 90 | rotate 90 about X |
| `x180` | Kolem x o 180 | rotate 180 about X |
| `x270` | Kolem x o -90 | rotate 270 about X |
| `y90` | Kolem y o 90 | rotate 90 about Y |
| `y180` | Kolem y o 180 | rotate 180 about Y |
| `y270` | Kolem y o -90 | rotate 270 about Y |
| `crp` | Rotace | partial view rotation |
| `zdy` | ZOOM | dynamic zoom |
| `pan` | PAN | pan |
| `zpr` | Undo pohled | previous zoom |
| `zrd` | Redo pohled | zoom redo (3D) |
| `vyr` | Výřez | zoom window |
| `zau` | Vše | zoom all |
| `p3dz` | Pohled Stín / Drát | toggle 3D display |

### 3D: Snap — Snap

| command | Czech | English |
|---|---|---|
| key M | Střední bod | midpoint |
| key E | Koncový bod | end point |
| key @ | Střed oblouku | arc centre |
| key C | Střed křivky proniku | centre of intersection curve |
| key O | Nejbližší | nearest |
| key K | Souřadnice | typed coordinates |
| key D | Dx Dy Dz | relative dx,dy,dz |
| key G | Od bodu | from a point |
| key B | Mezi body | between points |
| key P | Referenční bod | reference point |

### 3D: Výběr — Selection

| command | Czech | English |
|---|---|---|
| key T | Ze stromu vše | all from tree |
| key A | Celý modelový prostor | whole model space |
| key S | Ze stromu jednotlivě | from tree singly |
| key B | Ze stromu podmnožiny | from tree by subset |
| key N | Podmožiny s rozdíly | subsets with differences |
| key R | Výřez kompletně uvnitř R | window, completely inside |
| key I | Výřez uvnitř | window inside |
| key U | Výřez venku | window outside |
| key O | Výřez kompletně venku | window completely outside |
| key W | Definované skupiny | defined groups |
| key E | Jméno nebo atributy | by name or attributes |

### 3D: Knihovny — Libraries (standard parts)

| command | Czech | English |
|---|---|---|
| `@sby97` | Šrouby | screws |
| `@podlo97` | Podložky | washers |
| `@mp97` | Matice | nuts |
| `@kol97` | Kolíky a pera | pins and keys |
| `@loz97` | Ložiska ZKL | ZKL bearings |
| `@skf` | Ložiska SKF | SKF bearings |
| `@42-97` | Válcované profily | rolled sections |
| `@kro97` | Kroužky a ostatní | rings and others |
| `@pby` | Příruby | flanges |

### 3D: Nastavení — Settings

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
| `n3r` | Rotace pohledu klávesami | keyboard view rotation |

**Nastavení systému — system settings**

| command | Czech | English |
|---|---|---|
| `nba` | Barvy | colours |
| `npa` | Paleta barev | palette |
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
| `dns` | Další nastavení | more settings |
| `info` | Vypsat informace | show information |
| `und` | Undo | undo |
| `red` | Redo | redo |


### Commands that are typed (in no menu)

| command | what |
|---|---|
| `zoom` `zmm` `stm` `z3d` | zoom; by two corners; by centre and scale; 3D zoom |
| `psp` `pdc` `rtp` | pan; centre the view on the origin; rotate the view |
| `uv1`...`uv8`, `vv1`...`vv8` | store and recall eight views |
| `ucs` | user coordinate system (Shift+F4) |
| `f3opt` `f4opt` `nst` `zpo` | the F3 and F4 choices; step mode off; highlight an item |
| `osyl` `osyk` | centre lines: straight; for circles |
| `dpt` `pros` | dynamic stretch; the old stretch |
| `eko` | change the shape of a dimension |
| `tas` `eas` `zas` | make, edit, cancel an association |
| `gzi` `nar` | fill in title-block data by clicking; archive settings |
| `sms` | delete a drawing file (Ctrl+R) |
| `uljs` | save in the old 2D format |
| `ptv` | parametric shapes (part files) |
| `avr` | automatic layer switching |
| `sca` `scl` | line widths, printer and laser printer |
| `ppr` `plt` | plotter settings; plot |
| `nti` `prn` `nlt` `las` | printer setup and print; laser printer setup and print |
| `tri` `tro` | input and output character translation |
| `3vs` `3vz` `3dk` | 3D cylinder with chamfer; with fillet; 3D hole |
| `mp3o` | pen colour of the 3D axes (for making menu icons) |
| `pgr` | presentation: turn the model continuously |
| `pzi` `mkb` `zsy` `icn` | positioning; keyboard mapping; change symbol libraries; edit icon menus |
| `sys` `prg` `net` `setdbg` `tst0` | operating system; external program; network card number; debugging; test |
