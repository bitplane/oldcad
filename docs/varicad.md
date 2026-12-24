# Using VariCAD

VariCAD is a CAD program for machine parts, from the Czech Republic, for Windows and Linux.
You build solids, and it makes flat views of them. Its files are `.dwb`, and one file holds
both. oldcad doesn't read them yet.

These notes are from using the trial of VariCAD 9.0-2.3 for Windows, from 2004, under Wine.
Things that were only read about, and not tried, are marked *(not tried)*.

## Getting it

VariCAD is still sold as far as we know, so look at the maker's site first. The trial was on
magazine discs, such as Chip Romania of July 2004,
[DiscMaster item 23325](https://discmaster.textfiles.com/browse/23325).

The trial runs for 15 days with everything in it, and it saves. It's for evaluation only. Its
terms say that it isn't for commercial use, and that data made with it aren't to be passed on.
So there are no VariCAD files among oldcad's test data.

## The two sides

Alt-3 shows the solids, Alt-2 the flat drawing. At the bottom left is a command box. Every
command in these notes can be typed there. The line below it asks for the next thing. Enter or
the right button ends a selection, and Esc leaves a command.

For solids, X goes right, Y up and Z towards you.

## Solids

Type the command, fill in the sizes and press OK. The solid then hangs at the pointer.

- `k` types a place, X, Y and Z with Tab in between.
- `u`, `v` and `w` turn it round its own X, Y and Z by an angle.
- Enter puts it down.

A box stands on the middle of its back face. Cylinders, cones, pipes and holes lie along X.
**The next solid starts in the direction of the last one**, so if you turned one, don't turn
the next one again.

| To make | Command |
|---|---|
| Box, cylinder, cone, pyramid | `prs`, `cyl`, `con`, `tpy` |
| Pipe, cone pipe, pipe bend, solid bend | `pip`, `cpi`, `pel`, `elw` |
| Turned outline, whole or part | `rso`, `rsop` |
| Outline pulled up | `eso` |
| Rectangle to circle | `prc` |
| Spring | `hlx` |
| Coil, outline to a similar outline | `prr`, `pyr` *(not tried)* |

The commands with an outline go to the flat side. Click the outline, press Enter, and click the
point it is to be held by. For `rso`, leave the outline open with both ends on the axis.

## Changing solids

| To do | Do |
|---|---|
| Join | `add`, click both |
| Cut one out of another | `cut`, click the one that cuts, then the other. `cuts` keeps the cutter |
| Hole, also with chamfer or recess | `hol`, sizes, click the solid, place the hole |
| Milled step, groove | `mil`, `grv`, in the same way |
| Round or bevel an edge | `rn3`, `ch3`, click edges, Enter, type the size |
| Move, turn, copy | `stc`, click, Enter. `+` copies *(not tried)*, `*` makes a linked copy |
| Colour | `cs3`, pick the colour, click the solid, Enter |
| Mirror, change sizes | `mirr3`, `mso` *(not tried)* |
| Volume, centre of gravity | `vol` |

Click lines, not faces. What you are about to pick lights up. Where three edges meet, round them
one after the other. All three in one go did nothing for us.

## Section

Make a box that covers the part to take away. In `sec`, add a section and give it a name. Then
press Sectioning tool and click the box, press Add / remove objects and click the part, and
press Section on/off.

## Flat views

Turn the solids with `vfr`, `vto` or `vle` for front, top or left. `32e` sends that view to the
flat side. Press All objects and Enter, place it, and press Insert. `hse` hatches a cut face
with one click. `32en` updates the views after a change *(not tried)*.

Hidden lines are left out, unless you ask for them. They look like all other lines then, if you
don't choose a line type for them in the same window.

`sde` unfolds round sheet metal. Click its face, press Enter, and click a place for it.

## Flat drawing

| To draw | Command |
|---|---|
| Lines, rectangle, polygon | `lin`, `rect`, `pol` |
| Circle, arc, ellipse | `ccr`, `acr`, `ell` |
| Curve through points, arrow, point | `spl`, `arr`, `poi` |
| Text, note of several lines | `tex`, `note` |
| Hatching, plain or with a pattern | `ahb`, `aph` |
| Level, upright or slanted dimension | `hdi`, `vdi`, `sdi` |
| Diameter, radius, angle | `ddi`, `rdi`, `adi` |
| Colour, line type, layers | `mpe`, `mlt`, `lay` |

`k` types positions. While a dimension hangs at the pointer, the bar at the top has a button for
tolerances. Type `%%c`, `%%p` and `%%d` for the diameter, plus-minus and degree signs.

VariCAD chooses the layer itself, by what you draw. `als` turns that off *(not tried)*. `chu`
changes between millimetres and inches.

## Ready parts

The Parts menu has bolts, nuts, washers, pins, rings and steel profiles to ANSI, DIN and other
standards, and SKF bearings. Click a picture, then the size. We tried one bolt and one bearing.
`fdc` works out spur gears. It draws a half section of a wheel, without teeth.

## Files

| Command | Does |
|---|---|
| `dop` | open or new |
| `dsv` | save |
| `sva` | save as, and all exports |

From the solid side it writes STEP and IGES 3D. From the flat side it writes DXF, DWG and IGES
2D. DXF from the solid side is empty. It can read DXF, DWG and IGES 2D *(not tried)*.

Under Wine 11, Save As crashes once the file has a name. So write all exports first, and save the
`.dwb` last. Under Wine, Convert Files lists no files.
