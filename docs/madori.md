# Using Madori Windows 1.42 (まどりWindows, 間取り図 planner, Windows 3.1, 1997)

[![The plan of a one-floor house](pictures/madori.png)](https://youtu.be/tQVLnXcWNJg)

Madori Windows is a Japanese floor-plan sketcher. You do not draw lines: you pick ready-made, coloured pieces of a house (a 6-mat room, a window, a stair, a bath) from a list and set them down on a grid. It is for a first rough plan of a home, not for building drawings. Its author, 中西貴之 (Takayuki Nakanishi, NIFTY-Serve NCC02305, handle おびお), says so in the built-in help. It is shareware: two weeks' trial, then 1,000 yen.

The title bar reads `まどりWindows Ver.1.42`. After you open a file it reads `まどりWindows Ver.1.41 ： c:\NAME.MDW(comment)`.

There's a [film of drawing a little one-floor house](https://youtu.be/tQVLnXcWNJg) in it.

## What you need

- The program folder: `mdrwin.exe`, many `*_20.bmp` part pictures, `PH*.BMP` photographs, sample plans `spl000.mdw`–`spl037.mdw`, help files (`mdrw.hlv`, `roomsel.hlv`, `sw.HLV`, read by `vbhelp.exe`).
- `VBRJP200.DLL`, the **Japanese** Visual Basic 2.0 runtime, in the same folder or the Windows system folder. The help warns that a `VBRJP100.DLL` in the system folder gives a "DLL version is wrong" error.
- Windows 3.1 or later. The help names Japanese Windows 95 and NT 3.51 as tested machines.
- A Japanese locale and font, or the menus are unreadable.

## Running it today (Wine 11)

1. Make a Wine prefix and set it to Windows 3.1 (`winecfg -v win31`).
2. Copy the program folder to `C:\madori`.
3. Set two strings under `HKEY_CURRENT_USER\Software\Wine\X11 Driver`: `GrabPointer` = `N` and `Managed` = `N`.
4. Run it on an X display that has **no window manager** (a nested server such as `Xephyr :2`), from its own folder:
   `DISPLAY=:2 LANG=ja_JP.UTF-8 wine mdrwin.exe`

Under an ordinary window manager, a dialog (part selector, Save, the shareware notice) may never appear while the program waits for it: menus and buttons then seem dead. Wine's "virtual desktop" is worse. 32-bit Wine 9 opens files but crashes when the part selector is used.

Other Wine troubles, and what avoids them:

| Trouble | What to do |
|---|---|
| Crash after double-clicking a folder in the Save or Open box | Don't browse folders. In Save, type the full path, e.g. `C:\madori\PLAN1.MDW` |
| After New, the Open box lists no files; `OK` gives "path not found" and the program ends | Quit and start the program again, then open the file |
| After opening a file, part of the window stays black | Wait: some files take half a minute or more to appear. After several opens in one run, restart the program |
| Printer error, then the program may die | Save before printing |
| Japanese typed into a text box shows as □ | It is stored correctly; it reads properly on the plan and in the title bar |

## The screen

Menu bar: `ファイル(F)` File, `編集(E)` Edit, `間取り配置(R)` Place part, `各種設定(O)` Settings, `ヘルプ(H)` Help, `終了(X)` Exit.

Toolbar, left to right. Pointing at a button shows its name at the right of the bar.

| Name shown | Meaning |
|---|---|
| 間取り図新規作成 | New plan |
| 間取り図ファイル読み込み | Open |
| 間取り図をファイルに保存 | Save |
| 選択範囲をクリップボードへコピー | Copy selected area |
| 選択範囲を削除 | Delete selected parts |
| 直前の操作の取り消し | Undo |
| 間取り図印刷 | Print |
| 間取り部品配置 | Place a part (opens the selector) |

Under the toolbar at the left is the floor-area box (for example `12 畳`, 12 mats). The white area is the plan.

## Your first plan

1. Click the rightmost toolbar button (間取り部品配置). A window `セレクタ：配置するまどりを選んでください` (choose the part to place) opens.
2. Click `和　室` (Japanese room). In the list at the right click `和室６畳` (6-mat room). A preview appears at the left.
3. Click `決　定` (OK). Move the mouse to the plan: the part follows, held by its **top-left corner**. Left-click to set it down. The box now shows `6 畳`.
4. Open the selector again, choose `洋　室` (Western room), `洋室６畳`, `決定`, and click just right of the first room. The box shows `12 畳`.
5. Again: `窓・ドア`, `室内ドア` (inside door), `決定`, and click on a wall of the first room.
6. Click the Save button (or `ファイル` → `保存`). In `ファイル保存` type the full path in `ファイル名(N)`, for example `C:\PLAN1.MDW`. Click the long box under the lists, type a comment, and click `OK`.
7. A box `お知らせ` (notice) appears: click `閉じる` (close).
8. Quit: `終了`, then `はい` (yes) in the box `まどりWinを終了します`. Start the program again.
9. Click the Open button (or `ファイル` → `読み込み`), close the notice, click your file's name in the list (its comment shows below), then `OK`. The plan returns and the title bar shows its path and comment.

## Choosing parts

Open the selector with the toolbar button, `間取り配置(R)`, or a double-click on empty white paper.

In the selector: the category buttons at the top; a preview; four `回転` (rotate) buttons `▲ < > ▼`; `決定` (OK); `ｷｬﾝｾﾙ` (cancel); `ヘルプ`; the list; and, once a part is chosen, a box `解説を入力してください` (type a note). The four rotate buttons each show the part facing one way; they are not repeated turns (for the 6-mat room `▲ ▼` give it upright and `< >` sideways). For the flooring, `インターロック` (paving blocks) and `コンクリート` (concrete) parts they change the size instead.

If you click a second category without closing the selector, the new names may be added **below** the old ones: scroll down, or close and reopen the selector.

The note box starts with the part's name (for some parts it is empty). Whatever is in it is shown as a label on the part.

**Never type a comma in a note.** The plan saves, but the program cannot open it again: it says `型が一致しません` (type mismatch) and closes. Quotation marks are safe, and so are commas in the file's comment. To repair such a file, open it in a text editor (Shift-JIS) and take the extra commas out of the text after the fifth comma of that line.

### All parts

| Category button | Parts |
|---|---|
| 玄　関 (entrance) | 玄関１畳, ２畳, ３畳 |
| 和　室 (Japanese room) | 和室３畳, ４．５畳, ６畳, ８畳, １０畳, １２畳; 床の間１間 (alcove) |
| 洋　室 (Western room) | 洋室３畳, ４．５畳, ４．５畳壁なし, ６畳, ６畳壁なし, ７．５畳, ８畳, ８畳壁なし, １０畳, １２畳, １２畳壁なし, １２．５畳, １４畳, １５畳, １６畳, １７．５畳 (壁なし = without walls) |
| 廊　下 (corridor) | 廊下半間, １間, ２間, 廊下コーナー (corner) |
| 階　段 (stairs) | Ｉ型階段 (straight); コ型階段・時計回り / 反時計回り (U, clockwise / anticlockwise); Ｌ型階段・北向き / 東向き / 南向き / 西向き (L, facing N/E/S/W) |
| 窓・ドア (windows, door) | 窓１間標準型 (window, 1 ken), 窓半間標準型 (half ken), 窓１間出窓 (bay), 窓1.5間ボウウインドウ (bow), 室内ドア (inside door) |
| 収　納 (storage) | 収納１間, 収納半間, ｸﾛｰｾﾞｯﾄ１間 (closet), ｳｫｰｸｲﾝｸﾛｰｾﾞｯﾄ２畳, ３畳, ４畳Ａ (walk-in) |
| トイレ (toilet) | 洋式トイレ |
| ｷｯﾁﾝ・DK (kitchen) | ＬＤＫ１２畳Ａ, Ｂ; ＬＤＫ１６畳Ａ, Ｂ; キッチン３畳, ４畳 |
| 浴室・洗面所 (bath, washroom) | 浴室１坪, １．５坪; 洗面所１坪, １．５坪; 浴室・洗面１．５坪縦 (upright) / 横 (sideways) |
| 外構関連 (outside works) | コンクリートＡ, Ｂ; インターロックＡ, Ｂ; カーポート (carport) |
| そのほか (other) | テラス半間, １間 (terrace); 吹抜 (open to the floor below) １×１, １×1.5, １×２, 1.5×1.5, 1.5×２, ２×２ 間; 解説文 (free text) |
| 写　真 (photos) | Photographs `PH…_20.BMP`, listed by room: 玄関 (100, 101), リビング (200–204), ダイニング (300), キッチン (400–403), 和室 (500–502), 洋室 (600–605), 洗面室 (700, 702, 703), トイレ (701), 浴室 (704) |

畳 is one mat; 1 坪 is two mats; 1 間 (ken) is the long side of a mat, about 1.8 m.

### What the program does not have

- **Rooms by measurement:** there are only the fixed sizes above. No dimensions, lines or separate walls can be drawn; walls are part of each room picture.
- **Furniture:** none, apart from what is drawn inside kitchen, bath and toilet parts.
- **Storeys:** none. Draw the upper floor beside the lower one and label each with 解説文 (`1階`, `2階`), or use one file per floor. The area box adds up everything on the plan.

### Your own pictures

From the help: parts are plain bitmaps in the program folder. You can replace a `PH…_20.BMP` with your own picture under the same name (say a 20-mat room made from `014_20.BMP` or `006_20.BMP`) and place it from `写真`. The file names are fixed in the program.

## Working on the plan

**To put a part where another one already lies** (a door on the wall of a room): move the room aside, place the door, and move the room back. A click on a placed part picks that part up, and the part you hold stops following the pointer there.

| To do this | Do this |
|---|---|
| Set down the held part | Left-click |
| Drop it without placing | Right-click |
| Move a part | Left-click on it; its top-left corner jumps to the pointer; move; left-click |
| Delete one part | Pick it up, then right-click. Or double right-click it |
| Select several | Drag a rectangle on empty paper. A part is chosen if its **top-left corner** is inside |
| Move the selection | Pick up any part inside it; the others follow |
| Delete the selection | The scissors button or `編集` → `選択範囲を削除`; answer `はい` (yes) or `取消` (cancel) |
| Copy it to the clipboard | `編集` → `選択範囲をコピー(C)`, then paste in Paint or a word processor |
| Undo | `編集` → `直前の編集を破棄`; answer `はい`. One level; undo again redoes |
| Start over | `ファイル` → `新規作成`; `間取り図を破棄します` (the plan will be thrown away): `はい` |

Parts snap to the grid by themselves.

**At most 99 parts.** A 100th can be set down and is counted in the floor area, but it is not saved.

**Undo trap:** it brings back parts deleted with the scissors (selection delete). Used after placing a part, or after deleting one by right-click, it wrecked the plan: a stray `txtRoom` label and a part jumped to the top left and the rest vanished. Do not save over your file then; quit and reopen it.

**Overlapping parts:** each part gets the lowest free number, and higher numbers are drawn on top. After deleting, a new part may take an old number and slip *under* later ones. The help's recipes for a closet cut into a room:

- Closet at the top right of an 8-mat room: place the room in a spare corner first, place the closet where it belongs, then move the room into place.
- Closet at the top left: place the room where it belongs, then put the closet slightly left of the room's corner and let the grid pull it on. Clicking exactly on top picks up the room.

## Settings: 各種設定(O)

| Setting | Choices |
|---|---|
| 注釈 (notes on parts) | 表示 show, 非表示 hide |
| 延床面積 (total floor area) | 非表示 none, 畳 mats, 坪 tsubo, 平方メートル square metres |
| １間＝ … メートル | length of one ken, normally 1.8; used for square metres |

Close with `設定終了`. The settings are not stored in the plan file, and a fresh start shows notes and `畳` again.

## Files

- **Save:** `ファイル` → `保存(S)`. The only format is `.MDW`; the help says you may leave the extension off. The comment is shown in the Open box and in the title bar.
- **Open:** `ファイル` → `読み込み(O)`. One click on a name shows its comment. Sample plans `spl000.mdw`–`spl037.mdw` come with the program.
- **Export:** none. To get a picture out, copy a selection to the clipboard, or take a screenshot.
- **`MDRWIN.INI`** in the program folder is the program's own settings file.

A `.MDW` file is plain Shift-JIS text: the comment, nine number lines, then 99 lines `number, part, x, y ,NNN_,label`. `part` is the number of the picture `NNN_20.bmp` (so each facing of a room has its own number); x and y are the top-left corner in twips (15 to a screen pixel). Lines at 10000,10000 or 20000,20000 draw nothing: they are unused numbers, deleted parts (the scissors leave the picture number and note behind, with part 0), or a part that was chosen but never set down (it still counts in the floor area). After `新規作成` the unused lines read 10000,10000. Photographs are part 1000 plus the picture number (`PH100_20.BMP` is part 1100).

## Printing

`ファイル` → `印刷(P)`, or the printer button: `間取り図を印刷します` (the plan will be printed), `はい`. It goes to the Windows default printer with that printer's settings; the program has no printer set-up. With no printer you get `プリンタのエラーです`.

## Help menu

| Item | What it is |
|---|---|
| クイックリファレンス | Quick reference |
| まどりWindows の使い方 | The manual (`mdrw.hlv`) |
| バージョン情報(A) | About (may show as a black box in Wine) |
| シェアウエアについて | Shareware terms (`sw.HLV`) |
| シェアウエア登録 | Enter a registration code |

## Shareware

A box `お知らせ` appears around opening, saving and quitting (it can lie behind another box): "Since version 1.3 まどりWindows has been shareware", with the NIFTY-Serve shareware number 4204, a box `登録記号` (registration code) and `閉じる` (close). The terms: two weeks' trial; 1,000 yen per user for all 1.x versions; free for pupils up to high school using it for classwork. The code is case- and width-sensitive.

## History

Begun spring 1995; Ver. 01 October 1995; Ver. 1 May 1996; 1.3 July 1996 (block move, more parts); 1.4 February 1997 (total floor area, photo parts, double-click to open the selector). Support was in the NIFTY-Serve "マイホームと不動産フォーラム" (FMYHOME) and the program was also offered at Vector.
