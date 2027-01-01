# Using Stratos PipeCAD 3.7.0.144 (Windows, 2026)

AirSense Technology originally made PipeCAD to lay out sampling pipes for its Stratos aspirating smoke detectors. The executable for this AirSense edition credits KGS. A project contains detectors, their pipe runs, and optional floor plans. You can draw the same model in plan, elevation or isometric view, calculate the air flow through its sampling points, and produce a drawing, schedules and a parts list. The project file ends in `.pl`.

## Getting started

Extract the English installer from `PipeCAD_3.7.0.144_AirSense_EN.zip`, run it, then start PipeCAD. It needs Windows 10 or later, .NET Framework 4.0 or later, a web browser, at least 1 GB of RAM and 100 MB of disk space.

It also runs in Wine set to Windows 10, with Microsoft's .NET Framework 4.0 installed.

Use **File > New** for a blank project. File is the blue application button at the upper left. The main drawing area has a grid and the pane at the left lists floors, detectors and pipes. Drag the divider to widen the tree if names are clipped. The bar at the bottom shows the cursor position and gives information about the current tool or the object under the pointer. Select a floor to work on room geometry. Select an individual pipe run to work on its sampling network. **All Pipes** is an overview and disables placing objects. Right-click the tree for operations on the selected floor or item.

Choose **Options > Snap Grid** before laying out the network. The grid interval controls where a click lands. The grid area sets the horizontal and vertical working extents and the display checkbox controls visibility. Changing the interval after objects have been placed can make some objects difficult to pick. Choose English for metric units or English (US) for imperial units under **Options > Language**. Other supplied languages use metric.

### A first drawing

1. Start a new project and choose **Plan view**. Use **Draw > Outline** to draw the walls you need as a reference. You can leave out the room in a small practice drawing.
2. Choose **Detector** and place it on the grid. Use its properties to choose a detector type. The type determines which pipe runs are offered.
3. Select **Pipe 1** in the tree and choose **Pipe**. Press the left mouse button at the centre of the detector, drag to the end of the segment and release. Repeat from the previous endpoint to extend the run. To add a tee, begin another segment directly on the existing pipe. The bottom bar shows the length as you drag.
4. Use **Hole** to place one sampling point on the pipe. Use **Endcap** at the open end. An endcap hole size of zero represents a closed cap. Use **Select** and open the properties of a hole to set its size explicitly.
5. Switch to **Front view** or **Side view** to inspect heights. Use **Perspective** to check how the run looks in space.
6. Save with **File > Save As**, then use **File > Open** to check the saved layout. If a reopened drawing seems empty or clipped, choose **Draw > Go to centre**. The reopened drawing can have a different scroll position.

Pipes must form a connected run from the detector. Holes and capillaries belong on the run and endcaps belong at endpoints. Deleting or moving a pipe also deletes or moves holes attached to it. Plan shows X and Z. Y is height. Plan placement uses the current height, initially zero. For a rise or drop, switch to an elevation where the attachment point is visible, drag from the endpoint and check the result in Isometric. If an endcap attaches to the wrong endpoint in an elevation, place it in Isometric so the projected ends are separate. The properties dialogs show the exact XYZ values. With Perspective open, Shift and the cursor keys move objects in space. Isometric placement infers depth from nearby existing objects. Begin a new isometric pipe at the detector or the end of an existing pipe to give it a reference.

### Fast Setup

**File > Fast Setup** opens a wizard. Enter the project details, room length, width and height, then the height of the detector. **Set Detector** sends you into the drawing to click its location. Open **Fast Setup** again to continue to the pipe, hole and endcap steps. The wizard finishes at calculation. Use **New** when you want to set up the tree and draw everything yourself. Opening a new layout or starting the wizard can prompt you to save the current project.

## Drawing and editing

Use **Select** to return to editing mode. Double-click or right-click an object to open its properties. Right-click is also available while another drawing tool is selected. Watch the cursor position and pipe length in the status bar, especially if you have zoomed in. In the tree a label attached to a floor, detector or object is displayed in the context it belongs to.

