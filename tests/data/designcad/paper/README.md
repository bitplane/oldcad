# DesignCAD 3D MAX 12.0.024: paper space, windows at typed scales

Made in DesignCAD 3D MAX 12.0.024 (Upperspace, 2003) under Wine 11, by hand (mouse and keys), 2 January 2027. Each file differs from its pair in one thing. All eleven were opened again after a restart, and the picture was taken then.

**The pictures are Print Preview** (a virtual PostScript printer). In paper space itself Wine shows only a black sheet with the outline of the selected window, never what's in a window.

## Common to all files

- Model: the objects of `../asymmetric.dcd`: closed polyline (4,7) (35,7) (40,13) (16,20), teal; circle centre (28,28) radius 6, orange; arc centre (17,33) radius 4, 0 to 90 degrees, blue. Extents X 4..40, Y 7..37, middle (22,22).
- The model window was put in 3D mode (the `2D` button) before paper space was made. In 2D mode the view settings are greyed.
- File > Paper Space View Frame Setup > Paper Space Mode. In Paper Space Configuration: Name `Layout1`, Units `Millimeters`, Paper Size `A4`, Landscape (297 x 210), margins left at 12.7 each.
- Positions below are millimetres on the sheet, from its bottom left corner. The file stores 8 units per millimetre.
- The layout makes one window by itself, filling the margins: (12.7,12.7) to (284.3,197.3), 271.6 x 184.6, middle (148.5,105). It's "the large window" below. **It is in Perspective View** with angles 0 and View Distance 1000, not in Front View.
- "View Frame box" is the command box of the selected window (Ctrl+I switches it on and off). Scale is typed at Drawing Display Size > Specific Scale > `One Millimeter = [ ] Drawing Units`.

## Files

| File | Pair of | What was set (the one change) | What the preview shows |
|---|---|---|---|
| `ps-fit.dcd` | `../asymmetric.dcd` (no paper space) | the layout above, then View Frame > Fit To View Frame (box: Relative to View Frame 100 %) | drawing fills the window's height: the arc's top and the polyline's bottom are on the edges (about 6.15 mm per unit) |
| `ps-scale-2.dcd` | `ps-fit` | Specific Scale, `2` (1:2) | drawing small, in the middle; polyline about 21 mm wide (see "Size" below) |
| `ps-scale-10.dcd` | `ps-scale-2` | `10` (1:10) | polyline about 4.5 mm wide, in the middle |
| `ps-scale-10-moved.dcd` | `ps-scale-10` | View Frame > Pan Drawing, typed points `:` X 100 Y 100, then `:` X 150 Y 130 | drawing moved 50.0 mm right and 30.0 mm up (measured) |
| `ps-scale-10-front.dcd` | `ps-scale-10-moved` | View Frame > Change View Setting, View Setting `Front View` (was `Perspective View`), OK | same place; polyline about 3.9 mm wide (true 1:10 is 3.6; the picture is too coarse for better) |
| `ps-scale-10-iso.dcd` | `ps-scale-10-moved` | the same box, `Isometric View` (it fills in Vertical Angle 35.2645, Horizontal Angle 45, Rotate 0, View Distance 1000), OK | same place, seen in isometric |
| `ps-frame-half.dcd` | `ps-scale-10-moved` | View Frame box: Width `135.8` with Preserve Aspect Ratio ticked (Height became 92.3) | window about its old middle: (80.6,58.85) to (216.4,151.15), outline black. The drawing is 25 mm right and 15 mm up of the window's middle: **the move shrank with the window** |
| `ps-two-frames.dcd` | `ps-frame-half` | View Frame > Create View Frame, corners `:` (222,20) and `:` (282,80); then in the new window's box Specific Scale `2`. It came in Front View | second window 60 x 60, drawing in it exactly 1:2 (polyline 18.0 mm, circle 6.1 mm) |
| `ps-paper-line.dcd` | `ps-two-frames` | on the paper: Line (V), `:` (30,170), `:` (110,185), Return. Black | the line above the first window |
| `ps-paper-text.dcd` | `ps-paper-line` | on the paper: Text (T), `PAPER SHEET 7`, Arial, True Type, Size `5`, Angle 0, at `:` (140,170), Return | the text |
| `ps-no-outline.dcd` | `ps-paper-text` | second window's View Frame box: tick `Hide View Frame Outline` | its outline is gone, its drawing stays |

Pictures are `pictures/<name>.png`; `-detail.png` are the 1:10 drawings enlarged 8 times; `dialog-*.png` show the two boxes.

## Size of the drawing

In Front View the typed scale is exact (second window of `ps-two-frames`). In the large window's Perspective View the drawing comes out about 1.18 times larger than typed (169.8 mm for 144 on an unsaved probe at `0.25`; the same in the 1:2 and 1:10 files). Moves and window sizes are exact in both.

## Not here

- A separate 1:2 file in Front View: the second window of the later files is one.
- Only `.dcd`: the other formats drop or flatten paper space.

Byte by byte: `../../notes/paper.md`.
