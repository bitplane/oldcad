# Using GFX-CAD 3.2 (Amiga, 1992)

GFX-CAD is a 2D technical drawing system built around the X-CAD command language. Its own screen credits Applied Vector Technology and Grafx Computing and identifies the editor as **GFX-CAD Release 1.0**. **3.2** is the revision of Juan Wilson’s X-Shell package. The drawing area, console and menus all work with the same commands, so you can combine precise keyboard input with mouse picks and menu shortcuts.

The program needs the hardware key it was sold with. In an emulator without the key, it shows its startup screen and crashes before you can open a drawing. The instructions below come from the X-CAD command help, the X-Shell menus and scripts and, where indicated, the XMAC documentation on the disks.

## Install and start

The four disks are **X-BENCH** (startup and system overlays), **X-FILES** (editor, command overlays and converters), **X-SHELL** (menus, setup commands, libraries, templates, symbols and fonts) and **GFX-Install** (installer, assignment scripts and documentation). The floppy startup expects X-BENCH first, then X-SHELL for its data and X-FILES in DF1 for the editor and command overlays. Have all three ready. The separate installer on GFX-Install requires Kickstart 2.0 or later and asks for the boot and program partitions. It calls for about 2.5 MB free. Its version strings say 3.1 even on the 3.2 distribution.

From a hard-disk installation, open **GFXCAD** in Workbench. For a Shell launch, change to the installed drawer, run `Stack 150000`, and then run `XCAD`. If assignments are missing, assign `GFX-CAD:` to the installation drawer and run the supplied `S:assign-xcad`, `S:assign-xshell`, `S:assign-dimen`, `S:assign-text` and `S:assign-user` with AmigaDOS `Execute`. The important assignments are:

| Assignment | Contents or role |
| --- | --- |
| `MODS:`, `LOVLY:`, `POVLY:` | System, library and command overlays. Use the standard libraries unless the machine has a 68881-compatible FPU and the corresponding libraries are installed. |
| `XFONTS:`, `XCDATA:` | Stroke fonts and compiled command/attribute plus pattern data. |
| `COMS:`, `MNUS:` | Command files and screen menus. The shipped scripts assign menu names such as `vector:` to individual files. |
| `DRAWINGS:`, `XDRS:`, `SYMS:` | User drawings, standard sheet templates and symbol definitions. |
| `DXFS:`, `IFFS:`, `ADGS:`, `PLTS:`, `XFLS:`, `XMACROS:` | Exchange, plot and macro drawers. Check the assignments when a menu fills in a path, particularly `plots:`, `aegis:`, `hpgs:` and `jrns:`. |
| `XDRBACK:`, `XCTEMP:`, `RASTER:` | Backup and scratch destinations, assigned to RAM by the shipped setup. Copy any files you need to keep to disk before rebooting. |

`S:xcad-startup` is a CAD command file. The supplied one turns off automatic menus, enables autoreturn, loads dimension defaults, opens the D-size template as `d-temp`, selects layer 5 and opens the Vector and Base strips. An empty startup command file is useful for reaching the blank console when diagnosing initialization. The blank display says **No drawing active** and shows **SHEET**, layer 0, depth 3 and 22 × 17 inches. See the startup notes for the configurations tried.

## Enter commands and pick accurately

The bottom of the screen shows the drawing name, active layer, depth, viewport, viewport height and width, units, free memory and cursor position. The cyan **Verbs** panel provides **Return**, **Action**, **Space**, **Quit** and **Help** alongside the verbs. Choose a verb, then its noun, modifiers and points as needed. Automatic menus supply choices for the current stage. You can also type everything at the console and leave out the displayed `#`.

- A command normally starts with a verb and noun, such as `DRAW LINE`, followed by modifiers such as `LAYER 5`. Menus often fill in abbreviated forms. Use the full words when learning or replaying commands.
- **Return** submits a command or finishes the current identification list. **Action**, represented by `:`, enters identification or advances to the next group. Some drawing commands repeat after making one object. Press Return again at an empty prompt to leave the command. With `SELECT ENVIRONMENT AUTORETURN ON`, a fixed-size group can advance as soon as it has enough picks. Use `OFF` when you need to control the group boundaries yourself.
- **IDENTS** is the stage where X-CAD asks for locations or objects. `Loc`, `Ent`, `View`, `Win` and `From To` in the manual describe what the prompt expects. Click the requested points or entities. Use the indicated coordinate or selection modifiers when needed. You do not have to type a displayed prompt as part of a mouse-driven sequence.
- You can type absolute coordinates using `X 20 Y 30`, in current viewport units. The Base strip also offers relative and incremental X/Y entry, incremental angle, array and local-origin controls. It includes `GRIDON`/`GRIDOFF` and X, Y and XY axis locks with `LOCKOFF`. A displayed grid and grid-constrained point entry are separate controls.
- The location modes include **END** (endpoint), **MID** (midpoint), **ORIG** (entity origin), **NEAR** (point on an entity), **INT** (intersection), **REF** (reference), **GENERATE** (points along one entity) and **CHAIN** (points along connected entities). Use endpoint picks for exact dimensions. For a curved hatch boundary, use generated or chained points and set the curve quality before picking. The Base strip has small, standard and large selection traps and entity-type filters. Window selection can take objects inside, crossing or outside the rectangle.
- The installed reference describes `HELP MANUAL COMMAND HELP` and `HELP MANUAL IDENTS LOCS`. Choose the section with two modifiers and scroll the document window with its right bar. The same references can be read outside the editor as plain-text command files in `xcdocs` on GFX-Install. `INDEX` is a topic index and also lists topics for which an individual help file is absent.

