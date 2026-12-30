# Knitwear Designer test files (made in the program, BBC Micro, b-em)

`*.pattern` is the program's own file (DFS F.PATTERN, load and exec 0), copied off the disc. `*.svg` is our reader's drawing of it (all three
pieces), not the program's. `reopened.png` shows each opened again with Edit Pattern after a restart (back piece only; tall necks run off the
top of the view), in the order: raglan100, raglan101, raglan_inch / square100, drop100, free100.

Common inputs unless said: centimetres, 3 stitches and 4 rows per cm, chest 100, rib 6, underarm 40, neck length 62, front neckline lowered
with "/" nine times, wrist to shoulder 70.

| File | What is in it |
|---|---|
| raglan100.pattern | Raglan, the common inputs |
| raglan101.pattern | the same, chest 101 |
| square100.pattern | Square Jumper, the common inputs |
| drop100.pattern | Drop Shoulder, the common inputs |
| raglan_inch.pattern | Raglan in inches: 7 stitches, 10 rows per inch; chest 40, rib 2, underarm 16, neck 25, neckline "/" nine times, wrist 28 |
| free100.pattern | Freehand, cm, 3 and 4, mirrored; points placed by holding arrow keys, front edited with one inserted point. The back's last point lies 1 cm past the centre line, and the sleeve's base width is 11 cm |
| raglan100-printout.prn | printer bytes (Epson codes) from a run with the inputs of raglan100 and printouts on. 16384 bytes exactly: probably cut off when the emulator was stopped |
| raglan100-front-in-program.png | the front as the program showed it while making raglan100 |

## The film's drawing: raglan-42in

Raglan, inches, 5 stitches and 7 rows per inch, chest 42, rib 3, to underarm 16, to neck 25, front neckline 18 rows down
(2.57 in), wrist to shoulder 29. The knitter is the made-up narrator of `film/`.

| File | What is in it |
|---|---|
| raglan-42in.pattern | the program's own file (DFS F.PATTERN), copied off the disc of the filmed session |
| raglan-42in.svg | our reader's drawing of it, all three pieces |
| raglan-42in-printout.prn | the printed knitting instructions, printer bytes with Epson codes, complete. From a second run with the same inputs and printouts on; its PATTERN is byte for byte the filmed one |
| raglan-42in-reopened.png | the program's screen with the back read again by Edit Pattern |

`raglan100-printout.prn` above is cut short; this one was flushed by closing the emulator normally.
