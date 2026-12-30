# Using Dress Shop 4 Lite (Windows, 2001)

[![A pattern piece for a work vest](pictures/dress-shop-4.png)](https://youtu.be/qkjWH6YOMeU)

Dress Shop is a program that drafts sewing patterns to your own body measurements. You type in
the measurements, pick a skirt, pants, dress, top or coat and its options, try fabrics on a
figure, and the program draws each pattern piece. There is nothing to draw by hand.

It is by **Livingsoft, Inc.** of Susanville, California (copyright NW Synergistic Software,
Inc.): designed by **Annette Schofield**, programmed by **Robert Clardy**, art by **Marian
Jasper**, with documentation, testing and support by PeggySue Moellman, and fashion consulting
and pattern verification by Zhanna Arujava.

This page is about **Dress Shop 4 Lite**, build **4.61**, the small edition. (Its pattern
labels say 4.60 and its credits page 4.42. The manual that comes with it was written for the
full Dress Shop 4.0.)

**What Lite saves:** sets of body measurements, and nothing else. It writes no pattern or
project file, and it doesn't remember garments, options or fabrics. **Printing pattern pieces
needs a purchased authorization code.** Without one you can see every piece on screen.

There's a [film of drawing a market-stall vest](https://youtu.be/qkjWH6YOMeU) in it.

## Read this first

- **Press English before you press Save.** A set saved in centimetres comes back with the
  centimetre numbers treated as inches, and patterns about two and a half times too big. See
  [Metric](#metric).
- **Never type a semicolon or a colon in a name.** A semicolon can destroy every saved set.
- **Save before you use New, Copy or the arrows.** None of them saves for you.
- **Choosing a standard size overwrites the set on screen.** Press New first, or your own
  numbers are lost as soon as you press Save.
- **Garment and option choices are lost** when you close the program.
- **Switching lists can reset your options and accessories.** See [How choices are kept](#how-choices-are-kept).
- **Opening the Accessories page clears all accessories.** Set them in one visit.
- **Type decimals, not fractions, under Sewing Options.** `5/8` there means no seam allowance.
- **Saved measurements expire a year after the last Save.** Keep a printed copy.

## Getting it

The maker's Lite installer, `DS4Lite.exe` (9,706,496 bytes),
[is in the Internet Archive](https://web.archive.org/web/20011215004917id_/http://www.livingsoft.com:80/ds4/DS4Lite.exe).

## Installing and starting

Dress Shop 4 is not an ordinary Windows program. It is a set of web pages and a Java applet, and
needs **Internet Explorer with Microsoft's Java Virtual Machine**. Today's browsers don't run
Java applets, so use an old Windows, on an old computer or in a virtual machine. Windows 98
Second Edition runs it with the Internet Explorer 5 and Java that come with it.

The manual asks for Windows 95 or later, Internet Explorer 5.5, 240 MB of disk space, a screen
of at least **800 x 600** and **High Color (16 bit)**, with Windows set to **Small Fonts**.

1. Run `DS4Lite.exe`. It is a self-unpacking archive: press OK, then **Unzip**, leaving the
   folder as `c:/`.
2. The program goes to `C:\DS4`, and an icon **Dress Shop 4 Lite** appears on the desktop.
   It opens `C:\DS4\DS4Lite.htm` in Internet Explorer.
3. On that title page, press **Click here to continue.** The program opens in a second window
   without menus or toolbar. Leave the title page open behind it.

No key or code is needed to start it.

If pages bring up "invalid page" messages, the manual says to turn off Tools > Internet Options
> Advanced > Browsing > "Display a notification about every script error".

### The title page

| Button | What it opens |
|---|---|
| Click here to continue. | the program |
| Tell Me More | who made it, add-ons, the Doll Shop, FAQs, and what the program is about |
| Tell Me What's New! | notes on changes since the first release (May 11, 2001) and free features added later |
| Tell Me About Add-Ons | the extra garment packs, which Lite doesn't have |
| View The Manual | `C:\DS4\Instructions\DS4.pdf`, 113 pages. It needs a PDF reader |
| Online Extras | links to Livingsoft's web site of the time |

The picture of the lady, and "Published and Produced by Livingsoft, Inc.", open the credits.

## Moving around

The program is a line of pages, taken in order:

1. **It's Sew Exciting!** (welcome)
2. **Enter Measurements**
3. **Select garments** and their options
4. **Select Your Fabrics or Colors**
5. **Print Pattern Pieces**
6. **Design Summary**, then a closing "Thank you" page

At the bottom of the pages:

| Button | What it does |
|---|---|
| left hand | back one page. **On the welcome page it closes the program window** |
| right hand | on one page |
| red **?** | help for this page |
| the two other pictures | shortcuts to two of Measurements, Garments and Print Patterns |
| **PRINT**, bottom right, on some pages | prints that page with Internet Explorer's Print box |

The bobbing purple **?** at the top right is **Help Central**: the manual, glossaries of
fabrics, sewing techniques, sewing terms and sewing tools, and addresses for help (web links
of the time).

A right click in the program window only brings up "That feature is not supported." or a
similar message.

On the welcome page, "If you wish to enter an activation code, click here." asks **ENTER YOUR
NAME: Or, just cancel to get the default garments.** and then for an authorization code. Codes
were sold by Livingsoft to add garment packs. Press Cancel if you have none.

The first time Measurements opens, and at every Save, a box says: "NOTE: Your measurements
will be saved in a cookie file in your Window's Cookie directory. Do not delete your cookie
files if you wish to preserve your measurements for future use."

## From measurements to a pattern, step by step

1. On the welcome page press the right hand. Press OK on the note about cookies.
2. On Enter Measurements press **New** (or, the first time, just fill in the empty form). Type a
   name and the 26 [measurements](#the-boxes) in inches, or pick a [standard size](#standard-sizes)
   to try things out.
3. Press **Save**. Press **PRINT** too, for a paper copy.
4. Press the right hand. Pick a top from Select Blouse or Select Outerwear and a bottom from
   Select Skirt or Select Pants, or one dress from Select Dress. Click the options you want
   under each.
5. If you need other hems, seam allowances or ease, press **Options**, type them, press
   **Done**. For pockets, belts and hoods, press **Accessories**, set them all, press **Done**.
6. Press the right hand twice (past the fabrics) to Print Pattern Pieces.
7. Look at each piece with **Next Piece**, until you are back at the first. Check the label for
   the fabric size. Use **Quarter** or **Full** to look closer or to change a curve.

## Measurements

Lite uses the "Quick Fit" form: a **Name** and **26 measurements**. The figure on the left shows
where the tape goes for the box you are in.

### The controls

| Control | What it does |
|---|---|
| or choose standards | fills every box, and the Name, with a [standard size](#standard-sizes) |
| `\|<<` `<` `>` `>>\|` | first, previous, next, last saved set. The box between them shows the name and "(n of m)" |
| Metric / English | converts all boxes to centimetres or back to inches |
| Clear | puts back whatever the standards list shows. With "Select defaults..." it empties the form |
| New | a blank set. The button turns into **Cancel** |
| Copy | a new set with the same values |
| Save | writes the set on screen |

"Last modified on" at the foot of the form is filled in by Save.

### Marking the body first

The manual spends its pages 13 to 34 on this and on measuring, and says it is the key to a good
fit. In short, from the manual: wear your usual bra and panties, have a helper, and mark the
points with washable pen (a neckline point at the side, front and back of the neck; the outside
shoulder points; the shoulder seams; underarm and side seams; the bust points; the waist, all
round; the abdomen, hip, elbow, wrist, knee and ankle). Tie elastic at the waist to help. Stand
as you normally do. **Measure to the nearest 1/8 inch, rounding up, and add no ease**: the
program adds it.

### The boxes

These are the program's own instructions.

| Box | How to measure |
|---|---|
| Shoulder Length | from the shoulder point at the neck to the outside point of the shoulder |
| Shoulder Slope Front | from the outside shoulder point to the center front at the waist |
| Shoulder Slope Back | from the outside shoulder point to the center back at the waist |
| Across Shoulder Front | from left shoulder seam to right shoulder seam, across the front |
| Across Shoulder Back | the same across the back |
| Full Length Front | from where the shoulder seam meets the neck edge, straight down to the front waist |
| Full Length Back | the same to the back waist |
| Bust Front | around the fullest part of the bust in front, side seam to side seam |
| Bust Back | from the top of the side seam across the back to the other side seam |
| Bust Depth | from the outside shoulder point to the bust point |
| High Bust | from top of side seam left to top of side seam right, tape straight and level |
| Bust Span | from bust point to bust point |
| Side Length | from where you want the side seam to begin, down to the waist at the side |
| Waist Total | around the waist: where you bend at side and front |
| Overarm Length | from the shoulder seam, past the wristbone, to where the hand begins |
| Bicep | around the upper arm at its widest, almost always high up |
| Wrist | around the wrist at the marked point |
| Abdomen Total | around the abdomen with a taut measure |
| Hip Total | around the widest part of the hip |
| Crotch Length | between the legs from waistline front to waistline back |
| Inseam | from the crotch to the floor |
| Floor to Waist Side | from the waist at the side, over the hip, straight down to the floor |
| Floor to Waist Front | from the floor to the waist at the center front |
| Floor to Waist Back | from the floor to the waist at the center back |
| Floor to Hip | from the floor to the hip line |
| Ankle/Heel | across the ankle and heel, with the foot extended and toes pointed |

The manual's advice on common mistakes: the front full length shouldn't be shorter than the
back; the abdomen's front shouldn't be smaller than its back, nor the crotch length's front
larger than its back; don't take "across" measurements too narrow; and follow the leg for the
inseam.

### Typing values

Type inches as decimals (`16.875`) or as a whole number, a space and a fraction (`16 7/8`). A
value is checked when you leave its box. The bad text stays there for you to correct. Each
message starts "Bad entry for" and the box's name:

| Typed | Message |
|---|---|
| `5'4` | Please enter values in inches. No single quote for feet, please. |
| `12,5` | No commas, please. |
| `16 7/` | You have a measurement that ends in a slash (a fraction with no denominator). Please correct this before continuing. |
| `16 7` | You have a space not followed by a fractional value. |
| `3 3/2` | Your fractional value is greater than 1. |
| `101` | The number you entered is over a hundred. Did you mean to do that? |

There are also messages for two decimal points, a space with a decimal point, and a decimal
point with a slash. Not every mistake is caught: letters, `1..5` and `12"` pass without a word.

### Standard sizes

Choosing from the list fills the form for the set on screen, **without saving**. No warning
follows, so press New first if the set on screen is one you want to keep. Switch to English
first: **in Metric, a standard size fills every box with `NaN`.**

| Box | Size 6 | 8 | 10 | 12 | 14 | Test 24 |
|---|---|---|---|---|---|---|
| Shoulder Length | 4.5 | 4 5/8 | 4.75 | 4 7/8 | 5 | 4.5 |
| Shoulder Slope Front | 17 | 17 3/8 | 17.5 | 18.25 | 18.5 | 23 |
| Shoulder Slope Back | 16.75 | 16.5 | 16 7/8 | 17 1/8 | 17 3/8 | 19.25 |
| Across Shoulder Front | 13.5 | 14 | 14.25 | 14 5/8 | 15 | 14.25 |
| Across Shoulder Back | 14 | 14.25 | 14.75 | 15 1/8 | 15.5 | 16.25 |
| Full Length Front | 16.75 | 17 | 17.25 | 18 | 18 3/8 | 22.5 |
| Full Length Back | 16 | 16.25 | 16.5 | 16.75 | 16.75 | 18.25 |
| Bust Front | 18 | 19 | 20 | 20.5 | 21.75 | 26.75 |
| Bust Back | 16 | 16.5 | 17 | 17.5 | 18.25 | 23.75 |
| Bust Depth | 8.5 | 8.75 | 9 | 9.25 | 10 | 11.5 |
| High Bust | 17.5 | 18.5 | 19 | 19.5 | 20.25 | 22.5 |
| Bust Span | 7 | 7.25 | 7.5 | 8 | 8.25 | 10.5 |
| Side Length | 8.25 | 8.25 | 8.5 | 8.75 | 8.75 | 10.75 |
| Waist Total | 26 | 27 | 29 | 31 | 32 | 43.25 |
| Overarm Length | 22 1/8 | 22.25 | 23 | 23.25 | 23 3/8 | 24.5 |
| Bicep | 11 3/8 | 11.5 | 11.75 | 12 | 13 | 17 5/8 |
| Wrist | 5.75 | 5.75 | 6 | 6.25 | 6.5 | 7.5 |
| Abdomen Total | 31.5 | 33 | 36 | 38.5 | 39.5 | NaN |
| Hip Total | 35 | 36 | 38.5 | 40 | 41.5 | 46.5 |
| Crotch Length | 24.75 | 24.75 | 25.25 | 25.5 | 25.75 | 30 |
| Inseam | 31 | 31 | 31 | 31 | 31.25 | 31 |
| Floor to Waist Side | 41 | 41 | 41 | 41 | 41 | 42.75 |
| Floor to Waist Front | 41 | 41 | 41 | 41 | 41 | 41 |
| Floor to Waist Back | 41 | 41 | 41 | 41 | 41 | 44.25 |
| Floor to Hip | 32 | 32 | 32 | 32 | 32.5 | 37 |
| Ankle/Heel | 10.5 | 10 5/8 | 10.75 | 11 | 11.25 | 15 |

(These are the values the program fills in. The manual's printed chart differs for Test 24.)

The list also has four dolls:

| Box | 12" Fashion Doll | 18" American Girl | 18" Magic Attic | 22" My Twinn |
|---|---|---|---|---|
| Shoulder Length | 5/8 | 1 1/4 | 7/8 | 1 3/4 |
| Shoulder Slope Front | 2 7/8 | 4 3/4 | 4 1/4 | 6 |
| Shoulder Slope Back | 2 1/2 | 4 7/8 | 4 1/8 | 5 7/8 |
| Across Shoulder Front | 1 7/8 | 4 1/4 | 3 7/8 | 6 1/4 |
| Across Shoulder Back | 2 | 4 3/8 | 3 5/8 | 5 3/4 |
| Full Length Front | 2 7/8 | 4 1/2 | 4 1/8 | 5 3/4 |
| Full Length Back | 2 1/2 | 4 3/4 | 4 1/8 | 5 1/2 |
| Bust Front | 3 1/2 | 5 1/8 | 4 3/4 | 8 |
| Bust Back | 2 5/8 | 5 7/8 | 4 3/8 | 7 |
| Bust Depth | 1 5/8 | 2 1/2 | 2 1/4 | 3 |
| High Bust | 3 1/2 | 5 1/8 | 4 7/8 | 8 |
| Bust Span | 1 1/8 | 2 3/8 | 1 7/8 | 2 1/2 |
| Side Length | 1 1/2 | 2 1/8 | 2 | 2 1/2 |
| Waist Total | 4 | NaN | NaN | NaN |
| Overarm Length | 3 3/4 | 5 3/8 | 5 3/4 | 8 1/2 |
| Bicep | 1 5/8 | 4 1/4 | 3 1/2 | 5 3/4 |
| Wrist | 1 | 3 1/2 | 2 5/8 | 3 |
| Abdomen Total | NaN | NaN | NaN | NaN |
| Hip Total | NaN | NaN | NaN | NaN |
| Crotch Length | NaN | NaN | NaN | NaN |
| Inseam | 5 3/8 | 7 | 6 7/8 | 9 1/2 |
| Floor to Waist Side | 6 3/4 | 10 | 9 3/4 | 12 1/4 |
| Floor to Waist Front | 6 1/2 | 10 | 9 3/4 | 12 1/4 |
| Floor to Waist Back | 6 3/4 | 10 1/4 | 9 3/4 | 12 1/8 |
| Floor to Hip | 6 | 7 7/8 | 8 1/2 | 10 |
| Ankle/Heel | 1 1/2 | 5 1/2 | 4 1/8 | 5 |

`NaN` is a fault: the program can't add up those totals. Type them yourself.

When you leave the page with a Full Length Front under 9, it asks "This seems to be a rather
short person. Would you like to use doll sized sewing option values?" OK sets narrow seam
allowances, hems and casing to suit a doll.

### Saving, and several people

- **Save** writes the set on screen. A new set, from New or Copy, exists only once saved.
- With typed changes unsaved, the first press of an arrow says "Measuring Buddy Warning: If you
  wish to use the measurements that you have changed here, you must SAVE them before
  continuing." The next press moves on, and the changes are lost.
- You can have **10 sets**. New or Copy on set 10 says "I'm sorry, but you cannot have more than
  10 measurement sets. Please reuse one of your current sets." (The check only looks at the
  number of the set on screen, so from an earlier set you can still make an eleventh.)
- **Lite has no Delete button**, although the manual mentions one. Reuse a set by typing over it.
- The Name box above the form is for show. Change the name in the **Name** box of the form.

**Names.** Use only letters, digits, spaces and dashes.

| Typed in a name | What happens |
|---|---|
| comma | "Commas are not allowed, so yours will be replaced with dashes." (A comma as the first character is missed) |
| colon | after saving, the name is cut off there and every measurement is shifted by one box |
| semicolon | looks fine until you restart. Then the set reads `undefined` in every box, and **the sets after it are gone** |

### Metric

**Metric** turns every box into centimetres with one decimal (`16 7/8` becomes `42.9`), the
heading reads "Values in cm.", and the button becomes **English**. While you stay in Metric,
patterns are drafted correctly and their sizes are labelled in cm.

**Going there and back changes your numbers.** English rounds every box to a tenth of an inch:
4.75 comes back as `4.8`, `16 7/8` as `16.9`, 17.25 as `17.2`. The saved set keeps the exact
values until you press Save.

**But saved sets must be in inches.** Save in cm, and next time the set is shown (after moving
to another set, or after a restart) the centimetre numbers appear under "Values in inches". A
straight skirt that should be 29 x 11 inches then comes out 65 x 28. Going on to another page
may say "Bad entry for Floor to Waist Side. The number you entered is over a hundred..."
Pressing Metric again only multiplies by 2.54 a second time.

So, if you work in centimetres:

1. After loading a set, press **Metric** to see it in cm. To draft patterns in cm, go on
   without saving.
2. To change the set, type cm while in Metric.
3. Press **English**, check the heading says inches, and only then **Save**. The saved inches
   are rounded to tenths, which is within the 1/8 inch you measured to.

To mend a set that was saved in cm, retype it (divide each number by 2.54).

One more fault: **Metric misreads an entry eight characters long**, such as `10 11/16`, which
becomes `53.3` cm in place of 27.1. Type `10.6875`.

### Leaving the page

If boxes are empty, pressing on brings up, one press at a time, "Measuring Buddy Warning:
Missing measurements. Shirt or dress patterns may not draft properly.", then the same for
"Pants and skirt patterns" and "Sleeve patterns". If something is unsaved it then says "Measuring
Buddy Warning: If you wish to use the measurements that you changed at a later time, you must
SAVE them before continuing." Press on again to go anyway.

### Printing your measurements

**PRINT** at the bottom right prints the form as an ordinary page. **This works in Lite**, and
is the best backup. The manual suggests printing a blank form to fill in while measuring.

### The other help on this page

The red **?** here describes the four forms of **Dress Shop Pro** (58 measurements and so on).
Lite has only Quick Fit.

## Choosing garments

Across the top are five lists: **Select Skirt**, **Select Pants**, **Select Dress**, **Select
Blouse**, **Select Outerwear**, then the **Options** (sewing options) and **Accessories**
buttons. Pick from a list and the figure shows the garment, with its options underneath.
Scroll down for options that don't fit.

You can wear one top (blouse or outerwear) with one bottom (skirt or pants). A dress takes the
place of both. The first entry of each list, such as "No Skirt", takes that garment off.

The **PRINT** link here prints only the list of options, with no choice marked.

### How choices are kept

- **The radio buttons are blank when a page opens**, although choices are in force. Go by the
  figure, and by the label on the pattern piece.
- Without a choice you get the first entry of each group, mostly: sleeveless, jewel neck, no
  collar, no closure, default length, elastic waist. Where sleeves are chosen, they are full
  length.
- **Some changes of list put all option choices, for both garments, and the accessories back to
  the defaults:**
  using the Skirt list straight after the Pants list, or the other way; the Blouse list straight
  after the Outerwear list, or the other way; and going to or from the Dress list. "No Skirt" and
  the like count as using a list. So settle what you're wearing first, then set the options.
- Choosing again within one list keeps your choices.
- When both boxes above the figure read "none", the **sewing options and accessories are reset**
  too.
- Nothing about garments is saved. After a restart you pick again.

A garment your edition lacks gives "Sorry, that item is not available."

### Option groups

Several pages share these:

| Group | Choices |
|---|---|
| Sleeve Style | Sleeveless, Straight with dart, Straight no dart, Shirtmaker, Gathered |
| Sleeve Length | Short Sleeve, Elbow Length, 3/4 Length, Full Length |
| Cuffs | Hem, Stand. Square, Elastic, French Sqr., French Ptd. |
| Neckline | Jewel Neck, Vee Neck, Wide Vee Neck, Square Neck, Boat Neck, Scoop Neck, Ballerina, Sweetheart, Bateau |
| Collar | None, Turtleneck, Standard, Peter Pan, Mandarin square, Mandarin rounded |
| Closure | None, Front Button, Front Zipper, Back Button, Back Zipper, Side Zipper |
| Finish (hem) | Square Hem, Kick Pleat, Dbl. Inverted Box Pleat |
| Length | Default, Floor, Ankle, Ballerina, Midi, Knee, Mini, Micromini |
| Waistband | Yes, No |

The descriptions of the garments below follow the manual.

### Skirts

All have Length. All have Waistband. All but the circle skirt have Finish.

| Skirt | Other options | Notes |
|---|---|---|
| Straight | Closure; Front Darts and Back Darts (Elastic - no dart, 1 dart, 2 darts), each with Depth Adjust | hangs straight from the hips |
| A-Line | Closure Style | soft flare from the hip, darts at the waist |
| Box Pleat | Closure Style (no "None") | two pleats front and two back |
| Circle | Skirt Options: 1/2 Circle 1 seam, 1/2 Circle 2 seams, 3/4 Circle 1 seam, 3/4 Circle 2 seams, Full Circle, Full Circle 1 seam | |
| Flared | Closure Style | more flare than A-line, no darts |
| Knife Pleat | Closure Style (no "None") | a squarish piece marked with fold lines |
| 6-Gore | Closure Style (no "None") | shaped by seams, no darts |
| Tiered | Skirt Options: 2 tiers, 3 tiers, 4 tiers | each tier gathered onto the one above |
| Wrap | Closure Style (no "None"); Wrap in front, Wrap in back | front pieces differ left and right |

Box pleat, knife pleat, 6-gore and wrap skirts always have a closure, front buttons unless you
choose another. Circle and tiered skirts have a zipper. The **circle and tiered skirts show a
single view** of the skirt: Next Piece stays on it.

### Pants

| Pants | Options |
|---|---|
| Baggy, Warm-ups | Pant Length; Waistband: No Waistband 1 dart, No Waist 2 darts, Fitted Waist 1 dart, Fitted Waist 2 darts, Elastic / no waistband, Elastic with waistband; Cuff: Straight, Elastic |
| Culottes | Length (no Shorts or Shorty Shorts); Closure; the same Waistband list; Skirt Style: Straight, A-Line, Flared |
| Fitted, Jeans, Loose, Semi-Fitted | Pant Length; Closure; Front Darts and Back Darts (Elastic - no dart, 1 dart, 2 darts, Princess line), each with Depth Adjust; Finish: None, Cuff; Waistband; Total Body Depth |
| Leggings | Ankle length, Calf, Knee, Thigh |
| Princess Line | Pant Length; Closure; Pant Style: Loose, Semi-Fitted, Fitted; Finish: None, Cuff; Waistband: No Waistband, Elastic |

Pant lengths are: Full length, Capri, Toreador, Ped Pusher (Pedal Pusher), Knee, Bermuda,
Jamaica, Shorts, Shorty Shorts.

**Body Depth** (manual and help): stand with your back to a wall, hold a yardstick level across
your upper thighs at crotch height, and measure from the wall to the yardstick's mark at your
side. It limits how far the crotch extends.

Fitted pants are closest to the body and are the ones for testing measurements; semi-fitted
have a little more ease; loose pants drape; leggings are drafted smaller than you, for stretch
fabric.

**Trap:** after Princess Line pants, the next pants you choose may keep the princess-line front.
To clear it, choose anything in the Skirt list (even "No Skirt"), then choose your pants again.

### Dresses

| Dress | Options besides sleeves and cuffs |
|---|---|
| Sheath | Neckline, Collar, Finish, Length, Closure, Waist Darts (1 or 2). The closest fitting |
| Shift | Neckline, Collar, Finish, Length, Closure. Semi-fitted |
| Shirt Dress | the same. Loose, without darts |
| A-Line | the same |
| Blouson | the same. Gathered by an elastic casing at the waist |
| Princess | the same, but necklines only Jewel, Vee, Square, Scoop, Sweetheart. Two panels front and back |
| Tent Dress | the same as A-Line, plus Dart Options (No dart, Side dart) and Shaping Controls: Flare Angle and Offset From Waist |
| Shirtwaist | Neckline, Collar, Closure, Skirt Style (2-, 3- or 4-Tiered, 6-Gore, A-Line, Box Pleat, Circle, Flared, Knife Pleat, Straight, Wrap), Skirt Length, Dart Options (No dart, Side dart). A bodice and a separate skirt |
| Wrap-Around | Waist Darts, Finish, Length. Always a crossed V front |

For the Tent Dress, the help says Flare Angle runs from the armhole to the hem (0 hangs
straight), and "Offset From Waist" pulls the side seam in towards your waist by about that much.

### Blouses

All have Neckline, Collar and Closure, with sleeves and cuffs.

| List name | On the label | Other options |
|---|---|---|
| Bodice | Basic bodice | Dart Options: Waist only, Waist & Side, Side only, Waist & French, French only; Fit: Include wear ease, Sloper fit (no ease). Ends at the waist |
| Casual Shell | | Dart Options: No dart, Bust dart; Shirt Tail: Square tucked, Square untucked, Curved bottom |
| Fitted Shirt | | Waist Darts: 1 or 2 |
| Oversized Shirt | | no Sleeve Style (lengths include No Sleeve); Shirt Tail. Dropped shoulder |
| Princess Bodice | | shaped by seams from shoulder to waist, two panels front and back |
| Shell | | a top to wear under jackets |
| Unfitted Shirt | | Dart Options: No dart, Bust dart; Shirt Tail. Straight and dartless |

### Outerwear

| Garment | Options |
|---|---|
| Boxy Jacket | Neckline (Jewel, Vee, Scoop, Basic Notched Lapel, Low Notched Lapel); Closure (Button, Zipper); Sleeve (1 piece, 2 piece); Sleeve Length; Finish (Square, Curved); Collar; Dart Options (No dart, Bust dart); Kick Pleat |
| Cape | Length (Waist, Knee, Ankle); Closure (None, Button, Zipper); Neckline (Jewel, Vee, Scoop). No sleeves |
| Double Breast Blazer | Neckline; Waist Darts (1, 2); Sleeve; Sleeve Length; Finish; Collar; Kick Pleat |
| Double Breast Boxy | as the Blazer, with Dart Options instead of Waist Darts |
| Fitted Blazer | as the Double Breast Blazer, plus Closure (Button, Zipper) |
| Fitted Vest | Neckline (Jewel, Vee, Wide Vee, Square, Boat, Scoop, Ballerina, Sweetheart, two notch lapels); Collar; Waist Darts; Finish (Square, Points); Closure (No Buttons, Front Buttons, Front Zipper) |
| Unfitted Vest | as the Fitted Vest, with Dart Options (No dart, Bust dart) |
| Overcoat | Neckline (Jewel, Vee, Square, two notched lapels); Closure (Zipper, Single Breasted, Double Breasted); Dart Options; Finish (Square, Curved); Kick Pleat; Collar (no Turtleneck); Flare Angle; Offset From Waist; Coat Length (Default, Full, Ankle, Calf, Below Knee, Knee, Above Knee, Thigh, 3/4 Length, Jacket); Sleeve (Straight, **Raglan**) |
| Pea Coat | "There are no options for this garment." It has a notched lapel and a pocket |

### Choices the program overrules

| When | It says |
|---|---|
| Straight sleeve with dart, at elbow length or shorter | NOTE: There will be no sleeve dart for sleeves elbow length or shorter. |
| Straight sleeve with dart and Elastic cuff | NOTE: The Straight Sleeve with Dart cannot have an elastic cuff. |
| Shirtmaker sleeve with a shorter length | NOTE: This sleeve comes only in full length. |
| Shirtmaker sleeve and Elastic cuff | The shirtmaker sleeve cannot have an elastic cuff. |
| Another collar with a lapel neckline | A lapel neckline must use a standard collar. |
| Cuff finish on Shorty Shorts | Sorry, no cuffs on shorty shorts. |
| Shirtwaist with a pleated or wrap skirt and no closure | This skirt type must have some form of closure. |

### What Lite doesn't have

Livingsoft sold these in add-on packs: swimsuit, jumpers, princess jacket, pegged skirt, crop
top, slinky skirt, slinky dress, flared fitted dresses, tank top, tunic vest, Chanel jacket,
hip hugger and low rise pants, several coats and a windbreaker, raincoat/trenchcoat, extra
collars, cuffs, pockets and sleeves.

## Sewing options

The **Options** button opens "Pattern Sewing Options". All values are inches (cm in Metric),
except the flare angle in degrees and the sleeve cap ease in percent. **Done** leaves the page;
**Defaults** puts these values back.

| Box | Default | What it does (the program's own tips) |
|---|---|---|
| Bust, Waist, Ab, Hip Ease | 0 | added around, on top of the pattern's own ease. Negative is snugger |
| Bicep Ease | 0 | looser upper sleeve and shorter sleeve cap |
| Crotch Ease | 0 | longer crotch curve |
| Upper-Thigh, Mid-Thigh Ease | 0 | shape the pant outseam. Only one of the two works at a time |
| Knee Ease | 0 | fit of leggings, taper of fitted pants inseams |
| Ankle Ease | 0 | shape of leggings, hem width of fitted pants |
| Across Back Ease | 1 | added across the back |
| Sleeve Cap Ease (%) | 0 | 0 means the usual: 8% for most sleeves, 20% for gathered |
| Seam Allowance | 0.625 | 0 draws no seam allowances |
| Center Seam | 0 | gives a seam with this allowance at centre, in place of a fold |
| Skirt Hem, Dress Hem | 2 | |
| Pant Leg Hem, Sleeve Hem, Blouse Hem | 1 | |
| Pleat Size | 1 | for box and knife pleats; box pleats use double |
| Pant Bottom Width, Sleeve Bottom Width | 0 | width at the hem; 0 leaves it to the program |
| Pant Cuff Width | 1 | height of the cuff |
| Sleeve Cuff Width | 2 | height of the cuff |
| Button lap | 2 | twice the width of your buttons |
| Front, Back Neckline Depth | 0 | lowers (or raises) the neckline from where the chosen style puts it |
| Flare Angle | 0 | flares skirts, dresses, pants and long coats. For pants it must be over 5 |
| Flare Pivot | 0 | where a dress flare starts, below the hip if positive |
| Length Adjustment | 0 | longer or shorter; any garment but bodices |
| Strap Width | 0 | narrows the shoulder to a strap this wide |
| Strap Offset | 0 | moves the strap in or out |
| Collar Width | 1 | all collars |
| Casing Size | 1.25 | casing for waist elastic |
| Shoulder Extension | 0 | longer shoulder line |
| Neck Width Offset | 0 | moves the side of the neckline in (negative) or out |

- **Type decimals.** A fraction such as `5/8` gives no message, is taken as nothing (no seam
  allowance is drawn), and the box reads `NaN` next time.
- A negative Flare Angle on fitted pants gives a broken piece: the inseam runs straight from
  the crotch and the leg comes almost to a point.
- The values stay as you change garments, until you press Defaults, take every garment off, or
  close the program. They are not saved.
- Defaults also clears the accessories, though a ticked Kick Pleat or Shoulder Pad stays.
- A box takes five characters.

The "Advanced" options in the manual (no-ease drafting, dart sizes, armhole depth, crotch curve
factors, choosing a sloper) belong to the full program. **Lite has no Advanced button.**

## Accessories

The **Accessories** button offers:

| Item | Choices | Sizes (starting values) |
|---|---|---|
| Shirt pocket | Square, Chevron, Rounded | height 4.5, width 4 |
| Shirt pocket flap | Square, Chevron, Rounded | |
| Coat pocket | Square, Chevron, Rounded, Cargo with curved entry, Cargo with slanted entry | 7 x 6, opening 3 x 4 |
| Coat pocket flap | Square, Chevron, Rounded | |
| Pants pocket | Square with curved or slanted entry, Curved with curved or slanted entry, Inseam pocket | 10 x 6, opening 5 x 4 |
| Belt | Decorative (back only), Full with square, slanted or chevron tip | width 2, extra length 6 |
| Belt Loops | tick | width 0.5 |
| Kick Pleat, Dbl. Inverted Box Pleat | tick one, not both | height 8, width 3, shared by the two |
| Pants Fly | tick | height 7, width 1.5 |
| Ribbing | tick | |
| Pointed Hood, Hood - no point | tick | **Over Head, which starts at 0: fill it in** |
| Mock Cape | tick | |
| Shoulder Pad | tick | height 0.25 |

- **Over Head:** measure over the head from the centre of the jewel neckline, over, and back to
  the start.
- The full belt is your waist plus Extra Length. The help suggests 4 to 8 inches for a buckle
  with holes and 18 to 24 to tie it.
- **Opening this page clears every list and tick box**, even if you only look and press Done.
  Set everything in one visit.
- The **Help** button on this page does nothing. Use the red **?** at the bottom.
- Accessory pieces are drawn together on one view after each garment's pieces. The piece for a
  Dbl. Inverted Box Pleat is labelled "Kick Pleat".
- Collars, waistbands and pleat pieces chosen on the garment page appear **on this accessories
  view**, not among the garment pieces.
- Print pants pockets with their pants selected, so that they match the waist and hips.

## Fabrics and colours

The "Select Your Fabrics or Colors" page is only for seeing how things look. It changes no
pattern. The two tick boxes above the figure say which garment your next click dresses.

| Button | What you get |
|---|---|
| Samples | three groups of 24 fabrics (from FabricClub.com). `<<` and `>>` turn the pages |
| Colors | a colour wheel. As you move over it, boxes show RGB, HSI, CMY, hex and a colour name; click to use the colour |
| Swatches | your own fabric pictures |
| Internet | a list of fabric shops' web sites of 2001, green ones usable as they are and yellow ones needing cropping |

### Your own swatches

Put picture files in `C:\DS4\Fabrics`, named `s000.jpg` to `s191.jpg`, or `s000.gif` to
`s191.gif`. **.JPG swatches** and **.GIF swatches** choose which set is shown, 24 to a page.
Empty places show the name a file must have. A new file appears the next time its page is drawn.

Pictures are tiled at their own size, so a 150-pixel picture makes a pattern two and a half
times the size of a 60-pixel one. The help suggests 60 x 60, at most 150 x 150, showing just
fabric. To scan your own, it says to scale the scan to about 60 pixels square, covering one
repeat. For a picture from a web page, it says to use Internet Explorer's **Save Picture As**
into the Fabrics folder under the next free name.

The heading reads "null's swatch book." when no activation name has been entered.

**Fault:** Samples and Swatches share a page number. Coming to Samples from the fourth or later
swatch page shows 24 boxes marked "undefined". Press `>>` to get back.

## Pattern pieces

"Print Pattern Pieces" has two rows of buttons. Each press draws the whole piece again, which
can take a while.

| Button | What it does |
|---|---|
| Sloper | on/off: lays a no-ease garment of the same kind over the piece in red |
| Grid | on/off: a one-inch grid |
| Ease | on/off: lines across the piece for Across Chest, High Bust, Bust, Waist, Abdomen, Hip |
| Right, Left | which side of the body to draw. The choice is remembered |
| Summary | the [Design Summary](#design-summary) |
| Screen | the whole piece in the window |
| Quarter | quarter size, with page setup |
| Full | full size, page by page |
| Other | your own scale |
| Next Piece | the next pattern piece, back in Screen size |

### The order of pieces

For a top or dress: Front Left, Back Left, the sleeve (or "No sleeve selected."), "Neckline and
Armhole Facings", then the accessories view (or "No accessories selected."). A skirt or pants
has Front, Back and accessories view. With a top and a bottom, the top comes first. After the
last piece it starts again. (The Cape has only front and back; a Shirtwaist's skirt follows its
bodice.)

A sleeveless garment with Square Neck and a collar chosen draws **no collar piece**.

Each label gives the piece's name, length or neckline, **Total fabric height and width**, the
scale, and "Custom designed for" your set's name. In the drawing the black line cuts and the
blue line sews; Quarter and Full views have a legend for the other lines and grainline.

### Quarter and Full

A panel appears on the left:

- **Height** and **Width**: the printable area of your paper (starting 9.5 and 7.5 inches).
  Press **Show** to apply. The help says to use decimals in sixteenths. They are remembered.
- **Black & White** draws all lines in black and grey; it then reads **Color**.
- **Edit Curve**, below.
- A grid of pages (columns A, B, C..., rows 1, 2, 3...) when the piece needs more than one.
  The one shown is red. Click another to see it.
- **Adjust Scale** (Full size, and large pieces): enlarges the drawing by a quarter. It is for
  Internet Explorer 5 with Large Fonts, which prints at 75%: use it only if the printed round
  registration marks are not 3 inches apart.
- **Print It**.

Use the scroll bars to move around a piece.

### Other scales

**Other** asks "Enter the horizontal percentage scale factor that you want between 1% and 200%."
and then for a separate vertical one. (Both boxes start out reading `undefined`; leave the
second alone to use the first for both.) Scales are for stretch fabrics and small versions. 0
brings up "Please enter values in percentages, not decimal. Values must be greater than one."
and draws only a heap of text. Over 200 is accepted in spite of the limit.

### Edit Curve

For reshaping the armhole, sleeve cap or crotch curve. It is offered in Quarter and Full.

1. Press **Edit Curve**. Red crosses appear and the buttons `^` `<` **Stop** `>` `v`.
2. Each press moves the cross by one step and redraws. Steps are small: twenty make a clear
   change to an armhole. "Horizontal" and "Vertical" on the piece count them.
3. Press **Stop**. The piece is then labelled "Curve adjusted - horz = ..., vert = ...".

- On armhole and crotch curves all four arrows work. On a sleeve cap (which also lists the
  armhole and cap lengths and the cap height) **only `<` and `>` move anything**.
- There is **one pair of numbers for all curves**. **Next Piece sets it back to zero**, so only
  one edit exists at a time: print the piece before going on.
- If you leave the page some other way, the numbers stay and are applied to the next piece you
  see, though you edited a different curve. Look for "Curve adjusted" on the label.

### Printing pattern pieces

In Lite without a code, **Print It** says: "Printing is disabled in this demonstration version.
You will need to purchase a Dress Shop Lite authorization code from Livingsoft to enable
printing."

For a copy with printing enabled, the manual says to set Internet Explorer's File > Page Setup
(from the title page window, which has menus) to portrait with margins of 0.5 inch or less, and
to make Height and Width here match the paper less its margins: 10 by 7.5 for letter paper.
Print each page with Print It, trim and butt the edges, match the targets, and tape.

## Design summary

The **Summary** button shows a sheet with the top garment's name,
"Created by (name) using the (set) measurements." ("null" without an activation name), the date,
a box for a comment, and a list of sewing option values, including the advanced ones. It does
not list garment options or accessories.

It says: "Add whatever comment you would like in the entry box at the top, then click the Print
icon below. Be sure to select "As laid out on screen" in the print dialog." **This page prints
in Lite.** Without that choice only the option list prints.

**A comment you type here is then printed on the pattern pieces too**, as part of each label.

The next page, "Thank you for using Dress Shop 4!", is the last.

The program has sewing directions and videos only in the full release.

## Files

| What | Where |
|---|---|
| The program | `C:\DS4` |
| Manual | `C:\DS4\Instructions\DS4.pdf` |
| Page help and glossaries | `C:\DS4\Help`, `C:\DS4\Instructions` |
| Fabric samples and your swatches | `C:\DS4\Fabrics` |
| Saved measurements and print settings | an Internet Explorer cookie file, on Windows 98 `C:\WINDOWS\Cookies\(user)@C__DS4_[1].txt` (the number changes) |

### Keeping your measurements

- They **expire a year after the last Save**. After that the form is simply blank, with no
  message. Open the set and press Save from time to time. (Check the computer's clock: it
  supplies both the date on the set and the expiry.)
- Clearing Internet Explorer's cookies deletes them. The manual says Windows' Disk Cleanup
  leaves them.
- A copy of the cookie file is not a ready backup: with Internet Explorer 5, one put back by
  hand is ignored and deleted. **Print your measurements.** A copy does let you read them.

### Reading the cookie file

It is text. Each cookie is nine lines: name, value, folder, flags, expiry (two numbers), time
written (two numbers), and `*`. The measurements are the value of **`Records`**: a comma before
each set, and in each set 59 fields, each followed by a colon:

| Field (from 0) | Holds |
|---|---|
| 0 | `inches` or `cm.`, what the numbers were in when saved |
| 1 | the name |
| 2 | set type, 0 |
| 3 to 57 | 55 numbers, as typed. These are the fuller editions' form; unused ones are 0 or a standard size's value |
| 58 | date, such as `March 1 of 2002` |

Lite's boxes are fields 5-9, 12, 13, 16-19, 22-24, 27, 28, 32, 36, 38, 40 and 42-46, in the
order of [the table of boxes](#the-boxes), and 56 (Ankle/Heel).

The other cookies are `currentRecord` (set last shown), `PageWidth`, `PageHeight`, `PageScale`,
`BW` and `LeftRight`.

## Getting a good fit

The manual's method: before cutting good fabric, make a test bodice and test pants.

- **Bodice:** Basic bodice, jewel neck, no collar or closure, short straight sleeve without
  dart, side and waist dart, Sloper fit, hem 0, seam allowance 1 inch.
- **Pants:** Fitted or Semi-fitted, fitted waistband, back zipper, ankle length, no cuff, no
  added ease.

Pin them on, mark what must move, change the **measurements** by those amounts (not the ease),
and draft again. Test a blazer separately. The manual's pages 45 to 60 show each step.

If a pattern looks strange, check for a mistyped measurement first.

## How much ease is built in

From the manual's chart for version 4.0, in percent of your measurement:

| Garment | Waist | Hip | Ab | Bust front | Bust back | Shoulder | Armhole drop | High bust |
|---|---|---|---|---|---|---|---|---|
| Basic bodice, with ease | 2.5 | | | 2.5 | 5 | 5 | 15 | 2.5 |
| Unfitted shirt | 2.5 | 10 | 2.5 | 10 | 10 | 10 | 30 | 10 |
| Unfitted shirt with dart | 2.5 | 10 | 2.5 | 5 | 5 | 10 | 20 | 5 |
| Fitted shirt | 5 | 5 | 2.5 | 2.5 | 5 | 10 | 15 | 2.5 |
| Shell | 2.5 | 5 | 2.5 | 5 | 7.5 | 5 | 30 | 5 |
| Oversized shirt | 2.5 | 10 | 2.5 | 10 | 10 | | half the armhole depth | |
| Princess bodice | 2.5 | | | 2.5 | 5 | 5 | 15 | 2.5 |
| Sheath, Princess dress | 5 | 5 | 2.5 | 2.5 | 5 | 5 | 15 | 2.5 |
| Shift | 10 | 7.5 | 2.5 | 5 | 7.5 | 10 | 20 * | 5 |
| Shirt dress | 2.5 | 10 | 2.5 | 10 | 10 | 10 | 30 | 10 |
| Wrap-around | 2.5 | 5 | 2.5 | 2.5 | 5 | 10 | 15 | 2.5 |
| A-Line dress | 7.5 | 5 | 2.5 | 2.5 | 5 | 10 | 20 | 2.5 |
| Blouson | 10 | 10 | 2.5 | 10 | 10 | 10 | 30 | 10 |
| Shirtwaist | 5 | 5 | 2.5 | 5 | 7.5 | 10 | 20 * | 5 |
| Loose pants, Culottes | 0 | 2 | 1.5 | | | | | |
| Fitted and Semi-fitted pants, Leggings | 0 | 0 | 0 | | | | | |
| Warm-ups | 2 | 5 | 2.5 | | | | | |
| Straight, A-Line, Wrap skirt | 0 | 5 | 1 | | | | | |
| Box pleat, Knife pleat, Flared skirt | 0 | 5 | 1.5 | | | | | |
| Tiered, Circle skirt | 0 | | | | | | | |
| Cape | | | | | | 20 | 30 | |
| Fitted and Double Breast Blazer | 10 | 10 | 5 | 5 | 15 | 20 | 30 | 2.5 |
| Boxy and Double Breast Boxy | 5 | 10 | 5 | 7.5 | 20 | 20 | 40 | 5 |
| Fitted vest | 7.5 | 7.5 | 2.5 | 0 | 10 | | 30 | 2.5 |
| Unfitted vest | 7.5 | 7.5 | 2.5 | 0 | 15 | | 40 | 5 |

\* 15 with a bust dart, 25 with a sleeve. Sleeves add to the bicep: straight 5, shirtmaker 10,
gathered 15, jacket sleeves 10.

## More in the manual

The manual on your disk also has sewing directions (zippers, waistbands, facings, cuffs,
sleeves, collars, pockets, linings; from page 86), how to turn fitted pants into jeans, colour
blocking and yokes, and pictures of the measuring points. Where it differs from Lite, for
instance in the Delete and Advanced buttons, the 58 measurements and printing, it is describing
the full program.