## Make, open and save a drawing

1. In **Files**, choose **NEW** or enter `OPEN NEW NAME drawings:plate.xdr`. Define the sheet first with `DEFINE SHEET ISO A4`. This makes a 297 × 210 mm landscape sheet. `ZOOM ALL` fits it in the window.
2. Choose a drawing layer using `SELECT LAYER LAYER 5`. Enter `DRAW LINE RECTANGLE :`, then pick two opposite corners well inside the sheet. To specify exact corners, enter `X 20 Y 20 X 100 Y 70` at the location prompt. Finish the command with Return when it stops asking for the current rectangle.
3. Enter `DRAW CIRCLE RADIUS 10 :` and identify its centre at `X 60 Y 45`. Return ends the locations. Use `VERIFY ENTITY :` and pick a line or the circle to inspect the database values. `MEASURE DISTANCE : END` lets you measure between exact endpoints.
4. `SAVE DRAWING` saves while leaving the drawing active. To test a fresh reopen, close with `CLOSE DRAWING`, exit with `EXIT XCAD`, restart, and use `OPEN DRAWING NAME drawings:plate.xdr`. On exit the editor can warn about an active unsaved drawing. `CLOSE DRAWING QUIT` discards the working copy after confirmation.

To open an existing drawing under a new name, use `OPEN DRAWING NAME xdrs:D-Size.xdr AS drawings:plate.xdr`. The `AS` name is used for later Save and Close, which is handy for keeping an original or template intact. Native names are AmigaDOS paths of up to 80 characters. The open requester can offer to copy the original to `XDRBACK:backup`. Save or Close can prompt for overwrite. `SAVE DRAWING NAME drawings:plate-db.xdr NOGRAPHICS` writes the geometry database without the display cache. The editor reports that it is regenerating graphics when it opens such a file. **SAVE DWG**, **UPDATE**, **COMP SAVE**, **CLOSE DWG** and **OPEN DWG** in the supplied Files strip are shortcuts for these operations. Use the explicit console command if you need to distinguish saving on close from the strip’s `CLOSE DRAWING QUIT` action.

The five supplied `A-Size.xdr` through `E-Size.xdr` templates use native `ACDR` header revision **3**. They have frame geometry and named secondary viewports. The sizes stored in the templates can differ from newly defined ANSI sheets. Revision 3 is verified from their bytes. The editor’s accepted revision range is unverified. The disk’s `DATABASE.doc` describes related X-CAD 1.3, 1.4 and X-Sketch databases, where those numbers identify program releases.

## Find your way around the screen menus

The supplied X-Shell strips are floating screen menus. Open one with `OPEN MENU SCREENMENU files:` using its assigned name. The startup uses the abbreviated `OPEN MENU SCREEN vector:` and `OPEN MENU SCREEN base:`. Use the close gadget to clear a strip from the drawing. A gadget may submit a complete command, supply a modifier to a command already in progress, or stop to let you type a value or filename. Watch the console as you click.

| Strip | Controls and where they lead |
| --- | --- |
| **Base** | Opens **Files**, **Vector**, **Display**, **Output**, **Symbols**, **TextDim** and **Pattern**. Contains the location and entity modes, selection trap, axis/grid locks, layers and depths 1–7, visibility, Return and Action, undo, delete/include/exclude, transforms, scroll arrows and zoom shortcuts. The Planner key refers to a menu absent from this disk set. |
| **Files** | **NEW**, **OPEN DWG**, **SAVE DWG**, **UPDATE**, **COMP SAVE**, **CLOSE DWG**, directory list, drawing assignment and requester switch. ANSI A–E, ISO A0–A4, BS B1–B4 and custom sizes with units and orientation. Named viewport keys for **SHEET**, **HALF**, **SECTION**, **DETAIL**, **QUARTER** and **EIGHTH**, plus user viewport selection, definition, clipping, full extents, moving and deletion. **HEAD**, index, hex and count verification, measurements, journals, shell command, Aegis and DXF interchange, Sculpt converter and **EXIT**. |
| **Vector** | Lines (free, endpoint, horizontal, vertical, perpendicular, tangent, angle, fixed length, parallel and rectangle), strings (free, parallel, rectangle, edit), arcs (three-point, radius, directions, parallel, changes), circles (diameter, radius, tangent), ellipses and splines. Break/trim and their intersection/against forms, stretch entity/window, fillet with or without trimming, construction point, quick text, angle, distance and **INFO** verification. |
| **Display** | Layer and depth selection, replacement/additive/subtractive visibility, named layer groups, colour numbers and palette. Letter columns address groups of ten layers, their digits supply the final digit for layer selection. The plus/minus and numeric keys also build a visibility selection. Use the explicit `ECHO` command for an exact list if a preset skips a layer. |
| **Output** | CalComp, Kyocera, Benson, Houston (DMP) and HPGL plotters, intermediate raster, LaserJet, Epson, Xerox, Mitsubishi, **HARD** screen hardcopy and **IFF**. Device/file selection, plot settings, palette reset/YMC/greyscale/last, borders, entity markers, automatic menus, redraw and curve precision. |
| **Pattern** | Polygon outline/colour/mask/halftone/shadow and polygon boundary changes, pattern selection/definition, softfont selection/definition and width/spacing/fills, hardfont styles 0–15 and widths 1–5, and hatch angle, pitch and boundary changes. |
| **Symbols** | Directory, definition and insertion (including presets for alignment and angle), symbol replacement, transforms and explosion, attributes and inventory, and link/unlink/verify family controls. |
| **TextDim** | Font drawer, custom characters, regular/rotated text, text file, text rectangle, nodes, sequence labels, edit/default/list, size, angle, slant, spacing, fill and justification. Dimension type, alignment, text formatting, units, arrows and leaders, copy-from-entity, defaults, list, explode and leaders/labels. |

