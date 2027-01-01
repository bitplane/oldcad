# Finer test drawings, L'Architecte (ARCOS), Atari ST

Program: L'Architecte, whose files and programs are named ARCOS (French, monochrome Atari ST; the maker's name is not known). The disk
has no version number. Run in Hatari (mono ST, 4 MB, EmuTOS 1.4 US). All drawings are our own, made on 31 December 2026 and 1 January 2027.

## How they were made

Points were clicked with the grid precision at 500 mm (so they are exact) or typed with Mode > Depl. clav. Each plan was saved with
Plan > Sauver. Then the machine was restarted, each plan cleared (Plan > Nouv), opened (Plan > Ouvrir), redrawn, pictured and plotted.
Components come from our own library `OURLIB.dir` + `OURLIB.elm`, loaded with Plan > Bibl. Comp before opening the P... plans.
`TEXTACC` was typed with French EmuTOS (for the accented keys) and reopened with the US one.

## Files

`NAME.elm` (elements) + `NAME.des` (480 bytes, the level table) are the program's own plan. `NAME.plt` is its plotter output (HP-GL,
Impr > Plotter) of the view on screen: flat, no heights, scaled to the paper, hidden levels left out (LAYERHID). The program writes no
other format and has only this version.
`pictures/NAME.png` is the screen after reopening. The program fits the view to the plan's points, so the scale differs from picture to
picture; where that cut the drawing off (arcs, circles, components, large text, VUEPERS) it was zoomed out with Vue > Diminuer before the
picture and the plot.
`pictures/NAME-hatched.png` is the same plan with Parm > Hachures on. Coordinates below are mm, +y up.

