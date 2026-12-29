# ST CAD 1.2 by Yaron Kidron: more test drawings (one thing each, and pairs)

These add to the nine in `../../testdata/`. All were drawn for these tests in ST CAD 1.2 (Atari ST
shareware by Yaron Kidron) in Hatari 2.6.1 with the free EmuTOS 1.4, and saved by the program.
Only the names were changed, to small letters. No sample of the program's was copied (we know of
none). The program writes one format, `.CAD`: plain text, six lines a record, CR LF.

- `screen/NAME.png`: the screen when the drawing was finished, just before `SAVE`.
- `screen/NAME-opened.png`: the screen after a restart and `LOAD`.

The two can differ on purpose: round shapes come back in the wrong size, styles aren't saved and
points aren't drawn again. The mouse pointer can leave a gap or a short stub in a picture
(`reset1`, `undo2`, `kreset`, `midempty`). The file is what counts.

Every file was opened after a restart and saved again. All came out the same plus one empty
record, except `zero`, which the program can't open.

Positions are screen dots, 0,0 top left, y down. High resolution unless said otherwise.
"+ end" is the empty last record that the program normally writes.

## One kind each, and pairs

| File | Records | Pair, and what differs |
|---|---|---|
| `line1` | line 100,100 to 200,100; + end | the base |
| `line2` | line 100,100 to 200,200; + end | `line1`: y2 |
| `linerev` | line 200,100 to 100,100; + end | `line1`: order of the clicks |
| `corners` | line 0,0 to 639,399; + end | the extremes of the high screen |
| `frame1` | frame 100,100 to 200,200; + end | |
| `framerev` | frame 200,200 to 100,100; + end | `frame1`: order of the clicks |
| `circ40` | circle, middle 200,200, radius 40 (second click 240,200); + end | |
| `circ80` | the same, radius 80 | `circ40`: radius |
| `circy` | the same as `circ40`, second click 240,300 | `circ40`: only y2 |
| `circ0` | circle, middle 100,200, radius 0 (both clicks on the middle); + end | opens as radius 100 |
| `oval1` | oval, middle 200,200, 100 across, 50 up; + end | |
| `arc1` | arc, the same numbers, 0 to 180 degrees; + end | `oval1`: line 1 only |
| `arcq` | the same after `SET ARC` 0, 900 | **same bytes as `arc1`** |
| `point0` | point 300,200, nothing before it: x2,y2 = 0,0; + end | |
| `pointl` | line 100,100 to 200,100; point 300,200: x2,y2 = 200,100; + end | `point0`: x2,y2 of the point |
| `zero` | line 100,100 to 100,100; frame 200,100 to 200,100; circle at 300,100, radius 0; + end | **ends the program when loaded** ("Value out of range") |

## KLINE (line on from the last one)

x1,y1 is where it ends and x2,y2 where it starts.

| File | How it was made | The `K` record(s) |
|---|---|---|
| `kfirst` | `KLINE` 200,100 as the first thing | from 0,0 |
| `kchain` | line 100,100 to 200,100, then `KLINE` 200,200 and 100,200 | from 200,100, then from 200,200 |
| `kframe` | the line, a frame 300,100 to 400,200, `KLINE` 200,200 | from 200,100: the frame doesn't count |
| `kundo` | the line, a line 100,200 to 200,200, `UNDO`, `KLINE` 300,300 | **from 200,200, the end of the line that was taken back** |
| `kreset` | the line, `RESET`, `KLINE` 300,300 | **from 200,100, a line that isn't in the file** |
| `kload` | `LOAD line1`, `KLINE` 300,300 | from 200,100. The file is line, empty, K, + end |

## Text

All at 300,200, the text `ABC` unless said otherwise. `TEXT STYLE` was given before each.

| File | What | Pair |
|---|---|---|
| `text0` | `ABC`, nothing before it: x2,y2 = 0,0 | |
| `textl` | line 100,100 to 200,100 first: x2,y2 = 200,100 | `text0` |
| `textbold` | `ABC` in text style 2, bold | **same bytes as `text0`** |
| `text10` | `ABCDEFGHIJ`, the longest that can be typed | |
| `textsp` | two spaces, `a`, two spaces, `b`, one space | spaces are all kept |
| `textnone` | Return without typing: an empty text | |
| `textum` | `äöü ÄÖÜ §`, typed with EmuTOS's German keyboard. Bytes `84 94 81 20 8E 99 9A 20 DD`, the Atari ST's character set | |

## Settings that aren't saved

Each is **byte for byte** the same as its base, though the screen differs.

| File | Setting | Base |
|---|---|---|
| `lstyle` | `LINE STYLE` 3 | `line1` |
| `mode3` | `MODE` 3 | `line1` |
| `freehand` | `SET GRID` 40, `GRID`, a `FREE` stroke | `line1` |
| `frsolid` | `PAINT STYLE` 1, `PAINT ON` | `frame1` |

## The last record, and empty records

| File | How it was made | Records | Objects meant |
|---|---|---|---|
| `undo1` | `line1`'s line, `UNDO` | the line, alone | 0 |
| `undo2` | two lines, `UNDO` twice | the first line, alone (**same bytes as `undo1`**) | 0 |
| `reset1` | the line, `RESET` | the old first line, alone (**same bytes**) | 0 |
| `undonew` | two lines, `UNDO`, frame 300,100 to 400,200 | line, frame, + end | 2 |
| `clearl` | line, `CLEAR`, frame, `REDRAW` | line, frame, + end | 2 |
| `again` | `LOAD line1`, `SAVE` | line, empty, empty | 1 |
| `midempty` | `LOAD line1`, line 100,200 to 200,200 | line, **empty in the middle**, line, + end | 2 |
| `loadover` | lines at y = 300, 320, 340 (x 300 to 400), `LOAD line1` | line, empty, **the line at y = 340 of the drawing that was thrown away** | 1 |

## The three screens

The same two objects drawn on each: line 100,60 to 200,60 and a circle, middle 100,100, radius 40,
+ end. **All three files are the same, byte for byte.**

| File | Screen |
|---|---|
| `scrhi` | high, 640 x 400 |
| `scrmed` | medium, 640 x 200, "Medium" clicked at the start |
| `scrlo` | low, 320 x 200, "High" clicked at the start (the box offers only High and Medium) |

The pictures are the emulator's window of 640 x 400, so low and medium are shown doubled.