The old menus include abbreviations, hard-coded paths/layers and some misspelled command strings. For example, the Vector quick-text and construction-point buttons specify layers 207 and 227, and TextDim often puts text on 207 and dimensions on 217. If a key does nothing or sets the wrong option, type the full command and supply the viewport, layer or filename yourself.

## Sheets, views and display

**Define the paper.** `DEFINE SHEET` accepts `ISO A0` through `A4`, `BS B1` through `B4`, `ANSI A` through `E`, or `CUSTOM WIDTH 300 HEIGHT 200 UNITS MM`. Standard sizes default to landscape and take `VERTICAL` for portrait. ISO defaults to millimetres, BS and ANSI to inches. Available units for a custom sheet or secondary viewport are `MM CM M KM IN FT ML`. The origin of **SHEET** is at its lower left. Define the size before placing geometry because the sheet bounds limit placement and movement. Once populated, the sheet has to be cleared to redefine it.

**Work at a scale.** `DEFINE VIEWPORT NAME DETAIL UNITS MM SCALE 2 :` asks for opposite sheet corners and then the viewport origin. The scale then represents 1:2 on paper. With `CUSTOM WIDTH … HEIGHT … ORIGIN x,y`, the dimensions and offset are in the new viewport’s units and scale, and the single picked point sets its lower-left position on the sheet. Place the origin where the drawing needs its zero. The program supports at most 32 viewports including SHEET. The new viewport’s maximum size is fixed, so leave room for later edits.

| Command | Use |
| --- | --- |
| `SELECT VIEWPORT VIEWPORT DETAIL`, `SELECT VIEWPORT SHEET` | Make a named viewport or the paper active. `SELECT VIEWPORT :` picks a viewport on screen. |
| `LIST VIEWPORT ALL`, `ECHO BORDERS ON` | Inspect viewports and show their boundaries. Use `OFF` to hide the borders. |
| `CHANGE VIEWPORT :`, `CHANGE VIEWPORT FULL VIEWPORT DETAIL` | Pick a viewport and two corners to clip it. **FULL** restores the original extents. |
| `MOVE VIEWPORT VIEWPORT DETAIL :` | Pick two positions for a translation. The contents and associated dimensions move with the viewport. The original bounds must fit the sheet at the new position. |
| `CLOSE VIEWPORT VIEWPORT DETAIL`, `OPEN VIEWPORT VIEWPORT DETAIL` | Hide a viewport or show it again. `DELETE VIEWPORT VIEWPORT DETAIL` removes it and its entities and associated dimensions. |
| `SAVE VIEWPORT`, `RESTORE VIEWPORT` | Present in the verb–noun table. The bundled help does not establish their syntax or effect. |
| `ZOOM ALL`, `ZOOM ALL VIEWPORT DETAIL` | Fit the drawing or a specific viewport. |
| `ZOOM WINDOW :`, `ZOOM WINDOW UP`, `DOWN`, `MAXIMUM` | Two corners fill the window. UP doubles, DOWN halves, and MAXIMUM uses the highest available zoom. An optional location sets the zoom centre for fixed zooms. |
| `SCROLL WINDOW UP LEFT`, `SCROLL WINDOW :` | Pan by direction or by a two-point vector. |
| `ZOOM MAP ZOOMALL` | Open a map showing the sheet. Pick two corners in the map to zoom the main display. Pick another box to go elsewhere, or close the map with its gadget. |
| `DEFINE IMAGE NAME CORNER`, `ZOOM IMAGE NAME CORNER` | Bookmark and recall zoom/scroll settings. `LIST IMAGE ALL` lists them. `DELETE IMAGE NAME CORNER` or `DELETE IMAGE ALL` removes them. A definition with no name uses `LAST`. |
| `SELECT GRID SIZE 5 EMPHASIZE 4`, `ECHO GRID ON` | Configure a grid in the active view. Use `XPITCH` and `YPITCH` for unequal spacing. Grid points too close together to display are suppressed. `ECHO GRID OFF` hides the grid, and `LIST GRID ALL` lists settings. |
| `REDRAW DISPLAY`, `REBUILD GRAPHICS CURVEONLY` | Redraw existing screen data or regenerate it. Use `REBUILD GRAPHICS :` to restrict regeneration to identified entities. |
| `ECHO ENTITY ENTITY CPOINT ON`, `ECHO ENTITY OFF :`, `HIDE CROSS` | Control marker display, suppress echo for picked entities, and invoke the crosshair command listed in the verb–noun table. Marker choices include construction points, text nodes and symbol origins, with all-marker and dot choices in Output. |
| `ECHO SLIDE` | Listed in the verb–noun table without corresponding bundled help. |

### Layers, depth and colour

Layers 0–255 organise the drawing and determine the default colour. Display depths 0–7 are a separate visibility and display-order property. `SELECT LAYER LAYER 5` and `SELECT DEPTH DEPTH 3` set where new entities are created. Most draw commands accept an explicit layer and depth. `CHANGE LAYER LAYER 12 :` and `CHANGE DEPTH DEPTH 4 :` move existing objects between those classes.

