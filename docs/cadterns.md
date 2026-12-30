# Using CADTERNS 5.0 (Windows, 2006)

[![The pattern of a recital skirt](pictures/cadterns.png)](https://youtu.be/xSk4BXISQjk)

CADTERNS is a patternmaking program from CADTERNS Custom Clothing Inc. of White Rock, British
Columbia. You type in a person's body measurements and it draws **slopers** made to them: the
fitted basic pattern pieces (skirt, pant, bodice, blouse, sheath dress, trousers, shirts,
jacket, vest) from which you then design your own garments. It doesn't draft garments by hand
on screen. Styling is done on paper, or in a separate drawing program. A demo of Autodesk's
AutoSketch 2 comes with it for that.

This page covers **version 5.0.34** (April 14, 2006) and the older **version 4.0G** (January
14, 2001), both as the **Limited Version**, which anyone can install, and says what the help
says about the paid editions.

There's a [film of drawing a recital skirt for an organist](https://youtu.be/xSk4BXISQjk) in it.

## Read this first

- **The Limited Version won't keep your work.** It draws a preview for any measurements, but
  it prints only its own sample "demo" sheath, and it writes no sloper file at all. See
  [What the Limited Version refuses](#what-the-limited-version-refuses).
- **Pressing Print on your own sloper loses it.** After the warning message, the sloper window
  closes and what you typed is gone.
- **Nothing asks you to save.** Close, Exit and opening another file can throw away an unsaved
  sloper without a word.
- **Never tick "Group sloper pieces".** Every preview then crashes the program, also after a
  restart. See [the cure](#group-sloper-pieces).
- **In inches, type fractions with a space:** `28 1/2`. With a hyphen, `28-1/2` is read as 14.
- **Version 5 needs a Windows printer to be installed**, any printer, or it won't start.
- **Version 4.0G: don't choose Save As.** It can hang Windows.
- **Version 5: a misspelt name in Open** creates an empty file of that name.

## Editions

| Edition | What it does |
|---|---|
| Limited Version (LV) | womenswear and menswear; preview anything; print the demo sheath only |
| Lite | womenswear ("Starter Set"); saves and prints. **No export to CAD programs** |
| Pro | womenswear, menswear ("City Set") or both; also writes a `.dxf` drawing with every save, for a CAD program |

Version 5 has 10 slopers made up of 35 pattern blocks. A "Grade" menu for grading
was an optional add-on to version 4.

## Getting it

The maker's downloads are kept by the Internet Archive:

- [`5_0_34.exe`](https://web.archive.org/web/20060529002737id_/http://www.cadterns.com/_Version_5/5_0_34.exe),
  version 5.0.34 (5.1 MB). One installer for LV, Lite and Pro.
- [`lv4_0g.exe`](https://web.archive.org/web/20010729112940id_/http://www.cadterns.com:80/download/lv4_0g.exe),
  version 4.0G Limited Version (2.9 MB).
- [`ver4_0g.exe`](https://web.archive.org/web/20010728035331id_/http://www.cadterns.com:80/download/ver4_0g.exe),
  version 4.0G full (0.9 MB). Its setup asks for the serial number "shown on the end of the
  software box".

The help and Read Me mention a printed *CADTERNS User Guide and Reference Manual* and a
*Cadterns Measurement Sheet*. Neither is in these downloads.

## What it needs

| | Version 5 | Version 4.0G |
|---|---|---|
| Windows | Windows 95 or later | runs on Windows 3.1 |
| Computer | 386 or better, 4 MB memory, about 7 MB disk, VGA, mouse | takes about 5.6 MB of disk |
| Printer | **must have one installed** | |

To run it on a current computer:

- **Version 5** runs in Wine 9 and 11. Set up at least one printer first (on
  Linux, any CUPS printer). The **1 Demo** button and the printing step of the **2 Tutorial**
  end the program there. See [Error messages](#error-messages).
- **Version 4.0G** is a 16-bit program. It runs in Windows 3.1, for example in DOSBox-X, and in
  a 32-bit Wine when started from its own folder.
- **The AutoSketch 2 demo** is a 16-bit program too. It runs in Windows 3.1. It crashes in Wine.

## Installing

### Version 5

Unpack `5_0_34.exe` (it is a self-extracting archive) and run `Setup.exe`. **Run it from a
throwaway copy:** the first start of the program can delete the folder that Setup was run from.

1. Welcome, then the licence: choose "I agree".
2. **Registered User and Serial Number.** The screen says: "Please enter the Serial No. shown
   on the software package or LV for the CADTERNS Limited Version." `LV` is already filled
   in. The user name needs 5 or more letters, and it can't be changed later.
3. Program folder, `C:\Program Files\Cadterns`.
4. Default Sloper Folder, `Documents\Cadterns\Slopers`.
5. AutoSketch Demo folder, then the program group (CADTERNS).
6. Confirm Configuration Settings, then Installation Complete, with boxes for a desktop icon,
   showing the Read Me and starting the program.

Install version 5 in a different folder from version 4.

### Version 4.0G

Unpack `lv4_0g.exe` and run `setup.exe`. Accept the licence and the drive and directory
(`\cad4lv`). You get a Program Manager group **CADTERNS** with **Cadterns LV 4.0**,
**Cadterns Readme** and **Cadterns Hello**.

Start it from its own folder (the icon does). Started from elsewhere it says "CADTERNS cannot
find file cadterns.cfg".

The Read Me and Hello files advise: run your virus checker after installing; in AutoSketch 5,
6 or 7 turn off Help > Tip of the Day, or loading slopers into it fails; and at any Print
Setup box, click OK.

## Starting: the tutorial box

Every start shows **CADTERNS Custom Patternmaking Tutorial**:

| Button | What it does |
|---|---|
| **1 Demo** - an overview of CADTERNS features | a slide show in the AutoSketch demo |
| **2 Tutorial** - a step by step look at CADTERNS | builds the sample sheath with you |
| **3 Program** - trial use of the CADTERNS program | closes the box. **This is how you get to work** |
| **4 Exit** - end CADTERNS | |

Help > CADTERNS Sheath Tutorial (version 5) or CADTERNS Tutorial (version 4) brings the box
back.

### The Demo (slide show)

Version 4.0G starts AutoSketch and shows 37 slides. Click in the drawing for the next one. At
the end it says to choose File > Exit and answer **No** to "save the changes?". The slides
explain what slopers are, list the ten types, and give a styling lesson, "Styling an A-Line
Skirt" (see [Styling](#styling-moving-a-dart)).

### The Tutorial

It walks through the sample sheath, either doing each step itself (the **Demo** button on the
tutorial panel) or waiting for you to do it (the arrow button). The help suggests going
through it once each way. In version 4.0G it runs to "Tutorial Complete", asking on the way
for a printer and, at "Load AutoSketch", opening the demo with the sheath. After coming back
from AutoSketch the program may stop responding. The Hello file says to stick to one of the two
ways throughout.

The tutorial's **demo measurements** are:

| Setting | Value |
|---|---|
| Apparel Type, Sloper Type | Womenswear, Sheath |
| Ease, Units | Close, in |
| User's Name | MiniMum |
| Height, Bust, Waist, Hip | 49, 27, 20 1/2, 28 1/2 |
| Waist to Hip (on Measurements) | 7 1/2 |
| Hip ease (on Measurements) | 3 1/4 |

Anything else it calculates is left as offered.

## The screen (version 5)

- **Title bar:** "CADTERNS Limited Version®" and the file name, for example `[Untitled.ctn]`.
- **Menus:** File, CAD Program, Tools, Window, Help.
- **Toolbar:** New, Open, Save, Print, Delete, and **What's This?** (press it, then click a
  field to get its help). On the Sloper Preview folder a zoom list appears too.
- **Sloper windows.** Each sloper is in its own window with three folder tabs: **Sloper
  Definition**, **Measurements** and **Sloper Preview**.
- **Status bar:** the keys that work, and the date and time.

**Keys:** Tab and Shift+Tab move between fields. Up and Down move between lines on
Measurements. Arrow keys choose in a list. F1 opens help for the current field. Ctrl+N New,
Ctrl+O Open, Ctrl+S Save, Ctrl+P Print. The help says Alt + the underlined letter on a tab
(S, M, P) changes folder. That works in version 4.0G; in version 5 under Wine it doesn't, so
click the tab.

In version 4.0G the screen is red and green on black by default, there is no toolbar, and the
menus are File, CAD Program, **Configure**, Window, Help.

## Making a sloper

1. **File > New** (Ctrl+N). A window called `Untitled.ctn` opens on **Sloper Definition**.
2. Click an **Apparel Type**, then a **Sloper Type**, an **Ease Description** and the
   **Units**. The labels of the number boxes appear once you've picked a sloper type.
3. Type the **User's Name** (optional), **Height**, **Bust** (women) or **Chest** (men),
   **Waist**, **Hip** (women only), and **Weight** (optional). Press Tab after each.
4. Click the **Measurements** tab. The program estimates all the other measurements and eases
   from what you gave it. Replace them with real ones where you have them.
5. Click the **Sloper Preview** tab to see the pieces.
6. In a paid edition: **File > Save As**, then print, or open the `.dxf` in a CAD program.

The four lists must be set before numbers can be typed. Trying earlier gives "Apparel Type,
Sloper Type, Ease Description and Units must be set before measurements can be entered".
Leaving the folder with gaps gives "Cannot proceed until screen is complete."

### Sloper Definition fields

| Field | Notes |
|---|---|
| Apparel Type | Womenswear or Menswear. **Changing it on a filled-in form clears the sloper type and all the numbers** |
| Sloper Type | women: Skirt, Pant, Bodice, Blouse, Sheath. Men: Trouser, Casual Shirt, Classic Shirt, Jacket, Vest |
| Ease Description | Precise, **Close** (the default), Gentle |
| Units | in (weight in lb) or cm (weight in kg) |
| User's Name | printed on the sloper; up to 25 characters. The box lets you type more |
| Height, Bust/Chest, Waist, Hip | checked against [limits](#limits) |
| Weight (Opt.) | for your records: printed on the sloper, not used in drafting. It isn't checked |
| Date Created | filled in by the program |

The help's creating-a-menswear-sloper steps say to enter Seat here. The program asks only for
Height, Chest and Waist; Seat is on the Measurements folder.

### Entering numbers

| You type | Inches | Centimetres |
|---|---|---|
| a decimal | rounded to the nearest 1/8 (65.3 becomes 65 1/4) | one decimal place (72.55 becomes 72.6) |
| a fraction with a space, `28 1/2` | 28 1/2 | accepted (`92 1/2` is 92.5) |
| a fraction with a hyphen, `36-1/2` | **wrong: read as 18** (36 halved) | |
| a decimal comma, `38,5` | **becomes 38** | |
| letters | become 0 | become 0 |

Negative numbers are accepted.

**Switching Units** converts every number on a filled-in form, eases included, and keeps the
values you edited. There is no question asked. Each conversion rounds, so switching back and
forth drifts a little.

## The slopers

| Type | What it is | Pieces in the preview | Measurements it uses |
|---|---|---|---|
| Skirt | close fitting, about 7.5 cm (3") hip ease, mid-knee, straight waistband | back (2 darts), front (1 dart), waistband | 4: waist, hip, waist to hip, waist to knee |
| Pant | close fitting, about 7.5 cm (3") hip ease, ends 5 cm (2") above the floor | back, front, waistband | 6: the skirt's four, waist to floor, crotch depth |
| Bodice | about 7.5 cm (3") bust ease, jewel neckline, fitted full sleeve with one dart | back, front, sleeve | 7: bust, waist, shoulder, shoulder to bustpoint, back waist length, shoulder to elbow, shoulder to wrist |
| Blouse | gentle fit, about 15 cm (6") bust ease, straight sleeve, straight collar, barrel cuff | back, front, front facing, sleeve, collar, two strips | the same 7 |
| Sheath | gentle fit, about 15 cm (6") ease at bust and hip, flat collar, short sleeve, mid-knee | back, front, collar, sleeve | 8: bust, waist, hip, shoulder, shoulder to bustpoint, back waist length, waist to hip, waist to knee |
| Trouser | waist to ankles | back, front (with pocket and fly marks), waistband, fly and pocket pieces | |
| Casual Shirt | one-piece collar, cuffs, front closure | back, front, facing, collar, sleeve, pocket | |
| Classic Shirt | two-piece collar, cuffs, separate button and buttonhole placket | back, front, placket strips, collar, sleeve with pleats, cuff, pocket | |
| Jacket | short coat worn over shirt and trousers | back, side panel, front, facing, two-part sleeve, collar and pocket pieces | |
| Vest | sleeveless, buttons in front | back, front, facing | |

The Measurements folder shows the same lines for every sloper of one apparel type, whether or
not that sloper uses them. The help's ease figures describe the garment's character; the
numbers the program actually fills in are in [Ease](#ease).

On the pieces the program prints names such as CENTRE BACK, SIDE BACK, SLEEVE FRONT, FRONT
FACING, FRONT PLACKET, FLY PIECE, POCKET FACING, BREAST POCKET and POCKET FLAP, and line
labels such as BUST LINE, WAIST LINE, HIP LINE, PLACE ON FOLD and ADD SEAM ALLOWANCE.

## Taking the measurements

These are the help's definitions. Measure without shoes, in a relaxed posture.

### Both

| Measurement | How to take it |
|---|---|
| Height | floor to top of head |
| Waist | the smallest circumference of the torso, at mid-height |
| Shoulder | from the neck to the arm joint |
| Back Waist Length | from the prominent bone at the base of the neck (second vertebra) to the natural waistline, head bent |

### Womenswear

The Measurements folder has these 14 lines, in this order.

| Measurement | How to take it |
|---|---|
| Bust | the largest circumference of the upper body between waist and shoulders |
| Waist | as above |
| Hip | the largest circumference below the waist |
| Front Upper Bodice Width | armscye (armhole) to armscye across the front, midway between throat and bust |
| Back Upper Bodice Width | armscye to armscye across the back, at the same height |
| Shoulder | as above |
| Shoulder to Elbow | from the shoulder at the arm joint to the top of the elbow, hand held on hip |
| Shoulder to Wrist | from the shoulder at the arm joint to the hollow below the wrist bone |
| Midshoulder to Bustpoint | from the middle of the shoulder to the bust point |
| Back Waist Length | as above |
| Waist to Hip | waistline down to the hip line. You may put the hip line where it suits the style |
| Waist to Knee | waistline to mid-knee |
| Waist to Floor | from the waist, at the side, to the floor |
| Crotch Depth | sitting on a hard flat seat, from the waist to the seat. It places the crotch curve |

### Menswear

17 lines, in this order.

| Measurement | How to take it |
|---|---|
| Chest | around the largest part, just below the armpits |
| Waist | as above |
| Seat | the largest circumference below the waist |
| Across Front | armscye to armscye across the front, midway between throat and chest line |
| Across Back | armscye to armscye across the back, midway between the neck at the shoulder and the chest line |
| Shoulder | as above |
| Neck | around the neck at the shoulder line |
| Shirt Sleeve Length | top of the sleeve cap to the hem of the sleeve |
| Scye Depth | the vertical height of the armhole, before ease |
| Back Waist Length | as above |
| Waist to Seat | waistline to seat line |
| Outseam | outside of the trouser, waistline or belt line to hem |
| Inseam | inside of the trouser, crotch point to hem |
| Rise | sitting on a hard flat surface, vertically from the waist to the surface |
| Jacket Cuff | around the sleeve at the wrist |
| Jacket Length | neckline to hem of the finished jacket |
| Jacket Sleeve Length | top of the jacket sleeve to its hem |

## The Measurements folder

Two columns: **Personal Measurements** and **Ease Allotments**. Calculated values are shown in
green and values you typed in black. To change one, select it, type, press Tab.

For a womenswear sloper with height 165 cm, bust 90, waist 70 and hip 96, the estimates are:
front upper bodice width 35.6, back 33.1, shoulder 12.3, shoulder to elbow 36.7, shoulder to
wrist 57.9, midshoulder to bustpoint 25.8, back waist length 40.2, waist to hip 19.7, waist to
knee 58.9, waist to floor 101.9, crotch depth 27.4.

**When you go back and change things:**

- After changing Height, Bust/Chest, Waist or Hip, opening Measurements asks "Reset CADTERNS
  default measurements and ease?" **Yes** recalculates everything and **throws away your
  edits**. **No** keeps the other values as they were.
- After changing Ease Description or Sloper Type it asks "Reset CADTERNS default ease?"
  **Yes** resets the ease column. Your measurements stay.

## Ease

Ease is the extra room added to the body measurements so the garment isn't skin tight.
**Precise** means none, **Close** the least that allows free movement, and **Gentle** double
that. The help also lists a **Custom** ease, but it isn't in the list. To make your
own, pick the nearest description and edit the ease column; the description keeps its name.

**Womenswear** (height 165, bust 92, waist 72, hip 98 cm). The same for all five slopers:

| | Bust | Waist | Hip | Front UBW | Back UBW | Crotch |
|---|---|---|---|---|---|---|
| Precise | 0 | 0 | 0 | 0 | 0 | 0 |
| Close | 7.7 | 2.0 | 8.2 | 3.0 | 2.8 | 2.6 |
| Gentle | 15.3 | 4.0 | 16.3 | 6.1 | 5.6 | 5.2 |

The ease grows or shrinks with body size.

**Menswear** (height 70, chest 40, waist 33 in). Each cell is chest, waist, seat. Here **the
ease depends on the sloper type**:

| Sloper | Precise | Close | Gentle |
|---|---|---|---|
| Trouser | 0, 0, 0 | 4 3/8, 6 7/8, 6 5/8 | 8 3/4, 13 7/8, 13 3/8 |
| Jacket | 8, 9 5/8, 7 1/4 | the same | the same |
| Vest | 5 5/8, 6 7/8, 0 | the same | the same |

Casual and Classic Shirt use the Trouser's Close figures. For Jacket and Vest the description
doesn't change the body ease, only the other lines, so **Precise is not zero ease** for them.

**Ease values are not checked at all.** A value such as -500 or 500 is accepted and the
preview draws nonsense with no message.

## Limits

Measurements are checked when you **leave the folder**, not when you press Tab.

| | Women | Men |
|---|---|---|
| Height | 121.9 to 203.2 cm (48 to 80 in) | 130.0 to 210.0 cm (51 1/8 to 82 5/8 in) |
| Bust / Chest | 68.6 to 160.0 cm (27 to 63 in) | 76.0 to 140.0 cm (29 7/8 to 55 1/8 in) |
| Waist | 50.8 to 139.7 cm (20 to 55 in) | 57.5 to 137.5 cm (22 5/8 to 54 1/8 in) |
| Hip | 71.1 to 167.6 cm (28 to 66 in) | not asked |

A value outside opens a **Warning**: "*Name* less than recommended minimum value of *n*
*unit*. Choose Yes to re-enter value or No to accept the value entered." (or "more than
recommended maximum value of"). **Yes** takes you back to fix it. **No** accepts it and goes
on. So the limits are advice.

The calculated measurements have limits too, which follow the body size. At height 165 cm,
for example: shoulder to elbow at least 27.2, shoulder to wrist at least 43.8, back waist
length at least 30.5, waist to knee at least 43.4, waist to floor at least 75.2, waist to hip
at most 38.1 cm. You are warned about them one after another.

The help says an out-of-range value "must be re-entered". In fact **No** keeps it.

## Sloper Preview

The pieces are drawn again from the current values every time you open the tab.

| Line | Meaning |
|---|---|
| solid, black | cutting line (seam and hem allowance) |
| dashed, green | stitching line |
| dash-dot, blue | bust, waist, hip and grain lines |
| dashed circles, yellow | dart points |
| red | fold and opening marks, and the crescent "C" logo on each piece |

The colours are for version 5's default screen. There are no labels, sizes or names on screen.

**Zoom** (version 5): the list on the toolbar goes from 60% to 200% in steps of 10. You can't
type another value, scroll or pan. The drawing is fixed at the bottom left, so large zooms
push pieces off the window. Version 4.0G has no zoom.

The preview is a draft. The full drawing, with labels and measurements, is the `.dxf` file.

## What the Limited Version refuses

- **Print** of any sloper except the demo sheath shows **LV Limitation**: "Only slopers with
  the demo measurements can be saved or printed from this CADTERNS Limited Version program.
  Please run demo again." On OK the sloper is closed and discarded and the tutorial box comes
  back.
- **The demo sheath** ([measurements](#the-tutorial)) prints.
- **Save and Save As** are normally greyed for your own measurements. For the demo sheath,
  Save As opens its box and puts the new file name in the title bar, but **no file is written**. Check
  the folder before you believe it.
- **No `.dxf`** is made. Only Pro makes them.
- The AutoSketch demo has [its own limits](#what-the-demo-refuses).

Upgrading was done through Tools > Upgrade to CADTERNS Lite or Pro, a box for a new serial
number bought from the maker (see [The maker](#the-maker)).

## Menus (version 5)

### File

| Command | What it does |
|---|---|
| **New** (Ctrl+N) | a new sloper window. Only one unsaved one is allowed: a second gives "...\Untitled.ctn already exists in memory" |
| **Open...** (Ctrl+O) | file type "Version 5 Sloper Files (\*.ctn)" or "Version 4 Sloper Files (\*.pat)". See the traps below |
| **Close** | closes the sloper. The help says it asks to save; the Limited Version doesn't ask, and changes are lost |
| **Save** (Ctrl+S) | saves under the current name. Greyed until the preview has been drawn and the file has a name |
| **Save As...** | saves under a new name, in a standard Windows box. Greyed until the preview has been drawn |
| **Delete** | asks "File Delete: Are you sure you want to delete *path*", then deletes the file and closes the window |
| **Print Setup...** | the Windows box: printer, paper size and source, Portrait or Landscape |
| **Print...** (Ctrl+P) | see [Printing](#printing) |
| **Exit** | ends the program |
| 1, 2, ... | recently used files. One that no longer exists is greyed |

**Open traps:**

- A name that doesn't exist gives **no error**. An empty window with that name opens and a
  0-byte file is created on disk. (Version 4.0G says "File not found".)
- Opening a file while your only window is an unsaved `Untitled.ctn` **replaces it** without
  asking.

A version 4 `.pat` file is converted to `.ctn` on opening, after the question "Do you
wish to convert Version 4 file ... to Version 5?". Files from CADTERNS 2 for
DOS can't be read; type the measurements in again.

Other messages here: "File already exists. OK to overwrite?", "Cannot save as 'Untitled.ctn'.
Enter another name or press Cancel", and "Out of memory. Close one of the sloper files before
opening another one."

### CAD Program

Version 5 doesn't start a CAD program. It shows a note: "To load a CADTERNS sloper into a CAD
program such as AutoCAD, QuickCAD or AutoSketch: Start the CAD program; Open or import the
appropriate CADTERNS .dxf file", with the name of the last `.dxf` made.

### Tools > Options

**View** tab:

| Setting | Notes |
|---|---|
| Screen Colors | CADTERNS Default (black on pink), Windows Default, or Custom with a **Change** button |
| Seam allowance | default 1.0 cm |
| Hem allowance | default 1.0 cm |
| Space between pieces | default 2.0 cm |
| cm / in | units for those three. Switching there and back can drift (2.0 became 1.9) |
| Overlay slopers | draws each new preview over the earlier ones, to compare, for example Close with Gentle |
| Group sloper pieces | meant to make each piece one object in a CAD program. **Leave it off** |

The two Display boxes are greyed until a sloper window is open with a sloper type chosen.

The three widths take effect on the open preview when you press OK. **They are not checked:**
a seam of 100 or a space of -3 is accepted and the preview comes out blank.

**Custom Screen Colors** has four features (Screen Background, Screen Foreground, Boxes
Background, Boxes Foreground), Red, Green and Blue sliders and an example. Custom colours show
only in sloper windows opened afterwards. The two Default choices change open windows at once.

**File Locations** tab: **Default Sloper Folder** (the folder button opens Change Folder, with
folders, drives and **New Folder**; a name already in use gives "Folder already exists"). Also
shown, but fixed at installation: the program's path, the User Settings folder and the
AutoSketch demo's release and path.

#### Group sloper pieces

With this ticked, the next preview ends the program with "Error 13: Type mismatch in
subroutine DrawMain". This happens in 4.0G too. The setting is saved, so it goes on happening.
Two cures:

- In the program: File > New, choose an Apparel Type and Sloper Type (so that the box is
  active), Tools > Options, untick it, OK. Don't open Sloper Preview first.
- Or, with the program closed, edit `Cadterns.ini` and set `GroupMode=False`. See
  [Files](#files). For version 4.0G it is `CAD4LV.INI` in the Windows folder.

### Window

**Cascade** overlaps the sloper windows, **Tile** puts them side by side, **Arrange** lines up
minimised ones along the bottom. Below is a numbered list of open slopers. Each window can be
maximised, moved, sized and minimised.

### Help

| Command | What it does |
|---|---|
| Contents, Search for Help on..., How to Use Help | the Windows help file, `CADHELP.HLP`, which holds the manual |
| CADTERNS Sheath Tutorial... | the tutorial box again |
| CADTERNS Skirt Tutorial... | written steps for a first skirt |
| Contacting CADTERNS... | phone, fax, e-mail, web and postal address |
| About CADTERNS... | version, release date, serial number, registered user, apparel types, number of computers |

The written skirt tutorial uses: Womenswear, Skirt, Close, cm, name SuzyQ, height 125, bust
69, waist 52, hip 72, all defaults on Measurements, preview at 180%, then half-scale printing
in landscape.

Under Wine, Help uses Wine's own help viewer, whose Search doesn't work.

## Printing

Set up the printer first with **Setup...** if needed, then press Ctrl+P. A preview must have
been drawn.

The **Print** box has:

- **Printer:** name, port and orientation, with **Setup...**
- **Print What?** Sloper Definition, Measurements, Sloper Preview. OK stays greyed until you
  tick one.
- **Sloper Preview Print Scale?** Full, Half, Quarter, Eighth, or **Fit to single sheet** (the
  default).
- **Sheet Range:** All, or Sheets from column-row to column-row. Not for Fit to single sheet.
- **Test...**, Help, Cancel, OK.

**Check your printer first.** **Test...** prints the "CADTERNS Printer Test" page with a 10 cm
square and a 4 inch square. Measure them.

**Tiled printing.** When you tick Sloper Preview, a blue grid over the preview shows the
sheets, numbered *column-row* (2-3 is the second column, third row from the top). The points of
the small arrows on each sheet mark its corners; trim or lap to them and tape the sheets
together. For the demo sheath on Letter paper:

| Scale | Sheets |
|---|---|
| Full | 5 across by 4 down in portrait, 4 by 5 in landscape |
| Half | 3 by 2 |
| Quarter | 2 across |
| Eighth | 1 |

"All" includes blank and nearly blank sheets, so use the range to save paper. A range from 1-1
to 2-2 prints 1-1, 1-2, 2-1, 2-2.

The preview prints as plain black lines, without the screen's colours or dash styles and
without labels. Definition and Measurements print as pictures of those folders, one page each.

The largest paper page height allowed is 560 mm (22 in): "Please select a printer page size
with a height not exceeding 560 mm (22 in)".

For a full-size pattern with labels, load the sloper into a CAD program and print from there.

## Files

### Slopers

| File | What it is |
|---|---|
| `name.ctn` | a version 5 sloper: a small (544-byte) binary record of apparel type, date, sloper type, ease, user's name, units, the measurements and the eases. It is not a drawing: CADTERNS draws the pieces from it |
| `name.pat` | a version 4 sloper |
| `name.dxf` | the drawing, written by Pro beside the `.ctn` at every save |

One `.dxf` exists per name, so save each sloper type for a person under its own name.
The help suggests two letters for the type (SK skirt, PN pant, BD bodice, BL blouse, SH sheath,
TR trouser, CL casual shirt, CC classic shirt, JT jacket, VT vest), four for the person, and
two for the ease (PE, CE, GE, or ME for your own): `SKSZYQCE` is SuzyQ's close-ease skirt. Use
a number for later fittings, such as `SK01`.

### The .dxf drawings

The program installs two sample drawings, `MiniMum.DXF` and `SUZYQ.DXF`, and two title
blocks, `CADDWGIN.DXF` (inch) and `CADDWGCM.DXF` (cm). The samples are:

- ASCII DXF of AutoCAD release 9 (`AC1004`), full size, in inches
- lines, arcs, circles, open polylines and text; no blocks or dimensions
- each piece labelled CADTERNS, the sloper name, "Custom Cut for", the name and date and a
  piece name; the front also lists each measurement and its ease
- **MiniMum** uses named layers: GrainLines (grain, bust, waist, hip), Marking (darts, marks),
  Stitching (outlines), Options, Changes, ArrowHeads, DartEnds, Facings, Logo, TEXT
- **SUZYQ** uses numbered layers: 1 grain, 2 marking, 3 stitching, 4 options, 5 text, 6 logo
- layer names differ in upper and lower case between the layer table and the objects

Any CAD program that reads DXF can open them. `CADLAYER.DAT` in the program folder
lists the layer names and colours, and `CADMEAS.DAT` which measurements each sloper records.

### Settings and logs

| Version | Where |
|---|---|
| 5 | `Cadterns.ini` in the user's `AppData\Roaming\Cadterns` (on Windows XP, the user's Application Data folder). Sections: Printers, Paths, AutoSketch, Display (`GapSetting`, `HemSetting`, `SeamSetting`, `GroupMode`, `Overlay`, `UnitsSetting`, `ScreenColors`), ScreenColors, LastOpened |
| 5 | `CADRunLg.txt`, `CADSetLg.txt`, `CADErrLg.txt` beside it: run, setup and error logs |
| 5 | `Cadterns.cfg` and `Licence.dat`: licence text and settings |
| 4.0G | `CAD4LV.INI` in the Windows folder (the same Display settings), `cadterns.cfg` in the program folder |

## Error messages

| Message | Meaning and what to do |
|---|---|
| "Cannot proceed until screen is complete." | fill in all the lists and numbers |
| "Apparel Type, Sloper Type, Ease Description and Units must be set before measurements can be entered" | click in all four lists first |
| "... less/more than recommended minimum/maximum value ..." | [Limits](#limits) |
| "LV Limitation ..." | [the Limited Version](#what-the-limited-version-refuses) |
| "... already exists in memory" | close or save the untitled sloper first |
| "The current sloper hasn't been generated yet." / "Cannot save file until Sloper has been generated" | open Sloper Preview once |
| "Error 13: Type mismatch in subroutine DrawMain" | [Group sloper pieces](#group-sloper-pieces) |
| "Error 91: ... in subroutine GetDefaultPrinterTrap" | Windows has no printer. Install one |
| "Error 53: Path or file not found in subroutine CADAutoSketch" | from **1 Demo** in version 5 under Wine |
| "Error 70: Permission denied - file already open in subroutine CommandDemo" | from the version 5 Tutorial's printing step under Wine |
| "AutoSketch already running. Exit AutoSketch and then select Demo again" | |
| "CADTERNS cannot find file cadterns.cfg" | start version 4 from its own folder |
| "This is a single User version of CADTERNS which can only be accessed by the original User." | log in to Windows as the person who installed it |

After an internal error, version 5 lists its log files and offers to e-mail them to the maker,
then ends.

## Version 4.0G: what differs

| | Version 4.0G |
|---|---|
| Sloper files | `.pat` |
| Settings | **Configure** menu, one box: Default Sloper Directory, AutoSketch and AutoCAD release and path, Screen Colours (CADTERNS Default, red on black, or Windows Default), Overlay, Group, seam, hem and space widths |
| Toolbar, zoom, custom colours, What's This | none |
| Display boxes | greyed the first time you open Configure; open it again |
| New seam and hem widths | show in sloper windows made afterwards, not in the one already open |
| File > Open | Windows 3.1 style box, `*.pat`. A missing name gives "File not found" |
| File > Save As | in the Limited Version it can show no box and hang Windows. Restart |
| Recent files | the last five |
| Print box | What, Scale ("Pattern Preview Print Scale?"), Setup, Test, Help. No sheet range |
| Alt+S, Alt+M, Alt+P | change folder |
| CAD Program menu | loads slopers into AutoSketch or AutoCAD, below |

**CAD Program** in 4.0G has two submenus, **AutoSketch...** and **AutoCAD...** (greyed until
AutoCAD is set in Configure):

- **Load Sloper...**: opens a `.dxf` in the CAD program. In the Limited Version a box says
  "This LV will only display the sheath sloper", then a notice that loading may take longer
  than usual, and AutoSketch opens with the **supplied sample sheath**, not the one on your
  screen. File > Exit in AutoSketch brings you back.
- **Load Template**: a blank drawing with CADTERNS' layers and settings, `caddwgin` (inch) or
  `caddwgcm` (cm). Greyed in the Limited Version.
- **Test Rectangle**: loads and prints a 4 x 30 inch rectangle, to check that full-size
  printing is right. Greyed in the Limited Version.

Version 4 can drive AutoSketch for Windows 2, 5.0, 5.03, 6 and 7, and AutoCAD for DOS, for
Windows, LT for Windows 3.1, LT for Windows 95 and LT 2000i. A `.dxf` can also be imported by
hand into the DOS editions of AutoSketch or AutoCAD.

## AutoSketch 2 demo, for CADTERNS users

AutoSketch is Autodesk's drawing program. CADTERNS ships the limited demo of **release 2 for
Windows** so that you can try styling a sloper.

**Starting it.** Version 4: run `sketch.exe` in `C:\CAD4LV`, or load a sloper from the CAD
Program menu. Version 5: run `Sketch.exe` in the AutoSketch 2 Demo folder (the path is on
Tools > Options > File Locations).

**New drawing:** File > New asks for a template. CADTERNS sets `Cdtrnsin` as the default:
"CADTERNS Computer Assisted Patternmaking Template, Without Titleblock, inch". `Caddwgin` and
`Caddwgcm` are also listed.

**Opening a sloper:** File > **Import**, pick the `.dxf`, OK at "Import DXF Control Settings"
(Explode Large Blocks, Import Visible Attributes). The imported file uses the drawing's current
units, so choose an inch template for an inch sloper. The supplied `minimum.dxf` and
`suzyq.dxf` import this way.

### What the demo refuses

**Save, Save As, Export and Part Clip** all answer "This feature is not available in the
AutoSketch Limited Demo version." Every printed page carries "Drawn with the limited demo
version of AutoSketch for Windows. Please contact Autodesk at 1-800-228-3601 to order."

So you can try the methods and print, but not keep a drawing. If asked to save on leaving,
answer No.

### The screen

- **Menus:** File, Edit, View, Draw, Modify, Assist, Measure, Custom, Window, Help. Only File,
  Custom, Window and Help drop down. The others change the row of tool icons under the menu.
  Rest the pointer on an icon to see its name in the title bar.
- A prompt line with **Esc** and **Shift** (selection lock) buttons, the pointer's position,
  and the **current layer** box at top right.
- **Colour swatches** down the right edge.

**File menu:** New, Open, Close, Save (F12), Save As, Delete, Print Preview, Print (F11),
Sheet Setup, Print Setup, Import, Export, Part Insert, Part Clip, View Slide, Exit.

**View Slide** shows the `.sld` pictures supplied with CADTERNS, such as `skirt.sld`, a labelled
view of the skirt sloper.

**Tool icons:**

| Menu | Tools |
|---|---|
| Draw | arc, curve, freehand, point, line, polyline, box, polygon, circle, ellipse, pattern fill, quick text, text editor |
| Modify | erase, trim, selection lock, break, explode, move, copy, multiple copy, mirror, rotate, scale, stretch, chamfer, fillet, box array, ring array, edit curve, edit text |
| Assist | grid, snap, ortho, attach and its kinds (endpoint, midpoint, centre, quadrant, intersection, nearest, perpendicular, tangent), isometric planes |

**Custom** has Drawing Settings (Arc, Attach, Box Array, Chamfer, Circle, Color, Curve,
Dimension, Ellipse, Fillet, Grid/Snap, Layer, Line Type, Part Base, Pattern, Polygon,
Property, Ring Array, Text, Units, Width), Preferences, toolbox and button editors, Record
Macro, Play Macro and User Input (Ctrl+F10).

### Working

**Exact points.** At any point prompt you can type coordinates, for example `2,2` and Enter.

**Layers.** A CADTERNS drawing has: 0, ArrowHeads, Changes, cutting, DartEnds, facings,
grainlines, HIDDEN, logo, marking, nodes, options, stitching, text, work. Custom > Drawing
Settings > Layer has a **Visible** tick per layer, and Add, Rename, Delete, Current, On, Off.
Unticking `logo` hides the crescent marks.

**Colour and line type belong to the object,** not to the layer you draw on. Pick them with
the swatches and Drawing Settings > Line Type (Solid, Dashed, Hidden, Center, Phantom, Dot,
Dashdot, Border, Divide, Dots, with a scale factor, 0.5 in the template).

**Editing keys**:

| Action | Key | How |
|---|---|---|
| Undo, Redo | F2, Alt+F2 | |
| Erase | F3 | pick or box the objects |
| Break | F4 | pick the object, then two break points |
| Move | F5 | object, reference point, new place |
| Stretch | F7 | box the end points to move, reference point, new place |
| Mirror | Ctrl+F3 | objects, then two points of the mirror line. It makes a copy |
| Rotate | Ctrl+F5 | objects, centre, then type the angle or drag |
| Group | Alt+F9 | select the objects |
| Ortho, Grid, Snap, Attach | Alt+F5, Alt+F6, Alt+F7, Alt+F8 | on and off, also in the middle of a command |

Hold Shift to pick several objects.

**Measuring.** Measure > Distance: pick two points. On the sample sheath, the back's hip line
reads 8 inches, about a quarter of hip plus ease, so the drawing is full size.

### Styling: moving a dart

The demo slides teach the method with an A-line skirt. Menu names there are those of an older
AutoSketch ("Change" is today's Modify).

1. Start with a skirt sloper.
2. Isolate the skirt front.
3. Draw > Line: a construction line from the dart point to the knee line.
4. Group the objects that are to turn with the dart.
5. Modify > Rotate: close the dart at the waist, which opens a new dart at the knee.
6. Modify > Erase: remove what isn't needed.
7. Modify > Stretch: stretch the skirt to the length you want.
8. Do the same for the back, then print.

You can also skip grouping: in Rotate, drag a selection box round everything that should turn,
pick the dart point as the centre, and type the dart's own angle. For a dart 1 inch wide and
3 inches long that is about 19 degrees.

### Printing full size

1. File > **Sheet Setup**, and OK the sheet offered (48 x 48 in, scale 1:1, "Enclose entire
   drawing").
2. File > **Print Preview**: choose **Current Sheet** and **Use Sheet Scale**. It shows the
   number of tiles.
3. **Print**.

Without step 1 the preview offers only Drawing Extents and Fit to Printer Page, which don't
give full size. The loaded sample sheath comes to 30 Letter pages, in rows of 6 from the bottom
row upwards, with small corner marks. Many are blank. Ctrl+C interrupts printing.

A plotter or printer can be set to print to a file (PostScript or HPGL). On A-size paper an
HP 7475A plotter clips at about 7.8 x 10.1 inches; choose B size for bigger drawings.

### Macros

**Custom > Record Macro** asks for a name, records your drawing commands and typed points, and
**End Macro** writes `name.MCR`, a plain text file. **Play Macro** runs it in another drawing.
This works in the demo. Colour, line type and Drawing Settings changes are recorded; picking a
layer in the box at the top right is not.

## The maker

CADTERNS Custom Clothing Inc., copyright 1986-2006. The 4.0G Read Me and the version 5 help
give 15540 Columbia Ave., White Rock, BC V4B 1K4, Canada, phone (604) 980-6249,
`www.cadterns.com`; an older slide gives 104 - 1500 Merklin Street, White Rock. The company
offered 90 days of support and training in White Rock. It is described here as it was:
these addresses are unlikely to reach anyone now.

AutoSketch is by Autodesk.