| Tool | Use |
|---|---|
| New, Select | Start a layout or return to editing mode. |
| Detector, Display, Virtual Detector | Place detector and display objects. Pipe runs start at the middle of the detector. Detector properties include type, address, XYZ and an oblique symbol option. The Devices list also has expansion and relay-card entries for the layouts that use them. Display types include minimum, standard and command module where available. |
| Pipe | Draw a route in straight segments. Properties give its length, end coordinates and pipe type. A junction or bend is part of the pipe network. |
| Hole | Place a sampling hole on a pipe using the current default diameter. Its properties expose diameter and position. |
| Capillary | Place a capillary connection on a pipe. Properties give its length, bore, sampling-hole size, capillary type, location and test-point flag. |
| Endcap | Terminate a pipe. Properties include the hole diameter and position. Zero represents a cap with no hole. |
| Outline | Drag from one end to the other. Draw several outlines for a room. The properties include length and XYZ coordinates. |
| Curve | Drag from start to end. Open Curved Outline Properties to set the XYZ of the intermediate control point. |
| Label | Drag a rectangle for the note. Type the text in Label Properties, then set border, alignment, size, colour, bold, italic and underline. |
| Ancillaries | Place an item such as a heater box, condensate trap, external filter, power supply, batteries or valve. Applicable components affect the bill of materials or flow calculations. |
| Burner | Place a simulation object for Fire Dynamics Simulator export. |
| Go to centre | Centre the view on the selected detector, or the first detector when there is no selection. |
| Auto Hole Add | Set distance to the first point, spacing thereafter and the hole or capillary type. PipeCAD places points along the run. |
| Cut, Copy, Paste | Move or duplicate a selection using the clipboard. |
| Flip X, Flip Y, Flip Z | Mirror the selection on the respective axis. |
| Undo, Redo | Step back or forward through editing operations. |
| Select All, Delete | Select all objects in the current layout, or remove selected objects. |
| Plan view, Front view, Side view | Work in one of the three orthogonal projections. Plan shows X/Z, Front shows X/Y and Side shows Z/Y. |
| Isometric, Perspective | Edit with an inferred depth reference in Isometric. Use Perspective to inspect the spatial model. |

For numeric fields, replace the old number explicitly. Ctrl+A can select the whole drawing even while you're typing in a field. Use End and Backspace to clear the old value.

Use the mouse wheel to scroll and **Ctrl+wheel** to zoom. The controls along the bottom of the layout also zoom in or out and show the current zoom. The tree menu can rename, copy, paste, delete or flip an item where offered. Use **New Floor** to add a floor. Select the copied item's intended parent before pasting in the tree. The keys are **Ctrl+A** for Select All, **Ctrl+X/C/V** for the clipboard, **Ctrl+Z/Y** for Undo/Redo, the arrow keys to move a selection, **Delete** to remove it and **F1** for help.

## Options and calculations

Options apply to different scopes. Select the intended detector or pipe before changing its settings. A project holds up to 24 detectors by default. The number of pipes per detector depends on the detector model.

| Command | What it sets or shows |
|---|---|
| Calculate | Choose a calculation mode, set options and start the calculation. **Calculate all detectors** runs it for the entire project. Clearing it calculates the active detector. |
| Calculation Options | Minimum flow balance, permitted hole sizes and adjustment increment, maximum transit time, detector sensitivity, ambient temperature and pressure. **Default** restores the supplied settings. |
| Fan Speed | Select one of the speeds offered for this detector model. |
| Pipe Type | Choose, add, edit or remove stock types. A type has a name, material, inside and outside diameters, standard stock length and part number. The dialog also sets clip type and spacing for the parts list. Keep at least one stock type defined. |
| Hole Sizes | Set defaults for newly drawn holes, endcaps and capillaries. This includes capillary length and bore, bend radius and point sample radius. |
| Point Sample Radius | Show or hide the coverage circles for sampling points. |
| References | Show or hide identifying marks for components. |
| Snap Grid | Set grid interval, area and visibility. |
| Colour Picker | Adjust colours, stroke weight and widths. **Factory** restores the supplied palette. |
| Language | Change language and measurement units. English (US) uses inches and feet. |
| Pipe Schedule | List pipe lengths and their locations along the run. Generate results first. |
| Drill Schedule | List drilling positions and sizes. Double-click a hole or endcap row to change its properties. Generate results first. |
| Results | Show the calculation output and any warnings for the selected detector. |
| Bill of Materials | List part numbers and quantities for the project. The output has an **Export to CSV** action. |