`ECHO LAYER LAYER 0-2,5-7` replaces the visible layer list. Use `INCLUDING` or `EXCLUDING` to change only part of the current list, or use `COLOUR 1,4`, `NAME`, `ALL` or `NONE`. `ECHO DEPTH` similarly takes `DEPTH`, `INCLUDING`, `EXCLUDING`, `ALL` and `NONE`. The active layer and depth stay displayed. `DEFINE LAYER NAME CUT ACTIVE` assigns a name to the active layer, selectable with `SELECT LAYER NAME CUT`. Use `ECHOED` instead of `ACTIVE` to name a visibility group, recallable by `ECHO LAYER NAME`. Use `LIST LAYER USED`, `LIST LAYER COLOUR` and `LIST DEPTH` to inspect these settings.

`SELECT LAYCOLOUR COLOUR 2 LAYER 5-7` assigns a palette index to layers. You can target a layer name, layer list, active layer or all layers, and reset assignments. `CHANGE COLOURS` edits the actual palette. Its switches include `RESET`, `LAST`, `YMC`, `GRAYSCALE` and `DUMP`. Palette edits change the RGB values for every entity using a given colour index. With no modifiers, pick one of eight colour boxes, adjust the RGB sliders and close the palette window to apply the change. For plotted output check the device’s pen colours or ink order separately.

### Environment

`SELECT ENVIRONMENT AUTOMENUS ALL ON` enables the automatic panels. Toggle `VERBNOUN`, `MODIFIERS` and `IDENTS` individually if you only want help at certain stages. The manual also describes `SELECT AUTOMENUS` including `TOP` and `BOTTOM`; the shipped verb–noun table instead lists the `SELECT ENVIRONMENT` route. `AUTORETURN ON` advances fixed-size picks, `FILEREQ OFF` turns off file requesters, and `ECHO OFF` suppresses console output. `REDRAW OFF` is useful in batch files. Turn it back on and use `REDRAW DISPLAY` afterwards.

`SELECT ENVIRONMENT ARCQUALITY` takes `XCOARSE`, `COARSE`, `MEDIUM`, `FINE` or `XFINE` (default `MEDIUM`). Finer curves use more segments for display and plotting and for `CHAIN` or `GENERATE`. To apply the new setting to existing curves run `REBUILD GRAPHICS CURVEONLY`. `SELECT ENVIRONMENT UNDO BUFFERSIZE 64` selects the undo budget in KiB. `… UNDO LIST` displays the current size. `LIST MEMORY` inspects free memory.

## Draw and edit geometry

Use the Vector strip or enter the commands below. Where a command repeats, use Return at its next empty prompt to leave it. For numeric construction, type coordinates at the same stages as the corresponding mouse picks.

| Command | What to enter or select |
| --- | --- |
| `DRAW CPOINT :` | Pick one or more construction marks. Turn construction-point echo on if you cannot see them. |
| `DRAW LINE :`, `DRAW LINE RECTANGLE :` | Successive locations produce separate lines, or two opposite corners produce a frame made of four lines. You can start another sequence with Action. |
| `DRAW LINE HORIZONTAL :` or `VERTICAL :` | Pick a start and a point determining length along the stated axis. `LENGTH` specifies the length directly, and a negative length reverses the direction. |
| `DRAW LINE PERPENDICULAR :`, `DRAW LINE ANGLE 30 :` | Identify the reference entity, then pick the line’s position and extent. The angle is relative to the reference. |
| `DRAW LINE TANGENTIAL :`, `DRAW LINE PARALLEL 5 :` | Tangent uses two entities or an entity and a point, according to the prompt. Parallel identifies a line and a side point. Omit the offset to use the side point to set the distance. |
| `DRAW STRING :`, `RECTANGLE`, `PARALLEL` | Create one connected entity from successive vertices, from a rectangular pair, or by offsetting an existing string. Use a string when the outline should be edited as a unit. |
| `DRAW CIRCLE :` | Pick three points on the circumference. Use `RADIUS 10` or `DIAMETER 20` to enter only centres. Leave the radius value out to pick centre and perimeter, or leave the diameter value out to pick opposite ends of a diameter. Tangential and parallel variants take construction entities. |
| `DRAW ARC :`, `DRAW ARC RADIUS 10 STARTANG 0 ENDANG 90 :` | Pick start, intermediate and end locations, or give radius and both angles and pick the centre. With `RADIUS` and omitted values, the picks supply missing radius, start and end in order. Explicit start and end angles are in degrees anticlockwise. `PARALLEL` identifies an arc and a side point, with an optional offset. |
| `DRAW ELLIPSE MAJORDIAM 30 MINORDIAM 15 ROTATE 30 :` | Pick the centre. A diameter or rotation keyword with no value calls for an extra point, in major, minor, rotation order. Add `STARTANG` and `ENDANG` for an elliptic arc. |
| `DRAW SPLINE :`, `DRAW SPLINE CLOSED :` | Pick fitting points in order. Use CLOSED to join the end back to the start with a closed curve. |
| `DRAW FILLET RADIUS 5 :` | Pick the two entities on the intended sides of the corner, in the order required by the anticlockwise arc. Use `NOTRIM` to retain the construction entities in full. |
| `DRAW POLYGON :`, `DRAW POLYGON RECTANGLE :`, `DRAW POLYGON PARALLEL :` | Enter the outer boundary or two rectangle corners, or identify an existing polygon and pick the offset side. In a boundary list, Action starts an inner boundary and Return finishes the polygon. |
| `DRAW XHATCH DISTANCE 4 ANGLE 45 :` | Enter a boundary as for a polygon. One outer boundary and up to 63 holes are allowed for both polygons and hatch. Specify a second hatch at another angle for crossed strokes. |

