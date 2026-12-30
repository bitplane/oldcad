# Using PatternMaster Boutique 2.2 (Windows, Wild Ginger, 2002 demo)

[![The pattern of a hooded rain cape](pictures/patternmaster-boutique.png)](https://youtu.be/DkRaruMQ2uM)

PatternMaster Boutique (the program writes it "Pattern Master: Boutique") makes sewing patterns
for women's clothes to a person's own measurements. You choose a garment, a silhouette,
neckline, darts, sleeves, collar, pockets and ease, and it drafts the pattern pieces and a front
sketch at once. It was written and developed by **Lisa Shanley, Ph.D. and Dianne Tatara, Ed.D.**
and published by **Wild Ginger Software, Inc.** (copyright 1998-2001). The maker's web site
names Lisa Shanley as the programmer.

This manual is for the free **2.2 demo** (`pmbdemo.exe`; its welcome menu calls it "Boutique 2.0
Demo"). The demo drafts the styles on its screens, but with one fixed set of measurements, and it **cannot
save, open or print the pattern pieces**. The one thing it lets you keep is the **design
sheet**: a sketch of the garment with a list of its settings, which it writes as a DXF file and
can print.

The full version had more. It is described [at the end](#the-full-version).

There's a [film of drawing a hooded rain cape](https://youtu.be/DkRaruMQ2uM) in it.

## Contents

- [Read this first](#read-this-first)
- [Getting and installing it](#getting-and-installing-it)
- [Starting](#starting)
- [The measurement screen](#the-measurement-screen)
- [The design screen](#the-design-screen)
- [Controls shared by the garments](#controls-shared-by-the-garments)
- [Sleeves](#sleeves), [Collars](#collars), [Pockets](#pockets)
- [Blouses](#blouses), [Coats](#coats), [Jackets](#jackets), [Dresses](#dresses),
  [Jumpsuits](#jumpsuits), [Sheaths](#sheaths), [Pants](#pants), [Skirts](#skirts),
  [Accessories](#accessories)
- [How to](#how-to)
- [The design sheet: saving and printing](#the-design-sheet-saving-and-printing)
- [Files](#files)
- [Messages](#messages)
- [The full version](#the-full-version)

## Read this first

**These end the program at once**, and you lose your choices:

- **Back** on the measurement screen ("Run-time error '53': File not found").
- **Next** with any measurement box emptied ("Run-time error '13': Type mismatch").
- Ticking a pocket's **Flap** while its Height and Width boxes are empty (error 13). See
  [Pockets](#pockets).
- **Print Design Sheet on the Accessories screen** (no message).
- On Accessories, emptying the Templates **Finished Width** box and then choosing a shape
  (error 13).

Also:

- **Nothing is kept when you close the program.** Start it again and every choice is back to its
  default.
- **You can't type your own measurements.** The demo ignores typing on that screen.
- **There is no way back** to the measurement screen except to close and start again.
- **There is no help file.** Help > Contents and the **?** button say "Cannot find
  'Boutique.HLP'. Do you want to find this file yourself?" Press No.
- **Greyed choices and drawings can lag behind what you clicked.** If a choice you expect is
  greyed, or a drawing looks wrong, click a neighbouring choice and then the one you want, or
  restart.

## Getting and installing it

The maker's demo download is kept by the Internet Archive:
<https://web.archive.org/web/20020325022537id_/http://www.wildginger.com:80/demo/pmbdemo.exe>
(11,211,496 bytes, SHA-256
`dd0f1ae9b5a7cdd59760e2fef712cb56b99830350157e1cb5bb9cfd6058bf858`). It asks for no key,
password or dongle.

It is a 32-bit Windows installer. The maker listed Windows 98, NT, 2000, ME and XP for the full
program. The demo also installs and runs under Wine 11.

1. Run `pmbdemo.exe`. The installer is titled "Pattern Master: Boutique 2.0 Demo".
2. Press **Next** on the welcome page, **Next** on the blank page, and **Next** again to accept
   the folder `C:\BoutiqueDemo` (or **Browse...** for another).
3. Press **Next**, wait, and press **Finish**.

You get a desktop shortcut "Boutique 20 Demo" and a Start menu entry.

**Under Wine**, turn on a virtual desktop before you start (`winecfg` > Graphics > Emulate a
virtual desktop, 1024 x 768). Without it the main window comes out only about 772 x 455. To
print, see the note under [Printing](#printing-the-design-sheet).

## Starting

The shortcut opens **Welcome to Pattern Master: Boutique Demo**, with four buttons:

| Button | What it does |
|---|---|
| Boutique 2.0 Demo | the program |
| Pattern Editor Movie Demo | a movie of the full version's Pattern Editor |
| Yardage Calculator Movie Demo | a movie of the full version's Yardage Calculator |
| Exit | closes |

`Boutique20Demo.exe` in the program folder starts the program without the menu.

**The movie buttons can fail** with "Run-time error '53': File not found" (they do under Wine).
The movies can be played directly: from the program folder run `Movies\Scplayer.exe` with the
movie's name, for example `Movies\Scplayer.exe Movies\Yardage.scm`. There are three:
`PatternEditorProject.scm`, `Yardage.scm` and, not on the menu, `PrintStyle.scm` (printing).

## The measurement screen

This comes first. The demo's chart is fixed and called **Sample Measurements**. Press **Next**
to design.

| Item | Notes |
|---|---|
| First Name, Last Name | Sample, Measurements |
| Date Entered | today. The arrow drops a calendar with left and right month arrows. The design sheet's "Date:" stays today's date even if you pick another here |
| Buttocks, Abdomen | Very Flat, Flat, Average, Round, Very Round. **These work** in the demo |
| Back | ends the program (see above) |
| Next | goes to the design screen, on Blouses |

Delete removes digits from a box, but you can't type new ones, so leave them alone.

Click a measurement box and a photo of the tape on a body appears at top right, with an
instruction. This is the nearest thing the demo has to a manual:

| Measurement | Sample | How the program says to take it |
|---|---|---|
| **Bodice Front** | | |
| Center Front Length | 15.5 | base of the neck at the "wishbone" to the natural waist; about 1.5" shorter than Center Back Length |
| Front Shoulder Width | 13.25 | shoulder point to shoulder point across the front; .5" to 2" less than the back width (more on rounded shoulders) |
| Front Shoulder Slope | 18 | shoulder point to the center front at the natural waist, diagonally; about 1" longer than Back Shoulder Slope |
| Shoulder Length | 5 | base of the neck at the center of the neck (seen from the side) to the shoulder point |
| Bust Circumference | 40 | around the chest, over the bust points, parallel to the floor |
| Under Bust | 34 | around the chest directly under the bust; used for the bust cup |
| Shoulder to Bust Point | 11 | from the shoulder where it meets the neck to the apex of the bust |
| Bust Point to Bust Point | 7.5 | apex to apex |
| **Bodice Back** | | |
| Center Back Length | 17 | the bone at the back of the neck to the natural waist; about 1.5" longer than Center Front |
| Back Shoulder Width | 15.5 | shoulder point to shoulder point across the back; about .5" more than the front |
| Back Shoulder Slope | 17.5 | shoulder point to the natural waist |
| Neck Circumference | 12.5 | |
| Natural Waist | 30 | around the natural waist, parallel to the floor; used for all garments but pants and skirts |
| **Skirts/Pants** | | |
| Skirt/Pant Waist | 32 | where you like to wear skirts and pants; the same as Natural Waist if no lower |
| CF/Waist to Floor | 41.5 | skirt/pant waist to floor down the center front, with or without shoes |
| CB/Waist to Floor | 42.5 | the same down the center back |
| Hip Circumference | 42 | around the fullest part, parallel to the floor; use the thighs if larger |
| Hip Depth | 7 | skirt/pant waist to the fullest hip, down the side; sets the back waist darts |
| Knee Depth | 22 | skirt/pant waist to the crease of the knee |
| Crotch Depth | 10.5 | sitting on a flat surface, skirt/pant waist to the surface, along the side |
| **Sleeves** | | |
| Shoulder to Wrist | 24 | shoulder point, across the slightly bent elbow, to the wrist bone |
| Bicep Circumference | 11 | fullest part of the upper arm, arm slightly bent |
| Wrist Circumference | 6 | over the wrist bones |
| **Dresses/Jumpsuits** | | |
| Sideseam Length | 42 | natural waist to floor down the side; sets blouse, coat, jacket, jumpsuit and sheath lengths |

Units are inches. The maker's Knowledge Base gives the Front Shoulder Slope as only .25" to .5"
more than the back one, not the 1" the program says.

## The design screen

The title bar reads "Pattern Master: Boutique v. 2.2 Demo   Chart: Sample Measurements".

- **Left:** the category buttons: Blouses, Coats, Dresses, Jackets, Jumpsuits, Pants, Sheaths,
  Skirts, Accessories. The open category shows **part icons** under its name (Bodice or Torso,
  Sleeve, Collar, Pocket, Skirt or Pants). The buttons move as you change category.
- **Middle-left:** the choices for that part.
- **Top right:** the **pattern pieces**. The blue outline is usually the front and the green the
  back; red and purple are extra pieces. The coloured outline is the cutting line; black lines
  are sewing lines, darts and hems.
- **Below:** Fit Options, Armhole Shape, Settings, and the **garment sketch** (front view).

Every choice redraws at once; there is no Apply button. On a slow machine wait a few seconds.

### Menus

| Menu | Commands |
|---|---|
| File | **Exit** (closes without asking). There is nothing else: no New, Open, Save or Print |
| View | Zoom All, Zoom Window, Show Full Screen, Show Small Screen, Show/Hide Sloper |
| Help | Contents (no help file), Technical Support, About Boutique 2.0 |

**Technical Support** gives the maker's 2001-era telephone, fax and e-mail details and office
hours; **Done** closes it. Don't expect them to work now. **About** gives "Version 2.2" and the
authors.

### Toolbar

From left to right. All but Help are greyed on the measurement screen.

| Button | What it does |
|---|---|
| Zoom All (four arrows) | fit all the pieces in the drawing area again |
| Zoom Window (magnifier) | then drag a box on the pieces |
| Show Full Screen | the pieces fill the window |
| Show Small Screen | back to the normal layout |
| Show/Hide Sloper (square) | draws the basic fitting block in **red** over the pieces, to compare your style with the plain fit |
| Print Design Sheet (blue **i**) | [writes and shows the design sheet](#the-design-sheet-saving-and-printing). **Not on Accessories** |
| Help (**?**) | looks for the missing help file |
| Seam Allowances | 0, 0.125, 0.25, 0.375, 0.5, **0.625**, 0.75, 0.875 or 1 in. The cutting line moves at once; at 0 the outer line disappears |

The program's strings also list metric seam allowances of 0 to 3 cm and an IN/CM units choice; the demo shows only inches.

Right-clicking, double-clicking and the mouse wheel do nothing on the pieces.

### Lettering on the pieces

Zoom in (Zoom Window) to read it. A main piece says "Pattern Master: Boutique v. 2.0 / Wild
Ginger Software, Inc. / Copyright: 1998-2000", the chart name, the piece's name (Front, Back)
and the date; smaller pieces have the chart, name and date. "Place On Fold" marks a fold edge.

## Controls shared by the garments

### Fit Options

The box lists **No Ease, Very Close, Close, Fitted, Semi Fitted, Loose, Very Loose**. Choosing
one fills **Chest Ease** (0 to 15 by 0.5), **Waist Ease** (0 to 10 by 0.25) and **Hips Ease**
(0 to 15 by 0.5). Change one of these yourself and the Fit box goes blank.

Ease in inches, chest / waist / hips:

| Fit | Blouses | Coats | Jackets |
|---|---|---|---|
| No Ease | 0/0/0 | 0/0/0 | 0/0/0 |
| Very Close | 2/1.5/2 | 4/1/4 | 3/2/3 |
| Close (default) | 3/2/3 | 6/3/6 | 4/2.5/4 |
| Fitted | 4/2.5/4 | 8/5/8 | 5/3/5 |
| Semi Fitted | 5/3/5 | 10/7/10 | 6/3.5/6 |
| Loose | 6/4/6 | 12/9/12 | 7/4/7 |
| Very Loose | 7/5/7 | 14/10/14 | 8/4.5/8 |

"Close" is 3/0.5/3 on Dresses, Jumpsuits, Pants and Skirts, and 3/2/3 on Sheaths.

### Settings (bodices)

Inches. Defaults are for a Blouse.

| Box | Default | Range | Effect |
|---|---|---|---|
| Button Size | 0.5 | 0.125 to 1.5 by 0.125 | size of button marks and width of the overlap |
| Num. Buttons | 5 | 2 to 30 | number of button marks |
| Neckline Depth | .25 | -0.5 to 1.5 by 0.25 with a Jewel neck; whole numbers from 5 up with the lower necklines | lowers the neckline |
| Neck Width | .25 | 0.25 to 2 by 0.25 | widens the neck opening |
| Armhole Depth | 0 | -1 to 4 by 0.25 | deeper armhole (negative: shallower) |
| Shoulder Pad | 0 | 0 to 1.25 by 0.25 | raises the shoulder line |

Pick a value from the list, or click in the box and use the Up and Down arrow keys. Typing a
new number does not change the hem length box. The group is greyed on the Sleeve, Collar,
Pocket and dress Skirt panels.

**Choices carry over** when you change silhouette. After a Scoop or V neck, a later Jewel neck
shows Neckline Depth 0.5 instead of .25.

### Armhole Shape

Choose **Front** or **Back**, then nudge that armhole curve with the four arrow buttons.
**Reset** puts it back. Each click moves it very little; several are needed to see a change.

## Sleeves

Click the **Sleeve** part icon. With nothing chosen the drawing area is empty. Choose a
**Silhouette**; which ones are live depends on the bodice (tables under each garment).

| Silhouette | What it draws | Lengths | Cuffs | Boxes |
|---|---|---|---|---|
| Fitted | close sleeve with elbow dart | Bracelet only | No Cuff | Sleeve Cap Height |
| Semi Fittted (so spelled) | tapered straight sleeve with hem | all | all | Hem Circumference (9), Cap Height, Cuff Width |
| Puff | gathered top and bottom | all | all | Cap Height, Gather Ratio, Cuff Width |
| Full | straight, wide at the wrist | all | all | Cap Height, Gather Ratio, Cuff Width |
| Two Piece | upper and under sleeve with vent | Bracelet | No Cuff | Cap Height |
| Leg O' Mutton | full cap, fitted forearm with dart | fixed | No Cuff | Cap Height |
| Petal | two overlapping short pieces | fixed | No Cuff | Cap Height |
| Circular | a cut circle | all | No Cuff | none |
| Bell | flared, Short at first | all | all | Cap Height, Cuff Width |
| Bishop | full lower sleeve, curved hem, Short at first | all | all | Cap Height, Cuff Width |
| Set In | plain set-in sleeve with hem, Short at first | all | No Cuff | Hem Circumference (12), Cap Height |
| Shirt | straight sleeve, Bracelet at first | all | all | Cuff Width |
| Knit | tapered sleeve, Bracelet at first | all | No Cuff, Knit | Hem Circumference, Cap Height, Cuff Width |
| Cap | very short cap piece | fixed | No Cuff | Cap Height |
| Oversized | for the oversized bodices | Elbow or Bracelet | | |
| Raglan, Kimono | go with the bodices of the same name | | | |
| Armhole Facing | the sleeveless finish: front and back facing pieces | none | none | none |

- **Lengths:** Short, Elbow, Three Quarter, Bracelet, Extended (shortest to longest).
- **Cuffs:** No Cuff; Barrel (rectangle with button extension); French (double-depth
  rectangle); Knit (short rectangle); Western (pointed, scalloped edge). With a cuff you can
  tick **Placket** for a separate placket strip.
- **Finished Hem Circumference** 4 to 13; **Sleeve Cap Height** -0.5 to 1.5 by 0.25 (0);
  **Gather Ratio** 2 to 5 by 0.5 (3); **Finished Cuff Width** 0.5 to 5 by 0.5 (2).

The maker says that on sleeve pieces the **front is on the right**.

## Collars

With **No Collar** the drawing area shows the front and back **facing** pieces for the
neckline. Which collars are live depends on the **neckline** chosen on the Bodice or Torso part:

| Neckline | Collars besides No Collar |
|---|---|
| Jewel | Straight, Mandarin, Flat, Square, Wing Tip, Turtleneck, Tab, Hood, Knit Band |
| Scoop | Mock Cowl |
| V-Neck | Front V-Neck, Sailor |
| Lapel | Notched (chosen for you; No Collar greys) |
| Shawl | Shawl (chosen for you) |
| Wing Shawl | Wing Shawl (chosen for you) |
| Bateau, Boat, Sweetheart, Square | none |

**If collars are missing**, go to the bodice, click another neckline, then click the one you
want. Just after starting, Turtleneck and Tab are greyed for Jewel until you do this. On
dresses and jumpsuits, after changing silhouette every collar is greyed until you do.

| Collar | Pieces |
|---|---|
| Straight | "Collar" and "Stand Collar" |
| Mandarin | "Stand Collar" |
| Flat | curved "Collar" that lies flat |
| Square | flat "Collar" with square corners |
| Wing Tip | "Wing Tip Collar" and "Stand Collar" |
| Turtleneck | bias rectangle with a fold line |
| Tab | "Under Tab", "Upper Tab", "Collar"; the sketch shows a buttoned tab |
| Hood | "Hood" with a dart |
| Knit Band | "KnitBand Collar" rectangle |
| Mock Cowl | bias rectangle |
| Front V-Neck | curved collar piece |
| Sailor | large square back collar |
| Notched | collar, front facing with lapel, back facing |
| Shawl, Wing Shawl | front facing with the collar in one |

- **Style Line** Straight or Curved (bows the outer edge), **Collar Points** 1 to 3 by 0.5
  (depth at the points) and **Collar Spread** -4 to 4 by 0.5 (how far the tips angle out) work
  only for **Straight** and **Tab**.
- **Collar Width at Center Back** 0.5 to 6 by 0.5 (2). Greyed for Mandarin, Hood, Mock Cowl,
  Front V-Neck and Sailor.

The program's strings also name a "Peter Pan" collar, which is not on any screen.

## Pockets

Two columns: **Lower Pockets** (No Pocket, Patch, Welt, Chevron, Bellows, Cargo, Inseam, Lined
Inseam, Trouser, Western, Scoop) and **Upper Pockets** (No Pocket, Patch, Welt, Chevron, Cargo,
Bellows). Each has a **Flap** box and **Height** (5) and **Width** (4) boxes. Lined Inseam,
Trouser, Western and Scoop are greyed on Blouses, Coats, Jackets and Sheaths.

- Patch and Welt pieces look alike (rounded lower corners). Chevron is pointed, Bellows has two
  fold lines, Cargo has one cut corner.
- **Flap** adds a pointed flap piece. It is greyed for lower Cargo and the in-seam pockets.
- Inseam is a half-round "Lower Sideseam Pocket" bag. Lined Inseam gives "Pocket Bag", "Pocket
  Facing" and "Pocket Backing" (with a stray large circle, a drawing fault). Trouser, Western and
  Scoop give "Pocket Bag" and "Trouser Pocket", "Western Pocket" or "Scoop Pocket". These have no
  Height, Width or Flap.
- The sketch shows upper pockets and in-seam openings; a lower patch may not appear on it.
- Height and Width are **typed**: click a box, type, then click the other one.

**The trap.** Choosing lower Cargo or Inseam (and the other pockets with no size) **empties the
lower Height and Width boxes**. If you then choose Patch or another sized pocket you get "Please
enter pocket height." Press OK, **click each box and type both numbers**, then choose No Pocket
or another pocket and your pocket again to draw it. **Do not tick Flap while a box is empty:**
the program ends with error 13.

## Blouses

Parts: Bodice, Sleeve, Collar, Pocket. At first: Blouse, Jewel, Side/Waist, No Yoke, Dart
Length 4 front and 6 back, hem length 24, Single Breasted, Close fit.

### Silhouette

"Darts greyed" means the whole group. "No yokes" means only No Yoke is left.

| Silhouette | Shape | Greyed, and other points |
|---|---|---|
| Blouse | bust dart, two waist darts front and back, back shoulder dart | nothing |
| Sleeveless Blouse | as Blouse | nothing |
| Casual Blouse | no back shoulder dart | Bateau, princess darts, yokes |
| Yoked Blouse | back and front yokes, back center pleat strip, gathers below the yoke | all necklines but Jewel; darts; yokes (built in); Armhole Depth |
| Shirt | one front waist dart, shirt-tail hem | Bateau; darts; yokes |
| Casual Shirt | no darts, sloped shoulder, shaped sides | Bateau, Boat; darts; yokes; Armhole Shape |
| Oversized Shirt | boxy, rounded shirt-tail | Bateau, Boat; darts; yokes; armhole controls |
| Tank | no darts | Bateau; darts |
| T Shirt | straight sides, no darts | Bateau; darts; yokes; Armhole Shape |
| Vest | waist darts | Bateau |
| Weskit | pointed front hem | Bateau |
| Raglan | raglan seams from neck to underarm | all necklines but Jewel and V-Neck; Waist darts only; yokes; armhole controls. **Flare** works |
| Kimono | sleeve in one with the bodice | Bateau, Boat; Waist darts only; yokes; armhole controls. **Flare** works |
| V-Hem | pointed front hem | Bateau |
| Classic Vest | one waist dart to the hem, pointed front | Bateau; Waist darts only; hem length |
| Swing | A-line, back shoulder dart, no waist darts | darts; yokes; Armhole Depth. **Flare** works (5) |
| Sundress | straight top edge, separate strap piece | all necklines; Side/Waist, French and Waist darts only; yokes; armhole controls |
| Halter | short back band, halter front, facing piece | Bateau, Boat, Lapel, Shawl, Wing Shawl; Side/Waist and French only; armhole controls. **Flare** works |

On Casual Blouse and Sundress, clicking a Darts choice brings greyed yokes (and Bateau and
Boat) back to life.

### Necklines

| Neckline | Effect | Greys |
|---|---|---|
| Jewel | round, close to the neck | |
| Scoop | deeper round; Neckline Depth becomes 5 | yokes |
| V-Neck | straight V; Depth 5 | yokes |
| Bateau | wide and shallow; the back dart goes | Neckline Depth, Neck Width, Shoulder Princess, yokes |
| Boat | wide, straight across | Neckline Depth, Neck Width, both princess darts, yokes |
| Sweetheart | two-part curve; Depth 5 | yokes |
| Square | square cut-out; Depth 5 | yokes |
| Lapel | lapel with roll line grows from the front | yokes |
| Shawl | long shawl collar in one with the front | yokes |
| Wing Shawl | shawl with a pointed wing | yokes |

### Darts

- **Side/Waist:** bust dart from the side seam, plus waist darts front and back.
- **French:** one long diagonal dart from low on the side seam, plus waist darts.
- **Waist:** waist darts only.
- **Shoulder Princess:** front and back split into center and side panels, seam from the
  shoulder (four pieces). Greys Bateau, Boat and yokes.
- **Armscye Princess:** the same with the seam from the armhole. Greys Boat and yokes.

### Yokes

Live only with a Jewel neck and darts that aren't princess. **Square** (straight seam),
**Pointed** (V), **Curved** add two yoke pieces. **Western** here is a long slanted panel down
the front.

### Lengths, flare and closures

- **Dart Length:** 2 to 7 by 0.25, Front (4) and Back (6); changes the waist darts.
- **CB/Neck to Hem Length:** 19 to 35 (24).
- **Flare:** 2 to 8, only where marked above.
- **Closures:**

| Closure | Front | Back | Buttons |
|---|---|---|---|
| No Closure | on fold | on fold | greyed |
| Single Breasted | overlap with button marks | seam | yes |
| Double Breasted | wider overlap, two rows | seam | yes |
| Front Zipper | center front seam | on fold | greyed |
| Back Zipper | on fold | seam | greyed |
| Side Zipper | on fold | on fold | greyed |
| Back Button | on fold | button marks | yes |

### Sleeves, collar, pockets

| Bodice silhouette | Sleeves offered |
|---|---|
| Blouse, Yoked Blouse, V-Hem, Swing | Fitted, Semi Fittted, Puff, Full, Two Piece, Leg O' Mutton, Petal, Circular, Bell, Bishop, Set In, Armhole Facing |
| Sleeveless Blouse | Armhole Facing |
| Casual Blouse | Semi Fittted, Bell, Bishop, Set In, Shirt, Knit, Cap |
| Shirt | Bell, Bishop, Set In, Shirt, Knit |
| Casual Shirt | Shirt, Knit |
| Oversized Shirt | Oversized |
| T Shirt | Knit |
| Raglan | Raglan |
| Kimono | Kimono |
| Tank, Vest, Weskit, Classic Vest, Sundress, Halter | none |

[Collars](#collars) follow the neckline; Sundress and Halter offer none. [Pockets](#pockets)
are the same on every blouse.

## Coats

Parts: Torso, Sleeve, Collar, Pocket. At first: Darted Classic, Jewel, Side/Waist, length 24,
Single Breasted, Close (6/3/6).

| Silhouette | Shape | Greyed, and other points |
|---|---|---|
| Darted Classic | back shoulder dart, bust dart, waist darts | nothing; Flare works |
| Darted Casual | no back shoulder dart, curved front hem corner | Bateau; no Shoulder or Armscye princess; Flare works |
| Box | straight, no darts; length becomes 20 | darts; Flare |
| Swing | A-line, back shoulder dart, Flare 5 | darts; Armhole Depth |
| Raglan | raglan seams, waist darts | Scoop, Bateau, Square, Lapel, Shawl, Wing Shawl; darts; armhole controls; Flare works |
| Cape | cape shape flaring from the neck | Bateau, Square; darts; Flare; armhole controls |
| Oversized | boxy, rounded shirt-tail | Bateau; darts; Flare; armhole controls |
| Kimono | sleeves in one with the body | darts; armhole controls; Flare works |
| Casual | straight, no darts | Bateau; darts; Flare; Armhole Shape |
| Panel | slanted back panel line, side panel piece, one front waist dart | darts; Flare |

- Necklines and darts act as on blouses. The princess choices here are "Princess Shoulder" and
  "Princess/Armscye"; they give four pieces and grey Dart Length. Bateau, Lapel, Shawl and
  Wing Shawl grey Princess Shoulder. There are no yokes.
- **Center Back/Neck to Hem Length:** 19 to 59.
- **Closures:** No Closure, Single Breasted, Double Breasted, Front Zipper.

| Coat silhouette | Sleeves offered |
|---|---|
| Darted Classic | Fitted to Set In (the first eleven in the sleeve table), Armhole Facing |
| Darted Casual | Semi Fittted, Bell, Bishop, Set In, Shirt, Knit |
| Box, Swing | Semi Fittted, Puff, Full, Two Piece, Circular, Bell, Bishop, Set In |
| Raglan / Oversized / Kimono | Raglan / Oversized / Kimono |
| Casual | Knit |
| Panel | Fitted, Semi Fittted, Puff, Full, Two Piece, Circular, Bell, Bishop, Set In |
| Cape | none |

## Jackets

The same silhouettes, lists, greying, sleeves, collars and pockets as [Coats](#coats), with
these differences:

- less ease (see [Fit Options](#fit-options));
- Darted Classic and Darted Casual draw a **back vent**;
- princess darts don't grey Dart Length;
- length 24 at first (Box 20).

## Dresses

Parts: Bodice, Sleeve, Collar, Pocket, Skirt. At first: Bodice, Jewel, Side/Waist, No Yoke,
Waist Length, Blousing 0, Single Breasted, Close (3/0.5/3). The sketch shows the whole dress.

### Bodice

| Silhouette | Shape | Greyed at first |
|---|---|---|
| Bodice | back shoulder dart, bust dart, a waist dart front and back | nothing |
| Sleeveless Bodice | same | yokes |
| Casual Bodice | no back shoulder dart | Bateau; Side and princess darts; Midriff, Empire; yokes |
| Raglan | raglan seams | necklines but Jewel and V-Neck; Side and princess darts; Midriff, Empire; yokes; Armhole Shape |
| Kimono | sleeve in one, two waist darts | Bateau, Boat; darts but Waist; Midriff, Empire; yokes; armhole controls |
| Sundress | straight top, strap piece | necklines; princess darts; Midriff, Empire; yokes; armhole controls |
| Halter | halter front, back band, facing | Bateau, Boat; Side and princess darts; Midriff, Empire; yokes; armhole controls |
| Yoked Bodice | pleat strip at center back, two yoke pieces | necklines but Jewel; darts but Waist; Drop Waist; yokes; Armhole Depth |

**Darts** are Side/Waist, French, **Side** (bust dart only), Waist, Shoulder/Princess and
Armscye/Princess. Darts and **Lengths** restrict each other:

| Darts | Waist Length | Midriff | Empire Waist | Drop Waist |
|---|---|---|---|---|
| Side/Waist, French | yes | greyed | greyed | yes |
| Side | yes | yes | yes | greyed |
| Waist, Shoulder/Princess | yes | yes | yes | yes |
| Armscye/Princess | yes | greyed | greyed | yes |

- **Waist Length:** ends at the waist. Blousing works.
- **Midriff:** ends above the waist and adds two curved midriff bands. Raise Waistline works.
- **Empire Waist:** ends under the bust. Raise Waistline works.
- **Drop Waist:** runs down to the hips with long double-pointed darts. Raise Waistline works.
- **Raise Waistline:** 1 to 4 by 0.5 (3) for Midriff and Empire; 0 to 5 by 0.5 (0) for Drop
  Waist. A higher number moves the seam up.
- **Blousing:** 0 to 4 (0), extra length above the waist. **Fault:** with Waist darts, 2 draws a
  large loop hanging from the front piece and 4 a round bite out of its lower corner. Look at
  the front piece before trusting it.
- **Closures:** as on blouses.
- **Necklines** draw as on blouses. All but Jewel grey yokes. Scoop, V-Neck, Sweetheart,
  Square, Lapel, Shawl and Wing Shawl grey Yoked Bodice; Bateau greys Raglan, Sundress, Halter,
  Yoked Bodice and Shoulder/Princess; Boat greys Raglan, Kimono, Sundress, Halter, Yoked Bodice
  and both princess darts.
- **Yokes** as on blouses.

### Skirt, with Waist Length or Midriff

| Silhouette | Pieces | Live controls |
|---|---|---|
| Darts | back and front with two darts each, back vent | Hemline Sweep, Dart Length |
| Pleats | back as Darts; the front piece comes out lopsided or broken, a drawing fault | Hemline Sweep, Dart Length |
| Gathers | two rectangles | Hemline Sweep |
| Gored | four gores | Hemline Sweep |
| Circle | one curved piece | |
| Yoked | two darted yoke pieces and the skirt below them | the "Darts" group (Straight, Flared, Gathers, Gored), Dart Length |
| Knife Pleats | one long pleated rectangle | Number of Pleats (4 to 40 by 4), Pleat Depth (1 to 5 by 0.5) |

**Hemline Sweep** is Straight or Flared. **Waist to Hem Length** is 17 to 42 (22). **Dart
Length** is 4 front, 6 back.

### Skirt, with Empire Waist or Drop Waist

The Skirt part shows a **different panel**: Silhouette **Straight** (at first), **Flared**,
**Gathers**, **Gored**, **Flared Gored** and **Knife Pleats**; Waist to Hem Length; **Flare** (1
to 10, 5 at first); and the two Pleats boxes.

| Silhouette | Pieces | Notes |
|---|---|---|
| Straight | back and front | with darts on Empire, plain on Drop Waist |
| Flared | A-line back and front | Flare works |
| Gathers | rectangles for gathering | |
| Gored | four panels: Skirt Back, Side Back, Side Front, Front | |
| Flared Gored | four flared gores | Empire only; greyed on Drop Waist. Flare works |
| Knife Pleats | one pleated piece | Drop Waist only; greyed on Empire |

**After changing the bodice Length, click the skirt silhouette you want again.** The new panel
can show its first choice selected while the drawing still follows what you chose in the other
panel, and the front piece can come out lopsided.

### Sleeves, collars, pockets

- Bodice and Yoked Bodice: Fitted to Set In, and Armhole Facing. Sleeveless Bodice: Armhole
  Facing. Casual Bodice: Semi Fittted, Bell, Bishop, Set In, Shirt, Knit, Cap. Raglan and
  Kimono: their own. Sundress and Halter: none.
- Collars: as [above](#collars) (click a neckline after changing silhouette). Sundress: none.
- Pockets: **every** lower pocket is offered, including Lined Inseam, Trouser, Western and
  Scoop.

## Jumpsuits

Parts: Bodice, Sleeve, Collar, Pocket, Pants. The sketch shows bodice and legs together.

### Bodice

Silhouettes as for Dresses, plus:

- **Overalls:** full-length bib front and back with a strap piece. Darts, Lengths, Necklines and
  Yokes are greyed. No sleeves or collars.
- **Coveralls:** front and back in one with the legs, no waist seam. Darts, Lengths and Yokes
  greyed; all necklines work. Sleeves: Semi Fittted, Bell, Bishop, Set In, Shirt, Knit, Cap.

**Lengths** are only **Waist** and **Midriff**. Midriff greys the Casual, Raglan, Kimono,
Sundress, Halter and Yoked silhouettes and the Side/Waist, French and Armscye darts. Darts,
necklines, yokes, Blousing and closures are as for Dresses.

### Pants

| Silhouette | Shape | Greyed |
|---|---|---|
| Slacks (at first) | back, front, fly facing strip | |
| Trousers | longer back crotch | |
| Culottes | wide legs | Pleats, Finished Hem Circumference |
| Pull On | wide legs with slanted lines to the ankle | darts, Crotch Curve, Dart Length |
| Jeans | as Slacks | darts, Dart Length |
| Skort | adds an overskirt panel | Pleats, Finished Hem Circumference, Shorts. Greys the last four lower pockets |

Lengths, darts, Crotch Curve and the other boxes work as under [Pants](#pants). There is no
Waistline group, and "Pant Leg Style" (Straight, Tapered) is greyed for all six.

## Sheaths

A one-piece dress from shoulder to hem. Parts: Torso, Sleeve, Collar, Pocket. At first: Sheath,
Side/Waist, Jewel, length 39, Flare 0, Single Breasted, Close (3/2/3).

| Silhouette | Shape | Greyed, and other points |
|---|---|---|
| Sheath | darts front and back, back vent | nothing |
| Casual | no back shoulder dart, rounded hem corner | Bateau; princess darts |
| Sleeveless | as Sheath | nothing |
| Oversized | straight, no darts, rounded hem | Bateau, Boat; darts; Flare; armhole controls |
| T-Shirt | straight, no darts | Bateau; darts; Flare; Armhole Shape |
| Tank | waist darts, no vent | Bateau; darts; Flare |
| Jumper | waist darts, deeper armhole | darts; Armhole Depth |
| Tent | very wide A-line, curved hem, Flare 10 | darts; Armhole Depth |
| Raglan | raglan seams | necklines but Jewel and V-Neck; darts; armhole controls |
| Kimono | sleeves in one | Bateau, Boat; darts; armhole controls |
| Sundress | straight top, strap | necklines; Side/Waist, French, Waist only; armhole controls |
| Halter | halter front, short back, facing | Bateau, Boat; Side/Waist, French only; armhole controls |
| Yoked | two yoke pieces, back center pleat | necklines but Jewel; Waist darts only; Flare |

- Darts: Side/Waist, French, Waist, Shoulder/Princess (greys Bateau, Boat), Armscye/Princess
  (greys Bateau). The princess choices give four long panels.
- Hem length 33 to 59. **Flare** 0 to 10; 10 on a Sheath makes a very wide skirt.
- Closures as on blouses. No yokes group and no separate skirt.
- Sleeves: Sheath, Tent, Yoked: Fitted to Set In, and Armhole Facing. Casual: Semi Fittted,
  Bell, Bishop, Set In, Shirt, Knit, Cap. Sleeveless, Jumper: Armhole Facing. Oversized:
  Oversized. T-Shirt: Knit. Raglan, Kimono: their own. Tank, Sundress, Halter: none.

## Pants

Parts: Pants, Pocket. There is no Settings or Armhole Shape group. At first: Slacks, Pants
length, Waistband, Darts, 2 Front Darts, 2 Back Darts, L Shaped, Finished Hem Circumference 15,
Waistband Width 1.5, Crotch Ease 1, Close (3/0.5/3).

| Silhouette | Shape | Waistlines offered | Greyed |
|---|---|---|---|
| Slacks | back, front, waistband, fly facing | all four | |
| Trousers | longer back crotch | all four | |
| Culottes | wide straight legs | all four | 2 Front Darts, Crotch Curve, Hem Circumference |
| Sweat Pant | wide pieces with casing | Elastic | darts, Crotch Curve |
| Jeans | casing at top (Elastic chosen) | all four | darts |
| Hip Huggers | lower waist | Waistband, Facing | darts |
| Skort | adds an overskirt panel | Waistband, Facing, Elastic Back | Pleats, back darts, Hem Circumference, Shorts |
| Yoked Jeans | adds a back yoke | Waistband | darts; Lined Inseam and Trouser pockets |
| Flared | flared legs | all four | Pleats, back darts, Hem Circumference, lengths |
| Pull On | waistband strip, plain legs | Elastic | darts |
| Hiking Pants | legs split into upper and lower pieces | Waistband, Facing | darts, lengths |
| Briefs | brief back and front, long band | Waistband, Elastic, Elastic Back | darts, lengths |

- **Lengths:** Shorts, Jamaica, Bermuda, Pedal Pushers, Toreador, Capri, Ankle, Pants, Floor,
  shortest to longest. Only the pieces change; the sketch stays full length.
- **Waistline:** Waistband (one long band), Facing (two curved facings), Elastic (casing on
  the leg tops, no darts, gathered sketch), Elastic Back (two short bands, no back darts).
- **Darts** or **Pleats** (pleats in the front; greys 1 Front Dart); 1 or 2 Front Darts; 2 or 3
  Back Darts. **Crotch Curve:** L Shaped or J Shaped.
- Finished Hem Circumference 10 to 21; Waistband Width 0.5 to 3 by 0.25; Elastic Width 0.25 to 3
  by 0.25; Crotch Ease 0.25 to 2 by 0.25; Flare 1 to 10 (Flared only); Dart Length 2 to 7.
- **Greyed choices stick.** After visiting Briefs, for example, 2 and 3 Back Darts can stay
  greyed on Slacks.

## Skirts

Parts: Skirt, Pocket. At first: Darts, Button Front, Waistband, 2 Front Darts, 2 Back Darts,
Straight, Waistband Width 1.5, Waist to Hem Length 22, Close (3/0.5/3). **Button Size** (0.5,
range 0.125 to 1.5) and **Num. Buttons** (5) are greyed until you click a different silhouette.

| Silhouette | Pieces | Greyed |
|---|---|---|
| Darts | back with vent, front with buttons, waistband | |
| Pleats | front has pleats | 1 Front Dart, Elastic |
| Gathers | two rectangles and waistband | darts, Facing |
| Gored | four gores and waistband | darts, Elastic |
| Circle | one curved piece and waistband | darts, Elastic, Facing, Hemline Sweep, buttons |
| Jeans | front, back, back yoke, waistband | darts, Facing, Elastic |
| Yoked | darted yokes, lower back and front, waistband | darts, Hemline Sweep |
| Knife Pleats | one pleated piece and waistband; closure set to Zipper | Button Front, Wrap Front, darts, Facing, Elastic |
| Pull On | back, front, casing strip; Zipper and Elastic chosen | Waistband, Facing, darts |

- **Yoked Skirts** (with Yoked only): Straight, Flared, Gathers, Gored for the lower part.
- **Hemline Sweep:** Straight, or Flared (one dart per piece, A-line).
- **Closures:** Button Front, Wrap Front (wide overlap), Zipper.
- **Waistline:** Waistband, Facing, or Elastic (greys back darts). The choice stays when you
  change silhouette.
- Waist to Hem Length 17 to 42. Every pocket is offered.

## Accessories

One panel, with no part icons, fit options or sketch. **Don't press Print Design Sheet here: it
ends the program.** Nothing made on this screen can be saved or printed.

Each group keeps its own dot, so several can look selected; the drawing is the **last one you
clicked**. Typing a new number does not redraw: click the shape again (if it already has the
dot, click another in the group first). Typing works in these boxes.

| Group | Choice | What you get |
|---|---|---|
| Hats | Hat | one gore, cut on the fold, with seam and hem notes |
| Hats | Beret | "Beret Top" circle and "Beret Band" with casing |
| Outerwear | Mittens | sizes S, M, L nested, cut 4 |
| Outerwear | Slippers | upper and sole in S, M, L, with elastic placement line |
| Bibs | Square | "Square Bib" and "Strap" |
| Bibs | V | "Bib Back" and "Bib Front" |
| Ruffles and Sashes | Straight | long lens-shaped ruffle |
| Ruffles and Sashes | Circular | "Circular Ruffle", a ring with one cut |
| Ruffles and Sashes | Sash | pointed strip |
| Templates | Points | strip of four points |
| Templates | Scallops | strip of four scallops (Depth greyed) |

- **Around Forehead** (22) sizes the hat and beret.
- Ruffles and sashes: **Finished Width** (2), **Finished Length** (10), **Gather Amount** 1.5 to
  5 by 0.5 (3; greyed for Circular and Sash).
- Templates: **Width** of one point or scallop (3), **Depth** (3), **Finished Width** of the
  whole edging (120). The strip is labelled with "Cut" = Finished Width / (4 x Width), **not
  rounded**: 50 and 6 gives "Cut 2.083333", so cut 3.
- Hats, mittens, slippers and templates carry their own seam notes; bibs use the toolbar's seam
  allowance.

## How to

**Draft a blouse.** Start, press Next, and on Blouses > Bodice pick silhouette, neckline, darts,
yoke, length, closure and fit. Click Sleeve, Collar and Pocket in turn and choose. Click back on
a part icon at any time to change it.

**Look closely at the pieces.** Show Full Screen, then Zoom Window and drag. Zoom All fits them
again; Show Small Screen brings the choices back.

**Compare with the basic fit.** Press Show/Hide Sloper. The red block shows where your style
departs from the fitting shell.

**Keep a design.** Press the blue **i**, then copy `DesignFile.dxf` out of the program folder
under a new name before you press it again. To remake the style later, choose the settings
listed in it by hand.

**Start over.** File > Exit and start again.

## The design sheet: saving and printing

### The file

Pressing **Print Design Sheet** writes `DesignFile.dxf` into the program folder
(`C:\BoutiqueDemo`), over the last one, and opens the print window. There is no file dialog and
no message. The file is written whether or not you print, and it stays when you close the
program. **The demo cannot open it again**, or any other file.

It is an ASCII **AutoCAD R11/R12 DXF** (`AC1009`), written by the program's CAD control. It
holds:

- the front sketch, as blocks named after the program's symbols (`BLOUSE`, `NECKSNG1`,
  `DART1` and so on), inserted at 0,0;
- one TEXT line per setting, `Name = value`;
- extended data under the application name `WILDGINGER`;
- **no pattern pieces**: no outlines, seam lines or piece names.

The sketch is a picture at its own small scale, not to size. Seam allowance and hem length
change only the text, not the sketch.

A heading gives "Pattern Master: Boutique v. 2.0", the maker, "Copyright: 1998-2001", "Style
Name:" (empty), "Date:" (today) and "Chart:". The settings follow, and lines that don't apply
are left out: Garment Type, Style, Darts, Closure, Neckline, Yoke, lengths, sleeve, pocket and
collar details, dart lengths, Seam Allowance, Hem Allowance (2), Facing Width (2), the three
eases and Fit Level.

**Check the sheet against the screen:**

- On dresses and jumpsuits, a line such as `Skirt Style =`, `Skirt Closure =`,
  `Pant Style =` or `Pant Length =` is **empty until you have clicked that control**, even
  though the screen shows a choice. Click each choice you care about before pressing **i**.
- On Pants it says `Length = Ankle` until you click a length, although "Pants" is selected.

### Printing the design sheet

The window "Print: DesignFile" fills the screen and shows the page. It needs a printer
installed in Windows. It prints only this sheet; the demo has no command to print the pieces.

| Control | Choices |
|---|---|
| Scale | **Full Scale** (default; 1 DXF unit is 1 inch), Half Scale, Quarter Scale, Fit to Paper |
| Tile Select, Piece Select, rotate, previous, next | greyed for this one-page sheet |
| All to Black | black instead of the drawing's blue |
| Line weight | Normal, Medium, Bold |
| Page setup button | Windows Print Setup: printer, paper, portrait or landscape |
| Printer button | box "Print" with drawing, printer, pages and page area, "Are you ready to print?" Yes prints; Cancel closes |
| X | closes the window |

The paper gets corner crop marks and the footer "DesignFile -- Col: 1  Row: 1 -- 1 of 1".

**Under Wine**, if the preview is grey and the Print box says "Pages: 0" with a PostScript
printer you set up by hand, the printer's value under
`HKCU\Software\Microsoft\Windows NT\CurrentVersion\Devices` must name `wineps.drv`, for example
`wineps.drv,FILE:`.

## Files

In `C:\BoutiqueDemo`:

| File or folder | What it is |
|---|---|
| `Boutique20Demo.exe` | the program |
| `BoutiqueDemoWelcome.exe` | the welcome menu |
| `DesignFile.dxf` | the last design sheet |
| `Drawings\` | symbol drawings for the sketches, mittens and slippers (`.vcd`, Visual CADD drawings) |
| `Movies\` | the three movies (`.scm`, Lotus ScreenCam) and their player `Scplayer.exe` |
| `Error.txt` | error log; Print Design Sheet on Accessories adds a line with error 438 |
| `BACKUP\`, `INSTALL.LOG`, `UNWISE.EXE` | installer's files; `UNWISE.EXE` uninstalls |
| `PMOpening.wav` | a sound |

## Messages

| Message | Cause |
|---|---|
| Cannot find 'Boutique.HLP'... | Help; there is no help file |
| Run-time error '53': File not found | Back (ends the program), or a movie button |
| Run-time error '13': Type mismatch | an emptied box; ends the program |
| Please enter pocket height. | see [Pockets](#pockets) |
| Please enter an around head measurement. / ruffle length. / ruffle width. / sash length. / sash width. / width of points. / depth of points. / width of scallops. | an empty box on Accessories; OK and fill it |

The program's strings also hold "Please enter gather amount.", "Unable to calculate. This
generally means that there is an error in the measurement chart or a setting..." and "An
unanticipated error has occured.  See Error.txt for details.".

## The full version

None of this is in the demo.

### What it was

Sold on CD with a User Guide; Boutique version 2 cost US$195. It needed a
password, printed on a sticker on the CD case. It ran on Windows 98, NT, 2000,
ME or XP, VGA at 800 x 600 or better, 64 MB of RAM and 65 MB of disk. Sister
programs were Tailor Made (men) and Child's Play (children).

It added: your own measurement charts; saving patterns as DXF; printing the
pieces full size; a **Pattern Editor**; a **Yardage Calculator**; garment construction sheets as
PDF; a "Measurement Coach" that questions unlikely measurements; a manual with measuring
pictures and standard size charts; and a help file. A full installation is in `Boutique20` with
`Welcome.exe`, `Boutique20.exe`, `PEditor.exe`, `Yardage.exe`, `styles.mdb` (the charts; back it
up), a `Drawings` folder needed by Accessories, and `Construction Sheets.pdf`.

### Charts

About 25 measurements to a chart, up to 2000 charts. All boxes must be filled.
There are two ways of measuring: **parallel**, when the levels of bust, waist and hip are
parallel to the floor, and **tilted**, for example for a waistband worn above or below the belly. The status bar shows "Figure: Parallel" and "Units: Inches".

### The design window

Menus **File, View, Utilities, Help**; a status bar with chart, figure, units and seam
allowance; a toolbar with more buttons than the demo's, including a floppy disk and a printer. **Utilities > Settings** sets the ease of the red fitting shell, and "Always start
printing with print setup". **File > Show Welcome Screen** returns to the menu
of programs.

### Saving

1. Make the style, then go to the **Show All Patterns** screen. A box asks for a pattern name.
   This only labels the pattern; **it does not save**.
2. There, choose **File > Save**, pick a folder, and Save.
3. You get **one DXF per box on that screen**: a name "Blouse14" with bodice, sleeve and collar
   gives `Blouse14torso.dxf`, `Blouse14sleeve.dxf`, `Blouse14collar.dxf`. The design sheet is
   saved as well.
4. **A saved pattern can't be opened again on the style screens**, only in the Pattern Editor or
   Yardage Calculator. To change a style, build it again from its design sheet.

The maker says the files are standard DXF that other CAD programs can read.

### Printing patterns

- Choose **Print Patterns** from the menu or toolbar. Set the scale, set up the printer, arrange
  the pieces, press Print.
- The window shows one part at a time ("Print: Torso", "Print: Sleeve"...); the blue arrows go
  to the next. Red dashed lines cut the preview into sheets.
- With **Piece Select** on, click a piece (it turns red), drag it, or press **Rotate**. With
  **Tile Select** you click sheets, which turn pale yellow; the maker advised sending
  a page or two at a time to printers short of memory "using our Tile feature".
- Letter or legal sheets carry registration marks and numbers for taping together. Banner or
  continuous paper, wide printers and plotters work too.
- If pieces can't be moved, open Print Setup first, or change the "Always start printing with
  print setup" setting.
- To print a saved pattern, open it in the Pattern Editor. If little x marks show round a piece,
  draw a selection window round that whole piece and press **Group Patterns**, two or three
  times if need be; ungrouped pieces break up when moved.
- If only the bodice shows, press the blue arrows. Pieces that look "like pick-up-sticks" mean a
  wrong or missing measurement.

### Pattern Editor

A CAD editor for changing the drafted pieces: style lines, color blocking, moving darts,
necklines, facings, asymmetry. It cannot regrade a pattern to another size. Open saved `.dxf` files in it; several can be merged, with a choice to ungroup.

**Screen**: menus **File, Edit, Create, Tools, Snap, Zooms, Measure, Utilities,
Help**; a toolbar of open, new, save, print, undo, line, curve and the tools; a second toolbar
at the left (Zoom All, Zoom Window and others); a **command line** that prompts for each step;
and a panel at the right with a box and **Apply** for commands needing a number.

**Using it**: draw lines with the line tool, using the **right button to snap to the
nearest point**. Select by **Shift-clicking**; selected objects turn red. Drag to move them.
Turn on **construction points** under Utilities to see the points behind each line and arc.

**The movie's example, a styled yoke**:

1. Utilities: construction points on.
2. **Tools > Locate Points**: click the center front line, snap to its top, enter a distance
   (2), Apply.
3. Draw the style line with the line button, right-clicking to snap.
4. **Tools > Scissors**: click the object, then where the cut begins and ends, to cut the center
   front and armhole.
5. Shift-click the top section and drag it away; Zoom All.
6. Select the yoke line; **Tools > Copy Objects**: start and end of the offset, Copies 1, Apply.
7. **Tools > Offset**: distance .625, Apply; click the object, then the side. Repeat for each
   seam allowance.
8. Zoom into corners; **Tools > Intersect**: click the object to lengthen or shorten, then a
   point on the target.

**The Tools menu**: Copy Objects, Flip Horizontal, Flip Vertical, Intersect, Locate
Points, Mirror, Move Point, Offset, Rotate, Scissors.

**Command names and prompts**. The two letters start each prompt. Which
menu holds most of these is not known, and some may belong to other Wild Ginger programs that
share the code.

| Command | What it asks for |
|---|---|
| Line (LI), Rectangle (RE) | two points or corners |
| Arc (AR), Curve (CV) | start, end, mid point |
| Circle (CI) | center, radius point |
| Point (PO), Text Place (TE) | one point |
| Select Object (SB), Window (SW), Crossing (SC) | an object, or two corners |
| Dart Transfer (DT) | new opening, dart point, both leg ends, percentage, objects |
| Slash/Spread (SS) | slash line, distance and direction, objects |
| Slash/Pivot (SP) | pivot line, distance, direction, objects |
| Mitre (MR), Rounding (RN) | two lines or arcs, a distance or radius |
| True Dart (TD), True Pleats | the line nearest the center or bottom, then the dart or pleat ends |
| Move Dart Point (MD) | center line, both legs, dart point, distance |
| Scissors (SR) | object, cut start, cut end |
| Copy Objects (CO) | offset start and end, number of copies |
| Locate Points (LP) | object, end to measure from, distance or number of points |
| Mirror (MI) | two points of the mirror line |
| Move Point (MP) | the points, the new place |
| Offset (OF) | distance, object, side |
| Rotate (RO) | pivot line, degrees or units |
| Scale (SZ) | reference point, X and Y factors |
| Segment (SG) | number of segments |
| Stretch (ST) | window round points, from, to |
| Intersect (IN), Extend (XT) | object, target |
| Align (AL), Align Ortho (AO) | two points on each piece; or a pivot line |
| Snap Object (SO), Midpoint (SM), Intersection (SI) | the target or targets |
| Snap Perpendicular (SD), Snap Mid 2 Points (SN) | object and end point; or two points |
| Zoom All, Window (ZW), In, Out, Previous, Selected; Redraw | |
| Measure Distance (MS), Angle (MA), X/Y | points; Escape ends a distance |

Other strings name: file commands to open, merge, close, clear ("Clear drawing?  This command
cannot be undone."), save, save as, print and exit; cut, copy, paste, undo, redo, select all,
selection filter, object properties, match properties and Ungroup Patterns; Create a Symbol and
Place a Symbol; Preferences, Layer Manager (layers Sew Lines, Cut Lines, Symbols, Text, Specs),
Set Units, Style Manager, Decimal Chart and Digitize.

### Yardage Calculator

Works out how much fabric a design needs by laying saved pieces on a drawn fabric.
Menus **File, Set Up, Tools, Utilities, Help**; File has Open, Merge, Clear Drawing, Save
Patterns, Save Layout, Print Layout, Show Welcome Screen, Exit.

1. **File > Open** the pattern files; **File > Merge** to add others.
2. Group each piece: drag a window round it and press **Group Patterns**, until all are done.
3. Enter the fabric **Width** and, if you like, a **Goal Length** (72). Choose **Single Ply** or
   **Fold**.
4. Press **Create**. The fabric appears, with "Foldline" if folded and a red line at the goal.
5. Arrange: click a piece (Shift for several), drag, rotate, flip, copy. The maker also lists a
   Tilt button.
6. Press **Calculate** for the length in inches or cm and in yards or metres. It is not updated
   when you move pieces; press it again.
7. **File > Print Layout.** The fabric's length and width are printed on the layout.

### The maker's advice

These are the maker's claims; much applies to the demo's drafting too.

- A dress fitting shell is Side/Waist darts, Jewel neck, waist length, fitted sleeve and a
  straight darted skirt to the knee; for pants, slacks with darts. Try Very Close fit up to
  about size 12-14 and Close above.
- Good Close ease: 3" bust, 2" waist, 3" hips for a blouse or dress; 6, 3, 6 for a coat. Ease
  is added to bust, waist, hip, crotch depth and sleeve cap.
- Waist-darts-only styles fit less closely and have a bigger front armhole. Choose two darts for
  a closer fit.
- The bust cup comes from Bust minus Under Bust; 6" is a B cup, the standard.
- Buttocks and Abdomen move the crotch point and side seams of pants and skirts and the darts;
  not the side seams of dresses and jumpsuits.
- L-shaped crotch is longer, for a rounder seat; J-shaped shorter, for a flatter one. Jeans hug
  and have the shortest crotch; Trousers the longest, hanging away. Hip Huggers and Yoked Jeans
  sit 1.5" below the pant waist.
- Check your chart: Center Back about 1.5" (give or take .25") longer than Center Front; Back
  Shoulder Width .5" to 2" more than Front; Back Shoulder Slope longer than Center Back Length;
  Front Shoulder Slope about 2.25-3" more than Center Front Length; Shoulder Length about 5";
  Hip Depth no more than Crotch Depth.
- For a pointed armhole, use Armhole Shape; the sleeve follows.
- Facings are made for necks and armholes, not linings. Styles with straight sides, such as
  T Shirt, are drafted to the larger of bust and hip.
- If you can't see the whole window, use at least 800 x 600 and small fonts.
