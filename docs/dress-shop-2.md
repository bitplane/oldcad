# Using Dress Shop 2 (DOS, 1994)

[![The four pieces of a blouse: sleeve, front, back and collar](pictures/dress-shop-2.png)](https://youtu.be/mYZLU2fbMAU)

Dress Shop 2 is a sewing-pattern program for DOS from LivingSoft. You type in one person's body
measurements, choose a garment and its details, and it drafts the pieces to those measurements. It
then prints them at full size over several sheets, plots them on a pen plotter, or writes them to files.

The title picture says 2.0 and "(c) 1993 LivingSoft, Inc.", the installer says version 2.10, and the
start-up batch file says 2.1. All are the same program. This page is not about the later Windows
programs called Dress Shop.

No manual comes on the disks.

There's a [film of drafting a gardener's blouse](https://youtu.be/mYZLU2fbMAU) in it.

## What you need

- A PC with DOS 3.0 or later, or an emulator such as DOSBox-X.
- A hard disk (C:), at least 524K of free conventional memory, `FILES=20` and `BUFFERS=8` or more in
  CONFIG.SYS (the installer asks for 10 buffers).
- VGA for the pictures of styles (F8). Text-only screens are used on lesser displays.
- The two installation disks: DS2 INSTALL and DS2 GRAPHIC.

No serial number or password is asked for, although one help text speaks of a serial number on a card.

## Installing

1. Put the first disk in A:, type `A:` and then `INSTALL`. Every answer is followed by Enter.
2. `I` to install. Drive letter `C`. Monitor type `1` for VGA colour (2 VGA mono, 3 EGA or CGA, 4
   monochrome, plasma or grey-scale laptop, 5 CGA with snow). `Y` to start copying.
3. When it asks for the "Dress Shop 2 GRAPHICS DISK", put in the second disk, type `Y`, Enter.
4. It reports on CONFIG.SYS and offers to change it (`Y`/`N`). It then offers to install into
   Windows (`N` unless you want that).
5. The program is in `C:\DRESS2`.

**In DOSBox-X**, copy the files of **both** disks into one folder and mount it as a floppy
(`mount a FOLDER -t floppy`), and mount another folder as C: (`mount c FOLDER`). With both disks in
one folder the installer does not stop to ask for the graphics disk.

To catch printing in a file, put this in DOSBox-X's configuration before you start:

    [parallel]
    parallel1=file file:lpt1.bin timeout:3000

Whatever the program sends to LPT1 lands in `lpt1.bin`. The file is written afresh each time the port
is opened again, so copy it somewhere after each print.

## Starting and getting around

    C:
    CD \DRESS2
    DS2

Press a key at the title picture. Starting `SETUP.EXE` or the other programs by themselves only says
"This Program Must Be Run From DS2".

The **top menu**, "Dress Shop Two", has **Measure & Draft**, **Print**, **Configure** and **Quit**.
Move with the arrows and press Enter, or press the first letter.

**Measure & Draft** opens the **System Menu**:

| Item | Does |
|---|---|
| A. Main Menu | measurements and patterns |
| B. System Setup | defaults for new people, monitor, printer choice, your business name |
| C. Reindex | rebuilds the index files, at once and without a message |
| D. Delete | removes a person and their measurements |
| Esc. Quit | back to the top menu |

The **Main Menu** has **A. Measurements**, **B. Select Garment**, **C. Print Measurements** and
**Esc. System Menu**.

Esc always goes back one step. Esc at the top menu leaves the program without asking.

| Key | Does |
|---|---|
| F1 | help for the screen you are on; Esc closes it, F10 prints it, PgDn turns the page |
| F1 again, inside help | the list of function keys |
| F7 | in the design menus, go to the printing menu |
| F8 | in the design menus, a picture of the choices; any key closes it |
| PgDn | on a measurement or setup screen, save; while answering drafting questions, continue |

## Worked example: a straight skirt for a new person

This makes a person called ANNA, drafts a plain straight skirt for her, and prints it. All sizes are
in inches. Use these numbers first, then your own.

1. Start with `DS2`, press a key, choose **Measure & Draft**, then **A. Main Menu**, then
   **A. Measurements**.
2. At "Person's name" type `ANNA`, Enter. At "Do you want to copy from another user" press Enter
   (N). The Measurements Menu opens.
3. **A. User Setup**: press Enter to keep Body side `R`, Measure by `R` and Seam allowance `0.625`.
   Floor to hem `19`. Date, height and weight may stay empty. PgDn, `Y`.
4. **C. Skirts**. Type each number and press Enter; the cursor goes from box to box along each row.
   For the fraction in line 9 type `0712`, which shows as 7-1/2.

   | Line | Front | Back | Total |
   |---|---|---|---|
   | 5 Waist | 15 | 13 | 28 |
   | 9 Bust Span | 0712 | | |
   | 21 Abdomen Depth | 4 | | |
   | 22 Abdomen | 18 | 17 | 35 |
   | 23 Low Hip | 19 | 19 | 38 |
   | 24 Hip Depth CF, CB | 8 | 8 | |
   | 25 Hip Depth side | | | 8 |
   | 26 Floor to Ankle | 3 | | |
   | 27 Floor to Knee | 19 | | |
   | 28 Floor to Wide Hip | 32 | | |
   | 29A Floor to Waist CF, CB | 40 | 40 | |
   | 29 Floor to Waist | 40 | | |
   | 40 Crown to Floor | 65 | | |
   | 41 Floor to Hem | already 19 | | |

   PgDn, `Y`.
5. **D. Pants**: the skirt also needs **31 Inseam-Floor**, which only this screen has. Press Enter 20
   times, past the boxes already filled, to reach **30 Crotch Length**. Type `13` (front), `15` (back),
   `28` (total), then `29` for the inseam, pressing Enter after each. Press PgDn. It says "Must Enter",
   because the cursor is on an empty box: press the space bar, then answer `Y` to the save question.
   Without line 31 the drafting stops with ".Meas. 31 is missing."
6. Press Esc to leave the Measurements Menu. **B. Select Garment** (type `ANNA` if it asks for the
   name), **B. Skirts**, then `A` (Basic Straight) on the page of pictures.
7. Press Enter at the welcome box, then choose: Waistband `2` Fitted, Closure `4` Zipper, Placement
   `3` Back, Finish `1` Square Hem.
8. Seam allowance: Enter. Wear ease: press Enter for each of the eight values.
9. On the pieces screen leave the pieces as they are (R Front, R Back and Waistband set to `Y`,
   graphic printing mode `Y`) and press PgDn.
10. Darts `2`, Enter. Waistband width 1.250, Enter. Hem 2.000, Enter. Front dart depth, Enter.
11. The front is drawn on a black screen with "Do you want to Save?": press `Y`. Enter for the back
    dart depth, then `Y` for the back and `Y` for the waistband. At "Garment Complete" press the
    space bar.

The three pieces are now files in `C:\DRESS2`: `10000_01.PLT` (front), `10000_02.PLT` (back) and
`10000_03.PLT` (waistband), if these are the first you have drafted. **Copy them now if you want them
as drafted**: printing rewrites them.

12. **Choose your printer once, even if the right one seems to be shown.** As installed, Configure
    names an Epson FX80, but what is sent is HP laser printer (PCL) code. Top menu, **Configure**,
    Printer 1, Enter on **Choose Printer**, Enter on `LPT1`, Enter for the list; PgDn to your make,
    Enter, then your model, Enter. Press Esc until the top menu is back.
13. Top menu, **Print**, **Graphics mode**, press Space on ANNA's skirt, press Esc, and wait. On a
    LaserJet 3 this skirt takes sixteen Letter sheets.

## Measurements

### How they are typed

Each box is `inches - fraction`, such as `18- /`. The largest value has two digits before the point.
Type the inches and press Enter. A value below 1 in a box you enter is refused with "Must Enter".
To type a fraction, give two digits of inches, then the top and bottom of the fraction: `0712` is
7-1/2 and `1838` would be 18-3/8. Everything is in inches; weight and height are only notes.

Press PgDn to save; it asks "Do you want to save?(Y/N)". Esc asks "Are you sure?(Y/N)" and leaves
without saving.

The program gives **no instructions on how to take the measurements**, in its help or on screen. The
names below are all it says. Only for 13, Cap Height, does the help add: "Take it very carefully, it
is critical."

### A. User Setup

| Field | Meaning |
|---|---|
| Body side | `R` right or `L` left: the side you measured, and whose pieces are offered first |
| Measure by | `R` Regular (front and back, as halves of the body) or `S` SuperFit (four quarters) |
| Seam allowance | this person's usual allowance; 5/8 is 0.625 |
| Floor to hem | height of the hem above the floor, for skirts and dresses |
| Date, Height, Weight | notes only |

Check the seam allowance for each new person: it can start at 0.000, which drafts pieces with no seam
allowance.

### B. Bodice (blouses, dresses, outerwear)

In Regular fit the columns are Front, Back and Circum/Tot. "F, B" below means one box each.

| No. and name | Boxes |
|---|---|
| 1 Shoulder Length | one |
| 2 Full Length | F, B |
| 3 Center Length | F, B |
| 4 Bust | F, B, total |
| 5 Waist | F, B, total |
| 6 Shoulder Slope | F, B |
| 7 Bust Depth | one |
| 8 Bust Radius, and Cup Size | one, and a letter |
| 9 Bust Span | one |
| 10 Side Length | one |
| 11 Across Shoulder | F, B |
| 12 Across Chest/Back | chest, back |
| 13 Cap Height | one |
| 21 Abdomen Depth | one |
| 22 Abdomen | F, B, total |
| 23 Low Hip | F, B, total |
| 24 Hip Depth | CF (centre front), CB (centre back) |
| 25 Hip Depth side | one |

### C. Skirts

5, 9, 21, 22, 23, 24, 25 as above, then:

| No. and name | Boxes |
|---|---|
| 26 Floor to Ankle | one |
| 27 Floor to Knee | one |
| 28 Floor to Wide Hip | one |
| 29A Floor to Waist | CF, CB |
| 29 Floor to Waist (sides) | one |
| 40 Crown to Floor | one |
| 41 Floor to Hem | one (the same value as in User Setup) |

### D. Pants

The screen says "ALWAYS USE LARGEST SIDE". It has 5, 9, 21 to 29 and 40 as above, and:

| No. and name | Boxes |
|---|---|
| 30 Crotch Length | F, B, total |
| 31 Inseam-Floor | one |
| 32 Upper Thigh | one |
| 33 Mid Thigh | one |
| 34 Knee Straight | one |
| 35 Knee Bent | one |
| 36 Calf | one |
| 37 Ankle | one |
| 38 Ankle/Heel | one |

### E. Dresses

39 Ctr Back Neck to floor, 40 Crown to Floor, 41 Desired Hem to floor. The screen says "You must
enter all bodice and skirt measurements".

### F. Sleeves

The screen says "ALWAYS USE LARGEST BODY SIDE".

13 Cap Height, 14 Elbow Depth, 15 Overarm Length, 16 Bicep Circumference, 17 Elbow Straight, 18 Elbow
Bent, 19 Wrist, 20 Around Hand.

### What each garment needs

| Garment | Screens to fill |
|---|---|
| Blouse | Bodice, Sleeves |
| Skirt | Skirts, plus 31 from Pants |
| Pants | Pants |
| Dress | Bodice, Skirts (and 31), Dresses, Sleeves |
| Outerwear | Bodice, Sleeves (the cape also 40) |

### SuperFit

Set Measure by to `S` and save. The measurement screens then show Front-Lt, Front-Rt, Back-Lt,
Back-Rt and Circum/Tot, and halves already entered are shown split into quarters. Draft and print
both sides.

### Copying a person

A new name is offered "Do you want to copy from another user". Answer `Y` and give the name, or press
Enter for a list. Use it to keep two versions of one person, for example with two hem heights.

### Checks

The program checks the numbers while drafting:

- The quarters must add up to the total within 1/4 inch (bust, waist, abdomen, low hip).
- Back full length (2) must be greater than back center length (3), and front likewise.
- Shoulder slope (6) must be greater than across shoulder (11); shoulder length (1) cannot be zero.
- Unusual shoulder slopes, side length against back full length, or bust depth against cap height are
  warned about.
- Center hip depth (24) should not be larger than side hip depth (25).

### Printing the measurements

Main Menu, **C. Print Measurements**, give the name (Enter for a list, then its letter). Four pages of
text go to the printer at once, with no further question.

## Garments and styles

Main Menu, **B. Select Garment**, then the group, the name, and the letter of the style. Skirts, Dresses and
Outerwear show a page of pictures; type the letter.

| Group | Styles |
|---|---|
| A. Blouses | A Basic Bodice, B Unfitted Shirt, C Fitted Shirt, D Shell, E Oversized, F Princess Bodice |
| B. Skirts | A Basic Straight, B A-line, C Three-Tiered, D Circle, E Box Pleat, F Knife Pleat, G Wrap, H Flared |
| C. Pants | A Basic Trouser, B Tapered/Jean, C Warm-Up, D Leggings, E Slack, F Culottes |
| D. Dresses | A Basic Sheath, B Basic Shift, C Shirt Dress, D Wrap-Around, E A-Line, F Shirtwaist, G Blouson, H Princess |
| E. Outerwear | A Blazer Fitted, B Blazer Unfitted, C Double-Breasted, D Cape, E Vest Fitted, F Vest Unfitted |

What the program says of them:

- **Basic Bodice**: a 1 or 2 dart fitted "sloper", normally attached to a skirt; snug without ease.
- **Unfitted Shirt**: hangs straight from bust to hip, no darts; blouse, tee or, long, a tunic vest.
- **Fitted Blouse**: a "torso" pattern: follows the bust, fits at waist and hip, ends about at the hip.
- **Shell**: hangs straight, with a bust dart from the side seam.
- **Oversized**: no darts, dropped shoulders, scooped armholes; tee, blouse or night shirt.
- **Princess Bodice**: style lines from the shoulder over the bust to the waist.
- **Basic Straight skirt**: 1 or 2 darts, straight from the hips. **A-line**: slight flare from the
  hips. **Three-Tiered**: three tiers of equal height; uses much material. **Circle**: "poodle
  skirt". **Box Pleat**: large pleats front and back. **Knife Pleat**: narrow pleats all round.
  **Wrap**: has its own overlap; fasten with a waistband or a long tie (the tie is not drafted).
  **Flared**: like the A-line with more flare.
- **Trouser**: the basic sloper; without ease it fits exactly at the waist. **Tapered Jean**: closer
  under the seat and down the leg. **Warm-Up**: very loose, gathered top and bottom. **Leggings**:
  very fitted; knit material and stretch thread only. **Slacks**: closer at seat and thigh than the
  trouser. **Culottes**: split skirt with an A-line's flare.
- **Sheath**: a long torso pattern. **Shift**: the sheath with one waist dart left unmarked.
  **Shirt Dress**: unshaped, no darts. **Wrap**: from a vee neck; fasten with a tie or hook and eye.
  **A-Line**: fitted bust, skims the hips, flares. **Shirtwaist**: a slightly bloused bodice on a
  skirt. **Blouson**: a very full bodice hanging over a straight skirt. **Princess**: princess lines.
- **Fitted Blazer**: the torso pattern with more ease and deeper armholes. **Unfitted Blazer**: also
  a tunic vest without sleeves and collar. **Double-Breasted**: the unfitted blazer with a wider
  overlap. **Cape**: flows from the shoulders. **Fitted Vest**: a waistcoat. **Unfitted Vest**: hangs
  straight below the bust.

## Options: the designer menus

After the style comes a welcome box (Enter), then one small menu after another. Press the number.
Greyed entries do not go with what you chose before. Esc goes back a menu. F8 shows pictures, F7 goes
to printing.

| Group | Menus, in order |
|---|---|
| Blouses | Necks, Collars, Closures, Sleeves, Finish |
| Dresses | the same; Finish is Std Hem or Kick Pleat |
| Skirts | Waistbands, Closures, Placement, Finishes |
| Pants | Waistbands, Closures, Placement, Length, Finishes |
| Outerwear | Necks, Lapels, Closures, Sleeves, Finish |

| Menu | Choices |
|---|---|
| Necks (blouse, dress) | 1 Jewel, 2 Scoop, 3 Boat, 4 Vee, 5 Square, 6 Sweetheart |
| Collars | 1 None, 2 Standard, 3 Straight, 4 Mandarin (the help also names Fold Over and Peter Pan) |
| Closures (blouse, dress) | 1 None, 2 Front Button, 3 Front Zipper, 4 Back Button, 5 Back Zipper |
| Sleeves (blouse, dress) | 1 Sleeveless, 2 Straight with dart, 3 Straight, no dart, 4 Shirtmaker, 5 Gathered |
| Finish (blouse) | 1 Square, 2 Shirttail |
| Finish (dress) | 1 Std Hem, 2 Kick Pleat |
| Waistbands | 1 None, 2 Fitted, 3 Elastic |
| Closures (skirt) | 1 None, 2 Button, 3 Fly, 4 Zipper (None is greyed with a fitted waistband) |
| Closures (pants) | None, Fly, Zipper |
| Placement | 1 None, 2 Front, 3 Back, 4 Left, 5 Right (a fly goes in front only) |
| Finishes (skirt) | 1 Square Hem, 2 Kick Pleat |
| Length (pants) | 1 Ankle/Full, 2 Capri, 3 Toreador, 4 Pedal Pusher, 5 Knee, 6 Bermuda, 7 Jamaica |
| Finishes (pants) | None, Cuff |
| Necks (outerwear) | Jewel, Scoop, Vee |
| Lapels | None, Notch, Clover |
| Closures (outerwear) | Open, Front Button, Front Zipper |
| Sleeves (outerwear) | None, 1-Piece, 2-Piece |
| Finish (outerwear) | Square, Points, Curve |

Seen in use: accepting every default gives a skirt or trouser with no waistband piece; the Basic
Bodice greys out Shirttail (the Unfitted Shirt allows it); a Capri drafted with the recommended
answers had the same lines as Ankle/Full, only the label differing; for another length off the floor,
type it at "Enter inches from floor". The Sheath and Shift dresses with Front Button closure drew a
long thin triangle out from the neck of the front, on screen and in the file: check it before
cutting. Circle and Knife Pleat skirt pieces were labelled `Left` although the body side was `R`.

With a sleeve, drafting also asks for a **sleeve length** (2 short, 3 elbow, 4 three-quarter, 5
normal wrist; only wrist length goes with the darted sleeve) and a **cuff**: A hem only, B elastic, E
standard square, F French square end, G French pointed end.

## The drafting questions

Each question has the program's recommendation filled in. Enter takes it and goes on, PgDn accepts
the screen and continues, Esc stops.

**Seam allowance.** Enter for the person's own; `0.000` for no seams.

**Wear ease.** The program has "design ease" built in and adds "wear ease", which it works out from
your measurements and the pattern, so it differs between people and styles. Eight values: Bust (total), Across Back, Waist (total), Hip
(total), Bicep Circumference, Crotch Depth, Thigh, Mid Calf. Enter keeps each. (The skirt in the worked example gets 2.5, 1.0,
0.0, 2.0, 1.0, 0.75, 2.0 and 1.0.) All at 0.000 gives a
sloper. For pants, negative ease (`-1.00`) makes them snugger or suits stretch cloth. The screen lists
the eighths as decimals: 1/8 is 0.125, 3/8 is 0.375, 5/8 is 0.625, 7/8 is 0.875.

**Pieces.** `Y` or `N` for each piece and side (and waistband, facing, collar), then "graphic
printing mode?" and "Okay?". The side you measured is set to `Y`. A symmetrical person needs only one
side: cut it on doubled cloth.

**Style questions**, depending on what you chose:

| Question | Recommendation or limit |
|---|---|
| 2 dart or 1 dart skirt; 1 or 2 dart bodice; number and size of pants darts | the program says what your measurements allow |
| Front and back dart depth | e.g. 4.000 front, 4.800 back; over 1 inch |
| Waistband width | 1.250, finished |
| Elastic width | as recommended |
| Hem allowance | 2.000 on the straight skirt, 1.000 on the dress and blazer; 0.000 for none |
| Fly zipper length | 7.000 |
| Neckline depth (vee and others) | 3.000 below the jewel neck |
| Collar width | as recommended; the length follows |
| Button size and overlap | more than 0.25; overlap 1.500 on the blazer |
| Kick pleat height and width | 8.000 by 3.000; at least 0.25 |
| Cuff height (after folding) | as recommended |
| Pants length above the floor | up to the limit shown |
| Vest point, inches from center front | shown on screen |

The rows after "Button size" down to "Vest point" appear only with those options.

## Drawing and saving

With a skirt's **Kick Pleat** finish, the pleat comes as a separate rectangle beyond the hem in the back
piece's file. The "PIECE LENGTH" written on that piece includes it.


Each piece is drawn in green: the outer line is the cutting line, the inner the seam line, with darts
and notches. Then "Do you want to Save?":

| Key | Does |
|---|---|
| Y | saves this piece and goes on |
| N | goes on without saving it |
| Esc | back to the designer menus |

A skirt or trouser shows on screen turned a quarter turn from the way it lies in the file.

The drafting may stop with a warning, such as "We shifted the sleeve's top notch" or "We shortened
your side seams ... to accomodate sleeve measurements". Press the space bar. The warning is also
written on the piece; check the measurements it names before cutting.

At "Garment Complete" press the space bar. You are back at the top menu.

## Printing

### Choosing the printer

Top menu, **Configure**, "Printer 1" or "Printer 2", then **Choose Printer**: choose the port (LPT1,
COM1, COM2), press Enter for the list of makes, Enter on the make, Enter on the model. PgDn turns the
list; typing a letter does not jump. Esc back to the top menu to keep it.

The list has dot-matrix printers, HP LaserJet and other PCL printers, PostScript printers, HPGL
plotters (HP 7475A, DraftMaster, Houston DMP61/62, "Generic HPGL Plotter" from 12x9 to 36x48), a
screen "printer", and two file drivers: Adobe "PostScript EPS File" 300 or 600, and "ZSoft PCX File".

**Printer Config** holds: text or graphics mode, colour or mono display, paper feed (continuous or
sheets), pause between pages, wide or narrow paper, "printer similar to", colour selection, command
text sent before and after each print, data drive letter, and plot scale (1.000). **Printer Tests**
prints a test box in text or graphics mode and asks "Enter Printer Measurements?". Answer `Y` only
if you have measured the box: give its width (4.50 to 8.00) and height (2.50 to 6.00) in inches, as
decimals. This sets the print scale.

System Setup (System Menu, B) picks which of the two printers is active.

### Graphics mode

Top menu, **Print**, **Graphics mode**. A list shows your saved garments with number, date and time.
Press Space on each one wanted, then Esc to print them; or press Enter on a garment to mark single
pieces. Each piece is then processed with messages ("Reading ... Writing to printer 1") and "Press
Enter". With "Pause between pages" on, you press Enter after every sheet.

A piece larger than a sheet is **tiled**. Choose the printer in Configure first (step 12 above). An Epson or LaserJet sheet carries:

- join lines labelled like `10000_01-Vert @ 7.65 in.`,
- numbered circles at the corners, which meet their partners on the next sheet,
- the file number in large figures.

The straight skirt front (22.46 by 11.75 inches) took six Letter sheets on a LaserJet 3, two across
and three down. Sort the sheets by the numbers on them. Trim one edge of each sheet at its join line, match the
circles and tape.

**Check the scale before you cut.** A box printed on the first piece says "This box should be 5.000
in. by 11.000 in." Measure it. If it is off, correct "Printer 1 Scale" in System Setup and print
again.

A plotter gets the whole piece at true size, with a label box and the file number.

The **EPS** and **PCX** drivers write `10000_01.EPS` or `.PCX` into `C:\DRESS2`, but these are small
pictures of the piece on one page, **not** full size. Printing to PCX again asks before overwriting.

### Text (character) mode

For any printer that can only print characters. Answer `N` to "graphic printing mode" on the pieces
screen. The pieces are built out of `*` and `.` in numbered strips to tape side by side. No `.PLT`
file is written.

System Setup's "Char. output" decides where it goes: With `P` each piece asks "Do you want to Print?" and goes to the
printer at once. With `F` it asks "Do you want to Save?" and writes `10000_01.PRN` and so on in
`C:\DRESS2`. Print those later with **Print**, **Text mode**: Space on the garment, then Esc.
"No files found" means there are none.

## The saved pattern files

Each saved piece is `NNNNN_PP.PLT` in `C:\DRESS2`: `NNNNN` is the garment number, from 10000 up, and
`PP` the piece. It is plain **HPGL**, one long line of text.

- **1016 units to the inch** (40 to the millimetre, the usual HPGL unit). At that figure it is true
  size.
- The piece's length runs along X.
- Solid lines are the cutting line; seam lines and dart folds use HPGL line types (`LT`).
- The labels are HPGL text (`LB`): program version, person, garment and choices, length and width in
  inches, seam allowance, wear ease, and any warning.

To use one today:

- Send it unchanged to an HPGL plotter or plotter-cutter.
- Open it in any program that imports HPGL (many CAD, sign-cutting and garment programs do) and set
  1016 plotter units to the inch. Check with the "PIECE LENGTH" written on the piece.
- A wide-format print shop can usually take it, or a PDF made from it. Or use a free converter such
  as `hp2xx`, keeping true size.

Printing from Dress Shop rewrites the `.PLT`, adding join lines that suit the printer chosen, so copy
the files first.

## Where things are kept

All in `C:\DRESS2`.

| File | Holds |
|---|---|
| `USER.DBF`, `USER.NTX` | every person and their measurements (dBASE III, one record each) |
| `LSSYSTEM.DBF` | System Setup and the two printers |
| `10000_01.PLT` ... | saved pieces, graphics mode |
| `10000_01.PRN` ... | saved pieces, text mode to file |
| `10000_01.EPS`, `.PCX` | output of the file drivers |
| `PRTLIST.DBF` | the printer list |
| `PATTERNS`, `STATREAD`, `PATTERNA.DBF` to `E` | the drafting rules and screens; leave alone |
| `LSHELP.DBF` | the help texts |

**Back up** `USER.DBF` and the `.PLT` files. After putting an older `USER.DBF` back, run Reindex; the people in it are then listed again. The
program comes with three people, SAMPLE A, B and C.

Measurements are kept; the choices for a garment are not kept as something you can open again. What
remains of a garment is its piece files and their labels. The program can print them but has no viewer
for them: to redraft, choose the options again.

## System Setup, Reindex, Delete

**System Setup** (PgDn saves):

| Field | Meaning |
|---|---|
| Print side (R/L), Seam allowance | defaults given to each new person |
| Monitor Type (C/M) | choose Mono if you cannot see the cursor on a laptop |
| Graphic Print (Y/N) | your usual mode; you can still change it for each garment |
| Char. output (F/P) | text mode to file or printer |
| Active Printer (1/2) | which of the two set-ups is used |
| Printer 1 Scale, Printer 2 Scale | 1.000; corrects the printed size |
| Pattern printed by | a line, such as a business name, printed on every piece |

**Reindex** rebuilds the indexes: use it after a crash, or if names and measurements do not match.

**Delete**: give the name (Enter for a list), then answer `Y` to "ARE YOU SURE YOU WANT TO DELETE".
The record is gone for good.

**Trap: do not delete the three SAMPLE people until your own measurements are finished.** With them
deleted and only one or two other people on the list, the measurement screens still asked "Do you
want to save?", took `Y`, and the change was gone; a new name could still be added. With the SAMPLE
people there, changes were saved. If changes do not stick, put back a `USER.DBF` that still has them
and press Reindex.

## Messages

| Message | What to do |
|---|---|
| Must Enter | the box the cursor is on needs a value of 1 or more: space bar, then type it (after PgDn, the save question follows) |
| Entry not found in the file | no person of that name: space bar, then Enter for the list |
| Sum of halves = ..., Total = ... | front plus back differs from the total: correct one, space bar |
| .Meas. 31 is missing. (or 25, 28, 29, 29A) | fill that line in; 31 is on the Pants screen |
| Must have floor-to-hem distance | fill in 41 on the Skirts screen |
| Missing measurements, details in "HELP" | press F1; fill in the Bodice screen for both body sides in SuperFit |
| We cannot create darts which are less than 3/8" | no dart is drawn: the waist and hip differ too little |
| REQUIRE DART TO BE AT LEAST 1" TO MAKE THIS SKIRT | use another style or check waist and hip |
| We shortened your side seams / shifted the sleeve's top notch | space bar; check bicep, cap height and front and back bust |
| Requested ease invades side dart | use less ease |
| *Warning* No files found | no text-mode files to print |
| This Program Must Be Run From DS2 | start with `DS2` |

## Traps

- Esc once too often at the top menu quits to DOS without asking.
- A skirt needs the inseam from the Pants screen.
- A new person's seam allowance may be 0.000.
- As installed, the printer shown is not the one printed for: choose it once in Configure.
- Printing changes the `.PLT` files.
- The EPS and PCX files are not full size.
- A Basic Sheath drafted with a kick pleat was labelled "Shrttail" in the print list and on the
  piece.

## Who made it

LivingSoft, Inc. (also written "Living Soft"), © 1993. The program names no people. The plot driver it
uses, PPD, is by Ravitz Software, and a system check it runs at start-up (SNOOP) is by Training Table
Systems.