For solid polygon fill use `COLOURFILL` and the palette number, or let the fill take the layer colour. Choose `HALFTONE`, `PATTERNFILL` with a named mask and optional foreground/background colour, `TRANSPARENT`, `OUTLINE` or `SHADOW` as appropriate. The Pattern strip contains presets that set these modifiers. `CHANGE POLYGON FONT` changes fill, and `CHANGE POLYGON ADD`, `SUBTRACT` or `EDIT` changes boundaries. The hatch equivalents are `CHANGE XHATCH` with the hatch parameters or the same boundary edits.

### Line styles and pattern libraries

A **hardfont** is a hardware stroke style. `DRAW LINE HARDFONT STYLE 2 THICKNESS 1 :` selects style 2 and thickness 1. Styles run 0–15 and thicknesses 1–5. Use `LIST HARDFONT` to see the available styles, or `CHANGE FONT HARDFONT STYLE 2 :` on an existing object. For measured widths, lateral placement and measured dash spacing use a **softfont**. Use `SELECT SOFTFONT NAME` to select or create a softfont library, `DEFINE SOFTFONT NAME` to define a style, `LIST SOFTFONT` to list its styles, then use `SOFTFONT NAME` when drawing or changing font. `SELECT SOFTFONT DEFAULT` returns to the default library and `LIST` reports the currently selected file. One softfont library is active at a time. The drawing remembers its filename.

A softfont can specify width, placement left/right/centre of the path, extensions and open ends, thickness, outline, filled colour or pattern, and a list of dash/gap lengths. Set the softfont type to `FIXED` for unit conversion or leave it `VIEW_DEPENDENT` to interpret its width in the units of each viewport. Use hardfont for quick screen styling and check how the plotting destination interprets it. Select a pattern library with `SELECT PATTERNFILL NAME`; use `DEFAULT` to return to the default library and `LIST` to see the active filename. `DEFINE PATTERNFILL NAME` opens the bit-pattern editor, `LIST PATTERNFILL` lists available pattern names, and `DELETE PATTERNFILL NAME` removes a definition. Keep custom library files with drawings using them.

### Modify, select and inspect

| Command | What it does |
| --- | --- |
| `CHANGE ARC`, `CHANGE ELLIPSE` | Specify radius and start/end angles for an arc, or major/minor diameters, rotation and start/end angles for an ellipse. Identify the affected entities after the modifiers. |
| `CHANGE STRING :` | Identify the string, then pick a sequence with first and last points near the old string. Those two project onto the string and the intermediate points replace the affected run. |
| `BREAK ENTITY :` | Identify the entity and a breakpoint. `INTERSECTION` breaks a pair at their crossing. With `AGAINST`, pick the common cutting entity first and then the objects to break. |
| `TRIM ENTITY :` | Identify the end to shorten or extend, then pick a target point. Trim projects the target onto the entity. `INTERSECTION` trims both picked entities, `AGAINST` uses a first-picked cutting entity, and `LENGTH` sets a length. Eligible entities include lines, strings, arcs and ellipses. |
| `STRETCH ENTITY :`, `STRETCH WINDOW :` | Identify an entity and pick from/to points, or pick a crossing window followed by from/to points. In the window operation, fully enclosed objects move and qualifying crossing objects stretch where their vertices lie inside. |
| `MOVE ENTITY :`, `MOVE ENTITY COPY :` | Select group, Action, then pick a base and destination. With COPY, successive destinations produce more copies from the same base. |
| `ROTATE ENTITY ANGLE 30 :`, `MIRROR ENTITY :`, `SCALE ENTITY SCALE 0.5 :` | Select group and advance to picks. Rotate around a centre, mirror across a two-point axis, or scale from a centre. Rotate without a value uses centre, reference direction and target direction. The transform commands offer `COPY`, `ACTIVELAYER` and `ACTIVEDEPTH`. Rotation can repeat with `NTIMES` when copying and has a text-rotation switch. Mirror can suppress text mirroring. Scale has `NOTEXTSCALE` and `NODIMSCALE`. |
| `DELETE ENTITY :` | Select entities to remove. For family members inspect the relationship first or use the `UNLINK` option where appropriate. |
| `EXCLUDE ENTITY :`, `INCLUDE ENTITY` | Temporarily protect objects from identification and edits. Excluded objects remain highlighted and cannot be picked normally. INCLUDE clears exclusion and lingering highlights throughout the drawing. |
| `UNDO LAST` | Undo the latest supported edit or delete after confirmation, subject to the undo buffer. Most new drawings of entities, such as DRAW LINE and DRAW ARC, are outside this undo. Delete an unwanted new entity. Save, Close, redefining the sheet and deleting a viewport reset the undo buffer. |
| `VERIFY ENTITY :`, `VERIFY ENTITY INDEX 1025`, `VERIFY ENTITY COUNT` | Inspect picked objects, a known index or totals by entity type. `HEADERONLY` and `HEXDUMP` control detail. With Return and no picks or index, it lists the entire database. Index 1 is drawing settings, 2 is SHEET, 2–33 are viewport records, and drawable entity indices start at 1025. |
| `MEASURE DISTANCE :`, `MEASURE ANGLE :`, `MEASURE AREA :` | Pick locations for distance, angle or area. Angle uses one point from the viewport origin, two points for a direction, or a vertex and two directions for the angle between them. Use `MEASURE AREA ENTITY :` for a circle, full ellipse, polygon or hatch. Action between boundaries gives running totals and the first area minus subsequent areas. |

## Text, labels and dimensions

`DRAW TEXT TEXT "EDGE 1" PARAMETERS HEIGHT 4 JUSTIFY LEFT :` then a point places a label in the current viewport. The normal text parameters come from the viewport, including text font, height, width, angle, slant, justification and character/line spacing. The text command also offers proportional/uniform spacing, boxes, solid and pattern fills, and hardfont style or thickness. Use quotes around strings with spaces or punctuation. To cycle through a list of strings use one separator and doubled delimiters at the ends, for example `TEXT ""TOP"FRONT"SIDE""`. The whole text list is limited to 1024 characters. `INCREMENT ASCENDING` or `DESCENDING` changes the last number or letter for a series of placements.

