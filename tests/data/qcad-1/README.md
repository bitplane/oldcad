# QCad 1.4.7 test drawings

Made in QCad 1.4.7 (Andrew Mustun, RibbonSoft, 2001), Debian woody package 1.4.7-2. All are DXF as QCad writes it,
unit millimetre except inch.dxf. A4 portrait page. Coordinates were typed with the X/Y snap, so they are exact.
Layer "default" unless said. Each NAME.png is the drawing opened again after restarting QCad (all fourteen DXF opened).

- points.dxf: 3 POINTs at (10,10), (30,10), (50,25).
- lines.dxf: 8 LINEs: a closed chain of 4 (10,20)-(60,50) made with the Line tool, and the Rectangle tool's (80,20)-(120,50).
- circles.dxf: centre+radius: (40,40) r15, (90,40) r7.5; centre+point: (140,40) through (160,40), r20; 3 points (30,100),(50,120),(70,100) = (50,100) r20.
- arcs.dxf: centre arc (40,40) r20, 0 to 90, direction counter-clockwise; (100,40) r20 with the same points but clockwise (stored 90 to 0, i.e. 270 degrees);
  3-point arc (30,80),(50,100),(70,80) = centre (50,80) r20, 0 to 180.
- text.dxf: 6 TEXTs, height 10. "Plain text 123" left at (10,200), Normal font. "Angle 30 centred", angle 30, centred, (100,150).
  Two lines "Line one" / "Line two" typed as one text, angle 30, right aligned, at (180,110) (saved as two TEXTs).
  "ROUND TEXT" on a radius 40 arc (arched upward), centre (100,40), angle 30. "S: " + degree, diameter, micro, plus-minus,
  divide signs, Romans font, (10,110): all five are in the file, the screen shows only degree and diameter.
- dims.dxf: rectangle (20,20)-(120,80) and circle (170,50) r20, with 7 DIMENSIONs: aligned along the diagonal (116.62);
  horizontal (100); vertical (60); horizontal with diameter sign and upper tolerance +0.1; angle between the bottom and left
  sides (90 degrees); diameter of the circle (40); an arrow (no text) near (154,105)-(186,74). No radius dimension.
  The arrow and the dimension arc were placed with the mouse, so their points are not round numbers.
- dims.eps: the same drawing saved with Save As, type EPS (arrowheads and dimension texts are missing in it). dims-eps.png is a Ghostscript rendering of it (QCad does not open EPS).
- hatch45.dxf: square (20,20)-(80,80), circle (50,50) r15, one HATCH pattern "45", factor 1.0, circle left as an island.
- layers.dxf: layer CONTOUR (colour 12 red, width 2, dash-dot) with LINE (10,10)-(100,10); layer AUX (colour 0, width 2,
  dash-dot-dot) with LINE (10,30)-(100,30). AUX was hidden when saved; the file doesn't record that.
- attributes.dxf: 12 LINEs x 10..100. y=10..50: solid, dash, dot, dash-dot, dash-dot-dot (width 0, black).
  y=70,80,90: widths 1, 4, 8. y=100..130: colours 9 blue, 10 green, 12 red, 14 yellow.
- inch.dxf: unit Inch, one LINE (1,1)-(5,1). Pair for any mm file: see the header.
- dim-radius.dxf: CIRCLE centre (60,100) r20 and one radius DIMENSION (type 4) on it, shown "R20". Where the label sits was chosen with the mouse.
- text-objects.dxf: text.dxf after Edit > "text to objects" on all six texts: no TEXT left, only LINEs and ARCs. Pair for text.dxf.
- library-screw.dxf: the program's own library part screws/M4 "M4_hex" (length 10, factor 1.0, angle 0) inserted at (100,150);
  it brings layers CENTER, DASHED and SOLID. LINEs only.

- colours.dxf: 16 LINEs x 10..100, y = 10, 20, ... 160, each drawn with the next entry of the colour list, top to bottom of the list.
  Group 62 is 0..14 for y = 10..150; the last (white, y=160) is saved as 0.
- tongs.dxf: the drawing from the film, a pair of ice tongs, unit Inch, custom page 56 x 44 with the zero point at the rivet. Layers center (colour 12 red, dash-dot), iron (colour 0, width 2), ice (colour 9 blue), sizes (colour 2). Each bar: middle LINE (-8.95,6.27)-(9.83,-6.88) and ARC centre (5.24,-13.43) r8, parallels 0.5 each side, hand-hold CIRCLEs r2.5 and r1.5 at (-11,7.7), claw of 2 LINEs through (6.72,-21.8) (5,-21.6) (6.54,-20.82); the other bar is its mirror image about x=0, with its two LINEs cut out where they pass under (4 pieces). Rivet CIRCLE r0.375 at (0,0). Ice: 4 LINEs (-7,-30)-(7,-18) and a HATCH "45". DIMENSIONs: 10 between the points, 22 between the hand holds, R8.5 on the outer arc, one arrow. TEXTs "ICE TONGS" (height 2.4), "1 IN. SQUARE BAR" and "3/4 IN. RIVET" (1.3). tongs.png is it opened again after restarting QCad (which lists an extra empty layer "default").
- tongs.eps: the same, Save As type EPS after reopening. tongs-eps.png is a Ghostscript rendering: black only, centre lines and hatch come through, and here the arrowheads and dimension numbers do too (unlike dims.eps); the file's bounding box cuts off the first letter of the title.
