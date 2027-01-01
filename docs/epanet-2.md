# Using EPANET 2.00.12 (Windows, 2008)

[![The water pipes of a farm](pictures/epanet-2.png)](https://youtu.be/z13M36YOmKA)

EPANET models pressurized water pipe networks: you draw junctions, reservoirs, tanks, pipes,
pumps and valves on a map, give them sizes and demands, and it computes flows, pressures, tank
levels and water quality over a period of time. It was written for the U.S. Environmental
Protection Agency's National Risk Management Research Laboratory (Water Supply and Water
Resources Division, Cincinnati), by Lewis A. Rossman. Version 2.0 dates from 2000; this build,
2.00.12, is from February 2008.

It is a drawing program only in a limited sense: the map is a diagram of a network. There are no
free lines, circles or dimensions, and every line is a pipe, pump or valve between two nodes.

There's a [film of drawing a farm's water pipes](https://youtu.be/z13M36YOmKA) in it.

## Getting it

The installer, `en2setup_0.exe` (about 1.5 MB), was on the EPA's site and is kept in the
[2017 snapshot of that site](https://19january2017snapshot.epa.gov/water-research/epanet_.html).
The program's Read Me says it is public domain software that may be freely copied and
distributed, and the installer shows the EPA's disclaimer. No key, serial number or registration
is asked for. The EPA later published version 2.2 as open source; this page is about 2.00.12.

## Installing and running it today

On Windows, run the installer and accept the defaults. It installs `Epanet2w.exe` (the program),
`epanet2d.exe` and `epanet2.dll` (the calculation engine), the help files `EPANET2.HLP` and
`TUTORIAL.HLP`, `ReadMe.txt`, `Updates.txt` and an `Examples` folder with `Net1.net`,
`Net2.net`, `Net3.net` and a calibration data file, `Net2-FL.dat`.

It runs under **Wine** (11.0, for one):

    wine en2setup_0.exe
    cd "$HOME/.wine/drive_c/Program Files (x86)/EPANET2"
    wine explorer /desktop=epanet,1024x768 Epanet2w.exe

(In a 32-bit Wine prefix the folder is `Program Files`.) Use the Wine virtual desktop, as in the
last line. Without it, clicks in dialog boxes can miss and the mouse can get stuck on the map.
Under Wine, Esc does not close the program's dialog boxes; click Cancel.

The help files are old Windows Help (`.HLP`) files, which current Windows and Wine may not open.
A converter such as `helpdeco` will turn them into readable text.

## The screen

- **Menu bar:** File, Edit, View, Project, Report, Window, Help.
- **Standard toolbar:** New, Open, Save, Print, Copy, Delete, Find, Run, Query, Graph, Table,
  Options. (Options opens the settings of whatever window is in front.)
- **Map toolbar:** Select Object (arrow), Select Vertex, Select Region, Pan, Zoom In, Zoom Out,
  Full Extent, Add Junction, Add Reservoir, Add Tank, Add Pipe, Add Pump, Add Valve, Add Label.
  Point at a button to see its name. Both toolbars can be dragged elsewhere, or hidden with
  View > Toolbars.
- **Network Map** window: the drawing.
- **Browser** window, with two tabs. **Data** lists objects by category, with Add, Delete and
  Edit buttons. **Map** chooses what the map is coloured by and which time is shown.
- **Status bar:** Auto-Length Off or On; the flow units (GPM at first); a tap icon; zoom;
  the X,Y position of the pointer. The tap is dry with no results, running after a successful
  run, and broken when the network has changed since the run.

A new project's map runs from 0,0 at bottom left to 10000,10000 at top right.

## Your first network, start to finish

This builds a reservoir, a pump, a loop of pipes and a tank, runs a day, and saves it.

**1. Start.** File > New.

**2. Place the nodes.** Click **Add Reservoir**, then click near the left of the map. Click
**Add Junction**, then click three times: one to the right of the reservoir, one further right,
and one below that second junction, making a triangle. Click **Add Tank** and click at the far
right, level with the second junction. A node tool stays selected until you choose another.
Nodes are numbered in the order made: reservoir 1, junctions 2, 3 and 4, tank 5.

**3. Join them.** Click **Add Pump**, click the reservoir, then junction 2. Click **Add Pipe**,
then click the two ends of each pipe: 2 to 3, 2 to 4, 4 to 3, and 3 to 5. Links have their own
numbers: the pump is 1, the pipes 2 to 5.

**4. Set the values.** Click **Select Object** (the arrow) and **double-click** the reservoir. The
Property Editor opens. Click a value, type, and press Enter. Double-click each of the other nodes
in turn. (A single click on another object can send the editor behind the map, as it does under
Wine.) The editor **keeps its scroll position** from the last object, so read the property name
before typing, and use the Up and Down arrows to reach rows that are out of sight.

| Object | Property | Value |
|---|---|---|
| Reservoir 1 | Total Head | 100 |
| Junction 2 | Elevation | 150 |
| Junction 3 | Elevation, Base Demand | 160, 150 |
| Junction 4 | Elevation, Base Demand | 155, 100 |
| Tank 5 | Elevation, Diameter | 230, 40 |

Leave the tank's levels (initial 10, minimum 0, maximum 20) and the pipes (length 1000 ft,
diameter 12 in, roughness 100) as they are. Close the editor.

**5. Give the pump a curve.** In the Browser's Data tab, choose **Curves** from the drop-down
list and click **Add**. In the Curve Editor type Flow 300 and Head 150 in the first row, and
click OK. From this one point EPANET makes the whole curve, shown as
`Head = 200.00-0.0005556(Flow)^2.00`. Now double-click the pump on the map, and set **Pump Curve**
to 1. (Make sure it is not the Pattern row.)

**6. Run it.** Click **Run** (the lightning bolt), or Project > Run Analysis. You should see
"Run was successful." If it says it was unsuccessful, Report > Status gives the reasons.

**7. Look at the results.** In the Browser's **Map** tab set Nodes to **Pressure** and Links to
**Flow**; the map is coloured, with legends. Report > Table, then OK, lists demand, head,
pressure and quality for every node. At the first hour junctions 2, 3 and 4 have about 39.1,
34.7 and 36.9 psi, the pump delivers about 328 GPM (the reservoir shows it as a negative demand),
and about 78 GPM of it goes into the tank.

**8. Run a whole day.** In the Data tab choose **Options**, double-click **Times**, set **Total
Duration** to 24 and press Enter. Run again. In the Map tab you can now step through the hours,
or press the play button to animate the map. Select the tank on the map, then Report > Graph,
choose Time Series and Parameter **Pressure**. The tank is already in the list, so just click OK.
Its pressure climbs from 4.33 to about 8.6 psi as it fills.

**9. Save.** File > Save As, and name it `first.net`. File > Exit. Start the program again and
use File > Open (or pick the file from the list near the bottom of the File menu): the network and
its values come back. Results are not stored, so run it again, and choose the map colouring again.

## Traps

- **Every new pipe is 1000 long** unless Auto-Length is on, however long it looks. Right-click
  "Auto-Length Off" in the status bar and pick "Auto-Length On" *before* drawing. Lengths are
  then taken from map coordinates (a pipe from x 2609 to x 7282 on a new map got 4672.90), so set
  the map dimensions to real distances first (View > Dimensions). Changing the switch does not
  change pipes already drawn.
- **There is no Undo** on the Edit menu. Deleting a node also deletes every link joined to it.
  Save before large changes.
- **A time-series graph needs a duration.** With Total Duration 0 (the default) the analysis is a
  single snapshot and the graph has one value and no line.
- **A pattern named 1 applies itself** to every junction that has no pattern of its own, because
  the hydraulic option Default Pattern is 1.
  Renaming it asks "Replace all references to Pattern 1 with ...?"; Yes makes the new name the
  Default Pattern too, so those junctions go on following it.
- **Export > Scenario starts with nothing ticked.** Clicking OK like that writes an empty file.
- **A round trip through `.inp` loses curve types.** The export writes `;EFFICIENCY: description` above a curve,
  but on opening the file again every curve has Curve Type PUMP, and its description is now "EFFICIENCY: description".
  Set the types again in the Curve Editor (the list there is VOLUME, PUMP, EFFICIENCY, HEADLOSS) and remove the prefix.
- **Text exports round coordinates.** `.inp` and `.map` keep two decimals, so 0.001234 becomes 0.00. Use a map unit in
  which two decimals are enough. DXF coordinates have only about seven significant digits.
- **Clicking a label on the map can move it** by a fraction of a screen pixel (X 5000 became 4992.21 after a
  double-click under Wine). To keep an exact position, type X and Y in the Label Editor, or select the label in
  the Browser and click Edit.
- **Import > Map draws nothing new.** It only moves nodes that already exist (matched by ID) and
  adds labels.
- **A table's Copy To copies only the selected cells.** Select the block you want first.
- **The Property Editor remembers where it was scrolled.** Typing straight after switching objects
  can put a value in the wrong row, for instance into a pump's Pattern or the Quality Time Step.
- **A map tool stays selected.** After placing objects, click the arrow before trying to select,
  or you will add another one.

## Menus

| Menu | Commands |
|---|---|
| File | New, Open, Save, Save As; Import (Map, Scenario, Network); Export (Map, Scenario, Network); Page Setup, Print Preview, Print; Preferences; recent files; Exit |
| Edit | Copy To; Select Object, Select Vertex, Select Region, Select All; Group Edit |
| View | Dimensions; Backdrop (Load, Unload, Align, Show); Pan, Zoom In, Zoom Out, Full Extent; Find, Query; Overview Map; Legends (Node, Link, Time, Modify); Toolbars; Options |
| Project | Summary, Defaults, Calibration Data, Analysis Options, Run Analysis |
| Report | Status, Energy, Calibration, Reaction, Full; Graph, Table; Options |
| Window | Arrange, Close All, list of open windows |
| Help | Help Topics, Units, What's New, Tutorial, About (F1 gives help on the current item) |

## Drawing and editing

### Adding objects
- **Junction, reservoir, tank:** choose its button and click the map.
- **Pipe, pump, valve:** choose its button, click the start node, then the end node. Both nodes
  must exist. Clicks on empty map in between make bends (vertices). Right-click or Esc while
  drawing cancels the link.
- **Label:** choose Add Label, click, type, press Enter.
- **From the Browser**: pick the category in the Data tab and click Add (or press
  Insert). For a link, type its Start Node and End Node in the Property Editor. A node needs X
  and Y coordinates to appear on the map.

Nodes and links are numbered separately, in the order made. Change the numbering with Project >
Defaults > ID Labels (a prefix for each type, and an increment), or edit an object's ID. IDs must
be unique among nodes, and among links. The help gives the limit as 15 characters in most places,
and its What's New as 31.

### Selecting and changing
- Click an object with the arrow to select it, or pick it in the Data tab. Pointing at one shows
  its name, such as "Junction 1", and the value being viewed.
- **Edit:** double-click it, or right-click > Properties, or select it and click the Browser's Edit
  button. Page Up and Page Down step to the previous or next object of that type.
- **Move:** drag a node or label. Its links follow. You can also type new coordinates.
- **Delete:** select, then press Delete, or use the Delete button on the toolbar or Browser. It
  asks "Delete selected object?" (a preference). A node takes its links with it.
- **Right-click an object** for Copy, Paste, Delete, Reverse, Vertices and Properties (on a link).
  Copy then Paste on another object of the same kind copies its properties, such as elevation.
  Reverse swaps a link's end nodes, for a pump or valve drawn the wrong way.
- **Right-click empty map** for the legends, Backdrop and Options.

### Shaping a link
Select the link and click **Select Vertex** (or right-click the link > Vertices). Bends show as
small squares. Press Insert, or right-click > Add Vertex, to put a new one on the link, then drag
it into place. Delete, or right-click > Delete Vertex, removes the selected one. Finish with
right-click > Quit Editing, or click another map tool.

### Groups
Click **Select Region**, click the corners of a polygon round the objects, and right-click or press
Enter to close it (Esc cancels). Edit > Select All takes everything in view. Then Delete
removes the group, or Edit > **Group Edit** changes them all at once: "For all Junctions
(or Pipes) within the outlined area", optionally "with" a property equal to, above or below a
value, then Replace, Multiply or Add To a property by a value. It reports how many were updated.
Junction properties on offer are Tag, Elevation, Base Demand, Demand Pattern, Emitter Coefficient
and Initial Quality.

## Object properties

In the Property Editor, `*` marks a property that must have a value. Computed results are listed
after the inputs and show `#N/A` until a run.

| Object | Inputs (new-project values) | Results |
|---|---|---|
| Junction | ID, X, Y, Description, Tag, *Elevation (0), Base Demand (0), Demand Pattern, Demand Categories, Emitter Coeff., Initial Quality, Source Quality | Actual Demand, Total Head, Pressure, Quality |
| Reservoir | ID, X, Y, Description, Tag, *Total Head (0), Head Pattern, Initial Quality, Source Quality | Net Inflow, Elevation, Pressure, Quality |
| Tank | ID, X, Y, Description, Tag, *Elevation (0), *Initial Level (10), *Minimum Level (0), *Maximum Level (20), *Diameter (50), Minimum Volume, Volume Curve, Mixing Model (Mixed), Mixing Fraction, Reaction Coeff., Initial Quality, Source Quality | Net Inflow, Elevation, Pressure, Quality |
| Pipe | ID, *Start Node, *End Node, Description, Tag, *Length (1000), *Diameter (12), *Roughness (100), Loss Coeff. (0), Initial Status (Open), Bulk Coeff., Wall Coeff. | Flow, Velocity, Unit Headloss, Friction Factor, Reaction Rate, Quality, Status |
| Pump | ID, *Start Node, *End Node, Description, Tag, Pump Curve, Power, Speed, Pattern, Initial Status (Open), Effic. Curve, Energy Price, Price Pattern | Flow, Headloss, Quality, Status |
| Valve | ID, *Start Node, *End Node, Description, Tag, *Diameter (12), *Type (PRV), *Setting, Loss Coeff. (0), Fixed Status (None) | Flow, Velocity, Headloss, Quality, Status |
| Label | Text, X, Y (upper left corner), Anchor Node, Meter Type (None), Meter ID, Font | |

What they mean:
- A negative Base Demand is water entering the network. Blank Demand Pattern means the Default
  Pattern. **Demand Categories** opens a table of extra demands, each with a base demand, pattern
  and name.
- An **emitter** is a sprinkler or nozzle: its flow is the coefficient times pressure to a power
  (0.5 by default), added to the demand.
- A tank's **Elevation** is its bottom; levels are water heights above it. It never goes below the
  minimum or above the maximum. A square tank can be given a diameter of 1.128 times the square
  root of its area. **Mixing Model** is MIXED, 2COMP (needs Mixing Fraction), FIFO or LIFO.
- Pipe **Initial Status** can be Open, Closed or CV (check valve: flow only from start to end).
  Gate and check valves are done this way, not as Valve objects.
- A pump needs either a **Pump Curve** or a constant **Power** (hp or kW); the curve wins if both
  are given. **Speed** is relative (1.2 is 20% faster). **Pattern** gives speeds over time; 0 is
  off.
- A label with a **Meter Type** (Node or Link) and Meter ID shows the current value of that object
  under its text. An **Anchor Node** keeps a label near that node when you zoom.

### Valves

| Type | Does | Setting |
|---|---|---|
| PRV, pressure reducing | limits pressure downstream | pressure |
| PSV, pressure sustaining | holds pressure upstream | pressure |
| PBV, pressure breaker | forces a pressure drop | pressure |
| FCV, flow control | limits flow | flow |
| TCV, throttle control | partly closed valve | loss coefficient |
| GPV, general purpose | your own head loss against flow | ID of a headloss curve |

A PRV, PSV or FCV cannot connect straight to a reservoir or tank (put a pipe between). PRVs
cannot share a downstream node or be in series, PSVs cannot share an upstream node or be in series,
and a PSV cannot connect to a PRV's downstream node. **Fixed Status** Open or Closed overrides the
setting.

## Curves and time patterns

In the Data tab choose **Curves** or **Patterns**, then Add, or select one and click Edit.

**Curve Editor:** ID, Description, Curve Type, a table of X and Y values (press Enter in the last
row for more, help), a plot and, for pumps, the equation. **Load** and **Save** read and write a
curve file. Curve types: Pump (head against flow), Efficiency (percent against
flow), Volume (tank volume against level), Headloss (for a GPV).

Pump curves: from **one point**, EPANET assumes a shutoff head of 133% of the design head
and a maximum flow of twice the design flow. **Three points** (low, design, maximum) are fitted
with a smooth curve. Two, or four or more, are joined with straight lines. Head must fall as flow
rises.

**Pattern Editor:** ID, Description, one multiplier per time period, and a bar chart with the
average. Load and Save as for curves. The period length is the **Pattern Time Step** (1 hour at
first), and a pattern repeats when it runs out: six values at 1 hour repeat every 6 hours. Assign
it to a Demand Pattern, Head Pattern, pump Pattern or source; a pattern given the ID 1 applies to
all other demands.

## Controls

Data tab > **Controls** > Simple or Rule-Based, then Edit, opens a plain text editor. Right-click
in it for Undo, Cut, Copy, Paste, Delete and Select All.

**Simple controls**, one per line, in these forms:

    LINK linkID status IF NODE nodeID ABOVE|BELOW value
    LINK linkID status AT TIME time
    LINK linkID status AT CLOCKTIME clocktime AM|PM

`status` is OPEN, CLOSED, a pump speed or a valve setting; `value` is a tank level or junction
pressure. For example, `LINK 6 CLOSED AT TIME 6` and `LINK 6 OPEN AT TIME 12` shut pump 6 from
hour 6 and start it again at hour 12.

**Rule-based controls**:

    RULE 1
    IF   TANK 1 LEVEL ABOVE 19.1
    THEN PUMP 335 STATUS IS CLOSED
    AND  PIPE 330 STATUS IS OPEN

Parts: `RULE id`, `IF` condition, more with `AND`/`OR`, `THEN` actions, optional `ELSE` actions and
`PRIORITY n` (higher wins). `OR` binds tighter than `AND`. Conditions use NODE, JUNCTION,
RESERVOIR or TANK with DEMAND, HEAD or PRESSURE (tanks also LEVEL, FILLTIME, DRAINTIME); LINK,
PIPE, PUMP or VALVE with FLOW, STATUS or SETTING; or SYSTEM with DEMAND, TIME or CLOCKTIME.
Relations: `= <> < > <= >= IS NOT BELOW ABOVE`. Actions set STATUS or SETTING. Rules are checked
every tenth of a hydraulic time step.

## Analysis options

Data tab > **Options**, double-click a category (or Project > Analysis Options). New-project
values in brackets; meanings.

- **Hydraulics:** Flow Units (GPM; CFS, MGD, IMGD, AFD give US units; LPS, LPM, MLD, CMH, CMD give
  metric), Headloss Formula (H-W; D-W Darcy-Weisbach; C-M Chezy-Manning), Specific Gravity (1),
  Relative Viscosity (1), Maximum Trials (40), Accuracy (0.001), If Unbalanced (Continue; or
  Stop), Default Pattern (1), Demand Multiplier (1.0), Emitter Exponent (0.5), Status Report (No;
  Yes lists status changes, Full adds convergence). CHECKFREQ (2), MAXCHECK (10) and DAMPLIMIT
  (0) tune convergence. Changing formula means changing every roughness; changing flow units
  changes what your other numbers mean.
- **Quality:** Parameter (None; type a chemical's name such as `Chlorine`, or Age or Trace), Mass
  Units (mg/L or ug/L), Relative Diffusivity (1), Trace Node, Quality Tolerance (0.01).
- **Reactions:** Bulk Reaction Order (1), Wall Reaction Order (First or Zero), Global Bulk Coeff.
  (0), Global Wall Coeff. (0), Limiting Concentration (0), Wall Coeff. Correlation (0). Negative
  coefficients are decay, positive growth, per day.
- **Times,** hours:minutes or decimal hours: Total Duration (0, a single snapshot), Hydraulic
  (1:00), Quality (0:05), Pattern (1:00) and Reporting (1:00) time steps, Pattern Start and Report
  Start (0:00), Clock Start Time (12 am), Statistic (None; or Average, Minimum, Maximum, Range).
- **Energy:** Pump Efficiency % (75), Energy Price per kWh (0), Price Pattern, Demand Charge (0).

### Water quality, step by step
For chlorine: set Quality > Parameter to `Chlorine`; set Reactions > Global Bulk Coeff. to -1; give
the reservoir an Initial Quality of 1; set a Total Duration (24 or more); run. Chlorine can then be
chosen in the map views and graphs, and Report > **Reaction** shows a pie chart of average reaction
rates in the bulk water, at pipe walls and in tanks, with the inflow rate. With no coefficient it
says "No reactions occurred". For **water age** choose Age; for **source tracing** choose Trace and
give a Trace Node. Quality needs a non-zero duration. To add chemical at a
node, use **Source Quality**: Concentration, Mass Booster, Flow Paced Booster or Setpoint Booster,
with a value and optional time pattern.

## Running

Project > Run Analysis or the lightning bolt. The result is "Run was successful", a note that
warnings were generated, or that the run was unsuccessful; details are in the Status Report.
Editing the network afterwards makes the results stale until you run again.

Common warnings: **negative pressures** (often part of the network is cut off, or a valve
setting is wrong or zero), **pumps cannot deliver head or flow**, **disconnected** nodes, **system
unbalanced** (try more Maximum Trials or different check settings).

## Looking at results

### Map
The Browser's Map tab colours nodes by Elevation, Base Demand, Initial Quality, and after a run
Demand, Head, Pressure or quality; links by Length, Diameter, Roughness, Bulk or Wall Coefficient,
and after a run Flow, Velocity, Unit Headloss, Friction Factor, Reaction Rate or quality. The Time
box, scroll bar and Rewind, Back, Stop and Forward buttons move through the run; the slider sets
animation speed.

**Legends:** View > Legends shows or hides them; double-click one to hide it, drag it to move it.
Right-click a legend to edit it: up to four break values, a colour for each band (click it),
**Equal Intervals**, **Equal Quantiles**, **Color Ramp**, **Reverse Colors**, Framed. The
pressure legend starts at 25, 50, 75 and 100 psi.

**Query** (View > Query or the toolbar): "Find Nodes with" or "Find Links with", a parameter,
Below, Equals or Above, and a value; Submit. Matches are highlighted and counted ("3 items
found"). The map colouring is set aside while the query box is open.

**Find** (View > Find): Node, Link or Sources, an ID, Find. It highlights the object, pans to it
and lists what connects to it.

### Tables
Report > Table: **Network nodes** or **Network links** at a time, or a **time series** for one node
or link. The **Columns** page picks values and sorting; the **Filters** page sets conditions, such
as Pressure Below 20, joined by AND. Report > Options changes an open table.

### Graphs
Report > Graph:

| Type | Shows |
|---|---|
| Time Series | a value against time for chosen nodes or links |
| Profile Plot | a value along a list of nodes at one time |
| Contour Plot | regions of equal value over the map (needs enough nodes: a seven-node network gives "Too few nodes to contour") |
| Frequency Plot | how many objects are below each value at one time |
| System Flow | total water produced and consumed against time |

Choose Parameter, Time Period and Object Type. The object selected on the map is already in the
list; select another and click **Add**. Adding one twice draws it twice. Delete, Move Up and Move
Down edit the list; a profile's list can be saved and loaded.

**Report > Options** (or right-click a graph) sets panel and background colours, 3D, titles and
fonts; axis minimum, maximum, increment and grid lines; the legend; and each series' lines,
markers, patterns and labels. Ctrl-drag left to right zooms in, right to left zooms out, and
Ctrl with the right button pans. Contour plots have filled or line style, level and line settings.

### Reports
- **Status:** run times, warnings and, if Status Report is set, changes of link status.
- **Energy:** for each pump, percent utilization, average efficiency, kWh per million gallons,
  average and peak kW, cost per day, and the demand charge; a Chart page compares pumps.
- **Reaction:** see water quality above.
- **Full:** asks for a file name and writes a text report: title, link table, pump energy, and for
  every time step each node's demand, head, pressure and quality and each link's flow, velocity,
  headloss and status.
- **Calibration**: compares results with field measurements. First put them in a text
  file, one file per quantity: location ID, time in hours, value; `;` starts a comment; a repeated
  location may be left blank. Register it with Project > **Calibration Data** (Browse, Edit). Then
  Report > Calibration, pick the quantity and locations. Pages: Statistics, Correlation Plot, Mean
  Comparisons. A time series graph of one location also shows its measurements.

## The map

- **View > Dimensions:** lower-left and upper-right coordinates, units Feet, Meters, Degrees or
  None, and **Auto-Size** from the objects. Set this first if you use Auto-Length or a backdrop.
- **Zoom In:** click to double the scale, or drag a box. **Zoom Out** steps back. **Pan:** drag.
  **Full Extent** shows everything. **Overview Map** is a small window whose rectangle you drag to
  move the view.
- **Backdrop:** View > Backdrop > Load takes a `.bmp`, `.emf` or `.wmf`, made elsewhere, to draw
  over. A metafile scales better than a bitmap. **Align** drags the network over it; **Show** and
  **Unload** hide or remove it. The project stores the file's name and position, not the picture.
- **View > Options** (Map Options): *Nodes* size, proportional to value, border, display junctions;
  *Links* size, proportional to value; *Labels* display, transparent, minimum zoom; *Notation* node
  and link IDs and values, font size, minimum zoom; *Symbols* tanks, pumps, valves, emitters,
  sources; *Flow Arrows* None, Open, Filled or Fancy, with size (seen only after a run); *Background*
  colour.

## Project settings and preferences

**Project > Summary:** title (optionally used as the printed header), notes, and counts of each
object.

**Project > Defaults:** *ID Labels*; *Properties* (node elevation 0, tank diameter 50, tank height
20, pipe length 1000, auto length off, pipe diameter 12, pipe roughness 100); *Hydraulics*. Tick
"Save as defaults for all new projects" to keep them. New defaults apply to objects made afterwards.

**File > Preferences.** *General:* Bold Fonts (off), Blinking Map Hiliter (on), Flyover Map
Labeling (on), Confirm Deletions (on), Automatic Backup File (off; saves a `.bak` of a project
when opened, help), Temporary Directory (must be writable). *Formats:* decimal places for each node
and link result (2 for demand and flow).

## Files

| File | Made by | Notes |
|---|---|---|
| `.net` | Save, Save As | the project, binary |
| `.inp` | Export > Network | the whole model as text; Open and Import > Network read it |
| `.scn` | Export > Scenario | chosen data sets as text; Import > Scenario reads it |
| `.map` | Export > Map, Text | coordinates, vertices, labels; Import > Map reads it |
| `.emf` | Export > Map, Metafile; Copy To | picture, with the legends on screen |
| `.dxf` | Export > Map, DXF | drawing for CAD programs; EPANET cannot read it back |
| `.bmp` | Copy To | picture of the map |
| `.rpt` | Report > Full | text report |

**Opening.** File > Open takes `.net` and `.inp`, and tells them apart by content, not name. It
asks "Save changes made to current project?" when needed.

**`.net`** holds what the `.inp` holds plus legend colours and ranges, map display settings, the
names of calibration files and printing options. It starts with the bytes `06 09` and the
text `<EPANET2>`. It is a stream of typed Delphi values; properties are stored as the text typed, coordinates as
80-bit numbers. Text with accents or other non-ASCII characters is stored as UTF-8 (in `.inp` it is Windows-1252).
The choice of what colours the map (Browser, Map tab) is not saved.

**`.inp`** is plain text in bracketed sections: `[TITLE] [JUNCTIONS] [RESERVOIRS] [TANKS] [PIPES]
[PUMPS] [VALVES] [TAGS] [DEMANDS] [STATUS] [PATTERNS] [CURVES] [CONTROLS] [RULES] [ENERGY]
[EMITTERS] [QUALITY] [SOURCES] [REACTIONS] [MIXING] [TIMES] [REPORT] [OPTIONS] [COORDINATES]
[VERTICES] [LABELS] [BACKDROP] [END]`. Lines are limited to 255 characters; `;` starts a comment.
You can edit it in a text editor and open it again. Keep the `.net` as well: the export rounds coordinates to two
decimals, and opening it turns every curve into a Pump curve (see Traps).

**Importing a layout made elsewhere**: a text file with just `[TITLE]`, `[JUNCTIONS]`
(IDs), `[PIPES]` (ID, start, end), `[COORDINATES]` (node, X, Y) and `[VERTICES]` (pipe, X, Y, one
line per point) opens with Import > Network. Change junctions to tanks or reservoirs afterwards.

**Scenarios.** Export > Scenario offers Nodal Demands, Pipe Diameters, Pipe Roughness, Initial
Quality, Reaction Coefficients and Controls, with a Notes box. Tick what you want. Import >
Scenario replaces the data of those kinds in the open project with the file's.

**DXF junctions** can be open circles, filled circles or filled squares; some DXF readers cannot
show the filled circles.

## Copying and printing

**Edit > Copy To** copies the window in front: to Clipboard or File, as Bitmap, Metafile or Data
(Text). A map offers the two pictures, a table only text (of the selected cells), a graph can also
give its data.

**Printing**: File > Page Setup (printer, paper, portrait or landscape, margins, header,
footer, page numbers), Print Preview, Print. It prints the window in front: map, graph, table,
report, or the selected object's properties. The three commands are greyed when there is no
printer.

## Units

| Quantity | US (CFS, GPM, MGD, IMGD, AFD) | Metric (LPS, LPM, MLD, CMH, CMD) |
|---|---|---|
| Length, elevation, head, tank diameter | ft | m |
| Pipe and valve diameter | inches | mm |
| Pressure | psi | m |
| Velocity | ft/s | m/s |
| Power | hp | kW |
| Volume | cubic ft | cubic m |
| Darcy-Weisbach roughness | millifeet | mm |

Age is in hours, trace in percent, concentration in mg/L or ug/L. Headloss on the map is per 1000
ft or m.

Typical roughness for new pipe, Hazen-Williams C: cast iron 130-140, concrete 120-140, galvanized
iron 120, plastic 140-150, steel 140-150, vitrified clay 110.

## Error numbers

101 out of memory. 110 equations cannot be solved (often a part with no path to a tank or
reservoir). 200 input errors, followed by: 201 syntax; 202 bad number; 203, 208 undefined node;
204, 210 undefined link; 205 undefined pattern; 206 undefined curve; 207 control on a check valve;
209 bad node value; 211 bad link value; 212 undefined trace node; 213 bad option; 214 line too
long; 215 duplicate ID; 216, 217 bad energy data; 219 valve joined to a tank or reservoir; 220
valve joined to another valve; 221 misplaced clause in a rule; 223 too few nodes; 224 no tank or
reservoir; 225 tank levels wrong; 226 pump with no curve or power; 227 bad pump curve; 230 curve X
values not increasing; 233 unconnected node. 302-304 cannot write temporary files (check the
Temporary Directory); 308, 309 cannot save results (disk full).

## Modelling recipes

- **Groundwater well:** a reservoir at the water table's head, with a pump from it. Or a junction
  with negative demand equal to the pumping rate.
- **Sizing a pump for a flow:** close the pump, put that demand on its suction node and the same
  negative demand on its discharge node; the head difference is what it must give. **For a head:**
  replace it with a PBV facing the other way.
- **Set source flows:** replace reservoirs with negative-demand junctions, keeping at least one
  tank or reservoir.
- **Fire flow:** add it to the node's demand and read the pressure; or give the node a very large
  emitter coefficient and add the required pressure (2.3 ft per psi) to its elevation, and read
  the actual demand.
- **Pressurised tank:** a very short, very wide tank set at its pressure head.
- **Backflow preventer:** a GPV with a headloss curve, in series with a check-valve pipe.
- **Tank filled from above:** a PSV set to 0, with its nodes at the inlet's height, then a short
  wide pipe; a check valve on the outlet.
- **Trihalomethanes:** bulk order 1, limiting concentration set to the maximum, positive bulk
  coefficient.