| Command | Procedure |
| --- | --- |
| `DRAW TEXT … RECTANGLE :` | Pick opposite corners, letting X-CAD size and position the text to fit. Height, width and angle overrides are mutually exclusive with this mode. |
| `DRAW TNODE :`, `DRAW TEXT … TNODE :` | Place text nodes with their own text parameters. Pick existing nodes for text that uses those parameters. `CHANGE TNODE` edits a node. |
| `DRAW TEXTFILE NAME drawings:notes.txt :` | Read text from a plain file and pick its placement. |
| `SELECT TEXT PARAMETERS`, `SELECT TEXT ENTITY :`, `LIST TEXT ALL` | Set the viewport default, copy it from a text entity, or list viewport text settings. `CHANGE TEXT EDIT` edits contents, and `CHANGE TEXT PARAMETERS` updates appearance. |
| `DRAW ARROW :`, `DRAW ARROW ON :` | Pick a tip and direction, optionally more points with `EXTENSION`, or place an arrow at the nearest vertex of a picked line/string. Use `ARROWHEAD OPEN`, `CLOSED` or `FILLED` with length and ratio. |
| `DRAW LABEL TEXT "EDGE" :` | Pick arrow tip, leader and label position. Use `POSITION ALIGN` to follow the last leader segment or `HORIZONTAL` for level text. `BUBBLE` encloses text, with an optional diameter. |
| `DEFINE TEXT FONT CUSTOM CHARACTER A :` | Draw the glyph from lines, strings, arcs or ellipses. Pick the reference tile and the character bounds, then select each contiguous outline in order. Separate outlines with Action and end with Return. Closed outlines can be filled. Use `HEXCHAR` for inaccessible characters. A font’s tile proportions are fixed at its first character. Restart X-CAD after changing a font that has been cached. |

The supplied stroke fonts in `XFONTS:` are **STANDARD**, **FINELINE**, **FUTEX**, **FATEX**, **HANDEX**, **TEMPO** and **TIMES**. Text remains part of a drawing’s geometry and display, so keep any custom fonts available when regenerating graphics. The `set-text` and `set-dimen` scripts offer preset scales. They can be invoked through TextDim or with `EXECUTE FILE NAME set-text:` and `EXECUTE FILE NAME set-dimen:`.

For a horizontal dimension try `DRAW DIMENSION TYPE HORIZONTAL :`, pick the two object points, then the height of the witness line and optionally a text origin. The variants are:

- **VERTICAL** uses two object points and a horizontal offset for the witness line. **LINEAR** measures direct distance and puts the witness line parallel to the measured span. **POINT** uses an object point and two further picks to lay out a single-point dimension.
- **ANGULAR** takes the angle vertex, two directions in anticlockwise order, and a point setting the witness-line radius. A fifth pick can place the text. **RADIAL** and **DIAMETRIC** take an arc or circle followed by a placement point and optionally a text position.
- **ALIGN** starts by identifying an existing dimension to share its witness line for horizontal, vertical, linear or angular dimensions. A dimension can also refer to geometry in a different viewport. Follow the `View` prompt and use Action before the point/entity stage. Advancing from that prompt with no viewport pick uses SHEET.

`DPARAMETERS` controls leader suppression, gaps/extensions, arrow head shape and length, scale, units, and displayed dimension text. Choose decimals or imperial fractions, precision/trailing zeros, tolerance, prefix/suffix, explicit text and whether the line breaks for the text. `TPARAMETERS` takes text styling. `SELECT DIMENSION PARAMETERS` changes default settings and `SELECT DIMENSION ENTITY :` copies an existing dimension’s settings. Use `LIST DIMENSION ALL` to inspect defaults, `CHANGE DIMENSION` to edit an existing dimension, and `EXPLODE DIMENSION` to get editable geometry and text, with `UNLINK` if the component entities should be independent.

## Symbols, attributes and relationships

1. Draw simple source geometry. Enter `DEFINE SYMBOL NAME syms:bracket :`, pick the members, then Action and pick the insertion origin. The command appends `.sym`. It uses the full path you give it.
2. `SELECT SYMBOL DIRECTORY syms:` establishes the default library. Insert with `DRAW SYMBOL NAME bracket :` and pick one or more locations. Omit `.sym` at insertion. `SELECT SYMBOL LIST` reports the directory and `NODIR` clears it. `DRAW SYMBOL NAME syms:bracket NODIR :` specifies a direct path when a default is set.
3. `DRAW SYMBOL … PARAMETERS` can set scale, angle, alignment, mirrors, unit conversion, text rotation/scaling/mirroring, absolute layers and relative depth. To migrate existing instances, use `CHANGE SYMBOL NAME FROM DIRECTORY … TO DIRECTORY …` or the matching `FROM NAME … TO NAME …`, and limit the command with picks if needed. `CHANGE SYMBOL PARAMETERS` changes insertion parameters. Keep the external definitions beside the drawing, especially if you need to rebuild its graphics or export DXF.
4. `EXPLODE SYMBOL :` resolves insertions into component entities. `UNLINK` suppresses the relationship of those pieces. `DRAW SYMBOL` also accepts `EXPLODE` and `UNLINK`.

