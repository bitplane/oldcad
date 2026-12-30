# Using My Pattern Designer 1.05 (Windows 98, 2006)

[![A fitting pattern for work trousers](pictures/my-pattern-designer.png)](https://youtu.be/790FGJxKJbc)

My Pattern Designer (MPD) is a program for making sewing patterns to your own measurements.
You give it a few body measurements, pick a garment from a catalog, change its length,
sleeves, neckline, darts and so on, and print the pattern pieces on ordinary paper to tape
together.

It was made by **My Pattern Designer, LLC**. Its About box says: designed by Kaaren Hoback,
Robert Clardy and Greg Hightower; programmed by Robert Clardy and Greg Hightower; web
services by Craig Clayton; copyright 2005/2006. The maker's manual adds that Livingsoft
Northwest distributed it under licence. This page is about **version 1.05** (drafting engine
6.19, released 16 October 2006), in its **demo** state, which is what you have without an
activation code bought from the maker. (The release date is from the maker's download page.)

It runs inside Internet Explorer: the screens are web pages and the drafting is done by a
Windows component, `MyPatLib.dll`.

There's a [film of drawing a work-trouser fitting pattern](https://youtu.be/790FGJxKJbc) in it.

## Contents

- [What the demo can and can't do](#what-the-demo-can-and-cant-do)
- [Read this first](#read-this-first)
- [Getting it, installing and starting](#getting-it-installing-and-starting)
- [The screen](#the-screen)
- [First pattern: from measurements to paper](#first-pattern-from-measurements-to-paper)
- [File menu](#file-menu)
- [Settings](#settings)
- [Size menu: measurements](#size-menu-measurements)
- [How to measure](#how-to-measure)
- [Fit test garments](#fit-test-garments)
- [Catalog menu](#catalog-menu)
- [Search box](#search-box)
- [Looking at the pattern](#looking-at-the-pattern)
- [Options menu](#options-menu)
- [Printing](#printing)
- [Fabric Layout](#fabric-layout)
- [Preview MPD-Pro](#preview-mpd-pro)
- [Help menu](#help-menu)
- [Files](#files)
- [Traps and messages](#traps-and-messages)
- [Versions](#versions)

## What the demo can and can't do

| You can | You can't |
|---|---|
| enter measurements, save them and load them again | **save a pattern** (Save Pattern is greyed) |
| use the standard size charts | load or import a pattern (both greyed) |
| draft the fit test garments **and print them** | print a garment from the catalog |
| browse the catalog and see every draft on screen | buy or activate anything without the maker's service |
| change options on catalog garments and see the result | keep an option design for next time |
| look at fabric layouts and yardage | |
| preview the Pro version's extra menu entries | |

If you try the printer button on a catalog garment you get **"Printing is not enabled for
garments you are previewing."** So a design made in the demo exists only while it is on the
screen. Note its pattern number (in the left panel) to draft it again; the number doesn't
record your Options changes. [Options Summary](#options-summary) lists them.

The maker's download page said the demo had "no patterns included other than the test fit
patterns", and that activating it needed no further download.

## Read this first

- **Your files land on the Windows desktop**, not in the program's folder, when you run it by
  opening `Catalog.htm`.
- **The fit test buttons do nothing** until you have copied the `mypatterns` folder to the
  desktop as `MyPatterns`. There is no error message.
- **File > Quit asks "Are you sure you wish to quit?" and then does nothing** in an ordinary
  Internet Explorer window. Close the window.
- **Don't use Size > Import Measurements** unless you have Livingsoft's Dress Shop. Without it,
  it damages the current measurement file (it writes the record twice) and still says "Done!".
- **Defaults in an Options dialog doesn't mean "as it was"**. See
  [The Defaults button](#the-defaults-button).
- **The name you type in the Save box becomes the name of the measurement set.**

## Getting it, installing and starting

### The files

`MPD_Demo.exe` (about 3 MB), which circulates as "the demo", is **not the program**. It is an
8-minute narrated screen movie showing the program. The program itself was a download of about
47 MB, `MPD.exe`, from mypatterndesigner.com; no copy of that was found in the Internet
Archive (its saved address gives "not found").

What does survive is the maker's **1.05 update**, which contains the whole drafting program,
its pages and its sample pattern files:

| File | Where | SHA-256 |
|---|---|---|
| `MPD_1_05_update.exe` (24 MB) | [Wayback Machine](https://web.archive.org/web/20061217204015id_/http://www.mypatterndesigner.com/Updates/MPD_1_05_update.exe) | `9e71c73b2d5cef0b0e4d3b002bcb8349996614b55bd6d6c7ce1d7fb91eee3dac` |
| Manual, 2007 (PDF) | [Wayback Machine](https://web.archive.org/web/20070104180541id_/http://www.mypatterndesigner.com/MPD/Downloads/MPD.pdf) | `4caf4847ecd8ef1a91050124c34c5c208b690420dac9ce92873da0e36bcb0c06` |
| Manual, 2012 (PDF) | [Wayback Machine](https://web.archive.org/web/20120602005358id_/http://www.mypatterndesigner.com/MPD/Downloads/MPD.pdf) | `720581c4fbaa367b7119c75474fc8459752123f7a8039ae5aac3f41ef80ff6e6` |

The update also puts a 51-page manual in its own `help` folder, `help\MPD.pdf`.

What the update lacks, compared with a full installation: a desktop shortcut or launcher, and
some pictures (they show as a box with a red X, for example in the model panel and in some help
pages).

### What you need

- **Windows 98 SE with Internet Explorer 6 SP1** is what this page is written from. A current
  computer can run that in a virtual machine.
- With the **Internet Explorer 5.0** that comes with Windows 98 SE, the drop-down menus are cut
  off where the drawing area starts. Install IE 6 first. An English IE 6 SP1 CD image is at
  [the Internet Archive](https://archive.org/download/microsoft-internet-explorer-6-sp1-iso/Microsoft%20Internet%20Explorer%206.0%20%286.00.2800.1106%29.iso)
  (SHA-1 `b6268aa5db81eca8295c8970f75e7f9400be44c6`).
- A screen of 1024 x 768 suits it.
- Another web browser won't do: it needs Internet Explorer and its Windows components.
- The manual refers to Windows XP for printing. Other Windows versions aren't covered here.

### Installing from the update

1. Run `MPD_1_05_update.exe`. It is headed **My Pattern Designer Update 1.05**. It asks you to
   close other programs and anti-virus software, shows the licence, and installs to
   `C:\Program Files\My Pattern Designer\MPD`. It runs on a machine that has no earlier MPD,
   and it registers the drafting component itself.
2. It makes **no desktop icon**. Start the program by opening
   `C:\Program Files\My Pattern Designer\MPD\Catalog.htm` (double-click it). Make yourself a
   shortcut to that file.
3. The first time, a **Settings** window opens. Press **Close**.
4. Copy three things from the program folder to the desktop (`C:\WINDOWS\Desktop`):

| Copy this | To this | Why |
|---|---|---|
| folder `mypatterns` | `Desktop\MyPatterns` | the four fit test garments are loaded from here; without it their buttons do nothing |
| folder `myfabrics` | `Desktop\MyFabrics` | the fabric pictures |
| file `MPDAlias.txt` | `Desktop\MPDAlias.txt` | the words for [searching](#search-box) |

   The reason is that the program looks for these in "the current folder", and Internet
   Explorer's current folder is the desktop.

If you have the maker's full installation instead, start it from its shortcut (a white French
curve labelled **My Pattern Designer**). It may keep its files
elsewhere.

On start a box says **My Pattern Designer Demo, Version 1.05**, and asks you to read "Getting
Started". Click it, or choose any menu, to clear it. You may also see a list of what's new;
any menu removes that too.

## The screen

- **Menu bar** (green): File, Size, Catalog, Options, Help.
- **Toolbar**: the printer button and five view controls (see
  [Looking at the pattern](#looking-at-the-pattern)). Click an icon to step to its next value,
  or its small arrow for a list.
- **Search box** with **Go**.
- **Piece tabs**: Show All Pieces, Front, Back, Sleeve, Collar, Facings, Extras (the set
  changes with the garment).
- **Left panel**: a picture of a model or a fabric, the garment's number and name, and
  **Revise**.
- **The drawing**: the pattern pieces. You can't draw on it or drag it. Clicking, dragging and
  the arrow keys do nothing there.

At the start the drawing shows a **Fitted Shirt**, "Custom designed using the Default
measurement set". In a new installation the grid, measurement lines and reference pattern are
off, and the right side is shown. The program remembers these choices; the scale goes back to
Auto each time.

The program redraws slowly after a change on an old or emulated machine. Wait for the drawing
before clicking again.

## First pattern: from measurements to paper

1. **Size > Measurement Wizard.** Pick a body shape (Misses', Women's, Men's, ...). Type
   Height, Bust (men: Chest), Waist, Hip and Inseam, and press Enter. The pattern behind
   redraws and the set gets a name such as `Misses' Size 10 / 12`.
2. Change the name if you like, press **Save**, press **OK** on "Saving file ...", and press
   **Save** in the Windows box. Then press **Done**.
3. **Size > Fit Test Patterns.** Choose **Casual Blouse**, wait for it to draft, and press
   **Done**.
4. **File > Page Setup** (once): check paper size and margins.
5. **File > Print...** Press **Select All**, then **Print Selected Page(s)**. Press **Next
   Pattern Piece** and do the same for each piece, then **Done Printing**.
6. Print at 100% to sew. Print at 25% first to check, and keep that as a record.

## File menu

| Entry | What it does |
|---|---|
| **New** | starts again with the opening screen. Your current measurements are kept |
| **Load Pattern** | greyed in the demo. In a full version it opens patterns you own, by body and garment type |
| **Import Pattern** | greyed in the demo |
| **Save Pattern** | greyed in the demo |
| **Settings** | see [Settings](#settings) |
| **Print...** | greyed for the opening shirt and catalog previews; works on a fit test garment. See [Printing](#printing) |
| **Page Setup** | the Windows page box: paper size and source, portrait or landscape, margins (0.5, 0.5, 0.75, 0.75 inches at first), Printer.... With no printer installed it says "Before you can print, you need to install a printer." |
| **Fabric Layout** | see [Fabric Layout](#fabric-layout) |
| **Preview MPD-Pro** | see [Preview MPD-Pro](#preview-mpd-pro) |
| **Quit** | asks, then does nothing in an ordinary browser window |

**Export Pattern** is not in the demo's menu; it is for use with Dress Shop.
The program has no export to DXF, HPGL or other drawing formats in its menus.

## Settings

**File > Settings** opens "My Pattern Designer Demo Settings". **Close** applies them and
reloads the program.

| Setting | Effect |
|---|---|
| Use inches with fractions / with decimals / centimeters | units on screen and on paper. Decimals show 3 places (14.625). Saved measurement files stay in inches whatever you choose |
| Enable scroll bars | adds scroll bars to the drawing, so you can reach all of it at 50% or 100% |
| Print by columns, not rows | changes the page order (A1, A2, A3... instead of A1, B1, C1...). For banner or fanfold paper |
| Show patterns in color | off makes every line and label grey, on screen and on paper |
| Make pattern lines dark and bold | thick lines |
| Never show seam allowances | removes the outer cutting line and leaves the stitching lines |
| Use long, descriptive file names | names for saved pattern files |
| Display is set to large scale dpi | for Windows set to large fonts (120 dpi) |
| Your Dress Shop directory is | where Livingsoft's Dress Shop is, for [Import Measurements](#import-measurements). At first `c:\Program Files\Livingsoft\DressShop\` |

The same window has **Automatic Activate or Restore** and a **Click here** link for typing
activation codes, for customers who bought from the maker. Automatic activation needs an
Internet connection, the e-mail address of your account and its password.

## Size menu: measurements

A **measurement set** is the body the patterns are drafted for. The current set's name is shown
on the drawing ("Custom designed using the NAME measurement set"), and it is still current next
time you start.

### Standard Sizes

"Find the standard sizes you think best fit you."

- **Select Body Shape**: Misses', Women's, Men's, Girl's or Boy's. (The manual also lists
  Children's, and says sizes run from infants' 3 months to women's 40 and men's 60.)
- **Upper Body Size** and **Lower Body Size**, chosen separately. Use bust and hip to pick
  them.
- **Height**: Tall, Standard, Petite. **Fullness**: Plus, Standard, Slim.
- For men: **Chest Size**, **Waist Size**, and Height Tall, Standard or Short.

The set is named for you, such as `Misses' Size 16 / 12 with adjustments`. Buttons: **Clear**,
**Help**, **Save**, **Done**, and **Advanced >>** (greyed until a size is chosen). Pressing
Clear and then Save gives "You have not selected any measurements, please select a standard
size before you save."

### Measurement Wizard

"From 5 standard measurements, we'll fill in the rest." Choose a body shape, type the five
values and press **Enter**.

- Height: floor to top of head. Bust: around the fullest part. Waist. Hip: the widest part,
  tape level. Inseam: crotch to floor.
- The program finds the nearest upper and lower size charts and adjusts them to your height
  and inseam. For example 66, 37, 29, 39, 30 gives `Misses' Size 10 / 12`; a man of 70, 40,
  34, 40, 32 gives `Men's Size 39 / 34`.
- Changing one of the five values renames the set to "... with adjustments". Type your own
  name again afterwards if you had one.
- **Clear** removes the measurements. **Help** explains. **Save** and **Done** as below.

### Advanced >>

Opens the fuller chart. **<< Simple** goes back; the program remembers which you used last.

- **Torso**: Center Length Front, Across Shoulder Front, Across Shoulder Back, Bust Depth, Bra
  Band Size, Bra Cup, Abdomen.
- **Add Front to Back Split**: for Bust, Waist and Hips, move 6% or 3% of the girth to the
  front or to the back, or 0.
- **Arm**: Shoulder Drop, Shoulder Length, Shoulder to Wrist, Bicep, Front Armhole Depth, Back
  Armhole Depth.
- **Leg**: Mid Thigh, Floor to Waist (Side, Front, Back), Crotch Length Front and Back, Crotch
  Extension Front and Back.

Change only what you know is different from the standard. A changed value is marked. **Print** prints the window as a web page through Internet Explorer; on Letter
paper in portrait the right-hand column is cut off.

### Saving, and Done

**Save** asks "Saving file NAME", then opens the Windows Save As box for **My Pattern Designer
Measurement Files (\*.mea)**, in the folder `MyMeasurements` (made for you, on the desktop).

- **Whatever file name you end up with becomes the set's name.**
- A `/` in a name becomes `_`. Apostrophes, `&`, `#`, `%`, brackets, commas and hyphens are
  accepted in the name; on the drawing `&` shows as an underline.
- **Done** closes the window and keeps the values for drafting. It may ask "Save the changes
  you have made to current measurements?"; Cancel there keeps the change
  without writing a file.

### Typing values

Type inches (or centimetres if Settings says so) as numbers or fractions. The program refuses
commas ("Bad entry. No commas, please."), colons, hyphens and a `'` for feet. A value over a hundred gets "Bad entry. The number you entered is over a
hundred. Please check your numbers." **but is still used**.

### Load Measurements

The Windows Open box, for `.mea` files. This opens sets saved with version 1.05.

### Import Measurements

For owners of Livingsoft's **Dress Shop**: it brings that program's measurement sets across.
The manual says they are also imported automatically when MPD starts. It asks "This will import
Dress Shop measurements to My Pattern Designer. If your Dress Shop is not at c:\Program
Files\Livingsoft\DressShop\ then use the File->Settings dialog to set the correct path...
Continue?" and ends "Done! Use Load Measurements to see your measurement choices."

**Without Dress Shop, don't press it.** It still says Done, but rewrites your current set, both
the file in use and its saved `.mea`, with the whole record written twice. The set still loads.
If the doubled file matters to you, delete it and make the set again.

### Complete Chart (Pro)

In [Preview MPD-Pro](#preview-mpd-pro) the Size menu gains **Complete Chart**, a "Complete
Measurement Chart": set name, body type (Woman, Man, Girl, Boy), date, every measurement in
columns for Upper Torso, Lower Torso, Leg and Arm, **Help on Measurements**, **Clear / New**,
**Help**, **Print**, **Load**, **Save**, **Draft**, **Done**. It warns that editing a set made
with the sizes or the Wizard turns all its adjustments into fixed measurements.

## How to measure

This is a summary of the manual's "Marking and Measuring" chapter, written for the 62
measurements of the Complete Chart. The five Wizard values are enough to start.

**Get ready.** Wear your usual underwear, nothing loose. Have a helper. Tie thin elastic snugly
at the natural waist. Mark the body with washable pen: the neckline at the base of the neck,
the shoulder points (the top of the shoulder joint), the shoulder lines, the armholes, and a
straight side seam from armpit to ankle (a weighted string helps). Stand erect but relaxed.
Measure to 1/8 inch, do both sides, and write down the larger.

| Measurement | How |
|---|---|
| Neck | round the marked base of the neck, tape on edge |
| Shoulder length | neckline to shoulder point |
| Shoulder slope front / back | shoulder point to centre front / back at the waist |
| Across shoulder front / back | shoulder point to shoulder point |
| Across chest / across back | between the armhole lines, half way down the armhole (back: 1/2 inch lower) |
| Full length front / back | neck-shoulder point straight down to the waist |
| Center length front / back | base of neck at centre to the waist |
| High bust, under bust front | side seam to side seam, above and below the bust |
| Bust front / back | side seam to side seam, front over the fullest points, back just under the arm |
| Bust depth, bust radius, bust span | shoulder point to bust point; bust point to chest wall; point to point |
| High waist offset, high waist | how far above the waist the "high waist" is; then side seam to side seam there |
| Side length | underarm to waist |
| Waist front / back, abdomen front / back, hip front / back | side seam to side seam at each level; the abdomen line runs parallel to the waist, the hip line level with the floor |
| Abdomen depth | waist down to the fullest point of the abdomen |
| Crotch length front / back | centre waist to mid-crotch, each side; check the two against the total |
| Inseam | crotch to floor along the leg, the tape touching the crotch |
| Front armhole depth | (bicep + 3.35) / 3.14, rounded up to 1/8, then adjust |
| Back armhole depth | start 1 inch more than the front |
| Bicep, around hand, wrist | circumferences; hand loosely fisted |
| Over arm length, elbow depth | shoulder point to wrist, and to elbow, arm slightly bent |
| Floor to waist front / back / side | from the floor up, "straight" (hanging from the hip) and "conformed" (following the body) |
| Floor to hip, knee, ankle | straight up to each |
| Upper thigh, mid thigh, knee, calf, ankle | circumferences; "around ankle/heel" with the toe pointed |

**Common mistakes**:

- Across shoulder marked too far in: sleeves set too high and pull. Or too far out, to fake a
  dropped shoulder.
- Full length front shorter than back: the shoulder point at the neck is too far forward.
- Center length is always shorter than full length.
- Shoulder slope is normally within 1/2 inch of full length.
- Across chest too far in: the sleeve cap cuts into the body and you can't raise your arms.
- Side length too long: an error, or a side seam angling away from the waist. Cap height plus
  side length can't exceed full length.
- Front abdomen is almost never smaller than the back; if it is, move the side seam.
- Crotch length front shouldn't be more than back (except in pregnancy).
- Inseam is often taken too short.

## Fit test garments

A **fit test garment**, or **sloper**, is drafted with almost no ease, to check your
measurements before you make real clothes. **Size > Fit Test Patterns** offers:

| Choice | What it is |
|---|---|
| Casual Blouse | relaxed, hip length, one side bust dart, no waist darts, centre front seam. Start here |
| Pants Garment | slim pants to the waist, front and back, no options |
| Torso Garment | close fitted shirt with waist darts, to the hips |
| Bodice Garment | fitted blouse to the waist; "skin tight" |

**Click here** in the window gives overview directions, **Help** the directions for the garment
chosen. A men's set gets the same four buttons (the program has a separate men's pants sloper,
*program files*).

The drawing for a casual blouse is labelled "Casual Blouse Sloper". After you leave the print
screen it is called "#11 Blouse", and then **Options > Pattern Settings** and **Options
Summary** still apply to it.

### Sewing and adjusting it

Use a firm woven fabric cut on grain. Print each piece at 25% first and keep it, then at full
size. Transfer darts, the waist line and the bust point. Leave the centre front seam open to pin
closed, and trim the seam allowance off the front and back neck so you can see where your neck
is. The casual blouse has its hem allowances already removed.

For the blouse: stitch the side darts towards the point, join the shoulders, set the sleeves
(one notch in front, two behind, ease only between notches and shoulder), join the sides.

For the pants: sew the darts, the centre back seam, the centre front seam from 7-8 inches below
the waist down, the outer seams, then the inseam from the hem up, easing the 1/2 inch longer
front into the top 5-6 inches.

Then check:

| Look at | If wrong, change |
|---|---|
| shoulder seam ends on the shoulder point (no more than 1/2 inch beyond). **Correct this first** | across shoulder front and back |
| shoulder slope | full length and shoulder slope |
| neck at the base of the neck, front and back | center length front and back |
| side seam hangs straight | the bust, waist and hip front and back values: take from one side and give to the other |
| dart points short of the fullest part, at the right height | bust depth; angled waist darts mean bust span is off |
| waist and length | waist and hip levels |
| wrinkles (too much fabric; they point at the problem) | pin out, measure, subtract |
| puckers (too tight; they start at the problem) | slash across, measure the gap, add |
| pants: crotch and overall length | crotch lengths and extensions, floor to waist, inseam |

A difference of 1/4 to 3/8 inch between front and back at the bottom of the side seam is normal.
After changing the chart, Save, Done, print the 25% pieces again and lay them over the old ones.

## Catalog menu

**Catalog > Women's, Men's, Girl's** or **Boy's** opens **Select Garment Type**. Each choice
drafts at once and opens the next list to the right. The default is shaded; greyed choices
don't go with what you've picked; a red X closes a list.

**The lists disappear a few seconds after the pointer leaves them.** Press **Revise** in the
left panel to get them all back.

The left panel reads "Preview Group #112" while lists remain and "Preview Pattern #112123" when
the last is chosen, followed by the full name.

### Women's

| Garment type | Lists, in order |
|---|---|
| Blouses | Style Line, Neck Type, Sleeve Type, Finish |
| Skirts | Style Line, Skirt Shape, Waist Level, Hemline |
| Pants | Fit Type, Style Line, Leg Shaping, Waist Level |
| Dresses | Style Line, Neck Type, Sleeve Type, Skirt Shape, Hemline |
| Waisted Dresses | Style Line, Neck Type, Sleeve Type, Waist Level, Skirt Shape, Hemline |
| Jumpers | Style Line, Skirt Shape, Hemline |
| Waisted Jumpers | Style Line, Skirt Shape, Hemline, Waist Level |
| Outerwear | Type, Style Line, Closure, Neck Type, Sleeve Type |

The choices (default first marked with *):

- **Blouse and dress style lines**: Knit, Darted*, Undarted, Shoulder Princess, Armhole
  Princess, Side Panel, Pleated, Yoked; blouses also Empire Waist. Waisted dresses and waisted
  jumpers have only Knit, Darted*, Undarted, Shoulder Princess, Armhole Princess.
- **Neck types**: Standard, Casual, High, Wide, Bare Shoulder, Halter, Wrap or Surplice, Shawl
  or Lapel, Asymmetric, Cowl, Tank.
- **Sleeve types**: Sleeveless, Set-In, Raglan, Built-In, Two-Piece, Billowy, Flaring.
- **Blouse finish**: Flat, Slanted, Vee, Hanky, Raised Center, Raised Hanky, Weskit Hemline,
  Cropped.
- **Hemlines** (skirts, dresses, jumpers): Flat, Slanted, Vee, Hanky, Raised Center, Raised
  Hanky.
- **Skirt style lines**: Drawstring or Elastic, Fitted Waist*, Pleated, Gored, Wrap, Yoked.
- **Skirt shapes**: Straight, A-Line, Flared, Pegged, Slinky, Trumpet, Gathered, Tiered,
  Circle. Dresses have the first six, Jumpers the first four, Waisted Jumpers Straight, A-Line,
  Flared, Gathered, Tiered, Circle.
- **Waist level** (skirts, pants): High, Natural, Low-Rise, Hip-Hugger. (Waisted dresses and
  jumpers): Empire, High, Natural*, Drop, Vee.
- **Pants fit type**: Stretch-To-Fit, Slim Fit*, Dress Fit, Unfitted, One-Seam, Culottes.
  **Style line**: Drawstring or Elastic, Darted Waist*, Pleated, Princess Line, Yoke. **Leg**:
  Standard*, Flared, Bell Bottoms, Tapered, Boot Cut Hem.
- **Outerwear type**: Cropped Jacket, Indoor Jacket*, Outdoor Jacket, Coat, Vest, Tunic.
  **Style line**: Fitted*, Unfitted, Shoulder Princess, Armhole Princess, Side Panel, Yoked
  (Coat: only Unfitted*, Side Panel, Yoked). **Closure**: Wrap, Double Breasted, Single
  Breasted*, Center Closure, Open Front. **Neck**: Lapel or Shawl, Standard, Casual, Wide (the
  last three are greyed with a Wrap closure). **Sleeve**: Two-Piece, Set-In*, Raglan,
  Built-In. A vest has no sleeve list.

### Men's

Garment types: **Shirts, Pants, Outerwear**.

- Shirts: Style Line (Knit, Tapered*, Classic, Shoulder Panel, Armhole Panel, Side Panel,
  Yoked), Neck Type (Standard, Casual, High, Wide, Shawl or Lapel, Tank), Sleeve Type
  (Sleeveless, Set-In, Raglan, Two-Piece, Flaring).
- Pants: Fit Type (Stretch-To-Fit, Slim Fit*, Dress Fit, Unfitted, One-Seam), Style Line
  (Drawstring or Elastic, Darted Waist*, Pleated, Front Seam, Yoke), Leg (Standard, Flared, Bell
  Bottoms, Tapered, Boot Cut Hem), Waist Level (High, Natural, Low-Rise, Hip-Hugger).
- Outerwear: Type (Short Jacket, Indoor Jacket, Outdoor Jacket, Coat, Vest, Tunic), Style Line
  (Fitted, Unfitted, Shoulder Panel, Armhole Panel, Side Panel, Yoked), Closure (Double
  Breasted, Single Breasted, Center Closure, Open Front), Neck (Lapel or Shawl, Standard,
  Casual, Wide; Casual is greyed with Double Breasted), Sleeve (Two-Piece, Set-In, Raglan).

### Girl's and Boy's

Girl's has the same garment types as Women's, under a red note: "The patterns in this category
are being released soon, but are not available today." The lists still work and draft previews.
Girl's blouses offer Style Line, Neck Type (no Cowl, Tank, Asymmetric or Shawl) and Sleeve
Type (Sleeveless, Set-In, Raglan). Girl's skirts have Style Line, Skirt Shape (Straight, A-Line,
Flared, Gathered, Tiered, Circle) and Waist Level.

Boy's has Shirts, Pants and Outerwear; the shirt lists are like the men's.

### Not in the demo's lists

The program's pages also name Jumpsuits, Lingerie, Loungewear, Activewear, Tailored Jacket and
Tailored Coat, which the demo doesn't offer.

### Pattern numbers

The number is the path through the lists: first digit the body (1 Women's, 2 Men's, 3 Girl's,
4 Boy's), second the garment type (1 blouse or shirt, 2 skirt, 3 pants, 4 dress, 5 waisted
dress, 6 jumper, 7 waisted jumper, b outerwear), then one digit or letter for each list in
order. So `112123` is Women's Blouse, Darted, Standard Neckline, Set-In Sleeve, Vee Hemline.

Some examples:

| Number | Garment |
|---|---|
| `122113` | Women's Fitted Waist Skirt, straight, high waist, vee hemline |
| `132323` | Women's Slim Fit Pants, pleated, flared leg, low-rise |
| `1421221` | Women's Darted Dress, standard neck, set-in sleeve, A-line, flat hemline |
| `15212322` | Women's Darted Waisted Dress, natural waist, A-line, slanted hemline |
| `1b21111` | Women's Fitted Indoor Jacket, wrap, lapel or shawl neck, two-piece sleeves |
| `21212` | Men's Tapered Shirt, standard neck, set-in sleeve |
| `232111` | Men's Slim Fit Pants, drawstring or elastic, standard leg, high waist |
| `41212` | Boy's Tapered Shirt, standard neck, set-in sleeve |

Skirts and pants carry the note "TIP: Abd and Hip ease may not be sufficient for your spread
ease needs when seated. Please adjust as needed."

## Search box

The green words **Search by Number** are a button: each click steps Number, Name, Description.
The arrow beside them lists the three. Click in the box, type, and press Enter or **Go**.

- **By number**: type a pattern number (a `#` in front is allowed, *program files*). This is
  also the way to get a garment back as first drafted after changing its options.
- **By name or description**: the program has a list of words, in `MPDAlias.txt`. An unknown
  word does nothing and gives no message.

**Ordinary garment words are unreliable.** `dress` drafts a darted **blouse**, and so does
`waisted dress`; `dresses`, `pants` and `coat` draft a **skirt**. `skirt` and `flared skirt` do
give skirts. Always read the name in the left panel, or use the Catalog menu.

The words in the alias file work better: `jeans` gives pants with a yoke, `shirtwaist` a waisted
dress, `hoodie` a hooded blouse and `culottes` culottes. The whole list, with the kind of garment
the file gives each word:

| Gives | Words |
|---|---|
| blouses and tops | big, rugby, scrubs, camp, shell, tube, peasant, baseball, pajamatop, sweatshirt, hoodie, workout, henley, polo, bolero, tank |
| skirts | denim, 16gore |
| pants | jeans, capris, semi, cargo, gaucho, leggings, pajama, pajamas, painter's, painters, jazz, fitted, unfitted, dance, culottes, palazzo |
| dresses | shift, sheath, slip, slip2, caftan, tent |
| waisted dresses | shirtwaist, retro |
| a change to the garment on screen | wraparound |

## Looking at the pattern

### Piece tabs

**Show All Pieces** shows everything. A single tab shows that piece alone, enlarged to fill the
window, with more on it: measurement lines and their names, neck depth and width, grain arrows,
piece title, fit type, and the program's name and version. Waisted garments have **Top Front**
and **Top Back** too; jackets add **Linings**.

- **Sleeve** lists sleeve cap height and width, resulting cap ease, front and back armhole and
  sleeve cap lengths, armhole depths, hand circumference and bottom width.
- **Collar** shows collar, under collar (grain on bias) and interfacing, each "Align pin with
  shoulder line." **Facings** shows the front facing and neck facings.
- **Extras** shows pockets, belt and so on, or "No extras selected."

### Toolbar

| Control | Choices |
|---|---|
| **Printer** | opens the [print screen](#printing). It carries a red X in the demo, even on fit test garments, where it works |
| **Scale** (magnifier) | Fit to screen (Auto), Show 25%, Show 50%, Show 100%. At 50% and 100% the drawing runs off the window; turn on scroll bars in Settings |
| **Grid** | Grid Off, Grid On. 1 inch squares (2 cm in metric, *manual*) |
| **Measurements** (ruler) | Measurements Off; Reference Lines Only (the body lines, named); Lines and Values (with figures such as `Front Bust 20.38" + 0.542" of ease`). Cyan dashed lines are your measurements, violet lines are measurement plus ease |
| **Reference pattern** (icon letter Off, S, F, Z) | Reference Off; Sloper w/no adjustments; Foundation Pattern; Pattern with zero ease. Drawn in red over the pattern, to compare ease |
| **View side** | Right side, Left side, Both sides. For uneven hems (slanted, for instance) the program switches to Both by itself |

The manual also mentions typing any scale into the scale window and pressing Enter.

### The model panel

Under the picture: **Change the Face** (three heads), **Change the Body** (widens the figure in
steps), **Revise** (brings back the catalog lists), **Solid Color - no fabric** (steps through
ten colours) and **Use a different fabric** (from `MyFabrics`). With the update install some
model pictures are missing. Customers also had a **Buy this pattern...** button.

## Options menu

The entries that don't suit the garment are greyed. Each dialog opens over the drawing, which
moves down below it. **A change takes effect at once**; **Show It** redraws, **Defaults** (see
below) resets, **Done** closes. **Advanced >>** adds number boxes, and the program remembers
whether you had it open. In the depth and width boxes, 0 means the program's own value.

Changing an option on the opening shirt turns it into "#11 Blouse".

### What is available when

| Garment | Greyed or missing |
|---|---|
| the opening Fitted Shirt | nothing |
| fit test garments | all but Pattern Settings and Options Summary |
| catalog blouse, such as 112123 | Yoke; no Princess Line |
| bare shoulder blouse | Sleeve, Yoke |
| skirt | Sleeve, Neckline, Yoke; no Princess Line |
| pants with a yoke | Sleeve, Neckline; no Princess Line |
| waisted dress | Princess Line, Yoke |
| wrap jacket | Shaping and Finish, Yoke |
| men's shirt | Darts and Pleats, Yoke |
| men's elastic pants | Sleeve, Neckline, Darts and Pleats, Yoke |

### Pattern Settings

"General Pattern Settings": **Seam Allowance, Center Seam Allowance, Hem Width, Sleeve Hem,
Placket Width, Facings Width, Width of Casings**. Skirts have no Sleeve Hem; pants have only
Seam Allowance, Width of Casings and Hem Width. The casual blouse sloper
starts at 5/8, 0, 5/8, 5/8, 1 1/4, 2, 1.

### Length

Choose a length, and optionally **Added length (+ or - 5")** (12 cm in metric). More than that:
"Added length to this pattern must be limited to plus or minus 5 inches."

| Garment | Lengths |
|---|---|
| blouse, shirt | Hip, Ab + 2 inches, Ab, Waist |
| skirt (and dresses, jumpers) | Floor, Ankle, Ballerina, Midi, Knee, Mini, Micro-mini, Use Floor To Hem Amount (type it in **From Floor To Hem**) |
| pants | full, crop, capri, toreador, pedal pusher, knee, bermuda, jamaica, shorts, shorty shorts, Use Floor To Hem Amount |
| indoor jacket | Three-Quarter, Inseam, Hip, Ab + 2 inches |
| coat, tunic | Floor, Ankle, Calf, Knee, Above Knee, Mid-Thigh |: cropped blouses offer High Waist, Crop-Top and Empire Waist; vests Hip, Ab + 2
inches, Ab, Waist, Toreador.

### Sleeve

Four columns: type, length, cuff, **Adjust Sleeve Shape**.

| Sleeve family (chosen in the Catalog) | Types |
|---|---|
| Set-In | Straight, Darted, Gathered, Shirtmaker |
| Raglan | one |
| Built-In | Dolman, Kimono, Batwing |
| Two-Piece | one; full length only |
| Billowy | Lantern, Bishop, Full |
| Flaring | Bell, Circle |

- **Lengths**: No sleeve, Cap (set-in only), Short, Elbow, 3/4, Full, with **Length Adjust**.
  Built-in sleeves have Elbow, 3/4 and Full only. Billowy, raglan and flaring have no Cap.
- **Cuffs**: Hem, Standard Square, Elastic, French Square, French Pointed, Ribbed, with **Cuff
  Width** (2) and **Button Overlap**. Elastic replaces these with **Casing Size** (1) and draws
  casing lines in place of a cuff piece. Choosing a shorter length puts the cuff back to Hem.
  Built-in sleeves have no cuffs.
- **Shape**: Cap Ease, Bicep Ease, Bottom Width, Hem Width, Vent Height. Built-in sleeves have
  none.

A bare-shoulder neckline gets no sleeve, whatever sleeve was chosen in the Catalog.

### Neckline and Collar

The dialog is headed by the neck family picked in the Catalog. You can change within a family,
not from one family to another (go back to the Catalog for that, *manual*).

| Family | Choices |
|---|---|
| Standard | Jewel, Vee, Square, Scoop, Sweetheart, Inverted Sweetheart (men: the first four) |
| Casual | Crew, Polo, Golf, Henley |
| High | Turtleneck, Rounded Mandarin, Square Mandarin |
| Wide | Boat, Ballerina, Bateau, Shoulder Straps |
| Bare Shoulder | Shoulderless, Spaghetti Strap, Bare Left, Bare Right |
| Lapel or Shawl (jacket) | No Shawl, Shawl Collar; on other garments Shawl, High Lapel, Low Lapel |
| Halter | Fastened, Tie, Scoop, Necklace Halter |
| Wrap or Surplice | Wrap, Wrap with shawl, Surplice |
| Asymmetric | Square-Bare, Scoop-Bare, Swoop-Bare |
| Cowl, Tank | one each |

**Collars** (Standard and Wide necks): No Collar, Straight Collar with Stand, Basic Collar,
Peter Pan Collar, Square Mandarin, Rounded Mandarin.

**Boxes** depend on the neck and collar: Neck Opening Width, Front Neck Depth, Back Neck Depth,
Back and Front Collar Width, Front Collar Depth, Total Collar Length, Collar Stand Width; for
high necks Neck Height; for shoulderless Front Neck Rise; for jackets Wrap Extension and Wrap
Depth. Typing 3 in Front Neck Depth and pressing Enter makes a vee neck shallower. Negative
values are refused.

A Vee neck replaces the collar stand with under collar and interfacing pieces. A Henley adds
placket pieces, and casual necks have a "Neck Band".

### Closure / Waist Treatment

**Tops** ("Closure Selection"):

- Full closures: No Closure, Full Front Button, Full Back Button, Full Front Zipper, Full Back
  Zipper, Full Side Zipper.
- Short closures: Short Front Zipper, Short Back Zipper, Short Front button placket, Short Back
  button placket. Jackets have only the full ones.
- Advanced: Placket Width (3/4), Placket Height (5), Band Width (1).

**Waisted dresses** add Skirt Closure Options: No Skirt Closure, Front or Back Skirt Button,
Front or Back Skirt Zipper.

**Skirts**: No Closure, Full Front or Back Button, Full Front, Back or Side Zipper, **Detached
Skirt Fly**; front waist: fitted (no darts), one dart, two darts; back waist: one or two darts;
**Waistband** tick (adds a waistband piece). Advanced: Fly Width, Fly Height, **Waist Level
Adjust** (-2 to 2 inches, plus is lower), Placket Width and Height, Band Width.

**Pants**: No Fly, Detached Fly, Attached Fly (adds a fly facing and extension); front waist as
for skirts; Waistband. Elastic styles have Front Elastic or Drawstring, Back Elastic or
Drawstring, and **Center Back Dart Width**.

### Darts and Pleats

**Tops**: front waist darts (None, One, Two); side bust dart (Side Dart, Elegant Dart, French
Dart - mid, French Dart - low); back waist darts (None, One, Two); **Shoulder Dart** and
**Center Seam Dart** ticks. Advanced: Front and Back Dart Width (all combined).

**Skirts**: Front Elastic, Front Fitted, One or Two Front Darts; Back Elastic, One or Two Back
Darts; the same Advanced widths.: pleated styles offer one short or long pleat with a dart, or two short or long
pleats; princess styles "No princess line" or a princess line.

### Princess Line

Front: **Shoulder to hem** or **Faux Princess line**. Back: the same. Shoulder to hem splits the
piece into centre and side panels, with the side panel's waist dart marked "Optional dart".
Armhole princess garments offer "Armhole to hem". There is no "none" choice.

### Fit or Ease

- **Standard Fit** or **Semi-Fitted**, and a grid to add **+1%, +2% or +3%** to Bust (men:
  Chest), Ab, Hip and Bicep. Skirts and pants add an **Ab Averaging** tick. Changing Standard or
  Semi-Fitted clears the percentages.
- **Jackets**: Wear Over Silk / Nothing, Wear Over Long Sleeves, Semi-Fitted.
- **Knits** have a percentage of knit stretch.
- **Advanced**: Bust, Waist, Ab, Hip, Sleeve Cap and Bicep Ease; Shoulder Pads and Pad
  Thickness; jackets a Linings tick; pants Crotch Length, Crotch Rise and Inseam Ease.

For example, on a 37 inch bust blouse Bust Ease is 2 3/16 inches; +3% makes it 3 3/16. The
piece label changes to "Semi-Fitted Pattern" when you pick Semi-Fitted.

### Shaping and Finish

- **Hemline Shaping**: Flat Hemline, Curved In Front Only, Curved in Front & Back; blouses also
  Curved to closure, Shirt Tail, Ribbing.
- **Pants cuffs**: Hem, Cuffs, Elastic, Hem Band, with Cuff Height.
- **Added length at center for the curve**, and **Skirt Flare Angle** on flared and A-line
  skirts.
-: tiered skirts 2, 3 or 4 tiers; gored skirts 6 or 8 gores; circle skirts
  half, three quarter or full circle, with one or two seams; jackets drawstring or elastic
  hems; vest points; lining pieces.

### Yoke

A **Front** and a **Back** column. Pointing at a choice shows a small picture of it.

- Tops: No Yoke, Mid-Armscye Yoke, Chevron, Scoop, Western, Straight Western.
- Pants and skirts: No Yoke, Parallel to waist line, Curve down to center, Curve to center
  point, Straight to center point, Straight to point, Curve outwards to point, Curve inwards to
  point. A skirt yoke must be at least as deep as your abdomen depth.

To remove a yoke, choose **No Yoke** in both columns.

### Vents and Inserts

Type of insert: **None, Double Inverted Box Pleat, Kick Pleat, Vent**. "How high should it
come?": From Hem (use Height), or on skirts, pants, dresses and coats Near Knee, Near Inseam or
Near Hip level. **Width** and **Height** of insert. Tick where: front Center Seam, One Third,
Side Seam, Gore Seam, Princess Seam; back Center Seam, One Third, Gore Seam, Princess Seam. A
vent with nothing ticked goes at the centre back; ticking Back Center Seam on a skirt adds a
"Vent Facing" piece.

### Extras

"Extra Pattern Pieces". Lists depend on the garment:

| List | Entries |
|---|---|
| chest or patch pocket | Square, Chevron or Rounded patch pocket, Welt pocket, Kangaroo patch pocket |
| pocket flap (chest, waist) | Square, Chevron, Rounded flap |
| waist pocket | Square, Chevron, Rounded, curved entry, slanted entry, Cargo Pocket, Welt pocket |
| front pocket (skirts, pants) | curved or slanted entry, inseam pocket, inserted pockets |
| hood (tops) | Pixie Hood, Crown Dart Hood, Rounded Hood |
| belt | Decorative (back only), Full belt with square, slanted or chevron tip, Wrap Ties, Tie, Waist band |

Ticks: Inseam Pocket, Belt Loops, Waistband, Skirt Fly and so on. Advanced sets pocket, entry,
cargo pocket, belt and fly sizes, and the **Overhead Measure** for hoods (30).

### Options Summary

Shows the garment, its number and the date, a **Comments** box, **Print Summary**, and a table
"Summary of Modified Values" with Feature, Original and New. A `:` typed in the comments becomes
`;`.

**The hood names in the summary are wrong**: Pixie Hood is listed as "Pointed Hood" and Crown
Dart Hood as "Rounded Hood".

### The Defaults button

**Defaults** sets the dialog's standard values, which are often not what the garment had:

| Dialog | What Defaults does |
|---|---|
| Pattern Settings | standard values 5/8, 0, 1, 1, 3/4, 2, 1 (on the blouse sloper) |
| Sleeve | full length with a **Standard Square cuff** |
| Closure | **No Closure**, even if the blouse had a button front |
| Darts and Pleats | on the opening shirt, removes the waist darts and **the front half of the dialog vanishes** and stays gone |
| Princess Line | switches princess seams **on**, front and back |
| Yoke | **Mid-Armscye Yoke**, front and back |

To get a garment back as it was drafted, type its number into the search box again (this also
brings back the missing half of the Darts dialog).

## Printing

In the demo only the **fit test garments** print.

### The print screen

**File > Print...** or the printer button opens **Ready To Print**. The drawing shows one piece
with its print labels and dimensions, and the panel shows a grid of the pages it needs (columns
A, B..., rows 1, 2...).

- **Left click** a square to look at that page. **Right click** to select it. **Blue** pages
  will print.
- **Print Selected Page(s)** (greyed until something is selected) opens the Windows Print box.
  It prints the selected pages of **this piece only**.
- **Select All**, **Clear All**.
- **Next Pattern Piece**: for the blouse, Front Left, Back Left, Sleeve.
- **Sewing Instructions**: the article on making the garment.
- **Done Printing** goes back.

The printing scale is the toolbar's scale control: **25%** (the usual choice on entry), 50% or
100%. When a piece needs more than one page, none is selected to start with. A casual blouse
sleeve at 100% is 3 pages by 3.

### On the paper

Pattern lines, darts and grain line in colour; the set name; piece and garment name; "Total
fabric width" and "height"; neckline; "Scale = 25%"; "Using My Pattern Designer Demo build
1.05"; and the date and time. Sleeve pages also give cap height, width and ease, armhole and cap
lengths, hand, bicep and bottom measurements. Full-size pages carry numbered match circles and
a page label such as "Page A1".

Some things that look odd are the program's own: the sleeve is labelled "Back Left / Sleeve",
the torso sloper is called "Micromini length", and it has a long red line running from the side
dart past the hem.

### Page Setup and joining pages

- Page Setup must match what your printer can really print; use decimal margins. Missing side
  match marks: increase the side margins. Missing bottom edges (common on pants): increase top
  and bottom margins.
- Join sheets left to right, then row by row. Match the targets on the sides (3 inches apart);
  top and bottom lines butt together. Trimming the bottom of each sheet at the line helps.
- For banner or fanfold paper, tick Print by columns, set the printer to fanfold, and set top
  and bottom margins to 0.

### No printer?

A Windows PostScript printer driver set to the port **FILE:** (Windows 98 includes, for
example, "Apple Color LW 12/660 PS") writes each print job to a PostScript file with the pattern
as line segments, which can be turned into PDF on another computer. To find real size from such
a file, divide by the print scale. Save it on the hard disk.

## Fabric Layout

**File > Fabric Layout** works out how much fabric the pieces need. Its first box:

- **Show current pattern**: adds the pattern on screen to the layout tool.
- **Lock current pattern**: keeps it while you show another, to lay out several together.
- **Clear all patterns**: removes locked ones.
- **Done**.

Show opens the **Yardage Calculator**:

- **Bolt Width** (45 inches at first) and **Update**.
- **Calculate Shortest Length**, giving inches and yards.
- **Fold Options**: Flat or Folded. **Constraints**: Nap, Bias.
- **Grid**: None, Stripes, Plaid, Pattern, Border, 2 Borders, with Width and Height of the repeat
  and **Update**.
- **Rotate** (45 degrees each click), **Copy**, **Flip**, **Delete**, **Zoom In**, **Zoom Out**,
  **Print**, **Exit**.

Click a piece to select it (red). Drag it to move it. Enter stripe or plaid repeats
and press Update before arranging pieces. For example, the opening shirt folded on 45
inch fabric takes 46.33 inches (1.287 yards). Print here gives a picture of the layout (a
bitmap), not a pattern.

## Preview MPD-Pro

**File > Preview MPD-Pro** shows what the Pro version added: the start box reads "My Pattern
Designer Pro Preview", the Size menu gets [Complete Chart](#complete-chart-pro), and the File
menu gets **End Preview**.

The program's pages hold many more Pro choices that the demo's dialogs don't show: more
necklines (Peasant, Sailor, Funnel, Wingtip Mandarin, Wide Vee, Cami, Lariat, Gathered Halter,
Short and High Wrap, wing collars, Racer, T-Back and others), back necklines, extra yoke and
dart settings, trains and hem point heights.

## Help menu

| Entry | What it does |
|---|---|
| **User Manual** | opens `help\MPD.pdf`; you need a PDF reader |
| **Directions and Articles** | directions for the current pattern with links, a list **Select an Article to View**, **GoBack**, **Print**, **Done** |
| **View Intro Demo** | the tutorial movie, then Settings. It looks for `help\Demo.exe`, which the update doesn't include |
| **Web Site** | www.MyPatternDesigner.com |
| **Discussion Board** | LivingsoftNW.groupee.net |
| **Help Central**, **Sewing Links** | pages on the maker's site |
| **Problem Report** | a form (name, e-mail, description; Send, Clear, Cancel) |
| **What Do I Own?** | the patterns you have bought; empty in the demo |
| **About** | version and credits |

The web entries first say "This option requires an active Internet connection. Continue?". The
addresses date from 2006.

The articles are a good sewing book in themselves: glossaries (fabric, technical, sewing terms,
tools); preparing and laying out fabric; what a test garment is and how to make each one; and
about sixty techniques, among them action pleats, belt loops, buttonholes, cargo, patch, welt,
inseam, inserted and princess pockets, collars (mandarin, Peter Pan, turtleneck and others), cowl
neckline, cuffs and vents, shoulder pads, darts, casings and elastic waists, godets, hems,
henley and polo necklines, interfacing, knits, lantern, raglan and two-piece sleeves, linings,
pleats, pressing, princess lines, ribbing, seam finishes, plackets, side panels, tiered skirts,
waistbands, yokes, and invisible, exposed, centred and fly zippers.

## Files

With the program started from `Catalog.htm`, these are on the Windows desktop:

| File or folder | What it is |
|---|---|
| `MyMeasurements\*.mea` | your saved measurement sets |
| `MPDMeasurements.mea` | the current set, reloaded at the next start |
| `MPDSettings.txt` | settings, as `key=value` lines |
| `MyPatterns\` | pattern files; the demo reads the fit test ones |
| `MyFabrics\` | fabric pictures |
| `MPDAlias.txt` | search words |

**`.mea`** is one line of plain text: `Records=`, then the set name and about a hundred numbers
separated by colons, ending in a run of colons. The measurements are **always in inches**, even
when saved while showing centimetres; the date (such as `January 15 of 2007`) is one of the
fields.

**`MPDSettings.txt`** has keys such as `metric` (1 inches, 2.54 centimetres), `Decimal`,
`BWFlag`, `darkSeams`, `noSeamAllowances`, `printByCols`, `longNames`, `Grid`, `Sloper`,
`refLines`, `LeftRight`, `DPI` and `Root` (the Dress Shop folder).

**`.pat`** ("Saved Pattern File") is one line of text starting `Pattern=` with several hundred
colon-separated design choices. It holds no drawing: the program drafts the pieces again from it
and the current measurements. The update's `mypatterns` folder has 95 of them. The demo can't
open or save patterns from its menus.

The program's "pattern" output is paper (or a print file). It has no drawing export.

## Traps and messages

| What happens | What to do |
|---|---|
| `Catalog.htm` opens as a blank page with a script warning | the drafting component isn't registered, as when the folder was only copied from another computer: install with the update |
| Fit test buttons do nothing | copy `mypatterns` to the desktop as `MyPatterns` |
| Menus cut off | use Internet Explorer 6 |
| File > Quit does nothing | close the window |
| Measurement file suddenly double length | you pressed Import Measurements without Dress Shop |
| Set has a new name after saving | the file name in the Save box became the name |
| Set renamed "... with adjustments" | you changed a Wizard value |
| "Before you can print, you need to install a printer." | add a printer in Windows |
| "Printing is not enabled for garments you are previewing." | the demo prints only fit test garments |
| Catalog lists vanish | press Revise |
| A search gives the wrong garment | use the Catalog or a number |
| An option dialog's Defaults changed the garment | type the pattern number into Search again |
| "Bad entry. ..." | plain numbers or fractions, no commas or feet marks |
| The drawing stops redrawing after a long session with much printing; "not enough system resources" | restart Windows (a Windows 98 limit) |

## Versions

The demo is the same program the maker sold; activation unlocked what a customer owned. There were Standard and Pro versions: 30 patterns came with Standard, 60
with Pro, and more could be bought.

The maker's change notes for **1.05**: the Fall and Winter 2006 collection; a low-rise waist
level for skirts and pants, the old "Low Waisted" becoming "Hip-Hugger"; fixes to jackets,
tulip skirts and default yoke gathers. **1.04** added sewing instructions for all patterns,
men's outerwear, yoked skirts, three hood types and many fixes. Measurement and pattern files
from other versions aren't covered here.
