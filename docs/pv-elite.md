# Using the PV Elite demo (DOS, 1995)

[![The column of a still](pictures/pv-elite.png)](https://youtu.be/j4o9n_kHKkg)

PV Elite draws and calculates pressure vessels: tanks, towers and boilers. You pick parts such as
heads, shells and cones, and type their measures. This is the maker's demo for DOS, version 1.0 from
1995, by COADE. Its vessels are `.PVI` files.

**This is a demonstration of an old program. Don't use it to design a real pressure
vessel.** The demo calculates with fixed values instead of yours, as listed below.

These notes are from using the demo. Things that were only read about, and not tried, are
marked *(not tried)*.

There's a [film of drawing the column of a still](https://youtu.be/j4o9n_kHKkg) in it.

## Getting it

It's [`fea_str/pvdemo.exe`](https://discmaster.textfiles.com/browse/5610/ASME%27s%20Mechanical%20Engineering%20Toolkit%201997%20December.iso/fea_str/pvdemo.exe)
on a CD-ROM of the American Society of Mechanical Engineers, from December 1997. There's no
licence text in it, only `NOTES.TXT`, which lists what is left out.

It saves, prints and calculates, and has no time limit that I met.

### What the demo changes

| Value | In every calculation |
|---|---|
| Wall of all parts | 0.5375 inch |
| Corrosion allowance | 1/16 inch |
| Pressure inside | 22.5 psi |
| Pressure outside | 12.25 psi, though the notes say 12.5 |
| Weight of liquids | nothing |

Only the calculation uses these. The picture, the forms and the saved file keep what you
typed. The detailed sums for nozzles, base rings and flanges are off, by its notes, and so
is choosing thicker walls by itself *(not tried)*. System Check, Make Unit File and Edit
Material are in the menus, but their programs aren't in the demo.

## Starting it

`pvdemo.exe` is a zip archive. Unpack it into a folder on drive C, either with a zip program or
by running it *(not tried)*. Then:

```
cd \pvdemo
set pvelite=c:\pvdemo
demo
```

It needs VGA and works best with a mouse. It opens the last vessel that you worked on.

## Building a vessel

1. **File, New.** Clear the `*.pvi` that's in the box, type a name and press Return.
2. **Build** has a button with a picture for each part. Click the one for the bottom, or
   for the left end of a vessel that lies.
3. The first part asks for a diameter, length, wall and material. The next parts start
   with the same ones.
4. **Flip** now, if the vessel should lie down. Later, Flip only turns one part.
5. Click the other parts. Each one goes on top of the last, or to the right of it, and
   takes over its diameter.
6. The last head comes in the wrong way round. Press **Flip**.
7. **Define** shows the measures of one part at a time, beside the picture.

| Part | Its own measures |
|---|---|
| Cylindrical | none |
| Elliptical head | head factor. 2 is usual, and more is flatter |
| Torispherical head | crown radius and knuckle radius |
| Spherical head | none. It's half a sphere |
| Conical | diameter at the far end. The first guess is a wide one, so change it |
| Welded flat head | attachment factor |
| Flange | outside diameter, thickness and hub |
| Skirt | diameter at the foot, and the base ring. `Y` for the top ring opens a form with gussets too |

The diameter is always the inside one, and the weights in the reports are worked out that way
too. The length of a head is only its straight edge, and
the curve comes on top of that.

### Working on a part

| To | Do |
|---|---|
| Go to another part | click it in the picture, or press Page Up, Page Down, Home and End |
| Go to the next field | arrow down. What's in it gets selected, so typing replaces it |
| Use what you typed | Return for the fields at the top, `Update` for the ones below |
| Add a part in the middle | `Insert`, which copies this part. Then give it a free number at To Node, such as 35 |
| Take a part out | `Delete` |
| Copy wall, material or pressures to other parts | `Share` |
| Choose a material | `Mat`, a group, a name, OK |
| Look closer | `Zoom`, then `Whole` to go back |

The joints between parts have numbers: 10, 20, 30 and so on.

## Adding details

Pick a part, then press `Detail`. To change something that's there, right-click it in the
picture.

| Detail | Fields |
|---|---|
| Nozzle | size, class, schedule, angle, blind flange |
| Saddle | width, height, contact angle, plates. Only for vessels that lie |
| Legs | distance from the wall, number, length, steel profile |
| Lugs | diameter, height, width, weight, number |
| Platform | start and end angle, wind area, weight |
| Ring | inside, outside, thickness, material |
| Tray | number, spacing, weight, liquid |
| Packing, Liquid | height, density |
| Insulation, Lining | height, thickness, density |
| Weight, For/Mom | a load, or forces and moments |

- A detail's distance is in feet from the lower or left joint of its own part. If that puts it
  outside the part, the program refuses it.
- For a nozzle on a head, the field is an offset instead: inches from the middle of the head,
  towards the angle. At 0 it's in the middle.
- Liquid and insulation in a lower head start in the curve, below the joint, so their distance
  is negative. `Full` works it out.
- `Next` adds another of the same kind. `Full` fills the whole part with liquid, packing,
  insulation or lining.
- An angle of 0 is at the right in a standing vessel, and on top in one that lies. 180 is
  at the left or underneath. 90 and 270 are both drawn on the front.

## The picture

There's one view, from the side, always to scale and as large as fits. The ruler beside it
is in feet, and zero is the first joint. When a vessel starts with a head, the head's curve
hangs below zero. The part that you're working on is lighter.

It's a simple picture:

- Nozzles are drawn only at the left, right and front, whatever their angle is. 90 and
  270 look the same.
- The wall has no thickness, and a blind flange doesn't show.

## Units

Use Utility, Set Unit, and open the folder `system`. There's `english.fil`, `mm.fil` and
`si.fil`. The vessel is converted, along with its ruler. SI has lengths in metres and
diameters in centimetres. The file itself always holds feet and inches.

## Calculating

Analyze, Analyze works through about 17 steps and shows the results of each. Return goes
on, `N` runs to the end, and `Q` stops. A lying vessel on saddles gets a step of its own.
Then there's a list of reports:

| Key | Does |
|---|---|
| Enter | marks a report, and goes to the next |
| F3 | sends them to the screen, a printer, or a `.LIS` text file |
| F1 | makes them |
| F4 | from the list: out to DOS. From a report on the screen: back to the drawing |

If the list holds only an error check, nothing was calculated. With a cone, the usual reason is
that its own length, in inches, is still 0.

Heading in the Input menu has three lines for the top of each page, and a title page. The
reports show the year as `**`.

## Files

| To | Use |
|---|---|
| Save | File, Save or Save as |
| Print the picture | Output, Print Graphics. It's for an Epson, or another printer from Utility, Configuration |
| Print the whole screen | Output, Print Screen |
| Save the picture | Output, Dump Graphics to PCX: black lines on white, 640x480 |
| Save the whole screen | Output, Dump Screen to PCX |
| See the reports again | Output, Reveiw |

It has no DXF, and doesn't write any other drawing format.

## Traps

- After about ten new vessels it says "Too many open files". Save, leave, and start it
  again.
- New doesn't accept a name that's taken.
- When a number is out of range, a red window comes up. Close it and correct the number, or
  nothing else works. Forces can't be negative.
- Changing a diameter doesn't change the next part, so there's a step in the picture.
- Clicking a field doesn't select what's in it, and new digits land among the old ones.
- Escape doesn't close the forms. Use Cancel.

## What it's good at

Tanks, towers, boilers and anything else that is round and built up along one axis. You get
a clean picture to scale from a few numbers, very fast. It can't draw anything else: no free
lines, no dimensions, no text on the drawing and no view from above.
