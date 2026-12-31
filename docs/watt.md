# Using WATT Mechanism Design Tool 0.71 demo (Heron Technologies, Windows, 2000): four-bar linkage design

[![A four-bar linkage and the path of its point](pictures/watt.png)](https://youtu.be/e2cES4LPnOQ)

WATT finds mechanisms for you. You draw the path a point should follow and the areas where the fixed pivots may go; the program searches for four-bar linkages whose coupler point traces that path, lists them best first, animates the one you pick and draws graphs of it. It was made by Heron Technologies bv (Hengelo, The Netherlands). The help file credits H.J.J. Draijer, F.G.M. Kokkeler and J.J. Thomassen. The About box shows version 0.7.1, date 9/8/2000.

There's a [film of drawing a linkage to lift a hay rake tooth](https://youtu.be/e2cES4LPnOQ) in it.

## What the demo cannot do

**You cannot keep your work.** Save, Save As, Print, Report (HTML), Export to Excel and Import DXF all answer:

> This function is not supported in this demo!
> Updates are available from the Heron website.
>
> Do you wish to get a license?

Answer No. There is no Copy command either. Write the joint coordinates down, or take screenshots, before you close the program. Only four-bar mechanisms work; the other five type buttons are grey.

According to the help, the full version adds coupler plane rotation, a sketched coupler, DXF import (AutoCAD compatible), Excel export (for SolidWorks or Working Model), and four-bar slider, cam driven and six-bar Stephenson and Watt mechanisms.

## Installing and starting

The download `watt071.zip` holds `readme.txt` and `watt071.exe`, an InstallShield installer (Windows 9x or NT). It runs under Wine 11 on a current Linux system. It asks you to accept a licence and to type a name and company, and installs `Watt.exe`, `WATTHELP.HLP`, `watt.ini` and `about.WAV`, by default in `Program Files (x86)\Heron\WattDemo` on a 64-bit system.

The demo's date has passed. It starts with this message:

> This demo version has expired on 10/10/2000
> Updates are available from the Heron website.
>
> Do you wish to get your update now?

Choose **No** and the program carries on. Then:

* `Cannot find 'C:\Xenoware\Projects4\Watt\Watthelp.hlp'. Do you want to find this file yourself?` Choose No. The program looks for its help in the maker's own folder.
* `Thank you for trying Watt Demo / Please register for updates and information!` with a box "Don't ask me again" and the buttons Go to Registration and Later. Choose **Later**.

When you quit (File > Exit) one more box, titled Survey, says `Thank you for trying Watt Demo. / Please tell us what you think. / Complete our survey!` Choose **Later**. Nothing asks whether to save your work.

## The window

* Left: two tabs. **List** holds the mechanisms found; **Properties** holds the joints and links of the selected one.
* Middle: two tabs. **Mechanism** is the drawing plane; **Coupler** shows the moving object (a small house shape in the demo).
* Bottom: the graph window with eleven tabs.
* Status bar: the X and Y of the mouse, and a hint or the name of the thing picked.

The drawing starts with the origin at the centre. X is to the right, Y up, and the unit is millimetres.

## A first job, from start to finish

The aim: a point that travels an arch 300 mm wide and about 60 mm high.

**1. The path.** Click the *Add curve point* button (green dots and a cross, above the drawing), or use Edit > Add Curve Point. Hold **Shift** and click four times, left to right, then release Shift. The program joins the numbered points with a smooth curve.

**2. Exact coordinates.** Double-click each point. The *Curve Point* box has X and Y fields. Type X, press Tab, type Y, press Enter. Enter (0, 0), (100, 50), (200, 50) and (300, 0).

**3. Ground pivot area.** Click *Add Area* (the dotted square with a cross) and drag a rectangle below the path. Double-click a corner of it and enter X min -100, X max 400, Y min -300, Y max -100. In this box (and in *Max time*) double or triple clicking does not replace the old number: click in the field, press End and delete it with Backspace, then type. Areas may overlap, and you can add several.

**4. Search.** Click *Generate* (the mortarboard, at the top of the List tab), or Synthesis > Generate, or Ctrl+G. A progress bar shows the time remaining; here it was about a minute. Mechanisms appear while it runs. According to the help, clicking Generate again stops it early.

**5. Choose.** The list is sorted by the *Total* column, smallest (best) first; the columns are Name, Nr, Total, Error and Length. Click a row. Look at the link lengths too: a result high in the list can have a link only a few millimetres long (one had a rocker of 9.474 mm). The linkage is drawn with its path in blue over your green one. The search does not give the same mechanisms every time, so your numbers will differ from those below.

**6. Read it.** Open the Properties tab. One result for this job:

| Joint | x [mm] | y [mm] | what it is |
|---|---|---|---|
| 1 | 37.147 | -143.734 | ground pivot of the input crank (ringed red) |
| 2 | -2.534 | 86.932 | crank / coupler pin |
| 3 | 129.298 | -141.980 | ground pivot of the rocker |
| 4 | -41.074 | 12.666 | coupler / rocker pin |
| 5 | 0.000 | 0.000 | the coupler point, at its start |

| Link | Joints | Length [mm] |
|---|---|---|
| 1 (ground) | 1-3 | 92.167 |
| 2 (input crank) | 1-2 | 234.054 |
| 3 (coupler) | 2-4 / 2-5 / 4-5 | 83.670 / 86.969 / 42.982 |
| 4 (rocker) | 3-4 | 230.090 |

The table shows the start position and does not change during animation.

**7. Animate.** The buttons above the drawing are: back (|◄), Stop, Pause, Start and Step (►|). The three red bar buttons at the far right set low, medium or high speed. Analysis > Start and Analysis > Reset do the same as Start and Stop. Zooming and adding points are greyed while it generates.

**8. Analyse.** Click through the graph tabs, and move the mouse over a graph to read the value at that place. For the mechanism above with the standard input (constant velocity, 1.000 s): path length 327.160 mm, largest path error 5.134 mm, the crank turns -83.486° (clockwise) at -13.914 rpm, the coupler turns -207.709°, and the transmission angle ends at 5.831°.

## Checking a result by hand

Everything about positions follows from the lengths. Joint 2 = joint 1 + L12 (cos θ, sin θ). Joint 4 is where the circle of radius L24 about joint 2 meets the circle of radius L34 about joint 3. Joint 5 is where the circle of radius L25 about joint 2 meets the circle of radius L45 about joint 4. (Keep the same side of each pair as at the start.)

With the numbers above:

* crank: √(39.681² + 230.666²) = 234.054 ✓
* coupler point at the start, from joint 2: √(2.534² + 86.932²) = 86.969 ✓; from joint 4: √(41.074² + 12.666²) = 42.98 ✓
* starting crank angle θ = 99.76°. After turning -83.486° the coupler point comes out at (300.00, 0.00), the fourth path point ✓, having travelled 327.17 mm (program: 327.160).
* crank speed: 83.486° in 1 s = 83.486 / 360 × 60 = 13.914 rpm ✓
* transmission angle μ (between links 2-4 and 3-4): cos μ = (L24² + L34² - d²) / (2 L24 L34), d = distance from joint 2 to joint 3. At the end this gives 5.83° ✓.

## Do not trust the velocity, acceleration and ratio graphs

In this build the point's **Velocity** and **Acceleration** curves do not agree with the program's own positions. For the mechanism above (1 s, constant velocity) the Velocity graph falls from 0.341 to 0.164 m/s. The Path graph, and a calculation from the link lengths, show the point speeding up, from about 0.12 to 1.03 m/s. The graph starts at 0.341 m/s, which is the speed of the crank pin (joint 2), not of the coupler point. Acceleration starts at 2.481 m/s² where the calculation gives 0.10, and **Ratio 3:2** starts at 4.99 where the geometry gives 1.78. Get speeds from the Path graph (its slope) or calculate them. Path, the rotation graphs, the input graphs and the transmission angle agreed with calculation.

There are no force or torque results.

## Graphs

| Tab | Shows |
|---|---|
| Path Error | distance from your path, against path length (mm) |
| Path | distance travelled by the coupler point, against time |
| Velocity, Acceleration | of the coupler point, m/s and m/s² (see the warning) |
| Output Rotation | rotation of the coupler (link 2-4), degrees |
| Input Rotation / Velocity / Acceleration | the crank: degrees, rpm, rad/s² |
| Ratio 3:2, Ratio 4:2 | angular speed ratios of coupler and rocker to crank (see the warning) |
| Transmission Angle | degrees |

## Input Function

Analysis > Input Function, or the clock button on the List tab. *Max time* is the length of one movement in seconds. *Function Type*: Constant Velocity, Constant Acceleration, 3-4-5 polynomial, Sinusoidal. Small Displacement, Velocity and Acceleration tabs preview the shape. With Sinusoidal and 2 s, the crank above starts and ends at rest and peaks at -13.914 rpm, twice its mean of 6.957 rpm.

## Editing the path and areas

* Move a curve point: drag it with the **right** button. Change it exactly: double-click, or select it and use Edit > Properties (Shift+Ins).
* Delete: click the point or area, then press Delete or use Edit > Delete.
* Resize an area: drag a corner, or double-click a corner for exact limits.
* Shift held while clicking keeps the add tool active.
* Right-click in the drawing gives Properties, Add Curve Point, Add Area, Delete.

## Synthesis

**Synthesis > Options**, tab *General*:

| Setting | Standard |
|---|---|
| Apply link length penalty | on |
| Restrict link length to | off (1000.000 mm) |
| Minimum Transmission Angle | 5.000° |
| Allow solutions outside area | 0 % |

Tab *Input/Output*: *Specified input rotation* and *Specified output rotation*, each with a tick box; the greyed figures differ (90° and 50° in one session, 57.296° in both in another), so type your own.

**Optimize** (the exclamation mark, Synthesis > Optimize, Ctrl+T) improves the selected mechanism's fit. The change may be very small or large: one result's Total went from 0.039 to 0.009. **Check that the lever can turn as far as you need:** several good matches can't turn the input link full circle, so play the animation and look at the Input Rotation graph before you plan a crank.

If nothing appears: allow a percentage of solutions outside the area and generate again. A four-bar can only trace paths shaped like a distorted figure 8 or part of one.

Right-click a row of the list for Select, Optimize, Delete, Clear All, Input Function and Export to Excel. The two cross buttons above the list are Delete Mechanism and Clear List.

## Views, units, coupler

* **View**: Fit (Ctrl+F), Center, Zoom In (Ctrl+I), Zoom Out (menu shows Ctrl+O, which is also the shortcut of File > Open), Units.
* **View > Units**: SI units (meters), SI Engineering (millimeters), or US Customary Units (inches). Two *Numerical Precision* boxes, standard 7 and 3. In inches the accelerations are in ft/s².
* **x,y / r,θ** buttons: Cartesian or polar coordinates. In polar, Properties shows R and Arg [°].
* **List** and **Graph** buttons hide or show those panes. **Fit On Select** (on as standard) zooms to the mechanism you pick.
* **Coupler On / Off** (two arc buttons at the right of the top row): draws the dummy coupler moving with the mechanism.
* **Show Instant Centers** (circle with a dot): draws the track of the instant centre as a dotted line.
* **Coupler tab**: import DXF, fit, zoom, line, trim and coupler pivot area. The drawing tools are greyed in the demo.

## All menus

* **File**: New (Ctrl+N), Open (Ctrl+O), Save (Ctrl+S), Save As, Import DXF, Export to Excel, Report, Exit (Ctrl+X).
* **Edit**: Properties (Shift+Ins), Add Curve Point, Add Area, Delete (Del).
* **View**: Fit, Center, Zoom In, Zoom Out, Units.
* **Analysis**: Start, Reset, Input Function.
* **Synthesis**: Generate (Ctrl+G), Optimize (Ctrl+T), Options.
* **Help**: Contents, Search for Help On, How to Use Help, Quick Tutorial, Register, Survey, Consultancy, Feedback, About.

Contents, Search, How to Use Help and Quick Tutorial give the "Cannot find ... Watthelp.hlp" message. To read the help, open `WATTHELP.HLP` from the install folder in a Windows help viewer. Register, Survey, Consultancy and Feedback are meant to reach a company website or e-mail address of the year 2000. **About** shows the version, "Licensed to:", "Expires: 10/10/2000" and the buttons OK, Credits, License and Support.

## Files

File > Open offers `Watt files (*.watt)` (the pattern is `*.watt;*.wat`) and `All files`. No sample files come with the demo, and it cannot make any. The save box in the program's resources also lists HTML documents, for the report. `watt.ini` holds an e-mail address placeholder and an activation code of 0.

## Traps

* Nothing can be saved, printed or exported: note your numbers before you quit.
* Velocity, acceleration and ratio graphs are wrong (above).
* Under Wine a dialog can slip behind the main window; the program then seems to ignore clicks. Bring the dialog to the front.
