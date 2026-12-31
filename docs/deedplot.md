# Using DeedPlot 0.53 (DOS, 1995)

[![The fence of a mill yard](pictures/deedplot.png)](https://youtu.be/_H-oe-j_E8Q)

DeedPlot, by David Perry Beiter (Dave Byter, CAVE Inc.), plots land descriptions from a list of directions and distances. Give it the calls in the order you would walk them. It draws the boundary, lists the station coordinates, measures how far the last station is from the start, and can estimate area after closing the traverse. It can also record a branch from a previously named station, such as a tie to another corner.

This guide uses the 4 April 1995 build of `DEEDPLT0.EXE`, whose startup screen says `DPN021+0`. It runs in DOSBox-X with VGA. The February 1995 version notice calls it 0.53.

There's a [film of drawing the fence of a mill yard](https://youtu.be/_H-oe-j_E8Q) in it.

## Start the program

1. Extract `DDPLT053.ZIP` to a writable DOS directory. Keep the executable, help files, and drawings together. Mount this directory as a drive if using a DOS emulator and change to that drive.
2. Run `HR` first if you want on-screen help. Then run `DEEDPLT0` (the last character is zero). The archive's `CAVE.BAT` and `GO.BAT` are optional tours. The supplied hardware notes say to load `MSHERC.COM` first on a Hercules graphics adapter.
3. At **Stroke my key**, press a key. At each name prompt, press Enter to use the supplied default. Acknowledge the unregistered notice with another key.
4. The input/output parameter summary follows. Enter accepts **Do you like it? Y** and the default **N** for saving it back to disk. Press a key at the next **Stroke my key** prompt for the main menu.

Pick menu commands with a single key. Yes/no questions usually also take a single key, and Enter accepts the displayed default. For fields such as a station, number, file name, or remark, type the text and press Enter. The program creates `PARAMTRS.PLT` in its working directory if it needs defaults.

A registration message and an animated worm can be drawn over the map. The outline is already on the screen underneath. Give the notice time to run and press a key when **Stroke my key** appears. The printed bitmap can include the notice too. Save edits before plotting or quitting.

## Make a first plot

A **station** is a named point. A **call** joins a source station (**FROM**) to a new station (**TO**) with a direction and distance. The starting station supplies the local origin. Follow the same direction around the parcel all the way through, either clockwise or counterclockwise.

The defaults are clockwise azimuth from north and feet. To make a 120 by 80 foot example:

1. Choose **S**. Keep the empty prefix, enable automatic numbering with **Y**, and keep the starting number **00**. Give the description a short title. Type an optional remark for the beginning corner and answer **N** to the instant map.
2. At each **TO** and **FROM** below, press Enter to accept the number in parentheses. Enter the direction, then the distance, then a remark or an empty line.

   | TO | FROM | Direction | Distance in feet |
   | --- | --- | --- | ---: |
   | 01 | 00 | 90 (east) | 120 |
   | 02 | 01 | 0 (north) | 80 |
   | 03 | 02 | 270 (west) | 120 |
   | 04 | 03 | 180 (south) | 80 |

3. At **TO**, type `q` and press Enter to finish entering calls. Choose **W** and give a base name such as `RECT`. The program writes `RECT.PLT`.
4. Choose **M**, then **N** for screen. To inspect the written coordinates, use **L**. The listed order is north, east. Station 02 should be at about 80 north, 120 east. Values near zero, such as `1.46E-06`, are rounding from the program's trigonometry.
5. Choose **C** to check the return to the start. Accept the first and last stations and say all stations belong to the loop. Answer **Y** to the adjustment and area questions, including the final confirmation that the stations form a complete chain. The example reports a 400-foot run with 0.0% misclosure and 0.22 acres. The exact rectangle area is 9,600 square feet.

Stations 00 and 04 are distinct records even when they represent the same corner. Keep a new station name for the return call so the coordinates of the first and last records can be compared.

## Menu reference

| Key | Menu item | What it does |
| --- | --- | --- |
| H | Help! | Shows how to invoke the HyperRez help and where the supplied registration form is. Press a key to return. |
| Q | Quit | Returns to DOS. Write the data first. It shows an exit notice. |
| S | Shoot | Enters stations, directions, distances, and remarks. |
| D | Display duh data | Displays original or converted calls and can recalculate positions. Offers text printing. |
| L | List the coordinates | Lists station names, northings, and eastings in the chosen output unit. There are options to suppress remarks and print. |
| R | Read file from disk | Loads records from a disk file. Use a fresh session or clear the current records if replacing the plot. |
| W | Write file to disk | Writes the data in memory to a text drawing. Type its DOS base name. |
| T | Throw out the data | Discards entries in memory after confirmation. Existing disk files remain. |
| M | Map | Plots on screen or to the configured printer. |
| C | Close this loop | Finds the discrepancy between two stations, offers a closure adjustment, and estimates area. |
| K | Kalibrate the graphics | Measures and corrects the monitor's horizontal-to-vertical drawing aspect. Requires an empty drawing in memory. |
| I | Input parameters | Reads or changes the input, output, display, and printer settings. |
| U | Unstash a file | In this distribution it printed the current directory, followed by **File not found**, and returned to DOS after a key. The supplied DeedPlot help has no operating procedure for this command. |
| Ctrl+V | Virtually Virtual Virtuosity | Opens the resident HyperRez reader while Num Lock is on. |

The menu also shows a question mark in its input legend after some actions. Use **H** for the program's help screen and the named HyperRez links for command help.

## Enter and inspect calls

### Stations, branches and remarks

**S** offers a prefix, automatic station numbering, and a number reset. A short prefix such as `B` gives `B00`, `B01` and so on. The supplied `SHOOT_EM` help gives a 99-station limit and asks for unique names. Count the starting corner in that limit: you can enter and save a hundredth station (`99`), but after reopening only `00` to `98` are shown and plotted. Do not put a double quote in a station name, because the saved file then ends the program with `Input past end of file` when you open it. Quotes in titles and remarks are safe. To branch from a previous station, type its full name at **FROM**, including its prefix. The next **TO** still has its own name. For example, `B00 → B01 → B02` and `B01 → B03` give two legs from `B01`.

The initial title and the initial corner's remark are separate fields. Later remarks can identify a monument, explain a call, or copy the wording used for that station. The map shows the strokes. **D** and **L** are where you read the remarks.

Enter a single `-` and press Enter to step back one field. For example, from the next **TO**, one step goes back to **Remark** and a second step goes back to **Distance**. After reopening a file, automatic numbering can start at 00 again. Reset the counter or use distinct names before adding stations. After calibration and clearing the drawing with **T**, later records can still contain fragments of older input. Quit and start a fresh run when transcribing an unrelated drawing from scratch.

The optional **instant map** draws while entering calls. The maker's help notes that the program loses the previous text screen when it returns from graphics. Finish with `q` at **TO** and use **D** to review the full list.

### Directions

Set the input and output direction conventions independently with **I**. Azimuth gives 0° or 360° north, 90° east, 180° south, and 270° west.

| Key | Meaning |
| --- | --- |
| A | Full circle azimuth in degrees. Also accepts a quadrant bearing starting with a compass letter. |
| Q | Quadrant bearings, for example `S 34 W`. The help also describes using the corner digit of the numeric keypad before the angle, such as `334` for `S 34 E`. |
| G | Gradians, 400 to a full circle. |
| M | Mils, 6,400 to a full circle. |
| R | Radians, 2π to a full circle. |
| S | Signed semicircle degrees, with west at −90°. |

**G, M and R do not convert.** In the 4 April 1995 build a number typed in gradians, mils or radians is stored and plotted as if it were degrees: `150` gradians plots at 150°, not 135°. Convert such directions to degrees yourself and enter them with **A**. Quadrant and semicircle input do convert.

Give degrees as a decimal or use slashes between degrees, minutes, and seconds. For example `N 30/15/30 E` means 30° 15′ 30″ east of north, and `12/34.5` means 12° and 34.5 minutes. Spaces and letter case are ignored in quadrant input. Use azimuth input for a list that mixes quadrant and azimuth calls. In the output format prompt, `.` selects decimal output. The other choice displays degrees, minutes, and seconds.

**Declination** is a separate angle used to rotate the compass directions into the intended north reference. To change it, answer **N** at the declination confirmation in **I** and type an angle with its direction, such as `10E` for ten degrees east. Keep it at 0 when the given directions already use the intended north, or when recording them relative to their original reference. **D** can show the directions corrected for declination. The supplied `DECLINAT` file explains the convention and notes that declination varies with location and date.

### Distances

| Key | Unit | Scale |
| --- | --- | --- |
| F | US survey feet | 1 ft = 1200/3937 m |
| M | Metres | About 3.28083 ft per metre |
| P | Poles, perches, or rods | 16.5 ft |
| R | Ropes | 20 ft |
| G | Gunter's chains | 66 ft, with 100 links of 0.66 ft |
| N | New Mexico vara | About 2.742 ft |
| T | Texas vara | About 2.78 ft |
| Y | Yards | 3 ft |
| U | User defined | Supply the number of feet per unit |

The **I** and **S** menus use the letters shown here. Switch input units while shooting by typing the unit letter at the distance prompt, pressing Enter, and entering the number at the repeated prompt. That unit stays in use for subsequent distances until changed. For example `g`, then `1/25`, records one chain and 25 links, or 82.5 ft. In feet mode, `100/6` records 100 ft 6 in, or 100.5 ft. The help also documents yards/inches and poles/links. Use a decimal for ordinary fractions. The slash introduces inches or links. Output can be decimal or, for supported units, expressed in inches or links.

### The display and coordinate lists

- **D** offers to show original data, directions corrected for declination, remarks, and printer output. Use converted display to review the calls in the output units selected with **I**. In the screen listing, step through the rows, then press Enter at **Enter to continue**. Answer **Y** at **Recalculate?** to rebuild the positions from the numeric calls. Reopen a file after editing it on disk. Answer **N** to keep an existing closure adjustment. Recalculating an adjusted traverse brings its original gap back.
- **L** shows the station name and the cumulative northing and easting. Use Enter or another key as each line pauses on the screen. When sending the list to a printer, the program can print all the rows while leaving the screen at **All done, enter to exit**.

## Check closure and area

1. Choose **C**. Tell the program whether the first and last stations are meant to be the same physical location. Accept the proposed endpoints or supply the exact names, including prefixes.
2. Read the error distance and its direction **from the first station to the last**. With all stations on the loop, the program also expresses the error as a percentage of the run length. If you're diagnosing the deed, save the unadjusted data and decline the adjustment. A final call that is 10 ft short on the example rectangle gives 10 ft north misclosure and 2.6% over 390 ft.
3. To see an adjusted plot, tell the program to close it assuming the error is in the directions. Save under a second name if you want both versions. The 10-foot example saved different station positions while keeping the original directions, distances, and increments. The correction brings the last point to the first. A large discrepancy or an omitted call can overwhelm the result because all prior errors contribute.
4. When asked, say whether to calculate the area. Confirm only if each call follows the previous one and all the stations lie on one complete boundary. Branches and disconnected tracts should be checked separately. The help says area units depend on the distance output unit. The default feet settings report acres.

The program plots straight calls. The help on `CURVES` says this version has no curved boundary calls. Deeds giving only a landmark or a creek to follow need measured calls before those sections can be plotted.

## Open, combine, save and edit files

Use **R** and a name such as `EXAMPLE1` or `RECT.PLT`. Enter with an empty filename opens the directory selector. Move with the arrow keys and choose with Enter. Esc returns to the main menu and can show **Error 64 committed** on the way. The data live in the current DOS directory. **R** appends to the data already in memory. Clear the drawing or restart before opening a file by itself. After loading two plots, **W** can write both sets of records into one file. **M** then stops at the second header with a missing-station message. Keep separate PLTs if you want to plot each one in DeedPlot. The supplied 1993 examples and newly written 0.53 files use the same four-line record layout. The `READ_EM` help also claims compatibility with the companion **CAVEMAP1** format. A separate CAVEMAP1-produced file was unavailable for verification.

Use **W** to save. The default extension is `.PLT` and the drawing is editable DOS text. The help lists the extension as a parameter and places it on line 4 of `PARAMTRS.PLT`. **I** shows it but doesn't ask to change it. Use an 8.3-compatible name and keep a separate copy before overwriting. No second CAD drawing export was found in the menu.

You can view a PLT with DOS `TYPE` or a plain-text editor. DeedPlot writes four header lines and then four lines per station. Those lines contain the station names with direction and distance, the original entry, the north/east increments and totals, and a remark. Retain empty remark lines and use a DOS text encoding such as CP437. If you edit the numeric calls, use **R** and **D** to recalculate before relying on the map or saving an updated copy. A closure-adjusted file also contains the adjusted totals, so preserve a copy before recalculating it.

## Screen calibration and scaled printing

### Calibrate the screen

Save your data, clear the current drawing or restart, then choose **K**. It reads the supplied `1SQUARE.PLT` from the current directory. Choose screen output. Measure the outside square horizontally and vertically in the same units and enter those measurements as decimals. The program suggests an aspect correction. Accept it and run **I** to save the current settings as the defaults. Reopen your drawing before continuing. Check the aspect again if the display scaling or graphics adapter changes. The one-acre calibration drawing has internal lines as well as a square.

### Print a plot or report

In **I**, select the printer and port. The driver choices in this build are:

| Key | Driver |
| --- | --- |
| S | Seikosha SP-1000A |
| 9 | Generic 9-pin, the default |
| E | Epson emulation on Panasonic KX-P2124 |
| I | IBM emulation on Panasonic KX-P2124 |
| A | IBM emulation with Alternate Graphic Mode on Panasonic KX-P2124 |
| 2 | Generic 24-pin |
| N | None of these |

The ports are `LPT1:`, `LPT2:`, `COM1:`, and `COM2:`. The driver applies to graphics plots. **D** and **L** use text output to the same port.

In **M**, answer **Y** to sending the map to the printer. **Set Scale? N** uses the automatic scale. **Set Scale? Y** followed by **Topo Scale? Y** uses the built-in topographic setting. For a custom print scale, answer **N** to **Topo Scale?** and enter feet per inch, for example `30` for the rectangle. A scale that makes the drawing too large can exceed the printable area. The manual describes a printer-aspect correction from the selected driver and warns that the preview can look different from the paper plot. For station identifiers use the coordinate list. Add labels, a title, or a scale bar to the printout if required.

For a file instead of a physical printer in DOSBox-X, use this configuration with the generic 9-pin driver and `LPT1:`. Save or rename the output after each print job to keep it.

```ini
[parallel]
parallel1=file file:deed.prn timeout:1000
```

**D** and **L** give plain text. **M** gives printer-specific bit-image commands. These are printer jobs and are separate from the editable PLT drawing.

## Settings and help files

**I** shows the current settings. Answer **N** to **Do you like it?** to step through direction input/output, declination, distance input/output, graphics colour, printer, and port. The defaults are azimuth in and out, feet in and out, zero declination, colour attribute 63, `.PLT`, and generic 9-pin on `LPT1:`. Choose **Y** at the save prompt to use your settings next time. Back up `PARAMTRS.PLT` first if you want to preserve an existing configuration.

The colour option is for EGA/VGA graphics. The supplied `COLOR` note describes an EGA palette index from 0 to 63. With VGA the dialog asks separately for blue, green, and red intensities from 0 to 63. The maker's notes describe text-only through VGA drawing modes, including Hercules with its driver.

HyperRez needs to be loaded before DeedPlot. With Num Lock on, **Ctrl+V** captures the current text screen. **Up/Down** selects a link in angle brackets, **Right** follows it, and **Left** goes back. **Page Up/Down** changes pages, **Home/End** jumps to the first or last page, **+/−** scrolls, and **Ctrl+Left/Right** moves sideways. **F1** opens the HyperRez key summary, **Ctrl+Home** opens its start page, and **Esc** returns to DeedPlot. The reader's own help also lists **Alt+S** to deactivate it and **Alt+T** to remove it from memory.

The documentation is readable without the resident reader. Start at `CONTENTS` and `DDPLT053.DOX` for the file index. `SHOOT_EM`, `DIRECTN`, `DISTANCE`, `MAP_EM`, `PRINTER`, `CLOSE_EM`, `PARAMTRS`, `READ_EM`, and `WRITE_EM` are individual help topics. `EXAMPLE0.PLT` through `EXAMPLE6.PLT` have matching `.TXT` commentaries. Several of the supplied plots deliberately illustrate a deed that fails to close.
