# Using Dizzy (DOS, 1994)

[![A lane around a springhouse, plotted from its saved points](pictures/dizzy-road.png)](https://youtu.be/l5rc9qcWppg)

Dizzy is Paul Kunkel’s road alignment and survey point calculator. Give it a horizontal centreline, optionally add a vertical profile and cross slopes, and it calculates coordinates at the stations and offsets you ask for. It writes points back to the coordinate file and can export alignments to Tripod Data Systems (TDS) and Geodimeter equipment. You work at text prompts in DOS. The program has no drawing window. Use a TDS point list with its coordinates for plotting in TDS.


There's a [film of drawing a lane around a springhouse](https://youtu.be/l5rc9qcWppg) in it.

This guide covers the July 1994 executables in the October 1994 `DIZZY.ZIP` from the Simtel engineering collection. The archive includes Kunkel’s reference (`DIZZY.TXT` and `DIZZY.WRI`), tutorial (`TUTOR.TXT` and an illustrated `TUTOR.WRI`), and a set of `TEST*` files. The reference and tutorial describe the original workflows. The keys, saved files and numerical examples below were checked in DOSBox-X. The HP-95 and serial sections distinguish DOS testing from the instructions for the original hardware. [Simtel MS-DOS engineering index](https://infania.net/misc/simtelnet/msdos/engin.html)

## Start and save

Extract the archive into a writable DOS folder. In DOSBox-X, mount that folder as a drive, switch to it, and type `DIZZY`. There’s no installation step or mouse setup. Keep the coordinate file, sequence and optional profile and slopes together in the DOS working directory. Start with short DOS names such as `BEND.ASC`, and keep a backup of the coordinates. The program rewrites them even if a session only opens and inspects the alignment.

| Program | Start it for |
| --- | --- |
| `DIZZY.EXE` | PC version. Reads and rewrites a comma-separated ASCII coordinate file. |
| `TDIZZY.EXE` | HP-95 version. Uses TDS binary `.CR5` coordinates and updates them in place. Runs in DOSBox-X too. |
| `ROADOUT.EXE` | PC serial transfer of a Geodimeter roadline. |
| `GEO.EXE` | DOS field computer serial transfer of a Geodimeter roadline, coordinates or job file. |

Use a single letter at a menu. Press Enter after a filename, number or expression. The current prompt tells you which kind of input it expects. Main-menu **E** finishes and saves. Keep the same DOS session open until it returns to the DOS prompt. In the PC version the calculations first go into `DIZZY.MT` and the final exit copies them back into the ASCII file. If you close the emulator early or press Ctrl+C before the final write, the ASCII file may still have the old points. Use separate working directories for concurrent runs because the temporary filename is fixed. In the HP-95 version, changes can reach the binary coordinate file during the session.

### Opening a job

The PC version asks for these in order.

| Prompt | What to enter |
| --- | --- |
| **Enter COGO file name** | Coordinates in generic comma-separated ASCII. Include the extension. Dizzy looks for the same stem with `.SEQ`. |
| **Input first line of sequence file** | Physical line number of the desired baseline’s start. Count comment lines. You can start on a preceding comment if the range includes the baseline itself. |
| **Input last line of sequence file** | Physical line number of the final line to use. Enter alone accepts the first line, for a one-line sequence. |
| **Enter PVI file name** | Optional vertical profile, with or without `.PVI`. Enter alone omits it. Selecting it also looks for a matching `.SUP` in the working directory. |
| **Enter first new point number** | Enter alone starts at one past the highest point number. Use this for consecutive IDs safely above the control points. |
| **Input station of point #…** | Station of the first sequence point. Enter alone starts at zero. Type `500` for station 5+00. |
| **Input horizontal offset** | Distance or expression. Enter alone initially means zero. |
| **Input vertical offset** | Elevation difference or expression, offered when a profile is loaded. Enter alone initially means zero. |

Station numbers on screen have the conventional plus sign. Use plain numbers at prompts and in files. Typing `5+00` for the starting station set it to 5, displayed as `0+05.00`. The numerical units come from your coordinates. Use the same linear unit for all coordinates, station lengths, curve lengths and offsets.

The startup has no setting to remember a chosen profile, a line range or the initial station in the PC coordinate file. Record them for each alignment. To switch the baseline sequence or profile, finish and start a new session. You can change the other settings from **C** while the job is open.

## Prepare the input files

Use a plain text editor. In DOS, the lines normally end with CRLF. Name the coordinate and sequence files alike up to the extension. The profile and superelevation files form a separate pair with their own shared name.

### Coordinates, `.ASC` or another text extension

Each point has a number, northing, easting, elevation and description in that order, separated by commas. For example, `1,2000,1000,95,START` places point 1 at northing 2000, easting 1000 and elevation 95. Point numbers must be integers from 1 to 999999. **List the points in ascending number order before Dizzy reads the file.** In the tested PC version, each record threw away every point already read that had a higher number, without a message, and exit saved the file without them. A file listing points 7, 3 and 12 came back as 3 and 12. One listing 5, 6, 2, 9, 1 came back as point 1 alone. Gaps are fine, and computing a new point into a gap did not disturb higher points. High numbers are slow: at startup Dizzy builds a working file with a 70-byte slot for every number from 1 to the highest, so a job numbered near 999999 needs about 70 MB and minutes of `Transferring`. Use `-9999` where no elevation is known. An empty elevation field is saved as 0. Use simple descriptions without commas for reliable interchange. Keep the extension distinct from `.SEQ`.

The rewrite brings northings and eastings to up to eight decimal places and elevations to up to five. It pads descriptions to 20 characters and truncates longer descriptions. Gaps in point numbers are allowed. The control points’ input elevations stay in the coordinate file. Station elevations are calculated from the PVI profile when there is one. Without a profile, the tested program stored `-9999` for new points even when the control points had elevations.

### Horizontal sequence, `.SEQ`

A baseline is an ordered sequence of points within the coordinate file. Start every new baseline with a period attached to its first point. Use positive IDs between tangents, separated by spaces or commas. A baseline can continue across lines. The tutorial gives a limit of 200 point numbers and recommends lines under 80 characters. It recommends 39 on the narrower HP-95 display. The shorter lines also make the physical line count easier to follow.

| Entry | Meaning |
| --- | --- |
| `.10 11 12` | Start at 10, then straight to 11 and 12. |
| `.10*13` | Expand the ascending range into 10, 11, 12 and 13. |
| `11 -20 12` | Begin the circular curve at 11 (PC), use 20 as the centre or radius point (RP), and end at 12 (PT). |
| `11 -20 -12` | Use the sweep greater than 180° from 11 to 12 about 20. The minus on 12 marks the long sweep. The next number can be a new negative RP, as at a reverse or compound curve. |
| `11 -20 -11` | A full circle about 20, starting and ending at 11. It turns left (counterclockwise). |
| `@ MAIN ROAD` | Comment. The rest of that physical line is ignored, even after point entries. |

At exactly 180° the sign of the PT picks the direction: a positive PT turns left (counterclockwise) and a negative PT turns right. For a circle, supply matching distances from RP to PC and to PT. Dizzy reports mismatched radii or a missing PT. Start a baseline at a real station point, since it cannot begin at a radius point. A PC is the point of curvature and a PT is the point of tangency. A PRC is a point of reverse curvature, a PCC is a point of compound curvature, and an AP is an angle point between elements. Spirals are outside the sequence grammar.

The physical line selection picks one baseline at a time, even if a file contains several. Write the profile name in a comment as a reminder. Select that PVI file yourself at the prompt. Reversing a baseline changes the direction of increasing station and swaps its notion of left and right.

### Vertical profile, `.PVI`

Use one record per point of vertical intersection (PVI), with **station, PVI elevation, vertical curve length**. Put the stations in ascending order. Enter `0` for a sharp grade break. Give the first and last entries a length of zero, so each interior curve has both an arriving and a departing grade. The program checks for a negative length, a missing end grade, fewer than two entries, out-of-order stations and overlapping curves.

For example, the following describes a climb from 100 to the PVI at elevation 110, followed by a level tangent. The 40-unit vertical curve extends from station 80 to 120. The actual elevation at station 100 is 109.5.

```text
0,100,0
100,110,40
220,110,0
```

A PVI is the intersection of the straight grade tangents. The travelled profile follows the parabola through the curve limits when the length is nonzero. Add entries to cover the full horizontal range for which you want elevations. The PC version saved `-9999` for stations outside the profile span. Two entries at a single station can model a vertical step, such as a manhole drop. In the tested step at station 50, an odd-station query returned the elevation on approach. The point list export included both elevations at that location. The road file export omitted the profile after warning about the vertical drop.

### Cross slopes, `.SUP`

Keep the same stem as the PVI file. Use one record per slope change or transition limit, with **station, signed slope, side**. The slope here is a decimal rather than a percent. Use `1` for right and `-1` for left, relative to travel in the sequence. A negative slope descends as you move away from the centreline, on either side. For a normal 2% crown enter `-0.02` on both sides.

Put the entries in ascending station order **on each side**. They can be interleaved, but grouping each side makes checking easier. Give each side at least two entries to use it. Dizzy interpolates a straight transition between neighboring entries on that side. Repeat a slope at the two ends of a constant stretch. Cover the station range for which you want to use it. Leave the vertical offset at zero to get unmodified centreline grades, or choose **S** in the vertical expression to apply the slopes.

For example, station `130` halfway between `100,-0.02,1` and `160,0.04,1` uses a right-side slope of +1%. A point ten units right is therefore 0.1 units above the profile.

## Compute and change settings

| Main key | Command |
| --- | --- |
| **A** | All stations at a specific interval. Sets an interval, then works on one or more station ranges. |
| **O** | Odd stations. Computes a station each time you give one. |
| **C** | Change offset parameters. See below. |
| **T** | TDS files. Opens the point list and road file menu. |
| **G** | Geodimeter roadline. Writes the current horizontal alignment. |
| **E** | Exit. Saves the coordinate file and returns to DOS. |

With **A**, enter the interval, first station and last station. Dizzy generates the stations at multiples of the interval within that range, plus the baseline’s ends, tangent and circular junctions, and angle points in range. Use an interval of `0` for those geometric breakpoints alone. Give another first and last station to run a second range at the same interval. Press Enter at the **first station** prompt to leave the command. The tested program could write both an interval point and a breakpoint at the same station when they coincided, so check for duplicate coordinates with different IDs.

With **O**, enter a whole or fractional station, such as `130` or `1254.87`. Any accepted point gets a point ID, and the next query uses the next number. Press Enter at the **station** prompt to return.

With **A** at a sharp turn, a horizontal offset uses the perpendicular to the incoming element and the perpendicular to the outgoing element. Both results can have the same station label. **O** at the same angle point returned the incoming-side result alone. In the tested right-angle baseline starting at station 500, a ten-unit left offset at station 600 produced `N1010,E1100` and `N1000,E1090`. Tangents continuing smoothly into arcs normally give one offset. The tutorial also describes two offsets at a broken-back curve junction.

The screen showed point numbers and station/offset descriptions during computation. After **E**, inspect the coordinate file for the full northing, easting and elevation. A generated description such as `1+30.00\Rt10.00` means station 130, ten units right. `Lt` means left and the number after it is a magnitude. The label is rounded for readability.

### Change offset parameters, main **C**

| Key | What changes |
| --- | --- |
| **P** | Next point number. |
| **S** | Station of the first point in the selected baseline. |
| **H** | Horizontal offset expression. |
| **V** | Vertical offset expression. It appears when a PVI profile is loaded. |
| **E** | Return to the main menu with the new settings. |

The menu shows the current defaults. If a point number is occupied, the program offers **O** to overwrite or **S** to search from a point number. Use a backup and pick an ID greater than the highest existing point when keeping the original controls matters. Selecting **S** after a collision at 2 offered 3 as the default and reused occupied point 3 when that default was accepted. The menu warning is therefore insufficient to guarantee that a starting number entered in the search is free.

### Offset expressions

For the horizontal distance, use a minus sign for left and a positive number for right. For example, `8+4/2` gives ten units right. Use the four operators `+`, `-`, `*` and `/`. Multiplication and division take precedence over addition and subtraction. Horizontal expressions accept no parentheses, variables, exponents, trigonometry or feet-and-inches notation.

The vertical prompt accepts three styles.

| Expression | Result |
| --- | --- |
| `-2.5-3/12` | Subtract 2.75 units from the centreline profile. |
| `-2%` | Apply a fixed two-percent fall, using the magnitude of the horizontal offset. |
| `6%-2` | Apply a six-percent rise at the horizontal offset and then subtract two units. |
| `S` | Use the interpolated slope for the side picked by the horizontal offset. |
| `S-8/12` | Use the interpolated slope and subtract eight twelfths of a unit. |

Place `S` or the percentage term first and use only one slope in the expression. You can pick a different offset for grading by putting that signed distance in parentheses immediately after the slope. The horizontal coordinates still use **H**. Use `S(-15)+.5` to grade at 15 units left plus 0.5. Use `S(10)+.5` to grade at ten units right plus 0.5 even when the point itself is left. A fixed slope can use the same syntax, for example `-2%(20)+1`. Write simple arithmetic inside the one pair of parentheses if needed. The sign inside the parentheses matters for choosing the variable slope’s side. When using a fixed negative percentage, both sides slope down as the distance from the centreline grows.

## Export

### TDS point list, main **T**, then **P**

Type a name without an extension. Dizzy adds `.PL5` and, in the PC version, asks if the file will be sent using TDS File Transfer.

- Choose **Y** for the original TDS transfer screen, including the HP-48 workflow described by Kunkel. The archive reference specifies Kermit on the PC for this point-list workflow.
- Choose **N** if you copy the file straight to a compatible DOS field computer. The two answers write different text syntax. Match the syntax to the transfer method. The HP-95 version writes the direct form without asking.

Dizzy generates coordinates labelled `Baseline Point` for the list. Save and transfer the **coordinate file containing those IDs** as well as the point list. The list describes the order, connections, curves and, when available, the profile. It identifies points by number. Its coordinates come from the companion file. The generated point IDs may include extra stations where vertical and horizontal elements need to be combined. It can carry a profile with a vertical step. It does not generate spiral curves.

In the PC build, the generated point list used centreline plan coordinates. A nonzero vertical offset at the time of export could change their grades and elevations. Reset **H** and **V** to zero before exporting a centreline unless you deliberately want offset-derived elevations. A successful write takes you back to the main menu. Press main **E** afterwards to retain the new point IDs. The TDS submenu **E** returns without exporting.

### TDS road file, main **T**, then **R**

Type a name without `.RD5`. Dizzy writes horizontal segments, optional vertical grades and curves, and the cross-slope transitions when loaded. It also creates a point for the road’s start in the coordinate file. Record its number and save it with main **E**. TDS needs that starting coordinate and elevation when solving the alignment. Entering the same name as the point list is fine because the extensions differ.

The road file starts with template references named `TDS_LT` and `TDS_RT`. Set up the real templates in TDS, adjust their initial cross slopes and add widenings if needed. Dizzy supplies no template cross sections or widening records. For a profile, make its first station no later than the horizontal start and cover the horizontal end. A vertical step is incompatible with this export. The program can warn and write a horizontal-only road instead. Always inspect **VR** in a text editor or check the solved profile in TDS. In testing, **VR** always left out the straight grade after the last vertical curve or grade break. A profile with one break or one curve got the records up to there and nothing beyond, and a profile of just two PVI entries got an empty **VR** section, although the computed point elevations were right. Add the last grade in TDS, and keep the original PVI file.

### Geodimeter roadline, main **G**

Type a DOS filename, including any extension you want. `BEND.RL` is an example. The export uses the selected horizontal baseline and starting station. It has its own northings and eastings and creates no coordinate IDs. It carries a radius on curved elements and no vertical profile. The tested program split a 270° arc into two pieces for this format, and wrote the last vertex twice when the alignment ended on an arc. **Do not use a roadline for a full circle.** The file for a 100-radius circle put its halfway vertex, labelled station 314.159, a quarter of the way round instead of opposite the start. A TDS point list of a full circle is also incomplete, because it gives the radius and two identical end points and nothing that places the centre. Repeated stations, curves, direction and dimensions can be checked by reading the resulting text.

Kunkel describes this as the instrument’s native roadline layout. The contemporaneous GSP program could not upload it as-is. Use the bundled serial utility appropriate to your computer. The two serial utilities can identify a local file and prompt for its instrument destination. An instrument is needed to test the actual transfer.

## HP-95 and transfer utilities

### Run TDIZZY on an HP-95

The tutorial puts `TDIZZY.EXE` and the job files in `C:\TDS_DAT`. Copy the files there or change to that directory first, then type `TDIZZY`. Enter the stem of an existing TDS coordinate file, such as `GAP` for `GAP.CR5`. TDIZZY leaves the coordinates in that binary file and uses the same `.SEQ`, `.PVI` and `.SUP` syntax. It can open and update sequential and non-sequential CR5 files of the 1994 record layout in DOSBox-X. Large non-sequential files can be slow according to the tutorial. Use the built-in MEMO editor for short input lines on the HP-95 or transfer them from a PC. The tutorial names ZIP and Kermit for that job.

The menus and offsets work as on the PC. The HP-95 point list workflow skips the question about TDS File Transfer. The PC program’s `DIZZY.MT` is an internal ASCII scratch file. Renaming it to `.CR5` does not provide the binary input that TDIZZY expects.

### ROADOUT on a PC

The manual calls for the Geodimeter port setting `COM=1.8.0.9600` and `END=4` under F79. Use the cable for the Geodimeter PC transfer utilities. Launch `ROADOUT`, enter the roadline filename you wrote with **G**, then enter the instrument’s destination name. The manual gives a maximum of 15 characters for that instrument name. The utility ends after transfer. With a DOSBox-X dummy COM port, the local roadline passed the file check and the program asked for the destination. Transfer to an instrument was not tested.

### GEO on a DOS field computer

Kunkel’s manual calls for `COM=1.7.2.1200` and `END=4` on the instrument. Start `GEO` and choose a menu key. In DOSBox-X, run `LOADFIX -64 GEO` if launching it directly hangs. That command worked with the bundled executable.

| Key | Command |
| --- | --- |
| **1** | Transfer coordinates from a TDS `.CR5` file. |
| **2** | Transfer a roadline produced with **G**. |
| **3** | Transfer an existing job file. |
| **Esc** | Exit. |

Enter the local file followed by the Geodimeter destination. The manual describes the rest of the coordinate transfer prompts. Choose whether to create a new destination or add to an existing file, whether to send descriptions, and the range of coordinate point numbers. When appending, use IDs that are absent from the destination file. According to the manual, individual existing points cannot be overwritten separately. A point with elevation at or below zero is sent without elevation. The stated speed is about 120 points per minute. In DOSBox-X, options 1 and 2 found our local files and reached the destination prompt. The instrument responses and serial transfer were documented in the archive and were not tested with hardware.

## A small job you can type

1. Create `BEND.ASC` with these five coordinates. The road heads east, turns left at radius 40 and continues north.

   ```text
   1,2000,1000,95,START
   2,2000,1100,96,PC
   3,2040,1100,-9999,CENTER
   4,2040,1140,97,PT
   5,2140,1140,98,END
   ```

2. Make `BEND.SEQ` with the single line `.1 2 -3 4 5`. Save the three-row PVI example above as `BEND.PVI` and add `400,119,0` at the end.
3. Run `DIZZY`. Give `BEND.ASC`, first line `1`, Enter for the last line, and `BEND` for the PVI stem. Take the remaining defaults.
4. Choose **O**, give `100` and `130`, then press Enter. To check positions on the plan without grading them, run the job again later with the PVI prompt blank. To calculate a ten-unit right offset, choose **C**, **H**, `10`, **E**, then **O** and `130` again.
5. Leave **O** with Enter. Choose **E** to finish, then inspect `BEND.ASC`. The centreline points are approximately `N2000,E1100,Z109.5` and `N2010.73244525,E1127.2655504,Z110`. The right-offset point is about `N2003.41555656,E1134.081938,Z110` with a zero vertical offset.
6. Start Dizzy again with the same inputs to reuse the alignment. The default next point number should now follow your saved points. Reuse the original SEQ point numbers to keep the alignment unchanged.
