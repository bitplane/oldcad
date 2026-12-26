# ST CAD 1.2 by Yaron Kidron: test drawings

These were all drawn for these tests, in ST CAD 1.2 (Atari ST, 1980s) in an emulator, with the free EmuTOS in place of Atari's system. It isn't the program of `st-cad`, which is ST-CAD 1.63, a German one. The program saved every file itself. Only the names were changed, to small letters.

- `*.cad`: the drawings, as plain text with CR LF. There are no paths, names of people or dates in them.
- `screen/NAME.png`: the program's screen when the drawing was finished.
- `screen/NAME-opened.png`: the screen after a restart and LOAD.

**The two pictures differ on purpose.** The program opens its own round shapes in the wrong size, forgets styles, and doesn't show points any more.

After a restart every file was opened and saved again. Each came out the same, plus one more empty record at the end, which the program adds each time.

Units are dots of the screen. 0,0 is the top left corner, X goes right and Y goes down. The screen has 640 x 400 dots, for `medium` 640 x 200.

## Contents

| File | Objects, in this order |
|---|---|
| `empty` | none |
| `kinds` | line 40,330 to 140,360. KLINE from there to 170,320. Frame 220,310 to 300,365. Circle at 100,100, radius 40. Oval at 300,120, 60 across and 30 up. Arc at 120,250, 50 across and 40 up, upper half. Point 420,250. Text `Oak 45 mm` at 460,300 |
| `plain` | line 40,60 to 240,90. Frame 300,60 to 420,130. Arc at 120,250, 60 across and 30 up, 0 to 180 degrees. Text `Ash` at 300,250 |
| `styled` | the same, drawn with dash and dot, filled with pattern 11, the arc from 30 to 210 degrees and the text in italics. **The file is the same as `plain`, byte for byte**, as none of that is saved |
| `before` | lines 40,60 to 240,90 and 40,100 to 240,130. Frame 300,60 to 420,130 |
| `undone` | the same after one UNDO, so only the two lines. The frame is still in the file as the last record |
| `leftward` | circle at 150,150, radius 50, with the second click to the left. Oval at 300,200, 60 across and 50 up, with the second click to the left and above. Frame from 300,330 back to 200,260 |
| `medium` | drawn on the medium screen: line 340,60 to 540,89. Circle at 100,119, radius 40. Oval at 300,119, 40 across and 20 up. Text `Medium` at 400,159 |
| `nestbox` | cuts for a nesting box on one board, 4 dots to a centimetre, and its front and side at 8 dots to a centimetre: 4 frames, 8 lines, 3 KLINEs, 9 texts |

## Notes on the format

Each record is six lines: kind, x1, y1, text, x2, y2.

| Kind | What | x2, y2 |
|---|---|---|
| `L` | line | second point |
| `K` | line on from the last one, which **ends** at x1, y1 | where it starts |
| `F` | frame | opposite corner, in any order |
| `C` | circle, middle at x1, y1 | radius, and a y that means nothing |
| `O` | oval | radius across, radius up |
| `A` | arc, half an ellipse unless other angles were set. They aren't saved | radius across, radius up |
| `P` | point | left over from an earlier object |
| `X` | text of up to 10 characters, starting at x1, y1 on its base line | left over |
| zero byte | empty record | 0, 0 |

Things that are easy to get wrong:

- The last record isn't part of the drawing. Mostly it's empty, but after UNDO it is the object that was taken back.
- An empty record isn't an end mark. There can be some in the middle.
- x2, y2 of round shapes are radii. The program itself reads them as a second point when it opens a file, which is its mistake.
- The file doesn't say which screen it was drawn on. On the medium one a dot is about twice as high as it is wide.