`ADD ATTRIBUTE ATTRIBUTE NUMBER INTEGER 10 :` attaches a typed value to the selected entities. Supported types include `TEXT`, `INTEGER` and `REAL`. Attributes on a symbol definition can travel to its insertions. `CHANGE ATTRIBUTE FROM ATTRIBUTE … TO ATTRIBUTE …` replaces matching values. `DELETE ATTRIBUTE ATTRIBUTE NUMBER :` removes a field and `LIST ATTRIBUTE` lists the set of attributes. `LIST SYMBOL SYMBOL syms: ATTRIBUTE NUMBER` reports symbol names and the chosen attributes. Specify `FIELDLENGTH` per field, `LINESPERPAGE`, or `TO` for a text report. The Symbols strip has prefilled examples for name, type, serial, height, rating, cost, specification and status.

`LINK ENTITY MEMBER EQUAL :` makes an equal group. `LINK ENTITY MEMBER PARENT_CHILD :` takes parent picks first, then Action and child picks. Editing or deleting one object can affect its family. `VERIFY FAMILY :` lists relationships. Use `IMMEDIATE PARENTS`, `CHILDREN`, `EQUALS` or `ALL` for one level. `UNLINK ENTITY` takes the same immediate categories or `FAMILY` for descendant/equal groups. Relationships from other features such as exploded dimensions or linked text nodes can have their own rules.

## Import, export and plot

| Format or route | How to use it |
| --- | --- |
| **Native XDR** | Use `OPEN DRAWING`, `SAVE DRAWING` and `CLOSE DRAWING`. `NOGRAPHICS` omits the display cache. |
| **Symbols** | Use `DEFINE SYMBOL NAME` for an external `.sym` and `DRAW SYMBOL NAME` to place it after reopening a drawing. |
| **DXF out** | `OUTPUT DXF NAME dxfs:plate.dxf` writes ASCII DXF. Its header carries the extents. The exporter can omit entities with no translation. It emits symbol blocks when the corresponding `.sym` files are accessible. The manual does not specify a DXF release. |
| **DXF in** | `INPUT DXF NAME dxfs:plate.dxf`. Use a large enough active viewport and inspect the reported extents. Names map to numbered layers starting at zero. Use `UNLINK` to import block members without their usual relationships. DXF syntax errors abort the converter. The Files strip also supplies a `LIST` variant whose full behavior is undocumented. |
| **Aegis in** | `INPUT AEGIS NAME adgs:plate.adg` follows the Files strip’s command pattern. The overlay refers to a layer or conversion table in `XCDATA:aegis.convert`. Input compatibility across Aegis releases is unverified. |
| **IFF picture** | `PLOT IFF SOURCE DRAWING TO iffs:plate.iff` captures the current drawing window. Use `SOURCE SCREEN` for the screen, including interface elements as displayed. Open the result with an IFF picture application. |
| **Screen hardcopy** | `PLOT HARDCOPY SOURCE DRAWING` or `SOURCE SCREEN` prints the displayed pixels with the Amiga printer configuration. Set up the printer in Amiga Preferences. Use `PLOT RASTER` when you want output at the printer’s resolution. |

**Pen plotters.** `PLOT HPGL TO plts:plate.hpg` uses Return for the whole sheet. Use Action followed by two corners for a cropped plot. Paper scale starts at 1:1. Choose `TO SER:` or `TO PAR:` when present, or save to a named file. HPGL supports `PENSPEED`, `SCALE`, an `OFFSET` pair in mm, `ROTATE`, `ORIGIN CENTRE` or `LOWER_LEFT`, `SHADEPITCH`, `NOFILL` and `MONO`. Houston DMP (`PLOT HOUSTON`) and Benson PL (`PLOT BENSON`) have similar controls. Benson also has hardfont dash and thickness controls and `SLEW`. `PLOT CALCOMP` is in Output and accepts file/parallel/serial destinations plus the strip’s speed, scale, offset, rotation and fill controls. `PLOT KYOCERA` supports orientation, scale, offset, shading, copies and no eject. When plotting curves, set curve quality and rebuild before generating the output. The HPGL overlay includes a dongle prompt.

**Raster workflow.** Run `PLOT RASTER TO raster:plate DOTSPERINCH 300` using the resolution your output device expects. The default scratch filename is `XCTEMP:rastc`. Use `SCALE`, `ROTATE`, or `COLOUR DITHER` as required. Use Return for the whole sheet or Action and a box for a smaller area. High-resolution full-sheet files take memory and disk space. Then use one of the following, with `FROM raster:plate` and an optional `TO` device or output filename.

| Driver | Particular settings |
| --- | --- |
| `PLOT EPSON` | `DENSITY LOW` for an 8-pin route, `HIGH` for 24-pin. Use 72 dpi with LOW or 180 dpi with HIGH. |
| `PLOT LASERJET` | Choose portrait/landscape, current position, resolution 75, 100, 150 or 300, copy count and `NOEJECT`. Raster resolution must match. |
| `PLOT MITSUBISHI` | Mitsubishi G500 thermal colour. Use 240 dpi or select `ENLARGE` to double pixels in each direction. Set the YMC palette for an on-screen preview of ink colours. |
| `PLOT XEROX` | Xerox 4020 colour inkjet at 120 dpi. `INTERLACE` prints each line twice with a half-pixel offset. Use the appropriate colour raster and YMC preview. |

**Standalone HPGL translators.** X-FILES includes Cadvision International’s `XPP` and `XSCRIPT` (1989). Run them from AmigaDOS with a 40,000-byte stack and two filenames, for example `XPP plts:plate.hpg plts:plate.pp` or `XSCRIPT plts:plate.hpg plts:plate.scp`. `XPP` identifies its output as a Professional Page structured drawing. The old **HP-Aegis** wrapper labels it Aegis and gives the output an `.adg` suffix. Use the actual data type when choosing the destination application. `XSCRIPT` emits a Sculpt 3D/4D script. Both converters run without the key. Their supported input is an older HPGL dialect. Use space-separated coordinates and one command for each point. They damage or refuse compact paths with commas.

