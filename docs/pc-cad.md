# Using PC-CAD 3.31 (PC-98 DOS, 1998)

[![A mask for darkroom test strips](pictures/pc-cad.png)](https://youtu.be/aUi49-Jnvls)

PC-CAD is M. Shirata’s (白田正明) keyboard-driven 2D layout editor for NEC PC-98 DOS. A drawing is a library of named **cells**. Each cell can hold shapes and text on 64 numbered layers, as well as placements of other cells. The editor suits exact coordinates, repeated patterns and GDSII exchange. All curves are approximated by straight segments.

This manual uses the stock command names from the 1998 Japanese shareware archive. The exercises, prompts and compatibility findings come from tests in DOSBox-X. The command tables also explain modes from the bundled `PC-CAD.CMD` and `PC-CAD.DOC`. Treat modes explicitly marked as documented-only as instructions to try on a copy. [Archived release listing](https://discmaster.textfiles.com/browse/28642)

There's a [film of drawing a mask for darkroom test strips](https://youtu.be/aUi49-Jnvls) in it.

## Start and find your way around

Keep `PC-CAD.EXE`, `PC-CAD.CMD`, `PC-CAD.INI`, `MOUSE.COM` and `MOJIDATA.DAT` together in a writable DOS directory. Start `MOUSE`, then `PC-CAD`. The original manual reports testing on an Epson PC-486GR + ODP (PC-9800 compatible), MS-DOS 6.2, with 640 KB conventional memory, 9 MB additional memory and a 640 × 400 screen. In DOSBox-X, use PC-98 mode, code page 932 and 8 MB of memory. Mount the program directory on a writable guest drive and run the two commands from that directory. Keep the optional `AUTO.MAC` elsewhere for a clean start. PC-CAD runs it as soon as it launches, and the supplied one starts the New Year demo and eventually exits.

The archive’s `PC-CAD.DOC` describes a per-run time limit in the sample build, with full operation during that time. Save and close the library at regular intervals. The documentation identifies the historical registration route as Nifty-Serve `JCD02572` and SWREG 7415. The shareware archive is the copy located for this work. A separately registered build or a current registration route has yet to be located.

- The **left pane** has a green `?` command prompt and scrollback. Type a command and press Enter. Use Up and Down for previous input. The program accepts upper or lower case and an unambiguous prefix. Use full names in macros so edits to the command file are less likely to create ambiguity. `CLS` clears the pane.
- The **right pane** is the canvas. The top line shows the file, cell, input layer and cursor coordinates. A black canvas can mean an empty cell, a filter, or a view pointing far from the drawing. Check the file and cell first, then use `VLAYER`, `KIND 1023`, `DISALL` and `REDISPLAY`. For child geometry also check `SMOLD`, `AMOLD` and `NEST`.
- The strip has boxes labeled `LIB`, `CEL`, `WIN`, `GSC`, `LAY`, `FIL`, three narrow symbol boxes, `EDIT`, `OBJ` and `PAR`. They refer to file, cell, view, snap, layer/fill, editing and object parameters. The archive’s INI documents configurable command boxes. Clicks on the strip did not open usable menus in the tested emulator. The tables below give the typed controls.
- `LISTCELLS` opens a chooser titled セル名 (cell name). Enter accepts the highlighted entry. `TREE` opens a similar list with indentation and depth for references. Escape can leave a point prompt or chooser. An empty Enter at the multi-point `TEMPORARY` prompt finishes the point list. Check that you are back at `?` before typing a new command.
- Common prompts are `File Name:`, `Cell Name:`, `Strings:`, `Win1:` / `Win2:`, `Te1:` and subsequent vertex numbers, and `Point:`. `***ERROR***` can mean input intended for a prompt was interpreted as a command. Very long input scrolls off the right of the command pane. `MARK C` can print the actual temporary vertices.

### Keyboard shortcuts and files that configure the interface

The key assignments below come from the shipped `PC-CAD.CMD`. Host keyboard mappings may affect which key reaches the DOS program. Use typed commands if a shortcut does not reach the guest.

| Key | Shipped assignment |
| --- | --- |
| F1, F2, F3, F4, F5 | `SETWINDOW`, `DISALL`, `ZOOM`, `CENTER`, `REDISPLAY` |
| F6, F7, F8, F9, F10 | `CKP`, `ABSMOLD`, `MARK`, `GSCALE`, `EXIT` |
| Shift+F1 through Shift+F4 | `OPENFILE`, `OCELL`, `NEWFILE`, `NCELL` |
| Shift+F5 through Shift+F10 | Unassigned in the shipped command table. |
| Ctrl+F7 | Documented to cycle the footer through F1–F10, Shift+F1–F10 and hidden. The footer did not appear with the host mapping used here. |

`PC-CAD.CMD` defines commands by function number. Its `#` lines describe the parameters and macro syntax in Japanese. `COMMANDLIST` is meant to show that file, but returned to the prompt in this build. Open the file directly using Shift-JIS/CP932. `FUNCTION` is meant to list assignments. `FUNCTION n string` is documented to assign up to 15 characters to slot 1–20. The file uses a backslash in its multi-command example (`FUNCTION 4 PUT\GET`), corresponding to the Japanese description of a line-break character. This release responded that `FUNCTION` requires version 4.22 or later. If changing names or assignments in a private `PC-CAD.CMD`, keep the numeric function codes, avoid duplicate names or numbers, and preserve DOS text encoding and CRLF endings.

`PC-CAD.INI` contains `[Command_Box]` entries `Box_1` through `Box_13` and a `[Graphic_Window]` section. The INI notes that boxes 2–5 and 13 accept up to ten assignments, boxes 7–9 one each, and an apostrophe inserts a carriage return. The example `Box_5= 22', 23, 24` points to the layer visibility, selection and fill functions. Empty entries use the program defaults. The CMD, using the executable name `WPC-CAD.EXE`, describes `/W` and `/B` startup switches for a persistent white or black background. With `PC-CAD RECT.CAD /W`, the DOS executable opened the library and kept the black canvas. You still have to open a cell to see its geometry.

## First drawing

At the green prompt, type one line per Enter. This makes a native library `PLATE.CAD` with a rectangle and a path in cell `TOP`. The red preview is the **temporary object**. `PUT` commits it to the cell and active input layer.

```text
NEWFILE
PLATE
NCELL
TOP
GOFF
SETWINDOW
-5 -5
30 20
LAYER 2
ELEMENT 3
TEMPORARY 2 3 15 8
PUT
LAYER 1
ELEMENT 5
WIDTH 0
LTYPE 0
TEMPORARY 4 11 11 11 16 16
PUT
CLOSEFILE
```

To check the save, use `OPENFILE`, enter `PLATE`, use `OCELL`, and enter `TOP`. A second cell called `SIDE` can help the stream exporter retain the working cell. Use `NCELL`, `SIDE`, then `CLOSEFILE` if you plan to export. To inspect somebody else's file, work on a copy and close with `CLOSEFILE 0` when finished. Check the title even after closing. Some releases leave the last image or cell name on screen.

### File and cell commands

| Command | Operation |
| --- | --- |
| `EXIT` | Ends PC-CAD after a confirmation. Close and save explicitly first. |
| `NEWFILE` | Prompts for a DOS base name and opens a new library. Use a fresh 8-character-or-shorter ASCII name. |
| `OPENFILE [n]` | Prompts for an existing native library. The CMD describes `0` as a mouse chooser. It still gave a filename prompt in this setup. For repeatable work type the base name at the separate prompt. |
| `CLOSEFILE [n]` | Writes the library and closes it. `0` discards modifications. Other values and omission save. |
| `NCELL` | Prompts for a new cell name and makes that cell current. Choose a short, unique name without spaces. |
| `OCELL [0 or 1]` | Prompts for an existing cell and opens it. Use ordinary `OCELL` for editing. The documented ordinary mode sets `KIND 1023`, `AMOLD 1` and `SMOLD 1`. Mode `1` uses reference/array frames with their contents off for a faster open. |
| `COPYCELL`, `RCELL`, `DCELL`, `UCELL` | Documented as duplicate, rename, delete and restore a deleted cell. These returned directly to the prompt in the DOS test. To duplicate geometry use `GET`, `TOCELL` and `UNGET` for each element, or place the source as a reference. |
| `LISTCELLS` | Lists library cells. Accept a name to open the cell. |
| `TREE`, `OLDTREE` | `TREE` shows the current cell’s reference tree and writes a numbered `TREE000.TXT`-style file. `OLDTREE` is documented to view a previous tree. It returned to the prompt in this setup. |
| `XFER` | Documented as copying cells between libraries. It returned to the prompt in the DOS test. |
| `OPTIMIZE [n]` | Documented file cleanup. `0` retains traces of deleted cells, `1` drops them and `2` (execution-speed optimization) is marked unavailable in the CMD. On a scratch copy of `EDIT`, mode 0 followed by saving tightened the cell bounds and retained the inactive path record. Mode 1 did not remove a deleted object's record either; the command file speaks of deleted cells only. |

### View controls

| Command | Operation |
| --- | --- |
| `CLS` | Clears command history from the visible pane. |
| `DISALL` | Fits the current cell to the canvas. Use it after drawing outside the view. |
| `SETWINDOW` | Prompts for two opposite corners in drawing coordinates. The canvas fits the resulting frame. |
| `ZOOM [n]` | Multiplies the view scale. Use `ZOOM 2` to zoom in twofold or `ZOOM .5` to zoom out. With no number it asks for the factor at `Zoom Up:`. |
| `REDISPLAY` | Redraws the current frame. Use after changing visibility, styles, and after a temporary preview leaves marks. |
| `CENTER [n]`, `POSITION n` | `CENTER` asks for a point and pans it to an anchor selected by `POSITION`. Supply a number to override the anchor for one operation. `0` is center. `1` through `8` run around the edges from lower left through bottom center, lower right, right center, upper right, top center, upper left and left center. |

### Coordinates, snapping and measurement

Type points as two space-separated numbers. X goes right and Y goes up. Signed decimals are accepted. The file stores vertices in 0.001-unit steps, and the manual gives a signed range of −2,147,483.648 through 2,147,483.647. Pick one physical unit for your library. Stream export uses its own unit convention.

| Command | Operation |
| --- | --- |
| `GSCALE n` | Sets the coordinate rounding pitch for mouse entry. |
| `GRID n`, `GON`, `GOFF` | Set the visible dot spacing factor, show dots, or hide them. The CMD describes `GRID 1` as one dot per snap position. At small screen spacing PC-CAD can suppress dots. |
| `CURSOR n` | Sets the length of the crosshair used at coordinate prompts. |
| `MARK` | Marks all temporary vertices. Use `MARK n` for vertex number n, `MARK x y` for an arbitrary position, and `MARK C` to print temporary coordinates. `MARK C 2 4` prints vertices 2 through 4. Marks are screen aids. |
| `ABSMOLD n` | Selects the coordinate reference. The CMD describes modes `0` through `3` as origin, preceding point, first point, and a specified point. In mode 1, the typed `TEMPORARY` pairs in `TOCOPY` were still stored as absolute positions. Use `ABSMOLD 0` when following the examples here. |
| `CKP`, `LOCATION n` | Query a drawing point. `LOCATION 0` sends the result to the command pane, `1` requests a dedicated window. |
| `CROSSPOINT` | Computes the intersection of two indicated straight edges. |
| `TLOCK n` | `0` free, `1` force 45° directions, `2` force 90°, `3` insert right-angle corners. In mode 3 the prompted path from (2,2) through (12,7) to (14,10) gained intermediate points (12,2) and (14,7). Return to `TLOCK 0` for free entry. |

The command prompt also accepts arithmetic. Try `3 + 3`, `2 3 + 4 5` for component-wise addition, `sin(30)`, `cos(60)`, `tan(45)`, `atan(1 1)`, `hyp(3 4)`, or `pow(2 0.5)`. Trigonometric angle input is in degrees. The CMD shows expressions at a coordinate prompt too. For example, `200 200 * -1 1` at `CENTER` gives (−200,200).

## Draft ordinary shapes

State carries forward. Set `ELEMENT`, `LAYER` and the relevant options explicitly before a new kind of object. `TEMPORARY` accepts coordinates on the command line or prompts for them. The CMD gives a limit of 200 temporary vertices. Two corners complete a rectangle, and a single point places text or a reference. For a path or area typed one pair at a time, press Enter at an empty vertex prompt. Use `BACK` or `CLEAR` to correct the preview, then `PUT` to store it.

| `ELEMENT n` | Object and entry |
| --- | --- |
| `0` | Array reference. Set the target, transform and `APARAM`. Supply one placement point. |
| `1` | Single reference. Set the target and transform. Supply one placement point. |
| `2` | Text string. Set the string and transform. Supply one anchor point. |
| `3` | Rectangle. Supply opposite corners. |
| `4` | Area. Enter a boundary, repeating the first point at the end. For a triangle use `TEMPORARY -2 2 11 2 7 12 -2 2`. |
| `5` | Path. Enter a sequence of two or more points. `WIDTH 0` draws only the centerline. Set positive width for a band. |

`LAYER n` selects the input layer (0–63). Codes 64–70 are reserved by the program. `WIDTH n` sets the next path’s width. On a finite-width path, `LTYPE 0` keeps the ends at the supplied vertices, and `LTYPE 1` extends them. `ACUTEMOLD 0` allows acute outline corners to continue to a point. `ACUTEMOLD 1` clips acute tips according to the CMD. `OUTLINES 0` shows both centerline and outline, `1` hides the outline, and `2` hides the centerline. These last commands affect thick path appearance. `ACUTEMOLD` is 1 (clip) at the start.

### Arcs and ellipses

Choose a path, then use `SETARC form direction segments`. Form `0` is circular and `1` elliptical. Direction `0` is counterclockwise and `1` clockwise. `0` segments requests automatic subdivision. Other values determine the nominal full-circle subdivision. Use more segments for smoother outlines and expect larger drawings.

```text
ELEMENT 5
LAYER 5
WIDTH 0
SETARC 0 0 12
ARC
15 5
5 5
5 15
PUT
```

The three points are start, center and end. This gives a 90° arc with three straight pieces. For a quarter ellipse use `SETARC 1 0 12` and points (15,5), (5,5), (5,10). `ARC` adds vertices in the temporary object, so it can also extend a boundary you are building. To make a closed rounded outline, use `ELEMENT 4`, append straight runs and arc points, and include closure before `PUT`. The saved objects contain the resulting vertices. Increase resolution by rebuilding the shape.

### Text and geometric lettering

- **Editable text.** Use `ELEMENT 2`, `TEXTSTRING`, and type the text at `Strings:`. Set `MAGNIFY` for the multiplier and `ANGLE` in degrees. For example, use `LAYER 3`, string `TAG`, `MAGNIFY 3`, `ANGLE 30`, `TEMPORARY 3 4`, `PUT`. `HIGHTEXT` sets the editor’s base text height. `TBMOLD 0` hides text anchors. Values 1–12 show them through the selected depth, with 1 for the current cell. `REFLECTION 1` mirrors the text's position about its baseline (it then hangs below the anchor; the letters stay readable). In a macro, a text keeps at most 68 characters, an empty reply stores nothing, and only what follows an apostrophe is kept (`AB'CD` gives `CD`).
- **Polygon lettering.** Use `LAYER 3` and `MOJI 8 10 P`, then enter `A` at `Strings:` and `4 17` at `Position:`. The number pair is letter height and advance pitch. `P` makes a positive glyph and `N` makes a negative glyph. The default is 180, 180, P. Omitted settings reuse the preceding values. `MOJI` writes areas directly, with no `PUT`. The saved letters are editable as geometry. The original CMD describes alphanumeric glyphs and a romanized input mode after `{` in a string. Romanized input was outside the lettering test. The bundled `MOJIDATA.DAT` supplies the geometry.

The drawing has a coordinate query and a text tool. To add a dimension manually, draw extension and measurement lines, use `CKP` or the arithmetic prompt for the distance, then place the numeric label with text. The command table has no associative dimension entity.

## Layer and display control

Layer visibility, permission to pick geometry, and hatch display are independent. A layer style applies to all objects on that layer. `LAYER` changes where the next ordinary shape goes, and `SLAYER` controls which stored objects you can pick. Use `REDISPLAY` after changing styles. Colours and hatches are native display attributes. GDSII keeps numeric layers and geometry. Display settings (colours, line styles, hatching, layer sets, `STEP`, `FMOLD`, `GSCALE`, `GRID`, dots, `HIGHTEXT`, `SMOLD`, `BMOLD`, `ACUTEMOLD`) are **not reset by `NEWFILE`**: they carry over from the last file in the session and are saved with the next one. Restart PC-CAD for a clean start. `OUTLINES`, `KIND` and `WIDTH` are not saved in the file.

| Command | Operation |
| --- | --- |
| `VLAYER [list]`, `SLAYER [list]`, `FLAYER [list]` | Set visible, selectable and filled layer sets. A space-separated list selects individual layers. Omitting the list sets all layers in that category. |
| `AVLAYER [list]`, `ASLAYER [list]`, `AFLAYER [list]` | Add those layer numbers to the visible, selectable or filled set. A negative value removes the layer. Only `AVLAYER` also accepts `64` for array frames and `65` for single-reference frames. |
| `UPLAYER [n]` | Repaints over the current image. Give a layer number to overlay that layer. The supplied demo also uses it without a number. |
| `LFILL [list]`, `RFILL [list]` | Assign left or right diagonal hatching to the layers. Omitting the layer list addresses all layers. Use `AFLAYER -n` to turn a layer’s fill off. Every layer starts with hatching on in the `RFILL` direction (lines like `/`), so a new closed shape is hatched. `LFILL` gives lines like `\`. |
| `STEP n`, `FMOLD 0/1` | Change hatch spacing and turn the fill display master switch off or on. `FMOLD 1` restores each layer’s fill settings. |
| `WSTEP`, `WFLAYERSET` | Documented per-layer hatch spacing and fill dialogs. During the probe they showed a message listing layers in the current cell (今セルに存在している層は) and returned to the prompt. |
| `WVLAYERSET`, `WCOLORSET` | Documented layer visibility/selection and layer colour dialogs. They returned to the prompt in this build. Use the typed layer set and colour commands. |
| `SOLID`, `DASH`, `DOT`, `D1DASH`, `D2DASH` | Assign solid, dashed, dotted, one-dot-chain or two-dot-chain outlines. Follow with layer numbers or omit them for all layers. |
| `RED`, `BLUE`, `YELLOW`, `CYAN`, `GREEN`, `MMAGENTA`, `WHITE` | Set bright colours on listed layers. The extra M in `MMAGENTA` is in the stock command. A colour command with no layers has no effect. |
| `DRED`, `DBLUE`, `DYELLOW`, `DCYAN`, `DGREEN`, `DMAGENTA`, `DWHITE` | Corresponding dark colours. `DWHITE` is gray. |
| `LNAME [n name]` | Names layer n with up to 20 characters. Bare `LNAME` is documented to list layer names. Use ASCII for predictable byte length. |

For a quick presentation try `VLAYER 2 4`, `RED 2`, `DASH 2`, `LFILL 2`, `RFILL 4`, `STEP 100`, `FMOLD 1` and `REDISPLAY`. Restore all visibility with `VLAYER`.

### Filter by object type

`KIND` combines bit values. A positive sum enables the included bits, a negative sum clears them, and `KIND 1023` enables all. A disabled bit overrides layer and reference options. An enabled bit still depends on those options.

| Kind | Pick | Show |
| --- | ---: | ---: |
| Array | 1 | 32 |
| Single reference | 2 | 64 |
| Text | 4 | 128 |
| Area (including rectangles) | 8 | 256 |
| Path | 16 | 512 |

For example, `KIND -4` prevents picking text while leaving it visible. Restore `KIND 1023` and bare `SLAYER` if a visible element will not select.

## Make and reuse cells

Draw the reusable part around the origin of a named cell. The origin becomes the base for every placement. This example starts in an open library. It creates the part and a parent with a 3 × 2 array.

```text
NCELL
PART
LAYER 2
ELEMENT 3
TEMPORARY 0 0 4 2
PUT
NCELL
PARENT
ELEMENT 0
BASENAME PART
ANGLE 0
MAGNIFY 1
REFLECTION 0
APARAM 3 2 9 11
TEMPORARY 1 2
PUT
AMOLD 2
DISALL
```

Use `ELEMENT 1` for one placement with the same target and transform commands. `BASENAME name` takes a contiguous cell name, at most 32 bytes per the CMD (Japanese double-byte characters count twice). `REFLECTION 1` mirrors in the local X axis (Y changes sign), before rotation. `ANGLE` supplies degrees and `MAGNIFY` the scale multiplier. `APARAM nX nY pX pY` takes column count, row count, X pitch and Y pitch. With angle 0 the origins above are at x = 1, 10, 19 and y = 2, 13. Reopen the source cell with `OCELL` to edit shared geometry. Edit a parent to change a particular placement. A negative `MAGNIFY` or negative pitch is taken as positive. A name that matches no cell is accepted and saved; only the anchor mark is drawn. An array's pitches turn and mirror with its `ANGLE` and `REFLECTION` but are not multiplied by `MAGNIFY`.

| Command | Operation |
| --- | --- |
| `SMOLD 0/1` | Hide or show single-reference contents. |
| `AMOLD 0/1/2` | Hide all array members, show outer members, or show every member. For the omitted region use the array frame option `AVLAYER 64`. |
| `BMOLD n`, `BNAME n` | Show reference base marks or reference names. `0` hides, `1` starts at the current level, and up to `11` extends the displayed depth. The CMD warns that mirrored names may appear with the wrong orientation. |
| `NEST n` | Limits displayed reference depth to 0–11. Level 0 is the current cell. |
| `TREE` | Check the hierarchy from the current cell. The same target can appear under several parents. |

The supplied manual gives an eleven-level display cutoff even when deeper data is present. Self-references are possible per the manual and can give misleading display. Use unique names and acyclic hierarchies for exchange.

## Edit a shape or placement

Edit in the cell that owns the object. `GET` moves one eligible item into the temporary buffer, where it normally appears red. Pick by typing a point on an edge in response to `Point:`. Picking works on objects in the current cell and is subject to `SLAYER` and `KIND`. To change geometry inside a reference, open its definition with `OCELL`.

For example, make a three-vertex path with `ELEMENT 5`, `WIDTH 0`, `TEMPORARY 1 2 12 2 12 9`, `PUT`. Then use `GET` and select (5,2). Use `MOVE 3`, give (12,9) at `Ms:` and (16,11) at `Mp:`, then `PUT`. The other two vertices stay fixed. Before `PUT`, `UNGET` can restore the selected object. `CLEAR` drops the preview. After a `GET` that can amount to deleting the object.

| Command | Operation |
| --- | --- |
| `CLEAR`, `BACK [n]` | Clear the temporary object, or remove the last n temporary vertices. `BACK` alone removes one and a negative n removes from the start. |
| `PUT`, `GET`, `UNGET` | Commit the preview, fetch an object for editing, or recover the object moved into the preview. `UNGET` is also the documented immediate undo for `JOINT`. |
| `TCOPY` | Commits the temporary object and leaves a copy in the buffer. Use `MOVE 1` and a displacement to position the next copy, then `PUT`. |
| `STRETCH` | Indicate an edge of a temporary area/path at `St:` and a destination at `To:`. Adjacent geometry can change to keep edges joined. |
| `MOVE [n]` | Mode `0` (default) takes a from and to point, `1` takes an XY displacement at `Md:`. The CMD describes `2` as displacement from the chosen vertex, `3` as moving only that vertex, and `4` as deleting that vertex. |
| `VARIATION [n]` | Mode `0` mirrors across the line through two supplied points. `1` takes angle then pivot. `2` takes scale then base point. `3` takes a signed outline offset (over-/undersize). Acute corners can depend on `ACUTEMOLD`. |
| `INSERT` | Joins temporary vertices onto the selected area or path. After the selection point, use `MARK C` to see the concatenated order and `PUT` to keep the result. In `TESTINS`, the joined preview replaced the selected path. |
| `REVERSE [n]` | Reverses temporary vertex order. The CMD also describes `REVERSE n` as rotating a closed area's start to vertex n. A path reverses. |
| `TOCELL name` | Commits the temporary object into the named existing cell and keeps the preview. Omit the name or use an unknown cell and PC-CAD does nothing. |
| `CHANGE` | Converts a temporary path to an outline area or an array to individual references. For a path use a positive `WIDTH` to get a band with an outline. `PUT` after conversion. A single reference cannot be exploded by this command in the documented release. |

### Combine or trim areas

`JOINT` acts on the shape you select and the shape currently in the temporary buffer. For a reproducible example, create and commit a layer 2 area with vertices (2,2), (16,2), (16,12), (2,12), (2,2). Then use layer 4 and preview an area through (11,8), (23,8), (23,18), (11,18), (11,8). Do not commit the second area. Type `JOINT -` and select (8,2) on the stored edge. The stored area on layer 2 loses the overlap. `CLEAR` removes the remaining red tool preview.

| Command | Result on the picked shape |
| --- | --- |
| `JOINT +` or `JOINT` | Union with the temporary shape. |
| `JOINT -` | Subtract the temporary shape. |
| `JOINT #` | Exclusive OR. Keep both non-overlapping portions. |
| `JOINT *` | Intersection. Keep only the overlap. |

All four operators worked on the test areas. The selected object’s layer was retained. The temporary tool remained available. `UNGET` immediately after the operation is the documented way to recover the original.

## Exchange, reports, and printing

### Native `.CAD`

Use `CLOSEFILE` to write, then `OPENFILE` and `OCELL` to read. This guide covers native files written by PC-CAD 3.31 and the supplied sample library. Cross-version native compatibility has yet to be established. Projects with large repetitive layouts benefit from cells and arrays because the reusable geometry is only stored once.

### GDSII `.STR`

1. Save the native library. If your drawing has only one cell, create an empty `SIDE` before saving.
2. Open the saved library again, then open the intended top cell with `OCELL`.
3. At the command prompt use `STROUT PLATE` (or another unused DOS basename). It writes `PLATE.STR` and a text `PLATE.LIS` report. The exporter in this copy identifies itself as 4.22. It writes GDSII library version 3, with 0.001 drawing units per database unit and a physical database unit of 1 nm.
4. Check the actual contents. In tests the command could print `nomal end` and still omit a cell. An empty trailing cell, saving, and exporting as its own command after an interactive reopen helped. If it still drops geometry, also try `OPENFILE` followed directly by `STROUT`, before opening any cell. That preserved the `MOJI` geometry in `GLYPHS`. Use a fresh output name for retries if the earlier stream is still present.
5. To import, first close the active library. Use `STRIN name` on the stem of a `.STR` file. Use a name with no matching `.CAD` in that directory. Import opens a converted library. Use `LISTCELLS` and `OCELL` to examine it. Save to keep the resulting CAD file, or discard it with `CLOSEFILE 0`.

`STRIN name n`, `STROUT name n` and `DXFIN name n` have an optional sort position per the CMD (0–99, negative for descending). The optional sorting was outside the exchange tests. The GDSII round trips kept numeric layers, text, paths, boundaries, and cell placements. Rectangles become boundaries. Layer names, colours, dash styles and hatch settings belong to the native file.

**Check arrays after `STROUT`.** With `MAGNIFY` other than 1 the exported array pitches are multiplied by the scale, and with `REFLECTION 1` the row spacing comes out wrong. The screen and the `.CAD` file are right. For such a design, use single placements.

### DXF input

Close the current drawing and put a DOS-named ASCII DXF in the working directory. Use `DXFIN R12` for `R12.DXF`, then use `LISTCELLS`. In the R12/AC1009 import test, PC-CAD created a cell called `ENTITIES`. `OCELL`, `ENTITIES`, `DISALL` shows the imported drawing. `CLOSEFILE` saves the converted CAD file. The `.LIS` report is a separate text output.

The original example uses LINE, CIRCLE, ARC and TEXT. Import made a straight path, a 32-segment closed area, an eight-segment open arc path, and an editable string. Named layer tags in that input, which has no DXF layer table, all mapped to layer 0. The 15° DXF text rotation came in as 0°. Check received drawings against the source before relying on those attributes. The command file lists only DXF input. Other DXF versions, binary DXF, entity types beyond those four, blocks and layer-mapping options have yet to be verified. The CMD also mentions an external `V3TO.EXE` for CANDY4 vectors and possible future format support. The converter is absent from the archive.

A second test with other entities showed these traps. A `BLOCK` does not become a cell: its lines land in `ENTITIES`, and each `INSERT` becomes a placement of a cell that is not there. A closed `POLYLINE` loses its closing side. `SOLID` becomes an area. `POINT` and `TRACE` are dropped. Layers from a layer table are numbered from 1 in table order, and their names get a stray carriage return. A `TEXT` with no angle took the angle of the `INSERT` before it.

### Reports and hard copy

`TREE` produces a numbered text tree. Stream and DXF commands produce `.LIS` reports next to their output. These text files describe the run and cell names. For hard copy the documented options are `PRINT 0` (omit white lines), `PRINT 1` (white prints black), and `PRINT 2` (white and gray print black). PC-CAD showed プリンタの準備ができていません (“printer is not ready”) in both the default emulator configuration and a trial with a DOSBox-X virtual printer. The supplied DOC describes a simplified layout tool without plotter output.

## Automate repeated work

`RUN name` reads `name.MAC` from the working directory. Use ASCII or CP932, DOS CRLF line endings and lines at most 80 bytes. The supplied files also carry a DOS end-of-file byte, Ctrl+Z. A macro can send commands and prompt responses line by line. For example, with a fresh `MPLATE.MAC` and no drawing open, `RUN MPLATE` runs this original recipe.

```text
# Make a small plate
? NEWFILE
PLATE
? NCELL
TOP
? ELEMENT 3
? LAYER 2
? TEMPORARY 2 3 15 8
? PUT
? CLOSEFILE
```

| Macro syntax | Meaning in the CMD file |
| --- | --- |
| `# comment`, `$label` | Comment or branch destination. |
| `? command args`, bare line | A leading `?` ends the previous input mode and starts a command. A bare line is fed to the current mode as-is. It can be a command if the program is waiting for one. |
| `ECHO$ message`, `INKEY$ "message" &VAR` | Print a message, or wait for key input with an optional symbol. Quotes help when the message contains symbol characters. The samples use `INKEY$!` for an explicit pause. |
| `&VAR = expression`, `SYMBOL &VAR` | Assign a macro variable or inspect its definition from the editor. |
| `GOTO#! expression $label` | Jump if the first value is nonzero. If the expression is missing or invalid the jump is unconditional. |
| `GOTO#0`, `GOTO#-`, `GOTO#+` | Jump on zero, negative or positive. Follow with expression and target label. An omitted target does nothing. An unknown label ends the macro. |

The `PC-CAD.CMD` table can register additional macro commands using unused function numbers and names. The last three supplied entries are macro shortcuts. They depend on files in the run directory.

| Entry or file | Action |
| --- | --- |
| `AUTO.MAC` | Startup demo. Runs against the bundled `NEW.CAD` and opens cells including ねずみ (mouse), もち (rice cake) and はがき (postcard). Keep original sample files in a scratch directory when running demos. |
| `DEMO [$label]` / `DEMO.MAC` | Opens `NEW.CAD` and steps through display and layer options. `DEMO $step2` starts at its second label. |
| `RECT` / `RECT.MAC` | Clears the preview, sets `ELEMENT 3`, then invites layer/coordinate input. Use `ELEMENT 3` and `TEMPORARY` directly without the macro file. |
| `DIRECTORY` / `DIRECTOR.MAC` | Wrapper for `LISTCELLS`. |
| `RUN SAMPLE` / `SAMPLE.MAC` | Builds a sample library with path, arc, fill, reference and lettering commands. The last demonstration makes circular placements with trigonometry and a loop. |
| `RUN TEST` / `TEST.MAC` | Demonstrates rotating placements around a circle. Expects an open library with a cell named 星 (star). |

## Quick recovery and compatibility

| Symptom | What to check |
| --- | --- |
| Shape is red and disappears after a redraw or cell change | `PUT` commits the temporary object. `MARK C` confirms what vertices are waiting. A closed area needs enough points and a repeated start point. |
| Cannot select a visible shape | Open its definition if it belongs to a child cell. Set `SLAYER` and `KIND 1023`. Pick a point on the line or boundary. |
| File looks empty or only frames are visible | Use `OCELL` in its regular mode, restore `VLAYER`, set `SMOLD 1`, `AMOLD 2`, `NEST 11`, and use `DISALL`. |
| Numeric entry makes an unexpected right-angle shape | Check `ABSMOLD 0` and `TLOCK 0`. Use `MARK C` before committing. |
| Command appears in `PC-CAD.CMD` but gives no prompt | The DOS file includes descriptions of UI functions that are silent or unavailable in this executable. See the file, layer and keyboard tables for observed behavior. |
| Stream or DXF conversion prints `nomal end` but appears empty | Check for cells with `LISTCELLS` and confirm geometry inside them. Use a fresh import basename and retry export after a native reopen if needed. |
| Japanese text looks scrambled in a host editor | Read bundled documentation and macros as CP932. The NEC display font and the drawing glyph data are different resources. |
| Drawing area is visibly stretched on a physical display | The original manual advises adjusting the display for square pixels at 640 × 400. |

The original examples `LNBASE.CAD`, `RECT.CAD` and their `.STR` counterparts let you compare a single line and rectangle in the native and stream formats.