| file | what is in it | pair of / what differs | picture | opened again |
|---|---|---|---|---|
| ARC0 | arc across 0 degrees: from (1000,1000) to (1000,-1000), centre (0,0), sweep -pi/2 | - | `pictures/ARC0.png` | yes |
| ARC270 | arc from (1000,0) to (0,1000): sweep -3pi/2 (still clockwise) | ARC90 | `pictures/ARC270.png` | yes |
| ARC90 | arc, centre (0,0), from (0,1000) to (1000,0): sweep -pi/2 (clockwise) | ARC270: same two points, other order | `pictures/ARC90.png` | yes |
| CIRCLE | full circle, centre (0,0), radius 1000, starting at (1000,0): a line with an arc marker, sweep -2 pi | - | `pictures/CIRCLE.png` | yes |
| CIRCLE2 | circle, centre (1000,500), radius 2000 | CIRCLE: centre and radius | `pictures/CIRCLE2.png` | yes |
| CYL | CIRCLE with heights 0..2500 (a cylinder) | CIRCLE: top height | `pictures/CYL.png` | yes |
| DIMD | sloping dimension (0,0) to (3000,2000) | DIMH: direction | `pictures/DIMD.png` | yes |
| DIMH | dimension (0,0) to (3000,0), text size 4 | base of the dimensions | `pictures/DIMH.png` | yes |
| DIMREV | the same two points clicked the other way: the number is upside down | DIMH | `pictures/DIMREV.png` | yes |
| DIMV | vertical dimension (0,0) to (0,3000) | DIMH: direction | `pictures/DIMV.png` | yes |
| EDBASE | two lines: (0,0)-(3000,0) and (0,-2000)-(1000,-2000) | base of the edits (Acte menu); the second line is never touched | `pictures/EDBASE.png` | yes |
| EDCOPY | first line copied 1000 up (Copier) | EDBASE | `pictures/EDCOPY.png` | yes |
| EDDEL | first line deleted: it is gone from the file | EDBASE | `pictures/EDDEL.png` | yes |
| EDLEVEL | first line moved to level 2 (Haut.Type.): its record moves to the end | EDBASE | `pictures/EDLEVEL.png` | yes |
| EDMIRROR | first line mirrored in y=1000 (Miroir) | EDBASE | `pictures/EDMIRROR.png` | yes |
| EDMOVE | first line moved 1000 up (Deplacer) | EDBASE | `pictures/EDMOVE.png` | yes |
| EDPOINT | one point moved (Points + Deplacer): end now (3000,2000) | EDBASE | `pictures/EDPOINT.png` | yes |
| EDREPEAT | Repeter, 2 copies, 1000 in y | EDBASE | `pictures/EDREPEAT.png` | yes |
| EDREPROT | Repeter, 3 copies turned 30 degrees each about (3000,0) | EDBASE | `pictures/EDREPROT.png` | yes |
| EDREPZ | Repeter, 2 copies, 1000 in y and 500 in height | EDREPEAT: heights 500, 1000 | `pictures/EDREPZ.png` | yes |
| EDROT | first line turned 90 degrees about (0,0) (Rotation) | EDBASE | `pictures/EDROT.png` | yes |
| EDTOP | first line given top 2500 (Haut.Type.) | EDBASE | `pictures/EDTOP.png` | yes |
| EDTYPE | first line changed to type 2 (Haut.Type.) | EDBASE | `pictures/EDTYPE.png` | yes |
| EMPTY | nothing: a cleared plan saved (`.elm` is 8 leftover bytes) | - | `pictures/EMPTY.png` | yes |
| LAYER118 | as LINE, on level 118 (the last) | LINE: level | `pictures/LAYER118.png` | yes |
| LAYER2 | as LINE, on level 2 | LINE: level | `pictures/LAYER2.png` | yes |
| LAYERHID | LAYERS12 with level 2 hidden (Parm > Cacher) | LAYERS12: flag in `.des` only | `pictures/LAYERHID.png` | yes |
| LAYERS12 | LINE on level 1 and (0,1000)-(3000,1000) on level 2 | LINE: second element | `pictures/LAYERS12.png` | yes |
| LINE | one line (0,0)-(3000,0), line type 1, level 1, heights 0/0 | base of most pairs | `pictures/LINE.png` | yes |
| LINEBIG | line (0,0)-(10000000,5000000) | LINE: very large | `pictures/LINEBIG.png` | yes |
| LINECLOS | one line of 4 points (0,0) (3000,0) (3000,2000) (0,0), closed by repeating the first point | LINEOPEN: closed | `pictures/LINECLOS.png` | yes |
| LINEDEC | line (0,0)-(1234,567) | LINE: end point | `pictures/LINEDEC.png` | yes |
| LINEDEC2 | line typed as (0,0)-(1234.5,-0.25); **stored as (1234,0)**: the keyboard move drops fractions | LINE | `pictures/LINEDEC2.png` | yes |
| LINEH | as LINE, heights bottom 0, top 2500 | LINE: top height | `pictures/LINEH.png` | yes |
| LINEHB | heights bottom 1000, top 2500 | LINEH: bottom height | `pictures/LINEHB.png` | yes |
| LINENEG | line (-4000,-2000)-(-1000,-1000) | LINE: negative numbers | `pictures/LINENEG.png` | yes |
| LINEOPEN | one line of 3 points (0,0) (3000,0) (3000,2000) | LINE: one more point | `pictures/LINEOPEN.png` | yes |
| LINET2 | as LINE, line type 2 (dotted) | LINE: type | `pictures/LINET2.png` | yes |
| LINET20 | line type 20 (solid on screen) | LINE: type byte only | `pictures/LINET20.png` | yes |
| LINET3 | line type 3 (dashed) | LINE: type | `pictures/LINET3.png` | yes |
| LINET4 | line type 4 (dash-dot) | LINE: type | `pictures/LINET4.png` | yes |
| LINETINY | line (0,0)-(1,1) | LINE: very small (the picture is fitted, so it looks long) | `pictures/LINETINY.png` | yes |
| MANY | 301 lines: (-5000,-3000)-(-4500,-3000) repeated 300 times by (30,20) | - | `pictures/MANY.png` | yes |
| MIXED | walls 0..2500 (8000 x 4000), a type 3 surface 900..2100, a type 6 surface, circle, dimension 8000, text `SALON`, a type 4 line on level 2 | a bit of everything | `pictures/MIXED.png`, `-hatched` | yes |
| P1 | component 101 (type 1: square 1000 with a diagonal) placed at (0,0) | base of the placings | `pictures/P1.png` | yes |
| P1MIRROR | 101 mirrored (Miroir): type byte becomes FF (= -1); looks the same on screen | P1: type byte | `pictures/P1MIRROR.png` | yes |
| P1TWICE | 101 placed at (0,0) and (3000,0) | P1 | `pictures/P1TWICE.png` | yes |
| P2 | component 102 (type 2: L shape, reference 1000 long) placed (0,0) towards (1000,0) | base of the turned ones | `pictures/P2.png` | yes |
| P2R45 | 102 turned 45 degrees | P2 | `pictures/P2R45.png` | yes |
| P2R90 | 102 turned 90 degrees | P2 | `pictures/P2R90.png` | yes |
| P3 | component 103 (type 3: rectangle 1000 x 500 with a diagonal) at its own size | - | `pictures/P3.png` | yes |
| P3X3 | 103 stretched to 3000 long | P3: reference point | `pictures/P3X3.png` | yes |
| P4 | component 104 (type 4: same shape as 103) | P3: component type | `pictures/P4.png` | yes |
| P4X3 | 104 stretched to 3000: grows in both directions | P4, P3X3 | `pictures/P4X3.png` | yes |
| P5 | component 105 (type 5: gable standing upright), seen from above as a line | - | `pictures/P5.png` | yes |
| P6 | component 106 (type 2: window, with an inner surface at 900..2100) | - | `pictures/P6.png` | yes |
| P7 | component 107 (holds text `PORTE`, a dimension and a circle) | - | `pictures/P7.png` | yes |
| P8NEST | component 108, which holds component 101 and a line (nested) | - | `pictures/P8NEST.png` | yes |
| PBRISE | 102 broken up (Brise Comp): an ordinary surface remains | P2 | `pictures/PBRISE.png` | yes |
| PCOPY | 102 copied to (2000,0) | P2 | `pictures/PCOPY.png` | yes |
| PDEL | 102 placed, a line added, the component deleted: only the line (0,-2000)-(1000,-2000) is left | P2 | `pictures/PDEL.png` | yes |
| PLEVEL | 101 placed with level 2 active | P1: `.des` only | `pictures/PLEVEL.png` | yes |
| PMIRROR | 102 mirrored with a vertical axis: origin and direction unchanged, type byte negated; drawn flipped across its own direction line | P2: type byte | `pictures/PMIRROR.png` | yes |
| PMOVE | 102 moved to (2000,1000) | P2 | `pictures/PMOVE.png` | yes |
| PTWOLIB | three components: 101 at (-3000,0), 102 at (0,0), 103 (3000,0)-(4000,0) | - | `pictures/PTWOLIB.png` | yes |
| SHIDLV | LINE with level 3 (empty) hidden | LINE: flag in `.des` only; same picture | `pictures/SHIDLV.png` | yes |
| SURF | Surf/Vol square corners (-1000,-1000) and (1000,1000), surface type 1, heights 0/0 | base of the surfaces | `pictures/SURF.png`, `-hatched` | yes |
| SURFL | L-shaped surface (0,0) (3000,0) (3000,1000) (1000,1000) (1000,2000) (0,2000) | SURF: 6 corners | `pictures/SURFL.png`, `-hatched` | yes |
| SURFT14 | surface type 14; shows nothing unless hatching is on | SURF: type | `pictures/SURFT14.png`, `-hatched` | yes |
| SURFT2 | surface type 2 | SURF: type | `pictures/SURFT2.png`, `-hatched` | yes |
| SURFT3 | surface type 3 | SURF: type | `pictures/SURFT3.png`, `-hatched` | yes |
| SURFTRI | triangle (-1000,-1000) (1000,-1000) (0,1000) | SURF: 3 corners | `pictures/SURFTRI.png`, `-hatched` | yes |
| TEXT | text `ABC abc 123`, from (-1000,0) towards (2000,0), size 4 | base of the texts | `pictures/TEXT.png` | yes |
| TEXT180 | towards (-2000,0): 180 degrees | TEXT: angle | `pictures/TEXT180.png` | yes |
| TEXT45 | from (0,0) towards (2000,2000): 45 degrees | TEXT: angle | `pictures/TEXT45.png` | yes |
| TEXT7 | `1234567`: exactly one 8-byte text piece | TEXT8 | `pictures/TEXT7.png` | yes |
| TEXT8 | `12345678`: a second piece begins | TEXT7 | `pictures/TEXT8.png` | yes |
| TEXT90 | towards (0,2000): 90 degrees | TEXT: angle | `pictures/TEXT90.png` | yes |
| TEXTLONG | typed `Le plan du salon et de la cuisine, au rez-de-chaussee; 0123456789` from (-5000,0); **stored 39 characters** `Le plan du salon et de la cuisine, au 9` (the box keeps overwriting its last place) | TEXT | `pictures/TEXTLONG.png` | yes |
| TEXTONE | `A` | TEXT | `pictures/TEXTONE.png` | yes |
| TEXTS1 | size 1 | TEXT: size byte | `pictures/TEXTS1.png` | yes |
| TEXTS20 | size 20 | TEXT: size byte | `pictures/TEXTS20.png` | yes |
| TEXTS8 | size 8 | TEXT: size byte | `pictures/TEXTS8.png` | yes |
| TEXTSYM | the ASCII signs ``!"#$%&'()*+,-./:;<=>?@[\]^_{\|}~`` | TEXT | `pictures/TEXTSYM.png` | yes |
| VOL | the square of SURF with heights 0..2500 (a solid) | SURF: top height | `pictures/VOL.png`, `-hatched` | yes |
| VUEAXO | Sauver vue of the axonometry of VUEBASE | VUEBASE | `pictures/VUEAXO.png` | yes |
| VUEBASE | walls (-2000,-1000)-(2000,2000), heights 0..2500, as one line | base of the two views | `pictures/VUEBASE.png` | yes |
| VUEPERS | Prsp > Sauver vue of the perspective of VUEBASE: 16 flat lines, computed by the program | VUEBASE | `pictures/VUEPERS.png` | yes |
| DIMS8 | DIMH with text size 8 (Parm > Taille) | DIMH: size byte | `pictures/DIMS8.png` | yes |
| PHEIGHT | 101 placed with heights 500..1500 | P1: heights | `pictures/PHEIGHT.png` | yes |
| PMIRRORH | 102 mirrored with a horizontal axis (y=1000): the same result as PMIRROR, the axis makes no difference | PMIRROR | `pictures/PMIRRORH.png` | yes |
| TEXTACC | `é è ç à '` typed with French EmuTOS: stored as Atari codes 82 8A 87 85. The program's lettering does not draw the accented letters properly | TEXT | `pictures/TEXTACC.png` | yes |
| OURLIB (`.dir` + `.elm`) | the library, 8 components (below) | needed by P... | `pictures/OURLIB-101..108.png` | yes (loaded; P... plans draw from it) |