## Journal, command files and XMAC

- `OPEN JOURNAL NAME drawings:session.txt` logs console activity. `CLOSE JOURNAL` stops it. Use the journal as a record of what was entered.
- With `EXECUTE FILE NAME drawings:commands.txt`, the editor processes a plain-text file of CAD commands as if entered at the console. Seed the file with one command per line and use `:` for additional selection stages. The shipped `def-view*`, `set-color`, `set-dimen` and `set-text` files in `coms` provide examples. `NOREQUESTERS` accepts all prompts affirmatively, including overwrite requests. Use fresh filenames for an unattended run.
- The verb–noun table calls the pause command `EXECUTE DELAY`. The help file calls it **DELAY EXECUTE** and documents `SECONDS`, `MINUTES`, and `CONTINUE`, which waits for a click on a small gadget. `AMIGADOS COMMAND STRING "list drawings:"` runs a Shell command from the editor. `LIST DIRECTORY NAME drawings:` is the native listing command.
- XMAC is the bundled macro language. The verb–noun table lists `EXECUTE XMAC`, and the error text in its overlay requires an input file. Disk 4’s `xmdocs/XMAC-LANG.doc` covers variables, types, arrays, expressions and conditionals. `XMAC-COMS.doc` gives the built-in signatures. Macro source uses `int`, `real`, `text` and `coord`, with `20#30` for a coordinate pair. A minimal geometry expression is `result=draw_line(20#20,80#20)` after declaring `int result`.
- Macro functions include `draw_arc`, `draw_box`, `draw_circle`, `draw_cpoint`, `draw_ellipse`, `draw_line`, `draw_polygon`, `draw_spline`, `draw_string`, `draw_text` and `draw_xhatch`. The other functions select/query viewport, layer and depth, query viewport dimensions, origin and units, set styles or text defaults, and zoom, scroll or redraw. `set_origin` shifts subsequent macro geometry. `idents` can prompt for coordinates, `clist` formats them as console input, and `send` queues one complete CAD command per call. `execute()` runs the queued commands and returns control to the macro.

## Custom menus, tablets and other command entries

`OPEN MENU SCREENMENU` loads compiled screen strips. The help refers to the screen-menu editor as MODMENU. The X-Shell distribution supplies **GFXMENU** and its Workbench icon. `OPEN MENU AUTOMENU PSYMBOLS KEYS !!TAP!JOINT!BEND!!` makes a named panel with up to 32 keys. A key can include a command string, as shown in the size-selection scripts in `coms`. `OPEN MENU DYNAMICMENU directory` uses a directory of screen menus with a `root` entry. Its root is activated at the start of each new command. Close the root gadget to leave the dynamic menu. The separate `COMPTAB`, `COMPVN`, `COMPATT` and `COMPMD` tools are supplied with source definitions or launchers for tablet maps, verb–noun mappings, attributes and modifiers. Use a copy of the shipped definitions when changing these files. The VerbNoun, Modifier, Tablet and Attribute icons launch their respective compilers.

`OPEN TABLET CHERRY` selects the Cherry tablet. `PEN STYLUS` and `PEN PUCK` choose its input. The secondary buttons on the Cherry puck send Action and Return. For `OPEN TABLET SUMMAGRAPHICS`, choose `MM1812`, `MM1201` or `MM961`. The puck’s third and fourth buttons send Action and Return. `TABLETMENU` names a map compiled by COMPTAB. `KEYSIZE`, `LEFT`, `RIGHT` and `TOP` control the Cherry menu regions. Tablet points feed IDENTS and the mouse remains available for screen menus. `CLOSE TABLET` returns to mouse-only operation.

The shipped `xcdata/vn` lists extra entries for electronic design. The disk’s `xcdocs` does not explain their dialogs or syntax. Several entries have no corresponding overlay file in `POVLY:`, including LINK NETLINE, CHANGE TERMINAL and REVERSE NETWORK. The help describes CHANGE ATTRIBUTE and LIST ATTRIBUTE, but this distribution also lacks their corresponding overlay files. RESTORE VIEWPORT has the same limitation. These names are useful when reading an old command file or when looking for them in the menu:

- Component and terminal entries are `DRAW COMPONENT`, `DELETE COMPONENT`, `LIST COMPONENT`, `DRAW TERMINAL`, `CHANGE TERMINAL`, `LINK TERMINAL` and `UNLINK TERMINAL`.
- Network and netline entries are `DRAW NETLINE`, `BREAK NETLINE`, `CHANGE NETLINE`, `LINK NETLINE`, `UNLINK NETLINE`, `CHANGE NETWORK`, `DELETE NETWORK`, `LIST NETWORK`, `REVERSE NETWORK` and `VERIFY NETWORK`.
- The table also names `DRAW BOX`, `LINK TEXT`, `UNLINK TEXT`, `LINK TNODE`, `UNLINK TNODE`, `LINK SYMBOL` and `UNLINK SYMBOL`. Use the documented rectangle construction, node and family commands for the corresponding ordinary drafting workflows.

The May 1992 X-Shell startup credits Juan Wilson. The July 1992 announcement describes the combination of Applied Vector Technology’s X-CAD Professional and Grafx Computing’s X-Shell. [Amiga World, July 1992](https://amigaland.com/dataz/press_magazine/Amiga_World/Originals_PDF/Amiga_World_Vol_08_07_1992_Jul.pdf#page=14)
