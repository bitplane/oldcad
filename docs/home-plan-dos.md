# Using Home Plan 3.1 (MS-DOS floor plan program, 1997)

[![The plan of a house on a river scow](pictures/home-plan-dos.png)](https://youtu.be/tZpPrT0dkaE)

Home Plan is a small floor-plan drawing program for MS-DOS by Chuck Herndon (Home Plan Software, Mountain Ranch, California), written in Borland Pascal and sold as shareware. It draws lines, walls, rectangles with studs or joists, circles, arcs, doors, dimensions, text and ready-made furniture, and prints on dot-matrix and HP LaserJet / DeskJet printers. Its Windows successor is Home Plan Pro.

There's a [film of drawing a new house for an old river scow](https://youtu.be/tZpPrT0dkaE) in it.

## Starting it

The download is `HOME31.EXE`, a self-extracting archive. Put it in an empty directory, run `HOME31`, answer `y` to `Continue? [Y/N]`, then start the program with:

    HOMEPLN

It needs VGA. A mouse is optional. In DOSBox-X: mount a folder as C:, copy `HOME31.EXE` there, and run the two commands above (`machine=svga_s3` works). Note that DOSBox-X uses some Ctrl+function keys itself, so Ctrl+F1 to Ctrl+F10 may not reach the program: use the on-screen Alter Plan Menu instead.

Press Esc at the title screen to reach the main menu:

1. **Start a NEW Plan**
2. **Load a Plan from DISK**
3. **Home Plan Tutorial** – PgDn and PgUp move between screens, Home restarts, End returns to the main menu.
4. **OPTION Menu**
5. **How to Register** – `Print Registration Information` or `View information on HOME PLAN PRO`.

Pick with the arrow keys and Enter, or press the number. F1 is help.

### Option menu

1. Save Option Settings and Exit (settings are kept in `HOME30.CFG`)
2. Toggle between Modes: **USA** (feet and inches) or **Metric** (millimetres)
3. Change Color Options: Save Changes & exit, Drawing colors, Menu colors, Help Screen colors, Reset to Factory Settings
4. Set Printer Options (see Printing)

## A first plan

This draws an 8 ft by 4 ft room with a 3 ft door, a sofa, a label and a dimension.

1. Run `HOMEPLN`, press Esc at the title screen, choose **1: Start a NEW Plan**, and press Enter to accept the default size, 53 ft × 39 ft.
2. If a mouse tool bar is showing, press Alt+H to hide it. Press `*` on the number pad to centre the cursor. The bottom line shows `Speed 1.0 ft`: each press of a number-pad arrow now moves the cursor one foot.
3. **Room.** Press Alt+R, then Enter (first corner). Press number-pad 6 sixteen times and number-pad 2 twelve times. Press `=` for a double wall; a small box asks for the thickness (4 to begin with, `+` and `-` change it; use the main keyboard's, the number pad's did nothing in the box in our run). Press Enter.
4. **Door.** The cursor is at the bottom right corner. Press number-pad 4 eight times. Press `\`, then Enter (hinge). Press number-pad 4 three times, Enter (other side of the doorway), then the Up arrow (the way the door opens).
5. **Sofa.** Press `*`, then number-pad 6 eight times and number-pad 2 three times. Press Alt+F, click **sofa** in the table of figures (or move the cursor onto it and press Enter). Press Enter again to set it down.
6. **Label.** Press number-pad 2 four times. Press Ins, then Enter for the starting place, type `LIVING ROOM` and press Enter.
7. **Dimension.** Press `*`, then number-pad 8 twice. Press Alt+D, Enter, press number-pad 6 sixteen times, Enter. The figure `16'` appears.
8. **Save.** Press Alt+S, type `ROOM` and press Enter.
9. Press Ctrl+Home, then `A`, to go back to the main menu. To see the plan again, now or after restarting, choose **2: Load a Plan from DISK**, type `ROOM` and press Enter.

## The drawing screen

The bottom line shows, from left to right: the `Horiz` and `Vert` distances since the start of the current operation (with length and angle while drawing a line), the mode and plan size (`USA 53' x 39'` or `Metric 16 m x 12 m`), a sample of the current line type, `F1 = HELP`, and the cursor `Speed`.

| Key | Action |
|---|---|
| Number-pad arrows and diagonals | Move the cursor by the current speed |
| Shift with the number pad; the separate arrow keys | Move at the smallest step, 1 inch at the default size |
| `*` (number pad) | Centre the cursor |
| `+` / `-` | Faster / slower. The steps go 1 in, 6 in, 1 ft, 1.5 ft and so on; in Metric mode in multiples of 25 mm |
| Enter / Esc | Also the left / right mouse button |
| F1 | List of commands |
| F5 | Cross hairs on and off |
| F9 | Show dimensions in feet or millimetres; press again to change back |
| Ctrl+BackSpace | Hide or show the on-screen instructions |
| Ctrl+Home | Leave the plan for the main menu (asks to abandon or save) |
| Alt+X, or Esc when no command is running | Quit the program: `DO YOU REALLY HAVE TO GO?` (the help calls Alt+X *Exit Drawing Screen*) |

**Trap:** one Esc too many brings up the quit question, and `A` at the `DO YOU REALLY HAVE TO GO?` screen leaves the program without saving. `S` saves first and Esc returns to the plan.

## Drawing

Every command shows instructions at the top of the screen. Esc cancels; Alt+U takes back the last thing drawn and Shift+Alt+U brings it back (one step only).

| Command | Keys | How |
|---|---|---|
| Line | `L` or Enter | Press it, move, press it again. Holding the left mouse button drags a level or upright line, the right button an angled one |
| Line type | Space | Cycles thin solid, thick solid, dotted |
| Erase line | `E` | As Line. The manual warns that such erasures may not print at high resolution; use Delete Area if so |
| Rectangle | Alt+R | Enter at one corner, move, then `R` or Enter |
| Double-wall rectangle | Alt+R … `=` | Set the thickness, Enter |
| Framed rectangle (studs, joists) | Alt+R … `F` | Members every 16 inches; Shift+`F` for 24 inches. A narrow rectangle shows studs end-on in a wall, a broad one joists or rafters across the short side |
| Circle or oval | Alt+C | Enter at the centre; move the rim (moving across and down sets the two radii, so keep them equal for a circle); Enter; move the whole circle if wanted; Enter |
| Double-wall circle | Alt+C … `=` | Press `=` at the last step, `Position the Circle`, not while dragging the rim |
| Arc | Alt+`)` or Alt+`(` | Enter at the first end, Enter at the second, move the rim, Enter |
| Walls | Alt+W | Set the thickness, Enter. Put the cursor at the start, Enter; move level or upright to the end, Enter; go on wall by wall (corners are joined). Esc ends |
| Door | `\` (also `/`) | Enter at the hinge, Enter at the other side of the doorway (left, right, above or below), then an arrow key for the way it opens. The door is drawn open with its swing and the doorway's width |
| Dimension | Alt+D | Enter at one end, move, Enter at the other. The line is level or upright, whichever the movement mostly was. There is no room for it under about 2 ft at the default size |
| Text | Ins | Enter at the starting place, type, Enter. Up to 70 characters (further typing is dropped); Enter with nothing typed still stores an empty text, which shows nothing; accented letters can't be typed; Left, Right, Insert, Delete, Ctrl+Left/Right, Ctrl+Home and Ctrl+End edit |
| Figure | Alt+F | Pick from the table and press Enter; move it with cursor keys or mouse; Tab or right button turns it a quarter turn; `+` and `-` size it; Enter sets it down |
| Move or copy a figure | Shift+Alt+F | Cursor near the figure's centre; then as above. Shift+Enter moves, Ctrl+Enter copies |
| Clone | `=` | Repeats the last element: move the cursor to the new place and press Enter |
| Square footage | `[` or `]` | Enter at one corner, move, Enter. The area is shaded and `Total calculated Sq Ft.` adds up until Esc. Nothing of it is saved in the plan |
| Delete area | Del | Press Del, Enter at one corner, stretch the dotted box, Enter |

The figures are: sofa, Love Seat, Dining set, Chair, Coffee table, TV, Wood Stove, Bath Tub, Shower, Commode, Bath Sink, Wash & Dry, Desk, Dresser, King Size, Queen Size, Full Size, Twin Size, Kit Sink, Cook Top, Refrigerator.

## Mouse menus

Alt+T shows the tool bar and Alt+H hides it. So does moving the pointer into the lower left corner. Drag it by **Drag**.

| Menu | Buttons |
|---|---|
| Drawing Menu | Rectangle, Ellipse, Figures, Arc, Text, Walls, Doors, Dimensions, Undo, Utility Menu, File Menu, Alter Plan Menu, Quit Program |
| Utility Menu | Undo, Clone, Delete Area, Calculate Area, Cross Hairs, Cursors, Main Menu, Drawing Menu, File Menu, Alter Plan Menu, Quit Program |
| File Menu | Load Plan, Save Plan, Print Plan, New Plan, Delete Plan, USA/Metric Mode, Metric/Usa Dim, Drawing Menu, Utility Menu, Alter Plan Menu, Quit Program |
| Alter Plan Menu | Reverse Horiz, Reverse Vertical, Move Plan, Select Group, Select Element, View / Purge, Drawing Menu, Utility Menu, File Menu, Quit Program |

## Changing a plan

The manual gives keys for these (Ctrl+F10 for the menu, Ctrl+F1 to Ctrl+F6 for the items); in DOSBox-X click the Alter Plan Menu. Save first: what is deleted here cannot be brought back.

- **Reverse Horiz / Reverse Vertical** mirrors the whole plan about the middle of the screen at once. Figures land in the mirrored place but, turn the wrong way: a chair facing as picked came out turned half way after Reverse Horiz, and a quarter-turned one kept its back on the same side; Reverse Vertical did the opposite (kept the first, flipped the second). Check figures after mirroring and turn them again if needed. Walls drawn with Alt+W may not mirror cleanly; Shift+Ctrl+W switches between keeping the corners and keeping the position.
- **Move Plan**: a box surrounds the plan; move it and press Enter, Esc to finish. One press of a number-pad arrow moved it 10 pixels and the box stops at the edges of the screen.
- **Select Group**: draw a box; elements wholly inside are picked. Move the box, then Shift+Enter moves, Ctrl+Enter copies, Del deletes.
- **Select Element**: put the cursor on an element and press Enter; Tab tries the next candidate. Arcs, ovals and figures are picked at their centres, doors at the hinge. Then move it, `+`/`-` to size, Shift+Enter to move, Ctrl+Enter to copy, Del to delete. A new size is kept only when you finish with Shift+Enter. The on-screen prompt reads as if plain Enter moved, but only Shift+Enter does. Deleted elements are removed from the file.
- **View / Purge** replays the plan in the order it was drawn. The bottom line shows `Operation #` and the kind of element, which is drawn in another colour. Home goes to the first, `+` and `-` step by one, PgUp and PgDn by ten, End shows all, Del deletes the one shown, Esc leaves.

## Files

| Command | Key | Notes |
|---|---|---|
| New plan | Alt+N | `A` abandons the current plan, `S` saves it first. Then choose the size with `+` and `-`: 53 × 39 ft moves 1 inch at the finest, the larger sizes 2, 3 inches and so on, up to 1547 × 1136 ft (two steps up is 160 × 118 ft). The size cannot be changed later |
| Save | Alt+S | Type a name; `.PLN` is added. Once a plan has a name the box holds it already, with the cursor at the front: delete it (Del) before typing a new one. An existing name asks before overwriting |
| Load | Alt+L | May first ask `LOAD a NEW FILE?`: `A` abandons the current plan, `S` saves it. Pick with the arrow keys and Enter, or click. Typing jumps down the list (to the closest match), so check the highlighted name. Drives are along the bottom |
| Delete a file | Ctrl+D | Asks for confirmation |
| Print | Alt+P | See below |

Home Plan 3.1 reads and writes only its own `.PLN` files. It has no export. The registration offer in the manual mentions a separate utility that converts plans to PCX. The download includes four sample plans (`COTTAGE`, `PLAN2`, `RANCH`, `RANCHREL`), which have no version mark in them and load in 3.1.

A plan remembers whether it was drawn in USA or Metric mode. Loading it in the other mode brings up `The Plan Mode differs from the current Drawing Mode`: Enter loads it anyway, Esc returns to the main menu. The drawing is the same but dimensions are worked out with 25 mm in place of 1 inch (25.4 mm), 1.6 % different.

## Printing

Alt+P shows **Printing Scale**: `1: Full Size` fills the paper; `2:` prints to scale, 1/8 inch to the foot at the default size (1:100 in Metric mode). Then `Use The Current Printer Selection? <Y> or N`. For LaserJet printers a last choice is **High quality** or **Draft Mode**.

**Set Printer Options** (main menu 4, then 4) offers: HP LaserJet / DeskJet and compatibles, 9-pin dot matrix, 9-pin wide carriage, Epson 24-pin, Epson 24-pin wide carriage, Landscape or Portrait, port LPT1, LPT2, COM1 or COM2, and More drivers. The download includes `DJ500B.BGI` and `X24.BGI` driver files.

In DOSBox-X you can catch the output in a file with `parallel1=file file:print.prn` in the `[parallel]` section of the configuration, then convert the PCL with a tool such as GhostPCL.

## The .PLN file

A plan is a list of records of 83 bytes each, numbers little-endian. The first record is a header: byte 0 is the plan size (11 for 53 × 39 ft, 12 for the next size), byte 1 is 1 for Metric; files saved by 3.1 hold `HP3.0` as a Pascal string at offset 9. The last record has kind 9. Between them, one record per element, in the order drawn:

| Offset | Content |
|---|---|
| 0 | kind |
| 1 | four 16-bit numbers x1, y1, x2, y2, in screen pixels, y down (one pixel is 1 inch at size 11 in USA mode, 25 mm in Metric) |
| 9 | Pascal string whose meaning depends on the kind |
| 81 | line type: 0 solid, 1 thick, 2 dotted |

| Kind | Element | Numbers and string |
|---|---|---|
| 0 | line | ends |
| 1 | erased line | ends |
| 2 | text | a box; the string is the text |
| 3 | rectangle | two corners |
| 5 | circle or oval | centre x, y, radius across, radius down |
| 6 | deleted area | two corners |
| 7 | framed rectangle | corners; string `16` or `24`, the spacing |
| 8 | dimension | the two ends; the figure is not stored |
| 237 | wall | a diagonal across the wall; the string holds four points as text, `XXXYYY` each: the two ends of one face, then of the other |
| 241 | arc | centre x, y, start angle, end angle; string is the radius |
| 242 | door | hinge, end of the open door; string is a direction code, doorway from the hinge / way the door opens: `1` down/left, `2` up/left, `3` down/right, `4` up/right, `5` right/up, `6` left/up, `7` right/down, `8` left/down |
| 4 | found only in a sample plan (`PLAN2`); numbers like a very small circle |  |
| 254 | double-wall circle | as kind 5; string is the thickness |
| 255 | double-wall rectangle | as kind 3; string is the thickness |
| 51 to 154 | figure | x1, y1 is its centre; kind = 46 + 5 × figure number (1 sofa to 21 refrigerator, in the order listed above) + quarter turns (0 to 3); string is the size factor, `1.0` normally (`+`/`-` change it by 0.1). x2, y2 are 0, except in a figure made with Clone (`=`), where x2 holds its offset from the figure it was cloned from |

Deleted areas and erased lines are kept as elements: nothing is removed from the file by them.

**Home Plan Pro.** The Windows successor also saves `.PLN` files made of a header record and fixed-size element records, but its records are 323 bytes, with 32-bit coordinates, colours, layers and line widths, and most kind numbers differ (5 is text there, 2 an ellipse, 6 a door, 7 an arc). It is a newer format of the same family, not the same one: a reader for one does not read the other.
