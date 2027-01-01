# Using Wild Things! 1.0 (Windows, 2003)

[![The pattern of a clothesline apron](pictures/wild-things.png)](https://youtu.be/1v2yV8_HHHs)

Wild Things! is a free Windows program that draws full-size sewing patterns for hats, wraps,
bags, footwear and pockets to the sizes you choose, and lets you plan where machine embroidery
goes on them. It is by Wild Ginger Software, Inc.; the About box says "Software Written and
Developed by: Lisa Shanley, Ph.D." (copyright 1998-2003, www.wildginger.com).

It is not a drawing program. You pick a style, set a few measurements, and it drafts the pieces.
You cannot draw or reshape lines.

This page covers version 1.0 (the program file is marked 1.00). The program's own two manuals are in its folder:
`WildThingsHelp.pdf` (14 pages) and `WildThingsSewingHelp.pdf` (26 pages of sewing
instructions).

There's a [film of drawing a clothesline apron with a bellows pocket](https://youtu.be/1v2yV8_HHHs) in it.

## Read this first

- **There is no Save or Open.** Patterns and embroidery plans can only be printed.
  The program does write working files that you can copy and keep: see [Files](#files).
- **Don't right-click the sketch** (lower right of the main screen) **or the Embroidery
  drawing.** The program dies at once, without a message. Its window may stay on the screen
  but no longer answers.
- **Choose units before sizes.** Changing between inches and centimetres resets every size box
  to its default, but the pattern on screen keeps the old sizes until you choose something.
- **Typing into a size box does nothing.** Pick from the list.
- **The style sheet for Slippers and Thongs shows the wrong sizes.** It prints the Wraps
  boxes. The pattern pieces themselves follow the Footwear boxes.
- **Have a printer installed before you click Print.** Without one the program stops with an
  error.
- **Yellow pages stay selected** on the print screen after you go back to moving pieces, and
  only they will print.
- **Untick Flap before you choose No Pocket,** or the flap is still drawn and printed.
- **Back on the Embroidery screen throws your work away.** Print first.

## Getting and running it

The maker's installer is `wildthingssetup.exe` (4,683,608 bytes, SHA-256
`99b29f34931ab452660888b612574c40d3124396c56fbc3f85c33afa8ca831d6`). The Internet Archive has
[the copy from wildginger.com](https://web.archive.org/web/20030809040235id_/http://www.wildginger.com:80/downloads/exe/wildthingssetup.exe).
It asks for no key, serial number or dongle, and the Read Me calls the program freeware and
"fully functioning".

Run the installer and click Next until it finishes. It installs to `C:\WGWildThings` and makes
"Wild Things!" shortcuts on the desktop and Start menu. It is a 32-bit program written in
Visual Basic 6.

**The installer lacks two Microsoft libraries that the program needs:**

- `MSVBVM60.DLL`, the Visual Basic 6 runtime
- `MFC42.DLL`, which its drawing control `CADEngine3.ocx` uses

If your Windows doesn't already have them, the program does not open. Get Microsoft's
Visual Basic 6 runtime and the Visual C++ 6 runtime (for MFC42), then register the controls
with the **32-bit** `regsvr32` (on 64-bit Windows it is in `C:\Windows\SysWOW64`):
`msvbvm60.dll`, `CADEngine3.ocx`, `MSCOMCTL.OCX`, `COMDLG32.OCX`, `SSLstBar.ocx` and
`IGThreed40.ocx`. The installer's own attempt to register `CADEngine3.ocx` fails if
`MFC42.DLL` is not there yet.

It runs under Wine once those two libraries are in the prefix and registered as above. The
crashes and the printing fault described on this page were seen under Wine, and may not happen
on an old Windows PC.

The window opens maximised, but what is inside it has a fixed size and doesn't stretch. You
need a screen of about 800 x 600. The window's X and Alt+F4 close the program without asking.

## The welcome window

| Button | Key | What it does |
|---|---|---|
| **Create Wild Things!** | Alt+C, or Enter at start | opens the main screen |
| **Wild Ginger on the Web** | Alt+W | warns "Please make certain that you are connected to the internet", then opens the maker's site in your browser |
| **More Fun Stuff** | Alt+M | a page of web links |
| **Exit** | Alt+E | closes the program |

Tab moves round the buttons and the logo. Escape does nothing.

**More Fun Stuff** lists these sites, as they were in 2003. *Embroidery designs:* Singer Sewing
Machine Co. (www.singershop.com), The Martha Pullen Co. (www.marthapullen.com), Cactus Punch
(www.cactuspunch.com), Oklahoma Embroidery Supply and Design (www.oesd.com). *Fabrics, notions
and trims:* The Rainshed (www.therainshed.com), The Green Pepper (www.thegreenpepper.com).
**Back** (Alt+B) returns.

## The main screen

From left to right:

- the menu, headed **Patterns**
- **Hats** and, below, **Wraps**, each with their size boxes
- **Bags**
- **Footwear** and, below, **Pocket**
- three drawing windows: the **pattern pieces** (large, top), the **pocket** (lower left) and a
  **sketch** of the finished article (lower right)

One accessory is chosen at a time, from Hats, Wraps, Bags or Footwear. A pocket is chosen
separately and goes with it. At start **Sun Hat** and **No Pocket** are chosen.

The sketch is only an approximation and doesn't show every setting. It never shows
the pocket. (The sketches of some bags have a pocket drawn on them even when you have chosen
none, and there is no piece for it.)

The **mouse wheel zooms** each of the three windows (up is in). The pattern window keeps its
zoom when you change style. Clicking and dragging in these windows do nothing.

### The menu

| Item | What it does |
|---|---|
| **Print** | Print Setup, then the [print screen](#printing) |
| **Embroidery** | the [Embroidery Planning](#embroidery-planning) screen |
| **Sewing Inst.** | opens the sewing instructions PDF in your PDF reader. With no reader, nothing happens |
| **Help** | opens the help PDF the same way |
| **Units** | a box, **Set Drawing Units**: **Inches** (the default) or **Centimeters**, then **Save** |
| **About** | copyright, author and licence; **Close** |
| **Exit** | closes at once, without asking |

The menu items are links to click. Tab moves through the style buttons and size boxes; there
is no help key (F1 does nothing).

## Size boxes

Only the boxes that apply to the chosen style are enabled. The patterns redraw as soon as you
change one.

- **Choose from the drop-down list,** or click in the box and use the Up, Down, Page Up and
  Page Down keys, which redraw at each step.
- After the program has put a default in a box, the arrow keys don't count from the number
  shown. With Height showing 12, the first press of Down can jump to 1 or 2. Watch the number.
- Typed digits are ignored. Delete empties the box, but the program goes on using the last
  value.
- Nothing checks that the sizes make sense together. You can draw a 1 x 1 inch tote bag with
  full-length straps.

**The program drafts in whole inches** for most sizes:

- **Pocket Height and Width in halves are rounded to the nearest even whole number:** 4.5 x 3.5 gives a
  4 x 4 pocket, 6.5 x 5.5 gives 6 x 6. The box and the pattern then disagree, and no message tells you.
- **In centimetres, sizes other than Around Head are rounded to whole inches** before the pattern is drafted:
  a band height of 14 cm is drafted 6 in (15.24 cm), a bag width of 40 cm as 16 in (40.64 cm), a shawl length
  of 100 cm as 39 in (99 cm). A 10 x 8 cm pocket is drafted 4 x 3 in. The style sheet shows the converted
  figure (15, 41, 99), though for pockets it shows what you chose. Around Head is used as chosen. Measure the
  printed piece if a centimetre matters.

**What is remembered while the program runs:**

| Settings | When you choose another style |
|---|---|
| Hats: Around Head, Brim Depth, Band Height | kept |
| Ear Muffs Diameter | back to 5 |
| Footwear | kept between Slippers and Thongs |
| Wraps and Bags | back to the new style's defaults |
| Pocket Height, Width and the Flap tick | kept |

Nothing is remembered after you close the program, not even the units.

### Ranges

| Setting | Inches | Centimetres |
|---|---|---|
| Around Head | 7 to 30, in halves | 17.78 to 75.78, in halves |
| Brim Depth, Band Height, ear muff Diameter | 1 to 20 | 3 to 51 |
| Wraps: Finished Length | 10 to 50 | 25 to 127 |
| Wraps: Finished Width (Evening Wrap, Tunic, Apron, Shawl) | 5 to 25 | |
| Wraps: Finished Width (Poncho, Cape) | 20 to 75 | 51 to 191 (Poncho) |
| Bags: Height | 1 to 40 | 3 to 102 |
| Bags: Width | 1 to 30 | 3 to 76 |
| Bags: Depth | 1 to 20 | 3 to 51 |
| Bags: Diameter | 1 to 20 | |
| Footwear: Finished Length | 5 to 15 | 13 to 38 |
| Footwear: Finished Width | 3 to 7 | 8 to 18 |
| Pocket Height and Width | 2 to 15, in halves | 5 to 38 |

Where the centimetre column is empty, open the list in the program to see its ends.

### Units

In centimetres the lists go in whole centimetres (except Around Head). The defaults become, for
example, Around Head 55.88 (the box shows 56) and Brim Depth 10. The boxes are narrow, so a
long number may not show all its digits.

Changing units puts every box back to its default **but does not redraw the pattern**. If you
had set Around Head to 30 inches and switch to centimetres, the box shows 56 and the style
sheet says 55.88, while the pieces are still drafted for 30 inches. Choose the style again, or
change a size, before printing. Printing is full size in either unit; the "Page Area" on the
print screen stays in inches.

The help says Units "toggles" between the two; it actually opens the box described above.

## Seam allowance and marks

Every piece is drawn with two lines: the inner is the **sewing line**, the outer the **cutting
line**, **3/8 inch (0.9525 cm)** outside it. You cannot change the seam allowance. So a flat
piece for a finished size of 9 x 5 cuts 9.75 x 5.75.

Each piece is labelled with its name and how many to cut. The labels are small; on screen,
zoom in to read them. Small circles and squares along the seams are the matching marks that the
sewing instructions call empty or filled circle and rectangle symbols. "CF" and "CB" are centre
front and centre back.

## Hats

Defaults: Around Head 22, Brim Depth 4, Band Height 4, Diameter 5. Around Head is the
measurement round the forehead.

| Style | Settings used | Pieces, as labelled |
|---|---|---|
| Sun Hat | Around Head, Brim Depth, Band Height | Sun Hat Brim - Cut 2; Sun Hat Crown - Cut 1; Sun Hat Band - Cut 1 |
| Beret | Around Head, Band Height | Beret Crown - Cut 1; Beret Band - Cut 1; Beret Lower Band - Cut 1 |
| Baseball Hat | Around Head, Brim Depth, Band Height | Crown Front - Cut 2; Crown Side - Cut 2; Crown Back - Cut 2; Brim - Cut 2; Tie - Cut 2 |
| Visor | Around Head, Brim Depth, Band Height | Visor Brim - Cut 2; Visor Band - Cut 1 |
| Ear Muffs | Around Head, Diameter | Ear Muff - Cut 4; Front Headband - Cut 1; Back Headband - Cut 1 |
| Ear Warmers | Around Head, Band Height | Ear Warmers - Cut 2 on CF Fold |
| Ski Hat | Around Head | Hat, Cut 1 on Fold, with a 3 in (7.5 cm) hem |
| Rain Hat | none (one size) | Rain Hat - Cut 2; Rain Hat Drawstring - Cut 2 |
| Newsboy Cap | Around Head, Brim Depth, Band Height | Crown - Cut 8; Newsboy Hat Brim - Cut 2; Newsboy Hat Band - Cut 1 |

What the settings change:

- **Around Head:** every piece of the hat (for Ear Muffs, only the headbands). The Ski Hat is
  drafted 2 inches smaller than the figure, to allow for stretch.
- **Brim Depth:** only the brim.
- **Band Height:** the band on the Sun Hat, Visor and Newsboy Cap; the height of the Ear
  Warmers; the three crown pieces of the Baseball Hat; the Beret's crown and band.
- **Diameter:** the size of the ear muff. **The headbands get shorter by as much as the muff
  gets bigger.** At Around Head 22 the finished front headband is 12 minus the diameter and the
  back one 10 minus the diameter. From a diameter of 10 up they become nothing or are drawn
  inside out, with no warning.

## Wraps

| Style | Default length x width | Pieces, as labelled |
|---|---|---|
| Evening Wrap | 50 x 15 | Evening Wrap - Cut 2 (with a buttonhole mark near the point) |
| Tunic | 25 x 12 | Tunic Front - Cut 2; Tunic Back - Cut 2 on CB Fold |
| Poncho | 35 x 60 | Poncho - Cut 2 on CF Fold; Poncho Collar - Cut 2 on CB Fold |
| Apron | 35 x 20 | Apron - Cut 1; Tie Ends and Neck Strap - Cut Three |
| Shawl | 30 x 15 | Shawl - Cut 4 |
| Cape | 35 x 60 | Cape - Cut 4 |

**Finished Length** changes the length of the main piece only (not the Apron's ties or the
Poncho's collar). **Finished Width** changes its width; on the Shawl a greater width also makes
the piece longer. The collar of the Poncho stays the same size. A short length with a wide
width can give an odd shape: an Evening Wrap 10 long and 15 wide comes out as lobes.

Where the measurements are taken:

- Evening Wrap: length from the left end to the point at the right; width across the wide end,
  top to bottom.
- Apron: length from the top of the centre front to the hem; width side seam to side seam at
  the hem.
- Shawl: length from the top of the centre front seam to the hem; width from the centre front
  seam to the side seam at the hem.

The help says nothing about the Tunic, Poncho or Cape. It and the sewing instructions describe
a **Wrap Vest**, which this version doesn't offer.

## Bags

| Style | Height | Width | Depth | Diameter | Pieces, as labelled |
|---|---|---|---|---|---|
| Tote Bag | 12 | 15 | 3 | | Tote Bag Side - Cut 2; Tote Bag Bottom and Side Panel - Cut 1; Tote Bag Straps - Cut 2 |
| Gym Bag | 10 | 25 | 3 | | Gym Bag Side - Cut 2; Gym Bag Top and Side Panel - Cut 2 ("Zipper Placement"); Gym Bag Bottom - Cut 1; Gym Bag Straps - Cut 2 |
| Yoga Mat Bag | 20 | | | 4 | Yoga Mat Bag - Cut 1; Yoga Bag Bottom - Cut 1; Yoga Bag Straps - Cut 1 |
| Waist Wallet | 4 | 7 | | | Waist Wallet - Cut 2 ("Zipper Length - 5"); Welt Opening - Cut 2; Waist Wallet Straps - Cut 2 |
| Back Pack | 14 | 16 | 3 | | Back Pack Body - Cut 2; Back Pack Flap - Cut 2; Bag Bottom and Side Panel - Cut 1 |
| Evening Bag | 6 | 9 | | | Evening Bag - Cut 2; Ruffle - Cut 1; Strap - Cut 1 |
| Shoulder Bag | 10 | 12 | | | Shoulder Bag Body - Cut 2; Shoulder Bag Flap - Cut 2; Shoulder Strap - Cut Two; Shaped Shoulder Strap - Cut Two |
| Travel Tote | 15 | 25 | 3 | | Travel Tote - Cut 1, with red fold lines ("Cut webbing for straps - 96 IN") |
| Drawstring Bag | 10 | 7 | | | Drawstring Bag - Cut 2; Drawstring Bag Lining - Cut 2; Drawing - Cut Two (the drawstring) |
| Carrying Case | 7 | 3 | | | Carrying Case - Cut 2; Tab - Cut Two |
| Ergo Bag | 20 | 10 | 3 | | Ergo Bag Body - Cut 2; Bag Bottom and Side Panel - Cut 1; Ergo Bag Front Pocket - Cut 2; Welt Opening - Cut 2; Bag Side Pocket - Cut 1; Straps - Cut 1 |
| Clutch Purse | 6 | 9 | 2 | | Clutch Purse - Cut 2; Clutch Purse Bottom - Cut Two; Strap - Cut 1 |
| Tie Bag | 6 | 9 | 2 | | Bag Body - Cut 4; Bottom Panel - Cut 1 |

Height is top to bottom, Width left to right, Depth front to back, Diameter the bottom circle
of the Yoga Mat Bag.

The Ergo Bag comes with its own front and side pockets and a zip opening, and the Waist Wallet
with a zip opening. Their sizes follow the bag and can't be set separately.

What stays fixed or behaves unexpectedly:

- The straps of the Tote, Gym, Evening and Clutch bags don't change with the bag's size.
- The Waist Wallet's waist straps get **shorter** as the wallet gets wider. Its zip is 2 inches
  less than the width, so at width 1 the label reads "Zipper Length - -1".
- The webbing length on the Travel Tote follows the size.
- The Carrying Case's tab is one size.

## Footwear

| Style | Settings | Pieces, as labelled |
|---|---|---|
| Slippers | Finished Length 9, Finished Width 5 | Slipper Bottom - Cut 4; Slipper Top - Cut 4 |
| Booties | none | a booty and a sole, each with sizes S, M and L nested |
| Thongs | Finished Length 9, Finished Width 5 | Thongs Bottom - Cut 4; Thongs Top - Cut Two; Loop - Cut Two |

Length is from the tip of the big toe to the back of the heel; width is across the widest part
of the foot. Length changes the soles and the slipper top. Width changes the soles,
the slipper top and the length of the thong strap. The thong loop is one size.

The booties are a single fixed drawing for adult women, labelled "Slippers - Cut 2 on
Fold" and "Slipper Sole - Cut 2", with "3/8" (1 cm) Seams", "Elastic Placement Line" and
"Ankle Line". Nothing is chosen in the program: **cut on the line of your size**.

**The style sheet for Slippers and Thongs is wrong:** its "Finished Length" and "Finished
Width" are those in the Wraps boxes (for example 20 and 15), not the footwear sizes. Write the
real sizes on your printout.

## Pockets

Choose **No Pocket**, **Patch**, **Pleated**, **Chevron**, **Bellows**, **Pouch**, **Tulip**,
**Round**, **Slant**, **Tucked**, **Accordian** (sic) or **Square Cargo**, then **Height** and
**Width** (4 and 3 by default). These are finished sizes. The pocket appears in the
lower left window and gets its own **POCKET** tab on the print screen.

| Pocket | Cut size of the piece at height 4, width 3 (inches) | Notes |
|---|---|---|
| Patch | 3.75 x 5.75 | rounded lower corners; hem |
| Pleated | 5.25 x 5.75 | labelled "Tucked Pocket" by mistake |
| Chevron | 3.75 x 6.83 | pointed bottom |
| Bellows | 5.75 x 5.75 | |
| Pouch | 6.05 x 3.82, plus a band 3.75 x 1.75 | |
| Tulip | 3.80 x 4.88 | |
| Round | 5.31 x 4.75 | a circle with a flat top; wider than the width you set |
| Slant | 3.75 x 6.14 | slanted top |
| Tucked | 5.25 x 5.75 | more fold lines than Pleated |
| Accordian | 9.75 x 8.75 | zigzag lower edge |
| Square Cargo | 3.75 x 4.75 | one corner cut off |

**Flap** adds a piece labelled "Upper Flap" with a pointed lower edge. It is as wide as the
Width you set; its straight sides are a third of the pocket's height, and the point adds
about 1 inch.

The Flap box works on its own:

- With the box ticked and no pocket ever chosen, you get just a flap.
- If you choose **No Pocket** while it is ticked, the box goes grey but **stays ticked**, and
  the flap is still drawn and printed. To get rid of it, choose a pocket, untick Flap, then
  choose No Pocket.

The style sheet records the pocket's style and size but not the flap.

## Printing

Click **Print** in the menu.

1. The program at once writes its [files](#files).
2. Windows' **Print Setup** box appears: printer, Properties, paper size, source and
   orientation. **OK and Cancel both go on** to the print screen.
3. On the print screen, arrange the patterns, then click the printer button.
4. A box shows the drawing, printer, number of pages and page area, and asks "Are you ready to
   print?" **Yes** prints; **No** and **Cancel** don't.

With no printer installed you get "Before you can perform printer-related tasks... you need to
install a printer", then "Run-time error '-2147417848 (80010108)': Automation error", and the
program ends.

### The print screen

The title is **Print : PATTERNS**, **Print : POCKET** or **Print : STYLESHEET**, according to
the tab. Red dashed lines show how the drawing falls on sheets of paper. Each tab is printed
separately.

| Control | What it does |
|---|---|
| Scale list | **Full Scale** (true size, the default), **Half Scale**, **Quarter Scale**, **Fit to Paper**. It applies to all tabs |
| **Page Select** / **Piece Select** | choose which sheets print, or move pieces. Piece Select is the default |
| **Rotate** | turns the selected piece 90 degrees anticlockwise |
| **Flip X** | turns the selected piece upside down (the help calls it Flip Horizontal) |
| **Flip Y** | mirrors it left to right (the help's Flip Vertical) |
| **All to Black** | prints every colour in black |
| Line width | **Normal**, **Medium**, **Bold** (1, 2 or 4 printer dots at 300 dpi) |
| **Print Setup** button | the Windows box again. Paper size and orientation are kept until you close the program |
| **Print** button | prints the current tab |
| **Close** | back to the main screen |
| Tabs | **PATTERNS**, **POCKET** (only with a pocket or flap), **STYLESHEET** |

**Moving pieces (Piece Select).** Click inside a piece: it turns red. You can select several.
Press on it and drag slowly to move it. Click outside the pages to deselect. The program lets
pieces overlap without warning, and recounts the pages as you go. The help says some printer
drivers need Print Setup to be opened and closed once before pieces will move.

**Choosing sheets (Page Select).** Click a sheet to turn it yellow, again to clear it. Only the
yellow sheets print; with none yellow, all print. **The yellow sheets still apply when you
switch back to Piece Select.** Check the page count in the "ready to print?" box.

With Quarter Scale or Fit to Paper, Page Select, Piece Select, rotate and flip are greyed.
Quarter scale is useful as a cheap check of the design before the full-size print.

**Your arrangement is not saved.** After Close the print screen starts again with the original
layout, Full Scale and Normal lines.

**Saving paper.** The help suggests legal-size paper (8.5 x 14) or, if your printer's driver
offers a custom paper size, roll, banner or tractor paper printed in one long strip. How long
and wide you can go depends on the driver.

As an example, a Sun Hat for a 22 inch head at full scale takes 8 sheets of US Letter or A4
portrait and 6 of Letter landscape; at half scale 2 sheets of Letter.

**Putting the sheets together.** Every page has a filled square in each corner and a footer
such as `PATTERNS -- Col: 1  Row: 1 -- 1 of 8`. Pages are numbered down each column, then the
next column. Tape them so that the squares lie on top of each other. The overlap is very small
and can vary with the printer.

### The style sheet

A one-page record to keep with the pattern: "Wild Things!", the maker, the date, the style, the
settings that the style uses, the pocket if any, the seam allowance and the sketch. It has no
pattern pieces. (It is wrong for Slippers and Thongs, see [Footwear](#footwear).)

## Embroidery Planning

**Embroidery** in the menu opens a drawing of your pattern pieces (and pocket), on which you
can place pictures of embroidery designs to plan their size and position. It takes **.bmp** and
**.jpg** pictures. It does not read or write embroidery machine files.

Nothing here can be saved. **Back** asks "Patterns and embroidery design changes cannot be
saved. Return to previous screen?" Yes discards everything.

### The menu

| Item | What it does |
|---|---|
| **Back** | return to the main screen (see above) |
| **Open Image** | add a picture |
| **Scale Image** | resize the selected picture |
| **Rotate Image** | turn it |
| **Copy Image** | make one copy, 5 inches to the right; nothing is selected afterwards |
| **Flip Horz.** | turns it **upside down** |
| **Flip Vertical** | mirrors it **left to right** |
| **Zoom All** | show everything |
| **Zoom Win** | drag a box to enlarge that area |
| **Zoom In**, **Zoom Out** | the mouse wheel does the same |
| **Group** | join the selected pieces and pictures into one object |
| **Ungroup** | separate a group |
| **Print Pattern** | Print Setup, then the print screen with the pieces and pictures |
| **Help** | the help PDF |
| **Exit Program** | asks "Exit the Wild Things! program?" |

(The flips are named after the line the picture is flipped about. The names are as they act on
a picture that hasn't been rotated.)

### Pictures

**Open Image** shows the program's own **Open File** box, with drive and folder lists, a
preview, **Open** and **Cancel**. It starts in `C:\WGWildThings\Embroidery Images` every time.
That folder is empty after installing, so it is handy to copy your designs there.

A picture arrives with its **longest side 10 inches**, up and to the right, where it may lie
across the pieces. Scale it to the real size of your design. Its background is opaque and covers whatever lines
are under it.

### Selecting, moving and deleting

- **Select a picture** by clicking inside it: it is covered with red hatching.
- **Select a pattern piece** by clicking **on one of its lines**: the piece turns red.
- **Move** either by dragging. Over a selected object the pointer becomes a four-way arrow
.
- **Delete key** removes the selected picture. There is no undo. Pattern pieces can't be
  deleted.
- Scale, Rotate, Copy and the flips work on pictures only. Otherwise you get "Please select an
  image."

### Scale and rotate

**Scale Image** opens a box with **Horz. Dist.** and **Vert. Dist.** as percentages of the
present size. Type a figure or use the arrows (1 % steps), then **Apply**. **Proportional**
(ticked) keeps the shape; untick it to stretch one way only. The box stays open until you
close it. The picture shrinks or grows about its middle.

**Rotate Image** offers 45 (the default), 90, 135, 180, 225, 270 and 315 degrees, or type an
angle in the **Deg.** box, then **Apply**. Angles are anticlockwise, and turns add up.

**Trap:** anything **over 90 and up to 270 degrees only turns the picture half way round**. To get 135 degrees, turn 90 and then 45; to get 270, turn 90
three times. 30, 45, 90 and 315 work as asked. A black-and-white (1-bit) BMP can go blank after turning
it 90 degrees: save such a design as a 24-bit BMP.

If parts of lines or pictures go missing after a change, use Zoom All to redraw.

### Keeping a design with its piece

Before you move pieces on the print screen, group each piece with the pictures on it, so that
they stay together:

1. Drag a box round the piece and its pictures.
2. Click **Group**.

The box must go right round an object to catch it. To move a group of pictures or pieces, drag a box round it
first, then drag one of its parts.

A click on a line of the piece then selects the whole group. **Ungroup** separates them again;
select the group first. With nothing selected you get "Please select the objects to group" or
"...to ungroup". The screen can be left partly drawn after Group, with a piece seeming to have
gone; Zoom All brings it back.

### Printing from here

**Print Pattern** goes to the same print screen, with only the patterns tab (the pocket is on
it) and no style sheet. **Under Wine the pictures printed as blank white boxes** of the right
size, so print one test page before relying on it.

The help advises emptying the Windows Temp folder now and then; the program leaves copies of
opened pictures there (`WG....bmp`).

## Sewing

The sewing instructions (**Sewing Inst.**, or `WildThingsSewingHelp.pdf`) give step-by-step,
unillustrated directions for each style, and assume some sewing knowledge. They don't cover
pockets, and the maker makes no promise that they are accurate. In short:

| Style | Level | Fabric, 45-60 in. wide (yards) | Also needed |
|---|---|---|---|
| Sun Hat | moderate | 3/4; lining 3/8 | interfacing 1 1/4 |
| Beret | easy | 3/4; lining 1/2 | interfacing 1 |
| Baseball Hat | moderate | 5/8; lining 3/8 | interfacing 3/8; button (optional) |
| Visor | easy | 5/8 | interfacing 3/8; Velcro, buttons or snaps |
| Ear Muffs | moderate | 1/2 | 1/2 yd of 1 1/4 in. (3 cm) elastic |
| Ear Warmers | super easy | 1/2, with some stretch | |
| Ski Hat | super easy | 3/4, stretch | |
| Rain Hat | moderate | 3/8 | |
| Newsboy Cap | moderate | 5/8; lining 3/8 | interfacing 3/8; button (optional) |
| Evening Wrap | easy | about 3, of 60 in. | interfacing 1/4 |
| Apron | super easy | 1 to 1 1/2 | webbing or cord for ties, if wished |
| Shawl | super easy | 1 to 1 1/2 | |
| Tote Bag | easy | 1/2 to 1 | |
| Gym Bag | advanced | 1/2 to 1 | heavy-duty zip |
| Yoga Mat Bag | easy | 1/2 to 1 | grommets and strap hardware, if wished |
| Waist Wallet | moderate | 1/2 | coil zip, length as printed on the piece |
| Back Pack | advanced | 1/2 to 1; lining the same | grommets, 2 oval rings, cord toggle, squeeze buckle, webbing, closures |
| Evening Bag | easy | 1/2 | trim for the ruffle |
| Shoulder Bag | easy | 1/2 to 1 | |
| Travel Tote | moderate | 1/2 to 2 | webbing as printed on the piece; heavy-duty zip |
| Drawstring Bag | easy | 1/2 to 1 | lining; cord, if not making the drawstrings |
| Carrying Case | easy | 1/4 to 1/2 | 1 in. square of Velcro |
| Ergo Bag | advanced | 1/2 to 1 | heavy-duty zip; strap hardware and closures, if wished |
| Clutch Purse | easy | 1/4 to 1/2 | lining |
| Tie Bag | easy | 1/2 to 1 | lining, if wished |
| Slippers | easy | 1/2 | interfacing 1/2, batting 1/2, binding or braid |
| Booties | easy | 1/2, polar fleece type | elastic 1/2; also lists interfacing and batting 1/2 each |
| Thongs | easy | 1/2 | interfacing 1/2, batting 1/2, binding or braid |

There are no instructions for the Tunic, Poncho or Cape.

**The labels on the pieces and the cutting lists in the instructions don't always agree.**
Read both before cutting:

| Piece | Label on the pattern | Sewing instructions |
|---|---|---|
| Sun Hat brim | Cut 2 | 4 in fabric, 2 in interfacing |
| Newsboy Cap band | Cut 1 | 2 (band and facing) |
| Rain Hat drawstring or tie | Cut 2 | 1, on the fold |
| Shawl | Cut 4 | 2 |
| Waist Wallet welt opening | Cut 2 | 1 |
| Ergo Bag welt opening | Cut 2 | 1 |
| Ergo Bag straps | Cut 1 | 2, or webbing |
| Travel Tote body | Cut 1 | 2, plus 2 lining |
| Ski Hat hem | 3 in (7.5 cm) | turn 2.5 in (6 cm) |

Many pieces also need cutting again in lining or interfacing, which the labels don't mention.

## Files

The program writes these into `C:\WGWildThings`, **without asking, over the previous ones**:

| File | What it holds | When it is written |
|---|---|---|
| `Patterns.las` | the pattern pieces; from Embroidery, the pictures too | the moment you click Print (before Print Setup); on entering Embroidery; on Print Pattern |
| `pocket.las` | the pocket and flap | on Print; also when you choose a pocket style, but then it holds what the pocket window showed before |
| `StyleSheet.dxf` | the style sheet | the moment you click Print |

To get an up-to-date set, click **Print** and copy the three files somewhere else. You don't
have to print anything: Close the print screen.

### Looking at a kept pattern again

The program has no Open command, but its print screen shows whatever is in these files if it
can't overwrite them:

1. Close the program. Copy your kept files into `C:\WGWildThings` under the names above
   (keep a pocket file only with the pattern it belongs to).
2. Mark them **read-only**.
3. Start the program and click **Print**. With a read-only `StyleSheet.dxf` a box "Can't open
   file" appears first: click OK.
4. The print screen shows the kept pattern, which you can print.
5. Close the program and remove the read-only mark.

The main screen still shows whatever you have chosen there, not the kept pattern.

### The .dxf style sheet

An ordinary ASCII **AutoCAD R12** DXF (AC1009) that CAD programs can read. The text and sketch
are in nested blocks: one named after the style (`SUNHAT`, `BEACHBAG` for the Tote Bag,
`HEADBAND` for Ear Warmers, and so on) holds the sketch, block `0` inserts it, and block
`DESIGN` holds the text and inserts `0`. It contains no pattern pieces.

### The .las pattern files

A binary format belonging to the program's drawing control. All numbers are little-endian;
coordinates are 8-byte doubles **in inches**, y upwards, even when the program is set to
centimetres. Lengths and counts are 4-byte unsigned integers.

```
u32  4            (version)
u32  1
u32  number of block definitions
  for each:  u32 name length, name; 2 doubles base point; u32 entity count; entities
u32  number of top-level entities
  entities        (to the end of the file)
```

Each entity:

| Offset | Content |
|---|---|
| 0 | u8 type |
| 1 | u16 colour (the 16 Windows colours; 0 is black) |
| 3 | u16 layer |
| 5 | 36 bytes of attributes |
| 41 | u32 number of points, then that many pairs of doubles |
| after the points | u32 length of extra data, then the data |

| Type | Entity | Points | Extra data |
|---|---|---|---|
| 1 | line | the two ends | none |
| 3 | circle | centre, a point on it | none |
| 8 | arc | start, a point on the arc, end | none |
| 7 | text | position | u32 length, the text, then a 136-byte font record: font name at byte 8, height (double, inches) at 88, angle (double, radians anticlockwise) at 104 |
| 14 | block insert | insert point | 80 bytes: block name (ends with a zero) at 8, x and y scale (doubles) at 48 and 56 |
| 125 | picture | lower left corner | u32 length, file path; u32 length, the whole BMP or JPG file; 3 doubles: rotation (radians), width, height. A negative width or height means mirrored |

Each pattern piece is a block (usually named by a number) placed by a top-level insert; a point
of the block lands at insert point + (point - base point). A group is a block containing
inserts. After Ungroup a piece's lines lie loose among the top-level entities and its old block
is left in the file unused. There are no polylines or splines. Some bytes of the attributes,
font record and insert data are leftover memory, so two files of the same pattern differ.
`pocket.las` with no pocket is 16 bytes.

A `.las` with pictures holds the full picture files and their paths.

### Other files in the program folder

| File | What it is |
|---|---|
| `WildThings.exe` | the program |
| `WildThingsHelp.pdf`, `WildThingsSewingHelp.pdf` | the manuals |
| `ReadMe.txt` | a short note from the maker |
| `WildThingsSymbols.pat` | symbol data; despite its name, DXF text |
| `Booties.vcd` | the booties drawing (Visual CADD format) |
| `Embroidery Images` | a folder for your pictures, empty at first |

There is no settings file.

## Messages

| Message | Meaning |
|---|---|
| Please select an image. | Scale, Rotate, Copy, a flip or Delete needs a picture selected |
| Please select the objects to group. / ...to ungroup. | nothing is selected |
| Patterns and embroidery design changes cannot be saved. Return to previous screen? | Yes discards the embroidery plan |
| Exit the Wild Things! program? | from Exit Program on the Embroidery screen |
| Please make certain that you are connected to the internet. | before a web link opens |
| Error #11: Error opening link. | no web browser could be started |
| Before you can perform printer-related tasks... | no printer is installed; the program then ends |
| Can't open file | `StyleSheet.dxf` is read-only |

## Where the program's help differs

- The print screen's **Page Select** is called "Tile Select" in the help.
- **Flip X** and **Flip Y** are called Flip Horizontal and Flip Vertical.
- The help has a Wrap Vest, and nothing on the Tunic, Poncho or Cape.
- **Units** opens a box; it does not simply toggle.
- The Delete key, and the files the program writes, are not in the help.
