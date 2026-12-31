# Using Corel Visual CADD 2.04 (Windows, 1998)

[![A dial plate for a grain mill](pictures/visual-cadd.png)](https://youtu.be/Nil2WGIDmaE)

Visual CADD is a Windows 2D drafting program from Numera Software Corporation, the team behind the Windows successor to Generic CADD. Its native drawings use `.VCD`, and reusable symbols use `.VCS`. Corel distributed this generation. The July 1998 evaluation package opens with IMSI branding and calls itself VisualCadd 2.04. The title bar inside the program says Corel Visual CADD.

This guide follows the 2.04 evaluation build. The bundled printed manual, `VCADD.pdf`, is the first Corel printing and describes the 2.0-era tools. The bundled `VCADD32.HLP` and `VCAPI.HLP` are the command and developer references. The shipped `MENU/custom.mnu`, `ALIAS.CMD` and `CMDEXT.DEF` identify the actual factory menu and aliases. Procedures labeled “manual” are from those sources. The drawing, saving and reopening procedures labeled “tested” are from runs of 2.04.

There's a [film of drawing a dial for a grain mill](https://youtu.be/Nil2WGIDmaE) in it.

## Start and get oriented

Run the `VCadd.exe` self-extractor and installer in your Windows guest. The package targets Windows 95/NT and offers a 30-day evaluation. You can extract `VCADD.pdf` and other installer contents for offline reading with `7z x VCadd.exe`. A fresh Wine 11.0 install stopped with a `GetModuleFileName()` error. If that happens, install in Windows first and retain the installed program with the fonts, DLLs and evaluation components listed in its `Setup.log`. The installed program ran under Wine 11.0. If the toolbars overlap, try maximizing the window and redrawing. [July 1998 cover-disc archive](https://discmaster.textfiles.com/browse/34325)

Run `VCADD32.EXE` from its installation directory and click **Try** on the evaluation screen. A black drawing window, menu bar, horizontal speed bar, vertical tool palette and status line should appear. The left end of the status line asks for the next point, object or parameter. To its right are coordinates, distance, angle, ortho state, coordinate mode and selection count. The active tool can replace part of the speed bar with its own choices. The colored properties button shows the current drawing properties.

Work in the drawing canvas. Commands like `LS` take effect as soon as you type the two letters. Three-letter aliases work the same way. Point entries need **Enter**. If a text field or dialog has focus, click the canvas or dismiss the dialog before using drawing shortcuts. **Esc** abandons the active prompt and returns to selection or exits the tool. Finished segments of a continuous tool can remain. **Space** repeats the last tool. Right-click in the canvas for the active tool's context menu. The left palette groups related tools in flyouts.

A 2.04 installation may show an empty drawing called Drawing-0 or Drawing-1. **File > New** or **Ctrl+N** starts another. Windows are internal to the application. **Window > Tile Vertical**, **Tile Horizontal**, **Cascade**, **Arrange Icons** and **Close All Windows** operate on those windows. The bottom of that menu lists open windows where applicable. Multiple views of one drawing are available through **Zooms > Multiple Views**.

See the [factory command index](#factory-command-index) for the native names and keyboard aliases.

## Draw, save and reopen a line

1. Open a new drawing or start the application with an unused destination as described below. Confirm **ABS** in the status line. Type `MO` if you need absolute mode.
2. Type `LS`. At **Enter First Point**, type `1,2` and press Enter. At the next prompt type `7,5` and press Enter. Esc ends the tool if it remains active.
3. Press **F6** or type `ZA` to fit the line on screen. On this build, the first redraw after opening a maximized window can be delayed. **F9** or `RD` repaints it.
4. **File > Save** or **Ctrl+S** writes the named drawing. For a new unnamed drawing it normally prompts for the destination. **Save As** is where you select a different drawing format or a new name. Set **Save Selected** only if you want the selection exported.
5. Close Visual CADD, start it again, open the file and use **F6** to verify its geometry.

### File dialogs and the filename fallback

Under Wine 11.0, the Open, Save and Save As dialogs could crash because the custom file-dialog hook submitted an OK request before Wine initialized the browser. Changing Wine's emulated Windows version did not resolve the crash. During testing, deferring the early OK in a separate copy of Wine's 32-bit `comdlg32.dll` restored the file, symbol, attribute, style and plot dialogs. Some custom controls still clipped below the standard picker. Use a Windows guest for the original Windows dialogs.

To bypass the picker when opening or saving a native drawing, start `VCADD32.EXE` with a single fully qualified Windows drawing filename as the argument. Use a directory that already exists. An unused `C:\CAD\LINE.VCD` gives the drawing the title **LINE** before the file exists. Draw the geometry and press Ctrl+S to write it. When launching with that name again, Visual CADD reads the file, so open it under a scratch name before making any changes you do not want saved over it. This also lets you open a drawing without visiting the Open picker. This build treated an entire command-line argument containing a VCD path and semicolon-delimited commands as a filename during testing. Give the program the plain path by itself.

## Coordinates, layers and object properties

- **Absolute** (`MO`) is X,Y relative to the drawing origin. X increases rightward and Y upward. **Relative** (`MR`) uses offsets from the last point. **Set Basepoint** (`BP`) chooses a temporary origin and **Basepoint** (`MB`) uses offsets from there. Read the status line before entering a point. The manual also describes polar input as distance followed by `<` and angle, and direct distance entry by pointing in the desired direction and entering the distance. The current numeric and angular settings determine display, precision and input conventions.
- In **Draw > Properties** (`PP`) set the active layer, color, line type and width before creating an object. `CL`, `CP`, `TP` and `WP` access those controls individually. For existing objects, select them and use **Modify > Change** (`CG`), then apply just the properties you intend to change.
- **Utilities > Layer Manager** (`MGL`) lists numbered layers. To rename a layer, select it, type the name in the box above the list and press Enter. Use **Current** or double-click a layer's name to draw on it. A warning appears when you open a drawing that has hidden layers. Use the Display and Hide buttons to manage visibility. The little edit and snap controls affect whether you can select objects or find points on a layer. Current, visible, editable and snappable are distinct states. `AL` and `NL` control all-layer editing and snapping. For a layer-specific color, type or width, set the layer defaults and enable **Use Layer Properties** in System settings. Use **Copy to Layer** after making the destination current.
- **File > Save Style** (`TV`) stores selected categories of settings in a style. Click **Styles** in the Save Style picker to select categories. In the tested Wine layout the top edge of the button is visible just below Cancel. **Load Style** (`TY`) applies them to a drawing. Inspect units, layers, line types, patterns, text, dimension and constraint settings after loading somebody else's style.

## Draw menu

Read the status prompt at each step. The aliases here are factory assignments.

| Group | Tools |
| --- | --- |
| Line | **Single** `LS` takes two endpoints. **Continuous** `LC` takes successive vertices. **Double** `LD` uses two wall widths around a path. **Midline** `ML` is a shipped add-on for locating a line between existing geometry. |
| Rectangle | **2-point** `R2` takes opposite corners of an axis-aligned rectangle. **3-point** `R3` uses a first side and an offset point, so the rectangle can be rotated. |
| Polygons | **Center** `PC` sets regular-polygon side count and center, then size and direction. **Side** `PS` starts from a particular side. **Irregular** `IP` takes successive vertices. The regular polygon controls determine inscribed versus circumscribed size. |
| Circle | **2-point** `C2` uses center and radius point. **3-point** `C3` uses three points on the circumference. **Diameter** `CD` takes opposite rim points. **Ellipse** `EP` uses its axis-defining points. |
| Arc | **Center-Start-Span** `A2` uses a center, start and sweep. **3-point** `A3` goes through start, middle and end. **Elliptical Start-Span** `EA` sets an ellipse and the part of its perimeter to draw. |
| Curve | **Single Bezier** `BS` and **Continuous Bezier** `BC` use endpoint and control points. **Spline Curve** `CV` follows a sequence of fitted points. Control and tangent displays help diagnose the curve. |
| Point | `PO` places an individually selectable point. If it is hard to see, use the display settings or zoom. |
| Text | **Text Line** `TL` provides a single line. **Text Editor** `TE` takes a block of text and its settings. **Text Change** edits the selected text object's properties. |
| Dimension | **Linear** `DL`, **Angular** `DA`, **Radial** `DR`, **Diameter** `DD`, **Ordinate** `DO`, **Leader** `LE`, **Datum** `DU`, and **Dim Change**. See the annotation procedure below. |
| Hatch | **Selection** `HS` uses selected boundary geometry. **Boundary** `HB` traces a boundary. **Seed** `HD` starts inside an enclosed region. **Settings** `HT` controls pattern, angle, spacing/scale and appearance. **Hatch Change** updates an existing hatch. |
| Fill | **Selection** `FS`, **Boundary** `FB` and **Seed** `FD` are the analogous solid-fill tools. |
| Reference Frame | **Create** `RFC` defines a named source region. **Place** `RFP` places a frame instance at a position and scale. **Display Boundary** and **Display Transparent** control its border and transparency. |
| Properties | `PP` opens the drawing property controls. These are also on the speed bar. |

Continuous line, double line, continuous Bézier and spline tools continue accepting input. Use **Pen Up** (`PU`) to stop adding segments or **Close Contour** (`CC`) to join back to the start where supported. The context menu can also offer Undo Vertex (`UV`). Use object snap for a truly closed boundary. A small unnoticed gap can send a seed hatch into a neighboring region.

### Text, dimensions and hatches

**Text workflow (tested).** Type `TL`, place its insertion point, and type in the Text Line field. Enter advances to another line. Press Enter on an empty line to commit the text and then Esc to leave the tool. Set font, height, justification and angle on the Text Settings tab. Set layer and color with the text controls when they differ from the current drawing properties. Native stroke fonts are `.VCF`; TrueType choices come from Windows. Office text on the clipboard can go into the Text Editor. For drawing exchange, map fonts in **Utilities > Import/Export** or use the font converter on a supported source font. Raise the zoom or check the system text threshold if small stroke lettering has reduced on-screen detail.

**Dimensions.** The quickest tested path is `DL`, pick the line, and place the dimension line. You can also snap to two measured points. The factory style can make text and arrows too large for a small part and formats the tested six-inch line as half a foot. Adjust the dimension font height, arrows and units in Settings. The manual also shows horizontal, vertical, aligned and at-angle choices (`D1` through `D4`). The bar also offers single, cumulative and partial sequences (`D5` to `D7`) and horizontal or inline text (`D8`, `D9`). For an angular dimension, identify its sides and place the arc. For radius and diameter, choose the circular object and put the annotation where it can be read. Ordinate dimensions use a datum and report X and/or Y therefrom. Use the dimension and leader settings for arrowheads, extension lengths, precision, scale, tolerance and text. `DE` edits dimensions, and **Dim Change** applies settings to selected dimensions. **Utilities > Measure** is for checking geometry without adding annotations.

**Hatch and fill (manual).** Draw a closed enclosure, select its edges or choose a seed, and apply a hatch or fill. Set hatch direction, angle and scale before committing. For a hole, include the inner boundary in the boundary definition. Check **Save Hatch Vectors** in System settings if exchanging drawings where the receiving application needs the strokes. The displayed pattern, its enclosing entities and generated vectors are distinct parts of the format.

## Edit menu and selection

**Undo** `OO` and **Redo** `RE` include the usual Ctrl+Z and Ctrl+Y. Cut, Copy and Paste on **Edit** use the clipboard. **Modify > Copy** is the operation that makes transformed CAD duplicates within the active drawing.

| Select tool | Effect |
| --- | --- |
| All `SA` | Select every eligible entity. |
| Window `SW` | Two corners. Select entities wholly inside. |
| Crossing `SX` | Two corners. Include entities that cross the frame. |
| Last `SL` | Restore the previous selection list. |
| Object `SB` | Pick one object at a time. |
| Adjoining `SJ` | Select connected entities from a picked object. |
| Layer `SY` | Choose a layer and select its entities. |
| Invert List `IS` | Exchange selected and unselected eligible entities. |
| Clear List `CS` | Release the selection. |
| Selection Filter `SF` | Restrict selection by entity type and properties such as layer. Look here if a visible object will not select. |

The selection tool (`SE`) uses the context-sensitive selection controls. `S1` brings up the selection speed bar for choosing a mode. **Erase Last** (`EL`) removes the last item drawn and **Clear Drawing** (`DX`) clears the drawing. **Modify > Erase** (`ER`) acts on a selection.

## Modify menu

Select the objects first unless a tool specifically asks you to pick them as it works. A reference or handle point determines where a copy or movement is attached.

| Tool | Use |
| --- | --- |
| Linear, Radial, Array, Multiple Copy | `CO` copies by a displacement and can repeat it. `RC` repeats about a center with count and angle. `AC` positions repetitions in rows/columns. `MC` keeps placing more copies. **Copy to Layer** `CY` targets the current layer. |
| Offset `OF` | Specify the distance or use the indicated point and choose which side to duplicate. |
| Erase `ER`, Move `MV` | Delete the selection, or specify its from and to points. |
| Move Point `MP`, Stretch `SS` | Edit a defining point or stretch part of an object or selection. `WS` is the window stretch variant. |
| Scale `SZ`, Fit Scale `FT` | Set a center and scale factor, or show an old and target length by example. |
| Rotate `RO`, Align `AG`, Mirror `MI` | Rotate about a center, move/rotate between corresponding points, or reflect across a line. Confirm copy and original-retention options before committing. |
| Explode `EX`, Change `CG` | Break compounds such as rectangles into editable parts, or replace selected entity properties. Symbols also have their own explode command. |
| Break `BR` | Divide a picked object at the indicated point(s). |
| Extend Single `XT`, Multiple `XM` | Pick the boundary and which end(s) should meet it. |
| Trim Single `TR`, Multiple `TM`, Intersection `IT` | Cut against a picked boundary, or join two lines at their intersection. Read the prompt for which part to keep. `T1` is a secondary multiple-trim command. |
| Fillet `FI`, Chamfer `CH` | Pick each corner-forming edge near the relevant end. Fillet uses a radius (`FR`), chamfer one or two distances (`C0`). Check the preview. |
| Boolean `BO` | Combines closed regions. Choose the operation in the tool and inspect the boundary before accepting. |

**Shortcut Commands** bundles selection and the edit in one action. Factory window aliases are `WE` erase, `WZ` scale, `WG` change, `WH` hatch, `WF` fill, `WM` move, `WC` copy and `WT` rotate. Object aliases are `OE` erase, `OG` change, `OC` copy and `OM` move. Drawing-wide aliases are `DT` rotate, `DG` change and `DZ` scale.

## Snaps and constraints

Invoke these while another tool asks for a point.

| Command | Point or constraint |
| --- | --- |
| Object `SO`, Near Point `NP`, Closest `SC` | An object's defining point, a nearby point, or the closest position along the object. Zoom in if multiple candidates are inside the pick box. |
| Midpoint `SM`, Midpoint of Two Points `S2` | Halfway along an entity or halfway between two independently chosen points. |
| Intersection `SI` | Where picked entities meet. |
| Perpendicular `SP`, Parallel `LL`, Tangent `ST` | Constrain a new point or direction relative to an existing entity. |
| Percentage `SR` | Point at a specified fraction of an entity. |
| Center `SN`, Quadrant `SQ`, Last Point `LP` | Center of round geometry, one of its quadrant points, or the last committed point. |
| Ortho Mode `OR`, Ortho Angle `OA`, Cursor Free `CF`, Increment Snap | Toggle orthogonal/directional locks, set constraint axes, clear the cursor constraint, or restrict increment size. |
| Track and Track End `TK` | Build a point via provisional moves and snaps. Use Track End to commit the tracked location to the running tool. |
| Manual Entry | Absolute `MO`, Relative `MR`, Basepoint `MB`, Set Basepoint `BP`. |
| Grid | Grid Display `GR`, Snap Grid `SG`, Grid Size `GS`, Grid Origin `GO`. Visible grid and snapping are independent toggles. |

## Symbols and attributes

**Symbol > Create Symbol** (`YC`) takes a selection and a handle point. Give the definition a short name, then **Place Symbol** (`YP`) to make instances, controlling angle, X and Y scale and whether to explode on placement. After each one, the bar asks for a symbol again. The drawing's file only keeps definitions that the drawing uses. To nest symbols, tick **Replace original w/ symbol** when you create the inner one, so the selection for the outer one holds an instance of it. A new handle (`NH`) changes how placement grips a definition. **Symbol Manager** (`MGY`) shows the definitions and a preview. Click the required name there, set rotation and scale, then click in the drawing to place it. This was verified with the reloaded BRACKET symbol. **Place Last** (`YL`) repeats the last symbol choice. Use **Load Symbol** (`YO`) for a `.VCS` library definition, and **Save Symbol** (`YS`) to write one for other drawings. Definitions used in the drawing also travel inside its native file.

**Explode Symbol** (`YX`) makes an instance editable as ordinary entities. **Replace** (`YR`) substitutes a different definition and **Remove** (`YV`) removes a definition where the manager permits it. **Symbol Count** counts placed instances. The **Attributes** submenu creates (`TC`), attaches (`TA`), embeds (`TD`), loads (`TO`) and saves (`TS`) attribute definitions. Set the tag, prompt, default value and visibility appropriately. A tag identifies the field, a value can vary per instance, and an invisible attribute can still travel with the drawing.

## Zooms menu

**Redraw** `RD` repaints, **Redraw Window** `RW` repaints a region, and **Backward Redraw** `BA` reverses the repaint order. **All** `ZA` fits the extents, **Window** `ZW` fits two corners, **In** `ZI` and **Out** `ZO` change magnification, **Pan** `PA` moves the view, **Selected** `ZS` fits the selection, **Previous** `ZP` restores a prior view and **Value** `ZU` accepts a numeric factor. **Name View** `NV` stores a view for **Zoom View** `ZN`. **Multiple Views > New View** `VW` creates another view, with **Zoom All Views** and **Redraw All Views** for coordinated refresh. **Bird's Eye View** `ZB` is a navigation overview. These change the view and leave geometry in model coordinates.

## Utilities, settings and customization

- **Settings** (`TBO`) opens tabs for General, Constraints, System, Paths, Numeric, Text, Hatch, Dimension, Dimension Text and Leader. Check drawing units and numeric precision before placing dimensions. The Numeric tab (`TBN`) sets the **Entry & Display Unit**: with Millimeters, what you type is in millimetres, though the file still stores inches. The last slant of vector text and the last hatch pattern carry over into new drawings, even after a restart. Keep the system path pointed at the installed support files. Use distinct writable folders for drawings and symbols. A change to system defaults can affect later documents. Use a style or a template to repeat drawing-specific settings.
- **Import/Export** controls AutoCAD and Generic CADD translators. Choose the intended AutoCAD units, whether to keep color numbers or appearance, what to do with Xrefs, and how to map fonts. Put AutoCAD external references beside their parent drawing. For Generic CADD hatches choose whether to preserve appearance through symbols or use editable Visual CADD patterns. The printed manual describes exporting AutoCAD, Generic CADD and WMF through **Save As**, and opening compatible drawings with the type filter under **Open**.
- **Measure > Distance & Angles** (`MD`) checks a span and direction. **Measure > Area** (`MA`) takes a perimeter. **Layer Manager** and **Text Editor** are also direct items on Utilities.
- **Match Entity** (`ME`) adopts the properties of a picked entity. **Match Tool** (`MT`) also recalls a tool suited to that entity. Check the properties swatch before drawing with the new settings.
- **Tools > Pack Data** (`PD`) compacts drawing data when required. Keep a separate copy before packing a file you are studying. **Object Info** (`OI`) shows a picked object's type, properties and geometry. **Font Converter** converts compatible AutoCAD and Generic CADD vector fonts. **Assign Script** (`AS`) edits shortcut scripts.
- **Toolbars** selects visible or available named bars. **Digitizer > Tablet Mode**, **Align Drawing**, **Dig Scale** (`GM`, `GA`, `GZ`) are for a supported digitizing tablet. Align to known points and set scale before tracing.
- **Scripts (manual).** Enter native command names or aliases with semicolon delimiters, including the final delimiter. `@` pauses for a point/input, `@@` waits for Pen Up from a continuous tool, and `$` reads a named variable. Use Utilities > Tools > Assign Script, choose the key, enter the script, press **Update**, then **OK**. Inspect `SCRIPT.DEF` for shipped examples. The WinHelp API covers native tools and script commands used by external integrations. Startup command-line examples in the printed manual predate this trial.
- **Custom files.** `ALIAS.CMD` maps two- and three-letter keys to native names. `CMDEXT.DEF` adds script-backed commands. `CUSTOM.MNU` defines the pull-down menus, `MOUSEMNU.DEF` and `.POP` files define context menus, `TOOLPAL.CST` defines flyouts and `MAINSBAR.CST` defines the main speed bar. Edit plain text in a working copy, keep a backup, and restart to pick up startup changes. Use **File > Load Menu** (`LM`) to load a menu definition. `HATCHES.HAT` and `LINETYPE.LNT` define hatch patterns and line types. Plot driver/language and pen tables are in `PLOTDRV.DEF`, `PLOTLANG.DEF` and `PENMAP.DEF`.
- **Built-in key assignments.** F2 tracking, F3 ortho, F4 cursor free, F5 zoom window, F6 zoom all, F7 previous zoom, F8 zoom selection, F9 redraw, F11 all-layer editing on and F12 all-layer snapping on. Ctrl+F11 and Ctrl+F12 turn those last two off. Inspect `ALIAS.CMD` for native commands with no public menu item, including point visibility, dimension controls, linetype purge/reload, style/environment, DLL and OLE commands and path variables.

## Other File and Help commands

**Open** (`FO`) opens a drawing in a new document. **Close** (`FC`) closes the current drawing. **Merge** (`FM`) inserts another drawing into the current one, then asks for the placement point. Check units and insertion origin before merging. **Drawing Properties** opens the wizard's drawing property sheet. **Run** (`FU`) launches an external application/file and **Send** hands the drawing to a configured Windows mail service. **Exit** (`FX`) closes the application, prompting as needed for dirty documents.

**Print Setup** (`PT`) picks the Windows printer. **Print** (`PR`) uses the Windows driver and offers settings including selection only, window or extents, scale, orientation, margins, pen/color treatment and date stamp. Preview or print a small scale check before relying on precise output. **Plot** (`PL`) uses the plotter driver, language and pen map. The manual covers direct HP-GL and other plotter languages, plotting to a file, and using reference frames to arrange views at scale on a sheet. To repeat the tested HP-GL example, choose Plot, Fit to Paper and Plot to File, turn off File/Date Stamp and press Plot. Save the PLT in your working directory.

**Help** opens WinHelp. The question-mark tool asks for context help. Text, Dimension and Drawing Wizards step through the corresponding defaults, and **About** identifies the program. The main help index (`VCADD32.CNT`) is divided by command group. Open `VCADD.pdf` for the illustrated tutorial, then the User Guide chapters on setup, layers, drawing, edits, dimensions, text, practical techniques, customization, exchange and printing. The API help covers database entities, symbol definitions, attributes, dialogs, user tools and registry settings.

The example `line.vcd` was also saved as `line.gcd`, `line.dwg`, `line.dxf` and `line.wmf`. The Generic CADD 6.0 file and both AutoCAD AC1009 files reopened as editable drawings. The Windows Metafile was checked with a renderer. The bundled 2.0.1 drawing and an older 1.2 VCD also opened in the trial. [Archived Visual CADD 1.2 sample](https://discmaster.textfiles.com/view/6129/WINDOWS95_1.bin/utils/vis_cad/vcadd.1/HOUSE.VCD)

## Factory command index

These are the native names and keyboard assignments from the 2.04 package’s `ALIAS.CMD`. A dash means the factory table supplies no keyboard alias. Run those commands through their menu, toolbar or context entry where available, or use the native name in a script. Some entries set script variables and take a following parameter. The program’s Script Editor and API help identify those parameters.

| Native name | Keys |
| --- | --- |
| `Absolute` | `MO` |
| `Align` | `AG` |
| `AllLayEdit` | `AL` |
| `AllLayEdOff` | — |
| `AllLayEdOn` | — |
| `AllLaySnOff` | — |
| `AllLaySnOn` | — |
| `Arc2` | `A2` |
| `Arc3` | `A3` |
| `ArrayCopy` | `AC` |
| `ArrowFlip` | `AR` |
| `AttAttach` | `TA` |
| `AttCreate` | `TC` |
| `AttEmbed` | `TD` |
| `AttOpen` | `TO` |
| `AttSave` | `TS` |
| `AutFilletOff` | — |
| `AutFilletOn` | — |
| `AutoFillet` | `AF` |
| `BackRD` | `BA` |
| `Basepoint` | `MB` |
| `BezierCont` | `BC` |
| `BezierSingle` | `BS` |
| `BirdsEye` | `ZB` |
| `Boolean` | `BO` |
| `Break` | `BR` |
| `CBCopy` | — |
| `CBCut` | — |
| `CBPaste` | — |
| `ChamDist1` | `CML` |
| `ChamDist2` | `CMR` |
| `Chamfer` | `CH` |
| `ChamferDist` | `C0` |
| `Change` | `CG` |
| `CircDiam` | `CD` |
| `Circle2` | `C2` |
| `Circle3` | `C3` |
| `Clear` | `DX` |
| `CloseAll` | — |
| `CloseContr` | `CC` |
| `ColorProp` | `CP` |
| `ConstPts` | `DC` |
| `ContLineEx` | `CX` |
| `Copy` | `CO` |
| `CursFreeOff` | — |
| `CursFreeOn` | — |
| `CursorFree` | `CF` |
| `Curve` | `CV` |
| `CurveTanPts` | `DV` |
| `Datum` | `DU` |
| `DatumOff` | — |
| `DatumX` | — |
| `DatumXY` | — |
| `DatumY` | — |
| `DBSet` | `DB` |
| `DigAlign` | `GA` |
| `DigMode` | `GM` |
| `DigScale` | `GZ` |
| `DimAlign` | `D3` |
| `DimAng` | `DA` |
| `DimArrowSet` | `DMA` |
| `DimAtAngle` | `D4` |
| `DimCh` | — |
| `DimCumul` | `D6` |
| `DimDia` | `DD` |
| `DimDispSet` | `DMD` |
| `DimEdit` | `DE` |
| `DimExtSet` | `DMX` |
| `DimHorz` | `D1` |
| `DimHorzTxt` | `D8` |
| `DimInlineTxt` | `D9` |
| `DimLeadSet` | `DME` |
| `DimLin` | `DL` |
| `DimLineSet` | `DML` |
| `DimMoveTxt` | — |
| `DimOrd` | `DO` |
| `DimPart` | `D7` |
| `DimRad` | `DR` |
| `DimScaleSet` | `DMZ` |
| `DimSingle` | `D5` |
| `DimSlideTxt` | — |
| `DimStrSet` | `DMS` |
| `DimTextAlign` | `DMG` |
| `DimTextSet` | `DMT` |
| `DimTolSet` | `DMO` |
| `DimVert` | `D2` |
| `DllCmdLine` | — |
| `DllFunName` | — |
| `DllName` | — |
| `DllRun` | — |
| `DWGPath` | — |
| `DXFPath` | — |
| `Edit` | `ED` |
| `EllArc` | `EA` |
| `Ellipse` | `EP` |
| `Erase` | `ER` |
| `EraseLast` | `EL` |
| `ExeName` | — |
| `Explode` | `EX` |
| `Extend` | `XT` |
| `FileClose` | `FC` |
| `FileExit` | `FX` |
| `FileMerge` | `FM` |
| `FileName` | — |
| `FileNew` | `FN` |
| `FileOpen` | `FO` |
| `FilePlot` | `PL` |
| `FilePrint` | `PR` |
| `FileRun` | `FU` |
| `FileSave` | `DS` |
| `FileSaveAs` | `FA` |
| `FileSend` | `SD` |
| `FillBnd` | `FB` |
| `FillColor` | — |
| `Fillet` | `FI` |
| `FilletPrvOff` | — |
| `FilletPrvOn` | — |
| `FilletRad` | `FR` |
| `FilletRVar` | — |
| `FillSel` | `FS` |
| `Filter` | `SF` |
| `FitScale` | `FT` |
| `FontConv` | — |
| `GridDisp` | `GR` |
| `GridOrg` | `GO` |
| `GridSize` | `GS` |
| `GridSizeX` | — |
| `GridSizeY` | — |
| `HandlePts` | `DH` |
| `HatchBnd` | `HB` |
| `HatchCh` | — |
| `HatchColor` | — |
| `HatchName` | — |
| `HatchRot` | — |
| `HatchScale` | — |
| `HatchSel` | `HS` |
| `HatchSet` | `HT` |
| `HelpAbout` | — |
| `HelpIndex` | — |
| `HelpOnCmd` | — |
| `Hilite` | `HI` |
| `IncSnap` | — |
| `IncSnapOff` | — |
| `IncSnapOn` | — |
| `IncSnapSize` | — |
| `IntTrim` | `IT` |
| `IPoly` | `IP` |
| `LayDisplay` | `YD` |
| `LayerProp` | `CL` |
| `LayHide` | `YH` |
| `LayMgr` | `MGL` |
| `Leader` | `LE` |
| `LineCont` | `LC` |
| `LineDbl` | `LD` |
| `LineSingle` | `LS` |
| `LoadAscii` | `LA` |
| `LoadLnt` | — |
| `LoadMenu` | `LM` |
| `LoadStyle` | `TY` |
| `LTScaleD` | — |
| `LTScaleW` | — |
| `MatchEnt` | `ME` |
| `MatchTool` | `MT` |
| `MeasArea` | `MA` |
| `MeasDist` | `MD` |
| `MExtend` | `XM` |
| `Mirror` | `MI` |
| `Move` | `MV` |
| `MovePt` | `MP` |
| `MTrim` | `TM` |
| `MTrim1` | `T1` |
| `MultiCopy` | `MC` |
| `NameView` | `NV` |
| `NewHandle` | `NH` |
| `NewView` | `VW` |
| `NumCopies` | — |
| `NumRows` | — |
| `ObjInfo` | `OI` |
| `Offset` | `OF` |
| `OffsetDist` | — |
| `OffsetFixOff` | — |
| `OffsetFixOn` | — |
| `OleClass` | — |
| `OleClassName` | — |
| `OleCmdLine` | — |
| `OleDllName` | — |
| `OleFunName` | — |
| `OleMethod` | — |
| `OrAngVar` | — |
| `OrthoMode` | `OR` |
| `OrthoOff` | — |
| `OrthoOn` | — |
| `OrthoSet` | `OA` |
| `PackData` | `PD` |
| `Penup` | `PU` |
| `PercSnapVal` | — |
| `Point` | `PO` |
| `PrintSetup` | `PT` |
| `Properties` | `PP` |
| `ProxFixed` | `PF` |
| `PurgeLnt` | — |
| `QSearch` | `QS` |
| `RadCopies` | — |
| `RadCopy` | `RC` |
| `RadSpanAngle` | — |
| `Rect2` | `R2` |
| `Rect3` | `R3` |
| `Redo` | `RE` |
| `RegEdit` | — |
| `Regen` | `RD` |
| `RegenAllView` | — |
| `RegenArea` | `RW` |
| `Relative` | `MR` |
| `Reset` | — |
| `RFCreate` | `RFC` |
| `RFDispBnd` | — |
| `RFPlace` | `RFP` |
| `RFTrans` | — |
| `Rotate` | `RO` |
| `RPolyCen` | `PC` |
| `RPolyCrcm` | — |
| `RPolyIn` | — |
| `RPolyNSides` | — |
| `RPolySide` | `PS` |
| `SaveEnv` | `EN` |
| `SaveStyle` | `TV` |
| `Scale` | `SZ` |
| `ScriptAssign` | `AS` |
| `SeedFill` | `FD` |
| `SeedHatch` | `HD` |
| `SelAdj` | `SJ` |
| `SelAll` | `SA` |
| `SelClear` | `CS` |
| `SelCross` | `SX` |
| `Selection` | `SE` |
| `SelInvert` | `IS` |
| `SelLast` | `SL` |
| `SelLastObj` | `LO` |
| `SelLay` | `SY` |
| `SelObj` | `SB` |
| `SelRibalog` | `S1` |
| `SelSet` | — |
| `SelWin` | `SW` |
| `SetAngle` | — |
| `SetBasePt` | `BP` |
| `SetColor` | — |
| `SetLayer` | — |
| `SetScaleX` | — |
| `SetScaleXY` | — |
| `SetScaleY` | — |
| `SetType` | — |
| `SetWidth` | — |
| `ShowDash` | — |
| `SnapGrid` | `SG` |
| `SnapLayer` | `NL` |
| `SnCenter` | `SN` |
| `SnClosestPt` | `SC` |
| `SnIntersect` | `SI` |
| `SnLastPt` | `LP` |
| `SnMid2Pts` | `S2` |
| `SnMidPt` | `SM` |
| `SnNearPt` | `NP` |
| `SnObject` | `SO` |
| `SnPara` | `LL` |
| `SnPercent` | `SR` |
| `SnPerp` | `SP` |
| `SnQuad` | `SQ` |
| `SnTangent` | `ST` |
| `SolidOff` | — |
| `SolidOn` | — |
| `Stretch` | `SS` |
| `SymCount` | — |
| `SymCreate` | `YC` |
| `SymExp` | — |
| `SymExplode` | `YX` |
| `SymLast` | `YL` |
| `SymMgr` | `MGY` |
| `SymName` | — |
| `SymOpen` | `YO` |
| `SymPlace` | `YP` |
| `SymRemove` | `YV` |
| `SymReplace` | `YR` |
| `SymRot` | — |
| `SymSave` | `YS` |
| `SymScale` | — |
| `SymScX` | — |
| `SymScY` | — |
| `SymSnap` | `YN` |
| `SymSnapOff` | — |
| `SymSnapOn` | — |
| `SYSPath` | — |
| `TabCnstrnt` | `TBC` |
| `TabDim` | `TBD` |
| `TabDimText` | `TBX` |
| `TabGeneral` | `TBG` |
| `TabHatch` | `TBH` |
| `TabImpExp` | — |
| `TabLeader` | `TBL` |
| `TabNumeric` | `TBN` |
| `TabOptions` | `TBO` |
| `TabPath` | `TBP` |
| `TabSystem` | `TBS` |
| `TabText` | `TBT` |
| `Text` | `TL` |
| `TextAspect` | — |
| `TextBold` | — |
| `TextCh` | — |
| `TextChSp` | — |
| `TextColor` | — |
| `TextEditor` | `TE` |
| `TextFont` | — |
| `TextHeight` | — |
| `TextItalic` | — |
| `TextJust` | — |
| `TextLay` | — |
| `TextLnSp` | — |
| `TextRot` | — |
| `TextSet` | `TT` |
| `TextStr` | — |
| `Track` | `TK` |
| `Trim` | `TR` |
| `TypeProp` | `TP` |
| `UIOff` | — |
| `UIOn` | — |
| `Undo` | `OO` |
| `UndoDim` | `UD` |
| `UndoVertex` | `UV` |
| `Update` | — |
| `VCDPath` | — |
| `VCFPath` | — |
| `VCSPath` | — |
| `WallWidth1` | `WWL` |
| `WallWidth2` | `WWR` |
| `WidthProp` | `WP` |
| `WinArrange` | — |
| `WinCascade` | — |
| `WinExec` | `RUN` |
| `WinHoriz` | — |
| `WinStretch` | `WS` |
| `WinVert` | — |
| `ZmAll` | `ZA` |
| `ZmAllView` | — |
| `ZmArea` | `ZW` |
| `ZmIn` | `ZI` |
| `ZmOut` | `ZO` |
| `ZmPan` | `PA` |
| `ZmPrev` | `ZP` |
| `ZmSel` | `ZS` |
| `ZmValue` | `ZU` |
| `ZmView` | `ZN` |

The script-backed shortcuts from `CMDEXT.DEF` are described under Modify, File, Draw and Help above.
