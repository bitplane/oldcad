# Using Micro CADAM Cornerstone 1.3C (DOS, 1993)

[![A gingerbread man](pictures/micro-cadam.png)](https://youtu.be/IFcA35Kws2k)

Micro CADAM is a two-dimensional drafting program that began at Lockheed in the 1960s as CADAM. This PC
version, **Cornerstone 1.3C**, was published in 1993 by Altium (formerly CADAM Inc.), an IBM company.
The edition described here is the maker's **Free Demonstration** version. Its title screen reads
*Copyright 1993 Altium, an IBM company, Burbank, CA*, *There are no restrictions on use*, *Altium
retains ownership of this S/W, all rights reserved*, and *You are encouraged to copy and freely
distribute this software*. The documents with it call it a full working version of Cornerstone R1.3C,
not copy-protected, with the DXF translator and the other utilities included. It asks for no key or
serial number.

It was handed out with a book, *Using Micro CADAM*, and on bulletin boards.

There's a [film of drawing a gingerbread man](https://youtu.be/IFcA35Kws2k) in it.

## What it needs

An AT-class PC (80286 or later), a maths coprocessor, 640 KB of memory, EGA or VGA, a mouse or
digitizer, a hard disk with about 12 MB free, and DOS 3.3 or later. A coprocessor emulator for 386 and
486 machines without one comes with it.

## Installing it today

1. **Use real DOS.** MS-DOS 7.1 in an emulated PC (QEMU, standard VGA) works.
   The program talks to its screen, mouse and printer through CGI device drivers loaded in
   `CONFIG.SYS`, and these did not load under DOSBox-X's built-in DOS.
2. **Use a small FAT16 disk.** A 32 MB FAT16 drive works. On a large FAT32 disk the program answers
   `ERROR - DISK FULL` when you file a drawing, however much room there is.
3. **Unpack.** The demo came on four 1.44 MB diskettes; `INSTALL A: C:` from the first one puts it in
   `\MCADAM`. Do not install over another `\MCADAM` folder. Some copies hold the four
   disks as folders `DISK1` to `DISK4`, each with an `MCD.ZIP`. These are the pieces of one split ZIP:
   copy them, in order, to `mcd.z01`, `mcd.z02`, `mcd.z03` and `mcd.zip`, join them (`zip -s 0 mcd.zip
   --out full.zip`) and unzip the result. It gives the `MCADAM` folder ready to use.
4. **`CONFIG.SYS`** (change the drive letter to where `\MCADAM` is):

       FILES=40
       BUFFERS=20
       DEVICE=C:\MCADAM\DRIVERS\MSMOUSE.SYS /G:MOUSE
       DEVICE=C:\MCADAM\DRIVERS\IBMVGA12.SYS
       DEVICE=C:\MCADAM\DRIVERS\EPSON100.SYS
       DEVICE=C:\MCADAM\DRIVERS\GSSCGI.SYS

   `IBMEGA.SYS` is the EGA alternative. `EPSON100.SYS` is the printer; other printer and plotter
   drivers are in the same folder.
5. **`AUTOEXEC.BAT`:**

       SET MCADAM= /dMOUSE /c03F8 /s050
       SET JOURNAL=C:\MCADAM\
       SET EPSON100=LPT1
       PATH=C:\DOS;C:\MCADAM
       C:\MCADAM\MSMOUSE.COM
       CD \MCADAM

   Keep the `SET MCADAM=` line exactly as supplied. `/dMOUSE` is the pointing device (`/dTABLET` for a
   tablet). `/c03F8` is the serial port of the copy-protection device of the commercial version, which
   is switched off in this edition. `/s050` is the mouse sensitivity; 035 to 065 is sensible.
   `JOURNAL` is the folder for the crash journal; set it to the drive the program is on.
6. **The mouse.** The supplied `MSMOUSE.COM` is Mouse Systems' driver: it expects a serial mouse on
   COM1 that speaks the Mouse Systems protocol (5-byte packets), with three buttons. A Microsoft-protocol
   serial mouse (such as QEMU's `-serial msmouse`) does not move the cursor with it. Either give the
   machine a Mouse Systems mouse, or load another mouse driver that suits your mouse (the driver
   in `AUTOEXEC.BAT` is meant to be the one that came with your mouse, and `MOUSESYS.SYS` is the other
   input driver to try in `CONFIG.SYS`).

The folder `\MCADAM\BATCH` holds ready-made pairs of these two files for common machines (`CONFIG1.BAT`
to `CONFIG22.BAT`), and `MCINSTAL` writes them from a questionnaire.

## Starting and logging on

Type `MCADAM` in `\MCADAM` (or `MENU` and pick `MICRO CADAM CORNERSTONE`). After the title screen it
asks `Key group,user`. A *group* is a folder of drawings and a *user* is one person's list in it. Type,
for example, `CAD,DEMO` and press Enter. If the group or user is new, it offers `YN create group` and
`YN create user`. The FILES screen follows.

To leave: FL, `/LOGOFF/`, then YN at `YN logoff`.

## The idea of it

Micro CADAM does not work like most CAD programs. There is no command line and there are no pull-down
menus. Five things explain it.

**1. Pick a function.** A function is a kind of work: point, line, circle, dimension, files. Press F1
and a block of squares with two-letter names appears at the cursor; SELECT one. `Ctrl-F1` swaps this
pop-up for a sidebar column that stays on screen.

**2. The bottom line is that function's menu.** Its words are written like `/HORIZ/VERT/PT-PT/`. The
underlined word is active. SELECT another to change it. A function reopens with the words you used
last.

**3. The second line from the top is the prompt.** It says what the program will accept now, as
alternatives separated by `/`. `Sel point / Ind point / Key X,Y` means: do any one of those.

**4. You answer in one of four ways.**

| Word in the prompt | What you do |
|---|---|
| `Sel` — SELECT | left button on something that exists: an element or a menu word |
| `Ind` — INDICATE | middle button on an approximate place (on a two-button mouse, the right button) |
| `Key` | type it and press Enter |
| `YN` | right button, or F2: yes. It accepts, flips, restores, repeats or erases, as the prompt says |

SELECT when you want an existing point or line exactly. INDICATE gives only "about here". Points win
over lines and circles, so to pick a line, click it well away from its points and crossings.

**5. There is no drag and no OK button.** The last thing made stays active (green) while the prompt
offers to change or erase it. `/RETURN/`, `/RTN/` or `/EXIT/` on the bottom line leaves a submenu.

### The screen

| Line | Shows |
|---|---|
| 1 | function, current view (`View PV`), `Scale`, window size and angle (`Wdo 1.0000, 0.0`) |
| 2 | the prompt |
| 3 | values (`X = …  Y = …`, `Rad=`) and what you picked (`Det line`, `Det point`, `Det circle`) |
| then | drawing name, drive, group and user (`Id=name Drv:D Grp:CAD Usr:DEMO`) on FILES |
| bottom | the function's menu |

Coordinates are in the current unit from the origin, X to the right and Y up. A new drawing shows the
*axis block* (two arrows) at the origin. At window size 1 on VGA, about 8.5 × 4.9 inches are visible.

## A first drawing

A plate with a rounded corner, a hole, centre lines, two dimensions and a note, in inches. Words in
/slashes/ are on the bottom line. "F1, LN" means press F1 and SELECT the square LN. Wait for the prompt
to change before the next entry. Do not click on the top lines or the bottom line when a place is meant.

1. At `Key group,user` type `CAD,DEMO`, Enter.
2. SELECT /START/, type `PLATE,1`, Enter. At `YN remove axis block` press YN. The arrows go; a point
   stays at the origin.
3. F1, LN. SELECT /PT-PT/. Press YN once (`YN chain mode`: each next point continues the line).
4. Type each and press Enter: `-3,-1.5`, `2,-1.5`, `2,1.5`, `-3,1.5`, `-3,-1.5`. A rectangle.
5. F1, CN (/CORNER/ is active). SELECT the top line, then the right line. At `… Key rad = 0.00000`
   **type `0.75` and press Enter first**, then INDICATE inside the rectangle near that corner. The
   corner is rounded.
6. F1, CR (/CIRCLE/). Type `-1.5,0,0.5`, Enter: a hole (x, y, radius).
7. F1, LN (still PT-PT). Type `-2.25,0`, `-0.75,0`, then `-1.5,-0.75`, `-1.5,0.75`: two crossing lines.
8. F1, TY. SELECT /STYLE/, then /CL/. SELECT each of the two new lines, away from their ends and from
   where they cross: they become dash-dot centre lines. SELECT /EXIT/.
9. F1, DM (/HZ/ and /PRIM/ active). SELECT the left edge, then the right edge. INDICATE below the
   plate: `5.000` appears. SELECT /RETURN/.
10. SELECT /RD/, SELECT the rounded corner's arc, INDICATE above and right of it: `.750 R`.
    SELECT /RETURN/.
11. F1, NT. INDICATE above the plate, towards the left (a small circle marks the start). Type
    `PLATE, 0.125 THICK`, Enter.
12. F1, FL. SELECT /FILE/. At `Key filename / YN same name` press Enter: `Drawing filed`.

To get it back another day: log on, and at `Key filename / YN call` (the word /CALL/ is underlined)
type `PLATE,1`, Enter.

## Functions

The pop-up's rows are: `PT LN CR SP` / `TY EL RL CN OF` / `GP SY DT DM` / `AN NT` / `FL SH AV OR` /
`WN YN`. The sidebar calls the same things `PT LIN CIR SPL TYP ELC RLM CNR OFF GRP SYM DET DIM ANL NTE
FIL SHO AUX ORG WDO Y/N`.

### PT — point

`/POINTS/SPACE/DEF PTS/GRID/`

| Word | What it does |
|---|---|
| POINTS | INDICATE, or key `x,y`. A single number is taken as X and Y is asked for |
| POINTS, two points | SELECT two points to get the point half way |
| SPACE | points at intervals along or from an element; asks for a number, or a length |
| DEF PTS | SELECT elements to give them the points they lack, such as line ends |
| GRID | a grid of points: origin, X and Y spacing or steps, and the field to cover |

Every element hangs on points, so most picks of an end or centre are picks of a point.

### LN — line

`/HORIZ/VERT/PARAL/NORM/ANGLE/PT-PT/MLT/` and `/LENGTH/UNLIM/` with `CTR` or `EXT`

| Word | What it does |
|---|---|
| HORIZ | key a Y value (or INDICATE, or SELECT a point): a level line |
| VERT | key an X value: an upright line |
| PARAL | give a point, then SELECT a line: a parallel through the point |
| NORM | the same, at right angles |
| ANGLE | give a point, then key degrees,minutes,seconds (`30`) or SELECT a line |
| PT-PT | two points, selected, indicated or keyed. YN at the start: chain mode. SELECT a line, then YN, to use its middle |
| MLT | multilines, below |
| UNLIM | the line runs right across (the default for HORIZ and VERT) |
| LENGTH | the line has a length: after the point, key the length (or SELECT an element) and INDICATE the direction |
| CTR, EXT | shown beside LENGTH and UNLIM |

After a line, YN erases it and YN again restores it.

**Multilines** (`/CONSTR/MOD/PUSH/CNVT/JOIN/SHOW/EXIT/ /AUTO/NOAUTO/`): `Key grid X,Y / YN accept`
(0.25 × 0.25 to start with), then give the start and each next point. With AUTO the segments follow the
grid, level or upright. YN takes back the last one; /EXIT/ returns to LINE. MOD, PUSH, CNVT and JOIN
change multilines: extend or move segments, turn lines and chains into multilines, and link them.

### CR — circle, arc, ellipse

`/CIRCLE/ELLIPSE/`

| To make | Do this |
|---|---|
| circle | key `x,y,r`; or SELECT a centre point, then key the radius or INDICATE a point on the rim |
| the same radius again | SELECT another centre and press YN |
| circle touching lines or circles | SELECT them one by one, then INDICATE near the centre wanted |
| change a radius | SELECT the circle and key the new radius with a minus sign, `-0.5` |
| arc | press YN at the fresh prompt (`[ Arc mode ]`), then give three points on the arc. Indicating left, top and right gives a three-quarter circle |
| ellipse | /ELLIPSE/: a centre (`x,y`), major diameter, minor diameter, then the rotation angle |

Numbers may be expressions such as `.625/2`. A circle starts and ends at 3 o'clock.

### SP — spline

`/SPLINE/CONIC/LIN SPL/CONVERT/` and `/END/`. For a spline, give point after point (up to 200);
YN takes the last one back; SELECT /END/ to draw it. You may key a slope where it says
`Def slope`. The menu also shows CONIC (with a shoulder point or ratio), LIN SPL and
CONVERT.

### TY — line style and colour

`/STYLE/COLOR/`

| Word | What it does |
|---|---|
| STYLE | `/SOLID/DASH/CL/PHAN/NC/BRK/` and weight `/H/M/L/`. Pick one, then SELECT elements to change. YN restores. `/SHOW/RESET/`, `/EXIT/` |
| COLOR | `/ELEM/`, `/ADD/REMOV/GROUP/TABLE/MODE/`. SELECT elements to give them the current colour, or key a number first (1 green, 2 cyan, 3 red) |
| SIDE ON | a table of the colours on screen |
| MODE | colour newly drawn elements |

CL gives dash-dot and a light weight; DASH gives dashes. TY stays in COLOR or STYLE until /RETURN/ or
/EXIT/.

### CN — corner and chamfer

`/CORNER/CHAMFER/` with `/TRIM ALL/TRIM #1/TRIM #2/NO TRIM/` and `/CONVEX/CONCAVE/PIGTAIL/`

SELECT two elements. For a **corner**, key the radius and then INDICATE in the quarter to keep. Radius
0 is a sharp corner. Key the radius each time: the prompt shows one, but indicating without keying can leave the
corner sharp. `YN erase corner` takes the corner back. For a **chamfer**, give line 1, line 2, the length and the angle (45 is offered), then
INDICATE.

### RL — relimit (trim, extend, break)

`/ENDS/BREAK/CLOSE/`

| Word | What it does |
|---|---|
| ENDS | SELECT the element near the end to move, then SELECT what it should meet, or INDICATE where it should end. YN restores or flips |
| BREAK | SELECT an element, INDICATE where to cut: two pieces. `/NORMAL/BRK AROUND/BRK INSIDE/` |
| CLOSE | SELECT a trimmed line: it becomes unlimited again |

`/CHAIN MODE/` and `/GROUP MODE/` relimit several in a row or a group.

### OF — offset

`/OFFSET/`, `/NORMAL/CHAIN/`, `/ONE-DIR/BOTH-DIR/`, `/NO-REPEAT/REPEAT/`. SELECT an element (or a
point), INDICATE the side, key the distance, for example `0.4`. A second number is how many copies
(`0.4,3`), up to 99.

### SH — show, hide, erase

`/SHO/NO SHO/ERASE/PACK/ERS PTS/SHO DIM/NO SHO DIM/ERS DIM/`

| Word | What it does |
|---|---|
| ERASE | SELECT elements to delete them. `YN restore element` |
| NO SHO | hides what you SELECT. YN shows it again |
| SHO | shows only the hidden things: SELECT those to bring back, or YN for all; `YN end` |
| PACK | reclaims the space of erased elements |
| ERS PTS | erases points |
| SHO DIM, NO SHO DIM, ERS DIM | the same three for dimensions |

### GP — groups: move, copy, turn, scale, mirror

`/MIRROR/TRANSL/TRAP/ABORT/SETS/ATTRIBUTE/`

A group is a temporary selection. While one exists **only the group is on screen**. To drop it, open GP
and press YN at `YN abort`: the elements stay and the whole drawing returns.

**Make a group with a box.** F1, GP, SELECT /TRAP/. At `Sel point / Ind point / YN rectangle` press
YN. INDICATE one corner, then the opposite one. At `Redefine corner / Sel menu` SELECT /TRAP IN/, then
/RTN/. Elements wholly inside are taken and turn green. TRAP also shows /TRAP OUT/, /RESTORE/,
/MODIFY/, /WINDOW/ and /STRCH/NOSTRCH/; with STRCH, lines that cross the box are stretched.

**Move or copy.** SELECT /TRANSL/. At `Sel element / YN end` SELECT more elements or press YN. At
`Sel pivot element / YN use origin` SELECT a point to move from, or YN. /MOVE/ is active: type `DX,DY`
(`1.5,0`), Enter. For a copy, SELECT /COPY/ first; the top of the screen then shows COPY. It then offers
the same step again (`YN same DX,DY`). /EXIT/, then /RTN/.

**Turn or scale.** At the `Key DX,DY` prompt (not before) SELECT /TURN/ or /SCL/. TURN asks
`Key ang = 0,0,0`: type `30`, Enter, and the group turns 30 degrees about the pivot, dimensions and
all. SCL asks `Key scl`: `2` doubles it about the pivot, `0.5` halves it.

**Mirror.** With a group made, SELECT /MIRROR/. At `Sel mirror line 1` SELECT a line that is in the
group, then SELECT /REFLECT/: a mirror image is added and the original stays. /RTN/. The menu also
shows /START/, /SHOW/, /RESET/, /FLIP/ and /MODIFY/.

**Erase a group.** With a group made and GP at its top menu, F1, SH and press YN at
`YN erase group`. `YN restore group` brings it back.

**Sets and attributes**. /SETS/ keeps named, lasting collections of elements (with sets inside
sets); /ATTRIBUTE/ attaches numbered pieces of data to elements.

### SY — symbols

`/SPECIAL/ARW/TRI/RECT/RIVET/DOT/BLN/DLTA/SECT/TXT-LN/`

| Word | Symbol |
|---|---|
| ARW | arrow: two places, head at the first |
| TRI, RECT | triangle, rectangle with a given width (and height), also round a text |
| RIVET, DOT | rivet mark, filled dot |
| BLN, DLTA | balloon, delta mark |
| SECT | section arrows |
| TXT-LN | text with a line |

/SPECIAL/ places numbered symbols from symbol tables. It shows `Def point/Key symbol #/Sel symbol/YN
reset parms`, the table (`SYMTB000`), symbol number, scale and angle, and
`/CREATE/EDIT/REPL/INIT/ /NRML/FIL/HTCH+45/HTCH-45/ /SHO/RESET/PAGE/TBLS/DRV/`: CREATE and EDIT make
symbols of your own, and FIL and HTCH place them filled or hatched. The other shapes show
`/NORMAL/FILL/ /SHOFILL/RESET/`.

### DT — details and dittos

`/START/COPY/STD LIB/SHOW/USE/DITTO/TRANSFER/`

A **detail** is a small drawing on a page of its own. A **ditto** is one placing of it. Change the
detail and every ditto changes.

1. F1, DT, SELECT /START/. A new detail page opens (top line `Detail`, `Detail # = 1`). Draw on it
   with the ordinary functions, around the point that will be the pivot, for example F1, CR, `0,0,0.5`.
2. F1, DT, SELECT /RTN/ to go back to the drawing.
3. SELECT /DITTO/. Type the place as `x,y`, Enter. Do it again for more. `Ditto count` counts them.
4. To change the detail: F1, DT, /RTN/, SELECT /SHOW/, key the detail number, draw, then F1, DT,
   /RTN/.

The ditto menu also shows /SHO DIT/, /SHO FIL/, /SHO XH/, /RESET/ and /NORMAL/FILL/HATCH/. The detail
page menu shows /FWD/BACK/PIVOT/LEVER/USE/DITTO/RESET/COPY/ERASE/TRANSFER/. /USE/, /COPY/, /STD LIB/
and /TRANSFER/ reuse details, including from a standard library or another drawing.

### Hatching

There is no command that hatches a shape drawn in the view. Hatching is a way of placing a ditto (or a
symbol).

1. F1, DT, /START/. On the detail page draw the closed outline, for example with LN /PT-PT/ in chain
   mode: `-0.5,-0.5`, `0.5,-0.5`, `0.5,0.5`, `-0.5,0.5`, `-0.5,-0.5`.
2. F1, DT, SELECT /RTN/, then /DITTO/.
3. SELECT /HATCH/. The prompt says `Hatch = 135 / YN hatch = 45`: press YN for the other slope.
4. SELECT /DITTO/ again and type the place, `-1.5,0`, Enter. The ditto appears hatched.

Each ditto keeps the slope it was placed with. /FILL/ and /NORMAL/ are the other ways of placing one.
FL, /UNITS/ has `HATCH/FILL OFF/ON` for the display.

### DM — dimensions

`/HZ/VT/PR/AN/NM/RD/DM/CV/CHG/SHO/N-S/SP/` and `/PRIM/BASE/CHAIN/`

The usual pattern: SELECT what is to be measured, key the number of decimal places if you want other
than the one shown, then INDICATE where the figure goes. The new dimension is green and can still be
changed: INDICATE again to move the figure, YN erases it, /RETURN/ accepts it.

| Word | Measures | SELECT |
|---|---|---|
| HZ | horizontal distance | two lines or points |
| VT | vertical distance | two points (bottom, then top). A line followed by a point is not accepted: key a point (PT) first where there is none, such as the top of a circle |
| PR | aligned (parallel to a slope) | the line to run along, then the two points |
| AN | angle | one line, then the other. The angle given may be the outside one (`315°0'0"`) |
| RD | radius (`.750 R`) | a circle or arc |
| DM | diameter (`1.200 DIA`) | a circle |
| CV | length along a curve | a circle or spline |
| NM | the menu shows NM; its messages speak of a point projected onto a line | |
| CHG | move a dimension | the dimension, then INDICATE the new place |
| CHAIN | with HZ or VT: each further SELECT adds the next distance in line; /TOTAL/ then appears | |
| BASE | further distances from the same start, stacked | see below |
| SHO, N-S | show or hide the dimensions | YN flips between the two |
| SP | the settings for the next dimensions, see below | |

With a dimension active the line shows `/EXT-LN/OUT-SCL/DECPL/TEXT/JUST/RETURN/`: extension lines,
"out of scale" marking, decimal places (SELECT it, key `2`), text, and position of the figure. /TEXT/ answers
`Invalid edit` to text such as `REF` or `2.20+-0.01`: for those use SP.

**Base line dimensions.** SELECT /BASE/. The prompt shows `Key space = 8.000`, far too big for a small
part: **key the spacing first** (`0.4`, Enter). Then SELECT the two lines, INDICATE below them, and
SELECT each further line: its distance from the first one is added, one spacing further out.

**Tolerances, labels and dual units: /SP/.** SP opens a screen of boxes. SELECT the entry you want
(it turns green):

* PRIMARY DIMENSION UNITS: `MM CM METER FEET FEET' FEET',INCH" INCH INCH"`
* SECONDARY DIMENSION UNITS: the same or `OFF`. With a unit chosen, a second figure is written under
  the first (`50.800` over `2.00`), and it has its own type, label and `DECIMAL PLACES`
* TYPE: `NON-TOLERANCED`, `TOLERANCED`, `LIMITED (OVER UNDER)`
* TOLERANCES: SELECT `UPPER =`, type `0.05`, Enter; SELECT `LOWER =`, type `0.02`, Enter
* TRAILING LABEL: SELECT `TEXT =`, type `REF`, Enter

SELECT /RTN/ and place the dimension: `50.800 +0.05/-0.02 REF DIA`. The settings apply to dimensions
placed afterwards. While this screen is up, other functions do not answer: leave with /RTN/.

**Hiding.** /N-S/ (no show) hides the dimensions and /SHO/ with YN brings them back. A drawing filed
with them hidden opens without them.

The ISO standard has its own menu, with leaders, arrowhead styles, text height and slant.
Choose STANDARD or ISO in FL, /UNITS/.

### NT — notes

`/NOTE/GEN NOTE/CHG/DISP/PARMS/POSN/`, `/NO-SPEC/SPEC/`, `/LH/CTR/RH/FILL/`

* **Write:** F1, NT, INDICATE the start, type the text, Enter. YN erases it. INDICATE again for another.
* **Size and angle:** type `size,angle` (`0.4,15`) **before** you INDICATE. After INDICATE, typing is
  note text. The setting stays until changed. The default size is 0.16406.
* **Vertical text:** `YN vert` at the `Key note` prompt.
* **Change:** /CHG/ shows `/EDIT/MOVE/SIZE/ANGLE/SMALL/LARGE/JUST/FIT/`. For size: SELECT /SIZE/,
  SELECT the note at its start, type `0.4`, Enter.
* **Justify:** /LH/, /CTR/, /RH/.
* **A box round a note** is a symbol: F1, SY, SELECT /RECT/, then SELECT a character of the note. A
  rectangle the size of the note is drawn round it.
* **DISP** (`/NO SHO/BOX/DRAW/`) changes only how notes are shown on screen. With /BOX/, a note you
  SELECT appears as an empty box in place of its text; /DRAW/ and YN bring all the text back.
* GEN NOTE (notes that keep their size), PARMS (character width, height, spacing, slant) and POSN set
  the lettering and position.

### AN — analysis

`/PT-ELEM/SECTION/` and `/REL/`. PT-ELEM: SELECT a point, then an element, and the values appear on
line 3 (`X = 2.0000  Y = 0.0000  Radius = 0.8000`). SECTION works out area, centre of gravity, moments
of inertia and weight of a closed outline (/START/CHAIN/ADD/SUB/DEL/END/); REL measures one thing
relative to another.

### EL — electrical

`/LIBRARY/SCHEMATICS/`. Schematics with symbol libraries, dot connections, reference designators, part
numbers and pins, find-and-change of attribute text, and design checks.

### AV — auxiliary views

`/START/CHOOSE/NO SHO/SHO/2-VU/3-VU/MOV/SCL/ERS/CHGPV/`

A drawing starts with one view, `PV` (primary view). Further views, up to 63, are like transparent
sheets that are tied to one another geometrically; you draw on the active one.

To make a new view from the one you are in:

1. F1, AV, SELECT /START/. /ORTHO/ is active (the others are TRUE and ISO).
2. At `Sel line of sight` SELECT an upright or level line of the old view, then at `Sel point` SELECT a
   point on it.
3. `Ind axis`: INDICATE where the new view's origin goes.
4. `Key scale = 1.0000`: YN accepts.
5. `Key ID`: type a name of two characters such as `FR` (of `SIDE` only `SI` is kept).
6. `YN remove axis block`: press YN. The top line now says `View SI` (or your name).

/CHOOSE/ switches views: `Key ID / Sel element / YN view = PV`. **Projecting:** with the new view
active, SELECT /2-VU/, then SELECT a point (or circle) that belongs to another view: a line through
it, unlimited, appears in the active view. Draw on such lines. 3-VU projects from two views; MOV, SCL
and ERS move, scale and erase a view; CHGPV makes another view the primary one.

### OR — origin

`/START/CHOOSE/NEXT/SHOW/NO SHOW/ERASE/`. A new origin with turned axes:

1. SELECT /START/. At `Sel element / Key angle` type an angle (`30`), or SELECT a line. The first entry
   is a direction, not a point.
2. `Def point`: INDICATE or SELECT the new origin.
3. `Key scale = 1.0000`: YN accepts. The new axes are drawn.

Coordinates you key are now measured from that origin along those axes. CHOOSE, NEXT, SHOW, NO SHOW
and ERASE switch between, display and remove origins.

### WN — window (zoom and pan)

`/MOVE/SIZE/BOX/TURN/OVRLY/SET/`, `/1/2/3/4/5/6/7/`, `/PLOT/`

| To | Do this |
|---|---|
| see twice as much | F1, WN, type `2`, Enter |
| go back | type `1`, Enter |
| move | INDICATE the new centre, or key `x,y,size` |
| turn the picture | /TURN/ and an angle |
| zoom to a box | /BOX/ and two corners |
| keep a window | SELECT /SET/, then at `Sel set number` a number 1–7: `Set made and stored`. SELECT that number later to return |
| overlay another drawing | /OVRLY/, then key its name |

The size is how much you see: a bigger number is further away (0.001 to 1000). Pressing SELECT
and INDICATE together switches to WN in the middle of any operation, and again switches back.
F3 redraws; Ctrl-Break stops a redraw. `Off window` messages mean the window is too small for
what you are making: make the number larger. A called drawing opens at window size 1, whatever
size it was filed at, so set the window again if something is off the screen.

### FL — files

`/START/CALL/FILE/USER/TEXT/UNITS/PLOT/DRIVE/LOGOFF/`

| Word | What it does |
|---|---|
| START | new drawing: key `name,ext` (up to 16 and 4 characters) |
| CALL | open one. While CALL is underlined, just type `name,ext`. SELECT CALL again for a list by pages: `/FWD/BACK/CALL/DELETE/CHANGE/USER/RETURN/LEV 3/SHOTXT/` |
| DELETE (in the list) | SELECT the name, then YN |
| FILE | save. Enter at `Key filename / YN same name` files under the name shown. For a name that exists it asks twice: `YN same name`, then `YN replace` |
| USER | change group and user |
| TEXT | a text for the drawing (`Key text`) |
| UNITS | see below |
| PLOT | set the area to be printed, see Printing |
| DRIVE | drive to keep drawings on |
| LOGOFF | leave the program |

The list can also set passwords and make drawings read-only. The demonstration's own sample
drawings are listed there.

**UNITS** shows: UNITS `INCH FEET MM CM METER OTHERS`; VIEW CONV `1ST ANGLE / 3RD ANGLE`; DIMENSION
`STANDARD / ISO`; `HATCH/FILL OFF / ON`; MAINFRAME COMPATIBILITY `DIT/SYM TXT NO SCL / NORMAL`. A `*`
marks the current choice. SELECT another, then YN to return. `Unit/inch` shows the factor. Set the unit
before you draw: numbers you type are read in that unit. With MM, `Unit/inch = 25.400`, and `0,0,25.4`
draws a circle one inch in radius.

## Files, groups and users

Drawings are not ordinary named files. In `\MCADAM\<group>\` each drawing is a file `MC0nnnnn.XXX`,
and each user has a directory, `<user>00.XXX` and `<user>11.XXX`, which holds the drawing names. Copy
the whole group folder, not single drawings. `name,ext` is the drawing name (`PLATE,1`), not a DOS file
name.

## After a crash

While you work, the program writes a journal (`JRNL.TMP`) and deletes it when you leave normally. If
the machine stopped or the program crashed, the next logon screen shows `/LOGOFF/RECOVER/`. SELECT
/RECOVER/: it logs you on again and replays the journal (the drawing is rebuilt).

Do not count on it for the latest work. After a power-off, recovery brought back the drawing that had
been started but not the circles drawn in it moments before. File often. The word also appears after a
power-off when everything had been filed; then just type `group,user` as usual.

## The DOS menu and the other programs

`MENU` at the DOS prompt shows (cursor keys, Enter; Esc leaves):

| Entry | What it is |
|---|---|
| MICRO CADAM CORNERSTONE | the drafting program |
| MICRO CADAM PLOT | print or plot filed drawings |
| MICRO CADAM DATA MANAGER | copy and manage groups, users and drawings |
| DEFAULTS Installation Defaults | permanent settings, such as the dimension standard |
| DXF - MICRO CADAM to DXF FILE | export |
| DXF - DXF FILE to MICRO CADAM | import |
| MCINSTAL Installation Setup | writes the start-up files |
| MCTEST Configuration Test | checks drivers and mouse |
| CGITEST Graphics Test | checks the graphics drivers |

### DXF

Start it from the menu, or `CD \MCADAM\DXF` and `MCDXF`. Press a key, then `1` (to DXF) or `2` (from
DXF). Fill in the form with the arrow keys and press F10; `Do you want to save your changes?` only asks
whether to keep your entries as the new defaults.

**Out.** Fill SOURCE DRIVE (it starts as C, change it if the program is elsewhere), GROUP, USER and up
to ten lines of *model name* → *DXF file name*. The other questions are OVERWRITE DXF, BLOCK NAME
METHOD (1/2/3), TRANSLATE NOSHOW ENTITIES and SUPPRESS ELEMENT COLOR. The files appear in
`\MCADAM\DXF`. In them:

* the layer is the view name (`PV`);
* lines, arcs, circles and notes become LINE, ARC, CIRCLE and TEXT, with CENTER and DASHED linetypes;
* dimensions become blocks; an ellipse is an inserted unit-circle block; a spline is a POLYLINE;
* **points are left out**;
* a title text, 1 inch high, with group, user and drawing name is added on layer 999.

**In.** Put the DXF file in `\MCADAM\DXF`. Fill TARGET DRIVE, GROUP, USER (starts as `DXF`), OVERWRITE
MODELS, EXPLODE DIMENSIONS, CONVERT POLYLINES TO LINES, and lines of *DXF name* (without `.DXF`) →
*model name* as `name,ext`. The new drawing is then called in the program as usual. The title text of an
export comes back as huge lettering over the drawing: erase it or delete layer 999 first.

Changing the model name on a line does not change the file name beside it (the first line comes
pre-filled). Empty a field with Home and Delete. Do not leave a comma in a target DXF file name: the
translator can get stuck repeating `UNIT 8? File name missing or blank`, and the PC has to be restarted.

### Printing and plotting

1. **Set the area, in the program.** Call a filed drawing. FL, /PLOT/, /PLOT DATA/. INDICATE one corner
   and then the opposite one; press YN at `Redefine corner / YN end`; type the scale (`1`); press YN at
   `YN accept`. A table shows angle, load point, scale, note scale, height and width, with
   `/ANGLE/LOAD PT/SCL/NOTE SCL/HEIGHT/WIDTH/ /ERASE/FILE/RTN/`. SELECT /FILE/ and file the drawing
   (answer `YN replace` too). Only what is inside the rectangle prints.
2. **Print.** Leave the program, run `PLOT` (menu: MICRO CADAM PLOT), give `group,user`, and type the
   drawing's `name,ext`, Enter. It is sent at once, with no further question.

The printer is the driver in `CONFIG.SYS` and the port in its variable (`SET EPSON100=LPT1`); the
Epson FX-100 driver sends ESC/P graphics at true size. Other drivers in `\MCADAM\DRIVERS` cover Epson,
IBM, Okidata, Toshiba and LaserJet printers and HPGL, CalComp and other plotters; HPGL can also go to a
file. See `HPGL.DOC`, `HPGL2.DOC`, `CALCOMP.DOC` and `PLOTTER.DOC`.

## Keys and buttons

| Key or button | Does |
|---|---|
| F1 | pop-up menu at the cursor |
| Ctrl-F1 | switch between pop-up and sidebar |
| F2, or right button | YN |
| F3 | redraw |
| Ctrl-Break | stop a redraw |
| left button | SELECT |
| middle button | INDICATE |
| left + middle | to WINDOW and back |
| Enter | end of a typed entry |

## Messages

| Message | Meaning |
|---|---|
| `ERROR - DISK FULL` | often a disk too large for the program, not a full one |
| `No group elements present - Sel /START/` | there is no group; make one first |
| `Must complete TRAP or ABORT before /RETURN/` | finish or abort the trap |
| `Invalid edit` | that dimension text is not accepted |
| `Drawing must be filed before plot data can be used` | file it first |
| `Impossible geometry` | the elements picked cannot give what was asked |
| `Model full` | the drawing has no more room; PACK may free some |
| `Bad syntax` | the typed entry is in the wrong form |
| `Filename not found` | check the name and extension, and the group and user |
| `Illegal - Not current model`, `Illegal op - RO drawing` | not allowed on this drawing (RO = read only) |
| `Option not available` | not possible here or in this edition |
| `Off window` | enlarge the window |

## Traps

* **Corner:** key the radius before you INDICATE.
* **Note:** key `size,angle` before you INDICATE.
* **YN after drawing erases.** One press too many and the last line or arc is gone; press YN again to
  restore it before doing anything else. A drawing can be filed empty this way.
* **Functions remember.** GP may reopen in MIRROR or TRANSL, CR in arc mode, LN in PT-PT, TY in COLOR.
  Look at the bottom line first; /RTN/, /RETURN/ or /EXIT/ gets you out.
* **Only the group is shown** while a group exists. Nothing has been lost: GP, then YN at `YN abort`.
* **Hidden dimensions** are not gone: DM, /SHO/, YN.
* **The SP screen** holds everything until you SELECT /RTN/.
* **TURN and SCL** work only at the `Key DX,DY` prompt, after the pivot.
* **RL /CLOSE/** makes a trimmed line run across the whole screen.
* **Clicks on the text lines** at top or bottom are not places in the drawing.
* **Filing:** while the file-name prompt waits, anything you type goes into it. Replacing takes two
  YN; Enter does not replace. To file under a new name, start the drawing under that name: typing over
  the name at `YN replace` overwrites only its first letters.
* **Type at a calm pace.** Entries typed very fast after one another can be lost.
* **DXF SOURCE and TARGET DRIVE** start as C.
