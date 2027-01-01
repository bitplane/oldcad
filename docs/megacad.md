# Using MegaCAD Lt 1.5 (Windows, 1997)

[![A bush for a worn gate hinge](pictures/megacad.png)](https://youtu.be/GKwH8qj5-yE)

MegaCAD is a German 2D drafting program. This page is about MegaCAD Lt 1.5 PL for Windows
95, from 1997, in Polish. Its drawings are `.PRT` files and its symbols are `.MAC` files.

**Everything on its screen is in Polish**, so most of this page is a list of what each
button says, what that means and what it does. The English is our own translation. Where
we weren't sure, it has a *(?)*.

These notes are from running it. Things that were only read on the screen, and not tried,
are marked *(not tried)*.

There's a [film of drawing a bush for a worn gate hinge](https://youtu.be/GKwH8qj5-yE) in it.

## Four things to know first

- **The right mouse button goes back.** The left button does what the first line at the
  bottom says, after `L:`. The right one does what the second line says, after `P:`. Most
  often that's `powrót`, "back". A command goes on until you right-click.
- **It remembers how you pick positions.** The word after `MODUS` at the bottom says which
  way is on, and it stays on for the next command. If you click and nothing is drawn, or it
  says that there's no end point there, press `g` for the grid.
- **Press `k` to type a position.** Click `Łańcuchowo ON` in the box that opens, so that it
  says `OFF`. Until then the numbers count from the last point, and not from 0,0.
- **Move the mouse onto a button** and the bottom line says what it does. The tables
  with numbers are in the order of the buttons, so you can count down to the one you want.

## Getting it

It's on the CD of the Polish magazine Chip, June 1999, which is
[at DiscMaster](https://discmaster.textfiles.com/browse/23109). It's inside
`chip-cd_1999_06.zip`, in the folder `06/software/pelne/MEGACAD`, about 10 MB.

It's a full version, given away for the fifth birthday of the Polish dealer. Using it for work
needed a paid registration, and that ended in 2000. It never asked for a key or a dongle.

The licence comes as a drawing, `PRT\LICENCJA.PRT`. It's a contract with blanks for the paid
registration, and says that:

- you get the right to use the program, and don't own it
- there's no liability
- the right to use it for work has no time limit, and doesn't include help by telephone

## Starting it

Run `Wmega.Exe`. We ran it in Wine 9, on a 1024x768 screen with Polish as the language, so
that the letters come out right.

There are separate programs for other jobs:

| Program | What it does |
|---|---|
| `WMEGA.EXE` | drawing |
| `WDXF5.EXE` | drawings to DXF and back |
| `DWG\WDWG.EXE` | drawings to DWG and back |
| `PLOT\WPLOT5.EXE` | puts drawings on a sheet, for a plotter or as an HP-GL file |
| `MEGAPRT.EXE`, `FONT\WFONT.EXE` | printing *(?)*, and making letters *(?)* *(not tried)* |

## The main buttons

Left column, from the top:

| | The hint says | Meaning |
|---|---|---|
| 1 | Punkt środka łuku i dwa punkty końcowe | arc from its centre and two ends. The first end gives the radius |
| 2 | Punkt początkowy, punkt końcowy i kąt wycinka | arc from two ends and its angle *(not tried)* |
| 3 | Styczny do łuku lub linii, promień i kąt wycinka | arc that touches a line or arc, with a radius and an angle *(not tried)* |
| 4 | Trzy punkty tworzące łuk | arc through three points |
| 5 | Łuk współśrodkowy | arc round the same centre as another, larger or smaller by a distance *(not tried)* |
| 6 | Elipsa | ellipse from its centre and two half axes |
| 7 | Wycinek elipsy | part of an ellipse |
| 8 | Stawianie pojedynczego punktu | a point |
| 9 | Ustawianie standardowych atrybutów tekstu | settings for new texts |
| 10 | Wprowadzanie linii tekstu | write one line of text |
| 11 | Wprowadzanie bloku tekstowego | write several lines of text |
| 12 | Kreskowanie | hatching |
| 13 | Wymiarowanie | dimensions |
| 14 | Konfiguracja funkcji ZOOM | the zoom box |
| 15 | Gumka-myszka | the eraser. Key `c` |
| 16 | Redraw | draw the screen again. Key `r` |

Right column, from the top:

| | The hint says | Meaning |
|---|---|---|
| 1 | Pojedyncza linia | lines, one after another |
| 2 | Prostokąt | rectangle from two corners |
| 3 | Równoczesne konstruowanie dwóch linii równoległych | two parallel lines at once, such as a wall *(not tried)* |
| 4 | Linia równoległa do prostej | a line parallel to another. Click the side it should be on *(not tried)* |
| 5 | Linia styczna do dwóch okręgów | a line that touches two circles *(not tried)* |
| 6 | Konstruowanie ciągu liniowego (konturu) | an outline of lines and arcs in one piece |
| 7 | Wielokąt foremny | regular polygon, inside or round a circle |
| 8 | Krzywe Bezjera na pięć różnych sposobów | smooth curves, of five kinds |
| 9 | Okrąg: środek i promień | circle from its centre and a radius, which is the `p:` box in the bottom line *(not tried)* |
| 10 | Okrąg: środek i punkt | circle from its centre and a point on it |
| 11 | Okrąg: dwa elementy styczne i promień | circle that touches two things *(not tried)* |
| 12 | Okrąg: trzy punkty | circle through three points *(not tried)* |
| 13 | Okrąg: trzy elementy styczne | circle that touches three things *(not tried)* |
| 14 | Okrąg współśrodkowy | circle round the same centre as another *(not tried)* |

## The changing buttons

Click `EDIT` in the menu bar. Left column:

| | The hint says | Meaning |
|---|---|---|
| 1 | Dołączanie 1 | cut or lengthen one line. Click it on the part to keep, then click the line where it ends |
| 2 | Dołączanie 2 | bring two lines together in a corner. Click both on the parts to keep |
| 3 | Dołączanie 3 | click where to end first, then as many lines as you like |
| 4 | Przecięcie elementu | split a line in two. Our one try left nothing split *(?)* |
| 5 | Wycinanie między wskazanymi punktami | cut a piece out between two points you give *(not tried)* |
| 6 | Wycinanie między najbliższymi punktami | cut out the piece you click, up to the nearest crossings |
| 7 | Tworzenie obrysów liter typu TrueType | turn TrueType letters into outlines *(not tried)* |

Right column:

| | The hint says | Meaning |
|---|---|---|
| 1 | MENU GŁÓWNE | back to the main buttons. They all have this one |
| 2 | Editowanie linii tekstu | change the words of a text *(not tried)* |
| 3 | Editowanie bloku tekstowego | change a block of text *(not tried)* |
| 4 | Zmiana atrybutów tekstu | change height, angle or font *(not tried)* |
| 5 | Zmiana atrybutów elementów | change colour or line style *(not tried)* |
| 6 | Rozciąganie | **stretch** |
| 7 | Przesuwanie wraz z kopiowaniem | move and copy |
| 8 | Skalowanie | make larger or smaller |
| 9 | Odbicie lustrzane | mirror |
| 10 | Obracanie | turn, also with copies |
| 11 | Zaokrąglanie | round a corner |
| 12 | Fazowanie | cut a corner off |

## Which things?

When a command needs to know which things you mean, the left column has these. The first
one is on at the start.

| | The hint says | Meaning |
|---|---|---|
| 1 | POJEDYNCZO | one at a time |
| 2 | EKRANU | all that's on the screen |
| 3 | OKNA | a window, by two corners |
| 4 | wg GRUPY | a group |
| 5 | wg LAYER | a layer |
| 6 | wg KOLORU | a colour |
| 7 | KONTURU | an outline of joined lines *(?)* |
| 8 | CIĄGU LINII | an outline that is one object |
| 9 | POWIERZCHNI | an area. Click inside it |
| 10, 11 | UNDO, REDO | take back, do again |

The right column switches kinds of things on and off for picking: PUNKT point, LINIA line,
OKRĄG circle, ŁUK arc, TEKST text, WYMIAROWANIE dimension, KRESKOWANIE hatching, POLILINIA
outline, WSZYSTKICH all.

Right-click when all are picked. We used one at a time, windows and areas.

## Which position?

When a command asks for a position, the buttons change to these. The keys work at any time.
We mostly used `g` and `k`. The rest are from its hints.

| Key | On the screen | Meaning |
|---|---|---|
| `g` | Siatka | nearest grid point |
| `f` | Kursor | just where the pointer is |
| `k` | Klawiatura | type it |
| `e` | Koniec | end of a line or arc |
| `m` | Środek | middle of a line, or centre of a circle |
| `s` | Przecięcie | nearest crossing |
| `p` | Punkt | a point you drew before |
| `l` | Element | on a line, near the pointer |
| `b` | Styczność | where it touches a circle |
| Alt-`b` | Styczność 2 | where it touches two |
| | Kąty | at 0, 45, 90 degrees and so on |
| | Prostopadłość | at a right angle |
| | Od końca | at a distance from an end |
| | Segment | end of one piece of an outline |
| | Koniec/Środek | ends and middles together |
| | Konstrukcje | all of them together |
| | punkt odniesienia | choose where numbers count from |

The box for typing has `x-wart.` and `y-wart.`, the values. The top button changes from
`Kartezjan.`, plain x and y, to a distance with an angle. The calculator beside it works on
the number in the box *(not tried)*.

## The top bar

| On the screen | Meaning |
|---|---|
| `G:###` | group for new things |
| `L:###` | layer |
| `P:###` | pen number, 1 to 16, for a plotter |
| `W:###` | line width, 1 to 8 |
| `#────` | line style, 1 to 14. 1 is solid, 2 dashed and 4 dash-dot |
| magnifiers, arrow, `+`, `−`, `Z←` | all, window, move the view, larger, smaller, the view before |
| 15 colours | colour for new things |
| `EA` | change the colour or style of things already drawn *(not tried)* |

`###` means that each kind of thing uses its own usual setting. Lines are then dark yellow,
circles green, and texts and dimensions blue-green. Once you've picked a colour, we found no
way back to that but starting the program again.

## The menus

| Menu | On the screen | Meaning |
|---|---|---|
| Rysunek, *drawing* | Zarządzanie | manage folders and files *(not tried)* |
| | Kasowanie | **delete a file** |
| | Nowy rys. | new drawing |
| | Wczytanie | open |
| | Dołączenie | put another drawing into this one |
| | Zapisanie, Zapis. jako: | save, save as |
| | Wycinanie | save some of it as another drawing *(not tried)* |
| | Wyróżnienie | look at a drawing in one of five windows *(not tried)* |
| | Wydruk, Druk-Setup | print, printer settings |
| | KONIEC | quit |
| Makro, *symbol* | the same words | the same for symbols. Nowe makro is "new symbol" |
| | Uchwyt-punkt | handle: the point a symbol is placed by |
| | Rozciąganie | which part of a symbol stretches *(?)* *(not tried)* |
| | DB-INFO | lines of text for parts lists |
| Elementy | Tekst, Blok tekstu, Wymiary, Kreskowanie | text, block of text, dimensions, hatching |
| ZOOM | zmniejsz, powiększ | smaller, larger |
| | cały rysunek | all of the drawing. Key `a` |
| | wycinek, przesunięcie | window, move the view |
| | wyczyść, poprzedni | draw again, the view before |
| Funkcje | kasowanie | erase things |
| | Layer, Grupa | switch layers and groups on and off, and name them |
| | informacje | measure, see below |
| | parametry tekstu, edytor tekstu | text settings, text editor |
| DB | Lista elem.: do pliku | write a parts list to a file |
| Własne | | your own menu *(not tried)* |
| Siatka | | grids, paper and units |
| Setup | Zapisanie param. | save the settings |
| | Ustawienia | settings: big cross, undo steps, autosave, picking distance |
| | Tekst-korekcja | whether mirroring, turning and scaling change texts too *(?)* *(not tried)* |
| Schowek, *clipboard* | zapis pikslowy, wektorowy | copy as a picture of dots or of lines *(not tried)* |

**A trap:** if a menu entry is grey, clicking it leaves the menu open. The next letter you
press then picks an entry. `k` picks Kasowanie, "delete a file".

## Words that come back

| On the screen | Meaning |
|---|---|
| powrót | back, cancel |
| O.K.? tak / nie | is it right? yes / no |
| Jesteś pewien? | are you sure? |
| Skasować? | delete it? |
| Skala, Kąt | scale, angle |
| Odstęp, Promień | distance, radius |
| punkt start., punkt końcowy | first point, end point |
| punkt odnies. | reference point: where to take hold |
| punkt środkoa | centre point |
| 1. róg, 2. róg | first corner, second corner |
| wybrać elem., wybrać linię | pick a thing, pick a line |
| dosyć | enough |
| postaw nowy | start again elsewhere |
| Niedostępne | not available here |
| Zapisanie, Wczytanie | save, load |
| Wyłączyć | switch off *(?)* |

## Drawing

| To | Do |
|---|---|
| Draw lines | `g`, then click point after point. Right-click to start again elsewhere, and once more to leave |
| Draw a rectangle | click two corners. It becomes four single lines |
| Draw at exact places | `k`, and type x, Tab, y, Return. The box stays for the next point. Escape closes it |
| Draw a circle of a known size | right column, button 10. Give the centre, then a point that far to the right of it, with the grid or with `k` |
| Draw an outline | right column, button 6. A small box has straight pieces, arcs and `Domknąć`, which closes it |
| Draw a curve | right column, button 8. `Epsilon` says how coarse it is. It's kept as short straight pieces, so choose a small number |
| Write a text | left column, button 10. Type it, click `O.K.`, then place it |
| Choose the size of texts | left column, button 9. Wysokość height, Szerokość width as a part of the height, Odstęp gap, Kąt liter lean of the letters, Kąt tekstu angle, Odstęp linii line spacing |

Bold and italic only work with TrueType fonts, the `TT` button.

Click the text settings first, before you write. New texts and dimensions keep their own
sizes.

## Hatching

1. Click button 12 of the left column.
2. The box has patterns `TYP1` and up, `Skala` and `Kąt`. Click a pattern.
3. Click inside the area. Its edge lights up.
4. **Click the holes in it too**, one by one. If you don't, the lines go right through them.
5. Right-click, and it fills.

It looks for the nearest lines round the place you click, so a centre line across a part
stops it halfway. Hatch each half, or draw the centre lines last.

## Dimensions

Button 13 of the left column opens the box `Wymiary`. The top of it says what to measure:

| Button | What it measures |
|---|---|
| H | width |
| V | height |
| P | length along a slope |
| A | angle between two lines |
| 45° | a cut corner |
| D, with lines | diameter |
| D, with an arrow | diameter, with a pointer |
| R | radius |
| R, with an arrow | radius, with a pointer |
| S | *(?)* We didn't find out |

The rest is how it looks. Green is on:

| Button | What it does |
|---|---|
| `50` above, below or in the line | where the number goes |
| one arrow line, two in a row, two above each other | single, a chain, or all from one side |
| arrow heads | filled, hollow, open, slash, circle, bar |
| `12±0.1`, `12H7` | with a tolerance |
| `D Ø`, `R R` | writes the sign before the number |
| `EDIT PO.`, `EDIT AT.`, `EDIT DI.` | change the place, the look, or the words of one |

Click what to measure, then the two points, then where the line should go.
For a diameter with a pointer, click the circle first.

**A dimension doesn't watch the drawing:**

- If you move a line, its dimension stays where it was, with the old number.
- If you **stretch** with a window round both, the number follows.
- If you make the drawing twice as large, the numbers stay as they were. A side of 80
  still says 40.
- If you type your own words with `EDIT DI.`, they stay for good, also after stretching.

## Changing

Click a command, pick the things, right-click, then follow the bottom line.

| To | Do |
|---|---|
| Move | move, then `n` = 0. Click where to take hold, and where it goes |
| Copy | the same with `n` = 1. For more, type how many, and place each one |
| Copy round a centre | turn, with `n` = 5 for five more. Give the centre, then the angle. Return gives the same angle again |
| Mirror | mirror. `n` = 0 moves it, 1 keeps the first |
| Make something longer | stretch: two corners of a window round the end that moves, a point to take hold of, and where it goes. Dimensions and hatchings in the window follow |
| Round a corner | round, type `Promień`, click both lines. With `Łączenie ON` it cuts the ends off |
| Erase | `c`, then pick the things |
| Take back | `u`, and `U` to do it again |

- The number `n` stays for the next time. If something is copied that you wanted moved,
  that's why.
- Copies can lie exactly on top of each other. You don't see that.
- Erasing leaves gaps in the lines that crossed. Press `r`.

## Layers and groups

There are 256 of each, from 0 to 255. Everything is on one layer and in one group.

In Funkcje, Layer or Grupa opens a box with the numbers. Red ones have something on them.
Click a number to switch it off. `Lista` shows numbers and `Nazwy` shows names, which you
can type. `ON -> OFF` swaps them all. `Nazwy w pliku` keeps names in a file *(?)* *(not
tried)*.

- Return or a click elsewhere finishes a name. If you change the view first, the last name
  is lost.
- The names stay when you start a new drawing.

## Symbols

A symbol, `makro`, is a small drawing in a file of its own. It comes with files full of
them: screws, threads, buildings, electrics, pipes and steel.

To make one:

1. Makro, **Nowe makro**. Without this, the entries for symbols stay grey.
2. Draw it.
3. Makro, Uchwyt-punkt, and click the point it's placed by.
4. Makro, DB-INFO, and type lines such as `NAZWA:Peg` and `TYP:10x60`. These are for parts
   lists, and you can leave them out.
5. Makro, Zapis. jako:. Type the name **with** `.MAC`.

To place one, use Makro, Dołączenie. Type `Kąt` and `Skala` if you like, click where it
goes, and answer `tak`.

DB, `do pliku` writes a list of all the symbols, with how many there are of each. It wrote
one as text and one as a `.DBF`, but our `.DBF` was empty.

## Grids, paper and units

Siatka opens one box for all of these.

- The left grid is the dots you see, and the right one is where clicks snap to. `dx` and
  `dy` are the distances. At the start they're 20 and 5.
- `Jednostka` is the unit: Cal inch, mm, stopa foot, cm, yard, m. `Skala` asks how many
  millimetres each typed 1 stands for.
- `Dziesięt.` is how many decimals to show.
- **Choosing a paper size puts a frame with a title block into your drawing.** It's a symbol,
  and you can erase it.

Drawings are kept in millimetres, whatever the unit.

## Measuring

Funkcje, informacje has buttons for all the data of one thing, the place of a point, the
distance between two, and an area. It writes the result at the bottom, such as
`Powierzchnia: 4800.00 mm²`.

## Files

| What | How |
|---|---|
| `.PRT` | the drawing. It always saves the newest kind, which starts with `MegaCad11` |
| DXF | `WDXF5.EXE`. Rysunek has `PRT -> DXF` and `DXF -> PRT`. It asks for the drawing, then for the new file |
| DWG | `DWG\WDWG.EXE`. Choose AutoCAD 2.5, 2.6, 9, 10, 11 or 12 in its menu |
| HP-GL | `PLOT\WPLOT5.EXE`. Load a drawing, place it on the sheet, then use the button for an HPGL file |

A DXF from it has hatchings as blocks, symbols as loose shapes, curves as bent lines, and **dimensions as
loose lines and a text**. Curves lose nothing, since they were bent lines already. Reading
one back gave the same picture, but dimensions don't come back as dimensions.

**Check the numbers after going through DWG.** When we read our own DWG files back, the converter
measured every dimension again. The tolerances were gone, Ø16 had turned into R16.00, and an 80 mm
side that said 40 now said 80.00. In the DXF it still says 40. A file for AutoCAD 2.5 came back
without its dimensions.

We didn't print, since our machine had no printer.

## Traps

- A click that gives nothing: look at `MODUS`, and press `g`.
- A letter with a menu open picks from the menu.
- `###` in the top bar can't be put back for the colour.
- Clicking near a crossing picks one of the two things, and it may be the wrong one. Watch
  which one lights up.
- The editor for blocks of text can end up behind the main window, and then nothing answers.
  Leave it with its own `O.K.`.
- Some words in the bottom line are misspelt or cut short, such as `punkt środkoa`. The
  tables have them as they are on the screen.

## What it's good at

Flat drawings of machine parts: circles, tangents, trimming, hatched sections, tolerances
and symbols. It answers at once, and the bottom line always says what each mouse button will
do. Cover flanges, brackets and parts lists suit it.

It has no 3D. The sample drawings that look solid are flat lines.
