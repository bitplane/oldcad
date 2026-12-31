# MiniCAD+ 1.0 (Macintosh, 1988): fine test drawings

244 drawings, each with one kind of thing, most of them one difference away from another. Each comes as

- `NAME.mcd`: the drawing (data fork), `NAME.bin`: the same as MacBinary with its resource fork (needed to open it in the program; type `CAD+`, creator `CADP`)
- `NAME-export.txt`: File > Export > Text, a MiniPascal program with every number written out: the reference for a reader
- `NAME-export.pict`: File > Export > PICT
- `src/NAME.txt`: the MiniPascal text it was made from (File > Import > Text; Mac line ends)
- `pictures/NAME.png`: the drawing opened again after a restart of the Macintosh

`python3 -I ../../notes/tools/read_mcad.py --export *.mcd` compares the reader with the program's own export for the whole set: shapes, lines, arcs, polygons, texts, worksheet cells and colours.

Lengths in the table are in inches (or as marked), X right, Y up, from the centre of the page: `Rect(left,top,right,bottom)`, `Arc(box, start, sweep)` in degrees anticlockwise from 3 o'clock. Unless a line says otherwise: class None, line weight 1, pen pattern 2 (solid), fill pattern 1 (white), black on white, 12 point Geneva, layer `Untitled`, scale 1:1, feet and inches.
Every source starts by setting these, because the program carries them over from one drawing to the next.

After opening, the first layer is always the active one, whichever was active when the drawing was saved; the others are drawn in grey, and a hidden layer shows if it is the first.

