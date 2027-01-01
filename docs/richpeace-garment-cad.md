# Using Richpeace Garment CAD V8.0 Free Edition (Windows, 2017)

[![The pattern of a canvas tool roll](pictures/richpeace-garment-cad.png)](https://youtu.be/YRqFE9Aa7fU)

Richpeace Garment CAD (富怡服装CAD) is made by Richpeace Group Co., Ltd. of China. The free English edition described here is version 8.0, build VID:20170704, distributed by the maker as `Richpeace_Garment_CAD_V8.0_(Free_Version)English.rar`. It contains two main programs:

| Program | File | What it does |
|---|---|---|
| Design and grading system (title bar "Richpeace DGS System", Chinese 设计与放码) | `RP-DGS.exe` | drafting, making pattern pieces, seam allowance, notches, grading; saves `.dgs` |
| Marker system (title bar "RICHPEACE Garment CAD GMS 2000", Chinese 排料) | `rp-gms.exe` | lays graded pieces out on the fabric width; saves `.mkr` |

The folder also holds `RP-PDS.exe` and `PlotCenter.exe` (the plotter output centre), which this guide does not cover.


There's a [film of drawing a canvas tool roll](https://youtu.be/YRqFE9Aa7fU) in it.

The maker's manual is in two Windows Help files in Chinese, `RP-DGS.HLP` and `RP-GMS.HLP`, in the program folder. The English program's Help menu only has About, so open the `.HLP` files with a WinHelp viewer.

## Installing and running

- Unpack the archive (use an unpacker that handles RAR well) and run `setup.exe`, an InstallShield installer: Next, Yes, choose a folder, pick a plotter ("Other" will do), Finish. No dongle or key is needed.
- The programs are 32-bit Windows programs of the Windows XP to 10 era.
- **Under Wine 11** (Linux or macOS): run them inside a virtual desktop, for example `wine explorer /desktop=rp,1280x960 RP-DGS.exe`, started from the program folder. As a plain window the drawing area stays black or stale.
- If the drawing area of RP-DGS is still solid black, tell Wine to use GLX instead of EGL: add the registry string `UseEGL` = `N` under `HKEY_CURRENT_USER\Software\Wine\X11 Driver`. The marker program is not affected.
- Under Wine the canvas may start black until you right-click on it, and dialogs can leave black patches until the next redraw. The first click on **File** just after starting is sometimes lost.

## The design program: screen, mouse and keys

From the top: the title bar with the current file, the menu bar (File, Edit, Pattern, Size, View, Option, Help), the quick toolbar, then on the left three tool columns (design tools, pattern tools, grading tools), the large work area, and on the right the **pattern list** (one box per piece; click a piece there to show it, double-click for its information). The status line at the bottom gives "Total pieces" and "Pieces in view" and tells you what the current tool wants next. Read it: it is the quickest way to learn a tool.

Two kinds of object matter:

- **Design lines** (结构线): the draft, drawn with the design tools.
- **Patterns / pieces** (纸样): made from design lines with the scissors; drawn filled, with a seam line (dotted outline) and a grainline. Pattern tools and grading work on these.

Mouse and keys:

- Tools with a small triangle hide others: hold the button for a moment, then click the one you want.
- A tool's **right-click** usually means "selection finished", "next step" or "done". On empty canvas, after some tools, it shows a small pop-up with Modify, Intelligent pen, Undo and Esc.
- Typing a number and pressing Enter replaces many dialogs: with the rectangle, click the first corner, type the width, Enter, the height, Enter. The rectangle grows from the first corner towards the side where the pointer is at that moment.
- **Space bar** held: zoom tool; the mouse wheel zooms at the pointer (rolled forward it zoomed out), and right-click shows everything. Space tapped over a piece: the piece follows the pointer, click to drop it. Numeric keypad + and − zoom; arrow keys pan (the drawing moves opposite to the arrow).

| Key | Action | Key | Action |
|---|---|---|---|
| Ctrl+N / O / S / A | new / open / save / save as | A | Modify |
| Ctrl+Z / Ctrl+Y | undo / redo | F | Intelligent pen |
| Ctrl+X / C / V | cut / copy / paste the selected piece | S | Rectangle |
| Ctrl+D | delete the selected piece (asks first) | E | Eraser |
| Ctrl+E | size table | D | Divider |
| Ctrl+G | clear grading of pieces | C | Compasses |
| Ctrl+F / K | show/hide grading points / non-grading points | P | Point |
| Ctrl+J | fill pieces with colour on/off | L | Angle line |
| Ctrl+H | show/hide the chord height | Shift+C | Snip curve (the tooltip says Z, but Z does not select it) |
| Ctrl+B | Rotate | W | Scissors |
| Ctrl+R | redefine the selected piece's grainline | R | Compare length |
| Ctrl+U / Shift+U | make all temporary inner lines permanent / set temporary ones | K, G | Mirror, Move |
| F1 | nothing happens in this edition | J | "Move and rotate" |
| F2 | swap the selected pieces with their shadows (asks "switch ... to shadow?") | N, M | Combine adjust, Symmetry adjust |
| F3 | write the length of each edge between grading points | V | join two lines in a corner |
| F4 | all sizes / base size only | Q, B | parallel line; parallel line meeting two lines |
| F5 | "Seam and Border Interchangeable" | T | extend a line to another |
| F7 | hide/show the seam (cutting) line | Shift+S | "Curve Extend" |
| F9 | "Select min curve segment" | Shift | changes the mode of many tools |
| F10 / Ctrl+F10 | show the plot paper width (red dashes) / the page borders of a one-page print | X or Y held | with Size align: one direction only |
| F11 / Ctrl+F11 | "Match one size only" / 1:1 view | U + click | put a piece back in the list |
| F12 / Ctrl+F12 | all pieces to the list / all into the work area | Ctrl+F7 | show the seam widths |
| Ctrl+Shift+Alt+G | delete all guide lines | Esc | cancel |

## Worked example: from an empty file to a graded pattern in a marker

This makes a 20 × 30 cm panel in sizes S, M, L and lays it on 90 cm fabric.

**1. Sizes.** Start RP-DGS. Choose **Size > Edit Size measurement** (Ctrl+E). In the box "Edit size table" the header row holds the size names. A new file has one size, the base size, in the second column, with the Chinese name 基码 ("base size"), which the English program shows as `»ùÂë`. Click that header (a small entry box opens) and replace the name with `S`; click the next header to the right and type `M`; click the next and type `L`. S still carries the base-size radio button: click the M header and press **Base size**. OK.

**2. Draft.** Press S (or click the Rectangle tool). Click once on the canvas, move down and to the right, click again. In the box "Rectangle" type width `20`, height `30`, OK.

**3. Cut the piece.** Press W (Scissors). Drag a box around the four lines, then right-click. The piece is made at once: filled, already with a **1 cm seam allowance** (dotted line), with a horizontal grainline, and listed on the right. Double-click it in that list: in the box "Pattern infomation" (so spelled) type Name `PANEL`, press **Apply**, then **Close**.

**4. Grade.** Click **Select pattern control point** (first pattern tool). Drag a box around the two right-hand corners of the piece. Click **Grade table** on the top toolbar. In the dX column type `1` in the row for L, then press the **X equal** button (tooltip "Equal X", Shift+X). S becomes −1: L is 1 cm wider and S 1 cm narrower than M. The three sizes are drawn nested in their colours.

**5. Save.** Press Ctrl+S. The File name box already holds `noname`: select it all before typing your name, then Save. You get `name.dgs`.

**6. Marker.** Start `rp-gms.exe`. Click **New**. In "Marker Definitions" give the fabric width (`90` cm), length (`15` m), plies 1, single (not face to face). OK. In "Select Pattern Files" press **Load...** and pick your `.dgs` (click into the File name box before typing). "Order for Marker Making" lists the pieces, their quantity and the sizes with the number of sets of each (1 each). OK, and OK again. The status bar reads Total: 3, Placed: 0.

**7. Nest.** Choose **Nesting > Start AutoNesting**. The pieces are placed at once and a box "Check Solution" reports the complete sets (3), plies and efficiency (54.57 %, length 0.43 m); press its OK. Or place by hand: drag a size from the list above the marker onto the green fabric.

**8. Save** with Ctrl+S. Again replace the whole of the prefilled `Untitled` with your name: you get `name.mkr`. Open it again with Ctrl+O.

## RP-DGS: all the tools, in toolbar order

Names in the first column are the program's tooltips; the Chinese names are those of the manual.

### Quick toolbar (top)

| Tool | 中文 | What it does |
|---|---|---|
| New, Open, Save | 新建, 打开, 保存 | Save is grey while there is nothing new to save. |
| Input pattern | 读纸样 | Trace a paper pattern (base size or a nested set) with a digitizer: stick it on the board, click its points clockwise, button 2 closes the piece; then inner lines and marks; "read new pattern" for the next, "end" when done |
| Camera input pattern | 数码输入 | Make patterns from a photograph of pieces laid on a black, matt backing with a grid of small white circles, held by magnets; camera of 10 megapixels or more |
| Plot | 绘图 | Draw patterns or the draft to scale (see Output) |
| Undo, Redo | 撤消, 重新执行 | Ctrl+Z, Ctrl+Y |
| Display/Hide remark | 显示/隐藏变量标注 | Show the recorded measurement labels (from Compare length) |
| Display/Hide design line | 显示/隐藏结构线 | Pressed in: the draft is shown |
| View pattern | 显示样片 | Pressed in: pieces are shown |
| Only display one piece | 仅显示一个纸样 | Show one piece filling the screen; click again to release |
| Hang up selected pattern | 将工作区的纸样收起 | Put the selected piece back in the list |
| View same material | 按布料种类分类显示纸样 | Box "Show Pattern Base Material": pick a fabric, with "Remove Workarea orginal patterns", to lay out its pieces in the work area |
| Grade table | 点放码表 | The table for point grading (see Grading) |
| Keep shape grade | 定型放码 | Select a curve, click: the other sizes get the same curvature as the base size |
| Equal height grade | 等幅高放码 | Select a curve between two grading points: graded with equal height |
| Colour setup | 颜色设置 | Colours of the pattern list, the work area (background, the three step highlight colours) and of the sizes |
| Divide count box | 等份数 | The number of parts for the Divider |
| Curve colour | 线颜色 | Colour for new lines; to recolour, choose it and right-click lines with "Set curve colour and type" |
| Curve type | 线类型 | Solid, dashed and other line types for new lines; recolouring as above, left-click |
| Play demo | 播放演示 | Press it, then a tool, to play that tool's video |
| Help | 帮助 | Press it, then a tool, for its help page |

When **Set curve colour and type** is active two more boxes appear: curve shape (wave, zigzag, castle and so on; type width, Enter, height) and output type of inner lines (draw, full cut, half cut).

### Design tools

| Tool | 中文 | How to use it |
|---|---|---|
| Modify (A) | 调整工具 | Click a curve: it turns red with control points and shows its length ("CL=33.91cm"). Click a point, move, click to drop. With the pointer on a point, Enter opens "Offset" (x, y with up positive, length, angle). Click where there is no point to add one (or Insert); Delete or right-click on a point removes it. Also: Shift on a point switches curve/corner point; number keypad sets the number of points; box several points to move them in proportion or in parallel |
| ▸ Combine adjust (N) | 合并调整 | Temporarily join seams (armholes, hems, necklines): select the curves, right-click, then click the lines that are sewn together in pairs, right-click. The parts are swung together and a panel appears: Select rotate Group, Fix Length, Adjust Mode (Keep form Manually / Auto smooth). Smooth the joined outline and right-click to finish |
| ▸ Symmetry adjust (M) | 对称调整 | Click the axis line, select the lines, right-click: the mirror image is drawn beside them for reshaping (collars). Right-click to finish |
| ▸ Dart/pleat closed adjust | 省褶合起调整 | On pieces: click the darts or pleats and right-click: they are shown folded shut with the joined edge ready to smooth. Click the centre line and right-click to finish |
| ▸ Fixed-length adjust | 曲线定长调整 | Reshape a curve keeping its length |
| ▸ Line adjust | 线调整 | Click a line: box "Curve Adjust" with a table Size / Length / Inc_Des, the choices Curvature, Straightness or Endpoint Offset, and Copy and Paste Length. Shift frees an end |
| Intelligent pen (F) | 智能笔 | See below |
| Rectangle (S) | 矩形 | Click two corners (or drag); box "Rectangle" with width and height. Inside a piece it makes an inner line |
| Arc corner | 圆角 | Fillet between two non-parallel lines: click both, move, click: box "Corner" with Line1, Line2 (as Distance or Proportion) and Refer another Point; the two lines are trimmed to the arc. Right-click toggles keep/delete the original lines |
| ▸ 3-point arc | 三点弧线 | Arc through three clicked points; with Shift held, a full circle |
| ▸ CR arc | 圆弧 | Click the centre, drag, click; box "Radius". **Without Shift it draws an arc, with Shift a full circle** |
| ▸ Ellipse | 椭圆 | Two corners; box for width and height (e.g. 20 × 12) |
| Angle line (L) | 角度线 | Click a line, then a point on it, move, click: box "Draw line with angle" with Length, the angle and "Angle with the opposite direction". Two guide axes help (Shift aligns them with the line, right-click changes the reference side); also perpendiculars from a point |
| ▸ Tangent | 切线 | Click a point, then a circle, to draw the tangent from the point; also between two circles |
| Divider (D) | 等份规 | Click a line to split it into the number of parts in the Divide count box (the parts are marked with arcs; number keys for under 10). With Shift held, click a line, move, click: box "Point position" (Length or Proportion, Ref to another point) places two points at equal distance either side of a point |
| ▸ Point (P) | 点 | Click in empty space or on a line: a point is placed there |
| Compasses (C) | 圆规 | Click a key point, then a line: box "single compasses" with the Length (shoulder slope). Or click two points, move and click: box "Double compasses" with 1st line and 2nd line lengths (sleeve cap) |
| Snip curve (Shift+C) | 剪断线 | Click the line, then the place; box "Point position" (length from the end, proportion, or relative to another point). The longer part is re-fitted with new control points. Select several lines and right-click to join them into one |
| ▸ Relevant/irrelevant | 关联不关联 | Whether touching end points move together under Modify. Shift+click on a shared corner makes its lines independent: moving one line's end then leaves the other where it is |
| Eraser (E) | 橡皮擦 | Click a line or point: **deleted at once, no question** (Undo brings it back). Drag a box for several; also removes notches, drills, darts and pleats |
| Shrink dart | 收省 | Draft only. Click the edge line, then the dart centre line; box "Shrink Dart", type the Width; move to the side the dart folds to and click; adjust the edge points; right-click |
| ▸ Add dart "hill" | 加省山 | Click the lines on the folding side, right-click, then those on the other side |
| ▸ Insert dart | 插入省 | Insert dart or pleat amount into chosen lines (puff sleeves, patch pockets): click the line or lines, right-click, select the dart lines or right-click again: box "Gathering" with Count, Length, Each, Total, Head Dis., Tail Dis. and Mode Dart / Pleat / Smooth |
| Transfer dart | 转省 | Box-select all the lines, right-click; click the new dart line (a line from the dart tip to another edge), right-click; click one leg of the old dart, then the other. The part between swings round. Ctrl+second leg: part transfer; type a number first: split equally; right-click instead keeps the dart tip |
| Pleat | 褶展开 | Draft only. Box-select the lines, right-click; click the upper line, right-click; click the lower line, right-click; click pleat lines if you drew any, right-click. Box "Pleat expand (Design)": number of pleats, top value, bottom value, Knife or Box pleat, Back/Front, slant marks (Lines, Start, Gap), 3 or 5 pleat lines, Connect spread curve. A box pleat with top and bottom value 3 widens a 20 cm panel to 23 cm |
| Cut apart | 分割 展开 去除余量 | Box-select, right-click; click the line that must not stretch, right-click; the line that stretches, right-click; (cutting lines,) right-click on the fixed side. Box "Cut apart": Lines, Avg. expansion, Total expansion (negative takes fullness out), Mode Divide / Smooth / Keep form. With 6 lines and 2 average, a rectangle opens into a fan |
| Flouncing | 荷叶边 | Draft only. Click empty canvas (or select lines and right-click): box "Flouncing" with Gap, Inner or Outer length, Helix1 (Diameter) or Helix2, Start position, Create pattern. OK draws a spiral strip |
| Compare length (R) | 比较长度 | Box "Compare length" (a row per size, columns L, DL, DDL and sums; choose Length, X or Y; Clear, Record): click or box lines to measure them; select one group, right-click, then another, to see the difference (ease) |
| ▸ Protractor | 量角器 | Click a line, right-click: box "Measure angle" with each size's X angle and Y angle (to level and to upright). Also the angle between two lines or through three points |
| Rotate | 旋转 | Select, right-click, click the pivot, click a reference point, move, click. **Makes a copy** unless you press Shift |
| ▸ Mirror (K) | 对称 | Two clicks for the axis (horizontal, vertical or 45°; right-click frees the angle), box the lines, right-click. Copies; Shift moves instead |
| ▸ Move (G) | 移动 | Select, right-click, click a reference point, move, click. Copies; Shift moves (Ctrl keeps horizontal/vertical). After the reference point, Enter gives an "Offset" box (x, y) and a right-click mirrors the copy |
| ▸ Join | 对接 | Carry a group of lines onto another (back shoulder onto front): click the two matching lines near matching ends, right-click, select what moves with it, right-click |
| Scissors (W) | 剪刀 | Make a pattern piece: box or click the outline lines and right-click (the piece is made at once; double-click it in the pattern list to name it); or click the corner points in order until closed; or Shift+click inside areas to fill them, then right-click. The information box "Pattern infomation" has: Name, Comment, Code, Cut waste, Max Slant Angle, Grainline 1way/2way/4way/Anyway, Orientation, Fold, Allow flip, Material/Copies. Afterwards right-click a piece to add draft lines to it as inner lines |
| ▸ Pick inner contour | 拾取内轮廓线 | Cut a hole in a piece: box the inner lines that close the shape (a rectangle drawn inside the piece will do), right-click |
| Set curve colour and type | 设置线的颜色类型 | Choose a colour or type in the top boxes, then left-click (or box) lines and right-click to apply |
| Pic Lib | 加入调整工艺图库 | Construction-picture library: select lines, right-click, then File > Save Picture Lib; click empty canvas to fetch one |
| Text (T) | 加文字 | Click: box "Text" with String, Dictionary Lib, Hight (text height, default 0.32 cm), Angle, Font. Click a string to move it; right-click or Enter on it to edit. Text may differ per size |

**Inner lines.** A line drawn with the intelligent pen inside a piece (click, click, right-click, then Ok in "Length and angle") can take button holes. To make draft lines that lie over a piece belong to it: choose **Scissors**, right-click the piece (it turns pink), click the line or lines, right-click; the box "Pattern infomation" opens (Cancel closes it).

**The intelligent pen.** It draws and also edits.

- Click, click draws a line. After the first point **right-click switches between T-square mode** (horizontal, vertical, 45°; box "Length") **and free mode** (box "Length and angle"); the choice stays for the next line. Through several points you get a curve; **hold Shift down** while clicking them for straight segments. For a curve through three points: first point, right-click to free mode, second, third, right-click to finish.
- Drag on empty canvas: a rectangle. Right-click a line: Modify. Shift+right-click a line: box "Adjust Curve" (Old length, New length, Inc.or dec.). Box lines, press Delete: erased. Box a line, click another line: it is extended to that line (two boxed lines, or trimming). Drag a line: a parallel line, with its distance shown. Drag from a key point to a line: compasses (to a second point: double compasses).
- Also: box two lines, right-click: join them in a corner; box four: dart hill. Right-button box round a line: snip or join. Shift with a box: move/copy, dart transfer or shrink dart.

**Tools without buttons** (by key):

- **Q, parallel line:** click a line, move, click: box "Parallel" with the distance, the number of lines and the spacing between them.
- **B, parallel line meeting two lines:** click the line to copy, then the two lines the copy must reach, move, click: the same box.
- **T, extend:** click the line near the end to extend, right-click, click the line it must reach, right-click.
- **V, corner:** click two lines, each on the part you want to keep; they are trimmed or extended to meet.
- Zoom (space) and move piece (space over a piece; it can also snap one piece's point onto another's).

Further tools of the manual: parallel adjust, proportional adjust (move selected points and let the rest follow), free line, horizontal-vertical corner line, set square (parallel or perpendicular to a line), paired notches ("对剪刀": notches at matching places along two seams, with ease).

### Pattern tools

| Tool | 中文 | How to use it |
|---|---|---|
| Select pattern control point | 选择纸样控制点 | Click a piece to select it; click or box points to select them (Ctrl adds single points, drag from point to point takes a run); Esc or click empty space clears |
| Sew line | 缝迹线 | Stitch lines along an edge: click the edge, right-click: box "Seam stitch" with Line type, Curve type, the offsets A1, B1, C1 (and a second set A2, B2, C2), stitch size and Ext to border, Ok |
| ▸ Quilted stitching | 绗缝线 | Quilting over a piece: click the piece, then two reference points: box "Quilt" with Type Cross or Single, Angle of start, Angle of cross, Line Type, Curve Type, A, B, C and Ext to seam border. With A, B, C left at 0 nothing showed; A = 5 filled the piece with zigzag rows. Right-click to edit |
| Add seam | 加缝份 | Click a point: box "Seam of pattern" with the width and Only select pattern / All at work area / All of style. **One edge by a typed number:** choose the tool, type the width (a small red box such as `S=3` follows the pointer), press Enter, click the edge: only that edge changes, and the widths are written beside the edges. **Corners:** right-click a corner point: box "Seam type of corner" with 13 pictured types, a Length field and Ok / Cancel; pick one, Ok (on a square corner some look the same). The types (extend, fold back, 90°, bisected, slanted and others) are named in the manual. Box edges and right-click to change just those |
| Make interlining | 做衬 | Facing or interlining from an edge: click it, right-click: box "Interlining" with Distance, Decrease of Seam, Keep seam, Slope Line, Pattern Name and Grainline (no change / rotate 90), Ok. A new piece, that wide along the edge, appears in the pattern list. A whole piece can be used too |
| Notch | 剪口 | Click an edge: box "Edit notch" opens with the distance of your click in the Distance cell (one row per size); choose Proportion, "Disance from prev point" (so spelled) or "Distance from next point"; also From grading point, Change ref point, Add ctrl point, Multi notch Qty/Gap, Notch Attr. To place it exactly, replace the number in the cell (select it first), press **Apply**, then **Close**. Click a point for a notch there; drag from one point to another for evenly spaced notches: box "Notch" with Proportion or Divide (QTY), Multi Notch, Gap, Notch Attr. The run goes clockwise from the first point to the second, so it may be the long way round. Right-click a notch to edit |
| ▸ Sleeve crown/armhole notch | 袖对刀 | Click front armhole, right-click, front cap, right-click, then back armhole and back cap the same way: box "Add notch together" (per size: A.H.L, S.C.L, S.G, F.A.H.D, F.S.C.G, B.A.H.D, B.S.C.G; All EQ., D.EQ., Dispersion, Start from another endpoint), Ok. Single notches go in front, double behind |
| Button hole | 眼位 | **At a spot:** click inside the piece or on a point: box "Button hole" with Start Offset (x, y), Qty, Type, sizes (default 1.5, 0.6, 0.5), Angle, Differ, Ok. **Spaced along a line:** click an inner line: box "Button hole at curve" with Qty, 1st Dis and 2st Dis (distance from each end), Average Curve (spaces them evenly; Gap is then grey), Hide First Point, Hide Last Point, Angle, Fix angle with curve. Qty 4 and Ok gives four, the first and last at the ends of the line |
| Drill | 钻孔 | As button holes: Start Offset, Qty, Attr., Differ |
| Pleat | 褶 | Add or edit knife and box pleats on a piece's edges: on drawn pleat lines, select them and right-click; without, click the edge(s), right-click; top and bottom widths. A full pleat enlarges the piece, a half pleat only marks it |
| V dart | V形省 | 1. Click the piece edge where the dart goes (a box "Point position" may come first: Ok). 2. Move into the piece and click the dart tip: box "V dart" with a table Size / W (width) / D (depth, already filled from your two clicks), Mode Drill,Notch / No / Cut, Overlap Non / Clockwise / Anticlockwise, Drill Attr., Notch Attr., All EQ., D. EQ., Dispersion. 3. Type W (for example 3), **Ok**. 4. The dart appears with red points on the folded-shut edge; drag them if you wish, then **right-click to finish** the dart. Right-click a dart to edit |
| ▸ Tapered dart | 锥形省 | Tapered or diamond dart from three clicked points |
| Compare patch work | 比拼行走 | Walk one piece's edge along another: click the start points; click on to walk, place notches, adjust; right-click to end |
| Grainline | 布纹线 | Click two points: the grain runs parallel to them (two points on a diagonal give a 45° grain). Right-click on the piece turns the grain a further 45°; the piece itself does not turn. The prompt at the bottom also offers: click an end to change the length, Shift+click to place the text, Shift+right-click to turn the text |
| Pattern rotate | 旋转衣片 | Right-click on the piece: it turns 90° clockwise, grain and notches with it (it may move partly out of view; Ctrl+Z brings it back). With a slanting grain, right-click straightens the grain. Click two points: the piece turns so that the line through them is vertical (or level). Ctrl+right-click: box "Rotate Pattern" for any angle |
| Pattern flip | 水平垂直翻转 | Click inside the piece: it is mirrored at once (top to bottom as the tool starts). With Shift it is mirrored left to right |
| Horz/Vert adjust | 水平/垂直校正 | Make an edge truly level or plumb (changes its size; for digitized patterns) |
| Resmooth curve | 重新顺滑曲线 | Click a curve, click old points to pull the new curve onto them, right-click |
| ▸ Replace curve | 曲线替换 | Swap a draft line with a piece edge, or make an inner line the edge |
| Border to assist curve | 纸样变闭合辅助线 | Put one piece inside another as a closed inner line (a pocket position) |
| Divide pattern | 分割纸样 | Click an inner line that runs across a piece: the piece is cut in two there at once, and both halves keep the name and get seam allowance on the new edge. A draft line lying over a piece does not count: add it to the piece first (below). The manual also describes a question about aligning by the base size |
| Pattern join | 合并纸样 | Click inside one piece, then inside the other: two halves lying against each other become one piece, and the join stays as an inner line. The prompt also offers clicking a line, a control point, a border segment or two control points, and Shift for the join type |
| Pattern symmetry | 纸样对称 | Click an edge: the half piece unfolds about it. Linked (edits mirror) or not, Shift switches; Delete on the axis undoes a link |
| Shrink | 缩水 | Click empty canvas: box "Shrink(unit:%)", a table per piece, with Material, Weft shrink, Warp shrink (or Weft/Warp scale), for the selected, visible or all pieces. The new size is old/(1−rate): 30 cm with 5 % becomes 31.58, 20 cm with 10 % becomes 22.22 |

### Grading tools

| Tool | 中文 | How to use it |
|---|---|---|
| Intersection of two parallel | 平行交点 | Click a corner: the two edges meeting there stay parallel from size to size |
| Assist curve parallel grading | 辅助线平行放码 | Select an inner line, click near its moving end the line it must meet |
| Grading of assist curve | 辅助线放码 | Double-click where an inner line meets an edge; set its distance along the edge per size |
| Grading by parallel line and distance | 肩斜线放码 | Click two points of the centre line (for example its two ends), then the shoulder point: box "Distance point" with the distance (Dis) for each size, the choices Parallel with prev grade point / Parallel with Next Grade point / be independent of prev and next point, Dispersion, Equal grading, Ok. Changing a size's Dis moves its point so that its edge slopes accordingly |
| Size align | 各码对齐 | Click a point: all sizes are shown meeting there. Select a line to align on it; right-click restores; X or Y held: one direction only |
| Arc grading | 圆弧放码 | Grade an arc by angle, radius or arc length |
| Copy grading value | 拷贝点放码量 | A small window (XY / X / Y / X→−X / Y→−Y) appears at top left (it covers that corner of the canvas). Click a graded point, then an ungraded one. Box runs of points to copy several; Ctrl pastes repeatedly |
| Point grading by segment | 点随边线段放码 | Click two points A and B that give the proportion, then the point(s) to grade in the same ratio |
| Enable/disable assist curve auto grading | | Whether inner lines follow the outline's grading |

## RP-DGS: sizes and grading

**Size table** (Ctrl+E, "Edit size table"): header cells are size names, the first column can hold measurement names, each size has a colour box. Buttons: **Open** and **Save** (reuse a table), **Delete**, **Insert**, **Base size**, **Calculate**, **Import**, **Clear empty** (drops blank columns), **Group** (size groups); a unit box (cm). The radio button marks the base size. Do not press Enter after typing a name or value: Enter presses **Ok** and closes the table; click the next cell instead. A name typed into the blank first column inserts the size there and shifts the others one column right. On a piece already graded, sizes added at either end of S, M, L came up graded by the same step (XS −2 cm, XL +2 cm where S and L were −1 and +1).

**Point grading** with the Grade table (a list of sizes with dX and dY, shown as "Absolute" figures): select one or more points with Select pattern control point; type dX and dY for sizes other than the base (in a grouped table also for another group's base), then press **X equal**, **Y equal** or **XY equal** to spread one size's step over the others. X is positive to the right, Y positive upward. The box in front of each size name shows or hides that size in the nested drawing (untick S and its outline goes). The table also: copies a point's grading and pastes it (XY, X only, Y only), reverses its sign (X, Y or both), switches between relative and absolute figures.

`Pattern > Clear pattern grading` (Ctrl+G) asks in the box "Clear pattern grading": the selected piece, all in the work area or all of the style.

## RP-DGS: menus

**File**

| Item | What it does |
|---|---|
| New, Open..., Save, Save As... | Ctrl+N, O, S, A. The five last files are listed lower down. The Open box can show style pictures and search folders |
| Save Picture Lib | Store what Pic Lib has framed; grey until then |
| Safety restore... | Recover work lost in a crash; needs Auto save switched on in System setup |
| Unite File... | Merge another file into this one; size names and base size must match |
| Auto Design... | Open a formula-drafted style and type new measurements |
| Cancel File Encrypt | Remove a file password |
| Import AAMA/ASTM file | Read `.dxf` / `.aam` with its `.rul` |
| Import TIIP file | Japanese pattern DXF |
| Import AutoCAD DXF file | With a unit choice mm / cm / inch |
| Import Gerber File | Grey in the free edition |
| Export ASTM file | See Files |
| Print Measure Table > Print, Preview | The size table |
| Print pattern Info... | Piece sheets: name, comment, fabric, quantity, all or visible pieces |
| Print Style info... | Summary of all pieces, all or one size and fabric |
| Print pattern... , Printer setup... | Print on a Windows printer |
| Degitizer setup... | (so spelled) digitizer type, size, port, button layout, accuracy |
| Exit | |

**Edit**: Cut pattern (Ctrl+X), Copy pattern (Ctrl+C), Paste pattern (Ctrl+V, also into another file); Assist curve control point to grading / to nongrading; Auto arrange patterns (with a gap and the paper width); Save patterns position and Load patterns position; Copy bitmap (copy the Pic Lib selection as a picture for other programs).

**Pattern > Make pattern** (rectangle: the first box is the height, the second the width; or circle by radius) puts the new piece in the pattern list but not in the work area: press Ctrl+F12 to bring it down. **Text characters**: the program stores text in the Windows ANSI code page; on an English system, characters outside it turn into `?`, and on a Chinese (code page 936) system Chinese text is stored as GBK.

**Pattern**: Style info (style name, notes, customer, order number, style picture, fabric names; can be printed along the grainline and passed to the marker); Pattern Info (name, comment, fabric, copies, left/right); Global data (area and perimeter by fabric and piece); Delete select patterns (Ctrl+D); Delete all pattern in working area; Clear select patterns (back to the list, not deleted); Clear pattern grading (Ctrl+G); Clear assist curve grading; Clear corner notch; Clear text of patterns; Delete all assist cuves (sic) / temp assist curve in pattern; All patterns hang up (F12); All patterns down (Ctrl+F12); Redef Grainline...; Assist curve auto grading with outline; Disjoin border and assist curve; Make pattern (ready-made rectangle or circle piece); Create, Delete, Show/hide shadow (keep the old outline visible while you revise); Move pattern to design pos; Create design lines by pattern; Guideline Parallel. The explanations in brackets in this paragraph, apart from Clear pattern grading, come from the manual.

**Size**: Edit Size measurement (Ctrl+E); Measurement Var (named measurements recorded in the file).

**View**: Status Bar, Style Image, Ruler bar, Pattern Listbox, Tool bar, Design, Pattern and Grading toolbars, Custom toolbar1–5, Pattern assist curve, Pattern temp assist curve, Seam stitch, Quilted stitching, Guide line, Grade data label.

**Option**: System setup...; Use default set (resets your settings); Open length Dialog and Open offset dialog (whether boxes pop up while drawing); Font.... Custom toolbars are filled from here.

**Help**: About Richpeace DGS...

Further right-click menus in the program hold: select smallest curve segment, change divide count, match one size only, 1:1 view, calculator, all sizes or base size only, show/hide grading and other points, fill pattern, show/hide seam border, show/hide subtense height, seam and border interchangeable, switch shadow and pattern, length between two grading points, redefine grainline, curve extend, delete all guide lines, set temporary inner lines, view seam values, view paper borders.

## RP-DGS: settings (Option > System setup)

Tabs: **UI Setup**, **Length Unit**, **Default Parameter**, **Plot Parameter**, **Auto save**, **Switch Setup**, **Grainline setup** (and an ASTM/TIIP page). Press Apply to make changes take effect.

- UI Setup: side of the pattern list (Left/Right/Up/Down), screen width in mm (measure your screen for a true 1:1 view), Language (English), line thickness, smooth curves, theme, default toolbar, set colours.
- Length Unit: cm, mm or inch, display precision, fractions for inches.
- Default Parameter: notch type, size, angle and cut or draw; gap of double notches; seam allowance shown and added automatically (this is why cut pieces get 1 cm); point sizes; drill distances for darts; drill size; pick radius (5–15 pixels) and default copies for digitizing.
- Plot Parameter: line width, dot size, dash lengths, knife cut and bridge lengths, line types for outline, inner and assist lines, draw net outline, inner notches, cut outline, draw grainline, one notch type for the outline.
- Auto save: on/off, interval, back up every step (`.bak` beside the file); and an option to force all files into one folder.
- Switch Setup: show curve points (Ctrl+K), grading points (Ctrl+F), seam line (F7), fill pieces (Ctrl+J).
- Grainline setup: default grain direction and the text printed above and below the line.

The settings are kept in files in the program folder (`Ini\rp-dgs.ini` for window and toolbar layout, `Plotset.ini` for the plotter, `color.set` for colours). To get the original layout back, move `Ini\rp-dgs.ini` away.

## Output

**Plot** (toolbar): box "Plot" with Size Actual (1:1) or Plot Scale %, Plot Mode Overlap or Separate (sizes nested or apart), the sizes (click to leave one out), and **Setup**. Setup: current plotter (default a Graphtec CE2000; many HPGL types), paper (A0 roll or user defined: **choose one first, or OK does nothing**), margins, portrait/landscape, outline font, pause each page, optimise order, **Export to File** with a name, work data path. With Export to File ticked you get an HP-GL `.plt` file and need no plotter. F10 shows the paper borders in the work area as red dashed lines; a red circle on a grainline warns that a piece is outside it. Plotting to hardware goes through the Plot Center program and its port settings.

**Export ASTM** (File menu): give a name, then in "Export ASTM file" choose Only basesize, Include rul file or No rul file, and Export notch, Insert ctrl point at notch position, Export annotation, Export chars text. You get an AAMA/ASTM `.dxf` and, for grading, a `.rul` table. In the DXF the pieces are named Piece1, Piece2 ..., not by your names, and the export date and time are written in it.

**Import.** After File > Import (AAMA/ASTM or AutoCAD DXF) the status line may say "Pieces in view =0": click the piece in the list to show it. From AAMA/ASTM the sizes, seam, notches and grainline return; a button hole comes back as a drill. An ASTM file read with Import AutoCAD DXF arrives as a piece, without its button hole and drill marks.

## The marker program (rp-gms.exe)

A *marker* (唛架) is the cutting layout on the fabric. The screen has the menu bar, a top toolbar, a tool column at each side, the **piece window** at the top with the **size list** (pieces still to place per size), the **main marker** (green, where the layout is), an **auxiliary marker** below it (a holding area laid out by size), and the status bar: Total, Placed, Efficiency, Length, Width (used width in brackets), marker border, Plies, unit.

### Starting a marker

1. **New**: "Marker Definitions": description, pick a stored marker size, Width, Length, Plies, fabric mode Single or face to face (with fold top, bottom or left), and unusable fabric edges (marker border). Change it later with Define Marker (Ctrl+M).
2. **Select Pattern Files** > **Load...**: choose a `.dgs` (the manual also lists PTN and PDS). Add more files or single pieces from other files.
3. **Order for Marker Making**: pieces, quantities, sizes and number of sets. OK, OK.

If the style is changed later in RP-DGS, **File > Size Exchange** and the "associate" function (关联) update pieces or sets on an existing marker.

### Placing pieces

- **Automatic**: Nesting > Start AutoNesting. It also finishes a marker you have partly placed. Stop ends it. "Check Solution" reports whole sets, plies and efficiency.
- **By hand**: drag from the size list or piece window onto the marker, or double-click a size there to place it. Delete returns the selected piece to the list (double-click too).
- Keys move and turn the selected piece (below).
- Rotation and flipping are restricted by each piece's Information (grain one-way, two-way, four-way, any; allow flip) while **Limit rotation** / **Limit flip** are on.

### Toolbars

**Top toolbar** (tooltips): Open a pattern file; New; Open (marker); open front file (previous); open next file; open original ifle (sic); Save; Save Current Nesting (saves as a second marker with a numbered name, when one style needs several); Print Marker; Plot; Print Preview; Undo (Ctrl+Z); Redo (Ctrl+X); Add Piece (change the quantity of a size or all sizes, negative to reduce); Working Units; Setup Parameters; Select colors; Define Marker; Select fonts; Reference Marker (open an earlier marker to copy from); Close Pieces Display Bar; Open/Close Size List Box; Piece info; Rotate Piece; Flip piece; Cut Piece (split a piece horizontally or vertically to save fabric); Delete Pieces (one size or all). A list box at the end chooses the fabric when a style uses several.

**Left column** (唛架工具匣1): Move selected piece (arrow: click, box, or Ctrl+click to select); zoom buttons for marker width, all pieces on the marker and the whole marker; Full length marker; Limit rotation; Limit flip; Zoom In (click or box; right-click back, hold right to pan); Clean marker (all pieces back to the list); Measure (two clicks: dX, dY, D in the status bar); Rotate piece any angle; Rotate 90 degree; Flip Horizintally (sic); Flip vertically; Text (on a piece); Marker Text (on empty fabric, shown if "Show Marker Text" is ticked); Group; Ungroup; set selected patern's (sic) buffer (spacing round a piece).

**Right column** (唛架工具匣2): Show Width / all Pieces / whole Aided marker (views of the auxiliary marker); Unfold piece; Right, Left, Bottom, Top Fold (for tubular or folded fabric: even plies, face to face); Cut order Setup (order for an automatic cutter; Ctrl+click a piece to number it); Draw Rectangle (guide box that prints; right-click its edge to delete); Overlapped checking (click an overlapping piece for the amount); Define layer (which of two overlapping pieces is plotted whole); Cap Nest; Same proportion in Marker and Aided marker; Place piece to aided marker; Clean Aided Marker; Zoom Piece (by a percentage; a positive figure shrinks, negative enlarges).

**Other tool bars** (View through Options > Toolbars and Windows): cut a marker piece; plaid matching for the cutter; fit overlapping pieces into nearby gaps; change spacing; change marker width and renest; "shake" the marker leftwards to gain fabric; bind pieces together / release; fix pieces in place / release; show bound or fixed pieces.

### Menus

| Menu | Items |
|---|---|
| File | New (Ctrl+N), Open (Ctrl+O), Merge (append another marker of the same width), Open a Pattern File, OPen HP-GL File and Close HP-GL File (view or plot a `.plt`), output to dxf (box "Export dxf file" with a check box for outline characters), Load .PLT file (HPGL or cutter file), Depart with single / multiple Material (split an order into several markers by sizes or fabrics), Seperate (sic) Pieces according to Material, Calculation File (new or open, single or multiple material: fabric needed for an order), Save (Ctrl+S), Save as (Ctrl+A), Save Current Nesting, Cancel Crypt (remove a password), Size Exchange, Refresh, Plot, batch plotting, Plot Preview (plot selected pages of a long marker), Export Bitmap (`.bmp` picture with marker data), Printer Setup, Print Marker (setup, preview, print, multi-line, background form, batch), Print Information (the marker's data sheet), recent files, Exit (Alt+F4) |
| Piece | Information (I or Ctrl+I), Flip piece (Shift+F), Rotate (Shift+R), Cut (Shift+U), Delete (Shift+D), Rotate Piece on Marker, Internals and Global Internals (notches, drills and other marks of one piece or all), Edit Weave Line (grainline position and length) and of All Pieces, Set all pieces's count to 1 |
| Marker | Clear Marker (Ctrl+C), Clear Selected Pieces (Del), Select All / Folded (top, bottom, left, all) / Current Piece current size / Current Piece all sizes / All pieces current size / fixed pieces, Check Overlapped Pieces, Check Current Solution (sets placed and not placed), Define Marker (Ctrl+M), Define Material Pattern (fabric picture), Fix Marker Length, Refererce (sic) Marker, Define Baseline (guide lines to align to), Define Enter Line (where a multi-line printout breaks), Define Stripes (check and stripe spacing; pieces need notches or drills as match marks), Align (left, right, top, bottom, horizontal or vertical centre), Rearrange Auxiliary Marker (F3), Work Units, Refresh (F5) |
| Options | Parameter, Adjust Stripe (matching on/off), Show Stripe, Show Base Line, Show Marker Text, Show Marker's Pattern, Show Piece's Pattern, Limit Rotation, Limit Flip, Round After Rotation (snap to 0/90/180/270° within 6°), Pieces on Marker (what is written on pieces), Marker Full Length, Zoom All Pieces on Marker, Colors, Fonts, Toolbars and Windows (Alt+0 to Alt+5), Auto Save, Custom Toolbar |
| Nesting | Stop; Start AutoNesting; Group AutoNest (nest in sections of a given length and gap, for cutting plotters); Setup Parameters (speed; fill holes in placed pieces); Time Nest (run for a set time or target efficiency); Duplicate ALL and Duplicate & Reverse All (place the remaining sets like the placed ones, or turned 180°); Duplicate Selected and Reverse Selected (F4 in the manual); Rotate 180 degree for all pieces of a set (F4); Report; SuperNest (longer optimising run, 3–10 minutes recommended, with target efficiency and shade-variation options); Nest in queue. Some are grey until pieces are placed |
| Cutter | Edit Cutting Order, Auto Set Cutting Order, set symmmetry (sic) cut |
| Calculate | Calculate Material Weight (width × length × plies × unit weight), Calculate Efficiency and Marker Length (length needed for a chosen efficiency) |
| Cap Nesting | Setup, Estimate Material, Nest (die-cut layouts of small parts such as cap panels, in normal, head-to-tail or staggered rows) |
| System Setup | Language: Simplified or Traditional Chinese, English, Thailand, Spanish, Korean, Spanish (Argentina); record dialogue place |
| About | About |

**Setup Parameters** (Options > Parameter) has pages for nesting, piece, display, plot/print and default folders.

**Moving and turning a placed piece.** Click it (it becomes hatched), then:

| Key | Action |
|---|---|
| W, X, A, D (or numeric keypad 8, 2, 4, 6) | slide up, down, left, right until it meets a piece or the edge of the marker (with nothing in the way it goes to the far end, 15 m away here). With Num Lock on they move in steps |
| Left arrow | slide left in the same way (the other arrows likewise) |
| S or keypad 5, or right-click | turn: 180° was seen with Limit rotation off, 90° on another marker; the setting "keyboard rotation follows the piece's limits" decides |
| F4 | turn the whole set 180° |
| Q / E (keypad 7 / 9) | flip top to bottom / left to right |
| Z / C (keypad 1 / 3) | turn a small step clockwise / anticlockwise |
| Delete | back to the list |

While the Limit rotation button (left column) is pressed, the turn keys may do nothing.

**Other keys.** Ctrl+N, O, S, A new, open, save, save as; Ctrl+Z undo, Ctrl+X redo; Ctrl+C clear the marker (asks "Delete All Pieces on Marker?"); Ctrl+M Define Marker. From the program's shortcut table: Ctrl+I or Ctrl+T piece information (plain I did nothing, though the menu shows it), F3 rearrange the auxiliary marker, F5 refresh, F6 duplicate the selected pieces; Alt+1…5 and Alt+0 show tool bars. Space held switches to zoom. The manual also lists Ctrl+T and Ctrl+R for splitting an order by fabric, which the shortcut table does not bear out.

## Files

| File | What it is |
|---|---|
| `.dgs` | Design file: draft, pieces, size table, grading. Binary; begins with `EGPRp`. Point coordinates are stored as 32-bit integers in units of 0.001 cm, y downward |
| `.bak` | Previous version, written beside the file when you save over it |
| `.mkr` | Marker file. It records the full path of the pattern files it was made from |
| `.dxf` + `.rul` | AAMA/ASTM exchange: geometry and grade rules |
| `.plt` | HP-GL plot |
| `.HLP` | the maker's manual (Chinese) |

`.dgs` and `.mkr` files written by this edition reopen in it. The manual says RP-DGS opens `.dgs` and the marker program also PTN and PDS style files; it says nothing reliable about older versions, so try a copy.

## Traps

- When scripting the program with xdotool (Wine or Linux), send function keys by keycode (F4 is `xdotool key 70`): by name they can arrive with Alt, and Alt+F4 closes the program without asking to save.
- Both programs prefill the file name box (`noname`, `Untitled`), and typing inserts into it: select the whole name first, or you get files called `mynamenoname.dgs`.
- **Black drawing area under Wine**: virtual desktop, and `UseEGL`=`N` (see Installing).
- Scissors add a 1 cm seam allowance by themselves; your draft measurements are the net (sewing) line, the dotted line outside is the cutting line.
- The base size's default name is Chinese and looks like `»ùÂë` on an English system. Rename it in the size table.
- Intelligent pen: right-click after the first point changes T-square and free mode and the mode stays.
- CR arc draws a circle only with Shift.
- Rotate, Mirror and Move **copy** by default.
- The Eraser deletes without asking.
- Imported pieces may be hidden until clicked in the list.
- Saving over a file asks "File already exists. Do you want to replace it?".
- In the Plot setup, choose a paper size before OK.
- DXF export renames pieces to Piece1, Piece2 ...
- In the marker program the first Ctrl+S of a new marker can open two "Save As" boxes: save in one and close the other.