The library: 101 type 1: square surface (0,0)-(1000,1000) and diagonal. 102 type 2, reference (1000,0): L surface (0,0) (1000,0) (1000,500)
(500,500) (500,1000) (0,1000). 103 type 3 and 104 type 4, reference (1000,0): surface 1000 x 500 and diagonal. 105 type 5, reference
(2000,0): pentagon (0,0) (2000,0) (2000,2000) (1000,3000) (0,2000). 106 type 2, reference (2000,0): surface 2000 x 500 and one
(500,0)-(1500,500) at 900..2100. 107 type 1: text `PORTE` (0,0) to (1000,0), dimension (0,-500)-(1000,-500), circle centre (500,500)
radius 500. 108 type 1: component 101 at (0,0) and a line (0,0)-(-1000,0). The OURLIB pictures were taken while each was being made.

## Notes

- The reader (`new/notes/tools/elm.py`) was compared by script with the typed numbers: all agree except LINEDEC2 and TEXTLONG, where the
  program itself stored something else (see the table). The straight lines of 43 plots are the same shapes as in the `.elm`.
- Some pictures look alike on purpose, where the files differ in something a flat screen does not show: LINE, LINEH, LINEHB, LAYER2,
  LAYER118, LAYERHID and SHIDLV; SURF and VOL; CIRCLE and CYL; P1, P1MIRROR, PHEIGHT and PLEVEL; P3 and P4. Because the view is
  fitted, TEXTS8 and TEXTS20 also look much alike: compare the text with the crosses at its two points.
- The last 8 bytes of each `.elm`, and unused bytes of the last text piece, are leftovers from memory.
- **Settings are not stored.** Plans saved after changing the scale, zoom, precision, grid size, grid on, active level, text size, text
  height, element height, hatching, text/dimension/reference display, Point auto, Comp 5, Voir comp, Plan direc, Librairie, viewpoint,
  target, view angle, centre or origin had `.des` files byte-identical to the unchanged plan (`.elm` alike). Only hiding a level changed it.
  They are left out for that reason.
- Not here: Acte > Ensemble (no effect seen in any try), overall views and materials files (Plan > Metrer, made by a separate program
  on the disk that was not run), the printer output (nothing reached the emulator's printer). The program has no point, polygon tool,
  ellipse, spline, freehand, fill, colour, line width, font, justification or arrowhead settings, and no named views in the file.