| file | contents | pair of | picture | opened again |
|---|---|---|---|---|
| empty | nothing |  | png | yes |
| locus | `Locus(1",1/2");` | empty | png | yes |
| line | `MoveTo(-2",-1");` `LineTo(2",1");` | empty | png | yes |
| line-reversed | `MoveTo(2",1");` `LineTo(-2",-1");` | line | png | yes |
| line-pen0 | `PenSize(0);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-pen2 | `PenSize(2);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-pen4 | `PenSize(4);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-pen10 | `PenSize(10);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-pen72 | `PenSize(72);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-pat0 | `PenPat(0);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-pat1 | `PenPat(1);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-pat5 | `PenPat(5);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-pat36 | `PenPat(36);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-dash1 | `PenPat(-1);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-dash2 | `PenPat(-2);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-dash3 | `PenPat(-3);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-dash4 | `PenPat(-4);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-dash5 | `PenPat(-5);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-dash6 | `PenPat(-6);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-arrow1 | `ArrowHead(1);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-arrow2 | `ArrowHead(2);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-arrow3 | `ArrowHead(3);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-arrow4 | `ArrowHead(4);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-arrow5 | `ArrowHead(5);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-arrow6 | `ArrowHead(6);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-red | `PenFore(65535,0,0);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-green | `PenFore(0,65535,0);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-blue | `PenFore(0,0,65535);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-grey | `PenFore(32768,32768,32768);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-odd-colour | `PenFore(4660,22136,39612);` `MoveTo(-2",-1");` `LineTo(2",1");` | line | png | yes |
| line-penback-red | `PenPat(5);` `PenBack(65535,0,0);` `MoveTo(-2",-1");` `LineTo(2",1");` | line-pat5 | png | yes |
| rect | `Rect(-2",1",2",-1");` | empty | png | yes |
| rect-fill0 | `FillPat(0);` `Rect(-2",1",2",-1");` | rect | png | yes |
| rect-fill2 | `FillPat(2);` `Rect(-2",1",2",-1");` | rect | png | yes |
| rect-fill5 | `FillPat(5);` `Rect(-2",1",2",-1");` | rect | png | yes |
| rect-fill13 | `FillPat(13);` `Rect(-2",1",2",-1");` | rect | png | yes |
| rect-fill36 | `FillPat(36);` `Rect(-2",1",2",-1");` | rect | png | yes |
| rect-fillfore-red | `FillPat(13);` `FillFore(65535,0,0);` `Rect(-2",1",2",-1");` | rect-fill13 | png | yes |
| rect-fillback-yellow | `FillPat(13);` `FillBack(65535,65535,0);` `Rect(-2",1",2",-1");` | rect-fill13 | png | yes |
| rect-all-colours | `FillPat(13);` `FillFore(65535,0,0);` `FillBack(65535,65535,0);` `PenFore(0,0,65535);` `PenBack(0,65535,0);` `Rect(-2",1",2",-1");` | rect-fill13 | png | yes |
| rect-small | `Rect(0",1/64",1/64",0");` | rect | png | yes |
| rect-large | `Rect(-1000",500",1000",-500");` | rect | png | yes |
| rect-fraction | `Rect(-1 1/3",3/7",1 1/3",-3/7");` | rect | png | yes |
| rect-corners-swapped | `Rect(2",-1",-2",1");` | rect | png | yes |
| rrect-half | `RRect(-2",1",2",-1",1/2",1/2");` | rect | png | yes |
| rrect-unequal | `RRect(-2",1",2",-1",1",1/2");` | rrect-half | png | yes |
| oval | `Oval(-1",1",1",-1");` | empty | png | yes |
| oval-ellipse | `Oval(-2",1",2",-1");` | oval | png | yes |
| arc-0-90 | `Arc(-1",1",1",-1",#0° 0' 0",#90° 0' 0");` | oval | png | yes |
| arc-30-120 | `Arc(-1",1",1",-1",#30° 0' 0",#120° 0' 0");` | arc-0-90 | png | yes |
| arc-300-120 | `Arc(-1",1",1",-1",#300° 0' 0",#120° 0' 0");` | arc-30-120 | png | yes |
| arc-90-neg90 | `Arc(-1",1",1",-1",#90° 0' 0",#-90° 0' 0");` | arc-0-90 | png | yes |
| arc-0-360 | `Arc(-1",1",1",-1",#0° 0' 0",#360° 0' 0");` | arc-0-90 | png | yes |
| arc-ellipse | `Arc(-2",1",2",-1",#30° 0' 0",#120° 0' 0");` | arc-30-120 | png | yes |
| arc-minutes | `Arc(-1",1",1",-1",#10° 20' 30",#45° 15' 45");` — kept in whole degrees: 11 and 45 | arc-30-120 | png | yes |
| poly-open | `OpenPoly;` `Poly(` `-2",-1",` `0",1",` `2",-1",` `1",-1 1/2"` `);` |  | png | yes |
| poly-closed | `ClosePoly;` `Poly(` `-2",-1",` `0",1",` `2",-1",` `1",-1 1/2"` `);` | poly-open | png | yes |
| poly-closed-fill13 | `ClosePoly;` `FillPat(13);` `Poly(` `-2",-1",` `0",1",` `2",-1",` `1",-1 1/2"` `);` | poly-closed | png | yes |
| poly-open-bezier | `OpenPoly;` `Smooth(1);` `Poly(` `-2",-1",` `0",1",` `2",-1",` `1",-1 1/2"` `);` | poly-open | png | yes |
| poly-closed-bezier | `ClosePoly;` `Smooth(1);` `Poly(` `-2",-1",` `0",1",` `2",-1",` `1",-1 1/2"` `);` | poly-closed | png | yes |
| poly-open-cubic | `OpenPoly;` `Smooth(2);` `Poly(` `-2",-1",` `0",1",` `2",-1",` `1",-1 1/2"` `);` | poly-open | png | yes |
| poly-closed-cubic | `ClosePoly;` `Smooth(2);` `Poly(` `-2",-1",` `0",1",` `2",-1",` `1",-1 1/2"` `);` | poly-closed | png | yes |
| rect-clipped-by-oval | `Rect(-2",1",2",-1");` `Oval(-1/2",1/2",1/2",-1/2");` `SelectAll;` `DoMenu(MClipSurf,NoKey);` |  | png | yes |
| text | `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | empty | png | yes |
| text-size9 | `TextSize(9);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-size24 | `TextSize(24);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-size72 | `TextSize(72);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-font-geneva | `TextFont(3);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-font-monaco | `TextFont(4);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-font-chicago | `TextFont(0);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-font-times | `TextFont(20);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-font-helvetica | `TextFont(21);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-bold | `TextFace([Bold]);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-italic | `TextFace([Italic]);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-underline | `TextFace([Underline]);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-outline | `TextFace([Outline]);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-shadow | `TextFace([Shadow]);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-bold-italic | `TextFace([Bold,Italic]);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text-bold | png | yes |
| text-just-left | `TextJust(1);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A⏎Second line'` `EndText;` | text | png | yes |
| text-just-centre | `TextJust(2);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A⏎Second line'` `EndText;` | text-just-left | png | yes |
| text-just-right | `TextJust(3);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A⏎Second line'` `EndText;` | text-just-left | png | yes |
| text-rot90 | `TextRotate(#90);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-rot270 | `TextRotate(#270);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-flip1 | `TextFlip(1);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-flip2 | `TextFlip(2);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| text-space3 | `TextSpace(3);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A⏎Second line'` `EndText;` | text-just-left | png | yes |
| text-space4 | `TextSpace(4);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A⏎Second line'` `EndText;` | text-just-left | png | yes |
| text-accents | `TextOrigin(-2",1/2");` `BeginText;` `'Ä é ñ ø ß ç π ° ™ £'` `EndText;` | text | png | yes |
| text-quote | `TextOrigin(-2",1/2");` `BeginText;` `'It''s 6'` `EndText;` | text | png | yes |
| text-long | `TextOrigin(-2",1/2");` `BeginText;` `'The quick brown fox jumps over the lazy dog. The quick brown fox jumps over the lazy dog. The quick brown fox jumps over the lazy dog. The quick brown fox jumps over the lazy dog. The quick brown fox jumps over the lazy dog. '` `EndText;` | text | png | yes |
| text-colour | `PenFore(0,0,65535);` `TextOrigin(-2",1/2");` `BeginText;` `'Text A'` `EndText;` | text | png | yes |
| two-rects | `Rect(-2",1",-1",0");` `Rect(1",1",2",0");` |  | png | yes |
| group | `BeginGroup;` `Rect(-2",1",-1",0");` `Rect(1",1",2",0");` `EndGroup;` | two-rects | png | yes |
| group-nested | `BeginGroup;` `Rect(-2",1",-1",0");` `BeginGroup;` `Rect(1",1",2",0");` `Oval(1",0",2",-1");` `EndGroup;` `EndGroup;` | group | png | yes |
| rect-named | `NameObject('PLATE');` `Rect(-2",1",2",-1");` | rect | png | yes |
| rect-class | `NameClass('PARTS');` `Rect(-2",1",2",-1");` | rect | png | yes |
| rect-class-hidden | `NameClass('PARTS');` `Rect(-2",1",2",-1");` `HideClass('PARTS');` — opens with nothing to be seen | rect-class | png | yes |
| rect-class-nofill | `NameClass('PARTS');` `FillPat(13);` `Rect(-2",1",2",-1");` `NFillClass('PARTS');` — opens without the hatch | rect-class | png | yes |
| two-classes | `NameClass('PARTS');` `Rect(-2",1",-1",0");` `NameClass('NOTES');` `Rect(1",1",2",0");` | two-rects | png | yes |
| classes-eight | `FillPat(13);` `NameClass('C1');` `Rect(-2.0",1",-1.75",-1");` `NameClass('C2');` `Rect(-1.5",1",-1.25",-1");` `NameClass('C3');` `Rect(-1.0",1",-0.75",-1");` `NameClass('C4');` `Rect(-0.5",1",-0.25",-1");` `NameClass('C5');` `Rect(0.0",1",0.25",-1");` `NameClass('C6');` `Rect(0.5",1",0.75",-1");` `NameClass('C7');` `Rect(1.0",1",1.25",-1");` `NameClass('C8');` `Rect(1.5",1",1.75",-1");` |  | png | yes |
| classes-eight-hidden25 | `FillPat(13);` `NameClass('C1');` `Rect(-2.0",1",-1.75",-1");` `NameClass('C2');` `Rect(-1.5",1",-1.25",-1");` `NameClass('C3');` `Rect(-1.0",1",-0.75",-1");` `NameClass('C4');` `Rect(-0.5",1",-0.25",-1");` `NameClass('C5');` `Rect(0.0",1",0.25",-1");` `NameClass('C6');` `Rect(0.5",1",0.75",-1");` `NameClass('C7');` `Rect(1.0",1",1.25",-1");` `NameClass('C8');` `Rect(1.5",1",1.75",-1");` `HideClass('C2');` `HideClass('C5');` | classes-eight | png | yes |
| classes-eight-hidden-all | `FillPat(13);` `NameClass('C1');` `Rect(-2.0",1",-1.75",-1");` `NameClass('C2');` `Rect(-1.5",1",-1.25",-1");` `NameClass('C3');` `Rect(-1.0",1",-0.75",-1");` `NameClass('C4');` `Rect(-0.5",1",-0.25",-1");` `NameClass('C5');` `Rect(0.0",1",0.25",-1");` `NameClass('C6');` `Rect(0.5",1",0.75",-1");` `NameClass('C7');` `Rect(1.0",1",1.25",-1");` `NameClass('C8');` `Rect(1.5",1",1.75",-1");` `HideClass('C1');` `HideClass('C2');` `HideClass('C3');` `HideClass('C4');` `HideClass('C5');` `HideClass('C6');` `HideClass('C7');` `HideClass('C8');` | classes-eight | png | yes |
| classes-eight-hidden1 | `FillPat(13);` `NameClass('C1');` `Rect(-2.0",1",-1.75",-1");` `NameClass('C2');` `Rect(-1.5",1",-1.25",-1");` `NameClass('C3');` `Rect(-1.0",1",-0.75",-1");` `NameClass('C4');` `Rect(-0.5",1",-0.25",-1");` `NameClass('C5');` `Rect(0.0",1",0.25",-1");` `NameClass('C6');` `Rect(0.5",1",0.75",-1");` `NameClass('C7');` `Rect(1.0",1",1.25",-1");` `NameClass('C8');` `Rect(1.5",1",1.75",-1");` `HideClass('C1');` | classes-eight | png | yes |
| classes-eight-nofill25 | `FillPat(13);` `NameClass('C1');` `Rect(-2.0",1",-1.75",-1");` `NameClass('C2');` `Rect(-1.5",1",-1.25",-1");` `NameClass('C3');` `Rect(-1.0",1",-0.75",-1");` `NameClass('C4');` `Rect(-0.5",1",-0.25",-1");` `NameClass('C5');` `Rect(0.0",1",0.25",-1");` `NameClass('C6');` `Rect(0.5",1",0.75",-1");` `NameClass('C7');` `Rect(1.0",1",1.25",-1");` `NameClass('C8');` `Rect(1.5",1",1.75",-1");` `NFillClass('C2');` `NFillClass('C5');` | classes-eight | png | yes |
| classes-eight-nofill-all | `FillPat(13);` `NameClass('C1');` `Rect(-2.0",1",-1.75",-1");` `NameClass('C2');` `Rect(-1.5",1",-1.25",-1");` `NameClass('C3');` `Rect(-1.0",1",-0.75",-1");` `NameClass('C4');` `Rect(-0.5",1",-0.25",-1");` `NameClass('C5');` `Rect(0.0",1",0.25",-1");` `NameClass('C6');` `Rect(0.5",1",0.75",-1");` `NameClass('C7');` `Rect(1.0",1",1.25",-1");` `NameClass('C8');` `Rect(1.5",1",1.75",-1");` `NFillClass('C1');` `NFillClass('C2');` `NFillClass('C3');` `NFillClass('C4');` `NFillClass('C5');` `NFillClass('C6');` `NFillClass('C7');` `NFillClass('C8');` | classes-eight | png | yes |
| classes-eight-dim-hidden | `FillPat(13);` `NameClass('C1');` `Rect(-2.0",1",-1.75",-1");` `NameClass('C2');` `Rect(-1.5",1",-1.25",-1");` `NameClass('C3');` `Rect(-1.0",1",-0.75",-1");` `NameClass('C4');` `Rect(-0.5",1",-0.25",-1");` `NameClass('C5');` `Rect(0.0",1",0.25",-1");` `NameClass('C6');` `Rect(0.5",1",0.75",-1");` `NameClass('C7');` `Rect(1.0",1",1.25",-1");` `NameClass('C8');` `Rect(1.5",1",1.75",-1");` `HideClass('Dimension');` | classes-eight | png | yes |
| rect-locked | `Rect(-2",1",2",-1");` `SelectAll;` `LckObjs;` | rect | png | yes |
| order | `FillPat(13);` `Rect(-2",1",1",-1");` `FillPat(5);` `Oval(-1",1",2",-1");` |  | png | yes |
| order-first-front | `NameObject('ONE');` `FillPat(13);` `Rect(-2",1",1",-1");` `FillPat(5);` `Oval(-1",1",2",-1");` `DSelectAll;` `SelectObj(Name:'ONE');` `MoveFront;` | order | png | yes |
| rect-moved | `Rect(-2",1",2",-1");` `SelectAll;` `MoveObjs(1",1/2",FALSE,FALSE);` | rect | png | yes |
| rect-rot90 | `Rect(-2",1",2",-1");` `SelectAll;` `Rotate(#90);` | rect | png | yes |
| rect-rot45 | `Rect(-2",1",2",-1");` `SelectAll;` `Rotate(#45);` | rect | png | yes |
| poly-fliphor | `Poly(` `-2",-1",` `0",1",` `2",-1",` `1",-1 1/2"` `);` `SelectAll;` `FlipHor;` | poly-open | png | yes |
| poly-flipver | `Poly(` `-2",-1",` `0",1",` `2",-1",` `1",-1 1/2"` `);` `SelectAll;` `FlipVer;` | poly-open | png | yes |
| rect-scaled | `Rect(-2",1",2",-1");` `SelectAll;` `Scale(1/2,2);` | rect | png | yes |
| rect-duplicated | `Rect(-2",1",2",-1");` `SelectAll;` `Duplicate(1/2",1/2");` | rect | png | yes |
| two-rects-one-deleted | `NameObject('ONE');` `Rect(-2",1",-1",0");` `Rect(1",1",2",0");` `DSelectAll;` `SelectObj(Name:'ONE');` `DeleteObjs;` | two-rects | png | yes |
| line-rot30 | `MoveTo(-2",-1");` `LineTo(2",1");` `SelectAll;` `Rotate(#30);` | line | png | yes |
| layers | `Layer('Untitled');` `SetScale(1);` `ShowLayer;` `Rect(-2",1",-1",0");` `Layer('PARTS');` `SetScale(1);` `ShowLayer;` `Rect(1",1",2",0");` | two-rects | png | yes |
| layers-hidden | `Layer('Untitled');` `SetScale(1);` `HideLayer;` `Rect(-2",1",-1",0");` `Layer('PARTS');` `SetScale(1);` `ShowLayer;` `Rect(1",1",2",0");` | layers | png | yes |
| layers-grey | `Layer('Untitled');` `SetScale(1);` `GrayLayer;` `Rect(-2",1",-1",0");` `Layer('PARTS');` `SetScale(1);` `ShowLayer;` `Rect(1",1",2",0");` | layers | png | yes |
| layers-scale2 | `Layer('Untitled');` `SetScale(1);` `ShowLayer;` `Rect(-2",1",-1",0");` `Layer('PARTS');` `SetScale(2);` `ShowLayer;` `Rect(1",1",2",0");` | layers | png | yes |
| two-layers-two-colours | `Layer('Untitled');` `SetScale(1);` `ShowLayer;` `Rect(-2",1",-1",0");` `Layer('PARTS');` `SetScale(1);` `ShowLayer;` `FillFore(65535,0,0);` `FillBack(65535,65535,0);` `PenFore(0,0,65535);` `PenBack(0,65535,0);` `Rect(1",1",2",0");` | layers | png | yes |
| layers-mode9 | `Layer('Untitled');` `SetScale(1);` `ShowLayer;` `Rect(-2",1",-1",0");` `Layer('PARTS');` `SetScale(1);` `ShowLayer;` `CopyMode(9);` `Rect(1",1",2",0");` | layers | png | yes |
| layers-three | `Layer('Untitled');` `SetScale(1);` `ShowLayer;` `Rect(-2",1",-1",0");` `Layer('PARTS');` `SetScale(1);` `ShowLayer;` `Rect(1",1",2",0");` `Layer('Empty one');` `SetScale(1);` `ShowLayer;` | layers | png | yes |
| scale-1to2 | `SetScale(2);` `Rect(-2",1",2",-1");` | rect | png | yes |
| scale-1to48 | `SetScale(48);` `Rect(-8',4',8',-4');` | scale-1to2 | png | yes |
| scale-2to1 | `SetScale(0.5);` `Rect(-2",1",2",-1");` | rect | png | yes |
| units-mm | `Units(2,100);` `Rect(-50.80mm,25.40mm,50.80mm,-25.40mm);` | rect | png | yes |
| units-type3 | `Units(3,100);` `Rect(-2",1",2",-1");` | rect | png | yes |
| units-type4 | `Units(4,100);` `Rect(-2",1",2",-1");` | rect | png | yes |
| units-type5 | `Units(5,100);` `Rect(-2",1",2",-1");` | rect | png | yes |
| units-1-64 | `Units(1,64);` `Rect(-2",1",2",-1");` | rect | png | yes |
| origin-moved | `SetOrigin(-1",-1/2");` `Rect(-2",1",2",-1");` | rect | png | yes |
| page-2x3 | `DrwSize(2,3);` `Rect(-2",1",2",-1");` | rect | png | yes |
| grid-1in | `GridLines(1");` `PenGrid(1/8");` `DoubLines(1/2");` `Rect(-2",1",2",-1");` | rect | png | yes |
| snap-off | `Snap(FALSE,FALSE,FALSE);` `Rect(-2",1",2",-1");` | rect | png | yes |
| symbol-only-defined | `BeginSym('BOLT');` `BeginGroup;` `Rect(-1/2",1/4",1/2",-1/4");` `MoveTo(-1/2",0");` `LineTo(1",0");` `EndGroup;` `EndSym;` | empty | png | yes |
| symbol | `BeginSym('BOLT');` `BeginGroup;` `Rect(-1/2",1/4",1/2",-1/4");` `MoveTo(-1/2",0");` `LineTo(1",0");` `EndGroup;` `EndSym;` `Symbol('BOLT',0",0",#0° 0' 0");` | symbol-only-defined | png | yes |
| symbol-twice | `BeginSym('BOLT');` `BeginGroup;` `Rect(-1/2",1/4",1/2",-1/4");` `MoveTo(-1/2",0");` `LineTo(1",0");` `EndGroup;` `EndSym;` `Symbol('BOLT',-1 1/2",0",#0° 0' 0");` `Symbol('BOLT',1 1/2",1",#0° 0' 0");` | symbol | png | yes |
| symbol-rot30 | `BeginSym('BOLT');` `BeginGroup;` `Rect(-1/2",1/4",1/2",-1/4");` `MoveTo(-1/2",0");` `LineTo(1",0");` `EndGroup;` `EndSym;` `Symbol('BOLT',0",0",#30° 0' 0");` | symbol | png | yes |
| symbol-rot90 | `BeginSym('BOLT');` `BeginGroup;` `Rect(-1/2",1/4",1/2",-1/4");` `MoveTo(-1/2",0");` `LineTo(1",0");` `EndGroup;` `EndSym;` `Symbol('BOLT',0",0",#90° 0' 0");` | symbol | png | yes |
| symbol-one-rect | `BeginSym('PLAIN');` `Rect(-1/2",1/4",1/2",-1/4");` `EndSym;` `Symbol('PLAIN',0",0",#0° 0' 0");` | symbol | png | yes |
| symbol-folder | `NameObject('FIXINGS');` `BeginFolder;` `BeginSym('BOLT');` `BeginGroup;` `Rect(-1/2",1/4",1/2",-1/4");` `MoveTo(-1/2",0");` `LineTo(1",0");` `EndGroup;` `EndSym;` `EndFolder;` `Symbol('BOLT',0",0",#0° 0' 0");` | symbol | png | yes |
| symbol-nested | `BeginSym('BOLT');` `BeginGroup;` `Rect(-1/2",1/4",1/2",-1/4");` `MoveTo(-1/2",0");` `LineTo(1",0");` `EndGroup;` `EndSym;` `BeginSym('PAIR');` `BeginGroup;` `Symbol('BOLT',-1",0",#0° 0' 0");` `Symbol('BOLT',1",0",#90° 0' 0");` `EndGroup;` `EndSym;` `Symbol('PAIR',0",0",#0° 0' 0");` | symbol | png | yes |
| symbol-fliphor | `BeginSym('BOLT');` `BeginGroup;` `Rect(-1/2",1/4",1/2",-1/4");` `MoveTo(-1/2",0");` `LineTo(1",0");` `EndGroup;` `EndSym;` `Symbol('BOLT',0",0",#0° 0' 0");` `SelectAll;` `FlipHor;` | symbol | png | yes |
| extrude | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` | empty | png | yes |
| extrude-from1to3 | `BeginXtrd(1",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` | extrude | png | yes |
| extrude-oval | `BeginXtrd(0",3");` `Oval(-1",1",1",-1");` `EndXtrd;` | extrude | png | yes |
| extrude-poly | `BeginXtrd(0",3");` `ClosePoly;` `Poly(` `-2",-1",` `0",1",` `2",-1",` `1",-1 1/2"` `);` `EndXtrd;` | extrude | png | yes |
| extrude-two-shapes | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `FillPat(0);` `Oval(-1/4",1/4",1/4",-1/4");` `EndXtrd;` | extrude | png | yes |
| extrude-rot-x30 | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `Rotate3D(#30° 0' 0",#0° 0' 0",#0° 0' 0");` `Move3D(0',0',0');` | extrude | png | yes |
| extrude-rot-y30 | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `Rotate3D(#0° 0' 0",#30° 0' 0",#0° 0' 0");` `Move3D(0',0',0');` | extrude | png | yes |
| extrude-rot-z30 | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `Rotate3D(#0° 0' 0",#0° 0' 0",#30° 0' 0");` `Move3D(0',0',0');` | extrude | png | yes |
| extrude-rot-x30-y45-z10 | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `Rotate3D(#30° 0' 0",#45° 0' 0",#10° 0' 0");` `Move3D(0',0',0');` | extrude-rot-x30 | png | yes |
| extrude-moved | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `Rotate3D(#0° 0' 0",#0° 0' 0",#0° 0' 0");` `Move3D(1/2",1/4",2");` | extrude | png | yes |
| multi-extrude | `BeginMXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `Rect(-1/2",1/4",1/2",-1/4");` `EndMXtrd;` — **the program can't open its own file** ("Log Eof Reached during Read"); the file has no profile records, only the wire frame | extrude | png | **no** |
| sweep | `BeginSweep(#0° 0' 0",#360° 0' 0",#10° 0' 0",0");` `Rect(0",2",1",0");` `EndSweep;` | empty | png | yes |
| sweep-90 | `BeginSweep(#0° 0' 0",#90° 0' 0",#10° 0' 0",0");` `Rect(0",2",1",0");` `EndSweep;` | sweep | png | yes |
| sweep-start45-90 | `BeginSweep(#45° 0' 0",#90° 0' 0",#10° 0' 0",0");` `Rect(0",2",1",0");` `EndSweep;` | sweep-90 | png | yes |
| sweep-seg30 | `BeginSweep(#0° 0' 0",#360° 0' 0",#30° 0' 0",0");` `Rect(0",2",1",0");` `EndSweep;` | sweep | png | yes |
| sweep-seg90 | `BeginSweep(#0° 0' 0",#360° 0' 0",#90° 0' 0",0");` `Rect(0",2",1",0");` `EndSweep;` | sweep | png | yes |
| sweep-pitch1 | `BeginSweep(#0° 0' 0",#720° 0' 0",#30° 0' 0",1");` `Rect(0",2",1",0");` `EndSweep;` | sweep-seg30 | png | yes |
| sweep-triangle-seg90 | `BeginSweep(#0° 0' 0",#360° 0' 0",#90° 0' 0",0");` `ClosePoly;` `Poly(` `0",0",` `1",0",` `0",2"` `);` `EndSweep;` | sweep-seg90 | png | yes |
| sweep-line-seg90 | `BeginSweep(#0° 0' 0",#360° 0' 0",#90° 0' 0",0");` `MoveTo(1",0");` `LineTo(1/2",2");` `EndSweep;` | sweep-seg90 | png | yes |
| sweep-oval-seg90 | `BeginSweep(#0° 0' 0",#360° 0' 0",#90° 0' 0",0");` `Oval(0",1",1",0");` `EndSweep;` | sweep-seg90 | png | yes |
| sweep-seg90-rot30 | `BeginSweep(#0° 0' 0",#360° 0' 0",#90° 0' 0",0");` `Rect(0",2",1",0");` `EndSweep;` `Rotate3D(#30° 0' 0",#0° 0' 0",#0° 0' 0");` `Move3D(0',0',0');` | sweep-seg90 | png | yes |
| mesh-from-extrude | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `SelectAll;` `DoMenu(MCon2Mesh,NoKey);` | extrude | png | yes |
| mesh-from-sweep-seg90 | `BeginSweep(#0° 0' 0",#360° 0' 0",#90° 0' 0",0");` `Rect(0",2",1",0");` `EndSweep;` `SelectAll;` `DoMenu(MCon2Mesh,NoKey);` | sweep-seg90 | png | yes |
| poly3d | `Poly3D(` `-1",-1",0",` `1",-1",0",` `1",1",1",` `-1",1",2"` `);` |  | png | yes |
| poly3d-from-extrude | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `SelectAll;` `DoMenu(MCon23D,NoKey);` | extrude | png | yes |
| extrude-view-front | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `DoMenu(MFrntView,NoKey);` | extrude | png | yes |
| extrude-view-left | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `DoMenu(MLeftView,NoKey);` | extrude | png | yes |
| extrude-view-right | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `DoMenu(MRightView,NoKey);` | extrude | png | yes |
| extrude-view-back | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `DoMenu(MBackView,NoKey);` | extrude | png | yes |
| extrude-view-bottom | `BeginXtrd(0",3");` `Rect(-1",1/2",1",-1/2");` `EndXtrd;` `DoMenu(MBotView,NoKey);` | extrude | png | yes |
| sheet-empty | `SprdSheet(-2",1",3,2);` | empty | png | yes |
| sheet-number | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` | sheet-empty | png | yes |
| sheet-numbers | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'-1.5');` `LoadCell(2,1,'0');` `LoadCell(3,1,'1234567.891');` `LoadCell(1,2,'0.001');` `LoadCell(2,2,'1e10');` |  | png | yes |
| sheet-text | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'Bolts');` `LoadCell(2,1,'Nuts');` | sheet-number | png | yes |
| sheet-f-const | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=5');` | sheet-f-ref-a1 | png | yes |
| sheet-f-const-real | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=2.5');` | sheet-f-ref-a1 | png | yes |
| sheet-f-ref-a1 | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1');` | sheet-number | png | yes |
| sheet-f-ref-a2 | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A2');` | sheet-f-ref-a1 | png | yes |
| sheet-f-ref-b1 | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=B1');` | sheet-f-ref-a1 | png | yes |
| sheet-f-add | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1+A2');` | sheet-f-ref-a1 | png | yes |
| sheet-f-sub | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1-A2');` | sheet-f-ref-a1 | png | yes |
| sheet-f-mul | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1*A2');` | sheet-f-ref-a1 | png | yes |
| sheet-f-div | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1/A2');` | sheet-f-ref-a1 | png | yes |
| sheet-f-pow | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1^2');` | sheet-f-ref-a1 | png | yes |
| sheet-f-neg | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=-A1');` | sheet-f-ref-a1 | png | yes |
| sheet-f-brackets | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=(A1+A2)*3');` | sheet-f-ref-a1 | png | yes |
| sheet-f-order | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1+A2*3');` | sheet-f-ref-a1 | png | yes |
| sheet-f-sin | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=SIN(A1)');` | sheet-f-ref-a1 | png | yes |
| sheet-f-sqrt | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=SQRT(A1)');` | sheet-f-ref-a1 | png | yes |
| sheet-f-round | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=ROUND(A1)');` | sheet-f-ref-a1 | png | yes |
| sheet-f-sum | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=SUM(A1..A2)');` | sheet-f-ref-a1 | png | yes |
| sheet-f-sum-colon | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=SUM(A1:A2)');` | sheet-f-ref-a1 | png | yes |
| sheet-f-bad | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1+');` | sheet-f-ref-a1 | png | yes |
| sheet-f-count | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=COUNT(Object:''Selected'')');` | sheet-f-ref-a1 | png | yes |
| sheet-f-count-type | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=COUNT(Object:''Rect'')');` | sheet-f-ref-a1 | png | yes |
| sheet-f-area-class | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=AREA(Class:''None'')');` | sheet-f-ref-a1 | png | yes |
| sheet-f-count-named | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=COUNT(Name:''PLATE'')');` | sheet-f-ref-a1 | png | yes |
| sheet-f-greater | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1>A2');` | sheet-f-ref-a1 | png | yes |
| sheet-f-and | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=(A1>5)AND(A2>5)');` | sheet-f-ref-a1 | png | yes |
| sheet-f-if | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=IF(A1>A2,1,2)');` | sheet-f-ref-a1 | png | yes |
| sheet-f-string | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=''abc''');` | sheet-f-ref-a1 | png | yes |
| sheet-f-add-closed | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1+A2');` `DoMenu(MCloseSprd,NoKey);` | sheet-f-add | png | yes |
| sheet-f-many | `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` `LoadCell(2,1,'20');` `LoadCell(3,1,'=A1+A2');` `LoadCell(1,2,'=A1*2');` `LoadCell(2,2,'=B1-A2');` `LoadCell(3,2,'=A3/B1');` |  | png | yes |
| sheet-f-maths | `SprdSheet(-2",2",18,2);` `LoadCell(1,2,'0.5');` `LoadCell(2,2,'3');` `LoadCell(1,1,'=sin(B1)');` `LoadCell(2,1,'=cos(B1)');` `LoadCell(3,1,'=tan(B1)');` `LoadCell(4,1,'=asin(B1)');` `LoadCell(5,1,'=acos(B1)');` `LoadCell(6,1,'=atan(B1)');` `LoadCell(7,1,'=log(B1)');` `LoadCell(8,1,'=ln(B1)');` `LoadCell(9,1,'=exp(B1)');` `LoadCell(10,1,'=sqrt(B1)');` `LoadCell(11,1,'=int(B1)');` `LoadCell(12,1,'=round(B1)');` `LoadCell(13,1,'=deg2rad(B1)');` `LoadCell(14,1,'=rad2deg(B1)');` `LoadCell(15,1,'=min(B1,B2)');` `LoadCell(16,1,'=max(B1,B2)');` `LoadCell(17,1,'=sum(B1,B2)');` `LoadCell(18,1,'=average(B1,B2)');` |  | png | yes |
| sheet-f-operators | `SprdSheet(-2",2",22,2);` `LoadCell(1,2,'7');` `LoadCell(2,2,'3');` `LoadCell(1,1,'=B1+B2');` `LoadCell(2,1,'=B1-B2');` `LoadCell(3,1,'=B1*B2');` `LoadCell(4,1,'=B1/B2');` `LoadCell(5,1,'=B1^B2');` `LoadCell(6,1,'=B1**B2');` `LoadCell(7,1,'=B1 mod B2');` `LoadCell(8,1,'=B1 div B2');` `LoadCell(9,1,'=B1=B2');` `LoadCell(10,1,'=B1<>B2');` `LoadCell(11,1,'=B1<B2');` `LoadCell(12,1,'=B1>B2');` `LoadCell(13,1,'=B1<=B2');` `LoadCell(14,1,'=B1>=B2');` `LoadCell(15,1,'=true');` `LoadCell(16,1,'=false');` `LoadCell(17,1,'=pi');` `LoadCell(18,1,'=not(B1=B2)');` `LoadCell(19,1,'=(B1=7) or (B2=7)');` `LoadCell(20,1,'=(B1=7) \| (B2=7)');` `LoadCell(21,1,'=(B1=7) & (B2=7)');` `LoadCell(22,1,'=(B1=7) and (B2=7)');` |  | png | yes |
| sheet-f-objects | `NameObject('PLATE');` `Rect(0",-1",2",-2");` `SprdSheet(-2",2",16,1);` `LoadCell(1,1,'=count(name:''PLATE'')');` `LoadCell(2,1,'=area(name:''PLATE'')');` `LoadCell(3,1,'=perim(name:''PLATE'')');` `LoadCell(4,1,'=length(name:''PLATE'')');` `LoadCell(5,1,'=width(name:''PLATE'')');` `LoadCell(6,1,'=height(name:''PLATE'')');` `LoadCell(7,1,'=angle(name:''PLATE'')');` `LoadCell(8,1,'=xcenter(name:''PLATE'')');` `LoadCell(9,1,'=ycenter(name:''PLATE'')');` `LoadCell(10,1,'=topbound(name:''PLATE'')');` `LoadCell(11,1,'=botbound(name:''PLATE'')');` `LoadCell(12,1,'=leftbound(name:''PLATE'')');` `LoadCell(13,1,'=rightbound(name:''PLATE'')');` `LoadCell(14,1,'=depth(name:''PLATE'')');` `LoadCell(15,1,'=volume(name:''PLATE'')');` `LoadCell(16,1,'=srfcarea(name:''PLATE'')');` |  | png | yes |
| sheet-f-criteria | `NameClass('PARTS');` `Rect(0",-1",2",-2");` `NameClass('None');` `SprdSheet(-2",2",11,1);` `LoadCell(1,1,'=count(class:''PARTS'')');` `LoadCell(2,1,'=count(name:''X'')');` `LoadCell(3,1,'=count(kind:''Rect'')');` `LoadCell(4,1,'=count(object:''Rect'')');` `LoadCell(5,1,'=count(layerName:''Untitled'')');` `LoadCell(6,1,'=count(fPattern:1)');` `LoadCell(7,1,'=count(lineWeight:1)');` `LoadCell(8,1,'=count(lineStyle:2)');` `LoadCell(9,1,'=count(foreColor:0)');` `LoadCell(10,1,'=count(symName:''BOLT'')');` `LoadCell(11,1,'=count(class:''PARTS''.kind:''Rect'')');` |  | png | yes |
| sheet-number-dec2 | `SprdSheet(-2",1",3,2);` `SprdFormat(1,2,'','');` `LoadCell(1,1,'1234.5');` | sheet-number | png | yes |
| sheet-number-comma | `SprdSheet(-2",1",3,2);` `SprdFormat(2,2,'','');` `LoadCell(1,1,'1234.5');` | sheet-number | png | yes |
| sheet-number-sci | `SprdSheet(-2",1",3,2);` `SprdFormat(3,2,'','');` `LoadCell(1,1,'1234.5');` | sheet-number | png | yes |
| sheet-number-frac | `SprdSheet(-2",1",3,2);` `SprdFormat(4,8,'','');` `LoadCell(1,1,'1234.5');` | sheet-number | png | yes |
| sheet-number-header | `SprdSheet(-2",1",3,2);` `SprdFormat(1,2,'$','ea');` `LoadCell(1,1,'1234.5');` | sheet-number | png | yes |
| sheet-number-align1 | `SprdSheet(-2",1",3,2);` `SprdAlign(1);` `LoadCell(1,1,'10');` | sheet-number | png | yes |
| sheet-number-align2 | `SprdSheet(-2",1",3,2);` `SprdAlign(2);` `LoadCell(1,1,'10');` | sheet-number | png | yes |
| sheet-number-align3 | `SprdSheet(-2",1",3,2);` `SprdAlign(3);` `LoadCell(1,1,'10');` | sheet-number | png | yes |
| sheet-number-border-top | `SprdSheet(-2",1",3,2);` `SprdBorder(TRUE,FALSE,FALSE,FALSE);` `LoadCell(1,1,'10');` | sheet-number | png | yes |
| sheet-number-border-left | `SprdSheet(-2",1",3,2);` `SprdBorder(FALSE,TRUE,FALSE,FALSE);` `LoadCell(1,1,'10');` | sheet-number | png | yes |
| sheet-number-border-bottom | `SprdSheet(-2",1",3,2);` `SprdBorder(FALSE,FALSE,TRUE,FALSE);` `LoadCell(1,1,'10');` | sheet-number | png | yes |
| sheet-number-border-right | `SprdSheet(-2",1",3,2);` `SprdBorder(FALSE,FALSE,FALSE,TRUE);` `LoadCell(1,1,'10');` | sheet-number | png | yes |
| sheet-number-wide | `SprdSheet(-2",1",3,2);` `SprdWidth(20);` `LoadCell(1,1,'10');` | sheet-number | png | yes |
| sheet-number-bold | `SprdSheet(-2",1",3,2);` `TextFace([Bold]);` `LoadCell(1,1,'10');` | sheet-number | png | yes |
| sheet-number-size18 | `TextSize(18);` `SprdSheet(-2",1",3,2);` `LoadCell(1,1,'10');` | sheet-number | png | yes |
| dim-h | `Rect(-2",1",2",-1");` horizontal dimension, reads 4" | rect | png | yes |
| dim-v | `Rect(-2",1",2",-1");` vertical dimension, reads 2" | dim-h | png | yes |
| dim-diagonal | `MoveTo(-2",-1");` `LineTo(2",1");` diagonal dimension parallel to the line; it was placed freely and reads 3 5/16", not the length of the line | line | png | yes |
| dim-angular | `MoveTo(0",0");` `LineTo(2",0");` `MoveTo(0",0");` `LineTo(1 1/2",1 1/2");` angular dimension, reads 45° |  | png | yes |
| dim-h-mm | `Units(2,100);` `Rect(-50mm,25mm,50mm,-25mm);` horizontal dimension, reads 100.00mm | dim-h | png | yes |
| quarter-arc | quarter arc from the tool's dialog: 2" high, 4" wide, top left corner at -2",1"; quadrant 1 (top right) |  | png | yes |
| quarter-arc-rot90 | the same turned 90° to the left; quadrant 2 (top left) | quarter-arc | png | yes |
| pict-as-objects | `rect-all-colours-export.pict` brought in with Import > PICT: a rectangle, x 2" to 6", y -4" to -6" (off the first screen) | rect-all-colours | png | yes |
| pict-as-picture | the same file brought in with Import > PICT as Picture: one picture object | pict-as-objects | png | yes |
| view-saved | `Rect(-2",1",2",-1");` and Page > Save View, name `VIEW1` | rect | png | yes |
| symbol-to-group | `BeginSym('BOLT');` `BeginGroup;` `Rect(-1/2",1/4",1/2",-1/4");` `MoveTo(-1/2",0");` `LineTo(1",0");` `EndGroup;` `EndSym;` `Symbol('BOLT',0",0",#0° 0' 0");` `DoMenu(MSym2Group,NoKey);` | symbol | png | yes |
| rect-to-lines | `Rect(-2",1",2",-1");` `DoMenu(MCnvrtLine,NoKey);` | rect | png | yes |
| oval-to-polygon | `Oval(-1",1",1",-1");` `DoMenu(MCnvrtPoly,NoKey);` | oval | png | yes |
| rects-added | `Rect(-2",1",1",-1");` `Rect(-1",1/2",2",-1 1/2");` `DoMenu(MAddSurf,NoKey);` |  | png | yes |
| mixed | `BeginSym('HOLE');` `Oval(-1/8",1/8",1/8",-1/8");` `EndSym;` `Layer('PLAN');` `SetScale(1);` `ShowLayer;` `FillPat(13);` `FillFore(0,0,65535);` `Rect(-2",1",2",-1");` `FillPat(1);` `RRect(-1",1/2",1",-1/2",1/4",1/4");` `Symbol('HOLE',-1 1/2",1/2",#0° 0' 0");` `Symbol('HOLE',1 1/2",-1/2",#0° 0' 0");` `Arc(-1/2",1/2",1/2",-1/2",#0° 0' 0",#180° 0' 0");` `BeginGroup;` `MoveTo(-2",0");` `LineTo(2",0");` `MoveTo(0",-1");` `LineTo(0",1");` `EndGroup;` `Layer('NOTES');` `SetScale(1);` `ShowLayer;` `NameClass('NOTES');` `TextSize(14);` `TextOrigin(-1",-1 1/4");` `BeginText;` `'Cover plate'` `EndText;` `BeginXtrd(0",1");` `Rect(2 1/2",1",3",0");` `EndXtrd;` `SprdSheet(-3",-1 3/4",2,2);` `LoadCell(1,1,'2');` `LoadCell(2,1,'=A1*2');` — opens with the first layer active; the worksheet and the text are drawn as empty boxes in the layer behind |  | png | yes |
| many-400 | 20 × 20 squares and ovals by turns, 0.15" wide, 0.25" apart, the first at -2.5",-2.3" |  | png | yes |

## Not here, and why
- Import > MiniCad 3D (a text format of points and polygons): only read by the program, never written.
- Units types 0 and 1 (`Units(0,…)`, `Units(1,100)`): the program refuses them; an empty text object can't be made either.
- Cell ranges in formulas (`A1..A2`, `A1:A2`), `IF` and text results: the program answers with an error in the cell. `sheet-f-sum`, `-sum-colon`, `-if`, `-string` and `-bad` keep those errors; `sheet-f-maths` has the form that works, `sum(B1,B2)`.
- Freehand lines, symbols with text fields, walls and double lines: freehand is in the older set beside this one (`free.mcd`); the others weren't made.
- Drawings with print settings: the resource fork holds only the fill patterns.
