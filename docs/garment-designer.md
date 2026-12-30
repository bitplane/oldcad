# Using Garment Designer 2.1 (Windows, 2006)

[![The pattern of a pullover](pictures/garment-designer.png)](https://youtu.be/R2mPJ_7P6FQ)

Garment Designer is a pattern-making program for sewing and knitting, by Susan Lazear of
Cochenille Design Studio (Encinitas, California). You pick a body (a standard size or your own
measurements), then pick a neckline, sleeve, skirt and so on from drop-down lists, and the
program drafts the flat pattern pieces at once. You can drag their points about, add hems,
bands, seam allowances, collars and pockets, and then print a full-size paper pattern or, for
knitters, row-by-row shaping instructions.

This page is about the Windows program, version 2.1. Its About box reads "2.1.2 © 1995-2005".
There is also a Macintosh version, not covered here. Most of what follows applies to the full
program. The demo that Cochenille gave away is the same program with saving, printing and a few
other things switched off (see [The demo](#the-demo)). Its built-in help calls itself the help
for "Garment Designer 2.0".

There's a [film of drawing a pullover for a seed store](https://youtu.be/R2mPJ_7P6FQ) in it.

## Read this first

- **The demo cannot save or print a pattern.** Closing a drawing loses it, without a question.
  It does save your own body measurements.
- **Set up a printer before you start it.** With none, it opens with "PrintDlg error 1008".
- **Symmetry is on.** Moving or adding something on the front usually does the same to the back.
  To change only one, see [Symmetry](#symmetry).
- **Undo goes back one step only**, and doesn't undo choices made in the style lists.
- **Point moves stay** when you change style or size. Edit > Undo All Point Movement clears them.
- **Never set a top length shorter than the armhole**, and never set a grid spacing of 0.
  See [Traps](#messages-and-traps).
- **After editing a standard size, "Save Sloper As:" is empty.** Type a name before you press OK.

## Getting and running it

Cochenille's own demo downloads are kept by the Internet Archive:
[the 2.1 demo, Windows](https://web.archive.org/web/20060421230842id_/http://www.cochenille.com:80/demos/Garment%20Designer%202.1%20Demo.zip)
(a zip),
[the 2.1 demo, Macintosh](https://web.archive.org/web/20060421230850id_/http://www.cochenille.com:80/demos/Garment%20Designer%202.1%20Demo.sea.hqx),
and [an older Windows demo of 2002](https://web.archive.org/web/20020603204216id_/http://cochenille.com:80/gdwindemo.exe).

The 2.1 zip needs no installing. Unpack the whole folder and run `Garment Designer Demo.exe`.
Keep it together with its `Cochenille Data`, `Help` and `Plug-Ins` folders. It asks for no key.

It is a 32-bit program. The maker lists Windows 95, 98, ME, 2000, XP and NT, 24 MB of RAM. It
also runs under Wine 11 on Linux. Under Wine:

- add any printer first (a print-to-file printer will do), or you get "PrintDlg error 1008";
- a message box can open behind the main window, and the program then seems to have frozen.
  Minimise it to find the box;
- the help window opens blank. Press **Index** and pick a topic;
- after answering a question box you may have to click the window before the keys work again;
- windows are sometimes not redrawn after scrolling. Changing the zoom, or making the window
  smaller and larger again, repaints it.

## The demo

The maker's list of what the demo leaves out:

- printing;
- saving;
- changing the gauge (it has a fixed sample gauge, 5 stitches and 7 rows to the inch);
- all but a few of the standard sizes.

In practice, File > Save, Save As, Page Setup and Print are grey, and so are the gauge commands.
Cut, Copy and Paste are grey in the Edit menu, so no picture or report can be copied out either
(Ctrl+X, C and V do work inside dialog fields). Everything else described here works, except
where it says "full program".

The full program was sold on CD with a printed manual, for $165. Two "Style Sets" with extra
styles were sold separately at $25 each. Its sizes, from the maker's list: Misses 2-20, Womens
28-50, Petites 2-18, Junior 3-15, Mens 32-50, Childrens 5-14, Toddlers 2-4, Infants newborn to
18 months, and some dolls; the help also mentions Plus and Plus Petites in a 1X, 2X, 3X form.

## The screen

A drawing window holds the style bars at the top, the pattern below, and a status box at the
bottom left.

**The bars** change with what you choose:

| Bar | Colour | Holds |
|---|---|---|
| Category | pink | Top, Dress, Bottom, Top Plus Bottom |
| Size | yellow | Size Group, Size |
| Body | periwinkle | styles for a top or dress |
| Sleeve | green | sleeve, armhole and sleeve-like combinations |
| Bottom | lilac | styles for a skirt or pants |

Boxes that don't apply to the current choice are not greyed: they disappear, and the rest close
up. Each group box remembers the style you last chose in it.

**The pattern** is drawn in black, and inside it in green is the **sloper**: the flat outline of
the body you are designing for. A short green line marks the bust point. Grey lines are
construction and fold lines. Pieces are labelled (Front Left, Back Left, Left Sleeve, Collar,
Waistband...). To start with you see **half** a front, half a back and one whole sleeve.

**Scale To Fit** is on at first: after every change the drawing is resized to fill the window, so
a bigger garment does not look bigger. Compare it with the green sloper, or turn on the grid.

**The status box** shows figures for what you clicked: **SL** segment length (all selected lines
added up), **H** height and **W** width of the box round them. Left of it is the green **+**
symmetry button, and after a warning, a small warning or error icon.

## Making a pattern: the short way

1. **File > New** (Ctrl+N).
2. Pick the **Category**.
3. Pick **Size Group** and **Size**, or [enter your own measurements](#your-own-measurements).
4. Choose the styles in the bars, left to right: group first, then style.
5. Set the length with **Options > Top/Dress Length** or **Bottom Length**.
6. Turn on **Display > Show Both** and **Show Grid** to judge the ease, and **Show Dimensions**.
7. Adjust [points and lines](#changing-the-shape-by-hand).
8. Add [hems, bands, facings and seam allowances](#additions), and any [extras](#extras).
9. Read **Generate > Information And Recommendations** to check that the seams match.
10. For sewing: **Display > Scale To > Actual Size**, look at **Print Preview**, print. For
    knitting: set gauge and yarn, then **Generate > Shaping Instructions**.

## Sizes

**Size Group** offers Standard Misses, Standard Petite, Standard Junior, Standard Men's,
Tutorial, and Custom (only when you have saved a size of your own). **Size** lists the sizes in
the group. Changing size keeps all your style choices.

The demo has one size in each standard group, Misses 6, Petite 18P, Junior 7 and Men's 32, and
four Tutorial bodies: Mary (Simple Fit), and Amanda, Candice and Abby (Refined Fit). The help
says the full program opens on Misses 10, and speaks of further Tutorial bodies.

The demo's standard sizes, in inches:

| | Misses 6 | Petite 18P | Junior 7 | Men's 32 |
|---|---|---|---|---|
| Full chest | 34 | 42 | 34-1/2 | 32 |
| Waist | 26 | 34 | 26 | 26 |
| Full hip | 36-1/2 | 44-1/2 | 36 | 34 |
| Shoulder width | 14-1/4 | 15-1/2 | 13-1/2 | 15-1/2 |
| Shoulder seam | 4-5/8 | 4-3/4 | 4-1/4 | 4-7/8 |
| Shoulder depth | 1-1/8 | 1-1/2 | 1-1/4 | 1-1/4 |
| Back-waist | 15-1/4 | 15-5/8 | 15-1/4 | 16 |
| Waist to full hip | 8-1/4 | 8-1/2 | 8-1/4 | 8 |
| Arm | 22-3/4 | 23-1/2 | 22-1/2 | 23-1/2 |
| Armhole depth | 5 | 6 | 5-1/8 | 6-1/4 |
| Upper arm | 10-1/8 | 12 | 9-1/2 | 9-1/2 |
| Wrist | 5-3/4 | 6-1/2 | 5-3/8 | 6 |

The armhole depth is the body's. The pattern's armhole is drawn deeper, for ease.

## Tops

Category **Top**. The body bar has Top Group, Top Style, Shoulder, Neck Group, Neck Style,
Darts.

**Top Group and Top Style**

| Top Group | Top Styles | What you get |
|---|---|---|
| Basic | Very Fitted, Fitted, Semi-Fitted, **Average**, Average-Yoke1, Average-Yoke2, Oversized, Cardigan, Oversized Cardigan, Jacket, A-Line | These differ mostly in ease. Half-front widths on a Misses 6, narrowest first: Very Fitted 9-1/4, Fitted 9-1/2, Semi-Fitted 9-3/4, Average 10-3/8, Cardigan 10-5/8, Oversized 11-1/8, Jacket 11-3/8, Oversized Cardigan 11-5/8 inches. The three fitted ones also have a shallower armhole and cap. Yoke1 draws a straight yoke line, Yoke2 a pointed, curved one. A-Line slopes the sides out, with a curved hem |
| Contoured | Very Fitted, **Fitted** | side seam shaped in at the waist and out to the hip |
| Princess | **Shoulder-Fit Template**, Shoulder-Fit Template with Second Dart, Shoulder-Fit Peplum Template, Armhole-Fit Template, Armhole-Fit Template with Second Dart, Armhole-Fit Peplum Template | princess seams from shoulder or armhole to hem. "Second Dart" adds a waist dart nearer the side; "Peplum" is shorter. No Darts or Combo box |
| Empire | **Standard**, Tapered, Tapered Curved Waist | a bodice cut off under the bust |
| Vest | **Standard**, Tip 1 | no sleeve is drawn (the sleeve bar stays but does nothing for it). Tip 1 has a pointed front hem |

Cardigan and Jacket only add ease: no front opening or overlap is drawn. Add an
[extension or band](#additions) at centre front.

Yoke lines are drawn for reference. The help says to cut the printed pattern apart along them
and add a seam allowance to each part. It also says to add seam allowances to princess pieces by
using Global Seam Allowance, then Custom Seam Allowance 0 on the princess seam lines, and adding
that allowance by hand after cutting the panels apart.

**Shoulder:** **Sloped**, Straight (a level shoulder seam; the sleeve gets wider).

**Neck Group and Neck Style**

| Neck Group | Neck Styles |
|---|---|
| **Round** | Fitted, High, Flat, **Standard**, Wide, Wide Deep, Tab Front (a square notch at centre front, for a placket) |
| V | **High**, High Curved, Medium, Medium Curved, Low, Low Curved (front only) |
| Boat | **Standard** (straight across), Modified (slight curve) |
| Scoop | **Standard**, Wide, Deep |
| Square | **Standard**, Deep, Angled (slanting sides) |
| Tailored Collar | **Standard Notched 1**, Standard Notched 2 |

**Tailored Collar** gives a notched lapel: the front gets a wrap extension (7/8 inch, meant for
a 1 inch button, says the help) with the roll line and a mirrored lapel in grey, and a separate
Collar piece. The second box is then labelled "Tailored Collar", and the Combo box goes. The
help's way to make facings for it: a facing of about 2-1/2 inches plus the extension on the
lower centre front, one of 1-3/4 inches on the neckline, join them by dragging, and a 1-3/4 inch
back neck facing. It advises against reshaping the neckline of the body under such a collar.

**Darts:** **None**, Side Trued, Side Cut-Out, Body, Body Plus Side Trued, Body Plus Side
Cut-Out, Body Double, Body Double Plus Side Trued, Body Double Plus Side Cut-Out.

- *Side* is a bust dart from the side seam to the bust point, on the front only.
- *Body* is a diamond-shaped waist dart, front and back. *Double* is two narrower ones.
- *Trued* draws the legs in grey and shapes the side seam at the dart's mouth: for a dart you
  sew. *Cut-Out* makes the legs black, part of the outline: the wedge is cut away.

Click a dart to select and measure it, and drag its points to change it.

## Dresses

Category **Dress**. Neck, Shoulder, Darts and the sleeve bar are the same as for tops.

| Dress Group | Dress Styles |
|---|---|
| Basic | **Average**, A-line (sides flare) |
| Contoured | Fitted |
| Princess | **Shoulder Fit-Template**, Shoulder Fit-Template with Second Dart, Armhole Fit-Template, Armhole Fit-Template with Second Dart (no Darts box) |

For an empire-waist dress, the help says to use Top Plus Bottom with an Empire top and an Empire
skirt.

## Sleeves and armholes

The green bar, for tops and dresses. **Sleeve Group:** **Separate**, Attached, Sleeveless.

- **Sleeveless** leaves one box, Armhole: Standard.
- **Attached** draws body and sleeve as one piece. Sleeve Style: Kimono 1, Kimono 2 (a slightly
  rounder underarm). Sleeve Length: Long, Medium, Short.
- **Separate** has Sleeve Style, Combo, Armhole, Sleeve Shape and Sleeve Length.

**Sleeve Style**

| Style | What it is | Armhole choices | Shape choices |
|---|---|---|---|
| **Set-In Standard** | ordinary set-in sleeve | Standard, Dressmaking-Simple-Fit Only | Tapered, Straight, Flared, Semi-Flared |
| Set-In Higher Cap | narrower sleeve | the same | the same |
| Set-In Lower Cap | wider sleeve | the same | the same |
| Dolman | very deep armhole, sleeve wide at the underarm | Standard | Slim |
| Drop Shoulder | shoulder seam carried out over the arm, flat-topped sleeve, no cap | Standard | Tapered, Tapered Square Top, Straight |
| Square | square-cut armhole, flat-topped sleeve | Standard, Modified (shallower cut) | Tapered, Tapered Square Top, Straight |

"Dressmaking-Simple-Fit Only" curves the upper armhole in, as in dressmaking.

**Combo** joins parts of the sleeve to the body:

| Combo | What it draws | Works with |
|---|---|---|
| **None** | | |
| Saddle | a narrow strap of the sleeve runs over the shoulder to the neck | the three Set-In styles, Dolman |
| Saddle Yoke | a wider strap, with the body cut straight across below it | the same as Saddle |
| Raglan | straight diagonal seams from neck to underarm | Set-In, Dolman, Drop Shoulder |

The old lines stay in pale grey. If a pair is not supported (Saddle with Drop Shoulder or
Square, Raglan with Square) you get "Error 2" or "Error 8" and **the sleeve disappears** until
you pick another style or Combo None.

**Sleeve Shape:** Tapered (narrow at the wrist), Straight (same width down from the underarm),
Flared (wide bell, curved hem), Semi-Flared.

**Sleeve Length:** Long, Medium (about the elbow), Short.

## Skirts

Category **Bottom**, Subcategory **Skirt**. The sloper shows the upper body too, with the
skirt hanging from the waist.

| Skirt Group | Skirt Styles |
|---|---|
| Straight | **Standard**, Dirndl (wider) |
| A-Line | Standard |
| Wrap | Standard (the front overlaps well past centre) |
| Empire | Standard, Curved Waist (starts above the waist; no Waist Treatment or Waist Darts boxes) |
| Six-Gore | **Fitted**, Fitted And Flared, Gather-Waist Straight, Gather-Waist Flared 1, Gather-Waist Flared 2, Gather-Waist Trumpet |
| Slit | **Straight Side Slit**, Straight Back Slit, Straight Front Slit |

**Six-Gore** draws one gore for the front and one for the back, and has no Waist Darts box. It
repeats "Warning 9: ... Cut three front and three back pieces" after every change (there is a
box to stop it popping up).

## Waist: treatment, darts, waistband

For skirts and pants.

**Waist Treatment:**

- **No Treatment:** the waist is shaped in to the body's waist.
- **Elastic:** the waist is shaped in less, and the Waist Darts box goes.
- **Elastic With Casing:** the same, with a casing added above, folded at the grey line.
- **Waistband Template:** adds a Waistband piece (a long strip, drawn upright) and a
  **Waistband** box: Front Closure Women, Front Closure Men, Side Closure, Back Closure, No
  Closure. A dashed line marks the overlap: at the top of the strip for Women, at the bottom for
  Men, Side and Back, none for No Closure.

**Waist Darts:** None, Single Trued, Single Cut-Out, Double Trued, Double Cut-Out: wedges down
from the waist, front and back, the back ones longer. Trued and Cut-Out as for bodice darts.

## Pants

Subcategory **Pants**.

| Pants Group | Pants Styles |
|---|---|
| Women's Template | **Straight High Crotch**, Tapered High Crotch, Bell-Bottom High Crotch, Straight Low Crotch, Tapered Low Crotch |
| Men's Template | the three High Crotch styles |
| Children's Template | the three High Crotch styles |

## Top Plus Bottom

A preview of a top and a skirt or pants together, drawn over each other at their places on the
body, with all the bars. "Warning 51" says it is "a limited use preview category only" and that
you should normally work in Top or Bottom.

## Length and fit

**Options > Top/Dress Length** (Ctrl+L): the length from the neck end of the shoulder to the
hem. Front and back change; the sleeve doesn't. **Options > Bottom Length**: measured down from
the top of the centre front waist. The box is empty while the style's own length is in use; to
go back to it, empty the box (or type 0) and press OK. Type whole numbers, decimals or fractions
like 24-1/2. A bad value leaves the dialog open with no message. On a top, don't go below the
armhole depth (see [Traps](#messages-and-traps)).

**Options > Garment** changes how every style is drafted:

| Setting | Effect (Misses 6, basic average top, half front) |
|---|---|
| Armhole Depth: Higher, **Average**, Lower | armhole 7-7/8, 8-1/4, 8-3/4 inches; side seam 15-1/2, 15, 14-1/2 |
| Wearing Ease: Minimum, **Average**, Average+, Average++ | front width 10, 10-3/8, 10-7/8, 11-1/4 |
| Square Neckline/Shoulder Angle (on) | the neck curve meets the shoulder at a right angle |
| Square Armhole/Side-Seam Angle (on) | the same at the underarm (grey for Drop Shoulder) |
| Set Sleeve to Match Shoulder Slope (off) | live for Drop Shoulder (the help: also Square and "Full Fashioned"): peaks the flat top of the sleeve so that it follows the shoulder's slope, with less fullness under the arm |
| Use Average Front/Back Measurements | live when your sloper differs front to back: makes both pieces the same width; the green sloper stays as it is |
| Use Average Left/Right Measurements | the same for left and right |

Some styles (Drop Shoulder, for one) can't be drafted from unequal front and back measurements.
The program averages them and says so ("Warning 3").

## Changing the shape by hand

### Seeing and selecting

| To | Do |
|---|---|
| see a piece's points and curve handles | click inside the piece (nothing is selected yet; the status box shows the piece's size) |
| select a line or curve | click it |
| select a point | click it (it turns solid red) |
| select several | drag a box from empty space: points inside, and lines with both ends inside |
| add or remove one | Shift+click |
| deselect | click on empty space |

Curves are Bezier curves, with round handles at the ends of control arms.

With symmetry on, the matching line on the other piece is selected too, so SL is the total of
both (front and back side seams together, say) and W spans from one twin to the other.

**Box trap:** where both halves of a piece are shown, a box round both halves selects each line
twice, which cancels it. Box one half only.

### Moving

- Drag a **point** to move it, a **line** to move both its ends, a **curve handle** to reshape
  the curve. The new outline is brown while you drag.
- To move a group, select it, then drag one of its selected lines.
- **Arrow keys** move the selection by 1/16 inch. Shift and Ctrl make no difference. A run of
  presses counts as one step for Undo.
- Points can't be added or deleted.
- You can't drag the green sloper. To change it, change its measurements.

The two points at the underarm (the end of the side seam and the start of the armhole curve)
must be moved together. Move one far from the other and you get "Error 12" and the sleeve
disappears until you put it right.

Moved points **stay moved** when you change style, neck, group, size or category (they belong to
tops or to bottoms separately). The help says the same amounts are applied to the new size's
points, so check and adjust. **Display > Highlight Moved Points** circles them in green.

### Undo

- **Edit > Undo** (Ctrl+Z) takes back the last move; pressing it again redoes it. There is only
  one level.
- **Edit > Undo All Movement Of Selected Points** puts the selected points back.
- **Edit > Undo All Point Movement** puts every point back.
- Menu and style-list changes can't be undone. Choose the old setting again.

### Symmetry

**L/R** symmetry ties left to right, **F/B** symmetry ties front to back. Both are on at first,
in "Mirrored" mode. Each drawing has its own setting.

- **Options > Enable Symmetry** (Ctrl+5), or click the green **+** button: all symmetry off and
  on.
- **Options > Symmetry Options** (Ctrl+6), or double-click the button: L/R and F/B separately,
  each **Mirrored** or **Give/Take**.
- The button shows a cross when both are on, a horizontal bar for L/R only, a vertical bar for
  F/B only. It doesn't show which mode.
- **Give/Take** adds to one side what it takes from the other. With F/B Give/Take, pulling the
  front side seam out narrows the back by the same amount. With L/R Give/Take, dragging a centre
  point sideways widens one half and narrows the other, for asymmetrical styles.
- **For one side only, hold S** while you click or box the line or points, then drag. Check the
  SL figure first: if it still shows the two sides added together, deselect and try again.

So to drop the front neckline without the back one, turn F/B symmetry off first.

## Views

### Which pieces, and how

**Display > Pieces** (Ctrl+A) opens "Garment Pieces": Front (Left, Right), Back (Left, Right),
Left Sleeve (Front, Back), Right Sleeve (Front, Back). "Left" means the wearer's left. Where both
halves of a piece are ticked, choose **Independent** (two separate halves), **Adjacent** (halves
touching, with a centre line) or **Joined** (one piece).

Or click a piece and press a key:

| Key | Action |
|---|---|
| i | split into two independent halves |
| a | adjacent |
| j | joined |
| l, r | show the left side, the right side |
| h | hide it (on a sleeve, the clicked half) |
| f, k | bring back a hidden front, back |
| c | show the piece that goes with the clicked one |

Click in a piece first. (The help's own key list differs here and there; these are what the
program does.)

### Sloper, grid, zoom

- **Display > Show Sloper / Show Pattern / Show Both** (Ctrl+8, 9, 0).
- **Display > Show Grid** (Ctrl+G): squares behind the pattern. **Grid Settings** sets the
  spacing, 1 inch (2.54 cm) each way to start with. The grid prints.
- **Display > Scale To Fit** (Ctrl+J), or **Scale To**: Actual Size (Ctrl+1), 1/2, 1/3, 1/4
  (Ctrl+2, 3, 4), 1/6, 1/8, 1/10, 2X, 3X, 4X. Scroll bars work at the fixed scales.
- **Display > Final Pattern** (Ctrl+7): pieces filled yellow with black notches at matching
  points. The help says the yellow doesn't print, and that the middle armhole notch matches no
  point on the sleeve.
- **Edit > Rotate Right / Left 45 Degrees** turns the selected piece, or all pieces if none is
  selected. Ctrl+Z doesn't undo it; rotate back.

### Dimensions and counts

**Display > Show Dimensions** (Ctrl+U) draws measurements beside the pattern. **Show Counts**
(Ctrl+R) draws stitch numbers across and row numbers up, from the gauge. **Dimensions/Counts
Options** (in Sew mode "Dimensions Options") chooses, for each:

- **Point-To-Point**: from one point to the next. Counts read like "52 (10-3/8)".
- **Cumulative**: running totals from a zero point, positive and negative in different colours.
- **Without Bands**: the same, measured to the inner edge of the bands.
- **Detailed Dimensions/Counts**: adds minor ones, such as the flat top of the sleeve cap.

**The zero point** is the centre (across) and the bottom (up). To move it, click a cumulative
number: that becomes 0 and the others count from it, and so do the Inches and Row # columns of
the shaping instructions. The help tells knitters who work sideways
or top-down to set it before asking for shaping instructions.

**Measuring with the mouse:** point at a number and the two ends it measures are marked on the
garment. Click a point-to-point number to select that line.

Adding hems, bands, facings or allowances does not change these numbers. For the measurements
inside the bands, use "Without Bands".

## Additions

Select one or more lines first (except for Standard Bands and Global Seam Allowance). Colours:
black is the sewn or finished edge, blue a band or facing, dotted the old edge under an
extension or hem, purple the cutting line of a seam allowance.

| Command | What it does |
|---|---|
| Standard Bands (Ctrl+D) | widths for Neck Band, Hip Band, Center Front Band, Armhole Band, Wrist Band, all 0 to start with. The piece shrinks by the band's width and the band is drawn in blue outside it |
| Add Band (Ctrl+B) | a named band of any width on the selected lines. Bands can be stacked |
| Add Facing (Ctrl+F) | a named facing, drawn inside the edge. Shift+click neckline, shoulder and armhole first for a one-piece facing |
| Add Extension (Ctrl+T) | widens beyond the line, for a button overlap at centre front or back |
| Add Hem (Ctrl+H) | extends the edge by the hem width |
| Global Seam Allowance (Ctrl+Y) | the same allowance round every piece |
| Custom Seam Allowance (Ctrl+K) | a different allowance on the selected lines; **0 removes it from them** (a global width of 0 removes them all) |
| Enabled Additions | show or hide Bands, Facings, Extensions, Hems, Seam Allowances |
| Edit Custom Additions (key e) | a list of bands, facings, extensions and hems with their widths; 0 deletes one. Seam allowances aren't listed |
| Delete Selected Additions | removes what is on the selected lines |
| Delete All Additions | removes everything, without asking |

Bands are for knitting, facings and seam allowances for sewing; [Menu Mode](#menu-mode) hides
the ones that don't apply.

Watch for these:

- **Global Seam Allowance goes on the centre lines too.** For a piece cut on the fold, select
  centre front and back and give them Custom Seam Allowance 0.
- **A centre-front extension also lands on the centre back**, because of F/B symmetry. Turn F/B
  symmetry off first (Ctrl+6).
- Delete Selected Additions takes off a custom allowance but not the global one. Use width 0.
- Additions follow later style changes.
- The order you add them in matters where they meet (a centre-front band and a neck band, say).
- A facing is not made into a separate piece. Print its page again and cut that.

The help's rules of thumb: an extension of half the button's width plus 1/8 to 1/4 inch; for a
box pleat below a yoke, an extension on the lower centre line; for seam allowances, a global 1/2
inch, then 1/4 inch on the curved seams with Custom Seam Allowance. Its suggested band widths are
2-1/2 inches at wrist and hip, 1 inch at armhole and centre front.

## Extras

Version 2 added this menu: collars, cuffs, pockets, edgings and loose shapes. Each adds its own
pieces and its own style boxes.

- **Enable Extras** (Ctrl+') hides and shows them all, keeping their settings.
- **Delete All Extras**, **Delete All Pockets / Edgings / Shapes** act at once, without asking.

### Collars

Choose **Joined At Back** or **Joined At Front** (where the collar is joined to the neck; **None**
removes it). A Collar piece appears, with **Collar Group** and **Collar Style** boxes.

| Collar Group | Styles |
|---|---|
| Stand | Band 1, Band 2, Mandarin 1, Mandarin 2, Mandarin 3 |
| Full-Roll | Convertible, Shirt Collar 1-Piece, Shirt Collar 2-Piece (collar and stand), Wing, Roll-Over |
| Partial-Roll | Standard Round 1 to 4, Standard Square 1, Standard Square 1 with Curve, Square Front to Round Back, Sailor 1, Sailor 2 |
| Flat | the same nine names as Partial-Roll |
| Hood (the second box says Hood Style) | Simple Straight, Contoured 1, Contoured 2 |

Convertible, the shirt collars, Wing and the hoods can't be joined at front: the command does
nothing, and choosing one of them while joined at front switches back without saying so.

The collar can be dragged about like any piece, and keeps your changes if you turn it off and on.

From the help: stand collars rise without folding over. Flat and partial-roll collars are drafted
with the shoulder seams overlapped (the grey lines on the piece show how much); partial-roll ones
have a shorter outer edge and so stand higher. The shirt collars have a 1/2 inch extension; if
your front extension is wider, drag the collar's outer curve out to match. Show hoods as
independent halves, or hide one side. Final Pattern shows the neck notches.

### Cuffs

**Cuffs** (click again to remove) adds a cuff and a **Cuff Group** box. It needs a sleeve.

| Cuff Group | Styles | Note |
|---|---|---|
| Tailored Wrist Cuff | Basic Shirt 1, Basic Shirt 2, Bishop Cuff | the sleeve is shortened and marked with a slit (black) and pleats (grey); the Sleeve Length box goes |
| Barrel Cuff | Narrow, Medium, Wide | a plain strip |

The help says tailored cuffs don't suit attached sleeves, and that you should check the cuff's
width against your wrist.

### Pockets

**Pockets** has Top/Dress Chest, Top/Dress Hip, Top/Dress Hem, Bottom Hip and Bottom Thigh, each
with **Left**, **Right** and **Unique** (the bottom ones also have Back Left, Back Right, Back
Unique). They are on/off toggles. **Unique** gives two different pockets, one per side. A
right-hand pocket is seen only if the right piece is shown.

A pocket is drawn on the body piece in yellow with a "+" at its centre, and gets a group box, a
**Style** box, and for flaps a **Flap Style** box.

| Pocket Group | Styles |
|---|---|
| Outer (patch) | Square, Rounded Square, Chevron, Rectangular, Angled In, Angled Out, Rounded 1, Rounded 2 |
| Inner | Square, Rounded Square, Rectangular (with a V notch at chest and hip), Angled In, Angled Out, Rounded 1 |
| Outer With Flap, Inner With Flap | the Outer or Inner styles, plus a Flap Style: Rectangular, Rectangular Narrow, Chevron, Chevron with Curve, Angled In, Angled Out |
| Flap Only | a flap with no pocket: the flap styles |
| Specialty (Bottom Hip only) | Angled Trouser-Style, Curved Skirt-Style, Jean Style, Inseam 1, Inseam 2 |

- **To move a pocket**, drag a box round it, then drag one of its lines. To resize it, drag a
  point. The program doesn't stop it going over the edge of the garment.
- **Separate Pattern Pieces** (Ctrl+/) adds each pocket as a pattern piece of its own, leaving
  the mark on the garment. Do this to see its dimensions and before adding seam allowances to
  it. Jean Style gives a pocket and a facing piece.
- The help suggests the centre mark for placing machine embroidery.

### Edgings

**Edging** is for ruffles, flounces and bands of cloth: Neckline, Hem, Sleeve Hem (tops and
dresses) and Bottom Hem. Each gives separate front and back strips.

| Box | Choices |
|---|---|
| Attach (gather: strip length to garment edge) | 1:1, 1.5:1, 2:1, 2.5:1, 3:1 |
| Flare (bends the strip towards a circle) | the same five |
| Seamed At (not for sleeve hems) | Center, Side |
| Width | 1/2, 1, **2**, 3, 4, 5, 6 inches |

With a lot of flare the edging is broken into parts, and a red "Requires 3" (or 2, 4...) says how
many to cut and join. On a neckline, which is already curved, you need more flare than on a
straight hem.

### Shapes

**Shape 1, 2, 3** add loose pieces, for gussets, godets and the like, each with a group and a
shape box:

- Roundish: Circle-Small, -Medium, -Large, Oval-Small, -Medium, -Large
- Squarish: Square-Small, -Medium, -Large, Rounded Square-Small, -Medium, -Large
- Triangular: Right-Angle, Equilateral and Curved, each Small, Medium, Large

Edit them like any piece.

## Options and settings

### Project options

**Options > Project**:

| Setting | Choices |
|---|---|
| Measurement Display Units | Inches (Decimal), **Inches (Fractional)**, Centimeters |
| Menu Mode | Sew, Knit, **Universal** |
| Margins Around Pieces | None, Tight, Generous, **Automatic** (matters in printing) |

Fractional display shows whole sixteenths as fractions and other values as decimals; switching
from decimal or centimetres to fractions says so ("Warning 52").

### Menu Mode

| Mode | What it hides |
|---|---|
| Sew | Knit options, Yarn Data, bands (Standard Bands, Add Band), Show Counts, band graphics, shaping instructions, yarn calculations. "Gauge" is called "Units" |
| Knit | facings, both seam allowances, Pattern Layout |
| Universal | nothing |

Bands already on a drawing stay visible in Sew mode, but Standard Bands is gone from the menu:
switch back to change them.

### Gauge (Units, Sett, Count)

**Options > Units/Gauge/Sett/Count** (full program; fixed at 5 x 7 per inch in the demo): **Per
Inch**, **Per 10 cm**, **40/60**, **30/40**, **20/30** (the last three, for machine knitters,
take the centimetres covered by that many stitches and rows). Knitters use a test swatch. The
help suggests 8 x 8 for sewers who want a grid picture to plan fabric on, one square per 1/8
inch.

### Knit options

**Options > Knit**:

| Setting | On at first | Adds to the shaping instructions |
|---|---|---|
| Show Number of Active Stitches | yes | the "# Stitches" column |
| Show Needle Numbers (Machine) | no | needle numbers on each side of centre |
| Shaping On Alternate Rows | no | multiple increases or decreases on one side only every other row |
| Strict | no | (with the above) all shaping every other row |
| Show Key Points | yes | "Top of Shoulder", "Bottom of Neck", "Bottom of Armhole" and so on |
| Include Help Text in Instructions | yes | a short how-to before the charts |

### Yarn data

**Options > Yarn Data**: Yarn Name, Needle Size, Tension, "Stitches = Yards" and "Stitches =
Ounces" (Meters and Grams in centimetres). To get amounts, knit a measured length or a weighed
swatch and type how many stitches it made. One of the two lines is enough.

### Header and info fields

**User Header Fields** (Project, Date and empty rows) and **User Info Fields** (Material, Care
and empty rows) each have a tick box, a label and a text. `<auto date>` becomes today's date.
Ticked header fields appear in the Shaping Instructions, Yarn Calculations and Area windows;
the Project Summary lists all filled fields, and so do the labels on the paper pattern.

### Your own defaults

**Edit > Edit New Document Defaults** opens a "Garment Designer Defaults" window. Set it up as
you want new drawings to start, then press **Save**. It takes effect from the next new document.
The help lists what is kept: units, menu mode, margins, armhole depth and ease, garment lengths,
grid, gauge, header and info fields, symmetry, dimensions and counts, band widths, global seam
allowance, piece layout, sloper and pattern display, scale, final pattern, size and styles. It
advises against moving points first. **In the demo, Save here does nothing.**

## Reports and graphics (Generate)

Each opens a window inside the program; Ctrl+W closes it. The help says the windows update when
you change the pattern. In the full program they can be printed, saved as text or copied.

- **Pattern Pixel-Per-Stitch Graphics** (key g): each piece as a purple picture with one pixel
  per stitch and row. The help describes copying it (all, or the clicked pieces) into Stitch
  Painter, Cochenille's grid design program, or a paint program. There, set the document at
  least as large as the stitches and rows, choose a background colour and paste (Paste Special
  in Stitch Painter); then select all, or crop to the selection.
- **Band Pixel-Per-Stitch Graphics** (key b): the same for bands; grey until there are some.
- **Shaping Instructions** (Ctrl+I): for each piece, a header (project, size, styles, length,
  area, yarn, gauge, shaping rule) and a chart: inches, row number, the shaping at each side,
  and the number of stitches. **Read from the bottom up**: cast on, work up, increase at + and
  decrease at -, bind off. Then "Tips" and a short chart for each band.
- **Yarn Calculations**: per piece and band, stitches, and the yards and ounces if you have
  entered [yarn data](#yarn-data). No total: add them up, and add about 10% for safety.
- **Area**: the size and area of each piece.
- **Pattern Layout**: see [below](#sewing-and-printing).
- **Project Summary**: every style choice, the fit settings, yarn and gauge, your fields.
- **Sloper Measurement Chart** (Ctrl+M): the body measurements in use.
- **Information And Recommendations** (key m): sleeve cap against armhole (and the ease to be
  taken in), lengths of the seams that join front to back and at centre and underarm, and the
  angles where pieces meet. Seams that differ too much, after you have moved points, are in red
  with a recommendation. A good final check.

**Sideways or upside-down knitting:** open the pixel-per-stitch graphics, click a piece, and
press **x** (flip left-right), **y** (flip upside down) or **z** (turn 90 degrees), or use the
Edit menu's Pixel-Per-Stitch commands. The picture is redrawn for the gauge in that direction.
"Warning 101" reminds you that you may need to move the zero point. Then ask for Shaping
Instructions. With a piece selected in the graphics window you get instructions for that piece
only. The turned orientation is remembered in the drawing.

## Sewing and printing

**Pattern Layout** (Sew and Universal) shows the pieces on a rectangle of fabric and gives its
"Width" and "Length" in yards and inches (or metric). Drag pieces to move them; click one and
press y to flip or z to turn it. There is no fabric width setting: move things until the width
figure is no more than your fabric's, putting pieces cut on the fold at the edge. The drawing
remembers where you put them. Add seam allowances first, so that they are counted; without any,
"Warning 102" says so. Buy a bit more than it says.

**To print** (full program):

1. Set paper and orientation with **File > Page Setup**.
2. Pick a scale under **Display > Scale To**: Actual Size for a pattern to cut out, a small
   scale for a sketch. Scale To Fit puts everything on one page.
3. **Display > Show Pagination** draws the page borders and numbers. **Print Preview** (key p)
   shows the whole sheet reduced. Both need a fixed scale. Pages are numbered down each column,
   then across.
4. Turn on the sloper and grid if you want them on paper (the grid serves as grain lines).
5. **File > Print** (Ctrl+P). You can print single pages, a facing's page for instance.

Each piece on the paper carries the program's name, your header fields, size, part, length, then
your info fields. The help says full-size pages have crop marks and numbers for taping them
together. As a guide to paper use, a Misses 6 basic top (front, back, sleeve) takes 18 pages of
US Letter at full size, 6 at half size and 3 at quarter size.

**Testing the fit**: add seam allowances, turn on sloper and grid, print full size, and
sew a muslin of a fairly fitted style like the ones you wear. A good test top is Basic, Fitted or
Very Fitted, Round Standard neck, side or body darts, Set-In, long tapered sleeve; a good test
skirt is Straight Standard with a waistband and trued waist darts.

## Your own measurements

A custom sloper is a named set of body measurements. There are two kinds:

- **Simple Fit**: 12 measurements, symmetrical.
- **Refined Fit**: up to 36, with separate front and back, left and right.

### Taking them

The help's advice: wear what you normally wear underneath; have someone else measure; tie a
string round the waist and let it settle; mark the neck end and arm end of the shoulder and the
bone at the back of the neck; breathe normally; don't pull the tape tight.

| Measurement | How |
|---|---|
| Full Chest Circumference | round the fullest part of bust or chest, level |
| Waist Circumference | round at the string |
| Full Hip Circumference | round the fullest part; note the height |
| Shoulder Width | straight across, from one shoulder point (where the shoulder drops to the arm) to the other |
| Shoulder Seam Length | from the neck to the shoulder point, along the shoulder |
| Shoulder Depth | how far the shoulder point is below the neck end: hold a level ruler at the neck end and measure down |
| Back-Waist Length | from the neck bone straight down to the waist |
| Waist to Full Hip Length | from waist down to the full-hip level, at centre front |
| Arm Length | from the shoulder point over a slightly bent elbow to the wrist |
| Armhole Depth | the vertical distance from shoulder point level to underarm (a level ruler at each). About 5 inches for a woman's size 10 |
| Upper Arm Circumference | round the fullest part |
| Wrist Circumference | round where you want long sleeves to end |

Refined Fit can also take:

| Measurement | How |
|---|---|
| High Hip Circumference | halfway between waist and full hip |
| Upper Chest Width | armhole to armhole where the armhole cuts in most, front and back (about 2/3 down the armhole in front, halfway at the back) |
| High Shoulder to Bust | from the neck end of the shoulder straight down to the level of the bust point |
| Bust Span | between the bust points |
| Waist to High Hip Length, Waist to Knee Length | down the centre front |

For a front and back circumference: measure all round starting at one side, read the front part
at the other side, and subtract for the back.

### Entering them

- **Sloper > New Simple Fit** or **New Refined Fit** gives an empty form. To start from a size
  close to yours, choose it and use **Sloper > Edit** (Ctrl+E) instead, then change the name.
- Tab moves from field to field. Values may be typed as 36, 36.5, 36-1/2 or 4-15/16. A space
  ("36 1/2"), a comma decimal, zero and negative numbers are refused. There is no upper limit.
- In centimetres the fields are in centimetres; the stored values are inches.
- **Switch To Refined Fit / Simple Fit** changes form and keeps the values. The form showing
  when you press OK is the one the pattern uses.

In the Refined form:

- **T** marks a total (circumference), **A** an average of two sides.
- The **check boxes** on the left turn on optional measurements. Those on the right open
  separate **F/B** (front/back) or **L/R** (left/right) fields. A shown field must be filled; an
  unticked one is kept but not used.
- Type a front and the back is worked out from the total (or the average), and so on. Change
  the total and the difference is split equally.
- A button at the lower right hides or shows the unused measurements, or the check boxes.

Without F/B and L/R values the program halves or uses the average. Without Bust Span it places
the bust point by a standard rule, and without Waist to Knee it works out skirt lengths itself.

What unequal values do: a larger front chest gives a deeper front armhole and a wider
front sleeve; different front and back shoulder widths give different neck widths; unequal left
and right shoulders or bust heights mean you must cut both sides from separate pattern halves.
If the armhole depth is small for the upper arm, you see **two** underarm lines on the sloper:
the body's true one and, below it, the one needed to fit the sleeve.

### Saving, using, deleting

After OK the yellow bar says "Using Unsaved Sloper: NAME" (or "Using Edited Sloper") in place of
the size lists. It belongs to this drawing only until you save it.

The demo's **Sloper > Save stays grey**. Save this way instead:

1. Close the drawing (Ctrl+W), or quit.
2. It asks: 'The Unsaved Sloper "NAME" has been saved with this document but has not been saved
   in your custom sloper list. ... Do you want to save the sloper now?' Press **Yes**.
3. In "Save Sloper As:" check the name and press OK. An existing name asks before replacing it.

After editing a standard size the name box is **empty**, and OK saves a sloper with no name (a
blank line in the list). Type one.

The saved sloper appears under **Size Group > Custom**. Standard sizes can't be overwritten.

- **Sloper > Discard Unsaved Sloper** (or Discard Edited Sloper) drops it at once, without
  asking. Until you save or discard, you can't pick another size or make a new sloper.
- **Sloper > Delete** removes the chosen custom sloper and writes the file at once. When the
  last one goes, Custom leaves the list.

## Files

| File | What |
|---|---|
| `*.gds` | a Garment Designer drawing (full program: File > Save) |
| `*.gst` | a drawing from Garment Styler, the same maker's earlier program; Garment Designer opens them |
| `Cochenille Data\Custom Sizes` | your saved slopers |
| `Cochenille Data\Standard ... Sizes`, `Tutorial Sizes` | the built-in sizes |
| `Cochenille Data\New Document Defaults`, `Garment Designer Defaults` | how new drawings start |
| `Plug-Ins\` | the program's style library |

**To back up or move your measurements,** copy `Custom Sizes`. The name must stay exactly that,
with no extension.

**File > Open** offers "Garment Designer Files (*.gds)" and "Garment Styler 1.0 Files (*.gst)".
It reads no other formats. A document records the version that saved it; Help > About shows it.
A damaged or wrong file gives "the data in the document ... has been damaged" or "OS Error
Code: 9997". There is no list of recent files.

According to the help, a saved document holds the sloper, the styles, lengths, additions, grid,
dimensions, gauge, scale and display settings.

**The format**, for anyone reading these files without the program: eight plain bytes
`GS000000`, then text scrambled byte by byte. For each byte `c` after the header, numbered `i`
from 0, with all arithmetic modulo 256:

```
A = 113 37 53 173 7 67 23
B = 13 127 41 107 19 179 97 199 43 163 131 11 149
x = c * 19
plain = x - A[i mod 7] * B[i mod 13] - prev
prev = x                 (prev starts as 199)
```

The result is lines ending in LF, with TAB between fields. A sloper list starts with a line
`SIZE`, then one line per sloper: name, then the measurements in inches in a fixed order. A
document starts with the line `GS PROJECT`, then a format number, the sloper, version lines,
settings, and the style choices as name and value pairs.

## All the menus

With no drawing open, nearly everything except New, Open, Exit and Edit New Document Defaults is
grey. Some items come and go with [Menu Mode](#menu-mode).

**File:** New (Ctrl+N), Open (Ctrl+O), Close (Ctrl+W), Save (Ctrl+S), Save As, Page Setup, Print
(Ctrl+P), Exit (Alt+F4). Close, Exit and Window > Close All ask about unsaved slopers; the help
says they also ask about unsaved changes to the drawing (the demo doesn't).

**Edit:** Undo (Ctrl+Z), Cut (Ctrl+X), Copy (Ctrl+C), Paste (Ctrl+V); Undo All Movement Of
Selected Points, Undo All Point Movement; *Garment:* Rotate Right 45 Degrees, Rotate Left 45
Degrees; *Pixel-Per-Stitch:* Flip Horizontal, Flip Vertical, Rotate Right, Rotate Left (live in
the graphics and layout windows); Edit New Document Defaults.

**Sloper:** New Simple Fit, New Refined Fit, Edit (Ctrl+E), Save, Discard Unsaved (or Edited)
Sloper, Delete.

**Options:** Project, Garment, Knit; Top/Dress Length (Ctrl+L), Bottom Length,
Units/Gauge/Sett/Count, Yarn Data, User Header Fields, User Info Fields; Enable Symmetry
(Ctrl+5), Symmetry Options (Ctrl+6).

**Additions:** Enabled Additions; Standard Bands (Ctrl+D), Add Band (Ctrl+B); Add Facing
(Ctrl+F), Add Extension (Ctrl+T), Add Hem (Ctrl+H); Global Seam Allowance (Ctrl+Y), Custom Seam
Allowance (Ctrl+K); Edit Custom Additions; Delete Selected Additions, Delete All Additions.

**Extras:** Enable Extras (Ctrl+'); *Collars:* None, Joined At Back, Joined At Front; Cuffs;
*Pockets:* Top/Dress Chest, Top/Dress Hip, Top/Dress Hem, Bottom Hip, Bottom Thigh, Delete All
Pockets, Separate Pattern Pieces (Ctrl+/); *Edging:* Top/Dress (Neckline, Hem, Sleeve Hem),
Bottom Hem, Delete All Edgings; *Shapes:* Shape 1, Shape 2, Shape 3, Delete All Shapes; Delete
All Extras.

**Generate:** Pattern Pixel-Per-Stitch Graphics, Band Pixel-Per-Stitch Graphics; Shaping
Instructions (Ctrl+I), Yarn Calculations, Area, Pattern Layout; Project Summary, Sloper
Measurement Chart (Ctrl+M), Information And Recommendations.

**Display:** Grid Settings; Show Grid (Ctrl+G), Show Pagination, Print Preview; Show Dimensions
(Ctrl+U), Show Counts (Ctrl+R), Dimensions/Counts Options; Pieces (Ctrl+A); Show Sloper
(Ctrl+8), Show Pattern (Ctrl+9), Show Both (Ctrl+0); Scale To Fit (Ctrl+J), Scale To; Final
Pattern (Ctrl+7), Highlight Moved Points.

**Window:** Cascade, Tile, Arrange Icons, Close All.

**Help:** About Garment Designer, Garment Designer Help (the demo's say "Garment Designer Demo").
The help window has Summary, Index and Back.

## Keys and mouse

| Key | Action |
|---|---|
| Ctrl+N, O, W, S, P | new, open, close, save, print |
| Ctrl+Z | undo or redo the last move |
| Ctrl+E | edit the sloper |
| Ctrl+L | top/dress length |
| Ctrl+5, Ctrl+6 | symmetry on/off, symmetry options |
| Ctrl+D, B, F, T, H, Y, K | standard bands, band, facing, extension, hem, global allowance, custom allowance |
| Ctrl+', Ctrl+/ | extras on/off, separate pocket pieces |
| Ctrl+I, Ctrl+M | shaping instructions, measurement chart |
| Ctrl+G, U, R, A | grid, dimensions, counts, pieces |
| Ctrl+7, 8, 9, 0 | final pattern, sloper, pattern, both |
| Ctrl+J, Ctrl+1 to 4 | scale to fit, actual size, 1/2, 1/3, 1/4 |
| arrows | nudge the selection 1/16 inch |
| S held while selecting | this side only |
| i, a, j, l, r, h, f, k, c | [which pieces are shown](#which-pieces-and-how) |
| 1, 2, 3, 4 | project options, garment options, knit options, yarn data |
| 5, 6, 7 | yarn calculations, area, pattern layout |
| g, b, m | pattern graphics, band graphics, information and recommendations |
| d, e, p | dimensions/counts options, edit custom additions, print preview |
| x, y, z | flip or turn a piece in the graphics and layout windows |

The mouse: click selects, Shift+click adds or removes, drag from empty space boxes, drag on a
selection moves it. The right button and double click do nothing in the drawing. (Double click
the **+** button for the symmetry options.)

## Messages and traps

Most messages have a box: "Only show this message when warning (or error) icon is clicked", or
"Don't show this message again during this session". The icon at the bottom left stays while the
cause remains; click it to read the message again.

| Message | Meaning and cure |
|---|---|
| Warning i: Be sure to read the Recommendations... | you moved points, or chose a style that needs care. Look at Generate > Information And Recommendations |
| Warning 3: ... front and back measurements are being averaged | the style can't use unequal measurements |
| Warning 9: This is a Six-Gore Skirt | cut three front and three back pieces |
| Warning 51: Top Plus Bottom is a limited use preview | work in Top or Bottom |
| Warning 52: switched to a fractional display | some values will still show as decimals |
| Warning 101: you have changed the orientation | you may want to move the zero point |
| Warning 102: no Seam Allowance width | Pattern Layout without allowances |
| Error 2, Error 8: Sleeve Style not supported with Saddle, Raglan | pick another Sleeve Style or Combo None |
| Error 12: the two underarm points | move them together, or undo |
| A valid number must be entered for each measurement shown | fill the field, or untick its box |
| Item must not be blank / must be a number / must not be zero or negative | a name or width field |

The traps:

- **A top length less than the armhole depth** (9 inches or less on a Misses 6 basic top) breaks
  the drawing and brings up "An unexpected error has occurred. Please contact Cochenille...",
  again at every redraw. Set the length back to 0, or close the drawing.
- **A grid spacing of 0** is accepted, and the pattern pieces vanish. Set it to 1 again.
- **Closing a drawing in the demo** loses it silently.
- **Discard Sloper, Delete All Additions and the Delete All extras** don't ask.

## The 2002 demo

The Windows demo of 2002 calls itself version 1.1b2 (© 1995-2002). It is installed with its own
setup program, and it too can't save or print. It is an older, smaller program. What it lacks,
compared with 2.1:

- the Extras menu (collars, cuffs, pockets, edgings, shapes);
- Princess and Empire tops, the Princess dress and the Empire skirt;
- Average-Yoke1 and Average-Yoke2;
- Tailored Collar;
- the Body Double darts;
- the Dressmaking armhole;
- Rotate 45 Degrees.

It opens with dimensions shown, and some wording differs ("Garment Area", "Garment Pieces").
