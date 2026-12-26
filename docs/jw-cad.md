# Using Jw_cad 2.22B (DOS, 1998)

[![The shadow of a garden shed on a vegetable bed](pictures/jw-cad.png)](https://youtu.be/3sOZvQ0YaUk)

Jw_cad is a free 2D drafting program from Japan, much used there for house plans. This
page is about version 2.22B for DOS, from 1998. Its drawings are `.jwc` files.

**Everything on its screen is in Japanese**, so most of this page is a list of what each
button says, what that means and what it does. The English is our own translation. Where
we weren't sure of a word, it has a *(?)*.

These notes are from running it. Things that were only read about, and not tried, are
marked *(not tried)*.

There's a [film of drawing a garden shed and the shadow it throws](https://youtu.be/3sOZvQ0YaUk) in it.

## Two mouse buttons, two kinds of click

This is the main thing to know. Whenever Jw_cad asks for a position, the bar at the top
says `(L)free (R)Read`:

| Button | What it gives |
|---|---|
| **Left** | the place under the pointer, whatever is there |
| **Right** | the nearest thing to snap to: the end of a line, a crossing, a point, or a dot of the grid |

- So use the right button for nearly every position. Left clicks land a little off.
- If there's nothing to snap to, a right click says 読取可能データ無 ("nothing to read")
  and does nothing else.
- When it asks for a line or a circle, and not a position, click it with the left button.
  The bar says `ﾏｳｽ(L)` then.
- In a list of choices in the bar, one may be marked `(L)` and one `(R)`. Those buttons,
  clicked in the drawing, pick them.

## Getting it

The archive `jwcv222b.lzh` is on
[a disc at DiscMaster](https://discmaster.textfiles.com/browse/28642), in
`dos/business/cad/jwcad`. It's an LHA archive of 880 KB.

It's free software, though not open source. The rights belong to a group called the
jw_software club. Its manual says that:

- anybody may copy and use it, without paying
- it may be passed on unchanged, with all of its files together, in any kind of archive
- books and magazines should ask first
- anyone who hands it out, or teaches with it, should include a printout of the terms,
  unless no money changes hands beyond the costs
- there's no warranty

## Starting it

It needs DOS with Japanese display drivers (DOS/V), VGA and a mouse driver. The manual asks
for 640 KB of memory, and says that EMS memory allows bigger drawings.

| Type | To |
|---|---|
| `JW_CADV` | start |
| `JW_CADV PLAN.JWC` | start with a drawing. Give the whole name with `.JWC` |
| `JW_CADV -V6a` | use 800x600 instead of 640x480 |
| `JW_CADV -L` | get eight more line types, and fills for printing |

It starts in the in/out command, the last one in the left column.

## The screen

| Where | On the screen | Meaning | What it does |
|---|---|---|---|
| Top line | changes all the time | message bar | asks for the next thing, and lists choices as `1)` `2)` `3)`. Click one or press its number |
| Top line, left end | `[ESC]` | undo | takes back the last step, **if it's shown**. Only the last: after two lines, more presses left the first one |
| Top line, right end | `[BS]前項` | back one step | Backspace |
| Top left, green | 線数, 円･文数 | number of lines, of circles and texts | move the pointer onto it for the grid and other settings, see below |
| Below that | `Get type [tab]` | take over a type | then left-click a line, and its pen, line type and layer become the current ones |
| Left | two columns of 15 | commands | see the next table |
| Under the columns | `Pen.2 ──` | pen and line type | click to choose others |
| Under that, green | `A-3` | sheet | click, then type 0 to 4 for A0 to A4 |
| Beside it | `S=1/100` | scale | click the right half, then type the 100. A click on the 1 is for drawing larger than life |
| Under that, left | empty, or a name | name of the current layer | click and type a name, up to 8 letters |
| Beside it | ｸﾞﾙｰﾌﾟ 0 | group of layers | click, and the 16 buttons below stand for groups |
| Two rows of 8 | ⓪ to Ⓕ | layers 0 to F | right-click to draw on one. Left-click hides it, and a second left click shows it for looking only |
| Left of them | ALL | all layers | *(not tried)* |
| Under them | サブ画面 表示 | small overview | shows the whole sheet, small |
| Left edge | U, D | up, down | *(not tried)* |

The bottom line, from left to right:

| On the screen | Meaning | Key |
|---|---|---|
| 電卓 | calculator | Shift-Z |
| 範囲記憶 | remember this view *(not tried)* | |
| 前倍率 | previous zoom *(?)* *(not tried)* | |
| Zoom, 表示倍率 | zoom, and how much it is now | Space, then two corners. Space twice for the whole sheet |
| 倍率指定 | zoom by a number *(not tried)* | |
| ｵﾌｾｯﾄ | offset: next position measured from a point | click it. It stays blue while on. Only switched, not used |
| HELP | help, in Japanese | End |

### The commands

Every command has a letter. **The left column uses small letters and the right column
capitals**, so `c` moves and Shift-C copies. Caps Lock has to be off.

| Row | Left column | Meaning | Key | Right column | Meaning | Key |
|---|---|---|---|---|---|---|
| 1 | 移動 | move | c | 複写 | copy | C |
| 2 | 変形 | change shape | h | ＋ | level or upright line | H |
| 3 | ハッチ | hatch | x | ／ | line at any angle | X |
| 4 | 多角形 | polygon | b | □ | box | B |
| 5 | 中心線 | centre line | f | 複線 | parallel line | F |
| 6 | 分割 | divide | t | ├─ | stretch or cut a line | T |
| 7 | 仮実点 | points, helper or real | v | ＜ | join two lines in a corner | V |
| 8 | 曲線 | curves | r | 面取 | cut or round a corner | R |
| 9 | 線変更 | change line type, pen or layer | w | ２線 | double line, for walls | W |
| 10 | 消去 | erase an area | d | 線消 | erase a line or part of it | D |
| 11 | 円線接 | touching lines and circles *(?)* | e | ○ | circle, ellipse | E |
| 12 | 図形 | figures (symbols) | n | （ | arc | N |
| 13 | 文編集 | edit text | a | 文字 | text | A |
| 14 | ｵﾌﾟｼｮﾝ | options: doors, shadows, 3D views | s | 寸法 | dimensions | S |
| 15 | 入出力 | in and out: files, printing, quit | q | 測定 | measure | Q |

### Words that come back in every command

| On the screen | Meaning |
|---|---|
| 始点指示, 終点指示 | give the start point, the end point |
| 中心点 | centre |
| 基準点 | base point, to hold it by |
| 基準線 | base line |
| 範囲 | area. 範囲確定 or 確定 is "that's all, go on" |
| 追加･除外データ指示 | click things to add or leave out |
| 実行 | do it |
| 中止 | stop |
| 終了 | end |
| 変更 | change |
| 設定 | settings |
| 角度 | angle, in degrees |
| 寸法, 間隔 | size, distance |
| 半径, 直径 | radius, diameter |
| 前回と同じ | same as last time. Right-click for that |
| 任意 | any, free |
| 反転, 回転 | mirror, turn |
| 倍率 | how many times as big |
| 線種, 線色 | line type, line colour (pen) |
| 書込 | written to, so the current layer or pen |
| お待ち下さい | please wait |

### The settings at the top left

Move the pointer onto the green counts, and they turn into this:

| On the screen | Meaning | Choices |
|---|---|---|
| 目盛 | grid of dots | off, 1/1, 1/2, 1/3, 1/4 of the spacing. Click 目盛 and press 2 to type the spacing in mm on paper |
| 軸角 | turned axes *(?)* | off, on *(not tried)* |
| 字表示, 枠表示 | show text as letters, or as a frame | click to change |

Move the pointer back into the drawing to close it, as with all these small menus.

### Pens and line types

| Pen | Colour | Line type | On the screen | Meaning |
|---|---|---|---|---|
| 1 | cyan | 1 | 実線 | solid |
| 2 | white | 2, 3, 4 | 点線 | dotted, and two kinds of dashes |
| 3 | green | 5, 6 | １点鎖 | dash and dot, short and long |
| 4 | yellow | 7, 8 | ２点鎖 | dash and two dots, short and long |
| 5 | magenta | 9 | 補助線 | helper line, for building up. It isn't printed |
| 6 | blue | | | |

With `-L`, F1 to F8 in this menu give uneven and longer line types.

## Positions and sizes

- Sizes are typed in **real** millimetres. At 1:50, type 4000 for four metres. Letter
  heights, hatch spacing and the grid are in mm on paper.
- To type positions as x,y, press `b`, `3`, `1`, then `1000,500` and Return for each corner.
  They count from the bottom left of the sheet, and are joined by lines.
- Each group of layers has a scale of its own. So a plan at 1:100 and a detail at 1:10 can
  be on one sheet. Pick the group, then click `S=1/` and type.
- When the scale is changed, real sizes stay the same, and the drawing gets bigger or
  smaller on the sheet.

## Drawing

Here `X` is a key, and "right" and "left" are clicks.

| To | Do |
|---|---|
| Line | `X`, right, right |
| Level or upright line | `H`, right, right |
| Line of a given length | `X`, `2`, type it |
| Box | `B`, right, right |
| Box of a given size | `B`, `1`, type `4000,3000` |
| Circle | `E`, right for the centre, right on the edge |
| Circle by radius | `E`, `1`, type it, right for the centre |
| Ellipse | `E`, `2`, centre, both radii as `40,20`, then Return for a level one, or `1` and the angle |
| Arc | `N`, centre, start, end. It runs anticlockwise when clicked that way |
| Arc through three points | `N`, `1`, start, end, middle |
| Half circle, half ellipse | `N`, `2`, or `N`, `3` |
| Polygon with equal sides | `b`, `2`, `2`, `2`, number of corners, `1`, angle, centre, radius |
| Parallel line | `F`, left on the line, distance, left on the side |
| Double line | `W`, `1`, both distances as `75,75`, left on the base line. Then see below |
| Middle line between two lines | `f`, left on both, then right for its two ends |
| Equal parts between two lines | `t`, `4`, left on both, number of parts |
| Line touching two circles | `e`, `1`, `1`, left on both circles, near where it should touch |
| Curves | `r`, then 1 sine, 2 parabola, 3 spline, 4 Bézier, 5 freehand, 6 arcs in a row, 7 rounded line |
| Point | `v`, right. Press `1` first to switch between helper 仮点 and real 実点 |

**Walls.** Draw centre lines. Press `W`, then left-click one, right-click where the wall
starts, move the pointer a little, right-click where it ends, and move again. When all walls
are drawn, press `h`, `2`, and left-click two corners of a box round each junction. The double
lines are cut and joined by themselves.

**Doors and windows.** `s`, `1` shows a chart of 16 kinds, drawn from above. Click one, left-click
the wall's line, right-click the place. `s`, `2` is for sections and `s`, `3` for front views
*(not tried)*.

**Hatching.** `x`, left on one side of the outline, left on the next side, `1` to let it find the
rest, `1` to finish. Click a hole between those two, or right-click a circle. Then:

| Press | On the screen | For |
|---|---|---|
| 1 | 実行 | do it |
| 3 | 角度 | angle |
| 4 | ピッチ | spacing |
| 5 | １本線, ２, ３, 目地, ﾊﾟﾀｰﾝ | next kind: single, double, triple lines, bricks *(?)*, small shapes |
| 6 | 線間隔, 寸法 | gap between the double lines, or size of the bricks |

**Text.** `A`, `1`, then the place, the words and Return. F1 to F10 choose the size, from 2 to
10 mm. Text can stand on a line at an angle with `A`, `3`. To write Japanese without a Japanese
keyboard, put it in a Shift-JIS text file, and read that in with `A`, `5`, `2`.

**Dimensions.** `S`, `1` for level ones or `2` for upright ones. Give four positions: where the short
end lines start, where the dimension line goes, and the two ends to measure. Go on with right
clicks to get a chain. `S`, `4`, `1` and a circle gives its size, left for the radius and right for the
diameter *(only the radius tried)*. `S`, `9`, `2` changes dots into arrows.

## Changing

| To | Do |
|---|---|
| Pick things in a box | click one corner, then the other. Start with the **right** button if texts should come too. The left one takes only lines and circles. End with left to add or leave out single things, or with right to go straight on, and then leave out the `1` after "pick" in this table |
| Move or copy by mouse | `c` or `C`, pick, `1`, `1`, base point, new place |
| Move or copy by a distance | `c` or `C`, pick, `1`, `2`, type `1000,500` |
| Mirror | `C`, pick, `1`, `5`, left on the mirror line |
| Turn | `C`, pick, `1`, `6`, base point, angle, new place |
| Copy to the current layer | `C`, pick, `1`, `7`, `3`, `1`, then go on. It stays that way for the next copies |
| Copy again, as far again | `3` after a copy by a distance |
| Stretch a part | `h`, `1`, box round the ends that should move, `1`, `1`, from, to |
| Stretch or cut back a line | `T`, left on the end that should move, right for where to |
| Join two lines in a corner | `V`, left on the part of each to keep |
| Erase part of a line | `D`, left on the line, right, right |
| Erase a whole line or circle | `D`, right on it |
| Erase text | `a`, `7`, right on it |
| Erase an area | `d`, box, `1`, `1`. **It can't be undone** |
| Change the pen or line type | `w`, `1`, box, `1`, then 1 line type, 2 pen, 3 both *(last step not tried)* |
| Measure | `Q`, `1` distance, `2` angle, `3` area, `4` position |

## Figures

A figure is a small drawing to use again. Placed ones become ordinary lines, so changing the
figure later doesn't change the drawing.

- Save: `n`, `1`, box, `1`, base point, `1`, a name, Return, `1`.
- Place: `n`, `2`, click it, `1`, then right for the place. Before that, `1` sets how big and `2`
  the angle.
- Start the box with the right button, or the texts stay behind. Layers for looking only aren't
  taken.
- They're `.jwk` files in the folder `ZUKEI_1_`. They keep their real size, whatever the scale.

## Shadows and 3D views

Jw_cad has no 3D model. Heights are written into a plan, and it works out the rest.

**Shadows of a building** (`s`, `5`). It starts with midwinter at 36 degrees north, from 8 to 16
o'clock. That's solar time, so at 12 the sun is due south.

1. On the plan's layer: `1`, `1`, then left on each corner and its height in metres. After a left
   click, a right click takes the last height again. Only lines on the current layer count.
2. Backspace, `4`, and left on the end of a line that points north.
3. Backspace, `5` shows the building as wires, to check the heights.
4. Pick an empty layer. `s`, `5`, `2`, `2` draws the shadow for every hour, and `1` in place of
   the last `2` for every half hour, with the half hours dashed.
5. `s`, `5`, `3`, `2` works out which places are in shadow for 2, 3 or more hours. Press a number
   for each edge that you want, then `8` and `1`.

| To | Do |
|---|---|
| Change the latitude | `s`, `5`, `2`, `4`, `3`, type it, `1`. It takes 25 to 46 degrees, and at 45 and 46 it counts from 9 to 15 o'clock *(the manual says from 41.6)* |
| Change the season | `s`, `5`, `2`, `4`, then `4` until it says 冬至 for midwinter, 春秋分 for spring and autumn, or 夏至 for midsummer. `1` |
| Give it a pitched roof | draw two boxes that share the ridge, with one height at the walls and another at the ridge's ends |
| Try another place | left-click the first building's layer until it's hidden or for looking only, or both throw shadows. Copy the building with its heights, so start the box with the right button |

A new season stays, also for the next drawing. When the program is started again it's midwinter.

We checked the shadows of a shed at 9, 12 and 15 o'clock and the 2 and 3 hour edges with our own
sums, and they agree.

**Views** (`s`, `8`):

1. `4`, then left on each corner and its top and bottom in metres, as `6,0`. Right-click further
   corners for the same heights. A circle with `9,6` becomes a cylinder.
2. Backspace, then `1` for perspective, `2` for a bird's-eye view, or `3` for isometric.
3. `3` and `4` turn it, `5` and `6` tip it. In the isometric view, `8` is the true one.
4. `1` puts the view into the drawing as flat lines, where you left-click.

A layer named `#lv3.0` is lifted by 3 metres, for an upper floor. All lines show, also those at
the back.

## Files

All are in `q`, 入出力:

| Press | On the screen | For |
|---|---|---|
| 1, 1 | 保存 | save. Then a name, five lines of notes (Return skips each), and `1` |
| 1, 2 | 読込 | open |
| 1, 3 | 合成 | add another drawing to this one |
| 1, 4 | 削除 | delete a file *(not tried)* |
| 1, 5 | ﾄﾞﾗｲﾌﾞ変更 | other drive |
| 1, 6, 1 | ＤＸＦ 保存 | save as DXF |
| 1, 6, 2 | ＤＸＦ 読込 | read a DXF |
| 1, 7 | INDEX | the last 20 drawings |
| 2, 3 | プロッタ, ﾌｧｲﾙ出力 | plot to a file. Choose `SAMPLE`, which makes HP-GL. The last name is still there, so delete it before typing a new one. Then `1`, `1`. Hidden layers aren't plotted |
| 3 | プリンタ | print on NM, PC-PR or ESC/P printers *(not tried)* |
| 4 | 自動保存 | save by itself every so many seconds *(not tried)* |
| 5 | 新規図面 | new drawing |
| 6 | 終了 | quit |

- In the file window, click a name and press `1`. Clicking it a second time opens it too. The
  newest is first. Page Up goes down the list, and Page Down goes up.
- 編集中の図面が失われます means "the drawing you're working on will be lost". Press `1` to go on.
- 上書きする means "write over it". The old file is kept as `.BAK`, if 【する】 shows in the bar.

A DXF has real sizes, but all by the scale of group 0. Parts in groups with another scale come
out too big or too small. Ellipses become short lines.

## Traps

- **After a right click that found nothing, the next letters are commands.** Typed words can
  then switch through several commands. Look at the bar before typing.
- `[ESC]` in the bar means undo, and not "leave". To leave a command, start another one.
- A click near two lines often takes the wrong one. Zoom in first.
- In the double line command, nothing happens until the pointer moves after each click.
- For distances typed straight after a number choice, the first digit can be taken as another
  choice. Wait for the question.
- Name fields keep the last name. Delete it first.
- Small text shows as an empty frame until you zoom in.
- Layer names over 8 letters are cut, and names for groups over 16.
- When adding a drawing with another scale, it keeps its size on paper, and not its real size.
- Dates after 1999 show as 126 for 2026. That does no harm.
- Extra line types from `-L` get broken names in a DXF.

## What it's good at

House plans: centre lines, walls that join by themselves, doors and windows from a chart, chains
of dimensions, and two scales on one sheet. It's quick once the keys are known, since each step
is one key and a few clicks, and right clicks make the drawing exact. Shadow studies and simple
views from a plan are rare in a free program of that time.

It has no solid fills on the screen, no linked symbols or dimensions, and no 3D model. Curves
are made of short lines. And you need this page, or some Japanese.
