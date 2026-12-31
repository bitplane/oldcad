# Using ArchiCAD 5.0 demo, Polish version (Graphisoft, Windows, 1996–97)

[![A covered bridge](pictures/archicad-5-demo.png)](https://youtu.be/vF4d5szeKzI)

ArchiCAD is Graphisoft's program for architects. You draw a floor plan out of walls, doors, windows, slabs and roofs, and the program builds a 3D model, sections, renderings and material lists from it. This is the Polish demonstration version of release 5.0: every menu is in Polish. This guide gives each Polish name exactly as the program shows it, with the English meaning beside it. The start picture says "Copyright 1984–1996 GRAPHISOFT"; the installer files are dated July 1997.

There's a [film of drawing a covered bridge for a hay wagon](https://youtu.be/vF4d5szeKzI) in it.

## What the demo refuses

The start box "ArchiCAD wita!" (ArchiCAD welcomes you) says:

> Podczas tej sesji pokazowej możesz poznać wszystkie możliwości ArchiCADa. Polecenia Zachowaj, Zachowaj jako, Drukuj, Kreśl, oraz funkcje wycinania i wklejania są wyłączone.

(In this demonstration session you can get to know all of ArchiCAD. The commands Save, Save as, Print and Plot, and cutting and pasting, are switched off.) **OK** starts the program, **Skończ** quits.

In practice:

- **Zachowaj**, **Zachowaj jako...**, **Zachowaj specjalnie**, **Kreśl...** and **Drukuj...** in the **Plik** menu are grey, also for rendered pictures. Ctrl+S does nothing.
- If you close a changed project and answer **Tak** (yes) to "Zachować zmiany w dokumencie rzutu BEZ TYTUŁU przed zamknięciem?" (save changes before closing?), you get "Ostrzeżenie! Niestety, w wersji demo ArchiCADa nie można zachować pliku!" (Sorry, the demo cannot save a file). **Your drawing is lost.**
- In PlotMaker, the layout program, saving is grey, and plotting to a file answers "Wersja demo nie może kreślić!" (the demo cannot plot).
- No file of your own work can be written: no project, drawing exchange file or picture. You can open files, look, build a model and view it on screen.

## Installing and starting

The demo runs under Wine on Linux (tried with Wine 11.0).

1. The installer has Polish file names. Run it with a Polish UTF-8 locale (`LANG=pl_PL.UTF-8 LC_ALL=pl_PL.UTF-8`), which must exist on the system; otherwise it stops with "Nie mogę utworzyć pliku wynikowego." (cannot create the output file).
2. Run `gsetup.exe` and click **Instaluj** (install). The message "Błąd podczas uaktualniania Msvcrt40.dll." (error updating Msvcrt40.dll) can be answered with OK; the other files are installed.
3. Start `ArchiCAD.exe` in the installed folder, with the same locale. `PlotMaker.exe` is beside it.
4. The main window starts small. Drag its edges to enlarge it. With Wine's window the maximise button can push the status bar below the screen.

The demo asks for no serial number or hardware key and showed no time limit. The installer's readme mentions a hardware key; that concerns the full version.

**Help** → **ArchiCAD®...** shows the exact release: "5.0 R9 DEMO POL".


## The screen

- Menu bar: **Plik** (File), **Zmiany** (Edit), **Opcje** (Options), **Obraz** (Image, the 3D commands), **Przelicz** (Calculate, the lists), **Wyświetlanie** (Display), **Okna** (Windows), **Tekst** (Text), **Pomoc**.
- A toolbar of icons under the menus.
- The **info box**, headed "Zmiana ustawień..." (change settings): icon and name of the current tool's default, two heights, layer and "kondygnacja 0" (storey 0). Its heading button opens the settings. With something selected it is headed "Zmiana zaznaczonego..." or "Ostatnio zaznaczone...".
- The **toolbox**: two narrow columns at the left.
- The **coordinate box**: Δx, Δy, Δr and a (angle).
- The **control box**: construction method buttons, **OK**, **Poniechaj** (cancel).
- The plan window. At its bottom left: scale (1:100), zoom (83 %), **Widoki...** (views), zoom in, zoom out, pan.
- The **status bar** at the very bottom says, in Polish, what the program is waiting for. Read it whenever you are unsure.

## Mouse, keys and typed coordinates

- **Click, move, click.** You do not drag to draw: one click starts, the next ends.
- **Typing a point:** after the first click the coordinate box shows distances from that point. Press **x**, type the number, press **y**, type the number, press **Enter**. Use a decimal comma (0,25).
- **Measuring:** there is no measure command. Start a line at one point, hover over the other, read Δx, Δy, r and a, then press **Delete** to cancel.
- **Cancel** an element being drawn with **Delete**. **Escape does not cancel in the plan.** In dialogs Escape is Poniechaj and Enter is OK; Tab goes to the next field.
- **Select** with the arrow tool: click a corner or end of an element (black dots appear). Shift-click adds or removes. Two clicks on empty plan draw a selection rectangle. With another tool active, **Ctrl+A** selects everything of that tool's kind.
- **Delete** removes the selection.
- **Ctrl+T** opens the settings of the current tool (or of the selected elements).
- Up and down arrow keys change tool, left arrow opens its settings, right arrow switches between the arrow tool and the last one.

Keys and clicks listed in **Pomoc → Skróty klawiaturowe ArchiCADa...**:

| Do this | How |
|---|---|
| Lock x, y, length or angle; unlock | Alt+X, Alt+Y, Alt+R, Alt+A; Alt+/ |
| Hold the movement to horizontal/vertical or a set angle | hold Shift (angles set in Opcje → Preferencje → Ruchy myszki) |
| Set a user origin | hold Alt+Shift and move to a node |
| Copy an element's settings into the tool | Alt-click it |
| Give an element the tool's current settings | Ctrl+Alt-click it |
| Make a slab, roof or fill that follows walls or lines | choose the new tool, hold Space and click the original (the original stays) |
| Toggle grid snap for a moment | hold Escape while drawing |
| Confirm a point without clicking | Enter |
| Trim walls to a roof plane | see "Roof planes" |
| Split or extend a wall to another | select it, take the wall tool, Ctrl-click the other wall's reference line |
| Hotspot at an intersection of two lines or edges | select one, Ctrl-click the other |

## A first house, from an empty plan

The result: a house 8 × 6 m outside, walls 3 m high and 0,25 m thick, a door, a window, a floor slab, a roof, a room of 41,25 m², a section, a 3D view and a rendered picture. Work at the starting scale 1:100 in metres, which is how the program starts. Remember that nothing can be saved.

### 1. Four walls

1. Click the **Wall** tool (the hatched bar, third row of the toolbox, left).
2. Press **Ctrl+T**. In "Parametry ściany" set the top field (height) to **3**, "Do kondygnacji 0" to **0**, and the thickness (upper of the two fields by the hatch sample) to **0,25**. **OK**.
3. In the control box press the geometry button (the third one, with the wall pictures); in the fly-out click the **rectangle** (third in the top row).
4. The status bar says "Wskaż pierwszy narożnik prostokąta ścian." Click in the lower left part of the plan, then type **x** **8** **y** **6** and **Enter**.

The four walls lie inside the rectangle you gave, so it is 8 × 6 m outside and 7,50 × 5,50 m inside. The line you drew, here the **outer face**, is each wall's **reference line**.

### 2. A door

1. Click the **Door** tool (third tool row, right). **Ctrl+T**: width **0,9**, opening height **2**, sill **0** (the three fields with door pictures: width at the left, height at top right, sill at bottom right). **OK**.
2. "Puknij w ścianę, aby wskazać położenie środka drzwi." Click the lower wall **exactly on its reference line (the outer face)**, about halfway along. A click in the middle of the wall's thickness does nothing.
3. "Puknij w jedną z dwóch orientacji pojawiania się drzwi." (pick one of the two orientations): click inside the house.

### 3. A window

1. **Window** tool (third tool row, left). **Ctrl+T**: width **1,5**, height **1,2**, sill **0,9** (the head height becomes 2,1). **OK**.
2. Click the upper wall on its outer face, halfway along, then click to one side for the orientation.

### 4. A floor slab

1. **Slab** tool (fifth tool row, left). **Ctrl+T**: thickness **0,2**, "Do kondygnacji 0" **0** (this is the *top* of the slab). **OK**.
2. Geometry button of the control box → **rectangle** (the middle of three).
3. Click the lower left outer corner of the house, then the upper right outer corner.

### 5. The room as a zone

1. **Zone** tool (the icon like a sheet with a label, right column beside the label tool). **Ctrl+T**: "Wzn. strefy" (floor level) **0**, "Wys. strefy" (height) **3**. **OK**.
2. "Wskaż pierwszy węzeł wieloboku strefy." Click the four **inner** corners of the walls one after another, then the first one again.
3. A stamp appears with the default name "Central Heating Room" and **A: 41,25 m2**.

Check by hand: (8 − 2 × 0,25) × (6 − 2 × 0,25) = 7,5 × 5,5 = **41,25 m²**. A different figure means a corner click missed its node.

### 6. A roof

1. **Multi-pitch roof** tool ("dach wielospadowy", fifth tool row, right). **Ctrl+T**: "Do kondygnacji 0" **3** (the eaves at wall-top height). Leave "Liczba poziomów" 2 with level heights 1 and 3. **OK**.
2. Geometry button → rectangle. Click the two opposite outer corners.

### 7. A section

1. Click the **Section/elevation** tool (second-last tool row, left). On a new project the program says "Warstwa 'elewacje' jest ukryta. Pokaż ją lub wybierz inną warstwę dla tego narzędzia." (the layer is hidden): click **Pokaż warstwę** (show layer).
2. "Wskaż pierwszy węzeł linii przekrojowej." Click left of the house, level with its middle. Click again to the right of the house, then **once more on that same spot** to end the line. (Under Wine a quick double-click there did not always count.)
3. "Wskaż płaszczyznę, rzutowania elewacji, oraz opcjonalnie zasięg obserwacji." Click above the line: that is the direction you look. Markers **A/1** appear.
4. **Okna → Przekroje/elewacje → A/1 / Model** opens the section: the two cut walls are hatched, with the window and the roof behind.

### 8. The 3D model and a rendering

1. Go back to the floor plan with **Ctrl+2**. Make sure **nothing is selected** (with a selection, the 3D window shows only the selected elements) and no element is half drawn (**Delete** cancels it).
2. **Ctrl+3** opens the 3D window.
3. **Obraz → Projekcja fotoprezentacji → Fotoprezentacja ArchiCADa** renders the same view into a new picture window, "BEZ TYTUŁU/ Obrazek nr 1" (untitled, picture 1).

## The toolbox

Positions are row by row, left then right. The quoted text is the status bar's first prompt. Ctrl+T opens each tool's settings.

| Row | Left | Right |
|---|---|---|
| 1 | Arrow | Marquee |
| 2 | Wall | Column (słup) |
| 3 | Window | Door |
| 4 | Object | Lamp |
| 5 | Slab | Multi-pitch roof |
| 6 | Roof plane | |
| 7 | Dimension | Radial dimension |
| 8 | Level dimension | Elevation dimension |
| 9 | Angle dimension | Text |
| 10 | Label | Zone |
| 11 | Fill | Line |
| 12 | Circle/arc | Spline |
| 13 | Hotspot | |
| 14 | Section/elevation | Camera |
| 15 | Stair | |

There is no beam tool and no detail tool.

A tool remembers its layer. If that layer is deleted or hidden, choosing the tool opens a message: "Poprzednia warstwa tego narzędzia została usunięta. Proszę wybrać inną warstwę." (the layer was removed, choose another: **Wybierz warstwę**) or "Warstwa '…' jest ukryta..." (the layer is hidden: **Pokaż warstwę** shows it).

### Arrow and marquee

Arrow: "Puknij w element albo narysuj zaznaczający prostokąt." Marquee: "Wskaż pierwszy punkt obszaru zaznaczania." → "Określ wielkość zaznaczanego obszaru." With a marquee drawn, **Ctrl+D** stretches everything inside it and **Delete** removes the marquee.

### Wall

"Wskaż pierwszy punkt ściany." → "Określ wielkość ściany."

Control box: snap choice "+", which side of the reference line the wall is on (left / axis / right), the geometry fly-out (straight, chain, rectangle, rotated rectangle, and four curved methods), perpendicular, parallel.

"Parametry ściany": three materials (two faces and edge; the chain icon links them), layer ("Warstwa"), height, "Do aktywn. stropu" (from the active slab), "Do kondygnacji 0" and "Do zera projektu" (base from storey 0 and from project zero), outline pen, fill pen, reference line side, fill or composite structure, thickness, offset, ID. The info box shows the top and bottom elevations. After walls have been trimmed to a roof, a button here restores their height.

To change many walls at once: wall tool, Ctrl+A, Ctrl+T.

### Column

"Wskaż położenie środka słupa.": one click places it. "Parametry słupa": material, core width and depth (0,38 × 0,38), pens, veneer ("Wykończenie", 0,05), height, "Do kondygnacji 0", two ways of joining a wall, layer.

### Door and window

One click on the host wall's reference line, then one click to pick the orientation. "Parametry drzwi" / "Parametry okna": library part pop-up (default "D1 Metal" door, "W BottomHung" window) with preview, flip and next/previous buttons; surface material; how the sill line is drawn (three radio buttons); symbol pen; width, opening height, head height (follows), sill height; "Wymiary" → **Ustaw...** (dimensioning); "Węgarek" (reveal) depth and **Ustaw...**; "Odbicie" (mirror); the part's own parameters (frame sizes, panes); ID. The help names three placing methods: on the edge, with sill, with reveals.

### Object, lamp, stair

Object: "Wskaż położenie obiektu.": one click places. "Obiekt - Parametry": library part, material, symbol pens, width, depth, angle, "Odbicie", elevation, "Pokaż na:" all stories / story above / below, layer, ID, parameter list. The demo's object library holds only **Shutter**, **stair 9**, **Tree**, **Tree Tr-Big** and **Tree Tr-Small**; "Szukaj innego typu: Obiekt..." looks for others.

Lamp: "Wskaż położenie lampy." "Parametry lampy" is like the object dialog plus light colour and "Jasność" (brightness, 100). **The demo has no lamp part to choose**: the pop-up offers only "Szukaj innego typu: Lampa...".

Stair: "Bieg schodów - Parametry". The part starts as "Nic" (none). The pop-up offers **Nowy Bieg schodów...** (new flight of stairs), which starts the add-on **StairMaker 3.0** ("Program & Design by Gert Rieger", © 1992–1997 Graphisoft). Under Wine 11 its start picture stayed on screen and ignored clicks and Enter, and the program had to be closed.

### Slab

"Wskaż pierwszy węzeł stropu." Geometry: polygon (click the first node again to close), rectangle, rotated rectangle. "Parametry płyty/stropu": three materials, pen, structure, thickness, "Do kondygnacji 0" (the **top** face), "Pokaż zarys na:" (show the outline on all stories / above / below), layer, ID.

### Multi-pitch roof

"Wskaż pierwszy węzeł dachu wielospadowego." Draw the eaves polygon or rectangle; the hips are made for you. "Parametry dachu wielospadowego": "Liczba poziomów" (1 to 4 pitch breaks), the height of each level, two materials (top and eaves), pen, base elevation, outline checkboxes, layer, ID. Its default layer is "teren na elewacjach". "Kopuła" (dome) and "Sklepienie" (vault) settings also exist in the program.

### Roof plane

"Wskaż pierwszy węzeł połaci dachowej." → "Narysuj oś odniesienia połaci dachu." (two clicks: the pivot line) → "Puknij, aby wskazać kierunek wzniesienia połaci dachu." (click on the side that rises) → "Wskaż pierwszy róg połaci dachu." → the outline, ending on its first node.

"Parametry połaci dachu": three materials, pitch (in % or degrees), thickness, fill, edge cut "Pionowo" (vertical) / "Prostopadle" (square) / "Dowolne" (free), elevation of the pivot line, outline checkboxes, layer.

**Roof planes: trimming walls** (a multi-pitch roof will not do; the menu commands stay grey):

- Select the walls and the roof plane, then **Zmiany → Polecenia dla ścian i słupów → Wyrównaj ściany/słupy do dachu** (trim tops). **Wyrównaj podstawę ścian/słupów do dachu** trims bases.
- Or, with the wall tool *not* active: select the walls and Ctrl-click the plane, or select the plane and Ctrl-click a wall; add Shift for the base.
- Trimming only cuts away; it never extends a wall. Doors and windows are not cut and can stick out above the roof.

### Dimensions

- **Linear:** "Wskaż pierwszy wymiarowany węzeł." → "Wskaż kolejny punkt wymiarowania." (as many as you like) → double-click → "Wskaż pozycję linii wymiarującej."
- **Radial:** one click on an arc or circle: "R 2,00". Settings: font, position of the number, prefix "R", pens, layer.
- **Level:** one click on the plan: "±0,00".
- **Elevation:** one click gives the height of the point; meant for sections.
- **Angle:** click two edges (or draw two vectors), then the position: "90,00°".

The default dimension text is 1,30 mm, unreadable on screen at 1:100; set 3 mm.

### Text and label

Text: "Narysuj blok tekstowy stałej szerokości albo puknij podwójnie aby utworzyć blok tekstowy o zmiennej szerokości" (drag out a fixed-width block, or double-click for a free one). Double-click, type, click outside to finish. "Parametry tekstu": font, bold, italic, underline, alignment, line spacing, pen, size in mm (2,70), block angle, one of nine anchor points, layer.

Label: "Wskaż położenie strzałki etykiety." (arrow point) → end of the leader's flat part → end of the pointing part → dialog "Wpisz tekst etykiety".

**Opcje → Etykiety**: **Auto-etykiety...** (automatic labels: tick the element kinds — walls/columns, windows/doors, objects/lamps, slabs, roofs, fills; label with the ID or the internal ID; parallel, vertical, horizontal or at an angle), **Nadaj etykietę** (label now), **Usuń etykietę** (remove label).

### Zone

A zone is a room with a stamp giving its name and area. "Wskaż pierwszy węzeł wieloboku strefy." → "Wskaż następny punkt wieloboku strefy.", ending on the first node. "Parametry strefy": category list, "Numer strefy", "Nazwa", "Wzn. strefy" (floor level, −2,30 by default), "Wys. strefy" (height, 2,30), "Grubość warstw podłogi" (floor build-up), symbol pen, stamp text size, stamp parameters (show name, number, floor type, area), layer. The stamp itself is in English.

### Fill, line, circle, spline, hotspot

- **Fill:** polygon, ending on the first node. Settings: orientation, outline and fill pens, "Pokaż powierzchnię" (show the area), pattern, layer.
- **Line:** "Wskaż pierwszy węzeł linii." → "Określ wielkość linii." Geometry: single, chain (double-click ends), rectangle, rotated rectangle; arrowheads: none, start, end, both. Settings: line type, arrowhead size and shape, two pens, layer.
- **Circle/arc:** four methods: by centre (centre, point on arc, end; ending at the start angle gives a full circle); through three points; tangent to three points or edges; a chain of tangent arcs (double-click ends).
- **Spline:** click the nodes, double-click to end.
- **Hotspot:** one click places a small cross to snap to.

### Section/elevation

See step 7 of the example. The tool's layer, "elewacje", starts hidden: answer **Pokaż warstwę**. End the line by clicking its last point a second time. "Parametry przekroju/elewacji": name, ID, line type, marker size, text size and font, pens for cut elements in the section window, vertical and horizontal range ("Nieograniczony" unlimited / "Ograniczony" limited), layer. In a section window, **Wyświetlanie → Odłącz przekrój/elewację** cuts its link to the model, and **Ctrl+Y** rebuilds it from the model.

### Camera

"Wskaż położenie kamery.": clicks place cameras with their view lines on the plan; successive cameras form a path. The palette "Parametry kamery" holds: **Nowa...**, **Zmień nazwę**, **Usuń** (paths), path name ("00 Ścieżka bez nazwy"), camera number, "Poczekaj" (hold, in frames), **Wygładź ścieżkę** (smooth), camera height (30 by default: a view from high above), target height (1,7), distance, azimuth, view angle (60), roll, sun altitude and azimuth, **Ścieżka...**, **Słońce...**, **Zastosuj** (apply).

## Menu by menu

### Plik (File)

| Command | Keys | What it does |
|---|---|---|
| Nowy | Ctrl+N | new project; asks "Zachować zmiany w dokumencie rzutu … przed zamknięciem?" Tak / Nie / Poniechaj. **Nie** discards |
| Otwórz... | Ctrl+O | open a file (see "Opening files") |
| Łącz... | | merge another project into this one; where storeys differ a "match stories" dialog appears |
| Zamknij | Ctrl+W | close |
| Zachowaj, Zachowaj jako..., Zachowaj specjalnie | Ctrl+S | grey in the demo |
| Otwórz element z biblioteki... | | open a library part in the part editor; with objects selected it offers **Otwórz wszystkie** |
| Otwórz zestawienie cech | | property scripts and listings |
| Ładuj biblioteki... | | choose library folders: tree, **>>Dodaj>>**, **Usuń**, "Aktywne biblioteki", **Gotowe** |
| Ustawienia digitizera..., Włącz digitizer | | tablet set-up: origin, horizontal direction, scale distance |
| Ustawienia plotera... | | plotter set-up |
| Kreśl... | | plot: grey |
| Układ kartki... | | page set-up |
| Drukuj... | Ctrl+P | print: grey |
| Otwórz ostatnie dokumenty | | recent documents |
| Skończ | Ctrl+Q | quit |

### Zmiany (Edit)

Select first. Most commands then ask for points; the status bar leads.

| Command | Keys | Order of clicks |
|---|---|---|
| Odwołaj / Przywołaj (undo / redo) | Ctrl+Z / Ctrl+Shift+Z | the menu names the action, e.g. "Odwołaj Usuń / 0. Kondygnacja"; 60 steps by default |
| Wytnij, Kopiuj, Wklej | Ctrl+X, C, V | the start box says cutting and pasting are switched off |
| Wymaż | Delete | removes the selection; walls joined to a removed wall keep their open ends |
| Zaznacz wszystko | Ctrl+A | everything, or everything of the current tool's kind |
| Znajdź i zaznacz | | floating palette "Znajdź i zastąp": tick criteria (element type, fill, pen, line type, material, layer, elevation, name, ID, font), then **Dodaj do zaznaczenia** or **Usuń z zaznaczenia**; "Zaznaczono:N" counts |
| Segmentacja krzywych... | | break curves into straight pieces (tracing): minimum segments, close lines, breaks |
| Polecenia dla ścian i słupów | | **Przekształć w ścianę** (turn into walls), trim to roof (above), **Podziel ścianę...** (split a wall) |
| Wykończenia linii → Łuk / Ścięcie | | select two lines; give the radius (0,5) in "Ścięcie/promień łuku"; fillet or chamfer |
| Wykończenia linii → Przecięcie | | select two lines: both are extended to a corner |
| Rozciągnięcie (stretch) | Ctrl+H | reference point on an end node, then its new place |
| Podział (split) | | draw the splitting line (two clicks), then click the side that stays selected |
| Wyrównanie (trim) | | draw the trimming line with two clicks |
| Przesunięcie (move) | Ctrl+D | reference point, end point |
| Obrót (rotate) | Ctrl+E | centre, start of the arc, end of the arc |
| Odbicie lustrzane (mirror) | Ctrl+M | two points of the axis |
| Przesunięcie / Obrót / Odbicie lustrzane kopii | Ctrl+I / J / K | the same, leaving the original |
| Podniesienie... | | "Wznieś zaznaczone o:" raise by a height |
| Powielenie... | Ctrl+F | "Powielenie": drag, rotate or elevate; number of copies; vertical step; "Skokowo" (each step the given distance) or "Rozłożenie" (spread over it); then reference and end point |

**Trim or join a wall:** select wall B with the arrow, take the wall tool, Ctrl-click wall A's reference line: B is extended to A with a clean T joint. Ctrl-clicking other things with the wall tool active and walls selected can split the walls.

### Opcje (Options)

| Command | What it does |
|---|---|
| Czyść przecięcia ścian (Ctrl+U) | clean wall junctions; ticked at start |
| Opcje wyświetlania... | wall intersections, roof ridge lines, fill handles, text, drawing handles, section depth; line weights, wall and polygon fills, doors and windows on plan, zone polygons under fills |
| Przyklejanie do siatki (Ctrl+/) | snap to grid |
| Wyświetlanie siatki | show the grid |
| Stan wyjściowy i siatki... | snap to the modular or snap grid; main grid 2 × 1, auxiliary, snap step 0,05, offset, Home view, colours |
| Warstwy | **Ustawienia warstw...** (Ctrl+L), **Pokaż wszystkie warstwy**, ready combinations |
| Pióra i kolory... | the numbered pens and their colours |
| Rodzaje linii... | **Nowa...**, rename, delete; dash and gap lengths; scaled with the drawing or not |
| Rodzaje wypełnienia... | dot or vector patterns, spacing, angle, scaling; **Powiel...**, rename, delete; which elements may use each |
| Materiały... | material editor (see "Rendering") |
| Struktury warstwowe... | composite walls and slabs: skins with thickness, two pens and a "Rdzeń" (core) tick |
| Kategorie stref... | zone categories: code, name, colour |
| Kondygnacje | **Ustawienia kondygnacji...**, **Piętro wyżej**, **Piętro niżej**, **Skocz do kondygnacji...** |
| Etykiety | automatic labels (see "Text and label") |
| Preferencje | see "Preferences" |
| Modyfikuj zaznaczone elementy... | change settings of all selected elements at once |
| Parametry …... (Ctrl+T) | settings of the current tool; the name follows the tool |

### Obraz (Image)

Parametry widoku 3D... (Ctrl+1), Wybór składników widoku..., Parametry okna widoku 3D..., Parametry przekroju 3D..., Przekrój 3D, Blok, Szkielet, Ukrywanie linii, Kolorowanie, Ustawienia fotoprezentacji, Projekcja fotoprezentacji, Animacja..., Analiza nasłonecznienia... — see "The 3D window".

### Przelicz (Calculate)

Ustawienia listy komponentów..., Lista komponentów, Ustawienia listy stref..., Lista stref. The program also has an area list (Lista powierzchni) with its own settings; its items were not in the menu on an empty plan or with the sample project.

### Wyświetlanie (Display)

Przerysuj (redraw, Ctrl+R), Przebuduj rysunek (rebuild, Ctrl+Y; "Przebuduj model" in a section), Odłącz przekrój/elewację, Powiększ (Ctrl++), Zmniejsz (Ctrl+-), Przemieść (pan, Ctrl+'), Poprzedni sposób (previous zoom, Ctrl+[), Stan wyjściowy (Home, Ctrl+]), Dopasuj do okna (fit, Ctrl+;), Wielkość naturalna (actual size), Pełny ekran (full screen, F12), Ustal skalę projektu... (drawing scale, 1:100 at start).

### Okna (Windows)

**Palety**: Kształty palet... (palette shapes), Ukryj wszystkie palety, and hide the toolbox, coordinate box, control box, info box or views. Then Rzut podłogi (floor plan, Ctrl+2), Okno 3D (Ctrl+3), Lista komponentów, Lista stref, Notatki o projekcie (project notes), Przekroje/elewacje, Obrazki modelu (the pictures made so far), Raport 3D.

### Tekst (Text)

Live only in a text or script window: Format..., Znajdź i Zastąp... (Ctrl+F), Znajdź zaznaczone (Ctrl+H), Znajdź ponownie (Ctrl+G), Zastąp ponownie (Ctrl+T), Skocz do linii... (Ctrl+L), Komentarz (Ctrl+M), Usuń komentarz (Ctrl+U), Sprawdź skrypt (Ctrl+=).

### Pomoc

- **Skróty klawiaturowe ArchiCADa...** — seven picture pages of mouse and key tricks.
- **Składnia GDL...** — eight pages of GDL syntax, starting with the reserved global variables.
- **2D Kształty GDL...**, **3D Kształty GDL...** — the GDL shape commands.
- **Skrypt cech...** — property script commands.
- **ArchiCAD®...** — about box with the release number.

Close a help window with its X button.

## Storeys

**Opcje → Kondygnacje → Ustawienia kondygnacji...**, dialog "Kondygnacje": number, name, elevation ("Wzniesienie") and height (storey 0: 0,0000 and 3,5000). **Wstaw wyżej** / **Wstaw poniżej** insert a storey above or below, **Usuń piętro** deletes one; **Kopiuj z piętra**, **Wymaż z piętra**, **Wklej na piętro**, **Wytnij z piętra** move contents, with a tick box per element kind under "Kontrola wklejania". Actions queue in "Lista poleceń" and happen on **OK**. After inserting above, you are on the new, empty storey; the info box says "kondygnacja 1". **Piętro niżej** goes back.

## Layers

**Opcje → Warstwy → Ustawienia warstw...** (Ctrl+L), dialog "Warstwy...":

- Each line has a lock and an eye symbol. Select lines (**Zaz. wszystko** selects all) and press **Zablokuj** / **Odblokuj** (lock / unlock) or **Pokaż** / **Ukryj** (show / hide). A locked layer shows a closed padlock.
- **Nowa...**, **Zmień nazwę...**, **Wymaż** create, rename, delete. "Wypisz wg:" lists by name or by name extension.
- **Kombinacje warstw** (presets): click one, then **OK**, to apply it; **Dodaj** saves the present state, **Modyfikuj**, **Wymaż**. Supplied: 3D+Teren, 3D+Teren+ wszystkie meble, Dokumentacja do druku, Elektryka, Pokaż i blokuj wszystko, Pokaż i odblokuj wszystko, Pokaż wszystko, blokuj 3D, Tylko elementy 2D, Tylko elementy 3D, Tylko ściany. They are also in the Warstwy submenu.

Each tool has its own default layer (inner walls "ściany wewnętrzne", columns "ściany zewnętrzne", slabs "podłogi", lamps "lampy", roofs "teren na elewacjach", and so on).

## The 3D window

**Ctrl+3** (or Okna → Okno 3D); **Ctrl+2** returns to the plan. Ctrl+3 is ignored while an element is half drawn. **If elements are selected, only they are shown.**

**Obraz → Parametry widoku 3D... (Ctrl+1)** opens "Ustawienia aksonometrii" or "Ustawienia perspektywy"; a button switches between them.

- Parallel projection: drag the axes in the preview, or give angle and scale for X, Y, Z; "Azymut", sun azimuth and altitude; **Zapamiętaj...** keeps the view. Press and hold the small house picture for twelve ready views: other axonometry, top, isometric, cavalier, military, dimetric, side, bottom, and the last four from below.
- Perspective: "Wys. kamery" (camera height), "Wys. celu" (target height), "Odległość" (distance), "Azymut", "Kąt widz." (view angle), "Kąt obr." (roll), sun. In the little plan, Shift-click sets the viewpoint, Alt-click the target, dragging sets the direction.

**Display modes:** Kolorowanie (shaded, the default), Szkielet (wireframe), Ukrywanie linii (hidden line), Blok (quick block display).

**Obraz → Wybór składników widoku...**: all storeys or "Od kondygnacji … do …"; with a marquee, show what is inside or outside it; tick the kinds to show (columns and walls; windows and doors; objects and lamps; slabs; roofs). Check the view before relying on the storey choice: a column on storey 1 still showed after choosing storeys 0 to 0.

**Obraz → Parametry okna widoku 3D...**: hidden-line and shading method, contour quality, vector hatching in 3D, vector sun shadows (without contours, with, none), window size in pixels, line weight, background.

**Cutaway:** **Obraz → Parametry przekroju 3D...** shows front, side and top views. Click two ends of a cut line, then click the side to remove, which turns grey (Shift holds 0°/90°; double-click a line to delete it; **Usuń wszystkie przekroje** removes all; help for these). **OK**, then tick **Obraz → Przekrój 3D**. The cut stays in use, also for renderings, until the tick and the cut lines are removed.

## Rendering

**Obraz → Projekcja fotoprezentacji → Fotoprezentacja ArchiCADa** makes a picture window ("…/ Obrazek nr 1", 420 × 280 by default) with textures, sky and ground. It took under 45 seconds for the sample house. The other item is **Prezentacja OpenGL**. The picture cannot be saved or printed.

**Obraz → Ustawienia fotoprezentacji** (dialog "Parametry fotoprezentcji", so spelled), four pages:

- **Efekty:** method (simplest, better, final, best), antialiasing, reflections, fog, emission, transparency, smooth surfaces, textures; light sources sun and lamps; shadows from sun and lamps.
- **Wielkość i tło obrazu:** sky and ground colours or a background picture; size in pixels and dpi.
- **Jaskrawość i częściowa prezentacja:** brightness, over-exposure correction, render only a range of rows and columns.
- **Pamięć:** memory allowance.

**Opcje → Materiały...**: preview, name pop-up, colour, type, **Powiel...**, rename, delete; **Ekspert...** adds ambient, diffuse, specular, highlight size, transparency, emission, a 3D vector hatch and a texture (**Zmień teksturę...**).

## Sun, sun study, fly-through

**Sun** (button "Więcej o słońcu..." or "Słońce..."): sunlight and ambient colour and strength, fog, **Ustal miasto...** (city, latitude, longitude, time zone), date and time, summer time, project north.

**Sun study — Obraz → Analiza nasłonecznienia...** ("Utwórz analizę nasłonecznienia"): source 3D window or rendering; date; from sunrise to sunset or between two times; interval (30 min); frame range; result "Plik BMS programu PlayBack" or a series of bitmaps. **Pokaż** plays it in the 3D window. If vector shadows are off, it first says "Rzucanie cieni jest wyłączone." (shadow casting is off): press **Włącz rzucanie cieni**. **Zachowaj...** is grey.

**Fly-through — Obraz → Animacja...** ("Animacja"): first place cameras on the plan. Source 3D window or rendering; saved views or the camera path; key frames only or with the frames between; all frames or a range; **Pokaż** plays the flight in the 3D window, which is left showing the last view. **Zachowaj...** is grey.

The program can also make RealVR scenes and QTVR object presentations from views.

## Lists

**Przelicz → Lista komponentów** opens a text window, "Spis materiałów", storey by storey: walls and other elements with count, areas, volume, pen, layer, height, fill and thickness. **Ustawienia listy komponentów...** chooses element kinds and grouping (or element by element), labels, IDs, composite parts, wall skins, storeys and the smallest opening to deduct (0,1 m²).

**Przelicz → Lista stref** lists each zone: name, number, floor level, floor thickness, room height, area, perimeter, then its doors, windows and objects.

In the lists under Wine the letter ł appears as a box.

## Files

### What the demo writes

Nothing of yours. See the top of this guide.

### Opening files

**Plik → Otwórz...**, "Pliki rodzaju": ArchiCAD project (*.pln, *.pla), backup (*.bak), 2D lines (*.2dl), BMP, GIF, TIFF, JPEG, EMF, WMF, DXF, DWG, Wavefront OBJ. Pick the type **with the mouse**; changing it with the arrow keys does not refresh the list. A double click on a folder only selects it: then press **Otwórz**.

- **Project files:** the supplied "Przykładowy projekt\Dom przykładowy.pla" (example house, with basement, stairs, dimensions and three sections) opens. It asks for a name for the archive's library (**OK**), then, if that library exists, **Użyj biblioteki** (use it) / **Łącz obiekty** / Poniechaj. It takes about half a minute. Files saved by release 5.0 cannot be opened by older releases.
- **DXF and DWG** (needs the add-on "AutoCAD 2D IO", which is installed): an ASCII R12 DXF and a DWG of R11/R12 (AC1009) opened. Dialog "Otwórz dokument AutoCADa": translate all blocks or only inserted ones; blocks to library parts or to plain elements; "Ustaw jednostkę rysunku" (1000 mm by default: 1 DXF unit = 1 m); match colours to AutoCAD's table. Line, circle, arc and text arrive, layers and colours are kept, text takes ArchiCAD's lettering; a DWG's hatching, block, polyline and dimension arrive visibly too. **Ctrl+;** fits the result on screen.
- **BMP** opens as a picture window of its own, not on the plan.

### Libraries

Library parts (doors, windows, objects, lamps) live in library folders, chosen with **Plik → Ładuj biblioteki...**. The demo folder "DEMO - Teczka obiektów" is small.

## GDL: library parts and their scripts

GDL is ArchiCAD's language for library parts. **Plik → Otwórz element z biblioteki...** opens a part window headed with the part's name: "Typ: Obiekt", **Wymiar symbolu 2D**, **Postać 3D -> Symbol**, **Sprawdź skrypt GDL**, **Uaktywnij okno**, **Fragmenty symbolu 2D**, "Pokaż osie współrzędnych w 3D", "Aktywne punkty", **Zmienna: Nowa / Usuń**, and the parameter table (variable, type, name, value; for a tree: A "Wymiar X", B "Wymiar Y", C "Wysokość").

**Uaktywnij okno** lists the part's windows: Symbol 2D, Skrypt 2D, Pełny widok 2D, Skrypt 3D, Widok 3D, Skrypt cech (property script), Komentarz, Obrazek podglądu (preview picture).

A script that works, typed into the empty "Skrypt 2D" of the part "Tree Tr-Big":

```
CIRCLE2 0, 0, 1
LINE2 -1, -1, 1, 1
RECT2 -1, -1, 1, 1
```

`CIRCLE2 x, y, r` draws a circle, `LINE2 x1, y1, x2, y2` a line, `RECT2 x1, y1, x2, y2` a rectangle. **Ctrl+=** (Tekst → Sprawdź skrypt) answers "Skrypt GDL jest poprawny." (the script is correct), in a box oddly headed "Ostrzeżenie!" (warning). **Uaktywnij okno → Pełny widok 2D** then shows the circle, square and diagonal. The part cannot be saved.

While a part window is in front, most plan commands are grey. The full syntax is under **Pomoc → Składnia GDL...** and the two "Kształty GDL" windows.

## PlotMaker

**PlotMaker.exe** is a separate program that arranges drawings on sheets for plotting.

1. It starts with "Rozmiar arkusza" (sheet size): width 811, height 539, paper, page order, output device (plotter or printer), overlap, tiling, **Ustawienia plotera...**. **OK** gives "Arkusz Bez nazwy" (untitled sheet). The sheet window starts very small: maximise it.
2. Toolbox: arrow and drawing tools for lines, arcs and circles, spline, text, fill and hotspot, with a coordinate box.
3. **Plik → Weź rysunek...** (get a drawing), dialog "Weź Plik PlotMakera": types PlotMaker (*.pmk), plotter file (*.plt), DXF, DWG and others further down the list. For a DXF it asks the drawing unit (mm or inches), colour matching or original pen numbers, and top, front or side; then click on the sheet to put the drawing down. Its size on the sheet follows that unit: a small DXF given a unit of a few millimetres is only a speck.

Other commands: **Plik** — Nowy arkusz, Otwórz arkusz..., Zamknij, Umieść rysunek (place a drawing), Połączenia... (links), Nowy rysunek, Otwórz rysunek..., Otwórz zaznaczone, digitizer, Rozmiar arkusza..., Ustawienia plotera..., Kreśl..., Układ kartki..., Skończ. **Zmiany** — undo, Zaznacz wszystko, Znajdź i zaznacz, Łącz nakładające się linie (merge overlapping lines), Dekompozycja wypełnienia (explode fill), stretch, drag, rotate, mirror, copies, Powielenie. **Opcje** — display options, snap and show grid, origin and grids, pens, line and fill types, Preferencje, Parametry arkusza (Ctrl+T). **Wyświetlanie** — redraw, rebuild, zoom and pan, home, full screen.

Saving is grey, and plotting answers "Wersja demo nie może kreślić!".

## Add-ons

In the folder "Dodatki": 3DStudio Out, Artlantis Render Out, AutoCAD 2D IO, Camera Out, DWG 3D Out, DXF 3D Out, DateTime GDL, Lightscape Out, OpenGL Rendering Engine, QuickDraw 3D IO, RealVR Rendering, RenderMan Out, Text GDL IO, VRML 3D Out, WaveFront 2D In, WaveFront 3D IO, StairMaker. The export ones have nothing to write to in the demo.

## Preferences

**Opcje → Preferencje**; one dialog with a page pop-up.

- **Jednostki przy rysowaniu:** length unit (metre; centimetre; millimetre; feet and inches, fractional or decimal; decimal feet; inches), decimals (4), angle unit (decimal degrees; degrees, minutes, seconds; grads; radians; surveyor's).
- **Wymiarowanie:** dimension standards, units, 3 decimals, leading zero.
- **Ruchy myszki:** horizontal/vertical, fixed angle (30°), reference angle, held with Shift.
- **Strop i dach:** slab and roof outlines.
- **Obraz 3D:** when the 3D window rebuilds, progress window, 3D report.
- **Bezpieczeństwo danych:** autosave (grey), 60 undo steps, backup, integrity checking.
- **Różne:** snap distance in pixels, line drawing "Standard" or "CAD", automatic redraw, temporary folder.

## Traps

- Nothing is saved. Closing or quitting loses the work.
- A door or window goes in only when you click the wall's reference line.
- With a selection, the 3D window shows only the selection. A half-drawn element blocks Ctrl+3 and greys menu items: press Delete.
- Escape does not cancel in the plan; Delete does. Under Wine, Escape on an open menu can leave the menu bar stuck: close a menu by clicking its title again.
- The arrow clicked on empty plan starts a selection rectangle: click a second time before using a menu.
- The storey choice in "Wybór składników widoku" may have no visible effect.
- Check the number after typing it into a dialog field; the field must be selected (double-click) first.
- Wall heights in the info box are top and bottom elevations; a slab's "Do kondygnacji 0" is its top.
- A zone's default floor level is −2,30: set it.
- Obraz commands are grey while a list window is in front.
- The "C:" free-space figure in the status bar is wrong on large disks under Wine (it seems to show only the remainder above a multiple of 4 GB). When that figure happens to be under 16 MB the program refuses 3D work, saying the temporary disk needs 16 MB. Freeing or filling a little disk space, or keeping the Wine folder on another disk, cures it.
