# Using MTcad 2.22 (Windows, 1998)

[![A boot wash for a dairy](pictures/mtcad.png)](https://youtu.be/YbvbGr_k_24)

MTcad is a flat (2D) drafting program from Japan, for plans and technical drawings. This
page is about version 2.22 for Windows 95 and NT, from 1998. Its drawings are `.dra` files.

**Everything on its screen is in Japanese**, so most of this page is a list of what each
menu says, what that means and what it does. The English is our own translation. Where we
weren't sure of a word, it has a *(?)*.

These notes are from running it. Things that were only read about, and not tried, are
marked *(not tried)*.

There's a [film of drawing a boot wash for a dairy](https://youtu.be/YbvbGr_k_24) in it.

## Two things to know first

**The right button opens a command's options.** Most commands start at once, with the
settings of last time. While the first question shows, click the right mouse button, and a
box with the choices opens. The menu marks these commands with a dot at the end of the
name, like `単線.`. Later in the command, the right button means "finished" or "go back".

**The snap stays as you set it.** The first buttons of the toolbar say what a click takes
hold of: any place, the end of a line, a crossing. The one pressed in counts for every
click, until you press another. `F` is any place, and lands a little off. To pick a line
or a circle, use any button but `F`.

## Getting it

The archive is `mtcw222.exe`, and copies are on discs
[at DiscMaster](https://discmaster.textfiles.com/search?q=mtcw222). It needs about 5 MB.

It's **shareware**. Its manual says that:

- anybody may try it, with every function working, for 28 days
- after that it costs 4,000 yen for each user, and a password comes by mail. We don't know
  if the author still takes payments
- it may be passed on if nothing is changed and all files are there. Except for private
  passing on without profit, the author wants to be told first
- there's no warranty

A window titled MTcadご利用にあたって comes up now and then and reminds you. 試用 means "try it",
and goes on. 登録 is for the password.

The installer is in Japanese too *(not tried)*. The manual also gives a way to do it by hand,
and that worked: make `C:\mtcw32`, `C:\mtcw32\doc` and `C:\mtcw32\temp`, unpack `MTCWE222` into
the first and `MTCWD222` into the second. The help under the `？` menu needs one more step
*(not tried)*.

## Starting it

Run `mtcw32.exe`. Windows has to be set to Japanese for programs without Unicode, and needs
Japanese fonts. Otherwise the menus are rubbish.

It starts with an empty drawing. Set these first, in this order:

1. その他, 単位等設定: 単位 is the unit (mm, cm, m) and 精度 the precision, the smallest step.
   With precision 1 in mm, everything is rounded to whole millimetres.
2. その他, 図面枠: the sheet. Choose the size (A0 to A4), 横 lying or 縦 upright, and the scale. It
   can draw the sheet's edge as a frame of four lines, at a fixed place with the corner at 0,0.

Then press Home to see the whole drawing.

## The screen

| Where | What it is |
|---|---|
| Menus | see below |
| Toolbar, 1 to 11 | snaps: `F` any place, on a line, end, crossing, crossing or middle or end, middle, square to a line, level or upright from the last point, touching a circle, centre, grid |
| Toolbar, 12 and 13 | undo, one step only. Then parallel copy |
| Toolbar, `L` and `G` with a lock | lock all layers but the current one, lock groups *(not tried)* |
| Toolbar, 全 and on | whole drawing, redraw, zoom to an area, in, out, and four arrows to move the view |
| Toolbar, right end | current colour, line type and layer. Click one to change it |
| Two lines under it | messages: the settings or the result, then what it asks for |
| Bottom line | unit, precision, scale and sheet, the layer's name, then the pointer's place: `abs` from 0,0, `rel` from the last point, and the angle |

### Colours and line types

| Number | Colour | Number | Line type | Meaning |
|---|---|---|---|---|
| 1 | blue | 1 | 実線 | solid |
| 2 | green | 2 | 点線 | dotted |
| 3 | cyan | 3 | 破線 | dashed |
| 4 | red | 4 | 一点鎖線 | dash and dot |
| 5 | magenta | 5 | 二点鎖線 | dash and two dots |
| 6 | yellow | | | |
| 7 | white | | | |
| 8 to 15 | your own | | | 色定義 in the colour list sets them *(not tried)* |

## The menus

### ﾌｧｲﾙ, file

| On the screen | Meaning | What it does |
|---|---|---|
| 図面 ▸ 新規作成 | new drawing | |
| 図面 ▸ 呼出 | open | ﾌｧｲﾙ名表示 by name, 縮小ｲﾒｰｼﾞ表示 by small pictures |
| 図面 ▸ 保存 | save as | 縮小ｲﾒｰｼﾞ無 without a small picture, 縮小ｲﾒｰｼﾞ付 with one, 上書き保存 over the old file, 自動ﾊﾞｯｸｱｯﾌﾟ automatic backup |
| ｵｰﾊﾞｰﾚｲ | overlay | shows up to 8 other drawings over this one. 表示ｵﾝ shows it, ｽﾅｯﾌﾟｵﾝ lets you snap to it, ｵﾌｾｯﾄ moves it |
| ﾘﾝｸ図 ▸ 配置 | link a drawing | see [below](#copies-parts-and-links) |
| 部品 ▸ ﾌｧｲﾙ名表示 | place a part by name | 縮小ｲﾒｰｼﾞ表示 by picture. 登録 saves a part |
| 共通部品呼出 | shared parts *(not tried)* | |
| 印刷 ▸ | print | ﾌﾟﾛｯﾀ plotter, ﾌﾟﾘﾝﾀ printer *(not tried)*, ﾚｰｻﾞｰｼｮｯﾄ Canon laser *(not tried)*. 連続 is for many files *(not tried)* |
| ﾃｷｽﾄ入力 | text file into the drawing | 配置 puts it in as texts, ﾘﾝｸ as a link to the file |
| DXF変換 ▸ | DXF | DXFIN reads, DXFOUT writes. 連続 does many files, 変換表 is the table of colours and types *(both not tried)* |
| ｶｽﾄﾏｲｽﾞ ▸ | settings | ｼｽﾃﾑ system, ﾌｧﾝｸｼｮﾝｷｰ function keys, ｺﾏﾝﾄﾞｷｰ letter keys, then plotter and printers |
| その他 ▸ | more | ﾋﾞｯﾄﾏｯﾌﾟ配置 place a picture (BMP, JPEG), 重複要素削除 delete doubles, ｺﾝﾌﾟﾚｽ pack *(not tried)*, 修理 repair *(not tried)* |
| 終了 | quit | |

### 表示, view

| On the screen | Meaning |
|---|---|
| ﾚｲﾔ一部ｵﾝ, ﾚｲﾔ一部ｵﾌ | show, hide some layers *(not tried)* |
| ﾚｲﾔ指示ｵﾌ, 指示ﾚｲﾔ以外ｵﾌ | hide the layer you click, hide all but that one *(not tried)* |
| ﾚｲﾔ全部ｵﾝ, ﾚｲﾔ全部ｵﾌ | show all, hide all |
| ﾚｲﾔｵﾝｵﾌ反転 | swap shown and hidden *(not tried)* |
| ﾚｲﾔ一覧 | list of layers: names, shown, locked, snapping |
| ﾚｲﾔｸﾞﾙｰﾌﾟ一覧 | list of layer groups |
| 鳥瞰図 | small overview window *(not tried)* |
| ｸﾞﾘｯﾄﾞ表示設定 | grid *(not tried)* |

### 線, lines

| On the screen | Meaning | What it asks |
|---|---|---|
| 単線 | line | points, right click ends. Its options add arrows, dots, a break sign, a leader or a balloon |
| 二重線 | double line, for walls | points. Width 幅, 中心 or 端 for middle or edge, 単発 or 連続 for one or a chain |
| 2円接線 | line touching two circles *(not tried)* | |
| 内外法線 | outline inside or outside another *(not tried)* | |
| 自由曲線 | curves | points, right click ends. 開ｽﾌﾟﾗｲﾝ1 bends near the points, 開ｽﾌﾟﾗｲﾝ2 goes through them, 閉ｽﾌﾟﾗｲﾝ is closed, and Rﾗｲﾝ is a line with rounded corners |
| 線分伸縮 | lengthen or trim | the line, then where to. 線分交点 in its options trims to another line |
| 線分ｶｯﾄ | cut out a piece *(not tried)* | |
| 線分連結, 突合 | join two lines, make them meet *(?)* *(not tried)* | |
| 端点変更, 頂点追加 | move an end, add a corner *(not tried)* | |
| 包絡 | clean up a junction of double lines | see [walls](#walls-and-doors) |

### 多角形, polygons, and 円/楕円, circles

| On the screen | Meaning | What it asks |
|---|---|---|
| 1点指示 | box of a typed size and angle | one point |
| 対角指示 | box | two corners |
| 正多角形 | polygon with equal sides | centre, then a corner or side |
| 円 | circle | six buttons: 半径→中心 radius then centre, 半径→2点 radius then two points, 中心→周点 centre then edge, 2周点 and 3周点 two or three points on the edge, and 点, which draws a point |
| 円弧 | arc | five buttons that name the order: 心 centre, 始 start, 弧 a place on the arc, 終 end, 半径 radius |
| 楕円 | ellipse | centre, one end, the other. きざみ角度 is the step in degrees |
| 半径, ｶｯﾄ, 円弧端点, 弧 | change the radius, cut, change the ends, change the arc *(not tried)* | |

### 文字, text

| On the screen | Meaning |
|---|---|
| 配置 | place text |
| 要素変更 | change one text, its words too |
| 範囲変更 | change all texts in an area *(not tried)* |
| 文字列分解 | split into letters *(?)* *(not tried)* |
| 整列 | line up *(not tried)* |
| ﾌｫﾝﾄ選択 | choose the fonts *(not tried)* |
| 全角=半角幅 | Latin letters as wide as Japanese ones. It's on at the start |
| 輪郭表示 | show only outlines *(not tried)* |

The box for placing has the text on top, then サイズ width and height of one letter, 角度 angle,
文字隙間 extra space between letters, 配置基準 the base point, ﾌｫﾝﾄ the font, 縦書 vertical writing
and 弧に沿う along an arc *(not tried)*.

### 測定, measuring

| On the screen | Meaning |
|---|---|
| 座標値, 2点間距離, 線長 | position, distance, length *(not tried)* |
| 寸法線 | dimension |
| 直径/半径 | diameter or radius |
| 2点角 | angle of two points *(not tried)* |
| 角度寸法線 | dimension of an angle |
| 面積 | area. Click the corners **anticlockwise, and the first one again** at the end |
| ｽﾅｯﾌﾟ集計, ｴﾘｱ集計 | add up what you click, or an area *(?)* *(not tried)* |

### 属性, attributes

| On the screen | Meaning |
|---|---|
| ｶﾚﾝﾄ属性表示, 要素属性表示 | show the current settings, or those of an object |
| ｶﾚﾝﾄ属性→要素, →範囲, →ｸﾞﾙｰﾌﾟ | give the current colour, type and layer to an object, area, group *(not tried)* |
| 要素属性→ｶﾚﾝﾄ属性 | take them over from an object *(not tried)* |
| ｸﾞﾙｰﾌﾟ化, ｸﾞﾙｰﾌﾟ解除 | group, ungroup *(second not tried)* |
| 属性一括変更 | change many at once *(not tried)* |

### ｺﾋﾟｰ copy, 移動 move, 削除 delete

| On the screen | Meaning |
|---|---|
| 要素 | one object *(not tried)* |
| 平行 | parallel, at a typed distance, several at once (copy) |
| 等分割 | divide equally *(not tried)* |
| 範囲 | everything in an area. The options have ﾉｰﾏﾙ plain, 回転 turned, ﾐﾗｰ mirrored, ｽｹｰﾙ, 角度 and 回数 how many |
| ｸﾞﾙｰﾌﾟ | a group *(not tried)* |
| ﾜｰﾌﾟｺﾋﾟｰ | copy from another drawing *(not tried)* |
| ｸﾘｯﾌﾟﾎﾞｰﾄﾞｺﾋﾟｰ, ﾚｲﾔｺﾋﾟｰ | to the clipboard, to another layer *(not tried)* |
| ｽﾄﾚｯﾁ | stretch, in the move menu |
| ﾘﾆｱ削除, 多角形削除, 円内削除 | delete what a line crosses, what's in a polygon, in a circle *(?)* *(not tried)* |

In every command for areas there are three ways to choose: 完全包含 what's inside as a whole,
部分包含 what's partly inside too, 切取り cut at the edge. After that, Shift and a click adds or
leaves out single objects *(not tried)*.

### ﾊﾟﾀｰﾝ patterns, and その他 more

| On the screen | Meaning |
|---|---|
| ﾊｯﾁﾝｸﾞ | hatch, with single, crossed or double lines |
| ﾊｯﾁﾝｸﾞ2 | hatch that finds outlines and holes in an area |
| ﾀｲﾘﾝｸﾞ | tile with a part *(not tried)* |
| 分身生成 | live copies of a group, see below |
| 実体更新 | update the copies after the original was changed |
| 範囲ｽｹｰﾙ, ｸﾞﾙｰﾌﾟｽｹｰﾙ, 中心固定ｽｹｰﾙ | make an area or group larger, or round a centre *(not tried)* |
| 面取, 角丸め | cut a corner, round a corner. 伸縮 in the options trims the lines |
| 図面枠 | sheet, scale and frame |
| 単位等設定 | unit and precision |
| ドア | doors |
| ｵﾌﾟｼｮﾝｺﾏﾝﾄﾞ | extra commands: many lines at once, sine, spiral, parabola, isometric view *(not tried)* |

### Words that come back

| On the screen | Meaning |
|---|---|
| 始点, 終点 | start point, end point |
| 中心 | centre |
| 基準点 | base point |
| 配置点 | where to put it |
| 範囲1, 範囲2 | first and second corner of an area |
| 線分選択 | choose a line |
| 方向指示 | click the side |
| 幅, 高さ, 距離, 半径 | width, height, distance, radius |
| 角度, 縮尺 | angle, scale of the sheet |
| しない, する | no, yes |
| 左下, 中中, 右上 | left bottom, middle, right top |
| キャンセル | cancel |

## Positions

While a command asks for a point, press one of these. A small box opens.

| Press | Then type |
|---|---|
| `*` | `4000,3000`, counted from 0,0 |
| Space | `1500,0`, counted from the last point |
| `/` | `2500,30`, a length and an angle in degrees |

- Sums work too, such as `(150+333)*8` *(not tried)*.
- Sizes are the **real** ones, in the unit of the drawing. The scale only says how it fits the
  sheet. That goes for letters too: at 1:100, text of 300 is 3 mm high on paper.
- Clicks land between the pixels, up to 2 cm off when a whole A4 sheet at 1:50 is on the screen. Type positions that matter.

## Keys

| Key | What it does |
|---|---|
| Home, Delete | whole drawing, redraw |
| Page Up, Page Down, arrows | zoom, move the view |
| Insert, or Shift and left button | zoom to an area |
| Esc | leave the command or box |
| F12 or `q` | undo |
| F1 to F11 | the snaps: any, on a line, end, crossing, crossing or middle or end, middle, square, level or upright, centre, touching, grid. F2 did nothing for us, the button did |
| `r` `e` `a` | colour, line type, layer |
| `l` `:` `h` | line, arc *(?)*, text |
| `n` `m` `d` | measure, move, delete *(?)* |
| `x` | last command again |

The letter keys are from its key list, and only a few were tried.

## Walls and doors

1. 線, 二重線, right click. Choose 両端指示, 中心, 連続, and type the width at 幅. OK.
2. Give the corners of the building, the first one again at the end, then a right click.
3. **The first corner stays open.** Choose 包絡, right click, choose Ｌ字 and tick 対角指示. Click
   inside the room near the corner, then outside it.
4. For inner walls, tick 包絡 in the 二重線 box. It then draws single walls, which have to start and
   end on other lines, so use the snaps "on a line" and "square to". The walls they meet are
   opened by themselves. If you give a point off a line, nothing is drawn, and nothing tells you.
5. その他, ドア, right click for the width and kind: 片開 single, 両開 double, 引違 sliding. Click the
   middle of the door, then the wall's face on the side it opens to, then the other face. The
   wall is cut by itself. There's no command for windows.

## Dimensions

測定, 寸法線, right click for the choices, among them:

| On the screen | Meaning |
|---|---|
| ﾓｰﾄﾞ: 単発, 連続, 修正 | single, chain, correct *(last not tried)* |
| 方向: 縦横, 斜め, 全て | level or upright, sloping, all *(last not tried)* |
| 補助線: 無し, 飛出無, 飛出有 | end lines: none, up to the dimension line, a little past it |
| 端末: 丸, 矢, 無 | ends: dot, arrow, nothing |
| 寸法値向き: 常時水平, 寸法線平行 | number always level, or along the line |
| 寸法値位置: 寸法線上, 寸法線中 | number above the line, or in it |
| 文字寸法, 小数桁数, ｶﾝﾏ | letter size, decimals, comma in thousands |

Give both points, then where the line goes. In a chain, every further point adds one. The
number is a plain text, so it **doesn't change** when the drawing is stretched.

## Copies, parts and links

| | What it is | Follows changes |
|---|---|---|
| ｺﾋﾟｰ | plain copy | no |
| 部品 | part, a file of its own (`.par`). Placed with scale and angle, as one group | no |
| 分身 | live copies of a group in the same drawing, in rows and columns, turned if you like | yes, after 実体更新 |
| ﾘﾝｸ図 | another drawing, shown in this one with scale and angle | yes, when this one is opened |
| ｵｰﾊﾞｰﾚｲ | another drawing shown over this one | yes, by the manual |

- For a live copy, group the objects first with 属性, ｸﾞﾙｰﾌﾟ化.
- **After changing the original, use ﾊﾟﾀｰﾝ, 実体更新.** Pick one of the copies with the snap "on a line", near
  its corner, then draw an area round the original. All its copies change at once. Until then, the changed
  lines are missing in them.
- Tick ｸﾞﾙｰﾌﾟ解除しない ("don't ungroup") when you stretch the original. Changing a circle's radius
  took it out of the group.
- One live copy can be moved by itself. Its shapes can't be changed, and a new colour did nothing.
- **Don't delete the original.** Its copies vanish without a word, but stay in the file.
- A linked drawing that's missing shows as a crossed red box with みつからない ("can't be found").
- If a linked drawing grows to the left or down, it isn't moved to make room. What was there stays in
  its place.
- 縮尺調整 in the link box fits different scales: a 1:50 drawing shows twice as large in a 1:100 one,
  so it has the right size **on paper**. The tick counts for all links on the screen, isn't
  saved, and is on again at the next start.

## Layers

There are 256, from 0 to 255. Click the number at the right end of the toolbar to change it. In
ﾚｲﾔ一覧 they get names, and can be hidden, locked, or shown without snapping. Up to 30 groups of layers
can be switched together in ﾚｲﾔｸﾞﾙｰﾌﾟ一覧.

**Better not draw on layer 255.** Nothing stops you, but the program puts the helper lines of ellipses
and curves there, and switches it off.

## Files

| Kind | What it is |
|---|---|
| `.dra`, `.BAK` | drawing, and the one before |
| `.par` | part |
| `.dxf` | both ways |
| `.plw` | HP-GL plot, when the plotter's output is set to a file, as it is at the start. It's written to `C:\mtcw32` |
| `mtcwbkup.dra` | automatic backup every 30 minutes, in `C:\mtcw32` |

What gets lost on the way to DXF: layer names, groups, linked pictures and linked texts. Dimensions,
curves and copies come out as plain lines and texts. Hidden layers aren't written, and overlays are.

## Traps

- **Undo goes back one step only.**
- **A linked drawing that was turned comes out unturned in DXF.** Copies in the same drawing are fine.
- After reading a DXF, the drawing has its name. So saving over `plan.dra` is one key away if you
  read in `plan.dxf`.
- In ﾚｲﾔｸﾞﾙｰﾌﾟ一覧, OK with no group switched on hides everything. ﾚｲﾔ全部ｵﾝ brings it back.
- A picture linked into a drawing is looked for in the folder used last. If it shows as a red box
  with 読めない ("can't be read"), open the drawing again.
- Mirroring doesn't mirror text. The base point moves to the other side, and the text still runs to
  the right from there, often over the lines.
- 縦書 turns the letters, not the line. For writing that runs down, set the angle to 270 too.
- Its settings stay for the next time: arrows for lines, vertical writing, the sheet.
- An ellipse came out with only 12 sides. The step in its options didn't change that for us.
- It crashed once, when we opened the plotter's settings or the DXF table's just after. Save before you change settings.

## What it's good at

Everything can be typed, and everything has options one right click away. Walls and doors are quick,
overlays and live copies are more than most small programs have, and its manual even prints the layout
of its files. For English readers the Japanese is the only real hurdle. The plan of a garden shed, with
two doors and three dimensions, took about 60 steps.

It's weaker at round things, since ellipses and curves are short lines. Dimensions don't follow, there
are no windows, and undo is short.