**Use set hole sizes** evaluates the sizes in the drawing. **Best flow balance** can change sizes within the calculation bounds. **Max. allowed transit time** adds a transit-time constraint. The EN 54-20 and UL/ULC/FM modes expose options appropriate to those modes and the chosen detector. These names are software controls for recording and reproducing a run.

Results, Pipe Schedule, Drill Schedule and Bill of Materials open separate windows. Close the window to return to the drawing. Pipe Schedule also shows the numbered sections and stock length, socket and clip counts. Drill Schedule gives the section and position of each hole and the cumulative length from the detector. The results grid shows a row for each sampling point and the summary below includes flow, balance, transit time and warnings.

The program checks the connectivity of a run before calculating. If it reports a broken run, look in each elevation for a gap and check the detector and endcap connections. After it has found a valid route, the calculator divides the run at its sampling points and computes flow and transit values along it. Automatic modes can run repeated passes to adjust the holes. Use the status bar to follow progress. You can open an object from a result or drill-schedule row, edit it and calculate again. Save a separate copy before testing an automatic sizing mode if you need the hand-entered sizes for comparison.

## Files, printing and exchange

| File command | Behaviour |
|---|---|
| Fast Setup, New | Start a project with the wizard or with a blank layout. |
| Open | Open a `.pl` project. Version 3.7 reads its XML layout and has an importer for older text layouts marked `PipeCAD2`. Recent layouts are listed under File. The Open dialog lists a DXF filter. Opening a DXF that way gives an internal error. Use **Import image / DXF** for backgrounds. |
| Save, Save As | Write the project, or save it under another name. Use the native format for editable sampling points, detector properties and settings. |
| Close Project | Close the layout and keep PipeCAD running. |
| Properties | Set location, designer, installer, company details, project name, number, account and description. These can appear in the generated report. |
| Print Page | Print the currently displayed view. Install a printer in Windows before using page setup or Print. You can set the page range, orientation and scale. |
| Generate Report | Save an HTML report. It can include plan images as accompanying PNG files. Keep the images and report together when moving the report. |
| Import image / DXF | Start or open a project and select a floor. Choose a BMP, JPG or AutoCAD 2000-or-newer DXF. DXF Import offers scale, opacity and XYZ offset. Double-click the background to revise them. R12 files are refused. In Wine, importing a BMP shows an error after placing the image, but the picture stays and is saved with the project. |
| Export to DXF | Write a CAD drawing of the layout, including piping and outlines. |
| Save Fire Dynamics Simulator File | Save the layout for Fire Dynamics Simulator. Place a Burner on a floor with the scene and calculate results before exporting it. The command is greyed out until then. |
| Exit | Close PipeCAD. Save any work you need first. |

A project with several floors produces a numbered DXF per floor, starting at `000`. Save the native project before exporting. Be careful after exporting several floors: **Save** then writes the project over the last DXF, even though the window title still shows the original `.pl`. Reopen the original project, or use **Save As** with a `.pl` filename, before doing further native saves. If you only want to inspect an exported drawing, re-open the original `.pl` after export.

**Help > Contents** opens the supplied help. **About** gives the product release number. The current English help files are available in the installer or in the installed `Help` directory as `PipeCAD_help_en.chm` and `PipeCAD_CSH_help_en.chm`. Use the general help for drawing and reports, and the context help for individual dialog fields.

## More to read

- [SenseTek's Stratos downloads](https://www.sensetek.nl/stratos-aspiratiesystemen-documenten)
- [Stratos-HSSD technical manual](https://manualzz.com/doc/63400473/stratos-hssd-technical-manual), for the first generation
- [PipeCAD System User Guide](https://manualzz.com/doc/4204517/kidde-pipecad-system-user-guide), for an earlier version with other menu names
