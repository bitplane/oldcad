# Using KOMPAS-3D LT V8 Plus (Windows, 2006)

[![A corner shoe for a greenhouse](pictures/kompas.png)](https://youtu.be/jeNwwgVHx1M)

KOMPAS-3D is a CAD program for machine parts, by ASCON of Russia, for Windows. You build a part as a
solid, and it makes the views and the section for the sheet. LT is the small version. Parts are
`.m3d`, sheets `.cdw`, and drawings without a sheet `.frw`.

These notes are from using LT V8 Plus of 2006, in Russian, under Wine. Things that were only read
about, and not tried, are marked *(not tried)*. Commands are given as they are on the screen, with
what they mean.

There's a [film of drawing a corner shoe for a greenhouse](https://youtu.be/jeNwwgVHx1M) in it.

## Getting it

KOMPAS is still sold, so look at the maker's site for a new version first. This one is on the disc
of a magazine from August 2007,
[DiscMaster item 45568](https://discmaster.textfiles.com/browse/45568), folder
`SOFT/soft_sapr/Kompas-3D_LT_V8_Plus`. It's 38 MB packed, and 81 MB when installed.

It's free for learning and trying out, for as long as you like. It asks for no key. Its terms don't
allow paid work. Files that you make with it are yours to pass on.

LT makes one part at a time. It has no assemblies, no sheet metal, no DXF or STEP export, and
no sheets with several pages.

## The window

Файл > Создать (File > New) offers three kinds:

| Kind | Meaning |
|---|---|
| Чертеж | sheet |
| Фрагмент | drawing without a sheet |
| Деталь | part |

On the left are the buttons. The ones at the top change the set below them. The bar at the
bottom belongs to the command that is running. Type sizes there and press Tab or Enter. Its first
two buttons are the ones to know:

- the bent arrow makes the object
- STOP leaves the command

Esc leaves the command too. F9 shows everything. Letters in names of files should be Latin under
Wine. Names in Russian couldn't be saved.

## Making a part

| To do | Do |
|---|---|
| Start a sketch | click Плоскость XY (plane XY) in the tree, or a flat face, then the button Эскиз (sketch) |
| Finish it | the same button |
| Pull it up | Операции > Операция > Выдавливания (Extrude) |
| Turn it round a line | ... > Вращения (Revolve). The axis is a line in the style Осевая |
| Along a path, through several sketches | ... > Кинематическая, По сечениям |
| Cut | Операции > Вырезать > Выдавливанием, and the same four kinds |
| Rib | Операции > Ребро жесткости |

Type the height in Расстояние 1 (distance 1). The shape hangs there as a net until you press the
bent arrow. Скругление (rounding), Фаска (chamfer), Оболочка (shell) and Массив элементов
(pattern) are in the same menu. For a rounding, click the edges, type Радиус and press the bent arrow.

**Draw the side that should face you on plane XY.** The sheet calls that the front view. X
goes right and Y goes up. On plane ZX the second direction points the other way, so a hole at
20 is typed as -20 there.

For an exact outline, use Непрерывный ввод объектов (continuous input). Snap to the origin. For
each next point, double-click the field т2 at the bottom and type X, Tab, Y, Enter. An outline has to close.

A new part is steel. Right-click its name in the tree and choose Свойства детали (part
properties) for the name, colour, material and density. Измерить (Measure) is in the same menu.

We made the box shapes, cuts and roundings by hand. The other kinds were made by a script, through
the interface for programmers that comes with LT, and opened by hand.

## Changing a part

Right-click a step in the tree and choose Редактировать элемент (edit feature). The bar shows its
sizes again. Type a new one, press the bent arrow, and the steps after it are done again. A
double click on a step renames it.

## A sheet from a part

Save the part first. In a new sheet, choose Вставка > Вид с модели > Стандартные (Insert > View
from model > Standard) and pick the file. Three boxes follow the mouse. In the tab Линии (lines),
switch on Невидимые линии if you want hidden edges. Click to put them down. The title block gets the
name, the material, the mass and the scale by itself.

Each view has a dashed frame. **Double-click the frame to work in that view.** Its lines turn
blue. Drag the frame to move it.

For a section:

1. Double-click the frame of the view to cut.
2. Инструменты > Обозначения > Линия разреза (Tools > Marks > Cutting line). Click both ends,
   then the side the arrows come from.
3. The new view hangs at the mouse straight away. It can only move in line with the first one,
   until you switch off the button for the projection link in the bar.
4. Click. The cut faces are hatched, and the title А-А is written over it.

If you stopped after step 2, go on with Вставка > Вид с модели > Разрез/Сечение.

**When the part changes**, the sheet shows a cross through each view. Вид > Перестроить (View >
Rebuild) brings the views and the section up to date. **The dimensions stay as they were.** We
changed a corner from 10 to 20, and the sheet still said R10. So look through them, or put them on
last.

## Drawing on a sheet

| To draw | Инструменты (Tools) > |
|---|---|
| Lines, circles, arcs, curves, rectangles | Геометрия |
| Hatching | Штриховка, and click inside an outline |
| Straight dimension | Размеры > Линейные > Линейный размер |
| Diameter, radius, angle | Размеры > Диаметральный размер, Радиальные, Угловые |
| Surface mark | Обозначения > Шероховатость |
| Datum letter | Обозначения > База |
| Note with an arrow | Обозначения > Линия-выноска |
| Tolerance frame | Обозначения > Допуск формы |
| Text | Ввод текста |

- A dimension takes two points and a place. If they aren't level with each other, it comes out
  slanted. The buttons beside Тип (type) in the bar make it level or upright.
- Click the field Текст in the bar before you place a dimension. Its window adds a tolerance class
  (Квалитет), deviations (Отклонения), a sign, or text before and after. Each has its own box to tick,
  Включить, or it won't show.
- For hatching, click inside a closed outline and press the bent arrow. Шаг is the distance, Угол the angle.
- Datum letters count on by themselves.
- Вставка > Технические требования > Ввод writes the numbered notes above the title block.
- Вставка > Неуказанная шероховатость puts the general surface mark in the corner.
- Вставка > Основная надпись opens the title block. Type into the cells.

The names of the line styles:

| Style | Use |
|---|---|
| Основная | main |
| Тонкая | thin |
| Осевая | centre line |
| Штриховая | dashed |
| Утолщенная | thick |
| Вспомогательная | helper line |
| Для линии обрыва | break |

## Views and layers

Вставка > Вид makes a view of your own *(by script only)*, with a scale, a place and an angle. Everything
drawn in it is typed in real size. Вставка > Слой (Layer) opens a window with all views and their layers,
where you can hide, lock and colour them. Вставка > Локальная СК gives a view a second set of axes.

## Files

| Kind | Notes |
|---|---|
| `.m3d`, `.cdw`, `.frw` | V8. Newer KOMPAS should open them *(not tried)* |
| `.m3t`, `.cdt`, `.frt` | templates of the three. For a part, Сохранить как offers the type Шаблон КОМПАС-Детали (`*.m3t`). All three open with Открыть |
| DXF | opens as a new `.frw`. A line, a circle and a text came in right |
| DWG | LT can open it *(not tried)* |

LT can't write DXF or DWG.

A sheet keeps the full path of its part, so don't move the part. If it isn't there, KOMPAS asks when
you open the sheet. Заменить (Replace) lets you pick another file. Игнорировать (Ignore) opens the sheet
anyway, with all its lines. The title block also remembers the path and name of the sheet once
you've typed in it, and keeps them after Сохранить как (Save as).

## Under Wine

It runs in Wine 11. We saw three things go wrong. The 3D window needed `UseEGL=N` in Wine's X11 driver
settings, or it was painted only in part. The help window doesn't open. The small pictures inside `.m3d`
files are scrambled. The ones in sheets are fine.
