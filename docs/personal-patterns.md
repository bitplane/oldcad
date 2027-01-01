# Using Personal Patterns 4 Deluxe (Water Fountain Software, Windows, 1999)

[![A pattern piece for a potter's blouse](pictures/personal-patterns.png)](https://youtu.be/bqVYsm2z4y4)

Personal Patterns makes full-size sewing patterns from one person's body measurements. You
type in the measurements, or load a standard size and change what differs, pick a style from
lists (collar, sleeve, darts, pockets and so on), look at the pieces on screen, and print
them on ordinary sheets that you tape together. It is by Water Fountain Software, Inc., of
New York.

This page is mainly about **Personal Patterns 4 Deluxe** (About box: "Copyright 1999 ...
R3 112599"). It also covers the three related programs:

| Program | For | Windows | Saves measurements as |
|---|---|---|---|
| [Personal Patterns 4 Deluxe](#the-main-window) | women's blouses, tops, pants, skirt slopers; men's shirts; a drawing window | 32-bit | `.mes` (and drawings as `.ptn`) |
| [Personal Patterns 4](#personal-patterns-4-without-deluxe) | the same without the drawing window | 32-bit | `.mes` |
| [Personal Patterns Jackets and Suits](#personal-patterns-jackets-and-suits) | women's jackets, skirts, trousers | 16-bit (Windows 3.1) | `.wfs`, `.txt` |
| [Personal Patterns for Children 2.0](#personal-patterns-for-children-20) | children's dresses, shirts, pants, skirts | 16-bit (Windows 3.1) | `.chl` |

This page describes the free demo versions. Where something belongs only to the full, paid
program, it says "in the full program".

There's a [film of drawing a potter's work blouse](https://youtu.be/bqVYsm2z4y4) in it.

## Read this first

- **Type numbers as decimals.** The boxes take digits, a point and a minus sign. Spaces,
  "/" and letters are dropped, so `18 3/4` turns into `1834`. Type `18.75`. Nothing checks
  the size of a number when you press OK.
- **Widths and waists on the bodice are half-way round**: side seam to side seam, across the
  front or across the back. Hip, biceps, elbow, wrist, neck (children) and the children's
  chest and waist are all the way round.
- **The program looks for its Help and settings in the last folder a file box showed.**
  After you load or save somewhere else, Help says `Cannot find 'pp4.hlp'`, and Preferences
  reads and writes a `pp4.cfg` in that other folder, which is not used at the next start.
  Restart the program to get back to its own folder, and set Preferences before you open
  any file.
- **The Deluxe demo saves drawings but cannot open them again.** Its File menu is greyed.
- **Rotate turns the opposite way to what the screen says.** Drag down for clockwise, up for
  counter-clockwise.
- **Changing the units from the menu doesn't change Preferences.** Preferences still shows
  Inches, and pressing its OK switches you back.
- **In the Children's program, don't answer Yes to Print Bias Binding.** It can freeze.

## Getting it

The maker's free demos are kept by the Internet Archive's Wayback Machine, from
`personalpatterns.com`:

| File | Program |
|---|---|
| [PP4DelDemo.exe](https://web.archive.org/web/20011108182135id_/http://www.personalpatterns.com:80/PP4DelDemo.exe) | Personal Patterns 4 Deluxe demo |
| [PP4Demo.exe](https://web.archive.org/web/20010816162210id_/http://www.personalpatterns.com:80/pub/PP4Demo.exe) | Personal Patterns 4 demo |
| [Jktdemo.exe](https://web.archive.org/web/20010816160423id_/http://www.personalpatterns.com:80/Jktdemo.exe) | Jackets and Suits demo |
| [Chlddemo.exe](https://web.archive.org/web/20010816161532id_/http://www.personalpatterns.com:80/pub/Chlddemo.exe) | Children 2.0 demo |

## Running it today

### Version 4 (32-bit)

Both version 4 demos run under Wine 11.

1. Run `PP4DelDemo.exe` (or `PP4Demo.exe`) and answer **Yes**. The setup wizard can take a
   minute or two to appear.
2. Press **Next** through it. At the end, if it offers to restart, choose No and press
   **Finish**.
3. The Deluxe goes to `PersonalPatterns\Personal Patterns 4 Deluxe Demo` and the other to
   `Water Fountain Software Inc\Personal Patterns 4 Demo`, both under `C:\Program Files`
   (`Program Files (x86)` in a 64-bit Wine setup).
4. Start `PP4 Deluxe Demo.exe` or `Personal Patterns 4 Demo.exe` **with its own folder as the
   current folder**, or it won't find its Help and settings.

Printing needs a printer installed in Windows. If a new paper size or orientation from
Print Setup is ignored under Wine, open Print Setup again and press OK a second time. With a
printer that writes to a file, the box asking for the file name can hide behind the pattern
window.

### Jackets and Children (16-bit)

These need 16-bit Windows: a real Windows 3.1 machine, or Windows 3.1 installed in an
emulator such as DOSBox-X (`machine=svga_s3`, 32 MB of memory and an 800 x 600 screen are
enough). 64-bit Windows cannot run them.

1. In Windows 3.1, run `jktdemo.exe` or `chlddemo.exe` (File > Run in Program Manager) and
   accept what it offers. Jackets goes to `C:\JACKETW`, Children to
   `C:\PROGRAMF\WATERFOU\PERSONAL`.
2. The Children's program also needs `CTL3DV2.DLL` and `BWCC.DLL` in `WINDOWS\SYSTEM`. Add
   them if it won't start. Many Windows 3.1 programs install them.
3. To catch print-outs as files, add a PostScript printer (for example Apple LaserWriter II
   NT) on the `FILE:` port.

Never press Alt+F4 or Alt+Space in an emulator window if your desktop uses those keys: they
may close the emulator.

## What the demos restrict

| Demo | What it says, and what that means |
|---|---|
| Version 4 Deluxe | Only the semi-fitted blouse front, the basic pant front and the basic sloper front bodice print. Shirts can't be printed. The drawing window's **File menu** and **Print** buttons are greyed, so a drawing can be saved (on closing) but not opened, exported or printed |
| Version 4 | The same three pieces print |
| Jackets and Suits | "functional in all ways except that printing is disabled": no pattern prints and no DXF. Measurements and the blank form do print |
| Children 2.0 | "completely functional except you can only print a front bodice". Measurements and the blank form print too |

## Making a pattern: the short way

1. **Use a standard size**, and pick the file nearest the person.
2. **Save with a different name**, using the person's name.
3. Press each **Edit ... measurements** button and change what differs.
4. Press **Save measurements**.
5. Press **Blouses**, **Shirts**, **Slopers** or **Pants** and click the style choices. The
   drawing updates at once.
6. Press **Print**, choose the pieces, print, and [tape the pages together](#putting-the-pages-together).
7. Sew a trial garment. If it doesn't fit, change the measurement that controls the fault
   and print again. The help says that changing measurements until the pattern fits is the
   key to the program.

## Taking measurements

These apply to version 4, plain and Deluxe. Jackets uses the same ones; [Children](#childrens-measurements)
has its own. Each measurement box shows a small picture and a one-line hint for the field
you are in.

### Before you start

The help advises:

- Wear a close-fitting leotard.
- Mark the **shoulder tip**, where you want the garment's shoulder seam to end, the
  **high shoulder point** where the shoulder meets the neck, the whole **waistline**, and the
  **center front** line from neck to waist. Use the same marks for front and back.
- The hardest to get right are the width across shoulders, the body width and the full body
  width.

### Front bodice

| Box label | How to measure | What it changes |
|---|---|---|
| Front Full Length | from the high shoulder point, over the bust, to the waist | length of the garment; if it doesn't reach the waist, increase it. It also affects shoulder height, so check the shoulder slope |
| Front Width Across Shoulders | shoulder tip to shoulder tip (the pattern uses half) | where the shoulder seam is. A larger value lowers the shoulder unless you increase the shoulder slope too |
| Center Front Length | from the waist at center front up to the base of the neck | how low the neck comes; raising it also raises the armscye depth |
| Front Shoulder Slope | from the waist at center front, diagonally to the shoulder tip | height of the shoulder tip |
| Shoulder Length | high shoulder point to shoulder tip | how far up the shoulder or neck the garment lies. It doesn't move the shoulder |
| Front Body Width + 3/4 in. ease | across the front, side seam to side seam, about 1/2 inch below the armhole; add 3/4 inch | width below the armhole |
| Front Full Body Width + 3/4 in. | across the fullest part of the front, side seam to side seam, about 2 inches below the armhole; add 3/4 inch | width across the bust. Must be at least 1/2 inch more than the body width |
| Width Across Chest | across the front, armhole to armhole, about 3 inches below the base of the neck | how far in the armhole curves |
| Shoulder To Apex | from the high shoulder point down to the bust point | |
| Center To Apex | from center front to the bust point | |
| Front Waist | across the front at the waistline, side seam to side seam | with the full body width it sets the dart: the bigger the difference, the bigger the dart |
| (Optional) Front Armhole Level (Deluxe only) | "Enter your front armhole level measurement." The program has no picture of it | used instead of the drafted armhole level if you tick **Use your front armhole level measurement** |

The difference between body width and full body width also affects the dart.

### Back bodice

| Box label | How to measure |
|---|---|
| Back Full Length | from the high shoulder point down to the waist, parallel to center back. Sets the garment's length |
| Back Width Across Shoulders | across the back from one shoulder edge to the other |
| Center Back Length | from the nape of the neck down center back to the waist |
| Back Neck | from high shoulder point, around the back of the neck, to the other one |
| Back Shoulder Slope | from the shoulder edge down to the waist at center back |
| Back Full Body Width + 3/4 in. ease | across the back, side seam to side seam, about 1/2 inch below the armhole; add 3/4 inch |
| Width Across Shoulder Blades | across the back, armhole edge to armhole edge, about 4 inches below the nape |
| Back Waist | across the back at the waistline, side seam to side seam |
| (Optional) Back Armhole Level (Deluxe only) | as at the front, with its own tick |

### Sleeve

| Box label | How to measure |
|---|---|
| Overarm Length | from the top of the arm to the wrist, arm bent |
| Underarm Length | from about 1 inch below the armpit to the wrist, arm straight |
| Biceps Circum + 2 in. ease | around the fullest part of the arm, about 1 inch below the armpit; add 2 inches |
| Elbow circum + 1/2 in. ease | around the elbow with the arm bent; add 1/2 inch |
| Wrist circum + 3/4 in. ease | loosely around the wrist; add 3/4 inch |

### Skirt and pants

| Box label | How to measure |
|---|---|
| Center Front Length (skirt length) | measure from the waist at center front to the floor, then take off the distance the skirt is to be from the floor |
| Center Back Length | the same at center back, taking off the same amount |
| Hip circum + 1/2 in. ease | around the figure about 8 inches below the natural waist. The box says + 1/2 inch; its hint and the help say add 1 inch |
| Skirt bottom circum | the hem of an A-line skirt. The hint says to add 6 or 7 inches to the hip |
| Crotch Depth | sit on a chair and measure from the waist to the seat |
| Outseam | length of pants from waist to ankle |
| Front Waist, Back Waist | the same values as in the bodice boxes |
| Shorts Length | the length you want. It starts at 16 |

### Ease

**Ease** is the extra added so the garment isn't skin tight. Where a label says "+ ... ease",
you add it to what you measured. The help says the complete blouse and top patterns already
contain their wearing ease, and that you can change the sloper amounts if you want a
different fit.

### Measurements that don't go together

When you open a pattern window with impossible values, a **Measurement problems.** box lists
them, with **Help**, **Print error list** and **Close**. The program has these checks:

- front body width no larger than front full body width; full body width must be larger than
  body width (it can reset it to 0.25 inch more)
- center front length no larger than front full length; center back length no larger than
  back full length
- shoulder to apex no larger than center front length
- center to apex and shoulder length no larger than half the front width across shoulders
- width across chest no larger than front body width
- shoulder slopes not much larger than the full length; front waist not larger than front
  full body width

## The main window

At start the Deluxe says what the demo can print, loads the standard size `Woman34.std`, and
asks you to click a picture button.

| Button | Does |
|---|---|
| **Blouses**, **Shirts**, **Slopers**, **Pants** | open the [pattern windows](#pattern-windows) |
| **Design/Draw** (Deluxe) | opens an empty [drawing window](#designdraw-the-drawing-window) |
| Begin new measurements | asks for a file name, then sets every value to 0 (shorts length to 16). Nothing is written until you save |
| Load saved measurements | opens a `.mes` file |
| Use a standard size | opens a `.std` file |
| Save measurements | saves under the current name, with no box and no message |
| Save with a different name | asks for a name; asks before writing over a file |
| Edit front bodice, back bodice, sleeve, pant/skirt measurements | open the [measurement boxes](#the-measurement-boxes) |
| Interactive Measurements | change values and [watch the pattern change](#interactive-measurements) |
| Help | opens the Help contents |

Below the buttons is "Current Measurements are of:" with the file name. In red, "Using your
front armhole level." or "Using your back armhole level" means that box is ticked.

Alt and a button's underlined letter presses it (Alt+B opens Blouses, Alt+I Interactive
Measurements). The menus are opened with the mouse.

### Menus

| Menu | Command | Does |
|---|---|---|
| File | New record... | as Begin new measurements |
| | Load measurements... | opens a `.mes` |
| | Load PP3+ measurements... | takes one record out of a group file from the older Personal Patterns 3 ([below](#measurements-from-personal-patterns-3)) |
| | Use standard size... | opens a `.std` |
| | Save measurements | saves under the current name |
| | Save with a different name... | |
| | Print Setup... | the Windows box for printer, paper and orientation. The choice lasts until you close the program |
| | Exit | shows ordering information, then quits; with unsaved changes it asks "Quit anyway?" |
| Measurements | Front bodice, Back bodice, Pants-skirt, Sleeve measurements... | the four boxes |
| | Print Measurements | prints the current values on one page, at once |
| | Print measurement form | the same page with blanks to fill in by hand |
| Print | Bias Binding | asks "Print bias binding?" The help says this prints a binding strip. In the Deluxe demo, Yes printed nothing |
| Options | Preferences | [seam allowance, units, view scale](#preferences-and-units) |
| | Change to Metric (centimeters) / Change to inches | for this session |
| Help | Contents | |
| | About Personal Patterns | name, copyright and release |

The menus show no keyboard shortcuts, and Ctrl+N, Ctrl+S and the like do nothing.

## Loading and saving

Measurements are kept one person to a file, `NAME.mes`. Standard sizes are `.std` files in
the program folder:

- Deluxe: `Woman34` to `Woman44`, `Misses8` to `Misses18` (even sizes), `Men36` to `Men44`,
  `MenSmall`, `MenMedium`, `MenLarge`. `Misses12.mes` and `Misses14.mes` come with it too.
- Plain version 4: `Woman8` to `Woman18` and `Woman34` to `Woman44`.

The program never writes a `.std`. Saving while a standard size is loaded makes a `.mes` of
the same name (if there is one already, it says "This standard size is being renamed when
saved. A file with the new name already exists. Do you want to overwrite it?"). A name you
type ending `.std` is saved as `.mes`.

If you load or start another person with changes unsaved, it asks "The current measurements
are not saved. Do you want to save them with the current name before continuing?"

### Measurements from Personal Patterns 3

**File > Load PP3+ measurements...** asks for a `.wfs` or `.grp` group file, lists the
records in it, and loads the one you pick (shorts length is set to 16). Save it to make a
`.mes`. The Jackets program also uses the `.wfs` ending, but its files are **not** this
format: they load with scrambled values, or show "No records on file."

## The measurement boxes

The title is "Measurements of NAME". Click in a field or press Tab to move; Tab selects the
whole value, so typing replaces it, while a mouse click only puts the cursor there. **OK**
(or Return) keeps the values, **Cancel** (or Escape) drops them, **Help** opens the help.
A strip lists common fractions: 1/8 = .125, 3/8 = .375, 5/8 = .625, 7/8 = .875.

OK only changes what is in memory: use **Save measurements** to keep it.

**Armhole level (Deluxe).** Ticking "Use your front (or back) armhole level..." while the
value is 0 gets "Your front armhole level measurement is entered as 0.00. Using your front
armhole level measurements has been turned off." The tick itself isn't saved: loading a
file with a value other than 0 ticks it. Once on, it can stay on when you then load someone
without a value, so check the red label.

## Interactive Measurements

A window with a drawing of one piece and its measurements beside it. Choose **Front
Bodice**, **Back Bodice**, **Sleeve**, **Pant** or **Skirt** at the top. Pant shows hip,
crotch depth, outseam and front waist; Skirt shows center front length, hip, bottom and
front waist.

| Control | Does |
|---|---|
| click a value, then **M+** or **M-** | raise or lower it by 1/8 inch (0.5 cm in metric) and redraw |
| type a value, then **Update** | redraw with it |
| **Reset** | back to the values you opened with |
| **Keep** | put the values into the measurements (then save them) |
| **Cancel** | throw the changes away |
| **-** and **+** | smaller or larger drawing |
| **Draw** (Deluxe) | open the piece in the drawing window |

It is a good way to learn what each measurement does. Impossible values aren't reported
here: the outline just crosses itself.

## Pattern windows

Opening Blouses, Shirts or Pants first reminds you that the **Draw** button takes the piece
into the drawing window. In all of them:

- Click a choice and the preview redraws. **-** and **+** zoom it.
- **Show front / back / sleeve pattern** and **Show Collar** pick the piece you see.
- **Print** prints, **Help** opens the help, **Cancel** (or Close) leaves.
- Greyed or missing choices don't apply to that style.

### Blouses

The window title names what you have, for instance "Long sleeve semi-fitted blouses".

| Style group | Collar or neckline | Styling | Sleeve | Closure | Pocket |
|---|---|---|---|---|---|
| Semi-fitted blouse | Jewel, V, Sweetheart neckline | Waist dart, Underarm dart, Shoulder dart, Waist tucks, Princess line | Long, Short, Cap, Sleeveless | | |
| Loose blouse with tucks | Jewel, V neckline, Bias collar, Band collar | One or Two shoulder tucks, One or Two neck tucks | Long, Short | Placket, None | |
| Loose tunic | Jewel, Boat, Square, Drop round neckline | | Long, Short, Sleeveless | Placket, None | Chest, Lower patch, Lower welt, None |
| Semi-fitted tunic | as Loose tunic | | Long, Short, Sleeveless | Placket, None | as Loose tunic |
| Fitted dress shirt | Conv., Drop conv., Open conv. collar, V neck | Armhole princess, Shoulder princess | Long with cuff, Long, Short, Sleeveless | | |
| Loose dress shirt | as Fitted dress shirt | One or Two waist tucks | Long Bishop, Long, Short, Sleeveless | | |
| Fitted Pullover | Conv. collar | | Long, Short, Sleeveless | Placket, Zipper, Tear drop, None | Chest, None |

Notes:

- The semi-fitted blouse's Styling choice changes the front only.
- Loose blouse with tucks: with V neckline the neck tuck choices disappear.
- The Closure choice of that style and of the two tunics appears only with the Jewel
  neckline. On the blouse with tucks it changes only the sketch.
- The loose tunic has side seam slits; the semi-fitted tunic has a shaped side seam.
- Pockets are drawn on the front only.
- The pullover's Placket, Zipper and Tear drop each add a facing piece at the front.
- Sleeveless shows nothing under Show sleeve pattern. Show Collar shows nothing if the style
  has no collar piece.

### Shirts

Men's shirts and knit tops. The demo's **Print** button is greyed for all of them.

| Style group | Choices |
|---|---|
| Fitted Dress Shirt | Convertible or Round collar; Placket or None; Long (with cuff) or Short sleeve; Chest pocket or None; Back Styling: Center Tucks, Side tucks, Inverted pleat, Darts. The back has a separate yoke |
| Loose Dress Shirt | as above, but Back Styling is only Center Tucks and Closure only None |
| T-Shirt | Convertible collar, Round collar (the starting choice), Crew Neck, V neck; a **V-line** tick; Plain, Shirttail, Side Slits or Drop tail bottom; Short sleeve, or Ribbed Sleeve with Crew Neck only; Chest pocket or None; Placket or None |
| Turtle Neck | Plain, Ribbed or Drop tail bottom (Ribbed adds a waist band piece marked "Fold"); long sleeve only; Zipper or None. There is a neck band piece and no collar view |
| Tank Top | Plain, Shirttail, Side Slits or Drop tail; Chest pocket or None |

- V-line can be used with the Round and Crew necks.
- With V neck, Chest pocket and Placket are greyed.
- Show Collar shows the shirt collar and stand even with a round, crew or V neck.
- The Turtle Neck's Drop tail preview can show a pocket square although Pocket is None.
- In the full program, the print box for T-shirts has a T-shirt size from Extra Small to
  Extra Large.

### Slopers

Slopers are the basic close-fitting patterns that other designs are made from. There is no
seam allowance. Title: "Select Styles".

| Group | Choices |
|---|---|
| Front Bodices | Basic Bodice, Basic Bodice w/collar, V-neck, Round neckline, Asymmetrical neckline, Neck dart, Armhole dart, Shoulder dart, Underarm dart, Waist/underarm dart, Waist/neck dart, Waist/shoulder dart, Waist/armhole dart, Shell blouse, Shirtwaist, Kimono, Princess line, Hiplength |
| Back Bodices | Basic Bodice, Basic Bodice w/collar, V-neck, Round neckline, Asymmetrical neckline, Shell blouse, Shirtwaist, Kimono, Princess line, Hiplength |
| Sleeves | Basic, Gathered, Gathered Short (with a band), Bishop |
| Skirts | Straight, Aline and Highwaist, front and back |

Some previews look the same: front Basic Bodice and w/collar; back Basic and w/collar; back
V-neck, Round and Asymmetrical.

### Pants

| Style | Waist band | Closure | Darts / Pleats / Gathers | Open Vent | Pocket | Cuff |
|---|---|---|---|---|---|---|
| Basic Pant | all four | all three | all three | - | yes | yes |
| Hiphugger | - | Side or Back zipper | Darts | - | - | - |
| Straight leg pant | all four | all three | all three | - | yes | - |
| Flair | All Elastic | - | - | - | yes | - |
| Woven Shorts | all four | all three | all three | yes | yes | yes |
| Knit Shorts | All Elastic | - | - | yes | yes | - |
| Gaucho pant | All Elastic | - | - | yes | yes | - |
| Fleece pants | All Elastic | - | - | - | yes | - |
| Jeans | Basic | Placket | - | - | always on | - |
| Capri Pants | Basic | Side or Back zipper | Darts | - | yes | - |
| Stretch Pants | All Elastic | - | - | - | - | - |

The four waist bands are Basic Waistband, Back Elastic, Front Elastic and All Elastic; the
three closures are Side zipper, Back zipper and Placket. A dash means greyed. (In version 4
without Deluxe, Stretch Pants also allows Back and Front Elastic.)

What the choices do to the pieces:

- **Back Elastic** removes the back darts, **Front Elastic** the front ones, **All Elastic**
  both.
- **Placket** adds a fly extension and placket piece at the front. The two zippers don't
  change the drawing.
- **Pleats** and **Gathers** change the front only.
- **Pocket** adds a curved pocket cut at the front. **Cuff** adds fold lines for the hem.
- **Open Vent** changes only the sketch.
- Jeans have a back yoke and patch pocket, and a fly. Fleece pants add a rib cuff piece,
  Stretch pants a stirrup.

If half the hip measurement is smaller than a waist measurement, an **Information** box says
some styles cannot be drafted, and they are greyed: Hiphugger, Jeans, Capri, Basic
Waistband, Back Elastic, Darts, Pleats and Gathers.

## Printing

### A pattern

Press **Print** in a pattern window. What you get next depends on the pattern. (The demo
first tells you which piece it will print and asks you to confirm.)

The **Pattern Printing** box for pants and blouses has:

| Control | Does |
|---|---|
| Print all pattern pieces | |
| Print Front, Back; for pants Waistband and Inside Pocket; for blouses Sleeve, Pockets, Collar, Other | pick pieces. The button reads Select until something is ticked, then Print. The demo prints the front whatever you tick |
| Waistband Width (pants) | 0 to 5 inches; 1 to start with |
| Seam allowance | 0.625 to start with. It is always in **inches**, also in a metric session. It stays as you set it until you close the program, without changing Preferences |
| Scale | 1 to 100 percent. The seam allowance shrinks with it |
| Print selected pages only, with a list "Pages to print" | print only some sheets, for instance to replace a spoiled one. Works with one piece ticked |

The seam allowance prints as a dashed line outside the seam line.

The sloper box asks only for scale and pages, since slopers have no seam allowance.

Each sheet is marked with the piece, the scale, the measurement file's name and the page
number, and page 1 has the date. As a guide to paper, on US Letter a basic pant front
takes 8 sheets (2 at 50%), a blouse front 6 and a sloper front 4 (1 at 50%). Printing small
first is a cheap way to check the shape.

### Putting the pages together

The help's method:

1. Cut each sheet along the dotted line marked **CUT PAPER HERE**.
2. Pages run down the pattern first. Tape them into a strip: for a size 12 front bodice,
   pages 1, 2 and 3 make one strip and 4, 5 and 6 the other. Some numbers may be skipped on
   small sizes.
3. Cut one strip along the dotted line down its side (the line shows only at the top and
   bottom of each sheet), lay it on the other to match, and tape the length.

Cut accurately and leave the line when you cut.

The help also says: if printing is slow, lower the printer's resolution; if a pattern prints
wrongly, load the nearest standard size and change one measurement at a time to find the one
causing it.

### Measurements

**Print Measurements** and **Print measurement form** each give one page. In metric, the
skirt bottom circumference is still printed in inches while the rest is in centimetres.

## Preferences and units

**Options > Preferences**:

| Setting | Meaning |
|---|---|
| Seam Allowance | the starting value in the print box. 0.625 (5/8 inch) as shipped |
| Use Inches / Use Metric | units |
| Pattern viewing scale | size of the on-screen preview, 5 to 29 percent |

**OK** writes `pp4.cfg` into the current folder (see [Read this first](#read-this-first));
the program reads it from its own folder at start. If the current folder has no `pp4.cfg`,
the box shows 0.625, Inches and 14 percent.

In metric, boxes show centimetres and the ease labels change (for instance + 2 cm). Files
still hold inches. Pressing OK in a box converts all its values from the rounded centimetres,
so they can shift very slightly.

## Design/Draw: the drawing window

Deluxe only. Open it empty from **Design/Draw**, or with a piece already in it from a
pattern window's or Interactive Measurements' **Draw** button. A pattern window sends the
piece as shown, seam allowance outline and all.

Everything is **nodes** (small squares) joined by straight lines; curves are many short
lines. There are no layers, colours, text or circles. Rulers are in inches, and the x: y:
boxes give the pointer's position. On most pattern pieces y counts upward in those boxes
though the ruler counts downward.

| Button | What to do |
|---|---|
| Select | click a node, or drag a box round several. Shift+click adds or removes one. Click away to clear. Drag any selected node to move them all. The **Delete** key removes them |
| Draw | hold the button and draw freehand; you get a node every few dots. A single click leaves a lone node |
| Line | drag from one end to the other. Starting on a node does not join the two lines |
| Delete | click a node. In the middle of a line, its neighbours are joined |
| Pan | drag to move the view. Double-click to center the drawing. In an empty drawing, dragging does nothing |
| Add Node | click on a line. Zoom in if it misses |
| Separate | click on a line to break it into two there |
| Rotate | first select the nodes; press Rotate; click the point to turn about; then drag. **Down turns clockwise, up counter-clockwise**, one degree for each screen dot, and the total shows under Measure. The pop-up and status line say the reverse; the Help is right |
| Measure | choose **Between two points** (click two) or **Additive** (click along a curve; the distances add up). The length shows under the button, in inches or cm |
| Undo | several steps back. It cannot take back the very first line of an empty drawing |
| - and + | zoom |
| right button in the drawing | zoom to 10, 15, 25, 50 or 100 percent |
| Options | **Show Grid**, at 1/8, 1/4, 1/2 (starting choice) or 1 inch. The grid is only for the eye: nothing snaps to it. Its sizes are in inches even in metric |
| File menu | greyed in the demo (below) |
| Print | greyed in the demo |
| Close | if anything changed: "This pattern has been changed. Do you want to save if before closing this window?" **Yes** asks for a `.ptn` name and saves; **No** drops the changes; **Cancel** goes back |
| Help | how to draw. It fails with `Cannot find 'drawing.hlp'` after a file box has left the program folder |

In the demo, **Close > Yes** is the only way to save. A piece you haven't changed closes
without asking; to save it anyway, add a node and delete it again.

**To change a pattern piece and keep it:** get the piece right in its pattern window, press
**Show front / back / sleeve pattern** for the one you want, then **Draw**. Edit the nodes
(Select and drag to move, Add Node where a curve needs another point, Measure to check a
length), then press **Close**, answer **Yes** and name the `.ptn` file. The drawing is not
linked to the measurements: changing them later does not change it.

In the full program, the File menu has New (erases the drawing), Open a pattern file, Save
pattern, Save as, **Export as CAD file** (DXF, which needs the separate helper program
`PP3DXF.exe`; you type a name of up to 8 characters) and Print. Printing a drawing asks for
a scale and, if you like, selected pages.

## Files

| File | What it is |
|---|---|
| `.mes` | one person's measurements. Plain text: a heading line, then a line with each measurement's name and a line with its value in inches, then `END` |
| `.std` | a standard size, same layout |
| `pp4.cfg` | settings, three numbers: seam allowance x 1000; 1 for inches or 2 for metric; view scale percent minus 4 |
| `.ptn` | a drawing. Plain text: `Personal Patterns 5 Points`, then `Front` or `Back`, then numbers one to a line, x and y in turn, in inches. The pair -999, -999 starts each line of nodes. With `Front`, y points up; with `Back`, down |
| `.dxf` | CAD export, full program only |

The Deluxe's `.mes` files carry two armhole levels that plain version 4 drops if you save
them there.

## Help in the program

**Help > Contents** covers installing, starting, loading, saving, printing, measuring (with
pictures), ease, seam allowance, metric, taping pages together and troubleshooting. The
drawing window has its own. The help says the women's patterns are drafted following
*Fundamental Principles of Pattern Making* by Irving E. Curtis (the text there speaks of the
earlier Personal Patterns 3+).

## Personal Patterns 4 (without Deluxe)

The same program with less in it:

- No **Design/Draw** button and no **Draw** buttons, so no drawings, `.ptn` or DXF.
- No armhole level fields or ticks.
- Women's standard sizes `Woman8` to `Woman18` and `Woman34` to `Woman44`; no Misses or
  Men files.
- No **Show Collar** choice in the Blouses and Shirts windows.
- It starts with a **Startup Screen**: Begin new measurements, Load saved measurements, Load
  a standard size, Help, Exit Personal Patterns.
- The menus are the same as the Deluxe's, and Interactive Measurements is there.
- Printing a sloper asks only "Print currently showing pattern at scale: 100%", with no page
  choice, and the pant print box has no page list. Under Wine those pages come out without
  labels, so number them as they appear.

**Trap:** after saving or loading in another folder, Blouses can say "The file 'names.txt'
is missing or damaged. Personal Patterns needs to be reinstalled." Nothing is damaged:
restart the program.

## Personal Patterns Jackets and Suits

Window title "Personal Patterns Jackets". A 16-bit program for jackets with matching skirts
and trousers. **No pattern has a seam allowance**: add your own when you cut.

### Starting

It opens a file box, "Open a group". Pick `STANDARD.WFS` and then a size from the list: SIZE
EIGHT to EIGHTEEN, or THIRTY FOUR to FORTY FOUR. The jacket design box follows. **Records**
(one person each) live in **group** files, `.wfs`, many to a file.

### Making a jacket, skirt or trousers

1. Load the nearest size from `STANDARD.WFS`, then **File > Change record name...** and give
   it the person's name.
2. Change the values in the four **Edit** boxes.
3. **File > Save measurements > To new group...** (or To old group). Leave `STANDARD.WFS` as
   it is.
4. Press **Jackets** and choose fit, lapel, buttons and pockets. Look at the front, back and
   sleeve.
5. For a skirt or trousers, pick it from the **View** menu and use **Alter** to move darts.
6. In the full program, print from the Jacket Design box or the Print menu, tape the pages
   and add seam allowances when cutting.

### Toolbar

**New** (new record), **Load**, **Jackets** (design box), **Alter** (skirt and trouser
[alterations](#alterations)), **Meas** (front measurements box), a drop-down that lists the
current values (pick a line to open its box), and a box naming the pattern on screen. After
you press OK on a box in metric, the drop-down can show wrong values (inches divided by
2.54); the boxes themselves are right.

### File menu

| Command | Does |
|---|---|
| New record... | asks for a name, up to 20 characters; values start at 0 |
| Load measurements... | pick a group, then a record. Here and at New, unsaved changes get "Save them before continuing?" |
| Save measurements > To new group... | names a new `.wfs`. It refuses a file that exists |
| > To old group... | adds to an existing group. **A record of the same name is replaced without asking** |
| > To current group, which reads Save to NAME.wfs once a group is loaded | the group last used; same rule |
| Change record name... | renames the record in memory. Saving it then adds a second record and leaves the old one |
| Print Measurements | one page |
| Save as Text file... | a readable `.txt` report, in the current units (not marked). It can't be read back |
| Print Setup... | printer, paper, orientation |
| Delete a record... | pick a group and a record. After renaming and saving, it can fail with "Application error detected. Invalid view handle" and delete nothing: restart and delete then |
| Exit | asks first if changes are unsaved. The menu shows Ctrl+X, which does nothing |

The help speaks of a default group called Female; the menu has no item of that name.

### Edit menu

**Front jacket**, **Back jacket**, **Pantsskirt** and **Sleeve measurements**, and **Print
measurement form**. The fields are those under [Taking measurements](#taking-measurements),
without shorts or armhole levels. In the Skirt and Pants box, Tab skips **Outseam**: click
it. That box's **Help** button says "Cannot open Help file"; use Help > Contents.

### View menu

| Command | Shows |
|---|---|
| Jackets... | the Jacket Design box |
| Skirt front, Skirt back | Straight, Aline, Highwaist |
| Pants front, Pants back | Trousers, Pleated Trousers, Capri pants, Jeans |
| Front Torso sloper, Back Torso sloper | the basic body patterns |

The name box on the toolbar isn't always updated for front skirts and torso slopers. A view
needs its measurements filled in; otherwise you are told they are incomplete.

### The Jacket Design box

| Group | Choices |
|---|---|
| Fit | Fitted, Semi-fitted, Boxy |
| Lapel Style | Notched Collar, Tuxedo Collar, Shawl Collar, Convertible Collar, Jewel Neckline, V Neckline |
| Button Layouts | 1 Button, 2 Button (high), 2 Button (Low), 3 Button, 4 Button, 2 Button double breasted, 4 Button double breasted |
| Upper Pocket | Slanted Upper Welt, Straight Upper Welt, Upper Patch, No Upper Pocket |
| Lower Pockets | Straight Lower Welt, Lower Patch, No lower pocket |

With Notched, Tuxedo, Shawl or V Neckline, 4 Button is greyed. With Convertible and Jewel
only 3 Button and 4 Button can be chosen.

**View Front Jacket**, **View Back Jacket** and **View Sleeve** change the piece. The fitted
back is in two panels and the boxy back in one; the sleeve has an upper and an under part.
Changing an option goes back to the front. **Print** prints the design on screen, **Help**
and **Close** do what they say. Close the box to get at the menus.

### Alterations

With a skirt or trousers showing, **Alter** changes: Hip depth, 1st dart pos, 1st Dart
width, 1st dart depth, 2nd dart pos, 2nd dart depth (jeans: Hip depth only). The up and down
arrow keys step a value by 0.125 and the drawing follows; after typing a value press
**Update**. **Restore default** resets the drawing, though the boxes go on showing your
numbers until you reopen them. The help says alterations apply only to the pattern showing,
are printed with it, and are lost when you switch to another pattern.

### Printing

The Print menu has **Jackets...**, **Pants...**, **Skirts...**, **Front Torso sloper** and
**Back Torso sloper**. In the demo only Jackets works, and it opens the design box; the
others are greyed.

**Print** in the design box leads to **Pattern Piece Printing Selection** (the demo shows it
but has no button to print):

- Pattern Pieces: Jacket Front, Jacket Back, Sleeve, Collar, Pockets
- Linings: Front, Back, Side back, Upper sleeve, Lower sleeve
- Facings: Front Facing, Back Neck Facing (Lined)
- Print all pieces including linings and facings
- Scale

In the full program, this box can also **Make DXF Files** (a name of up to 5 characters, to
which a number is added for each piece), and the skirt and pants print box has **Export to
DXF file**.

The help gives page layouts for taping, by page number:

| Piece | Layout |
|---|---|
| Bodice back | 2 across, 3 down: 1-3 down the left, 4-6 down the right |
| Bodice front | 2 across, 3 down: 1-3 down the right, 4-6 down the left |
| Sleeve | 3 across, 4 down, numbered left to right, row by row |
| Skirt front | 2 across, 6 down: 1-6 **up** the right, 7-12 **up** the left |
| Skirt back | 2 across, 6 down: 1-6 down the left, 7-12 down the right |
| Pants front and back | 2 across, 6 down: 1-6 down the right, 7-12 down the left |

### Options and Help

**Change to metric? / Change to inches?** asks and switches; it starts in inches every time.
There is no Preferences box. **Help > Contents** covers measuring, standard sizes, saving,
alterations, page layouts and more. Help > About does nothing.

## Personal Patterns for Children 2.0

Window title "Personal Patterns - Children". A 16-bit program. The demo starts with a
50-inch girl (`girl50.std`).

### Making a garment

1. **Use a standard size** nearest the child's height.
2. **Save with a different name**, using the child's name.
3. Change what differs with **Edit Top**, **Edit Bottom** and **Edit Sleeve Measurements**,
   then **Save Measurements**.
4. Press **Dresses**, **Shirts**, **Pants and Skirts** or **Slopers** and choose the style.
5. In the full program, press **Print**, choose the pieces, the seam allowance and the
   scale, and tape the sheets together.

### Main window

Picture buttons **Dresses**, **Shirts**, **Pants and Skirts**, **Slopers**; then Begin New
Child's Measurements, Load Measurements, Use a standard size, Save Measurements, Save with a
different name, Edit Top, Edit Bottom and Edit Sleeve Measurements. The child's name (file)
and Girl or Boy show below. The button with no label at the bottom right opens Help. Alt+O
presses Load Measurements, so open the Options menu with the mouse.

### Menus

| Menu | Commands |
|---|---|
| File | Begin a new girl record..., Begin a new boy record..., Load measurements..., Load standard size..., Save measurements, Save as..., Print Measurements, Print Setup..., Exit (the Ctrl+X shown does nothing) |
| Measurements | Top measurements..., Pants-skirt measurements..., Sleeve measurements..., Print Measurement Form..., Print Bias Binding... |
| Options | Preferences, Switch to Metric (or Inches) |
| Help | Contents, About Personal Patterns for Children |

### Files and standard sizes

A child's measurements are one `NAME.chl` file. When you begin a new record, choose Girl or
Boy and type a name; it then asks "A file with this name already exists. Do you want to
overwrite it?" even for a new name. Answer Yes to carry on; nothing is written until you
save.

Standard sizes are named by height in inches: BOY48, 50, 53, 57, 60, 62, 64, 66; GIRL48,
50, 53, 55, 57, 60; LITTLE36, 39, 41, 43, 45. The help says about three children in four fit
a standard size as it is. Saving a loaded standard size writes a `.chl` of the same name.
Loading over unsaved changes asks whether to save first.

### Children's measurements

Each box has a picture, the hint given here, and where to measure. Boys' standard sizes have
no skirt length or waist to knee.

| Box | Field | The program's hint |
|---|---|---|
| Top | Height | Measure from top of head to floor |
| | Chest/bust | the maximum circumference under the armpits, over the shoulder blades and across the chest or bust |
| | Waist | the circumference of the natural waist |
| | Across Back | from armscye to armscye, half way between neck and armpit |
| | Neck | circumference around the base of the neck |
| | Shoulder | from the base of the neck to the shoulder edge |
| | Scye Depth | neck to a line which touches the base of the armscye (taken on the back) |
| | Neck to Waist | neck to waist, on the back |
| Bottom | Hip/Seat | around the fullest part of the seat |
| | Waist to hip | waistline to hip/seat line |
| | Body rise | on a seated figure, from the side waistline to the top of the stool |
| | Trouser bottom | width of pants leg at bottom |
| | Skirt length | desired length of skirt from waist |
| | Inside Leg | crotch to soles of feet |
| | Waist To Knee | center back waistline to crease at back of the knee |
| | Waist | the same value as in the Top box |
| Sleeve | Sleeve Length | from the shoulder edge to the wrist, arm bent |
| | Wrist circumference | |

The Height field shows the hip's hint ("Taken around the fullest part of the seat") by
mistake: the hint in the table is the one meant for it. In the Bottom box, Tab goes from Waist to the OK and Cancel buttons before
reaching Waist To Knee.

A pattern button with an empty record says, for instance, "Top Measurements are incomplete.
Would you like to complete them now?"

### Pattern windows

**-** and **+** zoom the preview; the zoom does not affect printing.

| Window | Styles | Views |
|---|---|---|
| Dresses | Shift, Torso, V-Neck, Umpire strap, Ruffle, Bow flair, Overall dress, Jumper, Princess Line | front, back; sleeve for Torso, V-Neck, Ruffle, Princess Line |
| Pants and Skirts | Basic Skirt, Denim Skirt, Circular Skirt, Shorts, Elastic Pants, Overalls | front, back |
| Slopers | Front and Back Bodice, Front and Back Overgarment, Front and Back Skirt, Front and Back Trousers, Sleeve, Overgarment Sleeve | |

In Slopers, the Overgarment Sleeve dot stays filled
after you pick something else; the preview shows what will print.

**Shirts** ("Shirt design"):

| Style group | Choices |
|---|---|
| Round collar blouse, Dress blouse | no collar or pocket choices; the dress blouse sleeve has a cuff |
| T-Shirt | Convertible collar, Round collar (starting choice), Crew Neck, V neck; Closure Placket or None (Placket greyed with V neck) |
| Turtle Neck | Closure Zipper or None |
| Tank Top | Chest pocket or None; it has no sleeve |

After you choose Crew Neck, the title stays "T-Shirts - Crew neck" for other choices too.

### Printing

**Print** opens **Pattern Printing** with seam allowance (0.625), scale (1 to 100 percent),
Print all pattern pieces and the pieces of that garment, for example:

| Garment | Pieces |
|---|---|
| Shift dress | Front, Back, Front Facing, Back Facing, Bows |
| Torso dress | Front, Back, Sleeve, Collar, WaistBand |
| T-shirt | Front, Back, Sleeve, Other (Pockets and Collar greyed) |
| Basic Skirt | Front, Back, Pocket |
| Denim Skirt | Front and Back, Pocket, Straps/Waistband |
| Circular Skirt | Front and Back |
| Shorts | Front, Back |
| Elastic Pants | Front, Back, Pocket |
| Overalls | Front, Back, Pocket, Straps |

The demo prints none of these. A sloper asks "Print currently showing pattern at scale:
100%", and the demo prints only the **front bodice** (2 Letter sheets at 100 percent, 1 at
50). It has no seam allowance. **Print Measurements** and **Print Measurement Form** work.

To assemble, cut each sheet on the dotted line marked "cut paper here" and tape page 1 to
page 2 and so on down the pattern. When you reach the bottom of the pattern, the next page
starts the next strip at the top.

**Print Bias Binding** asks "Print bias binding?" In the demo, Yes printed nothing, and in a
freshly started program it then stopped responding. Save first, and answer No.

### Options and Help

**Preferences**: Seam Allowance, Use Inches or Use Metric, Pattern viewing scale (5 to 29
percent, 14 to start with), and a tick "Show 'Measurements Loaded Successfully' message
after loading measurements", which did not stay ticked in the demo. The first three are
kept in `CHILDREN.CFG` in the program folder. **Switch to Metric** on the menu lasts for the
session. Files always hold inches.

**Help > Contents** covers starting, files, editing, printing, preferences and taping pages.
There is no DXF export in this program.
