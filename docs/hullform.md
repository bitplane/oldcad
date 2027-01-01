# Using Hullform 3.28A (DOS, 1990)

[![The hull of a rowing boat](pictures/hullform.png)](https://youtu.be/FqC-2bWrkq8)

Hullform is a DOS program for designing boat hulls, from Blue Peter Marine Systems in Australia. You
give it a few cross-sections, and it makes a smooth hull, draws it, floats it, and writes the
measurements that a boatbuilder needs. Its hulls are `.HUD` files.

These notes are from using version 3.28A, from 1990. Things that were only read about, and not
tried, are marked *(not tried)*.

There's a [film of drawing a rowing boat](https://youtu.be/FqC-2bWrkq8) in it.

## Getting it

It's `hullf328.zip` in `disc2/cad` of a
[Simtel disc from 1998](https://discmaster.textfiles.com/browse/10847/Simtel-MSDOS-Mar1998-CD2.iso/disc2/cad/hullf328.zip).
It's free: a note in the package calls it public domain, and lets you pass it on whole, without
charging for it. There's no time limit and no key.

The same disc has a demo of version 6, `hullf632.zip`. That's a much larger program, with menus
and a mouse, but the demo can't save, plot or write anything. It's only for trying it out.
It can open hulls from version 3 and shade them.

## Starting it

Put the files in a folder and run `HULLFORM`. Then press 5 and go through the settings once:

1. Under Graphics Setup, choose 4 for VGA, then 0.
2. Choose metres with kilograms or tonnes, or feet with pounds or tons.
3. Give a folder for the hulls. It asks again until you press Return by itself.
4. Choose whether heights count upward or downward. This page has them upward.
5. Keep 1.025, the specific gravity of sea water, or type 1 for fresh water.
6. Answer Y to save the settings. Return alone means no.

Everything is done with numbered menus. Type a number and press Return. Return by itself goes
back one menu. There's no mouse and no undo, so save often.

## How it sees a boat

- **Hull lines** run along the boat. Line 1 is the top edge, and the last one is the keel. In
  between are corners or bends in the side. There can be 2 to 6.
- **Sections** go across the boat, from bow to stern. There can be up to 60. Only one half is
  given, and the other is its mirror image.
- Height 0 is the waterline.

For each line, a section has four numbers:

| Number | Means |
|---|---|
| Lateral offset | distance from the middle |
| Vertical offset | height |
| Lateral control | moves the curve above the line sideways. 0 joins it smoothly to the one before |
| Vertical control | 1 is a straight side with a corner, 0.5 is a round bilge, and 0 to 0.1 is a flat, round bottom |

**The first section is different.** It's the stem, seen from the side, and its lateral offsets
go forward. A full first section gives your boat a pointed bow. For a flat front, put a stem at
-0.001 with all its lateral offsets at 0, and the first real section at 0.

## Making a hull

1. Choose Change hull lines, then Add a new section. Type a position, such as 0 for the stem.
2. It draws a guess. Press Q, then Y to keep it.
3. Add one in the middle and one at the stern in the same way.
4. Use Add a new hull line, option 2, for each bend in the side.
5. Use Edit a section to give each one its shape, by numbers or in the picture.
6. Save it. Then use Re-section hull with uniform intervals, and ask for 9 or more sections. This
   runs a smooth curve through your three.

For example, this makes a rowing boat of 4.55 m, with a line added between the first two:

| Section at | Line 1 | Line 2 | Line 3 |
|---|---|---|---|
| 0, the stem | 0.35, 0.6 | 0.12, 0.15, control 0.5 | 0, -0.08, control 0.5 |
| 2.2 | 0.65, 0.42 | 0.5, 0, control 0.5 | 0, -0.14, control 0.1 |
| 4.2 | 0.45, 0.5 | 0.33, 0.15, control 0.5 | 0, 0.02, control 0.1 |

The numbers are the lateral offset, the vertical offset and the vertical control. Lateral controls
are 0.

For a stern that comes to a point, as on a canoe, make every lateral offset of the last section 0.
Such a stern is always upright.

### By numbers

Under Edit section parameters directly, type the number in brackets and the new value:

```
2.1 .5
2.2 0
2.4 .5
```

`0.0` is the position of the section.

Add a new hull line stays in its menu until you answer 0, or until there are 6 lines.

### In the picture

Edit section graphically shows half the section, with its curvature at the right. These are single
keys, without Return:

| Key | Does |
|---|---|
| 1 to 6 | chooses a line |
| O | the arrow keys move the line's point |
| C | they move the control point of the curve above it |
| F | they slide the point along the curve |
| D, H | doubles or halves the step |
| R | draws the picture again, without the old curves |
| A | draws other sections too, such as `1:9` |
| Q | leaves |

## Smoothing a line

Smooth hull lines shows one line along the whole boat, with its curvature below. Choose the line
with 1, and then what to smooth: the lateral or vertical offset, one of the controls, or the angle
to the line above.

| Key | Does |
|---|---|
| S | lets go of the sections you name, and bends a batten through the rest. Then type 1 to take the new curve, or 0 to keep the old one |
| P | moves one section with the up and down keys, until Q |
| F | the same, but the curve above keeps its shape |
| V | types a value: `5,-.15` is section 5 |
| C | how much the ends bend, 0 for straight |
| I | leaves sections out of the picture |
| A | shows another line too |
| R, Q | draws it again, leaves |

Lists of sections look like `2:8` or `1,3,5`.

You need this after changing one section of a hull with many. A new transom on a boat with 12
sections leaves a kink next to it, and a tall step in the curvature. Press S, let go of `8:11`, and
type 1. Do the same for the height of the line, and for the keel. Then the hull runs smoothly into
the new transom.

## Changing the whole hull

| To | Under Change hull lines |
|---|---|
| Stretch or shrink it | Rescale hull dimensions, then 1 for heights, 2 for widths or 3 for length, and a factor. Widths leave the stem alone; length takes the stem's forward distances with it |
| Turn metres into feet, or back | Rescale hull dimensions, 4 |
| Remove a section or a line | Delete a section, Delete a hull line |
| Make a catamaran | five lines, with 3 as the keel. Then set the stem to line 3 with Alter line to which stem fits |

## Looking at it

Plot hull lines has a plan, side and end view, by themselves or together. It asks whether you want
the sections, and how many diagonals, buttock lines and waterlines. The bow is at the left. In the
end view, the front half of the boat is at the right and the back half at the left.

For a perspective view, choose 1. An azimuth of 35 and a viewing position of 90 and 300 show a small
boat well from above. Then 10 draws it. 7, 8 and 9 turn hull lines, waterlines and sections on and
off, and 4 leans the boat over.

The viewing position is a height and a distance. For a boat of 12 ft, 14 and 22 stand close to it. To
see how it leans, float it with some heel, then use an azimuth of 0 and a viewing position of 0 and
60, with the waterlines on. They stay level and the boat doesn't.

## Floating it

Under Displacement and stability calculations:

- **To see how a loaded boat floats,** set its weight with 3 and the centre of its mass with 4 and
  5, then choose 7. You get a page with its draught, trim, freeboard and stability.
- **To see how much it carries at a waterline,** set that with 6 and choose 8. This replaces the
  weight and the centre of mass with the ones it finds.

Work out the middle of the weight yourself, from where people sit. Then try them in other seats: on a
boat of 12 ft with one person on the back seat, moving the rower 2 ft forward took the pitch from 2.4
to 0.7 degrees. With some heel set by 1, the righting moment tells you how hard the boat pushes back.

A box of 4 x 1 m that's 0.2 m deep in the water gave 0.8 m³ and 820 kg, as it should.

## Files

| To | Do |
|---|---|
| Save or open a hull | Hull data, 2 or 1 |
| Write measurements for a builder | Hull data, 5. It's a text file with points along every section, in feet and inches if you work in feet |
| Write half widths at several depths | Hull data, 4. Press Return once more after the last question, then give the name |
| Save a plot as HPGL | in the configuration, choose 9, Hewlett-Packard, and 11 for a file name. Then draw. Change back to VGA afterwards |

For HPGL it first says "Pause for paper setup": press a key.
Epson, IBM and C. Itoh printers and the Tektronix 4010 work in the same way. There's no DXF.

## Traps

- A flat front made with a stem at -0.001 is fine for the drawings and the floating figures, but
  Re-section hull and the waterline offsets then go wild between sections. Our 1 m wide box came out
  more than 100 m wide. Save before re-sectioning, and look at the numbers.
- A very small hull crashes the program to DOS: a box of 4 x 1 cm gave "run-time error M6103: MATH,
  divide by 0" on drawing or plotting the three views. The side view by itself, without
  sections, worked. Anything unsaved is lost.
- Add hull lines before re-sectioning to many sections, not after. Doing it after, at 60 sections,
  saved `*********` in the last one, and that section was gone when the file was opened.
- The water isn't at height 0 when you open a hull. It is set about halfway up a middle section.
  Set it with option 6 of the calculations before using option 8.
- Return at the main menu means exit. It asks first, but doesn't tell you that the hull isn't saved.
- Heel and pitch stay when you open another hull. Set them back to 0 before floating it,
  and before a drawing or a plot, or the water is drawn at a slant. They change nothing in the hull or
  its offsets.
- A corner exactly on the waterline can give a wrong displacement. Try again with the waterline a
  little higher.
- The name of a plot file can only have 12 letters, with its folder. The rest is cut off without a
  word.
- Offsets are never written over an old file. Plots are, without asking.
- The weight is saved with one decimal, so a small boat in tons becomes 0.4. Use kilograms
  or pounds.
- Converting units leaves the height of the centre of mass as it was. Set it again.

## What it's good at

Small boats with a keel line and one or two bends in the side: rowing boats, punts, canoes, dinghies
and tenders. Three sections are enough for a fair hull, and the offsets are what a builder needs. It
only does the hull. There are no decks, seats, dimensions or text on the drawing.
