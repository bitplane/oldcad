# Using AI-CAD 1.13 (ＡＩ－ＣＡＤ（測量）, PC-98 DOS land-survey program, 1995)

[![Survey points of an old mill ring](pictures/ai-cad.png)](https://youtu.be/WPqykDoY0tM)

AI-CAD (ＡＩ－ＣＡＤ（測量）Ver1.13) is a free Japanese surveying calculator for the NEC PC-98 under MS-DOS. You keep a list of surveyed points (number, name, X, Y, height), see them plotted, compute new points (intersections, circles, perpendiculars, traverses), and save the list to disk. It is not a drawing program: it has no lines, layers or text of its own.

Its author, as the manual signs it, is **妹尾 氏房** (NIFTY-Serve QZB13524). The manual (`ai.doc`, Japanese, Shift-JIS) calls it free software that may be freely used and redistributed, without warranty. The manual's title is ＡＩ－ＣＡＤ取り扱い説明書 and its date is May 1995. The author offered a fuller manual by FAX only.

In this page, "**manual**" means the fact comes from `ai.doc`, and "**program text**" means it is taken from the messages and labels inside the program. Everything else is how the program behaves.

There's a [film of drawing an old mill ring](https://youtu.be/WPqykDoY0tM) in it.

## Contents of the program
| File | What it is |
|---|---|
| `ai.bat` | start the program (it runs `aicad`) |
| `aicad.exe` | main menu, point entry, list, files |
| `ai2.exe`, `ai21.exe`, `ai22.exe`, `ai24.exe` | traverse calculations |
| `ai3.exe` | coordinate calculations |
| `ai4.exe`, `ai43.exe`, `ai44.exe`, `ai44u.exe` | auxiliary functions (PE-CAD export, instrument import) |
| `ai5.exe` | route calculations (unfinished) |
| `aid.bat` | the goodbye message |
| `drive.dat`, `file.dat`, `sp.dat`, `xyz.dat` | settings and working state (see Files) |
| `ai.doc` | the manual |

Start it with `ai.bat`. Menu programs such as EOSystem are not supported; the manual says a reboot-style launcher works.

## Running it today (DOSBox-X in PC-98 mode)
This was done with DOSBox-X 2026.01.02. On a real PC-98 none of the workarounds should be needed.

You need: the unpacked program, a PC-98 mouse driver (`mouse.com` from NEC MS-DOS or from another PC-98 package), and two things you make yourself, `f.map` and `setkeys.com` (both below).

1. **Set the drive.** `drive.dat` is shipped as `D:`. Make it say `C:` (one line, ending CR LF), or the file screen answers ディスク異常 ("disk error").
2. **Configuration** (`pc98.conf`; put the full path to your `f.map`):
```
[sdl]
autolock=true
usescancodes=false
mapperfile=/full/path/f.map
[dosbox]
machine=pc98
memsize=8
[pc98]
pc-98 bus mouse=true
[cpu]
cputype=486
cycles=fixed 30000
[dos]
ems=true
xms=true
files=40
```
3. **Start.** `dosbox-x -conf pc98.conf`, then at the DOS prompt:
```
mount c /path/to/aicad
c:
mouse
setkeys
ai
```
Click once inside the window to capture the mouse.

**Why the two helpers.** In this DOSBox-X the host's F1–F10 never reach the PC-98, and AI-CAD also expects its own key codes, which it writes into a table of NEC's MS-DOS that DOSBox-X does not have. `f.map` puts the PC-98 keys f.1–f.10 on the numeric keypad; `setkeys.com` gives them the codes the program reads. So **press keypad 1–9 for f.1–f.9 and keypad 0 for f.10**. Type digits with the main number row.

### f.map
A complete DOSBox-X mapper file (the numbers are SDL scancodes). Save it exactly:
```
key_a "key 4"
key_b "key 5"
key_c "key 6"
key_d "key 7"
key_e "key 8"
key_f "key 9"
key_g "key 10"
key_h "key 11"
key_i "key 12"
key_j "key 13"
key_k "key 14"
key_l "key 15"
key_m "key 16"
key_n "key 17"
key_o "key 18"
key_p "key 19"
key_q "key 20"
key_r "key 21"
key_s "key 22"
key_t "key 23"
key_u "key 24"
key_v "key 25"
key_w "key 26"
key_x "key 27"
key_y "key 28"
key_z "key 29"
key_1 "key 30"
key_2 "key 31"
key_3 "key 32"
key_4 "key 33"
key_5 "key 34"
key_6 "key 35"
key_7 "key 36"
key_8 "key 37"
key_9 "key 38"
key_0 "key 39"
key_enter "key 40"
key_esc "key 41"
key_bspace "key 42"
key_tab "key 43"
key_space "key 44"
key_minus "key 45"
key_equals "key 46"
key_lbracket "key 47"
key_rbracket "key 48"
key_backslash "key 49"
key_semicolon "key 51"
key_quote "key 52"
key_grave "key 53"
key_comma "key 54"
key_period "key 55"
key_slash "key 56"
key_capslock "key 57"
key_insert "key 73"
key_home "key 74"
key_pageup "key 75"
key_delete "key 76"
key_end "key 77"
key_pagedown "key 78"
key_right "key 79"
key_left "key 80"
key_down "key 81"
key_up "key 82"
key_kp_divide "key 84"
key_kp_multiply "key 85"
key_kp_minus "key 86"
key_kp_plus "key 87"
key_kp_enter "key 88"
key_kp_period "key 99"
key_lctrl "key 224"
key_lshift "key 225"
key_lalt "key 226"
key_rctrl "key 228"
key_rshift "key 229"
key_ralt "key 230"
key_f1 "key 89"
key_f2 "key 90"
key_f3 "key 91"
key_f4 "key 92"
key_f5 "key 93"
key_f6 "key 94"
key_f7 "key 95"
key_f8 "key 96"
key_f9 "key 97"
key_f10 "key 98"
```

### setkeys.asm
Assemble with `nasm -f bin -o setkeys.com setkeys.asm`:
```
; SETKEYS.COM - set the PC-98 key strings that AI-CAD 1.13 reads, with INT DCh CL=0Dh:
;   f.1..f.10 (AX=1..10) and Shift+f.1..f.10 (AX=11..20) = 1Fh '1'..':'
;   ROLL UP, ROLL DOWN, INS, DEL, up, left, right, down, HOME CLR, HELP, Shift+HOME (AX=21..31) = 1Eh '1'..';'
; AI-CAD writes these itself into PC-98 MS-DOS's own key table, which DOSBox-X does not have.
bits 16
org 100h
        mov bl,1
n:      mov al,bl; f.n and shift f.n
        dec al
        xor ah,ah
        mov cl,10
        div cl; ah = 0..9
        add ah,'1'
        mov byte [buf],1Fh
        cmp bl,20
        jbe s
        mov ah,bl
        sub ah,21
        add ah,'1'
        mov byte [buf],1Eh
s:      mov [buf+1],ah
        mov al,bl
        xor ah,ah
        mov cl,0Dh
        mov dx,buf
        push bx
        int 0DCh
        pop bx
        inc bl
        cmp bl,31
        jbe n
        int 20h
buf:    times 32 db 0
```

### DOSBox-X quirk: menus that drop to `C:\>`
トラバース計算, 座標計算 and 補助機能 are separate programs. AI-CAD starts them by typing their names into the keyboard buffer and exiting. In DOSBox-X this works for the first change after `ai`, but later changes can stop at `C:\>` with the old picture still on screen and the clock stopped. Type the name yourself and press Return (if stray characters are on the line, press Return first): `aicad` (main menu), `ai2` (traverse menu), `ai21` / `ai22` / `ai24` (radial, open, 3-D traverse), `ai3` (coordinate calculation), `ai4` (auxiliary), `ai43` (PE-CAD). The points stay loaded.

Also in DOSBox-X: after you come back from one calculation to the 座標計算 menu, clicking another item may do nothing. Press f.10 to leave and type `ai3` again.

## First job: register a square, save it, find the centre of a circle
The job: four corners of a 100 m square, saved, reloaded, and the circle through three corners.

1. Start as above. The screen shows ＭＥＮＵ, and 座標点数 (number of points) 0.
2. Click **座標 登録・修正**. The panel is titled 座標登録修正 and 点番号 (point number) offers 1.
3. Press Return. Type `P1` Return (点名, name), `100` Return (X), `100` Return (Y), Return (Z, height, may be left alone).
4. The program goes straight on to the name of point 2. Type `P2`, `200`, `100`, Return. Then `P3`, `200`, `200`, Return. Then `P4`, `100`, `200`, Return (each value followed by Return). Four points appear: X runs up the screen, Y to the right.
5. Press **↑** to go back to 点番号, then **f.10** (ＭＥＮＵ).
6. Click **ファイル 処理**, press **f.5** (登録, save). Delete any old name in the box with BackSpace (8 times is enough), type `SQUARE`, Return. The header now says File[SQUARE].
7. Click **終了**. A 確認 box says 終了します and the pointer jumps onto **実行**; click it (a click held a moment can already have confirmed). Start the program again. It comes up empty.
8. Click **ファイル 処理**, press **f.6** (読込, load), move to SQUARE with the arrow keys, Return. 座標点数 is 4 again.
9. Click **座標 計算**, then **３点円の中心・半径**. Type `P1` Return, `P2` Return, `P3` Return. The circle is drawn; 中心 (centre) shows X= 150.000, Y= 150.000, 半径 (radius) R= 70.711.
10. The cursor is in the name box of the new point, number 5. Type `O1` Return to register it (Return alone would discard it).
11. Press **f.10** to leave the calculations (in DOSBox-X type `aicad` at the prompt). Save again with ファイル 処理 → f.5, here as `CIRCLE`.

## The screen
* Top: title and version, 座標点数 (point count), File[name], clock. The version shown is 1.13 or 1.12 depending on which of the program files is running.
* Left: the plot. Points are small circles with names; the point you are on is red. X is up (north), Y to the right (east), as usual in Japanese surveying. While you move the mouse in entry and calculation screens its coordinates show at the top right.
* Right: the menu or form. Under it: ← ↑ ↓ →, **中止** (cancel), **実行** (execute).
* Bottom: ten labels for f.1–f.10. You can press the key or click the label.

Choose menu items and buttons by clicking them. Type values and end with Return. In boxes that ask for a point, type its **name**, not its number: `1` gets その点名はありません / 再入力してください ("no point of that name, enter again"); click 確認 or press Return. The manual says a point can also be chosen by number, name or mouse.

## ＭＥＮＵ (main menu)
| Item | Meaning |
|---|---|
| 座標 登録・修正 | register and correct points |
| トラバース 計算 | traverse calculations |
| 座標 計算 | coordinate calculations |
| 補助 機能 | auxiliary functions |
| 路線 計算 | route calculations; greyed out (開発中, under development) |
| ファイル 処理 | files |
| 終了 | quit |

f.10 in the main menu also opens the quit box.

## 座標 登録・修正 (register and correct points)
Fields: 点番号 (number), 点名 (name, up to 12 characters), X=, Y=, Z= (標高, height, optional).

* The lowest free number is offered. Return accepts it; typing an existing number selects that point and shows its values.
* Return in a field keeps what is shown; typing a new number replaces it. After Z the point is plotted and you are asked for the next one.
* **To correct a point**, type its number, press Return past the fields you keep, type the new values.
* **↑ / ↓** (keys or on-screen buttons) step through the points at 点番号. ↑ in the name field goes back to 点番号.

| Key | Label | Does |
|---|---|---|
| f.1–f.5 | 2倍 4倍 8倍 16倍 32倍 | magnify, centred on where the mouse pointer is; put the pointer there and press the key |
| f.6 | 全体 | show all points again |
| f.7 | 一覧 | the coordinate list |
| f.8 | 挿入 | insert a point before the one shown |
| f.9 | 削除 | delete the point shown |
| f.10 | ＭＥＮＵ | main menu |

**Insert (f.8).** Go to the point the new one should precede, press f.8, Return to accept the number, then enter name, X, Y, Z. Later points move up by one. **Trap:** the new name box is filled with `------------` and what you type is put in front of the dashes, so the point is stored as, for example, `M1----------`. To use that point in a calculation you must type the dashes too. Deleting the point and re-registering it at the end of the list avoids this.

**Delete (f.9).** A 確認 (confirm) box says 削除します ("will delete"): 実行 or Return deletes, 中止 cancels. Later points move down to close the gap. The deleted point's label stays on the plot until it is redrawn.

## 一覧: 座標一覧表 (coordinate list) and printing
f.7 in point registration shows ten points a page: No, Name, X, Y, Z (three decimals). Buttons: **印刷** (print), **戻る** (back), **↓ ↑** (pages; the arrow keys work too).

Printing choice: rows in black are printed, rows in white are not. Unused numbers are white. Clicking a point's name switches that row between black and white; clicking the top line switches the whole page. A row can also be white after an insert moved a point to a number that had none; loading the file again makes all used rows black.

Printing goes to the printer through the PC-98 printer BIOS (INT 1Ah), for NEC PC-PR style printers, not to a DOS file or `PRN` device. DOSBox-X has no such printer, so there the 印刷 button stays down and nothing comes out; save the `.XYZ` file and print that instead.

## ファイル 処理 (files)
The screen opens with ドライブ変更 (change drive: a drive letter box), ディスク残量 (free space) and a pie chart. Letters typed now change the drive; a wrong one gives ディスク異常, then type `C` Return.

| Key | Label | Does |
|---|---|---|
| f.1 | ﾄﾞﾗｲﾌﾞ | change drive |
| f.5 | 登録 | save: データの登録; type a name of up to 8 characters; existing files are listed below in name order |
| f.6 | 読込 | load: データの読込; arrows choose, Return loads and returns to the menu |
| f.8 | 削除 | delete a file: データの削除; arrows choose, Return, then confirm 削除します |
| f.10 | ＭＥＮＵ | main menu |

* In the 登録 box the current name is already there and **typing is added to it** (TEST plus SURVEY1 gives TESTSUR1). Erase it with BackSpace first. Return saves at once.
* For an existing name the program text asks 同名ファイルがあります / 上書します ("a file of this name exists / overwrite").
* Other messages: ファイルがありません (no files), ディスクがはいっていません (no disk), ライトプロテクトされています (write-protected).
* Nothing is loaded at start-up, although the header may show the last file name with 座標点数 0.

## トラバース 計算 (traverse calculations)
| Item | Meaning | Program to type in DOSBox-X | Observations saved as |
|---|---|---|---|
| 放射トラバース | radial (side shots): all from one station | `ai21` | `NAME.2DH` |
| 開放トラバース | open traverse: the station moves to each new point | `ai22` | `NAME.2DK` |
| 閉合・結合トラバース | closed / link traverse: **greyed out** in this version | | |
| 放射三次元トラバース | radial traverse with heights | `ai24` | `NAME.3D` |
| 逆 計算（半径指定）, 逆 計算（点指定） | inverse calculations | | |
| 後方交会法 | resection | | |

f.10 ＭＥＮＵ goes back to the main menu.

### How the three traverses work
Register the station and the backsight point first (座標 登録・修正). Then the prompts are, each ending in Return:

1. 器械点 (station): a point **name**.
2. 器械高 (instrument height; 3-D only).
3. 後視点 (backsight): a point name.
4. For each sight: 点名 (new name), 水平角, 距離 (horizontal distance), and in 3-D also 比高 (height difference, + up) and 目標高 (target height).

* **水平角** is clockwise from the backsight, typed as degrees.minutes-seconds: `270.0010` is 270°0'10", `45.3000` is 45°30'.
* After the last value of a sight the next one starts (NO. counts them). In the open traverse 器械点 becomes the new point and 後視点 the old station.
* The X= Y= shown while you type a new sight belong to the **station**. Press **↑** to step back to earlier sights and see their computed points (three decimals), ↓ to come forward.
* **Nothing enters the coordinate list by itself.** f.7 登録 opens 総合座標登録; 登録開始番号 NO. offers the first free number; then 登録 (f.5). In the open traverse Return alone registers.
* f.8 ﾌｧｲﾙ opens a file screen for the observations: f.5 登録 (save), f.6 読込 (load), f.8 削除 (delete), f.10 戻る (back). Saving leaves you on this screen. Loading brings the sights back, also after a restart.
* f.9 印刷 prints the calculation sheet (no printer in DOSBox-X). f.1–f.6 zoom.
* When a traverse has been entered or registered, 器械点 and 後視点 are offered again. Press Return to keep them: **typing is added in front** of the old name and gives その点名はありません. To start an unrelated traverse, restart the program.
* There is no closure check or adjustment. Compare the last point with the known one yourself.

### Worked example: open traverse round a square
Register `P1` (100, 100) and `P4` (100, 200). Choose 開放トラバース, type `P1` (器械点), `P4` (後視点; the backsight points east, 90°), then:

| 点名 | 水平角 | 距離 | X | Y |
|---|---|---|---|---|
| T2 | 270.0000 | 100 | 200.000 | 100.000 |
| T3 | 270.0000 | 100 | 200.000 | 200.000 |
| T4 | 270.0000 | 100 | 100.000 | 200.000 |
| T5 | 270.0000 | 100 | 100.000 | 100.000 |

T5 is back on P1: the loop closes. Going round again (names E2–E5) with the last sight `270.0010`, `100.05` gives E5 = (100.005, 99.950): an error of +0.005 in X and −0.050 in Y. Then f.7, Return registers all eight points (numbers 3–10). **Registering twice adds the points a second time**, duplicate names and all.

A traverse that does not close, from P1 with backsight P4:

| 点名 | 水平角 | 距離 | X | Y |
|---|---|---|---|---|
| Z1 | 315.0000 | 141.421 | 200.000 | 200.000 |
| Z2 | 225.0000 | 50 | 200.000 | 250.000 |
| Z3 | 150.0000 | 100 | 250.000 | 336.602 |
| Z4 | 210.3000 | 100 | 249.127 | 436.598 |

### Worked example: radial traverse
放射トラバース, `P1`, `P4`, then all sights from P1:

| 点名 | 水平角 | 距離 | result |
|---|---|---|---|
| R1 | 270.0000 | 100 | due north of P1 |
| R2 | 315.0000 | 141.421 | north-east |
| R3 | 300.0000 | 100 | (186.603, 150.000) |
| R4 | 45.3000 | 100 | (28.675, 170.091) |

### Worked example: 3-D radial traverse
Register P1 with Z = 10. 放射三次元トラバース: 器械点 `P1`, 器械高 `1.5`, 後視点 `P4`, then:

| 点名 | 水平角 | 距離 | 比高 | 目標高 | X | Y | Z |
|---|---|---|---|---|---|---|---|
| V1 | 270.0000 | 100 | 2 | 1 | 200.000 | 100.000 | 12.500 |
| V2 | 315.0000 | 141.421 | -1.5 | 1.5 | 200.000 | 200.000 | 8.500 |

Z = station Z + 器械高 + 比高 − 目標高. No vertical angle is asked: enter the horizontal distance and the height difference.

### 逆計算 (inverse) and 後方交会法 (resection)
Points are given by name.
* **逆 計算（点指定）**: 器械点, 後視点, then 視準点, one sighted point after another (they are numbered [1], [2], …). A line is drawn to each. The form shows no figures; f.9 印刷 prints the sheet (放射逆計算書, with 方向角 and 距離).
* **逆 計算（半径指定）**: 器械点, 後視点, then 計算範囲 R= (radius). The circle and lines to the points inside it are drawn; with 器械点 P1, 後視点 P2, R=150 on the 100 m square the lines go to P2, P3 and P4.
* **後方交会法**: asks 視準点(P1) name and L=, 視準点(P2) name and L=, then 観測角(夾角), the angle observed between them, and shows 較差 (discrepancy) and the instrument point 器械点(Q) with X and Y. L= is where the distance to each point goes.

## 座標 計算 (coordinate calculations)
Every screen takes point names. Computed points are shown with their X and Y to three decimals and a proposed new number; **type a name and press Return to register it, or just Return to discard it.** The zoom keys f.1–f.6 work while you fill the form; f.10 goes back.

| Item | Asks for | Gives |
|---|---|---|
| 直線と直線の交点 (line × line) | 直線 P1, P2; 直線 P3, P4 | 交点 (Q) |
| 直線と円の交点 (line × circle) | 直線 P1, P2; 円 P3 (centre), R= radius | 交点 (Q1), (Q2) |
| 円と円の交点 (circle × circle) | 円 P1, R=; 円 P2, R= | 交点 (Q1), (Q2) |
| ３点円の中心・半径 | 円 P1, P2, P3 on the circle | 中心 (O), 半径 R |
| 垂線（１） (perpendicular) | 直線 P1, P2; 直線外の点 P3 (a point off the line) | 垂線の足 (Q) foot; 交点位置(P1ﾖﾘ) L= distance of the foot from P1; 垂線長 L= length of the perpendicular |
| 垂線（２） | 直線 P1, P2; Ｐ１よりの距離 (distance from P1); 垂線長（右→正） perpendicular length, positive to the right | the end point Q |
| 直線上の点 (point on a line) | a line and a distance from P1 | the point |

Examples on a 100 m square P1(100,100), P2(200,100), P3(200,200), P4(100,200):
* Line P1–P4 with circle centre P4, R=50 gives (100.000, 150.000) and (100.000, 250.000).
* The circle through P1, P2, P3: centre (150.000, 150.000), R 70.711.
* A line from (150,100) to P3 crossed with line P2–P4 gives (166.667, 133.333).

More worked examples (same square):
* 垂線（１）: line P1–P2, point P3 gives Q (200.000, 100.000), 交点位置 L = 100.000, 垂線長 L = 100.000.
* Line × line with two extra points K1(150,50), K2(150,250): P1–P2 × K1–K2 = (150.000, 100.000); P1–P3 × K1–K2 = (150.000, 150.000).
* 垂線（２） asks in turn: 直線 P1, P2, the distance from P1, the perpendicular length.

**Trap: 交点がありません ("there is no intersection") for a 45° line against a 135° line.** The diagonals of the square, P1–P3 × P2–P4, are refused, and so are D1(0,0)–D2(30,30) × D3(0,20)–D4(20,0), which cross at (10,10). The perpendicular from P2 onto P1–P3 is refused too. Lines at right angles along the axes are accepted, and so is a single 45° line against an east–west one (examples above). For two such diagonals, cross one of them with an east–west or north–south line through the expected point, or work it out by hand. Other messages: 中心がありません (no centre), 入力データ錯誤 (input error), 第１点目と同一点です (same point as the first one).

## 補助 機能 (auxiliary functions)
Greyed out (not available): 座標結線 (join points), 座標変換 (transform), 座標データ送信 (send coordinates), 観測データ受信 (receive observations), 観測手簿作成 (field book).

### ＰＥ－ＣＡＤ変換 (export to PE-CAD)
Writes a drawing for the PE-CAD program of ㈱エーティ. You set 図面中心位置 X, Y (ground point at the sheet's centre; the middle of your points is offered), 図面サイズ A0 / A1 / A2 (A1 offered), 図面の縮尺 (scale, 1/500 offered), 図面の傾き (tilt in degrees), and heights on or off (f.9 標高). f.1–f.6 zoom, f.10 ＭＥＮＵ. **f.8 ﾌｧｲﾙ** opens a file screen (ﾄﾞﾗｲﾌﾞ, 登録, 削除, 戻る); 登録, a name and Return writes `NAME.ATZ`: a 100 m grid, a circle for each point and its name.

### 座標読込（X-PLAN）
Reads points from an 牛方 (Ushikata) X-PLAN planimeter. The data come **over the serial (RS-232C) port from the instrument**, not from a file: the screen asks `POINT-->１点目 入力` (enter point 1), and so on. The manual gives no data format. The program files also hold a similar reader for a CX3000 (ＦＷ-->１点目 入力, "channel could not be initialised" messages), but this version's menu does not offer it.

## 路線 計算 (route calculations)
Greyed out: unfinished. The program text mentions ブレーキ計算 and クロソイド要素計算 (clothoid elements).

## 終了 (quit)
Click 終了, then 実行 in the box 終了します (中止 returns). In the box, Return also means 実行. The goodbye banner ends ★★ お疲れさまでした。★★. **Save first** with ファイル 処理: points that are not saved are lost.

## Files and settings
### NAME.XYZ, the survey
Plain text, Shift-JIS, CR LF line ends:
* line 1: number of points, four columns (`   4`). An empty list is this line alone.
* one line per point: name, 12 bytes padded with spaces; X, 16 columns with 7 decimals; Y, 16 columns with 7 decimals; Z, 14 columns with 7 decimals (58 bytes).
* The point number is the line's position. Nothing else is stored: no settings, lines or print marks.

### NAME.ATZ (PE-CAD export)
Comma-separated text. First line `0,1,   500,2` (the third value is the scale). Then `1,x1,y1,x2,y2,…` lines, `2,x,y,radius,…` circles and `4,x,y,…,"name"` texts, in ground millimetres from the sheet's lower left corner.

### NAME.2DH, NAME.2DK, NAME.3D, the traverse observations
Plain text, CR LF. Line 1: number of sights (4 columns), point number of the station (5), point number of the backsight (5). A `.3D` file has a second line with the instrument height (`      1.500`). Then one line per sight:

| Field | Width |
|---|---|
| name, padded with spaces | 16 |
| angle as degrees.mmss | 8 in `.2DK` and `.3D` (`270.0010`); `.2DH` has five decimals (`270.00000`) |
| distance, 3 decimals | 12 |
| `.3D` only: height difference, then target height | 12 each |

They hold what was typed, not coordinates, and name the station and backsight only by point number: load the matching `.XYZ` first.

### Settings files
There is no settings screen apart from the drive.
| File | Content |
|---|---|
| `drive.dat` | data drive, e.g. `C:` + CR LF (shipped `D:`) |
| `file.dat` | current file name, 8 characters padded with spaces, then LF |
| `sp.dat` | `40` (CR LF, Ctrl-Z); its purpose is not documented |
| `xyz.dat` | points count and view handed between the program files. If a start shows a black screen with only the menu, restore the original `xyz.dat` |

## Traps, in one place
* After Z, entry goes on to the next point's **name**, where f.10 does nothing. Press ↑, then f.10.
* Name boxes add your typing to what is already there (save name, inserted point).
* Calculations want point names, not numbers.
* In confirm boxes Return means 実行.
* Nothing is saved until you use ファイル 処理 → 登録, and nothing is loaded at start.
* 交点がありません for a 45° line against a 135° line, though they cross.
* Traverse points are not in the list until you use f.7 登録, and registering twice duplicates them.
* In DOSBox-X: keypad for function keys, type `aicad` / `ai3` when a menu drops to DOS.
